<h1>Simulasi CAE: Pengantar Analisis Elemen Hingga (FEA)</h1>

<h2>Daftar Bab Buku 23</h2>

<p><strong>Batas Cakupan:</strong> Konsep diskritisasi dan jenis elemen hingga; pembuatan mesh (ukuran, jenis, kualitas); kondisi batas dan pembebanan; analisis struktur statik (tegangan, perpindahan, faktor keamanan); pengecekan hasil dan validasi terhadap hitungan tangan; buku ini membahas prosedur FEA (mesh, kondisi batas, dan validasi) untuk mekanika struktur statik pengantar, sedangkan fisika modal dan mode shape dibahas di Buku 30-31 (Konstruksi dan Perancangan Mekanikal). TIDAK membahas fisika modal dan mode shape (Buku 30-31), sistem kontinu (Buku 32), analisis nonlinier mendalam, CFD mendalam, maupun optimasi topologi.</p>

<details>
<summary>Ringkasan Daftar Bab (Bab 1 sampai Bab 20)</summary>
<ul>
<li>Bab 1: Konsep Diskritisasi: Benda Nyata Menjadi Jaringan Elemen Hingga</li>
<li>Bab 2: Jenis Elemen Hingga: Balok, Cangkang, dan Padat Tetra serta Heksa</li>
<li>Bab 3: Pembuatan Mesh: Ukuran Elemen, Kepadatan Lokal, dan Kualitas Bentuk Elemen</li>
<li>Bab 4: Konvergensi Mesh dan Pemeriksaan Perubahan Hasil saat Mesh Diperhalus</li>
<li>Bab 5: Kondisi Batas Jepit, Tumpuan, dan Simetri pada Model Struktur Statik</li>
<li>Bab 6: Pembebanan Gaya, Tekanan, dan Momen pada Model Elemen Hingga</li>
<li>Bab 7: Analisis Statik: Tegangan von Mises, Perpindahan, dan Faktor Keamanan Hasil Simulasi</li>
<li>Bab 8: Pembacaan Peta Warna Tegangan dan Lokasi Konsentrasi pada Model</li>
<li>Bab 9: Pemeriksaan Reaksi Tumpuan terhadap Keseimbangan Gaya Luar</li>
<li>Bab 10: Validasi Hasil FEA terhadap Hitungan Tangan Balok dan Poros Sederhana</li>
<li>Bab 11: Kesalahan Kondisi Batas Terlalu Kaku dan Satuan yang Lazim Terjadi</li>
<li>Bab 12: Model Kontak Sederhana antar Dua Komponen Tingkat Pengantar</li>
<li>Bab 13: Laporan Simulasi: Asumsi, Mesh, Beban, dan Batas Keberlakuan Hasilnya</li>
<li>Bab 14: Hubungan FEA dengan Analisis Modal Buku 30 dan 31 sebagai Alat Pembanding</li>
<li>Bab 15: Studi Penutup: Simulasi Statik Braket Berlubang dan Poros Bertumpu Dua</li>
<li>Bab 16: Persiapan Geometri: Menghapus Fitur Kecil yang Menyulitkan Mesh</li>
<li>Bab 17: Pemilihan Solver dan Satuan yang Konsisten dalam Satu Studi Simulasi</li>
<li>Bab 18: Simulasi pada Rakitan Kecil dan Kontak Baut Sekilas Penerapan</li>
<li>Bab 19: Analisis Termal Statik Sederhana pada Model Elemen Hingga Sekilas</li>
<li>Bab 20: Latihan Mengubah Satu Kondisi Batas dan Membaca Perubahan Tegangannya</li>
</ul>
</details>

<details>
<summary><h2>Bab 1: Konsep Diskritisasi: Benda Nyata Menjadi Jaringan Elemen Hingga</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas cara mengubah geometri benda menjadi model elemen hingga dan menilai jaringan awalnya.</p>

<details><summary><h3>A. Diskritisasi Geometri dan Domain Analisis</h3></summary>
<p><strong>Catatan:</strong> Geometri perlu disederhanakan tanpa menghilangkan fitur yang memengaruhi respons.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan domain dan idealisasi yang sesuai sebelum membuat mesh.</p>
<h4>Poin bahasan</h4><p>domain kontinu; penyederhanaan geometri; simetri; fitur kritis</p>
<h4>Definisi &amp; notasi</h4><p>Domain analisis Ω adalah wilayah benda yang dimodelkan; panjang dinyatakan dalam m dan luas dalam m².</p>
<h4>Rumus &amp; prosedur</h4><p>Ω = gabungan domain elemen. Langkah: 1) tetapkan tujuan; 2) pilih fitur yang dipertahankan; 3) periksa satuan dan simetri.</p>
<h4>Contoh &amp; latihan</h4><p>Pelat 0,20 m × 0,10 m dapat dimodelkan sebagai Ω seluas 0,020 m²; latihan: tentukan fitur penting pada pelat berlubang.</p>
<h4>Batas Cakupan</h4><p>Fokus pada idealisasi geometri, bukan pemodelan CAD rinci Buku 22 atau analisis nonlinier.</p>
<h4>Keterkaitan</h4><p>Domain terpilih menjadi dasar pemilihan elemen pada subbab B.</p>
<h4>Kesalahan umum</h4><p>Menghapus takikan atau lubang yang menentukan konsentrasi tegangan dapat mengubah hasil.</p>
<p><strong>Sumber:</strong> Kurowski (2022); FreeCAD Documentation (2026).</p>
</details>

<details><summary><h3>B. Elemen, Simpul, dan Derajat Kebebasan</h3></summary>
<p><strong>Catatan:</strong> Elemen menyusun domain, sedangkan simpul menghubungkan elemen dan menyimpan variabel medan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali struktur dasar jaringan dan variabel yang dihitung.</p>
<h4>Poin bahasan</h4><p>elemen garis, bidang, dan ruang; simpul; derajat kebebasan; konektivitas</p>
<h4>Definisi &amp; notasi</h4><p>Simpul i memiliki perpindahan uᵢ dalam m; pada model struktur 2D, umumnya ada dua derajat kebebasan translasi per simpul.</p>
<h4>Rumus &amp; prosedur</h4><p>n<sub>DOF</sub> = n<sub>simpul</sub> × DOF per simpul. Langkah: 1) pilih dimensi model; 2) pilih tipe elemen; 3) periksa konektivitas.</p>
<h4>Contoh &amp; latihan</h4><p>Jaringan 2D dengan 4 simpul dan 2 translasi per simpul memiliki 8 DOF; latihan: hitung DOF untuk 6 simpul.</p>
<h4>Batas Cakupan</h4><p>Hanya membahas elemen dasar, bukan teori elemen khusus atau dinamika lanjut Buku 30-31.</p>
<h4>Keterkaitan</h4><p>Jenis elemen menentukan interpolasi yang dibahas pada subbab C.</p>
<h4>Kesalahan umum</h4><p>Konektivitas yang salah dapat membuat elemen terputus atau terhubung keliru.</p>
<p><strong>Sumber:</strong> Logan (2017); Cook et al. (2001).</p>
</details>

<details><summary><h3>C. Interpolasi dan Fungsi Bentuk</h3></summary>
<p><strong>Catatan:</strong> Fungsi bentuk memperkirakan variasi medan di antara simpul elemen.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami hubungan nilai simpul dengan medan di dalam elemen.</p>
<h4>Poin bahasan</h4><p>interpolasi; fungsi bentuk; kompatibilitas; orde elemen</p>
<h4>Definisi &amp; notasi</h4><p>Untuk elemen garis dua simpul, N₁ dan N₂ adalah fungsi bentuk tak berdimensi; u adalah perpindahan dalam m.</p>
<h4>Rumus &amp; prosedur</h4><p>u(x) = N₁u₁ + N₂u₂, dengan N₁ = 1 − x/L dan N₂ = x/L. Langkah: 1) tentukan koordinat lokal; 2) hitung N; 3) interpolasikan u.</p>
<h4>Contoh &amp; latihan</h4><p>Jika L = 2 m, x = 1 m, u₁ = 0 m dan u₂ = 0,004 m, maka u = 0,002 m; latihan: hitung u pada x = 0,5 m.</p>
<h4>Batas Cakupan</h4><p>Contoh memakai interpolasi linear, bukan formulasi elemen lanjut Buku 32 atau CFD.</p>
<h4>Keterkaitan</h4><p>Interpolasi memengaruhi akurasi elemen dan pilihan orde mesh pada subbab D.</p>
<h4>Kesalahan umum</h4><p>Menggunakan koordinat atau satuan yang tidak konsisten menghasilkan interpolasi keliru.</p>
<p><strong>Sumber:</strong> Logan (2017); Cook et al. (2001).</p>
</details>

<details><summary><h3>D. Ukuran dan Kepadatan Mesh</h3></summary>
<p><strong>Catatan:</strong> Ukuran elemen dipilih menurut geometri, variasi medan, dan ketelitian yang diperlukan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan kepadatan mesh awal secara terarah.</p>
<h4>Poin bahasan</h4><p>ukuran elemen; gradien medan; zona kritis; biaya komputasi</p>
<h4>Definisi &amp; notasi</h4><p>h menyatakan ukuran karakteristik elemen dalam m; elemen lebih kecil meningkatkan jumlah DOF dan kebutuhan komputasi.</p>
<h4>Rumus &amp; prosedur</h4><p>N ≈ L/h untuk pembagian seragam satu dimensi. Langkah: 1) tetapkan h awal; 2) rapatkan mesh di zona kritis; 3) tinjau jumlah elemen.</p>
<h4>Contoh &amp; latihan</h4><p>Batang 1 m dengan h = 0,1 m memiliki kira-kira 10 elemen; latihan: perkirakan jumlah elemen jika h = 0,05 m.</p>
<h4>Batas Cakupan</h4><p>Penentuan ini bersifat awal, bukan bukti konvergensi atau prosedur optimasi otomatis.</p>
<h4>Keterkaitan</h4><p>Kepadatan awal perlu diperiksa melalui ukuran kualitas pada subbab E.</p>
<h4>Kesalahan umum</h4><p>Memperhalus seluruh model tanpa alasan dapat menambah biaya tanpa meningkatkan akurasi berarti.</p>
<p><strong>Sumber:</strong> NAFEMS (2024); Kurowski (2022).</p>
</details>

<details><summary><h3>E. Kualitas dan Pemeriksaan Mesh</h3></summary>
<p><strong>Catatan:</strong> Pemeriksaan kualitas membantu menemukan elemen yang berpotensi mengganggu perhitungan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menilai keteraturan dan kesesuaian elemen sebelum analisis.</p>
<h4>Poin bahasan</h4><p>distorsi; aspek rasio; sudut elemen; konektivitas</p>
<h4>Definisi &amp; notasi</h4><p>Aspek rasio AR adalah perbandingan panjang karakteristik terbesar terhadap terkecil dan tak berdimensi; batas penerimaan bergantung pada tipe elemen dan solver.</p>
<h4>Rumus &amp; prosedur</h4><p>AR = l<sub>maks</sub>/l<sub>min</sub>. Langkah: 1) jalankan pemeriksa mesh; 2) lokalisasi elemen buruk; 3) perbaiki geometri atau mesh.</p>
<h4>Contoh &amp; latihan</h4><p>Elemen dengan sisi 0,02 m dan 0,01 m memiliki AR = 2; latihan: hitung AR untuk sisi 0,03 m dan 0,01 m.</p>
<h4>Batas Cakupan</h4><p>Pemeriksaan ini bukan validasi model menyeluruh menurut ASME V&amp;V 10.</p>
<h4>Keterkaitan</h4><p>Mesh yang lolos pemeriksaan awal digunakan dalam studi konvergensi subbab F.</p>
<h4>Kesalahan umum</h4><p>Menganggap satu nilai AR menjamin akurasi mengabaikan jenis elemen dan kondisi analisis.</p>
<p><strong>Sumber:</strong> FreeCAD Documentation (2026); ASME V&amp;V 10 (2019).</p>
</details>

<details><summary><h3>F. Konvergensi Mesh</h3></summary>
<p><strong>Catatan:</strong> Studi konvergensi menilai apakah besaran hasil yang dipilih berubah semakin kecil ketika mesh diperhalus. Stabilitas satu hasil tidak otomatis menjamin semua hasil atau model sudah benar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menilai sensitivitas hasil terhadap ukuran elemen dan mendukung pemilihan mesh yang memadai untuk tujuan analisis.</p>
<h4>Poin bahasan</h4><p>Besaran yang dipantau, pemurnian mesh bertahap, perubahan relatif, toleransi, serta konsistensi kondisi batas dan metode ekstraksi hasil.</p>
<h4>Definisi &amp; notasi</h4><p>R adalah besaran hasil, misalnya perpindahan dalam mm. ε adalah perubahan relatif tanpa satuan. Dalam metode elemen hingga, perpindahan dihitung pada derajat kebebasan dan diinterpolasi di dalam elemen. Karena itu, solusi perpindahan bersifat diskrit dan dapat berubah saat mesh mengubah representasi geometri serta medan perpindahan.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk dua mesh berurutan, ε = |R₂ − R₁|/|R₂| × 100%, dengan R₂ hasil mesh yang lebih halus. Pantau besaran yang sama, pada lokasi dan arah yang sama, lalu bandingkan perubahan dengan toleransi proyek. Ulangi pemurnian bila perubahan masih berarti.</p>
<h4>Contoh &amp; latihan</h4><p>Perpindahan ujung kantilever baja berubah dari 0,42 mm pada mesh kasar menjadi 0,43 mm pada mesh halus. ε = |0,43 − 0,42|/0,43 × 100% ≈ 2,33%. Nilai ini menunjukkan perubahan antarkedua mesh, bukan bukti tunggal bahwa solusi sudah konvergen. Latihan: tentukan perubahan relatif bila hasil mesh berikutnya 0,435 mm.</p>
<h4>Batas Cakupan</h4><p>Konvergensi perpindahan tidak otomatis membuktikan konvergensi tegangan, ketepatan kondisi batas, atau validitas model. Singularitas dan perilaku nonlinier memerlukan penilaian tersendiri.</p>
<h4>Keterkaitan</h4><p>Gunakan hasil studi untuk memutuskan apakah mesh perlu diperhalus lagi sebelum hasil dilaporkan pada subbab G.</p>
<h4>Kesalahan umum</h4><p>Membandingkan lokasi atau komponen berbeda, hanya memakai satu mesh, atau menyebut hasil konvergen tanpa memeriksa tren beberapa tingkat pemurnian.</p>
<p><strong>Sumber:</strong> ASME V&amp;V 10 (2019), bagian verifikasi solusi; NAFEMS (2024), panduan verifikasi dan konvergensi.</p>
</details>

<details><summary><h3>G. Alur Praktis Pembuatan Mesh</h3></summary>
<p><strong>Catatan:</strong> Alur ringkas membantu menjaga konsistensi dari geometri hingga mesh siap dianalisis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun urutan kerja yang dapat diperiksa ulang.</p>
<h4>Poin bahasan</h4><p>impor geometri; pembersihan fitur; pengaturan mesh; pemeriksaan dan dokumentasi</p>
<h4>Definisi &amp; notasi</h4><p>V<sub>Ω</sub> adalah volume domain dalam m³; n<sub>e</sub> menyatakan jumlah elemen, tanpa satuan.</p>
<h4>Rumus &amp; prosedur</h4><p>V<sub>Ω</sub> ≈ ΣV<sub>e</sub>. Langkah: 1) siapkan geometri dan satuan; 2) buat lalu periksa mesh; 3) simpan pengaturan serta jumlah elemen.</p>
<h4>Contoh &amp; latihan</h4><p>Balok 0,10 m × 0,02 m × 0,01 m memiliki V<sub>Ω</sub> = 2 × 10⁻⁵ m³; latihan: catat tiga pemeriksaan sebelum analisis.</p>
<h4>Batas Cakupan</h4><p>Alur mencakup persiapan mesh, bukan penerapan beban, interpretasi hasil Buku 23 lanjutan, atau CFD.</p>
<h4>Keterkaitan</h4><p>Alur ini merangkum subbab A-F dan menyiapkan model untuk bab analisis berikutnya.</p>
<h4>Kesalahan umum</h4><p>Tidak mencatat satuan, versi mesh, dan pengaturan membuat hasil sulit direproduksi.</p>
<p><strong>Sumber:</strong> FreeCAD Documentation (2026); Dassault Systemes (2025).</p>
</details>
</details>

<details>
<summary><h2>Bab 2: Jenis Elemen Hingga: Balok, Cangkang, dan Padat Tetra serta Heksa</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan fungsi, asumsi, dan pemilihan elemen untuk model struktur dasar.</p>
<details><summary><h3>A. Elemen Balok</h3></summary>
<p><strong>Catatan:</strong> Elemen balok mewakili anggota ramping dengan respons sepanjang garis sumbu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami penggunaan elemen balok untuk analisis lentur dan aksial.</p>
<h4>Poin bahasan</h4><p>Garis sumbu dan penampang; derajat kebebasan; kekakuan lentur; kondisi batas</p>
<h4>Definisi &amp; notasi</h4><p>Elemen balok merangkum geometri penampang dalam properti luas A dan momen inersia I. Satuan umum: A dalam m², I dalam m⁴, E dalam Pa.</p>
<h4>Rumus &amp; prosedur</h4><p>σ = Mc/I. Langkah: 1) tetapkan sumbu dan penampang; 2) beri material serta tumpuan; 3) hitung tegangan dan periksa deformasi.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk M = 200 N·m, c = 0,01 m, dan I = 2×10⁻⁸ m⁴, σ = 100 MPa. Latihan: hitung σ jika M menjadi 300 N·m.</p>
<h4>Batas Cakupan</h4><p>Geometri balok dibahas pada tingkat idealisasi, bukan pemodelan CAD rinci Buku 22 atau analisis nonlinier.</p>
<h4>Keterkaitan</h4><p>Hasil balok dapat dibandingkan dengan model padat pada subbab C dan D.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan orientasi penampang dapat menghasilkan arah lentur yang keliru.</p>
<p><strong>Sumber:</strong> Logan (2017), <em>A First Course in the Finite Element Method</em>, 6th ed.</p>
</details>
<details><summary><h3>B. Elemen Cangkang</h3></summary>
<p><strong>Catatan:</strong> Elemen cangkang sesuai untuk struktur tipis yang menerima beban membran dan lentur.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan kapan elemen cangkang lebih efisien daripada elemen padat.</p>
<h4>Poin bahasan</h4><p>Permukaan acuan; ketebalan; respons membran; respons lentur</p>
<h4>Definisi &amp; notasi</h4><p>Cangkang memodelkan permukaan tengah dengan ketebalan t. Satuan t adalah m, tegangan σ dalam Pa, dan perpindahan u dalam m.</p>
<h4>Rumus &amp; prosedur</h4><p>σ = N/t, dengan N gaya membran per satuan panjang. Langkah: 1) siapkan permukaan; 2) tetapkan t dan arah normal; 3) terapkan beban lalu tinjau tegangan serta deformasi.</p>
<h4>Contoh &amp; latihan</h4><p>Jika N = 20 kN/m dan t = 0,002 m, σ = 10 MPa. Latihan: hitung σ untuk N = 30 kN/m dengan ketebalan sama.</p>
<h4>Batas Cakupan</h4><p>Formulasi cangkang dasar dibahas tanpa tekuk lanjut, kontak, atau perilaku material nonlinier.</p>
<h4>Keterkaitan</h4><p>Pemilihan cangkang dibanding padat terkait rasio ketebalan terhadap dimensi pada subbab C dan D.</p>
<h4>Kesalahan umum</h4><p>Ketebalan atau arah normal yang salah dapat mengubah kekakuan dan tanda hasil.</p>
<p><strong>Sumber:</strong> Cook et al. (2001), <em>Concepts and Applications of Finite Element Analysis</em>, 4th ed.</p>
</details>
<details><summary><h3>C. Elemen Padat Tetra</h3></summary>
<p><strong>Catatan:</strong> Elemen tetra memudahkan pembentukan jaring pada geometri tiga dimensi yang rumit.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami kekuatan dan keterbatasan elemen tetra dalam analisis padat.</p>
<h4>Poin bahasan</h4><p>Diskretisasi volume; simpul dan interpolasi; kualitas elemen; pemadatan jaring</p>
<h4>Definisi &amp; notasi</h4><p>Tetra adalah elemen volume dengan empat atau lebih simpul, bergantung pada orde interpolasi. Koordinat dan panjang dinyatakan dalam m, sedangkan perpindahan dalam m.</p>
<h4>Rumus &amp; prosedur</h4><p>K = ∫<sub>V</sub> BᵀDB dV. Langkah: 1) bersihkan geometri; 2) buat jaring tetra dan periksa kualitas; 3) uji konvergensi hasil.</p>
<h4>Contoh &amp; latihan</h4><p>Tetra linear dengan rusuk 0,01 m memiliki volume 1,18×10⁻⁷ m³. Latihan: tentukan apakah ukuran itu memadai untuk fitur setebal 0,02 m.</p>
<h4>Batas Cakupan</h4><p>Pemodelan dibatasi pada elastisitas linear; persiapan geometri rinci dirujuk ke Buku 22 dan nonlinier tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Bandingkan kerapatan jaring tetra dengan heksa pada subbab D.</p>
<h4>Kesalahan umum</h4><p>Jaring tetra linear yang terlalu kasar dapat membuat respons lentur kurang akurat.</p>
<p><strong>Sumber:</strong> FreeCAD Documentation (2026), <em>FEM Geometry Preparation and Meshing (CalculiX/Gmsh)</em>.</p>
</details>
<details><summary><h3>D. Elemen Padat Heksa</h3></summary>
<p><strong>Catatan:</strong> Elemen heksa dapat memberi hasil efisien pada geometri yang memungkinkan pemetaan jaring teratur.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali penggunaan elemen heksa dan syarat kualitas jaringnya.</p>
<h4>Poin bahasan</h4><p>Elemen enam sisi; interpolasi; distorsi; pemetaan jaring</p>
<h4>Definisi &amp; notasi</h4><p>Heksa adalah elemen volume bersisi enam, umumnya memiliki delapan simpul pada orde pertama. Regangan ε tak berdimensi dan tegangan σ bersatuan Pa.</p>
<h4>Rumus &amp; prosedur</h4><p>ε = Bu. Langkah: 1) pilih arah pembagian jaring; 2) periksa distorsi dan aspek; 3) bandingkan hasil saat jaring diperhalus.</p>
<h4>Contoh &amp; latihan</h4><p>Balok 0,1 m × 0,02 m × 0,02 m dibagi menjadi 10 × 2 × 2 elemen heksa, sehingga ukuran nominal tiap elemen 0,01 m. Latihan: usulkan pembagian dua kali lebih halus.</p>
<h4>Batas Cakupan</h4><p>Heksa dibahas untuk struktur elastis linear, bukan aliran fluida Buku 32 atau analisis nonlinier.</p>
<h4>Keterkaitan</h4><p>Subbab E merangkum pemilihan heksa atau tetra dan verifikasi jaring.</p>
<h4>Kesalahan umum</h4><p>Elemen heksa yang sangat terdistorsi dapat menurunkan keandalan hasil.</p>
<p><strong>Sumber:</strong> Kurowski (2022), <em>Finite Element Analysis for Design Engineers</em>, 3rd ed.</p>
</details>
<details><summary><h3>E. Pemilihan Elemen dan Konvergensi</h3></summary>
<p><strong>Catatan:</strong> Pilihan elemen harus sesuai geometri, ketebalan, jenis beban, dan besaran yang dievaluasi. Periksa konvergensi sebelum memakai hasil tegangan untuk keputusan desain.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan pemeriksaan praktis untuk memilih elemen dan menilai kecukupan jaring melalui perubahan keluaran saat jaring diperhalus.</p>
<h4>Poin bahasan</h4><p>Idealisasi geometri, rasio ketebalan terhadap bentang, bentuk elemen, kualitas jaring, kondisi batas, dan konvergensi tegangan.</p>
<h4>Definisi &amp; notasi</h4><p>Konvergensi jaring terjadi bila perubahan besaran Q mengecil ketika ukuran elemen h dikurangi. Untuk lentur pelat tipis, tegangan permukaan dapat lebih peka terhadap formulasi elemen daripada perpindahan.</p>
<h4>Rumus &amp; prosedur</h4><p>ΔQ% = |Q₂ − Q₁|/|Q₂| × 100%. Pilih lokasi atau keluaran yang sama, bandingkan setidaknya dua jaring berturutan, lalu nilai perubahan terhadap toleransi proyek. Pastikan mutu elemen dan kondisi tumpuan tetap sebanding.</p>
<h4>Contoh &amp; latihan</h4><p>Pada pelat tipis yang mengalami lentur, elemen cangkang 4-simpul memberi σ = 84,5 MPa, sedangkan jaring tetra padat kasar memberi 72,1 MPa. Selisih relatif terhadap hasil cangkang sekitar 14,7%. Ini menunjukkan perbedaan hasil, bukan bukti bahwa salah satu sudah konvergen. Latihan: ulangi analisis tetra dengan jaring lebih rapat dan bandingkan tegangan pada lokasi yang sama.</p>
<h4>Batas Cakupan</h4><p>Perbandingan ini bukan verifikasi formal dan tidak menetapkan toleransi universal. Hasil dipengaruhi formulasi, integrasi, kontak, serta pemodelan ketebalan dan beban.</p>
<h4>Keterkaitan</h4><p>Pemeriksaan ini melengkapi contoh balok, cangkang, tetra, dan heksa pada subbab A sampai D, terutama saat hasil tegangan menjadi dasar evaluasi.</p>
<h4>Kesalahan umum</h4><p>Menerima satu jaring tanpa uji kehalusan, membandingkan tegangan pada lokasi berbeda, atau menyamakan kecocokan perpindahan dengan kecocokan tegangan dapat menghasilkan kesimpulan keliru.</p>
<p><strong>Sumber:</strong> NAFEMS (2024), bagian <em>Mesh Convergence</em>; ASME V&amp;V 10 (2019), bagian verifikasi dan validasi dalam mekanika padat komputasi.</p>
</details>
</details>

<details>
<summary><h2>Bab 3: Pembuatan Mesh: Ukuran Elemen, Kepadatan Lokal, dan Kualitas Bentuk Elemen</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pemilihan ukuran, pemadatan lokal, dan pemeriksaan mutu mesh untuk analisis elemen hingga.</p>

<details><summary><h3>A. Ukuran Elemen dan Resolusi Mesh</h3></summary>
<p><strong>Catatan:</strong> Ukuran elemen memengaruhi ketelitian hasil dan biaya komputasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan ukuran elemen awal yang sesuai dengan geometri dan respons yang dikaji.</p>
<h4>Poin bahasan</h4><p>panjang karakteristik geometri; variasi tegangan; galat diskretisasi; biaya komputasi</p>
<h4>Definisi &amp; notasi</h4><p>h adalah panjang karakteristik elemen dalam meter (m); mesh lebih halus memiliki h lebih kecil.</p>
<h4>Rumus &amp; prosedur</h4><p>N ≈ L/h. Langkah: 1) tentukan panjang wilayah L; 2) pilih h awal; 3) periksa apakah geometri dan gradien respons terwakili.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk L = 0,10 m dan h = 0,01 m, N ≈ 10 elemen sepanjang wilayah. Latihan: tentukan N untuk L = 0,24 m dan h = 0,02 m.</p>
<h4>Batas Cakupan</h4><p>Fokus pada diskretisasi dasar, bukan pemilihan model material atau validasi menyeluruh yang dibahas dalam Buku 22 dan 30–32.</p>
<h4>Keterkaitan</h4><p>Ukuran awal ini menjadi dasar pemadatan lokal pada Subbab B dan studi konvergensi pada Subbab F.</p>
<h4>Kesalahan umum</h4><p>Memilih elemen terlalu besar dapat menghilangkan perubahan respons yang penting.</p>
<p><strong>Sumber:</strong> Logan (2017); Kurowski (2022).</p>
</details>

<details><summary><h3>B. Kepadatan Lokal pada Wilayah Kritis</h3></summary>
<p><strong>Catatan:</strong> Pemadatan lokal menempatkan lebih banyak elemen pada wilayah yang membutuhkan resolusi tinggi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengarahkan pemadatan mesh pada lokasi dengan gradien medan atau geometri yang tinggi.</p>
<h4>Poin bahasan</h4><p>lubang dan takik; konsentrasi tegangan; kontak yang telah dimodelkan; transisi ukuran</p>
<h4>Definisi &amp; notasi</h4><p>h lokal adalah ukuran elemen pada wilayah sasaran, dalam meter (m); rasio pemadatan r = h luar/h lokal tidak berdimensi.</p>
<h4>Rumus &amp; prosedur</h4><p>r = h luar/h lokal. Langkah: 1) identifikasi wilayah kritis; 2) kecilkan h secara lokal; 3) periksa transisi ke mesh sekitarnya.</p>
<h4>Contoh &amp; latihan</h4><p>Jika h luar = 0,012 m dan h lokal = 0,004 m, r = 3. Latihan: hitung r untuk h luar = 0,020 m dan h lokal = 0,005 m.</p>
<h4>Batas Cakupan</h4><p>Contoh dibatasi pada pemadatan geometri dan medan dalam FEA struktural, bukan pemodelan aliran CFD atau perilaku nonlinier.</p>
<h4>Keterkaitan</h4><p>Penempatan ukuran lokal perlu diimbangi dengan transisi elemen pada Subbab E.</p>
<h4>Kesalahan umum</h4><p>Memadatkan mesh di seluruh model tanpa alasan menambah biaya tanpa jaminan peningkatan mutu hasil.</p>
<p><strong>Sumber:</strong> NAFEMS (2024); Dassault Systemes (2025).</p>
</details>

<details><summary><h3>C. Bentuk, Orde, dan Jenis Elemen</h3></summary>
<p><strong>Catatan:</strong> Bentuk dan orde elemen perlu disesuaikan dengan dimensi serta kelengkungan geometri.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih elemen yang dapat merepresentasikan geometri dan perubahan medan secara memadai.</p>
<h4>Poin bahasan</h4><p>elemen segitiga dan segiempat; elemen tetrahedral dan heksahedral; orde linear dan kuadratik; kelengkungan batas</p>
<h4>Definisi &amp; notasi</h4><p>Elemen linear memakai interpolasi orde satu, sedangkan elemen kuadratik memakai orde dua; orde tidak memiliki satuan.</p>
<h4>Rumus &amp; prosedur</h4><p>p = 1 untuk linear dan p = 2 untuk kuadratik. Langkah: 1) tentukan dimensi model; 2) pilih bentuk elemen yang cocok; 3) evaluasi kebutuhan interpolasi lebih tinggi.</p>
<h4>Contoh &amp; latihan</h4><p>Balok sepanjang 0,20 m dapat dibagi menjadi 10 elemen linear berukuran 0,02 m. Latihan: sebutkan satu manfaat elemen kuadratik untuk batas lengkung.</p>
<h4>Batas Cakupan</h4><p>Pembahasan hanya mencakup pilihan elemen dasar, bukan formulasi elemen khusus untuk CFD atau analisis nonlinier tingkat lanjut.</p>
<h4>Keterkaitan</h4><p>Pilihan jenis elemen melengkapi ukuran mesh pada Subbab A dan pemeriksaan mutu pada Subbab D.</p>
<h4>Kesalahan umum</h4><p>Menganggap semua jenis elemen dengan ukuran sama menghasilkan ketelitian yang sama adalah keliru.</p>
<p><strong>Sumber:</strong> Cook et al. (2001); Logan (2017).</p>
</details>

<details><summary><h3>D. Kualitas Bentuk Elemen</h3></summary>
<p><strong>Catatan:</strong> Elemen yang terdistorsi dapat menurunkan akurasi dan kestabilan perhitungan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali indikator dasar mutu bentuk elemen sebelum analisis dijalankan.</p>
<h4>Poin bahasan</h4><p>rasio aspek; sudut elemen; distorsi; pemeriksaan kualitas perangkat lunak</p>
<h4>Definisi &amp; notasi</h4><p>Rasio aspek AR = panjang maksimum dibagi panjang minimum dan tidak berdimensi; nilai besar menandakan elemen memanjang.</p>
<h4>Rumus &amp; prosedur</h4><p>AR = l maks/l min. Langkah: 1) jalankan pemeriksaan kualitas; 2) tinjau elemen dengan rasio atau distorsi buruk; 3) perbaiki geometri atau mesh.</p>
<h4>Contoh &amp; latihan</h4><p>Elemen dengan sisi 0,020 m dan 0,005 m memiliki AR = 4. Latihan: hitung AR jika sisi terpanjang 0,030 m dan terpendek 0,010 m.</p>
<h4>Batas Cakupan</h4><p>Ambang kualitas bergantung pada jenis elemen dan pemecah, sehingga bab ini tidak menetapkan batas universal.</p>
<h4>Keterkaitan</h4><p>Pemeriksaan bentuk perlu dilakukan setelah pemadatan lokal pada Subbab B.</p>
<h4>Kesalahan umum</h4><p>Mesh yang rapat belum tentu baik apabila banyak elemennya sangat terdistorsi.</p>
<p><strong>Sumber:</strong> Kurowski (2022); FreeCAD Documentation (2026).</p>
</details>

<details><summary><h3>E. Transisi Ukuran dan Kesinambungan Mesh</h3></summary>
<p><strong>Catatan:</strong> Perubahan ukuran elemen yang terkendali membantu menghubungkan wilayah halus dan kasar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghindari perubahan ukuran yang terlalu mendadak di antara wilayah mesh.</p>
<h4>Poin bahasan</h4><p>gradasi ukuran; pertumbuhan elemen; batas geometri; keterhubungan mesh</p>
<h4>Definisi &amp; notasi</h4><p>g adalah rasio ukuran dua elemen bertetangga, yaitu ukuran lebih besar dibagi ukuran lebih kecil; g tidak berdimensi.</p>
<h4>Rumus &amp; prosedur</h4><p>g = h besar/h kecil. Langkah: 1) tetapkan ukuran pada wilayah kritis; 2) naikkan ukuran bertahap ke luar; 3) tinjau keterhubungan dan bentuk elemen.</p>
<h4>Contoh &amp; latihan</h4><p>Ukuran bertetangga 0,006 m dan 0,009 m memberi g = 1,5. Latihan: hitung g untuk ukuran 0,004 m dan 0,010 m.</p>
<h4>Batas Cakupan</h4><p>Transisi dibahas sebagai praktik pembentukan mesh, bukan kajian galat untuk masalah kontak nonlinier.</p>
<h4>Keterkaitan</h4><p>Transisi yang baik menghubungkan kepadatan lokal pada Subbab B dengan pemeriksaan kualitas pada Subbab D.</p>
<h4>Kesalahan umum</h4><p>Lonjakan ukuran yang tajam dapat menghasilkan elemen buruk di sekitar batas transisi.</p>
<p><strong>Sumber:</strong> Dassault Systemes (2025); FreeCAD Documentation (2026).</p>
</details>

<details><summary><h3>F. Pemeriksaan Mesh dan Konvergensi</h3></summary>
<p><strong>Catatan:</strong> Penghalusan bertahap membantu menilai sensitivitas hasil terhadap ukuran mesh. Periksa pula kualitas elemen lokal, terutama di sekitar fillet.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menguji kestabilan besaran keluaran saat ukuran elemen diubah, sekaligus memastikan elemen di zona kritis tidak mengalami distorsi berlebihan.</p>
<h4>Poin bahasan</h4><p>Pilih besaran pantau yang relevan; susun mesh bertingkat; bandingkan hasil; periksa metrik kualitas pada fillet; dokumentasikan keputusan dan ukuran mesh.</p>
<h4>Definisi &amp; notasi</h4><p>δ adalah perubahan relatif keluaran antara dua mesh, dalam persen (%); Q adalah besaran hasil yang dipantau. Aspect ratio mengukur perbandingan dimensi elemen, sedangkan Jacobian terhubung menilai pemetaan elemen.</p>
<h4>Rumus &amp; prosedur</h4><p>δ = |Q halus − Q kasar|/|Q halus| × 100%. Jalankan mesh bertingkat dan bandingkan δ. Pada zona fillet R = 4 mm, tetapkan aspect ratio ≤ 3,0 dan Jacobian terhubung &gt; 0,6; periksa elemen yang tidak memenuhi kriteria, lalu perbaiki mesh.</p>
<h4>Contoh &amp; latihan</h4><p>Jika Q kasar = 98 MPa dan Q halus = 100 MPa, δ = 2%. Latihan: hitung δ untuk Q kasar = 48 mm dan Q halus = 50 mm, kemudian catat metrik kualitas di fillet.</p>
<h4>Batas Cakupan</h4><p>Konvergensi mesh dan pemeriksaan kualitas tidak menggantikan verifikasi, validasi, atau pemilihan model fisik yang dibahas dalam Buku 30–32. Ambang kualitas perlu ditinjau sesuai jenis elemen dan perangkat lunak.</p>
<h4>Keterkaitan</h4><p>Gunakan hasil pemeriksaan untuk meninjau ukuran awal pada Subbab A serta mencatat alasan perubahan mesh.</p>
<h4>Kesalahan umum</h4><p>Memantau satu nilai tegangan puncak di sudut tajam dapat menyesatkan bila ada singularitas. Jangan menyimpulkan konvergensi hanya dari perubahan δ tanpa menilai kualitas elemen di lokasi kritis.</p>
<p><strong>Sumber:</strong> Logan (2017), bagian konvergensi solusi elemen hingga; Cook et al. (2001), bagian pemilihan dan penghalusan mesh; NAFEMS (2024), panduan kualitas mesh dan konvergensi; ASME V&amp;V 10 (2019), bagian verifikasi komputasi.</p>
</details>
</details>

<details>
<summary><h2>Bab 4: Konvergensi Mesh dan Pemeriksaan Perubahan Hasil saat Mesh Diperhalus</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas cara menilai kestabilan hasil FEA melalui pemurnian mesh dan pemeriksaan perubahan respons.</p>

<details><summary><h3>A. Rencana Studi Konvergensi</h3></summary>
<p><strong>Catatan:</strong> Studi yang terencana membuat perbandingan mesh dapat ditafsirkan dengan baik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan rancangan bertahap untuk menguji pengaruh ukuran mesh terhadap hasil.</p>
<h4>Poin bahasan</h4><p>Geometri dan beban tetap; tingkat mesh bertahap; besaran keluaran terpilih; pencatatan jumlah elemen</p>
<h4>Definisi &amp; notasi</h4><p>Ukuran karakteristik elemen dinyatakan dengan h (m); semakin kecil h, semakin rapat mesh.</p>
<h4>Rumus &amp; prosedur</h4><p>Rasio pemurnian r = h₁/h₂. Langkah: 1) tetapkan model dan keluaran; 2) buat sedikitnya tiga mesh dengan r konsisten; 3) catat hasil dan jumlah elemen.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: h₁ = 0,010 m dan h₂ = 0,005 m memberi r = 2. Latihan: susun tiga ukuran mesh dengan rasio 2 mulai dari 0,008 m.</p>
<h4>Batas Cakupan</h4><p>Fokus pada model elemen hingga linear; pemodelan material rinci dibahas terpisah dari Buku 22 dan Buku 30-31.</p>
<h4>Keterkaitan</h4><p>Rancangan ini menjadi dasar bagi pemeriksaan metrik pada Subbab B.</p>
<h4>Kesalahan umum</h4><p>Mengubah beban atau kondisi batas bersamaan dengan mesh mengaburkan penyebab perubahan hasil.</p>
<p><strong>Sumber:</strong> NAFEMS (2024), The Importance of Mesh Convergence / FEA Knowledge Base.</p>
</details>

<details><summary><h3>B. Besaran Keluaran dan Perubahan Relatif</h3></summary>
<p><strong>Catatan:</strong> Besaran yang dibandingkan harus mewakili tujuan analisis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih keluaran dan mengukur perubahannya antartingkat mesh.</p>
<h4>Poin bahasan</h4><p>Perpindahan; reaksi tumpuan; tegangan di lokasi tertentu; energi regangan</p>
<h4>Definisi &amp; notasi</h4><p>Q adalah keluaran terpilih, misalnya perpindahan dalam m atau tegangan dalam Pa. Indeks 1 dan 2 menandai mesh berurutan.</p>
<h4>Rumus &amp; prosedur</h4><p>Perubahan relatif δ = |Q₂ − Q₁|/|Q₂| × 100%. Langkah: 1) pilih Q; 2) ambil Q pada lokasi atau definisi yang sama; 3) hitung δ.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: perpindahan berubah dari 1,20 mm menjadi 1,25 mm, sehingga δ = 4%. Latihan: hitung δ untuk tegangan 80 MPa dan 84 MPa.</p>
<h4>Batas Cakupan</h4><p>Perbandingan ini tidak menggantikan validasi fisik atau pembahasan perilaku nonlinier pada Buku 32.</p>
<h4>Keterkaitan</h4><p>Pemilihan Q menentukan kriteria konvergensi pada Subbab D.</p>
<h4>Kesalahan umum</h4><p>Membandingkan nilai maksimum dari lokasi yang berpindah dapat menghasilkan kesimpulan yang keliru.</p>
<p><strong>Sumber:</strong> Cook et al. (2001), Concepts and Applications of Finite Element Analysis, 4th ed.</p>
</details>

<details><summary><h3>C. Strategi Pemurnian Mesh</h3></summary>
<p><strong>Catatan:</strong> Pemurnian harus mengikuti pola respons dan geometri model.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih cara memperhalus mesh tanpa mengubah masalah yang dianalisis.</p>
<h4>Poin bahasan</h4><p>Pemurnian seragam; pemurnian lokal; ukuran elemen; bentuk dan kualitas elemen</p>
<h4>Definisi &amp; notasi</h4><p>h adalah ukuran elemen (m), sedangkan N adalah jumlah elemen (buah). Pemurnian lokal meningkatkan kerapatan di wilayah tertentu.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk pemurnian seragam, h₂ = h₁/r. Langkah: 1) identifikasi wilayah gradien tinggi; 2) kecilkan h secara terkontrol; 3) periksa kualitas elemen.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: h₁ = 0,006 m dan r = 2 menghasilkan h₂ = 0,003 m. Latihan: tentukan h₂ jika h₁ = 0,012 m dan r = 3.</p>
<h4>Batas Cakupan</h4><p>Meshing geometri dibahas pada tingkat prinsip; penggunaan perangkat lunak khusus bukan fokus Buku 30-31.</p>
<h4>Keterkaitan</h4><p>Strategi ini melengkapi rancangan studi di Subbab A dan pemeriksaan lokal di Subbab E.</p>
<h4>Kesalahan umum</h4><p>Mesh lokal yang terlalu kasar di wilayah gradien tinggi dapat menyembunyikan perubahan penting.</p>
<p><strong>Sumber:</strong> FreeCAD Documentation (2026), FEM Geometry Preparation and Meshing (CalculiX/Gmsh).</p>
</details>

<details><summary><h3>D. Kriteria Konvergensi Praktis</h3></summary>
<p><strong>Catatan:</strong> Kriteria yang dinyatakan sebelumnya mencegah penilaian subjektif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan kapan perubahan keluaran antarmesh cukup kecil untuk tujuan studi.</p>
<h4>Poin bahasan</h4><p>Ambang perubahan relatif; beberapa tingkat mesh; keluaran utama; kecukupan untuk keputusan desain</p>
<h4>Definisi &amp; notasi</h4><p>Ambang ε adalah batas perubahan yang ditetapkan pengguna, tanpa satuan. Konvergensi praktis berlaku terhadap keluaran dan toleransi yang dipilih.</p>
<h4>Rumus &amp; prosedur</h4><p>Kriteria: δ ≤ ε. Langkah: 1) tetapkan ε; 2) hitung δ untuk mesh berurutan; 3) terima hasil bila perubahan kecil dan konsisten.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: δ = 1,8% memenuhi ε = 2%. Latihan: nilai apakah δ = 2,4% memenuhi ε = 2%.</p>
<h4>Batas Cakupan</h4><p>Ambang praktis bukan bukti validasi; kerangka verifikasi dan validasi dibahas dalam ASME V&amp;V 10.</p>
<h4>Keterkaitan</h4><p>Kriteria ini diterapkan pada keluaran yang dipilih di Subbab B.</p>
<h4>Kesalahan umum</h4><p>Menganggap satu keluaran yang stabil menjamin semua besaran model telah konvergen.</p>
<p><strong>Sumber:</strong> ASME V&amp;V 10 (2019), Standard for Verification and Validation in Computational Solid Mechanics.</p>
</details>

<details><summary><h3>E. Gradien Tinggi dan Singularitas Tegangan</h3></summary>
<p><strong>Catatan:</strong> Nilai lokal perlu ditafsirkan sesuai geometri dan kondisi batas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan konvergensi fisik dari kenaikan nilai akibat singularitas idealisasi.</p>
<h4>Poin bahasan</h4><p>Sudut tajam; beban titik; tepi tumpuan; tegangan lokal</p>
<h4>Definisi &amp; notasi</h4><p>Singularitas dapat menyebabkan tegangan maksimum meningkat saat h mengecil; tegangan dinyatakan dalam Pa.</p>
<h4>Rumus &amp; prosedur</h4><p>Gradien G ≈ |σ₂ − σ₁|/Δx, dalam Pa/m. Langkah: 1) petakan daerah nilai tinggi; 2) periksa lokasi dan idealisasi; 3) laporkan nilai representatif beserta keterbatasannya.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: tegangan naik dari 120 MPa menjadi 150 MPa, maka perubahan 30 MPa. Latihan: jelaskan mengapa maksimum di sudut tajam dapat terus naik.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada interpretasi elastik linear, bukan analisis retak atau plastisitas Buku 32.</p>
<h4>Keterkaitan</h4><p>Subbab ini membantu memilih keluaran yang layak diuji pada Subbab B.</p>
<h4>Kesalahan umum</h4><p>Menyatakan tegangan puncak singular sebagai tegangan desain yang konvergen tanpa pemeriksaan.</p>
<p><strong>Sumber:</strong> Kurowski (2022), Finite Element Analysis for Design Engineers, 3rd ed.</p>
</details>

<details><summary><h3>F. Ekstrapolasi dan Perkiraan Galat</h3></summary>
<p><strong>Catatan:</strong> Ekstrapolasi dapat memperkirakan batas hasil, tetapi bergantung pada asumsi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami penggunaan hasil beberapa mesh untuk memperkirakan nilai saat ukuran elemen menuju nol.</p>
<h4>Poin bahasan</h4><p>Urutan konvergensi; solusi tiga mesh; orde konvergensi; batas asumsi</p>
<h4>Definisi &amp; notasi</h4><p>Q₀ adalah perkiraan hasil saat h menuju nol; p adalah orde konvergensi. Keduanya bergantung pada respons dan keluarga mesh.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk r seragam, Q₀ ≈ Q₂ + (Q₂ − Q₁)/(rᵖ − 1). Langkah: 1) gunakan tiga mesh; 2) periksa tren teratur; 3) laporkan asumsi dan perkiraan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Q₁ = 9,0 mm, Q₂ = 9,6 mm, r = 2, p = 1 memberi Q₀ ≈ 10,2 mm. Latihan: hitung Q₀ jika selisih Q₂ − Q₁ = 0,4 mm dengan r = 2 dan p = 1.</p>
<h4>Batas Cakupan</h4><p>Rumus mengasumsikan konvergensi teratur dan bukan pengganti validasi model atau pembahasan CFD Buku 30-31.</p>
<h4>Keterkaitan</h4><p>Perkiraan ini melengkapi kriteria praktis pada Subbab D.</p>
<h4>Kesalahan umum</h4><p>Ekstrapolasi dari hasil yang berosilasi atau mesh tidak sebanding tidak dapat diandalkan.</p>
<p><strong>Sumber:</strong> NAFEMS (2024), The Importance of Mesh Convergence / FEA Knowledge Base.</p>
</details>

<details><summary><h3>G. Pelaporan dan Keputusan Kecukupan Mesh</h3></summary>
<p><strong>Catatan:</strong> Pelaporan yang transparan memungkinkan pembaca menilai kecukupan studi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyajikan bukti bahwa mesh dipilih berdasarkan perubahan hasil, bukan tampilan semata.</p>
<h4>Poin bahasan</h4><p>Ukuran mesh; jumlah elemen; keluaran dan satuan; perubahan antartingkat</p>
<h4>Definisi &amp; notasi</h4><p>Tabel konvergensi merangkum h (m), N (buah), Q, dan δ (%). Catat juga jenis elemen serta kondisi model yang tetap.</p>
<h4>Rumus &amp; prosedur</h4><p>δ = |Q₂ − Q₁|/|Q₂| × 100%. Langkah: 1) susun tabel mesh; 2) cantumkan perubahan dan kriteria; 3) nyatakan keputusan serta batasnya.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: h = 0,004 m, N = 2.400 buah, Q = 2,02 mm, δ = 1,0%. Latihan: sebutkan tiga informasi yang perlu dicatat untuk mesh berikutnya.</p>
<h4>Batas Cakupan</h4><p>Pelaporan tidak mencakup validasi eksperimen atau alur simulasi CFD pada Buku 30-31.</p>
<h4>Keterkaitan</h4><p>Subbab ini merangkum langkah A sampai F menjadi dasar keputusan kecukupan mesh.</p>
<h4>Kesalahan umum</h4><p>Melaporkan gambar mesh tanpa tabel perubahan hasil tidak membuktikan konvergensi.</p>
<p><strong>Sumber:</strong> Dassault Systemes (2025), SOLIDWORKS Simulation Modeling Practices.</p>
</details>
</details>

<details>
<summary><h2>Bab 5: Kondisi Batas Jepit, Tumpuan, dan Simetri pada Model Struktur Statik</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penerapan dan pemeriksaan kondisi batas pada analisis struktur statik linear.</p>

<details><summary><h3>A. Kondisi Jepit dan Derajat Kebebasan</h3></summary>
<p><strong>Catatan:</strong> Jepit membatasi perpindahan dan, bila relevan, rotasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan derajat kebebasan yang harus dikekang pada model.</p>
<h4>Poin bahasan</h4><p>Perpindahan nodal; rotasi elemen balok; penetapan referensi; pengaruh kekangan berlebih</p>
<h4>Definisi &amp; notasi</h4><p>Kondisi jepit menetapkan perpindahan u = 0 pada titik yang dikekang. Untuk elemen balok, rotasi θ juga dapat dikekang; u dalam m dan θ dalam rad.</p>
<h4>Rumus &amp; prosedur</h4><p>u = 0. Langkah: 1) pilih permukaan jepit; 2) tetapkan komponen perpindahan yang ditahan; 3) periksa arah sumbu dan derajat kebebasan.</p>
<h4>Contoh &amp; latihan</h4><p>Ujung balok sepanjang 1 m dijepit, sehingga u<sub>x</sub> = u<sub>y</sub> = θ<sub>z</sub> = 0. Latihan: tentukan kekangan ujung balok kantilever 2 m.</p>
<h4>Batas Cakupan</h4><p>Pembahasan terbatas pada struktur statik linear, bukan kontak atau material nonlinier pada Buku 30-31.</p>
<h4>Keterkaitan</h4><p>Prinsip ini menjadi dasar pemodelan tumpuan pada subbab B.</p>
<h4>Kesalahan umum</h4><p>Mengunci semua arah tanpa memeriksa kondisi fisik dapat membuat model terlalu kaku.</p>
<p><strong>Sumber:</strong> Logan (2017), A First Course in the Finite Element Method, 6th ed.</p>
</details>

<details><summary><h3>B. Tumpuan Rol, Sendi, dan Kekangan Arah</h3></summary>
<p><strong>Catatan:</strong> Tumpuan ideal dimodelkan dengan menahan hanya gerak yang dicegah secara fisik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan kondisi batas rol dan sendi dalam model struktur.</p>
<h4>Poin bahasan</h4><p>Gerak yang ditahan; arah normal tumpuan; rotasi bebas; reaksi tumpuan</p>
<h4>Definisi &amp; notasi</h4><p>Tumpuan rol menahan perpindahan normal, sedangkan sendi menahan perpindahan translasi dan membiarkan rotasi. Reaksi R diukur dalam N.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk rol pada arah y: u<sub>y</sub> = 0. Langkah: 1) identifikasi arah tumpuan; 2) kunci komponen yang sesuai; 3) cek reaksi dan keseimbangan.</p>
<h4>Contoh &amp; latihan</h4><p>Rol horizontal menahan u<sub>y</sub> = 0; beban 100 N menghasilkan reaksi vertikal total 100 N pada sistem setimbang. Latihan: tentukan gerak yang ditahan oleh sendi bidang.</p>
<h4>Batas Cakupan</h4><p>Model tumpuan ideal dibahas tanpa detail kontak dan gesekan yang menjadi cakupan lanjutan Buku 30-31.</p>
<h4>Keterkaitan</h4><p>Subbab A menjelaskan kekangan dasar, sedangkan subbab E memeriksa kewajaran reaksinya.</p>
<h4>Kesalahan umum</h4><p>Menahan rotasi pada tumpuan rol dapat mengubah respons menjadi tidak realistis.</p>
<p><strong>Sumber:</strong> Cook et al. (2001), Concepts and Applications of Finite Element Analysis, 4th ed.</p>
</details>

<details><summary><h3>C. Kondisi Simetri pada Model Struktur</h3></summary>
<p><strong>Catatan:</strong> Simetri memungkinkan analisis sebagian geometri jika beban dan respons juga simetris.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan kondisi simetri pada bidang potong model.</p>
<h4>Poin bahasan</h4><p>Geometri simetris; beban simetris; perpindahan normal; model setengah atau seperempat</p>
<h4>Definisi &amp; notasi</h4><p>Pada bidang simetri x = 0, perpindahan normal u<sub>x</sub> = 0, sedangkan perpindahan tangensial dapat tetap bebas. Komponen perpindahan diukur dalam m.</p>
<h4>Rumus &amp; prosedur</h4><p>u<sub>n</sub> = 0. Langkah: 1) cek simetri geometri dan beban; 2) potong model pada bidang simetri; 3) kunci perpindahan normal pada bidang potong.</p>
<h4>Contoh &amp; latihan</h4><p>Batang simetris selebar 0,2 m dapat dimodelkan setengah dengan bidang simetri di tengah. Latihan: tentukan komponen yang dikekang pada bidang x = 0.</p>
<h4>Batas Cakupan</h4><p>Simetri dibahas untuk respons statik linear, bukan aliran fluida CFD atau respons asimetris.</p>
<h4>Keterkaitan</h4><p>Kondisi simetri menerapkan prinsip kekangan pada subbab A dengan tujuan mengurangi ukuran model.</p>
<h4>Kesalahan umum</h4><p>Menggunakan simetri saat beban tidak simetris menghasilkan kondisi batas yang keliru.</p>
<p><strong>Sumber:</strong> Kurowski (2022), Finite Element Analysis for Design Engineers, 3rd ed.</p>
</details>

<details><summary><h3>D. Kekangan Minimum dan Gerak Benda Tegar</h3></summary>
<p><strong>Catatan:</strong> Model harus menahan gerak benda tegar tanpa menambahkan kekangan yang tidak diperlukan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mencegah singularitas akibat gerak benda tegar pada model.</p>
<h4>Poin bahasan</h4><p>Translasi bebas; rotasi bebas; stabilitas model; kekangan minimum</p>
<h4>Definisi &amp; notasi</h4><p>Gerak benda tegar tidak menghasilkan regangan, tetapi membuat solusi perpindahan tidak unik. Perpindahan u dinyatakan dalam m dan rotasi θ dalam rad.</p>
<h4>Rumus &amp; prosedur</h4><p>K = K<sup>T</sup>. Langkah: 1) tinjau mode gerak bebas; 2) tetapkan kekangan fisik minimum; 3) periksa peringatan singularitas dan reaksi.</p>
<h4>Contoh &amp; latihan</h4><p>Batang bebas 1 m dengan beban aksial 10 N memerlukan penahanan translasi di satu ujung agar stabil. Latihan: identifikasi gerak benda tegar pada pelat bebas bidang.</p>
<h4>Batas Cakupan</h4><p>Fokus pada kestabilan model linear, bukan buckling atau analisis dinamik pada Buku 32.</p>
<h4>Keterkaitan</h4><p>Subbab A dan B memberi pilihan kekangan; subbab E membantu mengevaluasi hasilnya.</p>
<h4>Kesalahan umum</h4><p>Menambahkan kekangan sembarang dapat menimbulkan tegangan lokal dan mengubah respons struktur.</p>
<p><strong>Sumber:</strong> Logan (2017), A First Course in the Finite Element Method, 6th ed.</p>
</details>

<details><summary><h3>E. Pemeriksaan Kondisi Batas dan Reaksi</h3></summary>
<p><strong>Catatan:</strong> Pemeriksaan memastikan kondisi batas konsisten dengan fisika dan keseimbangan model.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memvalidasi penerapan kondisi batas melalui perpindahan dan reaksi.</p>
<h4>Poin bahasan</h4><p>Visualisasi kekangan; reaksi tumpuan; keseimbangan gaya; verifikasi model</p>
<h4>Definisi &amp; notasi</h4><p>Reaksi R adalah gaya yang muncul pada derajat kebebasan terkekang. Dalam statik, jumlah reaksi dan beban harus memenuhi keseimbangan gaya.</p>
<h4>Rumus &amp; prosedur</h4><p>ΣF = 0. Langkah: 1) tampilkan simbol kekangan; 2) jumlahkan beban dan reaksi; 3) tinjau perpindahan serta pola deformasi.</p>
<h4>Contoh &amp; latihan</h4><p>Beban 50 N ke bawah pada balok setimbang memerlukan reaksi vertikal total 50 N ke atas. Latihan: cek keseimbangan untuk beban 80 N dan reaksi terhitung 78 N.</p>
<h4>Batas Cakupan</h4><p>Pemeriksaan ini mendukung verifikasi dasar, bukan validasi eksperimental lengkap sebagaimana pedoman ASME V&amp;V 10.</p>
<h4>Keterkaitan</h4><p>Gunakan pemeriksaan ini setelah menetapkan jepit, tumpuan, atau simetri pada subbab A sampai D.</p>
<h4>Kesalahan umum</h4><p>Menerima hasil tanpa memeriksa keseimbangan dapat menyembunyikan kondisi batas yang salah.</p>
<p><strong>Sumber:</strong> ASME V&amp;V 10 (2019), Standard for Verification and Validation in Computational Solid Mechanics.</p>
</details>
</details>

<details>
<summary><h2>Bab 6: Pembebanan Gaya, Tekanan, dan Momen pada Model Elemen Hingga</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penerapan dan pemeriksaan beban mekanis dasar pada model FEA linear.</p>

<details><summary><h3>A. Gaya Nodal dan Gaya Terpusat</h3></summary>
<p><strong>Catatan:</strong> Gaya dapat diterapkan pada simpul atau dipindahkan ke permukaan yang mewakilinya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan gaya dengan besar, arah, dan lokasi yang benar.</p>
<h4>Poin bahasan</h4><p>gaya nodal; arah komponen; satuan; pemindahan beban</p>
<h4>Definisi &amp; notasi</h4><p>Gaya F adalah vektor beban, dengan komponen Fx, Fy, Fz dalam N.</p>
<h4>Rumus &amp; prosedur</h4><p>F = (Fx² + Fy² + Fz²)½. Tentukan lokasi; tetapkan komponen dan sistem koordinat; periksa resultan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Fx = 300 N dan Fy = 400 N memberi F = 500 N. Latihan: hitung resultan jika Fz = 120 N.</p>
<h4>Batas Cakupan</h4><p>Pembahasan terbatas pada gaya statik linear, bukan pembebanan dinamik atau nonlinier.</p>
<h4>Keterkaitan</h4><p>Gaya nodal menjadi dasar pemeriksaan keseimbangan pada subbab F.</p>
<h4>Kesalahan umum</h4><p>Kesalahan arah sumbu atau penerapan gaya pada simpul yang tidak mewakili area kontak.</p>
<p><strong>Sumber:</strong> Logan (2017); Cook et al. (2001).</p>
</details>

<details><summary><h3>B. Tekanan pada Permukaan</h3></summary>
<p><strong>Catatan:</strong> Tekanan bekerja pada permukaan dan umumnya memiliki arah normal terhadap permukaan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memodelkan beban permukaan secara konsisten dengan luas dan arah kerjanya.</p>
<h4>Poin bahasan</h4><p>tekanan seragam; arah normal; luas terbebani; tanda tekanan</p>
<h4>Definisi &amp; notasi</h4><p>Tekanan p adalah gaya per satuan luas, dalam Pa atau N/m².</p>
<h4>Rumus &amp; prosedur</h4><p>F = pA. Pilih permukaan; tetapkan besar dan arah tekanan; periksa luas serta gaya resultan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: p = 20 kPa pada A = 0,03 m² menghasilkan F = 600 N. Latihan: hitung gaya untuk 15 kPa pada 0,04 m².</p>
<h4>Batas Cakupan</h4><p>Tekanan dibahas sebagai beban mekanis statik, bukan tekanan fluida CFD atau kontak nonlinier.</p>
<h4>Keterkaitan</h4><p>Resultan tekanan dapat dibandingkan dengan gaya pada subbab A dan F.</p>
<h4>Kesalahan umum</h4><p>Menerapkan tekanan pada sisi yang salah atau mengabaikan luas permukaan aktual.</p>
<p><strong>Sumber:</strong> Kurowski (2022); Dassault Systemes (2025).</p>
</details>

<details><summary><h3>C. Momen dan Kopel</h3></summary>
<p><strong>Catatan:</strong> Momen menghasilkan kecenderungan rotasi dan perlu didefinisikan terhadap sumbu acuan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan momen dengan besar serta sumbu putar yang tepat.</p>
<h4>Poin bahasan</h4><p>momen gaya; sumbu rotasi; tanda komponen; kondisi tumpuan</p>
<h4>Definisi &amp; notasi</h4><p>Momen M adalah hasil kali silang posisi r dan gaya F; satuannya N·m.</p>
<h4>Rumus &amp; prosedur</h4><p>M = r × F. Tentukan titik acuan; pilih sumbu dan tanda; cek keseimbangan momen.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: gaya 50 N dengan lengan 0,2 m tegak lurus memberi M = 10 N·m. Latihan: hitung momen untuk lengan 0,35 m dan gaya 40 N.</p>
<h4>Batas Cakupan</h4><p>Hanya momen statik linear; efek rotasi besar dan kontak nonlinier tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Momen melengkapi gaya nodal pada subbab A untuk pemodelan beban.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan lengan momen atau menetapkan komponen pada sumbu yang keliru.</p>
<p><strong>Sumber:</strong> Logan (2017); Cook et al. (2001).</p>
</details>

<details><summary><h3>D. Beban Terdistribusi dan Gaya Badan</h3></summary>
<p><strong>Catatan:</strong> Beban terdistribusi mewakili gaya yang tersebar sepanjang garis, bidang, atau volume.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih representasi beban sesuai dimensi wilayah yang menerima gaya.</p>
<h4>Poin bahasan</h4><p>beban garis; beban permukaan; gaya badan; pembagian ke elemen</p>
<h4>Definisi &amp; notasi</h4><p>Beban garis q bersatuan N/m, sedangkan gaya badan b dapat dinyatakan N/m³.</p>
<h4>Rumus &amp; prosedur</h4><p>F = ∫ q dl. Identifikasi wilayah; tetapkan intensitas dan arah; periksa jumlah beban terintegrasi.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: q = 200 N/m sepanjang 2 m memberi F = 400 N. Latihan: hitung resultan q = 150 N/m pada 3 m.</p>
<h4>Batas Cakupan</h4><p>Gaya badan dibahas sebagai masukan struktural sederhana, bukan simulasi aliran CFD.</p>
<h4>Keterkaitan</h4><p>Beban terdistribusi dapat dibandingkan dengan tekanan pada subbab B.</p>
<h4>Kesalahan umum</h4><p>Menggunakan satuan beban garis sebagai tekanan atau keliru memilih panjang integrasi.</p>
<p><strong>Sumber:</strong> Kurowski (2022); Logan (2017).</p>
</details>

<details><summary><h3>E. Sistem Koordinat dan Kombinasi Beban</h3></summary>
<p><strong>Catatan:</strong> Beban harus ditafsirkan dalam sistem koordinat dan kondisi pembebanan yang sesuai.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mencegah salah arah saat memasukkan satu atau beberapa beban.</p>
<h4>Poin bahasan</h4><p>koordinat global; koordinat lokal; tanda komponen; superposisi linear</p>
<h4>Definisi &amp; notasi</h4><p>Komponen beban bergantung pada basis koordinat; pada analisis linear, respons dapat dijumlahkan.</p>
<h4>Rumus &amp; prosedur</h4><p>Rtotal = ΣRi. Pilih basis; masukkan tiap kasus beban; jumlahkan respons untuk kombinasi yang diizinkan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: 100 N ke arah x dan 50 N ke arah x memberi 150 N. Latihan: jumlahkan 80 N ke x dengan 30 N ke y.</p>
<h4>Batas Cakupan</h4><p>Superposisi berlaku untuk respons linear, bukan analisis nonlinier.</p>
<h4>Keterkaitan</h4><p>Koordinat menentukan arah gaya, tekanan, dan momen pada subbab A hingga D.</p>
<h4>Kesalahan umum</h4><p>Menggabungkan komponen tanpa memperhatikan sumbu, tanda, atau kasus beban.</p>
<p><strong>Sumber:</strong> Cook et al. (2001); Dassault Systemes (2025).</p>
</details>

<details><summary><h3>F. Pemeriksaan Resultan dan Keseimbangan Beban</h3></summary>
<p><strong>Catatan:</strong> Pemeriksaan beban membantu menemukan kesalahan masukan sebelum hasil dianalisis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memverifikasi bahwa beban model sesuai dengan maksud fisik.</p>
<h4>Poin bahasan</h4><p>gaya total; momen total; reaksi tumpuan; dokumentasi satuan</p>
<h4>Definisi &amp; notasi</h4><p>Keseimbangan statik mensyaratkan jumlah gaya dan momen eksternal konsisten dengan reaksi; R menyatakan reaksi dalam N.</p>
<h4>Rumus &amp; prosedur</h4><p>ΣF + ΣR = 0. Hitung resultan masukan; jalankan solusi; bandingkan beban dengan reaksi dan periksa satuan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: beban 500 N ke bawah memerlukan reaksi vertikal total 500 N pada keseimbangan. Latihan: periksa reaksi untuk beban 750 N.</p>
<h4>Batas Cakupan</h4><p>Pemeriksaan ini bukan validasi menyeluruh atau pengganti kajian konvergensi mesh.</p>
<h4>Keterkaitan</h4><p>Pemeriksaan resultan menutup penerapan beban pada seluruh subbab bab ini.</p>
<h4>Kesalahan umum</h4><p>Menganggap reaksi yang tidak seimbang sebagai hasil benar tanpa memeriksa tumpuan dan masukan.</p>
<p><strong>Sumber:</strong> ASME V&amp;V 10 (2019); NAFEMS (2024).</p>
</details>
</details>

<details>
<summary><h2>Bab 7: Analisis Statik: Tegangan von Mises, Perpindahan, dan Faktor Keamanan Hasil Simulasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penyiapan, pembacaan, dan pemeriksaan hasil analisis statik linier.</p>

<details><summary><h3>A. Penyiapan Model dan Kondisi Batas</h3></summary>
<p><strong>Catatan:</strong> Hasil analisis statik bergantung pada geometri, sifat material, beban, dan tumpuan yang mewakili kondisi kerja. Periksa juga satuan masukan sebelum menyelesaikan model.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan model dan kondisi batas yang masuk akal sebagai dasar analisis elemen hingga (FEA), serta memastikan respons yang dihitung dapat ditafsirkan secara fisik.</p>
<h4>Poin bahasan</h4><p>Geometri ideal yang tetap mewakili perilaku struktur; sifat elastis material; arah dan lokasi beban; tumpuan; serta konsistensi satuan panjang, gaya, dan tegangan.</p>
<h4>Definisi &amp; notasi</h4><p>Modulus elastisitas E bersatuan Pa dan rasio Poisson ν tanpa satuan digunakan untuk menggambarkan respons elastis isotropik. Tegangan normal rata-rata σ dinyatakan dalam Pa atau MPa.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan σ = F/A untuk pemeriksaan tegangan rata-rata batang tarik. (1) Sederhanakan fitur geometri yang tidak memengaruhi respons; (2) tetapkan material dan satuan; (3) terapkan beban serta tumpuan sesuai kondisi fisik; (4) tinjau kembali arah gaya dan derajat kebebasan yang dikekang.</p>
<h4>Contoh &amp; latihan</h4><p>Batang tarik baja menerima F = 12.000 N dengan luas penampang A = 400 mm². Tegangan rata-ratanya σ = 12.000/400 = 30 N/mm² = 30 MPa. Latihan: hitung tegangan jika luas penampang menjadi 600 mm² dan gaya tetap.</p>
<h4>Batas Cakupan</h4><p>Uraian ini membatasi model pada elastisitas linier dan kondisi statik. Kontak nonlinier, plastisitas, kelelahan, serta dinamika memerlukan pemodelan dan pemeriksaan tersendiri.</p>
<h4>Keterkaitan</h4><p>Penyiapan geometri, material, beban, dan tumpuan menjadi dasar pemilihan serta evaluasi jaring pada subbab B.</p>
<h4>Kesalahan umum</h4><p>Tumpuan berlebihan dapat mengunci deformasi dan mengubah distribusi tegangan. Kesalahan konversi mm² ke m² juga dapat menghasilkan nilai yang keliru; cocokkan satuan dan periksa keseimbangan reaksi.</p>
<p><strong>Sumber:</strong> Kurowski (2022), bagian pemodelan FEA; Dassault Systemes (2025), bagian kondisi batas dan beban.</p>
</details>

<details><summary><h3>B. Jaring dan Penyelesaian Analisis Statik</h3></summary>
<p><strong>Catatan:</strong> Jaring diskret mengubah model kontinu menjadi sistem persamaan yang dapat diselesaikan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih jaring yang memadai dan menjalankan penyelesaian dengan pemeriksaan dasar.</p>
<h4>Poin bahasan</h4><p>Jenis elemen; ukuran elemen; kualitas jaring; pemeriksaan pesan solver</p>
<h4>Definisi &amp; notasi</h4><p>Ukuran elemen h menyatakan skala diskretisasi dalam m; elemen lebih kecil dapat menangkap variasi medan lebih rinci.</p>
<h4>Rumus &amp; prosedur</h4><p>Ku = f; (1) buat jaring awal; (2) periksa kualitas elemen dan kondisi batas; (3) jalankan solver serta tinjau peringatan dan keseimbangan reaksi.</p>
<h4>Contoh &amp; latihan</h4><p>Balok sepanjang 0,1 m dibagi menjadi 10 elemen memiliki ukuran nominal 0,01 m; latihan: perkirakan jumlah elemen bila ukuran diturunkan menjadi 0,005 m.</p>
<h4>Batas Cakupan</h4><p>Fokus pada analisis statik struktur, bukan pemodelan aliran atau respons dinamik.</p>
<h4>Keterkaitan</h4><p>Jaring yang layak diperlukan untuk menilai perpindahan pada subbab C.</p>
<h4>Kesalahan umum</h4><p>Keberhasilan solver tidak dengan sendirinya membuktikan bahwa model atau hasilnya benar.</p>
<p><strong>Sumber:</strong> Logan (2017); FreeCAD Documentation (2026).</p>
</details>

<details><summary><h3>C. Membaca Perpindahan dan Deformasi</h3></summary>
<p><strong>Catatan:</strong> Perpindahan menunjukkan perubahan posisi titik akibat pembebanan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menginterpretasikan besar dan arah perpindahan hasil simulasi.</p>
<h4>Poin bahasan</h4><p>Komponen perpindahan; perpindahan resultan; bentuk terdeformasi; skala visualisasi</p>
<h4>Definisi &amp; notasi</h4><p>Vektor perpindahan u = (uₓ, uᵧ, u_z) bersatuan m; besar resultannya ditulis |u|.</p>
<h4>Rumus &amp; prosedur</h4><p>|u| = √(uₓ² + uᵧ² + u_z²); (1) pilih komponen atau resultan; (2) periksa nilai dan lokasi maksimum; (3) bandingkan bentuk terdeformasi dengan geometri awal dan skala plot.</p>
<h4>Contoh &amp; latihan</h4><p>Jika uₓ = 3 mm, uᵧ = 4 mm, dan u_z = 0, resultan 5 mm; latihan: hitung resultan untuk komponen 6 mm dan 8 mm.</p>
<h4>Batas Cakupan</h4><p>Perpindahan elastis kecil dibahas, bukan analisis deformasi besar atau plastis.</p>
<h4>Keterkaitan</h4><p>Medan perpindahan berkaitan dengan regangan dan tegangan yang dibahas pada subbab D.</p>
<h4>Kesalahan umum</h4><p>Skala deformasi otomatis dapat memperbesar bentuk pada layar dan bukan menunjukkan skala fisik aktual.</p>
<p><strong>Sumber:</strong> Cook et al. (2001); Kurowski (2022).</p>
</details>

<details><summary><h3>D. Tegangan von Mises</h3></summary>
<p><strong>Catatan:</strong> Tegangan von Mises merangkum keadaan tegangan untuk menilai awal luluh material ulet.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membaca nilai tegangan ekuivalen dan membandingkannya dengan batas luluh.</p>
<h4>Poin bahasan</h4><p>Tegangan normal; tegangan geser; tegangan ekuivalen; lokasi konsentrasi</p>
<h4>Definisi &amp; notasi</h4><p>Untuk tegangan bidang, σ_vm = √(σₓ² − σₓσᵧ + σᵧ² + 3τₓᵧ²), dengan semua tegangan dalam Pa.</p>
<h4>Rumus &amp; prosedur</h4><p>σ_vm dibandingkan dengan σ_y; (1) tampilkan kontur tegangan von Mises; (2) periksa nilai dan lokasi maksimum; (3) bandingkan dengan tegangan luluh material pada satuan yang sama.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk σₓ = 100 MPa, σᵧ = 0, dan τₓᵧ = 0, σ_vm = 100 MPa; latihan: hitung σ_vm bila τₓᵧ = 20 MPa.</p>
<h4>Batas Cakupan</h4><p>Kriteria ini digunakan untuk material ulet isotropik dalam elastisitas linier, bukan kegagalan lelah atau getas.</p>
<h4>Keterkaitan</h4><p>Nilai σ_vm menjadi masukan perhitungan faktor keamanan pada subbab E.</p>
<h4>Kesalahan umum</h4><p>Nilai puncak pada sudut tajam atau titik beban dapat bergantung pada idealisasi dan jaring.</p>
<p><strong>Sumber:</strong> Logan (2017); Cook et al. (2001).</p>
</details>

<details><summary><h3>E. Faktor Keamanan terhadap Luluh</h3></summary>
<p><strong>Catatan:</strong> Faktor keamanan membandingkan kapasitas material dengan tuntutan tegangan hasil analisis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung indikator sederhana margin terhadap luluh.</p>
<h4>Poin bahasan</h4><p>Tegangan luluh; tegangan ekuivalen; nilai minimum; asumsi desain</p>
<h4>Definisi &amp; notasi</h4><p>Faktor keamanan n adalah rasio tanpa satuan; σ_y ialah tegangan luluh material dan σ_vm tegangan ekuivalen.</p>
<h4>Rumus &amp; prosedur</h4><p>n = σ_y/σ_vm; (1) ambil σ_y dari data material yang sesuai; (2) gunakan tegangan relevan dari hasil; (3) hitung n dan nilai terhadap kriteria desain.</p>
<h4>Contoh &amp; latihan</h4><p>Jika σ_y = 250 MPa dan σ_vm = 100 MPa, n = 2,5; latihan: hitung n saat σ_vm = 125 MPa.</p>
<h4>Batas Cakupan</h4><p>Rasio ini bukan verifikasi desain lengkap dan tidak mencakup lelah, ketidakpastian, atau tekuk.</p>
<h4>Keterkaitan</h4><p>Keandalan nilai n bergantung pada pemeriksaan konvergensi di subbab F.</p>
<h4>Kesalahan umum</h4><p>Faktor keamanan tidak boleh ditafsirkan tanpa mempertimbangkan beban, standar, dan ketidakpastian model.</p>
<p><strong>Sumber:</strong> Kurowski (2022); ASME V&amp;V 10 (2019).</p>
</details>

<details><summary><h3>F. Konvergensi Jaring dan Verifikasi Hasil</h3></summary>
<p><strong>Catatan:</strong> Pemeriksaan konvergensi menilai pengaruh ukuran jaring terhadap besaran hasil. Perubahan kecil dapat mendukung kestabilan numerik, tetapi bukan bukti tunggal bahwa model sudah benar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menilai apakah hasil utama cukup stabil saat jaring diperhalus, dengan kondisi batas, material, dan prosedur analisis yang tetap.</p>
<h4>Poin bahasan</h4><p>Studi jaring; besaran pemantauan; perubahan relatif; tren hasil; singularitas tegangan; faktor keamanan.</p>
<h4>Definisi &amp; notasi</h4><p>Perubahan relatif δ = |Q₂ − Q₁|/|Q₂| × 100%, dengan Q sebagai besaran yang dipantau. Tegangan von Mises ditulis σvM, sedangkan tegangan luluh material ditulis σy.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung δ = |Q₂ − Q₁|/|Q₂| × 100%. Pilih besaran dan lokasi yang bermakna, perhalus jaring secara terencana, lalu ulangi analisis dengan pengaturan lain tetap. Bandingkan nilai, perubahan, dan tren pada tiap tingkat jaring; catat metode serta asumsi yang digunakan.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk baja dengan σy = 250 MPa dan hasil σvM = 116 MPa, faktor keamanan SF = σy/σvM = 250/116 ≈ 2,16. Nilai ini bukan perubahan ukuran dalam mm. Latihan: jelaskan mengapa SF saja tidak membuktikan konvergensi jaring.</p>
<h4>Batas Cakupan</h4><p>Konvergensi numerik tidak menggantikan validasi eksperimen. Tegangan di sudut tajam, titik beban, atau kendala ideal dapat bersifat singular dan tidak konvergen; evaluasi lokasi fisik yang relevan.</p>
<h4>Keterkaitan</h4><p>Hasil stabil dan terdokumentasi mendukung interpretasi serta pelaporan pada subbab G, tetapi kesimpulan tetap bergantung pada mutu model dan asumsi.</p>
<h4>Kesalahan umum</h4><p>Membandingkan tegangan maksimum pada lokasi yang berpindah, mengubah beberapa parameter sekaligus, atau menyatakan model tervalidasi hanya dari satu ukuran jaring dapat menghasilkan kesimpulan keliru.</p>
<p><strong>Sumber:</strong> NAFEMS (2024), bagian mesh convergence; ASME V&amp;V 10 (2019), bagian verifikasi solusi.</p>
</details>

<details><summary><h3>G. Interpretasi dan Pelaporan Hasil</h3></summary>
<p><strong>Catatan:</strong> Pelaporan yang ringkas harus menghubungkan hasil dengan asumsi dan tujuan analisis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyajikan hasil statik secara jelas, dapat ditelusuri, dan tidak melampaui bukti simulasi.</p>
<h4>Poin bahasan</h4><p>Asumsi model; beban dan tumpuan; kontur hasil; batas interpretasi</p>
<h4>Definisi &amp; notasi</h4><p>Hasil utama mencakup |u| dalam m, σ_vm dalam Pa, serta n tanpa satuan; lokasi dan kondisi pembebanan perlu dicatat.</p>
<h4>Rumus &amp; prosedur</h4><p>n = σ_y/σ_vm; (1) catat versi model, material, beban, dan jaring; (2) laporkan nilai, satuan, lokasi, serta gambar kontur; (3) nyatakan asumsi, pemeriksaan, dan batas kesimpulan.</p>
<h4>Contoh &amp; latihan</h4><p>Model dengan |u|max = 2 mm, σ_vm,max = 80 MPa, dan σ_y = 200 MPa memiliki n = 2,5; latihan: tulis satu kalimat kesimpulan beserta batasnya.</p>
<h4>Batas Cakupan</h4><p>Pelaporan ini tidak menggantikan uji fisik, sertifikasi, atau analisis kelelahan.</p>
<h4>Keterkaitan</h4><p>Bab ini melengkapi pemodelan dasar dan menjadi dasar evaluasi desain pada bab terkait.</p>
<h4>Kesalahan umum</h4><p>Melaporkan kontur tanpa skala, satuan, kondisi batas, atau asumsi membuat hasil sulit ditafsirkan.</p>
<p><strong>Sumber:</strong> ASME V&amp;V 10 (2019); Dassault Systemes (2025).</p>
</details>
</details>

<details>
<summary><h2>Bab 8: Pembacaan Peta Warna Tegangan dan Lokasi Konsentrasi pada Model</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas interpretasi kontur tegangan, nilai ekstrem, dan konsentrasi tegangan pada hasil FEA.</p>

<details><summary><h3>A. Membaca Skala dan Kontur Tegangan</h3></summary>
<p><strong>Catatan:</strong> Warna harus dibaca bersama legenda, satuan, jenis tegangan, dan lokasi pada model. Nilai puncak perlu diperiksa, bukan disimpulkan dari warna saja.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menafsirkan peta kontur tegangan secara konsisten dan membedakan nilai nominal dari nilai lokal yang meningkat akibat geometri.</p>
<h4>Poin bahasan</h4><p>Legenda dan rentang nilai; satuan; kontur nodal atau elemen; komponen yang ditampilkan; serta kesetaraan skala saat membandingkan plot.</p>
<h4>Definisi &amp; notasi</h4><p>Tegangan normal dilambangkan σ dan tegangan geser τ, umumnya dalam Pa atau MPa. Warna memetakan nilai pada legenda, bukan ukuran fisik tersendiri. σ_nom adalah tegangan nominal, sedangkan K_t menyatakan faktor konsentrasi tegangan.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk contoh pelat berlubang, σ_maks = K_t σ_nom. Dengan σ_nom = 45 MPa dan K_t = 2,4, diperoleh σ_maks = 108 MPa. Pilih komponen tegangan, periksa satuan dan rentang legenda, lalu cocokkan lokasi nilai maksimum dengan geometri lubang.</p>
<h4>Contoh &amp; latihan</h4><p>Pelat berlubang memiliki tegangan nominal 45 MPa dan K_t = 2,4, sehingga tegangan maksimum teoritisnya 108 MPa. Latihan: tentukan apakah kontur hasil simulasi menunjukkan peningkatan lokal di tepi lubang dan catat nilai serta satuannya.</p>
<h4>Batas Cakupan</h4><p>Fokus pada pembacaan dan pemeriksaan hasil kontur, bukan penurunan faktor konsentrasi, teori kegagalan material, analisis nonlinier, atau CFD.</p>
<h4>Keterkaitan</h4><p>Pembacaan skala ini menjadi dasar pemeriksaan nilai puncak dan lokasi konsentrasi tegangan pada subbab B.</p>
<h4>Kesalahan umum</h4><p>Membandingkan warna tanpa memastikan skala dan satuan sama; menyamakan tegangan nominal dengan maksimum; atau mengabaikan lokasi lubang dan jenis kontur.</p>
<p><strong>Sumber:</strong> Logan (2017), pembahasan analisis tegangan dengan metode elemen hingga; Kurowski (2022), pembahasan interpretasi hasil analisis tegangan.</p>
</details>

<details><summary><h3>B. Tegangan von Mises dan Nilai Ekstrem</h3></summary>
<p><strong>Catatan:</strong> Tegangan von Mises merangkum keadaan tegangan untuk penilaian awal bahan ulet.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali nilai ekuivalen dan lokasi maksimum pada hasil model.</p>
<h4>Poin bahasan</h4><p>Tegangan ekuivalen; nilai maksimum dan minimum; faktor keamanan; pemeriksaan satuan</p>
<h4>Definisi &amp; notasi</h4><p>σ<sub>vM</sub> adalah tegangan von Mises dalam Pa atau MPa. Nilainya dibandingkan dengan batas luluh yang relevan, bukan langsung dianggap sebagai kegagalan.</p>
<h4>Rumus &amp; prosedur</h4><p>σ<sub>vM</sub> = √{[(σ₁−σ₂)²+(σ₂−σ₃)²+(σ₃−σ₁)²]/2}. 1) Tampilkan σ<sub>vM</sub>; 2) catat maksimum; 3) bandingkan dengan batas luluh.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk σ₁ = 100 MPa, σ₂ = σ₃ = 0, σ<sub>vM</sub> = 100 MPa. Latihan: hitung σ<sub>vM</sub> saat σ₁ = 80 MPa dan σ₂ = 20 MPa, σ₃ = 0.</p>
<h4>Batas Cakupan</h4><p>Perbandingan sederhana ini tidak menggantikan kriteria kegagalan khusus atau pembahasan material Buku 22.</p>
<h4>Keterkaitan</h4><p>Nilai ekstrem ditafsirkan bersama konsentrasi pada subbab C.</p>
<h4>Kesalahan umum</h4><p>Menganggap satu nilai maksimum sebagai bukti tunggal bahwa desain gagal.</p>
<p><strong>Sumber:</strong> Cook et al. (2001); Kurowski (2022).</p>
</details>

<details><summary><h3>C. Mengenali Konsentrasi Tegangan</h3></summary>
<p><strong>Catatan:</strong> Perubahan geometri dapat menghasilkan gradien tegangan lokal yang tajam.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengidentifikasi lokasi yang perlu diperiksa lebih teliti.</p>
<h4>Poin bahasan</h4><p>Lubang dan takik; sudut tajam; perubahan penampang; gradien lokal</p>
<h4>Definisi &amp; notasi</h4><p>Faktor konsentrasi tegangan K<sub>t</sub> adalah rasio tegangan lokal terhadap tegangan nominal. Keduanya harus memakai komponen dan satuan yang konsisten.</p>
<h4>Rumus &amp; prosedur</h4><p>K<sub>t</sub> = σ<sub>maks</sub>/σ<sub>nom</sub>. 1) Temukan perubahan geometri; 2) periksa kontur lokal; 3) bandingkan tegangan puncak dan nominal.</p>
<h4>Contoh &amp; latihan</h4><p>Jika σ<sub>maks</sub> = 150 MPa dan σ<sub>nom</sub> = 50 MPa, K<sub>t</sub> = 3. Latihan: hitung K<sub>t</sub> untuk 120 MPa dan 40 MPa.</p>
<h4>Batas Cakupan</h4><p>Bab ini tidak membahas mekanika retak, kelelahan, atau respons nonlinier.</p>
<h4>Keterkaitan</h4><p>Lokasi konsentrasi perlu diuji terhadap kepekaan mesh pada subbab D.</p>
<h4>Kesalahan umum</h4><p>Menyamakan puncak pada sudut tajam dengan tegangan fisik yang sudah terverifikasi.</p>
<p><strong>Sumber:</strong> Logan (2017); ASME V&amp;V 10 (2019).</p>
</details>

<details><summary><h3>D. Memeriksa Puncak dengan Konvergensi Mesh</h3></summary>
<p><strong>Catatan:</strong> Penghalusan mesh membantu menilai kestabilan hasil, bukan otomatis menjamin kebenaran model.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memeriksa apakah nilai tegangan penting berubah saat mesh diperhalus.</p>
<h4>Poin bahasan</h4><p>Ukuran elemen; lokasi evaluasi; perubahan nilai; singularitas potensial</p>
<h4>Definisi &amp; notasi</h4><p>Konvergensi mesh tercapai secara praktis bila besaran yang dipantau berubah kecil dengan penghalusan bertahap. Persentase perubahan dinyatakan dalam %.</p>
<h4>Rumus &amp; prosedur</h4><p>Δ% = |σ₂−σ₁|/|σ₁| × 100%. 1) Catat hasil mesh awal; 2) perhalus mesh; 3) bandingkan nilai di lokasi dan besaran yang sama.</p>
<h4>Contoh &amp; latihan</h4><p>Nilai berubah dari 100 MPa ke 105 MPa, sehingga Δ% = 5%. Latihan: hitung perubahan dari 80 MPa ke 84 MPa.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup prosedur verifikasi formal Buku 32 atau analisis nonlinier dan CFD.</p>
<h4>Keterkaitan</h4><p>Gunakan hasil pemeriksaan ini sebelum menyusun laporan pada subbab E.</p>
<h4>Kesalahan umum</h4><p>Menyatakan konvergensi hanya karena plot terlihat halus.</p>
<p><strong>Sumber:</strong> NAFEMS (2024); ASME V&amp;V 10 (2019).</p>
</details>

<details><summary><h3>E. Pelaporan dan Interpretasi Hasil</h3></summary>
<p><strong>Catatan:</strong> Laporan yang baik menyertakan konteks agar peta warna dapat ditinjau ulang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyajikan temuan tegangan dengan informasi minimum yang dapat diperiksa.</p>
<h4>Poin bahasan</h4><p>Besaran dan satuan; rentang legenda; lokasi puncak; kondisi batas dan mesh</p>
<h4>Definisi &amp; notasi</h4><p>Nilai tegangan harus disertai komponen atau kriteria, satuan, serta lokasi. Kondisi batas dan ukuran mesh memberi konteks bagi pembaca.</p>
<h4>Rumus &amp; prosedur</h4><p>σ<sub>vM</sub>/σ<sub>y</sub> adalah rasio pemanfaatan sederhana. 1) Cantumkan pengaturan plot; 2) tandai lokasi kritis; 3) nyatakan asumsi dan batas interpretasi.</p>
<h4>Contoh &amp; latihan</h4><p>σ<sub>vM</sub> = 120 MPa dan σ<sub>y</sub> = 240 MPa memberi rasio 0,5. Latihan: tulis keterangan plot untuk hasil 90 MPa dengan satuan dan lokasi.</p>
<h4>Batas Cakupan</h4><p>Pelaporan ini bukan validasi menyeluruh Buku 30–31 atau pengganti pengujian fisik.</p>
<h4>Keterkaitan</h4><p>Rangkuman laporan menghubungkan pembacaan kontur dengan pemeriksaan model pada bab terkait.</p>
<h4>Kesalahan umum</h4><p>Menyajikan gambar tanpa legenda, satuan, atau informasi kondisi analisis.</p>
<p><strong>Sumber:</strong> ASME V&amp;V 10 (2019); Dassault Systemes (2025).</p>
</details>
</details>

<details>
<summary><h2>Bab 9: Pemeriksaan Reaksi Tumpuan terhadap Keseimbangan Gaya Luar</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pemeriksaan reaksi tumpuan model FEA statis terhadap keseimbangan gaya dan momen luar.</p>

<details><summary><h3>A. Keseimbangan Gaya Translasi pada Model FEA</h3></summary>
<p><strong>Catatan:</strong> Periksa jumlah gaya reaksi dan gaya terapan pada setiap arah global.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memastikan gaya luar model seimbang pada sumbu global.</p>
<h4>Poin bahasan</h4><p>Komponen gaya X, Y, Z; tanda positif dan negatif; resultan gaya; satuan konsisten</p>
<h4>Definisi &amp; notasi</h4><p>R adalah resultan reaksi tumpuan dan F adalah resultan beban terapan; keduanya dinyatakan dalam N.</p>
<h4>Rumus &amp; prosedur</h4><p>ΣR + ΣF = 0. Langkah: 1) Catat semua beban dan reaksi per sumbu. 2) Samakan sistem tanda dan satuan. 3) Hitung residual tiap sumbu.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: beban 1.000 N ke bawah menghasilkan reaksi 1.000 N ke atas. Latihan: periksa keseimbangan untuk beban 600 N ke arah +X.</p>
<h4>Batas Cakupan</h4><p>Pemeriksaan ini mencakup statika linear, bukan respons nonlinier, CFD, atau validasi material yang dibahas pada Buku 30-31.</p>
<h4>Keterkaitan</h4><p>Hasilnya menjadi dasar pemeriksaan momen pada Subbab B.</p>
<h4>Kesalahan umum</h4><p>Mencampur tanda komponen atau membandingkan gaya dalam satuan berbeda dapat memberi residual semu.</p>
<p><strong>Sumber:</strong> Logan (2017), <em>A First Course in the Finite Element Method</em>, edisi ke-6; ASME V&amp;V 10 (2019).</p>
</details>

<details><summary><h3>B. Keseimbangan Momen terhadap Titik Acuan</h3></summary>
<p><strong>Catatan:</strong> Momen reaksi dan beban harus seimbang terhadap titik acuan yang sama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memeriksa kecukupan keseimbangan rotasi model.</p>
<h4>Poin bahasan</h4><p>Jarak tegak lurus; lengan momen; momen terhadap titik acuan; momen reaksi</p>
<h4>Definisi &amp; notasi</h4><p>M adalah momen, r adalah vektor posisi, dan F adalah gaya; satuan momen adalah N·m.</p>
<h4>Rumus &amp; prosedur</h4><p>ΣM₀ = Σ(rᵢ × Fᵢ) + ΣMᵢ = 0. Langkah: 1) Pilih titik acuan. 2) Tentukan lengan dan arah setiap gaya. 3) Bandingkan jumlah momen luar dengan reaksi.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: gaya 100 N pada jarak 2 m memberi momen 200 N·m. Latihan: hitung momen gaya 80 N pada jarak 0,5 m.</p>
<h4>Batas Cakupan</h4><p>Fokusnya keseimbangan momen statis, bukan analisis dinamis atau perpindahan besar nonlinier.</p>
<h4>Keterkaitan</h4><p>Subbab ini melengkapi keseimbangan translasi pada Subbab A.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan arah momen atau memakai jarak sepanjang gaya, bukan jarak tegak lurus, mengubah hasil.</p>
<p><strong>Sumber:</strong> Cook et al. (2001), <em>Concepts and Applications of Finite Element Analysis</em>, edisi ke-4; Logan (2017).</p>
</details>

<details><summary><h3>C. Pembacaan Reaksi pada Kondisi Batas FEA</h3></summary>
<p><strong>Catatan:</strong> Reaksi perlu diambil dari kondisi batas yang benar dan ditafsirkan dengan konvensi tanda yang konsisten.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan cara membaca dan menjumlahkan reaksi nodal dari hasil solver.</p>
<h4>Poin bahasan</h4><p>Derajat kebebasan terkekang; reaksi nodal; sistem koordinat; jumlah reaksi pada kelompok tumpuan</p>
<h4>Definisi &amp; notasi</h4><p>Rᵢ adalah reaksi pada simpul i dalam arah derajat kebebasan terkekang; satuannya N atau N·m untuk rotasi.</p>
<h4>Rumus &amp; prosedur</h4><p>Rₜ = ΣᵢRᵢ. Langkah: 1) Pilih kasus beban dan hasil yang sesuai. 2) Tampilkan reaksi pada tumpuan yang ditetapkan. 3) Jumlahkan komponen pada sumbu global.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: dua reaksi vertikal 300 N dan 700 N memberi Rₜ = 1.000 N. Latihan: jumlahkan reaksi 250 N, 250 N, dan 500 N.</p>
<h4>Batas Cakupan</h4><p>Pengambilan hasil bergantung pada perangkat lunak; persiapan geometri dan meshing dirujuk terpisah pada Buku 22.</p>
<h4>Keterkaitan</h4><p>Reaksi yang telah dijumlahkan digunakan pada pemeriksaan beban majemuk di Subbab D.</p>
<h4>Kesalahan umum</h4><p>Menjumlahkan reaksi dari kelompok tumpuan atau sistem koordinat yang berbeda tanpa transformasi menghasilkan interpretasi keliru.</p>
<p><strong>Sumber:</strong> Kurowski (2022), <em>Finite Element Analysis for Design Engineers</em>, edisi ke-3; FreeCAD Documentation (2026), <em>FEM Geometry Preparation and Meshing</em>.</p>
</details>

<details><summary><h3>D. Keseimbangan untuk Beban dan Tumpuan Majemuk</h3></summary>
<p><strong>Catatan:</strong> Semua beban terapan dan reaksi dari seluruh tumpuan harus masuk dalam satu neraca.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memeriksa keseimbangan model dengan beberapa gaya atau lokasi tumpuan.</p>
<h4>Poin bahasan</h4><p>Beban titik; beban terdistribusi; gaya ekuivalen; kontribusi tiap tumpuan</p>
<h4>Definisi &amp; notasi</h4><p>Fⱼ adalah gaya ekuivalen beban ke-j dan Rₖ adalah reaksi tumpuan ke-k; satuannya N.</p>
<h4>Rumus &amp; prosedur</h4><p>ΣₖRₖ + ΣⱼFⱼ = 0. Langkah: 1) Ubah beban terdistribusi menjadi resultan dan titik kerjanya. 2) Catat semua beban serta reaksi. 3) Uji keseimbangan gaya dan momen.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: beban merata 200 N/m sepanjang 3 m setara dengan 600 N. Latihan: tentukan resultan beban 150 N/m sepanjang 2 m.</p>
<h4>Batas Cakupan</h4><p>Beban dibahas sebagai beban statis ekuivalen, bukan simulasi aliran CFD atau analisis kontak nonlinier.</p>
<h4>Keterkaitan</h4><p>Resultan beban pada subbab ini mendukung pemeriksaan residual pada Subbab E.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan posisi resultan beban terdistribusi dapat membuat gaya seimbang tetapi momen tidak seimbang.</p>
<p><strong>Sumber:</strong> Cook et al. (2001); Kurowski (2022).</p>
</details>

<details><summary><h3>E. Residual Gaya dan Toleransi Pemeriksaan</h3></summary>
<p><strong>Catatan:</strong> Residual mengukur selisih antara gaya luar yang diterapkan dan reaksi yang dihitung.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menilai apakah ketidakseimbangan numerik cukup kecil untuk pemeriksaan model.</p>
<h4>Poin bahasan</h4><p>Residual absolut; residual relatif; toleransi; pembulatan angka hasil</p>
<h4>Definisi &amp; notasi</h4><p>ε adalah residual relatif dan R adalah jumlah reaksi; ε tak berdimensi sedangkan residual absolut bersatuan N.</p>
<h4>Rumus &amp; prosedur</h4><p>ε = |ΣR + ΣF| / max(|ΣF|, Fref). Langkah: 1) Hitung residual bertanda. 2) Normalisasi dengan gaya acuan yang tidak nol. 3) Bandingkan dengan toleransi yang ditetapkan dan catat nilainya.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: residual 0,5 N terhadap gaya acuan 1.000 N memberi ε = 0,0005 atau 0,05%. Latihan: hitung ε untuk residual 2 N dan acuan 500 N.</p>
<h4>Batas Cakupan</h4><p>Toleransi bukan pengganti verifikasi solver atau validasi fisik sebagaimana cakupan ASME V&amp;V 10.</p>
<h4>Keterkaitan</h4><p>Nilai residual menjadi masukan diagnosis pada Subbab F.</p>
<h4>Kesalahan umum</h4><p>Menggunakan gaya acuan nol atau terlalu kecil membuat residual relatif tidak bermakna.</p>
<p><strong>Sumber:</strong> ASME V&amp;V 10 (2019), <em>Standard for Verification and Validation in Computational Solid Mechanics</em>; NAFEMS (2024), <em>FEA Knowledge Base</em>.</p>
</details>

<details><summary><h3>F. Diagnosis Ketidakseimbangan dan Pelaporan</h3></summary>
<p><strong>Catatan:</strong> Residual besar perlu ditelusuri sebelum hasil FEA digunakan untuk keputusan rekayasa.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun pemeriksaan ulang yang sistematis dan laporan keseimbangan yang dapat ditelusuri.</p>
<h4>Poin bahasan</h4><p>Beban terlewat; tumpuan tidak sesuai; arah sumbu; satuan dan pembulatan</p>
<h4>Definisi &amp; notasi</h4><p>ΔF adalah residual gaya dan ΔM adalah residual momen; keduanya masing-masing bersatuan N dan N·m.</p>
<h4>Rumus &amp; prosedur</h4><p>ΔF = ΣR + ΣF. Langkah: 1) Periksa ulang kasus beban, unit, dan sumbu. 2) Periksa cakupan tumpuan serta derajat kebebasannya. 3) Catat gaya, momen, residual, dan toleransi.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: beban 2.000 N dan reaksi 1.960 N memberi ΔF = −40 N. Latihan: sebutkan dua pemeriksaan untuk menelusuri selisih itu.</p>
<h4>Batas Cakupan</h4><p>Diagnosis dibatasi pada keseimbangan model statis; perubahan mesh dan konvergensi dibahas terpisah dalam materi NAFEMS.</p>
<h4>Keterkaitan</h4><p>Subbab ini merangkum pemeriksaan gaya, momen, dan residual dari Subbab A-E.</p>
<h4>Kesalahan umum</h4><p>Menganggap hasil tegangan masuk akal sebagai bukti bahwa keseimbangan gaya telah terpenuhi adalah keliru.</p>
<p><strong>Sumber:</strong> NAFEMS (2024), <em>The Importance of Mesh Convergence</em>; Dassault Systemes (2025), <em>SOLIDWORKS Simulation Modeling Practices</em>.</p>
</details>
</details>

<details>
<summary><h2>Bab 10: Validasi Hasil FEA terhadap Hitungan Tangan Balok dan Poros Sederhana</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan hasil FEA dengan solusi analitis untuk memeriksa model, tegangan, perpindahan, dan konvergensi.</p>

<details><summary><h3>A. Menetapkan Tolok Ukur Analitis</h3></summary>
<p><strong>Catatan:</strong> Validasi dimulai dari model sederhana dengan solusi tangan yang diketahui.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan tolok ukur yang sepadan dengan model FEA.</p>
<h4>Poin bahasan</h4><p>geometri ideal; asumsi material; kondisi batas; besaran pembanding</p>
<h4>Definisi &amp; notasi</h4><p>FEA adalah analisis numerik elemen hingga; E ialah modulus elastisitas (Pa), dan ν ialah rasio Poisson (tanpa satuan).</p>
<h4>Rumus &amp; prosedur</h4><p>Galat relatif = |x<sub>FEA</sub> − x<sub>analitis</sub>|/|x<sub>analitis</sub>| × 100%. 1) Tetapkan asumsi; 2) hitung solusi tangan; 3) bandingkan besaran sejenis.</p>
<h4>Contoh &amp; latihan</h4><p>Jika nilai tangan 10 mm dan FEA 9,8 mm, galatnya 2%. Latihan: hitung galat untuk 12 mm dan 11,4 mm.</p>
<h4>Batas Cakupan</h4><p>Dasar metode elemen hingga dirujuk ke Buku 22, sedangkan bab ini membatasi pembahasan pada elastisitas linear sederhana.</p>
<h4>Keterkaitan</h4><p>Tolok ukur ini digunakan pada subbab B–G.</p>
<h4>Kesalahan umum</h4><p>Membandingkan komponen, titik, atau satuan yang berbeda menghasilkan kesimpulan keliru.</p>
<p><strong>Sumber:</strong> ASME V&amp;V 10 (2019); Logan (2017).</p>
</details>

<details><summary><h3>B. Memeriksa Kondisi Batas dan Pembebanan Balok</h3></summary>
<p><strong>Catatan:</strong> Tumpuan dan beban harus sesuai antara model analitis dan model FEA.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memastikan model balok sederhana merepresentasikan kasus hitungan tangan.</p>
<h4>Poin bahasan</h4><p>tumpuan sendi-rol; gaya terpusat; reaksi tumpuan; keseimbangan statis</p>
<h4>Definisi &amp; notasi</h4><p>R<sub>A</sub> dan R<sub>B</sub> ialah reaksi tumpuan (N); P ialah gaya (N), dan L ialah bentang (m).</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk gaya tengah, R<sub>A</sub> = R<sub>B</sub> = P/2. 1) Gambar diagram benda bebas; 2) terapkan keseimbangan; 3) cocokkan arah dan lokasi beban pada FEA.</p>
<h4>Contoh &amp; latihan</h4><p>Balok dengan P = 1.000 N memiliki reaksi 500 N pada tiap tumpuan. Latihan: tentukan reaksi untuk P = 800 N di tengah bentang.</p>
<h4>Batas Cakupan</h4><p>Pemodelan beban kompleks dan kontak dibahas di luar cakupan; geometri persiapan lanjut terkait Buku 30–31.</p>
<h4>Keterkaitan</h4><p>Reaksi yang benar menjadi prasyarat perhitungan momen pada subbab C.</p>
<h4>Kesalahan umum</h4><p>Mengunci semua derajat kebebasan pada tumpuan dapat membuat model terlalu kaku.</p>
<p><strong>Sumber:</strong> Cook et al. (2001); Kurowski (2022).</p>
</details>

<details><summary><h3>C. Validasi Tegangan Lentur Balok</h3></summary>
<p><strong>Catatan:</strong> Tegangan lentur dibandingkan pada lokasi dan penampang yang sama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memeriksa tegangan lentur FEA terhadap teori balok elastis.</p>
<h4>Poin bahasan</h4><p>momen maksimum; momen inersia; serat terluar; tegangan puncak</p>
<h4>Definisi &amp; notasi</h4><p>M ialah momen lentur (N·m), c jarak ke serat terluar (m), dan I momen inersia luas (m<sup>4</sup>).</p>
<h4>Rumus &amp; prosedur</h4><p>σ = Mc/I. 1) Hitung M; 2) tentukan I dan c; 3) bandingkan σ dengan tegangan FEA pada penampang terkait.</p>
<h4>Contoh &amp; latihan</h4><p>Balok sederhana, P = 1.000 N di tengah, L = 1 m, penampang 20 × 40 mm: M maks = 250 N·m dan σ maks ≈ 46,9 MPa. Latihan: hitung σ jika P menjadi 800 N.</p>
<h4>Batas Cakupan</h4><p>Rumus berlaku untuk elastisitas linear dan balok langsing; plastisitas serta nonlinier tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Hasil tegangan dilengkapi pemeriksaan perpindahan pada subbab D.</p>
<h4>Kesalahan umum</h4><p>Nilai tegangan puncak di sudut tajam atau tumpuan tidak selalu sebanding dengan tegangan nominal teori.</p>
<p><strong>Sumber:</strong> Logan (2017); Kurowski (2022).</p>
</details>

<details><summary><h3>D. Validasi Perpindahan Balok</h3></summary>
<p><strong>Catatan:</strong> Perpindahan memberi pemeriksaan global terhadap kekakuan model.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membandingkan lendutan maksimum FEA dengan solusi analitis.</p>
<h4>Poin bahasan</h4><p>lendutan tengah; modulus elastisitas; kondisi tumpuan; satuan konsisten</p>
<h4>Definisi &amp; notasi</h4><p>δ ialah lendutan (m), E modulus elastisitas (Pa), dan penampang persegi panjang memiliki I = bh<sup>3</sup>/12 (m<sup>4</sup>).</p>
<h4>Rumus &amp; prosedur</h4><p>δ<sub>maks</sub> = PL<sup>3</sup>/(48EI) untuk gaya tengah. 1) Masukkan P, L, E, I; 2) hitung lendutan; 3) bandingkan komponen vertikal di tengah bentang.</p>
<h4>Contoh &amp; latihan</h4><p>Dengan data subbab C dan E = 200 GPa, δ maks ≈ 0,977 mm. Latihan: hitung lendutan untuk P = 800 N pada geometri yang sama.</p>
<h4>Batas Cakupan</h4><p>Rumus mengasumsikan balok elastis dan lendutan kecil; teori balok lanjut tidak dibahas di sini.</p>
<h4>Keterkaitan</h4><p>Perbedaan perpindahan dapat menunjukkan kekakuan atau kondisi batas yang keliru.</p>
<h4>Kesalahan umum</h4><p>Membandingkan perpindahan total dengan hanya satu komponen arah dapat menyesatkan.</p>
<p><strong>Sumber:</strong> Cook et al. (2001); Logan (2017).</p>
</details>

<details><summary><h3>E. Validasi Torsi Poros Silinder</h3></summary>
<p><strong>Catatan:</strong> Poros bulat pejal menyediakan kasus pembanding analitis untuk torsi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memeriksa tegangan geser akibat torsi pada poros sederhana.</p>
<h4>Poin bahasan</h4><p>torsi; momen kutub; jari-jari poros; distribusi tegangan</p>
<h4>Definisi &amp; notasi</h4><p>T ialah torsi (N·m), r jari-jari (m), J momen inersia kutub (m<sup>4</sup>), dan τ tegangan geser (Pa).</p>
<h4>Rumus &amp; prosedur</h4><p>τ = Tr/J, dengan J = πd<sup>4</sup>/32 untuk poros pejal. 1) Tentukan T dan d; 2) hitung J; 3) bandingkan tegangan di permukaan poros.</p>
<h4>Contoh &amp; latihan</h4><p>Poros d = 20 mm dengan T = 100 N·m memiliki τ_maks ≈ 63,7 MPa. Latihan: hitung τ untuk T = 80 N·m.</p>
<h4>Batas Cakupan</h4><p>Kasus dibatasi pada poros bulat pejal elastis; poros beralur dan perilaku nonlinier tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Perbandingan ini memperluas validasi dari lentur balok ke pembebanan poros.</p>
<h4>Kesalahan umum</h4><p>Menggunakan diameter sebagai jari-jari menggandakan tegangan hasil hitungan.</p>
<p><strong>Sumber:</strong> Kurowski (2022); Logan (2017).</p>
</details>

<details><summary><h3>F. Menilai Pengaruh Mesh dan Konvergensi</h3></summary>
<p><strong>Catatan:</strong> Hasil perlu diuji terhadap perubahan ukuran elemen.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menilai apakah hasil utama cukup stabil saat mesh diperhalus.</p>
<h4>Poin bahasan</h4><p>ukuran elemen; hasil perpindahan; tegangan nominal; konvergensi</p>
<h4>Definisi &amp; notasi</h4><p>Mesh ialah pembagian geometri menjadi elemen; Δx menyatakan ukuran karakteristik elemen (m), dan x hasil yang dipantau.</p>
<h4>Rumus &amp; prosedur</h4><p>Perubahan relatif = |x<sub>halus</sub> − x<sub>kasar</sub>|/|x<sub>halus</sub>| × 100%. 1) Buat mesh awal; 2) perkecil Δx; 3) bandingkan hasil pada lokasi dan definisi sama.</p>
<h4>Contoh &amp; latihan</h4><p>Jika lendutan berubah dari 0,98 mm menjadi 0,97 mm, perubahan relatif ≈ 1,03%. Latihan: hitung perubahan dari 50 MPa menjadi 48 MPa.</p>
<h4>Batas Cakupan</h4><p>Konvergensi tidak membuktikan ketepatan model fisik; praktik pembuatan mesh lanjut terkait Buku 32.</p>
<h4>Keterkaitan</h4><p>Uji ini mendukung evaluasi galat pada subbab G.</p>
<h4>Kesalahan umum</h4><p>Memperhalus mesh tanpa memantau besaran yang relevan tidak membuktikan konvergensi.</p>
<p><strong>Sumber:</strong> NAFEMS (2024); ASME V&amp;V 10 (2019).</p>
</details>

<details><summary><h3>G. Menafsirkan Selisih dan Menyusun Kesimpulan</h3></summary>
<p><strong>Catatan:</strong> Selisih hasil ditelusuri sebelum model dinyatakan layak untuk tujuan analisis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengidentifikasi penyebab perbedaan FEA dan hitungan tangan secara sistematis.</p>
<h4>Poin bahasan</h4><p>asumsi teori; kondisi batas; satuan; mesh dan lokasi evaluasi</p>
<h4>Definisi &amp; notasi</h4><p>Validasi membandingkan prediksi model dengan acuan; e ialah galat relatif (%), sedangkan x ialah besaran yang dibandingkan.</p>
<h4>Rumus &amp; prosedur</h4><p>e = |x<sub>FEA</sub> − x<sub>acuan</sub>|/|x<sub>acuan</sub>| × 100%. 1) Verifikasi satuan dan beban; 2) cek asumsi serta batas; 3) catat selisih dan alasan yang teruji.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk acuan lendutan 1,00 mm dan FEA 0,96 mm, e = 4%. Latihan: tuliskan dua pemeriksaan sebelum menerima hasil.</p>
<h4>Batas Cakupan</h4><p>Bab ini tidak membahas validasi eksperimen, CFD, atau analisis nonlinier; prinsip verifikasi lanjutan dirujuk ke Buku 32.</p>
<h4>Keterkaitan</h4><p>Kesimpulan merangkum pemeriksaan balok dan poros pada subbab B–F.</p>
<h4>Kesalahan umum</h4><p>Menerima hasil hanya karena angkanya dekat tanpa memeriksa asumsi dan kesetaraan model adalah keliru.</p>
<p><strong>Sumber:</strong> ASME V&amp;V 10 (2019); NAFEMS (2024).</p>
</details>
</details>

<details>
<summary><h2>Bab 11: Kesalahan Kondisi Batas Terlalu Kaku dan Satuan yang Lazim Terjadi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pemodelan tumpuan, beban, dan satuan yang konsisten dalam FEA linear.</p>

<details><summary><h3>A. Tumpuan Berlebih dan Kekakuan Semu</h3></summary>
<p><strong>Catatan:</strong> Kendala berlebih dapat mengubah respons struktur yang dihitung.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali tumpuan yang membuat model terlalu kaku.</p>
<h4>Poin bahasan</h4><p>Derajat kebebasan terkekang; reaksi tumpuan; distribusi beban; pemeriksaan deformasi</p>
<h4>Definisi &amp; notasi</h4><p>Tumpuan berlebih membatasi gerak yang semestinya mungkin. Reaksi tumpuan ditulis R dalam N.</p>
<h4>Rumus &amp; prosedur</h4><p>Keseimbangan: ΣF = 0. Langkah: (1) tentukan tumpuan fisik; (2) batasi hanya gerak yang sesuai; (3) tinjau reaksi dan bentuk deformasi.</p>
<h4>Contoh &amp; latihan</h4><p>Balok dengan beban 100 N memiliki reaksi total 100 N. Latihan: periksa apakah dua ujung balok sederhana perlu dikekang vertikal saja.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas kontak atau kendala nonlinier; teori dasar struktur dirujuk ke Buku 22.</p>
<h4>Keterkaitan</h4><p>Gunakan bersama subbab B untuk memeriksa kestabilan model.</p>
<h4>Kesalahan umum</h4><p>Mengunci semua arah pada banyak lokasi dapat menekan deformasi dan menaikkan tegangan lokal.</p>
<p><strong>Sumber:</strong> Cook et al. (2001), Concepts and Applications of Finite Element Analysis, 4th ed.</p>
</details>

<details><summary><h3>B. Kendala Gerak Benda Tegar</h3></summary>
<p><strong>Catatan:</strong> Model tanpa pengekangan memadai dapat bergerak sebagai benda tegar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan kendala minimum untuk menstabilkan model.</p>
<h4>Poin bahasan</h4><p>Translasi; rotasi; singularitas matriks; pengekangan minimum</p>
<h4>Definisi &amp; notasi</h4><p>Gerak benda tegar tidak menimbulkan regangan. Perpindahan nodal u dinyatakan dalam m.</p>
<h4>Rumus &amp; prosedur</h4><p>Keseimbangan diskret: K u = F. Langkah: (1) identifikasi gerak bebas; (2) pilih kendala sesuai tumpuan nyata; (3) periksa pesan singularitas dan reaksi.</p>
<h4>Contoh &amp; latihan</h4><p>Batang 1 m dengan E = 200 GPa dan A = 0,001 m² memiliki k aksial = EA/L = 2 × 10⁸ N/m. Latihan: tentukan kendala yang mencegah translasi benda tegar.</p>
<h4>Batas Cakupan</h4><p>Hanya untuk kestabilan model linear, bukan analisis mekanisme atau nonlinier.</p>
<h4>Keterkaitan</h4><p>Subbab A membahas risiko kendala berlebih, sedangkan bab berikutnya membahas pemeriksaan hasil.</p>
<h4>Kesalahan umum</h4><p>Menambah kendala secara acak dapat menghilangkan singularitas sekaligus merusak kondisi fisik.</p>
<p><strong>Sumber:</strong> Logan (2017), A First Course in the Finite Element Method, 6th ed.</p>
</details>

<details><summary><h3>C. Beban dan Perpindahan yang Tidak Konsisten</h3></summary>
<p><strong>Catatan:</strong> Kondisi batas harus mewakili cara struktur ditahan dan dibebani.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memeriksa konsistensi antara beban, tumpuan, dan respons model.</p>
<h4>Poin bahasan</h4><p>Beban titik dan terdistribusi; perpindahan terapan; reaksi; keseimbangan gaya</p>
<h4>Definisi &amp; notasi</h4><p>Beban garis q bersatuan N/m, sedangkan perpindahan u bersatuan m. Beban ekuivalen harus seimbang dengan beban terapan.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk q seragam, F = qL. Langkah: (1) tetapkan besar dan arah beban; (2) konversi beban terdistribusi; (3) bandingkan jumlah reaksi dengan beban total.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Beban merata q = 300 N/m sepanjang L = 2 m setara dengan gaya total F = 600 N; jika jumlah reaksi vertikal hanya 450 N, berarti terdapat ketidakkonsistenan kondisi batas. Latihan: Hitung gaya ekuivalen untuk q = 250 N/m sepanjang 1,6 m dan periksa kesetimbangannya.</p>
<h4>Batas Cakupan</h4><p>Fokus pada beban statik linear; tidak mencakup dinamika atau CFD.</p>
<h4>Keterkaitan</h4><p>Gunakan pemeriksaan ini bersama subbab A dan E.</p>
<h4>Kesalahan umum</h4><p>Menerapkan perpindahan nol di seluruh permukaan yang seharusnya dapat berdeformasi menghasilkan respons terlalu kaku.</p>
<p><strong>Sumber:</strong> Kurowski (2022), Finite Element Analysis for Design Engineers, 3rd ed.</p>
</details>

<details><summary><h3>D. Kesalahan Satuan dan Skala Model</h3></summary>
<p><strong>Catatan:</strong> Sistem satuan yang tidak konsisten dapat menghasilkan nilai yang meleset jauh.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjaga konsistensi satuan geometri, material, beban, dan keluaran.</p>
<h4>Poin bahasan</h4><p>Panjang dan luas; modulus elastisitas; gaya; pemeriksaan dimensi</p>
<h4>Definisi &amp; notasi</h4><p>Dalam SI, E bersatuan Pa, panjang m, gaya N, dan tegangan Pa. Pastikan masukan serta keluaran memakai satu sistem yang koheren.</p>
<h4>Rumus &amp; prosedur</h4><p>σ = F/A. Langkah: (1) catat satuan setiap masukan; (2) konversi seluruh nilai ke SI; (3) cocokkan dimensi hasil dengan besaran yang diminta.</p>
<h4>Contoh &amp; latihan</h4><p>F = 1.000 N pada A = 0,01 m² memberi σ = 100.000 Pa. Latihan: ubah 200 GPa menjadi Pa.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas konversi satuan khusus perangkat lunak atau model multiphysics.</p>
<h4>Keterkaitan</h4><p>Subbab C memakai satuan beban dan subbab E memeriksa kewajaran hasil.</p>
<h4>Kesalahan umum</h4><p>Memasukkan geometri dalam mm dan modulus dalam Pa tanpa konversi dapat mengubah skala respons.</p>
<p><strong>Sumber:</strong> Logan (2017), A First Course in the Finite Element Method, 6th ed.</p>
</details>

<details><summary><h3>E. Pemeriksaan Kewajaran Kondisi Batas dan Hasil</h3></summary>
<p><strong>Catatan:</strong> Pemeriksaan sederhana membantu menemukan kendala dan satuan yang keliru.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memvalidasi respons model sebelum menggunakannya untuk keputusan desain.</p>
<h4>Poin bahasan</h4><p>Keseimbangan reaksi; bentuk deformasi; tegangan; pemeriksaan satuan</p>
<h4>Definisi &amp; notasi</h4><p>Galat keseimbangan relatif dapat dinilai dengan ε = |ΣR − ΣF|/|ΣF|. ε tidak bersatuan.</p>
<h4>Rumus &amp; prosedur</h4><p>ε = |ΣR − ΣF|/|ΣF|. Langkah: (1) jumlahkan reaksi; (2) bandingkan dengan beban; (3) tinjau deformasi dan satuan keluaran.</p>
<h4>Contoh &amp; latihan</h4><p>Beban 500 N dan reaksi 498 N memberi ε = 0,004 atau 0,4%. Latihan: hitung ε jika reaksi 490 N.</p>
<h4>Batas Cakupan</h4><p>Pemeriksaan ini bukan pengganti validasi eksperimental, analisis nonlinier, atau kajian Buku 30–32.</p>
<h4>Keterkaitan</h4><p>Merangkum pemeriksaan pada subbab A–D dan mendukung kajian konvergensi.</p>
<h4>Kesalahan umum</h4><p>Keseimbangan gaya yang baik saja tidak membuktikan bahwa kondisi batas atau tegangan lokal sudah benar.</p>
<p><strong>Sumber:</strong> ASME V&amp;V 10 (2019), Standard for Verification and Validation in Computational Solid Mechanics; NAFEMS (2024), FEA Knowledge Base.</p>
</details>
</details>

<details>
<summary><h2>Bab 12: Model Kontak Sederhana antar Dua Komponen Tingkat Pengantar</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan pemodelan kontak dasar, asumsi, dan pemeriksaan hasil pada analisis FEA.</p>

<details><summary><h3>A. Idealisasi dan Kondisi Kontak</h3></summary>
<p><strong>Catatan:</strong> Kontak menghubungkan respons dua permukaan tanpa menyatukannya secara permanen.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan asumsi kontak yang sesuai untuk model pengantar.</p>
<h4>Poin bahasan</h4><p>permukaan berpasangan; celah awal; penetrasi; pemisahan dan sentuhan</p>
<h4>Definisi &amp; notasi</h4><p>Jarak normal bertanda g menyatakan celah (m); g positif berarti terpisah, sedangkan g nol menandai sentuhan.</p>
<h4>Rumus &amp; prosedur</h4><p>Kontak keras ideal: g ≥ 0, p ≥ 0, gp = 0. Langkah: 1) pilih permukaan; 2) periksa celah awal; 3) tetapkan asumsi kontak.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: celah awal 0,2 mm = 0,0002 m menunjukkan permukaan terpisah. Latihan: tentukan kondisi untuk g = 0.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas teori struktur umum Buku 22 atau kontak lanjut dan aliran CFD pada Buku 30-32.</p>
<h4>Keterkaitan</h4><p>Menjadi dasar pemilihan pasangan permukaan pada subbab B.</p>
<h4>Kesalahan umum</h4><p>Menganggap dua permukaan yang berdekatan pasti sudah bersentuhan.</p>
<p><strong>Sumber:</strong> Cook et al. (2001), <em>Concepts and Applications of Finite Element Analysis</em>, edisi ke-4.</p>
</details>

<details><summary><h3>B. Pasangan Permukaan dan Arah Normal</h3></summary>
<p><strong>Catatan:</strong> Definisi pasangan dan arah normal memengaruhi deteksi kontak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyiapkan geometri kontak dua komponen secara konsisten.</p>
<h4>Poin bahasan</h4><p>permukaan target dan kontak; orientasi normal; celah dan tumpang tindih awal; pemeriksaan geometri</p>
<h4>Definisi &amp; notasi</h4><p>Vektor satuan normal n menunjuk tegak lurus permukaan (tanpa satuan); arah relatif kedua permukaan harus diperiksa.</p>
<h4>Rumus &amp; prosedur</h4><p>Komponen normal perpindahan relatif: u<sub>n</sub> = (u<sub>2</sub> − u<sub>1</sub>) · n. Langkah: 1) pilih muka; 2) periksa normal; 3) tinjau celah awal.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: jika u<sub>2</sub> − u<sub>1</sub> = 0,1 mm sepanjang n, perpindahan normal relatifnya 0,0001 m. Latihan: periksa arah n pada dua muka berhadapan.</p>
<h4>Batas Cakupan</h4><p>Penyederhanaan ini tidak membahas perbaikan geometri tingkat lanjut atau aliran CFD.</p>
<h4>Keterkaitan</h4><p>Pasangan yang telah diperiksa digunakan dalam formulasi normal pada subbab C.</p>
<h4>Kesalahan umum</h4><p>Normal yang terbalik dapat mengubah interpretasi celah dan arah gaya.</p>
<p><strong>Sumber:</strong> FreeCAD Documentation (2026), <em>FEM Geometry Preparation and Meshing (CalculiX/Gmsh)</em>.</p>
</details>

<details><summary><h3>C. Kontak Normal dengan Metode Penalti</h3></summary>
<p><strong>Catatan:</strong> Metode penalti memberi respons ketika permukaan mengalami penetrasi numerik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami hubungan sederhana antara penetrasi dan tekanan kontak.</p>
<h4>Poin bahasan</h4><p>penetrasi numerik; kekakuan penalti; tekanan normal; kompromi akurasi dan kestabilan</p>
<h4>Definisi &amp; notasi</h4><p>Penetrasi δ dinyatakan dalam m, tekanan p dalam Pa, dan kekakuan penalti k dalam Pa/m.</p>
<h4>Rumus &amp; prosedur</h4><p>p = k max(0, δ). Langkah: 1) jalankan solusi; 2) ukur penetrasi; 3) tinjau tekanan dan sensitivitas k.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: k = 1 × 10<sup>9</sup> Pa/m dan δ = 1 × 10<sup>−6</sup> m memberi p = 1 × 10<sup>3</sup> Pa. Latihan: hitung p untuk δ = 2 × 10<sup>−6</sup> m pada k yang sama.</p>
<h4>Batas Cakupan</h4><p>Model ini pengantar, bukan pembahasan lengkap kontak nonlinier atau CFD.</p>
<h4>Keterkaitan</h4><p>Tekanan normal menjadi dasar pilihan asumsi gesekan pada subbab D.</p>
<h4>Kesalahan umum</h4><p>Kekakuan penalti terlalu besar dapat menyulitkan konvergensi, sedangkan nilai terlalu kecil dapat membiarkan penetrasi berlebihan.</p>
<p><strong>Sumber:</strong> Kurowski (2022), <em>Finite Element Analysis for Design Engineers</em>, edisi ke-3.</p>
</details>

<details><summary><h3>D. Kontak Tanpa Gesekan</h3></summary>
<p><strong>Catatan:</strong> Asumsi tanpa gesekan membatasi gaya antarmuka pada arah normal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menggunakan model tanpa gesekan sebagai penyederhanaan awal.</p>
<h4>Poin bahasan</h4><p>gaya normal; gerak tangensial bebas; asumsi permukaan; batas interpretasi</p>
<h4>Definisi &amp; notasi</h4><p>Gaya tangensial kontak T dalam N dianggap nol; gaya normal N dalam N dapat menahan penetrasi.</p>
<h4>Rumus &amp; prosedur</h4><p>T = 0. Langkah: 1) pilih tanpa gesekan; 2) terapkan beban dan tumpuan; 3) periksa gerak relatif serta reaksi.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: gaya normal 100 N dengan asumsi tanpa gesekan memberi T = 0 N. Latihan: jelaskan perubahan asumsi jika permukaan kasar.</p>
<h4>Batas Cakupan</h4><p>Gesekan terperinci dan kontak lanjut berada di luar lingkup pengantar ini.</p>
<h4>Keterkaitan</h4><p>Asumsi ini digunakan dalam evaluasi solusi pada subbab E.</p>
<h4>Kesalahan umum</h4><p>Menganggap asumsi tanpa gesekan selalu mewakili kondisi fisik sebenarnya.</p>
<p><strong>Sumber:</strong> Dassault Systemes (2025), <em>SOLIDWORKS Simulation Modeling Practices</em>.</p>
</details>

<details><summary><h3>E. Jala, Pengaturan, dan Konvergensi</h3></summary>
<p><strong>Catatan:</strong> Kualitas jala, pengaturan solver, dan definisi keluaran kontak memengaruhi kestabilan hasil. Bandingkan kondisi yang sama agar perubahan dapat dikaitkan dengan pemadatan jala.</p>
<p><strong>Brief:</strong> Gunakan tekanan kontak sebagai metrik pemeriksaan dan catat ukuran elemen serta pengaturan analisis pada setiap tingkat jala.</p>
<h4>Tujuan</h4><p>Memeriksa apakah tekanan kontak cukup stabil saat jala dihaluskan, khususnya pada area kontak yang memiliki gradien tinggi.</p>
<h4>Poin bahasan</h4><p>Ukuran elemen; pemadatan lokal; kualitas elemen; pengaturan solver; definisi nilai tekanan kontak; dan konvergensi keluaran.</p>
<h4>Definisi &amp; notasi</h4><p>Ukuran elemen h dinyatakan dalam m. p_kontak adalah tekanan kontak yang dibandingkan pada lokasi atau area representatif yang sama. p_kasar dan p_halus masing-masing menunjukkan hasil dari jala lebih kasar dan lebih halus.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung perubahan relatif: |p_halus − p_kasar| / |p_halus| × 100%. Buat jala dasar, haluskan area kontak, pertahankan kondisi batas dan pengaturan solver, lalu bandingkan metrik p_kontak. Catat juga h dan kualitas elemen.</p>
<h4>Contoh &amp; latihan</h4><p>Jika p_kasar = 12,4 MPa dan p_halus = 12,6 MPa, perubahan relatifnya |12,6 − 12,4| / 12,6 × 100% = 1,59%. Latihan: ulangi perbandingan pada tingkat jala berikutnya dan catat perubahan hasil.</p>
<h4>Batas Cakupan</h4><p>Pemeriksaan ini menilai sensitivitas terhadap jala, bukan validasi menyeluruh. Hasil juga dipengaruhi model kontak, kondisi batas, dan pemilihan lokasi evaluasi.</p>
<h4>Keterkaitan</h4><p>Catatan konvergensi dan kualitas jala menjadi bukti pendukung untuk verifikasi pada subbab F.</p>
<h4>Kesalahan umum</h4><p>Membandingkan lokasi atau keluaran berbeda, mengubah pengaturan solver bersamaan dengan jala, atau menyimpulkan konvergensi dari satu perbandingan saja.</p>
<p><strong>Sumber:</strong> NAFEMS (2024), bagian <em>Mesh Convergence</em>, FEA Knowledge Base.</p>
</details>

<details><summary><h3>F. Interpretasi dan Verifikasi Hasil</h3></summary>
<p><strong>Catatan:</strong> Hasil harus diperiksa terhadap perilaku fisik, bukan hanya tampilan kontur.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menilai kewajaran hasil model kontak dua komponen.</p>
<h4>Poin bahasan</h4><p>status buka-tutup; reaksi tumpuan; tekanan kontak; keseimbangan gaya</p>
<h4>Definisi &amp; notasi</h4><p>Reaksi R dinyatakan dalam N dan tekanan p dalam Pa; keduanya perlu ditafsirkan bersama kondisi batas dan beban.</p>
<h4>Rumus &amp; prosedur</h4><p>ΣF = 0 untuk keseimbangan statik. Langkah: 1) periksa status kontak; 2) bandingkan beban dan reaksi; 3) tinjau sensitivitas jala.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: beban 50 N yang seimbang memerlukan jumlah reaksi 50 N berlawanan arah. Latihan: periksa keseimbangan model dengan beban 80 N.</p>
<h4>Batas Cakupan</h4><p>Verifikasi dasar ini tidak menggantikan validasi eksperimen atau cakupan khusus Buku 30-32.</p>
<h4>Keterkaitan</h4><p>Gunakan konsep keseimbangan dari analisis struktur dan pemeriksaan konvergensi subbab E.</p>
<h4>Kesalahan umum</h4><p>Menerima tekanan puncak tanpa menilai lokasi, kondisi kontak, dan keseimbangan gaya.</p>
<p><strong>Sumber:</strong> ASME V&amp;V 10 (2019), <em>Standard for Verification and Validation in Computational Solid Mechanics</em>.</p>
</details>
</details>

<details>
<summary><h2>Bab 13: Laporan Simulasi: Asumsi, Mesh, Beban, dan Batas Keberlakuan Hasilnya</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum cara melaporkan model, pemeriksaan, hasil, dan batas keberlakuan simulasi FEA.</p>

<details><summary><h3>A. Tujuan dan Asumsi Model</h3></summary>
<p><strong>Catatan:</strong> Asumsi menentukan ruang lingkup kesimpulan simulasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan asumsi yang mendasari model FEA agar hasil dapat ditafsirkan secara tepat.</p>
<h4>Poin bahasan</h4><p>Geometri ideal; perilaku material; kondisi kuasi-statik; asumsi simetri</p>
<h4>Definisi &amp; notasi</h4><p>Asumsi adalah penyederhanaan model yang dinyatakan sebelum analisis. Regangan ε tidak berdimensi, sedangkan tegangan σ bersatuan Pa.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk elastisitas linear, σ = Eε. Langkah: 1) nyatakan asumsi; 2) jelaskan alasan; 3) sebutkan dampaknya pada hasil.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: E = 200 GPa dan ε = 0,001 memberi σ = 200 MPa. Latihan: tuliskan asumsi untuk batang baja yang ditarik perlahan.</p>
<h4>Batas Cakupan</h4><p>Fokus pada asumsi FEA struktur dasar, bukan pemodelan rinci produk dalam Buku 22 atau analisis nonlinier dan CFD.</p>
<h4>Keterkaitan</h4><p>Asumsi ini menjadi dasar pemilihan material, mesh, beban, dan batas pada subbab berikutnya.</p>
<h4>Kesalahan umum</h4><p>Menggunakan hasil tanpa menyatakan asumsi yang dapat mengubah respons model.</p>
<p><strong>Sumber:</strong> Logan (2017); ASME V&amp;V 10 (2019).</p>
</details>

<details><summary><h3>B. Geometri dan Properti Material</h3></summary>
<p><strong>Catatan:</strong> Geometri dan data material harus mewakili objek serta kondisi analisis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mendokumentasikan penyederhanaan geometri dan properti material yang digunakan.</p>
<h4>Poin bahasan</h4><p>Fitur yang dihilangkan; idealisasi dimensi; sumber data material; satuan konsisten</p>
<h4>Definisi &amp; notasi</h4><p>Modulus Young E menyatakan kekakuan elastis dalam Pa dan rasio Poisson ν tidak berdimensi. Cantumkan sumber serta kondisi data material.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk batang seragam, k = EA/L. Langkah: 1) periksa geometri; 2) tetapkan material; 3) catat idealisasi dan satuan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: E = 200 GPa, A = 1×10⁻⁴ m², L = 1 m memberi k = 20 MN/m. Latihan: hitung k jika panjangnya 0,5 m.</p>
<h4>Batas Cakupan</h4><p>Persiapan geometri dibahas pada tingkat dasar, bukan desain produk Buku 22 atau karakterisasi material nonlinier.</p>
<h4>Keterkaitan</h4><p>Geometri dan material yang ditetapkan menjadi masukan bagi pembentukan mesh pada subbab C.</p>
<h4>Kesalahan umum</h4><p>Mencampur satuan atau memakai properti material tanpa menyebut sumbernya.</p>
<p><strong>Sumber:</strong> Kurowski (2022); FreeCAD Documentation (2026).</p>
</details>

<details><summary><h3>C. Mesh dan Kualitas Elemen</h3></summary>
<p><strong>Catatan:</strong> Mesh membagi geometri menjadi elemen hingga untuk mengaproksimasi medan respons. Kecukupan mesh dinilai terhadap kuantitas sasaran, bukan hanya jumlah elemen.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mendokumentasikan pilihan mesh dan mengevaluasi apakah penyempurnaan mesh mengubah hasil secara berarti.</p>
<h4>Poin bahasan</h4><p>Jenis dan orde elemen, ukuran elemen, jumlah elemen serta simpul, kualitas bentuk, dan pemadatan lokal.</p>
<h4>Definisi &amp; notasi</h4><p>Ukuran karakteristik h dinyatakan dalam m. Catat juga lokasi pemadatan, jenis elemen, serta kuantitas yang dibandingkan pada setiap mesh.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan R = |Q₂ − Q₁|/|Q₂| × 100%. Buat mesh awal, lakukan pemadatan bertahap, lalu bandingkan kuantitas yang sama pada geometri dan kondisi batas yang sama. Untuk energi regangan total U, misalnya 18,40 mJ menjadi 18,52 mJ, R = 0,65% terhadap nilai mesh lebih halus.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: U meningkat dari 18,40 mJ menjadi 18,52 mJ; perubahan relatifnya sekitar 0,65%. Latihan: hitung R jika U berubah dari 21,0 mJ menjadi 21,3 mJ, lalu jelaskan apakah tren itu mendukung konvergensi.</p>
<h4>Batas Cakupan</h4><p>Uraian berfokus pada mesh FEA struktur linear. Ini bukan panduan mesh CFD, kontak, atau verifikasi analisis nonlinier.</p>
<h4>Keterkaitan</h4><p>Catatan mesh dan perubahan U menjadi bukti pendukung evaluasi konvergensi serta verifikasi pada subbab E.</p>
<h4>Kesalahan umum</h4><p>Menyimpulkan hasil akurat hanya karena mesh rapat, memakai kuantitas berbeda, atau mengabaikan distorsi elemen dan lokasi gradien tinggi.</p>
<p><strong>Sumber:</strong> NAFEMS (2024), bagian mesh convergence; Logan (2017), pembahasan diskretisasi elemen; FreeCAD Documentation (2026), bagian FEM mesh workflow.</p>
</details>

<details><summary><h3>D. Beban, Tumpuan, dan Kondisi Batas</h3></summary>
<p><strong>Catatan:</strong> Kondisi batas menerjemahkan interaksi model dengan lingkungan menjadi beban dan kendala yang dapat dianalisis. Pilihannya harus mewakili keadaan fisik, bukan sekadar membuat model stabil.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mendokumentasikan besar, arah, lokasi, distribusi, dan penerapan beban serta tumpuan agar hasil dapat ditafsirkan dan ditinjau ulang.</p>
<h4>Poin bahasan</h4><p>Gaya dan tekanan; tumpuan; simetri; keseimbangan reaksi; serta kemungkinan konsentrasi tegangan di sekitar lokasi pembebanan.</p>
<h4>Definisi &amp; notasi</h4><p>Gaya F bersatuan N, tekanan p bersatuan Pa, dan tegangan bersatuan MPa. Kondisi batas menetapkan perpindahan atau gaya pada batas model. Tegangan von Mises dipakai untuk menilai respons material ulet.</p>
<h4>Rumus &amp; prosedur</h4><p>Tegangan nominal sederhana: σ = F/A. Tentukan arah dan bidang kerja beban, tetapkan tumpuan yang sesuai, lalu periksa keseimbangan gaya dan reaksi. Evaluasi tegangan puncak terhadap batas luluh sebelum menerima asumsi elastik linear.</p>
<h4>Contoh &amp; latihan</h4><p>Gaya 1.000 N pada area 0,001 m² menghasilkan tegangan nominal 1 MPa. Pada hasil simulasi, σ_vM puncak 145 MPa dibandingkan dengan S235, σ_y = 235 MPa, memberi 145/235 = 61,7%. Nilai ini masih di zona elastik menurut perbandingan sederhana, sehingga asumsi elastik linear masih layak pada tingkat tegangan tersebut. Latihan: hitung tegangan nominal untuk 500 N pada area yang sama.</p>
<h4>Batas Cakupan</h4><p>Perbandingan luluh tidak menggantikan pemeriksaan konsentrasi tegangan, mutu sambungan, tekuk, kelelahan, atau validasi model. Contoh ini tidak membahas kondisi operasi rinci Buku 30-31 maupun aliran CFD Buku 32.</p>
<h4>Keterkaitan</h4><p>Beban dan tumpuan harus konsisten dengan geometri, material, serta asumsi model pada subbab A. Perubahan kondisi batas dapat mengubah reaksi dan distribusi tegangan.</p>
<h4>Kesalahan umum</h4><p>Tumpuan berlebih dapat membuat model terlalu kaku; beban pada area yang keliru dapat menimbulkan hasil tidak representatif. Periksa satuan, arah, dan lokasi penerapan.</p>
<p><strong>Sumber:</strong> Cook et al. (2001), bab pemodelan dan kondisi batas; FreeCAD Documentation (2026), bagian FEM Loads and Constraints.</p>
</details>

<details><summary><h3>E. Verifikasi dan Konvergensi</h3></summary>
<p><strong>Catatan:</strong> Verifikasi numerik memeriksa konsistensi model, keseimbangan gaya, dan kestabilan hasil saat mesh diperhalus. Kriteria serta asumsi perlu dicatat agar pemeriksaan dapat diulang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menilai apakah kuantitas sasaran stabil terhadap perubahan ukuran mesh dan apakah reaksi tumpuan konsisten dengan beban eksternal.</p>
<h4>Poin bahasan</h4><p>Pemadatan mesh; pemilihan kuantitas sasaran; keseimbangan gaya; konsistensi satuan; kriteria penerimaan.</p>
<h4>Definisi &amp; notasi</h4><p>Konvergensi mesh adalah kecenderungan kuantitas Q menuju nilai stabil ketika ukuran elemen h mengecil. Q dapat berupa perpindahan dalam mm atau tegangan dalam MPa. Perubahan relatif membandingkan hasil dari dua mesh berurutan.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan δ = |Q₂ − Q₁|/|Q₂| × 100%. Jalankan beberapa tingkat mesh dengan kondisi batas tetap, catat Q, lalu bandingkan perubahan. Periksa pula keseimbangan: galat = |R_y − F_total|/|F_total| × 100%.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk total beban eksternal 4.500 N dan reaksi tumpuan R_y = 4.500 N, galat keseimbangan adalah 0%, sehingga memenuhi batas 0,1%. Latihan: hitung galat jika R_y = 4.496 N untuk beban yang sama.</p>
<h4>Batas Cakupan</h4><p>Konvergensi dan keseimbangan numerik tidak membuktikan bahwa model mewakili perilaku fisik. Kesesuaian perlu dinilai terhadap asumsi, data, dan bukti eksperimen yang tersedia.</p>
<h4>Keterkaitan</h4><p>Catatan mesh, kriteria penerimaan, dan pemeriksaan gaya mendukung pelaporan ketidakpastian serta batas hasil pada subbab F.</p>
<h4>Kesalahan umum</h4><p>Menyimpulkan konvergensi dari satu mesh, mengabaikan satuan, membandingkan kondisi batas berbeda, atau hanya mengandalkan tampilan kontur tanpa memeriksa angka dan keseimbangan.</p>
<p><strong>Sumber:</strong> NAFEMS (2024), panduan verifikasi dan konvergensi; ASME V&amp;V 10 (2019), kerangka verifikasi dan validasi model komputasi.</p>
</details>

<details><summary><h3>F. Interpretasi dan Batas Keberlakuan</h3></summary>
<p><strong>Catatan:</strong> Hasil hanya berlaku dalam lingkup asumsi, data, dan kondisi yang dimodelkan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan hasil numerik dari kesimpulan yang didukung bukti.</p>
<h4>Poin bahasan</h4><p>Lokasi nilai ekstrem; singularitas; sensitivitas asumsi; batas penggunaan</p>
<h4>Definisi &amp; notasi</h4><p>Faktor keamanan n adalah rasio kekuatan acuan terhadap tegangan acuan dan tidak berdimensi. Nyatakan kriteria serta wilayah evaluasinya.</p>
<h4>Rumus &amp; prosedur</h4><p>n = σ<sub>izin</sub>/σ<sub>hasil</sub>. Langkah: 1) identifikasi hasil utama; 2) telaah lokasi ekstrem; 3) nyatakan kondisi yang tidak tercakup.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: σ<sub>izin</sub> = 250 MPa dan σ<sub>hasil</sub> = 100 MPa memberi n = 2,5. Latihan: hitung n jika tegangan hasil 125 MPa.</p>
<h4>Batas Cakupan</h4><p>Faktor ini contoh interpretasi elastis sederhana, bukan sertifikasi desain atau penilaian kegagalan nonlinier.</p>
<h4>Keterkaitan</h4><p>Batas keberlakuan perlu dibaca bersama asumsi subbab A dan pemeriksaan subbab E.</p>
<h4>Kesalahan umum</h4><p>Menganggap tegangan puncak pada sudut tajam selalu mewakili tegangan fisik yang terukur.</p>
<p><strong>Sumber:</strong> Kurowski (2022); ASME V&amp;V 10 (2019).</p>
</details>

<details><summary><h3>G. Struktur dan Keterlacakan Laporan</h3></summary>
<p><strong>Catatan:</strong> Laporan yang terlacak memungkinkan pembaca memahami dan menilai ulang simulasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun informasi minimum agar model dan hasil dapat ditinjau secara transparan.</p>
<h4>Poin bahasan</h4><p>Versi perangkat lunak; data masukan; setelan solver; hasil dan keterbatasan</p>
<h4>Definisi &amp; notasi</h4><p>Keterlacakan menghubungkan hasil dengan model, masukan, dan prosedur yang menghasilkannya. Catat satuan SI serta versi berkas dan perangkat lunak.</p>
<h4>Rumus &amp; prosedur</h4><p>e = |Q<sub>sim</sub> − Q<sub>acuan</sub>|/|Q<sub>acuan</sub>| × 100%. Langkah: 1) rekam masukan; 2) dokumentasikan proses; 3) sajikan hasil, pemeriksaan, dan batas.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Q<sub>sim</sub> = 9,8 mm dan Q<sub>acuan</sub> = 10 mm memberi e = 2%. Latihan: hitung e untuk 10,5 mm terhadap acuan 10 mm.</p>
<h4>Batas Cakupan</h4><p>Format ini panduan ringkas pelaporan FEA, bukan pengganti prosedur mutu organisasi atau standar sertifikasi.</p>
<h4>Keterkaitan</h4><p>Laporan merangkum asumsi, geometri, mesh, kondisi batas, verifikasi, dan interpretasi pada subbab A-F.</p>
<h4>Kesalahan umum</h4><p>Menyajikan gambar hasil tanpa legenda, satuan, atau keterangan kondisi analisis.</p>
<p><strong>Sumber:</strong> ASME V&amp;V 10 (2019); Dassault Systemes (2025).</p>
</details>
</details>

<details>
<summary><h2>Bab 14: Hubungan FEA dengan Analisis Modal Buku 30 dan 31 sebagai Alat Pembanding</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan keluaran FEA struktural dan analisis modal sebagai pemeriksaan model, bukan pengganti verifikasi.</p>

<details><summary><h3>A. Persamaan Eigen dan Frekuensi Alami</h3></summary>
<p><strong>Catatan:</strong> Analisis modal linear mengungkap frekuensi alami dan bentuk mode struktur.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami hubungan kekakuan, massa, dan frekuensi alami dalam FEA.</p>
<h4>Poin bahasan</h4><p>Persamaan eigen; frekuensi alami; bentuk mode; asumsi getaran bebas</p>
<h4>Definisi &amp; notasi</h4><p>Masalah modal tanpa redaman ditulis (K − ω²M)φ = 0. K adalah matriks kekakuan (N/m), M matriks massa (kg), ω frekuensi sudut (rad/s), dan φ bentuk mode.</p>
<h4>Rumus &amp; prosedur</h4><p>f = ω/(2π). Langkah: 1) tetapkan material dan tumpuan; 2) bentuk K dan M; 3) selesaikan eigenvalue dan periksa mode.</p>
<h4>Contoh &amp; latihan</h4><p>Jika ω = 100 rad/s, f = 15,9 Hz. Latihan: hitung f untuk ω = 200 rad/s.</p>
<h4>Batas Cakupan</h4><p>Hanya modal linear; tidak membahas respons paksa, nonlinier, CFD, atau isi khusus Buku 22, 30, dan 31.</p>
<h4>Keterkaitan</h4><p>Menjadi dasar subbab B tentang pengaruh massa dan kekakuan model.</p>
<h4>Kesalahan umum</h4><p>Menyamakan frekuensi alami dengan frekuensi eksitasi operasi.</p>
<p><strong>Sumber:</strong> Logan (2017), <em>A First Course in the Finite Element Method</em>, edisi ke-6.</p>
</details>

<details><summary><h3>B. Peran Massa dan Kekakuan dalam Perbandingan</h3></summary>
<p><strong>Catatan:</strong> Perubahan properti model dapat menggeser hasil modal secara bermakna.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menilai apakah selisih frekuensi berasal dari parameter massa atau kekakuan.</p>
<h4>Poin bahasan</h4><p>Modulus elastisitas; densitas; geometri; sensitivitas frekuensi</p>
<h4>Definisi &amp; notasi</h4><p>Frekuensi cenderung naik saat kekakuan meningkat dan turun saat massa meningkat. E bersatuan Pa, ρ kg/m³, dan m kg.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk sistem satu derajat kebebasan, f = (1/2π)√(k/m). Langkah: 1) catat E dan ρ; 2) periksa satuan dan geometri; 3) ubah satu parameter, lalu bandingkan f.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk k = 4000 N/m dan m = 4 kg, f = 5,03 Hz. Latihan: hitung f jika massa menjadi 8 kg.</p>
<h4>Batas Cakupan</h4><p>Model ideal ini bukan pengganti FEA penuh dan tidak mencakup nonlinier, CFD, atau materi khusus Buku 22, 30, dan 31.</p>
<h4>Keterkaitan</h4><p>Gunakan persamaan eigen subbab A dan kondisi tumpuan subbab C.</p>
<h4>Kesalahan umum</h4><p>Mengubah satuan massa atau modulus tanpa memperbarui data model.</p>
<p><strong>Sumber:</strong> Cook et al. (2001), <em>Concepts and Applications of Finite Element Analysis</em>, edisi ke-4.</p>
</details>

<details><summary><h3>C. Tumpuan dan Kondisi Batas Modal</h3></summary>
<p><strong>Catatan:</strong> Tumpuan menentukan gerak yang diizinkan sehingga memengaruhi hasil modal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memeriksa kesesuaian kondisi batas sebelum membandingkan hasil analisis modal.</p>
<h4>Poin bahasan</h4><p>Tumpuan kaku; derajat kebebasan; mode benda tegar; representasi sambungan</p>
<h4>Definisi &amp; notasi</h4><p>Kondisi batas menetapkan perpindahan atau rotasi yang ditahan. u bersatuan m dan θ bersatuan rad.</p>
<h4>Rumus &amp; prosedur</h4><p>Kondisi modal: (K − ω²M)φ = 0 dengan derajat kebebasan bebas sesuai tumpuan. Langkah: 1) identifikasi sambungan nyata; 2) terapkan batas yang sepadan; 3) tinjau mode dan reaksi.</p>
<h4>Contoh &amp; latihan</h4><p>Batang panjang 1 m dengan ujung terjepit memiliki panjang model 1 m; perubahan menjadi 0,9 m mengubah kondisi geometri. Latihan: jelaskan dampak melepas satu tumpuan.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas kontak nonlinier atau CFD, dan tidak menyimpulkan rincian Buku 22, 30, maupun 31.</p>
<h4>Keterkaitan</h4><p>Periksa sensitivitas hasil terhadap mesh pada subbab D setelah tumpuan ditetapkan.</p>
<h4>Kesalahan umum</h4><p>Tumpuan terlalu kaku dapat menghasilkan frekuensi yang tidak mewakili struktur aktual.</p>
<p><strong>Sumber:</strong> Kurowski (2022), <em>Finite Element Analysis for Design Engineers</em>, edisi ke-3.</p>
</details>

<details><summary><h3>D. Konvergensi Mesh untuk Hasil Modal</h3></summary>
<p><strong>Catatan:</strong> Uji konvergensi membantu membedakan perubahan numerik akibat pemodelan dari perubahan fisik. Perbandingan bermakna jika material, geometri, kondisi batas, dan metode ekstraksi mode dipertahankan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menilai kestabilan frekuensi alami ketika ukuran elemen diperkecil, sebagai pemeriksaan kecukupan diskretisasi sebelum hasil ditafsirkan.</p>
<h4>Poin bahasan</h4><p>Ukuran dan kualitas elemen; pasangan mode yang dibandingkan; frekuensi alami; perubahan relatif; dan pola konvergensi bertahap.</p>
<h4>Definisi &amp; notasi</h4><p>Konvergensi ditunjukkan oleh perubahan keluaran yang makin kecil pada pemurnian mesh berurutan. h menyatakan ukuran elemen dalam m, sedangkan f menyatakan frekuensi dalam Hz. Bandingkan mode yang sama, bukan hanya urutan nomor mode.</p>
<h4>Rumus &amp; prosedur</h4><p>Perubahan relatif = |f₂ − f₁|/f₁ × 100%. Buat mesh dasar, haluskan mesh secara bertahap, lalu bandingkan frekuensi dan bentuk mode dengan kondisi lain tetap.</p>
<h4>Contoh &amp; latihan</h4><p>Pada mesh dasar, f_1 = 142,5 Hz; pada mesh halus, f_1 = 141,8 Hz. Perubahan relatifnya sekitar 0,49%. Latihan: ulangi perhitungan dengan hasil mesh berikutnya 141,5 Hz.</p>
<h4>Batas Cakupan</h4><p>Uji ini menilai sensitivitas numerik, bukan validasi eksperimen. Hasilnya juga tidak dengan sendirinya membuktikan akurasi model atau mencakup analisis nonlinier dan CFD.</p>
<h4>Keterkaitan</h4><p>Gunakan hasil subbab C dengan kondisi batas tetap agar perbandingan adil. Nilai f_1 dan selisih 0,49% menjadi penghubung ke Buku 30-31 untuk pembahasan lanjutan tentang pemeriksaan dan interpretasi hasil modal.</p>
<h4>Kesalahan umum</h4><p>Mengubah mesh dan kondisi batas sekaligus, membandingkan mode berbeda, atau menyimpulkan konvergensi dari satu kali pemurnian saja. Catat ukuran elemen dan frekuensi setiap tahap.</p>
<p><strong>Sumber:</strong> NAFEMS (2024), bagian “Mesh Convergence”; ASME V&amp;V 10 (2019), bagian verifikasi komputasi.</p>
</details>

<details><summary><h3>E. Verifikasi dan Pembandingan Hasil Modal</h3></summary>
<p><strong>Catatan:</strong> Pembandingan bermakna memerlukan model, asumsi, dan keluaran yang sepadan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun pemeriksaan hasil FEA modal secara tertib dan dapat ditelusuri.</p>
<h4>Poin bahasan</h4><p>Pemeriksaan satuan; keseimbangan model; perbandingan mode; dokumentasi asumsi</p>
<h4>Definisi &amp; notasi</h4><p>Selisih frekuensi relatif mengukur perbedaan dua hasil. f₁ dan f₂ bersatuan Hz.</p>
<h4>Rumus &amp; prosedur</h4><p>Δf = |f₂ − f₁|/f₁ × 100%. Langkah: 1) samakan geometri, material, dan tumpuan; 2) cocokkan urutan serta bentuk mode; 3) catat selisih dan sumber ketidakpastian.</p>
<h4>Contoh &amp; latihan</h4><p>Hasil pembanding 10 Hz dan FEA 10,5 Hz memberi Δf = 5%. Latihan: sebutkan dua parameter yang perlu diperiksa sebelum menyimpulkan penyebabnya.</p>
<h4>Batas Cakupan</h4><p>Pembandingan bukan sertifikasi; tidak menggantikan uji fisik atau bahasan nonlinier, CFD, serta materi khusus Buku 22, 30, dan 31.</p>
<h4>Keterkaitan</h4><p>Gabungkan pemeriksaan persamaan, parameter, tumpuan, dan mesh dari subbab A sampai D.</p>
<h4>Kesalahan umum</h4><p>Membandingkan angka frekuensi tanpa memastikan bentuk mode dan asumsi model sepadan.</p>
<p><strong>Sumber:</strong> ASME V&amp;V 10 (2019), <em>Standard for Verification and Validation in Computational Solid Mechanics</em>.</p>
</details>
</details>

<details>
<summary><h2>Bab 15: Studi Penutup: Simulasi Statik Braket Berlubang dan Poros Bertumpu Dua</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum pemodelan, analisis, dan pemeriksaan hasil FEA statik untuk braket berlubang serta poros bertumpu dua.</p>

<details><summary><h3>A. Menetapkan Tujuan dan Asumsi Model</h3></summary>
<p><strong>Catatan:</strong> Studi menetapkan tujuan analisis dan asumsi sebelum model FEA dibuat. Hasil numerik perlu ditafsirkan sesuai batas model.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menilai respons statik braket baja S235 terhadap beban tarik dan merumuskan kriteria evaluasi yang jelas.</p>
<h4>Poin bahasan</h4><p>Respons statik; elastisitas linier; dimensi geometri; kondisi tumpuan; pembebanan; serta pemeriksaan tegangan dan perpindahan.</p>
<h4>Definisi &amp; notasi</h4><p>FEA memperkirakan respons struktur secara numerik. Gaya F dinyatakan dalam N, dimensi dalam mm, dan tegangan dalam MPa. Untuk braket, t = 8 mm adalah tebal, sedangkan d = 12 mm adalah diameter lubang baut.</p>
<h4>Rumus &amp; prosedur</h4><p>Tegangan tumpu nominal dihitung dengan σ_t = F/(td). Tetapkan besaran yang dicari, material dan sifatnya, kondisi beban, tumpuan, serta kriteria evaluasi sebelum menyusun model.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk F = 3.200 N, t = 8 mm, dan d = 12 mm, σ_t = 3.200/(8 × 12) = 33,3 MPa. Nilai ini merupakan estimasi nominal, bukan tegangan lokal di tepi lubang. Latihan: jelaskan asumsi untuk beban yang diterapkan perlahan.</p>
<h4>Batas Cakupan</h4><p>Analisis dibatasi pada statik linier dan material homogen; efek plastis, kelelahan, kontak kompleks, serta dinamika tidak dibahas. Tegangan nominal bukan pengganti pemeriksaan konsentrasi tegangan.</p>
<h4>Keterkaitan</h4><p>Asumsi beban, dimensi, dan tumpuan menjadi dasar pemodelan geometri serta kondisi batas pada subbab berikutnya.</p>
<h4>Kesalahan umum</h4><p>Jangan membandingkan hasil dengan batas izin tanpa memeriksa satuan, sifat material, kondisi tumpuan, dan kesesuaian asumsi. Hindari pula menganggap tegangan nominal mewakili seluruh medan tegangan.</p>
<p><strong>Sumber:</strong> Logan (2017), A First Course in the Finite Element Method, Bab 1, pengantar metode elemen hingga.</p>
</details>

<details><summary><h3>B. Memodelkan Braket Berlubang</h3></summary>
<p><strong>Catatan:</strong> Model braket harus mempertahankan fitur geometri yang memengaruhi kekakuan dan tegangan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun geometri braket berlubang yang sesuai untuk analisis statik.</p>
<h4>Poin bahasan</h4><p>Dimensi utama; diameter lubang; ketebalan; penyederhanaan geometri</p>
<h4>Definisi &amp; notasi</h4><p>Lubang adalah fitur yang dapat mengubah distribusi tegangan; d menyatakan diameter dalam m dan t ketebalan dalam m.</p>
<h4>Rumus &amp; prosedur</h4><p>A_lig = t(w − d). Langkah: 1) buat bentuk dan dimensi utama; 2) pertahankan lubang serta fillet penting; 3) periksa satuan dan kontinuitas geometri.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk t = 0,008 m, w = 0,040 m, dan d = 0,012 m, A_lig = 0,000224 m²; latihan: identifikasi fitur yang boleh disederhanakan pada braket lain.</p>
<h4>Batas Cakupan</h4><p>Persiapan geometri dibahas secara ringkas, bukan pemodelan CAD mendalam yang tercakup dalam Buku 30-31.</p>
<h4>Keterkaitan</h4><p>Geometri ini digunakan untuk menetapkan material, tumpuan, dan beban pada subbab C.</p>
<h4>Kesalahan umum</h4><p>Menghapus lubang atau fillet penting dapat menghilangkan konsentrasi tegangan yang hendak dinilai.</p>
<p><strong>Sumber:</strong> Kurowski (2022), Finite Element Analysis for Design Engineers, 3rd ed.; FreeCAD Documentation (2026), FEM Geometry Preparation and Meshing (CalculiX/Gmsh).</p>
</details>

<details><summary><h3>C. Menetapkan Material, Tumpuan, dan Beban Braket</h3></summary>
<p><strong>Catatan:</strong> Kondisi batas harus mewakili cara braket ditahan dan dibebani.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mendefinisikan sifat material dan kondisi batas yang konsisten secara fisik.</p>
<h4>Poin bahasan</h4><p>Modulus elastisitas; rasio Poisson; tumpuan lubang; gaya dan reaksi</p>
<h4>Definisi &amp; notasi</h4><p>E adalah modulus elastisitas dalam Pa dan ν adalah rasio Poisson tanpa satuan; reaksi tumpuan R diukur dalam N.</p>
<h4>Rumus &amp; prosedur</h4><p>ΣF = 0. Langkah: 1) masukkan E dan ν; 2) tahan permukaan yang benar-benar ditumpu; 3) terapkan gaya pada area yang mewakili kontak.</p>
<h4>Contoh &amp; latihan</h4><p>Braket baja dengan E = 200 GPa menerima 500 N; pada keseimbangan, jumlah reaksi vertikalnya 500 N; latihan: tentukan arah reaksi untuk beban ke bawah.</p>
<h4>Batas Cakupan</h4><p>Kontak kompleks dan plastisitas tidak dibahas; model dibatasi pada tumpuan ideal dan material elastis linier.</p>
<h4>Keterkaitan</h4><p>Kondisi batas yang ditetapkan menjadi masukan analisis dan evaluasi mesh pada subbab D.</p>
<h4>Kesalahan umum</h4><p>Tumpuan berlebih dapat membuat model terlalu kaku, sedangkan tumpuan kurang dapat menyebabkan gerak benda tegar.</p>
<p><strong>Sumber:</strong> Cook et al. (2001), Concepts and Applications of Finite Element Analysis, 4th ed.; Dassault Systemes (2025), SOLIDWORKS Simulation Modeling Practices.</p>
</details>

<details><summary><h3>D. Menyelesaikan Braket dan Memeriksa Konvergensi</h3></summary>
<p><strong>Catatan:</strong> Hasil braket perlu diuji terhadap kepekaan ukuran elemen.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menilai tegangan dan perpindahan serta memeriksa kestabilan hasil terhadap pemadatan mesh.</p>
<h4>Poin bahasan</h4><p>Elemen dan mesh; tegangan von Mises; perpindahan maksimum; konvergensi</p>
<h4>Definisi &amp; notasi</h4><p>σ_vm adalah tegangan von Mises dalam Pa; u_max adalah perpindahan maksimum dalam m.</p>
<h4>Rumus &amp; prosedur</h4><p>δ = |Q₂ − Q₁|/|Q₂| × 100%. Langkah: 1) selesaikan mesh awal; 2) haluskan mesh di sekitar lubang; 3) bandingkan Q, misalnya tegangan atau perpindahan.</p>
<h4>Contoh &amp; latihan</h4><p>Jika tegangan berubah dari 80 MPa menjadi 84 MPa, δ = 4,8%; latihan: ulangi perbandingan untuk perpindahan 0,20 mm dan 0,21 mm.</p>
<h4>Batas Cakupan</h4><p>Konvergensi numerik bukan validasi fisik; teori elemen tingkat lanjut di luar cakupan ringkas ini.</p>
<h4>Keterkaitan</h4><p>Pemeriksaan ini menjadi pola evaluasi untuk poros pada subbab E dan laporan pada subbab F.</p>
<h4>Kesalahan umum</h4><p>Jangan menyimpulkan konvergensi dari tampilan kontur atau satu ukuran mesh saja.</p>
<p><strong>Sumber:</strong> NAFEMS (2024), The Importance of Mesh Convergence / FEA Knowledge Base; ASME V&amp;V 10 (2019).</p>
</details>

<details><summary><h3>E. Menganalisis Poros Bertumpu Dua</h3></summary>
<p><strong>Catatan:</strong> Poros dimodelkan dengan dua tumpuan dan beban statik yang dinyatakan jelas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung respons lentur poros dan membandingkan hasil analitik dengan FEA.</p>
<h4>Poin bahasan</h4><p>Panjang bentang; tumpuan sederhana; beban titik; tegangan lentur</p>
<h4>Definisi &amp; notasi</h4><p>L adalah bentang dalam m, P beban dalam N, dan I momen inersia luas dalam m⁴; untuk poros bulat pejal, I = πd⁴/64.</p>
<h4>Rumus &amp; prosedur</h4><p>M_max = PL/4. Langkah: 1) gambar bentang dan beban; 2) tetapkan tumpuan tanpa mengunci arah yang bebas; 3) bandingkan tegangan serta lendutan FEA dengan perkiraan balok.</p>
<h4>Contoh &amp; latihan</h4><p>Poros dengan P = 200 N dan L = 0,50 m memiliki M_max = 25 N·m; latihan: hitung momen untuk P = 300 N pada bentang yang sama.</p>
<h4>Batas Cakupan</h4><p>Model balok dan FEA statik linier digunakan; analisis kelelahan serta dinamika tidak dibahas, dan CFD berada di luar cakupan Buku 32.</p>
<h4>Keterkaitan</h4><p>Hasil poros melengkapi studi braket dan menjadi bahan pemeriksaan akhir pada subbab F.</p>
<h4>Kesalahan umum</h4><p>Jangan menahan seluruh arah gerak di kedua tumpuan jika kondisi fisiknya hanya menopang poros.</p>
<p><strong>Sumber:</strong> Logan (2017), A First Course in the Finite Element Method, 6th ed.; Kurowski (2022), Finite Element Analysis for Design Engineers, 3rd ed.</p>
</details>

<details><summary><h3>F. Memverifikasi, Membandingkan, dan Melaporkan Hasil</h3></summary>
<p><strong>Catatan:</strong> Penutup studi menggabungkan pemeriksaan keseimbangan, kewajaran, dan pelaporan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyajikan hasil yang dapat ditinjau dan menandai keterbatasan model.</p>
<h4>Poin bahasan</h4><p>Keseimbangan gaya; pembanding analitik; satuan dan kontur; keterbatasan</p>
<h4>Definisi &amp; notasi</h4><p>Galat relatif e = |Q_FEA − Q_ref|/|Q_ref|; Q adalah besaran pembanding dengan satuan yang sama.</p>
<h4>Rumus &amp; prosedur</h4><p>ΣF = 0. Langkah: 1) periksa reaksi dan satuan; 2) bandingkan hasil dengan pendekatan analitik; 3) laporkan geometri, material, beban, mesh, dan keterbatasan.</p>
<h4>Contoh &amp; latihan</h4><p>Jika tegangan FEA 52 MPa dan acuan 50 MPa, e = 4%; latihan: susun daftar informasi minimum untuk mengulang simulasi poros.</p>
<h4>Batas Cakupan</h4><p>Pelaporan ini bukan sertifikasi desain; verifikasi dan validasi formal mengikuti standar terkait, bukan pembahasan khusus Buku 32.</p>
<h4>Keterkaitan</h4><p>Subbab ini menyatukan pemeriksaan braket pada D dan poros pada E.</p>
<h4>Kesalahan umum</h4><p>Jangan melaporkan angka tegangan maksimum tanpa lokasi, kondisi batas, dan informasi mesh.</p>
<p><strong>Sumber:</strong> ASME V&amp;V 10 (2019), Standard for Verification and Validation in Computational Solid Mechanics; NAFEMS (2024), FEA Knowledge Base.</p>
</details>
</details>

<details>
<summary><h2>Bab 16: Persiapan Geometri: Menghapus Fitur Kecil yang Menyulitkan Mesh</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penyederhanaan geometri agar mesh efisien tanpa menghilangkan perilaku struktur yang penting.</p>

<details><summary><h3>A. Mengenali Fitur Kecil dan Dampaknya</h3></summary>
<p><strong>Catatan:</strong> Ukuran fitur harus dinilai terhadap skala model dan tujuan analisis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali detail geometri yang meningkatkan biaya atau menurunkan mutu mesh.</p>
<h4>Poin bahasan</h4><p>Lubang kecil dan celah; fillet tipis; tepi pendek; konsentrasi tegangan lokal</p>
<h4>Definisi &amp; notasi</h4><p>Fitur kecil memiliki ukuran karakteristik d yang jauh di bawah dimensi utama L. Keduanya dinyatakan dalam meter (m).</p>
<h4>Rumus &amp; prosedur</h4><p>Rasio skala: r = d/L. Langkah: 1) ukur d dan L; 2) hitung r; 3) tandai fitur yang mengganggu ukuran elemen sasaran.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: d = 0,002 m dan L = 0,2 m menghasilkan r = 0,01. Latihan: hitung r untuk d = 0,004 m dan L = 0,1 m.</p>
<h4>Batas Cakupan</h4><p>Bab ini menyiapkan geometri, bukan membahas teori FEA pada Buku 22 atau validasi pada Buku 30-31 dan 32.</p>
<h4>Keterkaitan</h4><p>Rasio skala menjadi masukan untuk kriteria defeaturing pada subbab B.</p>
<h4>Kesalahan umum</h4><p>Menghapus fitur hanya berdasarkan ukuran tanpa memeriksa lokasi dan fungsi mekanisnya.</p>
<p><strong>Sumber:</strong> Kurowski (2022), Finite Element Analysis for Design Engineers, 3rd ed.</p>
</details>

<details><summary><h3>B. Menetapkan Kriteria Defeaturing</h3></summary>
<p><strong>Catatan:</strong> Penyederhanaan perlu mengikuti sasaran hasil analisis dan resolusi mesh.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan aturan konsisten untuk mempertahankan atau menghapus fitur.</p>
<h4>Poin bahasan</h4><p>Skala elemen sasaran; pengaruh pada kekakuan; daerah minat; toleransi geometri</p>
<h4>Definisi &amp; notasi</h4><p>h adalah ukuran elemen sasaran dalam meter (m), sedangkan d adalah ukuran fitur dalam meter (m). Rasio d/h membantu menilai keterwakilan fitur.</p>
<h4>Rumus &amp; prosedur</h4><p>q = d/h. Langkah: 1) tentukan h dari tujuan studi; 2) hitung q; 3) uji penghapusan dan bandingkan respons model.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: d = 0,001 m dan h = 0,01 m memberi q = 0,1. Latihan: nilai q untuk d = 0,006 m dan h = 0,003 m.</p>
<h4>Batas Cakupan</h4><p>Kriteria ini bukan pengganti studi konvergensi atau prosedur verifikasi formal dalam Buku 30-31.</p>
<h4>Keterkaitan</h4><p>Kriteria yang ditetapkan memandu perlakuan lubang dan fillet pada subbab C.</p>
<h4>Kesalahan umum</h4><p>Menganggap satu nilai q berlaku untuk semua geometri, beban, dan keluaran analisis.</p>
<p><strong>Sumber:</strong> NAFEMS (2024), The Importance of Mesh Convergence / FEA Knowledge Base.</p>
</details>

<details><summary><h3>C. Menangani Lubang, Celah, dan Fillet Kecil</h3></summary>
<p><strong>Catatan:</strong> Fitur lokal dapat memengaruhi tegangan, kontak, atau jalur beban.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih fitur lokal yang aman disederhanakan sesuai keluaran yang dicari.</p>
<h4>Poin bahasan</h4><p>Lubang nonfungsional; fillet manufaktur; celah sempit; lokasi tegangan maksimum</p>
<h4>Definisi &amp; notasi</h4><p>r_f adalah jari-jari fillet dalam meter (m), dan σ adalah tegangan dalam pascal (Pa). Penghapusan dapat mengubah konsentrasi tegangan.</p>
<h4>Rumus &amp; prosedur</h4><p>σ = F/A. Langkah: 1) tandai fitur dan daerah minat; 2) sederhanakan hanya fitur nonkritis; 3) bandingkan tegangan dan perpindahan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: F = 1000 N pada A = 0,001 m² memberi σ nominal = 1 MPa. Latihan: hitung tegangan nominal untuk F = 600 N dan A = 0,002 m².</p>
<h4>Batas Cakupan</h4><p>Analisis tegangan lokal nonlinier dan detail CFD berada di luar cakupan bab ini.</p>
<h4>Keterkaitan</h4><p>Keputusan fitur lokal perlu dicatat sebagaimana prosedur pada subbab G.</p>
<h4>Kesalahan umum</h4><p>Menghapus lubang atau fillet yang menentukan sambungan, kontak, atau konsentrasi tegangan penting.</p>
<p><strong>Sumber:</strong> Cook et al. (2001), Concepts and Applications of Finite Element Analysis, 4th ed.</p>
</details>

<details><summary><h3>D. Menyederhanakan Tepi, Alur, dan Detail Manufaktur</h3></summary>
<p><strong>Catatan:</strong> Detail manufaktur kecil dapat membentuk banyak muka dan tepi yang sulit dimesh.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengurangi kompleksitas fitur berulang tanpa mengubah fungsi struktural utama.</p>
<h4>Poin bahasan</h4><p>Alur dekoratif; chamfer kecil; tepi pendek; pola fitur berulang</p>
<h4>Definisi &amp; notasi</h4><p>V adalah volume geometri dalam meter kubik (m³). Perubahan volume relatif membantu menilai besarnya penyederhanaan, tetapi tidak membuktikan kesetaraan mekanis.</p>
<h4>Rumus &amp; prosedur</h4><p>ΔV_r = |V_1 − V_0|/V_0. Langkah: 1) ukur volume awal; 2) sederhanakan fitur; 3) periksa volume dan respons struktur.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: V_0 = 0,010 m³ dan V_1 = 0,0099 m³ memberi ΔV_r = 1%. Latihan: hitung perubahan relatif untuk V_0 = 0,020 m³ dan V_1 = 0,019 m³.</p>
<h4>Batas Cakupan</h4><p>Perhitungan massa dan rancangan manufaktur rinci tidak dibahas sebagai topik tersendiri.</p>
<h4>Keterkaitan</h4><p>Setelah penyederhanaan, geometri diperiksa dan diperbaiki pada subbab E.</p>
<h4>Kesalahan umum</h4><p>Menggunakan perubahan volume kecil sebagai satu-satunya bukti bahwa model tetap setara.</p>
<p><strong>Sumber:</strong> Dassault Systemes (2025), SOLIDWORKS Simulation Modeling Practices.</p>
</details>

<details><summary><h3>E. Memperbaiki Geometri Setelah Penghapusan Fitur</h3></summary>
<p><strong>Catatan:</strong> Operasi defeaturing dapat meninggalkan celah, muka berimpit, atau tepi tak valid.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memastikan geometri hasil penyederhanaan tertutup dan layak untuk pembuatan mesh.</p>
<h4>Poin bahasan</h4><p>Permukaan terbuka; tepi bebas; muka berimpit; pemeriksaan badan solid</p>
<h4>Definisi &amp; notasi</h4><p>ε adalah toleransi geometri dalam meter (m). Tepi bebas yang tidak direncanakan dapat menunjukkan geometri belum tertutup.</p>
<h4>Rumus &amp; prosedur</h4><p>|g_1 − g_2| ≤ ε. Langkah: 1) jalankan pemeriksaan geometri; 2) perbaiki celah atau muka cacat; 3) pastikan badan solid valid.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: jarak tepi 0,00002 m memenuhi ε = 0,0001 m. Latihan: tentukan apakah celah 0,0002 m memenuhi toleransi tersebut.</p>
<h4>Batas Cakupan</h4><p>Pemodelan topologi CAD mendalam di luar panduan persiapan geometri untuk FEA ini.</p>
<h4>Keterkaitan</h4><p>Geometri valid menjadi dasar evaluasi jalur beban pada subbab F.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan geometri tidak valid lalu menganggap kegagalan mesher sebagai masalah ukuran elemen saja.</p>
<p><strong>Sumber:</strong> FreeCAD Documentation (2026), FEM Geometry Preparation and Meshing (CalculiX/Gmsh).</p>
</details>

<details><summary><h3>F. Mempertahankan Jalur Beban dan Kondisi Batas</h3></summary>
<p><strong>Catatan:</strong> Geometri yang tersisa harus tetap mewakili cara struktur menerima beban dan bertumpu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mencegah penyederhanaan mengubah bagian yang menyalurkan beban atau menerapkan kondisi batas.</p>
<h4>Poin bahasan</h4><p>Bidang tumpuan; area pembebanan; sambungan; penampang pembawa gaya</p>
<h4>Definisi &amp; notasi</h4><p>σ_nom adalah tegangan nominal dalam pascal (Pa), F gaya dalam newton (N), dan A luas penampang dalam meter persegi (m²).</p>
<h4>Rumus &amp; prosedur</h4><p>σ_nom = F/A. Langkah: 1) tandai area beban dan tumpuan; 2) pertahankan geometri penghubung; 3) tinjau perubahan respons setelah defeaturing.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: F = 2000 N dan A = 0,004 m² memberi σ_nom = 0,5 MPa. Latihan: hitung σ_nom untuk F = 1500 N dan A = 0,003 m².</p>
<h4>Batas Cakupan</h4><p>Penentuan kondisi batas lanjutan dan respons nonlinier tidak menjadi fokus bab persiapan geometri ini.</p>
<h4>Keterkaitan</h4><p>Peninjauan jalur beban melengkapi pemeriksaan dan pencatatan pada subbab G.</p>
<h4>Kesalahan umum</h4><p>Menghapus fitur yang menjadi bidang kontak atau sambungan tanpa memperbarui representasi model.</p>
<p><strong>Sumber:</strong> Logan (2017), A First Course in the Finite Element Method, 6th ed.</p>
</details>

<details><summary><h3>G. Mencatat dan Memvalidasi Penyederhanaan</h3></summary>
<p><strong>Catatan:</strong> Perubahan geometri perlu terdokumentasi dan diuji terhadap hasil yang relevan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membuat proses defeaturing dapat ditinjau ulang dan dampaknya terukur.</p>
<h4>Poin bahasan</h4><p>Daftar fitur yang dihapus; geometri sebelum-sesudah; keluaran pembanding; konvergensi mesh</p>
<h4>Definisi &amp; notasi</h4><p>u adalah perpindahan dalam meter (m), dan δ_u adalah perubahan relatif perpindahan tanpa satuan. Nilainya membandingkan model awal dan model sederhana.</p>
<h4>Rumus &amp; prosedur</h4><p>δ_u = |u_s − u_a|/|u_a|. Langkah: 1) simpan geometri awal; 2) catat perubahan dan alasan; 3) bandingkan keluaran pada mesh yang setara.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: u_a = 0,0010 m dan u_s = 0,0011 m memberi δ_u = 10%. Latihan: hitung δ_u untuk u_a = 0,002 m dan u_s = 0,0021 m.</p>
<h4>Batas Cakupan</h4><p>Validasi formal dan ketidakpastian menyeluruh mengikuti ASME V&amp;V 10, bukan sekadar perbandingan sederhana ini.</p>
<h4>Keterkaitan</h4><p>Bab ini mendukung tahap pemodelan dan meshing pada bab analisis berikutnya.</p>
<h4>Kesalahan umum</h4><p>Membandingkan hasil dari mesh atau kondisi batas berbeda lalu mengaitkan seluruh selisih pada defeaturing.</p>
<p><strong>Sumber:</strong> ASME V&amp;V 10 (2019), Standard for Verification and Validation in Computational Solid Mechanics; NAFEMS (2024), The Importance of Mesh Convergence / FEA Knowledge Base.</p>
</details>
</details>

<details>
<summary><h2>Bab 17: Pemilihan Solver dan Satuan yang Konsisten dalam Satu Studi Simulasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pemilihan solver dasar dan konsistensi satuan dalam studi FEA.</p>

<details><summary><h3>A. Memilih Solver Sesuai Jenis Analisis</h3></summary>
<p><strong>Catatan:</strong> Solver dipilih berdasarkan respons fisik yang ingin dihitung.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan solver yang sesuai untuk masalah struktur dasar.</p>
<h4>Poin bahasan</h4><p>statik linear; respons dinamik; perpindahan dan tegangan; asumsi material elastis</p>
<h4>Definisi &amp; notasi</h4><p>Solver menyelesaikan persamaan diskret FEA. Untuk statik linear, K adalah matriks kekakuan, u perpindahan, dan F gaya.</p>
<h4>Rumus &amp; prosedur</h4><p>K u = F. Langkah: tentukan jenis beban; periksa asumsi linear; pilih solver statik atau dinamik.</p>
<h4>Contoh &amp; latihan</h4><p>Balok elastis dibebani tetap 100 N: pilih statik linear. Latihan: tentukan solver untuk beban yang berubah sinusoidal terhadap waktu.</p>
<h4>Batas Cakupan</h4><p>Nonlinier, CFD, dan pembahasan perangkat lunak khusus berada di luar cakupan; lihat Buku 22 dan 30-32.</p>
<h4>Keterkaitan</h4><p>Pemilihan ini menjadi dasar penetapan satuan pada subbab B.</p>
<h4>Kesalahan umum</h4><p>Memilih solver tanpa memeriksa sifat beban dan asumsi material dapat menghasilkan model yang tidak sesuai.</p>
<p><strong>Sumber:</strong> Logan (2017); Cook et al. (2001).</p>
</details>

<details><summary><h3>B. Menetapkan Sistem Satuan yang Konsisten</h3></summary>
<p><strong>Catatan:</strong> Semua besaran masukan dan keluaran harus mengikuti satu sistem satuan yang koheren.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mencegah hasil salah akibat pencampuran satuan.</p>
<h4>Poin bahasan</h4><p>sistem SI; satuan panjang dan gaya; modulus elastisitas; satuan keluaran</p>
<h4>Definisi &amp; notasi</h4><p>Sistem SI koheren memakai m, kg, s, dan N. Tegangan serta modulus elastisitas dinyatakan dalam Pa, dengan 1 Pa = 1 N/m².</p>
<h4>Rumus &amp; prosedur</h4><p>F = m a. Langkah: pilih sistem satuan; masukkan geometri, bahan, dan beban sesuai sistem; periksa satuan hasil.</p>
<h4>Contoh &amp; latihan</h4><p>Dengan E = 200 GPa, gunakan E = 2 × 10¹¹ Pa bila geometri memakai m dan gaya N. Latihan: ubah 2 mm menjadi m.</p>
<h4>Batas Cakupan</h4><p>Konversi satuan dibahas untuk analisis struktur dasar, bukan CFD atau model nonlinier.</p>
<h4>Keterkaitan</h4><p>Subbab C membahas pemeriksaan dan konversi besaran masukan.</p>
<h4>Kesalahan umum</h4><p>Mencampur mm dengan m tanpa mengonversi beban atau modulus dapat mengubah skala hasil secara besar.</p>
<p><strong>Sumber:</strong> Kurowski (2022); Dassault Systemes (2025).</p>
</details>

<details><summary><h3>C. Mengonversi dan Memeriksa Besaran Masukan</h3></summary>
<p><strong>Catatan:</strong> Pemeriksaan dimensi membantu memastikan masukan model konsisten.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memeriksa satuan geometri, material, beban, dan kondisi batas sebelum penyelesaian.</p>
<h4>Poin bahasan</h4><p>konversi panjang; tekanan dan gaya; massa jenis; pemeriksaan dimensi</p>
<h4>Definisi &amp; notasi</h4><p>Analisis dimensi mencocokkan dimensi besaran dalam persamaan. Tekanan p memiliki satuan Pa, sedangkan gaya F bersatuan N.</p>
<h4>Rumus &amp; prosedur</h4><p>1 mm = 10⁻³ m. Langkah: catat satuan sumber; konversi ke sistem pilihan; cek dimensi setiap masukan.</p>
<h4>Contoh &amp; latihan</h4><p>Geometri 250 mm = 0,25 m. Latihan: konversikan tekanan 2 MPa ke Pa.</p>
<h4>Batas Cakupan</h4><p>Prosedur dibatasi pada besaran mekanika struktur dasar, bukan pemodelan CFD atau konstitutif nonlinier.</p>
<h4>Keterkaitan</h4><p>Hasil pemeriksaan masukan dipakai untuk menafsirkan keluaran pada subbab D.</p>
<h4>Kesalahan umum</h4><p>Mengonversi panjang tetapi membiarkan tekanan atau massa jenis dalam satuan lama menimbulkan ketidakselarasan.</p>
<p><strong>Sumber:</strong> Logan (2017); FreeCAD Documentation (2026).</p>
</details>

<details><summary><h3>D. Menafsirkan Keluaran Berdasarkan Satuannya</h3></summary>
<p><strong>Catatan:</strong> Satuan keluaran menjadi pemeriksaan cepat atas kewajaran hasil solver.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membaca perpindahan, tegangan, dan reaksi dengan satuan yang tepat.</p>
<h4>Poin bahasan</h4><p>perpindahan; tegangan; reaksi tumpuan; kewajaran hasil</p>
<h4>Definisi &amp; notasi</h4><p>Perpindahan u bersatuan m, tegangan σ bersatuan Pa, dan reaksi R bersatuan N dalam sistem SI.</p>
<h4>Rumus &amp; prosedur</h4><p>σ = F/A. Langkah: periksa satuan keluaran; bandingkan skala dengan masukan; tinjau lokasi dan arah hasil.</p>
<h4>Contoh &amp; latihan</h4><p>Gaya 100 N pada luas 0,01 m² memberi σ = 10.000 Pa. Latihan: tentukan satuan reaksi pada model SI.</p>
<h4>Batas Cakupan</h4><p>Penafsiran ini tidak mencakup kriteria kegagalan tingkat lanjut atau respons nonlinier.</p>
<h4>Keterkaitan</h4><p>Subbab E menggunakan pemeriksaan keluaran sebagai bagian verifikasi model.</p>
<h4>Kesalahan umum</h4><p>Menganggap nilai tegangan benar tanpa memeriksa satuan, lokasi, dan kondisi batas dapat menyesatkan.</p>
<p><strong>Sumber:</strong> Cook et al. (2001); Kurowski (2022).</p>
</details>

<details><summary><h3>E. Verifikasi Konsistensi Sebelum Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Pemeriksaan dasar membantu menemukan kesalahan pemodelan dan satuan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memastikan pilihan solver dan satuan mendukung kesimpulan yang masuk akal.</p>
<h4>Poin bahasan</h4><p>keseimbangan gaya; pemeriksaan dimensi; kewajaran respons; dokumentasi asumsi</p>
<h4>Definisi &amp; notasi</h4><p>Verifikasi memeriksa apakah model diselesaikan sesuai formulasi dan masukan. Untuk statik, jumlah gaya reaksi seharusnya menyeimbangkan beban.</p>
<h4>Rumus &amp; prosedur</h4><p>ΣF = 0. Langkah: cek keseimbangan; tinjau satuan dan besar keluaran; catat solver serta asumsi.</p>
<h4>Contoh &amp; latihan</h4><p>Beban 100 N pada model statik harus diimbangi reaksi total sekitar 100 N. Latihan: sebutkan dua pemeriksaan sebelum menerima hasil.</p>
<h4>Batas Cakupan</h4><p>Validasi eksperimental dan konvergensi mesh mendalam berada di luar cakupan bab ini.</p>
<h4>Keterkaitan</h4><p>Gunakan prinsip verifikasi ini bersama pembahasan kualitas model dan mesh.</p>
<h4>Kesalahan umum</h4><p>Menerima hasil hanya karena solver selesai tanpa memeriksa keseimbangan dan satuan berisiko menghasilkan kesimpulan keliru.</p>
<p><strong>Sumber:</strong> ASME V&amp;V 10 (2019); NAFEMS (2024).</p>
</details>
</details>

<details>
<summary><h2>Bab 18: Simulasi pada Rakitan Kecil dan Kontak Baut Sekilas Penerapan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas persiapan rakitan, kontak, pemodelan baut, mesh, dan pemeriksaan hasil FEA.</p>

<details><summary><h3>A. Persiapan Geometri Rakitan</h3></summary>
<p><strong>Catatan:</strong> Geometri yang bersih membantu model rakitan lebih stabil dan efisien.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyiapkan komponen rakitan kecil tanpa menghilangkan fitur yang memengaruhi kekakuan atau kontak.</p>
<h4>Poin bahasan</h4><p>Impor geometri; penyederhanaan fitur kecil; pemeriksaan celah dan tumpang tindih; satuan model</p>
<h4>Definisi &amp; notasi</h4><p>Ukuran karakteristik terkecil yang dipertahankan dinyatakan sebagai L, dalam meter (m); geometri idealisasi harus tetap mewakili jalur beban.</p>
<h4>Rumus &amp; prosedur</h4><p>Skala panjang: L<sub>m</sub> = 10<sup>−3</sup>L<sub>mm</sub>. Langkah: 1) periksa satuan; 2) hilangkan detail nonstruktural; 3) pastikan bidang sambungan tetap akurat.</p>
<h4>Contoh &amp; latihan</h4><p>Pelat 80 mm menjadi 0,080 m; latihan: tentukan fitur yang boleh dihilangkan pada braket berulir.</p>
<h4>Batas Cakupan</h4><p>Topik ini membatasi persiapan geometri untuk FEA, bukan pemodelan CAD rinci pada Buku 22 atau CFD pada Buku 32.</p>
<h4>Keterkaitan</h4><p>Geometri siap menjadi dasar penetapan kontak pada Subbab B.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan skala satuan dapat menghasilkan dimensi dan respons yang keliru.</p>
<p><strong>Sumber:</strong> FreeCAD Documentation (2026), FEM Geometry Preparation and Meshing (CalculiX/Gmsh).</p>
</details>

<details><summary><h3>B. Kondisi Kontak Antarkomponen</h3></summary>
<p><strong>Catatan:</strong> Kontak menentukan cara gaya diteruskan pada antarmuka dan dapat memengaruhi kekakuan serta tegangan hasil simulasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih idealisasi antarmuka yang mewakili perilaku sambungan, lalu memeriksa asumsi tersebut terhadap kondisi fisik.</p>
<h4>Poin bahasan</h4><p>Terikat; tanpa penetrasi; gesekan; permukaan pasangan; pengaruh celah awal dan arah normal.</p>
<h4>Definisi &amp; notasi</h4><p>Tekanan kontak p dinyatakan dalam pascal (Pa) dan secara rata-rata dihitung dari gaya normal dibagi luas kontak. Kondisi tanpa penetrasi membatasi permukaan agar tidak saling menembus.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan p = F/A untuk tekanan rata-rata. Identifikasi permukaan pasangan, tetapkan perilaku kontak, lalu periksa normal, celah awal, dan kondisi batas. Tinjau sensitivitas hasil terhadap pilihan kontak.</p>
<h4>Contoh &amp; latihan</h4><p>Sambungan dua pelat memakai baut M12 kelas 8.8 dan menerima gaya geser V = 8.500 N. Dengan luas geser A_s = 84,3 mm², tegangan geser rata-rata baut ialah τ = V/A_s = 100,8 MPa. Nilai ini bukan tekanan kontak antarpelat; tekanan kontak memerlukan luas tumpu yang sesuai. Latihan: bandingkan model terikat dengan tanpa penetrasi dan jelaskan perbedaan jalur gaya.</p>
<h4>Batas Cakupan</h4><p>Kontak nonlinier diperkenalkan pada tingkat pemilihan model. Pembahasan tidak mencakup kalibrasi gesekan atau analisis rinci kegagalan sambungan.</p>
<h4>Keterkaitan</h4><p>Pilihan kontak menjadi masukan pemodelan baut dan antarmuka pada Subbab C. Tegangan geser rata-rata merupakan pemeriksaan awal, bukan pengganti verifikasi desain baut.</p>
<h4>Kesalahan umum</h4><p>Memakai kontak terikat pada semua antarmuka dapat membuat rakitan terlalu kaku. Jangan menyamakan tekanan kontak dengan tegangan geser baut atau menafsirkan hasil lokal tanpa memeriksa mesh dan asumsi model.</p>
<p><strong>Sumber:</strong> FreeCAD Documentation (2026), FEM Workbench, Contact; ASME V&amp;V 10 (2019), verifikasi dan validasi model komputasi.</p>
</details>

<details><summary><h3>C. Idealisasi Baut dan Prategang</h3></summary>
<p><strong>Catatan:</strong> Baut dapat dimodelkan sederhana untuk menilai jalur beban awal rakitan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami penggunaan elemen baut atau gaya prategang sebagai idealisasi sambungan.</p>
<h4>Poin bahasan</h4><p>Gaya aksial; luas penampang efektif; prategang; distribusi beban</p>
<h4>Definisi &amp; notasi</h4><p>Gaya baut F dalam newton (N), luas efektif A dalam meter persegi (m²), dan tegangan aksial σ dalam pascal (Pa).</p>
<h4>Rumus &amp; prosedur</h4><p>σ = F/A. Langkah: 1) tentukan sumbu baut; 2) pilih representasi baut; 3) masukkan prategang sesuai asumsi model.</p>
<h4>Contoh &amp; latihan</h4><p>Baut berluas 20 mm² menahan 2.000 N, sehingga σ = 100 MPa; latihan: hitung tegangan untuk gaya 1.500 N pada luas sama.</p>
<h4>Batas Cakupan</h4><p>Perhitungan ini tidak mencakup desain ulir, kelelahan, atau pengetatan rinci pada Buku 22.</p>
<h4>Keterkaitan</h4><p>Prategang memengaruhi kontak antarmuka yang diperiksa pada Subbab B dan hasil pada Subbab F.</p>
<h4>Kesalahan umum</h4><p>Menganggap gaya prategang sama dengan beban kerja dapat salah menggambarkan kondisi sambungan.</p>
<p><strong>Sumber:</strong> Dassault Systemes (2025), SOLIDWORKS Simulation Modeling Practices.</p>
</details>

<details><summary><h3>D. Mesh pada Area Sambungan</h3></summary>
<p><strong>Catatan:</strong> Rapatkan mesh di sekitar lubang baut, bidang kontak, dan perubahan geometri. Nilai hasil tetap perlu dinilai bersama kondisi batas dan mutu model.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih ukuran elemen yang menangkap perubahan respons lokal sambil menjaga biaya komputasi tetap wajar.</p>
<h4>Poin bahasan</h4><p>Ukuran dan kualitas elemen; pemadatan lokal; konsistensi kontak; perbandingan hasil pada beberapa tingkat mesh.</p>
<h4>Definisi &amp; notasi</h4><p>h menyatakan ukuran karakteristik elemen. Konvergensi dinilai dari kestabilan besaran yang relevan ketika h diperkecil, dengan pengaturan model lain tetap.</p>
<h4>Rumus &amp; prosedur</h4><p>Perubahan relatif δ = |Q<sub>2</sub> − Q<sub>1</sub>|/|Q<sub>2</sub>| × 100%. Buat mesh awal, perhalus area sambungan, lalu bandingkan hasil dengan jenis elemen, beban, kontak, dan keluaran yang sama.</p>
<h4>Contoh &amp; latihan</h4><p>Pada model rakitan kecil, gaya prategang baut M10 berubah dari F<sub>prategang</sub> = 24,2 kN menjadi 24,5 kN setelah pemadatan mesh. δ = |24,5 − 24,2|/24,5 × 100% ≈ 1,22%. Latihan: periksa apakah tren serupa muncul pada satu tingkat mesh lebih halus.</p>
<h4>Batas Cakupan</h4><p>Pembahasan berfokus pada mesh elemen hingga struktural di sekitar sambungan, bukan strategi mesh aliran fluida atau validasi seluruh rakitan.</p>
<h4>Keterkaitan</h4><p>Hasil uji mesh menjadi masukan bagi pemeriksaan hasil pada Subbab E dan F; catat pula asumsi kontak serta cara penerapan prategang.</p>
<h4>Kesalahan umum</h4><p>Menyimpulkan konvergensi dari satu keluaran saja, mengubah beban antar-mesh, atau menganggap mesh paling halus otomatis benar. Nilai lokal dekat singularitas juga dapat terus berubah.</p>
<p><strong>Sumber:</strong> NAFEMS (2024), “The Importance of Mesh Convergence”, FEA Knowledge Base, panduan evaluasi konvergensi mesh.</p>
</details>

<details><summary><h3>E. Kondisi Batas dan Penyelesaian Model</h3></summary>
<p><strong>Catatan:</strong> Kondisi batas harus menahan gerak benda tegar tanpa mengunci respons fisik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun tumpuan dan beban yang mewakili kondisi kerja sederhana.</p>
<h4>Poin bahasan</h4><p>Derajat kebebasan; tumpuan; beban; pemeriksaan keseimbangan</p>
<h4>Definisi &amp; notasi</h4><p>Reaksi R dan beban F dinyatakan dalam newton (N); keseimbangan gaya menjadi pemeriksaan dasar model statik.</p>
<h4>Rumus &amp; prosedur</h4><p>ΣF = 0. Langkah: 1) tetapkan tumpuan realistis; 2) terapkan beban pada lokasi yang tepat; 3) bandingkan resultan beban dan reaksi.</p>
<h4>Contoh &amp; latihan</h4><p>Beban 600 N menghasilkan reaksi total 600 N pada model setimbang; latihan: tentukan reaksi total untuk beban 1,2 kN.</p>
<h4>Batas Cakupan</h4><p>Prosedur ini untuk statik linear pengantar, bukan dinamika atau analisis nonlinier mendalam pada Buku 30-31.</p>
<h4>Keterkaitan</h4><p>Kondisi batas dan solusi menjadi dasar evaluasi hasil pada Subbab F.</p>
<h4>Kesalahan umum</h4><p>Tumpuan berlebih dapat menimbulkan kekakuan buatan dan reaksi yang tidak realistis.</p>
<p><strong>Sumber:</strong> Logan (2017), A First Course in the Finite Element Method, 6th ed.</p>
</details>

<details><summary><h3>F. Evaluasi Hasil dan Validasi Ringkas</h3></summary>
<p><strong>Catatan:</strong> Hasil perlu diperiksa secara fisik dan numerik sebelum digunakan untuk keputusan desain.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menilai kewajaran perpindahan, tegangan, reaksi, dan tekanan kontak.</p>
<h4>Poin bahasan</h4><p>Bentuk deformasi; tegangan lokal; keseimbangan reaksi; verifikasi dan validasi</p>
<h4>Definisi &amp; notasi</h4><p>Perpindahan u dalam meter (m) dan tegangan von Mises σ<sub>v</sub> dalam pascal (Pa) adalah keluaran umum analisis struktural.</p>
<h4>Rumus &amp; prosedur</h4><p>Regangan normal: ε = ΔL/L. Langkah: 1) periksa bentuk deformasi; 2) tinjau lokasi puncak tegangan; 3) bandingkan reaksi dan estimasi analitis.</p>
<h4>Contoh &amp; latihan</h4><p>Pemanjangan 0,1 mm pada panjang 100 mm memberi ε = 0,001; latihan: hitung regangan untuk pemanjangan 0,2 mm pada panjang sama.</p>
<h4>Batas Cakupan</h4><p>Validasi dibatasi pada pemeriksaan pengantar, bukan sertifikasi desain atau validasi eksperimen penuh.</p>
<h4>Keterkaitan</h4><p>Subbab ini merangkum hasil dari Subbab A-E dan menerapkan prinsip verifikasi Bab 9 dan Bab 10 dalam buku ini.</p>
<h4>Kesalahan umum</h4><p>Menafsirkan singularitas tegangan di tepi tajam sebagai tegangan desain tanpa pemeriksaan mesh dapat menyesatkan.</p>
<p><strong>Sumber:</strong> ASME V&amp;V 10 (2019), Standard for Verification and Validation in Computational Solid Mechanics.</p>
</details>
</details>

<details>
<summary><h2>Bab 19: Analisis Termal Statik Sederhana pada Model Elemen Hingga Sekilas</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan analisis perpindahan panas tunak dengan model elemen hingga linear.</p>

<details><summary><h3>A. Dasar Perpindahan Panas Tunak</h3></summary>
<p><strong>Catatan:</strong> Fokus pada konduksi tanpa perubahan suhu terhadap waktu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami keseimbangan energi termal pada keadaan tunak.</p>
<h4>Poin bahasan</h4><p>Konduksi panas; keadaan tunak; sumber panas; keseimbangan energi</p>
<h4>Definisi &amp; notasi</h4><p>Keadaan tunak berarti suhu tidak berubah terhadap waktu. Suhu T bersatuan K, konduktivitas termal k bersatuan W/(m·K), dan sumber panas q bersatuan W/m³.</p>
<h4>Rumus &amp; prosedur</h4><p>Persamaan konduksi tunak: ∇·(k∇T) + q = 0. Langkah: tentukan domain dan bahan; tetapkan sumber serta kondisi batas; selesaikan distribusi suhu.</p>
<h4>Contoh &amp; latihan</h4><p>Pelat 0,1 m dengan k = 10 W/(m·K) dan beda suhu 20 K memiliki gradien rata-rata 200 K/m. Latihan: hitung gradien jika beda suhu 30 K.</p>
<h4>Batas Cakupan</h4><p>Analisis dibatasi pada konduksi tunak linear, bukan transien, radiasi rinci, CFD, atau perilaku nonlinier.</p>
<h4>Keterkaitan</h4><p>Menjadi dasar pemilihan bahan dan kondisi batas pada subbab B.</p>
<h4>Kesalahan umum</h4><p>Menganggap keadaan tunak berarti suhu seragam di seluruh model.</p>
<p><strong>Sumber:</strong> Logan (2017), <em>A First Course in the Finite Element Method</em>, 6th ed.; Cook et al. (2001), <em>Concepts and Applications of Finite Element Analysis</em>, 4th ed.</p>
</details>

<details><summary><h3>B. Bahan dan Kondisi Batas Termal</h3></summary>
<p><strong>Catatan:</strong> Sifat bahan dan kondisi batas menentukan masalah yang diselesaikan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan parameter termal dan batas model secara konsisten.</p>
<h4>Poin bahasan</h4><p>Konduktivitas isotropik; suhu terukur; fluks panas; sumber panas volumetrik</p>
<h4>Definisi &amp; notasi</h4><p>Fluks panas q″ bersatuan W/m² dan suhu batas T bersatuan K atau °C untuk beda suhu. Untuk bahan isotropik, k dianggap sama pada semua arah.</p>
<h4>Rumus &amp; prosedur</h4><p>Hukum Fourier: q″ = −k∇T. Langkah: masukkan k dan sumber panas; tetapkan suhu atau fluks pada batas; periksa satuan dan arah normal.</p>
<h4>Contoh &amp; latihan</h4><p>Jika k = 20 W/(m·K) dan gradien 5 K/m, besar fluksnya 100 W/m². Latihan: tentukan besar fluks untuk k = 15 W/(m·K) dan gradien 4 K/m.</p>
<h4>Batas Cakupan</h4><p>Konveksi dan radiasi hanya dikenalkan sebagai kondisi batas sederhana, bukan model perpindahan panas terperinci.</p>
<h4>Keterkaitan</h4><p>Kondisi batas yang telah ditetapkan diterapkan pada geometri dan mesh di subbab C.</p>
<h4>Kesalahan umum</h4><p>Mencampur satuan k, suhu, panjang, atau fluks sehingga hasil tidak konsisten.</p>
<p><strong>Sumber:</strong> Logan (2017), <em>A First Course in the Finite Element Method</em>, 6th ed.; Kurowski (2022), <em>Finite Element Analysis for Design Engineers</em>, 3rd ed.</p>
</details>

<details><summary><h3>C. Geometri, Mesh, dan Elemen Termal</h3></summary>
<p><strong>Catatan:</strong> Diskretisasi mengubah geometri kontinu menjadi sistem persamaan yang dapat dihitung.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih model geometri dan mesh yang sesuai dengan persoalan termal.</p>
<h4>Poin bahasan</h4><p>Penyederhanaan geometri; elemen 1D, 2D, dan 3D; ukuran elemen; kualitas mesh</p>
<h4>Definisi &amp; notasi</h4><p>Mesh terdiri atas elemen dan simpul; suhu simpul menjadi variabel tak diketahui. Ukuran elemen h dinyatakan dalam m.</p>
<h4>Rumus &amp; prosedur</h4><p>Interpolasi suhu: T(x) ≈ N(x)Tₑ. Langkah: sederhanakan fitur yang tidak relevan; pilih jenis elemen dan ukuran awal; periksa kualitas serta kecocokan mesh.</p>
<h4>Contoh &amp; latihan</h4><p>Batang 0,2 m dengan h = 0,05 m dibagi menjadi 4 elemen satu dimensi. Latihan: tentukan jumlah elemen untuk h = 0,025 m.</p>
<h4>Batas Cakupan</h4><p>Penyiapan dibatasi pada model termal sederhana, bukan pemodelan CAD kompleks atau simulasi aliran fluida.</p>
<h4>Keterkaitan</h4><p>Mesh menjadi masukan perakitan sistem pada subbab D.</p>
<h4>Kesalahan umum</h4><p>Memakai elemen terlalu kasar di daerah perubahan suhu yang tajam.</p>
<p><strong>Sumber:</strong> FreeCAD Documentation (2026), <em>FEM Geometry Preparation and Meshing (CalculiX/Gmsh)</em>; NAFEMS (2024), <em>The Importance of Mesh Convergence / FEA Knowledge Base</em>.</p>
</details>

<details><summary><h3>D. Perakitan dan Penyelesaian Sistem FEA</h3></summary>
<p><strong>Catatan:</strong> Sistem elemen menghubungkan suhu simpul dengan masukan termal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami alur penyelesaian persamaan termal diskret.</p>
<h4>Poin bahasan</h4><p>Matriks konduktivitas; vektor sumber; penerapan kondisi batas; pemecahan sistem linear</p>
<h4>Definisi &amp; notasi</h4><p>K adalah matriks konduktivitas global, T vektor suhu simpul, dan F vektor beban termal. Satuan tiap besaran mengikuti formulasi dan dimensi model.</p>
<h4>Rumus &amp; prosedur</h4><p>Sistem global: KT = F. Langkah: rakit kontribusi elemen; terapkan kondisi batas; selesaikan T dan periksa status solver.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk K = 2 W/K dan F = 40 W pada model satu derajat kebebasan, T = 20 K. Latihan: hitung T jika F = 60 W.</p>
<h4>Batas Cakupan</h4><p>Penyelesaian dibatasi pada sistem linear tunak, bukan analisis transien atau material bergantung suhu.</p>
<h4>Keterkaitan</h4><p>Vektor suhu hasil solver ditafsirkan pada subbab E.</p>
<h4>Kesalahan umum</h4><p>Melupakan kondisi batas sehingga sistem tidak memiliki solusi unik.</p>
<p><strong>Sumber:</strong> Cook et al. (2001), <em>Concepts and Applications of Finite Element Analysis</em>, 4th ed.; Logan (2017), <em>A First Course in the Finite Element Method</em>, 6th ed.</p>
</details>

<details><summary><h3>E. Membaca Hasil Suhu dan Fluks Panas</h3></summary>
<p><strong>Catatan:</strong> Hasil perlu dibaca sebagai besaran fisik, bukan sekadar kontur warna.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menafsirkan distribusi suhu dan arah perpindahan panas.</p>
<h4>Poin bahasan</h4><p>Suhu minimum dan maksimum; gradien suhu; fluks panas; keseimbangan masukan dan keluaran</p>
<h4>Definisi &amp; notasi</h4><p>Gradien ∇T menunjukkan perubahan suhu terhadap jarak, sedangkan fluks q″ menunjukkan laju panas per luas. Fluks mengalir menuju suhu lebih rendah.</p>
<h4>Rumus &amp; prosedur</h4><p>q″ = −k∇T. Langkah: tinjau rentang suhu; periksa gradien dan fluks; bandingkan arah serta besarnya dengan kondisi batas.</p>
<h4>Contoh &amp; latihan</h4><p>Dengan k = 10 W/(m·K) dan gradien 3 K/m, besar fluks 30 W/m². Latihan: tentukan arah fluks jika suhu meningkat ke arah sumbu x positif.</p>
<h4>Batas Cakupan</h4><p>Interpretasi dibatasi pada hasil termal; tegangan akibat ekspansi termal memerlukan analisis mekanik terpisah.</p>
<h4>Keterkaitan</h4><p>Penafsiran hasil dilanjutkan dengan pemeriksaan numerik pada subbab F.</p>
<h4>Kesalahan umum</h4><p>Membaca kontur tanpa memeriksa skala, satuan, atau lokasi ekstrem.</p>
<p><strong>Sumber:</strong> Kurowski (2022), <em>Finite Element Analysis for Design Engineers</em>, 3rd ed.; Dassault Systemes (2025), <em>SOLIDWORKS Simulation Modeling Practices</em>.</p>
</details>

<details><summary><h3>F. Pemeriksaan Mesh dan Kewajaran Hasil</h3></summary>
<p><strong>Catatan:</strong> Pemeriksaan mesh pada studi termal statik pengantar membantu menilai kestabilan distribusi suhu dan fluks kalor, bukan membuktikan bahwa model sepenuhnya akurat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menilai pengaruh perhalusan mesh pada suhu T dalam °C dan fluks kalor q'' dalam W/m^2, serta memeriksa apakah pola hasil sesuai kondisi batas.</p>
<h4>Poin bahasan</h4><p>Bandingkan mesh bertahap; tinjau T_maks, T_min, dan lokasi gradien tajam; periksa q'' pada permukaan; cek satuan dan keseimbangan energi.</p>
<h4>Definisi &amp; notasi</h4><p>Konvergensi mesh ditunjukkan ketika perubahan besaran sasaran mengecil saat elemen diperhalus. Distribusi suhu menunjukkan variasi T dalam benda, sedangkan q'' menggambarkan kalor yang melintasi luasan per satuan waktu.</p>
<h4>Rumus &amp; prosedur</h4><p>Perubahan relatif T = |T₂ − T₁|/|T₂| × 100%. Gunakan perbandingan serupa untuk q''. Catat ukuran mesh dan nilai sasaran, perhalus mesh, lalu bandingkan hasil pada lokasi atau permukaan yang sama. Pastikan kondisi batas dan satuan tidak berubah.</p>
<h4>Contoh &amp; latihan</h4><p>Jika T_maks berubah dari 86,4 °C menjadi 86,8 °C, perubahan relatifnya sekitar 0,46%. Periksa juga apakah lokasi suhu maksimum tetap masuk akal. Latihan: bandingkan q'' sebesar 120 dan 123 W/m^2.</p>
<h4>Batas Cakupan</h4><p>Perbandingan ini merupakan pemeriksaan awal, bukan pengganti verifikasi formal, validasi terhadap pengukuran, atau analisis ketidakpastian. Puncak lokal dapat sensitif terhadap geometri dan kondisi batas.</p>
<h4>Keterkaitan</h4><p>Pemeriksaan ini mendukung verifikasi model sebelum hasil studi termal statik digunakan untuk interpretasi lebih lanjut.</p>
<h4>Kesalahan umum</h4><p>Menganggap solver yang selesai sebagai bukti konvergensi; membandingkan nilai dari lokasi berbeda; atau mengabaikan q'' saat distribusi suhu tampak halus.</p>
<p><strong>Sumber:</strong> NAFEMS (2024), bagian mesh convergence; ASME V&amp;V 10 (2019), bagian verification and validation.</p>
</details>

<details><summary><h3>G. Alur Kerja dan Pelaporan Analisis Termal</h3></summary>
<p><strong>Catatan:</strong> Alur kerja tertib membuat model mudah ditinjau dan diulang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun laporan ringkas yang menjelaskan asumsi, model, dan hasil.</p>
<h4>Poin bahasan</h4><p>Tujuan analisis; asumsi bahan dan batas; rincian mesh; hasil serta pemeriksaan</p>
<h4>Definisi &amp; notasi</h4><p>Verifikasi memeriksa ketepatan penyelesaian model, sedangkan validasi membandingkan model dengan perilaku nyata. Cantumkan satuan SI secara konsisten.</p>
<h4>Rumus &amp; prosedur</h4><p>Alur dokumentasi: tujuan → model → kondisi batas → mesh → hasil → pemeriksaan. Langkah: catat asumsi; simpan parameter dan versi model; laporkan hasil beserta keterbatasannya.</p>
<h4>Contoh &amp; latihan</h4><p>Model batang 0,2 m dengan k = 15 W/(m·K) dan batas 300 K serta 320 K melaporkan suhu dan asumsi tunak. Latihan: tulis dua pemeriksaan yang perlu dicantumkan.</p>
<h4>Batas Cakupan</h4><p>Bab ini hanya pengantar; tidak mencakup desain rinci, kopling multiphysics, nonlinier, CFD, atau validasi eksperimental lengkap.</p>
<h4>Keterkaitan</h4><p>Alur ini menghubungkan dasar FEA Buku 22 dengan praktik simulasi dan verifikasi pada Buku 30–32.</p>
<h4>Kesalahan umum</h4><p>Menyajikan gambar hasil tanpa kondisi batas, satuan, asumsi, atau informasi mesh.</p>
<p><strong>Sumber:</strong> ASME V&amp;V 10 (2019), <em>Standard for Verification and Validation in Computational Solid Mechanics</em>; Dassault Systemes (2025), <em>SOLIDWORKS Simulation Modeling Practices</em>.</p>
</details>
</details>

<details>
<summary><h2>Bab 20: Latihan Mengubah Satu Kondisi Batas dan Membaca Perubahan Tegangannya</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih perubahan satu kondisi batas pada analisis statik linear dan pembacaan dampaknya terhadap tegangan.</p>

<details><summary><h3>A. Menetapkan Kondisi Batas Acuan</h3></summary>
<p><strong>Catatan:</strong> Model acuan diperlukan agar perubahan hasil dapat dibandingkan secara adil.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun model dasar dengan geometri, material, beban, tumpuan, dan mesh yang terdokumentasi.</p>
<h4>Poin bahasan</h4><p>tumpuan dan beban; satuan konsisten; mesh tetap; keluaran tegangan</p>
<h4>Definisi &amp; notasi</h4><p>Kondisi batas menentukan perpindahan atau gaya yang dikenakan pada model. Gunakan gaya F dalam N dan tegangan σ dalam Pa.</p>
<h4>Rumus &amp; prosedur</h4><p>σnom = F/A. Langkah: tetapkan geometri dan material; pasang tumpuan serta beban; simpan mesh dan hasil acuan.</p>
<h4>Contoh &amp; latihan</h4><p>Batang A = 100 mm² menerima F = 1.000 N, sehingga σnom = 10 MPa. Latihan: catat tumpuan, beban, dan tegangan maksimum model sendiri.</p>
<h4>Batas Cakupan</h4><p>Bab ini membatasi diri pada elastisitas linear, bukan analisis nonlinier atau CFD.</p>
<h4>Keterkaitan</h4><p>Gunakan konsep pemodelan dan tumpuan dari bab prasyarat FEA.</p>
<h4>Kesalahan umum</h4><p>Mengubah mesh atau material bersamaan dengan kondisi batas mengaburkan penyebab perubahan hasil.</p>
<p><strong>Sumber:</strong> Logan (2017), <em>A First Course in the Finite Element Method</em>, edisi ke-6.</p>
</details>

<details><summary><h3>B. Mengubah Lokasi Tumpuan</h3></summary>
<p><strong>Catatan:</strong> Perpindahan tumpuan dapat mengubah jalur beban dan konsentrasi tegangan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menguji dampak pemindahan satu tumpuan tanpa mengubah variabel model lainnya.</p>
<h4>Poin bahasan</h4><p>tumpuan tetap; lokasi tumpuan; reaksi; konsentrasi tegangan</p>
<h4>Definisi &amp; notasi</h4><p>Reaksi R adalah gaya yang timbul pada tumpuan, dalam N. Bandingkan tegangan pada lokasi fisik yang sama untuk kedua model.</p>
<h4>Rumus &amp; prosedur</h4><p>ΣF = 0. Langkah: duplikasi model acuan; pindahkan satu tumpuan; jalankan solver dan bandingkan reaksi serta tegangan.</p>
<h4>Contoh &amp; latihan</h4><p>Balok dengan F = 500 N memiliki reaksi total 500 N pada keadaan setimbang. Latihan: geser tumpuan 20 mm dan catat perubahan tegangan maksimum.</p>
<h4>Batas Cakupan</h4><p>Contoh memakai statik linear; efek kontak dan perubahan besar bentuk tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Bandingkan hasil dengan kondisi acuan pada Subbab A.</p>
<h4>Kesalahan umum</h4><p>Tegangan puncak dekat tumpuan dapat dipengaruhi singularitas geometri atau idealisasi tumpuan.</p>
<p><strong>Sumber:</strong> Cook et al. (2001), <em>Concepts and Applications of Finite Element Analysis</em>, edisi ke-4.</p>
</details>

<details><summary><h3>C. Mengubah Arah atau Besar Gaya</h3></summary>
<p><strong>Catatan:</strong> Perubahan beban merupakan uji langsung atas respons model terhadap kondisi batas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menilai perubahan tegangan akibat mengubah hanya besar atau arah gaya.</p>
<h4>Poin bahasan</h4><p>beban terpusat; arah gaya; tegangan normal; respons linear</p>
<h4>Definisi &amp; notasi</h4><p>F adalah gaya dalam N dan A luas penampang dalam m². Pada kondisi linear, penggandaan gaya menggandakan respons tegangan.</p>
<h4>Rumus &amp; prosedur</h4><p>σ = F/A. Langkah: pertahankan model acuan; ubah satu komponen gaya; bandingkan tegangan dan reaksi.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk A = 2 × 10⁻⁴ m², F = 200 N memberi σ = 1 MPa. Latihan: gandakan F dan periksa apakah tegangan turut berlipat dua.</p>
<h4>Batas Cakupan</h4><p>Hubungan ini mengasumsikan respons linear dan tidak mencakup plastisitas atau CFD.</p>
<h4>Keterkaitan</h4><p>Gunakan model acuan Subbab A dan metode perbandingan Subbab B.</p>
<h4>Kesalahan umum</h4><p>Gaya yang tidak seimbang dapat menghasilkan reaksi tak wajar atau gerak benda tegar.</p>
<p><strong>Sumber:</strong> Kurowski (2022), <em>Finite Element Analysis for Design Engineers</em>, edisi ke-3.</p>
</details>

<details><summary><h3>D. Mengubah Kendala Perpindahan</h3></summary>
<p><strong>Catatan:</strong> Kendala perpindahan yang terlalu ketat dapat membuat model lebih kaku daripada struktur nyata.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menguji pengaruh mengunci atau membebaskan satu derajat kebebasan.</p>
<h4>Poin bahasan</h4><p>derajat kebebasan; perpindahan; kekakuan efektif; reaksi tumpuan</p>
<h4>Definisi &amp; notasi</h4><p>u adalah perpindahan dalam m. Kendala u = 0 berarti perpindahan pada arah tersebut ditahan.</p>
<h4>Rumus &amp; prosedur</h4><p>K = F/u. Langkah: identifikasi arah kendala; ubah satu derajat kebebasan; bandingkan perpindahan dan tegangan.</p>
<h4>Contoh &amp; latihan</h4><p>Jika F = 100 N dan u = 0,5 mm, kekakuan efektif K = 200.000 N/m. Latihan: bebaskan satu arah tumpuan dan amati perubahan hasil.</p>
<h4>Batas Cakupan</h4><p>Pemodelan sambungan rinci dan kontak nonlinier berada di luar cakupan bab ini.</p>
<h4>Keterkaitan</h4><p>Hasil perubahan kendala dibandingkan dengan model acuan pada Subbab A.</p>
<h4>Kesalahan umum</h4><p>Mengunci semua arah tanpa dasar fisik dapat menimbulkan tegangan semu.</p>
<p><strong>Sumber:</strong> Dassault Systemes (2025), <em>SOLIDWORKS Simulation Modeling Practices</em>.</p>
</details>

<details><summary><h3>E. Membandingkan Respons dengan Konsistensi</h3></summary>
<p><strong>Catatan:</strong> Perbandingan terkontrol membantu memisahkan pengaruh kondisi batas dari artefak numerik. Perubahan tumpuan dapat mengubah respons secara besar meski geometri dan beban tetap.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mencatat dan menafsirkan perubahan lendutan serta tegangan setelah satu kondisi batas diubah.</p>
<h4>Poin bahasan</h4><p>lendutan maksimum; tegangan; lokasi evaluasi; mesh; pemeriksaan konvergensi</p>
<h4>Definisi &amp; notasi</h4><p>Perubahan relatif adalah Δu/u₀ atau Δσ/σ₀. u₀ dan σ₀ ialah nilai acuan, sedangkan Δu dan Δσ ialah selisih terhadap acuan.</p>
<h4>Rumus &amp; prosedur</h4><p>Perubahan (%) = 100(x₁ − x₀)/x₀. Samakan geometri, beban, mesh, dan keluaran; ubah hanya tumpuan; lalu bandingkan nilai, lokasi puncak, dan keseimbangan reaksi.</p>
<h4>Contoh &amp; latihan</h4><p>Pada balok L = 600 mm, perubahan tumpuan jepit menjadi sendi menaikkan lendutan dari 0,35 mm menjadi 1,40 mm. Rasio 1,40/0,35 = 4, sehingga lendutan menjadi empat kali lipat, atau naik 300%. Jelaskan perubahan kekangan rotasi dan ulangi pada mesh lebih rapat.</p>
<h4>Batas Cakupan</h4><p>Contoh menunjukkan sensitivitas terhadap kondisi batas, bukan hasil universal. Validasi formal dan analisis nonlinier tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Gunakan keluaran Subbab B, C, atau D dan pastikan satuan serta lokasi evaluasi konsisten.</p>
<h4>Kesalahan umum</h4><p>Menganggap perubahan puncak selalu akibat tumpuan tanpa memeriksa mesh, lokasi tegangan, beban, dan reaksi dapat menyesatkan.</p>
<p><strong>Sumber:</strong> Logan (2017), pembahasan elemen balok dan kondisi batas; NAFEMS (2024), <em>Mesh Convergence</em>; ASME V&amp;V 10 (2019), bagian verifikasi dan validasi model komputasi.</p>
</details>
</details>

<h2>Daftar Pustaka</h2>
<ul>
<li>ASME V&amp;V 10. (2019). <em>Standard for Verification and Validation in Computational Solid Mechanics</em>. American Society of Mechanical Engineers.</li>
<li>Cook, R. D., Malkus, D. S., Plesha, M. E., &amp; Witt, R. J. (2001). <em>Concepts and Applications of Finite Element Analysis</em> (4th ed.). John Wiley &amp; Sons.</li>
<li>Dassault Systemes. (2025). <em>SOLIDWORKS Simulation Modeling Practices</em>. Dassault Systemes SolidWorks Corporation.</li>
<li>FreeCAD Documentation. (2026). <em>FEM Geometry Preparation and Meshing (CalculiX and Gmsh)</em>. FreeCAD Project.</li>
<li>Kurowski, P. M. (2022). <em>Finite Element Analysis for Design Engineers</em> (3rd ed.). SAE International.</li>
<li>Logan, D. L. (2017). <em>A First Course in the Finite Element Method</em> (6th ed.). Cengage Learning.</li>
<li>NAFEMS. (2024). <em>The Importance of Mesh Convergence and FEA Knowledge Base</em>. NAFEMS Ltd.</li>
</ul>
