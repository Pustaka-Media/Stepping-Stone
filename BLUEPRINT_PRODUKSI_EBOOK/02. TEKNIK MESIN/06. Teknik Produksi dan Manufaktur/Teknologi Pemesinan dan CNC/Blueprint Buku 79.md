<h1>CAD/CAM: Dari Gambar CAD ke Lintasan Pahat</h1>

<h2>Daftar Bab Buku 79</h2>

<p><strong>Batas Cakupan:</strong> Buku ini membahas alur kerja CAD/CAM untuk pemesinan: persiapan model CAD, definisi stock/WCS/fixture, tool library, strategi toolpath 2,5D (facing, adaptive, contour, lubang) dan 3D (roughing, parallel, contour, scallop, pencil), simulasi tabrakan, post-processor, serta setup sheet. Pemrograman G-code manual dibahas pada Buku 78 dan pemesinan 5-sumbu/turn-mill pada Buku 80.</p>

<details>
<summary><h2>Bab 1: Peran CAD/CAM dalam Alur Manufaktur Digital</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas perpindahan geometri desain menjadi proses CAM yang dapat diverifikasi, tanpa mengajarkan pemrograman G-code manual secara mendalam atau strategi pemesinan 5-sumbu.</p>
  <details>
  <summary><h3>A. Integrasi desain CAD ke pemrograman lintasan pahat CAM</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada penerusan geometri dan informasi desain dari CAD ke CAM serta pemeriksaan kelayakan geometri untuk pemesinan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengidentifikasi geometri yang diperlukan CAM dan memeriksa satuan serta orientasi model sebelum membuat lintasan.</p>
  <h4>Poin bahasan</h4><p>Model CAD menyediakan geometri nominal, sedangkan CAM menggunakan geometri tersebut bersama batas benda kerja, pahat, dan operasi untuk menghitung lintasan. Toleransi geometri dan satuan harus diperiksa saat impor agar ukuran lintasan tidak menyimpang dari rancangan (Groover, 2020, Ch. 7).</p>
  <h4>Definisi &amp; notasi</h4><p>CAD adalah perancangan berbantuan komputer; CAM adalah manufaktur berbantuan komputer; satuan panjang baku SI ialah milimeter (mm) atau meter (m), dengan satuan model dinyatakan eksplisit.</p>
  <h4>Rumus &amp; prosedur</h4><p>Skala impor k = L_CAM/L_CAD. Langkah 1: ukur panjang acuan pada model CAD, L_CAD. Langkah 2: ukur panjang yang sama setelah impor, L_CAM, lalu hitung k; nilai ideal k = 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Panjang acuan CAD 120 mm dan hasil impor 120 mm, sehingga k = 120/120 = 1. Jawaban: skala sesuai; latihan, jika hasil impor 12 mm, hitung k (Jawaban: 0,1, model terimpor pada sepersepuluh skala).</p>
  <h4>Batas Cakupan</h4><p>Bab ini membahas transfer dan validasi model, sedangkan perincian penulisan blok G-code manual menjadi cakupan Buku 78.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mendahului B yang membedakan fitur CAD umum dari persiapan CAM.</p>
  <h4>Kesalahan umum</h4><p>Menganggap unit tanpa satuan pada berkas netral selalu ditafsirkan sama oleh semua sistem dapat menghasilkan model berskala keliru.</p>
  </details>
  <details>
  <summary><h3>B. Perbedaan fitur CAD umum (rumpun lain) vs persiapan CAM</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada perbedaan tujuan fitur CAD untuk representasi desain dan fitur CAM untuk menentukan kondisi pemotongan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengelompokkan sedikitnya tiga masukan sebagai data desain atau data persiapan proses CAM.</p>
  <h4>Poin bahasan</h4><p>Fitur CAD seperti rongga, pola, dan fillet menyatakan bentuk atau maksud desain, sedangkan CAM memerlukan informasi proses seperti bidang kerja, batas pemesinan, pahat, dan strategi pemotongan. Fitur parametrik CAD tidak otomatis menentukan urutan operasi atau kondisi pemotongan (Smid, 2007, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>Fitur desain adalah unsur geometri atau parametrik pada model; fitur persiapan CAM adalah data proses; diameter pahat d dinyatakan dalam mm dan putaran spindel n dalam putaran per menit (r/min).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kecepatan potong V = πdn/1000, dengan V dalam m/min, d dalam mm, dan n dalam r/min. Langkah 1: masukkan d dan n yang dipilih. Langkah 2: hitung V dan bandingkan dengan rekomendasi material-pahat.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk d = 10 mm dan n = 3000 r/min, V = π × 10 × 3000/1000 = 94,25 m/min. Jawaban: kecepatan potong sekitar 94,2 m/min; latihan, hitung V untuk d = 8 mm dan n = 2000 r/min (Jawaban: 50,3 m/min).</p>
  <h4>Batas Cakupan</h4><p>Pemilihan strategi dan parameter CAM dibahas pada tingkat pengantar, bukan pemrograman G-code manual Buku 78 atau desain fitur untuk seluruh rumpun rekayasa.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti A dan mendahului C tentang keuntungan CAM dibanding pemrograman manual.</p>
  <h4>Kesalahan umum</h4><p>Menganggap fitur rongga CAD sudah menetapkan diameter pahat, kedalaman potong, dan urutan pengerjaan merupakan kekeliruan karena data tersebut adalah keputusan proses.</p>
  </details>
  <details>
  <summary><h3>C. Keuntungan CAM dibanding pemrograman G-code manual (Buku 78)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada perbandingan pembuatan lintasan melalui CAM dengan penyusunan blok G-code secara manual.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung penghematan waktu pemrograman dari satu kasus sederhana dan menyebutkan satu batas verifikasi CAM.</p>
  <h4>Poin bahasan</h4><p>CAM dapat menghasilkan rangkaian gerak dari geometri dan parameter operasi sehingga mengurangi pengetikan koordinat berulang, tetapi hasilnya tetap harus diperiksa melalui simulasi dan pascapemrosesan. Program keluaran bergantung pada konfigurasi mesin dan postprocessor, sehingga tidak boleh dianggap universal (Smid, 2007, Ch. 8).</p>
  <h4>Definisi &amp; notasi</h4><p>G-code adalah kelompok kode persiapan gerak mesin; waktu pemrograman t dinyatakan dalam menit (min), dan penghematan relatif dihitung terhadap waktu manual.</p>
  <h4>Rumus &amp; prosedur</h4><p>Penghematan waktu S = (t_manual − t_CAM)/t_manual × 100%. Langkah 1: catat kedua waktu untuk pekerjaan setara. Langkah 2: substitusikan nilainya dan kalikan hasil rasio dengan 100%.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika pemrograman manual memerlukan 90 min dan CAM 30 min, S = (90 − 30)/90 × 100% = 66,7%. Jawaban: waktu pemrograman berkurang 66,7%; latihan, hitung S jika waktunya 60 min dan 24 min (Jawaban: 60%).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan ini membandingkan alur kerja saja; sintaks, modalitas, dan latihan penulisan G-code manual tetap berada di Buku 78.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti B dan mendahului D tentang format pertukaran geometri.</p>
  <h4>Kesalahan umum</h4><p>Mengirim keluaran CAM ke mesin tanpa memastikan postprocessor sesuai kontrol mesin dapat menghasilkan kode yang tidak cocok atau gerak yang tidak diharapkan.</p>
  </details>
  <details>
  <summary><h3>D. Format file pertukaran geometri: STEP, IGES, Parasolid, DXF</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada karakter umum format pertukaran dan pemeriksaan geometri setelah impor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memilih format yang sesuai untuk model padat, permukaan, atau gambar 2D dan memeriksa skala hasil impor.</p>
  <h4>Poin bahasan</h4><p>STEP umumnya digunakan untuk pertukaran model produk, IGES untuk pertukaran geometri seperti kurva dan permukaan, Parasolid untuk data kernel geometri yang kompatibel, dan DXF untuk gambar 2D serta entitas terkait. Dukungan fitur dan hasil terjemahan bergantung pada perangkat lunak sumber serta tujuan, sehingga validasi geometri sesudah impor diperlukan (Oberg et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>STEP adalah format pertukaran data produk standar; IGES adalah spesifikasi pertukaran grafis teknik; Parasolid adalah format geometri terkait kernel Parasolid; DXF adalah format pertukaran gambar; ukuran dinyatakan dalam mm.</p>
  <h4>Rumus &amp; prosedur</h4><p>Galat relatif panjang e = |L_impor − L_acuan|/L_acuan × 100%. Langkah 1: ukur panjang acuan dan panjang setelah impor. Langkah 2: hitung e dan bandingkan dengan toleransi proyek.</p>
  <h4>Contoh &amp; latihan</h4><p>L_acuan = 100 mm dan L_impor = 99,9 mm, sehingga e = |99,9 − 100|/100 × 100% = 0,1%. Jawaban: galat relatif 0,1%; latihan, hitung e untuk L_impor = 99,5 mm (Jawaban: 0,5%).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas pertukaran geometri untuk persiapan CAM, bukan spesifikasi lengkap setiap standar atau pemrograman G-code Buku 78.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti C dan mendahului E tentang tahapan baku alur kerja CAM.</p>
  <h4>Kesalahan umum</h4><p>Menganggap DXF selalu membawa model padat 3D yang tertutup dapat menyebabkan operator CAM tidak memiliki volume benda untuk dihitung.</p>
  </details>
  <details>
  <summary><h3>E. Tahapan baku alur kerja: stock, fixture, toolpath, simulasi, post</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada urutan penyiapan bahan awal, pencekaman, lintasan, verifikasi, dan keluaran program mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menyusun lima tahap alur kerja sesuai urutan dan menghitung sisa bahan dari ukuran stock dan bagian jadi.</p>
  <h4>Poin bahasan</h4><p>Stock menetapkan bahan awal, fixture menetapkan cara benda kerja ditahan, toolpath menentukan gerak pahat, simulasi memeriksa potensi tabrakan dan sisa material, lalu postprocessor menghasilkan kode sesuai kontrol mesin. Simulasi mengurangi risiko kesalahan tetapi tidak menggantikan pemeriksaan pemasangan dan verifikasi di mesin (Smid, 2007, Ch. 8).</p>
  <h4>Definisi &amp; notasi</h4><p>Stock adalah bahan awal; fixture adalah perlengkapan pencekam; toolpath adalah lintasan pahat; postprocessor adalah penerjemah data lintasan ke format kontrol mesin; dimensi dinyatakan dalam mm.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sisa panjang bahan ΔL = L_stock − L_jadi. Langkah 1: catat panjang stock dan panjang bagian jadi pada sumbu yang sama. Langkah 2: kurangkan panjang bagian jadi dari panjang stock.</p>
  <h4>Contoh &amp; latihan</h4><p>Stock 160 mm dan panjang bagian jadi 120 mm menghasilkan ΔL = 160 − 120 = 40 mm. Jawaban: sisa panjang total 40 mm; latihan, jika stock 150 mm dan bagian jadi 118 mm, hitung ΔL (Jawaban: 32 mm).</p>
  <h4>Batas Cakupan</h4><p>Alur kerja berhenti pada post dan verifikasi dasar; pembahasan strategi pemesinan 5-sumbu menjadi cakupan Buku 80.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti D dan mendahului F tentang batas cakupan Buku 79 terhadap buku terkait.</p>
  <h4>Kesalahan umum</h4><p>Menetapkan stock tanpa memperhitungkan material penjepitan dapat membuat benda kerja tidak cukup aman untuk dicekam sepanjang operasi.</p>
  </details>
  <details>
  <summary><h3>F. Pembagian cakupan Buku 79 terhadap Buku 78 dan Buku 80</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada batas materi agar pembaca memahami posisi Buku 79 di antara pemrograman manual dan pemesinan 5-sumbu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memetakan tiga topik ke buku yang tepat berdasarkan keluaran belajar masing-masing.</p>
  <h4>Poin bahasan</h4><p>Buku 79 berpusat pada alur dari geometri CAD, persiapan CAM, simulasi, hingga keluaran postprocessor untuk pemesinan dasar. Buku 78 berfokus pada pemrograman G-code manual, sedangkan Buku 80 menangani konsep dan praktik pemesinan 5-sumbu yang tidak dijabarkan sebagai materi inti di sini (Groover, 2020, Ch. 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Cakupan adalah batas topik yang diajarkan; 3-sumbu merujuk pada gerak linear X, Y, dan Z, sedangkan 5-sumbu menambahkan dua sumbu rotasi yang dikendalikan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jumlah sumbu terkoordinasi n = n_linear + n_rotasi. Langkah 1: hitung sumbu linear dan sumbu rotasi yang dikendalikan. Langkah 2: jumlahkan keduanya untuk mengelompokkan cakupan pengantar.</p>
  <h4>Contoh &amp; latihan</h4><p>Mesin dengan X, Y, Z, A, dan B memiliki n = 3 + 2 = 5 sumbu. Jawaban: topik strategi dan orientasi simultan mesin tersebut masuk cakupan Buku 80; latihan, mesin dengan X, Y, Z, dan A memiliki berapa sumbu (Jawaban: 4 sumbu).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini menetapkan pemisahan materi: G-code manual dirujuk ke Buku 78 dan pemesinan 5-sumbu dirujuk ke Buku 80.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menutup bab setelah E yang merangkum alur kerja CAM.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan penggunaan mesin dengan lima sumbu fisik dan pemesinan simultan 5-sumbu dapat mencampuradukkan konfigurasi mesin dengan strategi pemotongan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Persiapan Model CAD untuk Pemesinan (DFM/CAM Prep)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membatasi persiapan model CAD pada pemeriksaan dan penyesuaian geometri agar dapat diterjemahkan secara andal menjadi operasi CAM, tanpa membahas pembuatan lintasan pahat atau pemrograman mesin.</p>
  <details>
  <summary><h3>A. Pembersihan Geometri Cacat: Gap, Permukaan Ganda, dan Normal Terbalik</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menemukan dan memperbaiki diskontinuitas tepi, permukaan berimpit, serta arah normal yang tidak konsisten pada model impor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengukur gap antartepi, menentukan apakah gap memenuhi toleransi penyambungan, dan memeriksa orientasi normal sebelum model digunakan dalam CAM.</p>
  <h4>Poin bahasan</h4><p>Ukur jarak terpendek antara pasangan tepi yang seharusnya bertemu, lalu sambungkan hanya jika jaraknya tidak melebihi toleransi perbaikan yang ditetapkan untuk model. Hapus permukaan ganda dan samakan arah normal permukaan agar sisi dalam dan luar solid dapat dikenali secara konsisten (Oberg et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>Gap, g, adalah jarak antara dua tepi yang dimaksudkan untuk tersambung, dalam milimeter (mm); toleransi penyambungan, τ, adalah batas jarak yang diizinkan, dalam mm; normal adalah vektor satuan yang menunjukkan arah tegak lurus permukaan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat sambungan: g ≤ τ. Langkah 1: ukur g pada tepi yang berpasangan dan tetapkan τ sesuai kebutuhan model; langkah 2: sambungkan jika g ≤ τ, lalu periksa permukaan ganda dan arah normal.</p>
  <h4>Contoh &amp; latihan</h4><p>Model memiliki gap g = 0,032 mm dan toleransi penyambungan τ = 0,050 mm; karena 0,032 ≤ 0,050, tepi dapat disambungkan. Latihan: jika g = 0,060 mm dengan τ yang sama, apakah tepi disambungkan? (Jawaban: Tidak, karena 0,060 di atas 0,050 mm.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini mencakup perbaikan geometri model CAD dan tidak membahas penyusunan urutan gerak mesin seperti pada Buku 78 pemrograman G-code manual.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menjadi pemeriksaan awal sebelum penutupan lubang sementara dan penyederhanaan fitur kecil pada subbab B.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan toleransi penyambungan tanpa memeriksa bentuk tepi dapat menutup gap yang sebenarnya merupakan fitur desain.</p>
  </details>
  <details>
  <summary><h3>B. Menutup Lubang Sementara (Capping) dan Menyederhanakan Logo Kecil</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menutup bukaan yang tidak diperlukan untuk strategi pemesinan serta menyederhanakan detail logo yang terlalu kecil untuk direproduksi oleh pahat terpilih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membedakan lubang yang boleh ditutup sementara dari fitur desain yang harus dipertahankan, serta menghitung rasio lebar fitur terhadap diameter pahat.</p>
  <h4>Poin bahasan</h4><p>Capping membuat penutup sementara pada bukaan yang tidak memengaruhi batas pemesinan, tetapi penutup harus ditandai agar tidak dianggap sebagai perubahan geometri produk. Untuk logo kecil, bandingkan lebar detail dengan diameter pahat dan sederhanakan detail yang tidak dapat dicapai secara fisik oleh pahat tersebut (Oberg et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>Capping adalah pembuatan permukaan penutup sementara pada bukaan model; w adalah lebar fitur logo, dalam mm; D adalah diameter pahat, dalam mm; rasio ketercapaian, q, adalah perbandingan w terhadap D.</p>
  <h4>Rumus &amp; prosedur</h4><p>q = w/D. Langkah 1: identifikasi bukaan sementara dan buat penutup yang tidak mengubah batas desain; langkah 2: hitung q untuk detail logo dan sederhanakan detail yang lebih sempit daripada kemampuan pahat yang dipilih.</p>
  <h4>Contoh &amp; latihan</h4><p>Logo memiliki garis selebar w = 0,40 mm dan pahat yang direncanakan berdiameter D = 1,00 mm, sehingga q = 0,40/1,00 = 0,40; garis tersebut lebih sempit daripada diameter pahat dan perlu disederhanakan atau dihilangkan dari strategi pemesinan. Latihan: hitung q untuk w = 0,75 mm dan D = 1,50 mm. (Jawaban: q = 0,50.)</p>
  <h4>Batas Cakupan</h4><p>Capping di sini hanya untuk persiapan model CAM dan bukan pengubahan permanen desain; pemilihan orientasi kompleks untuk menjangkau detail termasuk pembahasan Buku 80 pemesinan 5-sumbu.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti pemeriksaan geometri pada subbab A dan mendahului evaluasi radius sudut dalam pada subbab C.</p>
  <h4>Kesalahan umum</h4><p>Menutup lubang desain sebagai penutup sementara tanpa menandainya dapat membuat batas benda kerja yang diproses berbeda dari desain yang dimaksud.</p>
  </details>
  <details>
  <summary><h3>C. Evaluasi Radius Sudut Dalam terhadap Diameter End Mill</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memeriksa apakah radius sudut dalam model dapat dicapai oleh end mill dengan diameter yang direncanakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung radius minimum yang dapat dimesin dengan end mill dan memutuskan apakah pahat yang dipilih sesuai dengan radius desain.</p>
  <h4>Poin bahasan</h4><p>End mill silindris tidak dapat menghasilkan radius sudut dalam yang lebih kecil daripada radius pahat, yaitu setengah diameternya. Jika radius desain lebih kecil, pilih pahat berdiameter lebih kecil atau ubah fitur melalui persetujuan desain, bukan dengan menganggap lintasan akan menghilangkan sisa material (Groover, 2020, Ch. 24).</p>
  <h4>Definisi &amp; notasi</h4><p>R adalah radius sudut dalam desain, dalam mm; D adalah diameter end mill, dalam mm; r_p adalah radius pahat, dalam mm; kelonggaran radius adalah selisih antara radius desain dan radius pahat.</p>
  <h4>Rumus &amp; prosedur</h4><p>r_p = D/2 dan syarat ketercapaian geometris adalah R ≥ r_p. Langkah 1: hitung r_p dari diameter pahat; langkah 2: bandingkan R dengan r_p dan pilih pahat yang memenuhi syarat atau eskalasikan perubahan desain.</p>
  <h4>Contoh &amp; latihan</h4><p>Radius sudut desain R = 3,2 mm dan end mill berdiameter D = 6,0 mm, sehingga r_p = 6,0/2 = 3,0 mm dan kelonggaran radius = 3,2 − 3,0 = 0,2 mm; fitur dapat dicapai secara geometris. Latihan: apakah pahat D = 8,0 mm dapat mencapai R = 3,0 mm? (Jawaban: Tidak, karena r_p = 4,0 mm lebih besar daripada R.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini menilai ketercapaian radius dalam dari ukuran pahat dan tidak membahas strategi orientasi atau penghindaran tabrakan pada Buku 80 pemesinan 5-sumbu.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti penyederhanaan fitur kecil pada subbab B dan mendahului penambahan material lebih untuk finishing pada subbab D.</p>
  <h4>Kesalahan umum</h4><p>Memilih end mill dengan radius pahat lebih besar daripada radius sudut desain akan menyisakan material pada sudut tersebut.</p>
  </details>
  <details>
  <summary><h3>D. Penambahan Material Lebih (Draft/Stock Allowance) untuk Finishing</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menetapkan material lebih pada tahap roughing agar tersedia stok yang terkendali untuk operasi finishing.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung ukuran roughing dari ukuran akhir dan allowance finishing serta membedakan allowance radial dari allowance pada ukuran total.</p>
  <h4>Poin bahasan</h4><p>Allowance finishing adalah material yang sengaja ditinggalkan setelah roughing untuk dihilangkan pada lintasan finishing. Untuk fitur luar yang simetris, allowance radial ditambahkan pada kedua sisi sehingga perubahan ukuran total adalah dua kali allowance radial (Smid, 2007, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>A_r adalah allowance radial per sisi, dalam mm; W_f adalah ukuran akhir total, dalam mm; W_r adalah ukuran setelah roughing, dalam mm; draft adalah geometri tirus yang berbeda dari allowance material.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk fitur luar simetris, W_r = W_f + 2A_r. Langkah 1: tetapkan ukuran akhir W_f dan allowance radial A_r; langkah 2: hitung W_r, lalu verifikasi bahwa stok tersisa pada setiap sisi sama dengan A_r.</p>
  <h4>Contoh &amp; latihan</h4><p>Ukuran akhir balok W_f = 20,00 mm dengan allowance radial A_r = 0,20 mm per sisi menghasilkan W_r = 20,00 + 2(0,20) = 20,40 mm; stok tersisa adalah 0,20 mm pada tiap sisi. Latihan: hitung W_r jika W_f = 32,00 mm dan A_r = 0,15 mm. (Jawaban: W_r = 32,30 mm.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas allowance pada model dan bukan perintah kompensasi pahat atau urutan blok G-code dalam Buku 78 pemrograman G-code manual.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti evaluasi radius pada subbab C dan mendahului penetapan toleransi impor pada subbab E.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan allowance 0,20 mm hanya sekali pada ukuran total untuk fitur simetris menghasilkan allowance radial 0,10 mm per sisi, bukan 0,20 mm.</p>
  </details>
  <details>
  <summary><h3>E. Menentukan Toleransi Impor Model Solid dan Kurva</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menetapkan dan memeriksa toleransi impor agar penyimpangan geometri solid dan kurva tetap sesuai kebutuhan model dan CAM.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung galat impor dari geometri acuan dan membandingkannya dengan toleransi yang ditetapkan sebelum model diteruskan ke CAM.</p>
  <h4>Poin bahasan</h4><p>Toleransi impor membatasi penyimpangan geometri hasil konversi terhadap geometri sumber, sedangkan toleransi kurva mengendalikan kedekatan representasi kurva terhadap bentuk acuan. Tetapkan toleransi cukup kecil untuk mempertahankan fitur penting, lalu verifikasi simpangan pada area dengan kelengkungan atau detail rapat (Oberg et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>τ_i adalah toleransi impor, dalam mm; d_s adalah jarak atau dimensi pada geometri sumber, dalam mm; d_i adalah jarak atau dimensi hasil impor, dalam mm; e adalah galat impor, dalam mm.</p>
  <h4>Rumus &amp; prosedur</h4><p>e = |d_i − d_s| dan syarat penerimaan adalah e ≤ τ_i. Langkah 1: ukur dimensi atau simpangan hasil impor terhadap sumber; langkah 2: terima jika e ≤ τ_i, atau impor ulang dengan pengaturan yang lebih ketat jika syarat gagal.</p>
  <h4>Contoh &amp; latihan</h4><p>Dimensi acuan d_s = 100,000 mm dan hasil impor d_i = 100,012 mm, sehingga e = |100,012 − 100,000| = 0,012 mm; dengan τ_i = 0,020 mm, hasil memenuhi toleransi karena 0,012 ≤ 0,020 mm. Latihan: apakah e = 0,025 mm memenuhi τ_i = 0,020 mm? (Jawaban: Tidak, karena 0,025 di atas 0,020 mm.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi pembahasan pada ketelitian geometri impor dan tidak mencakup pemilihan format pertukaran atau strategi lintasan pahat.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menutup rangkaian persiapan model setelah allowance finishing pada subbab D dan menjadi pemeriksaan akhir sebelum model diproses dalam CAM.</p>
  <h4>Kesalahan umum</h4><p>Menganggap model lolos hanya karena dimensi keseluruhan sesuai, tanpa memeriksa galat lokal pada kurva atau fitur kecil.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Definisi Stock, WCS, dan Pemodelan Fixture</h2></summary>
<p><strong>Catatan:</strong> Bab ini menetapkan geometri bahan awal, acuan koordinat, representasi fixture, jarak aman, dan informasi setup digital tanpa membahas pembuatan lintasan pahat secara rinci.</p>
  <details>
  <summary><h3>A. Pemilihan bentuk stock: blok persegi, silinder, dan casting STL</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pemilihan representasi stock yang sesuai dengan bentuk bahan awal dan kebutuhan simulasi pengurangan material.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memilih satu dari tiga bentuk stock untuk suatu benda kerja dan menyatakan dimensi awalnya dalam satuan SI.</p>
  <h4>Poin bahasan</h4><p>Untuk blok persegi, tentukan panjang, lebar, tinggi, dan allowance; untuk silinder, tentukan diameter serta panjang; untuk casting STL, periksa skala, orientasi, dan ketertutupan mesh sebelum dipakai sebagai stock. Volume blok adalah V = p l t dan volume silinder adalah V = πD²L/4, sedangkan casting STL diperlakukan sebagai geometri mesh, bukan bentuk analitik sederhana (Oberg et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>Stock adalah bahan awal yang akan dimesin; p, l, t, D, dan L masing-masing menyatakan panjang, lebar, tinggi, diameter, dan panjang silinder dalam mm; STL adalah format mesh segitiga tanpa satuan bawaan sehingga skala harus ditetapkan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Blok: V = p l t; silinder: V = πD²L/4. Langkah 1: ukur bahan awal dan pilih bentuk stock yang paling mendekati. Langkah 2: masukkan dimensi atau mesh STL, lalu verifikasi skala serta orientasinya.</p>
  <h4>Contoh &amp; latihan</h4><p>Balok berukuran 120 mm × 80 mm × 40 mm memiliki volume 384.000 mm³. Latihan: hitung volume silinder berdiameter 50 mm dan panjang 100 mm (Jawaban: 196.350 mm³).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan terbatas pada definisi bentuk dan ukuran stock, bukan strategi roughing atau pemilihan parameter pemotongan.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menjadi dasar geometri bahan awal untuk subbab B tentang penentuan WCS.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan mesh STL berskala inci sebagai milimeter membuat stock tampak 25,4 kali lebih kecil dari ukuran sebenarnya.</p>
  </details>
  <details>
  <summary><h3>B. Penentuan Work Coordinate System (WCS) sejajar setup mesin</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada penempatan titik asal dan orientasi sumbu WCS agar konsisten dengan pemasangan benda kerja di mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menetapkan titik nol WCS dan mencocokkan arah sumbu X, Y, dan Z dengan setup mesin pada satu contoh kerja.</p>
  <h4>Poin bahasan</h4><p>WCS menetapkan asal dan orientasi koordinat benda kerja, sedangkan koordinat mesin tetap mengacu pada sistem koordinat mesin; sumbu Z kerja umumnya sejajar sumbu spindle untuk setup frais tiga sumbu. Transformasi posisi dapat ditulis p_m = R p_w + t, dengan R sebagai matriks rotasi dan t sebagai vektor translasi (Smid, 2007, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>WCS adalah Work Coordinate System; p_w dan p_m adalah vektor posisi dalam WCS dan koordinat mesin dalam mm; R adalah matriks rotasi tanpa satuan; t adalah vektor translasi dalam mm.</p>
  <h4>Rumus &amp; prosedur</h4><p>p_m = R p_w + t. Langkah 1: pilih titik asal yang dapat disentuh atau diukur pada benda kerja. Langkah 2: sejajarkan sumbu WCS dengan sumbu setup, lalu verifikasi arah positif dan offset terhadap koordinat mesin.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika R = I dan t = (250, 120, 80) mm, titik WCS (20, 10, 5) mm menjadi koordinat mesin (270, 130, 85) mm. Latihan: untuk titik WCS (0, 0, 0) mm dengan transformasi yang sama, tentukan koordinat mesin (Jawaban: (250, 120, 80) mm).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas penetapan acuan koordinat dan offset, bukan pemrograman gerak G-code manual sebagaimana dibahas dalam Buku 78.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menggunakan stock dari subbab A dan menyediakan acuan untuk pemodelan fixture pada subbab C.</p>
  <h4>Kesalahan umum</h4><p>Membalik arah sumbu Z WCS terhadap arah sumbu spindle dapat membuat simulasi menunjukkan gerak menjauh ketika operator mengharapkan gerak mendekat.</p>
  </details>
  <details>
  <summary><h3>C. Pemodelan ragum, klem, dan soft jaw untuk deteksi tabrakan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada representasi geometri elemen penjepit yang berpotensi bersinggungan dengan pahat atau komponen mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memasukkan ragum, klem, dan soft jaw sebagai geometri fixture serta memeriksa potensi tabrakan pada volume kerja yang ditentukan.</p>
  <h4>Poin bahasan</h4><p>Modelkan badan ragum, rahang, klem, dan soft jaw pada posisi aktual terhadap WCS, termasuk tinggi penjepitan dan bagian yang menonjol ke area potong. Periksa tabrakan pahat, holder, dan benda kerja terhadap seluruh geometri fixture, bukan hanya terhadap stock (Groover, 2020, Ch. 24).</p>
  <h4>Definisi &amp; notasi</h4><p>Fixture adalah perangkat pemegang benda kerja; soft jaw adalah rahang lunak yang dapat dibentuk sesuai benda kerja; tabrakan adalah irisan geometri tak diinginkan; dimensi model dinyatakan dalam mm.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jarak aman lokal d = d_min − r, dengan d_min jarak terpendek antara lintasan luar alat dan fixture dalam mm serta r margin aman dalam mm. Langkah 1: posisikan model fixture sesuai setup aktual. Langkah 2: jalankan pemeriksaan tabrakan dan pastikan d ≥ 0 pada area yang diperiksa.</p>
  <h4>Contoh &amp; latihan</h4><p>Jarak terpendek holder ke badan ragum adalah 8 mm dan margin aman yang dipilih 2 mm, sehingga d = 8 − 2 = 6 mm dan pemeriksaan memenuhi syarat. Latihan: jika jarak terpendek 1,5 mm dengan margin 2 mm, tentukan d (Jawaban: −0,5 mm, tidak memenuhi syarat).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada geometri fixture untuk pemeriksaan tabrakan, bukan desain kinematika atau strategi orientasi pemesinan 5-sumbu dalam Buku 80.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menerapkan WCS dari subbab B dan menyediakan geometri penghalang untuk penentuan jarak aman pada subbab D.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan tinggi kepala klem dalam model dapat membuat simulasi menyatakan lintasan aman meskipun holder nyata menyentuh klem.</p>
  </details>
  <details>
  <summary><h3>D. Penentuan jarak bebas (clearance plane dan retract plane)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada penetapan bidang gerak aman di atas stock dan fixture untuk perpindahan pendekat serta penarikan pahat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung tinggi clearance plane dan retract plane dari tinggi penghalang tertinggi serta margin yang ditentukan.</p>
  <h4>Poin bahasan</h4><p>Clearance plane adalah bidang aman untuk perpindahan melintasi penghalang, sedangkan retract plane adalah bidang penarikan pahat sebelum perpindahan berikutnya; keduanya harus dinilai terhadap stock dan fixture. Untuk orientasi sumbu Z vertikal, tinggi bidang dapat ditetapkan dari elevasi penghalang tertinggi ditambah margin aman (Smid, 2007, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>z_max adalah elevasi tertinggi stock atau fixture dalam mm; c adalah margin clearance dalam mm; z_c adalah tinggi clearance plane dalam mm; z_r adalah tinggi retract plane dalam mm.</p>
  <h4>Rumus &amp; prosedur</h4><p>z_c = z_max + c dan z_r = z_max + r, dengan r margin retract dalam mm. Langkah 1: ukur z_max terhadap WCS. Langkah 2: pilih c dan r sesuai setup, lalu masukkan z_c dan z_r serta verifikasi tidak ada penghalang di atas bidang tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika z_max = 75 mm, c = 10 mm, dan r = 5 mm, maka z_c = 85 mm dan z_r = 80 mm. Latihan: untuk z_max = 62 mm dan c = 8 mm, hitung z_c (Jawaban: 70 mm).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini menetapkan bidang aman geometris dan tidak menentukan feed, kecepatan spindle, atau siklus tetap G-code.</p>
  <h4>Keterkaitan</h4><p>Subbab ini memakai geometri fixture dari subbab C dan hasilnya dicatat pada setup sheet di subbab E.</p>
  <h4>Kesalahan umum</h4><p>Mengukur clearance dari permukaan stock alih-alih dari fixture tertinggi dapat menyebabkan pahat melintasi klem pada ketinggian yang tidak aman.</p>
  </details>
  <details>
  <summary><h3>E. Penyusunan setup sheet digital untuk operator mesin</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada penyajian informasi setup yang dapat ditelusuri operator sebelum menjalankan operasi pemesinan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menyusun setup sheet digital yang memuat identitas benda kerja, stock, WCS, fixture, jarak aman, dan pemeriksaan awal.</p>
  <h4>Poin bahasan</h4><p>Setup sheet digital sebaiknya mencatat nomor benda kerja, revisi model, material, dimensi stock, titik asal WCS, orientasi sumbu, fixture, alat, dan nilai bidang aman. Sertakan tampilan setup yang menunjukkan arah sumbu dan lokasi penjepitan agar informasi dapat dicocokkan dengan pemasangan nyata (Oberg et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>Setup sheet adalah lembar instruksi setup; revisi adalah penanda versi dokumen atau model; WCS, dimensi stock, dan nilai clearance dicatat dengan satuan yang dinyatakan secara eksplisit, umumnya mm.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kelengkapan setup (%) = 100 × n_lengkap/n_wajib. Langkah 1: tetapkan daftar kolom wajib dan isi data setup yang telah diverifikasi. Langkah 2: hitung kelengkapan, tinjau kecocokan dokumen dengan mesin, lalu terbitkan revisi yang disetujui.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari 12 kolom wajib, 11 telah terisi dan diverifikasi, sehingga kelengkapan = 100 × 11/12 = 91,7%. Latihan: jika 10 dari 10 kolom wajib lengkap, tentukan persentase kelengkapan (Jawaban: 100%).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas dokumentasi setup operator, bukan penyusunan program G-code manual yang menjadi cakupan Buku 78.</p>
  <h4>Keterkaitan</h4><p>Subbab ini merangkum stock, WCS, fixture, dan bidang aman dari subbab A sampai D sebelum pekerjaan diteruskan ke bab berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Menerbitkan setup sheet tanpa nomor revisi model dapat membuat operator memakai titik asal atau dimensi stock dari versi yang sudah berubah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Pustaka Pahat (Tool Library) dan Pemegang Pahat</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pendefinisian, pengukuran, pemilihan, dan pengelolaan data pahat serta holder di pustaka CAM, tanpa membahas strategi lintasan secara mendalam.</p>
  <details>
  <summary><h3>A. Pendefinisian geometri end mill flat, ball nose, dan bull nose</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada parameter geometri yang membedakan tiga jenis frais ujung dan dampaknya terhadap representasi pahat di CAM.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memasukkan diameter, radius sudut, jumlah gigi, dan panjang flute untuk ketiga jenis pahat ke pustaka CAM dengan satuan yang konsisten.</p>
  <h4>Poin bahasan</h4><p>End mill flat memiliki ujung datar, ball nose memiliki radius ujung sama dengan setengah diameter nominal, sedangkan bull nose memiliki radius sudut ujung lebih kecil dari setengah diameter. Untuk bull nose, masukkan radius sudut terukur sebagai parameter terpisah agar simulasi kontak dan sisa material tidak menganggap ujungnya datar atau berbentuk bola penuh (Oberg et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>D = diameter nominal (mm); rε = radius sudut bull nose (mm); z = jumlah gigi (tanpa satuan); Lf = panjang flute (mm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk ball nose, R = D/2; contoh dua langkah: 1) masukkan D = 10 mm; 2) hitung R = 10/2 = 5 mm dan masukkan sebagai radius ujung. Untuk bull nose, tetapkan rε terukur secara terpisah dari D.</p>
  <h4>Contoh &amp; latihan</h4><p>Pahat ball nose berdiameter 12 mm memiliki R = 12/2 = 6 mm; jawabannya, radius ujungnya 6 mm. Latihan: bull nose D = 10 mm dengan rε = 0,8 mm, berapa radius sudut yang dimasukkan? (Jawaban: 0,8 mm).</p>
  <h4>Batas Cakupan</h4><p>Cakupan berhenti pada definisi geometri dan model pahat 3-sumbu, bukan kompensasi atau pemrograman G-code manual seperti pada Buku 78.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mendahului B, yang mengukur panjang flute, overhang, dan holder untuk melengkapi model geometri pahat.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah mengisi bull nose sebagai ball nose sehingga CAM memodelkan radius ujung terlalu besar.</p>
  </details>
  <details>
  <summary><h3>B. Pengukuran overhang, flute length, dan geometri holder</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pengukuran panjang rakitan pahat dan pengisian geometri holder agar simulasi memiliki batas fisik yang benar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung overhang dan membedakan panjang flute dari panjang rakitan pahat berdasarkan datum yang ditentukan.</p>
  <h4>Poin bahasan</h4><p>Overhang adalah panjang pahat yang menonjol dari muka holder hingga ujung pahat, sedangkan flute length adalah panjang bagian bergalur yang dapat memotong. Model holder sebaiknya memuat diameter dan panjang segmen yang relevan terhadap potensi tabrakan, dengan datum ukur yang sama seperti setup mesin (Smid, 2007, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>Lf = panjang flute (mm); Lo = overhang dari muka holder ke ujung pahat (mm); Ls = panjang batang pahat dari ujung flute ke ujung pahat (mm); geometri holder = diameter dan panjang tiap segmen holder (mm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika datum ukur berada di ujung pahat, Lo = jarak muka holder ke ujung pahat. Dua langkah kerja: 1) ukur jarak muka holder ke batas flute dan catat Lf yang tertera atau terukur; 2) ukur muka holder ke ujung pahat untuk memperoleh Lo, lalu masukkan kontur holder per segmen.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari muka holder ke ujung pahat terukur 65 mm, dan panjang flute 25 mm; panjang batang di luar flute adalah 65 - 25 = 40 mm. Jawaban: Lo = 65 mm dan bagian batang di luar flute = 40 mm. Latihan: bila Lo = 72 mm dan Lf = 30 mm, berapa panjang batang di luar flute? (Jawaban: 42 mm).</p>
  <h4>Batas Cakupan</h4><p>Cakupan dibatasi pada pengukuran dan pemodelan holder untuk pemeriksaan CAM, bukan analisis dinamis atau optimasi pemesinan 5-sumbu seperti pada Buku 80.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti A dan menyiapkan data rakitan pahat sebelum pemilihan lapisan pada C.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang sering terjadi ialah memakai panjang flute sebagai overhang, sehingga pemeriksaan tabrakan holder menjadi tidak akurat.</p>
  </details>
  <details>
  <summary><h3>C. Pemilihan lapisan pahat (TiAlN, AlCrN, DLC) di database CAM</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pencatatan jenis lapisan dan pembatasan penggunaannya berdasarkan rekomendasi produsen serta pasangan material benda kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih entri lapisan yang sesuai rekomendasi produsen dan mencatat batas penggunaan material pada database CAM.</p>
  <h4>Poin bahasan</h4><p>TiAlN dan AlCrN lazim dipertimbangkan untuk pemotongan logam pada kondisi yang direkomendasikan produsen, sedangkan DLC sering dipilih untuk material nonferrous tertentu seperti aluminium dan grafit. Nama lapisan di pustaka CAM merupakan metadata, sehingga kecocokan aktual tetap harus diverifikasi terhadap substrat, material benda kerja, pendingin, dan panduan produsen (Oberg et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>TiAlN = titanium aluminium nitrida; AlCrN = aluminium kromium nitrida; DLC = diamond-like carbon; lapisan adalah film permukaan pahat, bukan geometri pahat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tidak ada rumus universal untuk memilih lapisan; gunakan aturan verifikasi dua langkah: 1) cocokkan material benda kerja dan kondisi pemotongan dengan tabel produsen; 2) catat lapisan serta batas rekomendasinya pada entri pahat CAM.</p>
  <h4>Contoh &amp; latihan</h4><p>Tabel produsen untuk pahat tertentu merekomendasikan DLC pada aluminium dan TiAlN pada baja; untuk operasi aluminium, pilih entri DLC, bukan menyalin entri TiAlN. Jawaban: gunakan DLC hanya jika rekomendasi itu berlaku untuk pahat dan kondisi tersebut. Latihan: tabel produsen menyatakan AlCrN untuk baja tahan panas, material yang diproses baja tahan panas; entri mana yang dipilih? (Jawaban: AlCrN, sesuai tabel produsen).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas pencatatan lapisan dan verifikasi pemilihan, bukan kimia deposisi atau pengembangan lapisan pahat.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti B dan menjadi salah satu masukan saat menetapkan preset parameter potong pada D.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan nyata ialah menganggap semua lapisan TiAlN, AlCrN, atau DLC dapat dipertukarkan tanpa memeriksa material dan rekomendasi produsennya.</p>
  </details>
  <details>
  <summary><h3>D. Penetapan preset parameter potong (Vc, fz, ap, ae) per material</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada penyimpanan parameter awal pemotongan yang sesuai material dan geometri pahat serta dapat ditelusuri sumbernya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung putaran spindel dan laju pemakanan dari Vc, fz, diameter, dan jumlah gigi, lalu mencatat ap dan ae sebagai nilai preset.</p>
  <h4>Poin bahasan</h4><p>Kecepatan potong Vc dan gerak makan per gigi fz dipakai untuk menghitung putaran spindel n dan laju pemakanan vf, sedangkan ap dan ae menyatakan kedalaman potong aksial dan lebar potong radial. Nilai preset harus mengikuti data produsen untuk kombinasi pahat, material, kekakuan, dan kondisi pendinginan, lalu diuji secara terkendali sebelum digunakan sebagai standar produksi (Groover, 2020, Ch. 23).</p>
  <h4>Definisi &amp; notasi</h4><p>Vc = kecepatan potong (m/min); D = diameter pahat (mm); n = putaran spindel (r/min); fz = gerak makan per gigi (mm/gigi); z = jumlah gigi; vf = laju pemakanan (mm/min); ap = kedalaman aksial (mm); ae = lebar radial (mm).</p>
  <h4>Rumus &amp; prosedur</h4><p>n = 1000Vc/(πD); vf = fz × z × n. Dua langkah kerja: 1) hitung n dari Vc dan D; 2) hitung vf dari fz, z, dan n, kemudian catat ap serta ae sesuai batas rekomendasi produsen.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk Vc = 150 m/min, D = 10 mm, fz = 0,05 mm/gigi, dan z = 4: n = 1000 × 150/(π × 10) = 4774,6 r/min; vf = 0,05 × 4 × 4774,6 = 954,9 mm/min. Jika preset yang disetujui menetapkan ap = 2 mm dan ae = 3 mm, simpan nilai tersebut bersama sumber rekomendasinya. Latihan: dengan fz = 0,04 mm/gigi, z = 4, dan n = 5000 r/min, berapa vf? (Jawaban: 800 mm/min).</p>
  <h4>Batas Cakupan</h4><p>Preset dalam subbab ini adalah titik awal pemotongan, bukan pengganti validasi mesin, pahat, benda kerja, dan kondisi penjepitan.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti C dan mendahului E, yang menyelaraskan identitas pahat dan offset dengan mesin CNC aktual.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis ialah memasukkan Vc dalam m/min ke rumus putaran tanpa faktor konversi 1000 saat D dinyatakan dalam mm.</p>
  </details>
  <details>
  <summary><h3>E. Sinkronisasi nomor T, H, dan D dengan mesin CNC aktual</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pemetaan identitas pahat di CAM ke nomor alat dan offset yang benar pada kontrol mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuat tabel silang nomor T, offset panjang H, dan offset radius atau diameter D serta memverifikasi pemetaannya sebelum menjalankan program.</p>
  <h4>Poin bahasan</h4><p>Nomor T umumnya menunjuk alat atau stasiun, sedangkan H dan D menunjuk register offset yang penggunaannya dapat berbeda menurut kontrol dan konfigurasi mesin. Pemetaan harus diperiksa pada daftar alat, tabel offset, dan prosedur pengendali mesin; jangan menganggap nomor H atau D selalu sama dengan nomor T tanpa verifikasi (Smid, 2007, Ch. 4).</p>
  <h4>Definisi &amp; notasi</h4><p>T = nomor alat atau stasiun; H = nomor register kompensasi panjang; D = nomor register kompensasi radius atau diameter sesuai kontrol; satuan offset panjang dan radius umumnya mm.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pemetaan adalah relasi konfigurasi, bukan rumus numerik universal: CAM T_i → alat mesin i; CAM H_j → register panjang j; CAM D_k → register radius/diameter k. Dua langkah kerja: 1) cocokkan tabel alat CAM dengan tabel alat dan offset kontrol; 2) verifikasi nomor serta nilai offset melalui prosedur aman mesin sebelum siklus produksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Tabel mesin menyatakan pahat pada stasiun 7 memakai offset panjang H7 sebesar 120,00 mm dan offset radius D7 sebesar 5,00 mm; program dan konfigurasi CAM harus memanggil T7, H7, serta D7 hanya jika pemetaan kontrol memang demikian. Jawaban: pemetaan yang diverifikasi adalah T7-H7-D7 dengan nilai offset tersebut. Latihan: jika tabel kontrol memetakan T3 ke H8 dan D8, pasangan offset apa yang dicatat? (Jawaban: H8 dan D8).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi pembahasan pada sinkronisasi pustaka dan tabel offset, bukan penulisan siklus atau pemrograman G-code manual seperti pada Buku 78.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menutup Bab 4 dengan menggunakan geometri dan preset dari A sampai D untuk membentuk identitas pahat yang konsisten.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan berisiko ialah mengasumsikan T5 selalu memakai H5 dan D5, padahal tabel offset kontrol dapat memakai pemetaan berbeda.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Strategi Roughing 2,5D: Facing dan Adaptive Clearing</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pemilihan dan pengendalian lintasan roughing 2,5D untuk facing dan pocket, tanpa membahas pemrograman G-code manual atau pemesinan 5-sumbu.</p>
  <details>
  <summary><h3>A. Pemilihan jalur facing zig-zag vs satu arah untuk permukaan rata</h3></summary>
  <p><strong>Catatan:</strong> Bahas pemilihan pola gerak pahat berdasarkan lebar permukaan, stepover, arah pemotongan, dan gerak balik nonpemotongan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung jumlah lintasan dan panjang pemotongan untuk membandingkan dua pola facing pada bidang persegi panjang.</p>
  <h4>Poin bahasan</h4><p>Pada jalur zig-zag, pahat bergantian arah di ujung lintasan, sedangkan jalur satu arah mengembalikan pahat tanpa memotong sebelum lintasan berikutnya. Bandingkan waktu siklus dengan memperhitungkan panjang pemotongan, gerak balik, dan batas akselerasi mesin (Smid, 2007, Ch. 10).</p>
  <h4>Definisi &amp; notasi</h4><p>W = lebar bidang (mm); L = panjang lintasan (mm); s = stepover (mm); N = jumlah lintasan, bilangan bulat.</p>
  <h4>Rumus &amp; prosedur</h4><p>N = ceil(W/s); panjang pemotongan ≈ N × L. Langkah 1: hitung N dengan membulatkan W/s ke atas. Langkah 2: kalikan N dengan L, lalu tambahkan gerak nonpemotongan bila membandingkan waktu siklus.</p>
  <h4>Contoh &amp; latihan</h4><p>Bidang memiliki W = 100 mm dan L = 80 mm, dengan s = 40 mm. N = ceil(100/40) = 3 dan panjang pemotongan ≈ 3 × 80 = 240 mm; zig-zag menghindari gerak balik kosong sepanjang lintasan, tetapi pembalikan arah perlu diperhitungkan. Latihan: jika W = 90 mm dan s = 30 mm, tentukan N (Jawaban: 3 lintasan).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan berhenti pada strategi jalur CAM dan tidak mencakup sintaks kontrol gerak yang dirujuk Buku 78 pemrograman G-code manual.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menjadi dasar pola lintasan sebelum pembahasan pocket konvensional pada subbab B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap zig-zag selalu lebih cepat tanpa memperhitungkan perlambatan dan pembalikan arah pada ujung lintasan.</p>
  </details>
  <details>
  <summary><h3>B. Strategi pocket konvensional (offset) dan sudut lonjakan beban</h3></summary>
  <p><strong>Catatan:</strong> Uraikan lintasan offset bertingkat pada pocket dan perubahan beban pahat saat memasuki sudut dalam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menentukan rasio keterlibatan radial dari diameter pahat dan lebar potong serta mengidentifikasi lokasi lonjakan beban.</p>
  <h4>Poin bahasan</h4><p>Lintasan offset mengikuti kontur pocket secara bertahap, dan keterlibatan radial dapat meningkat tajam ketika pahat mencapai sudut dalam. Radius sudut, diameter pahat, dan strategi masuk perlu diperiksa agar beban potong tidak melampaui kondisi yang direncanakan (Groover, 2020, Ch. 22).</p>
  <h4>Definisi &amp; notasi</h4><p>D = diameter pahat (mm); ae = lebar keterlibatan radial (mm); r = rasio keterlibatan radial, tanpa satuan; sudut lonjakan beban adalah lokasi bertambahnya keterlibatan pahat secara mendadak.</p>
  <h4>Rumus &amp; prosedur</h4><p>r = ae/D. Langkah 1: tentukan ae dari geometri lintasan pada segmen lurus. Langkah 2: bagi ae dengan D, lalu periksa apakah geometri sudut dapat meningkatkan nilai ae setempat.</p>
  <h4>Contoh &amp; latihan</h4><p>Pahat D = 10 mm memotong dengan ae = 2 mm pada lintasan lurus, sehingga r = 2/10 = 0,20 atau 20%. Jika lintasan sudut membuat ae setempat menjadi 5 mm, r setempat menjadi 5/10 = 0,50 atau 50%, menandakan beban radial lebih tinggi. Latihan: hitung r untuk D = 12 mm dan ae = 3 mm (Jawaban: 0,25 atau 25%).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi pembahasan pada pocket 2,5D dan tidak membahas orientasi pahat mult sumbu dalam Buku 80 pemesinan 5-sumbu.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti pemilihan facing pada subbab A dan mendahului adaptive clearing pada subbab C.</p>
  <h4>Kesalahan umum</h4><p>Memakai nilai ae pada segmen lurus sebagai nilai tetap tanpa mengevaluasi kenaikannya di sudut dalam.</p>
  </details>
  <details>
  <summary><h3>C. High-Efficiency Milling (HEM) dan adaptive/trochoidal clearing</h3></summary>
  <p><strong>Catatan:</strong> Jelaskan lintasan adaptif atau trokoidal yang menjaga keterlibatan radial relatif rendah saat mengosongkan material pocket.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membedakan lintasan adaptif dari offset konvensional melalui pengendalian keterlibatan radial dan pola geraknya.</p>
  <h4>Poin bahasan</h4><p>HEM memanfaatkan keterlibatan radial yang terkendali dengan kedalaman aksial yang dapat relatif besar sesuai kemampuan pahat dan mesin. Lintasan adaptif atau trokoidal mengatur jalur agar perubahan beban lebih terkendali daripada lintasan yang menekan pahat langsung ke sudut pocket (Kalpakjian &amp; Schmid, 2023, Ch. 24).</p>
  <h4>Definisi &amp; notasi</h4><p>HEM (High-Efficiency Milling) adalah strategi milling dengan keterlibatan radial terkendali; adaptive clearing adalah lintasan adaptif yang mengatur jalur terhadap material tersisa; trokoidal adalah gerak melengkung berulang; ae dalam mm; D dalam mm.</p>
  <h4>Rumus &amp; prosedur</h4><p>r = ae/D. Langkah 1: pilih D dan ae sesuai batas proses yang tervalidasi. Langkah 2: hitung r dan periksa lintasan simulasi untuk memastikan keterlibatan aktual tidak melonjak pada sudut atau sisa material.</p>
  <h4>Contoh &amp; latihan</h4><p>Pahat berdiameter 12 mm menggunakan ae = 1,8 mm pada lintasan adaptif, sehingga r = 1,8/12 = 0,15 atau 15%. Nilai ini menunjukkan keterlibatan radial nominal 15%, tetapi kelayakan tetap bergantung pada pahat, material, kedalaman aksial, dan kemampuan mesin. Latihan: hitung r untuk D = 10 mm dan ae = 2 mm (Jawaban: 0,20 atau 20%).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan berfokus pada roughing 2,5D dan tidak mencakup strategi pemotongan dengan orientasi sumbu yang berubah pada Buku 80 pemesinan 5-sumbu.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti pocket offset pada subbab B dan mendahului pengendalian engagement angle serta chip thinning pada subbab D.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan kedalaman aksial hanya karena keterlibatan radial rendah tanpa memeriksa batas beban pahat dan daya mesin.</p>
  </details>
  <details>
  <summary><h3>D. Pengendalian engagement angle dan chip thinning compensation</h3></summary>
  <p><strong>Catatan:</strong> Bahas hubungan keterlibatan radial, sudut kontak pahat, tebal geram, dan kompensasi laju pemakanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung faktor chip thinning dan laju pemakanan terkoreksi untuk kondisi keterlibatan radial kurang dari setengah diameter pahat.</p>
  <h4>Poin bahasan</h4><p>Untuk pemotongan periferal dengan ae/D kurang dari 0,5, tebal geram maksimum lebih kecil daripada pemakanan per gigi yang diprogram akibat chip thinning. Kompensasi pemakanan harus memakai faktor geometri tersebut dan tetap dibatasi oleh rekomendasi pahat serta kapasitas mesin (Smid, 2007, Ch. 10).</p>
  <h4>Definisi &amp; notasi</h4><p>ae = keterlibatan radial (mm); D = diameter pahat (mm); fz = pemakanan per gigi (mm/gigi); hmax = tebal geram maksimum (mm); z = jumlah gigi; n = putaran spindel (putaran/menit); vf = laju pemakanan (mm/menit).</p>
  <h4>Rumus &amp; prosedur</h4><p>k = 2√[(ae/D)(1 − ae/D)]; hmax = fz × k; fz terkoreksi = htarget/k; vf = n × z × fz terkoreksi. Langkah 1: hitung k dari ae/D. Langkah 2: hitung fz terkoreksi dari target tebal geram, lalu gunakan untuk menentukan vf.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan D = 10 mm, ae = 1 mm, htarget = 0,08 mm, n = 6000 putaran/menit, dan z = 4, ae/D = 0,1 sehingga k = 2√(0,1 × 0,9) = 0,6; fz terkoreksi = 0,08/0,6 = 0,1333 mm/gigi dan vf = 6000 × 4 × 0,1333 ≈ 3200 mm/menit. Latihan: jika htarget = 0,06 mm dengan kondisi lain sama, tentukan vf (Jawaban: 2400 mm/menit).</p>
  <h4>Batas Cakupan</h4><p>Rumus chip thinning ini dibatasi pada pemotongan periferal dengan ae/D kurang dari 0,5, bukan pemodelan lengkap kondisi pemotongan multi-sumbu.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti adaptive clearing pada subbab C dan menjadi dasar evaluasi produktivitas pada subbab E.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan faktor k lalu memakai pemakanan per gigi target sebagai pemakanan aktual pada keterlibatan radial rendah.</p>
  </details>
  <details>
  <summary><h3>E. Perhitungan laju pembuangan material (MRR) pada roughing</h3></summary>
  <p><strong>Catatan:</strong> Uraikan estimasi MRR dari kedalaman aksial, keterlibatan radial, dan laju pemakanan pada lintasan roughing.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung MRR dalam mm³/menit dan mengonversinya ke cm³/menit untuk membandingkan kondisi roughing.</p>
  <h4>Poin bahasan</h4><p>Untuk pemotongan dengan lebar dan kedalaman potong yang tetap, MRR dihitung dari luas penampang material terpotong dikalikan laju pemakanan. Nilai hasil perhitungan merupakan estimasi geometris dan perlu dibandingkan dengan batas daya, torsi, pahat, serta kekakuan sistem (Groover, 2020, Ch. 22).</p>
  <h4>Definisi &amp; notasi</h4><p>MRR = laju pembuangan material (mm³/menit); ap = kedalaman aksial potong (mm); ae = lebar keterlibatan radial (mm); vf = laju pemakanan (mm/menit); 1 cm³ = 1000 mm³.</p>
  <h4>Rumus &amp; prosedur</h4><p>MRR = ap × ae × vf. Langkah 1: samakan satuan panjang dalam mm dan masukkan ap, ae, serta vf. Langkah 2: kalikan ketiganya dan bagi hasil dengan 1000 untuk memperoleh cm³/menit.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada ap = 2 mm, ae = 4 mm, dan vf = 1200 mm/menit, MRR = 2 × 4 × 1200 = 9600 mm³/menit = 9,6 cm³/menit. Latihan: hitung MRR untuk ap = 3 mm, ae = 2 mm, dan vf = 1000 mm/menit (Jawaban: 6000 mm³/menit atau 6 cm³/menit).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan ini mengasumsikan penampang potong konstan dan tidak menggantikan analisis daya mesin atau pembahasan pemesinan 5-sumbu dalam Buku 80.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menutup urutan strategi roughing setelah kompensasi pemakanan pada subbab D.</p>
  <h4>Kesalahan umum</h4><p>Mencampur satuan mm³/menit dengan cm³/menit tanpa membagi hasil konversi dengan 1000.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Strategi Contouring dan Finishing 2,5D</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas strategi CAM untuk contouring dan finishing 2,5D, dari arah pemotongan sampai pemeriksaan hasil permukaan, tanpa membahas pemrograman G-code manual secara lengkap atau pemesinan 5-sumbu.</p>
  <details>
  <summary><h3>A. Pemilihan Arah Potong Climb Milling vs Conventional Milling</h3></summary>
  <p><strong>Catatan:</strong> Uraikan pengaruh arah gerak pahat terhadap pembentukan geram, gaya potong, dan mutu tepi pada contouring 2,5D.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memilih climb milling atau conventional milling untuk dua kondisi pemesinan dengan menyebutkan arah gerak relatif pahat dan benda kerja serta satu pertimbangan proses.</p>
  <h4>Poin bahasan</h4><p>Pada climb milling, gerak tangensial pahat di titik kontak searah dengan gerak makan benda kerja, sedangkan pada conventional milling kedua arah tersebut berlawanan. Climb milling umumnya dipilih pada mesin dengan kekakuan dan pengendalian backlash yang memadai, sedangkan conventional milling dapat dipertimbangkan saat kondisi permukaan atau kekakuan mesin membatasi pilihan; (Smid, 2007, Ch. 5)</p>
  <h4>Definisi &amp; notasi</h4><p>Climb milling: pemotongan dengan arah gerak tangensial pahat searah gerak makan; conventional milling: arah gerak tangensial pahat berlawanan dengan gerak makan; f_z: pemakanan per gigi, dalam mm/gigi; n: putaran spindel, dalam putaran/menit.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kecepatan makan untuk pahat bergigi z: v_f = f_z × z × n (mm/menit). Langkah 1: tentukan f_z, jumlah gigi z, dan putaran n; langkah 2: hitung v_f, lalu pilih arah potong sesuai arah gerak relatif dan kondisi mesin.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk f_z = 0,05 mm/gigi, z = 4, dan n = 3.000 putaran/menit, v_f = 0,05 × 4 × 3.000 = 600 mm/menit; pada mesin kaku dengan backlash terkendali, climb milling dapat dipilih untuk contour akhir. Latihan: hitung v_f jika f_z = 0,04 mm/gigi, z = 3, dan n = 2.500 putaran/menit (Jawaban: 300 mm/menit).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada pemilihan arah potong dalam operasi contour 2,5D dan tidak mencakup penentuan parameter seluruh siklus dengan pemrograman G-code manual pada Buku 78.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menjadi dasar pemilihan strategi sebelum pengaturan lintasan masuk dan keluar pada subbab B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap climb milling selalu lebih aman tanpa memeriksa backlash dan kekakuan mesin dapat menyebabkan pahat tertarik masuk ke benda kerja.</p>
  </details>
  <details>
  <summary><h3>B. Pengaturan Lead-in/Lead-out Tangensial dan Overlap Titik Temu</h3></summary>
  <p><strong>Catatan:</strong> Bahas lintasan masuk dan keluar yang menyinggung kontur serta panjang overlap untuk mengurangi bekas sambungan pada profil tertutup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung panjang busur lead tangensial dan persentase overlap dari ukuran lintasan yang diberikan.</p>
  <h4>Poin bahasan</h4><p>Lead-in dan lead-out tangensial menyambungkan lintasan pendekatan atau penarikan dengan kontur tanpa perubahan arah mendadak pada titik sambungan. Pada profil tertutup, overlap membawa lintasan melewati titik awal sejauh tertentu agar bekas pertemuan lintasan tidak meninggalkan sisa material, dengan tetap memeriksa ruang bebas dan risiko pemotongan berlebih; (Smid, 2007, Ch. 5)</p>
  <h4>Definisi &amp; notasi</h4><p>Lead-in: lintasan masuk menuju kontur; lead-out: lintasan keluar dari kontur; overlap: panjang lintasan yang melewati titik temu; R: jari-jari busur dalam mm; θ: sudut busur dalam radian; L: panjang kontur dalam mm.</p>
  <h4>Rumus &amp; prosedur</h4><p>Panjang busur s = R × θ (mm), dengan θ dalam radian; persentase overlap = 100 × o/L (%). Langkah 1: ubah sudut busur ke radian dan hitung s; langkah 2: bagi panjang overlap o dengan panjang kontur L dan kalikan 100%.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk lead berbentuk busur dengan R = 5 mm dan θ = 90° = π/2 rad, s = 5 × π/2 = 7,85 mm; jika kontur sepanjang 120 mm diberi overlap 1,5 mm, persentase overlap = 100 × 1,5/120 = 1,25%. Latihan: hitung panjang busur untuk R = 4 mm dan θ = 60° (Jawaban: 4,19 mm).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan mencakup geometri lead dan overlap pada lintasan CAM 2,5D, bukan gerak sumbu simultan pada pemesinan 5-sumbu yang dirujuk Buku 80.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menerapkan arah pemotongan dari subbab A dan menyiapkan lintasan yang akan menggunakan kompensasi pada subbab C.</p>
  <h4>Kesalahan umum</h4><p>Overlap yang terlalu pendek dapat meninggalkan tonjolan di titik temu, sedangkan overlap yang berlebihan dapat mengikis kontur atau menambah beban potong.</p>
  </details>
  <details>
  <summary><h3>C. Kompensasi Keausan (Wear) pada Output G41/G42 dari CAM</h3></summary>
  <p><strong>Catatan:</strong> Jelaskan hubungan antara kompensasi radius pahat di kontrol CNC dan koreksi wear yang dimasukkan pada tabel offset.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menjelaskan fungsi G41/G42 dan menghitung nilai koreksi radius efektif dari radius nominal serta koreksi wear bertanda.</p>
  <h4>Poin bahasan</h4><p>G41 mengaktifkan kompensasi radius pahat di kiri arah gerak, sedangkan G42 mengaktifkannya di kanan arah gerak; pilihan sisi bergantung pada arah lintasan dan sisi material yang dipertahankan. CAM dapat mengeluarkan lintasan dengan kompensasi kontrol, tetapi nilai D dan konvensi tanda koreksi wear harus diverifikasi pada kontrol serta prosedur penyetelan mesin yang digunakan; (Smid, 2007, Ch. 5)</p>
  <h4>Definisi &amp; notasi</h4><p>G41: kompensasi radius kiri; G42: kompensasi radius kanan; D: nomor atau nilai offset pahat sesuai kontrol; R_nom: radius nominal pahat dalam mm; δw: koreksi wear bertanda dalam mm; R_ef: radius efektif yang dipakai kontrol dalam mm.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan konvensi tanda koreksi kontrol yang telah diverifikasi, R_ef = R_nom + δw. Langkah 1: ukur pahat atau tentukan radius nominal dan masukkan koreksi wear bertanda; langkah 2: hitung R_ef serta periksa sisi G41/G42 terhadap arah lintasan dan sisi material.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika R_nom = 5,000 mm dan koreksi wear pada konvensi kontrol yang sudah diverifikasi adalah δw = −0,020 mm, maka R_ef = 5,000 − 0,020 = 4,980 mm. Latihan: hitung R_ef untuk R_nom = 4,000 mm dan δw = +0,010 mm (Jawaban: 4,010 mm).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini menjelaskan konsep kompensasi radius dan koreksi wear pada output CAM, bukan panduan lengkap pemrograman G-code manual yang menjadi ruang lingkup Buku 78.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti pengaturan lintasan pada subbab B dan menjadi dasar koreksi hasil sebelum spring pass pada subbab D.</p>
  <h4>Kesalahan umum</h4><p>Mengubah tanda wear tanpa memeriksa konvensi kontrol dapat menggeser pahat menjauhi arah koreksi yang diperlukan dan memperbesar kesalahan ukuran.</p>
  </details>
  <details>
  <summary><h3>D. Spring Pass untuk Menghilangkan Defleksi Pahat Dinding Tipis</h3></summary>
  <p><strong>Catatan:</strong> Bahas lintasan ulang pada kedalaman akhir untuk mengurangi sisa kesalahan akibat lenturan elastis pahat atau benda kerja berdinding tipis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menentukan selisih ukuran terhadap target dan menjelaskan kapan lintasan spring pass perlu dievaluasi melalui pengukuran ulang.</p>
  <h4>Poin bahasan</h4><p>Spring pass adalah lintasan ulang pada jalur akhir dengan kedalaman nominal yang sama, umumnya tanpa tambahan stok yang disengaja, untuk memotong sisa material setelah beban awal menyebabkan defleksi. Hasilnya bergantung pada kekakuan sistem pahat-benda kerja, penjepitan, runout, dan kondisi pahat, sehingga ukuran harus diperiksa setelah lintasan dan tidak boleh diasumsikan membaik dengan nilai tetap; (Kalpakjian &amp; Schmid, 2023, Ch. 23)</p>
  <h4>Definisi &amp; notasi</h4><p>Spring pass: lintasan ulang pada kedalaman akhir; defleksi: simpangan elastis akibat gaya potong, dalam mm; D_ukur: ukuran hasil ukur dalam mm; D_target: ukuran sasaran dalam mm; e = D_ukur − D_target: galat ukuran dalam mm.</p>
  <h4>Rumus &amp; prosedur</h4><p>Galat ukuran e = D_ukur − D_target (mm). Langkah 1: ukur dinding setelah lintasan akhir pertama dan hitung e; langkah 2: jika strategi proses mengizinkan, jalankan spring pass lalu ukur ulang dan bandingkan galat sebelum serta sesudah.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk dinding dengan D_target = 20,00 mm, hasil pertama D_ukur = 19,96 mm memberikan e = 19,96 − 20,00 = −0,04 mm; setelah spring pass, hasil ukur 19,99 mm memberikan e = −0,01 mm. Latihan: hitung galat jika D_target = 12,00 mm dan D_ukur = 12,03 mm (Jawaban: +0,03 mm).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada lintasan ulang finishing 2,5D; desain lintasan pahat dan orientasi sumbu pada pemesinan 5-sumbu berada di luar cakupan ini dan dirujuk Buku 80.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menerapkan koreksi lintasan dari subbab C dan menyiapkan evaluasi mutu permukaan pada subbab E.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan spring pass tanpa mengukur hasil dan tanpa memeriksa penjepitan dapat mengulang penyebab defleksi, bukan memperbaikinya.</p>
  </details>
  <details>
  <summary><h3>E. Pengendalian Kekasaran Permukaan (Ra) dan Toleransi Ketat</h3></summary>
  <p><strong>Catatan:</strong> Uraikan faktor lintasan finishing yang memengaruhi Ra dan cara memisahkan pemeriksaan kekasaran dari pemeriksaan ukuran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung perkiraan Ra geometris ideal dari pemakanan dan radius sudut pahat serta mengidentifikasi satu batas penggunaan persamaan tersebut.</p>
  <h4>Poin bahasan</h4><p>Ra adalah rata-rata aritmetika penyimpangan profil permukaan terhadap garis rata-rata pada panjang evaluasi tertentu dan dinyatakan dalam µm. Untuk perkiraan geometri ideal sederhana dengan jarak antarjejak f dan radius sudut efektif r, Ra ≈ f²/(32r) bila f dan r memakai satuan yang sama; getaran, runout, material, dan kondisi tepi pahat dapat membuat hasil aktual berbeda, sehingga Ra dan toleransi ukuran perlu diperiksa secara terpisah; (Groover, 2020, Ch. 27)</p>
  <h4>Definisi &amp; notasi</h4><p>Ra: kekasaran rata-rata aritmetika, dalam µm; f: jarak antarjejak atau pemakanan efektif, dalam mm; r: radius sudut efektif, dalam mm; T: toleransi ukuran, dalam mm.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perkiraan ideal Ra ≈ f²/(32r), dalam mm, lalu dikonversi ke µm dengan mengalikan 1.000. Langkah 1: samakan satuan f dan r, lalu hitung f²/(32r); langkah 2: konversi hasil ke µm dan bandingkan secara terpisah dengan persyaratan Ra serta toleransi ukuran.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan f = 0,08 mm dan r = 4 mm, Ra ≈ 0,08²/(32 × 4) = 0,00005 mm = 0,05 µm; ini hanya perkiraan geometris ideal, bukan jaminan hasil ukur. Latihan: hitung perkiraan Ra untuk f = 0,10 mm dan r = 5 mm (Jawaban: 0,0625 µm).</p>
  <h4>Batas Cakupan</h4><p>Persamaan yang diberikan hanya untuk perkiraan geometri permukaan pada finishing sederhana 2,5D dan tidak menggantikan pengukuran Ra atau analisis lintasan kompleks pada pemesinan 5-sumbu dalam Buku 80.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menutup rangkaian dengan memeriksa hasil lintasan yang disiapkan pada subbab D.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan ukuran sudah memenuhi toleransi hanya dari nilai Ra yang baik mencampuradukkan dua karakteristik mutu yang berbeda.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Strategi Pemesinan Lubang dan Ulir di CAM</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pengenalan dan pemesinan fitur lubang serta ulir melalui CAM, tanpa menguraikan pemrograman G-code manual atau strategi pemesinan 5-sumbu.</p>
  <details>
  <summary><h3>A. Pengenalan Fitur Lubang Otomatis (Feature Recognition)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pengenalan diameter, kedalaman, sumbu, dan tipe fitur lubang dari model CAD sebelum operasi CAM dibuat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengidentifikasi dan memeriksa sedikitnya empat atribut fitur lubang pada model CAD sebelum memilih operasi pemesinan.</p>
  <h4>Poin bahasan</h4><p>Pengenalan fitur dapat mengelompokkan lubang tembus, lubang buntu, dan lubang bertingkat berdasarkan geometri model, tetapi hasilnya perlu diverifikasi terhadap gambar teknik. Periksa sumbu, diameter, kedalaman, toleransi, dan arah akses pahat sebelum menerima operasi otomatis (Oberg et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>Feature recognition adalah proses mengenali geometri bermakna pada model; D ialah diameter dalam milimeter (mm), L ialah kedalaman dalam milimeter (mm), dan s ialah sumbu fitur.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kedalaman efektif lubang buntu: L_e = L_model - t_dasar, dengan L_e, L_model, dan t_dasar dalam mm. Langkah kerja: 1) pilih muka masuk dan sumbu lubang; 2) cocokkan diameter, kedalaman, serta tipe fitur hasil pengenalan dengan gambar teknik.</p>
  <h4>Contoh &amp; latihan</h4><p>Model menunjukkan lubang buntu sedalam 24 mm dengan tebal dasar yang disyaratkan 2 mm, sehingga L_e = 24 - 2 = 22 mm. Jawaban: kedalaman efektif 22 mm. Latihan: jika kedalaman model 30 mm dan tebal dasar 3 mm, berapa L_e? (Jawaban: 27 mm.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas penulisan siklus G-code manual yang menjadi cakupan Buku 78 pemrograman G-code manual.</p>
  <h4>Keterkaitan</h4><p>Subbab 7.1 menjadi dasar pemilihan siklus pada subbab 7.2.</p>
  <h4>Kesalahan umum</h4><p>Menerima lubang hasil pengenalan tanpa memeriksa kedalaman dapat menyebabkan pahat menembus dasar lubang buntu.</p>
  </details>
  <details>
  <summary><h3>B. Pemilihan Siklus Spot Drill, Peck Drill, Reaming, dan Boring</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pemilihan operasi berdasarkan fungsi lubang, material, kedalaman, kebutuhan toleransi, dan kemampuan pembuangan geram.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memilih satu siklus yang sesuai untuk empat kondisi lubang berbeda dan menyebutkan alasan teknis pemilihannya.</p>
  <h4>Poin bahasan</h4><p>Spot drill membuat titik awal agar mata bor lebih stabil, sedangkan peck drill memecah langkah pengeboran untuk membantu evakuasi geram pada lubang dalam. Reaming memperbaiki ukuran dan kualitas permukaan lubang yang sudah dibor, sedangkan boring memperbesar lubang dengan pahat bermata tunggal secara terkendali (Oberg et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>Spot drilling ialah pembuatan titik awal; peck drilling ialah pengeboran bertahap; reaming ialah penyelesaian lubang dengan reamer; boring ialah pembesaran atau koreksi lubang; f ialah pemakanan dalam mm/putaran.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk pengeboran, laju pemakanan aksial v_f = n × f, dengan n dalam putaran/menit dan v_f dalam mm/menit. Langkah kerja: 1) pilih siklus sesuai geometri serta kebutuhan hasil; 2) masukkan putaran, pemakanan, kedalaman, dan parameter penarikan sesuai rekomendasi pahat serta kontrol mesin.</p>
  <h4>Contoh &amp; latihan</h4><p>Mata bor berputar 1.200 putaran/menit dengan f = 0,12 mm/putaran memberi v_f = 1.200 × 0,12 = 144 mm/menit. Jawaban: laju pemakanan aksial 144 mm/menit. Latihan: hitung v_f untuk n = 900 putaran/menit dan f = 0,10 mm/putaran. (Jawaban: 90 mm/menit.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas pemilihan operasi CAM, bukan sintaks siklus pengeboran G-code manual dalam Buku 78 pemrograman G-code manual.</p>
  <h4>Keterkaitan</h4><p>Subbab 7.2 menggunakan fitur yang dikenali pada subbab 7.1 dan menjadi dasar operasi ulir pada subbab 7.3.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan reamer untuk membuat lubang dari bahan utuh, alih-alih menyisakan lubang prabor yang sesuai, berisiko merusak alat dan hasil.</p>
  </details>
  <details>
  <summary><h3>C. Thread Milling Heliks Dibanding Rigid Tapping (G84)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada perbedaan gerak pemotongan, persyaratan mesin, dan kondisi pemilihan thread milling atau tapping kaku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membandingkan kedua metode dan menghitung laju pemakanan sinkron tapping dari putaran serta pitch ulir.</p>
  <h4>Poin bahasan</h4><p>Thread milling membentuk ulir melalui gerak interpolasi heliks dan biasanya membutuhkan pengendalian posisi sumbu yang sesuai; metode ini dapat digunakan untuk beragam diameter ulir dengan pahat yang tepat. Rigid tapping menyinkronkan putaran spindel dan pemakanan aksial, sedangkan fungsi siklus G84 serta dukungannya bergantung pada kontrol mesin (Smid, 2007, Ch. 10).</p>
  <h4>Definisi &amp; notasi</h4><p>Thread milling ialah pemotongan ulir melalui lintasan heliks; rigid tapping ialah tapping dengan sinkronisasi spindel dan sumbu; P ialah pitch ulir dalam mm, n ialah putaran/menit, dan v_f ialah pemakanan aksial dalam mm/menit.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pemakanan tapping sinkron: v_f = n × P. Langkah kerja: 1) verifikasi pitch, arah ulir, dan kompatibilitas siklus pada kontrol; 2) untuk tapping sinkron, tetapkan v_f dari putaran spindel dan pitch, atau buat lintasan heliks sesuai strategi CAM.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk ulir pitch 1,5 mm pada 600 putaran/menit, v_f = 600 × 1,5 = 900 mm/menit. Jawaban: pemakanan aksial sinkron 900 mm/menit. Latihan: berapa v_f untuk pitch 1,25 mm pada 800 putaran/menit? (Jawaban: 1.000 mm/menit.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini menjelaskan strategi CAM dan pemeriksaan sinkronisasi, bukan pemrograman manual siklus G84 yang menjadi cakupan Buku 78 pemrograman G-code manual.</p>
  <h4>Keterkaitan</h4><p>Subbab 7.3 membandingkan metode ulir setelah siklus dasar pada subbab 7.2 dan mendahului fitur tepi lubang pada subbab 7.4.</p>
  <h4>Kesalahan umum</h4><p>Menghitung pemakanan tapping tanpa mengalikan putaran dengan pitch menyebabkan laju aksial tidak sesuai dengan ulir.</p>
  </details>
  <details>
  <summary><h3>D. Pembuatan Chamfer dan Counterbore Konsentris Otomatis</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pembuatan chamfer dan counterbore yang berbagi sumbu dengan lubang utama melalui pengaturan fitur dan operasi CAM.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menentukan kedalaman aksial chamfer dan memeriksa kesesuaian diameter serta konsentrisitas counterbore terhadap lubang utama.</p>
  <h4>Poin bahasan</h4><p>Chamfer pada mulut lubang umumnya dibuat dengan pahat chamfer melalui operasi yang mengikuti sumbu lubang, dengan ukuran yang ditentukan oleh geometri atau gambar teknik. Counterbore menghasilkan pelebaran silindris koaksial untuk kepala baut atau dudukan, sehingga perlu memeriksa diameter, kedalaman, dan keselarasan sumbu pada simulasi CAM (Oberg et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>Chamfer ialah serong pada tepi; counterbore ialah pelebaran silindris beralas rata; D ialah diameter lubang dalam mm, C ialah lebar chamfer radial dalam mm, dan θ ialah sudut chamfer terhadap sumbu lubang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk chamfer kerucut, kedalaman aksial z = C / tan(θ). Langkah kerja: 1) tetapkan diameter dan kedalaman chamfer atau counterbore dari gambar; 2) pilih fitur koaksial, lalu simulasi dan periksa sisa material serta tabrakan.</p>
  <h4>Contoh &amp; latihan</h4><p>Chamfer memiliki lebar radial C = 1 mm dan sudut θ = 45° terhadap sumbu, sehingga z = 1 / tan(45°) = 1 mm. Jawaban: kedalaman aksial 1 mm. Latihan: hitung z untuk C = 1,5 mm dan θ = 45°. (Jawaban: 1,5 mm.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini terbatas pada fitur konsentris 3-sumbu dan tidak membahas pemesinan 5-sumbu yang menjadi cakupan Buku 80 pemesinan 5-sumbu.</p>
  <h4>Keterkaitan</h4><p>Subbab 7.4 menerapkan hasil fitur lubang dari subbab 7.1 dan mendahului pengaturan urutan kedalaman pada subbab 7.5.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan lebar chamfer sebagai kedalaman aksial tanpa mempertimbangkan sudut chamfer menghasilkan ukuran tepi yang keliru.</p>
  </details>
  <details>
  <summary><h3>E. Penyesuaian Urutan Kedalaman agar Pahat Tidak Patah</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada urutan operasi dan kedalaman pemotongan bertahap untuk mengendalikan beban pahat serta menghindari pemotongan yang tidak aman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menyusun urutan operasi lubang dari pendekatan awal hingga kedalaman akhir dengan langkah pemakanan yang sesuai rekomendasi pahat.</p>
  <h4>Poin bahasan</h4><p>Urutan operasi perlu memastikan pembuangan geram, ruang gerak, dan dukungan benda kerja memadai sebelum pahat mencapai kedalaman akhir. Kedalaman tiap langkah dan strategi penarikan harus mengikuti jenis pahat, material, rasio panjang terhadap diameter, serta rekomendasi produsen, lalu diverifikasi melalui simulasi (Groover, 2020, Ch. 23).</p>
  <h4>Definisi &amp; notasi</h4><p>a_p ialah kedalaman aksial per langkah dalam mm, L ialah kedalaman total dalam mm, dan N ialah jumlah langkah pemakanan, tanpa satuan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jumlah langkah sama besar: N = ceil(L / a_p), dengan ceil berarti pembulatan ke atas. Langkah kerja: 1) tentukan a_p dari data pahat dan kondisi pemotongan; 2) hitung N, atur urutan kedalaman serta penarikan, lalu simulasikan lintasan.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk kedalaman L = 25 mm dan batas langkah a_p = 6 mm, N = ceil(25 / 6) = 5 langkah; kedalaman kumulatif dapat diatur 6, 12, 18, 24, dan 25 mm. Jawaban: lima langkah. Latihan: hitung jumlah langkah untuk L = 20 mm dan a_p = 4 mm. (Jawaban: 5 langkah.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas urutan kedalaman pada operasi lubang 3-sumbu, bukan penghindaran tabrakan kompleks dalam pemesinan 5-sumbu di Buku 80 pemesinan 5-sumbu.</p>
  <h4>Keterkaitan</h4><p>Subbab 7.5 menggabungkan strategi operasi lubang dari subbab 7.2 dengan pemeriksaan fitur pada subbab 7.4.</p>
  <h4>Kesalahan umum</h4><p>Memakai satu kedalaman penuh melebihi batas langkah pahat yang direkomendasikan dapat meningkatkan beban potong dan menyebabkan pahat patah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Strategi Roughing 3D untuk Permukaan Kompleks</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penentuan parameter dan urutan roughing 3D serta evaluasi pemotongan material pada rongga cetakan, tanpa membahas finishing atau penyusunan program G-code lengkap.</p>
  <details>
  <summary><h3>A. Pemilihan stepdown (ap) dan stepover (ae) pada rongga cetakan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pemilihan jarak turun aksial dan jarak antarjalur untuk membatasi beban pahat serta tinggi cusp pada rongga cetakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung stepover dari batas tinggi cusp dan menentukan stepdown berdasarkan batas yang ditetapkan untuk pahat dan material.</p>
  <h4>Poin bahasan</h4><p>Untuk lintasan sejajar dengan pahat bola berjari-jari R, tinggi cusp h dapat diperkirakan dari geometri lintasan dan stepover ae. Stepdown ap perlu dibatasi menurut kekakuan sistem, panjang potong pahat, dan rekomendasi pabrikan; nilai keduanya harus diverifikasi melalui simulasi serta pemotongan uji. (Smid, 2007, Ch. 18)</p>
  <h4>Definisi &amp; notasi</h4><p>ap = stepdown atau jarak turun aksial, mm; ae = stepover atau jarak antarjalur, mm; R = jari-jari pahat bola, mm; h = tinggi cusp, mm.</p>
  <h4>Rumus &amp; prosedur</h4><p>h = R - √(R² - (ae/2)²), sehingga ae = 2√(2Rh - h²). Langkah kerja: 1) tetapkan R dan batas h; 2) hitung ae, lalu tentukan ap dalam batas pemotongan pahat dan mesin.</p>
  <h4>Contoh &amp; latihan</h4><p>Pahat bola R = 10 mm dengan batas cusp h = 0,20 mm memberi ae = 2√(2 × 10 × 0,20 - 0,20²) = 3,99 mm. Dengan batas ap hasil uji 2,0 mm, gunakan ae sekitar 3,9 mm dan ap tidak lebih dari 2,0 mm. Latihan: hitung ae untuk R = 8 mm dan h = 0,10 mm. Jawaban: ae = 2√(1,6 - 0,01) = 2,52 mm.</p>
  <h4>Batas Cakupan</h4><p>Cakupan terbatas pada pemilihan ap dan ae untuk roughing rongga 3D, bukan strategi finishing atau pemrograman G-code manual dalam Buku 78.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menjadi dasar parameter bagi subbab B tentang adaptive roughing dan rest machining.</p>
  <h4>Kesalahan umum</h4><p>Menganggap ae selalu sama dengan diameter pahat dapat menghasilkan beban radial berlebih atau cusp yang melampaui batas.</p>
  </details>
  <details>
  <summary><h3>B. Strategi 3D adaptive roughing dan rest machining antar pahat</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pemotongan adaptif dengan keterlibatan pahat terkendali dan penghilangan material tersisa menggunakan pahat berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membedakan fungsi adaptive roughing dan rest machining serta menghitung laju pelepasan material nominal untuk satu lintasan.</p>
  <h4>Poin bahasan</h4><p>Adaptive roughing mengatur lintasan agar keterlibatan radial pahat lebih terkendali dibanding lintasan offset konvensional, tetapi nilai aktual tetap bergantung pada geometri dan pengaturan CAM. Rest machining memakai hasil pemotongan sebelumnya untuk mengidentifikasi area yang masih dapat dijangkau pahat lebih kecil. (Smid, 2007, Ch. 18)</p>
  <h4>Definisi &amp; notasi</h4><p>ae = lebar potong radial, mm; ap = kedalaman potong aksial, mm; vf = laju pemakanan, mm/menit; Q = laju pelepasan material nominal, mm³/menit.</p>
  <h4>Rumus &amp; prosedur</h4><p>Q = ap × ae × vf untuk pendekatan penampang potong persegi panjang. Langkah kerja: 1) masukkan ap, ae, dan vf dalam satuan yang konsisten; 2) kalikan ketiganya dan bandingkan Q dengan batas proses.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk ap = 8 mm, ae = 2 mm, dan vf = 1.200 mm/menit, Q = 8 × 2 × 1.200 = 19.200 mm³/menit atau 19,2 cm³/menit. Angka ini adalah pendekatan nominal, bukan pengganti verifikasi beban pahat. Latihan: hitung Q jika ap = 6 mm, ae = 1,5 mm, dan vf = 900 mm/menit. Jawaban: Q = 8.100 mm³/menit atau 8,1 cm³/menit.</p>
  <h4>Batas Cakupan</h4><p>Cakupan terbatas pada strategi lintasan dan pembagian kerja antarukuran pahat; gerak multi-sumbu dan pemrograman G-code manual dirujuk terpisah dalam Buku 78.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti penentuan parameter pada subbab A dan mendahului penggunaan model stock sisa pada subbab C.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan ae hasil lintasan adaptif seolah-olah merupakan lebar potong konstan dapat membuat perkiraan Q tidak mewakili keterlibatan aktual.</p>
  </details>
  <details>
  <summary><h3>C. Penggunaan model stock sisa (IPW) untuk menghindari potong udara</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pemakaian model material yang masih tersisa setelah operasi sebelumnya untuk membatasi lintasan pemotongan kosong.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menjelaskan peran IPW dan menghitung persentase waktu potong udara dari data lintasan.</p>
  <h4>Poin bahasan</h4><p>IPW (in-process workpiece) merepresentasikan bentuk benda kerja setelah operasi pemesinan yang disimulasikan, sehingga operasi berikutnya dapat mempertimbangkan material yang masih tersisa. Ketepatan model bergantung pada urutan operasi, geometri pahat, dan kesesuaian stok awal; model tidak menggantikan pemeriksaan simulasi dan kondisi mesin. (Smid, 2007, Ch. 18)</p>
  <h4>Definisi &amp; notasi</h4><p>IPW = model benda kerja dalam proses; ta = waktu lintasan total, menit; tc = waktu pemotongan material, menit; ti = waktu potong udara, menit; fi = fraksi waktu potong udara, tanpa satuan.</p>
  <h4>Rumus &amp; prosedur</h4><p>ti = ta - tc; fi = (ti/ta) × 100%. Langkah kerja: 1) peroleh ta dan tc dari simulasi atau pencatatan; 2) hitung ti dan fi untuk menilai peluang pengurangan lintasan kosong.</p>
  <h4>Contoh &amp; latihan</h4><p>Simulasi satu operasi menunjukkan ta = 12 menit dan tc = 9 menit, sehingga ti = 12 - 9 = 3 menit dan fi = (3/12) × 100% = 25%. Latihan: jika ta = 20 menit dan tc = 17 menit, hitung fi. Jawaban: ti = 3 menit dan fi = 15%.</p>
  <h4>Batas Cakupan</h4><p>Cakupan terbatas pada manfaat IPW untuk pengurangan potong udara, bukan validasi kinematika mesin atau pemrograman G-code manual dalam Buku 78.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menerapkan keluaran strategi pada subbab B dan menjadi masukan untuk urutan pahat pada subbab D.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan IPW dari urutan operasi yang keliru dapat menandai area yang sebenarnya masih berisi material sebagai ruang kosong.</p>
  </details>
  <details>
  <summary><h3>D. Pemilihan pahat bertahap dari diameter besar ke kecil</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pembagian pengasaran rongga antara pahat berdiameter besar dan pahat lebih kecil untuk menjangkau material tersisa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menentukan urutan pahat berdasarkan jangkauan geometris dan menghitung luas penampang nominal masing-masing diameter.</p>
  <h4>Poin bahasan</h4><p>Pahat berdiameter besar umumnya dipakai lebih dahulu pada area terbuka yang dapat dijangkau untuk mengurangi volume material secara efisien. Pahat lebih kecil digunakan kemudian pada sudut atau fitur yang tidak terjangkau pahat besar, dengan pemeriksaan panjang pahat, kelonggaran, dan simulasi tabrakan. (Oberg et al., 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>D = diameter pahat, mm; r = jari-jari pahat, mm; A = luas penampang pahat, mm²; dmin = diameter minimum fitur yang harus dijangkau, mm.</p>
  <h4>Rumus &amp; prosedur</h4><p>r = D/2 dan A = πD²/4; untuk jangkauan geometris sederhana, pilih D ≤ dmin. Langkah kerja: 1) tentukan fitur terkecil dan ruang bebasnya; 2) pilih pahat terbesar yang dapat menjangkaunya dengan aman, setelah pahat besar mengerjakan area terbuka.</p>
  <h4>Contoh &amp; latihan</h4><p>Rongga memiliki leher minimum dmin = 12 mm; pahat Ø20 mm tidak dapat masuk ke leher itu, sedangkan pahat Ø10 mm memenuhi D ≤ dmin. Luas penampang Ø20 ialah π × 20²/4 = 314,16 mm² dan Ø10 ialah 78,54 mm². Latihan: hitung luas penampang pahat Ø16 mm. Jawaban: 201,06 mm².</p>
  <h4>Batas Cakupan</h4><p>Cakupan terbatas pada urutan diameter pahat untuk roughing rongga; strategi pemesinan 5-sumbu berada di luar cakupan dan dirujuk pada Buku 80.</p>
  <h4>Keterkaitan</h4><p>Subbab ini memakai informasi material tersisa dari subbab C dan mendahului perhitungan waktu pada subbab E.</p>
  <h4>Kesalahan umum</h4><p>Memilih pahat lebih kecil hanya berdasarkan diameter tanpa memeriksa panjang jangkau dapat menyebabkan batang pahat bertabrakan dengan dinding rongga.</p>
  </details>
  <details>
  <summary><h3>E. Perhitungan waktu roughing 3D dan efisiensi pemotongan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada estimasi waktu roughing dari volume material dan laju pelepasan material serta pemisahan waktu potong dari waktu total.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung waktu potong ideal dan efisiensi waktu pemotongan dari volume, laju pelepasan material, serta waktu operasi.</p>
  <h4>Poin bahasan</h4><p>Estimasi waktu potong ideal dapat dihitung dari volume material yang dibuang dibagi laju pelepasan material, tetapi lintasan aktual menambah waktu untuk gerak pendekat, retraksi, dan perubahan arah. Efisiensi berbasis waktu dapat dinilai sebagai perbandingan waktu pemotongan terhadap waktu operasi total, dengan definisi yang dinyatakan agar hasil dapat dibandingkan. (Groover, 2020, Ch. 25)</p>
  <h4>Definisi &amp; notasi</h4><p>V = volume material yang dibuang, mm³; Q = laju pelepasan material, mm³/menit; tc = waktu potong ideal, menit; to = waktu operasi total, menit; ηt = efisiensi waktu pemotongan, persen.</p>
  <h4>Rumus &amp; prosedur</h4><p>tc = V/Q; ηt = (tc/to) × 100%. Langkah kerja: 1) hitung atau ukur V dan tetapkan Q; 2) hitung tc, lalu bandingkan dengan to untuk memperoleh ηt.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk V = 240.000 mm³ dan Q = 20.000 mm³/menit, tc = 240.000/20.000 = 12 menit. Jika waktu operasi total to = 15 menit, maka ηt = (12/15) × 100% = 80%. Latihan: jika V = 180.000 mm³, Q = 15.000 mm³/menit, dan to = 14 menit, hitung ηt. Jawaban: tc = 12 menit dan ηt = 85,7%.</p>
  <h4>Batas Cakupan</h4><p>Cakupan terbatas pada estimasi waktu dan efisiensi roughing 3D; waktu siklus produksi penuh dan pemrograman G-code manual dalam Buku 78 tidak dihitung di sini.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menutup rangkaian dengan menggunakan pilihan parameter, model sisa, dan urutan pahat dari subbab A sampai D.</p>
  <h4>Kesalahan umum</h4><p>Menganggap waktu ideal V/Q sebagai waktu siklus aktual mengabaikan gerak pendekat, retraksi, dan jeda pergantian pahat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Strategi Finishing 3D: Parallel, Contour, dan Scallop</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pemilihan dan perhitungan strategi finishing 3D untuk mengurangi scallop serta sisa material, tanpa membahas penyusunan G-code manual atau pemesinan 5-sumbu secara mendalam.</p>
  <details>
  <summary><h3>A. Jalur parallel/raster untuk area landai dan scalloped height</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada orientasi lintasan raster terhadap area landai dan pengendalian tinggi scallop di antara lintasan berdekatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memilih orientasi raster dan menghitung tinggi scallop untuk kombinasi radius pahat dan stepover yang diberikan.</p>
  <h4>Poin bahasan</h4><p>Lintasan raster menempatkan gerak potong sejajar dalam satu arah, sedangkan stepover ialah jarak antar lintasan pada bidang permukaan. Pada permukaan landai, orientasi lintasan dan stepover memengaruhi pola scallop serta beban pemotongan, sehingga perlu diperiksa terhadap toleransi permukaan (Oberg et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>Parallel/raster berarti lintasan sejajar; stepover s adalah jarak lintasan berdekatan dalam mm; scallop height h adalah tinggi sisa material di antara lintasan dalam mm; R adalah radius ujung ball nose dalam mm.</p>
  <h4>Rumus &amp; prosedur</h4><p>h = R - sqrt(R² - (s/2)²). Langkah 1: tentukan R dan s dalam satuan yang sama; Langkah 2: substitusikan nilainya untuk memperoleh h.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk R = 5 mm dan s = 2 mm, h = 5 - sqrt(25 - 1) = 0,101 mm, sehingga tinggi scallop sekitar 0,101 mm. Latihan: hitung h untuk R = 4 mm dan s = 1 mm (Jawaban: 0,031 mm).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi pembahasan pada raster 3-sumbu dan tidak mencakup sintaks program G-code manual dalam Buku 78.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menjadi dasar pengaturan tinggi scallop sebelum pembahasan jalur waterline pada Subbab B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap stepover sebagai jarak vertikal antarlevel menyebabkan estimasi scallop raster menjadi keliru.</p>
  </details>
  <details>
  <summary><h3>B. Jalur waterline/Z-level contour untuk dinding curam</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pembentukan lintasan kontur horizontal berlevel untuk menyelesaikan dinding curam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menentukan jumlah level finishing dan jarak vertikal antarlevel dari tinggi dinding yang diketahui.</p>
  <h4>Poin bahasan</h4><p>Waterline atau Z-level contour membentuk lintasan kontur pada elevasi Z yang berurutan, sehingga sesuai untuk dinding curam yang berubah sedikit pada arah lateral. Jarak antarlevel perlu disesuaikan dengan geometri permukaan dan toleransi hasil, karena jarak terlalu besar dapat meninggalkan undakan yang nyata (Oberg et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>Waterline/Z-level contour adalah lintasan kontur pada level Z tertentu; tinggi dinding H dan jarak vertikal antarlevel Δz dinyatakan dalam mm; N adalah jumlah interval level.</p>
  <h4>Rumus &amp; prosedur</h4><p>N = ceil(H/Δz). Langkah 1: bagi tinggi dinding H dengan jarak level Δz; Langkah 2: bulatkan hasil ke atas untuk memperoleh jumlah interval minimum.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk dinding setinggi H = 24 mm dengan Δz = 3 mm, N = ceil(24/3) = 8 interval, sehingga diperlukan 9 elevasi termasuk level awal dan akhir. Latihan: tentukan interval untuk H = 20 mm dan Δz = 2,5 mm (Jawaban: 8 interval).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas lintasan kontur finishing 3-sumbu, bukan strategi orientasi dan gerak simultan dalam Buku 80.</p>
  <h4>Keterkaitan</h4><p>Subbab ini melengkapi raster Subbab A dan menjadi pembanding bagi strategi scallop konstan pada Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan stepover lateral sebagai pengganti Δz membuat jumlah level Z tidak sesuai dengan tinggi dinding.</p>
  </details>
  <details>
  <summary><h3>C. Strategi constant scallop (equal stepover) untuk permukaan campuran</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada penentuan stepover yang menjaga tinggi scallop sasaran saat kelengkungan permukaan berubah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung stepover maksimum dari radius ball nose dan tinggi scallop target.</p>
  <h4>Poin bahasan</h4><p>Strategi constant scallop mengatur jarak lintasan berdasarkan kelengkungan lokal agar tinggi sisa material lebih seragam pada permukaan campuran. Pada pendekatan geometri ball nose, stepover dihitung dari radius pahat dan tinggi scallop yang ditargetkan, lalu dibatasi oleh toleransi proses (Oberg et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>Constant scallop berarti tinggi scallop sasaran dijaga mendekati konstan; equal stepover berarti jarak antar lintasan dibuat sama; R adalah radius ball nose, h adalah tinggi scallop, dan s adalah stepover, semuanya dalam mm.</p>
  <h4>Rumus &amp; prosedur</h4><p>s = 2 sqrt(2Rh - h²). Langkah 1: masukkan R dan h dengan satuan mm yang sama; Langkah 2: hitung s dan gunakan nilai yang tidak melebihi batas stepover proses.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk R = 5 mm dan h = 0,05 mm, s = 2 sqrt(2(5)(0,05) - 0,05²) = 1,411 mm. Latihan: hitung s untuk R = 3 mm dan h = 0,03 mm (Jawaban: 0,848 mm).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini menggunakan pendekatan geometri ball nose dan tidak membahas algoritme adaptif internal perangkat lunak CAM.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menggunakan konsep scallop dari Subbab A dan mendasari pembersihan sudut sisa pada Subbab D.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan diameter pahat sebagai R menggandakan radius pada rumus dan menghasilkan stepover yang terlalu besar.</p>
  </details>
  <details>
  <summary><h3>D. Jalur pencil/corner finishing untuk membersihkan radius sisa</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada lintasan pencil untuk menyelesaikan material yang tertinggal di sudut cekung atau pertemuan permukaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengidentifikasi kondisi radius sudut yang dapat dijangkau pahat dan menghitung selisih radius yang berpotensi menyisakan material.</p>
  <h4>Poin bahasan</h4><p>Jalur pencil menelusuri daerah pertemuan permukaan yang tidak terselesaikan oleh lintasan finishing utama, terutama sudut cekung yang terlalu sempit bagi pahat. Radius sudut benda kerja yang lebih kecil daripada radius ujung pahat menandakan adanya material sisa yang perlu diperiksa melalui simulasi dan lintasan tambahan (Oberg et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>Pencil/corner finishing adalah lintasan lokal untuk membersihkan sudut; r_c adalah radius sudut benda kerja dan R adalah radius ujung pahat, keduanya dalam mm; Δr = R - r_c adalah selisih radius dalam mm.</p>
  <h4>Rumus &amp; prosedur</h4><p>Δr = R - r_c. Langkah 1: ukur atau baca R pahat dan r_c sudut; Langkah 2: hitung Δr, lalu verifikasi sisa material pada simulasi CAM.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk R = 3 mm dan r_c = 1,5 mm, Δr = 3 - 1,5 = 1,5 mm, sehingga sudut lebih sempit daripada radius pahat dan perlu evaluasi lintasan pencil. Latihan: jika R = 2 mm dan r_c = 2,5 mm, hitung Δr (Jawaban: -0,5 mm, sudut tidak lebih sempit daripada radius pahat).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas pembersihan sudut dengan pahat yang sesuai dan tidak mencakup pemrograman manual G-code dalam Buku 78.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menerapkan strategi finishing setelah Subbab C dan diikuti pembahasan kuantitatif hubungan stepover-radius pada Subbab E.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua sudut cekung membutuhkan lintasan pencil tanpa memeriksa jangkauan radius pahat dapat menambah lintasan yang tidak perlu.</p>
  </details>
  <details>
  <summary><h3>E. Hubungan stepover, radius ball nose, dan tinggi scallop (h)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada hubungan geometris antara stepover, radius ball nose, dan tinggi scallop untuk menetapkan batas kualitas permukaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung tinggi scallop dari stepover yang dipilih dan membandingkannya dengan batas tinggi yang diizinkan.</p>
  <h4>Poin bahasan</h4><p>Untuk lintasan berdekatan pada permukaan datar dengan ball nose, tinggi scallop meningkat ketika stepover membesar dan menurun ketika radius pahat membesar pada stepover yang sama. Persamaan geometri tersebut merupakan pendekatan dasar; variasi kelengkungan dan orientasi pahat dapat mengubah hasil nyata sehingga perlu verifikasi pada CAM (Oberg et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>s adalah stepover dalam mm, R adalah radius ball nose dalam mm, dan h adalah tinggi scallop geometris dalam mm; D = 2R adalah diameter pahat dalam mm.</p>
  <h4>Rumus &amp; prosedur</h4><p>h = R - sqrt(R² - s²/4). Langkah 1: pastikan s ≤ 2R dan semua besaran memakai mm; Langkah 2: hitung h lalu bandingkan dengan tinggi scallop maksimum yang ditentukan.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk R = 4 mm dan s = 1,6 mm, h = 4 - sqrt(16 - 0,64) = 0,080 mm, sehingga batas 0,10 mm terpenuhi. Latihan: hitung h untuk R = 3 mm dan s = 1,2 mm (Jawaban: 0,061 mm).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi persamaan pada ball nose dan permukaan ideal, tanpa membahas koreksi geometri pemesinan 5-sumbu dalam Buku 80.</p>
  <h4>Keterkaitan</h4><p>Subbab ini merangkum perhitungan pada Subbab A dan C serta menjadi pemeriksaan kuantitatif bagi lintasan pada Subbab D.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan diameter D langsung sebagai radius R membuat tinggi scallop terhitung salah karena D = 2R.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Pengendalian Parameter Dinamis dan Optimasi Waktu</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pengaturan parameter gerak dan evaluasi waktu siklus pada lintasan CAM, tanpa mencakup perancangan geometri benda kerja atau penyusunan program G-code lengkap.</p>
  <details>
  <summary><h3>A. Menghitung feed rate aktual dari chip thinning radial kecil</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas koreksi feed per gigi saat lebar pemotongan radial lebih kecil daripada setengah diameter pahat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung ketebalan geram maksimum dan feed meja terkoreksi untuk kondisi pemotongan yang diberikan.</p>
  <h4>Poin bahasan</h4><p>Untuk pemotongan sisi dengan ae lebih kecil daripada D/2, faktor ketebalan geram maksimum adalah 2√[(ae/D)(1−ae/D)], sehingga feed per gigi dapat dinaikkan secara proporsional jika batas beban pahat mengizinkan. Kecepatan meja hasil koreksi tetap harus dibatasi oleh kemampuan spindle, pahat, material, dan kontrol mesin (Oberg et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>ae = lebar pemotongan radial (mm); D = diameter pahat (mm); fz = feed per gigi (mm/gigi); hmax = ketebalan geram maksimum (mm); z = jumlah gigi; n = putaran spindle (putaran/menit); F = feed meja (mm/menit).</p>
  <h4>Rumus &amp; prosedur</h4><p>hmax = fz × 2√[(ae/D)(1−ae/D)]; fz,koreksi = fz,target / 2√[(ae/D)(1−ae/D)]; F = fz,koreksi × z × n. Langkah 1: hitung faktor radial dan hmax pada feed awal. Langkah 2: tentukan fz,koreksi untuk target hmax, lalu kalikan dengan z dan n untuk memperoleh F.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: D = 10 mm, ae = 0,5 mm, fz awal = 0,08 mm/gigi, target hmax = 0,08 mm, z = 4, dan n = 6.000 putaran/menit. Faktor radial = 2√(0,05 × 0,95) = 0,4359, sehingga hmax awal = 0,0349 mm; fz,koreksi = 0,08/0,4359 = 0,1835 mm/gigi dan F = 0,1835 × 4 × 6.000 = 4.404 mm/menit. Latihan: hitung F untuk z = 3 dan n = 5.000 putaran/menit dengan kondisi ae/D dan target hmax yang sama (Jawaban: sekitar 2.753 mm/menit).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada estimasi feed pemotongan sisi dengan keterlibatan radial kecil dan tidak menggantikan data potong pabrikan atau validasi beban mesin.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mendasari pengaturan gerak kontur pada subbab B dan berhubungan dengan evaluasi waktu siklus pada subbab E.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan feed per gigi dengan faktor chip thinning, alih-alih membaginya, akan menghasilkan ketebalan geram yang melampaui target.</p>
  </details>
  <details>
  <summary><h3>B. Pengaturan toleransi chordal/smoothing busur (G05.1/G64)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan hubungan toleransi chordal dengan panjang segmen lintasan serta perbedaan umum antara smoothing dan mode kontur kontinu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung batas panjang segmen berdasarkan toleransi busur dan mengenali perlunya memeriksa arti kode pada kontrol mesin tertentu.</p>
  <h4>Poin bahasan</h4><p>Untuk busur berjari-jari tetap, toleransi chordal membatasi jarak maksimum antara busur ideal dan segmen lurus yang mendekatinya; toleransi lebih kecil umumnya menuntut segmen lebih rapat. G05.1 dan G64 memiliki perilaku yang bergantung pada kontrol serta konfigurasi mesin, sehingga arti, format, dan syarat penggunaannya harus diperiksa pada manual kontrol (Smid, 2007, Ch. 7).</p>
  <h4>Definisi &amp; notasi</h4><p>R = jari-jari busur (mm); e = toleransi chordal atau galat radial maksimum (mm); L = panjang chord atau segmen lurus (mm); G05.1 = kode smoothing berkecepatan tinggi pada kontrol tertentu; G64 = kode mode kontur kontinu pada sejumlah kontrol, dengan semantik yang tidak universal.</p>
  <h4>Rumus &amp; prosedur</h4><p>e = R − √[R² − (L/2)²]; Lmaks = 2√(2Re − e²). Langkah 1: samakan satuan R dan e, lalu tetapkan e sesuai toleransi yang diizinkan. Langkah 2: hitung Lmaks dan verifikasi bahwa mode G05.1 atau G64 pada kontrol terkait benar-benar menerapkan perilaku yang dibutuhkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: busur R = 20 mm dengan e = 0,01 mm. Lmaks = 2√[2 × 20 × 0,01 − 0,01²] = 1,2647 mm, sehingga segmen lurus tidak boleh melebihi sekitar 1,265 mm menurut batas chordal tersebut. Latihan: hitung Lmaks untuk R = 10 mm dan e = 0,02 mm (Jawaban: sekitar 1,2646 mm).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan menghitung aproksimasi chordal dan prinsip smoothing, bukan sintaks lengkap G-code; pemrograman manual dirujuk ke Buku 78.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti koreksi feed pada subbab A dan menjadi masukan bagi estimasi waktu aktual pada subbab E.</p>
  <h4>Kesalahan umum</h4><p>Menganggap G05.1 dan G64 memiliki sintaks serta toleransi yang identik pada semua merek kontrol dapat menyebabkan lintasan melanggar batas akurasi.</p>
  </details>
  <details>
  <summary><h3>C. Optimasi kecepatan masuk miring (ramping/helical entry)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas penentuan feed lintasan masuk heliks dengan memperhitungkan komponen gerak aksial dan batas feed yang diizinkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung sudut heliks dan memilih feed lintasan yang tidak melampaui batas kecepatan aksial maupun feed mesin.</p>
  <h4>Poin bahasan</h4><p>Pada lintasan heliks, gerak pahat menggabungkan perpindahan melingkar dan aksial, sehingga feed lintasan menghasilkan komponen aksial yang lebih kecil. Feed masuk perlu dibatasi oleh kapasitas pahat, material, spindle, dan batas aksial mesin; strategi masuk juga harus sesuai dengan geometri serta kemampuan pemesinan (Kalpakjian &amp; Schmid, 2023, Ch. 23).</p>
  <h4>Definisi &amp; notasi</h4><p>D = diameter heliks (mm); P = pitch aksial per putaran (mm/putaran); α = sudut heliks terhadap bidang XY (derajat); F = feed sepanjang lintasan heliks (mm/menit); Fz = komponen feed aksial (mm/menit); Fz,maks = batas feed aksial mesin atau proses (mm/menit).</p>
  <h4>Rumus &amp; prosedur</h4><p>tan α = P/(πD); Fz = F sin α; Fmaks = min(Fmesin, Fz,maks/sin α). Langkah 1: hitung α dari D dan P. Langkah 2: hitung batas F dari batas aksial dan feed mesin, lalu pilih feed operasi tidak melebihi nilai tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: D = 12 mm, P = 3 mm/putaran, Fmesin = 1.500 mm/menit, dan Fz,maks = 100 mm/menit. α = arctan[3/(π × 12)] = 4,55°, sehingga Fmaks = min(1.500, 100/sin 4,55°) = sekitar 1.260 mm/menit; pada F = 1.200 mm/menit, Fz = 1.200 sin 4,55° = sekitar 95,2 mm/menit. Latihan: hitung Fmaks jika Fz,maks diturunkan menjadi 80 mm/menit dengan geometri sama (Jawaban: sekitar 1.008 mm/menit).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada heliks ideal dengan pitch konstan dan tidak menggantikan validasi gerak simultan sumbu pada pemesinan 5-sumbu, yang dirujuk ke Buku 80.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menggunakan konsep feed dari subbab A dan pengaruh transisi lintasan yang dibahas dalam subbab D.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan batas feed meja sebagai feed aksial dapat membuat komponen gerak Z melebihi batas proses saat sudut heliks berubah.</p>
  </details>
  <details>
  <summary><h3>D. Menekan gerak retrak berlebih (non-cutting air time)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas pengurangan waktu gerak bebas melalui peninjauan jarak retrak dan lintasan pendekatan tanpa mengorbankan clearance aman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung waktu gerak bebas yang dapat dihemat dari perubahan jarak retrak pada jumlah kejadian tertentu.</p>
  <h4>Poin bahasan</h4><p>Waktu gerak bebas dapat diestimasi dari jarak perpindahan dan kecepatan gerak cepat, tetapi nilai aktual juga dipengaruhi percepatan, perlambatan, serta batas kontrol. Jarak retrak hanya boleh dikurangi setelah clearance terhadap benda kerja, fixture, dan alat diperiksa pada seluruh lintasan (Groover, 2020, Ch. 25).</p>
  <h4>Definisi &amp; notasi</h4><p>d = jarak gerak bebas per kejadian (mm); N = jumlah kejadian (kali); Vrapid = kecepatan gerak cepat (mm/menit); tair = waktu gerak bebas ideal (menit atau detik); Δd = pengurangan jarak retrak (mm).</p>
  <h4>Rumus &amp; prosedur</h4><p>tair = N × d/Vrapid; Δt = N × Δd/Vrapid. Langkah 1: hitung waktu bebas awal dan jarak yang dapat dikurangi tanpa melanggar clearance. Langkah 2: hitung penghematan ideal dengan Δt dan bandingkan dengan waktu siklus aktual.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: 20 retrak masing-masing 30 mm pada Vrapid = 6.000 mm/menit. tair awal = 20 × 30/6.000 = 0,1 menit = 6 detik; jika jarak retrak aman diturunkan menjadi 8 mm, waktu menjadi 20 × 8/6.000 = 1,6 detik, sehingga penghematan ideal = 4,4 detik. Latihan: hitung penghematan jika 12 retrak dikurangi 15 mm pada kecepatan yang sama (Jawaban: 1,8 detik).</p>
  <h4>Batas Cakupan</h4><p>Estimasi ini mengabaikan akselerasi dan perlambatan serta tidak membenarkan pengurangan clearance tanpa simulasi tabrakan dan pemeriksaan setup.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti pembahasan lintasan masuk pada subbab C dan menyediakan komponen waktu bebas untuk perbandingan pada subbab E.</p>
  <h4>Kesalahan umum</h4><p>Menghitung seluruh gerak cepat dengan kecepatan nominal tanpa memperhitungkan batas percepatan membuat estimasi waktu bebas cenderung terlalu rendah.</p>
  </details>
  <details>
  <summary><h3>E. Membandingkan estimasi waktu CAM dengan waktu siklus aktual</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas penguraian waktu siklus CAM dan pengukuran selisihnya terhadap waktu mesin yang tercatat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung estimasi siklus, galat relatif terhadap waktu aktual, dan faktor koreksi berdasarkan data satu siklus.</p>
  <h4>Poin bahasan</h4><p>Estimasi waktu siklus dapat disusun dari panjang lintasan potong dibagi feed, ditambah gerak bebas dan waktu kejadian seperti pergantian pahat. Selisih terhadap waktu aktual perlu ditelusuri menurut komponen gerak, jeda, dan perilaku kontrol, bukan diperbaiki dengan satu faktor tanpa pemeriksaan (Groover, 2020, Ch. 25).</p>
  <h4>Definisi &amp; notasi</h4><p>Lc = panjang lintasan potong (mm); F = feed potong (mm/menit); Lr = panjang gerak bebas (mm); Vr = kecepatan gerak bebas (mm/menit); Nt = jumlah pergantian pahat; tt = waktu per pergantian (detik); Test = estimasi waktu (detik); Taktual = waktu siklus terukur (detik); galat relatif = persentase selisih terhadap waktu aktual.</p>
  <h4>Rumus &amp; prosedur</h4><p>Test = 60Lc/F + 60Lr/Vr + Nt × tt; galat relatif = (Taktual − Test)/Taktual × 100%. Langkah 1: jumlahkan waktu potong, gerak bebas, dan kejadian tambahan dalam satuan detik. Langkah 2: ukur waktu siklus dengan definisi titik mulai dan selesai yang konsisten, lalu hitung galat relatif.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: Lc = 2.400 mm pada F = 1.200 mm/menit, Lr = 600 mm pada Vr = 6.000 mm/menit, Nt = 3, tt = 8 detik, dan Taktual = 168 detik. Test = 60 × 2.400/1.200 + 60 × 600/6.000 + 3 × 8 = 150 detik; galat relatif = (168 − 150)/168 × 100% = 10,71%. Latihan: jika waktu aktual 160 detik dengan estimasi tetap 150 detik, hitung galat relatif (Jawaban: 6,25%).</p>
  <h4>Batas Cakupan</h4><p>Perbandingan ini berlaku untuk definisi siklus dan kondisi setup yang konsisten; analisis waktu produksi menyeluruh, termasuk antrean dan downtime, berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Subbab ini merangkum dampak feed pada subbab A, smoothing pada subbab B, masuk miring pada subbab C, dan gerak bebas pada subbab D.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan estimasi tanpa waktu pergantian pahat dengan waktu aktual yang memasukkan pergantian pahat menghasilkan selisih yang tidak sebanding.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Simulasi Lintasan Pahat dan Verifikasi Tabrakan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pemeriksaan visual dan geometris lintasan hasil CAM terhadap stok, benda kerja, perlengkapan, dan batas mesin, tanpa mengajarkan penyuntingan program G-code secara manual.</p>
  <details>
  <summary><h3>A. Simulasi wireframe/backplot untuk melihat arah dan urutan potong</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pembacaan gerak alat, arah lintasan, urutan operasi, dan perpindahan nonpotong melalui tampilan wireframe atau backplot.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung panjang lintasan dan waktu gerak teoritis dari segmen backplot serta menandai satu perpindahan yang tidak sesuai urutan operasi.</p>
  <h4>Poin bahasan</h4><p>Backplot menampilkan posisi alat secara berurutan, sehingga arah gerak dinilai dari perubahan koordinat antar-titik dan bukan dari bentuk garis semata. Untuk gerak lurus, panjang segmen dihitung dari selisih koordinat dan waktu teoritis diperoleh dengan membagi panjang oleh laju pemakanan. (Oberg et al., 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>Backplot ialah visualisasi urutan posisi alat; lintasan lurus bersegmen memiliki panjang L dalam mm, laju pemakanan F dalam mm/menit, dan waktu t dalam menit.</p>
  <h4>Rumus &amp; prosedur</h4><p>L = Σ√[(xᵢ₊₁−xᵢ)²+(yᵢ₊₁−yᵢ)²+(zᵢ₊₁−zᵢ)²]; t = L/F. Langkah 1: hitung panjang tiap segmen dari koordinat berurutan. Langkah 2: jumlahkan panjang dan bagi dengan F untuk memperoleh waktu.</p>
  <h4>Contoh &amp; latihan</h4><p>Backplot menunjukkan dua segmen lurus, masing-masing 30 mm dan 40 mm, dengan F = 600 mm/menit; L = 30 + 40 = 70 mm dan t = 70/600 = 0,1167 menit = 7 detik. Latihan: hitung waktu untuk lintasan 90 mm pada F = 450 mm/menit. (Jawaban: 0,2 menit atau 12 detik.)</p>
  <h4>Batas Cakupan</h4><p>Pembahasan berhenti pada interpretasi backplot CAM dan tidak mencakup penyusunan atau penyuntingan blok G-code manual yang dibahas dalam Buku 78.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mendahului Subbab B, yang memeriksa bentuk material setelah lintasan dijalankan.</p>
  <h4>Kesalahan umum</h4><p>Menganggap garis backplot yang tampak bersambung sebagai bukti urutan potong benar, padahal perpindahan cepat dapat melintasi area benda kerja.</p>
  </details>
  <details>
  <summary><h3>B. Simulasi solid removal dengan deteksi gouge dan sisa material</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada perubahan bentuk stok virtual untuk menemukan pemotongan berlebih dan material yang belum terbuang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menilai penyimpangan lokal terhadap model target dan memutuskan apakah nilai tersebut melewati toleransi yang ditetapkan.</p>
  <h4>Poin bahasan</h4><p>Simulasi solid removal memperbarui volume stok berdasarkan sapuan geometri alat sepanjang lintasan, lalu membandingkan hasilnya dengan geometri target. Gouge menunjukkan material terbuang melewati batas target, sedangkan sisa material menunjukkan stok masih tertinggal pada area yang seharusnya telah dipotong. (Oberg et al., 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>Stok ialah bahan awal virtual; gouge ialah pemotongan berlebih; sisa material ialah bahan yang belum terbuang; deviasi bertanda d = z_sim − z_target dalam mm, dengan d di bawah 0 sebagai gouge pada konvensi sumbu yang dinyatakan.</p>
  <h4>Rumus &amp; prosedur</h4><p>d = z_sim − z_target; gouge terjadi jika d di bawah −T dan sisa material jika d di atas T, dengan T sebagai toleransi dalam mm. Langkah 1: tetapkan arah sumbu dan toleransi T. Langkah 2: hitung d pada titik pemeriksaan lalu bandingkan dengan ±T.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada satu titik, z_target = 12,00 mm dan z_sim = 11,88 mm, sehingga d = −0,12 mm; untuk T = 0,05 mm, nilai tersebut menunjukkan gouge yang melewati toleransi sebesar 0,07 mm. Latihan: jika d = +0,08 mm dan T = 0,05 mm, tentukan kondisi. (Jawaban: sisa material melewati toleransi sebesar 0,03 mm.)</p>
  <h4>Batas Cakupan</h4><p>Pembahasan terbatas pada pembacaan hasil simulasi solid removal, bukan penentuan strategi pemesinan multi-sumbu yang dibahas dalam Buku 80.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti Subbab A dan mendahului Subbab C tentang interferensi alat dengan klem serta benda kerja.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan tidak ada gouge hanya dari tampilan warna keseluruhan tanpa memeriksa legenda, konvensi tanda deviasi, dan nilai toleransi.</p>
  </details>
  <details>
  <summary><h3>C. Deteksi tabrakan shank/holder terhadap klem dan benda kerja</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pemeriksaan jarak bebas geometri shank dan holder terhadap klem serta permukaan benda kerja selama seluruh lintasan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung jarak bebas minimum pada konfigurasi sederhana dan mengklasifikasikan kondisi berdasarkan batas aman yang ditentukan.</p>
  <h4>Poin bahasan</h4><p>Pemeriksaan tabrakan harus mencakup geometri shank dan holder, bukan hanya mata potong, karena bagian nonpotong dapat menyentuh klem atau benda kerja. Jarak bebas perlu diperiksa sepanjang lintasan dan dibandingkan dengan ambang aman yang ditetapkan untuk setup tersebut. (Oberg et al., 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>Holder ialah pemegang alat; klem ialah perlengkapan penjepit; c ialah jarak bebas minimum dalam mm; r ialah jari-jari luar holder dalam mm; c_min ialah jarak bebas aman yang disyaratkan dalam mm.</p>
  <h4>Rumus &amp; prosedur</h4><p>c = D − r, dengan D jarak sumbu alat ke bidang klem; kondisi aman jika c ≥ c_min. Langkah 1: ukur D dan tentukan r dari geometri holder. Langkah 2: hitung c dan bandingkan dengan c_min.</p>
  <h4>Contoh &amp; latihan</h4><p>Sumbu alat berjarak D = 25 mm dari bidang klem dan holder memiliki r = 8 mm, sehingga c = 25 − 8 = 17 mm; untuk c_min = 2 mm, jarak bebas memenuhi syarat dengan margin 15 mm. Latihan: jika D = 9 mm dengan r dan c_min yang sama, tentukan kondisi. (Jawaban: c = 1 mm, tidak aman karena kurang 1 mm dari batas.)</p>
  <h4>Batas Cakupan</h4><p>Pembahasan mencakup pemeriksaan tabrakan geometris pada setup yang dimodelkan, bukan perancangan atau pengaturan mesin 5-sumbu yang dibahas dalam Buku 80.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti Subbab B dan mendahului Subbab D tentang perbandingan model hasil simulasi dengan CAD target.</p>
  <h4>Kesalahan umum</h4><p>Memodelkan hanya diameter mata potong sehingga holder yang lebih besar luput dari pemeriksaan tabrakan dengan klem.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan model hasil simulasi terhadap CAD target (color map)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada interpretasi peta warna deviasi antara permukaan hasil simulasi dan permukaan CAD target.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung deviasi bertanda pada titik sampel dan menentukan apakah hasil memenuhi toleransi berdasarkan skala warna numerik.</p>
  <h4>Poin bahasan</h4><p>Color map mengodekan jarak atau deviasi antara permukaan hasil simulasi dan CAD target, sehingga legenda, satuan, dan rentang warna harus diperiksa sebelum menafsirkan hasil. Nilai deviasi perlu dibaca terhadap toleransi yang ditetapkan, sebab warna yang serupa pada dua skala berbeda tidak menunjukkan besar kesalahan yang sama. (Oberg et al., 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>Color map ialah peta warna deviasi permukaan; d ialah deviasi bertanda dalam mm, dengan d positif untuk material berlebih dan d negatif untuk material kurang menurut konvensi perangkat lunak; T ialah toleransi dalam mm.</p>
  <h4>Rumus &amp; prosedur</h4><p>dᵢ = jarak bertanda antara titik hasil simulasi dan permukaan CAD target; memenuhi toleransi jika |dᵢ| ≤ T. Langkah 1: baca nilai numerik dan tanda deviasi pada titik sampel. Langkah 2: hitung nilai absolutnya dan bandingkan dengan T.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sampel permukaan, color map menunjukkan d = +0,06 mm dan toleransi T = 0,10 mm; |d| = 0,06 mm ≤ 0,10 mm, sehingga titik itu memenuhi toleransi dan menunjukkan material berlebih 0,06 mm. Latihan: untuk d = −0,12 mm dan T = 0,10 mm, tentukan status. (Jawaban: tidak memenuhi toleransi; penyimpangan 0,02 mm melewati batas.)</p>
  <h4>Batas Cakupan</h4><p>Pembahasan terbatas pada evaluasi peta warna hasil simulasi terhadap CAD target dan tidak mencakup pengukuran metrologi fisik benda jadi.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti Subbab C dan mendahului Subbab E tentang pemeriksaan batas gerak sumbu mesin.</p>
  <h4>Kesalahan umum</h4><p>Membaca warna tanpa memeriksa rentang legenda sehingga deviasi yang melewati toleransi dianggap dapat diterima.</p>
  </details>
  <details>
  <summary><h3>E. Pemeriksaan batas gerak sumbu terhadap stroke mesin</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pengecekan koordinat lintasan terhadap batas gerak linear yang tersedia pada konfigurasi mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menentukan besar pelanggaran stroke dari koordinat lintasan dan menyatakan apakah lintasan berada di dalam rentang sumbu yang diizinkan.</p>
  <h4>Poin bahasan</h4><p>Setiap koordinat lintasan pada sumbu linear harus berada di antara batas minimum dan maksimum stroke mesin sesuai setup dan offset yang digunakan. Pemeriksaan perlu mencakup seluruh titik gerak, karena satu koordinat di luar rentang dapat membuat lintasan tidak dapat dijalankan dengan aman. (Oberg et al., 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>Stroke ialah rentang gerak sumbu; q ialah koordinat sumbu dalam mm; q_min dan q_max ialah batas bawah dan atas dalam mm; pelanggaran terjadi jika q di bawah q_min atau q di atas q_max.</p>
  <h4>Rumus &amp; prosedur</h4><p>q_min ≤ q ≤ q_max. Jika q di atas q_max, pelanggaran atas Δq = q − q_max; jika q di bawah q_min, pelanggaran bawah Δq = q_min − q. Langkah 1: ambil nilai ekstrem koordinat lintasan pada tiap sumbu. Langkah 2: bandingkan dengan batas stroke dan hitung selisih jika di luar rentang.</p>
  <h4>Contoh &amp; latihan</h4><p>Mesin memiliki stroke sumbu X dari 0 mm sampai 500 mm, sedangkan titik lintasan mencapai X = 520 mm; pelanggaran atasnya ΔX = 520 − 500 = 20 mm, sehingga titik itu di luar stroke. Latihan: tentukan status X = 480 mm pada rentang yang sama. (Jawaban: di dalam stroke, dengan jarak 20 mm dari batas atas.)</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada pemeriksaan rentang koordinat terhadap stroke mesin dan tidak mencakup transformasi kinematika mesin 5-sumbu yang dibahas dalam Buku 80.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menutup Bab 11 setelah Subbab D, dengan mengalihkan hasil pemeriksaan geometri ke batas fisik mesin.</p>
  <h4>Kesalahan umum</h4><p>Memeriksa koordinat lintasan terhadap stroke nominal tanpa memperhitungkan bahwa batas aktual dapat berubah menurut setup dan offset kerja.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Post-Processor: Dari CL Data ke Kode G Spesifik</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penerjemahan CL data menjadi program NC yang sesuai dengan konfigurasi kontrol mesin, tanpa menggantikan validasi kinematika, simulasi, dan uji prosedural di mesin.</p>
  <details>
  <summary><h3>A. Perbedaan data netral (CL/APT) dengan kode G mesin nyata</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini ialah membedakan representasi gerak dan operasi pemesinan di CL/APT dari blok instruksi yang dapat ditafsirkan kontrol mesin tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengidentifikasi sedikitnya tiga informasi yang harus dipetakan dari CL data ke format NC mesin sebelum program dijalankan.</p>
  <h4>Poin bahasan</h4><p>CL data menyatakan gerak pahat dan perintah proses dalam format perantara, sedangkan kode G mengemasnya sebagai blok yang tunduk pada aturan alamat, modalitas, dan opsi kontrol tertentu. Pemetaan harus mempertahankan satuan, sistem koordinat, kompensasi, dan urutan operasi; kode yang tampak serupa belum tentu memiliki arti identik pada kontrol berbeda (Smid, 2007, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>CL data ialah data lokasi dan perintah pemesinan perantara; APT ialah bahasa pemrograman untuk mendeskripsikan geometri dan gerak pahat; kode G ialah instruksi NC beralamat seperti G, X, Y, Z, F, dan S; mm ialah satuan panjang SI yang lazim dipakai.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pemetaan posisi: X_NC = X_CL × s, Y_NC = Y_CL × s, Z_NC = Z_CL × s, dengan s = 1 untuk data CL dalam mm dan s = 25,4 untuk data CL dalam inci yang dikonversi ke mm. Langkah 1: pastikan satuan dan titik nol CL. Langkah 2: terapkan skala konversi dan cocokkan hasilnya dengan format koordinat kontrol.</p>
  <h4>Contoh &amp; latihan</h4><p>Posisi CL X = 2,50 in dikonversi dengan s = 25,4 mm/in, sehingga X_NC = 2,50 × 25,4 = 63,50 mm. Jawaban: koordinat keluaran ialah X63.50 jika kontrol dan format program menggunakan mm. Latihan: konversikan Y = 1,20 in ke mm (Jawaban: 30,48 mm).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak mengajarkan sintaks lengkap pemrograman manual, yang dibahas dalam Buku 78 pemrograman G-code manual.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menjadi dasar bagi subbab B tentang arsitektur post-processor dan mengikuti alur pemrosesan lintasan pahat dari bab sebelumnya.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan nyata ialah menyalin koordinat inci ke program bermode mm sehingga posisi pahat menjadi 25,4 kali lebih kecil.</p>
  </details>
  <details>
  <summary><h3>B. Arsitektur post-processor untuk Fanuc, Haas, Siemens, Heidenhain</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan pemisahan antara logika lintasan umum, konfigurasi kontrol, dan format keluaran dalam sebuah post-processor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menelusuri aliran data dari CL record ke blok NC dan menyebutkan parameter kontrol yang perlu diperiksa untuk empat keluarga kontrol tersebut.</p>
  <h4>Poin bahasan</h4><p>Arsitektur post-processor lazim memuat pembaca CL, pemetaan perintah, aturan keluaran, serta berkas konfigurasi mesin dan kontrol. Fanuc, Haas, Siemens, dan Heidenhain memiliki variasi sintaks, siklus, dan opsi; nama keluarga kontrol saja tidak cukup untuk menetapkan format tanpa memeriksa model, versi, dan konfigurasi mesin (Smid, 2007, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>Post-processor ialah perangkat lunak yang mengubah data lintasan netral menjadi program NC; record ialah satu unit data masukan; keluaran NC ialah rangkaian blok untuk kontrol tertentu; mm, min, dan r/min menyatakan milimeter, menit, dan putaran per menit.</p>
  <h4>Rumus &amp; prosedur</h4><p>Blok keluaran = Format_kontrol(Record_CL, Konfigurasi_mesin). Langkah 1: pilih konfigurasi yang cocok dengan model kontrol, sumbu, dan satuan mesin. Langkah 2: proses satu record uji lalu bandingkan alamat, urutan kata, dan nilai keluaran dengan spesifikasi kontrol.</p>
  <h4>Contoh &amp; latihan</h4><p>Record CL berisi gerak lurus ke X = 40 mm, Y = 15 mm, Z = -2 mm dengan laju 300 mm/min. Post yang disetel untuk koordinat absolut dapat menghasilkan blok konseptual G1 X40.000 Y15.000 Z-2.000 F300, tetapi alamat dan format desimal harus dicocokkan dengan kontrol yang dituju. Latihan: jika post mengeluarkan F dalam mm/min, tentukan nilai F untuk 450 mm/min (Jawaban: F450).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak menetapkan konfigurasi pascaproses universal untuk merek tertentu karena sintaks bergantung pada model, opsi, dan parameter mesin.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti subbab A dan menyiapkan pembahasan komponen program pada subbab C.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan nyata ialah memilih post yang benar untuk merek kontrol tetapi salah untuk konfigurasi sumbu atau siklus mesin.</p>
  </details>
  <details>
  <summary><h3>C. Konfigurasi header, tool change, coolant, dan footer aman</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memusatkan perhatian pada blok awal, pergantian alat, kendali coolant, dan penutup program yang harus disesuaikan dengan prosedur mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menyusun daftar pemeriksaan empat bagian program dan memastikan setiap perintahnya sesuai dengan dokumentasi kontrol serta prosedur bengkel.</p>
  <h4>Poin bahasan</h4><p>Header biasanya menetapkan mode satuan, koordinat, dan keadaan modal awal, sedangkan urutan tool change dan coolant harus mengikuti konvensi kontrol serta sistem mesin yang terpasang. Footer dapat menghentikan spindel, menonaktifkan coolant, dan mengakhiri program, tetapi posisi aman dan perilaku penghentian harus diverifikasi terhadap manual mesin sebelum dipakai (Oberg et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>Header ialah blok awal program; tool change ialah pergantian alat potong; coolant ialah fluida pendingin atau pelumas; footer ialah blok penutup; M-code ialah fungsi bantu yang perilakunya bergantung pada kontrol dan konfigurasi mesin.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan pemeriksaan = H + T + C + F, dengan H = header, T = tool change, C = coolant, dan F = footer. Langkah 1: cocokkan setiap blok dengan manual kontrol dan daftar opsi mesin. Langkah 2: verifikasi keadaan modal dan aksi fisik tiap perintah melalui simulasi atau prosedur uji bengkel yang disetujui.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk program yang memerlukan satu alat dan coolant, daftar pemeriksaan memuat 1 header, 1 pergantian alat, 1 perintah coolant aktif, dan 1 penutup yang menonaktifkan coolant serta menghentikan spindel. Jawaban: terdapat 4 kelompok fungsi yang harus diperiksa, bukan berarti satu M-code tertentu berlaku universal. Latihan: berapa kelompok yang diperiksa jika program memiliki dua pergantian alat? (Jawaban: tetap 4 kelompok fungsi, dengan dua kejadian tool change).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas struktur program dan pemeriksaan perintah, bukan penentuan strategi pemesinan atau pemilihan parameter potong.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti subbab B dan mendahului subbab D mengenai format keluaran interpolasi busur.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan nyata ialah menganggap nomor M-code coolant atau tool change selalu memiliki fungsi identik pada semua mesin.</p>
  </details>
  <details>
  <summary><h3>D. Penanganan arc output (I/J/K vs R) dan pembulatan desimal</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas pemilihan representasi busur dan pengaruh pembulatan koordinat serta pusat busur terhadap geometri hasil keluaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung koordinat pusat relatif I dan J untuk busur bidang XY serta menilai dampak pembulatan koordinat terhadap toleransi yang ditetapkan.</p>
  <h4>Poin bahasan</h4><p>Pada interpolasi bidang XY, I dan J umumnya menyatakan komponen jarak dari titik awal ke pusat busur, sedangkan R menyatakan jari-jari dengan konvensi tanda dan pemilihan busur yang mengikuti kontrol. Pembulatan desimal mengubah posisi yang diprogram, sehingga jumlah digit keluaran harus memenuhi toleransi geometri dan format kontrol, bukan sekadar memperpendek teks program (Smid, 2007, Ch. 5).</p>
  <h4>Definisi &amp; notasi</h4><p>I dan J ialah komponen pusat busur relatif pada sumbu X dan Y; K ialah komponen relatif pada sumbu Z untuk bidang yang sesuai; R ialah jari-jari busur; q ialah kenaikan terkecil keluaran; semua dimensi dinyatakan dalam mm.</p>
  <h4>Rumus &amp; prosedur</h4><p>I = X_c - X_s dan J = Y_c - Y_s; galat pembulatan maksimum per koordinat ke q terdekat ialah q/2. Langkah 1: kurangkan koordinat awal dari koordinat pusat untuk memperoleh I dan J. Langkah 2: tentukan q dari jumlah digit keluaran lalu bandingkan q/2 dengan toleransi yang diizinkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Titik awal (10,00; 20,00) mm dan pusat busur (15,00; 20,00) mm menghasilkan I = 5,00 mm dan J = 0,00 mm; jika keluaran beresolusi q = 0,01 mm, galat pembulatan maksimum per koordinat ialah 0,005 mm. Jawaban: keluaran relatif pusat adalah I5.00 J0.00 dan batas galat satu koordinat 0,005 mm. Latihan: untuk q = 0,001 mm, berapa batas galatnya? (Jawaban: 0,0005 mm).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi pembahasan pada busur bidang dan pembulatan koordinat, bukan interpolasi simultan lima sumbu yang dibahas dalam Buku 80 pemesinan 5-sumbu.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti subbab C dan menjadi dasar pemeriksaan perubahan post pada subbab E.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan nyata ialah mengeluarkan nilai I dan J absolut padahal kontrol mengharapkan jarak relatif dari titik awal busur.</p>
  </details>
  <details>
  <summary><h3>E. Prosedur verifikasi aman saat memodifikasi post-processor</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menyusun verifikasi bertahap agar perubahan post-processor diperiksa sebelum program digunakan pada mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menjalankan urutan pemeriksaan yang terdokumentasi, membandingkan keluaran sebelum dan sesudah perubahan, serta menandai hasil yang belum layak untuk pemotongan.</p>
  <h4>Poin bahasan</h4><p>Setiap perubahan perlu diuji dengan kasus sederhana dan kasus yang mencakup fitur yang diubah, kemudian keluaran diperiksa untuk satuan, koordinat, kompensasi, pergantian alat, dan batas gerak. Verifikasi perangkat lunak dan simulasi tidak menggantikan pemeriksaan prosedur mesin, peninjauan oleh personel berwenang, serta uji awal sesuai aturan keselamatan fasilitas (Oberg et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>Kasus uji ialah masukan terkendali untuk memeriksa keluaran; regresi ialah perbandingan terhadap keluaran acuan setelah perubahan; simulasi ialah pemeriksaan gerak melalui model; mm dan mm/min ialah satuan panjang dan laju umpan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selisih keluaran koordinat: ΔX = X_baru - X_acuan; galat relatif = |ΔX|/T × 100%, dengan T sebagai toleransi koordinat dalam mm. Langkah 1: jalankan kasus uji yang sama pada versi acuan dan versi modifikasi. Langkah 2: hitung selisih, bandingkan dengan toleransi, lalu tahan keluaran yang gagal untuk ditinjau dan diperbaiki.</p>
  <h4>Contoh &amp; latihan</h4><p>Koordinat acuan X = 50,000 mm dan keluaran baru X = 50,004 mm, dengan toleransi T = 0,010 mm, memberi ΔX = 0,004 mm dan galat relatif = 0,004/0,010 × 100% = 40%. Jawaban: nilai masih di bawah batas toleransi koordinat yang ditetapkan, tetapi fitur lain dan validasi mesin tetap wajib. Latihan: jika selisih 0,012 mm pada toleransi 0,010 mm, berapa persentasenya? (Jawaban: 120%, sehingga melebihi toleransi).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini menjelaskan validasi perubahan post secara bertahap, bukan prosedur mengoperasikan mesin atau menggantikan kewenangan penanggung jawab keselamatan.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menutup rangkaian subbab A sampai D dengan menerapkan pemeriksaan pada seluruh jenis keluaran yang dibahas.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan nyata ialah menyetujui post hanya karena satu lintasan uji lolos tanpa memeriksa perubahan modal, busur, tool change, dan footer.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Dokumentasi Setup Sheet dan Standar Serah Terima CAM</h2></summary>
<p><strong>Catatan:</strong> Bab ini membatasi pembahasan pada pembuatan, pengendalian, pengarsipan, dan pemanfaatan informasi serah terima CAM tanpa membahas pemrograman lintasan pahat secara rinci.</p>
  <details>
  <summary><h3>A. Isi Wajib Setup Sheet: Orientasi WCS, Foto Klem, dan Daftar Pahat</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini merinci informasi minimum pada setup sheet agar operator dapat memasang benda kerja dan memeriksa konfigurasi sebelum pemesinan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah membaca subbab ini, pembaca dapat menyusun setup sheet yang memuat orientasi WCS, foto susunan klem, dan daftar pahat untuk satu operasi.</p>
  <h4>Poin bahasan</h4><p>Cantumkan titik nol dan arah sumbu WCS dengan acuan permukaan benda kerja, lalu cocokkan orientasi itu dengan tanda datum pada mesin. Sertakan foto klem yang memperlihatkan posisi dan jarak bebas terhadap lintasan pahat, serta daftar pahat berisi nomor, jenis, diameter nominal, dan panjang ukur (Oberg et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>WCS adalah sistem koordinat benda kerja; X, Y, dan Z menyatakan sumbu koordinat; foto klem adalah bukti visual posisi penjepit; diameter dan panjang pahat dinyatakan dalam milimeter (mm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jumlah entri daftar pahat, N = jumlah pahat unik pada operasi. Langkah 1: hitung pahat unik pada program operasi. Langkah 2: pastikan setiap pahat memiliki entri daftar dan nomor yang sama dengan pemanggilan program.</p>
  <h4>Contoh &amp; latihan</h4><p>Operasi memakai pahat T01 berdiameter 10 mm, T03 berdiameter 6 mm, dan T01 kembali pada lintasan berikutnya. N = 2 pahat unik, sehingga setup sheet memuat T01 dan T03; latihan: jika operasi memakai T02, T04, T05, dan T04 lagi, berapa entri unik? (Jawaban: 3 entri).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini menetapkan isi dokumentasi setup, bukan prosedur pemrograman G-code manual dalam Buku 78.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menjadi dasar bagi Subbab B tentang pencatatan stick-out dan estimasi waktu operasi.</p>
  <h4>Kesalahan umum</h4><p>Foto klem yang tidak menunjukkan jarak bebas dapat menyembunyikan kemungkinan tabrakan antara klem dan pahat.</p>
  </details>
  <details>
  <summary><h3>B. Pencatatan Stick-Out Minimum dan Estimasi Waktu Tiap Operasi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas pencatatan panjang pahat yang menonjol dari pemegang serta pemisahan estimasi waktu untuk setiap operasi CAM.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah membaca subbab ini, pembaca dapat menghitung stick-out dari data panjang pahat dan menyusun estimasi waktu operasi dari waktu potong serta waktu nonpotong.</p>
  <h4>Poin bahasan</h4><p>Catat stick-out sebagai jarak dari muka pemegang pahat ke ujung pahat, lalu bandingkan dengan kebutuhan jangkauan terdalam operasi tanpa menetapkan panjang berlebih yang tidak diperlukan. Estimasikan waktu operasi dengan menjumlahkan waktu potong dan waktu nonpotong, serta tandai hasilnya sebagai estimasi, bukan waktu aktual siklus (Oberg et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>Stick-out, Ls, adalah panjang pahat yang menonjol dari muka pemegang, dalam mm; waktu operasi, Top, dinyatakan dalam menit; waktu potong, Tc, dan waktu nonpotong, Tn, juga dinyatakan dalam menit.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ls = Ltotal - Ldudukan; Top = Tc + Tn. Langkah 1: kurangi panjang pahat yang masuk ke pemegang dari panjang total pahat. Langkah 2: jumlahkan waktu potong dan waktu nonpotong untuk mendapatkan estimasi waktu operasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pahat panjangnya 80 mm dan masuk 35 mm ke pemegang, sehingga Ls = 80 - 35 = 45 mm. Jika Tc = 6,5 menit dan Tn = 1,5 menit, Top = 8,0 menit; latihan: untuk Tc = 4,2 menit dan Tn = 0,8 menit, hitung Top (Jawaban: 5,0 menit).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas pencatatan parameter dan estimasi waktu, bukan analisis kekakuan pahat atau perancangan proses pemesinan 5-sumbu dalam Buku 80.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti Subbab A dan menyediakan data operasi yang dapat ditautkan ke revisi berkas pada Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Mencatat panjang total pahat sebagai stick-out menghasilkan data jangkauan yang keliru karena bagian pahat di dalam pemegang tidak menonjol.</p>
  </details>
  <details>
  <summary><h3>C. Kontrol Revisi File CAM Selaras dengan Revisi Gambar CAD</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menetapkan cara mengenali dan menautkan revisi berkas CAM dengan revisi gambar CAD yang menjadi acuannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah membaca subbab ini, pembaca dapat memeriksa kesesuaian identitas revisi CAD dan CAM sebelum berkas dirilis untuk produksi.</p>
  <h4>Poin bahasan</h4><p>Setiap berkas CAM harus mencantumkan nomor komponen, revisi gambar CAD sumber, revisi program CAM, tanggal, dan status persetujuan. Sebelum rilis, cocokkan metadata serta perubahan geometri yang memengaruhi proses, lalu tandai berkas lama sebagai tidak berlaku agar tidak tertukar dengan versi produksi (Oberg et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>Revisi CAD adalah identitas versi gambar atau model; revisi CAM adalah identitas versi program pemesinan; status rilis menyatakan apakah berkas boleh digunakan untuk produksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kesesuaian revisi = 1 jika RevCAD berkas CAM = RevCAD terkendali, selain itu 0. Langkah 1: baca revisi CAD yang tercatat pada berkas CAM. Langkah 2: bandingkan dengan revisi CAD terkendali dan tahan rilis bila nilainya berbeda.</p>
  <h4>Contoh &amp; latihan</h4><p>Berkas CAM mencatat RevCAD C, sedangkan gambar terkendali menunjukkan RevCAD D; kesesuaian = 0, sehingga program ditahan dan diperiksa sebelum produksi. Latihan: berkas mencatat RevCAD B dan gambar terkendali RevCAD B, tentukan status kecocokannya (Jawaban: cocok, nilai 1).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini mengatur identifikasi dan status revisi, bukan perubahan sintaks atau teknik pemrograman G-code manual dalam Buku 78.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti Subbab B dan mendahului Subbab D tentang pengarsipan model stock sisa.</p>
  <h4>Kesalahan umum</h4><p>Merilis program CAM yang merujuk revisi CAD lama dapat menghasilkan lintasan yang tidak sesuai dengan geometri produk terkini.</p>
  </details>
  <details>
  <summary><h3>D. Pengarsipan Model Stock Sisa untuk Operasi Sisi Kedua (Op 2)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan penyimpanan model stock sisa hasil Op 1 sebagai acuan geometri untuk perencanaan dan serah terima Op 2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah membaca subbab ini, pembaca dapat mengarsipkan model stock sisa dengan identitas operasi, revisi sumber, orientasi, dan satuan yang dapat diverifikasi.</p>
  <h4>Poin bahasan</h4><p>Simpan model stock sisa Op 1 bersama nomor komponen, revisi CAD, nomor operasi, orientasi WCS, dan satuan model agar Op 2 memakai kondisi benda kerja yang tepat. Verifikasi model dengan membandingkan batas geometrinya terhadap stock aktual yang diserahkan, serta catat jika ada penyimpangan atau fitur penjepitan tambahan (Oberg et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>Stock sisa adalah geometri material yang masih ada setelah operasi sebelumnya; Op 1 adalah operasi sisi pertama dan Op 2 adalah operasi sisi kedua; satuan panjang model dicatat dalam mm.</p>
  <h4>Rumus &amp; prosedur</h4><p>Penyimpangan dimensi, ΔL = Laktual - Lmodel. Langkah 1: ukur dimensi stock aktual dan baca dimensi yang sama pada model sisa. Langkah 2: hitung ΔL dan catat hasilnya bersama model bila penyimpangan melampaui toleransi proses yang ditetapkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada satu sisi, stock aktual berukuran 52,0 mm dan model sisa berukuran 51,6 mm; ΔL = 52,0 - 51,6 = 0,4 mm. Latihan: jika Laktual = 40,2 mm dan Lmodel = 40,0 mm, hitung ΔL (Jawaban: 0,2 mm).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini mencakup arsip geometri stock untuk serah terima Op 2, bukan strategi pemesinan multi-sumbu yang dibahas dalam Buku 80.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti Subbab C dan menyiapkan informasi stock yang digunakan operator serta programmer pada Subbab E.</p>
  <h4>Kesalahan umum</h4><p>Mengarsipkan model stock dalam orientasi yang tidak sama dengan orientasi Op 2 dapat membuat posisi material sisa terbaca keliru.</p>
  </details>
  <details>
  <summary><h3>E. Komunikasi Umpan Balik Operator ke Programmer CAM</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membakukan isi dan alur penyampaian temuan operator agar programmer CAM dapat menilai perubahan proses berdasarkan bukti yang dapat dilacak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah membaca subbab ini, pembaca dapat membuat laporan umpan balik operator yang memuat identitas program, operasi, gejala, bukti ukur, dan tindakan yang diminta.</p>
  <h4>Poin bahasan</h4><p>Laporan operator harus menyebut nomor komponen, revisi program, nomor operasi, mesin, pahat, kondisi yang diamati, dan bukti seperti ukuran aktual atau foto. Programmer CAM menilai temuan terhadap dokumen terkendali, mencatat keputusan dan revisi bila diperlukan, lalu mengembalikan status tindakan kepada operator sebelum penggunaan program baru (Oberg et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>Umpan balik adalah laporan temuan proses dari operator kepada programmer; ukuran aktual dinyatakan dalam mm dan waktu pengamatan dalam tanggal serta jam lokal yang dicatat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selisih ukuran, Δx = xaktual - xnominal. Langkah 1: ukur fitur pada benda kerja dan catat xaktual serta xnominal pada gambar terkendali. Langkah 2: hitung Δx dan sertakan hasil serta bukti ukur dalam laporan kepada programmer CAM.</p>
  <h4>Contoh &amp; latihan</h4><p>Ukuran nominal 20,00 mm dan hasil ukur 20,08 mm, sehingga Δx = 20,08 - 20,00 = +0,08 mm; laporan mencantumkan nilai, revisi program, dan nomor operasi. Latihan: ukuran nominal 12,00 mm dan aktual 11,97 mm, hitung Δx (Jawaban: -0,03 mm).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini mengatur komunikasi temuan proses, bukan prosedur perubahan program G-code manual dalam Buku 78.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menutup Bab 13 dan menghubungkan pelaksanaan produksi dengan pengendalian revisi pada Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Menyampaikan keluhan tanpa nomor revisi dan nomor operasi membuat programmer berisiko menganalisis berkas atau tahap proses yang salah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Studi Kasus CAM 1: Braket Mekanik 2,5D (2 Setup)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas perencanaan dan verifikasi pembuatan braket mekanik 2,5D melalui dua setup, termasuk pencekaman, keselarasan datum, dan evaluasi waktu siklus.</p>
  <details>
  <summary><h3>A. Strategi Op 1: facing, adaptive pocket, kontur, dan lubang</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada urutan operasi Op 1 untuk meratakan sisi referensi, membuang material kantong, membentuk kontur, dan membuat lubang sesuai gambar kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung laju pemakanan frais dan menyusun urutan empat operasi Op 1 berdasarkan datum serta geometri braket.</p>
  <h4>Poin bahasan</h4><p>Gunakan facing untuk membentuk bidang acuan, adaptive pocket untuk pengasaran dengan beban pahat terkendali, lalu kontur dan pengeboran sesuai urutan akses serta kebutuhan kekakuan benda kerja. Tetapkan putaran dan pemakanan dari bahan, pahat, serta rekomendasi produsen sebelum memeriksa simulasi lintasan (Groover, 2020, Ch. 23).</p>
  <h4>Definisi &amp; notasi</h4><p>n = putaran spindel (r/min); z = jumlah gigi pahat; fz = pemakanan per gigi (mm/gigi); vf = laju pemakanan (mm/min); Op 1 = operasi pada pencekaman pertama.</p>
  <h4>Rumus &amp; prosedur</h4><p>vf = n × z × fz. 1) Untuk n = 6.000 r/min, z = 3, dan fz = 0,04 mm/gigi, hitung 6.000 × 3 × 0,04. 2) Tetapkan vf = 720 mm/min sebagai nilai awal dan verifikasi terhadap batas mesin serta pahat.</p>
  <h4>Contoh &amp; latihan</h4><p>Pahat frais tiga gigi berputar 6.000 r/min dengan fz 0,04 mm/gigi menghasilkan vf = 720 mm/min. Latihan: jika n = 5.000 r/min, z = 4, dan fz = 0,03 mm/gigi, tentukan vf. (Jawaban: 600 mm/min.)</p>
  <h4>Batas Cakupan</h4><p>Pembahasan terbatas pada perencanaan CAM 2,5D dan tidak mencakup penulisan siklus G-code manual dalam Buku 78.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menjadi dasar pembuatan soft jaw khusus pada Subbab B.</p>
  <h4>Kesalahan umum</h4><p>Memotong kontur akhir sebelum pocket dikosongkan dapat mengurangi kekakuan braket dan memicu getaran.</p>
  </details>
  <details>
  <summary><h3>B. Pembuatan soft jaw khusus aluminium untuk menjepit Op 2</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada rancangan soft jaw dari aluminium yang mengikuti bentuk braket dan mempertahankan bidang tumpu untuk pencekaman kedua.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung tekanan kontak rata-rata dari gaya jepit dan luas bidang kontak untuk menilai rancangan awal soft jaw.</p>
  <h4>Poin bahasan</h4><p>Bentuk rongga soft jaw agar menumpu bidang braket yang stabil, memberi ruang bagi pahat, dan tidak menjepit tepi tipis yang mudah berubah bentuk. Periksa gaya jepit, luas kontak, dan kekakuan rahang sebelum pemotongan Op 2 (Oberg et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>F = gaya jepit (N); A = luas kontak efektif (mm²); p = tekanan kontak rata-rata (N/mm² atau MPa); soft jaw = rahang lunak yang dimesin mengikuti profil benda kerja.</p>
  <h4>Rumus &amp; prosedur</h4><p>p = F/A. 1) Dengan F = 900 N dan bidang kontak 30 mm × 20 mm, hitung A = 600 mm². 2) Hitung p = 900/600 = 1,5 MPa, lalu bandingkan dengan batas deformasi yang diizinkan untuk benda kerja dan rahang.</p>
  <h4>Contoh &amp; latihan</h4><p>Gaya jepit 900 N pada luas kontak 600 mm² menghasilkan tekanan rata-rata 1,5 MPa. Latihan: berapa tekanan untuk gaya 1.200 N pada luas 800 mm²? (Jawaban: 1,5 MPa.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi rancangan pada soft jaw aluminium untuk pencekaman 2,5D dan tidak membahas desain fixture produksi otomatis.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti strategi Op 1 pada Subbab A dan menyiapkan pencekaman untuk Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Rongga soft jaw yang terlalu dalam tanpa bidang tumpu dapat menyebabkan braket bergeser atau terangkat saat pemotongan.</p>
  </details>
  <details>
  <summary><h3>C. Strategi Op 2: menghadapi permukaan balik dan chamfer keliling</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pemesinan sisi balik setelah pembalikan benda kerja serta pembuatan chamfer keliling dengan referensi pencekaman Op 2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung panjang lintasan keliling dan estimasi waktu pemakanan untuk operasi chamfer sederhana.</p>
  <h4>Poin bahasan</h4><p>Jepit braket pada soft jaw dengan permukaan hasil Op 1 sebagai acuan, lalu hadapkan sisi balik sebelum membuat chamfer keliling. Untuk chamfer 45°, kendalikan lebar chamfer melalui kedalaman radial dan pastikan lintasan tidak melewati batas tepi nominal (Smid, 2007, Ch. 10).</p>
  <h4>Definisi &amp; notasi</h4><p>L = panjang lintasan (mm); vf = laju pemakanan (mm/min); t = waktu pemakanan (min); chamfer = pemotongan tepi miring; b = lebar chamfer (mm).</p>
  <h4>Rumus &amp; prosedur</h4><p>t = L/vf; untuk persegi panjang, L = 2(p + l). 1) Untuk p = 80 mm dan l = 50 mm, hitung L = 2(80 + 50) = 260 mm. 2) Pada vf = 400 mm/min, hitung t = 260/400 = 0,65 min.</p>
  <h4>Contoh &amp; latihan</h4><p>Keliling sisi 80 mm × 50 mm menghasilkan lintasan 260 mm; pada 400 mm/min, waktu pemakanan chamfer sekitar 0,65 min atau 39 s. Latihan: berapa waktu untuk keliling 200 mm pada 500 mm/min? (Jawaban: 0,4 min atau 24 s.)</p>
  <h4>Batas Cakupan</h4><p>Pembahasan terbatas pada pembalikan dan chamfer 2,5D, bukan lintasan permukaan kompleks atau pemesinan 5-sumbu dalam Buku 80.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menggunakan soft jaw dari Subbab B dan diikuti verifikasi datum pada Subbab D.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan posisi tepi setelah pembalikan dapat membuat lebar chamfer tidak seragam di sepanjang keliling.</p>
  </details>
  <details>
  <summary><h3>D. Verifikasi datum bersama antar setup untuk keselarasan lubang</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pemindahan referensi datum antara Op 1 dan Op 2 serta pemeriksaan galat posisi lubang setelah benda kerja dibalik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung galat resultan dua arah dari komponen galat datum dan menilai kesesuaiannya terhadap toleransi posisi yang ditetapkan.</p>
  <h4>Poin bahasan</h4><p>Gunakan datum bersama yang dapat direproduksi, seperti bidang acuan dan sisi penentu, lalu verifikasi koordinat lubang terhadap fitur referensi setelah benda kerja dipasang kembali. Kombinasikan komponen galat ortogonal dengan metode akar jumlah kuadrat hanya bila asumsi galat independen layak digunakan (Kalpakjian &amp; Schmid, 2023, Ch. 20).</p>
  <h4>Definisi &amp; notasi</h4><p>ex dan ey = komponen galat posisi sumbu X dan Y (mm); er = galat resultan (mm); datum bersama = referensi koordinat yang dipakai konsisten pada kedua setup.</p>
  <h4>Rumus &amp; prosedur</h4><p>er = √(ex² + ey²). 1) Dengan ex = 0,03 mm dan ey = 0,04 mm, hitung kuadrat masing-masing komponen. 2) Hitung er = √(0,0009 + 0,0016) = 0,05 mm dan bandingkan dengan toleransi gambar.</p>
  <h4>Contoh &amp; latihan</h4><p>Galat datum 0,03 mm pada X dan 0,04 mm pada Y menghasilkan galat resultan 0,05 mm; jika toleransi posisi yang ditetapkan 0,08 mm, hasil ini berada dalam batas. Latihan: hitung er untuk ex = 0,06 mm dan ey = 0,08 mm. (Jawaban: 0,10 mm.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas verifikasi datum dan pengukuran antarsetup, bukan pemrograman G-code manual dalam Buku 78.</p>
  <h4>Keterkaitan</h4><p>Subbab ini memverifikasi hasil Op 2 pada Subbab C dan menyediakan data untuk evaluasi Subbab E.</p>
  <h4>Kesalahan umum</h4><p>Mengatur titik nol Op 2 hanya dari tepi kasar tanpa mengacu pada datum bersama dapat menggeser posisi lubang.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi total waktu siklus dan pemanfaatan pahat</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada penjumlahan waktu proses dan penghitungan proporsi waktu pemotongan efektif untuk menilai efisiensi kasus braket.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung waktu siklus total dan persentase pemanfaatan pahat dari data waktu operasi serta waktu nonpemotongan.</p>
  <h4>Poin bahasan</h4><p>Catat waktu pemotongan setiap operasi, waktu pergantian pahat, dan waktu pemuatan atau pembalikan benda kerja secara terpisah agar sumber durasi siklus terlihat. Hitung pemanfaatan pahat sebagai rasio waktu pemotongan terhadap waktu siklus total, lalu gunakan hasilnya untuk mengarahkan perbaikan proses (Groover, 2020, Ch. 23).</p>
  <h4>Definisi &amp; notasi</h4><p>tc = waktu pemotongan (min); tn = waktu nonpemotongan (min); T = waktu siklus total (min); U = pemanfaatan pahat (%).</p>
  <h4>Rumus &amp; prosedur</h4><p>T = Σtc + Σtn; U = (Σtc/T) × 100%. 1) Jumlahkan waktu pemotongan 2,4 + 3,1 + 1,2 = 6,7 min dan waktu nonpemotongan 0,5 + 0,4 = 0,9 min. 2) Hitung T = 7,6 min dan U = (6,7/7,6) × 100% = 88,2%.</p>
  <h4>Contoh &amp; latihan</h4><p>Tiga operasi dengan waktu pemotongan 2,4 min, 3,1 min, dan 1,2 min serta waktu nonpemotongan total 0,9 min menghasilkan siklus 7,6 min dan pemanfaatan pahat 88,2%. Latihan: jika waktu potong 5,0 min dan total siklus 6,25 min, tentukan U. (Jawaban: 80%.)</p>
  <h4>Batas Cakupan</h4><p>Evaluasi terbatas pada waktu siklus satu braket dua setup dan tidak mencakup studi biaya produksi massal atau optimasi pemesinan 5-sumbu dalam Buku 80.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menutup kasus setelah verifikasi datum bersama pada Subbab D.</p>
  <h4>Kesalahan umum</h4><p>Menghitung waktu siklus hanya dari waktu pemotongan dan mengabaikan pembalikan serta pergantian pahat akan merendahkan estimasi durasi aktual.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Studi Kasus CAM 2: Rongga Cetakan Injeksi 3D</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas strategi CAM untuk membuat rongga cetakan injeksi 3D dari pemilihan pahat dan lintasan hingga perkiraan waktu mesin, tanpa mencakup desain cetakan atau validasi proses injeksi.</p>
  <details>
  <summary><h3>A. Pemilihan roughing bertingkat D20, D10, dan D6 dengan rest</h3></summary>
  <p><strong>Catatan:</strong> Uraian berfokus pada pembagian pengambilan material antardiameter pahat agar volume utama dikerjakan cepat dan sisa material terjangkau pahat lebih kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menyusun urutan roughing D20, D10, lalu D6 beserta batas sisa radial yang ditetapkan pada simulasi CAM.</p>
  <h4>Poin bahasan</h4><p>Gunakan D20 untuk volume terbuka, kemudian rest machining dengan D10 dan D6 pada daerah yang tidak dapat dijangkau pahat sebelumnya; tetapkan allowance radial dan aksial sebelum finishing. Periksa simulasi untuk memastikan pahat kecil hanya mengambil sisa material dan tidak memotong ulang volume penuh secara tidak perlu (Oberg et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>D20, D10, dan D6 adalah diameter pahat dalam mm; rest machining adalah lintasan yang menghitung sisa material terhadap pahat sebelumnya; allowance adalah stok finishing dalam mm.</p>
  <h4>Rumus &amp; prosedur</h4><p>Waktu lintasan t = L/F, dengan L panjang lintasan dalam mm dan F laju pemakanan dalam mm/min. Langkah 1: hitung atau baca L lintasan pada CAM. Langkah 2: bagi L dengan F untuk memperoleh t dalam menit.</p>
  <h4>Contoh &amp; latihan</h4><p>Lintasan roughing D20 sepanjang 18.000 mm pada F = 1.200 mm/min memerlukan t = 18.000/1.200 = 15 menit; lintasan rest D10 dan D6 dihitung terpisah lalu dijumlahkan. Latihan: berapa waktu untuk lintasan 9.600 mm pada 800 mm/min? (Jawaban: 12 menit.)</p>
  <h4>Batas Cakupan</h4><p>Pembahasan terbatas pada pemilihan pahat dan rest machining 3-sumbu, bukan penyusunan blok program G-code manual yang menjadi cakupan Buku 78.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menjadi dasar bagi subbab B yang membahas lintasan finishing setelah roughing.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan nyata ialah menjalankan lintasan D6 tanpa stok tersisa yang dihitung sehingga pahat kecil melakukan pemotongan penuh dan waktu siklus membengkak.</p>
  </details>
  <details>
  <summary><h3>B. Kombinasi finishing Z-level untuk dinding dan scallop untuk dasar</h3></summary>
  <p><strong>Catatan:</strong> Uraian membedakan lintasan Z-level pada dinding curam dari lintasan scallop pada dasar yang landai atau melengkung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menentukan jenis lintasan untuk dinding dan dasar serta menghitung tinggi scallop dasar dari radius pahat dan stepover.</p>
  <h4>Poin bahasan</h4><p>Z-level mengiris permukaan menurut ketinggian Z dan sesuai untuk dinding curam, sedangkan lintasan scallop mengikuti permukaan dengan jarak lintasan yang dikendalikan untuk mengurangi bekas pahat pada dasar. Pastikan transisi antara dinding dan dasar tidak meninggalkan pita material karena perubahan kemiringan permukaan (Oberg et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>Z-level adalah lintasan kontur pada ketinggian Z tertentu; scallop adalah punggung sisa material di antara lintasan; s adalah stepover dalam mm, R radius efektif pahat dalam mm, dan h tinggi scallop dalam mm.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pendekatan scallop untuk lintasan sejajar: h ≈ s²/(8R). Langkah 1: tentukan s dan R dalam satuan yang sama. Langkah 2: hitung h, lalu bandingkan dengan toleransi permukaan yang ditetapkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk dasar dengan radius pahat efektif R = 20 mm dan stepover s = 4 mm, h ≈ 4²/(8 × 20) = 0,1 mm. Latihan: jika stepover menjadi 2 mm dengan R tetap 20 mm, berapa h? (Jawaban: 0,025 mm.)</p>
  <h4>Batas Cakupan</h4><p>Cakupan terbatas pada strategi finishing 3-sumbu; orientasi pahat dan lintasan simultan 5-sumbu dirujukkan ke Buku 80.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti subbab A dan menyiapkan pembahasan pembersihan sudut pada subbab C.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis ialah memakai Z-level pada dasar landai tanpa mengendalikan stepover sehingga scallop melampaui allowance finishing.</p>
  </details>
  <details>
  <summary><h3>C. Pembersihan sudut tajam dengan ball nose R1,5 dan pencil pass</h3></summary>
  <p><strong>Catatan:</strong> Uraian membahas penggunaan ball nose berjari-jari 1,5 mm pada sudut yang dapat dijangkau dan pencil pass untuk menelusuri pertemuan permukaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memeriksa keterjangkauan sudut berdasarkan radius sudut dan radius pahat sebelum membuat lintasan pencil pass.</p>
  <h4>Poin bahasan</h4><p>Pencil pass menelusuri garis pertemuan permukaan untuk membersihkan sisa material yang tertinggal setelah finishing permukaan utama, tetapi tidak dapat mengatasi sudut yang lebih kecil daripada radius pahat. Untuk sudut internal berjari-jari 2,0 mm dengan ball nose R1,5, radius lintasan pusat pahat secara geometris sekitar 0,5 mm sebelum memperhitungkan toleransi dan geometri lokal (Smid, 2007, Ch. 12).</p>
  <h4>Definisi &amp; notasi</h4><p>Ball nose R1,5 memiliki radius ujung 1,5 mm; pencil pass adalah lintasan pembersih sepanjang pertemuan permukaan; r_c adalah radius sudut internal dan r_t radius pahat, keduanya dalam mm.</p>
  <h4>Rumus &amp; prosedur</h4><p>Radius lintasan pusat pahat pada sudut internal ideal: r_p = r_c − r_t. Langkah 1: ukur r_c dari model CAD dan gunakan radius efektif pahat r_t. Langkah 2: hitung r_p; bila r_p ≤ 0, sudut tidak dapat dijangkau secara geometris oleh pahat tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk r_c = 2,0 mm dan r_t = 1,5 mm, r_p = 2,0 − 1,5 = 0,5 mm, sehingga lintasan pencil pass dapat dibuat dengan pemeriksaan simulasi. Latihan: jika r_c = 1,2 mm, apakah ball nose R1,5 dapat menjangkau sudut? (Jawaban: tidak, karena r_p = −0,3 mm.)</p>
  <h4>Batas Cakupan</h4><p>Pembahasan mencakup geometri keterjangkauan dan lintasan 3-sumbu, bukan pemrograman G-code manual pada Buku 78 atau pemesinan simultan 5-sumbu pada Buku 80.</p>
  <h4>Keterkaitan</h4><p>Subbab ini melanjutkan strategi finishing pada subbab B dan menjadi dasar pengendalian scallop di subbab D.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan nyata ialah menganggap pencil pass dapat membersihkan sudut berjari-jari 1,2 mm dengan pahat berjari-jari 1,5 mm, padahal pahat tidak muat secara geometris.</p>
  </details>
  <details>
  <summary><h3>D. Pengendalian tinggi scallop di bawah 0,005 mm untuk poles cepat</h3></summary>
  <p><strong>Catatan:</strong> Uraian menghubungkan tinggi scallop yang ditargetkan dengan stepover agar permukaan dapat dipoles lebih cepat tanpa menganggap pemolesan dapat dihilangkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung batas stepover untuk target scallop kurang dari 0,005 mm pada radius pahat yang diketahui.</p>
  <h4>Poin bahasan</h4><p>Untuk pahat bola, pendekatan h ≈ s²/(8R) dapat dipakai sebagai estimasi awal tinggi scallop pada lintasan sejajar, dengan asumsi stepover kecil terhadap radius. Tetapkan target CAM di bawah 0,005 mm dan verifikasi hasil melalui simulasi serta toleransi permukaan, karena kondisi pemotongan dan geometri aktual dapat mengubah hasil (Kalpakjian &amp; Schmid, 2023, Ch. 25).</p>
  <h4>Definisi &amp; notasi</h4><p>h adalah tinggi scallop dalam mm, s adalah stepover dalam mm, dan R adalah radius pahat bola dalam mm; poles adalah proses penyelesaian permukaan setelah pemesinan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Batas stepover dari pendekatan scallop: s di bawah √(8Rh_target). Langkah 1: masukkan R dan h_target dalam mm. Langkah 2: hitung batas s dan pilih nilai lebih kecil, lalu verifikasi scallop pada simulasi CAM.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan R = 1,5 mm dan h_target = 0,005 mm, batas s di bawah √(8 × 1,5 × 0,005) = √0,06 ≈ 0,245 mm; pilihan s = 0,24 mm memberi h ≈ 0,24²/12 = 0,0048 mm. Latihan: untuk R = 3 mm dan target yang sama, berapa batas s? (Jawaban: s di bawah √0,12 ≈ 0,346 mm.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini menetapkan pendekatan geometris untuk scallop dan tidak menjamin tingkat kekasaran atau hasil poles tertentu tanpa uji proses.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti pembersihan sudut pada subbab C dan memberi masukan bagi estimasi waktu pada subbab E.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis ialah memakai h = s²/(8R) dengan satuan s dalam mm dan R dalam m sehingga hasil scallop salah dengan faktor skala.</p>
  </details>
  <details>
  <summary><h3>E. Estimasi waktu mesin dan pengurangan kerja gerinda manual</h3></summary>
  <p><strong>Catatan:</strong> Uraian menghitung waktu lintasan secara terpisah dan membandingkan beban gerinda manual sebelum dan sesudah strategi finishing CAM.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung waktu pemotongan dari panjang lintasan dan laju pemakanan serta menyatakan pengurangan waktu gerinda dalam persen.</p>
  <h4>Poin bahasan</h4><p>Perkiraan waktu pemotongan dasar diperoleh dari panjang lintasan dibagi laju pemakanan, lalu waktu pergantian pahat dan gerak nonpotong ditambahkan sesuai kondisi mesin. Permukaan dengan scallop dan sisa sudut yang terkendali dapat mengurangi gerinda manual, tetapi besar pengurangannya harus didasarkan pada catatan waktu kerja aktual (Groover, 2020, Ch. 23).</p>
  <h4>Definisi &amp; notasi</h4><p>t adalah waktu pemotongan dalam menit, L panjang lintasan dalam mm, F laju pemakanan dalam mm/min, dan pengurangan waktu adalah persentase waktu gerinda yang berkurang terhadap kondisi awal.</p>
  <h4>Rumus &amp; prosedur</h4><p>t_potong = L/F dan pengurangan = 100 × (t_awal − t_akhir)/t_awal persen. Langkah 1: hitung waktu lintasan tiap operasi dengan L/F lalu jumlahkan serta tambahkan waktu nonpotong. Langkah 2: masukkan waktu gerinda awal dan akhir ke persamaan persentase.</p>
  <h4>Contoh &amp; latihan</h4><p>Lintasan finishing 24.000 mm pada F = 1.000 mm/min memerlukan 24 menit; bila gerinda manual turun dari 90 menit menjadi 20 menit, pengurangannya = 100 × (90 − 20)/90 = 77,8%. Latihan: berapa pengurangan bila waktu gerinda turun dari 60 menjadi 15 menit? (Jawaban: 75%.)</p>
  <h4>Batas Cakupan</h4><p>Estimasi ini mencakup waktu lintasan dan perbandingan kerja gerinda, bukan penjadwalan produksi atau penentuan parameter khusus mesin 5-sumbu pada Buku 80.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menutup Bab 15 dengan menggabungkan keputusan lintasan dari subbab A sampai D menjadi perkiraan beban proses.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan nyata ialah menyamakan waktu pemotongan L/F dengan waktu siklus total tanpa memasukkan pergantian pahat, gerak nonpotong, dan pemeriksaan benda kerja.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Troubleshooting Masalah Umum Pemrograman CAM</h2></summary>
<p><strong>Catatan:</strong> Bab ini membatasi troubleshooting pada diagnosis dan koreksi lima masalah umum pemrograman CAM, tanpa membahas pengoperasian mesin secara menyeluruh.</p>
  <details>
  <summary><h3>A. Mengatasi permukaan faceted akibat toleransi ekspor STL/CAM kasar</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada hubungan antara toleransi chordal STL, ukuran segitiga, dan jejak faceted pada permukaan hasil pemesinan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung sudut facet maksimum dari toleransi chordal yang ditetapkan dan memilih nilai ekspor yang sesuai dengan batas galat permukaan.</p>
  <h4>Poin bahasan</h4><p>Untuk busur berjari-jari R, galat chordal e = R[1 − cos(θ/2)], dengan θ sudut pusat maksimum tiap facet. Perkecil e atau naikkan resolusi tessellation, lalu verifikasi toleransi CAM agar tidak lebih kasar daripada toleransi geometri yang diperlukan (Smid, 2007, Ch. 3).</p>
  <h4>Definisi &amp; notasi</h4><p>R adalah jari-jari busur (mm), e adalah galat chordal maksimum (mm), dan θ adalah sudut pusat facet (derajat atau radian sesuai kalkulator).</p>
  <h4>Rumus &amp; prosedur</h4><p>θ = 2 arccos(1 − e/R). Langkah 1: samakan satuan R dan e, lalu hitung e/R; Langkah 2: hitung θ dan tetapkan resolusi ekspor yang tidak melebihi sudut tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk R = 20 mm dan e = 0,05 mm, θ = 2 arccos(0,9975) ≈ 8,11°. Jawaban: sudut pusat tiap facet maksimum sekitar 8,11°; latihan: hitung θ untuk R = 10 mm dan e = 0,02 mm (Jawaban: sekitar 7,25°).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan berhenti pada tessellation dan toleransi geometri, sedangkan strategi lintasan multi-sumbu dirujuk ke Buku 80 pemesinan 5-sumbu.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menjadi dasar pemeriksaan kualitas permukaan sebelum subbab B tentang bekas dwell dan garis sambungan finishing 3D.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan toleransi chordal STL tanpa memeriksa hasil tessellation dapat mempertahankan facet yang terlihat pada permukaan lengkung.</p>
  </details>
  <details>
  <summary><h3>B. Mencegah bekas dwell atau garis sambungan saat finishing 3D</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pengurangan bekas berhenti dan sambungan lintasan melalui pengaturan transisi, arah pemotongan, dan stepover finishing.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memperkirakan tinggi scallop dari stepover dan menentukan perubahan lintasan yang mengurangi bekas sambungan tanpa melampaui batas kekasaran yang ditetapkan.</p>
  <h4>Poin bahasan</h4><p>Untuk pahat bola berjari-jari r dan stepover s pada bidang lokal datar, tinggi scallop teoritis h = r − √[r² − (s/2)²]. Gunakan lintasan kontinu, hindari berhenti saat pahat menyentuh permukaan, dan tempatkan titik masuk atau sambungan di area yang tidak kritis (Smid, 2007, Ch. 7).</p>
  <h4>Definisi &amp; notasi</h4><p>r adalah radius bola pahat (mm), s adalah jarak antarjalur atau stepover (mm), dan h adalah tinggi scallop teoritis (mm).</p>
  <h4>Rumus &amp; prosedur</h4><p>h = r − √[r² − (s/2)²]. Langkah 1: masukkan radius pahat dan stepover dalam satuan yang sama; Langkah 2: bandingkan h hasil hitung dengan batas tinggi scallop yang disyaratkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk pahat bola r = 3 mm dan stepover s = 0,6 mm, h = 3 − √(9 − 0,09) ≈ 0,0151 mm. Jawaban: tinggi scallop teoritis sekitar 0,0151 mm; latihan: hitung h untuk r = 2 mm dan s = 0,4 mm (Jawaban: sekitar 0,0101 mm).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan mencakup finishing 3D tiga-sumbu dan tidak merinci orientasi pahat kompleks yang dibahas dalam Buku 80 pemesinan 5-sumbu.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti A tentang kualitas geometri model dan mendahului C tentang getaran akibat stick-out pahat.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan dwell di titik akhir lintasan saat pahat masih berkontak dengan benda kerja dapat meninggalkan cekungan lokal yang tidak hilang dengan memperkecil stepover saja.</p>
  </details>
  <details>
  <summary><h3>C. Menghindari getaran chatter akibat stick-out terlalu panjang</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pemeriksaan rasio panjang julur terhadap diameter pahat serta pengurangan kelenturan sistem pahat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung rasio stick-out terhadap diameter dan membandingkan perubahan rasio sebelum dan sesudah koreksi setup.</p>
  <h4>Poin bahasan</h4><p>Rasio julur λ = L/D merupakan pemeriksaan geometris sederhana, dengan L panjang pahat yang menjulur dari pemegang dan D diameter pahat. Kurangi L bila memungkinkan, gunakan pemegang yang kaku, lalu validasi parameter potong melalui prosedur mesin karena rasio ini bukan batas kestabilan universal (Oberg et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>L adalah panjang julur pahat (mm), D adalah diameter nominal pahat (mm), dan λ = L/D adalah rasio tak berdimensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>λ = L/D. Langkah 1: ukur L dari bidang tumpu pemegang ke ujung pahat dan catat D; Langkah 2: hitung λ sebelum dan sesudah mengurangi julur, lalu uji potong dengan parameter aman yang disetujui.</p>
  <h4>Contoh &amp; latihan</h4><p>Pahat berdiameter D = 10 mm dengan julur L = 50 mm memiliki λ = 50/10 = 5; jika julur dikurangi menjadi 35 mm, λ = 35/10 = 3,5. Jawaban: rasio turun dari 5 menjadi 3,5; latihan: hitung λ untuk L = 42 mm dan D = 12 mm (Jawaban: 3,5).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas kekakuan geometris pahat dan tidak menetapkan batas putaran atau kedalaman potong universal untuk semua mesin.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti B tentang kestabilan finishing dan mendahului D tentang ukuran berkas program serta transfer DNC.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan panjang julur aktual ketika memilih pahat dapat membuat program yang aman pada simulasi tetap bergetar saat pemotongan.</p>
  </details>
  <details>
  <summary><h3>D. Koreksi alarm ukuran file terlalu besar atau buffering DNC</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pemisahan diagnosis berkas program yang melampaui batas kontroler dari gangguan laju transfer dan kapasitas buffer DNC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung estimasi waktu transfer berkas dan mengenali apakah alarm berasal dari ukuran berkas atau laju komunikasi.</p>
  <h4>Poin bahasan</h4><p>Untuk transfer serial, estimasi waktu t = 10B/v bila setiap karakter dikirim sebagai 10 bit, dengan B jumlah byte dan v laju bit per detik. Periksa batas ukuran program kontroler, format komunikasi, dan aliran buffer sebelum menghapus blok atau mengubah parameter transfer (Smid, 2007, Ch. 10).</p>
  <h4>Definisi &amp; notasi</h4><p>t adalah waktu transfer (s), B adalah ukuran berkas (byte), dan v adalah laju komunikasi (bit/s); asumsi 10 bit per karakter mencakup bit mulai, data, dan bit henti.</p>
  <h4>Rumus &amp; prosedur</h4><p>t = 10B/v. Langkah 1: ubah ukuran berkas menjadi byte dan catat laju bit aktual; Langkah 2: hitung waktu ideal lalu bandingkan dengan waktu nyata serta spesifikasi buffer kontroler.</p>
  <h4>Contoh &amp; latihan</h4><p>Berkas 12 MB dengan 1 MB = 1.000.000 byte pada 115.200 bit/s memerlukan t = 10 × 12.000.000/115.200 ≈ 1.041,7 s = 17,36 menit secara ideal. Jawaban: estimasi transfer sekitar 17,36 menit; latihan: hitung waktu ideal untuk 6 MB pada 115.200 bit/s (Jawaban: sekitar 8,68 menit).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas diagnosis komunikasi dan batas berkas, sedangkan penyusunan blok G-code manual secara rinci dirujuk ke Buku 78 pemrograman G-code manual.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti C tentang kestabilan pemotongan dan mendahului E tentang pemilihan WCS pada setup ganda.</p>
  <h4>Kesalahan umum</h4><p>Menganggap alarm buffer sebagai bukti berkas terlalu besar dapat mendorong pemotongan program yang sebenarnya masih berada dalam batas ukuran kontroler.</p>
  </details>
  <details>
  <summary><h3>E. Mencegah kesalahan urutan setup WCS ganda G54 dan G55</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pemilihan sistem koordinat kerja yang benar untuk setiap setup dan pemeriksaan konsistensi offset sebelum siklus dijalankan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung selisih posisi mesin akibat pemilihan G54 atau G55 yang keliru dan memverifikasi offset aktif terhadap setup fisik.</p>
  <h4>Poin bahasan</h4><p>Pada konfigurasi umum, posisi mesin terkait sumbu ditentukan oleh koordinat program ditambah offset WCS yang aktif, dengan tanda dan konvensi yang harus diverifikasi pada kontroler. Tetapkan satu WCS untuk setiap setup, cocokkan nilai offset dengan datum fisik, lalu pastikan kode pemanggil G54 atau G55 sesuai urutan operasi (Smid, 2007, Ch. 5).</p>
  <h4>Definisi &amp; notasi</h4><p>WCS adalah sistem koordinat kerja; G54 dan G55 adalah pemilih offset kerja; Xp adalah koordinat program (mm), O adalah offset kerja (mm), dan Xm adalah posisi mesin hasil pemetaan (mm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Xm = Xp + O. Langkah 1: catat koordinat program dan offset sumbu pada WCS yang dipanggil; Langkah 2: hitung posisi mesin dan bandingkan dengan posisi datum setup yang telah diukur.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk koordinat program Zp = 5 mm, offset G54 sebesar 120 mm menghasilkan Zm = 125 mm, sedangkan offset G55 sebesar 145 mm menghasilkan Zm = 150 mm. Jawaban: WCS yang tertukar menggeser posisi hasil pemetaan sebesar 25 mm; latihan: hitung Zm untuk Zp = 8 mm dan offset G55 = 132 mm (Jawaban: 140 mm).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas pemilihan offset WCS pada setup konvensional dan tidak menguraikan transformasi koordinat atau kinematika mesin 5-sumbu dalam Buku 80 pemesinan 5-sumbu.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti D tentang aliran program dan menutup rangkaian troubleshooting Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Memanggil G55 ketika fixture masih diukur sebagai G54 dapat memindahkan lintasan sebesar selisih kedua offset dan berisiko menyebabkan tabrakan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Ringkasan Strategi Toolpath dan Rumus Cepat CAM</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum pemilihan strategi lintasan pahat, rumus perhitungan dasar, dan pemeriksaan praktis dari perencanaan CAM hingga keluaran pascaproses, tanpa menggantikan validasi mesin dan perkakas.</p>
  <details>
  <summary><h3>A. Matriks pemilihan strategi 2,5D dan 3D berdasarkan geometri</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memetakan bentuk fitur, arah akses pahat, dan kebutuhan permukaan ke strategi toolpath yang sesuai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memilih strategi awal untuk sedikitnya empat geometri umum dan menyatakan alasan pemilihannya berdasarkan akses, kedalaman, serta bentuk permukaan.</p>
  <h4>Poin bahasan</h4><p>Kantong berdinding tegak, slot, dan kontur bertingkat umumnya cocok dikerjakan dengan strategi 2,5D jika geometri dapat dipisahkan menurut tingkat Z. Permukaan berkontur bebas dan transisi kompleks memerlukan strategi 3D, dengan akses pahat serta risiko tabrakan tetap diperiksa (Smid, 2007, Ch. 10).</p>
  <h4>Definisi &amp; notasi</h4><p>2,5D berarti gerak bidang XY dengan perubahan kedalaman Z per tingkat; 3D berarti lintasan mengikuti permukaan tiga dimensi; ap adalah kedalaman potong aksial dalam mm; ae adalah lebar potong radial dalam mm.</p>
  <h4>Rumus &amp; prosedur</h4><p>Skor kesesuaian strategi S = 2A + 2G + T, dengan A = 1 bila akses pahat memadai dan 0 bila tidak, G = 1 bila geometri sesuai strategi dan 0 bila tidak, serta T = 1 bila toleransi tercapai dan 0 bila tidak. Langkah 1: beri nilai A, G, dan T untuk tiap strategi kandidat. Langkah 2: hitung S dan pilih skor tertinggi, lalu verifikasi simulasi serta batas mesin.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: kantong persegi berdinding tegak dengan dasar datar, akses pahat tegak lurus memadai, dan toleransi tercapai. Untuk pocket 2,5D, A = 1, G = 1, T = 1 sehingga S = 5; strategi 3D tidak diperlukan untuk bentuk ini. Latihan: pilih strategi awal untuk permukaan cetakan berkontur bebas. (Jawaban: strategi 3D, setelah pemeriksaan akses dan tabrakan.)</p>
  <h4>Batas Cakupan</h4><p>Pemilihan ini membahas strategi lintasan, bukan sintaks gerak rinci yang menjadi cakupan Buku 78 pemrograman G-code manual atau pembagian gerak simultan pada Buku 80 pemesinan 5-sumbu.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menjadi dasar bagi Subbab B yang menghitung parameter lintasan dan Subbab C yang memeriksa kesiapan pemrosesan.</p>
  <h4>Kesalahan umum</h4><p>Memilih pocket 2,5D untuk permukaan berkontur bebas tanpa memeriksa apakah geometri dapat direpresentasikan sebagai tingkat Z dapat meninggalkan material atau menghasilkan permukaan bertingkat.</p>
  </details>
  <details>
  <summary><h3>B. Kumpulan rumus chip thinning, scallop height, dan MRR</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menyajikan persamaan praktis untuk memperkirakan tebal geram, tinggi scallop, dan laju pembuangan material.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung faktor chip thinning, tinggi scallop, dan MRR dari parameter pemotongan yang diberikan serta mencantumkan satuan hasilnya.</p>
  <h4>Poin bahasan</h4><p>Untuk pemotongan radial ringan, penipisan geram dapat membuat tebal geram aktual lebih kecil daripada fz yang diprogram sehingga laju pemakanan perlu dievaluasi terhadap batas pahat. Tinggi scallop pada lintasan ball-end bergantung pada jari-jari efektif dan jarak antarlintasan, sedangkan MRR untuk pemotongan persegi panjang dihitung dari ae, ap, dan vf (Oberg et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>D adalah diameter pahat dalam mm; ae adalah lebar potong radial dalam mm; q = ae/D adalah rasio keterlibatan; fz adalah pemakanan per gigi dalam mm/gigi; R adalah jari-jari efektif dalam mm; s adalah jarak antarlintasan dalam mm; h adalah tinggi scallop dalam mm; ap adalah kedalaman aksial dalam mm; vf adalah laju pemakanan dalam mm/menit; MRR adalah laju pembuangan material dalam mm³/menit.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk q di bawah 0,5, faktor penipisan F = 1/[2√(q(1−q))] dan pemakanan terkoreksi per gigi fz,k = F·fz; tinggi scallop ball-end h = R − √(R² − (s/2)²); MRR = ae·ap·vf. Langkah 1: samakan satuan panjang dan hitung q, F, serta h dari geometri lintasan. Langkah 2: kalikan ae, ap, dan vf untuk memperoleh MRR dalam mm³/menit, lalu bandingkan pemakanan terkoreksi dengan rekomendasi pahat.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: D = 10 mm, ae = 1 mm, fz = 0,06 mm/gigi, R = 5 mm, s = 2 mm, ap = 2 mm, dan vf = 600 mm/menit. q = 0,1, F = 1,667, fz,k = 0,100 mm/gigi, h = 5 − √24 = 0,101 mm, dan MRR = 1.200 mm³/menit. Latihan: hitung MRR bila vf dinaikkan menjadi 750 mm/menit dengan ae dan ap tetap. (Jawaban: 1.500 mm³/menit.)</p>
  <h4>Batas Cakupan</h4><p>Rumus scallop ini memakai pendekatan geometri ball-end dan rumus MRR menganggap penampang potong konstan, sehingga keduanya tidak menggantikan simulasi geometri aktual.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menerapkan pilihan strategi dari Subbab A dan menyediakan angka yang diperiksa dalam daftar Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan faktor penipisan pada q ≥ 0,5 atau menyamakan fz,k hasil koreksi dengan pemakanan yang pasti aman tanpa memeriksa rekomendasi pahat dapat menghasilkan parameter yang keliru.</p>
  </details>
  <details>
  <summary><h3>C. Daftar periksa pra-post-processing 10 poin wajib</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menetapkan sepuluh pemeriksaan untuk mengurangi kesalahan data, lintasan, dan keluaran program NC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menandai sepuluh butir pemeriksaan dan memastikan setiap butir kritis telah diverifikasi sebelum berkas NC dikirim ke mesin.</p>
  <h4>Poin bahasan</h4><p>Pemeriksaan pra-pemrosesan mencakup satuan, datum, geometri stok, sistem koordinat, perkakas, parameter potong, batas gerak, serta strategi dan toleransi lintasan. Pemeriksaan pascapemrosesan mencakup pilihan postprocessor, simulasi kode NC, dan kesesuaian keluaran dengan kendali mesin yang dituju (Smid, 2007, Ch. 12).</p>
  <h4>Definisi &amp; notasi</h4><p>Pra-pemrosesan adalah validasi sebelum lintasan dihitung; pascapemrosesan adalah konversi lintasan CAM ke kode NC; NC adalah kendali numerik; datum adalah titik atau sistem acuan benda kerja; postprocessor adalah konfigurasi penerjemah lintasan ke format kendali mesin.</p>
  <h4>Rumus &amp; prosedur</h4><p>Indeks kelengkapan C = n/10 × 100%, dengan n jumlah butir yang lulus. Langkah 1: periksa satuan, datum, stok, sistem koordinat, pahat, parameter potong, batas gerak, strategi, dan toleransi. Langkah 2: pascaproses dengan konfigurasi mesin yang benar, simulasikan kode NC, lalu hitung C; kirim berkas hanya jika 10 butir kritis lulus.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: dari 10 butir, 9 lulus dan simulasi NC menemukan datum kerja yang salah. C = 9/10 × 100% = 90%; berkas tidak boleh dikirim karena satu butir kritis belum lulus. Latihan: berapa C jika seluruh 10 butir lulus? (Jawaban: 100%.)</p>
  <h4>Batas Cakupan</h4><p>Daftar ini mengatur validasi proses CAM dan tidak menggantikan prosedur keselamatan, penguncian energi, atau pemeriksaan operator sesuai manual mesin.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menerima parameter dari Subbab B dan mengantar pemeriksaan pemilihan pahat pada Subbab D.</p>
  <h4>Kesalahan umum</h4><p>Menganggap simulasi lintasan CAM sebagai pengganti simulasi kode hasil postprocessor dapat melewatkan perbedaan gerak atau format yang spesifik pada kendali mesin.</p>
  </details>
  <details>
  <summary><h3>D. Panduan cepat mencocokkan lapisan pahat dengan material</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menghubungkan keluarga lapisan pahat dengan material benda kerja dan kondisi pemotongan yang umum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menyusun pilihan awal lapisan pahat untuk baja, baja tahan karat, besi tuang, dan aluminium dengan mencatat batas validasinya.</p>
  <h4>Poin bahasan</h4><p>Lapisan TiAlN atau AlTiN lazim dipertimbangkan untuk pemotongan baja karena ketahanan panasnya, sedangkan TiN dapat menjadi pilihan umum pada kondisi yang sesuai. Aluminium memerlukan geometri tajam dan lapisan atau permukaan yang menekan kecenderungan material melekat, sehingga nama lapisan saja tidak cukup untuk menentukan umur pahat (Oberg et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>TiN adalah titanium nitrida; TiAlN dan AlTiN adalah lapisan berbasis titanium, aluminium, dan nitrogen; DLC adalah lapisan karbon mirip intan; HSS adalah baja kecepatan tinggi; karbida adalah material pahat keras berbasis karbida tersinter.</p>
  <h4>Rumus &amp; prosedur</h4><p>Indeks kecocokan awal M = 2K + G + P, dengan K = 1 bila lapisan sesuai keluarga material dan 0 bila tidak, G = 1 bila geometri pahat sesuai, dan P = 1 bila parameter berada dalam rekomendasi produsen. Langkah 1: tentukan material benda kerja dan jenis pahat, lalu pilih kandidat lapisan dari tabel produsen. Langkah 2: beri nilai K, G, dan P, kemudian uji kandidat melalui data pemotongan dan validasi proses.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: pahat karbida untuk baja paduan dengan kondisi pemotongan yang masih dalam rentang produsen; kandidat TiAlN dinilai K = 1, geometri sesuai G = 1, dan parameter sesuai P = 1, sehingga M = 4. Untuk aluminium, kandidat tersebut tidak otomatis unggul karena kecenderungan melekat harus dinilai bersama geometri dan rekomendasi pabrikan. Latihan: sebutkan tiga faktor yang perlu dicek sebelum memilih lapisan untuk aluminium. (Jawaban: material pahat, geometri tajam, dan rekomendasi lapisan serta parameter dari produsen.)</p>
  <h4>Batas Cakupan</h4><p>Panduan ini hanya untuk penyaringan awal lapisan dan tidak menetapkan umur pahat atau menggantikan lembar data produsen untuk material serta kondisi potong tertentu.</p>
  <h4>Keterkaitan</h4><p>Subbab ini memakai pemeriksaan kesiapan dari Subbab C dan memberi masukan pemilihan toleransi pada Subbab E.</p>
  <h4>Kesalahan umum</h4><p>Memilih lapisan hanya dari kekerasan nominalnya tanpa mempertimbangkan afinitas material, panas, geometri, dan rekomendasi produsen dapat mempercepat keausan atau penumpukan material.</p>
  </details>
  <details>
  <summary><h3>E. Tabel toleransi chordal standar roughing vs finishing</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membandingkan kisaran toleransi chordal praktis untuk roughing dan finishing serta menjelaskan pengaruhnya terhadap akurasi pendekatan kurva.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memilih toleransi chordal awal sesuai tahap pemesinan dan menghitung perubahan besar galat sagitta untuk geometri tertentu.</p>
  <h4>Poin bahasan</h4><p>Toleransi chordal yang lebih besar mengurangi jumlah segmen pendekatan kurva, tetapi dapat memperbesar penyimpangan bentuk; toleransi lebih kecil meningkatkan kesetiaan lintasan dengan potensi waktu proses lebih panjang. Kisaran roughing 0,05-0,20 mm dan finishing 0,005-0,02 mm dapat dipakai sebagai titik awal praktik, bukan standar universal, dan harus disesuaikan dengan geometri serta persyaratan benda kerja (Smid, 2007, Ch. 10).</p>
  <h4>Definisi &amp; notasi</h4><p>Toleransi chordal e adalah jarak maksimum antara kurva nominal dan segmen lurus pendekatan dalam mm; R adalah jari-jari kurva dalam mm; L adalah panjang chord dalam mm; roughing adalah pemesinan pengasaran dan finishing adalah pemesinan akhir.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk busur lingkaran, e = R − √(R² − (L/2)²), atau L = 2√(2Re − e²). Langkah 1: pilih e sesuai tahap pemesinan dan batas bentuk yang diizinkan. Langkah 2: hitung L untuk jari-jari kurva, lalu masukkan nilai e dan interval titik yang sesuai ke perangkat CAM dan verifikasi hasilnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: kurva berjari-jari R = 20 mm dengan toleransi finishing e = 0,01 mm. L = 2√(2 × 20 × 0,01 − 0,01²) = 1,265 mm, sehingga panjang chord maksimum teoritis sekitar 1,27 mm. Latihan: hitung L untuk roughing dengan R = 20 mm dan e = 0,10 mm. (Jawaban: L = 2√3,99 ≈ 3,996 mm.)</p>
  <h4>Batas Cakupan</h4><p>Kisaran ini adalah panduan awal untuk pendekatan kurva di CAM, bukan toleransi penerimaan produk atau spesifikasi universal bagi mesin dan kendali tertentu.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menutup Bab 17 dengan menghubungkan pilihan pahat dari Subbab D ke akurasi lintasan yang telah diperiksa pada Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan toleransi chordal sepuluh kali lebih besar dari nilai yang dimaksud akan memperbesar penyimpangan bentuk dan dapat menurunkan mutu permukaan finishing.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Transisi Menuju Pemesinan 5-Sumbu dan Turn-Mill (Buku 80)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membatasi pembahasan pada kendala geometri pemesinan 3-sumbu, konsep simulasi dan strategi CAM multi-sumbu, standardisasi templat tim, serta evaluasi materi Buku 79 tanpa mengajarkan prosedur pengoperasian mesin tertentu.</p>
  <details>
  <summary><h3>A. Keterbatasan 3-sumbu pada fitur undercut dan dinding miring</h3></summary>
  <p><strong>Catatan:</strong> Bahas bagaimana arah pendekatan pahat tetap pada mesin 3-sumbu membatasi akses ke undercut dan dinding miring, serta kapan fitur perlu ditinjau ulang untuk proses 5-sumbu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung pergeseran lateral dinding miring dari tinggi dan sudutnya, lalu mengidentifikasi apakah akses pahat 3-sumbu memadai berdasarkan geometri fitur.</p>
  <h4>Poin bahasan</h4><p>Pada pemesinan 3-sumbu, sumbu pahat umumnya tetap sejajar sumbu Z mesin sehingga undercut yang membelakangi arah pendekatan tidak dapat dijangkau tanpa perubahan orientasi benda kerja atau proses. Untuk dinding miring setinggi h dan bersudut α dari vertikal, pergeseran lateral idealnya adalah Δx = h tan α, tetapi kelayakan akhir tetap ditentukan oleh geometri pahat dan ruang bebas. (Groover, 2020, Ch. 23)</p>
  <h4>Definisi &amp; notasi</h4><p>Undercut adalah bagian geometri yang tidak terlihat dari arah pendekatan pahat; h = tinggi dinding (mm), α = sudut dinding dari vertikal (°), dan Δx = pergeseran lateral (mm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Δx = h tan α. Langkah 1: ukur h dan tentukan α dari vertikal pada model CAD. Langkah 2: hitung Δx, lalu periksa akses pahat dan ruang bebas pada model CAM.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk h = 20 mm dan α = 15°, Δx = 20 tan 15° = 5,36 mm, sehingga tepi atas bergeser 5,36 mm dari tepi bawah; jawaban menunjukkan besarnya kemiringan, bukan bukti bahwa pahat dapat menjangkau seluruh bidang. Latihan: hitung Δx untuk h = 30 mm dan α = 10° (Jawaban: 5,29 mm).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan ini menilai akses geometri dan tidak mencakup penulisan program G-code manual sebagaimana ruang lingkup Buku 78.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menjadi dasar geometri bagi subbab B tentang simulasi mesin penuh dan subbab C tentang strategi multi-sumbu.</p>
  <h4>Kesalahan umum</h4><p>Menganggap dinding miring selalu dapat dikerjakan 3-sumbu hanya karena sudutnya kecil, tanpa memeriksa panjang pahat, penjepit, dan arah akses.</p>
  </details>
  <details>
  <summary><h3>B. Peran simulasi mesin penuh (digital twin) pada CAM 5-sumbu</h3></summary>
  <p><strong>Catatan:</strong> Uraikan fungsi model mesin, benda kerja, pahat, pemegang, dan perlengkapan penjepit dalam simulasi gerak 5-sumbu sebelum program dikirim ke mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menyusun daftar komponen model simulasi dan membedakan pemeriksaan tabrakan, batas sumbu, serta verifikasi lintasan dari simulasi pemotongan.</p>
  <h4>Poin bahasan</h4><p>Simulasi mesin penuh menggunakan konfigurasi kinematika dan model komponen mesin untuk memeriksa gerak relatif, batas sumbu, serta potensi tabrakan sepanjang lintasan. Digital twin yang berguna harus konsisten dengan konfigurasi mesin dan perlengkapan aktual, karena model yang tidak lengkap dapat memberi hasil simulasi yang menyesatkan. (Groover, 2020, Ch. 23)</p>
  <h4>Definisi &amp; notasi</h4><p>Digital twin adalah representasi digital terkonfigurasi dari sistem fisik; sumbu linear dinyatakan dalam mm, sumbu rotari dalam °, dan jarak bebas minimum dalam mm.</p>
  <h4>Rumus &amp; prosedur</h4><p>c_min = min(d_i), dengan d_i jarak antara pasangan komponen yang diperiksa pada setiap posisi lintasan. Langkah 1: muat model mesin, pahat, pemegang, benda kerja, dan penjepit dengan konfigurasi yang benar. Langkah 2: jalankan simulasi seluruh lintasan dan catat c_min serta setiap pelanggaran batas sumbu atau tabrakan.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam simulasi, jarak minimum pahat ke penjepit 2,4 mm dan jarak minimum pemegang ke benda kerja 1,1 mm; maka c_min = min(2,4; 1,1) = 1,1 mm, sehingga pasangan pemegang-benda kerja menjadi titik pemeriksaan terdekat dan toleransi aman harus ditentukan sesuai prosedur fasilitas. Latihan: jika jarak pahat-ke-penjepit 0,8 mm dan pemegang-ke-benda kerja 1,5 mm, tentukan c_min (Jawaban: 0,8 mm).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas verifikasi digital pada CAM 5-sumbu Buku 80 dan tidak menetapkan nilai aman universal untuk semua mesin atau perlengkapan.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti subbab A dan menyiapkan konteks verifikasi bagi strategi pada subbab C.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan simulasi dengan model pemegang atau penjepit yang berbeda dari konfigurasi aktual sehingga tabrakan tidak terdeteksi.</p>
  </details>
  <details>
  <summary><h3>C. Pengantar strategi swarf dan multi-axis contour untuk Buku 80</h3></summary>
  <p><strong>Catatan:</strong> Perkenalkan swarf milling dan multi-axis contour sebagai strategi CAM dengan kendali orientasi pahat yang berbeda, berikut kondisi geometri yang perlu diperiksa sebelum pemilihan strategi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membedakan tujuan kedua strategi dan menentukan strategi awal berdasarkan bentuk permukaan serta kesesuaian sisi pahat terhadap dinding.</p>
  <h4>Poin bahasan</h4><p>Swarf milling menggunakan sisi pahat untuk memotong permukaan dinding yang sesuai, sehingga keselarasan bidang pahat dan permukaan menjadi syarat penting. Multi-axis contour mengatur orientasi pahat sepanjang lintasan kontur untuk mengikuti geometri, dan tetap memerlukan pemeriksaan batas sumbu serta potensi tabrakan. (Smid, 2007, Ch. 15)</p>
  <h4>Definisi &amp; notasi</h4><p>Swarf milling adalah pemotongan dengan sisi pahat; multi-axis contour adalah lintasan kontur dengan orientasi pahat yang berubah; β = sudut antara bidang sisi pahat dan bidang dinding (°).</p>
  <h4>Rumus &amp; prosedur</h4><p>e = L sin β, dengan e = penyimpangan geometris ideal (mm) pada panjang kontak L (mm). Langkah 1: tentukan L dan β dari geometri serta orientasi pahat yang direncanakan. Langkah 2: hitung e dan evaluasi apakah strategi swarf memenuhi kebutuhan geometri, lalu verifikasi seluruh gerak dalam simulasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk L = 40 mm dan β = 2°, e = 40 sin 2° = 1,40 mm; penyimpangan ideal ini menunjukkan bahwa orientasi 2° tidak sejajar sempurna dan perlu dinilai terhadap toleransi fitur. Latihan: hitung e untuk L = 25 mm dan β = 1° (Jawaban: 0,44 mm).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini hanya memperkenalkan pemilihan strategi CAM 5-sumbu Buku 80 dan tidak memuat parameter potong atau prosedur pascapemrosesan khusus mesin.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti subbab B tentang verifikasi simulasi dan mendahului subbab D tentang standardisasi templat CAM.</p>
  <h4>Kesalahan umum</h4><p>Memilih swarf milling hanya berdasarkan bentuk dinding tanpa memeriksa keselarasan sisi pahat, batas orientasi, dan akses pemegang.</p>
  </details>
  <details>
  <summary><h3>D. Menyusun standar pustaka template CAM tim manufaktur</h3></summary>
  <p><strong>Catatan:</strong> Bahas struktur pustaka templat CAM yang terkendali, termasuk identitas proses, prasyarat mesin, versi, parameter yang disetujui, dan rekam perubahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menyusun templat yang memiliki pemilik, revisi, ruang lingkup penggunaan, dan daftar pemeriksaan sebelum dipakai ulang oleh anggota tim.</p>
  <h4>Poin bahasan</h4><p>Templat CAM yang dapat digunakan ulang perlu memisahkan nilai tetap yang telah disahkan dari nilai yang harus diisi berdasarkan benda kerja, pahat, dan konfigurasi mesin. Pengendalian revisi serta catatan validasi membantu mencegah pemakaian templat yang tidak cocok dengan mesin atau kondisi proses aktual. (Oberg et al., 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>Templat CAM adalah berkas dasar berparameter untuk menyusun operasi; revisi adalah identitas perubahan terkendali, dan validasi adalah pencatatan hasil pemeriksaan terhadap kriteria yang ditetapkan tim.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kelengkapan templat (%) = 100 × n_lengkap / n_wajib. Langkah 1: tetapkan daftar n_wajib, seperti identitas mesin, keluarga pahat, satuan, versi, dan status validasi. Langkah 2: hitung n_lengkap dan tahan rilis jika satu atau lebih butir wajib belum terpenuhi.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari 12 butir wajib, 10 telah lengkap, sehingga kelengkapan = 100 × 10/12 = 83,3%; templat belum memenuhi syarat rilis bila seluruh butir wajib diwajibkan. Latihan: 15 dari 15 butir lengkap menghasilkan berapa persen (Jawaban: 100%).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini mengatur tata kelola pustaka CAM tim dan tidak mengajarkan pemrograman G-code manual yang menjadi lingkup Buku 78.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti subbab C dan menyediakan kerangka dokumentasi untuk evaluasi pada subbab E.</p>
  <h4>Kesalahan umum</h4><p>Mengubah parameter templat bersama tanpa menaikkan revisi dan tanpa mencatat mesin atau kondisi tempat perubahan divalidasi.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi penguasaan 18 bab Buku 79</h3></summary>
  <p><strong>Catatan:</strong> Rancang evaluasi kumulatif yang memeriksa pemahaman alur dari gambar CAD hingga lintasan pahat, dengan keterkaitan yang jelas terhadap materi Buku 79.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung nilai berbobot dari 18 hasil evaluasi bab dan mengidentifikasi bab yang perlu dipelajari ulang menggunakan ambang yang ditetapkan.</p>
  <h4>Poin bahasan</h4><p>Evaluasi kumulatif sebaiknya menguji kemampuan membaca geometri, memilih proses, menalar lintasan, dan memeriksa hasil, bukan sekadar mengingat istilah. Bobot dan ambang kelulusan perlu diumumkan sebelum penilaian agar hasil antarbagian dapat dibandingkan secara konsisten. (Groover, 2020, Ch. 23)</p>
  <h4>Definisi &amp; notasi</h4><p>s_i = nilai bab ke-i pada skala 0 sampai 100, w_i = bobot bab ke-i dalam persen, dan N = nilai akhir berbobot pada skala 0 sampai 100.</p>
  <h4>Rumus &amp; prosedur</h4><p>N = Σ(w_i s_i)/100, dengan Σw_i = 100%. Langkah 1: tetapkan bobot untuk 18 bab dan kumpulkan nilai tiap bab pada skala yang sama. Langkah 2: hitung N dan tandai bab dengan nilai di bawah ambang remediasi yang diumumkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika tiga kelompok materi memiliki bobot 30%, 40%, dan 30% dengan nilai 80, 70, dan 90, maka N = (30×80 + 40×70 + 30×90)/100 = 79; pada evaluasi 18 bab, prinsip yang sama diterapkan pada seluruh nilai dan bobot. Latihan: hitung nilai berbobot 50%×60 dan 50%×80 (Jawaban: 70).</p>
  <h4>Batas Cakupan</h4><p>Evaluasi ini mengukur penguasaan 18 bab Buku 79 sebagai prasyarat pembelajaran Buku 80, bukan sertifikasi kompetensi operator atau validasi program mesin.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menutup Bab 18 dengan menghubungkan prasyarat Buku 79 ke materi 5-sumbu Buku 80.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan nilai bab tanpa menerapkan bobot yang telah ditetapkan atau membandingkan skor dengan skala penilaian yang berbeda.</p>
  </details>
</details>

<h2>Daftar Pustaka</h2><ul>
<li>Smid, P. (2007). CNC Programming Handbook (3rd ed.). Industrial Press. ISBN 978-0-8311-3347-4.</li>
<li>Groover, M. P. (2020). Fundamentals of Modern Manufacturing: Materials, Processes, and Systems (7th ed.). John Wiley &amp; Sons. ISBN 978-1-119-72201-4.</li>
<li>Kalpakjian, S., &amp; Schmid, S. R. (2023). Manufacturing Engineering and Technology (8th ed., SI Units). Pearson. ISBN 978-1-292-42224-4.</li>
<li>Oberg, E., Jones, F. D., Horton, H. L., Ryffel, H. H., &amp; McCauley, C. J. (2020). Machinery&#x27;s Handbook (31st ed.). Industrial Press. ISBN 978-0-8311-3931-5.</li>
</ul>