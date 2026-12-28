<h1>Sel Manufaktur: Efisiensi Selular</h1>

<h2>Daftar Bab Buku 64</h2>

<p><strong>Batas Cakupan:</strong> Cellular manufacturing: konsep Group Technology (GT) dan part family; metode Production Flow Analysis (PFA) dan Rank Order Clustering (ROC); evaluasi Grouping Efficiency (GE) dan inter-cell moves; desain bentuk sel (U-cell, C-cell, L-cell); urutan operasi dan multi-machine handling (diagram manusia-mesin, Chaku-Chaku, Rabbit Chase); single-piece flow (one-piece flow) dan pengendalian SWIP; perbandingan kuantitatif terhadap process layout; implementasi sel komponen mesin; serta budaya kerja selular. TIDAK membahas lean umum secara luas (milik Buku 03), tidak membahas desain mesin selular (di luar cakupan seri ini), tidak membahas line balancing assembly line (milik Buku 63), dan tidak membahas tata letak pabrik makro antar-departemen (milik Buku 06).</p>

<details>
<summary><h2>Bab 1: Fondasi Sel Manufaktur (Cellular Manufacturing)</h2></summary>
<p><em>Catatan:</em> Memahami konsep dasar pengelompokan mesin menjadi sel kerja kecil agar aliran part pendek, cepat, dan fleksibel.</p>
  <details>
  <summary><h3>A. Apa Itu Sel Manufaktur vs Process Layout</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan alur bolak-balik bengkel fungsional dengan sel fokus satu keluarga produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung penurunan jarak tempuh produk saat mesin disusun berdasarkan urutan proses.</p>
  <h4>Poin bahasan</h4><p>Pada process layout, mesin sejenis dikumpulkan bersama sehingga part berkeliling jauh; di sel manufaktur, mesin berbeda disusun berdekatan khusus untuk satu part family.</p>
  <h4>Definisi &amp; notasi</h4><p>Hemat jarak (%) = (J_process - J_cell) / J_process x 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Ukur total jarak tempuh satu part pada process layout. (2) Ukur jarak tempuh di dalam sel manufaktur. (3) Hitung persen pemangkasan jarak.</p>
  <h4>Contoh &amp; latihan</h4><p>Satu poros baja menempuh 180 meter antar-departemen bubut, frais, bor, dan gerinda di process layout; setelah digabung dalam sel U, jarak turun menjadi 18 meter (-90%). Latihan: bila part lain turun dari 120 m menjadi 24 m, berapa persen penghematannya? (kunci: 80%).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas lean perusahaan secara menyeluruh (milik Buku 03).</p>
  <h4>Keterkaitan</h4><p>Landasan utama seluruh bab Buku 64. Sumber: Groover (2022), Bab 15.</p>
  </details>
  <details>
  <summary><h3>B. Hubungan Volume dan Variasi untuk Memilih Sel</h3></summary>
  <p><strong>Catatan:</strong> Menentukan posisi optimal sel manufaktur di antara job shop dan assembly line.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan matriks P-Q (Produk-Kuantitas) untuk memisahkan kandidat sel.</p>
  <h4>Poin bahasan</h4><p>Volume sangat tinggi-variasi rendah cocok lini perakitan (Buku 63); volume rendah-variasi sangat tinggi cocok job shop; area tengah cocok sel manufaktur.</p>
  <h4>Definisi &amp; notasi</h4><p>Porsi kandidat sel = (volume_part_family / total_volume) x 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Urutkan produk dari volume tertinggi ke terendah (Pareto P-Q). (2) Pilih kelompok volume menengah-tinggi dengan rute proses mirip. (3) Pisahkan produk unik bervolume sangat kecil ke job shop.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari 20 jenis part, 8 part menengah mencakup 65% total volume produksi dan memiliki rute serupa sehingga ideal masuk 2 sel U. Latihan: jika total produksi 10.000 unit/bulan dan 5 part family menyerap 7.200 unit, berapa persen volume yang bisa masuk sel? (kunci: 72%).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas line balancing lini perakitan (milik Buku 63).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 64 dengan Buku 63 secara jelas. Sumber: Groover (2022), Bab 15.</p>
  </details>
  <details>
  <summary><h3>C. Lima Manfaat Utama Efisiensi Selular</h3></summary>
  <p><strong>Catatan:</strong> Mengkuantifikasi dampak sel terhadap WIP, lead time, ruang, setup, dan kualitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun kasus bisnis awal transformasi ke sel manufaktur.</p>
  <h4>Poin bahasan</h4><p>Kedekatan mesin memungkinkan umpan balik cacat instan dan memangkas antrean batch.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio pengurangan lead time = LT_lama / LT_baru.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Catat KPI awal (WIP, LT, jarak, defect). (2) Targetkan pemangkasan 40-70% pada proyek percontohan. (3) Pantau hasil setelah 90 hari operasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengubah 1 keluarga katup ke sel memangkas lead time dari 12 hari menjadi 2 hari (rasio 6,0x lebih cepat) dan menurunkan WIP dari 400 unit menjadi 50 unit (-87,5%). Latihan: bila lead time awal 15 hari turun ke 3 hari, berapa rasio percepatannya? (kunci: 5,0x).</p>
  <h4>Batas Cakupan</h4><p>Analisis laporan keuangan penuh berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Motivasi strategis pembentukan sel. Sumber: Hopp &amp; Spearman (2008), Bab 10.</p>
  </details>
  <details>
  <summary><h3>D. Kapan Sel Manufaktur Tidak Cocok Dipakai</h3></summary>
  <p><strong>Catatan:</strong> Mengenali batasan mesin besar tunggal, proses kimia bersama, atau permintaan sangat fluktuatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari pemaksaan sel pada mesin mahal yang tidak mungkin diduplikasi.</p>
  <h4>Poin bahasan</h4><p>Mesin heat treatment atau pengecatan oven besar umumnya tetap menjadi monumen terpusat (shared resource).</p>
  <h4>Definisi &amp; notasi</h4><p>Utilisasi minimum layak mesin duplikat umumnya &gt;= 60-70%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Cek ukuran, pondasi, dan harga mesin. (2) Jangan memindahkan tungku besar ke dalam sel kecil. (3) Buat sel virtual atau jadwalkan batch kecil ke monumen bersama.</p>
  <h4>Contoh &amp; latihan</h4><p>Membeli tungku vakum kedua Rp 3 M hanya demi memasukkannya ke sel akan membuat utilisasi turun ke 25% (rugi tetap Rp 600 jt/th). Latihan: bila 1 mesin terpakai 320 jam/bulan dari kapasitas 400 jam, hitung persentase utilisasinya (kunci: 80%).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain internal mesin manufaktur.</p>
  <h4>Keterkaitan</h4><p>Mencegah keputusan investasi sel yang merugikan. Sumber: Groover (2022), Bab 15.</p>
  </details>
  <details>
  <summary><h3>E. Batas Buku 64 terhadap Buku 03, 06, dan 63</h3></summary>
  <p><strong>Catatan:</strong> Mempertegas posisi Buku 64 dalam cabang Teknik Produksi dan Manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan hubungan sel manufaktur dengan lean, layout pabrik, dan assembly line.</p>
  <h4>Poin bahasan</h4><p>Buku 03 membahas lean umum; Buku 06 membahas layout fasilitas makro; Buku 63 fokus balancing; Buku 64 fokus Group Technology dan sel.</p>
  <h4>Definisi &amp; notasi</h4><p>Peta seri: 4 topik berbeda tanpa tumpang tindih.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Rujuk Buku 06 untuk tata letak antar-departemen. (2) Rujuk Buku 64 untuk membentuk keluarga produk dan aliran U-cell. (3) Rujuk Buku 63 untuk balancing stasiun lini lurus.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari 15 aktivitas perancangan area produksi, 9 berfokus pada GT dan U-cell (60%, Buku 64), 3 pada layout gedung (20%, Buku 06), dan 3 pada kaizen lean (20%, Buku 03). Latihan: jika 12 dari 20 tugas proyek terkait pengelompokan part family, berapa persen porsi Buku 64? (kunci: 60%).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 1.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembaca masuk ke Group Technology di Bab 2. Sumber: Groover (2022), Bab 15.</p>
  </details>
  <details>
  <summary><h3>F. Konsep Kunci: Kecepatan Aliran di Atas Utilisasi Mesin</h3></summary>
  <p><strong>Catatan:</strong> Memahami pergeseran pola pikir dari 'semua mesin sibuk' ke 'produk cepat selesai'.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan dengan angka bahwa utilisasi tinggi dengan batch besar justru menumpuk biaya WIP.</p>
  <h4>Poin bahasan</h4><p>Di sel manufaktur, menjaga mesin idle sejenak jauh lebih murah daripada menimbun ratusan unit cacat.</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai WIP = jumlah_unit x biaya_per_unit.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung modal tertahan akibat tumpukan WIP antar-departemen. (2) Bandingkan dengan nilai waktu tunggu operator. (3) Prioritaskan kecepatan sel menyelesaikan pesanan pelanggan.</p>
  <h4>Contoh &amp; latihan</h4><p>Menimbun 500 unit setengah jadi @Rp 200 rb menahan modal Rp 100 jt di lantai; mengurangi ke 50 unit di dalam sel membebaskan Rp 90 jt kas perusahaan. Latihan: bila 300 unit WIP dipangkas menjadi 60 unit dengan biaya Rp 150 rb/unit, berapa modal kerja yang bebas? (kunci: Rp 36 jt).</p>
  <h4>Batas Cakupan</h4><p>Teori antrean variabilitas dibahas di Factory Physics.</p>
  <h4>Keterkaitan</h4><p>Fondasi filosofi Bab 2-18 Buku 64. Sumber: Hopp &amp; Spearman (2008), Bab 7.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Group Technology (GT) dan Part Family</h2></summary>
<p><em>Catatan:</em> Mengelompokkan ratusan komponen berbeda menjadi keluarga produk berdasarkan kemiripan bentuk dan proses.</p>
  <details>
  <summary><h3>A. Pengertian Group Technology dan Part Family</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara menemukan kemiripan tersembunyi di antara ratusan nomor part.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan kesamaan desain (bentuk geometri) dari kesamaan manufaktur (urutan mesin).</p>
  <h4>Poin bahasan</h4><p>Dua part berbeda fungsi (mis. poros motor dan pin pompa) bisa satu keluarga jika sama-sama dibubut, dibor, lalu digerinda.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio pengurangan setup = (varian_unik - jumlah_family) / varian_unik x 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Kumpulkan daftar 50-100 part aktif. (2) Catat bahan, ukuran, dan mesin yang dilalui. (3) Kelompokkan part berpola proses sama menjadi 1 part family.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengelompokkan 120 nomor part ke dalam 6 part family menurunkan kebutuhan pengaturan ulang fixture dari 120 tipe menjadi 6 fixture modular (-95% variasi alat). Latihan: bila 80 part dibagi rata ke 4 keluarga produk, berapa rata-rata part per keluarga? (kunci: 20 part).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas klasifikasi CAD penuh di software PLM.</p>
  <h4>Keterkaitan</h4><p>Langkah pertama mutlak sebelum mendesain sel fisik. Sumber: Groover (2022), Bab 15.</p>
  </details>
  <details>
  <summary><h3>B. Metode Visual Inspection dan Klasifikasi Kode</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan inspeksi visual cepat dengan sistem pengodean Opitz atau MICLASS.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih metode pengelompokan yang proporsional dengan jumlah SKU pabrik.</p>
  <h4>Poin bahasan</h4><p>Untuk &lt; 200 part, inspeksi visual dan tabel rute sudah cukup; di atas ribuan part dipakai sistem pengodean digital.</p>
  <h4>Definisi &amp; notasi</h4><p>Skor kecocokan kode = (digit sama / total digit) x 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Pilih foto/gambar part untuk inspeksi visual cepat. (2) Bila jumlah besar, tetapkan kode digit (bentuk, ukuran, material, fitur lubang). (3) Gabungkan part dengan kode kemiripan tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari 5 digit kode proses, 2 part memiliki 4 digit identik (skor kemiripan 80%) sehingga layak masuk satu keluarga mesin. Latihan: bila 6 dari 8 digit kode sama antara part A dan B, berapa persen kemiripan keduanya? (kunci: 75%).</p>
  <h4>Batas Cakupan</h4><p>Rincian tabel 9-digit Opitz penuh berada di luar cakupan ringkas ini.</p>
  <h4>Keterkaitan</h4><p>Panduan praktis memulai GT tanpa beli software mahal. Sumber: Groover (2022), Bab 15.</p>
  </details>
  <details>
  <summary><h3>C. Production Flow Analysis (PFA) Berbasis Rute Mesin</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan matriks Part-Mesin (0/1) untuk menemukan klaster alami dari data rute pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun matriks biner baris mesin vs kolom part.</p>
  <h4>Poin bahasan</h4><p>PFA tidak peduli bentuk luar part; PFA hanya melihat mesin mana saja yang disentuh setiap part.</p>
  <h4>Definisi &amp; notasi</h4><p>Angka 1 = part melewati mesin tersebut; Angka 0 = tidak melewati.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Buat tabel matriks dengan baris = jenis mesin dan kolom = nomor part. (2) Isi angka 1 jika part mengunjungi mesin. (3) Urutkan ulang baris dan kolom agar angka 1 membentuk blok diagonal.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada matriks 6 mesin x 10 part, 4 part sama-sama mengunjungi mesin (Bubut, Bor, Gerinda) dan 6 part mengunjungi (Frais, Tekuk, Las); terbentuk 2 sel alami tanpa tumpang tindih (100% terpisah). Latihan: bila 1 matriks memiliki 20 sel berisi angka 1 dan 18 masuk blok diagonal, berapa persen keterpisahan klaster? (kunci: 90%).</p>
  <h4>Batas Cakupan</h4><p>Algoritma PFA lanjutan dibahas di Bab 3.</p>
  <h4>Keterkaitan</h4><p>Metode GT paling objektif berbasis data nyata. Sumber: Groover (2022), Bab 15.</p>
  </details>
  <details>
  <summary><h3>D. Algoritma Rank Order Clustering (ROC)</h3></summary>
  <p><strong>Catatan:</strong> Menjalankan metode pengurutan biner sistematis agar klaster matriks mudah ditemukan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung bobot biner tiap baris dan kolom untuk menggeser angka 1 ke diagonal utama.</p>
  <h4>Poin bahasan</h4><p>ROC mudah dihitung di Excel maupun skrip kecil dalam beberapa menit.</p>
  <h4>Definisi &amp; notasi</h4><p>Bobot baris biner = jumlah (entry_ij x 2^(m-j)).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung bobot biner tiap baris dari kanan ke kiri (2^0, 2^1, 2^2, ...). (2) Urutkan baris dari bobot terbesar ke terkecil. (3) Ulangi langkah sama untuk kolom hingga tidak berubah lagi.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah baris dengan pola [1, 0, 1, 0] bernilai biner 1(8) + 0(4) + 1(2) + 0(1) = 10, lebih tinggi dari baris [0, 1, 1, 1] yang bernilai 7 sehingga diletakkan lebih atas. Latihan: hitung nilai biner baris [1, 1, 0, 1] (kunci: 8 + 4 + 0 + 1 = 13).</p>
  <h4>Batas Cakupan</h4><p>Untuk ratusan part digunakan perangkat lunak klastering otomatis.</p>
  <h4>Keterkaitan</h4><p>Teknik kuantitatif inti Group Technology. Sumber: Groover (2022), Bab 15.</p>
  </details>
  <details>
  <summary><h3>E. Menangani Part Pengecualian (Exceptional Elements)</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan angka 1 yang tersisa di luar blok diagonal sel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih antara duplikasi mesin murah, memodifikasi rute proses, atau mengirim ke luar sel.</p>
  <h4>Poin bahasan</h4><p>Sangat jarang matriks nyata terpisah 100% sempurna; selalu ada 1-2 part yang menyebrang antar-sel.</p>
  <h4>Definisi &amp; notasi</h4><p>Efisiensi pengelompokan (GE) menurun setiap kali ada inter-cell move.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tandai part yang menyebrang ke mesin sel lain. (2) Cek apakah bisa dialihkan ke mesin alternatif di dalam sel. (3) Jika mesin murah (mis. bor meja), beli 1 unit duplikat.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika 1 mesin bor meja Rp 8 jt diduplikasi ke dalam Sel B, pergerakan lintas-sel turun dari 40 kali/minggu menjadi 0 (hemat 2 jam angkut/minggu, balik modal ~8 bulan). Latihan: bila dari 50 perpindahan terdapat 5 perpindahan lintas-sel, berapa persen pergerakan yang sudah murni intra-sel? (kunci: 90%).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 2.</p>
  <h4>Keterkaitan</h4><p>Jembatan praktis dari teori ROC ke desain sel nyata. Sumber: Groover (2022), Bab 15.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Mengukur Kualitas Pembentukan Sel</h2></summary>
<p><em>Catatan:</em> Menilai secara matematis seberapa bersih pengelompokan mesin dan part yang dihasilkan.</p>
  <details>
  <summary><h3>A. Persentase Utilisasi Mesin dalam Sel</h3></summary>
  <p><strong>Catatan:</strong> Menghitung apakah tiap mesin di dalam sel memiliki beban kerja wajar (tidak menganggur).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi sel terhadap rasio waktu sibuk vs waktu tersedia.</p>
  <h4>Poin bahasan</h4><p>Membagi mesin secara kaku dapat menurunkan utilisasi bila jumlah part family terlalu sedikit.</p>
  <h4>Definisi &amp; notasi</h4><p>Utilisasi = (Jam_operasi_aktual / Jam_tersedia) x 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Jumlahkan jam proses seluruh part di keluarga tersebut untuk mesin X. (2) Bagi dengan jam tersedia per bulan. (3) Jika &lt; 40%, pertimbangkan menggabung dengan keluarga mirip.</p>
  <h4>Contoh &amp; latihan</h4><p>Mesin bubut CNC di Sel A memproses 135 jam/bulan dari kapasitas 160 jam/bulan sehingga utilisasi = 84,4% (sehat). Latihan: bila mesin frais hanya terpakai 64 jam dari 160 jam tersedia, hitung utilisasinya (kunci: 40%).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan OEE rinci berada di Manajemen Perawatan.</p>
  <h4>Keterkaitan</h4><p>Menjaga keseimbangan efisiensi modal dan kecepatan aliran. Sumber: Groover (2022), Bab 15.</p>
  </details>
  <details>
  <summary><h3>B. Grouping Efficiency (GE) dari Chandrasekharan-Rajagopalan</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan kepadatan blok diagonal dengan minimnya perpindahan lintas-sel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung skor kualitas klaster matriks 0-100%.</p>
  <h4>Poin bahasan</h4><p>GE yang tinggi berarti hampir semua operasi terjadi di dalam sel masing-masing dan hampir semua part memakai semua mesin di selnya.</p>
  <h4>Definisi &amp; notasi</h4><p>GE = q x eta_1 + (1 - q) x eta_2 (dengan q umumnya 0,5).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung eta_1 = angka 1 di dalam blok / total elemen blok. (2) Hitung eta_2 = angka 0 di luar blok / total elemen luar blok. (3) Gabungkan dengan bobot q = 0,5.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika eta_1 = 0,80 (80% kepadatan dalam sel) dan eta_2 = 0,92 (92% kosong di luar sel), maka GE = 0,5(0,80) + 0,5(0,92) = 0,86 (86%). Latihan: hitung GE bila eta_1 = 0,70 dan eta_2 = 0,90 dengan q = 0,5 (kunci: 0,80 atau 80%).</p>
  <h4>Batas Cakupan</h4><p>Berbagai varian indeks seperti Grouping Efficacy hanya disebut sepintas.</p>
  <h4>Keterkaitan</h4><p>Standar akademis dan industri menilai desain sel. Sumber: Groover (2022), Bab 15.</p>
  </details>
  <details>
  <summary><h3>C. Menghitung Jumlah Perpindahan Lintas-Sel (Inter-Cell Moves)</h3></summary>
  <p><strong>Catatan:</strong> Mengkuantifikasi sisa pemborosan transportasi akibat part pengecualian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan frekuensi perpindahan lintas-sel terhadap target nol.</p>
  <h4>Poin bahasan</h4><p>Setiap inter-cell move memperpanjang waktu tunggu, menambah risiko hilang, dan memerlukan troli.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio intra-sel = (operasi dalam sel / total operasi) x 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung total kunjungan mesin seluruh part dalam 1 minggu. (2) Pisahkan mana yang tetap di sel asal dan mana yang menyeberang. (3) Tekan rasio lintas-sel &lt; 10%.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari 500 operasi per minggu, 470 dilakukan di dalam sel masing-masing dan hanya 30 menyeberang ke mesin finishing bersama (rasio intra-sel 94%). Latihan: bila dari 200 operasi ada 24 yang lintas-sel, berapa persen rasio intra-sel? (kunci: 88%).</p>
  <h4>Batas Cakupan</h4><p>Tata letak antar-sel dibahas pada Buku 06.</p>
  <h4>Keterkaitan</h4><p>KPI fisik paling jujur mengukur kerapian selular. Sumber: Groover (2022), Bab 15.</p>
  </details>
  <details>
  <summary><h3>D. Menyeimbangkan Beban Kerja Antar-Mesin di Sel</h3></summary>
  <p><strong>Catatan:</strong> Memastikan satu mesin lambat tidak menahan seluruh mesin lain di dalam sel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung beban mesin rata-rata dan mendeteksi mesin bottleneck sel.</p>
  <h4>Poin bahasan</h4><p>Dalam sel ideal, rasio waktu proses mesin terlama dibanding rata-rata tidak terlalu timpang.</p>
  <h4>Definisi &amp; notasi</h4><p>Beban (%) = (T_proses_mesin / T_tersedia_sel) x 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung waktu proses total tiap mesin untuk 1 siklus campuran part. (2) Identifikasi mesin terlama. (3) Alihkan sebagian tugas bor/chamfer ke operator manual bila mesin terbebani &gt; 95%.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam sel 3 mesin (Bubut 4,5 menit, Frais 2,0 menit, Bor 1,5 menit) pada target 10 unit/jam (6,0 menit), Bubut menjadi bottleneck (75% beban) sementara Frais 33% dan Bor 25%. Latihan: jika permintaan naik ke 15 unit/jam (4,0 menit/unit), apakah mesin Bubut 4,5 menit mampu memenuhi? (kunci: tidak, defisit 0,5 menit/unit).</p>
  <h4>Batas Cakupan</h4><p>Optimasi penjadwalan multi-mesin lanjut di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Menghindari kemacetan tersembunyi di dalam sel baru. Sumber: Hopp &amp; Spearman (2008), Bab 7.</p>
  </details>
  <details>
  <summary><h3>E. Menentukan Jumlah Operator Optimal di Dalam Sel</h3></summary>
  <p><strong>Catatan:</strong> Menyesuaikan jumlah pekerja sel saat volume naik atau turun tanpa mengubah mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung output per jam berdasarkan jumlah operator 1, 2, atau 3 orang di sel U.</p>
  <h4>Poin bahasan</h4><p>Keunggulan terbesar sel U adalah satu operator bisa mengoperasikan 3 mesin sekaligus saat sepi.</p>
  <h4>Definisi &amp; notasi</h4><p>N_op = ceil(T_manual_total / T_c).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Jumlahkan seluruh waktu manual (muat, bongkar, inspeksi, jalan) dari semua mesin sel. (2) Bagi dengan T_c target. (3) Bulatkan ke atas untuk mendapat jumlah operator.</p>
  <h4>Contoh &amp; latihan</h4><p>Sel U dengan total waktu manual 3,2 menit/unit membutuhkan 2 operator saat T_c = 2,0 menit (30 unit/jam) dan hanya 1 operator saat T_c = 4,0 menit (15 unit/jam). Latihan: bila permintaan naik sehingga T_c = 1,2 menit, berapa minimum operator dibutuhkan? (kunci: ceil(3,2 / 1,2) = 3 operator).</p>
  <h4>Batas Cakupan</h4><p>Konsep multi-machine handling dibahas lebih rinci di Bab 5.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 3 dengan fleksibilitas tenaga kerja. Sumber: Groover (2022), Bab 14 &amp; 15.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Bentuk Fisik Sel: U-Cell, C-Cell, dan L-Cell</h2></summary>
<p><em>Catatan:</em> Merancang geometri lantai sel agar jarak jalan operator minimal dan komunikasi lancar.</p>
  <details>
  <summary><h3>A. Keunggulan Bentuk U-Cell (Huruf U)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa lebih dari 70% sel manufaktur modern memilih bentuk U.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung pengurangan jarak jalan antara titik masuk (input) dan titik keluar (output).</p>
  <h4>Poin bahasan</h4><p>Di U-cell, operator pertama dan terakhir berdiri bersebelahan sehingga satu orang bisa mengendalikan awal dan akhir saat volume turun.</p>
  <h4>Definisi &amp; notasi</h4><p>Jarak jalan input-output = lebar mulut U (~1,5-2,0 meter).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Susun mesin berurutan searah jarum jam atau berlawanan di sepanjang dinding U. (2) Sisakan lorong dalam 1,2-1,5 m untuk operator bergerak. (3) Letakkan pasokan material di sisi luar U.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sel 4 mesin lurus sepanjang 10 m, operator harus berjalan 10 m pulang (20 m/siklus); di U-cell, jarak pulang tinggal 2 m (hemat 18 m/siklus, atau 1,8 km/shift untuk 100 siklus). Latihan: dengan kecepatan jalan 1,2 m/s, berapa menit dihemat per shift dari 1.800 m? (kunci: 1.500 detik = 25 menit).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas tata letak gedung induk (Buku 06).</p>
  <h4>Keterkaitan</h4><p>Desain standar paling fleksibel untuk multi-varian. Sumber: Groover (2022), Bab 15.</p>
  </details>
  <details>
  <summary><h3>B. Kapan Memakai Bentuk C-Cell dan L-Cell</h3></summary>
  <p><strong>Catatan:</strong> Menyesuaikan geometri sel dengan bentuk ruangan, kolom bangunan, atau mesin besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan sudut akses operator pada C-cell vs L-cell.</p>
  <h4>Poin bahasan</h4><p>C-cell sangat efisien untuk 1 operator mengitari 3-5 mesin kecil; L-cell dipakai saat menempel sudut dinding pabrik.</p>
  <h4>Definisi &amp; notasi</h4><p>Sudut putar minimum operator aman di tengah C-cell ~90-180 derajat.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Ukur luas ruang kosong dan letak tiang kolom bangunan. (2) Jika ada sudut dinding bersih, pakai L-cell. (3) Jika mesin kompak dan 1 operator, pakai C-cell.</p>
  <h4>Contoh &amp; latihan</h4><p>Ruang sudut pabrik seluas 6 x 4 m (24 m^2) yang tidak muat menampung garis lurus 9 m dapat menampung L-cell sepanjang 5 m + 4 m dengan sisa lorong aman 1,5 m. Latihan: berapa luas sel C kompak berukuran luar 4 m x 3,5 m? (kunci: 14 m^2).</p>
  <h4>Batas Cakupan</h4><p>Persyaratan struktur lantai mesin berat dibahas di Teknik Sipil.</p>
  <h4>Keterkaitan</h4><p>Solusi praktis saat ruang pabrik lama terbatas. Sumber: Groover (2022), Bab 15.</p>
  </details>
  <details>
  <summary><h3>C. Prinsip Berdiri dan Bergerak (Stand-Up &amp; Walk)</h3></summary>
  <p><strong>Catatan:</strong> Mendesain sel tanpa kursi tetap agar operator mudah berpindah antar-mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur perbedaan waktu respon muat/bongkar antara sel duduk dan sel berdiri.</p>
  <h4>Poin bahasan</h4><p>Satu operator yang menangani 3 mesin berturut-turut harus leluasa melangkah 1-2 meter tiap beberapa detik.</p>
  <h4>Definisi &amp; notasi</h4><p>Jarak antar-panel kendali mesin ideal: 1,0-1,8 meter.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Pasang alas anti-lelah (anti-fatigue mat) di sepanjang jalur operator. (2) Setel tinggi panel tombol mesin setinggi dada/bahu. (3) Hilangkan penghalang lantai atau kabel melintang.</p>
  <h4>Contoh &amp; latihan</h4><p>Alas anti-lelah dan tata letak berdiri memangkas waktu pindah antar-mesin sebesar 2 detik per langkah; untuk 4 mesin x 120 siklus/shift hemat 960 detik (16 menit/shift). Latihan: bila penghematan waktu 16 menit dipakai memproduksi tambahan unit pada T_c = 2 menit, berapa unit ekstra? (kunci: 8 unit/shift).</p>
  <h4>Batas Cakupan</h4><p>Kajian ergonomi berdiri jangka panjang merujuk ke Buku 66-68 (K3).</p>
  <h4>Keterkaitan</h4><p>Mewujudkan fleksibilitas multi-mesin sejati. Sumber: Groover (2022), Bab 26.</p>
  </details>
  <details>
  <summary><h3>D. Pemasokan Material dari Sisi Luar Sel (Point-of-Use)</h3></summary>
  <p><strong>Catatan:</strong> Menjaga bagian dalam sel bersih khusus untuk gerakan operator dan mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memisahkan zona kerja nilai tambah dari jalur troli pengisi bahan baku.</p>
  <h4>Poin bahasan</h4><p>Jika troli forklift masuk ke tengah U-cell, operator terpaksa berhenti bekerja dan risiko kecelakaan naik.</p>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi isi ulang = ukuran_kontainer / laju_pakai_sel.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Pasang rak alir miring menghadap ke dalam U tetapi diisi dari luar. (2) Sediakan meja kecil untuk kotak kosong di luar. (3) Jadwalkan petugas logistik mengisi dari luar secara teratur.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sel memakan 10 bahan baku/jam dan kotak berisi 30 buah, pengisian dari luar dilakukan tiap 3 jam (cukup 2-3 kali/shift tanpa mengganggu operator). Latihan: bila konsumsi naik menjadi 15 buah/jam dengan kotak sama (30 buah), berapa interval waktu maksimum isi ulang? (kunci: 2 jam).</p>
  <h4>Batas Cakupan</h4><p>Sistem AGV/konveyor otomatis dibahas pada Buku 69.</p>
  <h4>Keterkaitan</h4><p>Menjaga irama kerja dalam sel bebas gangguan. Sumber: Groover (2022), Bab 10.</p>
  </details>
  <details>
  <summary><h3>E. Mengoptimalkan Jarak Jangkau dan Orientasi Pintu Mesin</h3></summary>
  <p><strong>Catatan:</strong> Mengarahkan pintu CNC saling berdekatan membentuk lingkaran kecil untuk operator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari penempatan mesin membelakangi operator yang memaksa jalan memutar.</p>
  <h4>Poin bahasan</h4><p>Ruang servis belakang mesin tetap harus disisakan agar perawatan tidak macet.</p>
  <h4>Definisi &amp; notasi</h4><p>Jarak servis belakang mesin CNC minimal 0,8-1,0 meter.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Gambar tapak mesin termasuk bukaan pintu dan jarak servis belakang. (2) Putar pintu menghadap lorong dalam U. (3) Verifikasi kabel listrik dan pipa angin lewat atas (overhead drop).</p>
  <h4>Contoh &amp; latihan</h4><p>Merapatkan jarak antar-pintu dua mesin CNC dari 3,5 m menjadi 1,5 m memangkas 4 m jalan pulang-pergi per siklus (pada 100 unit/shift = 400 m hemat/shift). Latihan: jika jarak servis belakang 0,9 m wajib disisakan untuk 2 baris mesin beradu punggung, berapa total jarak kosong antar-mesin? (kunci: 1,8 m).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 4.</p>
  <h4>Keterkaitan</h4><p>Memastikan layout sel aman bagi produksi sekaligus maintenance. Sumber: Groover (2022), Bab 15.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Pengaturan Urutan Operasi dan Multi-Machine Handling</h2></summary>
<p><em>Catatan:</em> Mengatur kerja manusia dan siklus mesin otomatis agar berjalan paralel tanpa waktu tunggu sia-sia.</p>
  <details>
  <summary><h3>A. Diagram Manusia-Mesin (Man-Machine Chart)</h3></summary>
  <p><strong>Catatan:</strong> Memetakan secara visual kapan operator sibuk, jalan, dan kapan mesin bekerja otomatis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencari sela waktu menganggur operator untuk diisi pengoperasian mesin kedua atau ketiga.</p>
  <h4>Poin bahasan</h4><p>Satu operator tidak perlu berdiri menonton mesin CNC memotong logam selama 2 menit.</p>
  <h4>Definisi &amp; notasi</h4><p>Utilisasi operator = T_sibuk / T_siklus; Utilisasi mesin = T_jalan / T_siklus.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Catat waktu muat/bongkar (manual) dan waktu potong otomatis (mesin). (2) Gambar berdampingan dalam skala detik. (3) Sisipkan pengoperasian mesin ke-2 di waktu potong mesin ke-1.</p>
  <h4>Contoh &amp; latihan</h4><p>Mesin A butuh 20 detik muat/bongkar dan 80 detik potong otomatis (total 100 detik). Saat operator hanya memegang Mesin A, utilisasi orang hanya 20%. Memegang 3 mesin identik menaikkan utilisasi orang ke 60% dan output naik 3x lipat! Latihan: berapa maksimum mesin identik (muat 20 dtk, potong 80 dtk) yang bisa ditangani 1 operator tanpa membuat mesin menunggu? (kunci: 100 / 20 = 5 mesin, atau 4 agar ada margin jalan).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemrograman PLC sinkronisasi mesin.</p>
  <h4>Keterkaitan</h4><p>Alat hitung paling kuat dalam sel manufaktur. Sumber: Groover (2022), Bab 14.</p>
  </details>
  <details>
  <summary><h3>B. Prinsip Chaku-Chaku (Load-Load)</h3></summary>
  <p><strong>Catatan:</strong> Membuat siklus mesin membuka pintu dan mengeluarkan part otomatis agar operator tinggal mengisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memangkas waktu bongkar manual hingga setengahnya.</p>
  <h4>Poin bahasan</h4><p>Perangkat pelepas sederhana memungkinkan operator hanya melakukan gerakan 'ambil jadi, masukkan mentah'.</p>
  <h4>Definisi &amp; notasi</h4><p>Penghematan siklus = T_unload_dihapus per mesin.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Pasang pegas pelontar atau penahan pneumatik pada jig mesin. (2) Atur mesin membuka pintu otomatis setelah selesai. (3) Operator cukup berjalan melingkar searah (rabbit chase).</p>
  <h4>Contoh &amp; latihan</h4><p>Menghemat 6 detik waktu bongkar per mesin pada sel 3 mesin memangkas total kerja manual dari 60 detik menjadi 42 detik/unit (-30%, output naik dari 60 ke 85,7 unit/jam). Latihan: bila waktu manual turun dari 50 detik ke 35 detik, hitung persen kenaikan kapasitas (kunci: (50/35 - 1) x 100% = +42,9%).</p>
  <h4>Batas Cakupan</h4><p>Desain mekanisme pelontar pneumatik dibahas di rumpun Pneumatik.</p>
  <h4>Keterkaitan</h4><p>Kunci kecepatan tinggi di sel komponen otomotif. Sumber: Groover (2022), Bab 26.</p>
  </details>
  <details>
  <summary><h3>C. Baton Touch vs Rabbit Chase</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan dua pola kerja multi-operator di dalam sel U.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih pola terbaik saat bekerja dengan 2 atau 3 operator dalam satu sel.</p>
  <h4>Poin bahasan</h4><p>Pada Baton Touch, tiap operator memegang zona mesin tetap; pada Rabbit Chase, tiap operator mengawal 1 part keliling penuh.</p>
  <h4>Definisi &amp; notasi</h4><p>Rabbit Chase menghilangkan ketidakseimbangan beban karena semua orang berjalan dengan kecepatan sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Gunakan Baton Touch bila ada operasi butuh keahlian khusus di satu mesin. (2) Gunakan Rabbit Chase bila seluruh mesin mudah dioperasikan dan operator serba bisa. (3) Jaga jarak aman antar-operator saat berputar.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sel 4 mesin (total manual 120 detik) dengan 2 operator, Baton Touch memberi beban 70 dan 50 detik (output 1 unit/70 dtk = 51,4 unit/jam); Rabbit Chase meratakan ke 60 detik (60 unit/jam, +16,7%). Latihan: hitung output/jam bila 3 operator memakai Rabbit Chase pada beban total 120 detik (kunci: 3600 / 40 = 90 unit/jam).</p>
  <h4>Batas Cakupan</h4><p>Pelatihan silang (cross-training) wajib sebelum Rabbit Chase.</p>
  <h4>Keterkaitan</h4><p>Memaksimalkan keadilan beban di dalam sel U. Sumber: Groover (2022), Bab 15.</p>
  </details>
  <details>
  <summary><h3>D. Mengatur Penggantian Pahat dan Inspeksi di Dalam Sel</h3></summary>
  <p><strong>Catatan:</strong> Menjaga waktu setup atau inspeksi tidak menghentikan seluruh sel sekaligus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung dampak waktu cek ukuran terhadap siklus efektif operator.</p>
  <h4>Poin bahasan</h4><p>Pengukuran cepat menggunakan Go/No-Go gauge (Buku 26) jauh lebih selaras dengan irama sel dibanding mikrometer.</p>
  <h4>Definisi &amp; notasi</h4><p>T_manual_total = T_muat + T_bongkar + T_jalan + T_inspeksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Letakkan gauge tepat di atas meja antara dua mesin. (2) Sisipkan cek tiap 1 atau 5 unit ke dalam waktu tunggu mesin. (3) Siapkan holder pahat cadangan pra-ukur (preset).</p>
  <h4>Contoh &amp; latihan</h4><p>Menyisipkan inspeksi 8 detik ke dalam sela tunggu mesin 15 detik tidak menambah waktu siklus sel sama sekali (0% penalti kapasitas). Latihan: bila waktu cek 12 detik dilakukan tiap 5 unit, berapa rata-rata tambahan beban per unit? (kunci: 2,4 detik/unit).</p>
  <h4>Batas Cakupan</h4><p>Pengukuran CMM penuh tetap dilakukan di laboratorium (Buku 28).</p>
  <h4>Keterkaitan</h4><p>Menyatukan kualitas langsung di urutan operasi sel. Sumber: Groover (2022), Bab 20.</p>
  </details>
  <details>
  <summary><h3>E. Menghitung Jumlah Maksimum Mesin per Operator (N_m)</h3></summary>
  <p><strong>Catatan:</strong> Rumus cepat menentukan batas beban optimal manusia dalam sel otomatis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengecek kapan satu orang mulai kewalahan sehingga mesin sering menganggur.</p>
  <h4>Poin bahasan</h4><p>Rasio waktu jalan mesin terhadap waktu layanan manual menentukan angka N_m teoritis.</p>
  <h4>Definisi &amp; notasi</h4><p>N_m_max = (T_manual + T_jalan + T_mesin) / (T_manual + T_jalan).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Ukur waktu layanan manual murni (l) dan waktu jalan otomatis (t_m). (2) Ukur waktu jalan kaki antar-mesin (w). (3) Hitung N_m = (l + w + t_m) / (l + w).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika layanan manual l = 0,4 menit, jalan w = 0,1 menit, dan mesin otomatis t_m = 2,0 menit, maka N_m = (0,5 + 2,0) / 0,5 = 5 mesin. Latihan: bila l = 0,5 menit, w = 0,1 menit, dan t_m = 1,8 menit, hitung N_m (kunci: 2,4 / 0,6 = 4 mesin).</p>
  <h4>Batas Cakupan</h4><p>Belum mencakup pengaruh variasi kedatangan bahan atau kerusakan acak.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 5 dengan rumus klasik sel mesin otomatis. Sumber: Groover (2022), Bab 14.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Single-Piece Flow (One-Piece Flow) dan Pengendalian WIP</h2></summary>
<p><em>Catatan:</em> Menghapus batch besar di dalam sel agar setiap unit mengalir satu per satu dari awal hingga akhir.</p>
  <details>
  <summary><h3>A. Batch Transfer vs One-Piece Flow</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan waktu tempuh 10 unit batch terhadap pemindahan 1 per 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan dengan angka mengapa batch besar memperpanjang lead time secara drastis.</p>
  <h4>Poin bahasan</h4><p>Dalam batch 10 unit, unit pertama yang selesai harus diam menunggu 9 temannya selesai sebelum pindah mesin.</p>
  <h4>Definisi &amp; notasi</h4><p>LT_batch = n x (jumlah T_stasiun); LT_one_piece = jumlah T_stasiun + (n - 1) x T_max.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung waktu tempuh 10 unit di 3 mesin (1 menit/mesin) dengan sistem batch. (2) Bandingkan dengan transfer satu per satu. (3) Hitung persen penurunan waktu tempuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk 10 unit melalui 3 mesin @1 menit: batch transfer butuh 10+10+10 = 30 menit (unit pertama jadi di menit ke-21), sedangkan one-piece flow selesai di menit ke-12 (unit pertama jadi di menit ke-3, -85,7% tunggu!). Latihan: untuk 20 unit di 3 mesin @1 menit, berapa menit selesainya unit pertama pada one-piece flow? (kunci: menit ke-3).</p>
  <h4>Batas Cakupan</h4><p>Transfer batch kecil (mis. 2-3 unit) dapat dipakai jika mesin jauh terpisah.</p>
  <h4>Keterkaitan</h4><p>Jantung efisiensi selular modern. Sumber: Hopp &amp; Spearman (2008), Bab 7 &amp; 10.</p>
  </details>
  <details>
  <summary><h3>B. Mengatur Standard Work-in-Process (SWIP)</h3></summary>
  <p><strong>Catatan:</strong> Menentukan jumlah minimum absolut unit yang harus selalu ada di dalam sel agar lancar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari sel terlalu kosong (operator menganggur) maupun terlalu penuh (tumpukan).</p>
  <h4>Poin bahasan</h4><p>SWIP hanya berisi 1 unit per mesin aktif ditambah maksimal 1 unit di antara pasangan tertentu.</p>
  <h4>Definisi &amp; notasi</h4><p>SWIP_sel = jumlah_mesin_otomatis + jumlah_operator (panduan awal).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung jumlah mesin otomatis yang sedang memotong. (2) Tambahkan 1 unit di tangan tiap operator aktif. (3) Beri kotak lantai tetap sejumlah SWIP; dilarang menaruh unit ekstra di luar kotak.</p>
  <h4>Contoh &amp; latihan</h4><p>Sel U dengan 4 mesin otomatis dan 2 operator memiliki SWIP ideal 6 unit (dibanding tumpukan 80 unit di sistem lama, turun 92,5%). Latihan: jika ada 3 mesin dan 1 operator, berapa unit SWIP ideal di dalam sel? (kunci: 4 unit).</p>
  <h4>Batas Cakupan</h4><p>Konsep CONWIP skala pabrik penuh dibahas pada Factory Physics.</p>
  <h4>Keterkaitan</h4><p>Menjaga aliran one-piece tetap disiplin setiap shift. Sumber: Hopp &amp; Spearman (2008), Bab 10.</p>
  </details>
  <details>
  <summary><h3>C. Menerapkan Hukum Little di Dalam Sel</h3></summary>
  <p><strong>Catatan:</strong> Menghitung lead time aktual sel dari jumlah unit SWIP dan kecepatan keluar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memantau kesehatan sel hanya dengan menghitung kotak fisik yang terisi.</p>
  <h4>Poin bahasan</h4><p>Jika kotak SWIP tiba-tiba bertambah dua kali lipat, lead time otomatis membengkak dua kali lipat.</p>
  <h4>Definisi &amp; notasi</h4><p>CT_sel = SWIP / TH_sel.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung rata-rata unit fisik di dalam sel. (2) Bagi dengan output per jam (TH). (3) Pastikan hasilnya dekat dengan nilai teoritis desain.</p>
  <h4>Contoh &amp; latihan</h4><p>Sel dengan SWIP = 6 unit dan TH = 30 unit/jam (0,5 unit/menit) memiliki waktu tempuh CT = 6 / 0,5 = 12 menit dari bahan mentah menjadi produk jadi. Latihan: bila SWIP membengkak menjadi 15 unit pada TH sama, berapa menit waktu tempuhnya sekarang? (kunci: 30 menit).</p>
  <h4>Batas Cakupan</h4><p>Rumus sama dengan yang digunakan pada lini perakitan (Buku 63).</p>
  <h4>Keterkaitan</h4><p>Indikator visual tercepat bagi supervisor sel. Sumber: Hopp &amp; Spearman (2008), Bab 7.</p>
  </details>
  <details>
  <summary><h3>D. Pengaruh Changeover (SMED) terhadap Ukuran Lot Sel</h3></summary>
  <p><strong>Catatan:</strong> Memperkecil waktu ganti model agar sel mampu berpindah antar-produk di keluarga sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung ukuran batch ekonomis saat waktu setup dipangkas dari 60 menit ke 10 menit.</p>
  <h4>Poin bahasan</h4><p>Setup panjang memaksa sel membuat stok berlebih; setup cepat menghidupkan one-piece flow multi-varian.</p>
  <h4>Definisi &amp; notasi</h4><p>Turun waktu setup (%) = (S_lama - S_baru) / S_lama x 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Pisahkan tugas setup eksternal (saat mesin jalan) dari internal (saat mesin berhenti). (2) Gunakan klem cepat (quick clamp) tanpa kunci pas. (3) Ukur waktu ganti model tiap minggu.</p>
  <h4>Contoh &amp; latihan</h4><p>Memangkas waktu ganti jig dari 40 menit menjadi 8 menit (-80%) memungkinkan sel melakukan 4 kali ganti model per shift hanya dalam 32 menit total (vs 160 menit). Latihan: bila 1 shift 450 menit hanya mengizinkan maks 10% untuk setup, berapa kali ganti model 9 menit bisa dilakukan? (kunci: 45 / 9 = 5 kali).</p>
  <h4>Batas Cakupan</h4><p>Detail teknik SMED penuh berada di Buku 03 (Lean).</p>
  <h4>Keterkaitan</h4><p>Memungkinkan efisiensi tinggi pada permintaan campuran. Sumber: Groover (2022), Bab 26.</p>
  </details>
  <details>
  <summary><h3>E. Deteksi Cacat Instan pada One-Piece Flow</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan keunggulan mutu satu-per-satu dibanding produksi batch besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung jumlah unit cacat maksimum sebelum kesalahan mesin tertangkap.</p>
  <h4>Poin bahasan</h4><p>Pada batch 100 unit, mesin salah setel baru ketahuan setelah 100 unit rusak; pada one-piece flow, maksimal hanya 1-3 unit.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas paparan cacat = jumlah SWIP maksimum.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Pastikan part segera dicek di operasi berikutnya tanpa ditumpuk. (2) Hentikan sel bila 1 unit gagal gauge. (3) Perbaiki offset sebelum unit berikutnya diproses.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada batch 50 unit @Rp 100 rb, kesalahan pahat membuang Rp 5 jt sekaligus; pada one-piece flow ber-SWIP 4 unit, kerugian maksimal ditekan menjadi Rp 400 rb (-92%). Latihan: bila terjadi 2 kesalahan pahat per kuartal, berapa penghematan biaya scrap per tahun? (kunci: 8 x Rp 4,6 jt = Rp 36,8 jt/tahun).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 6.</p>
  <h4>Keterkaitan</h4><p>Keunggulan mutu terkuat sel manufaktur. Sumber: Hopp &amp; Spearman (2008), Bab 12.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Perbandingan Kuantitatif: Sel Manufaktur vs Process Layout</h2></summary>
<p><em>Catatan:</em> Membuktikan nilai transformasi selular lewat perbandingan angka nyata antar-sistem.</p>
  <details>
  <summary><h3>A. Perbandingan Jarak Tempuh dan Biaya Transportasi</h3></summary>
  <p><strong>Catatan:</strong> Menghitung selisih meter jalan dan jam forklift per bulan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memakai diagram spaghetti untuk memvisualisasikan kepadatan lalu lintas.</p>
  <h4>Poin bahasan</h4><p>Diagram spaghetti pada process layout selalu kusut; di sel manufaktur hanya membentuk satu lengkungan U bersih.</p>
  <h4>Definisi &amp; notasi</h4><p>Biaya angkut = jumlah_trip x waktu_per_trip x tarif_jam.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Gambar alur gerak 1 part family di denah lama. (2) Hitung total jarak dan jumlah trip troli. (3) Bandingkan dengan denah U-cell baru.</p>
  <h4>Contoh &amp; latihan</h4><p>Denah lama butuh 140 m/lot dengan 50 lot/minggu (7 km/minggu, ~4 jam troli); U-cell baru hanya 15 m/lot (0,75 km/minggu, hemat 89,3% jarak). Latihan: bila 1 tahun ada 50 minggu, berapa km jarak angkut yang dihemat per tahun? (kunci: 312,5 km/tahun).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan konsumsi bahan bakar forklift berada di Manajemen Logistik.</p>
  <h4>Keterkaitan</h4><p>Bukti visual dan angka terkuat saat presentasi manajemen. Sumber: Groover (2022), Bab 15.</p>
  </details>
  <details>
  <summary><h3>B. Perbandingan Lead Time dan Waktu Tunggu (Queue Time)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa 80-90% lead time process layout sebenarnya adalah waktu antre.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan rasio nilai tambah (Value-Added Ratio) kedua layout.</p>
  <h4>Poin bahasan</h4><p>Mengurangi antrean lewat one-piece flow jauh lebih ampuh daripada membeli mesin lebih cepat.</p>
  <h4>Definisi &amp; notasi</h4><p>VAR = Waktu_proses_murni / Lead_time_total x 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Jumlahkan waktu proses nyata (mis. 15 menit). (2) Bagi dengan total lead time di lantai (mis. 5 hari kerja = 2.400 menit). (3) Bandingkan VAR sebelum dan sesudah sel.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan waktu proses 30 menit, process layout ber-lead time 5 hari (2.400 menit) memiliki VAR = 1,25%; sel manufaktur ber-lead time 60 menit melonjakkan VAR menjadi 50% (40x lebih responsif!). Latihan: bila waktu proses 20 menit dan lead time sel 80 menit, berapa persen VAR-nya? (kunci: 25%).</p>
  <h4>Batas Cakupan</h4><p>Tidak termasuk lead time pengadaan bahan baku dari pemasok.</p>
  <h4>Keterkaitan</h4><p>Menjawab mengapa pelanggan suka pemasok ber-sel manufaktur. Sumber: Hopp &amp; Spearman (2008), Bab 7.</p>
  </details>
  <details>
  <summary><h3>C. Perbandingan Kebutuhan Luas Lantai dan Rak WIP</h3></summary>
  <p><strong>Catatan:</strong> Menghitung meter persegi yang dapat dibebaskan untuk ekspansi produk baru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur efisiensi ruang bersih dengan menghitung luas area tumpukan palet yang hilang.</p>
  <h4>Poin bahasan</h4><p>Menghapus 10 palet WIP membuka ruang bernilai jutaan rupiah per bulan tanpa membangun gedung baru.</p>
  <h4>Definisi &amp; notasi</h4><p>Luas bebas = Luas_lama - Luas_sel.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Ukur luas mesin + lorong + rak antre pada layout lama. (2) Bandingkan dengan tapak kompak U-cell. (3) Hitung nilai sewa setara dari luas yang bebas.</p>
  <h4>Contoh &amp; latihan</h4><p>Transformasi memangkas area dari 220 m^2 menjadi 130 m^2 (bebas 90 m^2 atau -40,9%). Pada tarif sewa Rp 80 rb/m^2/bulan, penghematan ruang setara Rp 7,2 jt/bulan (Rp 86,4 jt/tahun). Latihan: jika ruang 90 m^2 itu dipakai menambah 1 lini sel baru beromzet Rp 300 jt/bln, berapa rasio produktivitas per m^2-nya? (kunci: Rp 3,33 jt/m^2/bln).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan nilai bangunan properti berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Alasan populer mengapa pabrik lama memilih reorganisasi selular. Sumber: Groover (2022), Bab 15.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan Biaya Pengendalian Mutu dan Rework</h3></summary>
  <p><strong>Catatan:</strong> Mengukur penurunan scrap akibat umpan balik instan di dalam sel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan tingkat cacat batch process layout vs sel one-piece flow.</p>
  <h4>Poin bahasan</h4><p>Di sel manufaktur, mesin pembuat cacat berhenti dalam hitungan menit, bukan hari.</p>
  <h4>Definisi &amp; notasi</h4><p>Hemat mutu = (Cacat_lama - Cacat_baru) x biaya_per_cacat.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Rekap data scrap 3 bulan sebelum sel berjalan. (2) Bandingkan dengan 3 bulan sesudah stabil. (3) Hitung penghematan bersih tahunan.</p>
  <h4>Contoh &amp; latihan</h4><p>Tingkat cacat keluarga poros turun dari 4,0% menjadi 0,8% (-80%) pada volume 25.000 unit/tahun (@Rp 60 rb/unit) sehingga menghemat Rp 48 jt/tahun. Latihan: bila volume naik menjadi 40.000 unit/tahun pada selisih cacat sama (3,2%), berapa penghematan tahunannya? (kunci: Rp 76,8 jt/tahun).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas biaya sertifikasi ISO 9001.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan sinergi selular dan kualitas. Sumber: Hopp &amp; Spearman (2008), Bab 12.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan Risiko dan Ketahanan Terhadap Kerusakan Mesin</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis kelemahan sel jika 1 mesin rusak dibanding redundansi bengkel fungsional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyiapkan rencana kontingensi agar sel tidak berhenti total saat perawatan.</p>
  <h4>Poin bahasan</h4><p>Di process layout, 4 mesin bubut berdiri berdampingan sehingga jika 1 rusak masih ada 3 cadangan; di sel hanya ada 1 mesin bubut.</p>
  <h4>Definisi &amp; notasi</h4><p>Rencana cadangan = pengalihan sementara ke mesin sel tetangga atau buffer darurat.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Identifikasi mesin tunggal kritis di dalam sel. (2) Petakan mesin sejenis di sel lain sebagai jalur darurat. (3) Jalankan perawatan preventif rutin agar MTBF tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Menyediakan jalur cadangan ke Sel B memangkas kerugian henti saat CNC Sel A rusak 6 jam dari Rp 30 jt menjadi Rp 6 jt (-80% risiko). Latihan: bila ketersediaan mesin di sel 95% dan waktu operasi 400 jam/bulan, berapa rata-rata jam downtime per bulan? (kunci: 20 jam/bulan).</p>
  <h4>Batas Cakupan</h4><p>Manajemen perawatan RCM penuh berada pada rumpun Manajemen Perawatan.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 7 dengan pandangan objektif dua sisi. Sumber: Groover (2022), Bab 15.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Contoh Implementasi: Sel Pabrik Komponen Mesin</h2></summary>
<p><em>Catatan:</em> Memandu langkah nyata penerapan sel manufaktur dari analisis data hingga go-live.</p>
  <details>
  <summary><h3>A. Tahap 1: Memilih Keluarga Produk Percontohan (Pilot)</h3></summary>
  <p><strong>Catatan:</strong> Memilih 1 part family dengan volume stabil dan rute jelas untuk kemenangan cepat pertama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai kandidat pilot memakai 4 kriteria: volume, stabilitas, kesamaan rute, dan masalah lead time.</p>
  <h4>Poin bahasan</h4><p>Jangan langsung merombak seluruh pabrik di bulan pertama; sukseskan 1 sel pilot selama 90 hari.</p>
  <h4>Definisi &amp; notasi</h4><p>Skor pilot = jumlah bobot kriteria (skala 1-5).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Pilih 3 kandidat part family teratas. (2) Beri skor 1-5 pada tiap kriteria. (3) Pilih skor tertinggi sebagai proyek pilot.</p>
  <h4>Contoh &amp; latihan</h4><p>Kandidat Flensa Pompa meraih skor 18/20 (90%) karena volume stabil 3.000 unit/bulan dan rute 4 mesin jelas, mengalahkan Poros Khusus (11/20, 55%). Latihan: bila bobot 4 kriteria masing-masing 25% dan skor 5, 4, 4, 3, hitung skor tertimbang total (skala 5) (kunci: 4,0).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas manajemen proyek skala korporat.</p>
  <h4>Keterkaitan</h4><p>Mencegah kegagalan awal proyek selular. Sumber: Groover (2022), Bab 15.</p>
  </details>
  <details>
  <summary><h3>B. Tahap 2: Audit Mesin dan Peta Rute Saat Ini</h3></summary>
  <p><strong>Catatan:</strong> Mengumpulkan data aktual waktu siklus, setup, downtime, dan jarak tempuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun tabel perbandingan kondisi awal (before baseline).</p>
  <h4>Poin bahasan</h4><p>Tanpa angka baseline yang jujur, Anda tidak bisa membuktikan keberhasilan transformasi nanti.</p>
  <h4>Definisi &amp; notasi</h4><p>Data minimum baseline: LT, WIP, jarak, output/jam, FPY.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Ukur waktu aktual 5 siklus di tiap mesin. (2) Gambar spaghetti diagram kondisi awal. (3) Simpan data sebagai pembanding resmi.</p>
  <h4>Contoh &amp; latihan</h4><p>Audit awal sel Flensa Pompa mencatat: jarak 150 m, WIP 280 unit, LT 8 hari, changeover 45 menit, FPY 95%. Latihan: jika target perbaikan jarak adalah -80% dan WIP -75%, hitung angka target sesudah sel (kunci: jarak 30 m; WIP 70 unit).</p>
  <h4>Batas Cakupan</h4><p>Menyiapkan data akurat untuk Bab 9-12.</p>
  <h4>Keterkaitan</h4><p>Langkah verifikasi data nyata lapangan. Sumber: Groover (2022), Bab 15.</p>
  </details>
  <details>
  <summary><h3>C. Tahap 3: Simulasi Kardus dan Tata Letak Sementara</h3></summary>
  <p><strong>Catatan:</strong> Menguji kenyamanan jangkauan operator dengan mock-up sebelum mengebor lantai beton.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah kesalahan posisi mesin yang mahal jika harus dipindah dua kali.</p>
  <h4>Poin bahasan</h4><p>Selotip lantai dan kotak kardus seharga Rp 500 rb menyelamatkan biaya pemindahan ulang crane Rp 20 jt.</p>
  <h4>Definisi &amp; notasi</h4><p>Penghematan revisi = biaya pindah ulang yang dihindari.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tandai tapak mesin dengan lakban warna di ruang uji. (2) Minta operator asli berpura-pura berjalan 10 siklus. (3) Sesuaikan posisi pintu dan meja gauge berdasarkan masukan operator.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji mock-up menemukan ruang buka pintu CNC beradu dengan rak material (jarak kurang 30 cm); koreksi dilakukan dalam 5 menit di lantai lakban dibanding bongkar beton 2 hari. Latihan: bila biaya pindah ulang 1 mesin CNC Rp 12 jt, berapa penghematan dari pencegahan 2 kesalahan tata letak? (kunci: Rp 24 jt).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan beban listrik baru (bidang Kelistrikan).</p>
  <h4>Keterkaitan</h4><p>Kunci penerimaan operator terhadap sel baru. Sumber: Groover (2022), Bab 26.</p>
  </details>
  <details>
  <summary><h3>D. Tahap 4: Pemindahan Mesin dan Uji Coba 30 Hari</h3></summary>
  <p><strong>Catatan:</strong> Menjalankan sel baru secara terkendali dengan pendampingan harian insinyur industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan hambatan kecil (teething problems) pada dua minggu pertama.</p>
  <h4>Poin bahasan</h4><p>Wajar bila output minggu pertama turun 10-15% sebelum kurva belajar stabil di minggu ke-3.</p>
  <h4>Definisi &amp; notasi</h4><p>Target ramp-up: Mgg 1 = 80%, Mgg 2 = 95%, Mgg 3 = 105%+.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Pindahkan mesin pada akhir pekan agar produksi tidak putus. (2) Dampingi operator tiap pagi 15 menit. (3) Pantau grafik jam-per-jam dan catat perbaikan cepat.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sel Flensa Pompa, output naik dari 82% rencana di minggu 1, ke 98% di minggu 2, hingga mencapai 112% di minggu 4 (+36,6% dibanding minggu pertama). Latihan: bila rencana 200 unit/hari, berapa output aktual minggu 4? (kunci: 224 unit/hari).</p>
  <h4>Batas Cakupan</h4><p>Instalasi pondasi beton ditangani tim sipil.</p>
  <h4>Keterkaitan</h4><p>Transisi mulus menuju operasi rutin. Sumber: Heizer, Render, &amp; Munson (2020).</p>
  </details>
  <details>
  <summary><h3>E. Tahap 5: Evaluasi Hasil 90 Hari dan Replikasi</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan angka aktual 90 hari terhadap baseline sebelum merancang sel ke-2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun buku pelajaran (playbook) internal untuk mempercepat proyek berikutnya.</p>
  <h4>Poin bahasan</h4><p>Keberhasilan terdokumentasi memudahkan persetujuan anggaran dari direksi.</p>
  <h4>Definisi &amp; notasi</h4><p>Payback = Biaya_relokasi / Hemat_bulanan.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Ukur ulang 5 KPI yang sama dengan Tahap 2. (2) Hitung penghematan riil bulanan dan payback. (3) Replikasi standar ke part family ke-2.</p>
  <h4>Contoh &amp; latihan</h4><p>Biaya relokasi dan alat bantu sel Rp 120 jt menghasilkan penghematan Rp 40 jt/bulan (tenaga + WIP + scrap), sehingga balik modal tepat dalam 3,0 bulan. Latihan: bila biaya sel ke-2 turun menjadi Rp 90 jt berkat pengalaman sel ke-1 dengan hemat sama, berapa bulan payback-nya? (kunci: 2,25 bulan).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 8.</p>
  <h4>Keterkaitan</h4><p>Bukti empiris sukses implementasi selular. Sumber: Groover (2022), Bab 15.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Latihan Terintegrasi Desain Sel Manufaktur</h2></summary>
<p><em>Catatan:</em> Menguji seluruh perhitungan Group Technology, ROC, GE, multi-machine, dan one-piece flow.</p>
  <details>
  <summary><h3>A. Latihan 1: Klasifikasi Matriks Part-Mesin dengan ROC</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan matriks 4x4 dari kondisi acak menjadi blok diagonal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung bobot biner baris dan mengelompokkan mesin secara tepat.</p>
  <h4>Poin bahasan</h4><p>Latihan dasar agar paham cara kerja pengelompokan otomatis.</p>
  <h4>Definisi &amp; notasi</h4><p>Bobot baris = jumlah entry x 2^(4-kolom).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung nilai biner tiap baris. (2) Urutkan ulang baris. (3) Ulangi untuk kolom dan garis batas dua sel.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua baris awal [1,0,1,0] (bobot 10) dan [0,1,0,1] (bobot 5) membentuk 2 kelompok bersih setelah kolom juga diurutkan menjadi pasangan (1,3) dan (2,4). Latihan: hitung bobot biner kolom [1,1,0,0] (kunci: 8 + 4 = 12).</p>
  <h4>Batas Cakupan</h4><p>Disarankan memakai Excel bila matriks &gt; 10x10.</p>
  <h4>Keterkaitan</h4><p>Menguji Bab 2C-D. Sumber: Groover (2022), Bab 15.</p>
  </details>
  <details>
  <summary><h3>B. Latihan 2: Menghitung Grouping Efficiency (GE)</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi dua alternatif pemisahan sel pada satu matriks sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih susunan dengan nilai GE tertinggi.</p>
  <h4>Poin bahasan</h4><p>Mengukur keseimbangan antara kepadatan dalam sel dan sedikitnya cross-move.</p>
  <h4>Definisi &amp; notasi</h4><p>GE = 0,5 x eta_1 + 0,5 x eta_2.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung jumlah elemen 1 di dalam blok dibagi total ukuran blok (eta_1). (2) Hitung jumlah elemen 0 di luar blok dibagi total elemen luar blok (eta_2). (3) Ambil rata-ratanya.</p>
  <h4>Contoh &amp; latihan</h4><p>Opsi A memiliki 10/12 angka 1 dalam blok (eta_1 = 0,833) dan 11/12 angka 0 di luar (eta_2 = 0,917) sehingga GE = 0,875 (87,5%). Latihan: hitung GE jika eta_1 = 0,75 dan eta_2 = 0,85 (kunci: 0,80 atau 80%).</p>
  <h4>Batas Cakupan</h4><p>Tanpa memasukkan faktor biaya duplikasi mesin.</p>
  <h4>Keterkaitan</h4><p>Menguji Bab 3B. Sumber: Groover (2022), Bab 15.</p>
  </details>
  <details>
  <summary><h3>C. Latihan 3: Menentukan Jumlah Mesin per Operator</h3></summary>
  <p><strong>Catatan:</strong> Menghitung N_m untuk sel CNC otomatis dengan variasi waktu muat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari operator terlalu sibuk atau terlalu santai.</p>
  <h4>Poin bahasan</h4><p>Gunakan data aktual waktu muat, bongkar, dan jalan antar-mesin.</p>
  <h4>Definisi &amp; notasi</h4><p>N_m = (l + w + t_m) / (l + w).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Jumlahkan l + w. (2) Tambahkan t_m. (3) Bagi hasil total dengan (l + w).</p>
  <h4>Contoh &amp; latihan</h4><p>Bila l = 0,6 menit, w = 0,15 menit, dan t_m = 2,25 menit, maka N_m = (0,75 + 2,25) / 0,75 = 4 mesin tepat. Latihan: jika waktu jalan w diperpendek ke 0,05 menit berkat U-cell, berapa N_m baru? (kunci: 2,90 / 0,65 = 4,46 -> 4 mesin aman dengan margin lebih lega).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup gangguan kerusakan mendadak.</p>
  <h4>Keterkaitan</h4><p>Menguji Bab 5E. Sumber: Groover (2022), Bab 14.</p>
  </details>
  <details>
  <summary><h3>D. Latihan 4: Perbandingan Batch vs One-Piece Flow</h3></summary>
  <p><strong>Catatan:</strong> Menghitung perbedaan waktu keluar unit ke-1 dan total waktu untuk lot 12 unit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan penurunan waktu tunggu secara matematis.</p>
  <h4>Poin bahasan</h4><p>Satu kali hitung di papan membuat semua orang paham keunggulan selular.</p>
  <h4>Definisi &amp; notasi</h4><p>LT_batch = n x jumlah T; LT_one = jumlah T + (n-1) x T_max.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Misal 3 mesin masing-masing 2 menit/unit, lot n = 12 unit. (2) Hitung LT_batch = 12 x 6 = 72 menit. (3) Hitung LT_one = 6 + 11(2) = 28 menit.</p>
  <h4>Contoh &amp; latihan</h4><p>One-piece flow memangkas total waktu tempuh lot 12 unit dari 72 menit ke 28 menit (-61,1%), dan unit ke-1 sudah selesai di menit ke-6 (vs menit ke-50!). Latihan: hitung LT_one jika lot naik menjadi 15 unit pada 3 mesin @2 menit (kunci: 6 + 14 x 2 = 34 menit).</p>
  <h4>Batas Cakupan</h4><p>Diasumsikan waktu pindah nol di dalam sel kompak.</p>
  <h4>Keterkaitan</h4><p>Menguji Bab 6A. Sumber: Hopp &amp; Spearman (2008), Bab 7.</p>
  </details>
  <details>
  <summary><h3>E. Latihan 5: Menghitung Penghematan SWIP dengan Hukum Little</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan penurunan WIP fisik menjadi uang kas yang kembali ke perusahaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung CT sebelum dan sesudah implementasi SWIP 6 unit.</p>
  <h4>Poin bahasan</h4><p>Hubungan linear antara WIP dan waktu tempuh sangat mudah dipresentasikan.</p>
  <h4>Definisi &amp; notasi</h4><p>CT = WIP / TH; Modal bebas = (WIP_lama - WIP_baru) x Nilai_unit.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung CT lama dan CT baru pada TH = 20 unit/jam. (2) Hitung penurunan WIP dalam unit. (3) Kalikan dengan biaya bahan+proses per unit.</p>
  <h4>Contoh &amp; latihan</h4><p>Menurunkan WIP dari 100 unit menjadi 6 unit pada TH = 20 unit/jam memangkas CT dari 5,0 jam menjadi 0,3 jam (18 menit, -94%). Jika biaya per unit Rp 250 rb, modal bebas = 94 x Rp 250 rb = Rp 23,5 jt per sel. Latihan: bila pabrik punya 5 sel serupa, berapa total modal kerja bebas? (kunci: Rp 117,5 jt).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 9.</p>
  <h4>Keterkaitan</h4><p>Menguji Bab 6C dan Bab 7B. Sumber: Hopp &amp; Spearman (2008), Bab 7.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Teknologi Pendukung dan Sel Otomatis Ringan</h2></summary>
<p><em>Catatan:</em> Mengenal perangkat sederhana yang mempercepat aliran di dalam sel manufaktur.</p>
  <details>
  <summary><h3>A. Penggunaan Gravity Chute dan Flow Rack</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan gravitasi bumi untuk memindahkan komponen tanpa motor atau listrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjaga prinsip FIFO (First In First Out) secara alami di antara mesin.</p>
  <h4>Poin bahasan</h4><p>Pipa atau rel miring murah bebas perawatan dan langsung menunjukkan batas SWIP.</p>
  <h4>Definisi &amp; notasi</h4><p>Kapasitas chute = panjang_rel / panjang_part.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Pasang rel miring sudut 5-10 derajat dari mesin A ke mesin B. (2) Batasi kapasitas maksimal 2-3 unit. (3) Beri bantalan karet di ujung agar part tidak tergores.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika rel miring panjang 60 cm menampung poros diameter 15 cm, kapasitasnya otomatis terkunci di 4 unit (SWIP fisik otomatis tanpa software!). Latihan: bila 1 kotak berukuran 20 cm ditaruh pada flow rack panjang 120 cm, berapa maksimum kotak muat dalam 1 baris? (kunci: 6 kotak).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas konveyor bermotor skala besar (Buku 69).</p>
  <h4>Keterkaitan</h4><p>Otomasi biaya rendah (Karakuri/LCIA). Sumber: Groover (2022), Bab 10.</p>
  </details>
  <details>
  <summary><h3>B. Sensor Kehadiran dan Auto-Stop pada Mesin</h3></summary>
  <p><strong>Catatan:</strong> Memasang sensor limit sederhana agar mesin berhenti sendiri setelah selesai tanpa menunggu operator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membebaskan manusia dari peran 'penjaga tombol' sehingga dapat mengelola lebih banyak mesin.</p>
  <h4>Poin bahasan</h4><p>Konsep autonomation (Jidoka) memungkinkan 1 operator mengawal 4-5 mesin tenang.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio waktu aman = (waktu_jalan_mandiri / total_siklus) x 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Pasang sensor batas beban atau penyelesaian siklus. (2) Tambah lampu indikator atas mesin (Hijau = jalan, Kuning = selesai tunggu operator). (3) Latih operator berjalan menuju lampu kuning.</p>
  <h4>Contoh &amp; latihan</h4><p>Lampu indikator kuning memangkas waktu mesin diam menunggu operator dari rata-rata 15 detik menjadi 3 detik (-80% waktu hilang). Latihan: bila 1 mesin menjalankan 100 siklus/shift, berapa menit dihemat dari 12 detik per siklus? (kunci: 20 menit/shift).</p>
  <h4>Batas Cakupan</h4><p>Detail pengkabelan PLC dibahas pada bidang Mekatronika.</p>
  <h4>Keterkaitan</h4><p>Pilar penting peningkatan produktivitas sel. Sumber: Groover (2022), Bab 26.</p>
  </details>
  <details>
  <summary><h3>C. Preset Tooling dan Quick-Change Chuck</h3></summary>
  <p><strong>Catatan:</strong> Mempercepat pergantian pahat dan rahang cekam antar-varian part family.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur pemangkasan waktu setup internal saat berganti nomor part.</p>
  <h4>Poin bahasan</h4><p>Setelan dilakukan di meja luar saat mesin tetap memotong part sebelumnya.</p>
  <h4>Definisi &amp; notasi</h4><p>Hemat setup = S_internal_lama - S_internal_baru.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Gunakan zero-point fixture pada meja mesin. (2) Siapkan tool holder terukur di luar mesin. (3) Ganti 1 blok jig dalam &lt; 2 menit.</p>
  <h4>Contoh &amp; latihan</h4><p>Zero-point chuck Rp 25 jt memangkas waktu ganti model dari 22 menit menjadi 4 menit (hemat 18 menit/setup); pada 2 setup/hari x 250 hari = 150 jam kapasitas CNC pulih/tahun. Latihan: bila tarif mesin Rp 200 rb/jam, berapa nilai kapasitas tambahan per tahun? (kunci: Rp 30 jt/tahun, balik modal &lt; 10 bulan).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain detail pencekam hidrolik.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teknologi jig ke fleksibilitas sel. Sumber: Groover (2022), Bab 26.</p>
  </details>
  <details>
  <summary><h3>D. Cobot untuk Tugas Muat-Bongkar (Machine Tending)</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan robot kolaboratif untuk memasukkan part ke CNC saat beban terlalu berat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung peningkatan jam operasi tanpa menambah shift malam.</p>
  <h4>Poin bahasan</h4><p>Cobot sangat ideal untuk sel part logam berat (&gt; 5 kg) yang melelahkan manusia.</p>
  <h4>Definisi &amp; notasi</h4><p>Jam operasi tambahan = jam_shift_malam_tanpa_operator.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Susun 12-24 bahan baku pada baki input di samping cobot. (2) Program urutan ambil-masukkan-keluarkan. (3) Biarkan sel bekerja otomatis 2-4 jam tambahan pasca-shift.</p>
  <h4>Contoh &amp; latihan</h4><p>Menambah 3 jam operasi otomatis setelah shift selesai pada sel 20 unit/jam menghasilkan +60 unit/hari (+15.000 unit/tahun) tanpa biaya lembur operator. Latihan: bila nilai margin 1 unit Rp 10 rb, berapa tambahan laba kotor tahunan? (kunci: Rp 150 jt/tahun).</p>
  <h4>Batas Cakupan</h4><p>Pemrograman robot penuh berada pada rumpun Robotika.</p>
  <h4>Keterkaitan</h4><p>Jembatan menuju sel manufaktur semi-otomatis modern. Sumber: Groover (2022), Bab 8.</p>
  </details>
  <details>
  <summary><h3>E. Papan Visual Status Sel dan Metrik Harian</h3></summary>
  <p><strong>Catatan:</strong> Menampilkan output per jam, SWIP, changeover, dan masalah mutu langsung di mulut U-cell.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjadikan status sel terbaca dalam 5 detik oleh siapa pun yang lewat.</p>
  <h4>Poin bahasan</h4><p>Transparansi masalah mendorong bantuan cepat dari supervisor dan maintenance.</p>
  <h4>Definisi &amp; notasi</h4><p>Target papan: diperbarui 100% setiap pergantian jam.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Pasang papan tulis magnetik di mulut sel. (2) Cantumkan target vs aktual, status mutu, dan kotak masalah. (3) Lakukan rapat berdiri 5 menit di depan papan tiap pagi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pabrik yang menjalankan rapat pagi 5 menit di papan sel menaikkan rata-rata attainment output dari 84% menjadi 96% (+12 poin persen) dalam 60 hari. Latihan: jika 10 sel rutin mengisi papan tiap jam selama 8 jam/shift, berapa total entri visual per shift? (kunci: 80 entri).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 10.</p>
  <h4>Keterkaitan</h4><p>Membangun disiplin operasional mandiri di dalam sel. Sumber: Groover (2022), Bab 26.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Mengelola Permintaan Berubah di Dalam Sel</h2></summary>
<p><em>Catatan:</em> Menjaga efisiensi selular ketika volume naik-turun musiman atau muncul pesanan mendadak.</p>
  <details>
  <summary><h3>A. Sistem Pull Sederhana (Kanban Antara Sel dan Gudang)</h3></summary>
  <p><strong>Catatan:</strong> Mencegah sel memproduksi barang yang belum diminta pelanggan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung jumlah kartu kanban dasar yang diperlukan untuk mengikat sel ke stok jadi.</p>
  <h4>Poin bahasan</h4><p>Sel hanya memulai produksi ketika ada kartu/kotak kosong kembali dari hilir.</p>
  <h4>Definisi &amp; notasi</h4><p>N_kanban = (D x L x (1 + SF)) / Q_kontainer.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Ambil permintaan rata-rata D per hari dan lead time isi ulang L. (2) Tambahkan faktor pengaman SF (mis. 0,1-0,2). (3) Bagi dengan isi 1 kotak Q lalu bulatkan ke atas.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika D = 100 unit/hari, L = 0,5 hari, SF = 0,2, dan Q = 20 unit/kotak, maka N_kanban = (100 x 0,5 x 1,2) / 20 = 3 kartu (total maks stok 60 unit). Latihan: bila permintaan naik menjadi 160 unit/hari dengan parameter lain tetap, berapa kartu kanban dibutuhkan? (kunci: ceil(4,8) = 5 kartu).</p>
  <h4>Batas Cakupan</h4><p>Sistem Kanban pabrik penuh dibahas pada Buku 04.</p>
  <h4>Keterkaitan</h4><p>Mengikat sel manufaktur ke irama pelanggan. Sumber: Hopp &amp; Spearman (2008), Bab 10.</p>
  </details>
  <details>
  <summary><h3>B. Menambah dan Mengurangi Operator (Shojinka)</h3></summary>
  <p><strong>Catatan:</strong> Menyesuaikan jumlah pekerja secara luwes dari 1 ke 3 orang tanpa mengubah layout U-cell.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung output yang dihasilkan oleh tiap konfigurasi tenaga kerja.</p>
  <h4>Poin bahasan</h4><p>Konsep shojinka adalah ciri khas paling bernilai dari U-cell Jepang.</p>
  <h4>Definisi &amp; notasi</h4><p>Output = jumlah_operator x output_per_operator.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tetapkan urutan operasi seragam pada tiap tingkat pekerja (1, 2, 3 orang). (2) Pastikan seluruh operator menguasai semua mesin. (3) Pindahkan operator ke sel lain yang sibuk saat sel ini sepi.</p>
  <h4>Contoh &amp; latihan</h4><p>U-cell menghasilkan 20 unit/jam (1 org), 40 unit/jam (2 org), dan 60 unit/jam (3 org), sementara efisiensi per orang tetap konstan 20 unit/MH di seluruh kondisi. Latihan: bila permintaan hari ini hanya 25 unit/jam selama 8 jam (200 unit), berapa jam 2 operator cukup bekerja lalu dialihkan? (kunci: 200 / 40 = 5 jam).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas aturan ketenagakerjaan/kontrak HR.</p>
  <h4>Keterkaitan</h4><p>Mengubah tenaga kerja menjadi biaya fleksibel yang sehat. Sumber: Groover (2022), Bab 26.</p>
  </details>
  <details>
  <summary><h3>C. Menangani Pesanan Kilat (Expedite Order)</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan jalur cepat tanpa merusak jadwal seluruh sel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi biaya gangguan ganti model akibat pesanan mendadak.</p>
  <h4>Poin bahasan</h4><p>Satu pesanan kilat yang menyela tengah shift sering menghilangkan 30-45 menit output.</p>
  <h4>Definisi &amp; notasi</h4><p>Biaya sela = waktu_setup_ekstra x tarif_sel.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Pisahkan slot waktu khusus (buffer slot) di akhir hari untuk pesanan kecil mendesak. (2) Cek apakah pesanan benar-benar kritis pelanggan. (3) Hitung biaya sela sebelum menyetujui.</p>
  <h4>Contoh &amp; latihan</h4><p>Menolak 3 sela mendadak di tengah shift (dialihkan ke slot jam 15.00) menyelamatkan 90 menit waktu kerja produktif per minggu. Latihan: bila 1 sela menghabiskan 25 menit changeover dan laju sel 30 unit/jam, berapa unit output yang hilang tiap kali disela? (kunci: 12,5 unit).</p>
  <h4>Batas Cakupan</h4><p>Kebijakan harga pesanan kilat berada di tim penjualan.</p>
  <h4>Keterkaitan</h4><p>Melindungi kestabilan sel dari gangguan internal. Sumber: Hopp &amp; Spearman (2008), Bab 15.</p>
  </details>
  <details>
  <summary><h3>D. Menggabungkan Dua Sel Sepi (Flexing Sel)</h3></summary>
  <p><strong>Catatan:</strong> Mengoperasikan dua sel U yang bersebelahan dengan 1 operator saat pasar lesu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menempatkan mulut kedua U-cell saling berhadapan agar mudah diseberangi.</p>
  <h4>Poin bahasan</h4><p>Penempatan mulut sel berhadapan (double U) memudahkan berbagi operator antar-keluarga.</p>
  <h4>Definisi &amp; notasi</h4><p>Utilisasi gabungan = (beban_sel_A + beban_sel_B) / kapasitas_1_operator.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Letakkan dua U-cell berhadapan dipisahkan lorong 1,5 m. (2) Saat masing-masing sel hanya beban 40%, tugaskan 1 operator mengelola keduanya (utilisasi 80%). (3) Kembalikan ke 2 operator saat pesanan pulih.</p>
  <h4>Contoh &amp; latihan</h4><p>Menggabungkan Sel A (beban 4 jam/shift) dan Sel B (beban 3,5 jam/shift) ke 1 operator menghemat 1 orang penuh (Rp 6 jt/bulan = Rp 72 jt/tahun). Latihan: bila beban masing-masing sel naik menjadi 6 jam/shift, berapa minimum operator dibutuhkan? (kunci: ceil(12 / 8) = 2 operator).</p>
  <h4>Batas Cakupan</h4><p>Tata letak lorong utama pabrik dibahas di Buku 06.</p>
  <h4>Keterkaitan</h4><p>Keunggulan arsitektur sel berdampingan. Sumber: Groover (2022), Bab 15.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi Kapasitas Kuartalan Part Family</h3></summary>
  <p><strong>Catatan:</strong> Meninjau ulang apakah komposisi part family masih relevan setiap 3 bulan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengeluarkan produk usang dan memasukkan produk baru ke dalam sel yang tepat.</p>
  <h4>Poin bahasan</h4><p>Portofolio produk berubah; sel yang tidak dirawat akan perlahan kembali menjadi bengkel kacau.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio usang = (part tidak dipesan 6 bln / total part sel) x 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tarik data volume 90 hari terakhir tiap nomor part di sel. (2) Pindahkan part yang sudah jarang laku ke area servis. (3) Masukkan part baru berute serupa ke keluarga yang cocok.</p>
  <h4>Contoh &amp; latihan</h4><p>Audit kuartalan menemukan 4 dari 20 part (20%) sudah tidak aktif; memindahkan fixture mereka membuka 25% ruang rak sel untuk produk baru. Latihan: bila 30 part di sel ada 6 part tidak aktif, berapa persen rak yang terbebani barang mati? (kunci: 20%).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 11.</p>
  <h4>Keterkaitan</h4><p>Menjaga sel tetap ramping sepanjang tahun. Sumber: Groover (2022), Bab 15.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Kesalahan Umum dalam Pembentukan Sel</h2></summary>
<p><em>Catatan:</em> Mengenali 5 jebakan klasik yang membuat proyek sel manufaktur gagal memberi hasil.</p>
  <details>
  <summary><h3>A. Hanya Memindah Mesin Tanpa Mengubah Ukuran Batch</h3></summary>
  <p><strong>Catatan:</strong> Mengungkap alasan mengapa sel berbentuk U masih lambat jika tetap memakai lot 500 unit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan penurunan lead time hanya terjadi jika batch diperkecil ke one-piece flow.</p>
  <h4>Poin bahasan</h4><p>Sel fisik tanpa one-piece flow hanyalah bengkel fungsional yang diperkecil.</p>
  <h4>Definisi &amp; notasi</h4><p>Perbandingan CT = CT_batch_besar vs CT_one_piece.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hapus keranjang besar dari samping mesin. (2) Ganti dengan baki SWIP kecil kapasitas 1-3 unit. (3) Latih operator memindahkan tiap unit segera setelah selesai.</p>
  <h4>Contoh &amp; latihan</h4><p>Setelah memindah mesin ke bentuk U, lead time baru turun dari 6 hari ke 5 hari (-16,7%) karena batch masih 200 unit; begitu batch dipangkas ke 1-5 unit, lead time jatuh ke 4 jam (-93%). Latihan: jika LT turun dari 48 jam menjadi 4 jam, berapa rasio percepatannya? (kunci: 12x).</p>
  <h4>Batas Cakupan</h4><p>Kaitan erat dengan Bab 6.</p>
  <h4>Keterkaitan</h4><p>Kesalahan terbesar transformasi sel setengah hati. Sumber: Hopp &amp; Spearman (2008), Bab 10.</p>
  </details>
  <details>
  <summary><h3>B. Membentuk Sel Berdasarkan Nama Produk, Bukan Rute</h3></summary>
  <p><strong>Catatan:</strong> Menghindari pencampuran part yang tampak bernama mirip tetapi memakai mesin berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan pengelompokan selalu diverifikasi oleh matriks PFA/ROC.</p>
  <h4>Poin bahasan</h4><p>Dua bagian 'cover' bisa jadi satu dari plastik injeksi dan satu dari pelat baja tekuk.</p>
  <h4>Definisi &amp; notasi</h4><p>Tingkat tumpang tindih rute = (mesin bersama / total mesin unik) x 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Periksa daftar operasi tiap part sebelum memasukkannya ke keluarga sama. (2) Pastikan kesamaan mesin minimal &gt;= 70%. (3) Pisahkan bila rutenya jauh berbeda.</p>
  <h4>Contoh &amp; latihan</h4><p>Memisahkan cover plastik dari cover logam mencegah pemborosan 100% mesin yang tidak terpakai saat memproses salah satu bahan. Latihan: bila part X memakai 4 mesin dan 3 di antaranya juga dipakai part Y, berapa persen kesamaan rute terhadap X? (kunci: 75%).</p>
  <h4>Batas Cakupan</h4><p>Pengingat langsung disiplin Bab 2.</p>
  <h4>Keterkaitan</h4><p>Menghindari pembentukan 'sel palsu'. Sumber: Groover (2022), Bab 15.</p>
  </details>
  <details>
  <summary><h3>C. Membiarkan Tumpukan WIP di Luar Batas SWIP</h3></summary>
  <p><strong>Catatan:</strong> Menghapus kebiasaan operator menimbun 'cadangan rasa aman' di lantai sel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan penandaan kotak lantai jelas agar pelanggaran langsung terlihat.</p>
  <h4>Poin bahasan</h4><p>Tumpukan tak resmi menyembunyikan masalah mesin dan mengembalikan kekacauan lama.</p>
  <h4>Definisi &amp; notasi</h4><p>Selisih WIP = WIP_aktual - SWIP_target.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Cat garis batas SWIP di lantai/meja. (2) Lakukan pemeriksaan 1 menit tiap akhir shift. (3) Jika ada kelebihan, segera cari mesin mana yang macet.</p>
  <h4>Contoh &amp; latihan</h4><p>Menemukan 20 unit di luar SWIP 6 unit (kelebihan +233%) mengungkap mesin bor sedang melambat 30% sehingga segera diperbaiki sebelum terlambat. Latihan: jika SWIP target 5 unit dan terhitung 12 unit, berapa persen kelebihan WIP? (kunci: +140%).</p>
  <h4>Batas Cakupan</h4><p>Disiplin 5S dibahas di rumpun Lean.</p>
  <h4>Keterkaitan</h4><p>Menjaga ketegasan pengendalian visual harian. Sumber: Hopp &amp; Spearman (2008), Bab 10.</p>
  </details>
  <details>
  <summary><h3>D. Melupakan Pelatihan Silang (Cross-Training)</h3></summary>
  <p><strong>Catatan:</strong> Mencegah sel lumpuh ketika satu operator kunci tidak masuk kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur kesiapan skill matrix untuk seluruh mesin di dalam sel.</p>
  <h4>Poin bahasan</h4><p>Sel kecil ber-operator 2-3 orang sangat rentan terhadap absensi jika hanya satu orang menguasai CNC.</p>
  <h4>Definisi &amp; notasi</h4><p>Target kesiapan: minimal 2 operator mahir per mesin.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Pasang skill matrix di papan sel. (2) Rotasi tugas tiap 2 jam agar semua operator tetap tajam. (3) Pastikan operator baru didampingi hingga level 3.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sel 3 operator x 4 mesin (12 sel skill), menaikkan penguasaan dari 6/12 (50%) menjadi 10/12 (83,3%) membuat sel tetap beroperasi 100% meski 1 orang izin. Latihan: jika ada 16 pasangan operator-mesin dan 12 sudah mahir, berapa persen kesiapan tim? (kunci: 75%).</p>
  <h4>Batas Cakupan</h4><p>Pengelolaan pelatihan HR di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Kunci keberlanjutan manusia dalam selular. Sumber: Groover (2022), Bab 26.</p>
  </details>
  <details>
  <summary><h3>E. Mengabaikan Perawatan Preventif Mesin Tunggal Sel</h3></summary>
  <p><strong>Catatan:</strong> Menyadari bahwa satu mesin mogok di dalam sel langsung melumpuhkan seluruh keluarga produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun jadwal pemeliharaan otonom 5 menit harian bersama tim maintenance.</p>
  <h4>Poin bahasan</h4><p>Karena tidak ada redundansi di dalam sel, keandalan mesin adalah harga mati.</p>
  <h4>Definisi &amp; notasi</h4><p>Availability sel = (Jam_jalan / Jam_rencana) x 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Latih operator memeriksa oli, angin, dan suara mesin setiap pagi. (2) Jadwalkan servis preventif di luar jam sibuk. (3) Siapkan rencana alih produksi darurat ke sel lain.</p>
  <h4>Contoh &amp; latihan</h4><p>Menjaga availability 3 mesin sel di 98% memberi availability gabungan 94,1%; membiarkannya turun ke 90% menjatuhkan gabungan ke 72,9% (-21,2 poin persen!). Latihan: hitung availability gabungan 2 mesin seri ber-availability 96% (kunci: 92,2%).</p>
  <h4>Batas Cakupan</h4><p>Program RCM rinci merujuk ke rumpun Manajemen Perawatan.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 12. Melindungi hasil investasi sel dari downtime mahal. Sumber: Groover (2022), Bab 15.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Template Praktis Perancangan Sel</h2></summary>
<p><em>Catatan:</em> Menyediakan lima lembar kerja siap pakai untuk membentuk dan memantau sel baru.</p>
  <details>
  <summary><h3>A. Template 1: Matriks Part-Mesin (PFA)</h3></summary>
  <p><strong>Catatan:</strong> Format tabel 0/1 siap diurutkan menggunakan Rank Order Clustering.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mempermudah identifikasi blok diagonal part family dari data rute ERP.</p>
  <h4>Poin bahasan</h4><p>Satu lembar Excel bersih dapat memproses 30 part x 10 mesin dalam 15 menit.</p>
  <h4>Definisi &amp; notasi</h4><p>Kelengkapan = (rute terisi / total part) x 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Ekspor rute mesin dari BOM/ERP. (2) Isi angka 1 untuk setiap mesin yang dikunjungi. (3) Hitung bobot biner dan urutkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Matriks 20 part x 8 mesin (160 sel) rampung diisi dalam 20 menit dan langsung memunculkan 2 sel utama ber-GE 88%. Latihan: bila 18 dari 20 part sudah terpetakan rutenya, berapa persen kelengkapan data? (kunci: 90%).</p>
  <h4>Batas Cakupan</h4><p>Software klastering khusus tidak diperlukan untuk skala ini.</p>
  <h4>Keterkaitan</h4><p>Langkah awal standar proyek sel baru. Sumber: Groover (2022), Bab 15.</p>
  </details>
  <details>
  <summary><h3>B. Template 2: Diagram Manusia-Mesin</h3></summary>
  <p><strong>Catatan:</strong> Lembar skala waktu visual untuk merancang multi-machine handling.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan operator tidak kewalahan dan mesin tidak sering menunggu.</p>
  <h4>Poin bahasan</h4><p>Menampilkan waktu muat, jalan, otomatis, dan menganggur dalam satu kolom berdampingan.</p>
  <h4>Definisi &amp; notasi</h4><p>Utilisasi orang = T_aktif / T_siklus x 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Masukkan waktu amatan tiap elemen dalam detik. (2) Plot balok warna berbeda untuk manual vs otomatis. (3) Uji hingga sisa waktu seimbang.</p>
  <h4>Contoh &amp; latihan</h4><p>Lembar 3 mesin mengungkap jeda kosong 18 detik yang langsung diisi tugas deburring dan inspeksi gauge (utilisasi naik dari 62% ke 88%). Latihan: bila 1 siklus 100 detik berisi 78 detik tugas aktif dan 22 detik tunggu, berapa persen utilisasi operator? (kunci: 78%).</p>
  <h4>Batas Cakupan</h4><p>Tidak memerlukan perangkat lunak simulasi mahal.</p>
  <h4>Keterkaitan</h4><p>Dasar perhitungan Bab 5. Sumber: Groover (2022), Bab 14.</p>
  </details>
  <details>
  <summary><h3>C. Template 3: Peta Desain Tata Letak U-Cell</h3></summary>
  <p><strong>Catatan:</strong> Skema blok berskala termasuk pintu mesin, jarak servis belakang, dan titik rak luar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjamin kenyamanan gerak dalam sel dan akses pengisian material dari luar.</p>
  <h4>Poin bahasan</h4><p>Mencegah tabrakan fisik sebelum mesin dipindahkan.</p>
  <h4>Definisi &amp; notasi</h4><p>Efisiensi ruang = luas_tapak_mesin / total_luas_sel x 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Gambar skala 1:50 di kertas kotak/CAD. (2) Tandai bukaan pintu dan jarak servis 0,9 m. (3) Hitung panjang total jalan operator per siklus.</p>
  <h4>Contoh &amp; latihan</h4><p>Skema berskala mengonfirmasi total panjang jalur U-cell 18 m^2 menampung 4 mesin dengan lorong dalam 1,3 m yang lega. Latihan: jika tapak 4 mesin berjumlah 9 m^2 di dalam sel 18 m^2, berapa persen rasio tapak mesin? (kunci: 50%).</p>
  <h4>Batas Cakupan</h4><p>Gambar teknik bangunan listrik dibuat terpisah.</p>
  <h4>Keterkaitan</h4><p>Alat bantu sebelum uji mock-up kardus. Sumber: Groover (2022), Bab 15.</p>
  </details>
  <details>
  <summary><h3>D. Template 4: Kartu SWIP dan Audit Papan Sel</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan batas maksimum unit per titik serta cek harian kebersihan aliran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan disiplin one-piece flow tetap hidup pasca-peluncuran.</p>
  <h4>Poin bahasan</h4><p>Pengecekan visual 1 menit setiap pagi menjaga hasil proyek tidak kembali memburuk.</p>
  <h4>Definisi &amp; notasi</h4><p>Kepatuhan SWIP = (hari patuh / total hari kerja) x 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Cantumkan angka SWIP tiap mesin di kartu laminar. (2) Tempelkan di mulut sel. (3) Cek apakah fisik &lt;= angka kartu tiap jam.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam 22 hari kerja, kepatuhan SWIP tercatat 20 hari (90,9%) dengan hanya 2 kali kelebihan minor akibat uji coba produk baru. Latihan: bila 17 dari 20 hari kerja sesuai batas SWIP, berapa persen kepatuhan bulan tersebut? (kunci: 85%).</p>
  <h4>Batas Cakupan</h4><p>Menjaga keberlanjutan Bab 6.</p>
  <h4>Keterkaitan</h4><p>Instrumen sederhana supervisor lantai produksi. Sumber: Hopp &amp; Spearman (2008), Bab 10.</p>
  </details>
  <details>
  <summary><h3>E. Template 5: Checklist Kesiapan Go-Live Sel (10 Poin)</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi kelengkapan mesin, fixture, SWIP, SOP, skill matrix, dan keselamatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari start terburu-buru sebelum semua pendukung siap.</p>
  <h4>Poin bahasan</h4><p>Skor minimal 9/10 menjadi syarat wajib sebelum sel beroperasi penuh.</p>
  <h4>Definisi &amp; notasi</h4><p>Skor = (poin lulus / 10) x 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Periksa ketersediaan udara, listrik, dan gauge. (2) Pastikan minimal 2 operator terlatih. (3) Uji coba 10 siklus one-piece flow lancar.</p>
  <h4>Contoh &amp; latihan</h4><p>Sel yang lulus 10/10 (100%) langsung mencapai 90% target minggu pertama tanpa insiden K3. Latihan: jika baru 8 dari 10 item terpenuhi, berapa item sisa sebelum diizinkan go-live? (kunci: 2 item).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 13.</p>
  <h4>Keterkaitan</h4><p>Penjamin keberhasilan implementasi sel baru. Sumber: Groover (2022), Bab 15.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Kesiapan Manusia dan Budaya dalam Sel</h2></summary>
<p><em>Catatan:</em> Mengelola perubahan dari operator 'penjaga satu mesin' menjadi pekerja sel serba bisa.</p>
  <details>
  <summary><h3>A. Mengatasi Resistensi Perubahan Operator</h3></summary>
  <p><strong>Catatan:</strong> Melibatkan operator sejak tahap desain mock-up kardus agar muncul rasa memiliki.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bahwa sel mengurangi jalan jauh, angkat berat, dan membuat kerja lebih teratur.</p>
  <h4>Poin bahasan</h4><p>Perubahan yang dipaksakan dari kantor sering ditolak secara diam-diam di lantai pabrik.</p>
  <h4>Definisi &amp; notasi</h4><p>Tingkat keterlibatan = (operator ikut uji coba / total operator sel) x 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Ajak operator senior menguji layout kardus. (2) Dengarkan keluhan tinggi meja atau letak tombol. (3) Segera terapkan 2-3 saran mereka sebelum hari peluncuran.</p>
  <h4>Contoh &amp; latihan</h4><p>Melibatkan 6 dari 6 operator (100%) dalam simulasi mock-up menghasilkan adopsi penuh dalam 2 minggu tanpa keluhan berarti. Latihan: bila 4 dari 5 operator sudah ikut simulasi, berapa persen keterlibatan tim? (kunci: 80%).</p>
  <h4>Batas Cakupan</h4><p>Teori psikologi organisasi penuh di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Faktor penentu keberhasilan jangka panjang sel. Sumber: Heizer, Render, &amp; Munson (2020).</p>
  </details>
  <details>
  <summary><h3>B. Skema Insentif Tim Sel vs Individu</h3></summary>
  <p><strong>Catatan:</strong> Menghindari bonus individu per mesin yang justru memicu penimbunan WIP.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelaraskan insentif dengan output barang jadi baik seluruh sel.</p>
  <h4>Poin bahasan</h4><p>Bonus berdasarkan hitungan potongan 1 mesin mendorong operator menimbun stok di depan bottleneck.</p>
  <h4>Definisi &amp; notasi</h4><p>Output baik sel = unit lulus QC keluar dari mesin terakhir.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hapus pencatatan bonus berbasis output mesin tengah. (2) Ukur keberhasilan dari total unit baik keluar sel dan kepatuhan keselamatan. (3) Rayakan capaian target bersama.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengubah bonus ke output akhir sel langsung memangkas WIP antre sebesar 60% dalam 1 bulan dan menaikkan mutu FPY dari 94% ke 98,5%. Latihan: jika 1 tim sel 3 orang mendapat bonus Rp 300 rb per 1% kenaikan output di atas target 100%, berapa total bonus jika output mencapai 105%? (kunci: Rp 1,5 jt dibagi rata).</p>
  <h4>Batas Cakupan</h4><p>Kebijakan kompensasi HR tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Menghilangkan konflik tujuan di dalam sel. Sumber: Hopp &amp; Spearman (2008), Bab 11.</p>
  </details>
  <details>
  <summary><h3>C. Pelatihan Multi-Skill Bertahap (Level 1-4)</h3></summary>
  <p><strong>Catatan:</strong> Menaikkan kemampuan operator dari magang hingga mampu melatih orang lain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun jadwal rotasi terukur agar semua orang naik level tanpa mengorbankan output.</p>
  <h4>Poin bahasan</h4><p>Level 1: tahu dasar; Level 2: bisa dengan bantuan; Level 3: mandiri sesuai T_c; Level 4: mampu mengajar.</p>
  <h4>Definisi &amp; notasi</h4><p>Target sel stabil: &gt;= 80% operator mencapai Level 3+ di seluruh mesin sel.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tetapkan 1 mesin baru per bulan bagi setiap operator. (2) Beri jam latihan di akhir shift dengan dampingan Level 4. (3) Catat kenaikan di papan visual.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam 3 bulan, 3 operator sel 4 mesin menaikkan skor dari rata-rata 2,0 ke 3,5 (+75% penguasaan keterampilan). Latihan: bila 10 dari 12 kotak matriks telah mencapai Level 3+, berapa persen kesiapan multi-skill? (kunci: 83,3%).</p>
  <h4>Batas Cakupan</h4><p>Sertifikasi K3 khusus operator mesin dibahas di rumpun K3.</p>
  <h4>Keterkaitan</h4><p>Mendukung penuh fleksibilitas shojinka. Sumber: Groover (2022), Bab 26.</p>
  </details>
  <details>
  <summary><h3>D. Komunikasi Cepat dan Penyelesaian Masalah Harian</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan jarak dekat dalam U-cell untuk rapat 5 menit pemecahan masalah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah keluhan kecil harian menjadi daftar aksi cepat bertenggat 24 jam.</p>
  <h4>Poin bahasan</h4><p>Jarak 2 meter antar-operator memungkinkan informasi cacat berpindah dalam hitungan detik.</p>
  <h4>Definisi &amp; notasi</h4><p>Waktu tutup masalah = rata-rata jam dari temuan hingga selesai.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Catat hambatan di papan merah saat rapat pagi. (2) Tentukan penanggung jawab dan tenggat singkat. (3) Beri tanda hijau bila sudah tuntas.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari 20 hambatan kecil bulanan, 18 diselesaikan dalam &lt; 24 jam (90%), sehingga moral operator tetap tinggi. Latihan: bila 15 dari 20 temuan tuntas dalam 1 hari, berapa persen kecepatan respons tim? (kunci: 75%).</p>
  <h4>Batas Cakupan</h4><p>Metode Kaizen DMAIC penuh dibahas di Pengendalian Mutu.</p>
  <h4>Keterkaitan</h4><p>Menjaga budaya perbaikan berkelanjutan hidup. Sumber: Groover (2022), Bab 26.</p>
  </details>
  <details>
  <summary><h3>E. Mencegah Kelelahan dan Rotasi Tugas Dua Jam</h3></summary>
  <p><strong>Catatan:</strong> Menjaga kewaspadaan dan kenyamanan fisik saat bekerja berdiri di sel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merotasi posisi mesin tiap 2 jam agar beban otot merata.</p>
  <h4>Poin bahasan</h4><p>Pekerjaan monoton di satu mesin memicu kebosanan dan kesalahan inspeksi.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas siklus satu posisi tanpa rotasi: maks 2 jam.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Jadwalkan bel rotasi singkat tiap 2 jam (mis. jam 09.00, 11.00, 14.00). (2) Semua operator bergeser 1 posisi searah jarum jam. (3) Pantau keluhan lelah lewat survei ringan bulanan.</p>
  <h4>Contoh &amp; latihan</h4><p>Rotasi tiap 2 jam menurunkan keluhan pegal bahu operator sebesar 40% (dari 5 keluhan/bulan ke 3) serta menurunkan tingkat salah muat 30%. Latihan: dalam shift 8 jam efektif dengan rotasi tiap 2 jam, berapa kali rotasi terjadi dalam 1 shift (posisi awal + geser)? (kunci: 4 blok posisi, 3 kali geser).</p>
  <h4>Batas Cakupan</h4><p>Kajian ergonomi klinis dibahas di rumpun K3 &amp; Ergonomi.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 14. Menyatukan efisiensi mesin dengan kesejahteraan manusia. Sumber: Heizer, Render, &amp; Munson (2020).</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Sel Manufaktur pada Industri Modern</h2></summary>
<p><em>Catatan:</em> Menerapkan prinsip selular pada industri CNC, dirgantara, medis, dan perakitan hybrid.</p>
  <details>
  <summary><h3>A. Sel CNC Fleksibel (Machining Cell)</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan mesin bubut, frais 5-sumbu, dan pembersih part dalam satu sel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung peningkatan output ketika pembersihan dan deburring masuk ke sel.</p>
  <h4>Poin bahasan</h4><p>Banyak waktu tunggu pabrik terjadi saat part antre di ruang cuci atau meja deburring terpisah.</p>
  <h4>Definisi &amp; notasi</h4><p>Penghematan = jam_tunggu_deburring_dihapus.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Masukkan meja deburring dan tangki cuci ultrasonik kecil ke ujung U-cell. (2) Lakukan di sela waktu tunggu mesin CNC. (3) Kirim part siap rakit langsung keluar sel.</p>
  <h4>Contoh &amp; latihan</h4><p>Menyatukan deburring ke sel CNC memangkas total waktu tempuh komponen dari 3 hari menjadi 4 jam (-94,4%). Latihan: jika waktu potong CNC 10 menit dan deburring 3 menit dilakukan paralel saat mesin memotong unit berikut, berapa waktu siklus efektif? (kunci: tetap 10 menit/unit).</p>
  <h4>Batas Cakupan</h4><p>Pemrograman CAM 5-sumbu dibahas di Teknologi Pemesinan.</p>
  <h4>Keterkaitan</h4><p>Aplikasi paling umum di industri logam presisi. Sumber: Groover (2022), Bab 15.</p>
  </details>
  <details>
  <summary><h3>B. Sel Manufaktur Perangkat Medis dan Cleanroom</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan ukuran kompak sel untuk menghemat biaya ruang bersih (cleanroom).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung penghematan biaya HVAC ruang bersih dari pengurangan luas lantai.</p>
  <h4>Poin bahasan</h4><p>Setiap meter persegi cleanroom menelan biaya konstruksi dan listrik jauh lebih mahal dari lantai biasa.</p>
  <h4>Definisi &amp; notasi</h4><p>Hemat konstruksi = luas_hemat x biaya_cleanroom_per_m2.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Padatkan peralatan uji dan rakit dalam U-cell kompak. (2) Batasi stok SWIP seminimal mungkin agar udara bersih lancar. (3) Pisahkan kardus luar di luar batas cleanroom.</p>
  <h4>Contoh &amp; latihan</h4><p>Memadatkan lini rakit kateter dari 60 m^2 menjadi 35 m^2 di ruang bersih (hemat 25 m^2 @Rp 15 jt/m^2) menghemat biaya bangun Rp 375 jt. Latihan: bila penghematan listrik HVAC Rp 200 rb/m^2/bulan, berapa hemat listrik tahunan dari 25 m^2? (kunci: Rp 60 jt/tahun).</p>
  <h4>Batas Cakupan</h4><p>Standar validasi ISO 13485 berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Contoh nilai ekonomi tinggi sel kompak. Sumber: Groover (2022), Bab 15.</p>
  </details>
  <details>
  <summary><h3>C. Sel Manufaktur Dirgantara (High-Mix, Low-Volume)</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan sel virtual ketika part sangat beragam dan berukuran besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami konsep sel virtual tanpa harus memindah mesin besar secara fisik.</p>
  <h4>Poin bahasan</h4><p>Bila part berubah setiap minggu, pengelompokan virtual di jadwal ERP memberi sebagian manfaat sel tanpa relokasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Kepatuhan jadwal virtual = (lot selesai tepat waktu / total lot) x 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Dedikasikan beberapa mesin tertentu di sistem ERP hanya untuk 1 part family. (2) Kirim satu tim operator fokus ke grup mesin itu. (3) Pantau pengurangan waktu tunggu.</p>
  <h4>Contoh &amp; latihan</h4><p>Sel virtual untuk 12 nomor bracket pesawat menaikkan pengiriman tepat waktu (OTD) dari 72% ke 94% (+22 poin persen) tanpa biaya pindah mesin. Latihan: bila 47 dari 50 pesanan dikirim tepat waktu, berapa persen OTD? (kunci: 94%).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas standar AS9100.</p>
  <h4>Keterkaitan</h4><p>Alternatif cerdas bagi pabrik high-mix. Sumber: Groover (2022), Bab 15.</p>
  </details>
  <details>
  <summary><h3>D. Integrasi CMM Shop-Floor di Dekat Sel</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan inspeksi koordinat langsung di ujung sel agar umpan balik offset instan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung pengurangan waktu tunggu persetujuan sampel pertama (FAI).</p>
  <h4>Poin bahasan</h4><p>Mengantar sampel ke lab metrologi jauh membuang 30 menit jalan dan antre.</p>
  <h4>Definisi &amp; notasi</h4><p>TAT inspeksi = waktu_jalan + waktu_antre + waktu_ukur.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Letakkan gauge atau shop-floor CMM di mulut keluar sel. (2) Ukur fitur kritis tiap 10-20 unit. (3) Koreksi offset CNC segera bila tren mendekati 75% toleransi.</p>
  <h4>Contoh &amp; latihan</h4><p>Memangkas waktu tunggu hasil inspeksi dari 40 menit menjadi 8 menit (-80%) menghemat 2,1 jam henti mesin CNC per hari (4 setup/hari). Latihan: bila tarif mesin Rp 300 rb/jam, berapa nilai kapasitas pulih per bulan (22 hari)? (kunci: Rp 14,1 jt/bulan).</p>
  <h4>Batas Cakupan</h4><p>Kalibrasi dan ISO 10360 CMM dibahas penuh pada Buku 28.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan rumpun Sistem Produksi dengan Metrologi. Sumber: Groover (2022), Bab 22.</p>
  </details>
  <details>
  <summary><h3>E. Sel Hybrid: Kombinasi Otomasi dan Perakitan Manual</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan mesin CNC otomatis dengan perakitan akhir manual dalam satu aliran utuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghilangkan gudang antara (intermediate store) antara bagian pemesinan dan perakitan.</p>
  <h4>Poin bahasan</h4><p>Part yang baru selesai diproses langsung masuk meja rakit 2 meter di sebelahnya.</p>
  <h4>Definisi &amp; notasi</h4><p>Hemat penanganan = biaya simpan antara yang dihapus.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Samakan irama waktu siklus bagian mesin dan rakit. (2) Pasang rel pendek kapasitas 2-3 unit sebagai penghubung. (3) Uji coba bersama agar kedua tim berkomunikasi langsung.</p>
  <h4>Contoh &amp; latihan</h4><p>Menghapus gudang antara memangkas stok barang setengah jadi 600 unit (@Rp 150 rb = Rp 90 jt kas bebas) dan mempercepat pengiriman 2 hari lebih awal. Latihan: bila ruang gudang 40 m^2 ikut kosong dengan sewa Rp 75 rb/m^2/bulan, berapa penghematan ruang tahunan? (kunci: Rp 36 jt/tahun).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 15.</p>
  <h4>Keterkaitan</h4><p>Wujud tertinggi integrasi aliran pabrik. Sumber: Groover (2022), Bab 15 &amp; 19.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Mengukur Kinerja dan Audit Sel Berkelanjutan</h2></summary>
<p><em>Catatan:</em> Menetapkan 5 metrik rutin agar sel selalu beroperasi pada efisiensi puncaknya.</p>
  <details>
  <summary><h3>A. Dashboard 5 KPI Utama Sel Manufaktur</h3></summary>
  <p><strong>Catatan:</strong> Melacak Output, Lead Time, WIP, First Pass Yield, dan Space Utilization.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan angka bulanan terhadap baseline awal sebelum transformasi.</p>
  <h4>Poin bahasan</h4><p>Lima metrik sederhana ini sudah cukup memantau 95% kesehatan sel.</p>
  <h4>Definisi &amp; notasi</h4><p>Skor kinerja = (KPI tercapai / 5) x 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tampilkan kelima KPI pada 1 papan di mulut sel. (2) Gunakan warna Hijau (lulus target) dan Merah (di bawah target). (3) Bahas setiap item merah dalam rapat mingguan.</p>
  <h4>Contoh &amp; latihan</h4><p>Sel yang memenuhi 4 dari 5 target (skor 80%) hanya fokus memperbaiki 1 KPI merah (mis. FPY masih 96% vs target 98%). Latihan: jika 3 dari 5 KPI berwarna hijau, berapa persen pencapaian saat ini? (kunci: 60%).</p>
  <h4>Batas Cakupan</h4><p>Laporan keuangan pabrik penuh tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Penjaga disiplin performa sel jangka panjang. Sumber: Groover (2022), Bab 3.</p>
  </details>
  <details>
  <summary><h3>B. On-Time Delivery (OTD) Sel ke Pelanggan Internal</h3></summary>
  <p><strong>Catatan:</strong> Mengukur ketepatan sel mengirim pesanan sesuai tanggal yang diminta perakitan akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari penundaan berantai di hilir pabrik.</p>
  <h4>Poin bahasan</h4><p>Kecepatan rata-rata tidak cukup bila pengiriman sering meleset dari janji.</p>
  <h4>Definisi &amp; notasi</h4><p>OTD (%) = (pesanan tepat waktu / total pesanan) x 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Catat waktu selesai tiap kartu kanban/WO. (2) Bandingkan dengan batas waktu janji. (3) Cari penyebab keterlambatan (bahan kosong, mesin rusak, atau salah hitung kapasitas).</p>
  <h4>Contoh &amp; latihan</h4><p>Dari 50 pesanan internal minggu ini, 48 tiba tepat waktu sehingga OTD = 96% (lulus target &gt;= 95%). Latihan: bila 36 dari 40 pesanan tepat waktu, hitung persen OTD-nya (kunci: 90%).</p>
  <h4>Batas Cakupan</h4><p>Pengiriman eksternal ke konsumen dibahas di Buku 69.</p>
  <h4>Keterkaitan</h4><p>Bukti nyata keandalan sel bagi pelanggan berikutnya. Sumber: Heizer, Render, &amp; Munson (2020).</p>
  </details>
  <details>
  <summary><h3>C. Rasio Produktivitas Tenaga Kerja Sel (Unit/MH)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung peningkatan efisiensi manusia sejak sel terbentuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan output baik per jam kerja sebelum vs sesudah sel.</p>
  <h4>Poin bahasan</h4><p>Metrik ini menangkap efek pengurangan jalan kaki, multi-machine handling, dan pengurangan rework sekaligus.</p>
  <h4>Definisi &amp; notasi</h4><p>Produktivitas = Total_output_baik / Total_MH_sel.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Bagi jumlah unit baik mingguan dengan total jam kerja operator sel. (2) Bandingkan dengan baseline awal. (3) Targetkan kenaikan bertahap 15-40%.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebelum sel: 160 unit / 40 MH = 4,0 unit/MH; sesudah sel: 220 unit / 40 MH = 5,5 unit/MH (+37,5% kenaikan produktivitas). Latihan: bila output naik menjadi 240 unit pada jam kerja sama (40 MH), berapa persen kenaikannya dari awal 4,0 unit/MH? (kunci: +50%).</p>
  <h4>Batas Cakupan</h4><p>Tidak termasuk jam kerja manajer pabrik.</p>
  <h4>Keterkaitan</h4><p>Ukuran sukses utama bagi pimpinan operasi. Sumber: Groover (2022), Bab 3.</p>
  </details>
  <details>
  <summary><h3>D. Audit Kuartalan Kepatuhan Sel (5S, SWIP, Skill)</h3></summary>
  <p><strong>Catatan:</strong> Mencegah sel perlahan kembali berantakan seperti bengkel lama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan evaluasi 15 poin tiap 3 bulan dengan skor objektif.</p>
  <h4>Poin bahasan</h4><p>Tanpa audit rutin, kebiasaan lama seperti menimbun palet akan kembali dalam 6 bulan.</p>
  <h4>Definisi &amp; notasi</h4><p>Skor audit = (poin lulus / 15) x 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Kunjungi sel saat beroperasi normal (bukan saat sidak terjadwal). (2) Cek papan visual, batas SWIP, dan skill matrix. (3) Buat rencana perbaikan untuk skor &lt; 85%.</p>
  <h4>Contoh &amp; latihan</h4><p>Audit menemukan skor 14/15 (93,3%, kategori Sangat Baik) dengan 1 catatan minor label kotak baut pudar. Latihan: bila hanya 11 dari 15 item lulus, berapa persen skor dan berapa item wajib diperbaiki? (kunci: 73,3%, wajib perbaiki 4 item).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 16.</p>
  <h4>Keterkaitan</h4><p>Alat pengendalian kualitas sistem selular. Sumber: Groover (2022), Bab 26.</p>
  </details>
  <details>
  <summary><h3>E. Menghitung Biaya Total per Unit di Dalam Sel</h3></summary>
  <p><strong>Catatan:</strong> Menjumlahkan tenaga langsung, depresiasi alat, ruang, dan scrap menjadi biaya satuan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan efisiensi ekonomi akhir sel terhadap layout lama.</p>
  <h4>Poin bahasan</h4><p>Biaya satuan adalah bahasa akhir yang paling dipahami manajemen keuangan.</p>
  <h4>Definisi &amp; notasi</h4><p>Biaya_unit = (Tenaga + Ruang + Scrap + Overhead_sel) / Output.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung seluruh biaya bulanan sel. (2) Bagi dengan total output baik bulanan. (3) Bandingkan dengan angka sebelum transformasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada output 4.000 unit/bulan, total biaya turun dari Rp 160 jt (Rp 40.000/unit) menjadi Rp 128 jt (Rp 32.000/unit, hemat Rp 8.000/unit atau -20%). Latihan: berapa penghematan tahunan dari penurunan Rp 8.000/unit pada volume 48.000 unit/tahun? (kunci: Rp 384 jt/tahun).</p>
  <h4>Batas Cakupan</h4><p>Akuntansi biaya overhead korporat penuh tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Validasi finansial penuh proyek sel. Sumber: Groover (2022), Bab 3.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Studi Kasus Singkat Lintas Industri</h2></summary>
<p><em>Catatan:</em> Menunjukkan adaptasi konsep selular pada tiga tipe manufaktur berbeda.</p>
  <details>
  <summary><h3>A. Kasus 1: Pabrik Baut dan Pengencang (Logam)</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan proses cold heading, rolling ulir, dan inspeksi dalam sel U kompak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menekan waktu tempuh dari 5 hari menjadi 8 jam dengan 2 operator.</p>
  <h4>Poin bahasan</h4><p>Mengurangi risiko campuran lot antar-ukuran baut.</p>
  <h4>Definisi &amp; notasi</h4><p>Hemat LT = (LT_lama - LT_baru) / LT_lama x 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Kelompokkan baut M6-M12 ke satu keluarga. (2) Susun U-cell dengan rel transfer gravitasi. (3) Pasang kamera optik di ujung keluar.</p>
  <h4>Contoh &amp; latihan</h4><p>Lead time turun dari 120 jam menjadi 8 jam (-93,3%) dan tingkat komplain salah ukuran turun dari 4 kasus/tahun menjadi 0. Latihan: bila stok gudang turun dari 10 hari menjadi 3 hari konsumsi (@Rp 20 jt/hari), berapa modal kerja bebas? (kunci: Rp 140 jt).</p>
  <h4>Batas Cakupan</h4><p>Teknologi mesin cold heading berada di Pembentukan Logam.</p>
  <h4>Keterkaitan</h4><p>Bukti efisiensi pada industri komponen standar. Sumber: Groover (2022), Bab 15.</p>
  </details>
  <details>
  <summary><h3>B. Kasus 2: Pabrik Valve Industri (High-Mix)</h3></summary>
  <p><strong>Catatan:</strong> Membentuk 2 sel terpisah berdasarkan ukuran (valve kecil vs besar).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memangkas changeover karena tidak lagi berganti jig besar ke kecil setiap hari.</p>
  <h4>Poin bahasan</h4><p>Pemisahan ukuran menjaga keseragaman gaya angkat dan alat pencekam.</p>
  <h4>Definisi &amp; notasi</h4><p>Waktu setup turun dari 60 menit ke 15 menit.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Pisahkan part family ukuran DN15-DN50 dari DN80-DN150. (2) Dedikasikan 1 sel ringan untuk kecil dan 1 sel ber-hoist untuk besar. (3) Atur kanban terpisah.</p>
  <h4>Contoh &amp; latihan</h4><p>Waktu changeover harian turun 75% (dari 120 menit menjadi 30 menit), menambah 90 menit waktu potong CNC produktif tiap hari. Latihan: jika 1 bulan ada 22 hari kerja, berapa jam ekstra mesin diperoleh per bulan? (kunci: 33 jam/bulan).</p>
  <h4>Batas Cakupan</h4><p>Pengujian tekanan hidrostatik valve merujuk standar ASME.</p>
  <h4>Keterkaitan</h4><p>Contoh nyata penerapan PFA untuk memisahkan ukuran. Sumber: Groover (2022), Bab 15.</p>
  </details>
  <details>
  <summary><h3>C. Kasus 3: Bengkel Komponen Pneumatik (Perakitan)</h3></summary>
  <p><strong>Catatan:</strong> Mengubah meja perakitan massal menjadi 3 sel U berkapasitas fleksibel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyesuaikan jumlah pekerja dari 1 ke 3 orang per sel mengikuti naik-turun pesanan.</p>
  <h4>Poin bahasan</h4><p>Mengurangi kelelahan jalan kaki dan menyederhanakan penempatan O-ring/seal.</p>
  <h4>Definisi &amp; notasi</h4><p>Rentang output = 3x lipat dari 1 ke 3 operator.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Susun komponen sesuai urutan rakit dari kiri ke kanan di rak flow. (2) Terapkan pola Rabbit Chase saat pesanan ramai. (3) Kembalikan ke 1 operator saat sepi.</p>
  <h4>Contoh &amp; latihan</h4><p>Output per pekerja naik dari 14 unit/jam menjadi 20 unit/jam (+42,9%) sambil memangkas luas area rakit 30%. Latihan: jika 1 sel bekerja 3 operator @20 unit/jam selama 7,5 jam efektif, berapa output harian sel tersebut? (kunci: 450 unit/hari).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain silinder pneumatik.</p>
  <h4>Keterkaitan</h4><p>Penerapan shojinka di industri perakitan presisi. Sumber: Groover (2022), Bab 26.</p>
  </details>
  <details>
  <summary><h3>D. Kasus 4: Pabrik Furnitur Logam (Sheet Metal)</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan laser potong, tekuk press brake, dan las titik menjadi 1 sel rangka kursi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari tumpukan rangka besar di lorong pabrik.</p>
  <h4>Poin bahasan</h4><p>Komponen besar sangat boros ruang bila menumpuk sebagai WIP.</p>
  <h4>Definisi &amp; notasi</h4><p>Ruang WIP turun dari 150 m^2 ke 30 m^2 (-80%).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tempatkan press brake dekat output laser untuk part kecil. (2) Gunakan troli beroda 2-unit untuk langsung masuk bilik las. (3) Kirim rangka jadi ke ruang cat.</p>
  <h4>Contoh &amp; latihan</h4><p>Menyimpan maksimal 4 rangka WIP (vs 120 rangka sebelumnya) membebaskan 120 m^2 lantai pabrik bernilai Rp 12 jt/bulan. Latihan: berapa penghematan sewa ruang selama 1 tahun? (kunci: Rp 144 jt/tahun).</p>
  <h4>Batas Cakupan</h4><p>Parameter pemotongan laser dibahas di Teknologi Pemesinan.</p>
  <h4>Keterkaitan</h4><p>Bukti selular cocok juga untuk part berukuran sedang-besar. Sumber: Groover (2022), Bab 15.</p>
  </details>
  <details>
  <summary><h3>E. Kasus 5: Integrasi Tiga Buku (63, 64, dan 65)</h3></summary>
  <p><strong>Catatan:</strong> Merangkum bagaimana sel U (Buku 64) terhubung ke assembly line (63) dan EOQ/stok (65).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melihat aliran utuh dari gudang bahan baku -> sel -> perakitan -> stok jadi.</p>
  <h4>Poin bahasan</h4><p>Efisiensi maksimum hanya tercapai jika ketiga subsistem bergerak dalam satu irama.</p>
  <h4>Definisi &amp; notasi</h4><p>Penurunan total persediaan gabungan = stok bahan + WIP + barang jadi.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Gunakan EOQ/safety stock untuk pasokan bahan baku (Buku 65). (2) Olah part menjadi sub-komponen cepat di sel U (Buku 64). (3) Rakit produk akhir secara seimbang di assembly line (Buku 63).</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah pabrik komponen memangkas total persediaan gabungan dari Rp 1,2 M menjadi Rp 450 jt (-62,5%, bebas kas Rp 750 jt) setelah menyatukan ketiga pendekatan ini. Latihan: bila biaya modal tahunan 12%, berapa penghematan bunga modal per tahun dari kas Rp 750 jt? (kunci: Rp 90 jt/tahun).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 17.</p>
  <h4>Keterkaitan</h4><p>Jembatan utuh menuju Blueprint Buku 65. Sumber: Hopp &amp; Spearman (2008), Bab 2 &amp; 10.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Sintesis dan Transisi ke Buku 65 (Persediaan &amp; EOQ)</h2></summary>
<p><em>Catatan:</em> Menyatukan seluruh prinsip efisiensi selular serta membuka bab manajemen persediaan.</p>
  <details>
  <summary><h3>A. Lima Pilar Sel Manufaktur yang Tangguh</h3></summary>
  <p><strong>Catatan:</strong> Merangkum GT/PFA, tata letak U-cell, one-piece flow, multi-skill, dan visual control.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengaudit kekuatan dan kelemahan sel yang sedang berjalan.</p>
  <h4>Poin bahasan</h4><p>Kelima pilar saling menopang; kehilangan satu saja membuat efisiensi anjlok.</p>
  <h4>Definisi &amp; notasi</h4><p>Skor kematangan = (pilar berjalan / 5) x 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Pastikan part family benar (PFA). (2) Pastikan aliran one-piece dengan SWIP tetap. (3) Pastikan operator terlatih silang dan memantau papan harian.</p>
  <h4>Contoh &amp; latihan</h4><p>Sel yang kuat di tata letak U, SWIP, dan papan visual (3/5 = 60%) tetapi lemah di PFA dan multi-skill perlu fokus menuntaskan 2 pilar tersisa agar tahan guncangan. Latihan: bila 4 dari 5 pilar aktif penuh, berapa persen kematangan sel? (kunci: 80%).</p>
  <h4>Batas Cakupan</h4><p>Rangkuman akhir Buku 64.</p>
  <h4>Keterkaitan</h4><p>Menutup pokok bahasan utama sel manufaktur. Sumber: Groover (2022), Bab 15.</p>
  </details>
  <details>
  <summary><h3>B. Bagaimana Sel Memangkas Stok Pengaman (Safety Stock)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kaitan matematis antara penurunan lead time sel dan stok penyangga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan dampak langsung kecepatan sel terhadap rumus safety stock Buku 65.</p>
  <h4>Poin bahasan</h4><p>Lead time pendek dan stabil mengecilkan variabilitas permintaan selama waktu tunggu.</p>
  <h4>Definisi &amp; notasi</h4><p>SS ~ akar(Lead_Time) (bila parameter lain konstan).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Catat penurunan lead time sel (mis. dari 9 hari ke 1 hari). (2) Hitung akar rasio penurunan waktu tunggu (akar(1/9) = 1/3). (3) Terapkan angka baru pada Buku 65.</p>
  <h4>Contoh &amp; latihan</h4><p>Memangkas lead time dari 9 hari menjadi 1 hari menurunkan kebutuhan safety stock secara teoritis sebesar 66,7% (dari 300 unit menjadi 100 unit). Latihan: bila lead time turun dari 16 hari ke 4 hari, berapa faktor pengurangan safety stock menurut akar(L)? (kunci: 0,5x atau turun 50%).</p>
  <h4>Batas Cakupan</h4><p>Rumus lengkap safety stock Z-score dibahas di Buku 65.</p>
  <h4>Keterkaitan</h4><p>Transisi kuantitatif mulus menuju Buku 65. Sumber: Hopp &amp; Spearman (2008), Bab 2.</p>
  </details>
  <details>
  <summary><h3>C. Kapan Sel Menggunakan EOQ vs JIT</h3></summary>
  <p><strong>Catatan:</strong> Memilih strategi pengisian ulang bahan baku sesuai karakteristik pemasok.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengetahui bahwa sel tetap bisa memakai EOQ untuk komponen murah (baut/mur) dan JIT untuk komponen mahal.</p>
  <h4>Poin bahasan</h4><p>Kombinasi cerdas menjaga biaya pesan rendah tanpa menimbun kas pada material mahal.</p>
  <h4>Definisi &amp; notasi</h4><p>Porsi JIT/Kanban vs EOQ berdasarkan klasifikasi ABC (Buku 65).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Klasifikasikan bahan baku sel ke kelas A, B, C. (2) Terapkan JIT/kanban harian untuk kelas A (mahal). (3) Gunakan EOQ lot besar untuk kelas C (murah).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sel 50 SKU, 10 SKU Kelas A (75% nilai rupiah) memakai pasokan harian JIT, sedangkan 40 SKU Kelas B/C (25% nilai) memakai EOQ bulanan sehingga beban administrasi pembelian turun 60%. Latihan: bila 8 SKU mewakili 80% nilai total dari 40 SKU, berapa persen jumlah SKU yang masuk Kelas A? (kunci: 20%).</p>
  <h4>Batas Cakupan</h4><p>Detail analisis ABC dibahas lengkap di Buku 65.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan lantai produksi ke gudang. Sumber: Heizer, Render, &amp; Munson (2020).</p>
  </details>
  <details>
  <summary><h3>D. Latihan Komprehensif Penutup Buku 64</h3></summary>
  <p><strong>Catatan:</strong> Menguji kemampuan menghitung GE, N_m, CT Hukum Little, dan penghematan ruang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan penguasaan seluruh metrik kunci sel manufaktur.</p>
  <h4>Poin bahasan</h4><p>Satu evaluasi akhir ringkas sebelum pindah ke topik persediaan.</p>
  <h4>Definisi &amp; notasi</h4><p>GE = 0,5(eta_1 + eta_2); N_m = (l+w+t_m)/(l+w); CT = WIP/TH.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung GE untuk eta_1 = 0,84 dan eta_2 = 0,92. (2) Hitung N_m untuk l = 0,5, w = 0,1, t_m = 1,8 menit. (3) Hitung CT bila SWIP = 8 unit dan TH = 40 unit/jam.</p>
  <h4>Contoh &amp; latihan</h4><p>Hasil lengkap: GE = 0,88 (88%); N_m = 2,4 / 0,6 = 4 mesin; CT = 8 / 40 = 0,2 jam = 12 menit. Latihan: jika satu operator menghemat 150 m^2 ruang sewa Rp 60 rb/m^2/bln? (Mis. sel memangkas 25 m^2 @Rp 60 rb/m^2/bln), hitung penghematan per tahun (kunci: Rp 18 jt/tahun).</p>
  <h4>Batas Cakupan</h4><p>Soal persediaan EOQ dimulai di Buku 65.</p>
  <h4>Keterkaitan</h4><p>Validasi akhir kompetensi pembaca Buku 64. Sumber: Groover (2022), Bab 14-15.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Kesiapan Pembaca Sebelum Buku 65</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi 5 kompetensi inti sel manufaktur telah dikuasai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyaring kesiapan dalam mengelompokkan part family (PFA/ROC), mengukur GE, merancang U-cell, multi-machine handling, dan mengendalikan SWIP.</p>
  <h4>Poin bahasan</h4><p>Pembaca yang lulus 5/5 siap langsung memasuki dunia stok pengaman dan EOQ di Buku 65.</p>
  <h4>Definisi &amp; notasi</h4><p>Kesiapan = (kompetensi terpenuhi / 5) x 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Uji diri mengurutkan matriks ROC 4x4. (2) Uji diri menggambar diagram manusia-mesin. (3) Uji diri menghitung LT one-piece flow dan CT Hukum Little.</p>
  <h4>Contoh &amp; latihan</h4><p>Pembaca dengan skor 5/5 (100%) siap langsung memasuki Buku 65; bila 3/5 (60%), ulangi Bab 2, Bab 5, dan Bab 6. Latihan: bila 4 dari 5 kompetensi sudah tuntas, berapa persen kesiapan saat ini? (kunci: 80%).</p>
  <h4>Batas Cakupan</h4><p>Menutup seluruh rangkaian Blueprint Buku 64.</p>
  <h4>Keterkaitan</h4><p>Transisi resmi ke Blueprint Buku 65. Sumber: Hopp &amp; Spearman (2008), Bab 2.</p>
  </details>
</details>

<h2>Daftar Pustaka Utama</h2>
<ol>
  <li><strong>Groover, M. P. (2022).</strong> <em>Automation, Production Systems, and Computer-Integrated Manufacturing</em> (5th ed.). Hoboken, NJ: Pearson. ISBN <code>978-0-13-751857-9</code>. <a href="https://www.pearson.com/en-us/pearsonplus/p/9780137518579">https://www.pearson.com/en-us/pearsonplus/p/9780137518579</a></li>
  <li><strong>Hopp, W. J., &amp; Spearman, M. L. (2008).</strong> <em>Factory Physics</em> (3rd ed.). Long Grove, IL: Waveland Press. ISBN <code>978-1-57766-739-1</code>. <a href="https://globalacademicsupply.co.uk/book/9781577667391">https://globalacademicsupply.co.uk/book/9781577667391</a></li>
  <li><strong>Heizer, J., Render, B., &amp; Munson, C. (2020).</strong> <em>Operations Management: Sustainability and Supply Chain Management</em> (13th ed., Global Edition). Harlow: Pearson. ISBN <code>978-1-292-29503-9</code>. <a href="https://www.pearson.com/nl/en_NL/higher-education/subject-catalogue/decision-science/Heizer-Operations-management-sypply-chain-management-13e.html">https://www.pearson.com/nl/en_NL/higher-education/subject-catalogue/decision-science/Heizer-Operations-management-sypply-chain-management-13e.html</a></li>
</ol>