<h1>Perakitan Digital: Mates, Interferensi, dan BOM dari Model 3D</h1>

<h2>Daftar Bab Buku 22</h2>
<p><strong>Batas Cakupan:</strong> Buku ini membahas perakitan digital berbasis model 3D, meliputi strategi perakitan <em>bottom-up</em> dan <em>top-down</em>, penerapan <em>mates</em> atau <em>constraints</em> geometris (konsentris, koinsiden, jarak, sudut, paralel, tangen), analisis derajat kebebasan (<em>degrees of freedom</em>) sisa komponen, deteksi interferensi statis dan tabrakan (<em>collision</em>) bergerak, pembuatan tampak ledakan (<em>exploded view</em>) beserta garis jejak pasang, konfigurasi desain varian rakitan, penyusunan daftar komponen (<em>Bill of Materials</em> / BOM) otomatis langsung dari model 3D, pembuatan gambar rakitan 2D beserta balon nomor item menurut ISO 6433 dan ISO 7573, pemanfaatan pustaka komponen baku (<em>standard library</em>), pemeriksaan ruang bebas gerak (<em>clearance</em>), penanganan <em>over-constrained mates</em>, pemeriksaan massa total dan pusat gravitasi rakitan, penyederhanaan rakitan besar, serta pengemasan berkas rakitan portabel. Buku ini TIDAK membahas pemodelan part tunggal parametrik 3D (milik Buku 21), analisis elemen hingga FEA/struktur (milik Buku 23), manajemen data produk PDM/PLM tingkat organisasi (milik Buku 24), maupun simulasi kinematika dan dinamika mekanisme lanjutan (milik Buku 58).</p>
<details>
<summary><h2>Bab 1: Strategi Perakitan Bottom-Up dan Top-Down pada Model 3D</h2></summary>
<p><strong>Catatan:</strong> Bab ini meletakkan fondasi arsitektur perakitan digital 3D dengan membandingkan metode bottom-up, top-down, komponen dasar terkunci (grounded/fixed), dan kerangka induk (master layout) sebelum penerapan mates di Bab 2.</p>
<details>
<summary><h3>A. Prinsip Perakitan Bottom-Up dari Komponen Mandiri</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membahas penyusunan rakitan dari berkas part yang selesai dimodelkan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyusun rakitan bottom-up dari berkas part 3D mandiri dan memverifikasi koordinat globalnya.</p>
<h4>Poin bahasan</h4><p>Hierarki file assembly (.SLDASM, .IAM, .FCStd); penyisipan komponen pertama di titik asal (0, 0, 0); pemisahan berkas part dan rakitan; pembaruan parametrik satu arah dari part ke rakitan.</p>
<h4>Definisi &amp; notasi</h4><p>Rakitan bottom-up menyusun komponen dari berkas part terpisah; P_i menyatakan komponen ke-i dalam pohon rakitan, sedangkan T_i adalah matriks transformasi posisi 4x4 terhadap titik asal rakitan O(0,0,0).</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) Buat dokumen rakitan dengan unit metrik SI (mm, kg, s); (2) Sisipkan komponen dasar P_1 di titik asal global (0, 0, 0), dengan sumbu X, Y, Z part berimpit dengan sumbu rakitan; (3) Sisipkan komponen sekunder P_2 hingga P_n; (4) Simpan berkas rakitan dan part dalam folder kerja yang sama.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Braket baja 120 x 80 x 15 mm disisipkan sebagai P_1 pada koordinat (0, 0, 0), lalu dua bantalan flens pada posisi awal (+80, 0, 20) mm sebelum diikat mates. Latihan: Susun rakitan bottom-up 3 part (pelat dasar, poros, ring penahan) dan verifikasi perubahan diameter lubang di file part memperbarui rakitan.</p>
<h4>Batas Cakupan</h4><p>Hanya membahas strategi bottom-up pada satu rakitan; pemodelan fitur sketsa part tunggal dibahas pada Buku 21.</p>
<h4>Keterkaitan</h4><p>Menjadi titik awal buku, dilanjutkan prinsip top-down pada Subbab B.</p>
<h4>Kesalahan umum</h4><p>Meletakkan komponen pertama dengan klik layar sembarang dapat menggeser pusat massa rakitan jauh dari titik asal (0, 0, 0).</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); Autodesk (2026).</p>
</details>
<details>
<summary><h3>B. Prinsip Perakitan Top-Down dengan Master Sketch dan In-Context</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membahas perancangan komponen baru di lingkungan rakitan dengan referensi induk.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu merancang komponen in-context memakai master sketch atau master skeleton agar perubahan dimensi utama menyebar otomatis.</p>
<h4>Poin bahasan</h4><p>Definisi skeleton/layout sketch pada level rakitan; proyeksi geometri antar-komponen (Convert Entities / Project Geometry); referensi eksternal (external references); pengendalian arah ketergantungan agar tidak melingkar.</p>
<h4>Definisi &amp; notasi</h4><p>Perakitan top-down menurunkan geometri komponen dari kerangka induk (master layout L_0) atau referensi komponen tetangga dalam rakitan; R_ext menyatakan tautan referensi eksternal antar-komponen.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) Buat sketsa tata letak L_0 pada bidang utama rakitan dengan dimensi kunci, misalnya jarak sumbu poros L = 150 mm; (2) Buat komponen virtual atau part baru dalam konteks rakitan; (3) Proyeksikan garis dan titik pusat L_0 ke sketsa part; (4) Batasi arah ketergantungan satu arah, dari L_0 ke part anak.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Jarak dua poros pada L_0 ditetapkan 140 mm, lalu pelat rumah roda gigi dibuat in-context mengikuti kedua titik pusat. Saat L_0 diubah menjadi 160 mm, jarak lubang pelat otomatis menjadi 160 mm. Latihan: Buat master sketch persegi 100 x 60 mm untuk 4 posisi baut, turunkan pelat atas dan bawah, lalu ubah panjang menjadi 120 mm.</p>
<h4>Batas Cakupan</h4><p>Membatasi referensi eksternal pada satu tingkat rakitan aktif; tata kelola check-in/check-out lintas tim dibahas di Buku 24.</p>
<h4>Keterkaitan</h4><p>Melengkapi pendekatan Subbab A dengan arah berlawanan dan menjadi dasar pemilihan metode hibrid pada Subbab C.</p>
<h4>Kesalahan umum</h4><p>Kesalahan umum adalah membuat referensi silang dua arah antara Part A dan Part B (circular reference), sehingga regenerasi model gagal.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); Autodesk (2026).</p>
</details>
<details>
<summary><h3>C. Pemilihan Komponen Dasar Terkunci (Grounded atau Fixed) dan Orientasi Awal</h3></summary>
<p><strong>Catatan:</strong> Komponen jangkar tidak boleh bergerak dan menjadi acuan koordinat rakitan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memilih komponen jangkar dan menguncinya sebagai grounded/fixed pada orientasi kerja standar.</p>
<h4>Poin bahasan</h4><p>Status Fixed (SOLIDWORKS), Grounded (Inventor/Fusion), atau Toggle Grounded (FreeCAD Assembly); penyelarasan bidang dasar rakitan (Front, Top, Right) dengan komponen dasar; dampak penguncian pada seluruh DOF rakitan.</p>
<h4>Definisi &amp; notasi</h4><p>Komponen grounded/fixed (P_base) memiliki enam derajat kebebasan (3 translasi, 3 rotasi) terkunci terhadap koordinat global rakitan, sehingga DOF(P_base) = 0.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) Pilih komponen statis dominan, misalnya rangka mesin atau rumah pompa, sebagai P_base; (2) Lepas status Fix sementara jika belum sejajar bidang utama; (3) Ikat tiga bidang utama part dengan bidang rakitan atau gunakan Ground at Origin; (4) Pastikan ikon status (f) atau pin terkunci muncul pada pohon fitur.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada rakitan ragum meja, badan ragum (fixed jaw body) dikunci sebagai P_base, alas sejajar bidang Top dan sumbu ulir sejajar sumbu X. Rahang gerak dan poros ulir dirakit relatif terhadapnya. Latihan: Tentukan P_base pada rakitan engsel pintu (daun rangka tetap vs daun bergerak) dan uji perpindahan komponen.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas pembebanan tumpuan tetap (fixed support) untuk analisis tegangan elemen hingga, yang dibahas di Buku 23.</p>
<h4>Keterkaitan</h4><p>Mengikuti penempatan awal Subbab A dan menjadi prasyarat mendefinisikan mates pada Bab 2.</p>
<h4>Kesalahan umum</h4><p>Membiarkan semua komponen floating tanpa komponen grounded membuat rakitan bergeser saat ditarik kursor.</p>
<p><strong>Sumber:</strong> FreeCAD Documentation (2025); Schilling &amp; Shih (2026).</p>
</details>
<details>
<summary><h3>D. Strategi Hibrid dan Sub-Rakitan (Subassembly) Modular</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membahas pemecahan rakitan kompleks menjadi sub-rakitan fungsional agar pohon fitur terkelola.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu merancang sub-rakitan modular serta membedakan perilaku rigid dan flexible.</p>
<h4>Poin bahasan</h4><p>Pengelompokan komponen menurut modul fungsional; kedalaman sub-rakitan; properti Rigid vs Flexible; dampak struktur sub-rakitan pada BOM terstruktur.</p>
<h4>Definisi &amp; notasi</h4><p>Sub-rakitan (S_k) adalah berkas rakitan dalam rakitan induk. Dalam mode Rigid, komponennya bergerak sebagai satu benda kaku dengan maksimal 6 DOF total; dalam mode Flexible, DOF internal tetap aktif di level induk.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) Kelompokkan komponen yang dirakit terpisah, misalnya bantalan dan poros, dalam file S_1; (2) Uji mates internal di S_1; (3) Sisipkan S_1 ke rakitan induk dan terapkan mates pada antarmuka luar; (4) Aktifkan Flexible hanya jika komponen internal perlu bergerak relatif saat posisi rakitan induk diuji.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Tabung, piston, batang piston, dan seal silinder pneumatik disimpan sebagai sub-rakitan S_1. Dalam rakitan penjepit, mode Flexible memungkinkan langkah piston 40 mm menggerakkan lengan penjepit. Latihan: Ubah properti dari Rigid ke Flexible dan amati gerak lengan.</p>
<h4>Batas Cakupan</h4><p>Mengatur struktur sub-rakitan CAD; kinematika kecepatan dan percepatan mekanisme dibahas pada Buku 58.</p>
<h4>Keterkaitan</h4><p>Mengembangkan struktur Subbab A dan C serta terkait dengan BOM bertingkat pada Bab 7 Subbab B.</p>
<h4>Kesalahan umum</h4><p>Mengaktifkan Flexible pada puluhan sub-rakitan sekaligus membebani solver mates dan memperlambat pembaruan grafis.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); Autodesk (2026).</p>
</details>
<details>
<summary><h3>E. Pengendalian Referensi Eksternal dan Pencegahan Circular Reference</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menjelaskan cara mengunci, memutus sementara, dan memverifikasi referensi top-down agar stabil saat revisi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengaudit referensi eksternal dan mencegah ketergantungan melingkar antar-part.</p>
<h4>Poin bahasan</h4><p>Simbol referensi eksternal (-> dalam pohon fitur); status In-Context, Out-of-Context, Locked, dan Broken; pola DAG (Directed Acyclic Graph) ketergantungan; pembersihan referensi yang tidak perlu.</p>
<h4>Definisi &amp; notasi</h4><p>Circular reference terjadi saat komponen A bergantung pada geometri B, sementara B bergantung langsung atau tidak langsung pada A (A -> B -> A), sehingga solver gagal konvergen.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) Buka dialog External References pada setiap part top-down; (2) Pastikan induk referensi berasal dari master skeleton L_0 atau satu tingkat komponen lebih tinggi; (3) Gunakan Lock References setelah desain stabil untuk mencegah perubahan tak sengaja; (4) Jangan proyeksikan tepi part anak kembali ke part induk.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pelat tutup mengacu pada pola lubang pelat dasar (Base -> Cover). Jika fillet pelat dasar mengacu pada tepi pelat tutup (Cover -> Base), terbentuk siklus A <-> B. Arahkan kedua part pada L_0 (L_0 -> Base dan L_0 -> Cover) untuk mengatasinya. Latihan: Audit referensi eksternal dua part in-context dan kunci tautannya.</p>
<h4>Batas Cakupan</h4><p>Terbatas pada referensi di komputer kerja lokal; alur kerja server PDM dibahas di Buku 24.</p>
<h4>Keterkaitan</h4><p>Menyempurnakan teknik top-down Subbab B dan menyiapkan disiplin penamaan berkas Bab 12.</p>
<h4>Kesalahan umum</h4><p>Memutus (Break) semua referensi eksternal sebelum ukuran kunci disepakati menghilangkan keuntungan parametrik.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); Autodesk (2026).</p>
</details>
<details>
<summary><h3>F. Perbandingan Efisiensi Bottom-Up, Top-Down, dan Hibrid pada Kasus Industri</h3></summary>
<p><strong>Catatan:</strong> Matriks keputusan untuk memilih strategi perakitan proyek teknik mesin.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memilih strategi bottom-up, top-down, atau hibrid berdasarkan jumlah komponen, frekuensi perubahan, dan komponen baku.</p>
<h4>Poin bahasan</h4><p>Kriteria: rasio komponen standar vs kustom, frekuensi revisi dimensi antarmuka, ukuran tim, dan kemudahan reuse.</p>
<h4>Definisi &amp; notasi</h4><p>Skor kesesuaian ditentukan bobot komponen standar w_std dan indeks perubahan antarmuka I_rev. Banyak komponen standar cenderung cocok dengan bottom-up; antarmuka kustom yang sering berubah menuntut top-down atau hibrid.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi: (1) Hitung persentase komponen katalog/baku dari total item; (2) Jika komponen katalog >= 50% (misal baut, bantalan, motor), gunakan bottom-up untuk komponen katalog dan top-down/hibrid untuk rangka serta rumah pengikat; (3) Catat strategi sebelum memberi mates.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Konveyor sabuk memiliki 32 komponen: 20 komponen katalog (bantalan, rol standar, baut, motor) dan 12 pelat rangka las kustom. Persentase katalog = 20 / 32 = 62,5%. Strategi efisien: hibrid. Master sketch L_0 mengendalikan panjang dan lebar rangka (12 pelat), sedangkan 20 komponen katalog dirakit bottom-up. Latihan: Tentukan strategi untuk rakitan katup pengatur 14 komponen dan jelaskan alasannya.</p>
<h4>Batas Cakupan</h4><p>Keputusan terbatas pada pemodelan rakitan 3D; biaya produksi dan pengadaan di luar cakupan buku ini.</p>
<h4>Keterkaitan</h4><p>Merangkum Bab 1 dan mengarahkan ke mates geometris Bab 2 Subbab A.</p>
<h4>Kesalahan umum</h4><p>Top-down murni pada komponen katalog standar dapat mengubah ukurannya saat kerangka induk diedit.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); Autodesk (2026).</p>
</details>
</details>

<details>
<summary><h2>Bab 2: Mate Konsentris, Koinsiden, Jarak, dan Sudut antar Komponen Digital</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas jenis-jenis mates atau constraints geometris dasar yang mengikat posisi relatif antar-komponen di ruang 3D.</p>
<details>
<summary><h3>A. Mate Koinsiden (Coincident) antara Bidang, Sumbu, dan Titik</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menguraikan mate koinsiden untuk menempelkan permukaan datar atau menyatukan elemen geometris.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menerapkan mate koinsiden pada bidang datar, sumbu, dan titik tanpa konflik orientasi.</p>
<h4>Poin bahasan</h4><p>Koinsiden muka-ke-muka (face-to-face) dengan normal berlawanan (anti-aligned) atau searah (aligned); koinsiden bidang tengah (mid-plane); pemilihan referensi stabil.</p>
<h4>Definisi &amp; notasi</h4><p>Mate koinsiden menempatkan dua entitas geometris pada posisi sama. Untuk bidang datar dengan vektor normal n_1 dan n_2, n_1 . n_2 = -1 (berhadapan/mated) atau +1 (searah/flush), dengan jarak tegak lurus d = 0 mm.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) Aktifkan Mate/Constraint; (2) Pilih muka datar komponen A dan B; (3) Periksa arah normal (Flip Mate Alignment jika komponen menembus ke dalam); (4) Konfirmasi untuk mengunci jarak normal d = 0 mm.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pelat penutup setebal 10 mm dipasang di atas rumah kotak 100 x 100 mm. Mate koinsiden muka bawah pelat dan muka atas rumah mengunci 1 DOF translasi Z serta 2 DOF rotasi (X, Y), menyisakan 3 DOF (geser X, geser Y, putar Z). Latihan: Terapkan mate koinsiden pada dua bidang dan cek sisa gerak translasi di bidang kontak.</p>
<h4>Batas Cakupan</h4><p>Hanya membahas koinsiden geometris kaku; kontak tekan atau gesekan permukaan dibahas pada simulasi FEA di Buku 23.</p>
<h4>Keterkaitan</h4><p>Melanjutkan penguncian komponen dasar dari Bab 1 Subbab C dan berpasangan dengan mate konsentris di Subbab B.</p>
<h4>Kesalahan umum</h4><p>Memilih tepi (edge), bukan muka datar (face), mudah bermasalah setelah chamfer atau fillet pada revisi berikutnya.</p>
<p><strong>Sumber:</strong> FreeCAD Documentation (2025); Schilling &amp; Shih (2026).</p>
</details>
<details>
<summary><h3>B. Mate Konsentris (Concentric) pada Poros, Lubang, dan Fitur Silindris</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membahas penyatuan sumbu silinder atau kerucut untuk menyelaraskan poros, pin, baut, dan lubang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memakai mate konsentris pada fitur silindris dan mengendalikan penguncian rotasi aksial (Lock Rotation).</p>
<h4>Poin bahasan</h4><p>Penjajaran dua sumbu silinder atau kerucut; opsi Lock Rotation untuk baut/pin; kombinasi konsentris + koinsiden untuk mengikat penuh komponen silindris.</p>
<h4>Definisi &amp; notasi</h4><p>Mate konsentris menyatukan garis sumbu L_1 dan L_2 dari dua permukaan silindris sehingga jarak radial e = 0 mm dan sumbu sejajar, menyisakan maksimal 2 DOF (1 translasi sepanjang sumbu dan 1 rotasi mengelilinginya).</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) Pilih permukaan silindris luar poros atau baut; (2) Pilih permukaan silindris dalam lubang pasangan; (3) Terapkan mate Concentric/Insert; (4) Centang Lock Rotation jika baut segi enam tidak boleh berputar bebas agar rakitan sepenuhnya terkunci (Fully Defined).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Baut M10 x 30 mm dipasang pada lubang berdiameter 11 mm di flens. Mate konsentris mengunci 4 DOF (geser X, geser Y, miring X, miring Y); koinsiden muka bawah kepala baut dan muka atas flens mengunci translasi Z (sisa 1 DOF putar). Dengan Lock Rotation aktif, sisa DOF = 0. Latihan: Rakit 4 baut pada 4 lubang pola, lalu bandingkan status Fully Defined dengan dan tanpa Lock Rotation.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas kekuatan geser baut atau tegangan tumpu ulir, yang dibahas dalam elemen mesin dan Buku 23.</p>
<h4>Keterkaitan</h4><p>Berpasangan dengan Subbab A dan menjadi dasar pengecekan sisa DOF pada Bab 3 Subbab B.</p>
<h4>Kesalahan umum</h4><p>Kesalahan umum ialah menerapkan mate konsentris ganda pada dua pasang lubang dengan selisih jarak pusat 0,05 mm akibat kesalahan pemodelan part, sehingga terjadi error over-constrained.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); Autodesk (2026).</p>
</details>
<details>
<summary><h3>C. Mate Jarak (Distance) untuk Celah Tetap dan Offset Aksial</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menguraikan mate jarak untuk mengatur celah terukur antar-komponen.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menerapkan mate jarak tetap atau rentang (limit distance) dan mengendalikan arah offset.</p>
<h4>Poin bahasan</h4><p>Pengaturan jarak d > 0 mm antara dua muka sejajar; pembalikan arah (Flip Dimension); Limit Distance (d_min <= d <= d_max) untuk langkah terbatas.</p>
<h4>Definisi &amp; notasi</h4><p>Mate jarak menetapkan jarak tegak lurus d antara dua bidang sejajar atau titik: d = d_target untuk jarak tetap, atau d_min <= d <= d_max untuk mate batas gerak.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) Pilih dua muka datar yang berhadapan atau sejajar; (2) Pilih Distance dan masukkan nilai (misal d = 12,5 mm); (3) Periksa pratinjau agar komponen tidak berbalik sisi; (4) Untuk piston atau penggeser, gunakan Limit Distance dengan batas d_min dan d_max.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Bantalan luncur memiliki celah aksial d = 2,0 mm terhadap bahu poros untuk ring pengaman. Pada penggeser, Limit Distance d_min = 10 mm dan d_max = 60 mm menghasilkan langkah 60 - 10 = 50 mm. Latihan: Ubah offset 2,0 mm menjadi 5,0 mm dan ukur jarak antar-muka dengan Measure.</p>
<h4>Batas Cakupan</h4><p>Membahas jarak geometris statis dan rentang posisi; analisis toleransi tumpukan statistik dibahas pada Bab 10.</p>
<h4>Keterkaitan</h4><p>Melengkapi koinsiden di Subbab A (kasus khusus d = 0) dan mendasari simulasi ruang bebas gerak di Bab 10.</p>
<h4>Kesalahan umum</h4><p>Lupa memeriksa arah dimensi offset saat jarak diperbesar dapat membuat komponen menembus dinding pasangannya.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); Autodesk (2026).</p>
</details>
<details>
<summary><h3>D. Mate Sudut (Angle), Paralel (Parallel), dan Tegak Lurus (Perpendicular)</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membahas pengendalian orientasi sudut antar-komponen pada rakitan non-ortogonal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menentukan orientasi sudut tetap, batas sudut (Limit Angle), kesejajaran, dan ketegaklurusan antar-bidang atau sumbu.</p>
<h4>Poin bahasan</h4><p>Mate Parallel dan Perpendicular mengunci 2 DOF rotasi; mate Angle memakai nilai theta dan sumbu referensi; Limit Angle digunakan untuk engsel dan tuas.</p>
<h4>Definisi &amp; notasi</h4><p>Mate sudut menetapkan sudut dihedral theta antara normal bidang n_1 dan n_2 dengan cos(theta) = (n_1 . n_2) / (|n_1| |n_2|). theta = 0 atau 180 derajat ekuivalen dengan Parallel, sedangkan theta = 90 derajat ekuivalen dengan Perpendicular.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) Pilih dua muka datar atau sumbu pembentuk sudut; (2) Tentukan Angle (atau Parallel/Perpendicular); (3) Jika arah putaran berbalik saat sudut melewati 0 atau 180 derajat, aktifkan referensi sumbu putar atau gunakan Limit Angle (theta_min <= theta <= theta_max).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Lengan penahan dipasang pada theta = 35 derajat terhadap pelat dasar. Untuk pintu engsel kabinet, Limit Angle diatur theta_min = 0 derajat (tertutup) hingga theta_max = 110 derajat (terbuka penuh). Latihan: Terapkan Limit Angle 0 sampai 90 derajat pada dua pelat engsel berporos dan gerakkan dengan kursor.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas torsi buka engsel atau momen gaya akibat sudut, yang dibahas dalam dinamika mekanisme di Buku 58.</p>
<h4>Keterkaitan</h4><p>Melengkapi kendali translasi Subbab C dan berkaitan dengan pengecekan tabrakan bergerak di Bab 4 Subbab C.</p>
<h4>Kesalahan umum</h4><p>Kesalahan umum ialah memberi mate Angle tanpa referensi arah, sehingga perubahan sudut dari 10 derajat ke -10 derajat memutar komponen ke sisi salah (350 derajat).</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); Autodesk (2026).</p>
</details>
<details>
<summary><h3>E. Mate Lanjutan: Width, Symmetric, Tangent, dan Cam/Slot</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membahas mates lanjutan untuk menyederhanakan pemusatan dan kontak kurva dalam ruang 3D.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menerapkan mate Width/Symmetric untuk pemusatan otomatis dan Tangent/Slot untuk kontak permukaan lengkung tanpa rumus jarak manual.</p>
<h4>Poin bahasan</h4><p>Mate Width memusatkan komponen di antara dua muka sejajar tanpa menghitung selisih dimensi; Symmetric bekerja terhadap bidang tengah; Tangent menghubungkan silinder dengan bidang/kurva; Slot memungkinkan pin bergerak dalam alur.</p>
<h4>Definisi &amp; notasi</h4><p>Mate Width menyamakan celah kiri dan kanan: d_kiri = d_kanan = (W_luar - W_dalam) / 2. Komponen tetap di bidang tengah saat lebar W_luar atau W_dalam berubah.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) Untuk memasang pasak atau roda gigi di tengah celah, aktifkan Advanced Mate -&gt; Width; (2) Pilih dua muka pembatas luar sebagai Width Selection dan dua muka sisi komponen sebagai Tab Selection; (3) Untuk roda pengikut (cam follower) pada permukaan lengkung, gunakan mate Tangent antara muka silinder dan kurva kontinu.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Roda gigi tebal 20 mm harus di tengah ruang garpu selebar 28 mm. Mate Width menghasilkan celah simetris (28 - 20) / 2 = 4,0 mm di kedua sisi. Jika tebal roda menjadi 22 mm, celah otomatis (28 - 22) / 2 = 3,0 mm. Latihan: Ganti mate jarak manual 4,0 mm dengan satu mate Width, lalu uji lebar garpu 32 mm.</p>
<h4>Batas Cakupan</h4><p>Hanya membahas mate lanjutan berbasis kontak geometris; simulasi gaya kontak Hertzian pada cam-follower dibahas di Buku 23 dan Buku 58.</p>
<h4>Keterkaitan</h4><p>Mengoptimalkan mates dasar Subbab A–D dan mencegah penumpukan mate berlebih yang dibahas pada Bab 11.</p>
<h4>Kesalahan umum</h4><p>Kesalahan umum ialah memakai mate Distance setengah lebar secara manual (misal 4,0 mm), bukan Width, sehingga revisi tebal komponen membuat posisinya tidak simetris.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); Autodesk (2026).</p>
</details>
</details>

<details>
<summary><h2>Bab 3: Derajat Kebebasan Sisa Komponen dalam Perakitan Digital</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah analisis kinematis dasar terhadap derajat kebebasan (DOF) setiap komponen setelah mates diterapkan.</p>
<details>
<summary><h3>A. Enam Derajat Kebebasan (6 DOF) Benda Kaku di Ruang 3D</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menguraikan tiga translasi dan tiga rotasi komponen bebas sebelum diberi mates.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memetakan 6 DOF komponen bebas pada koordinat lokal dan membaca status di pohon rakitan.</p>
<h4>Poin bahasan</h4><p>Tiga translasi (T_x, T_y, T_z) dan tiga rotasi (R_x, R_y, R_z); tanda (-) Under Defined, tanpa tanda Fully Defined, dan (+) Over Defined di pohon rakitan.</p>
<h4>Definisi &amp; notasi</h4><p>Setiap benda kaku tak terkendala di ruang 3D memiliki N_DOF = 6: tiga perpindahan linier sepanjang sumbu X, Y, Z dan tiga rotasi mengelilinginya.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) Sisipkan komponen uji tanpa mate; (2) Gunakan Move Component / Drag untuk menguji translasi dan Rotate Component untuk rotasi; (3) Amati tanda (-) di depan nama komponen pada pohon rakitan, penanda DOF bebas (Under Defined).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Balok pengunci yang baru dimasukkan memiliki 6 DOF bebas. Mate Coincident antara muka bawah dan alas mengunci 1 translasi dan 2 rotasi, sehingga tersisa 6 - 3 = 3 DOF (geser X, geser Y, putar Z). Latihan: Masukkan pin silinder bebas dan catat keenam geraknya sebelum diberi mate.</p>
<h4>Batas Cakupan</h4><p>Terbatas pada benda kaku (rigid body) dalam CAD; deformasi elastis benda tak kaku dibahas di Buku 23.</p>
<h4>Keterkaitan</h4><p>Menjadi landasan matematis untuk menghitung pengurangan DOF tiap jenis mate pada Subbab B.</p>
<h4>Kesalahan umum</h4><p>Komponen yang tampak diam di layar belum tentu terkunci penuh; periksa tanda (-) di pohon fitur.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); Autodesk (2026).</p>
</details>
<details>
<summary><h3>B. Tabel Reduksi DOF oleh Setiap Jenis Mate</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menghitung sistematis DOF yang dihilangkan mate standar maupun kombinasinya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung sisa DOF setelah kombinasi mate diterapkan dan merancang kombinasi minimal tanpa redundansi.</p>
<h4>Poin bahasan</h4><p>Reduksi DOF: Coincident bidang-ke-bidang (-3 DOF), Concentric (-4 DOF), Distance (-1 atau -3 DOF), Parallel (-2 DOF), dan Coincident titik-ke-titik (-3 DOF); termasuk prinsip eliminasi kendala berulang.</p>
<h4>Definisi &amp; notasi</h4><p>Sisa derajat kebebasan dihitung dengan DOF_sisa = 6 - sum(c_i_independen), dengan c_i_independen jumlah kendala bebas linier dari mate ke-i.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) Mulai dari 6 DOF; (2) Terapkan Concentric poros-lubang untuk mengunci 2 translasi radial dan 2 rotasi tegak lurus sumbu, menyisakan 2 DOF: 1 geser aksial dan 1 putar aksial; (3) Tambahkan Coincident muka bahu poros ke muka hub untuk mengunci 1 translasi aksial, menyisakan 1 DOF putar aksial; (4) Tambahkan Lock Rotation atau mate sudut jika komponen tidak boleh berputar.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Poros engkol dengan 1 Concentric (-4 DOF) dan 1 Coincident muka aksial (-1 DOF independen, sebab 2 rotasi telah dikunci Concentric) memiliki DOF_sisa = 6 - 4 - 1 = 1, yaitu rotasi bebas mengelilingi sumbu poros. Concentric kedua pada bantalan segaris dapat menambah 4 kendala tumpang tindih dengan mate pertama. Latihan: Hitung DOF_sisa balok persegi dengan 1 Coincident muka dan 1 Parallel sisi.</p>
<h4>Batas Cakupan</h4><p>Membahas perhitungan DOF geometris satu pasang komponen; derajat kebebasan rantai mekanisme multi-batang (rumus Kutzbach-Gruebler penuh) dibahas di Buku 58.</p>
<h4>Keterkaitan</h4><p>Mengaplikasikan jenis mates Bab 2 dan membantu mendiagnosis gerak tak terduga di Subbab C.</p>
<h4>Kesalahan umum</h4><p>Menjumlahkan reduksi DOF mentah tanpa menghapus kendala yang telah dikunci mate sebelumnya.</p>
<p><strong>Sumber:</strong> FreeCAD Documentation (2025); Schilling &amp; Shih (2026).</p>
</details>
<details>
<summary><h3>C. Menguji Sisa Gerak Komponen dengan Drag dan Collision-Free Check</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menjelaskan verifikasi interaktif gerak komponen hanya pada sumbu yang diizinkan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu melakukan uji tarik manual (drag test) dan mengenali gerak bebas yang seharusnya terkunci.</p>
<h4>Poin bahasan</h4><p>Uji gerak dengan kursor (Drag Component); Degrees of Freedom Analysis / Show DOF Arrows; bedakan DOF fungsional (disengaja) dari DOF tertinggal (kelalaian).</p>
<h4>Definisi &amp; notasi</h4><p>DOF fungsional (DOF_func) diperlukan mekanisme, misalnya rotasi roda gigi; DOF sisa tak diinginkan (DOF_err) muncul karena mate pengunci kurang.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) Aktifkan Degrees of Freedom atau tarik tiap komponen; (2) Pastikan komponen yang seharusnya diam tidak bergeser saat ditarik ke segala arah; (3) Pastikan komponen hanya berputar atau bergeser pada sumbu fungsional; (4) Tambahkan mate penutup jika ditemukan DOF_err.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Daun pintu pada rakitan engsel memiliki DOF_func = 1, yaitu rotasi pada sumbu pin. Saat ditarik ke arah sumbu Z, daun pintu bergeser 15 mm karena mate Coincident muka aksial belum dipasang. Satu mate Coincident menghilangkan DOF_err. Latihan: Uji rakitan 4 komponen dengan drag test dan temukan satu DOF_err.</p>
<h4>Batas Cakupan</h4><p>Menguji gerak kinematik dasar di lingkungan perakitan; analisis dinamika gaya reaksi dibahas di Buku 58.</p>
<h4>Keterkaitan</h4><p>Menjembatani perhitungan analitis Subbab B dengan penetapan status Fully Defined pada Subbab D.</p>
<h4>Kesalahan umum</h4><p>Menguji drag hanya dari satu sudut kamera membuat pergeseran tegak lurus layar tak terlihat.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); Autodesk (2026).</p>
</details>
<details>
<summary><h3>D. Menentukan Kapan Komponen Harus Fully Defined vs Under Defined Fungsional</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membedakan komponen yang wajib terkunci total dari yang sengaja dibiarkan bergerak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menetapkan kebijakan penguncian DOF bagi komponen statis, pengikat, dan bergerak.</p>
<h4>Poin bahasan</h4><p>Rangka, pelat, bantalan diam, dan baut wajib Fully Defined (dengan Lock Rotation); poros putar, piston, dan engsel menggunakan Under Defined fungsional atau Limit Mate.</p>
<h4>Definisi &amp; notasi</h4><p>Rakitan layak rilis jika setiap komponen statis dan pengikat memiliki DOF_sisa = 0, sedangkan komponen bergerak memiliki DOF_sisa = DOF_func dengan batas rentang terdefinisi.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) Kelompokkan komponen sebagai Statis/Pengikat atau Bergerak; (2) Kunci seluruh Statis/Pengikat hingga tanda (-) hilang; (3) Untuk komponen bergerak, gunakan Limit Distance/Angle atau mate sementara pada posisi netral saat membuat gambar kerja 2D.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Dari 12 komponen rakitan dongkrak ulir, 9 komponen statis dan baut wajib Fully Defined (0 DOF); poros ulir, lengan engkol, dan mur angkat memiliki 1 DOF terkopel. Untuk gambar kerja 2D, posisi angkat dikunci sementara pada ketinggian 150 mm. Latihan: Klasifikasikan 6 komponen mesin bor meja sebagai wajib Fully Defined atau DOF fungsional.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas pengaturan posisi konfigurasi gerak untuk animasi video rendering pemasaran.</p>
<h4>Keterkaitan</h4><p>Menyiapkan rakitan stabil untuk deteksi interferensi di Bab 4 dan gambar kerja di Bab 8.</p>
<h4>Kesalahan umum</h4><p>Membiarkan baut dan ring tak terkunci rotasinya, sehingga ikon (-) memenuhi pohon fitur dan menyamarkan komponen utama yang belum selesai dirakit.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); Autodesk (2026).</p>
</details>
<details>
<summary><h3>E. Membaca dan Memperbaiki Diagnostik Under-Constrained pada Pohon Rakitan</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membahas pelacakan penyebab komponen bertanda (-) di pohon fitur.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mendiagnosis dan menutup DOF tersisa pada komponen under-constrained.</p>
<h4>Poin bahasan</h4><p>Filter pohon fitur berdasarkan status mate; periksa mate per komponen (View Mates); tambahkan mate bidang tengah atau datum plane untuk komponen simetris.</p>
<h4>Definisi &amp; notasi</h4><p>Diagnostik under-constrained memetakan 6 kandidat gerak (T_x, T_y, T_z, R_x, R_y, R_z) terhadap mate aktif untuk menemukan sumbu yang belum terkunci.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) Klik kanan komponen bertanda (-) dan pilih View Mates; (2) Hitung jumlah dan jenis mate; (3) Gunakan Rotate/Move dengan opsi Along Assembly XYZ untuk memeriksa sumbu bebas; (4) Tambahkan mate Coincident/Parallel/Angle bidang tengah untuk menguncinya.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pelat persegi bertanda (-) memiliki Coincident muka bawah (mengunci T_z, R_x, R_y) dan Concentric pada 1 lubang baut (mengunci T_x, T_y). View Mates menunjukkan R_z pada sumbu lubang belum terkunci. Mate Parallel antara tepi pelat dan rangka mengunci R_z dan menghilangkan tanda (-). Latihan: Perbaiki 2 komponen bertanda (-) dengan View Mates.</p>
<h4>Batas Cakupan</h4><p>Membahas kekurangan mate (under-constrained); kelebihan mate (over-constrained) dibahas di Bab 11.</p>
<h4>Keterkaitan</h4><p>Menutup analisis DOF Bab 3 dan menjadi prasyarat rakitan bersih sebelum pengecekan interferensi Bab 4.</p>
<h4>Kesalahan umum</h4><p>Menambahkan mate acak tanpa memeriksa View Mates dapat memicu konflik dengan mate yang ada.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); Autodesk (2026).</p>
</details>
</details>

<details>
<summary><h2>Bab 4: Pengecekan Interferensi dan Tabrakan (Collision) Dua Komponen Bergerak</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas verifikasi tabrakan geometris baik dalam kondisi diam (static interference) maupun saat komponen digerakkan sepanjang lintasan kerjanya (dynamic collision).</p>
<details>
<summary><h3>A. Konsep Volume Interferensi Statis (Static Interference Detection)</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menjelaskan makna matematis dan geometris irisan dua volume padat dalam model 3D.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memahami volume interferensi statis dan membedakan cacat desain dari interferensi disengaja.</p>
<h4>Poin bahasan</h4><p>Irisan Boolean antar-solid; volume tumpang tindih V_int dalam mm^3; daftar pasangan komponen berinterferensi.</p>
<h4>Definisi &amp; notasi</h4><p>Dua komponen padat A dan B mengalami interferensi statis jika volume irisannya V_int = Volume(A intersect B) > 0 mm^3.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) Pastikan semua komponen statis dan terpasang; (2) Jalankan Interference Detection pada rakitan induk; (3) Aktifkan Treat Subassemblies as Components untuk memeriksa antar-modul, atau matikan untuk memeriksa tiap part; (4) Urutkan berdasarkan V_int terbesar.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada rakitan pompa, Interference Detection melaporkan tumpang tindih ujung poros diameter 20 mm dengan dinding belakang rumah pompa sebesar V_int = pi * 10^2 * 3,5 = 1.099,56 mm^3, akibat poros terlalu panjang 3,5 mm. Latihan: Catat tiga pasangan dengan V_int tertinggi.</p>
<h4>Batas Cakupan</h4><p>Hanya mendeteksi tumpang tindih geometri padat CAD; tegangan kontak akibat press-fit dibahas dalam simulasi FEA pada Buku 23.</p>
<h4>Keterkaitan</h4><p>Memerlukan rakitan terikat mates dari Bab 2–3 dan menjadi dasar penyaringan interferensi disengaja pada Subbab B.</p>
<h4>Kesalahan umum</h4><p>Jangan lewatkan pengecekan karena komponen yang saling menembus tersembunyi di dalam rumah tertutup.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); Autodesk (2026).</p>
</details>
<details>
<summary><h3>B. Membedakan Interferensi Cacat Desain vs Interferensi Disengaja (Press-Fit dan Ulir)</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menyaring laporan interferensi agar kesalahan nyata diperbaiki tanpa mengubah komponen standar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan interferensi yang perlu diperbaiki (kesalahan dimensi/posisi) dari yang disengaja (suaian sesak, pegas tertekan, ulir kosmetik).</p>
<h4>Poin bahasan</h4><p>Kelompokkan interferensi Press-fit / interference fit (ISO 286), ulir luar baut dengan lubang tap ulir dalam (cosmetic/modeled thread), dan paking/O-ring terkompresi; gunakan Ignore/Exclude.</p>
<h4>Definisi &amp; notasi</h4><p>Interferensi disengaja memiliki volume irisan kecil yang diprediksi toleransi suaian. Contoh poros dan lubang press-fit berdiameter nominal D dengan kelonggaran negatif delta &lt; 0: V_int = pi * D * L_kontak * (|delta| / 2).</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) Periksa tiap pasangan dan tampilkan volume merah; (2) Verifikasi baut M8 di lubang tap M8 (selisih diameter minor 6,65 mm dan diameter luar 8,0 mm menghasilkan cincin ulir) atau bantalan press-fit H7/p6; (3) Tandai Ignore, lalu perbaiki tabrakan pelat, pin, atau poros yang tak seharusnya bersinggungan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Dari 6 temuan, 4 baut M10 pada lubang berulir M10 (V_int masing-masing ~185 mm^3, disengaja karena representasi ulir CAD), 1 pasak H7/n6 (disengaja), dan 1 tabrakan kepala baut dengan rusuk penguat rumah (V_int = 420 mm^3, cacat wajib diperbaiki). Latihan: Klasifikasikan sebagai Wajib Diperbaiki atau Diabaikan.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas tekanan kontak radial sambungan susut/press-fit, yang dibahas di elemen mesin dan Buku 23.</p>
<h4>Keterkaitan</h4><p>Menindaklanjuti temuan Subbab A dan berlanjut ke pemeriksaan tabrakan saat bergerak di Subbab C.</p>
<h4>Kesalahan umum</h4><p>Menghapus atau mengecilkan diameter baut standar untuk menghilangkan laporan interferensi ulir merusak spesifikasi BOM.</p>
<p><strong>Sumber:</strong> ISO 286-1 (2010); Autodesk (2026); Schilling &amp; Shih (2026).</p>
</details>
<details>
<summary><h3>C. Deteksi Tabrakan Bergerak (Dynamic Collision Detection) saat Komponen Ditarik</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menguraikan pengujian interferensi dinamis pada komponen dengan DOF gerak fungsional.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menjalankan Move Component dengan Collision Detection aktif agar gerak berhenti saat bersentuhan.</p>
<h4>Poin bahasan</h4><p>Mode Collision Detection (Check Collision) vs Physical Dynamics; opsi Stop at Collision dan Highlight Faces; uji langkah penuh tuas, engsel, dan penggeser.</p>
<h4>Definisi &amp; notasi</h4><p>Tabrakan dinamis terjadi jika pada parameter gerak q dalam rentang [q_min, q_max], dua komponen bergerak atau diam memenuhi Volume(A(q) intersect B) > 0 mm^3.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) Aktifkan Move Component; (2) Nyalakan Collision Detection dan centang Stop at Collision serta Sound/Highlight; (3) Pilih komponen penggerak, misalnya tuas atau lengan; (4) Gerakkan perlahan dari posisi awal ke akhir hingga kursor berhenti atau komponen menyala; (5) Catat sudut atau jarak tabrakan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Lengan pengungkit dirancang berayun 0 hingga 60 derajat. Dengan Stop at Collision, lengan berhenti pada 47,5 derajat saat sudut belakangnya menabrak dinding pelindung. Kekurangan sudutnya 12,5 derajat. Latihan: Aktifkan Stop at Collision pada engsel dan tentukan sudut maksimum sebelum dua muka bersentuhan.</p>
<h4>Batas Cakupan</h4><p>Hanya menguji tabrakan kinematik berbasis posisi interaktif; tumbukan berbasis momentum dan gaya pegas dibahas di Buku 58.</p>
<h4>Keterkaitan</h4><p>Melengkapi uji statis Subbab A dengan uji lintasan gerak dan terkait dengan clearance minimum Subbab D.</p>
<h4>Kesalahan umum</h4><p>Gerakan kursor terlalu cepat saat komputer lambat dapat melompati dinding tipis tanpa deteksi.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); Autodesk (2026).</p>
</details>
<details>
<summary><h3>D. Pemeriksaan Clearance Minimum di Sepanjang Lintasan Gerak</h3></summary>
<p><strong>Catatan:</strong> Mengukur jarak bebas minimum agar komponen tidak bertabrakan dan memiliki ruang aman untuk manufaktur serta termal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memakai Clearance Verification untuk memeriksa jarak aman minimum antar-komponen statis dan bergerak.</p>
<h4>Poin bahasan</h4><p>Clearance Verification dengan ambang jarak aman d_safe (misal 1,0 mm hingga 3,0 mm); identifikasi pasangan berjarak di bawah d_safe meski tak bersentuhan.</p>
<h4>Definisi &amp; notasi</h4><p>Jarak bebas minimum d_min antara A dan B harus memenuhi d_min >= d_safe; d_safe memperhitungkan toleransi manufaktur, lendutan beban, dan ekspansi termal.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) Jalankan Clearance Verification pada rakitan atau sub-rakitan kritis; (2) Tetapkan Minimum Acceptable Clearance, misal d_safe = 2,0 mm; (3) Periksa pasangan berjarak 0 &lt; d &lt; 2,0 mm; (4) Untuk komponen bergerak, periksa posisi ekstrem awal, tengah, dan akhir.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Baling-baling kipas berdiameter luar 180 mm berputar dalam selubung berdiameter dalam 183 mm. Celah radialnya (183 - 180) / 2 = 1,5 mm. Jika standar aman menetapkan d_safe = 2,5 mm untuk mengantisipasi getaran poros, selubung wajib diperbesar menjadi minimal 185 mm. Latihan: Ukur clearance minimum antara kepala baut berputar dan dinding rumah terdekat dengan target d_safe = 2,0 mm.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas lendutan struktur di bawah beban, cakupan analisis FEA pada Buku 23.</p>
<h4>Keterkaitan</h4><p>Mengembangkan deteksi tabrakan Subbab C menjadi batas aman rekayasa dan prasyarat Bab 10.</p>
<h4>Kesalahan umum</h4><p>Menganggap jarak 0,05 mm aman karena tak muncul di Interference Detection, padahal toleransi permesinan +/- 0,1 mm dapat menyebabkan komponen bergesekan di bengkel.</p>
<p><strong>Sumber:</strong> ISO 286-1 (2010); Autodesk (2026); Schilling &amp; Shih (2026).</p>
</details>
<details>
<summary><h3>E. Pelaporan Temuan Interferensi dan Strategi Perbaikan Geometri Part</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membahas dokumentasi tabrakan dan perbaikan komponen sumber tanpa merusak mates.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyusun laporan interferensi dan merevisi dimensi part atau posisi mate hingga V_int = 0 mm^3.</p>
<h4>Poin bahasan</h4><p>Tangkapan layar volume interferensi; pencatatan pasangan komponen dan V_int; keputusan desain (potong part A, geser mate part B, atau tambah spacer); verifikasi pascarevisi.</p>
<h4>Definisi &amp; notasi</h4><p>Matriks temuan interferensi mencatat ID pasangan, V_int (mm^3), akar masalah (dimensi atau posisi mate), tindakan koreksi, dan verifikasi ulang hingga V_int = 0 mm^3.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) Simpan daftar pasangan yang mengalami interferensi cacat desain; (2) Perbaiki part (memperpendek, memotong coakan/relief) atau mate (mengubah jarak offset); (3) Modifikasi berkas terkait; (4) Jalankan kembali Interference Detection pada seluruh rakitan dan pastikan tidak ada cacat tersisa.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada poros pompa Subbab A (V_int = 1.099,56 mm^3), tim memilih memendekkan ujung poros 5,0 mm, dari 85 mm menjadi 80 mm, daripada menggeser rumah pompa agar dudukan bantalan aman. Uji ulang menghasilkan V_int = 0 mm^3 dan clearance aman 1,5 mm. Latihan: Ubah dimensi part untuk memperbaiki interferensi, lalu verifikasi ulang.</p>
<h4>Batas Cakupan</h4><p>Terbatas pada revisi geometri di CAD; persetujuan perubahan rekayasa perusahaan (ECO/ECN) dibahas di Buku 24.</p>
<h4>Keterkaitan</h4><p>Menutup siklus verifikasi tabrakan Bab 4 dan diterapkan penuh pada studi kasus pompa Bab 17.</p>
<h4>Kesalahan umum</h4><p>Menghapus fitur part hingga merusak muka referensi mate, alih-alih mengubah nilai dimensi parametriknya.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); Autodesk (2026).</p>
</details>
<details>
<summary><h3>F. Menggunakan Envelope Volume dan Swept Volume untuk Ruang Gerak</h3></summary>
<p><strong>Catatan:</strong> Volume sapuan komponen bergerak menjadi batas aman bagi komponen sekitar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengekstrak atau memodelkan volume sapuan (swept/envelope volume) komponen bergerak untuk mencegah tabrakan dengan kabel, pipa, atau rangka.</p>
<h4>Poin bahasan</h4><p>Konsep swept volume lintasan ayunan; pembuatan komponen referensi Envelope yang tidak dihitung dalam massa dan BOM; pengujian interferensi pipa/rangka terhadap volume sapuan.</p>
<h4>Definisi &amp; notasi</h4><p>Volume sapuan E(A) adalah titik ruang 3D yang pernah ditempati komponen A sepanjang lintasan q in [q_min, q_max]. Rakitan bebas tabrakan dengan rangka B jika E(A) intersect B = himpunan kosong.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) Identifikasi komponen berayun lebar, misalnya lengan robot atau tuas rem; (2) Buat batas luar lintasan sebagai part referensi atau aktifkan properti Envelope pada sub-rakitan; (3) Jalankan Interference Detection antara part Envelope dan pipa/rangka; (4) Pastikan Exclude from BOM aktif.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Tuas rem 220 mm berayun 40 derajat. Lebar sapuan busur ujungnya L = R * theta = 220 * (40 * pi / 180) = 153,59 mm. Volume juring 3D dijadikan komponen Envelope dan diuji terhadap selang hidrolik hingga jarak aman 5,0 mm. Latihan: Buat blok Envelope ruang gerak dan pastikan tidak muncul di tabel BOM.</p>
<h4>Batas Cakupan</h4><p>Mencakup geometri sapuan sederhana di CAD; analisis lintasan kinematika kompleks multi-sumbu dibahas di Buku 58.</p>
<h4>Keterkaitan</h4><p>Melengkapi uji titik diskret Subbab C–D dan terkait pengaturan Exclude from BOM Bab 7.</p>
<h4>Kesalahan umum</h4><p>Tidak menandai part Envelope sebagai Exclude from BOM dan Exclude from Mass, sehingga dihitung sebagai komponen beli dan menambah massa rakitan.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); Autodesk (2026).</p>
</details>
</details>

<details>
<summary><h2>Bab 5: Tampak Ledakan (Exploded View) dan Garis Jejak Urutan Pasangnya</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pembuatan tampak ledakan (exploded view) untuk memvisualisasikan urutan perakitan dan pembongkaran komponen di ruang 3D.</p>
<details>
<summary><h3>A. Prinsip Tampak Ledakan (Exploded View) Tanpa Mengubah Mates</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menjelaskan pemisahan tampilan komponen tanpa mengubah mates asli.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membuat Exploded View dan memahami bahwa langkah ledakan hanya menggeser posisi visual, bukan menghapus mates.</p>
<h4>Poin bahasan</h4><p>Exploded State di bawah konfigurasi aktif; sifat non-destruktif terhadap koordinat dan mates rakitan (collapsed state); perpindahan pada sumbu lokal atau global.</p>
<h4>Definisi &amp; notasi</h4><p>Tampak ledakan merepresentasikan rakitan dengan tiap komponen P_i bergeser sejauh vektor translasi e_i dari posisi terpasang, tanpa mengubah mates. Posisi pulih ke e_i = 0 saat diubah ke Collapse.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) Buka ConfigurationManager atau Explode View; (2) Buat Exploded View pada konfigurasi aktif; (3) Pilih komponen terluar, misalnya baut atau tutup, lalu tarik panah sumbu X, Y, atau Z sejauh terukur; (4) Simpan tiap langkah sebagai Explode Step berurutan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada rakitan penutup bantalan, 4 buah baut M8 ditarik bersama +45 mm pada sumbu Z (Step 1), lalu tutup bantalan +25 mm pada sumbu Z (Step 2). Saat kembali ke Collapse, komponen menempel kembali dengan V_int = 0 mm^3. Latihan: Buat Exploded View 3 langkah, lalu beralih antara Explode dan Collapse.</p>
<h4>Batas Cakupan</h4><p>Membahas tampilan ledakan statis dan urutan langkah; lembar gambar 2D dibahas di Bab 8.</p>
<h4>Keterkaitan</h4><p>Memanfaatkan rakitan bersih Bab 4 dan menjadi dasar urutan bongkar-pasang Subbab B.</p>
<h4>Kesalahan umum</h4><p>Menggeser komponen dengan menghapus mates di ruang model utama merusak rakitan asli dan gambar kerja.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); Autodesk (2026).</p>
</details>
<details>
<summary><h3>B. Urutan Langkah Ledakan Berdasarkan Alur Pembongkaran Nyata</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menjelaskan urutan penarikan komponen agar ledakan realistis dan mudah dibaca teknisi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu merancang urutan Explode Step yang mencerminkan pembongkaran fisik di bengkel.</p>
<h4>Poin bahasan</h4><p>Pembongkaran dari luar ke dalam (baut pengikat -> tutup -> ring penahan -> bantalan -> poros); pengelompokan komponen sejenis dalam satu langkah (Auto-space components); pencegahan tumpang tindih visual.</p>
<h4>Definisi &amp; notasi</h4><p>Urutan ledakan valid mengikuti graf ketergantungan: komponen B hanya dapat digeser pada langkah ke-k setelah penghalang A digeser pada langkah ke-(k-1) atau sebelumnya.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) Daftar urutan pelepasan di bengkel, dari akses terluar ke inti; (2) Geser pengikat (baut, mur, ring) agar tidak menutupi tutup; (3) Gunakan Auto-space jika beberapa ring dan bantalan berada pada satu sumbu poros; (4) Putar animasi Explode/Collapse untuk memastikan komponen tidak saling menembus.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada rakitan poros dan dua bantalan di dalam rumah: Step 1 tarik 4 baut (+60 mm), Step 2 pelat penutup (+40 mm), Step 3 ring penahan/circlip (+25 mm), Step 4 bantalan sisi luar (+15 mm), Step 5 poros ke arah berlawanan (-50 mm). Latihan: Susun 5 langkah ledakan rakitan kopling flens dan uji animasinya.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas buku panduan servis lengkap, instruksi pemeliharaan, atau torsi pengencangan.</p>
<h4>Keterkaitan</h4><p>Mengembangkan dasar Subbab A dan dilanjutkan garis jejak pasang di Subbab C.</p>
<h4>Kesalahan umum</h4><p>Menarik poros sebelum tutup dan ring penahan dilepas mustahil dilakukan secara fisik.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); Autodesk (2026).</p>
</details>
<details>
<summary><h3>C. Garis Jejak Urutan Pasang (Explode Line Sketch / Trace Lines)</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membahas garis putus-putus penghubung (trace lines) yang menunjukkan lubang atau sumbu pemasangan tiap komponen.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menambahkan Explode Line Sketch dengan jalur orthogonal (jog lines) yang bersih dan tidak membingungkan karena persilangan.</p>
<h4>Poin bahasan</h4><p>Pembuatan Route Line otomatis atau manual antara tepi melingkar baut dan lubang pasangannya; pengaturan sumbu belokan (jog); pembatasan garis jejak agar gambar tidak sesak.</p>
<h4>Definisi &amp; notasi</h4><p>Garis jejak pasang (L_trace) adalah kurva 3D putus-putus yang menghubungkan pusat fitur pasang pada komponen terledak ke fitur pasangannya di komponen induk, sepanjang vektor arah ledakan.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) Aktifkan Explode Line Sketch dalam Exploded View aktif; (2) Pilih tepi lingkaran bawah baut dan tepi lubang yang bersesuaian; (3) Periksa arah panah jalur dan tambahkan belokan siku (jog) jika komponen bergeser ke samping; (4) Pada pola 4 baut simetris, cukup buat garis pada 1 atau 2 baut representatif jika pola lubang jelas.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Baut M8 pada pola lingkaran 4 lubang ditarik +45 mm sepanjang sumbu Z. Pasang garis jejak dari muka bawah kepala baut ke pusat lubang M8 pada pelat tutup, lalu teruskan ke lubang berulir di rumah utama. Latihan: Tambahkan garis jejak dengan satu belokan siku (jog) untuk pin yang digeser ke arah Y lalu Z.</p>
<h4>Batas Cakupan</h4><p>Hanya membahas garis jejak perakitan di CAD 3D; simbol garis standar ISO 128 pada gambar cetak 2D dibahas di Bab 8.</p>
<h4>Keterkaitan</h4><p>Melengkapi langkah ledakan Subbab B dan digunakan pada tampilan isometrik ledakan Bab 8 Subbab B.</p>
<h4>Kesalahan umum</h4><p>Kesalahan umum ialah memasang garis jejak pada ke-24 baut di satu flens hingga tampak ledakan menjadi jaring garis yang sulit dibaca.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); Autodesk (2026).</p>
</details>
<details>
<summary><h3>D. Penggunaan Tampak Ledakan Sub-Rakitan di dalam Rakitan Induk</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menjelaskan penggunaan tampak ledakan file sub-rakitan tanpa membuatnya ulang di rakitan induk.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menggunakan ulang Exploded View sub-rakitan di rakitan induk atau meledakkan sub-rakitan sebagai modul.</p>
<h4>Poin bahasan</h4><p>Fitur Reuse Subassembly Explode; pilihan meledakkan sub-rakitan sebagai satu blok atau komponen internalnya; pengelolaan keterbacaan.</p>
<h4>Definisi &amp; notasi</h4><p>Pada rakitan bertingkat, sub-rakitan S_k dapat menjadi satu entitas dalam tampilan ledakan induk (level-1 BOM explode) atau diperluas memakai Exploded View internal S_k.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) Buat dan simpan Exploded View dalam file sub-rakitan S_1; (2) Buka rakitan induk yang memuat S_1; (3) Untuk dokumentasi lini utama, geser S_1 sebagai satu blok; (4) Untuk instruksi servis, pilih S_1 di editor Explode dan klik Reuse Subassembly Explode.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Sub-rakitan pompa roda gigi S_1 memiliki 6 langkah ledakan internal. Di rakitan unit mesin utama (motor + kopling + pompa S_1), gambar utama menarik S_1 sebagai satu blok sejauh +100 mm dari kopling. Latihan: Terapkan Reuse Subassembly Explode pada sub-rakitan di rakitan induk.</p>
<h4>Batas Cakupan</h4><p>Terbatas pada tampilan ledakan antar-level rakitan CAD; penomoran item sub-rakitan pada BOM bertingkat dibahas di Bab 7.</p>
<h4>Keterkaitan</h4><p>Menghubungkan konsep sub-rakitan Bab 1 Subbab D dengan gambar rakitan multi-lembar Bab 8.</p>
<h4>Kesalahan umum</h4><p>Meledakkan komponen internal lima sub-rakitan sekaligus pada satu lembar A3 membuat komponen terlalu kecil.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); Autodesk (2026).</p>
</details>
<details>
<summary><h3>E. Verifikasi Tampak Ledakan untuk Animasi dan Keterbacaan Proyeksi Isometrik</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membahas pemeriksaan sudut pandang isometrik agar komponen tidak saling menutupi pada tampak ledakan akhir.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengevaluasi dan menyempurnakan jarak geser ledakan pada sudut isometrik standar sebelum dicetak ke gambar 2D.</p>
<h4>Poin bahasan</h4><p>Pengujian dari sudut Isometric / Trimetric baku; penyesuaian jarak tarik untuk memisahkan siluet komponen; dan verifikasi animasi Collapse-Explode.</p>
<h4>Definisi &amp; notasi</h4><p>Pemisahan visual terpenuhi jika pada proyeksi kamera isometrik baku, batas kotak pembatas (bounding box) dua komponen berurutan sepanjang sumbu ledakan tidak tumpang tindih secara membingungkan.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) Ubah orientasi kamera ke Isometric standar atau arah pandang gambar kerja; (2) Periksa apakah komponen depan menutupi komponen belakang; (3) Edit langkah ledakan terkait untuk menambah jarak geser atau mengubah arah tarik; (4) Jalankan Animation Controller dari awal hingga akhir untuk memastikan alur pemasangan masuk akal.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Ring tipis tebal 2 mm yang ditarik +10 mm tertutup bayangan flens berdiameter 90 mm dari sudut Isometric. Setelah jarak geser ring menjadi +30 mm dan flens +55 mm, siluet ring terlihat di antara poros dan flens. Latihan: Uji tampak ledakan pada orientasi Isometric dan Trimetric, lalu sesuaikan jarak geser agar semua item jelas.</p>
<h4>Batas Cakupan</h4><p>Hanya membahas verifikasi sudut pandang untuk dokumentasi teknik; pencahayaan dan rendering fotorealistik di luar cakupan buku ini.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 5 dan menyiapkan tampak ledakan untuk gambar rakitan Bab 8 Subbab B.</p>
<h4>Kesalahan umum</h4><p>Kesalahan umum: mengatur jarak ledakan sambil memutar kamera ke sudut acak, sehingga komponen bertumpuk saat dicetak dalam orientasi Isometric.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); Autodesk (2026).</p>
</details>
</details>

<details>
<summary><h2>Bab 6: Konfigurasi Desain Rakitan untuk Varian Ukuran Satu Produk</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pengelolaan varian ukuran atau opsi kelengkapan satu produk dalam satu berkas rakitan menggunakan konfigurasi dan tabel desain.</p>
<details>
<summary><h3>A. Konsep Konfigurasi Rakitan: Suppression Komponen dan Variasi Konfigurasi Part</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menjelaskan penyimpanan banyak varian dalam satu file rakitan melalui status tekan (suppress) komponen dan pemilihan konfigurasi part.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membuat beberapa konfigurasi dalam satu file rakitan dan mengatur komponen aktif (Resolved) atau tersembunyi (Suppressed) pada tiap konfigurasi.</p>
<h4>Poin bahasan</h4><p>Hide hanya menyembunyikan grafis, tetapi komponen tetap dihitung dalam massa dan BOM. Suppress menonaktifkan komponen, mates terkait, massa, dan BOM; juga dibahas pemetaan konfigurasi rakitan ke konfigurasi part.</p>
<h4>Definisi &amp; notasi</h4><p>Rakitan dengan n konfigurasi {K_1, K_2, ..., K_n} memetakan tiap komponen P_i ke pasangan (status_i, config_part_i), dengan status_i in {Resolved, Suppressed}.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) Buka ConfigurationManager dan tambahkan konfigurasi, misalnya Varian-100 dan Varian-150; (2) Aktifkan konfigurasi tujuan; (3) Atur komponen opsional menjadi Suppress (This Configuration Only); (4) Untuk komponen dengan variasi ukuran, sesuaikan Referenced Configuration dengan varian rakitan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Rakitan meja kerja memiliki konfigurasi Standar tanpa laci dan Pro dengan 2 unit laci. Pada Standar, laci diatur Suppressed sehingga tidak tampil, menambah massa, atau masuk BOM. Latihan: Buat 2 konfigurasi rakitan dengan komponen opsional yang hanya aktif pada konfigurasi kedua.</p>
<h4>Batas Cakupan</h4><p>Hanya membahas konfigurasi dalam satu berkas rakitan CAD; nomor revisi dan siklus rilis produk di server PDM dibahas di Buku 24.</p>
<h4>Keterkaitan</h4><p>Memanfaatkan struktur komponen Bab 1 dan berlanjut ke pengendalian nilai mate per konfigurasi pada Subbab B.</p>
<h4>Kesalahan umum</h4><p>Kesalahan umum: memakai Hide, bukan Suppress, untuk menghilangkan komponen opsional. Akibatnya, komponen tetap tercantum dalam BOM dan hitungan berat.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); Autodesk (2026).</p>
</details>
<details>
<summary><h3>B. Variasi Nilai Mate (Distance, Angle) dan Status Suppress Mate antar Konfigurasi</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membahas perubahan posisi atau orientasi komponen antarvarian melalui variasi nilai maupun status mate.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengendalikan dimensi dan status aktif/nonaktif mate tiap konfigurasi tanpa file rakitan terpisah.</p>
<h4>Poin bahasan</h4><p>Pengaturan dimensi mate dengan opsi This Configuration; posisi kerja Terbuka dan Tertutup memakai dua nilai sudut atau jarak; penekanan satu mate sambil mengaktifkan mate alternatif.</p>
<h4>Definisi &amp; notasi</h4><p>Dimensi mate d_m(K_j) dapat berbeda pada tiap konfigurasi K_j. Mate pengunci alternatif M_a dan M_b harus saling eksklusif: jika M_a Resolved, M_b Suppressed, agar tidak over-defined.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) Klik dua kali mate Distance atau Angle; (2) Ubah nilai dan pilih This Configuration; (3) Jika perlu mate berbeda, misalnya penjepit kiri pada varian A dan kanan pada B, buat keduanya lalu atur status Suppressed bergantian per konfigurasi.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Rakitan katup kupu-kupu memiliki 3 konfigurasi sudut buka: Tertutup (theta = 0 derajat), Setengah Buka (theta = 45 derajat), dan Terbuka Penuh (theta = 90 derajat). Satu berkas mengatur semuanya dengan variasi nilai Limit/Angle mate. Latihan: Buat posisi engsel Terbuka (90 derajat) dan Tertutup (0 derajat), lalu periksa konflik mate.</p>
<h4>Batas Cakupan</h4><p>Terbatas pada konfigurasi posisi diskret statis; animasi gerak kontinu berbasis waktu dibahas dalam simulasi mekanisme Buku 58.</p>
<h4>Keterkaitan</h4><p>Melengkapi pengendalian komponen Subbab A dan menjadi dasar otomatisasi tabel desain Subbab C.</p>
<h4>Kesalahan umum</h4><p>Lupa memilih This Configuration saat mengubah jarak mate, sehingga nilai baru mengubah konfigurasi lain.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); Autodesk (2026).</p>
</details>
<details>
<summary><h3>C. Otomatisasi Konfigurasi Rakitan dengan Design Table (Excel / Tabel Konfigurasi)</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menguraikan penggunaan tabel spreadsheet terintegrasi untuk mengelola puluhan varian ukuran rakitan secara terstruktur.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membuat Design Table rakitan untuk mengontrol konfigurasi part, status suppress komponen, nilai mate, dan properti Part Number dalam satu tabel.</p>
<h4>Poin bahasan</h4><p>Sintaks kolom Design Table: $STATE@<Component>, $CONFIGURATION@<Component>, dimensi mate D1@Distance1, dan $PARTNUMBER; serta pembaruan otomatis semua konfigurasi dari tabel.</p>
<h4>Definisi &amp; notasi</h4><p>Design Table memetakan tiap baris ke satu konfigurasi K_j dan tiap kolom ke parameter rakitan, sehingga N varian dikelola dalam matriks N x M.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) Beri nama deskriptif pada mate dan komponen kunci; (2) Sisipkan Design Table (Auto-create atau Blank); (3) Tambahkan kolom $CONFIGURATION@Part, $STATE@Part (R untuk Resolved, S untuk Suppressed), dan dimensi mate; (4) Isi baris varian dan tutup editor agar konfigurasi diregenerasi.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Rakitan penyangga pipa memiliki 4 ukuran nominal (DN50, DN80, DN100, DN150). Design Table 4 baris memakai $CONFIGURATION@Klem untuk memilih ukuran klem, D1@Jarak_Baut untuk jarak baut (90, 125, 150, 210 mm), serta $STATE@Pelat_Penguat bernilai S untuk DN50/DN80 dan R untuk DN100/DN150. Latihan: Buat Design Table 3 varian ukuran dan pastikan geometri tiap konfigurasi bebas interferensi.</p>
<h4>Batas Cakupan</h4><p>Hanya membahas tabel konfigurasi dalam berkas CAD; integrasi ERP atau database PDM dibahas di Buku 24.</p>
<h4>Keterkaitan</h4><p>Mengotomasi konsep Subbab A–B dan terhubung dengan pengisian BOM multi-konfigurasi di Bab 7 Subbab C.</p>
<h4>Kesalahan umum</h4><p>Kesalahan umum: salah mengetik nama konfigurasi part, termasuk spasi atau huruf kapital, sehingga terjadi rebuild error saat konfigurasi diaktifkan.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); Autodesk (2026).</p>
</details>
<details>
<summary><h3>D. Pengujian Integritas Mates dan Interferensi di Seluruh Konfigurasi Varian</h3></summary>
<p><strong>Catatan:</strong> Audit setiap konfigurasi rakitan, bukan hanya konfigurasi default, agar bebas error.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memverifikasi rebuild dan Interference Detection pada semua konfigurasi varian.</p>
<h4>Poin bahasan</h4><p>Rebuild All Configurations; tanda peringatan merah/kuning pada tiap konfigurasi; Interference Detection pada varian terkecil dan terbesar (boundary configurations).</p>
<h4>Definisi &amp; notasi</h4><p>Rakitan multi-konfigurasi valid jika setiap K_j memenuhi Error_Mates(K_j) = 0 dan V_int_cacat(K_j) = 0 mm^3.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) Jalankan Rebuild All Configurations untuk menghitung ulang varian; (2) Aktifkan konfigurasi dari terkecil hingga terbesar; (3) Jalankan Interference Detection minimal pada konfigurasi ekstrem terkecil, terbesar, dan opsi terlengkap; (4) Perbaiki dimensi mate atau batas komponen jika terjadi tabrakan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada rakitan penyangga pipa Subbab C, DN50, DN80, dan DN100 bebas tabrakan, tetapi baut M12 pada DN150 menabrak tepi pelat penguat karena jarak baut 210 mm terlalu dekat dengan rusuk. Setelah jarak DN150 diubah menjadi 220 mm di Design Table, keempat varian bersih (V_int = 0 mm^3). Latihan: Aktifkan 3 konfigurasi bergantian dan catat hasil Interference Detection.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas uji kekuatan struktural tiap varian di bawah beban kerja; hal itu dibahas di Buku 23.</p>
<h4>Keterkaitan</h4><p>Menggabungkan pengujian Bab 4 dan lingkungan multi-konfigurasi Subbab C, serta memastikan akurasi data BOM Bab 7.</p>
<h4>Kesalahan umum</h4><p>Hanya menguji konfigurasi Default setelah mengedit Design Table membuat tabrakan pada varian besar baru diketahui saat produksi.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); Autodesk (2026).</p>
</details>
<details>
<summary><h3>E. Strategi Penamaan Varian dan Part Number untuk Integrasi BOM</h3></summary>
<p><strong>Catatan:</strong> Part Number per konfigurasi membuat BOM mengenali tiap varian sebagai item pengadaan berbeda.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengatur Part Number konfigurasi part dan sub-rakitan agar unik dan benar di Bill of Materials.</p>
<h4>Poin bahasan</h4><p>Opsi Part Number Displayed When Used in a BOM (Document Name, Configuration Name, atau User Specified Name) dan pencegahan penggabungan dua ukuran berbeda dalam satu baris BOM.</p>
<h4>Definisi &amp; notasi</h4><p>Agar varian K_1 dan K_2 dari berkas part yang sama tidak digabung (merged) dalam BOM, pengenal unik harus memenuhi ID_BOM(K_1) != ID_BOM(K_2).</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) Buka Configuration Properties tiap konfigurasi part; (2) pada Bill of Materials Options, pilih Configuration Name atau User Specified Name, bukan Document Name; (3) masukkan kode unik per varian, misalnya KLM-DN50 dan KLM-DN80; (4) uji tabel BOM rakitan induk untuk memastikan kedua varian tampil terpisah atau sesuai konfigurasi aktif.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Berkas `Klem_Pipa.SLDPRT` memiliki konfigurasi DN50 dan DN100. Jika BOM memakai Document Name, keduanya tertulis `Klem_Pipa` dan berisiko dihitung sebagai Qty = 2 item identik dalam BOM rakitan campuran. Configuration Name berkode `KLM-050` dan `KLM-100` memastikan jumlah serta kode pengadaan akurat. Latihan: Ubah opsi Part Number pada dua konfigurasi part dan periksa perubahan di BOM.</p>
<h4>Batas Cakupan</h4><p>Hanya membahas identifikasi pada berkas CAD dan tabel BOM; kebijakan penomoran barang perusahaan di ERP/PDM dibahas di Buku 24.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 6 dan menjadi prasyarat akurasi penyusunan BOM di Bab 7.</p>
<h4>Kesalahan umum</h4><p>Opsi bawaan Document Name pada part multi-konfigurasi dapat membuat jumlah pengadaan di gudang keliru.</p>
<p><strong>Sumber:</strong> ISO 7573 (2008); ISO 6433 (2012); Schilling &amp; Shih (2026).</p>
</details>
</details>

<details>
<summary>

<h2>Bab 7: Pembuatan BOM Langsung dari Model 3D dan Ekspor Tabelnya</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas ekstraksi daftar komponen (Bill of Materials / BOM) secara otomatis dari model rakitan 3D beserta standar kolom ISO 7573 dan teknik ekspor datanya.</p>
<details>
<summary><h3>A. Struktur Data BOM dan Standar Kolom Menurut ISO 7573</h3></summary>
<p><strong>Catatan:</strong> Kolom wajib dan opsional pada daftar komponen (parts list) berbasis model 3D.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu merancang templat BOM CAD sesuai ISO 7573:2008.</p>
<h4>Poin bahasan</h4><p>Kolom standar ISO 7573: Item/Part Reference, Quantity, Unit, Part Number, Part Name/Description, Material/Technical Data, Remarks; sinkronisasi properti kustom part ke kolom BOM.</p>
<h4>Definisi &amp; notasi</h4><p>Bill of Materials (BOM) atau Parts List menurut ISO 7573:2008 ialah daftar komponen rakitan yang terhubung melalui nomor referensi item (part reference) dan memuat minimal satu pengenal unik (Part Number atau Technical Data/Designation).</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) Siapkan properti kustom wajib tiap file part (PartNo, Description, Material, Weight); (2) Sisipkan tabel BOM pada rakitan atau gambar; (3) Petakan kolom ke properti kustom file part; (4) Gunakan satuan SI pada kolom Unit (buah, mm, kg).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: BOM rakitan katup memuat `Item` (1, 2, 3), `Qty` (1, 4, 2), `Unit` (buah), `Part Number` (KTV-101, DIN912-M8x25, BRG-6204), `Nama Komponen`, `Material` (AISI 304, Kelas 8.8, Baja Bantalan), dan `Massa (kg)`. Saat baut model 3D bertambah dari 4 menjadi 6, Qty otomatis berubah dari 4 menjadi 6. Latihan: Petakan 5 kolom ISO 7573 ke properti kustom pada rakitan 4 part.</p>
<h4>Batas Cakupan</h4><p>Hanya membahas tabel BOM teknik (Engineering BOM) dari CAD; Manufacturing BOM dengan rute mesin dan jam kerja pabrik di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Memanfaatkan kode Part Number Bab 6 Subbab E dan menjadi dasar pemilihan struktur BOM di Subbab B.</p>
<h4>Kesalahan umum</h4><p>Mengetik manual nama material atau jumlah komponen pada sel BOM membuat angka tidak sinkron saat model 3D berubah.</p>
<p><strong>Sumber:</strong> ISO 7573 (2008); ISO 6433 (2012); Schilling &amp; Shih (2026).</p>
</details>
<details>
<summary><h3>B. Perbedaan Top-Level Only, Parts Only, dan Indented BOM</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menguraikan tiga struktur BOM dari rakitan bertingkat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memilih Top-Level Only, Parts Only, atau Indented BOM sesuai kebutuhan departemen.</p>
<h4>Poin bahasan</h4><p>Top-Level Only menampilkan modul tingkat 1; Parts Only meratakan sub-rakitan menjadi daftar part dasar untuk pengadaan; Indented BOM menampilkan hierarki 1, 1.1, 1.2 untuk perakitan.</p>
<h4>Definisi &amp; notasi</h4><p>Jika sub-rakitan S_1 berisi n_1 buah part P_a dan disisipkan k kali ke rakitan induk, jumlah P_a pada Parts Only BOM adalah Q_total = k * n_1.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) Tentukan pembaca BOM: gudang/pembelian memerlukan Parts Only untuk menjumlah baut, sedangkan lini perakitan memerlukan Top-Level atau Indented; (2) pilih BOM Type pada dialog properti BOM; (3) untuk Indented BOM, aktifkan Detailed Numbering (1, 1.1, 1.2).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Rakitan mesin memakai 2 sub-rakitan roda pembawa (k = 2), masing-masing berisi 4 baut M6 (n_1 = 4) dan 2 bantalan 608ZZ (n_2 = 2). Top-Level BOM menampilkan `Sub-rakitan Roda (Qty = 2)`. Indented BOM menampilkan `1. Sub-rakitan Roda (Qty = 2)`, `1.1 Baut M6 (Qty = 4)`, dan `1.2 Bantalan (Qty = 2)`. Parts Only BOM mengakumulasi `Baut M6 (Qty = 2 * 4 = 8)` dan `Bantalan (Qty = 2 * 2 = 4)`. Latihan: Buat ketiga tampilan BOM pada satu rakitan dan bandingkan total itemnya.</p>
<h4>Batas Cakupan</h4><p>Terbatas pada struktur BOM CAD lokal; konversi otomatis antar-sistem ERP dibahas di Buku 24.</p>
<h4>Keterkaitan</h4><p>Mengaplikasikan struktur modular sub-rakitan Bab 1 Subbab D dan menjadi dasar pengaturan pengecualian item Subbab C.</p>
<h4>Kesalahan umum</h4><p>Mengirim Top-Level BOM ke pembelian membuat baut dan bantalan dalam sub-rakitan tidak ikut terbeli.</p>
<p><strong>Sumber:</strong> ISO 7573 (2008); ISO 6433 (2012); Schilling &amp; Shih (2026).</p>
</details>
<details>
<summary><h3>C. Pengaturan Child Component Display: Show, Hide, dan Promote serta Exclude from BOM</h3></summary>
<p><strong>Catatan:</strong> Perlakuan isi sub-rakitan dan komponen bantu seperti Envelope atau jig sementara dalam BOM.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengatur Child Component Display (Show, Hide, Promote) pada sub-rakitan serta mengecualikan komponen non-produksi dari BOM.</p>
<h4>Poin bahasan</h4><p>Show mengikuti aturan BOM induk; Hide menjadikan sub-rakitan satu item beli; Promote membubarkannya di BOM dan menaikkan isinya ke level induk; tersedia Exclude from BOM dan Phantom subassembly.</p>
<h4>Definisi &amp; notasi</h4><p>Sub-rakitan Phantom (atau Promote) memiliki bobot tampilan baris N_baris = 0 pada levelnya dan memindahkan semua komponen anak ke hierarki induk dengan pengali kuantitas k.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) Atur Child Component Display di Configuration Properties ke Hide untuk modul beli jadi, misalnya silinder pneumatik katalog, agar komponennya tidak dibeli eceran; (2) atur sub-rakitan virtual CAD saja (Phantom) ke Promote; (3) centang Exclude from BOM pada Component Properties untuk part referensi atau Envelope.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Motor listrik katalog dimodelkan sebagai sub-rakitan 5 bagian (bodi, poros, kipas, tutup, kotak terminal) agar poros berputar. Karena dibeli utuh, motor diatur ke Hide sehingga BOM menampilkan satu baris `Motor Listrik 1,5 kW (Qty = 1)`. Latihan: Ubah satu sub-rakitan menjadi Phantom/Promote dan amati perubahan penomoran di Indented BOM.</p>
<h4>Batas Cakupan</h4><p>Membahas perilaku komponen dalam tabel BOM model CAD; manajemen item virtual di ERP di luar cakupan buku ini.</p>
<h4>Keterkaitan</h4><p>Menerapkan pengecualian komponen Envelope Bab 4 Subbab F dan menjaga akurasi jumlah item sebelum dicetak ke gambar kerja Bab 8.</p>
<h4>Kesalahan umum</h4><p>Status Show pada sub-rakitan motor beli jadi dalam Parts Only BOM membuat bagian pembelian memesan bodi motor secara terpisah.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); Autodesk (2026).</p>
</details>
<details>
<summary><h3>D. Menghitung Kuantitas Berbasis Panjang/Massa dan Pembulatan Bahan Baku pada BOM</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menjelaskan pelaporan komponen non-satuan, seperti pipa, kabel, profil baja, atau pelat, di BOM berdasarkan panjang atau luas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengatur properti BOM Quantity pada part profil atau pipa agar BOM melaporkan panjang total atau jumlah batang, bukan hitungan unit.</p>
<h4>Poin bahasan</h4><p>Pengaturan Unit of Measure (mm, m) pada BOM Quantity; pengelompokan ukuran panjang sama atau penggabungan panjang total; rumus estimasi jumlah batang standar.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk profil dari bahan baku standar sepanjang L_batang, jumlah batang N_batang = ceil((sum(L_i + w_potong)) / L_batang). L_i ialah panjang potongan ke-i dan w_potong lebar mata gergaji (kerf).</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) Buat properti `Panjang` yang ditautkan ke dimensi ekstrusi profil, misalnya 450 mm; (2) Pada Configuration Properties part profil, atur BOM Quantity agar merujuk ke `Panjang`, bukan None/Quantity; (3) Pastikan baris profil di BOM menampilkan satuan `mm` atau `m`.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Rangka memerlukan 4 potongan profil siku L40x40x4 sepanjang 650 mm dan 2 potongan sepanjang 420 mm. Total panjang bersih = 4(650) + 2(420) = 2.600 + 840 = 3.440 mm. Lebar potong gergaji w_potong = 3 mm per potongan dan 6 kali potong = 18 mm, sehingga total kebutuhan = 3.458 mm. Untuk panjang batang standar pasar L_batang = 6.000 mm, N_batang = ceil(3.458 / 6.000) = 1 batang utuh. Latihan: Tautkan properti panjang ekstrusi ke kolom BOM Quantity untuk satu komponen pipa.</p>
<h4>Batas Cakupan</h4><p>Hanya membahas pelaporan kuantitas berdasarkan dimensi model 3D CAD; optimasi pemotongan 1D/2D (nesting) tingkat bengkel tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Melengkapi kolom Unit Subbab A dan memastikan rincian material Bab 8 dan Bab 14 akurat.</p>
<h4>Kesalahan umum</h4><p>Kesalahan umum ialah membiarkan kuantitas profil panjang berupa hitungan `buah` tanpa panjang di BOM, sehingga gudang tidak tahu meter bahan yang perlu disiapkan.</p>
<p><strong>Sumber:</strong> ISO 7573 (2008); ISO 6433 (2012); Schilling &amp; Shih (2026).</p>
</details>
<details>
<summary><h3>E. Ekspor BOM ke Format CSV, Excel (.xlsx), dan Validasi Integritas Data</h3></summary>
<p><strong>Catatan:</strong> Ekspor tabel BOM dari CAD ke spreadsheet terbuka untuk pengadaan dan verifikasi silang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengekspor BOM model 3D ke CSV atau XLSX dengan pengkodean UTF-8, lalu memvalidasi sel kosong dan Part Number duplikat.</p>
<h4>Poin bahasan</h4><p>Ekspor BOM ke CSV (pemisah koma/titik koma) dan XLSX; thumbnail gambar komponen (opsional XLSX); skrip atau rumus untuk memeriksa sel kosong, Part Number ganda, dan total massa.</p>
<h4>Definisi &amp; notasi</h4><p>Ekspor BOM valid jika jumlah baris item unik di file sama dengan jumlah item unik di rakitan (N_ekspor = N_CAD) dan total massa memenuhi |sum(Qty_i * m_i) - m_rakitan_CAD| &lt;= toleransi pembulatan.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) Klik kanan tabel BOM di rakitan atau gambar, lalu pilih Save As -&gt; Excel (.xlsx) atau CSV (UTF-8); (2) Periksa karakter rusak atau angka yang berubah menjadi tanggal; (3) Hitung total massa = SUMPRODUCT(Qty, Massa_Satuan), lalu bandingkan dengan Mass Properties model 3D.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: BOM ekspor ke Excel berisi 12 baris item. SUMPRODUCT(Qty, Massa_Satuan) menghasilkan 18,45 kg, sedangkan Mass Properties rakitan CAD menunjukkan 18,46 kg. Selisih 0,01 kg akibat pembulatan dua desimal valid; selisih 2,50 kg menandakan komponen mungkin lupa ditimbang atau berstatus Exclude from BOM. Latihan: Ekspor BOM rakitan ke CSV/XLSX dan hitung selisih total massa terhadap Mass Properties.</p>
<h4>Batas Cakupan</h4><p>Membahas ekspor dan validasi spreadsheet statis dari model 3D; sinkronisasi API dua arah ke sistem ERP/PDM dibahas di Buku 24.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 7 dan menjadi syarat data bersih sebelum penomoran balon otomatis pada gambar rakitan Bab 8.</p>
<h4>Kesalahan umum</h4><p>Mengekspor Part Number seperti `10-12` lalu membukanya di Excel tanpa format teks membuatnya berubah menjadi tanggal `10-Dec`.</p>
<p><strong>Sumber:</strong> ISO 7573 (2008); ISO 6433 (2012); Schilling &amp; Shih (2026).</p>
</details>
<details>
<summary><h3>F. Sinkronisasi BOM dengan Struktur Rakitan STEP AP242 untuk Pertukaran Lintas CAD</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membahas pemertahanan hierarki BOM dan nama komponen saat rakitan diekspor ke format netral STEP AP242.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengekspor rakitan bertingkat ke STEP AP242 (ISO 10303-242) dan memverifikasi pohon sub-rakitan serta kuantitas item tetap utuh di CAD lain.</p>
<h4>Poin bahasan</h4><p>Perbedaan STEP AP203/AP214 dan AP242 (Managed Model-Based 3D Engineering); opsi ekspor Assembly Structure atau Single Solid; verifikasi jumlah instans komponen setelah impor.</p>
<h4>Definisi &amp; notasi</h4><p>STEP AP242 (ISO 10303-242) menyimpan definisi produk (product_definition) dan hierarki perakitan (next_assembly_usage_occurrence), sehingga pohon sub-rakitan dan matriks transformasi posisi T_i terjaga lintas platform CAD.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) Pastikan nama berkas dan konfigurasi komponen bebas karakter khusus; (2) Pilih Save As / Export -> STEP AP242 (.stp / .step); (3) Aktifkan Export Assembly Structure, bukan penggabungan menjadi satu body; (4) Buka file .stp di CAD lain, misalnya FreeCAD atau viewer STEP, lalu verifikasi jumlah komponen dan pohon sub-rakitan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Rakitan kotak roda gigi berisi 18 instans dari 9 part unik diekspor ke STEP AP242 berukuran 4,2 MB. Di FreeCAD, pohon tetap menampilkan 9 part unik dan 18 instans, dengan massa total identik 14,32 kg, bukan satu solid gabungan bernama `Compound`. Latihan: Ekspor rakitan bersub-rakitan ke STEP AP242, impor kembali, lalu verifikasi jumlah item di pohon.</p>
<h4>Batas Cakupan</h4><p>Membahas pertukaran struktur rakitan dan geometri 3D melalui STEP AP242; Semantic PMI dan anotasi GD&amp;T penuh pada model 3D di luar fokus dasar rakitan ini.</p>
<h4>Keterkaitan</h4><p>Menghubungkan data BOM Bab 7 dengan pengemasan kolaborasi lintas platform Bab 19.</p>
<h4>Kesalahan umum</h4><p>Kesalahan umum: mengekspor rakitan untuk rekanan CAD dengan opsi Export as Single Part atau STL, yang menghancurkan pohon rakitan dan data BOM.</p>
<p><strong>Sumber:</strong> ISO 10303-242 (2022); Schilling &amp; Shih (2026).</p>
</details>
</details>

<details>
<summary><h2>Bab 8: Gambar 2D Otomatis dari Model Rakitan beserta Balon Nomor Item</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pembuatan gambar kerja rakitan 2D secara asosiatif dari model 3D lengkap dengan penomoran balon item sesuai ISO 6433 dan penempatan tabel BOM sesuai ISO 7573.</p>
<details>
<summary><h3>A. Pembuatan Lembar Gambar Rakitan Asosiatif dan Proyeksi Potongan Rakitan</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menguraikan tampilan utama, potongan (section view), dan detail gambar kerja rakitan yang terhubung ke model 3D.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menempatkan proyeksi ortografis dan potongan (section view) rakitan pada lembar ISO 5457, dengan pengecualian arsiran poros dan baut.</p>
<h4>Poin bahasan</h4><p>Pemilihan kertas ISO 5457 (A3/A2/A1) dan etiket ISO 7200; pembuatan Section View rakitan; serta aturan ISO 128-50 bahwa poros pejal, baut, mur, dan pasak tidak diarsir saat terpotong memanjang (Exclude Fasteners/Shafts from Section).</p>
<h4>Definisi &amp; notasi</h4><p>Gambar rakitan asosiatif bertaut satu arah dari model 3D (.SLDASM/.IAM) ke gambar 2D (.SLDDRW/.IDW), sehingga perubahan geometri atau posisi komponen di 3D otomatis memperbarui tampilan proyeksi dan potongan.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) Buat Drawing dengan templat ISO A3 atau A2; (2) Sisipkan tampilan depan dan samping rakitan pada skala standar, misalnya 1:2 atau 1:5; (3) Buat garis potong melalui sumbu poros untuk menghasilkan Section View; (4) Pada dialog Section Scope, pilih semua baut, mur, pasak, dan poros pejal agar tidak diarsir memanjang; (5) Atur arsiran (crosshatch) komponen bertetangga pada sudut berlawanan (+/- 45 derajat).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada potongan rakitan rumah bantalan skala 1:2, rumah besi tuang diarsir +45 derajat dan tutup baja -45 derajat dengan jarak garis lebih rapat. Poros baja dan 4 buah baut pengikat dibiarkan putih tanpa arsiran (Exclude from Section), agar kontur bahu poros dan alur pasak jelas. Latihan: Buat Section View rakitan berporos dan kecualikan poros serta baut dari arsiran.</p>
<h4>Batas Cakupan</h4><p>Membahas gambar rakitan (assembly drawing) dari model 3D; garis, kop, dan proyeksi dasar part tunggal 2D dibahas pada Buku 20 dan Buku 21.</p>
<h4>Keterkaitan</h4><p>Menggunakan model rakitan final Bab 4 dan menjadi kanvas tampak ledakan Subbab B serta balon item Subbab C.</p>
<h4>Kesalahan umum</h4><p>Kesalahan umum: membiarkan CAD mengarsir seluruh poros pejal dan baut pada potongan memanjang, melanggar ISO 128-50.</p>
<p><strong>Sumber:</strong> ISO 7573 (2008); ISO 6433 (2012); Schilling &amp; Shih (2026).</p>
</details>
<details>
<summary><h3>B. Penempatan Tampak Ledakan dan Tabel BOM Terkait pada Lembar Gambar</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membahas penampilan konfigurasi Exploded View pada lembar gambar dan penautan tabel BOM agar nomor item tersinkronisasi otomatis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menempatkan tampilan isometrik ledakan pada gambar kerja dan menautkan tabel BOM sesuai ISO 7573.</p>
<h4>Poin bahasan</h4><p>Pemilihan konfigurasi Exploded State pada Drawing View; penempatan tabel BOM di atas blok judul (title block) atau sudut kanan atas; arah baca tabel sesuai ISO 7573.</p>
<h4>Definisi &amp; notasi</h4><p>Menurut ISO 7573:2008, parts list tepat di atas blok judul dibaca dari bawah ke atas (item 1 tepat di atas header); tabel di sudut atas dibaca dari atas ke bawah.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) Sisipkan tampilan Isometric rakitan; (2) Centang Show in Exploded State pada properti tampilan; (3) Pilih Tables -> Bill of Materials dengan mengacu pada tampilan; (4) Letakkan BOM di atas etiket ISO 7200 atau sudut bebas, tanpa menabrak garis proyeksi.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada lembar ISO A2 (594 x 420 mm), tampilan potongan utama di kiri, tampak ledakan isometrik di kanan atas pada skala 1:2,5, dan BOM 11 baris di atas blok judul kanan bawah. Tinggi teks isi tabel 2,8 mm sesuai lampiran ISO 7573. Latihan: Tempatkan Exploded View dan tautkan BOM di atas blok judul.</p>
<h4>Batas Cakupan</h4><p>Terbatas pada penataan tampilan dan BOM di gambar rakitan; gambar detail manufaktur per part dibahas pada Buku 21.</p>
<h4>Keterkaitan</h4><p>Menampilkan tampak ledakan Bab 5 dan BOM Bab 7 sebelum balon item di Subbab C.</p>
<h4>Kesalahan umum</h4><p>Menyisipkan dua tabel BOM tanpa menautkan nomor item membuat nomor pada tampilan potongan dan ledakan tidak konsisten.</p>
<p><strong>Sumber:</strong> ISO 7573 (2008); ISO 6433 (2012); Schilling &amp; Shih (2026).</p>
</details>
<details>
<summary><h3>C. Penerapan Balon Nomor Item (Balloons) Sesuai Standar ISO 6433</h3></summary>
<p><strong>Catatan:</strong> Aturan ISO 6433:2012 untuk lingkaran nomor item, garis penunjuk (leader), dan perataan balon.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memasang Auto Balloon atau balon manual sesuai ISO 6433:2012 dan mengunci nomor item sebelum rilis.</p>
<h4>Poin bahasan</h4><p>ISO 6433:2012 mengatur satu nomor item unik untuk semua instans komponen identik, balon di luar garis luar benda, ujung leader berupa titik (dot) di permukaan atau panah (arrowhead) di tepi, perataan dengan magnetic lines, dan penguncian nomor item BOM.</p>
<h4>Definisi &amp; notasi</h4><p>Referensi komponen pada gambar harus berkorelasi 1-ke-1 dengan BOM: setiap nomor balon tercantum di BOM dan setiap baris BOM dirujuk minimal satu balon.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) Jalankan Auto Balloon dengan Ignore multiple instances aktif agar baut identik tidak dibaloni berulang; (2) Sejajarkan balon horizontal atau vertikal memakai Magnetic Lines di luar batas komponen; (3) Gunakan titik hitam untuk leader yang berhenti di permukaan atau panah di tepi; (4) Gunakan Stacked Balloon untuk kombinasi baut + ring + mur; (5) Aktifkan Do not change item numbers pada BOM sebelum rilis.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Flens dengan 6 baut M10, 6 ring pegas, dan 6 mur dapat memakai satu Stacked Balloon [4]-[5]-[6] di luar tepi atas pada salah satu susunan baut, dengan keterangan `6x` bila perlu, bukan 18 balon terpisah. Semua 11 baris BOM terwakili tepat oleh 11 balon pada 2 garis magnetik. Latihan: Rapikan balon Auto Balloon dengan Magnetic Lines dan ubah satu susunan baut-ring menjadi Stacked Balloon.</p>
<h4>Batas Cakupan</h4><p>Membahas penomoran item referensi komponen rakitan; balon karakteristik inspeksi kualitas (first article inspection) tidak termasuk cakupan buku ini.</p>
<h4>Keterkaitan</h4><p>Menghubungkan tabel BOM Subbab B dengan representasi grafis komponen dan daftar periksa rilis Subbab E.</p>
<h4>Kesalahan umum</h4><p>Kesalahan umum: garis penunjuk balon bersilangan atau lingkaran balon tepat di atas garis arsiran potongan benda.</p>
<p><strong>Sumber:</strong> ISO 7573 (2008); ISO 6433 (2012); Schilling &amp; Shih (2026).</p>
</details>
<details>
<summary><h3>D. Dimensi Utama Perakitan (Overall, Interface, dan Installation Dimensions)</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menjelaskan dimensi yang dicantumkan pada gambar rakitan, bukan gambar part tunggal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan dimensi antarmuka/perakitan dari dimensi manufaktur part dan mencantumkan dimensi penting pada gambar rakitan.</p>
<h4>Poin bahasan</h4><p>Empat kelompok dimensi rakitan: keseluruhan (overall L x W x H), pemasangan/antarmuka (mounting hole spacing, tinggi sumbu poros), gerak/langkah (stroke, sudut buka), dan perakitan khusus (celah stel, panjang press).</p>
<h4>Definisi &amp; notasi</h4><p>Gambar rakitan mencantumkan dimensi antarmuka D_int, batas luar D_overall, dan penyetelan rakitan D_set. Dimensi pemesinan internal tiap part ada pada gambar kerja masing-masing.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) Identifikasi ukuran maksimum rakitan (panjang x lebar x tinggi) sebagai dimensi referensi atau utama; (2) Cantumkan jarak lubang baut kaki mesin (mounting pattern) terhadap sumbu poros keluaran; (3) Cantumkan langkah gerak maksimum atau celah penyetelan; (4) Jangan ulangi diameter lubang atau fillet internal tiap part.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Gambar rakitan pompa sentrifugal mencantumkan panjang total 420 mm, tinggi sumbu poros 160 mm dari alas, jarak lubang baut kaki 240 x 180 mm, jarak flens isap-tekan, dan celah stel impeller 0,50 mm. Ketebalan sirip rumah dan radius fillet tidak dicantumkan. Latihan: Tambahkan 4 dimensi keseluruhan dan antarmuka pada gambar potongan rakitan.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas toleransi geometris GD&amp;T detail fitur permesinan part tunggal, cakupan Buku 20 dan Buku 21.</p>
<h4>Keterkaitan</h4><p>Melengkapi gambar kerja Subbab A–C dan berkaitan dengan kebijakan revisi gambar Bab 16.</p>
<h4>Kesalahan umum</h4><p>Kesalahan umum: menekan Import All Model Dimensions hingga ratusan dimensi internal part memenuhi lembar gambar rakitan.</p>
<p><strong>Sumber:</strong> ISO 7573 (2008); ISO 6433 (2012); Schilling &amp; Shih (2026).</p>
</details>
<details>
<summary><h3>E. Daftar Periksa Mutu Gambar Rakitan Sebelum Ekspor PDF Rilis</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menyajikan audit mandiri gambar rakitan 2D sebelum ekspor PDF untuk workshop.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memverifikasi balon, konsistensi BOM, skala, arsiran potongan, dan etiket sebelum ekspor PDF.</p>
<h4>Poin bahasan</h4><p>Verifikasi 1-to-1 balon dan baris BOM; cek satuan, material, massa total pada etiket, leader bersilangan, skala, orientasi proyeksi First/Third Angle, serta ekspor PDF vektor resolusi tinggi.</p>
<h4>Definisi &amp; notasi</h4><p>Gambar layak rilis jika memenuhi 5 syarat: (1) N_balon_unik = N_baris_BOM, (2) 0 tanda tanya/error referensi (?), (3) 0 leader bersilangan, (4) kop ISO 7200 lengkap dengan massa total terhitung, dan (5) skala cetak terverifikasi 1:1 pada ukuran kertas target.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) Periksa nomor balon dari 1 hingga N dan cocokkan dengan BOM; (2) Periksa etiket ISO 7200: nomor gambar, revisi, skala, proyeksi, massa total otomatis; (3) Jalankan Rebuild (Ctrl+Q) agar tampilan mutakhir; (4) Ekspor PDF dengan Export as Vector dan garis tajam.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Sebelum merilis `ASM-GRBX-001 Rev A`, pemeriksa menemukan balon 7 (pin pengunci) tersembunyi di belakang flens, sedangkan massa etiket masih manual `12 kg` meski BOM berjumlah `14,32 kg`. Tambahkan balon 7 pada tampilan potongan dan tautkan massa etiket ke properti '$PRP:&quot;SW-Mass&quot;'. Latihan: Audit 5 syarat pada gambar rakitan, lalu ekspor PDF.</p>
<h4>Batas Cakupan</h4><p>Membahas verifikasi gambar kerja rakitan 2D oleh perancang; persetujuan tanda tangan digital di sistem PDM dibahas pada Buku 24.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 8 dan berkaitan dengan tata kelola revisi model vs revisi gambar di Bab 16.</p>
<h4>Kesalahan umum</h4><p>Kesalahan umum: mengekspor PDF tanpa Force Rebuild sehingga BOM menampilkan jumlah lama sebelum revisi terakhir.</p>
<p><strong>Sumber:</strong> ISO 7573 (2008); ISO 6433 (2012); Schilling &amp; Shih (2026).</p>
</details>
</details>

<details>
<summary><h2>Bab 9: Komponen Baku dari Library dalam Rakitan Digital dan Kode Itemnya</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penggunaan komponen standar industri (baut, mur, ring, bantalan, pin) dari pustaka komponen CAD dan manajemen kode itemnya agar tidak memicu duplikasi atau kesalahan referensi.</p>
<details>
<summary><h3>A. Pemanfaatan Standard Library (Toolbox / Content Center / Fasteners)</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menguraikan penyisipan komponen baku ISO/DIN/ANSI ke rakitan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memilih, mengonfigurasi ukuran, dan menyisipkan pengikat serta bantalan baku dari pustaka CAD.</p>
<h4>Poin bahasan</h4><p>Penggunaan SOLIDWORKS Toolbox, Inventor Content Center, atau FreeCAD Fasteners Workbench; pemilihan satu standar (misal ISO/DIN); penyesuaian panjang baut otomatis terhadap tebal pelat.</p>
<h4>Definisi &amp; notasi</h4><p>Komponen baku (standard part) ditentukan standar internasional dan parameter diskret (misal ISO 4017 M10 x 35 Kelas 8.8), bukan digambar ulang tiap kali.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) Aktifkan pustaka dengan standar proyek konsisten (misal ISO metrik); (2) Pilih kategori (Hexagon Head Bolt ISO 4017); (3) Pilih diameter nominal M dan panjang L agar ulir menonjol minimal 2–3 pitch melewati mur; (4) Sisipkan ke lubang sasaran dengan Auto-Mate atau Smart Fasteners.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk dua pelat setebal 12 mm dan 10 mm, gunakan baut ISO 4017 M10, ring ISO 7089 (tebal 2,0 mm), dan mur ISO 4032 (tinggi 8,4 mm). Panjang cengkeram = 12 + 10 + 2,0 + 8,4 = 32,4 mm. Tambahkan tonjolan aman 3 pitch (3 x 1,5 = 4,5 mm), sehingga panjang minimum 36,9 mm dan dipilih panjang standar terdekat L = 40 mm. Latihan: Hitung panjang baut standar ISO untuk dua pelat tebal 15 mm + 15 mm dengan ring dan mur M12.</p>
<h4>Batas Cakupan</h4><p>Membahas pemilihan dan penyisipan komponen baku dari pustaka CAD; kekuatan lelah atau tegangan tarik baut dibahas dalam elemen mesin.</p>
<h4>Keterkaitan</h4><p>Mempermudah perakitan pengikat Bab 2 dan terhubung dengan pola penempatan cepat Subbab B.</p>
<h4>Kesalahan umum</h4><p>Kesalahan umum: mencampur standar ISO, DIN, dan ANSI (inci) pada satu rakitan mesin metrik.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); Autodesk (2026).</p>
</details>
<details>
<summary><h3>B. Pattern-Driven Component Pattern dan Smart Fasteners pada Pola Lubang</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membahas perbanyakan komponen baku mengikuti pola lubang (Hole Wizard / Pattern) pada part induk.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memakai Pattern-Driven Component Pattern agar jumlah dan posisi baut mengikuti perubahan pola lubang pada part.</p>
<h4>Poin bahasan</h4><p>Pola komponen berbasis fitur (Pattern-Driven Component Pattern), perbedaannya dari Linear/Circular Component Pattern, serta pembaruan instans baut dan BOM saat jumlah lubang berubah.</p>
<h4>Definisi &amp; notasi</h4><p>Pada Pattern-Driven Component Pattern, posisi transformasi komponen baku {T_1, ..., T_n} diwarisi dari fitur pola induk F_pattern pada part dasar.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) Pasang satu set baut + ring + mur pada lubang induk (seed hole) fitur Hole Wizard atau Pattern di part dasar; (2) Pilih Pattern-Driven Component Pattern; (3) Pilih baut, ring, dan mur sebagai Components to Pattern; (4) Pilih fitur pola lubang pada part dasar sebagai Driving Feature.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Flens pipa memiliki 8 lubang baut M12 berpola melingkar. Pasang satu set baut-ring-mur di lubang pertama, lalu gandakan menjadi 8 set = 24 komponen. Jika jumlah lubang berubah dari 8 menjadi 12, rakitan menambah 4 set baut dan BOM menjadi 12 buah. Latihan: Terapkan pola pada 6 lubang, lalu ubah menjadi 8.</p>
<h4>Batas Cakupan</h4><p>Membahas perbanyakan komponen baku mengikuti fitur pola part; pola acak non-parametrik tidak disarankan.</p>
<h4>Keterkaitan</h4><p>Menghemat waktu pemasangan baut Subbab A dan menjaga sinkronisasi kuantitas BOM Bab 7.</p>
<h4>Kesalahan umum</h4><p>Menyisipkan 12 baut satu per satu dengan 24 mates manual atau memakai Circular Assembly Pattern yang tidak mengikuti perubahan jumlah lubang saat revisi part.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); Autodesk (2026).</p>
</details>
<details>
<summary><h3>C. Mengatasi Masalah Konflik Ukuran dan Referensi Library antar Komputer</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membahas risiko komponen pustaka, seperti baut yang membesar saat dibuka di komputer lain, dan pencegahannya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyimpan komponen baku sebagai salinan lokal proyek atau part mandiri agar ukurannya tetap saat dipindahkan ke komputer lain.</p>
<h4>Poin bahasan</h4><p>Penyebab perubahan ukuran Toolbox di komputer lain (perbedaan database/flag IsToolboxPart); strategi Save Copy as Independent Part atau Copy Toolbox Parts into Project Folder; pembersihan flag pustaka bila perlu.</p>
<h4>Definisi &amp; notasi</h4><p>Konflik referensi terjadi saat rakitan membuka part standar dari jalur instalasi penerima (`C:\SOLIDWORKS Data\...`), bukan salinan lokal, sehingga indeks konfigurasi ukuran mungkin tidak cocok.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) Atur opsi sistem CAD untuk menyalin komponen baku ke `Standard_Parts/` dalam folder proyek atau menyimpannya sebagai file .SLDPRT/.FCStd reguler; (2) Gunakan Pack and Go dengan Toolbox/Content Center parts; (3) Pastikan flag IsToolboxPart tidak merujuk ke database luar proyek saat dikirim ke pihak ketiga.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Rakitan mesin memakai baut M8 x 25 dari pustaka lokal. Tanpa file baut, komputer bengkel memuatnya dari folder instalasi dan menampilkan M24 x 100 karena indeks database berbeda. Menyalin `ISO_4017_M8x25.SLDPRT` ke folder proyek mempertahankan tampilan presisi 100%. Latihan: Salin satu komponen pustaka ke folder lokal proyek dan verifikasi jalurnya melalui Find References.</p>
<h4>Batas Cakupan</h4><p>Terbatas pada pengamanan referensi file komponen baku lokal; manajemen pustaka terpusat server dibahas di Buku 24.</p>
<h4>Keterkaitan</h4><p>Mencegah kegagalan struktur file proyek pada Bab 12 dan menjaga keutuhan paket portabel Bab 19.</p>
<h4>Kesalahan umum</h4><p>Kesalahan umum adalah mengirim rakitan beserta part kustom tanpa file komponen pustaka standar.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); Autodesk (2026).</p>
</details>
<details>
<summary><h3>D. Penamaan Kode Item (Part Number) dan Deskripsi Standar Komponen Baku pada BOM</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membahas penulisan kode item dan deskripsi komponen baku secara lengkap di BOM agar bagian pembelian tidak salah pesan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyusun Part Number dan Technical Designation komponen baku yang mencakup standar, ukuran, panjang, kelas kekuatan, dan pelapisan.</p>
<h4>Poin bahasan</h4><p>Format baut (ISO 4017 - M10 x 40 - 8.8 - Zn), bantalan (SKF 6204-2RS1 atau ISO 15 - 20x47x14), cincin O-ring (ISO 3601), serta kelas sifat mekanik (property class).</p>
<h4>Definisi &amp; notasi</h4><p>Menurut ISO 7573 dan ISO 6433, komponen standar tidak boleh memakai kode barang buatan sendiri tanpa penunjukan lengkap: standar, dimensi nominal, kelas sifat, dan perlakuan permukaan.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) Periksa properti Part Number dan Description setiap konfigurasi komponen baku; (2) Pastikan deskripsi mencakup kode standar (misal ISO 4017), ukuran dan panjang (M10 x 40), kelas kekuatan (8.8 atau A2-70), serta finishing (zinc plated/polos); (3) Pastikan kolom Material sesuai kelasnya.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: `Baut M10` tidak lengkap dan berisiko salah beli. Gunakan Part Number `STD-ISO4017-M10x40-8.8` dan Deskripsi `Hexagon Head Bolt ISO 4017 - M10 x 40 - Property Class 8.8 - Zinc Plated`. Bantalan bola alur dalam ditulis `Deep Groove Ball Bearing 6204-2Z (20 x 47 x 14 mm)`. Latihan: Lengkapi deskripsi BOM untuk 3 komponen baku, yaitu baut, ring pegas, dan bantalan, sesuai format standar.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas aturan penomoran SKU internal perusahaan manufaktur tertentu.</p>
<h4>Keterkaitan</h4><p>Menerapkan BOM ISO 7573 dari Bab 7 Subbab A dan menjaga kualitas daftar periksa rilis di Bab 8 Subbab E.</p>
<h4>Kesalahan umum</h4><p>Menulis hanya `Baut 10` atau `Bearing Kecil` di BOM menyulitkan pengadaan menentukan panjang, pitch ulir, dan kelas kekuatan.</p>
<p><strong>Sumber:</strong> ISO 7573 (2008); ISO 6433 (2012); Schilling &amp; Shih (2026).</p>
</details>
<details>
<summary><h3>E. Pengelolaan Pustaka Komponen Beli Jadi (Vendor Parts dari STEP/IGES)</h3></summary>
<p><strong>Catatan:</strong> Impor komponen katalog pemasok, seperti motor, katup, aktuator, dan rel linear, dari STEP serta persiapannya untuk rakitan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyederhanakan model 3D pemasok, menambahkan bidang/sumbu referensi mate, dan mengisi properti BOM.</p>
<h4>Poin bahasan</h4><p>Impor STEP (.stp); penggabungan multi-body menjadi part tunggal atau sub-rakitan; penghapusan logo/ukiran kecil; penambahan sumbu dan bidang tengah referensi; pengisian massa dari katalog.</p>
<h4>Definisi &amp; notasi</h4><p>Komponen impor COTS/vendor part perlu bermassa terkalibrasi (Override Mass = m_katalog), sebab model STEP kosong atau solid pejal sering memakai massa jenis bawaan yang berbeda jauh dari berat fisik.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) Impor STEP motor/aktuator dan simpan sebagai part/sub-rakitan CAD lokal di `Vendor_Parts/`; (2) Hapus fitur kosmetik berat, seperti sirip pendingin halus atau teks merek 3D; (3) Buat sumbu dan bidang referensi pada lubang baut pemasangan; (4) Isi Override Mass sesuai datasheet serta lengkapi Part Number dan Vendor.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: STEP motor listrik 1,5 kW sebagai solid pejal baja terbaca 34,2 kg, padahal datasheet menunjukkan berat fisik 18,5 kg. Perancang mengatur Override Mass = 18,50 kg, menandai pusat massa, dan menambahkan 4 sumbu lubang kaki motor. Latihan: Impor satu file STEP, atur Override Mass sesuai datasheet, dan lengkapi properti BOM.</p>
<h4>Batas Cakupan</h4><p>Hanya membahas persiapan model vendor untuk perakitan dan BOM; penyederhanaan ekstrem rakitan ribuan part dibahas di Bab 18.</p>
<h4>Keterkaitan</h4><p>Melengkapi komponen baku pada Subbab A–D dan menjaga akurasi massa rakitan di Bab 15.</p>
<h4>Kesalahan umum</h4><p>Membiarkan model STEP pemasok berisi 150 solid body terpisah yang tidak terikat dan bermassa palsu di rakitan utama.</p>
<p><strong>Sumber:</strong> ISO 10303-242 (2022); Schilling &amp; Shih (2026).</p>
</details>
</details>

<details>
<summary><h2>Bab 10: Ruang Bebas Gerak (Clearance) Engsel dan Poros Berputar dalam Model</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas analisis ruang bebas gerak (clearance) secara rinci pada sambungan bergerak seperti engsel dan poros berputar dengan memperhitungkan toleransi suaian dan selubung ayun.</p>
<details>
<summary><h3>A. Celah Radial pada Poros Berputar dan Bantalan Luncur (Clearance Fit ISO 286)</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menguraikan toleransi suaian longgar (clearance fit) pada model 3D dan dampaknya pada posisi poros.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung celah minimum dan maksimum menurut ISO 286-1 serta memodelkan kondisi terburuk (worst-case) dalam rakitan 3D.</p>
<h4>Poin bahasan</h4><p>Suaian longgar H7/g6 dan H8/f7; celah minimum c_min dan maksimum c_max; dampak eksentrisitas maksimum e_max = c_max / 2 terhadap tabrakan komponen pada poros.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk lubang [D_min, D_max] dan poros [d_min, d_max], celah diametral minimum c_min = D_min - d_max > 0, maksimum c_max = D_max - d_min, dan pergeseran sumbu maksimum poros e_max = c_max / 2.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) Pilih suaian poros berputar dari tabel ISO 286-1 (misal H7/f7 untuk diameter 25 mm); (2) Hitung c_min dan c_max; (3) Periksa clearance aman antara komponen terpasang, seperti kipas atau roda gigi, dan rumah saat eksentrisitas mencapai e_max; (4) Gunakan ukuran nominal atau mean dimension di model 3D dan verifikasi batas terburuk.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada diameter nominal 25 mm dengan H7/f7 (ISO 286-1), lubang H7 = 25,000 hingga 25,021 mm dan poros f7 = 24,959 hingga 24,980 mm. Maka c_min = 25,000 - 24,980 = 0,020 mm (20 mikron), c_max = 25,021 - 24,959 = 0,062 mm (62 mikron), dan e_max = 0,062 / 2 = 0,031 mm. Latihan: Hitung c_min, c_max, dan e_max untuk poros 40 mm dengan H8/f7.</p>
<h4>Batas Cakupan</h4><p>Membahas geometri celah kinematik dan suaian ISO 286 dalam rakitan digital; hidrodinamika pelumas bantalan dibahas dalam ilmu elemen mesin.</p>
<h4>Keterkaitan</h4><p>Menerapkan pengukuran clearance Bab 4 Subbab D pada sambungan berputar dan menjadi dasar uji tumpukan aksial Subbab C.</p>
<h4>Kesalahan umum</h4><p>Kesalahan umum adalah memodelkan poros dan lubang sama-sama 25,00 mm di CAD lalu menganggap celah gerak atau pelumasan tak perlu diperiksa.</p>
<p><strong>Sumber:</strong> ISO 286-1 (2010); Autodesk (2026); Schilling &amp; Shih (2026).</p>
</details>
<details>
<summary><h3>B. Ruang Bebas Sudut Buka Engsel dan Penghindaran Jepitan Sisi (Pinch Check)</h3></summary>
<p><strong>Catatan:</strong> Pemeriksaan sudut ayun engsel pintu, penutup mesin, dan mekanisme lipat agar tepi daun tidak menjepit atau menabrak kusen.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menguji lintasan engsel dari tertutup hingga sudut buka penuh dan mendeteksi tabrakan tepi belakang daun.</p>
<h4>Poin bahasan</h4><p>Posisi sumbu pin terhadap bidang muka daun; sudut kritis pada tebal pelat t; jarak mundur (setback) atau chamfer pembebas tepi daun.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk pelat engsel tebal t dengan sumbu pin ber-offset h di depan bidang kontak, jarak radial terjauh sudut tepi belakang dari sumbu pin ialah R_sudut = sqrt(t^2 + h^2); chamfer atau celah tepi diperlukan agar tidak menabrak bidang sejajar berjarak h.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) Rakit daun tetap, pin, dan daun bergerak dengan Limit Angle mate (misal 0 hingga 120 derajat); (2) Aktifkan Collision Detection dan putar perlahan setiap 5 derajat; (3) Periksa sudut belakang pelat pada 45, 90, dan 120 derajat; (4) Jika bertabrakan, tambahkan celah tepi atau geser sumbu pin keluar.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pintu pelat baja tebal t = 6 mm memiliki sumbu engsel menonjol tepat di muka luar (h = 0 terhadap bidang sambung, sehingga sisi dalam berjarak t = 6 mm). Saat dibuka 90 derajat tanpa celah samping, sudut belakang menyapu R = 6 mm dan menembus kusen 1,8 mm. Celah pasang 2,5 mm di sisi engsel dan pergeseran sumbu pin keluar 2 mm membuat bukaan 120 derajat bebas tabrakan. Latihan: Uji ayunan 0–135 derajat dengan Collision Detection dan tentukan celah tepi minimum.</p>
<h4>Batas Cakupan</h4><p>Terbatas pada pemeriksaan tabrakan geometri engsel di CAD; beban lentur pin dibahas di Buku 23.</p>
<h4>Keterkaitan</h4><p>Menerapkan Collision Detection Bab 4 Subbab C dan berlanjut ke analisis celah aksial Subbab C.</p>
<h4>Kesalahan umum</h4><p>Kesalahan umum: menguji engsel hanya pada 0 derajat (tertutup) dan 90 derajat (terbuka), padahal tabrakan terbesar kerap terjadi pada 30 hingga 60 derajat saat diagonal tebal pelat melewati bidang kusen.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); Autodesk (2026).</p>
</details>
<details>
<summary><h3>C. Analisis Tumpukan Celah Aksial (Axial Endplay Stack-Up) pada Poros</h3></summary>
<p><strong>Catatan:</strong> Menghitung akumulasi toleransi panjang komponen sepanjang sumbu poros agar tidak terjepit saat dirakit.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung celah aksial total minimum dan maksimum (worst-case stack-up) pada rangkaian komponen satu poros.</p>
<h4>Poin bahasan</h4><p>Rantai dimensi aksial tertutup (tolerance loop); komponen pendorong ke kanan (+) dan penahan ke kiri (-); selisih celah nominal, minimum, dan maksimum.</p>
<h4>Definisi &amp; notasi</h4><p>Pada rantai dimensi tertutup sepanjang sumbu poros, dimensi penambah A_i (+/- tol_A_i) dan pengurang B_j (+/- tol_B_j) menghasilkan celah aksial nominal G_nom = sum(A_i) - sum(B_j), minimum G_min = G_nom - sum(tol), dan maksimum G_max = G_nom + sum(tol).</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) Gambar loop dimensi aksial dari bahu poros ke alur ring penahan (circlip); (2) Daftar komponen: jarak bahu ke alur A_1, lebar bantalan B_1, spacer B_2, dan ring B_3; (3) Hitung G_min dan G_max dengan metode worst-case; (4) Pastikan G_min >= 0 untuk mencegah macet aksial (axial binding).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Jarak bahu poros ke dinding dalam alur circlip A_1 = 42,50 +/- 0,15 mm. Bantalan B_1 = 14,00 +/- 0,06 mm, spacer B_2 = 26,00 +/- 0,10 mm, dan ring shim B_3 = 2,00 +/- 0,05 mm. G_nom = 42,50 - (14,00 + 26,00 + 2,00) = 0,50 mm. Total toleransi = 0,15 + 0,06 + 0,10 + 0,05 = 0,36 mm. Jadi G_min = 0,50 - 0,36 = +0,14 mm (aman, tidak terjepit) dan G_max = 0,50 + 0,36 = +0,86 mm. Latihan: Ulangi hitungan dengan toleransi spacer +/- 0,30 mm dan evaluasi axial binding.</p>
<h4>Batas Cakupan</h4><p>Membahas worst-case stack-up linear satu sumbu dalam perakitan digital; toleransi statistik RSS/Monte Carlo lanjutan di luar cakupan buku ini.</p>
<h4>Keterkaitan</h4><p>Melengkapi celah radial Subbab A dan terkait penentuan posisi alur ring pada studi kasus kotak roda gigi Bab 14.</p>
<h4>Kesalahan umum</h4><p>Kesalahan umum: merancang celah nominal G_nom = 0,10 mm tanpa menghitung akumulasi toleransi (+/- 0,36 mm), sehingga circlip tidak dapat masuk alur di bengkel.</p>
<p><strong>Sumber:</strong> ISO 286-1 (2010); Autodesk (2026); Schilling &amp; Shih (2026).</p>
</details>
<details>
<summary><h3>D. Ruang Bebas Perkakas Pemasangan (Tool Clearance) untuk Baut dan Mur</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membahas ruang bebas benda bergerak serta kunci pas, kunci sok, dan obeng saat perakitan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memeriksa ruang kunci sok dan kunci pas di sekitar kepala baut dan mur dengan silinder bantu CAD.</p>
<h4>Poin bahasan</h4><p>Diameter luar mata kunci sok standar (ISO/DIN); ruang ayun kunci pas; alat bantu virtual (dummy socket cylinder) bertanda Exclude from BOM untuk menguji akses.</p>
<h4>Definisi &amp; notasi</h4><p>Baut kepala segi enam ukuran kunci S dapat diputar dengan kunci sok berdiameter luar D_soket jika jari-jari bebas sekitar sumbu baut memenuhi R_bebas >= (D_soket / 2) + 2,0 mm sepanjang tinggi akses kunci.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) Daftar baut di sudut sempit atau dekat dinding vertikal; (2) Buat silinder dummy berdiameter D_soket, misalnya M10 dengan kunci S = 17 mm, D_soket ~ 25 mm, dan panjang 60 mm; (3) Sisipkan konsentris pada sumbu baut dengan status Envelope/Exclude from BOM; (4) Jalankan Interference Detection antara silinder dan dinding rumah.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Baut M10 (kunci S = 17 mm) berjarak 14,0 mm dari dinding. Silinder dummy kunci sok berdiameter 25 mm (jari-jari 12,5 mm) menyisakan 14,0 - 12,5 = 1,5 mm, terlalu sempit untuk dinding cor kasar atau soket berdinding tebal 26 mm. Jarak sumbu ke dinding dinaikkan menjadi 18,0 mm, memberi ruang aman 5,5 mm. Latihan: Uji akses kunci sok berdiameter 22 mm pada baut M8 dekat rusuk penguat.</p>
<h4>Batas Cakupan</h4><p>Membahas pemeriksaan akses perkakas manual standar pada model 3D; perencanaan ergonomi lini perakitan penuh di luar cakupan buku ini.</p>
<h4>Keterkaitan</h4><p>Memanfaatkan komponen Envelope Bab 4 Subbab F dan menjadi kriteria audit Bab 17.</p>
<h4>Kesalahan umum</h4><p>Kesalahan umum: menempatkan baut di sudut dinding dalam rumah cor, sehingga kunci sok tak dapat masuk di bengkel meski baut bisa dimodelkan di CAD.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); Autodesk (2026).</p>
</details>
<details>
<summary><h3>E. Validasi Gerak Rakitan dengan Motion Study Dasar atau Animation Controller</h3></summary>
<p><strong>Catatan:</strong> Simulasi gerak sederhana dengan motor putar atau penggerak linear di CAD untuk memeriksa kelancaran satu siklus penuh mekanisme.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyiapkan Motion Study dasar (Animation) pada rakitan poros atau engsel untuk memeriksa keselarasan gerak sepanjang siklus 360 derajat.</p>
<h4>Poin bahasan</h4><p>Pemasangan Rotary Motor atau Linear Actuator di modul Animation/Motion; durasi 0–5 detik; perekaman dan pemutaran ulang untuk mengamati celah komponen.</p>
<h4>Definisi &amp; notasi</h4><p>Motor putar berkecepatan konstan N (rpm) menempuh satu putaran (360 derajat) dalam T = 60 / N detik; pada frame rate f_fps, resolusi sudut per frame delta_theta = 360 / (T * f_fps).</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) Buka Motion Study / Animation pada rakitan bebas error mate; (2) Tambahkan Rotary Motor pada muka silindris poros penggerak dengan kecepatan rendah, misalnya N = 12 rpm, sehingga T = 5 detik untuk 1 putaran; (3) Atur 25 fps (delta_theta = 2,88 derajat/frame) dan jalankan Calculate; (4) Amati dari beberapa sudut kamera untuk memastikan bagian tidak tersangkut atau berbalik arah.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Poros engkol mekanisme penggeser berputar pada N = 15 rpm selama 4,0 detik, tepat 1 putaran penuh = 360 derajat. Pada 30 fps terdapat 120 posisi uji diskret dengan resolusi 3 derajat/frame. Di frame ke-45 (135 derajat), ujung batang penggerak hampir menyentuh bingkai bawah dengan jarak 2,2 mm. Latihan: Buat animasi 1 putaran penuh pada poros engkol atau engsel dan periksa jarak minimum.</p>
<h4>Batas Cakupan</h4><p>Terbatas pada pemeriksaan visual gerak kinematik dasar di CAD; analisis gaya reaksi dinamis, percepatan, dan torsi inersia penuh termasuk cakupan Buku 58.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 10 dengan verifikasi dinamis hasil Bab 3–4 serta menjadi bekal pengujian Bab 14 dan Bab 17.</p>
<h4>Kesalahan umum</h4><p>Kesalahan umum: kecepatan terlalu tinggi, misalnya 600 rpm pada animasi 25 fps, membuat tiap frame melompat 144 derajat dan melewati titik tabrakan kritis.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); Autodesk (2026).</p>
</details>
</details>

<details>
<summary><h2>Bab 11: Kesalahan Mate Berlebih dan Rakitan Terkunci Mati yang Lazim Terjadi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas diagnosis dan pemulihan rakitan yang mengalami over-constrained mates atau konflik geometri sehingga solver gagal konvergen.</p>
<details>
<summary><h3>A. Anatomi Over-Constrained Mates: Konflik Merah vs Konflik Kuning</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membedakan dua tingkat kesalahan mate di pohon fitur CAD.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan error merah (kontradiksi geometris tak terselesaikan) dan warning kuning (redundan tetapi masih dapat dipenuhi).</p>
<h4>Poin bahasan</h4><p>Indikator merah (+) / tanda silang merah (tidak konsisten); tanda seru kuning (redundan); prioritas penanganan konflik.</p>
<h4>Definisi &amp; notasi</h4><p>Konflik merah terjadi saat persamaan kendala mate tak memiliki solusi, misalnya jarak dua sumbu 50,00 mm dipaksa konsentris dengan jarak 50,10 mm. Konflik kuning mengulang kendala yang ada.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) Buka folder Mates; (2) Periksa mate merah karena memblokir pembaruan posisi; (3) Gunakan MateXpert atau View Mate Errors untuk melihat muka bertabrakan; (4) Tangani warning kuning setelah error merah bersih.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pelat dengan dua lubang berjarak 100,00 mm dirakit ke rangka dengan jarak 100,20 mm memakai dua mate Concentric. Mate kedua menyala merah karena selisih 0,20 mm tak dapat dipenuhi benda kaku. Latihan: Identifikasi satu error merah dan satu warning kuning pada rakitan uji.</p>
<h4>Batas Cakupan</h4><p>Membahas konflik mate geometris di CAD; tegangan akibat paksaan perakitan dibahas pada Buku 23.</p>
<h4>Keterkaitan</h4><p>Menindaklanjuti analisis DOF Bab 3 dan menjadi langkah awal isolasi konflik pada Subbab B.</p>
<h4>Kesalahan umum</h4><p>Jangan biarkan warning kuning menumpuk di pohon fitur hingga revisi kecil memicu kegagalan berantai.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); Autodesk (2026).</p>
</details>
<details>
<summary><h3>B. Isolasi Konflik dengan Suppress Mates Bertahap dan MateXpert</h3></summary>
<p><strong>Catatan:</strong> Subbab ini mencari mate penyebab konflik tanpa menghapus semua mates.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengisolasi mate penyebab konflik dengan Suppress bertahap dan diagnostik otomatis.</p>
<h4>Poin bahasan</h4><p>Pilih komponen bermasalah lalu View Mates; gunakan binary-search suppress dan MateXpert untuk mengelompokkan subset mate yang bertentangan.</p>
<h4>Definisi &amp; notasi</h4><p>Jika himpunan mate M dengan k kendala berkonflik, isolasi biner membagi mate aktif menjadi dua separuh berulang kali untuk menemukan pemicu dalam O(log2 k) langkah.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) Klik kanan folder Mates dan jalankan Diagnose / MateXpert; (2) Jika belum jelas, tekan (Suppress) setengah bagian terakhir mates komponen bermasalah; (3) Jika konflik hilang, pemicu ada di setengah yang ditekan; ulangi hingga tersisa 1 mate; (4) Edit atau hapus mate itu.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Rakitan berisi 40 mates mengalami error merah setelah revisi part. MateXpert mendeteksi subset 3 mates: Coincident12, Concentric18, dan Parallel4. Menekan Parallel4 menghilangkan error. Latihan: Temukan 1 mate konflik di antara 12 mates dengan suppress bertahap.</p>
<h4>Batas Cakupan</h4><p>Terbatas pada diagnostik mates statis; konflik kontak dinamis dalam simulasi gerak dibahas pada Buku 58.</p>
<h4>Keterkaitan</h4><p>Melanjutkan identifikasi warna error pada Subbab A dan diikuti penghapusan mate duplikat pada Subbab C.</p>
<h4>Kesalahan umum</h4><p>Jangan langsung menekan Delete pada mate merah pertama; mate itu mungkin benar dan penyebabnya mate baru.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); Autodesk (2026).</p>
</details>
<details>
<summary><h3>C. Mengatasi Mate Duplikat dan Double-Concentric pada Dua Lubang Sejajar</h3></summary>
<p><strong>Catatan:</strong> Kasus ini sering memicu error: dua mate konsentris dipasang pada pasangan lubang dengan jarak berbeda.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengganti double-concentric yang rapuh dengan satu Concentric dan satu Parallel/Slot/Width.</p>
<h4>Poin bahasan</h4><p>Dua Concentric memaksa jarak lubang sama persis 0,0000 mm. Substitusi aman: 1 Concentric (mengunci T_x, T_y) + 1 Parallel tepi atau Plane-to-Axis Coincident (hanya mengunci R_z).</p>
<h4>Definisi &amp; notasi</h4><p>Dua mate Concentric mengunci 4 + 4 = 8 DOF pada benda kaku dengan hanya 6 DOF, sehingga ada 2 kendala berlebih (over-constraint) pada jarak antar-sumbu L.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) Pasang Concentric pada lubang patokan utama (datum hole A); (2) Untuk lubang kedua B, gunakan Coincident antara sumbu lubang dan bidang tengah part, atau Parallel tepi pelat; (3) Ubah jarak lubang part sebesar 0,5 mm dan pastikan rakitan tidak error.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pelat tutup dengan 2 lubang baut berjarak 80 mm dipasang ke rumah. Lubang 1 memakai Concentric + Coincident muka; lubang 2 memakai Coincident antara sumbunya dan bidang tengah memanjang rumah. Saat jarak lubang rumah menjadi 80,5 mm, pelat tetap terpasang tanpa error merah. Latihan: Ubah rakitan double-concentric menjadi 1 Concentric + 1 Plane-Axis Coincident.</p>
<h4>Batas Cakupan</h4><p>Membahas strategi pengikatan geometris CAD; desain lubang oval (slot) dan toleransi manufaktur dibahas pada Buku 21.</p>
<h4>Keterkaitan</h4><p>Menerapkan tabel reduksi DOF Bab 3 Subbab B dan mencegah error saat konfigurasi diubah pada Bab 6.</p>
<h4>Kesalahan umum</h4><p>Memasang Concentric pada ke-8 lubang flens dapat merusak rakitan jika satu lubang bergeser 0,01 mm.</p>
<p><strong>Sumber:</strong> FreeCAD Documentation (2025); Schilling &amp; Shih (2026).</p>
</details>
<details>
<summary><h3>D. Perbaikan Referensi Mate Hilang (Missing Reference) Pasca-Revisi Part</h3></summary>
<p><strong>Catatan:</strong> Memulihkan mate yang kehilangan referensi muka atau tepi setelah fitur file part dihapus atau direstrukturisasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memperbaiki mate dengan referensi hilang (dangling face/edge) melalui Replace Mate Entities tanpa merusak urutan pohon.</p>
<h4>Poin bahasan</h4><p>Penyebab Topological Naming Problem saat fillet/chamfer membelah muka; penggunaan Replace Mate Entities; pencegahan dengan bidang datum atau muka primitif awal.</p>
<h4>Definisi &amp; notasi</h4><p>Referensi hilang terjadi saat ID topologi entitas B-rep (Face_id atau Edge_id) pada berkas part berubah atau terhapus setelah pengeditan fitur, sehingga mate kehilangan pasangan.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) Klik mate bertanda warning kuning Missing Reference; (2) Pilih Edit Feature, lalu kotak merah referensi hilang; (3) Klik muka pengganti pada model (Replace Mate Entities); (4) Cegah pengulangan dengan memilih bidang datum utama part (Front/Top/Right) atau muka ekstrusi pertama.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Chamfer pada sudut pelat menghilangkan tepi tempat mate Coincident menempel dan memunculkan warning kuning. Melalui Edit Feature, ganti tepi dengan muka datar sisi pelat yang permanen. Latihan: Edit satu part untuk memicu missing reference pada rakitan, lalu pulihkan memakai Replace Mate Entities.</p>
<h4>Batas Cakupan</h4><p>Terbatas pada pemulihan referensi mate di level rakitan; pemodelan part tahan Topological Naming Problem dibahas pada Buku 21.</p>
<h4>Keterkaitan</h4><p>Melengkapi pencegahan kerusakan referensi Subbab C dan terkait stabilitas file di Bab 12.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan mate kuning missing reference karena komponen masih terlihat, padahal ikatannya sudah terlepas.</p>
<p><strong>Sumber:</strong> FreeCAD Documentation (2025); Schilling &amp; Shih (2026).</p>
</details>
<details>
<summary><h3>E. Aturan Emas Urutan dan Kebersihan Pohon Mates (Best Practices)</h3></summary>
<p><strong>Catatan:</strong> Subbab ini merangkum kaidah menyusun mates agar solver cepat, pohon mudah dibaca, dan tahan revisi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menerapkan standar penamaan, pengelompokan folder mates, dan urutan optimal pada rakitan.</p>
<h4>Poin bahasan</h4><p>Kelompokkan mates dalam subfolder (Mates_Rangka, Mates_Poros), namai mate penting, dan hindari rantai ikatan panjang jika dapat langsung ke komponen dasar.</p>
<h4>Definisi &amp; notasi</h4><p>Minimalkan kedalaman rantai ketergantungan mate D_chain dengan merujuk langsung ke komponen dasar P_base atau bidang utama rakitan agar mengurangi propagasi error.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) Namai mate variabel dengan jelas (misal `Sudut_Buka_Pintu`, `Langkah_Piston`); (2) Ikat komponen statis langsung ke P_base atau bidang utama, bukan berantai A -> B -> C -> D; (3) Kelompokkan mate pengikat dalam subfolder; (4) Pastikan indikator error dan warning di seluruh pohon berjumlah 0.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada rakitan meja dengan 4 kaki dan 1 rangka atas, ikat semua kaki langsung ke pelat rangka atas (kedalaman rantai = 1), bukan Kaki 2 ke Kaki 1 dan Kaki 3 ke Kaki 2. Jika Kaki 1 ditekan (Suppressed), Kaki 2 dan 3 tetap aman. Latihan: Susun 10 mates dalam 2 subfolder.</p>
<h4>Batas Cakupan</h4><p>Membahas organisasi pohon fitur dalam satu berkas rakitan; konvensi penamaan berkas dan sistem folder dibahas pada Bab 12.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 11 dan menjadi standar mutu untuk studi kasus pompa Bab 17.</p>
<h4>Kesalahan umum</h4><p>Mengikat baut atau braket ke tepi komponen kecil yang sering dihapus saat revisi dapat meruntuhkan rantai mate.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); Autodesk (2026).</p>
</details>
</details>

<details>
<summary><h2>Bab 12: Penamaan Komponen dan Struktur Folder Berkas Rakitan Satu Produk</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas arsitektur direktori file, konvensi penamaan berkas, dan pelacakan referensi file agar rakitan tidak pernah mengalami kesalahan File Not Found.</p>
<details>
<summary><h3>A. Arsitektur Struktur Folder Proyek Rakitan Satu Produk</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menguraikan direktori standar untuk memisahkan rakitan utama, sub-rakitan, part kustom, komponen baku, dan gambar kerja.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu merancang struktur folder proyek CAD lokal tanpa referensi file lintas folder acak.</p>
<h4>Poin bahasan</h4><p>Gunakan hierarki tunggal di bawah root proyek: `01_Assembly/`, `02_Subassemblies/`, `03_Custom_Parts/`, `04_Standard_Library/`, `05_Vendor_Parts/`, `06_Drawings/`, `07_Exports_PDF_STEP/`.</p>
<h4>Definisi &amp; notasi</h4><p>Struktur terisolasi memastikan seluruh jalur relatif (relative path) berkas berada di bawah direktori induk R_proj, sehingga pemindahan mempertahankan semua tautan.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) Buat folder induk `[KodeProyek]_[NamaProduk]`; (2) Buat subfolder rakitan, part kustom, komponen standar, dan gambar; (3) Pastikan file rakitan tidak menunjuk ke `Downloads/` atau `Desktop/`.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Proyek `PRJ-042_Pompa_Sentrifugal` menyimpan `ASM_Pompa_Utama.SLDASM` di `01_Assembly/`, 12 part kustom di `03_Custom_Parts/`, baut di `04_Standard_Library/`, dan gambar kerja di `06_Drawings/`. Saat folder `PRJ-042` dipindah dari drive D ke E, tautan tetap terbuka tanpa peringatan. Latihan: Tata ulang proyek rakitan uji ke struktur folder terisolasi.</p>
<h4>Batas Cakupan</h4><p>Terbatas pada manajemen folder workstation lokal tanpa server database; alur vault PDM dibahas di Bab 13 dan Buku 24.</p>
<h4>Keterkaitan</h4><p>Melengkapi pengamanan referensi library Bab 9 Subbab C dan menjadi dasar penamaan berkas Subbab B.</p>
<h4>Kesalahan umum</h4><p>Menyimpan rakitan di `Documents/`, baut di `Downloads/`, dan pelat tutup di `Desktop/` membuat file rusak saat dipindah.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); Autodesk (2026).</p>
</details>
<details>
<summary><h3>B. Konvensi Penamaan Berkas dan Kode Dokumen Anti-Duplikat</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menetapkan nama file part, sub-rakitan, dan drawing yang unik, konsisten, serta aman bagi sistem operasi dan skrip.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menerapkan skema nama berkas deterministik berbasis kode proyek dan nomor urut komponen, tanpa karakter bermasalah.</p>
<h4>Poin bahasan</h4><p>Format `[Tipe]-[KodeProyek]-[Nomor]-[NamaSingkat]` (misal `PRT-042-003-Poros_Utama.SLDPRT`); hindari spasi ganda dan karakter `\ / : * ? < > |`; samakan nama file part dan gambar 2D.</p>
<h4>Definisi &amp; notasi</h4><p>Setiap berkas proyek wajib memiliki nama unik N_file agar CAD tidak memuat part salah dari cache akibat nama sama, misalnya dua `Bracket.SLDPRT` di folder berbeda.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) Tetapkan prefiks tipe (`ASM` rakitan utama, `SUB` sub-rakitan, `PRT` part kustom, `STD` baku, `VND` vendor); (2) Gunakan `_` atau `-`; (3) Samakan nama Drawing dan model, misalnya `ASM-042-000-Pompa.SLDDRW` dan `ASM-042-000-Pompa.SLDASM`.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Dua file `Plate.SLDPRT` di sub-rakitan berbeda pada komputer yang sama dapat membuat CAD, yang memuat berkas berdasarkan nama di RAM, menampilkan pelat sub-rakitan pertama pada sub-rakitan kedua. Nama `PRT-042-011-Pelat_Dasar.SLDPRT` dan `PRT-042-021-Pelat_Tutup.SLDPRT` menghilangkan konflik. Latihan: Namai ulang 5 file komponen dengan prefiks dan nomor urut.</p>
<h4>Batas Cakupan</h4><p>Membahas nama berkas proyek lokal; penomoran otomatis berbasis serial generator PDM dibahas di Buku 24.</p>
<h4>Keterkaitan</h4><p>Mendukung pencegahan kehilangan referensi Subbab C dan sinkron dengan kode Part Number BOM Bab 7.</p>
<h4>Kesalahan umum</h4><p>Hindari nama generik seperti `Part1.SLDPRT`, `Base.SLDPRT`, atau `Revision_Final_v2_Fix.SLDPRT`.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); Autodesk (2026).</p>
</details>
<details>
<summary><h3>C. Mengganti Nama dan Memindahkan File Rakitan Secara Aman (CAD Rename vs Windows Explorer)</h3></summary>
<p><strong>Catatan:</strong> Rename file part lewat Windows Explorer memutus tautan rakitan; subbab ini menjelaskan cara aman.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengganti nama dan memindahkan berkas part atau sub-rakitan dengan utilitas CAD agar referensi rakitan dan drawing otomatis diperbarui.</p>
<h4>Poin bahasan</h4><p>Bahaya rename melalui file manager OS; penggunaan SOLIDWORKS File Utilities / Pack and Go / Design Assistant / Save As with References; pembaruan tautan drawing.</p>
<h4>Definisi &amp; notasi</h4><p>Berkas rakitan menyimpan pointer internal berupa nama dan jalur file anak. Mengubah nama file anak di luar CAD memutus pointer dan mengubah status menjadi Suppressed / Missing File.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) Tutup semua file di sesi CAD atau buka berkas induk; (2) Gunakan fitur Rename CAD, misalnya SOLIDWORKS File Utilities -> Rename atau Rename di FeatureManager dengan Update Where Used; (3) Centang pembaruan dokumen rakitan dan drawing terkait (`Update where used`); (4) Buka kembali rakitan dan drawing untuk memastikan tidak ada file hilang.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Ubah `Cover.SLDPRT` menjadi `PRT-042-005-Tutup_Bantalan.SLDPRT`. Rename di Windows Explorer membuat `ASM_Pompa.SLDASM` dan `PRT-042-005.SLDDRW` gagal menemukannya. SOLIDWORKS Rename + Update Where Used pada folder `PRJ-042` mengarahkan kedua dokumen induk ke nama baru. Latihan: Ganti nama satu file part dengan utilitas CAD dan verifikasi rakitan terbuka tanpa error.</p>
<h4>Batas Cakupan</h4><p>Terbatas pada rename berkas di penyimpanan lokal; manajemen check-out/rename di server PDM dibahas pada Buku 24.</p>
<h4>Keterkaitan</h4><p>Mengamankan konvensi nama Subbab B dan menyiapkan pengemasan pada Bab 19.</p>
<h4>Kesalahan umum</h4><p>Menyalin dan mengganti nama file di Windows Explorer lalu menimpa isinya dapat membuat internal ID atau referensi gambar kedua file tertukar.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); Autodesk (2026).</p>
</details>
<details>
<summary><h3>D. Audit Daftar Referensi Berkas (Find References) dan Pembersihan File Yatim</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membahas pemeriksaan semua berkas yang benar-benar dipakai rakitan sebelum diarsipkan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memeriksa seluruh file anak yang dirujuk rakitan dan mengidentifikasi file tidak terpakai (orphan files) di folder proyek.</p>
<h4>Poin bahasan</h4><p>Alat File -> Find References; pemeriksaan kolom Folder Path untuk memastikan jalur berada di folder proyek; pemindahan file uji coba yang tak terpakai ke `99_Archive/`.</p>
<h4>Definisi &amp; notasi</h4><p>Folder proyek bersih jika himpunan berkas aktif F_folder sama dengan himpunan berkas yang dilaporkan Find References F_ref (F_folder == F_ref).</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) Buka rakitan utama dan jalankan File -> Find References; (2) Periksa kolom In Folder untuk setiap baris part dan sub-rakitan; (3) Catat jalur ke folder proyek lain atau drive jaringan lama; (4) Pindahkan part sisa percobaan yang tak tercantum di Find References ke subfolder arsip agar tidak membingungkan tim produksi.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: `03_Custom_Parts/` berisi 18 file, tetapi Find References pada rakitan final hanya menggunakan 14. Empat file lainnya adalah desain lama yang sudah diganti. Pindahkan ke `99_Archive/` agar folder produksi hanya berisi tepat 14 file aktif. Latihan: Jalankan Find References pada rakitan Anda dan pastikan semua jalur berada dalam satu folder proyek.</p>
<h4>Batas Cakupan</h4><p>Hanya membahas audit referensi berkas lokal untuk satu rakitan utama; audit ratusan proyek dilakukan di sistem PDM pada Buku 24.</p>
<h4>Keterkaitan</h4><p>Menjadi gerbang pemeriksaan kebersihan berkas sebelum diarsipkan atau dikemas pada Bab 19 Subbab B.</p>
<h4>Kesalahan umum</h4><p>Membiarkan file part lama yang sudah diganti di folder kerja aktif dapat membuat teknisi CAM atau bengkel memproduksi komponen versi usang secara tidak sengaja.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); Autodesk (2026).</p>
</details>
<details>
<summary><h3>E. Penanganan Pengulangan Instans Komponen (Instance Numbering &amp; Mirror/Derived Parts)</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membedakan instans berulang dari part yang sama dan komponen cerminan (Mirror Component) yang memerlukan berkas baru.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menentukan apakah komponen cukup disisipkan berulang (instans `<1>, <2>`) atau memerlukan berkas lawan/simetri baru (`Left` vs `Right`).</p>
<h4>Poin bahasan</h4><p>Notasi instans `<1>`, `<2>` pada pohon rakitan; Mirror Component mode Orientasi saja untuk part simetris vs Create Opposite-Hand Version untuk part asimetris; sufiks `_LH` dan `_RH` untuk part lawan.</p>
<h4>Definisi &amp; notasi</h4><p>Komponen asimetris yang dicerminkan terhadap bidang simetri memerlukan berkas part baru, misalnya `PRT-042-008_RH`, dan baris BOM terpisah jika tidak dapat dipertukarkan melalui rotasi 3D murni (kiralitas).</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) Uji apakah komponen kiri dapat diputar 180 derajat menjadi kanan; (2) Jika ya (simetris), gunakan instans sama atau Mirror Component tanpa file baru; (3) Jika tidak (asimetris, misalnya braket tekuk kanan vs kiri), pilih Create Opposite-Hand Version dan simpan sebagai file baru bersufiks `_RH` atau `_LH`.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Braket bentuk L memiliki lubang pemasangan asimetris. Sisi kanan memerlukan Create Opposite-Hand Version agar lubang berada di sisi benar, menghasilkan file `Braket_LH` (Qty = 1) dan `Braket_RH` (Qty = 1) pada BOM, bukan satu file `Braket` (Qty = 2). Latihan: Lakukan Mirror Component pada part asimetris dengan opsi Opposite-Hand Version dan periksa hasil di BOM.</p>
<h4>Batas Cakupan</h4><p>Hanya membahas pencerminan komponen di lingkungan rakitan; pemodelan fitur Mirror body dalam satu part dibahas di Buku 21.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 12 dan mencegah salah hitung kuantitas komponen simetris/asimetris pada BOM Bab 7.</p>
<h4>Kesalahan umum</h4><p>Memilih orientasi saja saat mencerminkan braket asimetris membuatnya tampak mirip di layar, tetapi braket kiri tidak dapat dipasang di sisi kanan bengkel.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); Autodesk (2026).</p>
</details>
</details>

<details>
<summary><h2>Bab 13: Hubungan Rakitan Digital dengan Manajemen Data Buku 24</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan antarmuka dan batas pemisahan antara pekerjaan perakitan digital di workstation lokal (cakupan Buku 22) dengan tata kelola data terpusat PDM/PLM (cakupan Buku 24).</p>
<details>
<summary><h3>A. Batas Kerja Perancang Rakitan Lokal vs Sistem PDM/PLM Terpusat</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memetakan serah terima data dari desainer CAD di Buku 22 ke sistem manajemen data produk di Buku 24.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan tugas CAD lokal (mates, interferensi, BOM lokal) dari PDM/PLM (vault, check-in/out, workflow persetujuan).</p>
<h4>Poin bahasan</h4><p>Keluaran siap PDM dari Buku 22: rakitan bersih 0 error, BOM tervalidasi, metadata lengkap; tanggung jawab Buku 24: kontrol versi, kunci akses bersamaan, dan rilis perusahaan.</p>
<h4>Definisi &amp; notasi</h4><p>Integrasi Buku 22 -> Buku 24 berlangsung saat serah terima paket terverifikasi. Buku 22 menjamin kebenaran geometris dan struktural rakitan; Buku 24 menjamin ketertelusuran revisi dan hak akses multi-pengguna.</p>
<h4>Rumus &amp; prosedur</h4><p>Persiapan serah terima: (1) Pastikan semua mates bersih tanpa error merah/kuning; (2) Pastikan file berada dalam folder terisolasi tanpa jalur luar; (3) Lengkapi metadata wajib tiap part; (4) Serahkan paket kepada pengelola vault PDM.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Sebelum mengunggah rakitan kotak roda gigi ke vault PDM perusahaan, pastikan 100% file kustom mengikuti konvensi nama baku dan properti `PartNo`, `Material`, serta `Author` terisi. Mesin pengindeks PDM di Buku 24 langsung membaca kartu data tanpa edit manual. Latihan: Susun daftar periksa 5 poin kesiapan rakitan sebelum masuk vault PDM.</p>
<h4>Batas Cakupan</h4><p>Membahas kesiapan paket rakitan dari sisi pengguna CAD; instalasi, administrasi server, dan konfigurasi workflow PDM/PLM dibahas di Buku 24.</p>
<h4>Keterkaitan</h4><p>Menghubungkan disiplin struktur folder Bab 12 dengan kebutuhan metadata otomatis pada Subbab B.</p>
<h4>Kesalahan umum</h4><p>Mengunggah folder proyek berisi file duplikat dan tautan rusak ke server PDM dapat mencemari database perusahaan.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); Autodesk (2026).</p>
</details>
<details>
<summary><h3>B. Standarisasi Properti Kustom (Custom Properties) untuk Pengindeksan PDM dan ERP</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membahas pengisian metadata file part dan rakitan agar terbaca langsung oleh kartu data PDM dan sistem ERP.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengonfigurasi Custom Properties baku (PartNo, Description, Material, Finish, Weight, Revision) pada model rakitan dan komponennya.</p>
<h4>Poin bahasan</h4><p>Custom Properties vs Configuration-Specific Properties; penautan otomatis nilai ke massa dan material CAD; konsistensi nama kunci (case-sensitive) antara CAD, BOM, dan PDM.</p>
<h4>Definisi &amp; notasi</h4><p>Metadata CAD berupa pasangan kunci-nilai (K_prop, V_prop). Agar terindeks otomatis oleh PDM, nama kunci K_prop harus persis sama dengan pemetaan variabel di database tujuan.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) Buka File -> Properties pada rakitan dan part; (2) Di tab Configuration Specific, tambahkan kunci baku: `PartNo`, `Description`, `Material`, `Mass`, `Revision`, `MakeOrBuy`; (3) Tautkan `Material` dan `Mass` ke variabel sistem CAD agar selalu mutakhir; (4) Verifikasi melalui Property Tab Builder atau tabel BOM.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Isi properti `MakeOrBuy` dengan `Make` untuk 8 part permesinan dan `Buy` untuk 12 komponen katalog. Sistem PDM dan ERP hilir dapat langsung memisahkan perintah kerja bengkel dari permintaan pembelian tanpa pengetikan ulang. Latihan: Lengkapi 6 medan Custom Properties pada 3 komponen rakitan dan tampilkan di kolom BOM.</p>
<h4>Batas Cakupan</h4><p>Terbatas pada pengisian properti dalam berkas CAD; pembuatan skema database dan Data Card PDM dibahas di Buku 24.</p>
<h4>Keterkaitan</h4><p>Memperluas pemetaan properti BOM Bab 7 Subbab A untuk integrasi sistem pada Subbab C.</p>
<h4>Kesalahan umum</h4><p>Menulis `Part_Number` pada sebagian file dan `PartNo` pada lainnya memecah kolom BOM dan PDM serta menghasilkan banyak sel kosong.</p>
<p><strong>Sumber:</strong> ISO 7573 (2008); ISO 6433 (2012); Schilling &amp; Shih (2026).</p>
</details>
<details>
<summary><h3>C. Siklus Status Dokumen (In Work vs Released) dan Pembekuan Referensi</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menjelaskan dampak perubahan status komponen dari In Work ke Released pada rakitan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memahami implikasi penguncian status Released pada komponen standar dan sub-rakitan.</p>
<h4>Poin bahasan</h4><p>Siklus hidup: In Work (dapat diedit), Under Review (terkunci sementara), Released (baca-saja/beku), Obsolete; geometri part Released hanya boleh diubah dengan menaikkan revisi.</p>
<h4>Definisi &amp; notasi</h4><p>Komponen Released bersifat immutable (tak dapat diubah pada revisi aktif); modifikasi geometri wajib melalui revisi baru (Rev A -> Rev B) agar rakitan lama tidak rusak.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) Periksa status komponen proyek terdahulu sebelum digunakan; (2) Jangan mengubah dimensi file part Released untuk proyek baru; (3) Jika bentuk berubah, gunakan Save As / Copy dengan nomor Part baru atau ajukan revisi resmi untuk memperbaiki desain lama.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Poros `PRT-010-003` Rev A sudah dirilis dan dipakai di 3 mesin terjual. Jika desainer memanjangkannya 10 mm langsung di file lama untuk mesin baru, ukuran mesin lama ikut berubah saat dibuka ulang. Solusi: buat file baru `PRT-042-003`. Latihan: Identifikasi 2 komponen rakitan yang layak berstatus Read-Only/Released, lalu uji efek penguncian filenya.</p>
<h4>Batas Cakupan</h4><p>Membahas disiplin penggunaan berkas rilis oleh perancang rakitan; otomasi transisi state di PDM dibahas pada Buku 24.</p>
<h4>Keterkaitan</h4><p>Melanjutkan pemisahan file Bab 12 dan terkait kebijakan revisi gambar Bab 16.</p>
<h4>Kesalahan umum</h4><p>Kesalahan umum adalah membuka paksa izin tulis (Remove Read-Only) pada komponen pustaka atau part proyek lama demi mempercepat perakitan baru.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); Autodesk (2026).</p>
</details>
<details>
<summary><h3>D. Menghindari Konflik Pengeditan Multi-Pengguna Sebelum Menggunakan PDM</h3></summary>
<p><strong>Catatan:</strong> Solusi sementara bagi tim kecil (2–4 orang) yang berbagi folder jaringan sebelum memiliki server PDM.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membagi kepemilikan sub-rakitan modular dan menerapkan penguncian tulis sementara (Read-Only / Lock) agar desainer tidak menimpa file rekan.</p>
<h4>Poin bahasan</h4><p>Bagi tanggung jawab per sub-rakitan (Desainer A mengerjakan S_1, Desainer B mengerjakan S_2); aktifkan peringatan file Read-Only dan koordinasikan pengeditan part milik rekan.</p>
<h4>Definisi &amp; notasi</h4><p>Tanpa check-out PDM, tim menjaga kolaborasi dengan partisi kepemilikan sub-rakitan: himpunan file yang boleh ditulis Desainer A (W_A) dan B (W_B) harus saling lepas (W_A intersect W_B = himpunan kosong).</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) Pecah rakitan induk menjadi sub-rakitan modular; (2) Desainer hanya membuka mode Write pada sub-rakitan dan part miliknya, sedangkan milik rekan dibuka Read-Only; (3) Perbarui rakitan induk setelah rekan menyimpan sub-rakitannya.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Dalam proyek konveyor 2 orang, Desainer 1 memegang `SUB-Rangka` dan `ASM-Utama`, Desainer 2 memegang `SUB-Penggerak`. Desainer 1 menyisipkan `SUB-Penggerak` ke `ASM-Utama` sebagai Read-Only, sehingga Desainer 2 dapat mengedit motor dan puli tanpa konflik. Latihan: Simulasikan hak baca-tulis pada 2 sub-rakitan di folder lokal.</p>
<h4>Batas Cakupan</h4><p>Protokol sementara untuk kolaborasi folder bersama; check-in/check-out sejati dibahas di Buku 24.</p>
<h4>Keterkaitan</h4><p>Memanfaatkan arsitektur sub-rakitan modular Bab 1 Subbab D dan struktur folder Bab 12.</p>
<h4>Kesalahan umum</h4><p>Dua orang membuka dan menyimpan rakitan utama yang sama di folder jaringan, sehingga pekerjaan orang pertama tertimpa orang kedua.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); Autodesk (2026).</p>
</details>
<details>
<summary><h3>E. Ringkasan Jembatan Transisi Menuju Buku 24 (PDM dan PLM)</h3></summary>
<p><strong>Catatan:</strong> Subbab ini merangkum kesiapan teknis rakitan digital sebelum mempelajari administrasi PDM/PLM.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memetakan topik perakitan digital Buku 22 ke fitur lanjutan Buku 24.</p>
<h4>Poin bahasan</h4><p>Matriks lingkup Buku 22 (geometri, mates, interferensi, BOM, gambar) dan Buku 24 (vault, revisi otomatis, workflow persetujuan, multi-site replication, integrasi PLM).</p>
<h4>Definisi &amp; notasi</h4><p>Kematangan data rakitan di akhir Buku 22 diukur dari 4 pilar lokal: struktur pohon bersih, 0 interferensi cacat, BOM tervalidasi ISO 7573, dan paket referensi portabel.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur transisi: (1) Audit status mates, interferensi, massa, BOM, dan gambar 2D; (2) Ekspor baseline BOM dan STEP AP242 sebagai catatan rilis awal; (3) Lanjut ke Buku 24 jika perlu kolaborasi lintas departemen dan pelacakan ECN.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Tim 3 orang mengelola 120 file rakitan. Saat berkembang menjadi 15 orang di dua kota, mereka mengimpor folder terstruktur ke PDM (Buku 24) tanpa merombak nama atau properti kustom. Latihan: Evaluasi proyek rakitan terhadap 4 pilar kesiapan PDM.</p>
<h4>Batas Cakupan</h4><p>Subbab ini menjadi peta jalan transisi; implementasi PDM/PLM tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 13 dan mengarahkan pembaca ke studi kasus kotak roda gigi Bab 14.</p>
<h4>Kesalahan umum</h4><p>Jangan memasang perangkat lunak PDM rumit sebelum tim menguasai penamaan file, metadata BOM, dan referensi dasar Buku 22.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); Autodesk (2026).</p>
</details>
</details>

<details>
<summary><h2>Bab 14: Studi Penutup: Rakitan Digital Kotak Roda Gigi Satu Tingkat Lengkap dengan BOM</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan seluruh teknik dari Bab 1 hingga Bab 13 dalam satu proyek terpadu: merakit kotak roda gigi (gearbox) satu tingkat lengkap hingga gambar kerja dan BOM.</p>
<details>
<summary><h3>A. Persiapan Arsitektur Proyek dan Komponen Kotak Roda Gigi</h3></summary>
<p><strong>Catatan:</strong> Menyiapkan struktur folder, daftar komponen kustom dan baku, serta strategi perakitan hibrid kotak roda gigi satu tingkat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyusun folder proyek kotak roda gigi dan mengidentifikasi komponen kustom maupun katalog.</p>
<h4>Poin bahasan</h4><p>Komponen kotak roda gigi satu tingkat: rumah bawah (grounded), rumah atas/tutup, poros masukan (pinion), poros keluaran, roda gigi lurus z_1 = 20 dan z_2 = 50 (rasio i = 2,5, modul m = 2,5 mm), 4 bantalan 6204, 2 pasak, 2 seal oli, pelat inspeksi, paking, dan 12 baut pengikat.</p>
<h4>Definisi &amp; notasi</h4><p>Jarak sumbu teoritis pasangan roda gigi lurus bermodul m dan bergigi z_1 serta z_2 adalah a = m * (z_1 + z_2) / 2.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) Hitung jarak sumbu: m = 2,5 mm, z_1 = 20, z_2 = 50, maka a = 2,5 * (20 + 50) / 2 = 87,50 mm; (2) Siapkan folder sesuai Bab 12; (3) Ground rumah bawah pada origin (0, 0, 0); (4) Pastikan jarak lubang dudukan bantalan rumah bawah 87,50 mm.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Rasio reduksi i = z_2 / z_1 = 50 / 20 = 2,50. Pada kecepatan poros masukan 1.500 rpm, poros keluaran berputar 1.500 / 2,50 = 600 rpm. Jarak sumbu 87,50 mm dikunci di master layout rumah bawah. Latihan: Verifikasi jarak 87,50 mm pada file rumah bawah dan kunci sebagai Grounded.</p>
<h4>Batas Cakupan</h4><p>Membahas perakitan digital dan verifikasi geometri kotak roda gigi; perhitungan kekuatan lentur gigi Lewis atau tegangan kontak AGMA di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Menerapkan Bab 1 dan Bab 12 serta menjadi fondasi pemasangan sub-rakitan poros di Subbab B.</p>
<h4>Kesalahan umum</h4><p>Membuat jarak lubang bantalan rumah bawah 87,0 mm, bukan 87,5 mm, sehingga roda gigi tidak bersinggungan tepat pada lingkaran jarak bagi.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); Autodesk (2026).</p>
</details>
<details>
<summary><h3>B. Perakitan Sub-Rakitan Poros Masukan dan Poros Keluaran dengan Standard Library</h3></summary>
<p><strong>Catatan:</strong> Perakitan dua sub-rakitan modular, poros masukan dan keluaran, lengkap dengan roda gigi, pasak, bantalan, serta circlip.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu merakit sub-rakitan poros dengan mates konsentris, bahu poros koinsiden, dan alur pasak selaras tanpa error.</p>
<h4>Poin bahasan</h4><p>Pemasangan pasak (key) pada alur poros dan hub roda gigi dengan mate Width/Coincident; 2 bantalan bola 6204 dan circlip penahan dari Standard Library; verifikasi axial endplay.</p>
<h4>Definisi &amp; notasi</h4><p>Dalam sub-rakitan poros, roda gigi dan pasak terkunci penuh terhadap poros (0 DOF relatif), sedangkan ring luar bantalan boleh memiliki 1 DOF rotasi aksial terhadap ring dalam.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) Buat `SUB-Poros_Masukan`; (2) Kunci poros pada origin; (3) Sejajarkan pasak dengan alur memakai Coincident pada dasar alur dan Width pada sisi pasak; (4) Pasang roda gigi z_1 konsentris ke poros, sejajarkan alur pasak dengan pasak, lalu rapatkan ke bahu poros; (5) Pasang kedua bantalan 6204 dan circlip penahan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Dudukan bantalan poros keluaran berdiameter 20 mm menerima 2 bantalan 6204 (20 x 47 x 14 mm). Ring dalam menempel pada bahu poros (Coincident); roda gigi z_2 (diameter luar = m * (z_2 + 2) = 2,5 * 52 = 130 mm) diikat pasak 6 x 6 x 28 mm. Latihan: Rakit kedua sub-rakitan poros dan periksa celah aksial dengan metode Bab 10 Subbab C.</p>
<h4>Batas Cakupan</h4><p>Membahas perakitan CAD sub-rakitan poros; pemilihan bantalan berdasarkan beban radial/aksial dibahas pada elemen mesin.</p>
<h4>Keterkaitan</h4><p>Menerapkan Bab 1 Subbab D, Bab 2, dan Bab 9, lalu menyiapkan pemasangan ke rumah kotak roda gigi di Subbab C.</p>
<h4>Kesalahan umum</h4><p>Tidak menyelaraskan alur pasak roda gigi dengan pasak poros membuat pasak menembus badan roda gigi dan baru terdeteksi saat Interference Detection.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); Autodesk (2026).</p>
</details>
<details>
<summary><h3>C. Integrasi Rumah Atas, Sub-Rakitan Poros, dan Gear Mate Sederhana</h3></summary>
<p><strong>Catatan:</strong> Pemasangan sub-rakitan poros ke rumah bawah, penutupan rumah atas dengan baut, dan penyambungan putaran roda gigi memakai Gear Mate.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengintegrasikan modul ke rakitan induk kotak roda gigi dan menguji rasio putar 2,5:1 dengan Gear Mate.</p>
<h4>Poin bahasan</h4><p>Pemasangan sub-rakitan poros secara Flexible atau pada posisi putar terukur; pemasangan paking dan rumah atas; 12 baut flens via Pattern-Driven Component Pattern; Gear Mate rasio 20:50.</p>
<h4>Definisi &amp; notasi</h4><p>Gear Mate pada dua silinder pitch berdiameter d_1 = m * z_1 dan d_2 = m * z_2 menetapkan rasio kecepatan sudut omega_1 / omega_2 = -z_2 / z_1 = -2,50, dengan arah putar berlawanan.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) Sisipkan kedua sub-rakitan poros ke rakitan induk dan ikat ring luar bantalan secara konsentris ke rumah bawah; (2) Tambahkan Mechanical Mate -> Gear dengan rasio 50 : 20 (atau diameter 125 mm : 50 mm); (3) Putar poros masukan, pastikan gigi pinion masuk ke celah roda gigi besar tanpa tabrakan; (4) Pasang paking, rumah atas, dan pola baut pengikat.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Dengan Gear Mate 20:50 aktif, putaran poros masukan 180 derajat menghasilkan putaran poros keluaran 180 / 2,5 = 72 derajat ke arah berlawanan. Gigi pinion dan roda gigi keluaran tetap sinkron tanpa tumpang tindih. Latihan: Terapkan Gear Mate 20:50 dan verifikasi putaran poros keluaran dengan Measure Angle.</p>
<h4>Batas Cakupan</h4><p>Mencakup Gear Mate rasio konstan untuk verifikasi visual dan posisi; analisis kontak dinamik gigi involut dan efisiensi pelumasan dibahas pada Buku 58.</p>
<h4>Keterkaitan</h4><p>Mengintegrasikan Bab 2, Bab 3, dan Bab 9, lalu diuji tabrakan penuh pada Subbab D.</p>
<h4>Kesalahan umum</h4><p>Memasang baut penutup rumah sebelum menyelaraskan fase gigi pinion dan roda gigi besar dapat membuat semua gigi bertabrakan saat Interference Detection dijalankan.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); Autodesk (2026).</p>
</details>
<details>
<summary><h3>D. Audit Interferensi Penuh, Clearance Dinding Rumah, dan Pengujian Gerak</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menguji seluruh pasangan komponen dalam kotak roda gigi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memastikan rakitan kotak roda gigi memiliki 0 interferensi cacat desain dan ruang bebas aman antara ujung gigi dan dinding rumah.</p>
<h4>Poin bahasan</h4><p>Interference Detection penuh dengan mengabaikan ulir baut disengaja; Clearance Verification antara diameter luar roda gigi besar (130 mm) dan dinding rumah; uji akses kunci sok pada 12 baut flens.</p>
<h4>Definisi &amp; notasi</h4><p>Celah radial minimum antara ujung puncak gigi roda gigi besar (D_a2 = 130 mm) dan dinding rumah bawah (R_dalam) harus memenuhi c_dinding >= d_safe, umumnya >= 5,0 mm untuk sirkulasi oli dan toleransi coran.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) Jalankan Interference Detection pada seluruh rakitan induk; (2) Selesaikan tabrakan solid selain ulir kosmetik; (3) Ukur jarak bersih minimum ujung gigi z_2 ke dasar dan dinding samping rumah; (4) Uji akses kunci sok pada baut dekat leher bantalan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Diameter luar roda gigi z_2 130 mm (jari-jari 65 mm). Dengan radius rongga dalam rumah bawah 72 mm, celah radial = 72 - 65 = 7,0 mm, aman karena >= 5,0 mm. Interference Detection menemukan baut M8 terlalu panjang 4 mm hingga menyentuh dasar lubang buntu; panjangnya diubah dari 30 mm menjadi 25 mm sehingga V_int = 0 mm^3. Latihan: Jalankan Interference Detection dan Clearance Verification pada rakitan kotak roda gigi.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas analisis termal pemanasan oli atau getaran rumah kotak roda gigi, yang dibahas pada Buku 23 dan buku getaran mekanik.</p>
<h4>Keterkaitan</h4><p>Menerapkan metode Bab 4 dan Bab 10 pada produk nyata sebelum membuat BOM dan gambar kerja pada Subbab E.</p>
<h4>Kesalahan umum</h4><p>Mengaktifkan Treat Subassemblies as Components saat mengecek interferensi dapat membuat tabrakan di dalam sub-rakitan poros terlewat.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); Autodesk (2026).</p>
</details>
<details>
<summary><h3>E. Generasi Exploded View, Indented BOM, dan Ekspor Tabel Pengadaan</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menyusun tampak ledakan kotak roda gigi dan mengekstrak Indented BOM serta Parts Only BOM untuk pengadaan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membuat tampak ledakan multi-langkah kotak roda gigi dan mengekspor Indented BOM serta Parts Only BOM ke Excel tanpa selisih massa.</p>
<h4>Poin bahasan</h4><p>Exploded View 8 langkah dengan garis jejak; Indented BOM menampilkan sub-rakitan poros 1.1, 1.2, sedangkan Parts Only BOM menjumlahkan 4 buah bantalan 6204; validasi massa total.</p>
<h4>Definisi &amp; notasi</h4><p>Parts Only BOM memuat total bantalan 6204 dari sub-rakitan masukan (2 buah) dan keluaran (2 buah): Q_6204 = 2 + 2 = 4 buah.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) Buat Exploded View kotak roda gigi (baut -> rumah atas -> paking -> sub-rakitan poros -> Reuse Subassembly Explode); (2) Pasang garis jejak pada sumbu poros dan 2 baut sudut; (3) Buat Indented BOM untuk perakitan dan Parts Only BOM untuk pembelian; (4) Ekspor ke Excel dan cocokkan massa total dengan Mass Properties.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Parts Only BOM memuat 14 baris item unik dan total 31 buah komponen: 12 baut M8x25, 12 ring, 4 bantalan 6204, 2 pasak, 2 seal, 2 poros, 2 roda gigi, 2 rumah, 1 paking. Massa Excel 16,84 kg, sesuai Mass Properties CAD 16,84 kg. Latihan: Ekspor Parts Only BOM ke XLSX dan verifikasi jumlah bantalan 6204 = 4 buah.</p>
<h4>Batas Cakupan</h4><p>Hanya mencakup Engineering BOM dan ekspor tabel; penjadwalan pembelian serta MRP pabrik di luar cakupan buku ini.</p>
<h4>Keterkaitan</h4><p>Menggabungkan Bab 5 dan Bab 7 pada kasus terpadu, lalu berlanjut ke gambar kerja Subbab F.</p>
<h4>Kesalahan umum</h4><p>Melupakan paking atau seal oli dalam BOM karena tersembunyi di dalam rumah.</p>
<p><strong>Sumber:</strong> ISO 7573 (2008); ISO 6433 (2012); Schilling &amp; Shih (2026).</p>
</details>
<details>
<summary><h3>F. Pembuatan Lembar Gambar Kerja Rakitan Kotak Roda Gigi Sesuai ISO 6433 dan ISO 7573</h3></summary>
<p><strong>Catatan:</strong> Proyek kotak roda gigi ini menghasilkan gambar kerja 2D dua lembar: potongan utama serta tampak ledakan + BOM, siap dirilis sebagai PDF.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membuat gambar kerja rakitan kotak roda gigi dua lembar berstandar ISO, lengkap dengan balon, pengecualian arsiran poros/baut, dan kop.</p>
<h4>Poin bahasan</h4><p>Lembar 1: Potongan utama melalui sumbu kedua poros dan dimensi antarmuka (jarak sumbu 87,50 mm, tinggi poros, pola baut kaki); Lembar 2: Tampak ledakan, tabel BOM ISO 7573, balon ISO 6433, dan ekspor PDF vektor.</p>
<h4>Definisi &amp; notasi</h4><p>Gambar kerja layak rilis bila 14 item BOM masing-masing memiliki balon 1-ke-1, poros/pasak/baut tidak diarsir pada potongan, dan skala cetak tercantum pada kop ISO 7200.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) Buat Drawing A2 dua lembar; (2) Pada Lembar 1, buat Section View melalui sumbu masukan dan keluaran (Offset Section), kecualikan poros, pasak, dan baut dari arsiran, lalu beri dimensi overall dan mounting; (3) Pada Lembar 2, tampilkan Exploded View, tabel BOM, dan balon pada Magnetic Lines; (4) Audit Bab 8 Subbab E dan ekspor ke PDF.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Gambar `ASM-GRBX-001.SLDDRW` menghasilkan PDF 2 halaman berukuran 1,8 MB. Lembar 1 memuat jarak sumbu 87,50 mm, tinggi alas ke poros keluaran 110,0 mm, dan ukuran luar 280 x 210 x 225 mm. Lembar 2 menampilkan 14 balon berurutan 1 hingga 14 di atas tabel BOM ISO 7573. Latihan: Selesaikan kedua lembar gambar rakitan dan verifikasi kelengkapannya.</p>
<h4>Batas Cakupan</h4><p>Terbatas pada gambar kerja rakitan 2D; gambar manufaktur per part (poros, roda gigi, rumah cor) mengikuti teknik Buku 21.</p>
<h4>Keterkaitan</h4><p>Menutup studi kasus Bab 14 dan menyediakan data massa riil untuk analisis Bab 15.</p>
<h4>Kesalahan umum</h4><p>Bidang potong lurus tanpa offset saat dua poros tidak segaris dengan baut pengikat dapat melewatkan detail dudukan bantalan.</p>
<p><strong>Sumber:</strong> ISO 7573 (2008); ISO 6433 (2012); Schilling &amp; Shih (2026).</p>
</details>
</details>

<details>
<summary><h2>Bab 15: Pemeriksaan Massa Total dan Titik Berat Rakitan Digital</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas perhitungan massa total, pusat gravitasi (Center of Mass), dan momen inersia rakitan sebagai dasar keamanan angkat, kesetimbangan mesin, dan validasi BOM.</p>
<details>
<summary><h3>A. Penetapan Material dan Override Mass pada Seluruh Komponen Rakitan</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memastikan semua komponen rakitan bebas dari massa jenis default CAD dan massa kosong.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengaudit material seluruh part dan mengisi massa riil katalog komponen beli jadi.</p>
<h4>Poin bahasan</h4><p>Audit komponen `<material not specified>`; tetapkan densitas standar (Baja 7.850 kg/m^3, Aluminium 2.700 kg/m^3, Besi Tuang 7.200 kg/m^3); gunakan Override Mass untuk motor, bantalan, dan komponen multi-material.</p>
<h4>Definisi &amp; notasi</h4><p>Massa total rakitan m_total = sum(n_i * m_i) akurat hanya jika tiap part kustom memiliki massa jenis rho_i dan tiap part beli jadi memiliki m_i terkalibrasi terhadap datasheet pemasok.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) Buka Mass Properties atau tabel BOM dengan kolom Material dan Massa; (2) Urutkan atau saring komponen bermaterial kosong atau berdensitas default 1.000 kg/m^3; (3) Terapkan material standar pada part kustom; (4) Isi Override Mass komponen impor STEP dari pemasok sesuai Bab 9 Subbab E.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Audit rakitan mesin menemukan 2 pelat baja bermaterial default CAD (rho = 1.000 kg/m^3, massa terbaca 1,2 kg, seharusnya 9,42 kg pada baja 7.850 kg/m^3). Setelah diperbaiki menjadi Baja Karbon AISI 1020, massa total rakitan naik 16,44 kg. Latihan: Audit material rakitan dan pastikan tidak ada komponen bermaterial kosong.</p>
<h4>Batas Cakupan</h4><p>Membahas massa dan densitas untuk properti fisik rakitan CAD; uji komposisi kimia dan sertifikat material fisik di luar cakupan buku ini.</p>
<h4>Keterkaitan</h4><p>Memanfaatkan kalibrasi komponen vendor Bab 9 Subbab E dan menjadi syarat hitung titik berat pada Subbab B.</p>
<h4>Kesalahan umum</h4><p>Mempercayai berat total CAD padahal separuh komponen masih memakai densitas default 1.000 kg/m^3 (air/plastik).</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); Autodesk (2026).</p>
</details>
<details>
<summary><h3>B. Menghitung dan Memvisualisasikan Center of Mass (COM) Rakitan</h3></summary>
<p><strong>Catatan:</strong> Penentuan koordinat titik berat rakitan 3D (X_cm, Y_cm, Z_cm) dan tampilannya sebagai referensi pada model maupun gambar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung koordinat Center of Mass rakitan melalui Mass Properties, menampilkannya sebagai titik referensi 3D, dan memeriksa kestabilan tumpuan.</p>
<h4>Poin bahasan</h4><p>Rumus vektor pusat massa rakitan; pembuatan fitur Center of Mass (COM) Reference Point pada pohon rakitan; pemeriksaan proyeksi COM terhadap poligon kaki tumpuan mesin.</p>
<h4>Definisi &amp; notasi</h4><p>Koordinat pusat massa rakitan 3D adalah r_cm = (sum(m_i * r_i)) / (sum(m_i)); komponennya X_cm = sum(m_i * x_i) / M_total, Y_cm = sum(m_i * y_i) / M_total, dan Z_cm = sum(m_i * z_i) / M_total.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) Buka Evaluate -> Mass Properties pada rakitan aktif; (2) Catat Mass total dan koordinat Center of Mass (X, Y, Z) relatif terhadap titik asal; (3) Klik Create Center of Mass Feature untuk menampilkan titik berat di ruang 3D; (4) Ukur jarak proyeksi titik berat ke tepi terluar kaki mesin untuk memeriksa margin kestabilan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Unit pompa bermotor terdiri dari Rangka dasar (m_1 = 20 kg, pusat di x_1 = 250 mm), Pompa (m_2 = 15 kg, x_2 = 120 mm), dan Motor (m_3 = 30 kg, x_3 = 420 mm). Massa total M = 65 kg, sehingga X_cm = (20*250 + 15*120 + 30*420) / 65 = (5.000 + 1.800 + 12.600) / 65 = 19.400 / 65 = 298,46 mm. Kaki rangka membentang dari x = 50 mm hingga x = 450 mm, sehingga titik berat aman di dalam area tumpuan. Latihan: Hitung X_cm manual untuk 3 komponen dan bandingkan dengan Mass Properties CAD.</p>
<h4>Batas Cakupan</h4><p>Membahas titik berat statis dalam CAD; keseimbangan dinamik saat akselerasi atau gempa dibahas pada Buku 23 dan Buku 58.</p>
<h4>Keterkaitan</h4><p>Menggunakan data massa bersih dari Subbab A dan menjadi acuan penempatan titik angkat pada Subbab C.</p>
<h4>Kesalahan umum</h4><p>Kesalahan umum: lupa menyertakan berat komponen Envelope atau membiarkan part bantu masuk perhitungan Mass Properties sehingga titik berat bergeser.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); Autodesk (2026).</p>
</details>
<details>
<summary><h3>C. Penempatan Lifting Lug (Titik Angkat) dan Kesetimbangan Tali Gantung</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menggunakan posisi Center of Mass untuk menempatkan mata angkat (lifting eye / lug) agar rakitan tidak miring saat diangkat derek.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengevaluasi posisi mata angkat terhadap proyeksi vertikal Center of Mass dan menghitung pembagian beban statis pada dua titik.</p>
<h4>Poin bahasan</h4><p>Garis vertikal melalui COM harus berada di tengah atau di antara titik angkat; estimasi beban F_1 dan F_2 pada dua titik yang jaraknya terhadap COM tidak simetris.</p>
<h4>Definisi &amp; notasi</h4><p>Pada rakitan bermassa total M dengan dua titik angkat berjarak horizontal L_1 (kiri COM) dan L_2 (kanan COM), gaya tarik vertikalnya F_1 = M * g * L_2 / (L_1 + L_2) dan F_2 = M * g * L_1 / (L_1 + L_2).</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) Tampilkan Center of Mass pada tampak atas (Top View); (2) Tempatkan garis sumbu titik angkat (atau dua pasang lifting lug) agar proyeksi COM tepat di tengah garis hubung atau dalam poligon sling; (3) Hitung F_1 dan F_2 untuk jarak tidak simetris; (4) Pastikan kapasitas eye-bolt melebihi beban terbesar dengan faktor keamanan memadai.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Kotak roda gigi bermassa M = 100 kg (g = 9,81 m/s^2, berat W = 981 N) memiliki COM dekat sisi roda gigi besar. Jarak titik angkat kiri L_1 = 120 mm dan kanan L_2 = 180 mm (total 300 mm). Beban kiri F_1 = 981 * (180 / 300) = 588,6 N (~60 kg), dan kanan F_2 = 981 * (120 / 300) = 392,4 N (~40 kg). Untuk satu titik angkat tepat di atas COM, eye-bolt berada di koordinat (X_cm, Y_cm). Latihan: Hitung pembagian beban dua lifting lug pada rakitan 150 kg dengan L_1 = 200 mm dan L_2 = 300 mm.</p>
<h4>Batas Cakupan</h4><p>Membahas geometri titik angkat dan kesetimbangan statis dasar; analisis tegangan las lifting lug dibahas pada FEA Buku 23.</p>
<h4>Keterkaitan</h4><p>Menerapkan koordinat COM dari Subbab B, yang ditampilkan pada gambar pemasangan Subbab D.</p>
<h4>Kesalahan umum</h4><p>Kesalahan umum: memasang satu lifting eye di tengah geometris rumah mesin meski motor berat berada di satu sisi, sehingga mesin miring saat terangkat.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); Autodesk (2026).</p>
</details>
<details>
<summary><h3>D. Menampilkan Titik Berat (COM) dan Total Massa pada Gambar Kerja Rakitan</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menjelaskan simbol Center of Mass dan penautan massa total ke blok judul gambar rakitan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menampilkan simbol titik berat pada gambar 2D, memberi dimensi posisinya dari datum, dan menautkan massa total ke etiket ISO 7200.</p>
<h4>Poin bahasan</h4><p>Opsi Show Center of Mass di Drawing View; dimensi X_cm dan Z_cm dari alas mesin sebagai panduan pengangkutan; penautan massa pada blok judul.</p>
<h4>Definisi &amp; notasi</h4><p>Gambar kerja menghubungkan simbol titik berat pada tampak depan dan atas dengan dua koordinat terhadap datum alas dan sumbu utama mesin.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) Pastikan fitur Center of Mass ada pada model rakitan 3D; (2) Pada gambar 2D (Lembar 1), aktifkan visibilitas Center of Mass di View Palette/Feature Tree; (3) Beri dimensi X_cm dari tepi rangka dan Y_cm dari alas; (4) Tautkan sel `Massa Total` pada blok judul ke variabel massa model 3D.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Gambar instalasi unit pompa `ASM-PMP-001` menampilkan simbol lingkaran berselang-seling hitam-putih di tampak depan, pada X_cm = 298,5 mm dari ujung kiri rangka dan tinggi Z_cm = 215,0 mm dari alas. Blok judul mencantumkan `Massa Total: 65,0 kg`. Latihan: Tampilkan titik berat pada tampak depan dan beri dimensi posisinya dari alas.</p>
<h4>Batas Cakupan</h4><p>Membahas dokumentasi titik berat dan massa pada gambar rakitan; desain peti kemas dan pengangkutan logistik di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Melengkapi gambar rakitan Bab 8 dan menjaga konsistensi massa model 3D, BOM, dan gambar cetak.</p>
<h4>Kesalahan umum</h4><p>Mengetik massa manual di blok judul. Setelah material rangka diganti dari baja ke aluminium, angka pada gambar tetap menunjukkan berat lama.</p>
<p><strong>Sumber:</strong> ISO 7573 (2008); ISO 6433 (2012); Schilling &amp; Shih (2026).</p>
</details>
<details>
<summary><h3>E. Validasi Silang Massa Model 3D terhadap Total Massa BOM dan Toleransi Pembulatan</h3></summary>
<p><strong>Catatan:</strong> Rekonsiliasi massa mendeteksi komponen hilang atau ganda serta kesalahan properti BOM.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu merekonsiliasi massa Mass Properties model 3D dengan penjumlahan BOM ekspor untuk memastikan semua komponen tercakup.</p>
<h4>Poin bahasan</h4><p>Selisih delta_m = |m_CAD - m_BOM|; penyebabnya meliputi komponen Exclude from BOM, part Suppressed vs Hidden, konfigurasi berbeda, atau satuan g vs kg.</p>
<h4>Definisi &amp; notasi</h4><p>Rekonsiliasi lolos jika selisih absolut |m_CAD - m_BOM| <= n_item * eps_round, dengan eps_round batas pembulatan per baris (misal 0,005 kg untuk pembulatan dua desimal).</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) Catat Total Mass rakitan aktif dari Mass Properties dalam kg; (2) Hitung massa BOM = sum(Qty_i * Mass_i) dalam satuan sama, konversi gram ke kg bila perlu; (3) Hitung delta_m; (4) Jika delta_m > 0,05 kg, periksa komponen Hidden yang dihitung CAD atau bertanda Exclude from BOM.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Mass Properties menunjukkan 42,18 kg, sedangkan BOM 39,68 kg, selisih 2,50 kg. Pelat penutup sementara bermassa 2,50 kg di-Hide, bukan di-Suppress, pada konfigurasi rilis. Akibatnya, pelat dihitung Mass Properties tetapi tersembunyi dari BOM. Setelah di-Suppress, kedua angka sama, 39,68 kg. Latihan: Rekonsiliasi massa Mass Properties dan BOM ekspor pada satu rakitan.</p>
<h4>Batas Cakupan</h4><p>Terbatas pada rekonsiliasi massa digital model 3D; penimbangan fisik produk jadi di gudang di luar cakupan buku ini.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 15 dan melengkapi validasi data BOM pada Bab 7 Subbab E.</p>
<h4>Kesalahan umum</h4><p>Menjumlahkan massa BOM dengan sebagian part dalam gram (`250`) dan sebagian dalam kilogram (`1,5`) menghasilkan angka ratusan kilogram palsu.</p>
<p><strong>Sumber:</strong> ISO 7573 (2008); ISO 6433 (2012); Schilling &amp; Shih (2026).</p>
</details>
</details>

<details>
<summary><h2>Bab 16: Rilis Gambar Rakitan dari Model: Revisi Model versus Revisi Gambar</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas tata kelola perubahan desain setelah gambar kerja rakitan dirilis: membedakan revisi yang mengubah geometri model 3D dari revisi yang hanya menyentuh tata letak atau catatan gambar 2D.</p>
<details>
<summary><h3>A. Klasifikasi Revisi Model (3D + 2D) versus Revisi Gambar Saja (2D Only)</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membedakan dua kategori perubahan desain agar catatan revision table akurat dan tidak memicu produksi ulang tanpa sebab.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengklasifikasikan perubahan sebagai Revisi Model (memengaruhi bentuk/posisi/BOM) atau Revisi Gambar Saja (klarifikasi dimensi/catatan tanpa mengubah part).</p>
<h4>Poin bahasan</h4><p>Revisi Model meliputi perubahan dimensi, penambahan lubang, penggantian ukuran baut, dan revisi BOM; Revisi Gambar Saja meliputi tampilan detail baru, pergeseran balon tumpang tindih, dan koreksi salah ketik catatan toleransi.</p>
<h4>Definisi &amp; notasi</h4><p>Perubahan termasuk Revisi Model jika mengubah minimal satu parameter geometri 3D, posisi komponen, atau baris BOM. Jika geometri 3D dan BOM identik 100%, perubahan termasuk Revisi Gambar Saja.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) Identifikasi item yang berubah; (2) Jika dimensi fisik, material, atau jumlah item berubah, edit model 3D/rakitan (Revisi Model) dan naikkan revisi part terkait serta rakitan; (3) Jika hanya memperjelas gambar, misalnya menambah Section View atau memperbaiki posisi balon, edit file Drawing saja (Revisi Gambar).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Posisi lubang baut bergeser 5 mm (Revisi Model, mengubah part dan rakitan), sedangkan balon nomor 4 diperjelas agar tidak menutupi garis sumbu (Revisi Gambar). Karena geometri berubah, semuanya dicatat sebagai Revisi Model B pada rakitan. Jika hanya ada salah ketik catatan pengecatan tanpa perubahan model, naikkan revisi file Drawing. Latihan: Klasifikasikan 5 permintaan perubahan bengkel sebagai Revisi Model atau Revisi Gambar.</p>
<h4>Batas Cakupan</h4><p>Membahas klasifikasi teknis perubahan pada pasangan file model 3D dan gambar 2D; persetujuan biaya ECN perusahaan dibahas di Buku 24.</p>
<h4>Keterkaitan</h4><p>Menghubungkan pembuatan gambar rakitan Bab 8 dengan pengelolaan riwayat revisi Subbab B.</p>
<h4>Kesalahan umum</h4><p>Kesalahan umum: menimpa angka dimensi pada gambar 2D (override dimension text), alih-alih mengubah ukuran model 3D.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); Autodesk (2026).</p>
</details>
<details>
<summary><h3>B. Menjaga Asosiatif Model 3D -> Gambar 2D Saat Terjadi Revisi</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membahas pembaruan gambar kerja rakitan setelah revisi model 3D tanpa kehilangan balon, dimensi, atau garis potongan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memperbarui gambar rakitan setelah revisi model 3D, mendeteksi dimensi atau balon dangling, dan memulihkannya.</p>
<h4>Poin bahasan</h4><p>Pembaruan otomatis tampilan 2D; warna coklat/kuning pada dimensi dan balon tanpa tepi rujukan (dangling annotations); tautkan ulang titik leader tanpa menghapus anotasi.</p>
<h4>Definisi &amp; notasi</h4><p>Anotasi dangling terjadi saat tepi/muka 3D yang menjadi jangkar balon atau dimensi 2D terhapus akibat revisi, sehingga nilai dan kaitannya tidak terverifikasi.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) Edit dan simpan model rakitan/part; (2) Buka Drawing rakitan dan lakukan Force Rebuild; (3) Cari dimensi atau balon berwarna peringatan (coklat/kuning); (4) Tarik titik jangkar merah ke tepi baru yang tepat, bukan menggantinya dengan balon baru; (5) Periksa pembaruan kuantitas atau Part Number pada BOM.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Setelah baut diubah dari M8x25 menjadi M8x30, BOM diperbarui ke `M8x30`, tetapi balon nomor 6 pada tampilan potongan menjadi coklat (dangling) karena ujung kepala baut lama bergeser. Seret titik jangkar balon 6 ke muka kepala baut M8x30 agar pulih tanpa kehilangan nomor urut. Latihan: Ubah ukuran komponen, buka drawing, lalu pulihkan anotasi dangling.</p>
<h4>Batas Cakupan</h4><p>Terbatas pada pemulihan asosiatif di file drawing CAD lokal; pengelolaan versi lama dan perbandingan file otomatis dibahas di Buku 24.</p>
<h4>Keterkaitan</h4><p>Menerapkan disiplin asosiatif Bab 8 Subbab A dan menjaga konsistensi nomor item BOM pada Subbab C.</p>
<h4>Kesalahan umum</h4><p>Kesalahan umum: memilih Detach / Ignore pada peringatan dimensi dangling atau mengabaikan balon yang mengambang di ruang kosong.</p>
<p><strong>Sumber:</strong> ISO 7573 (2008); ISO 6433 (2012); Schilling &amp; Shih (2026).</p>
</details>
<details>
<summary><h3>C. Mengunci Nomor Item BOM dan Melacak Perubahan Tabel (Revision Cloud &amp; BOM Compare)</h3></summary>
<p><strong>Catatan:</strong> Cara mencegah nomor balon bengkel berubah saat komponen baru disisipkan di tengah BOM pada revisi berikutnya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengunci nomor item BOM (Do not change item numbers) dan menandai perubahan dengan Revision Cloud saat merilis revisi gambar.</p>
<h4>Poin bahasan</h4><p>Keep Missing Item / Do not change item numbers; tambahkan baris baru di urutan terbawah agar nomor lama tetap; gunakan Revision Cloud dan Revision Table pada gambar 2D.</p>
<h4>Definisi &amp; notasi</h4><p>Jika rakitan item 1..12 direvisi dengan menghapus item 4 dan menambah komponen, penguncian mempertahankan nomor 1..3 dan 5..12; komponen baru mendapat nomor 13 agar stiker/rak komponen bengkel tidak tertukar.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) Aktifkan Do not change item numbers pada BOM sebelum merilis Rev A; (2) Saat Rev B menambah komponen, tempatkan di nomor terakhir, misalnya item 13; (3) Jika item lama dihapus, tampilkan `Removed` atau sisakan celah sesuai kebijakan proyek; (4) Lingkari perubahan dengan Revision Cloud dan isi baris Rev B pada Revision Table.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada revisi B, kotak roda gigi ditambahkan satu buah ring penahan. Tanpa penguncian, pengurutan BOM menggeser item 5 hingga 14 satu angka, sehingga 10 nomor balon harus diperiksa ulang dan dapat membingungkan gudang. Dengan penguncian, ring mendapat nomor 15 dan hanya 1 area diberi Revision Cloud segitiga B. Latihan: Kunci nomor item BOM, tambahkan part, lalu isi baris Revision Table.</p>
<h4>Batas Cakupan</h4><p>Membahas penomoran item dan penandaan revisi pada lembar gambar CAD; pelacakan ECN otomatis dibahas di Buku 24.</p>
<h4>Keterkaitan</h4><p>Melengkapi standar penomoran balon Bab 8 Subbab C dan berlanjut ke arsip riwayat rilis Subbab D.</p>
<h4>Kesalahan umum</h4><p>Menekan Sort BOM Alphabetically pada Rev B membuat nomor balon yang dikenal teknisi perakitan menjadi acak.</p>
<p><strong>Sumber:</strong> ISO 7573 (2008); ISO 6433 (2012); Schilling &amp; Shih (2026).</p>
</details>
<details>
<summary><h3>D. Aturan Interchangeability (Form, Fit, Function) dalam Keputusan Revisi Part vs Nomor Baru</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membahas kaidah Form-Fit-Function untuk menentukan apakah revisi cukup menaikkan huruf revisi (Rev A -> B) atau memerlukan Part Number baru.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memakai uji Form-Fit-Function untuk memilih kenaikan revisi part atau nomor part baru beserta dampaknya pada BOM rakitan.</p>
<h4>Poin bahasan</h4><p>Kriteria Form (bentuk luar), Fit (kecocokan antarmuka pasang/toleransi), dan Function (kinerja); jika komponen Rev B dapat dipasang pada mesin Rev A tanpa modifikasi (interchangeable), cukup naikkan revisi; jika tidak, ganti Part Number.</p>
<h4>Definisi &amp; notasi</h4><p>Part Number tetap sama jika komponen baru two-way interchangeable: Komponen_baru dapat menggantikan Komponen_lama pada rakitan lama DAN memenuhi spesifikasi fungsional.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) Uji apakah suku cadang baru dapat dipasang pada mesin versi lama tanpa mengebor ulang lubang; (2) Jika ya, misalnya hanya menambah chamfer pemudah pasang atau mengganti material ke mutu lebih baik, naikkan revisi Rev A -> Rev B; (3) Jika tidak, misalnya jarak lubang baut bergeser 10 mm, terbitkan Part Number baru dan perbarui rakitan ke revisi yang menunjuk nomor tersebut.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Jarak lubang pelat dasar pompa berubah dari 180 mm menjadi 200 mm agar lebih stabil. Karena pelat baru tak dapat dipasang pada rangka lama tanpa memotong ulang rangka (tidak interchangeable), terbitkan nomor `PRT-042-001-V2`, bukan sekadar Rev B dari nomor lama. Rakitan induk naik ke Rev B dan memakai `PRT-042-001-V2`. Latihan: Evaluasi 3 skenario revisi dengan uji Form-Fit-Function.</p>
<h4>Batas Cakupan</h4><p>Membahas keputusan teknik untuk penomoran berkas dan BOM CAD; pengelolaan stok barang usang di gudang di luar cakupan buku ini.</p>
<h4>Keterkaitan</h4><p>Menghubungkan siklus status dokumen Bab 13 Subbab C dengan kontrol rilis Subbab E.</p>
<h4>Kesalahan umum</h4><p>Kesalahan umum: mengubah posisi lubang baut tetapi tetap memakai Part Number sama, sehingga suku cadang baru tidak cocok dengan unit mesin di lapangan.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); Autodesk (2026).</p>
</details>
<details>
<summary><h3>E. Arsip Snapshot Rilis (PDF + STEP + BOM) dan Pencegahan Penimpaan Revisi Lama</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menjelaskan kewajiban membekukan keluaran netral tiap kali revisi gambar rakitan resmi dirilis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengarsipkan tiap revisi dalam folder terpisah berisi PDF vektor, BOM CSV/XLSX, dan STEP AP242 agar riwayat dapat diaudit.</p>
<h4>Poin bahasan</h4><p>Folder snapshot per revisi (`07_Exports/Rev_A/`, `07_Exports/Rev_B/`); tanggal dan hash/nama revisi pada nama file; larangan menimpa PDF Rev A dengan Rev B.</p>
<h4>Definisi &amp; notasi</h4><p>Snapshot rilis R_k untuk revisi k = {A, B, ...} ialah berkas netral tak berubah (PDF_k, BOM_k, STEP_k) yang merekam kondisi model 3D saat revisi k disahkan.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) Buat subfolder revisi, misalnya `07_Exports/Rev_A_2026-12-16/`; (2) Simpan PDF gambar kerja lengkap, BOM Excel/CSV, dan STEP AP242; (3) Saat Rev B disahkan, buat folder `Rev_B_...` tanpa menghapus isi `Rev_A`; (4) Catat tautan arsip pada catatan revisi.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk unit bernomor seri produksi Rev A (6 bulan lalu), tim membuka `07_Exports/Rev_A/` meski model CAD kini Rev C, lalu melihat PDF, BOM, dan STEP seperti saat unit dibuat. Latihan: Arsipkan snapshot Rev A berisi PDF, BOM CSV, dan STEP AP242 di folder ekspor proyek.</p>
<h4>Batas Cakupan</h4><p>Terbatas pada arsip snapshot rilis proyek lokal; riwayat otomatis dalam database vault dibahas di Buku 24.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 16 dan menjadi isi inti paket portabel Bab 19.</p>
<h4>Kesalahan umum</h4><p>Menimpa `Gambar_Rakitan_FINAL.pdf` setiap revisi menghilangkan catatan visual bentuk mesin pada revisi sebelumnya.</p>
<p><strong>Sumber:</strong> ISO 10303-242 (2022); Schilling &amp; Shih (2026).</p>
</details>
</details>

<details>
<summary><h2>Bab 17: Latihan Menemukan dan Memperbaiki Satu Interferensi pada Rakitan Pompa</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan latihan diagnostik langkah demi langkah pada studi kasus terapan untuk melacak, menganalisis akar masalah, dan memperbaiki interferensi serta tabrakan akses perkakas pada rakitan pompa sentrifugal.</p>
<details>
<summary><h3>A. Pemetaan Gejala Awal dan Eksekusi Interference Detection pada Rakitan Pompa</h3></summary>
<p><strong>Catatan:</strong> Latihan pemeriksaan interferensi pada rakitan pompa dengan cacat tersembunyi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menjalankan Interference Detection pada hierarki pompa, mencatat volume irisan, dan menemukan cacat model 3D.</p>
<h4>Poin bahasan</h4><p>Opsi pengecekan (Include Multibody Part Interferences, Treat Subassemblies as Components dimatikan), penyaringan temuan ulir kosmetik, dan pemetaan pasangan bermasalah.</p>
<h4>Definisi &amp; notasi</h4><p>Pada pompa sentrifugal, interferensi terbagi menjadi himpunan disengaja I_ok (ulir baut, O-ring tertekan) dan cacat I_fix dengan V_int &gt; 0 mm^3.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) Buka rakitan pompa dan pastikan semua komponen Resolved; (2) Jalankan Interference Detection dengan Treat Subassemblies as Components tidak dicentang; (3) Isolasi pasangan dengan V_int terbesar; (4) Gunakan tampilan transparan atau Section View untuk melihat bagian yang menembus.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pemeriksaan melaporkan 5 interferensi: 3 pada baut flens dan lubang tap M10 (V_int ~ 190 mm^3, diabaikan), 1 pada O-ring tutup pompa tertekan 0,4 mm (V_int = 112 mm^3, disengaja), dan 1 cacat kritis antara punggung bilah impeller dan dinding dalam rumah keong (volute), V_int = 2.450 mm^3. Latihan: Jalankan Interference Detection dengan Section View di tengah zona volute untuk mengukur kedalaman penetrasi impeller.</p>
<h4>Batas Cakupan</h4><p>Hanya deteksi tabrakan geometri padat pompa; simulasi aliran fluida CFD di dalam volute di luar cakupan buku ini.</p>
<h4>Keterkaitan</h4><p>Menerapkan teknik Bab 4 pada pompa dan menjadi masukan analisis akar masalah Subbab B.</p>
<h4>Kesalahan umum</h4><p>Langsung mengubah diameter impeller sebelum memeriksa kemungkinan posisi poros keliru pada mate aksial.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); Autodesk (2026).</p>
</details>
<details>
<summary><h3>B. Analisis Akar Masalah: Kesalahan Dimensi Part versus Kesalahan Posisi Mate</h3></summary>
<p><strong>Catatan:</strong> Subbab ini melatih diagnosis akar masalah agar perbaikan tidak merusak fungsi hidrolik atau perakitan komponen lain.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menentukan apakah interferensi pompa berasal dari posisi mate aksial poros atau dimensi part impeller/rumah.</p>
<h4>Poin bahasan</h4><p>Pemeriksaan dimensi target (celah aksial standar impeller ke dinding belakang = 1,0 mm), pengukuran model, dan penentuan koreksi mate poros atau hub impeller.</p>
<h4>Definisi &amp; notasi</h4><p>Akar masalah adalah mate jika posisi komponen menyimpang dari jarak desain delta_pos != 0, sementara dimensi part sesuai gambar; akar masalah adalah dimensi part jika semua mate sesuai datum.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) Ukur diameter luar impeller D_imp dan diameter rongga rumah D_volute, lalu bandingkan dengan spesifikasi; (2) Ukur posisi aksial muka belakang impeller terhadap muka dalam rumah; (3) Periksa mates sub-rakitan poros; (4) Pilih koreksi berdampak minimal pada komponen lain.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Diameter impeller 140 mm dan rongga rumah 148 mm menghasilkan celah radial 4,0 mm yang benar, tetapi muka belakang impeller menembus dinding rumah 1,5 mm. View Mates menunjukkan baut bantalan dan bahu poros terbalik sisi mate Coincident-nya pada tutup bantalan, menggeser poros 2,5 mm ke belakang. Mengubah referensi mate ke bahu depan menggeser impeller maju 2,5 mm ke celah desain +1,0 mm. Latihan: Periksa dimensi dan mate pada kasus tabrakan, lalu tuliskan alasan perbaikannya.</p>
<h4>Batas Cakupan</h4><p>Terbatas pada diagnostik geometri dan perakitan mekanik; evaluasi efisiensi pompa akibat perubahan celah impeller tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Menindaklanjuti Subbab A dan dilanjutkan perbaikan serta pengecekan dampak ikutan di Subbab C.</p>
<h4>Kesalahan umum</h4><p>Kesalahan umum adalah memangkas punggung impeller di file part untuk menghilangkan tabrakan merah, padahal penyebabnya mate aksial poros terbalik.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); Autodesk (2026).</p>
</details>
<details>
<summary><h3>C. Eksekusi Perbaikan dan Pengecekan Efek Berantai pada Komponen Tetangga</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membahas perbaikan mate atau dimensi part dan verifikasi agar tak menimbulkan tabrakan baru di sisi seberang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memperbaiki mate atau dimensi penyebab interferensi dan memastikan pergeseran komponen tak menimbulkan tabrakan di depan pompa atau kopling.</p>
<h4>Poin bahasan</h4><p>Pembaruan mate aksial poros atau panjang spacer; pengecekan jarak impeller ke tutup isap pompa; dan posisi ujung poros keluaran terhadap kopling.</p>
<h4>Definisi &amp; notasi</h4><p>Pergeseran aksial +delta_x untuk menghilangkan interferensi belakang wajib memenuhi clearance depan: c_depan_baru = c_depan_lama - delta_x >= d_safe.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) Koreksi mate atau dimensi komponen; (2) Rebuild rakitan pompa; (3) Periksa celah impeller ke tutup depan, minimal 1,0 mm; (4) Pastikan ujung poros penggerak sejajar dengan alur pasak kopling; (5) Jalankan kembali Interference Detection penuh.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Poros digeser maju +2,5 mm, sehingga celah belakang menjadi +1,0 mm dan bebas interferensi. Jarak ujung hidung impeller ke dinding tutup isap turun dari 4,0 mm menjadi 4,0 - 2,5 = 1,5 mm, masih aman (>= 1,0 mm); hub kopling tetap menumpang penuh sepanjang 35 mm di ujung poros. Interference Detection ulang menunjukkan 0 cacat (V_int = 0 mm^3). Latihan: Setelah perbaikan, ukur clearance pada dua sisi berlawanan komponen yang bergeser.</p>
<h4>Batas Cakupan</h4><p>Mencakup verifikasi geometri pasca-revisi di CAD; uji getaran dan keseimbangan dinamis rotor pompa tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Melengkapi perbaikan akar masalah Subbab B, lalu diikuti uji gerak serta ruang kunci pada Subbab D.</p>
<h4>Kesalahan umum</h4><p>Kesalahan umum adalah berhenti setelah satu titik merah hilang tanpa memeriksa sisi berlawanan komponen yang digeser, sehingga tabrakan berpindah dari belakang ke depan.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); Autodesk (2026).</p>
</details>
<details>
<summary><h3>D. Verifikasi Clearance Putar Impeller dan Akses Kunci pada Flens Pompa</h3></summary>
<p><strong>Catatan:</strong> Audit perbaikan pompa dengan menguji putaran penuh impeller dan akses perkakas pada baut rumah pompa.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memverifikasi putaran impeller 360 derajat tanpa hambatan dengan Collision Detection dan menguji akses kunci sok pada baut flens rumah pompa.</p>
<h4>Poin bahasan</h4><p>Uji putaran poros 360 derajat dengan Stop at Collision aktif; pemeriksaan eksentrisitas toleransi bantalan; uji silinder dummy kunci sok pada baut rumah dekat leher bantalan.</p>
<h4>Definisi &amp; notasi</h4><p>Pompa bebas tabrakan gerak jika pada sudut theta in [0, 360] derajat, V_int_impeller = 0 mm^3 dan ruang radial semua baut R_bebas &gt;= (D_soket / 2) + 2,0 mm.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) Aktifkan Move Component -&gt; Collision Detection dan putar poros satu putaran; (2) Gunakan Clearance Verification dengan ambang d_safe = 1,0 mm di sekitar impeller; (3) Pasang silinder dummy kunci sok berdiameter 25 mm pada baut M10 terdekat leher rumah bantalan; (4) Geser lubang baut di sketsa flens jika silinder menabrak leher rumah.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Putaran 360 derajat lancar dengan celah minimum impeller 1,0 mm. Uji dummy kunci sok pada 2 baut M10 dekat leher rumah bantalan menemukan dinding leher menembus silinder 2,2 mm. Menambah radius lingkaran baut flens (PCD) 6 mm memberi akses kunci sok pada semua baut. Latihan: Jalankan uji putaran dan dummy kunci sok pada rakitan pompa.</p>
<h4>Batas Cakupan</h4><p>Terbatas pada pengujian geometri gerak dan akses alat model 3D pompa; kurva kinerja head-kapasitas dibahas di mekanika fluida.</p>
<h4>Keterkaitan</h4><p>Menghubungkan teknik Bab 10 dengan studi kasus pompa dan laporan revisi Subbab E.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan akses kunci pada dua baut di bawah leher rumah pompa membuat baut hanya bisa dikencangkan memakai tang di bengkel.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); Autodesk (2026).</p>
</details>
<details>
<summary><h3>E. Dokumentasi Perubahan dan Pembaruan Gambar Kerja Pompa Pasca-Perbaikan</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membahas pembaruan gambar kerja pompa dan pencatatan perbaikan interferensi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memperbarui gambar potongan pompa, memverifikasi BOM, dan mencatat temuan serta perbaikan pada catatan revisi.</p>
<h4>Poin bahasan</h4><p>Rebuild gambar kerja pompa; verifikasi celah 1,0 mm dan 1,5 mm pada Section View; penandaan Revision Cloud jika sudah dirilis; laporan temuan dan solusi.</p>
<h4>Definisi &amp; notasi</h4><p>Siklus perbaikan tuntas jika rakitan 3D berstatus 0 error dan gambar kerja 2D serta tabel BOM mencerminkan geometri terbaru yang terverifikasi.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) Simpan rakitan pompa yang diperbaiki; (2) Buka drawing, jalankan Force Rebuild, dan pastikan dimensi serta posisi proyeksi akurat; (3) Jika gambar sudah dirilis, naikkan indeks revisi dan tambahkan catatan pada Revision Table; (4) Ekspor ulang PDF rilis.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Laporan mencatat dua perubahan: (1) Pembalikan orientasi mate bahu poros mengembalikan celah belakang impeller ke 1,0 mm (V_int turun dari 2.450 menjadi 0 mm^3); (2) Penambahan PCD baut flens +6 mm memberi akses kunci sok penuh. Gambar `ASM-PMP-001` diperbarui ke Rev B dan diekspor ke PDF. Latihan: Susun laporan perbaikan 2 kolom (Temuan Awal vs Tindakan Perbaikan &amp; Hasil Verifikasi).</p>
<h4>Batas Cakupan</h4><p>Hanya mencakup pembaruan gambar dan laporan teknis perbaikan lokal; alur persetujuan ECN perusahaan dibahas di Buku 24.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 17 dengan rangkuman praktik perbaikan cacat perakitan.</p>
<h4>Kesalahan umum</h4><p>Memperbaiki model 3D tetapi lupa memperbarui dan mengekspor PDF, sehingga bengkel memakai gambar lama.</p>
<p><strong>Sumber:</strong> ISO 7573 (2008); ISO 6433 (2012); Schilling &amp; Shih (2026).</p>
</details>
</details>

<details>
<summary><h2>Bab 18: Rakitan Besar dan Penyederhanaan Komponen Baku untuk Kecepatan Tampil Model</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas strategi optimasi kinerja perangkat lunak CAD saat menangani rakitan besar (ratusan hingga ribuan komponen) agar navigasi layar dan regenerasi model tetap responsif.</p>
<details>
<summary><h3>A. Indikator Beban Grafis dan Pemilihan Mode Lightweight vs Large Assembly Mode</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menjelaskan penyebab rakitan besar melambat dan penggunaan Lightweight / Large Design Review untuk mempercepat pembukaan file.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mendiagnosis komponen terberat di pohon rakitan dan memilih Lightweight Mode atau Large Assembly Mode.</p>
<h4>Poin bahasan</h4><p>Performance Evaluation / Assembly Visualization berdasarkan Graphics Triangles dan Rebuild Time; Resolved (muat penuh), Lightweight (data grafis dan muka mate), serta Large Design Review (lihat cepat).</p>
<h4>Definisi &amp; notasi</h4><p>Beban rendering sebanding dengan total segitiga grafis (N_tri = sum(n_i * tri_i)) seluruh instans aktif; Lightweight mengurangi RAM dengan menunda pemuatan riwayat fitur part anak.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) Jalankan Evaluate -> Performance Evaluation; (2) Urutkan komponen menurut Graphics Triangles dan Open Time tertinggi; (3) Aktifkan Lightweight Mode saat membuka rakitan di atas 500 komponen; (4) Gunakan Set to Resolved hanya pada 1 atau 2 sub-rakitan yang diedit.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Rakitan lini konveyor berisi 1.200 komponen dan 4.800.000 segitiga grafis. Performance Evaluation menunjukkan 400 baut berulir heliks 3D menyumbang 3.200.000 segitiga (66,7% total beban grafis!). Mengganti baut dengan versi ulir kosmetik dan mengaktifkan Lightweight Mode menurunkan waktu buka dari 95 menjadi 14 detik. Latihan: Jalankan Performance Evaluation dan identifikasi 3 komponen dengan segitiga grafis terbanyak.</p>
<h4>Batas Cakupan</h4><p>Hanya membahas optimasi tampilan dan memori CAD pada workstation; peningkatan perangkat keras tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Melengkapi manajemen rakitan dan menjadi dasar penyederhanaan geometri pada Subbab B.</p>
<h4>Kesalahan umum</h4><p>Memodelkan ulir heliks 3D pada ratusan baut standar dalam rakitan besar dapat melumpuhkan kartu grafis.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); Autodesk (2026).</p>
</details>
<details>
<summary><h3>B. Konfigurasi Sederhana (Simplified Configuration) pada Komponen Baku dan Vendor</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membahas konfigurasi ringan pada part detail (baut, rantai, motor, rel) dengan menekan fitur kosmetik kecil yang tidak memengaruhi perakitan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membuat konfigurasi `Simplified` pada komponen baku dan vendor untuk mengurangi poligon grafis tanpa mengubah dimensi antarmuka pasang.</p>
<h4>Poin bahasan</h4><p>Pembuatan konfigurasi `Default` (detail penuh) dan `Simplified` (fitur kecil ditekan: fillet kecil, teks timbul, sirip halus, bola dalam bantalan); menjaga muka mate utama dan massa.</p>
<h4>Definisi &amp; notasi</h4><p>Konfigurasi Simplified mempertahankan 100% dimensi antarmuka pasang (lubang baut, diameter luar, panjang total) dan properti massa, sambil menekan fitur kosmetik beradius < 2 mm agar jumlah segitiga turun drastis.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) Buka part vendor atau komponen baku berat, misalnya motor bersirip atau bantalan detail; (2) Tambahkan konfigurasi bernama `Simplified`; (3) Suppress sirip pendingin halus, logo teks 3D, chamfer/fillet kecil, dan alur dalam tersembunyi; (4) Jaga massa, gunakan Override Mass bila perlu, lalu pilih `Simplified` saat menyisipkan part ke rakitan induk besar.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Model motor servo vendor memiliki 45.000 segitiga akibat logo timbul dan 36 sirip pendingin. Pada `Simplified`, sirip diganti blok silinder sederhana dan logo ditekan, sehingga segitiga turun menjadi 1.800 (berkurang 96%) sementara panjang, posisi lubang flens, dan massa 12,4 kg tetap identik. Latihan: Buat `Simplified` pada satu part detail dan ukur penurunan segitiganya.</p>
<h4>Batas Cakupan</h4><p>Terbatas pada penyederhanaan geometri untuk efisiensi perakitan CAD; defeaturing khusus analisis elemen hingga dibahas di Buku 23.</p>
<h4>Keterkaitan</h4><p>Menerapkan manajemen konfigurasi Bab 6 untuk mengatasi beban grafis Subbab A.</p>
<h4>Kesalahan umum</h4><p>Kesalahan umum ialah menekan lubang pemasangan baut pada `Simplified`, sehingga semua mates di rakitan induk rusak.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); Autodesk (2026).</p>
</details>
<details>
<summary><h3>C. Penggunaan SpeedPak dan Defeature pada Sub-Rakitan Raksasa</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menguraikan pembungkusan sub-rakitan menjadi kulit grafis ringan (SpeedPak / Simplify) saat disisipkan ke tata letak pabrik besar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membuat konfigurasi SpeedPak atau sub-rakitan ter-defeature yang mempertahankan muka/tepi antarmuka pasang dan menyembunyikan ribuan fitur internal.</p>
<h4>Poin bahasan</h4><p>SpeedPak menyimpan grafis permukaan luar dan entitas referensi mate terpilih tanpa memuat file anak ke RAM; Defeature menghapus rongga internal dan melindungi kekayaan intelektual saat dikirim ke pihak luar.</p>
<h4>Definisi &amp; notasi</h4><p>Konfigurasi SpeedPak memetakan seluruh sub-rakitan S_k menjadi satu representasi grafis dengan himpunan entitas mate aktif terbatas E_mate, sehingga kebutuhan memori mendekati satu part tunggal.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) Buka sub-rakitan mesin selesai, misalnya unit pompa; (2) Klik kanan konfigurasi aktif dan pilih Add SpeedPak; (3) Pilih muka dan tepi kaki mesin serta flens pipa sebagai referensi mate di rakitan pabrik; (4) Aktifkan SpeedPak pada rakitan tata letak utama; (5) Pastikan gambar BOM tetap merujuk konfigurasi penuh bila rincian part diperlukan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Tata letak pabrik memuat 12 mesin pengemas, masing-masing berisi 350 komponen (total 4.200 komponen). SpeedPak tiap mesin menyisakan 4 muka kaki dan 2 flens untuk mate, sehingga unit berjalan mulus pada 60 fps tanpa memuat 4.200 file part ke memori. Latihan: Buat SpeedPak pada sub-rakitan dengan memilih 2 muka referensi mate, lalu uji penyisipannya ke rakitan induk.</p>
<h4>Batas Cakupan</h4><p>Membahas representasi ringan untuk tata letak dan proteksi IP saat perakitan; penggambaran arsitektur gedung pabrik di luar cakupan buku ini.</p>
<h4>Keterkaitan</h4><p>Melengkapi metode Subbab B untuk skala sub-rakitan penuh dan terkait pengiriman file eksternal di Bab 19.</p>
<h4>Kesalahan umum</h4><p>Kesalahan umum: lupa memasukkan muka kaki atau lubang pemasangan ke daftar Include Faces saat membuat SpeedPak, sehingga sub-rakitan tidak dapat di-mate di rakitan induk.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); Autodesk (2026).</p>
</details>
<details>
<summary><h3>D. Display States dan Pengendalian Visibilitas Tanpa Mengubah Konfigurasi</h3></summary>
<p><strong>Catatan:</strong> Display States hanya mengubah tampilan grafis, sedangkan Configuration mengubah struktur dan BOM. Gunakan Display States untuk menyembunyikan sementara penghalang pada rakitan besar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu beralih dengan Display States antara tampilan rakitan utuh, rangka saja, atau transparan tanpa memicu rebuild model.</p>
<h4>Poin bahasan</h4><p>Display States (Hide/Show, Transparansi, Display Mode Shaded/Wireframe, Warna) vs Configurations; Link Display States to Configurations (matikan untuk berbagi tampilan lintas varian); isolasi area lebih cepat.</p>
<h4>Definisi &amp; notasi</h4><p>Display State D_m hanya memengaruhi atribut visual (visibilitas, transparansi, warna), bukan status Suppress, matriks mates, atau isi tabel BOM. Perpindahan antar-Display State tanpa rebuild.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) Di ConfigurationManager, buat Display State, misalnya `Kerja_Internal`, dengan penutup dan selubung Transparan atau Hide; (2) Pertahankan satu konfigurasi (`Default`); (3) Beralih antara `Utuh` dan `Kerja_Internal` saat memasang komponen di ruang tertutup.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Saat merakit mekanisme dalam lemari panel tertutup, desainer membuat `Pintu_Transparan` dan mengatur pintu serta panel samping menjadi 75% transparan tanpa men-Suppress pintu. Uji tabrakan dan BOM tetap 100% akurat. Pergantian tampilan < 0,5 detik tanpa rebuild mates. Latihan: Buat 2 Display State pada satu rakitan dan pastikan isi BOM tetap saat berpindah.</p>
<h4>Batas Cakupan</h4><p>Membahas tampilan kerja dan presentasi teknis sederhana di CAD; animasi rendering material fotorealistik di luar cakupan buku ini.</p>
<h4>Keterkaitan</h4><p>Memperjelas perbedaan Hide vs Suppress dari Bab 6 Subbab A untuk efisiensi rakitan besar.</p>
<h4>Kesalahan umum</h4><p>Membuat 10 Configuration hanya untuk menyembunyikan tutup mesin saat presentasi membuat CAD menghitung ulang model 10 kali dan gambar kerja kacau.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); Autodesk (2026).</p>
</details>
<details>
<summary><h3>E. Optimasi Pengaturan Sistem CAD dan Pembersihan Mates untuk Skala Besar</h3></summary>
<p><strong>Catatan:</strong> Pengaturan sistem CAD dan disiplin pemodelan untuk menstabilkan proyek rakitan besar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengatur tampilan CAD (Image Quality, Verification on Rebuild) dan efisiensi mates agar waktu buka dan simpan rakitan singkat.</p>
<h4>Poin bahasan</h4><p>Menurunkan Image Quality (tessellation) komponen kecil; mematikan Verification on Rebuild bila tidak perlu; membatasi sub-rakitan fleksibel; mengurangi mate berbasis kurva/in-context yang kompleks.</p>
<h4>Definisi &amp; notasi</h4><p>Waktu regenerasi rakitan T_rebuild dipengaruhi kompleksitas solver mates dan jumlah part Resolved. Menonaktifkan Verification on Rebuild yang berat serta membatasi tessellation part standar menurunkan T_rebuild.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) Periksa Document Properties -> Image Quality pada komponen baku kecil; jangan geser pengatur penuh ke kanan karena segitiga grafis berlipat ganda; (2) Nonaktifkan Verification on Rebuild saat merakit ratusan part rutin dan aktifkan saat audit akhir; (3) Hindari menyisipkan puluhan komponen sekaligus dalam status Flexible subassembly.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Baut M6 kecil di perpustakaan dengan Image Quality 95% (sangat halus) menghasilkan 14.000 segitiga. Menurunkannya ke 35% memangkas jumlah menjadi 1.900 tanpa mengubah ukuran fisik, sehingga putaran layar lebih cepat pada rakitan berisi 200 baut. Latihan: Periksa Image Quality satu komponen kecil dan catat pengurangan segitiganya.</p>
<h4>Batas Cakupan</h4><p>Mencakup parameter dokumen dan sistem CAD; optimasi jaringan penyimpanan atau server PDM dibahas di Buku 24.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 18 dan menyiapkan rakitan besar untuk dikemas bagi komputer lain pada Bab 19.</p>
<h4>Kesalahan umum</h4><p>Image Quality maksimal pada templat part standar membebani rakitan besar setiap kali part baru dibuat.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); Autodesk (2026).</p>
</details>
</details>

<details>
<summary><h2>Bab 19: Paket Berkas Rakitan untuk Dibuka di Komputer Lain tanpa Kehilangan Referensi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas prosedur pengemasan, verifikasi silang, dan pengiriman seluruh berkas proyek rakitan agar dapat dibuka di komputer rekan, bengkel, atau klien secara utuh tanpa satu pun tautan putus.</p>
<details>
<summary><h3>A. Mengapa Menyalin File .SLDASM / .IAM Saja Selalu Gagal di Komputer Lain</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menjelaskan arsitektur file terhubung (linked files) pada CAD parametrik agar pengguna memahami perbedaan file rakitan dan file gambar tunggal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menjelaskan referensi pointer file pada berkas rakitan dan mengidentifikasi semua dependensi eksternal sebelum mengirim file.</p>
<h4>Poin bahasan</h4><p>Struktur pointer induk-anak (Assembly -> Subassembly -> Part; Drawing -> Assembly); file rakitan kecil tidak menyimpan geometri part sendiri; kesalahan melampirkan satu file ke email.</p>
<h4>Definisi &amp; notasi</h4><p>Berkas rakitan A menyimpan daftar pointer ke berkas part {P_1, ..., P_n} beserta matriks transformasinya. Tanpa seluruh {P_1, ..., P_n} secara fisik di jalur yang dapat dipecahkan CAD, komponen kosong atau Suppressed.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) Bandingkan ukuran file rakitan dengan total folder part; (2) Jalankan Find References pada rakitan dan drawing terkait; (3) Daftar semua file rujukan: part kustom, sub-rakitan, komponen pustaka standar, Design Table eksternal, dan drawing.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: `ASM_Kotak_Roda_Gigi.SLDASM` berukuran 850 KB, sedangkan 14 file part dan 2 sub-rakitan di folder proyek total 18,4 MB. Jika hanya file 850 KB dilampirkan ke email, komputer penerima menampilkan `Unable to locate file` untuk semua 14 part dan layar kosong. Latihan: Bandingkan ukuran rakitan induk dengan total file referensi yang ditemukan lewat Find References.</p>
<h4>Batas Cakupan</h4><p>Membahas berkas CAD berbasis referensi terhubung; format mandiri netral seperti STEP/3MF dibahas pada Subbab D.</p>
<h4>Keterkaitan</h4><p>Menjadi alasan utama memakai utilitas pengemasan otomatis pada Subbab B.</p>
<h4>Kesalahan umum</h4><p>Kesalahan umum ialah mengirim hanya `.SLDASM` atau `.SLDDRW` melalui pesan atau email tanpa menyertakan `.SLDPRT` pasangannya.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); Autodesk (2026).</p>
</details>
<details>
<summary><h3>B. Penggunaan Pack and Go / Project Packager dengan Opsi Lengkap</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menjelaskan alat pengemas resmi CAD (Pack and Go / Packager) untuk mengumpulkan dependensi ke satu folder atau arsip ZIP.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengemas rakitan, drawing, komponen standar, dan tabel desain ke arsip ZIP terisolasi dengan Pack and Go.</p>
<h4>Poin bahasan</h4><p>Pengaktifan Include Drawings, Include Toolbox/Library Components, dan Include Simulation Results (bila ada); pilihan Flatten to Single Folder atau Preserve Folder Structure; penambahan prefiks/sufiks untuk kloning versi aman.</p>
<h4>Definisi &amp; notasi</h4><p>Pack and Go menyalin graf ketergantungan lengkap G = (V, E) dari berkas akar (rakitan + drawing), lalu menulis ulang pointer internal ke jalur relatif dalam paket arsip Z_pack.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) Buka rakitan utama, lalu pilih File -> Pack and Go; (2) Centang Include Drawings dan Include Toolbox Components agar baut standar ikut; (3) Pilih Save to Zip File atau folder baru; (4) Pilih Flatten to Single Folder untuk pengiriman ke klien atau Preserve Folder Structure untuk pengembangan; (5) Klik Save.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pack and Go menghasilkan `PRJ_Gearbox_Pack.zip` (14,2 MB terkompresi), berisi 1 rakitan utama, 2 sub-rakitan, 12 part kustom, 6 file baut/bantalan Toolbox, dan 1 file drawing 2 lapis. File proyek lain di komputer pengirim tidak ikut. Latihan: Jalankan Pack and Go ke ZIP dengan Include Drawings dan Include Toolbox Components aktif.</p>
<h4>Batas Cakupan</h4><p>Terbatas pada pengemasan berkas proyek CAD lokal; mekanisme Check-Out/Get Latest Version dari server PDM dibahas di Buku 24.</p>
<h4>Keterkaitan</h4><p>Memanfaatkan struktur bersih Bab 12 dan mengamankan komponen standar Bab 9 Subbab C.</p>
<h4>Kesalahan umum</h4><p>Kesalahan umum adalah lupa mencentang Include Drawings atau Include Toolbox Components, sehingga lembar gambar atau baut tidak masuk arsip ZIP.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); Autodesk (2026).</p>
</details>
<details>
<summary><h3>C. Uji Buka di Lingkungan Bersih (Clean-Room Test) pada Komputer atau Folder Terisolasi</h3></summary>
<p><strong>Catatan:</strong> Uji wajib sebelum ZIP dikirim ke pihak luar: buka paket di folder terisolasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menguji arsip dengan Clean-Room untuk memastikan nol peringatan referensi hilang dan nol perubahan ukuran baut.</p>
<h4>Poin bahasan</h4><p>Pindahkan atau ganti nama folder proyek asli, atau ekstrak di komputer kedua; buka rakitan dan drawing dari ZIP; pastikan Find References hanya menunjuk folder ekstrak.</p>
<h4>Definisi &amp; notasi</h4><p>Uji Clean-Room lulus jika arsip diekstrak ke jalur baru yang terputus dari folder asli, rakitan dan drawing terbuka dengan Error_Missing_File = 0, serta semua jalur Find References berada di folder ekstrak.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) Salin ZIP ke folder sementara atau komputer lain tanpa folder proyek asli; (2) Ekstrak seluruh isi ZIP; (3) Buka rakitan dan drawing dari folder ekstrak; (4) Jalankan Find References dan pastikan tak ada baris menuju folder lama; (5) Periksa semua ukuran baut standar.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Dalam uji Clean-Room di laptop kedua tanpa koneksi ke drive jaringan kantor, drawing kotak roda gigi terbuka dalam 6 detik, 14 item BOM terisi utuh, dan 22 jalur Find References menunjuk ke `C:\Temp_Test\Gearbox_Extract\`. Latihan: Ekstrak ZIP hasil Subbab B ke folder baru, buka drawing, dan periksa jalur Find References.</p>
<h4>Batas Cakupan</h4><p>Membahas verifikasi pembukaan paket CAD lokal; uji integritas checksum tingkat server di luar buku ini.</p>
<h4>Keterkaitan</h4><p>Memverifikasi Pack and Go Subbab B sebelum penyerahan ke mitra atau pengarsipan format netral di Subbab D.</p>
<h4>Kesalahan umum</h4><p>Menguji hasil ekstrak tanpa memindahkan folder asli membuat CAD dapat membaca file asli, sehingga tautan putus tak terdeteksi.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); Autodesk (2026).</p>
</details>
<details>
<summary><h3>D. Menyertakan Paket Netral Pendamping (STEP AP242, eDrawings, 3D PDF, dan BOM CSV)</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membahas paket pendamping berformat netral agar penerima tanpa lisensi atau versi CAD sama dapat memeriksa rakitan 3D.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu melengkapi berkas asli dengan paket netral berisi STEP AP242, gambar PDF vektor, BOM XLSX/CSV, dan file penampil ringan.</p>
<h4>Poin bahasan</h4><p>Kebutuhan mitra dengan versi CAD berbeda (downward incompatibility); STEP AP242 untuk CAD lain, PDF 2D untuk bengkel, BOM XLSX/CSV untuk pengadaan, serta eDrawings/3D PDF untuk tinjauan manajemen.</p>
<h4>Definisi &amp; notasi</h4><p>CAD umumnya tidak kompatibel mundur (file versi 2026 tidak dapat dibuka di versi 2023); karena itu paket serah terima universal wajib memuat berkas asli dan STEP AP242 netral.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) Siapkan folder pengiriman dengan sub-folder `01_Native_CAD_Pack/` dan `02_Neutral_Universal/`; (2) Isi `02_Neutral_Universal/` dengan `.stp` (STEP AP242 dengan Assembly Structure), `.pdf` (gambar kerja 2D vektor), `.xlsx`/`.csv` (BOM tervalidasi), dan `.easm`/3D PDF; (3) Sertakan `README.txt` berisi versi CAD dan daftar isi paket.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Bengkel mitra memakai CAD versi 2022, perancang versi 2026. Subfolder `02_Neutral_Universal/` memuat `ASM-GRBX-001_AP242.stp` dan PDF gambar kerja agar bengkel dapat memeriksa dimensi, membuka susunan rakitan 3D, dan memproduksi komponen tanpa kendala versi. Latihan: Buat folder pengiriman berisi Pack and Go serta STEP AP242, PDF, dan BOM CSV.</p>
<h4>Batas Cakupan</h4><p>Membahas paket pertukaran data rakitan netral; enkripsi atau tanda tangan digital kontrak komersial di luar cakupan buku ini.</p>
<h4>Keterkaitan</h4><p>Mengintegrasikan ekspor STEP AP242 Bab 7 Subbab F dan snapshot rilis Bab 16 Subbab E.</p>
<h4>Kesalahan umum</h4><p>Mengirim native CAD versi terbaru ke pemasok tanpa STEP AP242 atau PDF membuat file tidak dapat dibuka.</p>
<p><strong>Sumber:</strong> ISO 10303-242 (2022); Schilling &amp; Shih (2026).</p>
</details>
<details>
<summary><h3>E. Komunikasi Versi CAD, Add-Ins, dan Font pada Dokumen Serah Terima</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membahas hal teknis yang kerap terlewat saat berbagi berkas antar-organisasi: versi perangkat lunak, font, dan templat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membuat lembar informasi teknis (`README_Transmittal.txt`) berisi versi CAD, standar unit, templat kop, dan font.</p>
<h4>Poin bahasan</h4><p>Pencatatan versi dan Service Pack CAD; font gambar teknik (ISO CP / Arial / Simplex) yang dapat menggeser teks etiket; penyertaan font non-standar atau opsi embed font di PDF.</p>
<h4>Definisi &amp; notasi</h4><p>Transmittal teknis lengkap menyertakan metadata E_env = {CAD_Software_Version, Unit_System, Drawing_Standard, Font_Family, Revision_ID, SHA256_or_FileCount}.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) Gunakan font standar, misalnya Arial atau ISO font bawaan CAD, pada templat dan kop; (2) Catat nama serta versi CAD, misalnya SOLIDWORKS 2026 SP1 atau FreeCAD 1.0; (3) Buat `README_Transmittal.txt` di root arsip berisi daftar file, revisi, dan catatan khusus.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Font khusus hanya terpasang di komputer kantor pusat. Di komputer bengkel, font berubah menjadi Times New Roman yang lebih lebar sehingga teks menabrak kotak etiket. Mengganti font templat dengan `Arial` dan mencatat versi CAD di `README_Transmittal.txt` mencegah pergeseran. Latihan: Susun `README_Transmittal.txt` untuk paket kotak roda gigi.</p>
<h4>Batas Cakupan</h4><p>Terbatas pada catatan teknis serah terima dokumen rekayasa CAD; dokumen kontrak proyek di luar cakupan buku ini.</p>
<h4>Keterkaitan</h4><p>Melengkapi uji Clean-Room Subbab C sebelum daftar periksa akhir Subbab F.</p>
<h4>Kesalahan umum</h4><p>Mengirim ZIP tanpa catatan versi perangkat lunak dan tanggal revisi menyulitkan penerima membedakan paket terbaru dari kiriman minggu lalu.</p>
<p><strong>Sumber:</strong> ISO 7573 (2008); ISO 6433 (2012); Schilling &amp; Shih (2026).</p>
</details>
<details>
<summary><h3>F. Checklist Akhir Kesiapan Paket Rakitan Digital Sebelum Pengiriman Produksi</h3></summary>
<p><strong>Catatan:</strong> Subbab ini merangkum audit akhir standar mutu Buku 22 sebelum paket dikirim ke produksi atau mitra.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memverifikasi mates, interferensi, BOM, gambar kerja, massa, dan keutuhan paket.</p>
<h4>Poin bahasan</h4><p>Audit 7 gerbang: (1) 0 error/warning mates; (2) 0 interferensi cacat dan masalah clearance/akses alat; (3) semua konfigurasi varian lolos rebuild; (4) BOM ISO 7573 tervalidasi dan massa cocok dengan 3D; (5) gambar rakitan 2D + balon ISO 6433 lengkap; (6) Pack and Go lolos uji Clean-Room; (7) paket netral STEP AP242 + PDF + README tersedia.</p>
<h4>Definisi &amp; notasi</h4><p>Paket rakitan digital Siap Kirim Produksi jika 7 indikator gerbang akhir bernilai LULUS, 100% terpenuhi tanpa pengecualian tak terdokumentasi.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) Periksa 7 gerbang pada model, BOM, gambar 2D, dan ZIP Pack and Go; (2) Catat hasil, tanggal, dan nama pemeriksa di `README_Transmittal.txt`; (3) Kirim melalui saluran resmi tim atau repositori/PDM.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Sebelum mengirim `ASM-GRBX-001 Rev B` ke bengkel, perancang meluluskan 7 gerbang: 0 error mate, V_int = 0 mm^3, massa BOM 16,84 kg cocok dengan CAD, 14 balon terverifikasi 1-ke-1, uji Clean-Room ZIP sukses 100%, serta PDF vektor dan STEP AP242 lengkap. Latihan: Audit 7 gerbang proyek rakitan dan dokumentasikan hasilnya.</p>
<h4>Batas Cakupan</h4><p>Menjadi batas akhir Perakitan Digital (Buku 22); analisis tegangan berlanjut ke Buku 23 dan pengelolaan vault perusahaan ke Buku 24.</p>
<h4>Keterkaitan</h4><p>Merangkum Bab 1 hingga Bab 19 sebagai gerbang penutup Buku 22.</p>
<h4>Kesalahan umum</h4><p>Kesalahan umum adalah mengirim ZIP tanpa uji Clean-Room dan rekonsiliasi massa BOM.</p>
<p><strong>Sumber:</strong> ISO 7573 (2008); ISO 6433 (2012); Schilling &amp; Shih (2026).</p>
</details>
</details>

<h2>Daftar Pustaka</h2>
<ul>
<li>Autodesk. (2026). <em>Autodesk Inventor &amp; Fusion Assembly Modeling, Constraints, Interference Analysis, and Pack and Go Documentation</em>. Autodesk Inc.</li>
<li>FreeCAD Documentation. (2025). <em>Assembly Workbench, Joints, Grounded Components, Exploded Views, and Bill of Materials</em>. FreeCAD Project.</li>
<li>ISO 10303-242. (2022). <em>Industrial automation systems and integration - Product data representation and exchange - Part 242: Application protocol: Managed model-based 3D engineering (STEP AP242)</em>. International Organization for Standardization.</li>
<li>ISO 128-50. (2001). <em>Technical drawings - General principles of presentation - Part 50: Basic conventions for representing areas on cuts and sections</em>. International Organization for Standardization.</li>
<li>ISO 286-1. (2010). <em>Geometrical product specifications (GPS) - ISO code system for tolerances on linear sizes - Part 1: Basis of tolerances, deviations and fits</em>. International Organization for Standardization.</li>
<li>ISO 5457. (1999). <em>Technical product documentation - Sizes and layout of drawing sheets</em>. International Organization for Standardization.</li>
<li>ISO 6433. (2012). <em>Technical product documentation - Part references</em>. International Organization for Standardization.</li>
<li>ISO 7200. (2004). <em>Technical product documentation - Data fields in title blocks and document headers</em>. International Organization for Standardization.</li>
<li>ISO 7573. (2008). <em>Technical product documentation - Parts lists</em>. International Organization for Standardization.</li>
<li>Schilling, P. J., &amp; Shih, R. H. (2026). <em>Parametric Modeling with SOLIDWORKS 2026</em>. SDC Publications.</li>
</ul>
