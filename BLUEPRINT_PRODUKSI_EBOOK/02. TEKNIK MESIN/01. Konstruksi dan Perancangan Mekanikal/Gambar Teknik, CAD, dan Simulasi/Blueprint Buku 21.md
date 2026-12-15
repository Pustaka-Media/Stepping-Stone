<h1>Pemodelan 3D Parametrik: Sketsa, Constraint, dan Fitur</h1>

<h2>Daftar Bab Buku 21</h2>

<p><strong>Batas Cakupan:</strong> Desain berbasis fitur (feature-based parametric modeling) pada tingkat komponen tunggal (part) memakai CAD netral (SolidWorks, Autodesk Inventor, Fusion 360, FreeCAD): anatomi feature tree dan representasi B-rep/CSG, sketsa 2D terikat kendala geometris dan dimensi, derajat kebebasan (DOF) dan persamaan parameter, fitur dasar extrude dan revolve, fitur sapuan (sweep) dan transisi (loft), geometri referensi tambahan, fitur detail manufaktur (fillet, chamfer, draft, shell, rib), lubang standar dan ulir kosmetik, pola fitur (pattern) dan pencerminan (mirror), design intent dan teknik BORN, multi-bodi padat, konfigurasi part dan tabel desain, pustaka komponen dan fitur pengguna, properti massa dan pemeriksaan geometri, pembuatan tampak gambar 2D asosiatif dasar dari model 3D, pertukaran data STEP AP242/IGES/STL, diagnosis kegagalan regenerasi model, serta integrasi ke perakitan digital dan CAE. TIDAK membahas alur kerja drafting 2D mandiri (milik Buku 20), perakitan multi-komponen, mates, deteksi tabrakan, dan ekstraksi BOM rakitan (milik Buku 22), simulasi tegangan dan aliran CAE/FEA (milik Buku 23), maupun manajemen PDM/PLM (milik Buku 24).</p>


<details>
<summary><h2>Bab 1: Prinsip Pemodelan Parametrik Berbasis Fitur dan Feature Tree</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas fondasi pemodelan 3D parametrik berbasis fitur, feature tree, representasi matematis benda padat, dan perencanaan alur kerja sebelum membuat sketsa.</p>
<details>
<summary><h3>A. Perbedaan Pemodelan Langsung dan Parametrik Berbasis Fitur</h3></summary>
<p><strong>Catatan:</strong> Direct modeling dan parametric feature-based modeling untuk merancang komponen mekanikal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membedakan perubahan geometri pada pemodelan langsung dan parametrik berbasis fitur, serta memilih pendekatan untuk desain komponen berulang.</p>
<h4>Poin bahasan</h4><p>Pemodelan langsung (push-pull wajah tanpa riwayat); pemodelan parametrik berbasis fitur (sketsa, parameter, urutan fitur); dampak revisi dimensi pada konsistensi model; peran solver kendala dalam memperbarui geometri.</p>
<h4>Definisi &amp; notasi</h4><p>Pemodelan parametrik membangun model 3D dengan menyimpan dimensi dan relasi geometris sebagai parameter penggerak (driving parameters). Pemodelan langsung memanipulasi wajah (face) dan tepi (edge) secara lokal tanpa riwayat sketsa.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: 1) identifikasi kebutuhan varian ukuran atau revisi berulang; 2) jika ada, gunakan pemodelan parametrik berbasis fitur; 3) untuk memperbaiki cepat geometri impor tanpa riwayat, gunakan pemodelan langsung; 4) catat ketergantungan dimensi sebelum menjalankan fitur.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada model parametrik, mengubah diameter lubang poros dari 20 mm menjadi 24 mm otomatis memperbarui lebar alur pasak dari 6 mm menjadi 8 mm jika terhubung dengan rumus. Pada pemodelan langsung, wajah lubang dan alur harus digeser terpisah. Latihan: Pilih paradigma untuk seri braket 5 ukuran (jawab: parametrik berbasis fitur) dan menambal lubang pada berkas STEP pemasok tanpa riwayat (jawab: pemodelan langsung).</p>
<h4>Batas Cakupan</h4><p>Tidak membahas pemodelan permukaan bebas (freeform surface) atau pemetaan ulang fitur impor otomatis, yang dibahas di Bab 16.</p>
<h4>Keterkaitan</h4><p>Paradigma parametrik menjadi landasan memahami anatomi feature tree di Subbab B dan perencanaan alur fitur di Subbab E.</p>
<h4>Kesalahan umum</h4><p>Memakai perangkat lunak parametrik seperti pemodelan langsung, dengan menumpuk fitur potong dan tambah untuk mengoreksi ukuran, bukan mengedit parameter sketsa awal. Cegah dengan menyunting fitur induk pada feature tree.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); Autodesk (2026), How Inventor Supports Parametric Parts and Assemblies</p>
</details>

<details>
<summary><h3>B. Anatomi Feature Tree dan Hubungan Induk-Anak Fitur</h3></summary>
<p><strong>Catatan:</strong> Hierarki feature tree dan ketergantungan induk-anak (parent-child) antarfitur dalam satu part.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membaca urutan regenerasi feature tree dan mengidentifikasi fitur induk serta anak sebelum menyunting atau menghapus.</p>
<h4>Poin bahasan</h4><p>Urutan regenerasi kronologis dari atas ke bawah; sketsa sebagai induk fitur padat; referensi wajah atau tepi yang membentuk relasi induk-anak; dampak penekanan (suppress) dan penghapusan fitur induk.</p>
<h4>Definisi &amp; notasi</h4><p>Feature tree (pohon riwayat) adalah daftar kronologis bidang dasar, sketsa, fitur padat, dan geometri referensi pembentuk part. Fitur induk (parent) menjadi acuan, sedangkan fitur anak (child) bergantung pada geometri induk.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: 1) klik kanan fitur target pada feature tree; 2) buka diagram ketergantungan (parent/child); 3) periksa fitur anak yang menempel pada wajah atau tepi fitur induk; 4) bila perlu, pindahkan referensi anak ke bidang dasar sebelum menyunting atau menghapus induk.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Flens silinder berdiameter 100 mm dan tebal 15 mm (Extrude1, induk) memiliki 6 lubang baut (Hole1, anak) pada wajah atas Extrude1. Jika Extrude1 dihapus, Hole1 gagal karena kehilangan bidang penempatan. Latihan: Identifikasi induk antara Sketsa1, Boss-Extrude1, dan Fillet1 pada tepi Boss-Extrude1 (jawab: Sketsa1 induk Boss-Extrude1, dan Boss-Extrude1 induk Fillet1).</p>
<h4>Batas Cakupan</h4><p>Terbatas pada feature tree satu berkas part; pohon rakitan multi-komponen dibahas pada Buku 22.</p>
<h4>Keterkaitan</h4><p>Relasi induk-anak menjadi prasyarat teknik pengurutan fitur dan teknik BORN pada Bab 10.</p>
<h4>Kesalahan umum</h4><p>Langsung menghapus fitur induk tanpa memeriksa fitur anak, sehingga memicu puluhan galat berantai. Cegah dengan fitur Rollback atau pemeriksaan Parent/Child.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); Autodesk (2023), About Part Modeling in Autodesk Inventor</p>
</details>

<details>
<summary><h3>C. Representasi B-rep dan CSG dalam Kernel Geometri 3D</h3></summary>
<p><strong>Catatan:</strong> Representasi volume padat dalam kernel CAD memakai Boundary Representation (B-rep) dan Constructive Solid Geometry (CSG).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menjelaskan perbedaan B-rep dan CSG serta kaitannya dengan keutuhan topologi wajah, tepi, dan simpul saat ekspor model.</p>
<h4>Poin bahasan</h4><p>Komponen topologi B-rep (vertex, edge, face, shell, solid); operasi himpunan CSG (union, difference, intersection); hubungan riwayat fitur (mirip CSG) dengan evaluasi batas permukaan (B-rep) pada kernel modern.</p>
<h4>Definisi &amp; notasi</h4><p>B-rep (Boundary Representation) mendeskripsikan benda padat melalui batas permukaan tertutup berupa simpul (V), tepi (E), dan wajah (F). CSG membangun benda padat dari primitif sederhana dengan operasi Boolean. Rumus Euler-Poincare untuk polihedron sederhana tanpa lubang tembus: V - E + F = 2.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: 1) pastikan permukaan membentuk cangkang tertutup (watertight shell); 2) periksa persamaan Euler-Poincare pada benda tanpa rongga; 3) hindari tepi nol atau wajah berpotongan diri saat menggabungkan fitur.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Balok padat sederhana memiliki 8 simpul (V=8), 12 tepi (E=12), dan 6 wajah (F=6), sehingga V - E + F = 8 - 12 + 6 = 2 (memenuhi syarat benda padat tertutup). Latihan: Hitung V - E + F untuk prisma segilima padat tanpa lubang (jawab: V=10, E=15, F=7, sehingga 10 - 15 + 7 = 2).</p>
<h4>Batas Cakupan</h4><p>Tidak membahas pemrograman kernel matematika NURBS tingkat lanjut atau algoritma meshing untuk pencetakan 3D, yang dibahas pada Bab 16.</p>
<h4>Keterkaitan</h4><p>Pemahaman B-rep menjadi dasar memahami masalah penamaan topologi (Bab 10) dan ekspor STEP AP242 (Bab 16).</p>
<h4>Kesalahan umum</h4><p>Menganggap model permukaan terbuka (surface body) memiliki massa dan volume seperti B-rep padat tertutup. Cegah dengan memeriksa indikator Solid Bodies pada feature tree.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); ISO 10303-242 (2022)</p>
</details>

<details>
<summary><h3>D. Sistem Koordinat Lokal, Bidang Kerja Asal, dan Sumbu Referensi</h3></summary>
<p><strong>Catatan:</strong> Titik asal (origin) dan tiga bidang utama (Front, Top, Right) sebagai jangkar stabil model 3D.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memosisikan geometri dasar simetris terhadap titik asal dan tiga bidang kerja utama untuk mendukung perakitan dan penempatan gambar.</p>
<h4>Poin bahasan</h4><p>Titik asal (0, 0, 0) part; bidang utama Front (XY), Top (XZ), dan Right (YZ); tiga sumbu koordinat utama; manfaat menempatkan sumbu putar atau bidang simetri part pada origin.</p>
<h4>Definisi &amp; notasi</h4><p>Origin adalah titik acuan (0, 0, 0) mm pada sistem koordinat lokal part. Bidang kerja asal (default planes) ialah tiga bidang ortogonal tetap yang berpotongan di origin dan tidak berubah akibat modifikasi fitur.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: 1) tentukan orientasi pemasangan komponen di mesin nyata; 2) pilih bidang sesuai tampak depan gambar teknik; 3) ikat pusat simetri atau sumbu poros komponen tepat ke origin (0, 0, 0) mm; 4) gunakan bidang asal untuk pencerminan sebelum membuat bidang tambahan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada puli berdiameter luar 160 mm dan lebar 40 mm, menempatkan pusat lingkaran di origin dan mengekstrusi simetris (Mid Plane 40 mm) membuat bidang tengah tepat di z = 0 mm, sehingga alur mudah dicerminkan dan komponen mudah dipasang di rakitan. Latihan: Tentukan origin terbaik untuk pelat siku simetris berukuran 80 mm x 60 mm dengan satu lubang pusat (jawab: letakkan origin pada pusat lubang atau persimpangan sumbu simetri pelat).</p>
<h4>Batas Cakupan</h4><p>Subbab ini membahas sistem koordinat lokal satu part; sistem koordinat global rakitan dibahas pada Buku 22.</p>
<h4>Keterkaitan</h4><p>Jangkar asal mendukung pemilihan bidang sketsa pada Bab 2 dan teknik BORN pada Bab 10.</p>
<h4>Kesalahan umum</h4><p>Membuat sketsa pertama jauh dari origin tanpa kendala posisi, sehingga model sulit disejajarkan saat perakitan. Cegah dengan mengunci titik acuan sketsa pertama pada origin.</p>
<p><strong>Sumber:</strong> FreeCAD Documentation (2025), Basic Part Design Tutorial; Autodesk (2023)</p>
</details>

<details>
<summary><h3>E. Perencanaan Alur Pembuatan Part Sebelum Membuat Sketsa Pertama</h3></summary>
<p><strong>Catatan:</strong> Dekomposisi komponen mesin menjadi urutan fitur logis sebelum pemodelan CAD.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menyusun rencana urutan fitur (feature plan) dari blok dasar hingga detail manufaktur komponen mesin.</p>
<h4>Poin bahasan</h4><p>Dekomposisi bentuk menjadi fitur dasar (base feature), fitur sekunder (boss/cut), dan fitur akhir (fillet/chamfer/hole); pemecahan sketsa kompleks menjadi fitur sederhana; penentuan fitur yang dikerjakan belakangan.</p>
<h4>Definisi &amp; notasi</h4><p>Base feature adalah fitur padat pertama pembentuk volume utama komponen. Feature plan adalah daftar tertulis urutan fitur, bidang sketsa, dan dimensi penggerak sebelum pemodelan.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: 1) identifikasi bentuk dasar dominan (prismatik atau silindris) sebagai base feature; 2) urutkan fitur penambah dan pemotong utama; 3) buat lubang standar, ulir, dan pola setelah bentuk utama stabil; 4) tunda fillet dan chamfer hingga akhir, kecuali fillet fungsional yang menjadi acuan fitur lain.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk braket L berukuran 100 mm x 80 mm x 60 mm dengan 4 lubang baut dan fillet R5 mm, urutannya: 1) Extrude profil L sebagai base feature; 2) Extrude tulang pengaku (rib); 3) Hole Wizard 4 lubang baut; 4) Fillet R5 mm dan Chamfer 1 mm x 45°. Latihan: Susun 4 langkah membuat tutup bantalan berflens bundar dengan 6 lubang baut dan fillet leher (jawab: 1. Revolve profil badan dan flens; 2. Hole Wizard 1 lubang baut; 3. Circular Pattern 6 buah; 4. Fillet leher dan Chamfer tepi).</p>
<h4>Batas Cakupan</h4><p>Tidak membahas perencanaan proses pemesinan CAM atau urutan perakitan komponen di bengkel.</p>
<h4>Keterkaitan</h4><p>Rencana alur fitur memandu pembuatan sketsa pada Bab 2 dan fitur padat pada Bab 4 hingga Bab 9.</p>
<h4>Kesalahan umum</h4><p>Memasukkan semua detail fillet dan lubang kecil ke satu sketsa pertama yang rumit, sehingga sulit disunting. Cegah dengan memecah geometri menjadi fitur sederhana berurutan.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); Autodesk (2026)</p>
</details>

</details>
<details>
<summary><h2>Bab 2: Sketsa 2D dan Kendala Geometris</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penyusunan sketsa 2D yang bersih, stabil, dan terkendala geometris sebagai dasar fitur padat 3D.</p>
<details>
<summary><h3>A. Pemilihan Bidang Sketsa dan Proyeksi Tepi Referensi Stabil</h3></summary>
<p><strong>Catatan:</strong> Pemilihan bidang sketsa dan proyeksi geometri referensi yang aman.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memilih bidang sketsa dengan ketergantungan topologi minimal dan memproyeksikan tepi atau sketsa induk sebagai referensi.</p>
<h4>Poin bahasan</h4><p>Pemilihan bidang asal atau wajah model; fungsi Project Geometry / Convert Entities; risiko memproyeksikan tepi fillet atau wajah yang rentan hilang saat revisi.</p>
<h4>Definisi &amp; notasi</h4><p>Proyeksi referensi menyalin tepi, sumbu, atau sketsa sebelumnya ke bidang aktif sebagai garis acuan yang terhubung asosiatif.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: 1) utamakan bidang kerja asal atau bidang referensi turunan origin; 2) jika menggambar pada wajah padat, pilih wajah fungsional utama; 3) proyeksikan sumbu atau garis sketsa induk, bukan tepi hasil fillet; 4) jadikan garis proyeksi geometri konstruksi jika bukan kontur fitur.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Saat membuat lubang baut pada flens dengan fillet R4 mm di tepi luar, proyeksikan sumbu pusat silinder atau tepi lingkaran luar sebelum fillet agar posisi lubang stabil. Latihan: Mengapa memproyeksikan tepi sketsa induk lebih aman daripada tepi bodi 3D hasil potongan? (jawab: sketsa induk tidak mengalami perubahan ID topologi saat fitur hilir disunting).</p>
<h4>Batas Cakupan</h4><p>Tidak membahas sketsa 3D spasial untuk jalur pipa kompleks, yang dibahas pada pengantar Sweep di Bab 5.</p>
<h4>Keterkaitan</h4><p>Bidang sketsa yang stabil mendukung pengendalian masalah penamaan topologi pada Bab 10.</p>
<h4>Kesalahan umum</h4><p>Memproyeksikan seluruh wajah otomatis dapat memenuhi sketsa dengan garis bertumpuk; solusi: hanya memproyeksikan titik atau garis acuan yang diperlukan.</p>
<p><strong>Sumber:</strong> FreeCAD Documentation (2025), Basic Part Design Tutorial; Schilling &amp; Shih (2026)</p>
</details>

<details>
<summary><h3>B. Entitas Sketsa Dasar dan Geometri Konstruksi</h3></summary>
<p><strong>Catatan:</strong> Entitas sketsa standar dan fungsi garis konstruksi sebagai kerangka bantu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membedakan kontur aktif dari geometri konstruksi dan membuat profil tertutup dengan garis bantu.</p>
<h4>Poin bahasan</h4><p>Garis, busur, lingkaran, poligon, slot, dan spline; konversi garis ke mode konstruksi (for construction); fungsi garis konstruksi untuk mengikat posisi tanpa memutus kontur tertutup.</p>
<h4>Definisi &amp; notasi</h4><p>Entitas kontur aktif berupa garis padat yang dibaca fitur 3D sebagai batas profil; geometri konstruksi berupa garis putus-putus untuk posisi dan simetri, yang diabaikan solver fitur padat.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: 1) gambar sumbu simetri atau lingkaran pola baut (Pitch Circle Diameter/PCD) sebagai geometri konstruksi; 2) tempatkan lingkaran lubang aktual pada persimpangan garis konstruksi dan lingkaran PCD; 3) pastikan garis konstruksi tidak tertinggal sebagai garis aktif agar profil terbaca tunggal.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk membuat 4 lubang pada PCD 80 mm dengan sudut 45° dari sumbu horizontal, buat lingkaran berdiameter 80 mm dan dua garis miring 45° dalam mode konstruksi, lalu letakkan pusat lubang M8 pada titik potongnya. Latihan: Hitung jumlah entitas aktif dan konstruksi pada pelat bundar berdiameter 120 mm dengan 1 lingkaran PCD konstruksi 90 mm dan 6 lubang aktif berdiameter 10 mm (jawab: 7 entitas aktif, 1 lingkaran konstruksi).</p>
<h4>Batas Cakupan</h4><p>Tidak membahas pengeditan kurva B-spline permukaan kelas A di luar cakupan pemodelan padat mekanikal dasar.</p>
<h4>Keterkaitan</h4><p>Geometri konstruksi mempermudah penerapan kendala simetri dan tangensial pada Subbab C dan D.</p>
<h4>Kesalahan umum</h4><p>Lupa mengubah lingkaran PCD menjadi geometri konstruksi dapat memicu galat kontur bersilangan saat Extrude; periksa gaya garis aktif dan konstruksi.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); FreeCAD Documentation (2025), Sketcher Workbench</p>
</details>

<details>
<summary><h3>C. Kendala Sejajar, Tegak Lurus, Koinsiden, dan Koliner</h3></summary>
<p><strong>Catatan:</strong> Empat kendala geometris dasar untuk mengunci orientasi dan pertemuan entitas sketsa 2D.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menerapkan kendala Horizontal, Vertical, Parallel, Perpendicular, Coincident, dan Collinear untuk mengunci profil dasar.</p>
<h4>Poin bahasan</h4><p>Kendala terhadap sumbu sketsa (Horizontal/Vertical); antar-garis (Parallel/Perpendicular); pertemuan titik dan garis (Coincident/Collinear); identifikasi ikon kendala otomatis.</p>
<h4>Definisi &amp; notasi</h4><p>Coincident membuat dua titik atau titik dan kurva berimpit (menghilangkan 2 DOF translasi untuk dua titik); Collinear menempatkan dua segmen pada garis lurus tak hingga yang sama.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: 1) biarkan perangkat lunak menambahkan Horizontal/Vertical saat menggambar; 2) tambahkan Coincident pada ujung garis yang terpisah; 3) gunakan Collinear untuk menyelaraskan tepi tangga pelat; 4) gunakan Perpendicular untuk sudut 90° tanpa menumpuk dimensi sudut.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada profil L dengan 6 sisi, 1 kendala Coincident ke origin, 3 Horizontal, dan 3 Vertical pada segmen yang bertemu mengunci semua sudut 90° tanpa dimensi sudut 90°. Latihan: Kendala apa yang tepat untuk menyamakan ketinggian dua tepi atas alur yang terpisah celah tengah? (jawab: kendala Collinear).</p>
<h4>Batas Cakupan</h4><p>Subbab ini membahas kendala 2D dalam bidang sketsa; kendala antar-komponen 3D (mates) dibahas pada Buku 22.</p>
<h4>Keterkaitan</h4><p>Kendala dasar ini melengkapi kendala lengkung pada Subbab D sebelum pemberian dimensi di Bab 3.</p>
<h4>Kesalahan umum</h4><p>Menambahkan dimensi sudut 90° pada garis yang sudah memiliki Perpendicular membuat sketsa over-constrained; periksa ikon kendala aktif lebih dulu.</p>
<p><strong>Sumber:</strong> FreeCAD Documentation (2025), Sketcher Constraints; Schilling &amp; Shih (2026)</p>
</details>

<details>
<summary><h3>D. Kendala Konsentris, Tangensial, dan Simetri</h3></summary>
<p><strong>Catatan:</strong> Kendala geometris untuk kurva, lingkaran, busur, dan pencerminan sketsa.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menerapkan Concentric, Tangent, Equal, dan Symmetric untuk mengurangi dimensi yang perlu diketik ulang.</p>
<h4>Poin bahasan</h4><p>Concentric menyatukan pusat busur dan lubang; Tangent membuat transisi garis ke busur mulus; Equal menyamakan panjang atau radius; Symmetric mencerminkan geometri terhadap garis sumbu konstruksi.</p>
<h4>Definisi &amp; notasi</h4><p>Concentric menyatukan pusat dua lingkaran atau busur; Tangent membuat garis atau kurva bersinggungan di satu titik dengan kemiringan turunan pertama sama; Symmetric menempatkan dua titik atau entitas pada jarak sama terhadap sumbu.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: 1) buat sumbu konstruksi di tengah profil; 2) gunakan Symmetric untuk mengikat sisi kiri dan kanan; 3) terapkan Tangent pada sambungan garis miring ke lingkaran ujung; 4) gunakan Equal pada 4 lubang sudut agar cukup memberi 1 dimensi diameter.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Batang penghubung (connecting link) memiliki dua busur ujung R15 mm yang dihubungkan dua garis miring bersinggungan. Kendala Equal pada busur dan Tangent pada empat sambungan membuat pengguna cukup memberi 1 dimensi radius (15 mm) dan 1 jarak pusat (100 mm). Latihan: Untuk 8 lubang baut identik berdiameter 12 mm dalam satu sketsa, berapa dimensi diameter yang perlu ditulis jika Equal diterapkan? (jawab: cukup 1 dimensi diameter 12 mm).</p>
<h4>Batas Cakupan</h4><p>Tidak membahas kontinuitas kelengkungan tingkat lanjut (G2/G3 curvature continuity) untuk bodi otomotif.</p>
<h4>Keterkaitan</h4><p>Tangent dan Equal mengurangi jumlah parameter dimensi yang dibahas pada Bab 3.</p>
<h4>Kesalahan umum</h4><p>Ujung garis yang tampak menyentuh lingkaran belum tentu memiliki Tangent, sehingga dapat menimbulkan sudut patah mikro saat Extrude; pastikan simbol Tangent muncul.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); FreeCAD Documentation (2025)</p>
</details>

<details>
<summary><h3>E. Pemeriksaan Kontur Tertutup untuk Fitur Padat</h3></summary>
<p><strong>Catatan:</strong> Syarat kontur sketsa 2D agar dapat diekstrusi atau diputar menjadi benda padat tanpa galat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memeriksa kontur tertutup, mendeteksi celah mikro, dan membersihkan garis tumpang tindih sebelum keluar dari mode sketsa.</p>
<h4>Poin bahasan</h4><p>Syarat loop tertutup tunggal (watertight 2D contour); deteksi celah (Validate Sketch / Check Sketch for Feature); penanganan garis ganda; kontur bersarang (nested contours) untuk dinding berlubang.</p>
<h4>Definisi &amp; notasi</h4><p>Kontur tertutup (closed loop) adalah rangkaian entitas aktif yang bertemu tepat pada ujungnya (coincident), tanpa celah atau cabang T (lebih dari 2 garis bertemu di satu titik).</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: 1) periksa arsiran otomatis area dalam kontur sebagai indikator loop tertutup; 2) jalankan Check/Validate Sketch untuk mencari ujung terbuka di bawah toleransi 0,01 mm; 3) hapus segmen ganda bertumpuk; 4) pastikan tidak ada garis aktif yang membelah kontur, kecuali disengaja sebagai multi-kontur.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Dua garis sejajar bertemu di sudut kanan dengan celah 0,05 mm akibat klik meleset; Extrude dapat gagal atau hanya menghasilkan permukaan tipis (thin feature). Validate Sketch menemukan 1 missing coincidence dan menutupnya menjadi loop solid. Latihan: Apa akibat 3 garis aktif pada satu titik sudut profil segi empat (cabang T)? (jawab: solver fitur padat menolak solid tunggal atau meminta pemilihan kontur manual karena topologi loop ambigu).</p>
<h4>Batas Cakupan</h4><p>Subbab ini membahas pemeriksaan sebelum fitur dibuat; pemulihan fitur yang sudah rusak dibahas pada Bab 17.</p>
<h4>Keterkaitan</h4><p>Kontur tertutup wajib diperiksa sebelum pendimensian pada Bab 3 dan fitur Extrude/Revolve pada Bab 4.</p>
<h4>Kesalahan umum</h4><p>Menggambar garis baru di atas garis lama dapat membuat segmen berimpit berpanjang nol; solusi: Trim dan memeriksa daftar entitas sebelum menutup sketsa.</p>
<p><strong>Sumber:</strong> FreeCAD Documentation (2025), Sketcher ValidateSketch; Schilling &amp; Shih (2026)</p>
</details>

</details>
<details>
<summary><h2>Bab 3: Kendala Dimensi, Derajat Kebebasan, dan Persamaan Parameter</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas DOF sketsa 2D, status solver, nama parameter, dan relasi matematis antardimensi.</p>
<details>
<summary><h3>A. Menghitung Derajat Kebebasan (DOF) Geometri Sketsa 2D</h3></summary>
<p><strong>Catatan:</strong> Perhitungan matematis DOF pada entitas sketsa 2D.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menghitung sisa DOF sketsa sederhana serta jumlah minimum kendala atau dimensi yang diperlukan.</p>
<h4>Poin bahasan</h4><p>DOF titik (2), garis (4), lingkaran (3), dan busur (5); pengurangan DOF oleh kendala geometris dan dimensi; indikator DOF solver.</p>
<h4>Definisi &amp; notasi</h4><p>Derajat Kebebasan (DOF) adalah jumlah minimum parameter independen untuk menentukan unik posisi, orientasi, dan ukuran entitas sketsa 2D. Rumus: DOF_sisa = Total_DOF_entitas - Jumlah_kendala_independen.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: 1) hitung total DOF entitas bebas (titik=2, garis=4, lingkaran=3, busur=5); 2) kurangi kendala geometris (Coincident titik-titik=-2, Horizontal/Vertical=-1, Parallel=-1, Perpendicular=-1, Tangent=-1, Concentric=-2, Equal radius=-1); 3) kurangi 1 untuk tiap dimensi jarak atau sudut; 4) targetkan DOF_sisa = 0.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Lingkaran bebas memiliki 3 DOF (x_pusat, y_pusat, diameter). Pusat diikat Coincident ke origin (-2 DOF) dan diberi dimensi diameter 40 mm (-1 DOF), sehingga DOF_sisa = 3 - 2 - 1 = 0 (terkunci penuh). Latihan: Hitung DOF sisa garis bebas (4 DOF) dengan satu ujung Coincident ke origin (-2 DOF) dan kendala Horizontal (-1 DOF) (jawab: 4 - 2 - 1 = 1 DOF sisa, yaitu panjang garis).</p>
<h4>Batas Cakupan</h4><p>Perhitungan dibatasi pada sketsa 2D bidang datar; DOF komponen 3D dalam perakitan dibahas pada Buku 22.</p>
<h4>Keterkaitan</h4><p>DOF membantu menjelaskan perubahan status solver pada Subbab B.</p>
<h4>Kesalahan umum</h4><p>Menambah dimensi saat DOF sudah 0 dapat terjadi karena kendala geometris telah mengunci arah tersebut. Cegah dengan memantau penghitung DOF pada panel solver.</p>
<p><strong>Sumber:</strong> FreeCAD Documentation (2025), Sketcher Workbench; Schilling &amp; Shih (2026)</p>
</details>

<details>
<summary><h3>B. Status Sketsa Under-Constrained, Fully Constrained, dan Over-Constrained</h3></summary>
<p><strong>Catatan:</strong> Tiga status solver serta diagnosis dan penyelesaian konflik kendala.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengenali warna dan pesan status sketsa serta mengubah sketsa kurang atau berlebih kendala menjadi terkunci penuh.</p>
<h4>Poin bahasan</h4><p>Under-Constrained (masih bisa digeser), Fully Constrained (terkunci unik, DOF=0), dan Over-Constrained / Conflicting (kendala berlebih atau bertentangan); uji seret (drag test) untuk menemukan DOF tersisa.</p>
<h4>Definisi &amp; notasi</h4><p>Under-constrained berarti DOF_sisa > 0; Fully constrained berarti DOF_sisa = 0 tanpa konflik; Over-constrained berarti kendala melebihi DOF tersedia atau bertentangan secara matematis.</p>
<h4>Rumus &amp; prosedur</h4><p>Penanganan status: 1) jika under-constrained, seret titik atau garis biru untuk melihat arah gerak bebas; 2) tambahkan kendala geometris atau dimensi pada arah itu; 3) jika over-constrained (merah/oranye), hapus kendala redundan yang ditunjuk solver atau ubah dimensi berlebih menjadi dimensi acuan (driven).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Persegi panjang dengan sudut terkunci ke origin memiliki 4 garis (total 16 DOF), 4 Coincident sudut (-8), 2 Horizontal (-2), 2 Vertical (-2), dan Coincident ke origin (-2), sehingga tersisa 2 DOF (lebar dan tinggi). Dimensi lebar 80 mm, tinggi 50 mm, dan diagonal 94,34 mm membuat sketsa over-constrained karena diagonal sudah ditentukan oleh Pythagoras. Latihan: Bagaimana menyimpan panjang diagonal 94,34 mm sebagai informasi tanpa over-constrained? (jawab: ubah dimensi diagonal menjadi Driven/Reference Dimension).</p>
<h4>Batas Cakupan</h4><p>Konflik mate perakitan 3D dibahas pada Buku 22.</p>
<h4>Keterkaitan</h4><p>Status Fully Constrained wajib dicapai sebelum menamai parameter dan menulis persamaan pada Subbab C dan D.</p>
<h4>Kesalahan umum</h4><p>Sketsa kerap dibiarkan under-constrained karena bentuknya tampak pas. Cegah dengan mewajibkan DOF = 0 sebelum menutup setiap sketsa.</p>
<p><strong>Sumber:</strong> FreeCAD Documentation (2025), Basic Part Design Tutorial; Autodesk (2023)</p>
</details>

<details>
<summary><h3>C. Penamaan Parameter Dimensi Penggerak (Driving) dan Acuan (Driven)</h3></summary>
<p><strong>Catatan:</strong> Tabel parameter, nama dimensi bermakna, serta pemisahan dimensi penggerak dan acuan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menamai parameter pada tabel Parameters / Equations serta membedakan dimensi penggerak dan acuan.</p>
<h4>Poin bahasan</h4><p>Nama parameter tanpa spasi dan deskriptif, seperti diameter_poros dan tebal_flens; driving dimension mengontrol geometri, sedangkan driven dimension membaca hasil ukur; akses melalui kotak dialog Parameters.</p>
<h4>Definisi &amp; notasi</h4><p>Driving dimension adalah dimensi aktif yang menentukan ukuran geometri sketsa atau fitur. Driven (reference) dimension pasif, dihitung otomatis dari geometri, dan tidak dapat disunting langsung.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: 1) identifikasi dimensi utama yang sering diubah; 2) buka tabel Parameters atau properti dimensi; 3) ganti nama bawaan seperti d0 atau D1@Sketch1 dengan nama deskriptif, misalnya panjang_total atau jarak_baut; 4) tandai dimensi pemeriksa sebagai Driven.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada pelat dudukan, lebar_pelat = 120 mm dan jarak_lubang = 90 mm menjadi driving dimensions, sedangkan sisa tepi sebagai driven dimension (15 mm). Jika lebar_pelat menjadi 140 mm, driven dimension berubah menjadi 25 mm. Latihan: Beri nama parameter tanpa spasi untuk tebal dinding rumah bantalan sebesar 8 mm (jawab: tebal_dinding).</p>
<h4>Batas Cakupan</h4><p>Pengelolaan parameter dibatasi pada satu berkas part; penautan lintas part dalam rakitan dibahas pada Buku 22.</p>
<h4>Keterkaitan</h4><p>Parameter deskriptif menjadi variabel masukan untuk rumus pada Subbab D.</p>
<h4>Kesalahan umum</h4><p>Nama d1 hingga d145 menyulitkan pengguna berikutnya menemukan dimensi yang perlu diubah. Cegah dengan menamai dimensi kunci sejak fitur dibuat.</p>
<p><strong>Sumber:</strong> Autodesk (2023), About Part Modeling in Autodesk Inventor; FreeCAD Documentation (2025)</p>
</details>

<details>
<summary><h3>D. Relasi Aljabar dan Persamaan Antar-Dimensi Sketsa</h3></summary>
<p><strong>Catatan:</strong> Persamaan matematis dan fungsi logika sederhana untuk mengaitkan parameter otomatis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membuat persamaan di sketsa dan fitur agar perubahan dimensi penggerak memperbarui dimensi turunan konsisten.</p>
<h4>Poin bahasan</h4><p>Operator aritmetika (+, -, *, /) dan konstanta pi dalam ekspresi CAD; variabel global (Global Variables); pengaitan dimensi antarfitur; validasi satuan.</p>
<h4>Definisi &amp; notasi</h4><p>Persamaan parameter (equation/expression) mengikat nilai dimensi pada dimensi lain atau variabel global, misalnya d_dalam = d_luar - 2 * tebal_dinding.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: 1) tetapkan variabel induk atau dimensi penggerak utama; 2) klik nilai dimensi anak dan ketik tanda sama dengan (=) untuk masuk mode persamaan; 3) rujuk nama parameter induk dengan operasi yang satuannya konsisten; 4) ubah nilai induk dan periksa pembaruan geometri.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pipa silinder memiliki diameter_luar = 60 mm dan tebal_dinding = 5 mm. Dengan diameter_dalam = diameter_luar - 2 * tebal_dinding = 60 - 2 * 5 = 50 mm, diameter dalam menjadi 70 mm jika diameter_luar dinaikkan menjadi 80 mm. Latihan: Tulis persamaan jarak pusat dua lubang (jarak_lubang) pada pelat sepanjang L = 150 mm jika jarak dari tiap tepi selalu 0,15 * L (jawab: jarak_lubang = L - 2 * (0,15 * L) = 0,7 * L = 105 mm).</p>
<h4>Batas Cakupan</h4><p>Otomasi pemrograman API eksternal tingkat lanjut (VBA/iLogic/Python macro) tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Persamaan parameter menjadi inti pengendalian varian ukuran dan tabel desain pada Bab 12.</p>
<h4>Kesalahan umum</h4><p>Membagi panjang (mm) dengan panjang lain lalu memasukkannya ke dimensi panjang tanpa mengalikannya kembali dengan satuan panjang menimbulkan galat satuan. Cegah dengan memeriksa konsistensi dimensi fisik persamaan.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); FreeCAD Documentation (2025), Sketcher Examples</p>
</details>

<details>
<summary><h3>E. Strategi Skema Pendimensian Sketsa yang Tahan Perubahan</h3></summary>
<p><strong>Catatan:</strong> Pilihan titik referensi dimensi (datum atau berantai) agar perubahan nilai tidak mengacaukan sketsa.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memilih pendimensian datum atau berantai sesuai fungsi komponen dan mencegah pembalikan arah garis (sketch flip).</p>
<h4>Poin bahasan</h4><p>Pendimensian datum (baseline) dan berantai (chain); pemilihan tepi fungsional; sketch flip akibat perubahan ukuran drastis; urutan dimensi dari besar ke kecil.</p>
<h4>Definisi &amp; notasi</h4><p>Pendimensian datum mengukur semua fitur dari satu bidang atau sumbu acuan. Sketch flip adalah pembalikan orientasi segmen sketsa saat dimensi melewati batas geometri tetangga.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: 1) terapkan kendala geometris sebelum memberi dimensi; 2) beri dimensi terbesar (panjang total, lebar total) lebih dulu agar skala stabil; 3) ikat fitur fungsional dari datum utama atau sumbu simetri; 4) hindari dimensi berantai yang mengakumulasi pergeseran.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada pelat sepanjang 200 mm, 3 lubang berjarak 40 mm, 100 mm, dan 160 mm dari tepi kiri (datum). Jika panjang pelat menjadi 250 mm, posisi lubang terhadap datum kiri tidak berubah. Jika lubang ketiga diukur 40 mm dari tepi kanan, posisinya ikut bergeser. Latihan: Urutkan dimensi profil tangga dua tingkat agar tidak terbalik saat diedit (jawab: kunci sudut siku dan origin, beri dimensi panjang total dan tinggi total terbesar, lalu dimensi anak tangga).</p>
<h4>Batas Cakupan</h4><p>Pembahasan terbatas pada sketsa 2D di lingkungan pemodelan; toleransi GD&amp;T pada gambar kerja 2D dibahas pada Buku 20 dan Bab 15.</p>
<h4>Keterkaitan</h4><p>Skema tahan perubahan menjadi jembatan menuju fitur padat Extrude dan Revolve pada Bab 4.</p>
<h4>Kesalahan umum</h4><p>Memberi dimensi detail kecil sebelum ukuran keseluruhan dapat membuat profil melintir. Cegah dengan mendimensikan batas luar terbesar lebih dahulu.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); Autodesk (2026)</p>
</details>

</details>
<details>
<summary><h2>Bab 4: Fitur Dasar Extrude dan Revolve</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pembuatan volume padat 3D dengan penarikan lurus (Extrude) dan pemutaran terhadap sumbu (Revolve), perhitungan volume, serta pemilihan fitur.</p>
<details>
<summary><h3>A. Extrude Bos dan Extrude Cut dengan Kondisi Batas Blind hingga Up-To-Surface</h3></summary>
<p><strong>Catatan:</strong> Kondisi batas (End Condition) pada fitur Extrude penambah material (Boss) dan pemotong material (Cut).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memilih Blind, Through All, Up To Next, dan Up To Surface sesuai desain intent komponen.</p>
<h4>Poin bahasan</h4><p>Perbedaan Extrude Boss dan Extrude Cut; Blind (jarak tetap), Through All (tembus seluruh bodi), Up To Next, Up To Surface/Vertex; arah balik (Flip Direction) dan potongan sisi luar (Flip Side to Cut).</p>
<h4>Definisi &amp; notasi</h4><p>Extrude membentuk volume padat dengan menggerakkan profil sketsa 2D sepanjang vektor normal bidang sketsa; End Condition menentukan penghentian kedalaman ekstrusi.</p>
<h4>Rumus &amp; prosedur</h4><p>Pilih kondisi batas: 1) Blind untuk kedalaman tetap yang tidak bergantung pada ketebalan komponen lain, misalnya kantong 10 mm; 2) Through All untuk lubang baut tembus yang tetap tembus saat ketebalan pelat berubah dari 12 mm menjadi 20 mm; 3) Up To Surface agar fitur berakhir rata pada permukaan miring atau melengkung.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Lubang berdiameter 14 mm dibuat pada dinding setebal 15 mm. Dengan Blind 15 mm, perubahan tebal dinding menjadi 22 mm menyisakan 7 mm material, sehingga lubang buntu; Through All otomatis menembus 22 mm. Latihan: Kondisi batas teraman untuk rusuk penyangga yang harus selalu menempel pada dinding silinder berdiameter variabel? (jawab: Up To Next atau Up To Surface mengarah ke permukaan silinder).</p>
<h4>Batas Cakupan</h4><p>Pembahasan terbatas pada ekstrusi lurus tegak lurus bidang sketsa; ekstrusi mengikuti kurva lengkung dibahas pada Bab 5.</p>
<h4>Keterkaitan</h4><p>Kondisi batas Extrude menjadi dasar ekstrusi simetris pada Subbab B dan teknik ketahanan revisi pada Bab 10.</p>
<h4>Kesalahan umum</h4><p>Memakai Blind dengan angka besar seperti 500 mm guna membuat lubang tembus berisiko memotong fitur lain saat komponen membesar; gunakan Through All.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); FreeCAD Documentation (2025), PartDesign Pad &amp; Pocket</p>
</details>

<details>
<summary><h3>B. Extrude Simetris terhadap Bidang Tengah dan Arah Ganda</h3></summary>
<p><strong>Catatan:</strong> Opsi Mid Plane (Symmetric to Plane) dan Two Directions pada Extrude.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menerapkan ekstrusi simetris agar bidang kerja asal tetap di tengah komponen dan mengatur kedalaman asimetris dua arah.</p>
<h4>Poin bahasan</h4><p>Opsi Mid Plane / Symmetric Extent; Direction 1 + Direction 2 dengan jarak berbeda; manfaat mempertahankan bidang simetri asal di tengah part.</p>
<h4>Definisi &amp; notasi</h4><p>Mid Plane (Symmetric) mengekstrusi L/2 ke arah normal positif dan L/2 ke arah negatif, total L; Two Directions mengekstrusi L₁ ke depan dan L₂ ke belakang, total L₁ + L₂.</p>
<h4>Rumus &amp; prosedur</h4><p>Ekstrusi simetris: 1) gambar profil pada bidang utama, misalnya Front Plane; 2) pilih Symmetric/Mid Plane; 3) masukkan panjang total L, misalnya 60 mm yang terbagi menjadi 30 mm ke depan dan 30 mm ke belakang; 4) gunakan bidang asal yang tetap di tengah untuk fitur Mirror.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Blok penyangga selebar 80 mm diekstrusi Mid Plane dari bidang Right. Bidang Right membelah blok tepat di x = 40 mm dari kedua sisi, sehingga sepasang lubang kiri dan kanan dapat dicerminkan tanpa bidang kerja baru. Latihan: Jika ekstrusi dua arah memakai L₁ = 25 mm dan L₂ = 15 mm, berapa panjang total dan jarak bidang sketsa dari tepi belakang? (jawab: panjang total 40 mm, bidang sketsa berjarak 15 mm dari tepi belakang).</p>
<h4>Batas Cakupan</h4><p>Tidak membahas Thin Extrude untuk pelat tekuk sheet metal.</p>
<h4>Keterkaitan</h4><p>Ekstrusi simetris memudahkan pencerminan fitur pada Bab 9 dan perakitan berpusat simetri pada Buku 22.</p>
<h4>Kesalahan umum</h4><p>Ekstrusi satu arah pada base feature simetris mengharuskan bidang tengah tambahan; gunakan Mid Plane pada base feature simetris.</p>
<p><strong>Sumber:</strong> FreeCAD Documentation (2025), Basic Part Design Tutorial; Autodesk (2023)</p>
</details>

<details>
<summary><h3>C. Perhitungan Volume dan Luas Penampang Hasil Extrude</h3></summary>
<p><strong>Catatan:</strong> Verifikasi hasil perhitungan volume CAD dengan rumus geometri analitik untuk fitur Extrude.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menghitung luas penampang profil 2D dan volume ekstrusi secara manual untuk memvalidasi model padat CAD.</p>
<h4>Poin bahasan</h4><p>Hubungan volume prisma V = A × L; luas penampang komposit (persegi panjang, lingkaran, pengurangan lubang); pemeriksaan silang melalui Mass Properties pada CAD.</p>
<h4>Definisi &amp; notasi</h4><p>Volume prisma hasil ekstrusi lurus V = A × L (mm³ atau cm³), dengan A luas penampang sketsa tertutup (mm²) dan L panjang ekstrusi (mm). Konversi: 1 cm³ = 1.000 mm³.</p>
<h4>Rumus &amp; prosedur</h4><p>Verifikasi volume: 1) pecah penampang menjadi bentuk dasar (persegi, segitiga, lingkaran); 2) hitung luas bersih A = A_luar - A_lubang; 3) kalikan dengan panjang ekstrusi L untuk memperoleh V_manual; 4) bandingkan dengan Volume pada Measure/Mass Properties CAD.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pelat 100 mm × 60 mm dengan dua lubang tembus berdiameter 20 mm diekstrusi setebal L = 15 mm. Luas bersih A = (100 × 60) - 2 × (π × 10²) = 6.000 - 628,32 = 5.371,68 mm². Volume V = 5.371,68 × 15 = 80.575,2 mm³ (80,58 cm³). Latihan: Hitung volume cincin silinder berdiameter luar 80 mm, diameter dalam 50 mm, dan tebal ekstrusi 20 mm (jawab: A = π × (40² - 25²) = 3.063,05 mm², V = 61.261,06 mm³ = 61,26 cm³).</p>
<h4>Batas Cakupan</h4><p>Perhitungan analitik terbatas pada profil berpenampang konstan; perubahan penampang atau densitas material dibahas pada Bab 14.</p>
<h4>Keterkaitan</h4><p>Verifikasi volume manual menjadi kendali mutu model sebelum pemeriksaan massa total pada Bab 14.</p>
<h4>Kesalahan umum</h4><p>Lupa mengonversi mm³ ke cm³ (membagi 1.000) saat membandingkan hasil CAD dengan hitungan tangan membuat angka berbeda seribu kali lipat; cek satuan aktif.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026)</p>
</details>

<details>
<summary><h3>D. Fitur Revolve Bos dan Revolve Cut terhadap Sumbu Putar</h3></summary>
<p><strong>Catatan:</strong> Pembuatan komponen silindris dan aksisimetris dengan memutar profil sketsa 2D terhadap satu sumbu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membuat profil setengah penampang dan sumbu putar guna membentuk benda padat atau potongan simetris putar dengan Revolve.</p>
<h4>Poin bahasan</h4><p>Prinsip setengah penampang (half-section profile); pemilihan sumbu putar (garis konstruksi atau sumbu sistem); dimensi diameter (radial atau diametral) pada sketsa Revolve; aplikasi Revolve Boss dan Revolve Cut untuk alur dalam atau talang.</p>
<h4>Definisi &amp; notasi</h4><p>Revolve membentuk volume padat dengan memutar kontur sketsa 2D terhadap garis sumbu koplanar sebesar sudut θ (0° < θ ≤ 360°). Teorema Pappus-Guldinus: V = 2 × π × r_c × A, dengan r_c jarak titik berat penampang A ke sumbu putar.</p>
<h4>Rumus &amp; prosedur</h4><p>Pembuatan Revolve: 1) buat garis sumbu konstruksi berimpit dengan sumbu koordinat; 2) gambar setengah profil hanya di satu sisi sumbu; 3) beri dimensi diameter penuh dengan ukuran melewati sumbu (diametral dimension) jika didukung, atau gunakan jari-jari; 4) pilih sumbu dan sudut putar 360°.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Cincin persegi panjang selebar b = 10 mm, berjari-jari dalam 20 mm dan luar 30 mm (tinggi penampang h = 10 mm) diputar 360°. Luas penampang A = 10 × 10 = 100 mm², jarak titik berat r_c = (20 + 30)/2 = 25 mm. Volume V = 2 × π × 25 × 100 = 15.707,96 mm³. Latihan: Berapa volume poros bertingkat sederhana dengan bagian 1 (D=40 mm, L=50 mm) dan bagian 2 (D=20 mm, L=30 mm) dari satu fitur Revolve 360°? (jawab: V = π×20²×50 + π×10²×30 = 62.831,85 + 9.424,78 = 72.256,63 mm³).</p>
<h4>Batas Cakupan</h4><p>Pembahasan terbatas pada pemutaran profil 2D melingkar penuh atau parsial; bentuk heliks seperti pegas atau ulir 3D dibahas pada Bab 5 dan Bab 8.</p>
<h4>Keterkaitan</h4><p>Revolve mendukung pembuatan alur dan ulir poros pada Bab 8 serta studi kasus poros bertingkat pada Bab 18.</p>
<h4>Kesalahan umum</h4><p>Profil yang melintasi garis sumbu dapat berpotongan dengan dirinya saat diputar 360° dan ditolak solver; pastikan seluruh profil berada di satu sisi sumbu.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); Autodesk (2023)</p>
</details>

<details>
<summary><h3>E. Memilih antara Extrude dan Revolve pada Komponen Poros dan Flens</h3></summary>
<p><strong>Catatan:</strong> Kriteria memilih Extrude bertumpuk atau satu Revolve untuk komponen silindris.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membandingkan efisiensi feature tree, ketahanan revisi, dan kejelasan design intent antara Extrude bertumpuk dan satu Revolve.</p>
<h4>Poin bahasan</h4><p>Perbandingan 1 sketsa Revolve untuk poros 5 tingkat dengan 5 fitur Extrude lingkaran; kemudahan mengubah panjang total dan transisi chamfer internal; keunggulan Extrude untuk bagian dengan fitur non-silindris.</p>
<h4>Definisi &amp; notasi</h4><p>Efisiensi feature tree dinilai dari jumlah fitur induk-anak yang dikelola untuk memperoleh geometri fungsional sama tanpa mengurangi keterbacaan sketsa.</p>
<h4>Rumus &amp; prosedur</h4><p>Pemilihan fitur: 1) gunakan 1 Revolve untuk poros bertingkat, puli, atau rumah bantalan aksisimetris dengan 3 atau lebih perubahan diameter; 2) tambahkan lubang baut melingkar, alur pasak, atau bidang rata (flat) di sisi poros dengan Extrude Cut dan Pattern setelah Revolve; 3) pertimbangkan Extrude untuk poros dengan 1 atau 2 diameter sederhana yang panjangnya sering diatur terpisah oleh kondisi batas rakitan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Poros 4 tingkat sepanjang 180 mm dapat dibuat dengan 1 Revolve (1 sketsa, 1 fitur), bukan 4 Extrude beruntun (4 sketsa, 4 fitur). Jika panjang tingkat ke-2 diubah dari 40 mm menjadi 55 mm pada sketsa Revolve, tingkat ke-3 dan ke-4 bergeser mulus tanpa risiko kehilangan referensi wajah Extrude. Latihan: Metode terbaik untuk flens bundar berleher tirus dan 1 lubang poros pusat? (jawab: 1 Revolve untuk seluruh profil flens, leher tirus, dan lubang pusat sekaligus).</p>
<h4>Batas Cakupan</h4><p>Tidak membahas ulir atau toleransi suaian poros yang dibahas di Bab 8.</p>
<h4>Keterkaitan</h4><p>Pemilihan Extrude atau Revolve diterapkan pada perancangan poros bertingkat di Bab 18.</p>
<h4>Kesalahan umum</h4><p>Menumpuk lima lingkaran Extrude dari wajah ke wajah untuk poros bertingkat menciptakan rantai induk-anak rapuh; gabungkan profil silindris aksisimetris dalam satu Revolve.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); Autodesk (2026)</p>
</details>

</details>
<details>
<summary><h2>Bab 5: Fitur Sapuan (Sweep) dan Transisi Penampang (Loft)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas bentuk 3D kompleks dengan menyapu profil sepanjang kurva jalur (Sweep) dan mentransisikan penampang berbeda (Loft).</p>
<details>
<summary><h3>A. Prinsip Kurva Jalur (Path) dan Profil Penampang pada Fitur Sweep</h3></summary>
<p><strong>Catatan:</strong> Komponen Sweep dan aturan pengikatan profil ke jalur.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membuat Sweep dari sketsa profil tertutup dan kurva jalur terbuka atau tertutup pada bidang tegak lurus.</p>
<h4>Poin bahasan</h4><p>Dua sketsa terpisah: Profile (penampang tertutup) dan Path (jalur terbuka/tertutup); kendala Pierce antara profil dan titik awal jalur; penerapan pada pipa, pegangan, dan o-ring.</p>
<h4>Definisi &amp; notasi</h4><p>Sweep membentuk benda padat dengan menggerakkan profil 2D (Profile) sepanjang lintasan kurva 2D atau 3D (Path). Kendala Pierce mengikat titik pada sketsa profil agar tepat menembus kurva jalur.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: 1) gambar sketsa Path pada bidang pertama, misalnya garis lurus dan busur bersinggungan; 2) buat bidang kerja tegak lurus ujung Path (Normal to Curve at Point) jika ujung jalur tidak pada bidang asal; 3) gambar Profile tertutup dan ikat pusatnya dengan Pierce ke ujung Path; 4) jalankan Sweep.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pipa hidrolik berdiameter luar 20 mm disapu sepanjang jalur berbentuk U dengan panjang total L_path = 250 mm. Luas penampang padat A = π × 10² = 314,16 mm², sehingga volume sebelum shell atau lubang dalam adalah V = 314,16 × 250 = 78.539,82 mm³. Latihan: Mengapa sketsa Profile dan Path tidak boleh digambar dalam satu sketsa? (jawab: karena solver memerlukan profil tertutup terpisah pada bidang yang memotong jalur agar orientasi sapuan terdefinisi).</p>
<h4>Batas Cakupan</h4><p>Tidak membahas Solid Sweep untuk simulasi lintasan pahat potong CNC.</p>
<h4>Keterkaitan</h4><p>Pembuatan bidang kerja tegak lurus jalur pada Subbab A memakai teknik geometri referensi Bab 6.</p>
<h4>Kesalahan umum</h4><p>Profile yang terpisah dari Path tanpa kendala Pierce dapat membuat sapuan melenceng atau gagal. Cegah dengan mengikat titik acuan profil ke kurva jalur.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); FreeCAD Documentation (2025), PartDesign AdditivePipe</p>
</details>

<details>
<summary><h3>B. Syarat Kelengkungan Jalur agar Sweep Tidak Mengalami Self-Intersection</h3></summary>
<p><strong>Catatan:</strong> Batas matematis jari-jari tekuk jalur terhadap ukuran penampang untuk mencegah tabrakan diri pada Sweep.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menghitung radius tekuk minimum jalur Sweep dari ukuran setengah penampang dan mencegah self-intersection.</p>
<h4>Poin bahasan</h4><p>Self-intersection pada sisi dalam belokan tajam; hubungan jari-jari tekuk jalur R_bend dengan jarak terluar penampang dari jalur r_profil; penambahan fillet pada sudut tajam jalur sebelum Sweep.</p>
<h4>Definisi &amp; notasi</h4><p>Self-intersection terjadi saat profil yang bergerak di tikungan jalur bertumpang tindih atau membalik orientasi di sisi dalam belokan. Syarat aman: R_bend > r_profil_maksimum (diukur dari jalur ke tepi terdalam profil).</p>
<h4>Rumus &amp; prosedur</h4><p>Pencegahan self-intersection: 1) ukur jarak sisi dalam profil dari kurva jalur (r_profil); 2) periksa semua jari-jari busur atau kelengkungan minimum Path (R_bend); 3) pastikan R_bend > r_profil, disarankan minimal 1,1 × r_profil; 4) tambahkan fillet sketsa pada tikungan jalur yang bersudut patah.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Profil pipa berdiameter luar 40 mm (r_profil = 20 mm) berpusat di jalur. Jika R_bend = 15 mm, sisi dalam pipa melipat ke dalam (self-intersection) karena 15 mm < 20 mm. Perbesar jari-jari jalur hingga lebih dari 20 mm, misalnya R_bend = 25 mm. Latihan: Untuk profil persegi lebar 30 mm yang berpusat di tengah jalur, berapa jari-jari tekuk minimum agar tidak terjadi self-intersection? (jawab: lebih besar dari 15 mm).</p>
<h4>Batas Cakupan</h4><p>Tidak membahas batas tekuk fisik material (springback atau kerutan pipa) pada bending manufaktur.</p>
<h4>Keterkaitan</h4><p>Batas kelengkungan ini mencegah galat regenerasi fitur kompleks yang dibahas pada Bab 17.</p>
<h4>Kesalahan umum</h4><p>Jalur pipa berdiameter besar dengan belokan 90° tanpa radius dapat membuat Sweep gagal. Cegah dengan memberi radius tekuk lebih besar dari setengah lebar profil.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); Autodesk (2023)</p>
</details>

<details>
<summary><h3>C. Kontrol Orientasi Profil dan Kurva Pemandu (Guide Curve) pada Sweep</h3></summary>
<p><strong>Catatan:</strong> Arah putaran profil selama sapuan dan Guide Curve untuk mengubah ukuran profil.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengendalikan orientasi profil (Follow Path vs Keep Normal Constant) dan memakai Guide Curve untuk memvariasikan lebar atau tinggi sapuan.</p>
<h4>Poin bahasan</h4><p>Follow Path (profil tetap tegak lurus kurva) versus Keep Normal Constant (profil sejajar bidang awal); kontrol Twist/Puntiran; Guide Curve dengan kendala Pierce ke profil.</p>
<h4>Definisi &amp; notasi</h4><p>Orientation control menentukan putaran sumbu normal profil mengikuti vektor singgung jalur. Guide Curve adalah kurva kedua yang memaksa tepi profil menempel padanya, sehingga ukuran atau sudut profil berubah sepanjang jalur.</p>
<h4>Rumus &amp; prosedur</h4><p>Penggunaan Guide Curve: 1) buat Path utama dan Guide Curve pada bidang sesuai; 2) gambar Profile dengan ujung terikat melalui Pierce ke Path dan Guide Curve; 3) jangan kunci dimensi panjang profil jika lebar harus mengikuti jarak Guide Curve; 4) pilih Path dan Guide Curve pada dialog Sweep.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pegangan tuas menyempit dari lebar 30 mm di pangkal menjadi 18 mm di ujung sepanjang jalur 120 mm, memakai 1 Path lurus di tengah dan 1 Guide Curve miring di tepi. Latihan: Opsi orientasi apa yang dipilih agar penampang selalu tegak lurus terhadap kurva jalur yang melengkung di ruang 3D? (jawab: Follow Path).</p>
<h4>Batas Cakupan</h4><p>Tidak membahas Sweep heliks ulir penuh, yang dibahas pada Bab 8 Subbab D.</p>
<h4>Keterkaitan</h4><p>Guide Curve pada Sweep memiliki prinsip sinkronisasi yang sama dengan rel pemandu Loft pada Subbab D dan E.</p>
<h4>Kesalahan umum</h4><p>Dimensi lebar tetap pada profil yang terikat ke Guide Curve melebar dapat membuat solver over-constrained. Cegah dengan membiarkan dimensi yang dikontrol Guide Curve tetap bebas.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026)</p>
</details>

<details>
<summary><h3>D. Fitur Loft Antar-Dua atau Lebih Penampang Tak Sejajar</h3></summary>
<p><strong>Catatan:</strong> Transisi volume mulus antara dua atau lebih profil yang berbeda bentuk atau orientasi bidang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menempatkan dua atau lebih sketsa penampang pada bidang terpisah dan menggabungkannya menjadi benda padat dengan Loft.</p>
<h4>Poin bahasan</h4><p>Penampang (Profiles/Sections) yang berubah bentuk, misalnya lingkaran ke persegi; Start/End Tangency (Normal to Profile, Direction Vector); Loft tertutup (Closed Loft) dan Centerline Loft.</p>
<h4>Definisi &amp; notasi</h4><p>Loft membentuk volume padat melalui interpolasi permukaan mulus di antara dua atau lebih profil tertutup pada bidang kerja berbeda atau tidak sejajar.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: 1) buat bidang kerja untuk tiap penampang, misalnya z = 0 mm dan z = 80 mm; 2) gambar profil pertama, misalnya lingkaran D = 50 mm, dan kedua, misalnya persegi 60 mm × 40 mm; 3) aktifkan Loft dan klik profil berurutan di kuadran bersesuaian; 4) atur kondisi batas singgung awal/akhir jika perlu.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Adaptor corong menghubungkan saluran bundar D = 60 mm ke saluran persegi 50 mm × 50 mm sepanjang tinggi 100 mm. Perkiraan awal volume prisma terpancung: luas A₁ = π×30² = 2.827,43 mm² dan A₂ = 2.500 mm² (rata-rata sekitar 2.663,7 mm² × 100 mm = 266.370 mm³). Latihan: Mengapa Loft lebih tepat daripada Extrude atau Revolve untuk menyambung penampang elips ke segi delapan? (jawab: karena Extrude dan Revolve mempertahankan bentuk penampang seragam sepanjang lintasan, sedangkan Loft menginterpolasi perubahan bentuk).</p>
<h4>Batas Cakupan</h4><p>Terbatas pada Loft padat (Solid Loft) mekanikal; pemodelan permukaan estetika multi-patch berada di luar cakupan buku.</p>
<h4>Keterkaitan</h4><p>Pembuatan bidang kerja untuk setiap penampang Loft dijelaskan pada Bab 6.</p>
<h4>Kesalahan umum</h4><p>Memilih profil Loft pada sisi berseberangan saat mengklik dapat membuat permukaan terpelintir menyilang. Cegah dengan mengklik titik pojok yang sejajar secara visual.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); FreeCAD Documentation (2025), PartDesign AdditiveLoft</p>
</details>

<details>
<summary><h3>E. Sinkronisasi Titik Sudut dan Rel Pemandu untuk Menghindari Puntiran Loft</h3></summary>
<p><strong>Catatan:</strong> Konektor titik (vertex mapping) dan rel pemandu (Guide Rails) agar Loft tidak terpelintir atau mengempis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menyelaraskan titik penghubung antarprofil Loft, termasuk menambahkan titik belah pada lingkaran, dan memakai Guide Rails untuk mengontrol kelengkungan transisi.</p>
<h4>Poin bahasan</h4><p>Perbedaan jumlah titik sudut, misalnya lingkaran 1 titik vs persegi 4 sudut; penyelarasan garis konektor (connectors); split entities pada lingkaran; fungsi Guide Rails dan Centerline pada Loft.</p>
<h4>Definisi &amp; notasi</h4><p>Loft twist (puntiran) terjadi saat garis konektor antarprofil menghubungkan titik awal pada sudut yang berputar, sehingga permukaan menyilang atau menyempit di tengah.</p>
<h4>Rumus &amp; prosedur</h4><p>Pencegahan puntiran Loft: 1) pecah lingkaran dengan Split Entities menjadi 4 segmen busur jika dihubungkan ke persegi 4 sudut agar simetris; 2) periksa dan seret titik konektor (lingkaran hijau) pada pratinjau agar garis penghubung sejajar dan tidak menyilang; 3) tambahkan Guide Curve/Rail pada sketsa melintang, dengan kendala Pierce ke setiap profil, jika profil tengah mengembung atau menyempit tanpa diinginkan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Menghubungkan lingkaran (1 titik sambung bawaan) ke persegi (4 sudut) sering membuat 3 sisi berkumpul ke 1 titik dan menimbulkan lipatan miring. Memecah lingkaran menjadi 4 kuadran busur (masing-masing 90°) menghasilkan 4 titik sambung yang sejajar dengan 4 sudut persegi. Latihan: Apa fungsi utama Guide Rail pada Loft antara dua penampang berjarak 120 mm? (jawab: mengarahkan jalur permukaan transisi di antara kedua penampang agar tidak melengkung bebas secara default).</p>
<h4>Batas Cakupan</h4><p>Tidak membahas pemodelan badan kapal atau sayap pesawat dengan permukaan kelas A.</p>
<h4>Keterkaitan</h4><p>Diagnosis puntiran Loft melengkapi materi diagnosis kegagalan fitur pada Bab 17.</p>
<h4>Kesalahan umum</h4><p>Konektor Loft yang sedikit menyilang di sudut dapat membentuk permukaan terlipat yang gagal di-Shell pada langkah berikutnya. Cegah dengan memutar dan menyejajarkan konektor pada pratinjau sebelum klik OK.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); Autodesk (2023)</p>
</details>

</details>
<details>
<summary><h2>Bab 6: Geometri Referensi Tambahan: Bidang, Sumbu, dan Titik Kerja</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pembuatan elemen referensi non-padat (Work Planes, Work Axes, Work Points, dan Coordinate Systems) sebagai kerangka penempatan fitur.</p>
<details>
<summary><h3>A. Pembuatan Bidang Kerja Offset, Bersudut, dan Melalui Tiga Titik</h3></summary>
<p><strong>Catatan:</strong> Tiga metode umum membuat bidang kerja baru untuk menggambar sketsa.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membuat bidang sejajar berjarak (Offset Plane), bidang miring (Angled Plane), dan bidang melalui tiga titik atau dua garis berpotongan.</p>
<h4>Poin bahasan</h4><p>Bidang Offset dari bidang asal atau wajah datar; bidang bersudut melalui garis/sumbu dan sudut θ; bidang melalui 3 titik non-kolinear; urutan seleksi agar bidang Fully Defined.</p>
<h4>Definisi &amp; notasi</h4><p>Work Plane (Reference Plane) adalah bidang datar tak hingga yang dibuat parametrik untuk sketsa baru, bidang potong, atau bidang cermin.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: 1) Offset Plane, pilih bidang acuan, masukkan jarak d (misalnya 45 mm), lalu Flip jika perlu; 2) Angled Plane, pilih bidang acuan dan sumbu/tepi putar, lalu masukkan sudut θ (misalnya 30°); 3) Three-Point Plane, pilih tiga titik yang tidak segaris.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk penampang kedua fitur Loft pada z = 75 mm di atas Top Plane, buat Offset Plane 75 mm dari Top Plane. Untuk lubang miring 35° pada braket, buat Angled Plane memakai Front Plane dan garis sumbu horizontal, lalu masukkan 35°. Latihan: Berapa referensi minimum untuk bidang miring 45°? (jawab: dua, yaitu bidang dasar sebagai acuan sudut 0° dan garis/sumbu sebagai engsel putar).</p>
<h4>Batas Cakupan</h4><p>Tidak membahas bidang kerja pada titik kontak permukaan kurva bebas 3D.</p>
<h4>Keterkaitan</h4><p>Offset dan Angled Plane mendukung fitur Loft pada Bab 5 dan teknik BORN pada Bab 10.</p>
<h4>Kesalahan umum</h4><p>Offset Plane dari wajah fitur padat dapat bergeser atau rusak saat wajah diubah. Jika jarak diukur dari origin, gunakan bidang asal.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); FreeCAD Documentation (2025), PartDesign Plane</p>
</details>

<details>
<summary><h3>B. Bidang Kerja Tangensial pada Permukaan Silinder dan Bidang Tengah</h3></summary>
<p><strong>Catatan:</strong> Bidang kerja yang menyinggung permukaan melengkung dan bidang tengah (Midplane) di antara dua wajah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membuat bidang tangensial pada silinder dengan orientasi terkunci dan bidang tengah otomatis di antara dua wajah sejajar.</p>
<h4>Poin bahasan</h4><p>Bidang tangensial pada silinder dengan bidang orientasi sejajar/tegak lurus; Midplane otomatis antara dua wajah paralel; kegunaan Midplane untuk pencerminan fitur.</p>
<h4>Definisi &amp; notasi</h4><p>Tangent Plane menyinggung satu garis generator permukaan silinder dan sejajar atau bersudut terhadap bidang referensi. Midplane berada tepat pada jarak L/2 di antara dua wajah acuan.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: 1) Tangent Plane, pilih permukaan silinder dan bidang asal (misalnya Front Plane) untuk mengunci arah sejajar atau tegak lurus; 2) Midplane, pilih dua wajah luar sejajar agar solver menempatkan bidang di tengah, termasuk saat lebar komponen berubah.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Poros berdiameter 50 mm memerlukan lubang melintang tegak lurus sumbu. Buat Tangent Plane pada permukaan silinder, ikat sejajar dengan Top Plane (jarak otomatis 25 mm dari sumbu), lalu gambar sketsa lubang. Latihan: Jika jarak dua wajah sejajar berubah dari 60 mm menjadi 92 mm, di mana posisi Midplane? (jawab: otomatis 46 mm dari kedua wajah).</p>
<h4>Batas Cakupan</h4><p>Subbab ini mencakup permukaan silinder dan bidang datar; permukaan kompleks non-silindris tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Tangent Plane menjadi prasyarat lubang melintang pada poros di Bab 8 dan studi kasus Bab 18.</p>
<h4>Kesalahan umum</h4><p>Memilih permukaan silinder saja membuat posisi tangensial bebas berputar. Sertakan referensi kedua untuk mengunci sudut.</p>
<p><strong>Sumber:</strong> Autodesk (2023); Schilling &amp; Shih (2026)</p>
</details>

<details>
<summary><h3>C. Pembuatan Sumbu Kerja dari Perpotongan Bidang dan Silinder</h3></summary>
<p><strong>Catatan:</strong> Work Axis untuk Revolve, Circular Pattern, dan perakitan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membuat sumbu kerja dari sumbu silinder/kerucut, perpotongan dua bidang kerja, dan garis penghubung dua titik.</p>
<h4>Poin bahasan</h4><p>Sumbu otomatis dari wajah silinder/lubang; sumbu dari perpotongan dua bidang tak sejajar; sumbu melalui dua titik atau titik tegak lurus wajah; Work Axis sebagai pusat Circular Pattern.</p>
<h4>Definisi &amp; notasi</h4><p>Work Axis adalah garis lurus tak hingga tanpa ketebalan untuk sumbu putar Revolve, poros Circular Pattern, atau acuan sudut bidang miring.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: 1) Untuk pola melingkar di tengah silinder, aktifkan Axis lalu klik wajah silinder atau kerucut; 2) untuk sumbu di perpotongan dua bidang (misalnya Front dan Right), pilih keduanya; 3) tampilkan Temporary Axes jika perlu memilih sumbu cepat untuk Circular Pattern.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Flens berlubang tengah hasil Extrude memerlukan pola 8 lubang baut. Pilih wajah silinder dalam lubang guna membuat Axis1, lalu gunakan sebagai pusat Circular Pattern 8 instansi dalam 360° (jarak antar-lubang 45°). Latihan: Metode paling stabil membuat sumbu pusat tepat di origin tanpa bergantung pada fitur padat? (jawab: perpotongan dua bidang asal, misalnya Front Plane dan Right Plane).</p>
<h4>Batas Cakupan</h4><p>Subbab ini membatasi sumbu pada pemodelan part; sumbu untuk mate konsentris rakitan dibahas pada Buku 22.</p>
<h4>Keterkaitan</h4><p>Work Axis menjadi masukan bagi Revolve (Bab 4) dan Circular Pattern (Bab 9).</p>
<h4>Kesalahan umum</h4><p>Tepi lurus kotak mungkin tidak berada di pusat lingkaran. Untuk Circular Pattern, buat atau verifikasi Work Axis di pusat simetri.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); Autodesk (2023)</p>
</details>

<details>
<summary><h3>D. Titik Referensi dan Sistem Koordinat Tambahan untuk Fitur Miring</h3></summary>
<p><strong>Catatan:</strong> Work Point dan Coordinate System (CSYS) tambahan untuk fitur khusus dan pemeriksaan titik berat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membuat titik kerja dari perpotongan garis-bidang atau pusat busur serta menambahkan sistem koordinat lokal untuk pengukuran atau ekspor.</p>
<h4>Poin bahasan</h4><p>Work Point pada perpotongan tiga bidang, tepi dengan bidang, atau pusat lingkaran; CSYS baru untuk titik nol ekspor STEP/STL atau momen inersia.</p>
<h4>Definisi &amp; notasi</h4><p>Work Point adalah titik referensi berdimensi nol di ruang 3D. Coordinate System tambahan adalah triad (X', Y', Z') yang dapat ditempatkan dan diputar di dalam part.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: 1) Untuk titik ujung jalur Sweep atau pusat fitur, buat Work Point pada persimpangan sumbu dan bidang; 2) untuk CSYS tambahan, pilih titik asal baru dan dua tepi atau sumbu penentu X' dan Y'; 3) gunakan CSYS baru saat ekspor STEP atau menghitung inersia terhadap poros mesin.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Braket bersumbu miring 25° dari bidang asal perlu diekspor untuk mesin CNC atau rakitan dengan titik nol di sudut lubang baut utama. CSYS1 di pusat lubang memungkinkan ekspor STEP langsung mengacu ke CSYS1. Latihan: Berapa titik atau referensi minimum untuk menentukan orientasi CSYS tambahan? (jawab: satu titik asal plus minimal dua arah sumbu yang saling tegak lurus/tidak sejajar).</p>
<h4>Batas Cakupan</h4><p>Tidak membahas pemetaan sistem koordinat mesin G54–G59 pada pemrograman CAM.</p>
<h4>Keterkaitan</h4><p>CSYS tambahan digunakan untuk pemeriksaan momen inersia (Bab 14) dan ekspor STEP/STL (Bab 16).</p>
<h4>Kesalahan umum</h4><p>Jangan memutar seluruh geometri hanya untuk mengubah orientasi ekspor STEP. Tambahkan Coordinate System baru dan pilih di opsi ekspor.</p>
<p><strong>Sumber:</strong> Autodesk (2023); Schilling &amp; Shih (2026)</p>
</details>

<details>
<summary><h3>E. Pengelolaan Visibilitas Geometri Referensi pada Feature Tree</h3></summary>
<p><strong>Catatan:</strong> Visibilitas, penamaan, dan pengelompokan bidang, sumbu, serta titik kerja agar area kerja tetap bersih.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menyembunyikan geometri referensi yang tidak aktif, memberi nama deskriptif, dan mengelompokkannya dalam folder di feature tree.</p>
<h4>Poin bahasan</h4><p>Menyembunyikan (Hide/Toggle Visibility) versus Suppress; risiko menekan Suppress pada bidang yang masih dirujuk; penamaan seperti Plane_Flens_Atas; pengelompokan dalam folder Referensi.</p>
<h4>Definisi &amp; notasi</h4><p>Hide hanya mematikan tampilan tanpa memutus perhitungan geometri. Suppress menonaktifkan fitur dari regenerasi dan juga fitur anak di bawahnya.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: 1) Setelah memakai bidang kerja untuk sketsa, klik kanan dan pilih Hide, bukan Suppress; 2) beri nama deskriptif (misalnya Plane_Offset_75mm); 3) tampilkan bidang hanya saat menyunting atau memeriksa referensi.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Model katup memiliki 12 bidang kerja dan 6 sumbu kerja. Jika semuanya tampak, layar penuh dan pemilihan tepi saat Fillet terganggu. Sembunyikan semuanya dengan Hide agar layar bersih tanpa merusak fitur anak. Latihan: Apa akibat Suppress pada Plane1 yang dipakai Extrude3? (jawab: Extrude3 dan seluruh fitur anaknya ikut ter-suppress dan menghilang dari model).</p>
<h4>Batas Cakupan</h4><p>Tidak membahas layer gambar kerja 2D, yang dibahas pada Buku 20 dan Bab 15.</p>
<h4>Keterkaitan</h4><p>Tata kelola geometri referensi melengkapi panduan penamaan feature tree pada Bab 13.</p>
<h4>Kesalahan umum</h4><p>Jangan memakai Suppress untuk membersihkan tampilan bidang kerja. Bedakan fungsi Hide (mata) dan Suppress.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); FreeCAD Documentation (2025)</p>
</details>

</details>
<details>
<summary><h2>Bab 7: Fitur Detail Manufaktur: Fillet, Chamfer, Draft, Shell, dan Rib</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas fitur penyempurnaan manufaktur (applied features) tanpa sketsa profil baru, yang menentukan kelayakan produksi komponen.</p>
<details>
<summary><h3>A. Fillet Radius Konstan, Variabel, dan Urutan Penerapan Fillet</h3></summary>
<p><strong>Catatan:</strong> Pembulatan tepi (Fillet) untuk mengurangi konsentrasi tegangan dan aturan urutannya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memilih Fillet (Constant Radius, Variable Radius, Full Round) dan mengurutkan fillet luar terhadap fillet dalam.</p>
<h4>Poin bahasan</h4><p>Fillet konstan, variabel pada beberapa titik kontrol, dan Full Round Fillet pada tiga wajah; pemilihan tepi, wajah, atau loop; fillet berjari-jari besar sebelum yang kecil.</p>
<h4>Definisi &amp; notasi</h4><p>Fillet membulatkan tepi tajam luar (convex) atau tepi cekung dalam (concave) untuk mengurangi konsentrasi tegangan. Untuk ketebalan dinding t dan radius dalam R_in, ketebalan seragam mensyaratkan R_out = R_in + t.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: 1) terapkan Fillet setelah bentuk padat utama selesai; 2) dahulukan radius besar agar sudut pertemuan tersapu mulus; 3) pada sudut pelat melengkung berketebalan t, buat R_luar = R_dalam + t sebelum atau sesudah Shell.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Siku cor dengan tebal dinding t = 8 mm dan radius dalam R_dalam = 10 mm memerlukan R_luar = 10 + 8 = 18 mm agar tebal dinding tikungan tetap 8 mm dan menghindari titik panas penyusutan cor. Latihan: Mengapa Fillet R12 mm dibuat sebelum Fillet R3 mm yang memotongnya? (jawab: agar tepi lengkung R12 terbentuk lebih dulu, sehingga R3 menyapu mulus sepanjangnya tanpa putus di sudut tajam).</p>
<h4>Batas Cakupan</h4><p>Pembahasan terbatas pada fungsi geometris Fillet CAD; perhitungan faktor konsentrasi tegangan K_t dibahas pada CAE di Buku 23.</p>
<h4>Keterkaitan</h4><p>Urutan Fillet mencegah kegagalan akibat radius berlebih, dibahas pada Bab 17.</p>
<h4>Kesalahan umum</h4><p>Kesalahan praktis: mencampur 20 tepi berjari-jari berbeda dalam satu fitur atau menaruh Fillet sebelum Shell tanpa menyesuaikan radius luar. Cegah dengan mengelompokkan Fillet berdasarkan fungsi dan ukuran.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); Autodesk (2023)</p>
</details>

<details>
<summary><h3>B. Sudut Kemiringan Draft untuk Komponen Cor dan Cetak Injeksi</h3></summary>
<p><strong>Catatan:</strong> Sudut kemiringan (Draft) pada dinding vertikal agar komponen mudah dilepas dari cetakan (mold/die).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menetapkan Neutral Plane, arah tarikan cetakan (Pull Direction), dan Draft positif atau negatif pada dinding part.</p>
<h4>Poin bahasan</h4><p>Pull Direction dan Parting Line; Neutral Plane Draft versus Parting Line Draft; sudut draft standar (1° hingga 3° untuk plastik/aluminium); pengurangan tebal dinding akibat draft.</p>
<h4>Definisi &amp; notasi</h4><p>Draft adalah sudut θ pada wajah sejajar arah tarikan cetakan agar komponen tidak bergesekan atau tersangkut saat dikeluarkan. Pergeseran sisi pada tinggi h: Δx = h × tan(θ).</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: 1) tentukan arah bukaan cetakan (Pull Direction, misalnya +Z); 2) pilih Neutral Plane, bidang acuan yang ukurannya tetap; 3) pilih dinding vertikal; 4) masukkan sudut (misalnya 2°) dan periksa pratinjau agar dinding mengecil ke arah ujung tarikan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Rusuk setinggi h = 40 mm, tebal pangkal pada Neutral Plane 6 mm, dan draft θ = 2° di kedua sisi. Pergeseran tiap sisi di puncak: Δx = 40 × tan(2°) = 40 × 0,03492 = 1,40 mm, sehingga tebal puncak 6 - 2 × 1,40 = 3,20 mm. Latihan: Pengurangan lebar satu sisi pada dinding setinggi 50 mm dengan draft 1,5°? (jawab: 50 × tan(1,5°) = 1,31 mm).</p>
<h4>Batas Cakupan</h4><p>Pembahasan terbatas pada fitur Draft part tunggal; rancangan belahan inti-rongga cetakan (core &amp; cavity mold) di luar cakupan buku ini.</p>
<h4>Keterkaitan</h4><p>Draft sering dikombinasikan dengan Shell dan Rib pada Subbab D dan E.</p>
<h4>Kesalahan umum</h4><p>Kesalahan praktis: membuat Fillet sebelum Draft pada tepi vertikal, sehingga wajah fillet mengganggu sudut tarik seragam. Terapkan Draft sebelum Fillet.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); Autodesk (2023)</p>
</details>

<details>
<summary><h3>C. Fitur Shell dengan Ketebalan Dinding Seragam dan Multi-Ketebalan</h3></summary>
<p><strong>Catatan:</strong> Pengosongan bagian dalam benda padat guna membuat wadah atau penutup berdinding tipis dengan Shell.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membuat model berdinding tipis dengan menghapus wajah bukaan dan mengatur ketebalan berbeda pada wajah terpilih melalui Shell.</p>
<h4>Poin bahasan</h4><p>Pemilihan Faces to Remove untuk membuka rongga; Shell arah dalam (Inward) atau luar (Outward); Multi-thickness Shell; batas radius fillet dalam terhadap ketebalan dinding.</p>
<h4>Definisi &amp; notasi</h4><p>Shell melubangi bagian dalam benda padat dan menyisakan dinding setebal t. Kotak berukuran luar P × L × T yang di-Shell ke dalam dengan wajah atas dibuka memiliki rongga (P - 2t) × (L - 2t) × (T - t).</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: 1) selesaikan bentuk luar padat, termasuk radius sudut; 2) aktifkan Shell dan masukkan ketebalan utama t (misalnya 3 mm); 3) pilih wajah bukaan pada daftar wajah yang dihapus; 4) untuk dasar lebih tebal (misalnya 5 mm), tambahkan wajah dasar ke Multi-thickness Faces.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Kotak penutup berukuran luar 120 mm × 80 mm × 50 mm di-Shell ke dalam dengan t = 4 mm dan wajah atas dibuka. Rongga: panjang 120 - 8 = 112 mm, lebar 80 - 8 = 72 mm, kedalaman 50 - 4 = 46 mm, sehingga volumenya 112 × 72 × 46 = 370.944 mm³. Latihan: Kotak dengan radius luar R_luar = 2 mm akan di-Shell ke dalam setebal t = 3 mm. Apa yang terjadi pada sudut dalam? (jawab: karena R_luar < t, sudut dalam tidak dapat membentuk busur mulus dan berisiko tajam atau gagal regenerasi; perbesar R_luar menjadi minimal R_dalam + t).</p>
<h4>Batas Cakupan</h4><p>Tidak membahas tekukan pelat logam lembaran (Sheet Metal Bend Allowance / K-factor).</p>
<h4>Keterkaitan</h4><p>Shell berpasangan dengan penambahan pengaku Rib pada Subbab E.</p>
<h4>Kesalahan umum</h4><p>Kesalahan praktis: melakukan Shell setelah membuat lubang baut kecil atau boss dalam, sehingga fitur itu terbungkus menjadi tiang berongga. Lakukan Shell sebelum menambah lubang baut dan boss internal.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); FreeCAD Documentation (2025), PartDesign Thickness</p>
</details>

<details>
<summary><h3>D. Fitur Rib dan Web untuk Pengaku Dinding Tipis</h3></summary>
<p><strong>Catatan:</strong> Rib dari sketsa garis terbuka yang diekstrusi otomatis hingga menempel pada dinding terdekat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membuat Rib dari satu garis sketsa terbuka pada bidang tengah serta mengatur tebal dan sudut kemiringannya.</p>
<h4>Poin bahasan</h4><p>Sketsa garis tunggal terbuka; arah ketebalan (Normal to Sketch atau Parallel to Sketch); pengisian otomatis hingga permukaan lengkung/silinder; draft pada rib.</p>
<h4>Definisi &amp; notasi</h4><p>Rib adalah pengaku struktural dari sketsa garis terbuka. Ketebalan t diekstrusi simetris dan ujungnya memanjang otomatis hingga bertemu dinding bodi padat terdekat.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: 1) buat bidang kerja di tengah lokasi pengaku; 2) gambar satu garis lurus atau busur terbuka dengan ujung dekat atau tepat pada dinding sambungan; 3) aktifkan Rib dan arahkan dorongan ke bodi padat (Flip Material Side jika mengarah ke ruang kosong); 4) masukkan tebal t (umumnya 0,5–0,6 kali tebal dinding utama pada plastik).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada siku berdinding D = 6 mm, rusuk pengaku segitiga dibuat dari 1 garis miring yang menghubungkan kedua dinding pada bidang tengah, dengan tebal t = 4 mm. Sketsa cukup 1 garis dan 2 dimensi jarak ujung dari sudut (misalnya 30 mm dan 30 mm). Latihan: Mengapa Rib lebih unggul daripada Extrude Boss segitiga pada dinding silinder? (jawab: Rib otomatis memanjangkan pangkal mengikuti permukaan lengkung silinder tanpa menyisakan celah).</p>
<h4>Batas Cakupan</h4><p>Tidak membahas analisis kekuatan tekuk atau defleksi elemen hingga pada rusuk pengaku (Buku 23).</p>
<h4>Keterkaitan</h4><p>Rib melengkapi Shell pada Subbab D dan diuji melalui pemeriksaan ketebalan dinding pada Subbab E.</p>
<h4>Kesalahan umum</h4><p>Kesalahan praktis: membuat kontur segitiga tertutup, sehingga perintah Rib gagal karena hanya menerima garis terbuka. Gambar satu garis batas atas rusuk saja.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); Autodesk (2023)</p>
</details>

<details>
<summary><h3>E. Pemeriksaan Ketebalan Dinding Minimum dan Radius Dalam Kritis</h3></summary>
<p><strong>Catatan:</strong> Thickness Analysis agar model hasil fitur detail layak diproduksi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memakai analisis ketebalan untuk mendeteksi area terlalu tipis (rapuh) atau terlalu tebal (risiko cacat susut/sink mark).</p>
<h4>Poin bahasan</h4><p>Batas ketebalan minimum untuk pencetakan 3D, cor logam, dan plastik injeksi; Thickness Analysis pada CAD; ketebalan berlebih di persimpangan Rib dan dinding utama.</p>
<h4>Definisi &amp; notasi</h4><p>Wall thickness analysis memetakan jarak permukaan dalam terhadap luar pada model padat 3D untuk memeriksa rentang [t_min, t_maks].</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: 1) aktifkan Thickness Analysis setelah fitur detail selesai; 2) masukkan target minimum (misalnya 2,0 mm untuk plastik injeksi atau 3,0 mm untuk cor aluminium); 3) periksa area merah/kuning di pangkal rusuk atau dasar lubang buta; 4) sesuaikan kedalaman lubang atau kurangi tebal rusuk jika melebihi 60% tebal dinding induk.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Dinding kotak setebal 4 mm memiliki lubang baut buta sedalam 3,2 mm dari luar, sehingga sisa tebal dasar 4 - 3,2 = 0,8 mm, di bawah batas aman 1,5 mm. Analisis menandai dasar lubang merah; tambahkan boss penebal di sisi dalam atau pendekkan lubang. Latihan: Jika dinding utama plastik setebal 3,0 mm, berapa rentang tebal Rib yang disarankan untuk mencegah sink mark di sisi luar? (jawab: sekitar 1,5 mm hingga 1,8 mm atau 50%–60% tebal dinding utama).</p>
<h4>Batas Cakupan</h4><p>Pemeriksaan terbatas pada geometri ketebalan dinding part; simulasi aliran lelehan cetakan (Moldflow) di luar cakupan buku ini.</p>
<h4>Keterkaitan</h4><p>Pemeriksaan ketebalan menjadi jembatan menuju standar lubang pada Bab 8 dan validasi geometri pada Bab 14.</p>
<h4>Kesalahan umum</h4><p>Kesalahan praktis: fillet dalam besar di belakang lubang membuat dinding setipis kertas. Jalankan Thickness Analysis dan Section View pada part.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); Autodesk (2023)</p>
</details>

</details>
<details>
<summary><h2>Bab 8: Fitur Lubang Standar, Alur, dan Ulir Kosmetik</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas Hole Wizard untuk lubang standar, alur pasak dan cincin pengunci, representasi ulir, serta toleransi dasar part.</p>
<details>
<summary><h3>A. Pembuatan Lubang Sederhana, Counterbore, dan Countersink via Hole Wizard</h3></summary>
<p><strong>Catatan:</strong> Keunggulan Hole Wizard dibanding Extrude Cut lingkaran untuk lubang baut standar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membuat lubang Simple/Clearance, Counterbore, dan Countersink dengan standar metrik ISO melalui Hole Wizard.</p>
<h4>Poin bahasan</h4><p>Keunggulan Hole Wizard: data ukuran baut otomatis, ujung mata bor 118°, dan Hole Callout otomatis pada gambar 2D. Tipe lubang meliputi Clearance, Counterbore untuk baut kepala silinder L, dan Countersink untuk baut kepala benam 90°. Posisi ditentukan dengan titik sketsa.</p>
<h4>Definisi &amp; notasi</h4><p>Counterbore ialah lubang bertingkat silindris untuk menenggelamkan kepala baut soket. Countersink ialah lubang kerucut bersudut 90° (metrik ISO) untuk sekrup kepala rata.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: 1) pilih tipe lubang, misalnya Counterbore; 2) pilih standar ISO, jenis baut (Hex Socket Head Cap Screw), dan ukuran nominal, misalnya M8; 3) pilih kelonggaran fit (Normal/Close/Loose); 4) tentukan batas Through All atau Blind; 5) pada tab Positions, letakkan titik pusat di wajah target.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Counterbore untuk baut M8 standar ISO (Normal Fit) otomatis menghasilkan diameter lubang tembus d₁ = 9,0 mm, diameter rumah kepala d₂ = 15,0 mm, dan kedalaman kepala h = 8,6 mm, tanpa dua lingkaran Extrude terpisah. Latihan: Mengapa lubang baut standar sebaiknya dibuat dengan Hole Wizard, bukan Extrude Cut lingkaran? (jawab: Hole Wizard menyematkan metadata standar ukuran baut dan sudut bor, yang otomatis dapat dipanggil sebagai Hole Callout di gambar 2D).</p>
<h4>Batas Cakupan</h4><p>Subbab ini membahas lubang pada satu part; pemilihan panjang baut aktual dan pasangan mur dalam rakitan dibahas pada Buku 22.</p>
<h4>Keterkaitan</h4><p>Hole Wizard untuk lubang berulir dibahas pada Subbab B, sedangkan pemanggilan otomatis pada gambar 2D dibahas di Bab 15.</p>
<h4>Kesalahan umum</h4><p>Kesalahan yang sering terjadi ialah membuat lubang baut M8 berdiameter tepat 8,0 mm, bukan diameter bebas (clearance 9,0 mm), sehingga baut tidak masuk saat fabrikasi akibat variasi posisi. Cegah dengan memilih mode Clearance pada Hole Wizard.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); ISO 273 (1979) / ISO standar lubang baut</p>
</details>

<details>
<summary><h3>B. Lubang Berulir Metrik ISO dan Kedalaman Ulir Efektif</h3></summary>
<p><strong>Catatan:</strong> Lubang tap metrik ISO pada Hole Wizard serta perhitungan kedalaman bor awal dan panjang ulir efektif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membuat lubang berulir metrik kasar atau halus di Hole Wizard serta menentukan kedalaman bor (tap drill depth) yang melebihi panjang ulir.</p>
<h4>Poin bahasan</h4><p>Parameter lubang ulir: diameter nominal M, kisar p, diameter bor tap D_tap = M - p, kedalaman ulir penuh L_thread, kedalaman bor total L_drill, dan sudut ujung mata bor 118°.</p>
<h4>Definisi &amp; notasi</h4><p>Pada lubang tap buntu (blind tapped hole), L_drill harus melebihi panjang ulir efektif L_thread agar tersedia ruang untuk ujung tirus tap (chamfer lead) dan serpihan geram. Aturan praktis: L_drill ≥ L_thread + (0,5 × M hingga 1,0 × M).</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: 1) pilih Tapped Hole di Hole Wizard; 2) pilih standar ISO dan ukuran ulir, misalnya M10 × 1,5; 3) tetapkan panjang ulir efektif, misalnya 20 mm, dan kedalaman bor lebih besar, misalnya 26 mm; 4) aktifkan Cosmetic Thread agar ulir tampak pada model dan gambar 2D.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk baut M10 × 1,5 (ulir kasar metrik), diameter lubang bor tap pendekatan D_tap ≈ 10 - 1,5 = 8,5 mm. Jika L_thread = 20 mm, tetapkan kedalaman bor silindris minimal L_drill = 25 mm (ditambah kerucut ujung bor 118°). Latihan: Hitung perkiraan diameter mata bor tap untuk lubang M12 × 1,75 dan kedalaman bor minimum jika panjang ulir efektif 24 mm (jawab: D_tap ≈ 12 - 1,75 = 10,25 mm atau standar 10,2 mm; L_drill minimal 30 mm).</p>
<h4>Batas Cakupan</h4><p>Tidak membahas perhitungan gaya geser ulir akibat beban tarik statis atau dinamis (elemen mesin dan CAE Buku 23).</p>
<h4>Keterkaitan</h4><p>Lubang berulir berkaitan erat dengan representasi ulir kosmetik pada Subbab D.</p>
<h4>Kesalahan umum</h4><p>Kesalahan yang sering terjadi ialah menyamakan panjang ulir dan kedalaman bor, misalnya 20 mm, sehingga mata tap menabrak dasar dan patah. Cegah dengan menyisakan jarak aman di dasar lubang.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); FreeCAD Documentation (2025), PartDesign Hole</p>
</details>

<details>
<summary><h3>C. Alur Pasak (Keyway) dan Alur Cincin Pengunci (Circlip Groove) pada Poros</h3></summary>
<p><strong>Catatan:</strong> Alur pasak paralel dan alur cincin penahan pada poros.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memodelkan alur pasak dan alur cincin pengunci dengan lebar serta kedalaman standar.</p>
<h4>Poin bahasan</h4><p>Pembuatan bidang tangensial untuk sketsa alur pasak (slot/keyway); pengukuran kedalaman dari puncak poros; pembuatan alur cincin pengunci (circlip groove) dengan Revolve Cut; pengurangan radius pojok alur untuk menekan konsentrasi tegangan.</p>
<h4>Definisi &amp; notasi</h4><p>Keyway ialah alur lurus sejajar sumbu poros untuk pasak penerus torsi. Circlip groove ialah alur melingkar tegak lurus sumbu poros, dibuat dengan Revolve Cut untuk menahan gerak aksial bantalan atau roda gigi.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: 1) untuk alur pasak, buat bidang tangensial di puncak silinder, gambar slot berujung bundar (lebar b, panjang L_alur), lalu lakukan Extrude Cut ke bawah sedalam t₁; 2) untuk alur circlip, buat sketsa pada bidang tengah (Front/Right Plane), gambar persegi panjang kecil selebar m dan sedalam (D_poros - D_alur)/2, lalu lakukan Revolve Cut 360°.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Poros berdiameter D = 30 mm memerlukan alur pasak standar b = 8 mm dan kedalaman pada poros t₁ = 4,0 mm dari puncak silinder. Di ujung poros, alur circlip lebarnya m = 1,60 mm dan diameter dasar alur d₂ = 28,6 mm (kedalaman radial = (30 - 28,6)/2 = 0,70 mm). Latihan: Fitur CAD apa yang paling efisien untuk memotong alur circlip melingkar di poros? (jawab: Revolve Cut 360° pada bidang tengah poros).</p>
<h4>Batas Cakupan</h4><p>Subbab ini membahas pemodelan geometri alur; pemilihan ukuran pasak berdasarkan beban torsi dibahas pada buku elemen mesin.</p>
<h4>Keterkaitan</h4><p>Alur pasak dan cincin menjadi bagian studi kasus poros bertingkat pada Bab 18.</p>
<h4>Kesalahan umum</h4><p>Kesalahan yang sering terjadi ialah mengukur kedalaman alur pasak dari sumbu pusat atau memotong dari tepi yang tidak sejajar sumbu, sehingga kedalaman meleset. Cegah dengan mengacu pada bidang tangensial di puncak diameter poros.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); Autodesk (2023)</p>
</details>

<details>
<summary><h3>D. Representasi Ulir Kosmetik versus Ulir Geometri Heliks 3D</h3></summary>
<p><strong>Catatan:</strong> Representasi ulir CAD dan dampaknya pada ukuran berkas serta kinerja komputasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menentukan kapan memakai ulir kosmetik (Cosmetic Thread) atau ulir heliks 3D sejati.</p>
<h4>Poin bahasan</h4><p>Mekanisme Cosmetic Thread (atribut data dan tekstur/garis tipis standar gambar); ulir 3D sejati dengan Helix/Spiral + Sweep Cut; dampak poligon dan ukuran berkas pada rakitan besar; kebutuhan pencetakan 3D untuk ulir nyata.</p>
<h4>Definisi &amp; notasi</h4><p>Cosmetic Thread ialah representasi non-geometris berupa wajah silinder dengan metadata diameter mayor/minor dan kisar ulir. Helical 3D Thread ialah pemotongan geometri heliks nyata memakai fitur Sweep.</p>
<h4>Rumus &amp; prosedur</h4><p>Pemilihan representasi: 1) gunakan Cosmetic Thread untuk baut, mur, dan lubang tap pada desain mesin manufaktur konvensional (bubut/tap); 2) gunakan Helical 3D Thread hanya untuk komponen yang akan dicetak 3D, ulir khusus non-standar (misalnya ulir trapesium/botol), atau visualisasi jarak dekat satu komponen tunggal.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Satu ulir heliks 3D sepanjang 40 mm dapat menaikkan berkas part dari 150 KB menjadi lebih dari 3 MB dan waktu regenerasi dari 0,1 detik menjadi 2,5 detik. Pada rakitan berisi 50 baut, hal ini melumpuhkan tampilan. Latihan: Kapan ulir heliks 3D nyata wajib dibuat pada model part? (jawab: saat part berulir akan diekspor ke STL untuk dicetak langsung dengan mesin 3D printer).</p>
<h4>Batas Cakupan</h4><p>Tidak membahas toleransi ulir 6g/6H secara rinci; simbol ulir pada gambar kerja dibahas di Bab 15 dan Buku 20.</p>
<h4>Keterkaitan</h4><p>Dampak kinerja ini berkaitan dengan penyederhanaan fitur kosmetik sebelum ekspor CAE pada Bab 18.</p>
<h4>Kesalahan umum</h4><p>Kesalahan yang sering terjadi ialah memodelkan puluhan ulir heliks 3D pada lubang baut rangka mesin hingga komputer macet saat perakitan. Cegah dengan memakai Cosmetic Thread sebagai pengaturan bawaan.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); FreeCAD Documentation (2025)</p>
</details>

<details>
<summary><h3>E. Pemilihan Toleransi Lubang dan Poros Dasar pada Fitur Part</h3></summary>
<p><strong>Catatan:</strong> Penyematan toleransi dimensi atau pemodelan dimensi nominal versus nilai tengah toleransi pada part tunggal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menetapkan toleransi dimensi pada fitur lubang/poros 3D serta memahami pemodelan ukuran nominal versus mean-size untuk manufaktur dan perakitan.</p>
<h4>Poin bahasan</h4><p>Penyematan toleransi plus-minus atau suaian ISO (misalnya H7/g6) pada properti dimensi CAD; pemodelan ukuran nominal atau nilai tengah (mean tolerance) untuk CAM dan 3D printing; pemanggilan toleransi ke gambar 2D.</p>
<h4>Definisi &amp; notasi</h4><p>Toleransi dimensi 3D ialah batas penyimpangan yang diizinkan [D_min, D_maks] pada parameter dimensi. Nilai tengah (mean dimension) dihitung dengan D_mean = (D_min + D_maks) / 2.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: 1) gambar part pada ukuran nominal, misalnya lubang D = 25 mm; 2) buka properti dimensi dan pilih toleransi Bilateral, Limit, atau Fit ISO seperti H7; 3) untuk pemrosesan langsung dengan mesin CNC otomatis atau 3D printer dari model 3D, gunakan penyetelan ukuran tengah (Mid-tolerance) atau simpan konfigurasi CAM terpisah.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Lubang rumah bantalan berukuran nominal 40 mm dengan toleransi H7 (+0,025 / 0 mm) memiliki batas [40,000 mm, 40,025 mm]. Model CAD tetap digambar pada 40,000 mm agar mudah diperiksa di rakitan, atau disetel ke nilai tengah 40,0125 mm untuk jalur pemesinan CNC. Latihan: Hitung nilai tengah (mean size) poros berdiameter 25 mm dengan toleransi g6 (-0,007 / -0,020 mm) (jawab: D_maks = 24,993 mm, D_min = 24,980 mm, D_mean = 24,9865 mm).</p>
<h4>Batas Cakupan</h4><p>Subbab ini membahas toleransi dimensi linier satu fitur part; analisis tumpukan toleransi perakitan (tolerance stack-up) dan GD&amp;T lengkap dibahas pada Buku 20 dan Buku 22.</p>
<h4>Keterkaitan</h4><p>Toleransi pada fitur part akan otomatis tampil saat Model Items dipanggil pada gambar 2D di Bab 15.</p>
<h4>Kesalahan umum</h4><p>Kesalahan yang sering terjadi ialah memberi selisih kelonggaran paksa pada diameter lubang dan poros di sketsa, lalu lupa ukuran nominal berbeda saat dipanggil ke gambar kerja. Cegah dengan memodelkan ukuran nominal dan menyematkan atribut toleransi.</p>
<p><strong>Sumber:</strong> ISO 286-1 (2010); Autodesk (2023)</p>
</details>

</details>
<details>
<summary><h2>Bab 9: Pola Fitur (Pattern) dan Pencerminan (Mirror)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas perbanyakan fitur berulang melalui Linear Pattern, Circular Pattern, Curve/Table Pattern, dan Mirror.</p>
<details>
<summary><h3>A. Pattern Linear Satu Arah dan Dua Arah dengan Pengaturan Jarak dan Jumlah</h3></summary>
<p><strong>Catatan:</strong> Perbanyakan fitur pada satu atau dua sumbu lurus.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membuat Linear Pattern 1 arah dan 2 arah dengan mode Spacing &amp; Instances atau Up To Reference.</p>
<h4>Poin bahasan</h4><p>Memilih fitur induk (Feature to Pattern) dan arah (Direction 1 &amp; 2); membandingkan mode Jarak-dan-Jumlah (Spacing &amp; Instances) dan Batas-Referensi (Up To Reference); memakai Geometry Pattern untuk mempercepat proses.</p>
<h4>Definisi &amp; notasi</h4><p>Linear Pattern mengulang fitur sepanjang vektor lurus dengan jarak antar-pusat p (pitch) dan jumlah n (instances). Panjang bentang: L_pola = (n - 1) × p.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: 1) pilih fitur induk, misalnya lubang atau slot; 2) pilih tepi lurus atau sumbu sebagai Direction 1, lalu masukkan jarak p₁ dan jumlah n₁; 3) aktifkan Direction 2 untuk pola kisi persegi (grid), lalu masukkan p₂ dan n₂; 4) gunakan Up To Reference agar jumlah lubang menyesuaikan otomatis saat panjang pelat berubah.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pelat penutup sepanjang 300 mm memiliki pola lubang 1 arah, jarak tepi awal dan akhir masing-masing 25 mm, serta 6 lubang (n = 6). L_pola = 300 - 25 - 25 = 250 mm, sehingga jarak antar-lubang p = 250 / (6 - 1) = 50 mm. Latihan: Kisi pendingin memiliki 4 baris berjarak 18 mm dan 5 kolom berjarak 22 mm. Berapa total lubang dan luas bentang pusat-ke-pusatnya? (jawab: 4 × 5 = 20 buah lubang, bentang pusat-ke-pusat 54 mm × 88 mm).</p>
<h4>Batas Cakupan</h4><p>Subbab ini membahas pola fitur dalam satu part; Component Pattern dalam perakitan dibahas pada Buku 22.</p>
<h4>Keterkaitan</h4><p>Linear Pattern menjadi dasar penyesuaian pola kompleks pada Subbab C dan E.</p>
<h4>Kesalahan umum</h4><p>Kesalahan praktis: memilih seluruh wajah atau lupa memasukkan fillet yang menempel pada lubang ke Features to Pattern. Cegah dengan memilih fitur langsung dari feature tree.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); FreeCAD Documentation (2025), PartDesign LinearPattern</p>
</details>

<details>
<summary><h3>B. Pattern Lingkaran (Circular Pattern) untuk Lubang Baut Flens</h3></summary>
<p><strong>Catatan:</strong> Perbanyakan fitur secara merata atau pada sudut busur tertentu, mengelilingi satu sumbu putar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membuat Circular Pattern 360° penuh (Equal Spacing) atau parsial untuk lubang baut flens dan sirip pendingin.</p>
<h4>Poin bahasan</h4><p>Memilih sumbu putar (Work Axis atau wajah silinder); memakai Equal Spacing 360° atau Instance Spacing sudut θ; mengatur jumlah instansi dan posisi sudut lubang pertama.</p>
<h4>Definisi &amp; notasi</h4><p>Circular Pattern menggandakan fitur mengelilingi sumbu putar sejauh sudut total Θ dengan n instansi. Untuk sebaran penuh 360°, sudut antar-instansi Δθ = 360° / n.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: 1) buat 1 fitur induk pada radius lingkaran PCD yang benar, karena posisi lubang pertama menentukan orientasi pola; 2) pilih fitur induk dan aktifkan Circular Pattern; 3) pilih sumbu pusat silinder; 4) aktifkan Equal Spacing 360° dan masukkan jumlah n, misalnya 8 buah.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Flens pipa memiliki 12 lubang baut merata pada 360° di lingkaran PCD 180 mm. Sudut antar-lubang Δθ = 360° / 12 = 30°, dan jarak tali busur antar-lubang berdekatan c = 180 × sin(15°) = 46,59 mm. Latihan: Busur pengait memerlukan 5 lubang merata pada sektor sudut total 120°. Berapa sudut antar-lubang? (jawab: Δθ = 120° / (5 - 1) = 30°).</p>
<h4>Batas Cakupan</h4><p>Subbab ini membahas Circular Pattern part tunggal; pola baut otomatis di rakitan dibahas pada Buku 22.</p>
<h4>Keterkaitan</h4><p>Circular Pattern memakai sumbu kerja dari Bab 6 dan diterapkan pada studi kasus rumah bantalan di Bab 18.</p>
<h4>Kesalahan umum</h4><p>Kesalahan praktis: menggambar keenam lingkaran lubang dalam satu sketsa, lalu menyadari ukuran harus diubah. Cegah dengan memodelkan 1 lubang induk lalu menggandakannya memakai Circular Pattern.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); FreeCAD Documentation (2025), PartDesign PolarPattern</p>
</details>

<details>
<summary><h3>C. Pattern Mengikuti Kurva (Curve-Driven) dan Tabel Koordinat</h3></summary>
<p><strong>Catatan:</strong> Pola lanjutan untuk penempatan fitur yang tidak mengikuti kisi lurus atau lingkaran sederhana.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membuat Curve-Driven Pattern pada kontur lengkung dan Table-Driven Pattern dari koordinat (X, Y) terstruktur.</p>
<h4>Poin bahasan</h4><p>Curve-Driven Pattern (Align to Seed vs Tangent to Curve); Table-Driven Pattern dari koordinat (X, Y) terhadap Coordinate System acuan; Sketch-Driven Pattern dengan titik sketsa.</p>
<h4>Definisi &amp; notasi</h4><p>Curve-Driven Pattern mengulang fitur dengan jarak tetap sepanjang kurva terbuka atau tertutup; Table-Driven Pattern menempatkan fitur pada koordinat (x_i, y_i) dari tabel atau berkas teks.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: 1) untuk Curve-Driven, buat sketsa kurva jalur dan pilih fitur induk; tentukan Tangent to Curve agar orientasinya mengikuti tikungan; 2) untuk Table-Driven, siapkan Coordinate System di pojok acuan, pilih fitur induk, lalu masukkan atau impor pasangan koordinat (X, Y) tiap lokasi lubang.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pelat penutup bertepi elips memerlukan 14 lubang paku keling berjarak seragam 25 mm, mengikuti lengkungan tepi elips sejauh 10 mm dari bibir luar. Curve-Driven Pattern menempatkannya dalam satu fitur tanpa menghitung sudut tiap titik. Latihan: Pola apa yang cocok untuk menempatkan 18 lubang sensor pada papan rangkaian, dengan posisi (X, Y) acak dari data koordinat insinyur listrik? (jawab: Table-Driven Pattern atau Sketch-Driven Pattern).</p>
<h4>Batas Cakupan</h4><p>Tidak membahas skrip API untuk penempatan pola otomatis.</p>
<h4>Keterkaitan</h4><p>Table-Driven Pattern memanfaatkan Coordinate System tambahan dari Bab 6 Subbab D.</p>
<h4>Kesalahan umum</h4><p>Kesalahan praktis: membiarkan mode Transform Curve, bukan Offset Curve, sehingga fitur bergeser dari kontur tepi. Cegah dengan memeriksa pratinjau jarak lubang ke tepi kurva.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); Autodesk (2023)</p>
</details>

<details>
<summary><h3>D. Pencerminan Fitur versus Pencerminan Bodi Padat (Mirror)</h3></summary>
<p><strong>Catatan:</strong> Pencerminan sebagian (Mirror Feature) dan seluruh bodi padat (Mirror Body), serta implikasinya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memilih Mirror Feature, Mirror Face, atau Mirror Body berdasarkan simetri komponen dan kebutuhan penyatuan bodi.</p>
<h4>Poin bahasan</h4><p>Memilih bidang cermin (Mirror Plane); memakai Mirror Feature untuk fitur simetris lokal dan Mirror Body untuk komponen simetris total, dengan memodelkan setengah bagian lalu mencerminkan dan menggabungkan Merge Solids; membuat komponen kiri-kanan (Mirror Part).</p>
<h4>Definisi &amp; notasi</h4><p>Mirror Feature menggandakan fitur terpilih terhadap bidang datar; Mirror Body mencerminkan seluruh volume padat. Jika digabungkan (Merge), hasilnya satu bodi simetris dengan volume 2 × V_setengah.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: 1) untuk komponen simetris penuh, misalnya garpu kopling atau rangka simetris, modelkan setengah bagian terhadap bidang asal, misalnya Right Plane; 2) aktifkan Mirror, pilih Bodies to Mirror, lalu centang Merge Solids; 3) untuk komponen yang hanya memiliki beberapa lubang simetris, gunakan Mirror Feature.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Garpu penyambung simetris kanan-kiri dimodelkan separuh kanan dengan 6 fitur, lalu di-Mirror Body terhadap Right Plane dengan Merge Solids aktif. Total fitur hanya 7, bukan 13, dan sisi kiri 100% identik dengan sisi kanan. Latihan: Separuh bodi bervolume 145,2 cm³. Berapa volume total setelah Mirror Body dengan Merge Solids aktif? (jawab: 290,4 cm³).</p>
<h4>Batas Cakupan</h4><p>Tidak membahas Mirror Components in Assembly, yang dibahas pada Buku 22.</p>
<h4>Keterkaitan</h4><p>Mirror Body berkaitan erat dengan pemodelan multi-bodi pada Bab 11 dan strategi Extrude Mid Plane pada Bab 4.</p>
<h4>Kesalahan umum</h4><p>Kesalahan praktis: lupa mencentang Merge Solids saat mencerminkan setengah bodi, sehingga part memiliki dua bodi terpisah dan tidak menyatu saat diberi Fillet di garis tengah. Cegah dengan memeriksa folder Solid Bodies.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); FreeCAD Documentation (2025), PartDesign Mirrored</p>
</details>

<details>
<summary><h3>E. Dampak Kinerja Komputasi antara Pola Sketsa dan Pola Fitur</h3></summary>
<p><strong>Catatan:</strong> Beban komputasi (rebuild time) Sketch Pattern, Feature Pattern standar, dan Geometry Pattern.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memilih pola yang paling ringan bagi solver CAD untuk komponen dengan banyak lubang, seperti pelat saringan atau kisi ventilasi.</p>
<h4>Poin bahasan</h4><p>Beban Sketch Pattern (Linear/Circular Sketch Pattern) pada solver kendala 2D; perbandingan dengan Feature Pattern dan Geometry Pattern; dampak ratusan instansi pada waktu regenerasi.</p>
<h4>Definisi &amp; notasi</h4><p>Sketch Pattern menggandakan garis dan kendala dalam satu sketsa 2D yang dipecahkan simultan oleh solver; Geometry Pattern menyalin wajah dan tepi B-rep hasil fitur induk tanpa menghitung ulang kondisi batas tiap instansi.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: 1) hindari Sketch Pattern untuk lebih dari 10 elemen; 2) buat 1 fitur induk sederhana, lalu gandakan dengan Feature Pattern 3D; 3) untuk jumlah besar, misalnya &gt; 50 lubang identik pada pelat datar, aktifkan Geometry Pattern agar kondisi batas Through All tidak dihitung ulang pada tiap lubang.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pelat saringan berukuran 400 mm × 400 mm memiliki pola 20 × 20 = 400 lubang. Sketch Pattern menghasilkan ribuan entitas dan kendala 2D, dengan regenerasi &gt; 15 detik tiap edit; Feature Pattern dengan Geometry Pattern selesai dalam &lt; 1 detik. Latihan: Kapan Geometry Pattern gagal diterapkan? (jawab: ketika fitur induk memakai kondisi batas Up To Surface pada permukaan melengkung yang bentuknya berubah di setiap lokasi instansi).</p>
<h4>Batas Cakupan</h4><p>Tidak membahas penyederhanaan pola komponen di rakitan besar, yang dibahas pada Buku 22.</p>
<h4>Keterkaitan</h4><p>Optimasi pola ini melengkapi teknik konfigurasi ringan pada Bab 12 Subbab E.</p>
<h4>Kesalahan umum</h4><p>Kesalahan praktis: membuat kisi 100 lubang dalam satu sketsa 2D hingga perangkat lunak hang saat diberi dimensi. Cegah dengan memodelkan satu lubang lalu menggandakannya pada level fitur 3D.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); Autodesk (2026)</p>
</details>

</details>
<details>
<summary><h2>Bab 10: Design Intent, Teknik BORN, dan Ketahanan Regenerasi Model</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas model parametrik yang tahan perubahan ukuran besar melalui design intent, teknik BORN, pengendalian penamaan topologi, dan uji rentang parameter.</p>
<details>
<summary><h3>A. Konsep Design Intent dalam Pengambilan Keputusan Pemodelan</h3></summary>
<p><strong>Catatan:</strong> Penerjemahan design intent ke pemilihan bidang sketsa, kendala geometris, dan kondisi batas fitur.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu merumuskan design intent komponen sebelum memodelkan, lalu memilih relasi dan kondisi batas yang menjaga maksud desain saat ukuran berubah.</p>
<h4>Poin bahasan</h4><p>Definisi design intent (perilaku model saat dimensi diubah); dua model bergeometri identik tetapi berbeda design intent; lubang selalu di tengah pelat vs berjarak tetap dari tepi.</p>
<h4>Definisi &amp; notasi</h4><p>Design intent adalah aturan perilaku geometris pada sketsa dan fitur agar model merespons perubahan dimensi sesuai fungsi tekniknya.</p>
<h4>Rumus &amp; prosedur</h4><p>Penanaman design intent: 1) identifikasi dimensi fungsional tetap (misalnya jarak pusat bantalan) dan proporsional (misalnya simetri); 2) pilih kendala simetri/midpoint untuk fitur yang harus tetap di tengah; 3) pilih kondisi batas Through All atau Up To Next untuk fitur yang mengikuti ketebalan dinding.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Dua pelat berukuran 100 mm × 60 mm, masing-masing dengan lubang D = 12 mm di koordinat (50, 30) mm. Model A mengikat lubang ke origin pusat (Midpoint), sehingga saat pelat melebar menjadi 140 mm, lubang tetap di tengah (70, 30) mm. Model B memberi dimensi 50 mm dari tepi kiri, sehingga saat pelat melebar lubang bergeser dari pusat. Latihan: Design intent apa yang tepat untuk lubang baut pengikat flens agar selalu 15 mm dari tepi luar meski diameter flens diperbesar? (jawab: ikat jarak lubang ke lingkaran terluar flens dengan selisih 15 mm atau rumus R_pcd = R_luar - 15 mm).</p>
<h4>Batas Cakupan</h4><p>Subbab ini membahas design intent satu komponen; maksud perakitan top-down antar-part dibahas pada Buku 22.</p>
<h4>Keterkaitan</h4><p>Design intent menjadi landasan penerapan teknik BORN pada Subbab B.</p>
<h4>Kesalahan umum</h4><p>Kesalahan praktis: memodelkan hanya demi tampilan akhir tanpa memikirkan respons model saat parameter berubah. Cegah dengan menguji perubahan dimensi kunci setelah fitur selesai.</p>
<p><strong>Sumber:</strong> Autodesk (2026), How Inventor Supports Parametric Parts and Assemblies; Schilling &amp; Shih (2026)</p>
</details>

<details>
<summary><h3>B. Teknik BORN (Base Orphan Reference Node) untuk Meminimalkan Ketergantungan Wajah</h3></summary>
<p><strong>Catatan:</strong> Penyusunan feature tree dengan acuan bidang kerja dan sketsa induk, bukan wajah bodi padat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menerapkan BORN untuk memutus rantai ketergantungan wajah-ke-wajah (face-to-face) yang rapuh saat revisi.</p>
<h4>Poin bahasan</h4><p>Prinsip Base Orphan Reference Node (acuan origin, default planes, dan reference planes); pemisahan sketsa tata letak (master sketch) dari fitur padat; pengurangan fitur anak yang menempel pada wajah padat.</p>
<h4>Definisi &amp; notasi</h4><p>Teknik BORN (Base Orphan Reference Node) mengikat sebanyak mungkin sketsa dan fitur ke node referensi awal (origin dan bidang kerja turunan), bukan wajah atau tepi fitur padat sebelumnya.</p>
<h4>Rumus &amp; prosedur</h4><p>Penerapan BORN: 1) buat sketsa tata letak utama (Master Sketch) pada bidang asal; 2) buat bidang kerja tambahan hanya dengan acuan bidang atau sumbu asal dan jarak berbasis parameter; 3) ambil proyeksi dari Master Sketch untuk sketsa fitur padat, bukan dari tepi bodi 3D; 4) gunakan wajah padat hanya jika perlu, misalnya untuk Fillet/Shell.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada braket bertingkat, tempatkan bos kedua pada Offset Plane berjarak Z = tinggi_dasar (parameter) dari Top Plane, bukan pada wajah atas Extrude1. Jika bentuk atau potongan Extrude1 berubah total atau diganti fitur Revolve, bos kedua tidak mengalami error referensi bidang. Latihan: Apa acuan utama teknik BORN selain origin? (jawab: tiga bidang kerja asal, bidang referensi turunan berbasis parameter, dan Master Sketch).</p>
<h4>Batas Cakupan</h4><p>Tidak membahas penyederhanaan model untuk simulasi CAE, yang dibahas pada Bab 18.</p>
<h4>Keterkaitan</h4><p>Teknik BORN langsung memitigasi masalah penamaan topologi pada Subbab C.</p>
<h4>Kesalahan umum</h4><p>Kesalahan praktis: memilih wajah atas fitur sebelumnya untuk sketsa baru karena lebih cepat satu klik. Cegah dengan membuat bidang kerja berbasis parameter atau mengikat sketsa ke bidang asal.</p>
<p><strong>Sumber:</strong> FreeCAD Documentation (2025), Basic Part Design Tutorial; Schilling &amp; Shih (2026)</p>
</details>

<details>
<summary><h3>C. Masalah Penamaan Topologi (Topological Naming Problem) saat Geometri Berubah</h3></summary>
<p><strong>Catatan:</strong> Penyebab Topological Naming Problem (TNP) pada kernel B-rep dan cara praktis menghindarinya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menjelaskan perubahan ID wajah dan tepi saat jumlah sisi sketsa induk berubah, serta menerapkan pencegahan TNP.</p>
<h4>Poin bahasan</h4><p>Mekanisme penomoran internal Face1, Edge1 pada kernel B-rep; pergeseran indeks topologi saat sudut di-chamfer atau segmen sketsa ditambah; pencegahan TNP dengan referensi stabil seperti bidang asal dan sketsa.</p>
<h4>Definisi &amp; notasi</h4><p>Topological Naming Problem (TNP) adalah rusaknya referensi fitur anak ketika modifikasi fitur induk mengubah jumlah atau urutan wajah/tepi internal. Contohnya, Face4 menjadi Face6, sehingga Fillet atau sketsa anak berpindah ke wajah yang salah.</p>
<h4>Rumus &amp; prosedur</h4><p>Pencegahan TNP: 1) jangan menempelkan sketsa baru pada wajah fitur padat jika jumlah sisinya masih mungkin berubah; 2) proyeksikan geometri dari sketsa induk (Sketch), bukan tepi bodi padat; 3) tempatkan fitur pemecah tepi seperti Fillet dan Chamfer paling bawah pada feature tree.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Balok memiliki 6 wajah (Face1–Face6), dan lubang ditempatkan pada Face5 (sisi kanan). Jika sketsa balok diedit menjadi berlekuk, jumlah wajah bertambah 2 menjadi 8 dan wajah kanan mungkin menjadi Face7. Akibatnya, lubang melompat ke sisi lekukan baru atau gagal. Latihan: Mengapa proyeksi garis dari Sketch1 lebih tahan terhadap TNP daripada proyeksi Edge3 dari Extrude1? (jawab: ID entitas internal sketsa lebih stabil dan tidak ikut diindeks ulang oleh operasi pemotongan atau pembulatan 3D di hilir).</p>
<h4>Batas Cakupan</h4><p>Subbab ini membahas pencegahan TNP oleh pengguna CAD; algoritma pemetaan hash topologi internal kernel di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Pemahaman TNP melengkapi pengurutan fitur pada Subbab D dan perbaikan referensi rusak pada Subbab E.</p>
<h4>Kesalahan umum</h4><p>Kesalahan praktis: menyalahkan perangkat lunak saat sketsa melompat setelah fitur awal diedit, tanpa menyadari sketsa menempel pada wajah yang topologinya berubah. Cegah dengan mengikat fitur penting ke bidang referensi.</p>
<p><strong>Sumber:</strong> FreeCAD Documentation (2025), Topological Naming &amp; Basic Part Design Tutorial</p>
</details>

<details>
<summary><h3>D. Pengurutan Fitur (Feature Reordering) dan Rollback Bar pada Feature Tree</h3></summary>
<p><strong>Catatan:</strong> Penggunaan Rollback Bar dan pengurutan fitur pada feature tree untuk memperbaiki urutan desain.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menggeser Rollback Bar untuk menyisipkan fitur di tengah riwayat serta menukar urutan fitur tanpa merusak ketergantungan induk-anak.</p>
<h4>Poin bahasan</h4><p>Fungsi Rollback Bar (menghentikan sementara regenerasi di bawah titik tertentu); penyisipan bidang atau fitur sebelum Shell/Fillet; syarat pengurutan ulang (Parent harus selalu berada di atas Child).</p>
<h4>Definisi &amp; notasi</h4><p>Rollback Bar menandai posisi pada feature tree untuk menggulung kondisi model ke titik historis tertentu. Feature Reordering memindahkan posisi fitur selama relasi induk-anak tetap terpenuhi.</p>
<h4>Rumus &amp; prosedur</h4><p>Penggunaan Rollback dan Reordering: 1) seret Rollback Bar ke atas Shell atau Fillet terakhir jika potongan utama baru harus ikut terkena Shell/Fillet; 2) buat fitur baru; 3) seret Rollback Bar ke bawah untuk meregenerasi seluruh pohon; 4) saat memindahkan fitur ke atas, pastikan fitur itu tidak merujuk wajah yang dibuat di bawahnya.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Desainer lupa membuat bos penambah sebelum Shell t = 3 mm pada penutup pompa. Alih-alih menghapus Shell, ia menggeser Rollback Bar tepat di atas Shell, menambahkan Extrude bos, lalu menurunkan Rollback Bar ke bawah agar bos otomatis ikut terlubangi oleh Shell. Latihan: Mengapa Fillet1 tidak dapat diseret ke atas Extrude1 jika dibuat pada tepi milik Extrude1? (jawab: Extrude1 adalah induk Fillet1; anak tidak boleh berada di atas induknya dalam urutan regenerasi).</p>
<h4>Batas Cakupan</h4><p>Subbab ini membahas pengurutan fitur satu part; pengurutan komponen dalam rakitan dibahas pada Buku 22.</p>
<h4>Keterkaitan</h4><p>Rollback Bar membantu pemulihan kesalahan model pada Bab 17.</p>
<h4>Kesalahan umum</h4><p>Kesalahan praktis: menghapus fitur akhir hanya untuk menambahkan potongan di tengah model. Cegah dengan memakai Rollback Bar untuk menyisipkan fitur pada posisi tepat.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); Autodesk (2023)</p>
</details>

<details>
<summary><h3>E. Mengatasi Referensi Rusak (Dangling Constraints) setelah Revisi Besar</h3></summary>
<p><strong>Catatan:</strong> Perbaikan sketsa atau bidang kerja bertanda peringatan kuning/merah akibat referensi induk hilang atau terhapus.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memperbaiki referensi hilang (Dangling Geometry/Missing Reference) pada sketsa dan bidang kerja tanpa menggambar ulang fitur.</p>
<h4>Poin bahasan</h4><p>Identifikasi entitas Dangling berwarna cokelat/kuning pada sketsa; ganti referensi hilang melalui Replace Entity / Edit Sketch Plane; pulihkan dimensi yang kehilangan titik ujung.</p>
<h4>Definisi &amp; notasi</h4><p>Dangling constraint/dimension adalah kendala atau dimensi sketsa yang kehilangan entitas acuan eksternal karena fitur atau tepi induk terhapus atau berubah topologinya.</p>
<h4>Rumus &amp; prosedur</h4><p>Perbaikan referensi rusak: 1) hentikan penambahan fitur dan gulung Rollback Bar ke fitur pertama bertanda galat; 2) buka sketsa rusak dan cari titik atau garis berwarna peringatan (dangling); 3) klik titik merah/cokelat dan seret ke tepi baru yang benar, atau hapus kendala eksternal rusak lalu ikat ulang ke bidang/garis stabil; 4) pastikan warna sketsa kembali Fully Constrained, lalu turunkan Rollback Bar.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Setelah wajah tempat sketsa lubang menempel terhapus akibat revisi bentuk dasar, gunakan Edit Sketch Plane untuk memindahkan sketsa ke Offset Plane baru yang sejajar. Hapus 2 kendala Coincident yang dangling dan ikat ulang ke sumbu pusat. Seluruh fitur anak langsung pulih. Latihan: Dari mana perbaikan dimulai jika 5 fitur berurutan dari atas ke bawah bertanda galat merah? (jawab: dari fitur galat paling atas di feature tree, karena 4 fitur di bawahnya mungkin hanya terdampak kegagalan induknya).</p>
<h4>Batas Cakupan</h4><p>Tidak membahas pemulihan berkas rakitan yang kehilangan tautan file part eksternal, yang dibahas pada Buku 22.</p>
<h4>Keterkaitan</h4><p>Perbaikan referensi ini melengkapi diagnosis sistematis pada Bab 17.</p>
<h4>Kesalahan umum</h4><p>Kesalahan praktis: memperbaiki fitur galat paling bawah saat induk di atasnya masih rusak. Cegah dengan memperbaiki feature tree dari atas ke bawah.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); FreeCAD Documentation (2025), Sketcher ValidateSketch</p>
</details>

</details>
<details>
<summary><h2>Bab 11: Multi-Bodi Padat dan Operasi Boolean dalam Satu Part</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pemodelan beberapa bodi padat (Multi-Body Part) dalam satu berkas, Boolean Combine, Split Body, dan konversi bodi menjadi komponen terpisah.</p>
<details>
<summary><h3>A. Kapan Menggunakan Pemodelan Multi-Bodi Sebelum Perakitan</h3></summary>
<p><strong>Catatan:</strong> Kapan multi-bodi lebih tepat daripada langsung membuat berkas rakitan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menentukan penggunaan multi-bodi yang efisien, seperti bodi cetakan, komponen las tetap, atau desain top-down, serta kapan beralih ke rakitan.</p>
<h4>Poin bahasan</h4><p>Folder Solid Bodies dalam satu berkas part; opsi Merge Result yang dimatikan saat membuat Extrude/Revolve kedua; perbandingan Multi-Body Part dan Assembly untuk bagian bergerak.</p>
<h4>Definisi &amp; notasi</h4><p>Multi-Body Part adalah satu berkas part (.sldprt/.ipt/.fcstd) yang memuat sedikitnya dua volume padat B-rep terpisah secara topologi dalam folder Solid Bodies.</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah membuat multi-bodi: 1) gambar dan ekstrusi bodi pertama; 2) untuk fitur kedua, baik bersentuhan maupun terpisah, hapus centang Merge Result atau buat Body baru di FreeCAD; 3) namai tiap bodi di folder Solid Bodies; 4) gunakan rakitan (Buku 22) untuk komponen yang bergerak relatif atau memakai baut/bantalan standar.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Rangka meja las atau cetakan plastik dua bagian (core dan cavity) yang saling mengunci efisien dirancang sebagai Multi-Body Part. Bentuk dapat dipotong dalam satu file tanpa mengelola banyak berkas eksternal. Latihan: Mengapa engsel pintu yang harus berputar 90° sebaiknya menjadi rakitan (Assembly), bukan Multi-Body Part? (jawab: Multi-Body Part tidak memiliki derajat kebebasan gerak/mate rotasi seperti lingkungan perakitan dan tidak otomatis menghasilkan BOM rakitan standar).</p>
<h4>Batas Cakupan</h4><p>Perakitan bergerak dan manajemen BOM rakitan multi-part dibahas di Buku 22.</p>
<h4>Keterkaitan</h4><p>Multi-bodi menjadi dasar Boolean Combine dan Split Body pada Subbab B dan C.</p>
<h4>Kesalahan umum</h4><p>Merge Result yang tidak sengaja dimatikan dapat memecah satu komponen menjadi banyak bodi, sehingga gagal diekspor sebagai benda utuh. Pantau jumlah bodi di folder Solid Bodies.</p>
<p><strong>Sumber:</strong> Autodesk (2023), About Part Modeling in Autodesk Inventor; Schilling &amp; Shih (2026)</p>
</details>

<details>
<summary><h3>B. Operasi Boolean Combine: Add, Subtract, dan Common Antar-Bodi</h3></summary>
<p><strong>Catatan:</strong> Tiga operasi Boolean untuk menyatukan, mengurangi, atau mengiris bodi padat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menyatukan dua bodi (Add), memotong rongga dengan bodi alat (Subtract), dan mengambil volume irisan (Common).</p>
<h4>Poin bahasan</h4><p>Combine Add (Union: A ∪ B); Combine Subtract (Difference: A \ B); Combine Common (Intersection: A ∩ B); pemilihan Main Body, Tool Body, dan opsi Keep Tool Bodies.</p>
<h4>Definisi &amp; notasi</h4><p>Boolean Combine memproses sedikitnya dua bodi padat. Add menyatukan volume menjadi satu bodi; Subtract menghapus volume Tool Body dari Main Body; Common menyisakan volume yang ditempati bersama semua bodi.</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah Combine: 1) pastikan bodi target berupa Solid Body tertutup; 2) pilih Add, Subtract, atau Common; 3) tentukan Main Body dan Bodies to Combine/Subtract; 4) tentukan apakah bodi alat dipertahankan (Keep Bodies), lalu klik OK.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Balok utama bervolume V_A = 200 cm³ dipotong silinder alat (Tool Body) yang menembus sebagian, dengan volume irisan V_irisan = 35 cm³. Combine Subtract menyisakan V_akhir = 200 - 35 = 165 cm³; Combine Common menyisakan 35 cm³. Latihan: Operasi Boolean apa untuk membentuk rongga cetakan pada blok baja dari model produk plastik di dalamnya? (jawab: Combine Subtract dengan blok baja sebagai Main Body dan model produk plastik sebagai Tool Body).</p>
<h4>Batas Cakupan</h4><p>Boolean pada bodi B-rep dalam satu part dibahas di sini; pemotongan antar-komponen dalam rakitan dibahas di Buku 22.</p>
<h4>Keterkaitan</h4><p>Operasi ini berkaitan dengan pemotongan bidang pada Subbab C dan verifikasi volume pada Subbab E.</p>
<h4>Kesalahan umum</h4><p>Subtract pada dua bodi yang hanya bersentuhan di satu permukaan datar, tanpa menembus atau menempel penuh, dapat menghasilkan geometri tak terdefinisi. Pastikan ada tumpang tindih volume nyata.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); FreeCAD Documentation (2025), PartDesign Boolean</p>
</details>

<details>
<summary><h3>C. Pemotongan Bodi dengan Bidang atau Permukaan (Split Body)</h3></summary>
<p><strong>Catatan:</strong> Pembelahan satu bodi padat menjadi beberapa bodi dengan bidang kerja atau permukaan pemotong.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membagi satu part dengan fitur Split serta membuang atau mempertahankan hasil potongan.</p>
<h4>Poin bahasan</h4><p>Pemilihan Trim Tool (bidang datar, sketsa garis, atau permukaan); pratinjau Resulting Bodies; opsi Consume Cut Bodies untuk membuang sisa potongan.</p>
<h4>Definisi &amp; notasi</h4><p>Split Body membelah satu atau lebih bodi padat dengan bidang atau permukaan menjadi sub-bodi terpisah. Jumlah volume seluruhnya tetap sama dengan volume bodi sebelum dibelah.</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah Split Body: 1) siapkan bidang kerja atau garis sketsa lurus sebagai Trim Tool; 2) aktifkan Split dan klik Cut Part/Bodies; 3) pilih bodi yang dipertahankan di Resulting Bodies, atau centang Consume Cut Bodies untuk menghapus sisa; 4) periksa batas potongan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Komponen sepanjang 350 mm tidak muat di ruang cetak printer 3D berukuran 220 mm × 220 mm. Split Body pada bidang Offset 175 mm membaginya menjadi dua bodi, masing-masing 175 mm, untuk dicetak terpisah lalu disambung. Latihan: Bodi bervolume 480 cm³ dibelah satu bidang datar dengan Consume Cut Bodies dimatikan. Berapa jumlah bodi dan total volumenya? (jawab: 2 bodi terpisah dengan jumlah volume tetap 480 cm³).</p>
<h4>Batas Cakupan</h4><p>Pembahasan terbatas pada pemotongan bodi padat untuk manufaktur; sambungan mekanis antar-belahan dibahas di rakitan pada Buku 22.</p>
<h4>Keterkaitan</h4><p>Hasil Split Body dapat disimpan sebagai berkas part terpisah pada Subbab D.</p>
<h4>Kesalahan umum</h4><p>Permukaan yang lebih kecil daripada lebar bodi dapat gagal menembus batas luar. Pastikan Trim Tool melampaui seluruh penampang bodi.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); Autodesk (2023)</p>
</details>

<details>
<summary><h3>D. Pengelolaan Daftar Potongan dan Konversi Multi-Bodi ke Part Terpisah</h3></summary>
<p><strong>Catatan:</strong> Ekspor tiap bodi Multi-Body Part menjadi berkas part terpisah untuk gambar kerja dan perakitan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memisahkan hasil Split atau multi-bodi menjadi berkas part individual (Save Bodies / Make Components) yang tetap terhubung asosiatif dengan file induk.</p>
<h4>Poin bahasan</h4><p>Perintah Save Bodies / Make Components; tautan asosiatif (derived part) ke part master; pembuatan otomatis berkas rakitan dari bodi ekspor.</p>
<h4>Definisi &amp; notasi</h4><p>Export/Save Bodies menghasilkan berkas part individual dari tiap bodi Multi-Body Part sambil mempertahankan keterkaitan parametrik dengan berkas induk.</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah konversi: 1) beri nama deskriptif tiap bodi di folder Solid Bodies (misalnya Tutup_Atas, Badan_Bawah); 2) aktifkan Save Bodies / Make Components; 3) pilih bodi dan lokasi penyimpanan berkas part baru; 4) ubah satu dimensi file induk untuk menguji pembaruan file part turunan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Penutup elektronik dibuat sebagai Multi-Body Part dengan bodi atas dan bawah agar alur bibir penutup (lip &amp; groove) selaras 100%. Save Bodies menghasilkan dua file part (Casing_Atas dan Casing_Bawah) untuk gambar kerja 2D dan rakitan utama. Latihan: Apa manfaat mempertahankan tautan asosiatif antara file hasil Save Bodies dan file induk? (jawab: perubahan ukuran pada master model otomatis memperbarui kedua file part hasil pemisahan tanpa harus memotong ulang manual).</p>
<h4>Batas Cakupan</h4><p>Konversi ke berkas part dibahas di sini; Weldment Cut List dan BOM rakitan dibahas di Buku 22.</p>
<h4>Keterkaitan</h4><p>Konversi ini menjadi jembatan menuju perakitan top-down di Buku 22.</p>
<h4>Kesalahan umum</h4><p>Memutus tautan file induk terlalu dini membuat perubahan master model tidak sampai ke gambar produksi komponen. Pertahankan tautan asosiatif selama fase desain.</p>
<p><strong>Sumber:</strong> Autodesk (2023), About Part Modeling in Autodesk Inventor; Schilling &amp; Shih (2026)</p>
</details>

<details>
<summary><h3>E. Verifikasi Volume Total dan Batas Bodi pada Operasi Boolean</h3></summary>
<p><strong>Catatan:</strong> Pemeriksaan kekekalan volume, tepi temu, dan bodi sisa setelah operasi Boolean.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memverifikasi operasi Boolean melalui kekekalan volume serta mendeteksi celah mikro atau sliver face.</p>
<h4>Poin bahasan</h4><p>Kekekalan volume pada Add (V_total = V_A + V_B - V_irisan) dan Split (ΣV_i = V_awal); deteksi sliver faces akibat toleransi; pembersihan bodi sisa (Delete Body).</p>
<h4>Definisi &amp; notasi</h4><p>Sliver face adalah wajah sangat sempit atau berluas mendekati nol akibat batas dua bodi pada operasi Boolean hampir berimpit, tetapi meleset sebesar toleransi mikro (misalnya 0,001 mm).</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah verifikasi Boolean: 1) catat volume tiap bodi sebelum digabung; 2) jalankan Combine/Split; 3) periksa Solid Bodies untuk bodi pecahan tak disengaja; 4) bandingkan volume hasil dengan hitungan kekekalan volume dan jalankan Check Geometry untuk mendeteksi sliver face.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Bodi A (100 cm³) dan B (60 cm³) bertumpang tindih sebesar 12 cm³. Volume Combine Add harus 100 + 60 - 12 = 148 cm³. Jika terukur 160 cm³, kedua bodi hanya bersentuhan tanpa tumpang tindih atau masih terpisah; jika tersisa bodi pecahan 0,002 cm³, bersihkan batas sketsa alat potong. Latihan: Dua balok identik berukuran 50 mm × 40 mm × 20 mm digabung dengan Combine Add dan tumpang tindih sepanjang 10 mm pada arah panjang. Berapa volume gabungannya? (jawab: V_A = 40.000 mm³, V_B = 40.000 mm³, V_irisan = 10 × 40 × 20 = 8.000 mm³, sehingga V_total = 72.000 mm³ = 72 cm³).</p>
<h4>Batas Cakupan</h4><p>Pemeriksaan terbatas pada volume dan topologi part; tabrakan antar-part dalam rakitan dibahas di Buku 22.</p>
<h4>Keterkaitan</h4><p>Pemeriksaan batas bodi berkaitan langsung dengan pemeriksaan geometri menyeluruh pada Bab 14 Subbab D.</p>
<h4>Kesalahan umum</h4><p>Bodi pecahan berukuran milimeter yang tertinggal setelah Split ikut dihitung dalam massa total komponen. Periksa daftar Solid Bodies dan jalankan Delete/Keep Bodies.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); FreeCAD Documentation (2025)</p>
</details>

</details>
<details>
<summary><h2>Bab 12: Konfigurasi Part, Tabel Desain, dan Keluarga Komponen</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pengelolaan varian ukuran dari satu komponen standar dalam satu berkas master memakai Configurations, Design Table, dan iPart/Family Table.</p>
<details>
<summary><h3>A. Konsep Konfigurasi Varian Ukuran dan Fitur Suppressed dalam Satu Berkas</h3></summary>
<p><strong>Catatan:</strong> Penggunaan Configurations untuk menyimpan variasi dimensi dan status fitur dalam satu berkas part.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membuat beberapa konfigurasi dalam satu berkas part dengan ukuran dimensi dan status fitur berbeda (Suppressed vs Unsuppressed).</p>
<h4>Poin bahasan</h4><p>Configuration sebagai varian desain dalam satu file; pengaturan dimensi untuk 'This Configuration' vs 'All Configurations'; Suppress fitur opsional pada konfigurasi tertentu.</p>
<h4>Definisi &amp; notasi</h4><p>Configuration adalah variasi geometri satu master part dalam berkas yang sama, dikendalikan oleh nilai parameter dimensi dan status Suppress/Unsuppress fitur.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: 1) buat konfigurasi dasar (misalnya Standar_M10); 2) tambahkan konfigurasi (misalnya Varian_Ringan_M10); 3) untuk dimensi yang berbeda di varian baru, pilih 'This Configuration'; 4) klik Suppress pada fitur yang tidak diperlukan (misalnya rusuk pengaku tambahan).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Braket Tipe A (panjang 100 mm, tanpa lubang tengah) dan Tipe B (panjang 140 mm, dengan lubang tengah D = 20 mm) disimpan dalam satu berkas. Pada Tipe A, fitur lubang tengah di-Suppress dan panjang disetel 100 mm hanya untuk konfigurasi itu. Latihan: Apa akibat mengubah panjang pelat pada Tipe B saat 'All Configurations' terpilih? (jawab: panjang Tipe A ikut berubah menjadi 140 mm, sehingga variannya rusak).</p>
<h4>Batas Cakupan</h4><p>Subbab ini membahas konfigurasi satu part; konfigurasi rakitan (Assembly Configurations) dibahas pada Buku 22.</p>
<h4>Keterkaitan</h4><p>Konfigurasi manual menjadi dasar pengendalian massal melalui tabel desain pada Subbab B dan C.</p>
<h4>Kesalahan umum</h4><p>Kesalahan yang sering terjadi ialah lupa mengganti cakupan dimensi dari All Configurations ke This Configuration, sehingga semua varian berubah. Cegah dengan memeriksa cakupan konfigurasi di kotak dialog dimensi.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); Autodesk (2026)</p>
</details>

<details>
<summary><h3>B. Pengendalian Dimensi dan Status Fitur Menggunakan Tabel Desain (Design Table)</h3></summary>
<p><strong>Catatan:</strong> Penggunaan tabel (Design Table / Spreadsheet) untuk mengatur puluhan nilai parameter dan status fitur sekaligus.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menyusun tabel desain dengan nama konfigurasi pada baris dan parameter/fitur pada kolom guna membentuk banyak varian sistematis.</p>
<h4>Poin bahasan</h4><p>Struktur kolom Design Table ($STATE@Fitur, nama_parameter@Sketsa); sintaks status S (Suppressed) dan U (Unsuppressed); spreadsheet eksternal versus tabel tertanam.</p>
<h4>Definisi &amp; notasi</h4><p>Design Table adalah matriks dua dimensi: setiap baris mewakili konfigurasi varian, sedangkan kolom mewakili parameter dimensi, properti, atau status fitur.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: 1) namai parameter kunci dengan jelas (Bab 3 Subbab C); 2) buat Design Table dan pilih parameter serta fitur sebagai kolom; 3) isi tiap baris dengan nama konfigurasi unik, nilai dimensi numerik (dalam satuan model), dan status S/U; 4) tutup tabel agar perangkat lunak membangkitkan seluruh konfigurasi.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Tabel desain baut berkepala segi enam mengatur 4 varian (M8×30, M8×40, M10×35, M10×50) dengan 4 kolom parameter: diameter_batang (8, 8, 10, 10), panjang_batang (30, 40, 35, 50), lebar_kunci (13, 13, 17, 17), dan status Chamfer_Ujung (U, U, U, U). Latihan: Tabel dengan 6 kolom parameter dan 12 baris varian mengelola berapa sel data? (jawab: 6 × 12 = 72 sel data).</p>
<h4>Batas Cakupan</h4><p>Tidak membahas makro Excel VBA kompleks di luar sintaks standar tabel desain CAD.</p>
<h4>Keterkaitan</h4><p>Struktur Design Table sejalan dengan keluarga komponen standar (iPart) pada Subbab C.</p>
<h4>Kesalahan umum</h4><p>Kesalahan yang sering terjadi ialah memasukkan satuan teks (misalnya '30 mm') ke sel angka Design Table yang mengharapkan angka murni (30), sehingga tabel gagal diproses. Masukkan hanya nilai numerik sesuai satuan dokumen.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); FreeCAD Documentation (2025), Macros &amp; Spreadsheet</p>
</details>

<details>
<summary><h3>C. Pembuatan Keluarga Komponen Standar (iPart/Family Table) dari Satu Master Model</h3></summary>
<p><strong>Catatan:</strong> Publikasi tabel varian sebagai keluarga komponen (iPart Factory / Family Table) untuk seri komponen katalog.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengonversi master part menjadi iPart Factory / Family Table yang anggotanya siap dipanggil ke rakitan atau pustaka.</p>
<h4>Poin bahasan</h4><p>Konfigurasi internal versus iPart Factory sebagai penghasil anggota komponen terpisah; Key Column untuk pencarian saat memasukkan ke rakitan; Member Name dan Part Number per baris.</p>
<h4>Definisi &amp; notasi</h4><p>iPart Factory (atau Family Table) adalah berkas master parametrik berisi definisi tabel keluarga komponen, yang menghasilkan file anggota (member) atau varian terdaftar berdasarkan baris kunci.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: 1) selesaikan master model dengan seluruh sketsa Fully Constrained; 2) buka Create iPart / Family Table; 3) masukkan parameter ukuran standar (misalnya diameter lubang dan panjang) serta status Suppress fitur; 4) tandai kolom yang sering dicari (misalnya Ukuran_Nominal) sebagai Key; 5) verifikasi semua baris.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Master cincin penahan (spacer) dijadikan iPart Factory berisi 10 ukuran standar, dari ID 10 mm hingga ID 50 mm, dengan Kode_Spacer sebagai kolom Kunci (SP-10 hingga SP-50). Di rakitan, pengguna cukup memilih SP-25 tanpa mengetik ulang dimensi. Latihan: Apa fungsi kolom Key pada iPart/Family Table? (jawab: memudahkan pemilihan varian berdasarkan atribut utama saat memasukkan komponen ke rakitan).</p>
<h4>Batas Cakupan</h4><p>Subbab ini membahas keluarga part tunggal; keluarga rakitan (iAssembly) dibahas pada Buku 22.</p>
<h4>Keterkaitan</h4><p>Anggota keluarga komponen ini dimanfaatkan sebagai isi pustaka part pada Bab 13.</p>
<h4>Kesalahan umum</h4><p>Kesalahan yang sering terjadi ialah mengubah geometri master setelah puluhan file anggota dirilis ke proyek lain tanpa regenerasi. Setelah revisi master, regenerasi seluruh baris anggota.</p>
<p><strong>Sumber:</strong> Autodesk (2026), How Inventor Supports Parametric Parts and Assemblies; Schilling &amp; Shih (2026)</p>
</details>

<details>
<summary><h3>D. Penamaan Varian dan Atribut Nomor Part pada Setiap Baris Konfigurasi</h3></summary>
<p><strong>Catatan:</strong> Konsistensi penamaan konfigurasi, Part Number, dan deskripsi kustom pada setiap baris tabel varian.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengatur properti kustom (Part Number, Description, Material) per konfigurasi agar terbaca benar pada gambar kerja dan BOM.</p>
<h4>Poin bahasan</h4><p>Konvensi nama konfigurasi tanpa karakter terlarang (/ \ : * ?); pemetaan kolom $PRP@PartNo dan $PRP@Description di tabel desain; hubungan nama konfigurasi dengan label kepala gambar.</p>
<h4>Definisi &amp; notasi</h4><p>Configuration-specific properties adalah metadata seperti Nomor Part, Deskripsi, dan Material yang nilainya dapat berbeda pada tiap baris konfigurasi dalam satu berkas.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: 1) tetapkan format kode seragam (misalnya FLENS-DN50-PN16); 2) tambahkan kolom Part Number dan Description pada Design Table / iPart Table; 3) pastikan setiap Part Number unik; 4) uji tampilan atribut pada properti berkas saat konfigurasi berbeda diaktifkan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Master pipa lurus memiliki 5 varian panjang (100 mm, 200 mm, 300 mm, 400 mm, 500 mm), masing-masing dengan Part Number unik PIPA-25-L100 hingga PIPA-25-L500 dan Description 'Pipa Baja Ø25 × 2 mm, L=100 mm'. Ini mencegah lima ukuran pipa dihitung sebagai item yang sama di daftar material. Latihan: Mengapa Part Number sama pada dua baris konfigurasi berbahaya bagi produksi? (jawab: BOM akan menggabungkannya menjadi satu baris pesanan, sehingga komponen berbeda panjang dianggap sama).</p>
<h4>Batas Cakupan</h4><p>Tidak membahas skema penomoran dokumen perusahaan pada server PDM/PLM (milik Buku 24).</p>
<h4>Keterkaitan</h4><p>Atribut yang rapi mempermudah penarikan etiket gambar 2D pada Bab 15 dan BOM pada Buku 22.</p>
<h4>Kesalahan umum</h4><p>Kesalahan yang sering terjadi ialah membiarkan Part Number memakai nama file induk secara default untuk seluruh 20 konfigurasi. Tautkan Part Number ke nama konfigurasi atau kolom tabel tersendiri.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); Autodesk (2023)</p>
</details>

<details>
<summary><h3>E. Pengujian Otomatis Semua Baris Konfigurasi terhadap Kegagalan Regenerasi</h3></summary>
<p><strong>Catatan:</strong> Verifikasi semua baris tabel varian (Rebuild All Configurations) sebelum model siap digunakan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu meregenerasi semua baris konfigurasi dan mendiagnosis baris yang gagal pada fitur atau sketsa.</p>
<h4>Poin bahasan</h4><p>Perintah Rebuild All Configurations / Generate Member Files; deteksi ikon peringatan merah/kuning; penyesuaian rumus atau batas fillet agar baris terkecil tidak gagal.</p>
<h4>Definisi &amp; notasi</h4><p>Rebuild All Configurations mengeksekusi ulang riwayat model untuk setiap baris tabel guna memastikan semua varian bebas galat regenerasi.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: 1) jalankan Rebuild All Configurations setelah menyimpan tabel desain; 2) pastikan daftar konfigurasi tidak memiliki tanda silang merah atau tanda seru kuning; 3) jika ada baris gagal (sering pada varian terkecil karena radius fillet melebihi lebar bahu), aktifkan baris itu dan periksa galat; 4) kendalikan radius fillet melalui tabel desain atau persamaan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Braket memiliki 8 konfigurasi dengan lebar 30 mm hingga 100 mm dan Fillet R12 mm tetap pada sudut bahu. Rebuild All meloloskan 7 konfigurasi, tetapi yang terkecil (lebar 30 mm, lubang pusat 16 mm, sisa bahu 7 mm) gagal karena Fillet R12 mm melebihi 7 mm. Solusi: tambahkan kolom Fillet_R dan atur menjadi R4 mm untuk varian 30 mm. Latihan: Mengapa kegagalan satu baris sering baru terlihat saat varian dipilih di rakitan? (jawab: saat disimpan, CAD hanya mengevaluasi konfigurasi aktif terakhir kecuali pengguna menjalankan Rebuild All Configurations).</p>
<h4>Batas Cakupan</h4><p>Subbab ini menguji integritas geometri part; kompatibilitas antar-part dalam rakitan dibahas pada Buku 22.</p>
<h4>Keterkaitan</h4><p>Pengujian semua baris konfigurasi memperluas uji rentang parameter pada Bab 10 Subbab E.</p>
<h4>Kesalahan umum</h4><p>Kesalahan yang sering terjadi ialah hanya menguji konfigurasi aktif dan menganggap 15 baris lain pasti berhasil. Jalankan Rebuild All Configurations sebelum menyimpan berkas final.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); Autodesk (2026)</p>
</details>

</details>
<details>
<summary><h2>Bab 13: Pustaka Komponen (Part Library) dan Fitur Pengguna Berulang</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pustaka komponen standar (Design Library / Toolbox / Content Center), fitur kustom berulang (UDF), serta standarisasi template dan penamaan tree.</p>
<details>
<summary><h3>A. Pemanfaatan Pustaka Komponen Baku (Baut, Mur, Bantalan, Pin) sebagai Part Referensi</h3></summary>
<p><strong>Catatan:</strong> Cara mengambil dan menyesuaikan komponen standar pabrikan dari pustaka CAD atau katalog STEP resmi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengambil baut, mur, ring, pasak, dan bantalan dari pustaka CAD serta memverifikasi ukurannya terhadap lubang part.</p>
<h4>Poin bahasan</h4><p>Pustaka bawaan (Toolbox / Content Center / Bolt &amp; Nut Library); ukuran nominal (M8, M10), panjang standar, dan kelas kekuatan; penyimpanan salinan lokal agar tidak bergantung pada pustaka komputer lain.</p>
<h4>Definisi &amp; notasi</h4><p>Part Library (Design Library) adalah repositori terindeks komponen mekanikal terstandarisasi (ISO/DIN/ANSI) dengan ukuran yang dibangkitkan secara parametrik.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: 1) cari standar, misalnya ISO 4017 untuk baut hex penuh atau ISO 4762 untuk baut soket L; 2) pilih ukuran nominal dan panjang standar yang tersedia di pasaran; 3) atur ulir ke mode Simplified/Cosmetic agar ringan; 4) verifikasi diameter kepala, tebal kepala, dan panjang ulir terhadap lubang part.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk flens berlubang Counterbore M8 (diameter kepala 15 mm, kedalaman 8,6 mm), pilih baut ISO 4762 M8 × 25 dari pustaka (diameter kepala standar 13 mm, tinggi kepala 8 mm). Tersisa ruang bebas radial 1 mm dan kepala baut tenggelam 0,6 mm di bawah permukaan flens. Latihan: Mengapa panjang baut tidak boleh dipilih sembarang, misalnya 27 mm? (jawab: panjang baut standar diproduksi pada ukuran diskret, misalnya 25 mm atau 30 mm, sesuai ISO).</p>
<h4>Batas Cakupan</h4><p>Subbab ini membahas pengambilan dan verifikasi ukuran satu komponen; penempatan baut massal dengan mate otomatis dibahas pada Buku 22.</p>
<h4>Keterkaitan</h4><p>Pemanfaatan part pustaka melengkapi standar lubang Hole Wizard pada Bab 8.</p>
<h4>Kesalahan umum</h4><p>Hindari memodelkan ulang baut dan bantalan standar atau memilih panjang yang tidak ada di katalog komersial. Periksa pustaka dan tabel ukuran standar.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); Autodesk (2023)</p>
</details>

<details>
<summary><h3>B. Pembuatan User-Defined Feature (UDF/Library Feature) untuk Profil Berulang</h3></summary>
<p><strong>Catatan:</strong> Pembuatan Library Feature / User-Defined Feature (UDF) untuk menyimpan kombinasi sketsa dan fitur yang sering dipakai ulang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membuat Library Feature (UDF) dari kombinasi fitur potong/tambah berulang dan menetapkan referensi penempatan dengan benar.</p>
<h4>Poin bahasan</h4><p>Contoh fitur berulang: alur o-ring standar, slot penyetel T-slot, kantong baut pengunci; pemisahan referensi internal dan eksternal (Locating References); penyimpanan sebagai file Library Feature (.sldlfp / .ide).</p>
<h4>Definisi &amp; notasi</h4><p>User-Defined Feature (UDF) atau Library Feature adalah paket sketsa dan fitur parametrik yang disimpan terpisah agar dapat disisipkan ke part lain dengan memilih referensi penempatan.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: 1) bangun fitur pada blok dasar sementara (base block), ikat seluruh ukuran secara internal kecuali 1–2 referensi penempatan, misalnya bidang dasar dan sumbu pusat; 2) pilih fitur yang akan dijadikan paket; 3) simpan sebagai Library Feature dan minimalkan Locating References, maksimal 2–3 klik penempatan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Alur o-ring AS568-214 (diameter dalam 24,99 mm, lebar alur 4,8 mm, kedalaman 2,8 mm, fillet dasar R0,5 mm) dipakai pada banyak tutup pompa. Simpan sebagai UDF 'Alur_ORing_214' dengan referensi tunggal (1 wajah datar + 1 titik pusat lingkaran) agar dapat dipasang di part baru dalam 3 detik. Latihan: Mengapa base block tidak disertakan saat menyimpan UDF? (jawab: blok hanya menjadi tempat menempelkan fitur saat dibuat; saat disisipkan, fitur menempel ke bodi part tujuan).</p>
<h4>Batas Cakupan</h4><p>Tidak membahas pemrograman fitur kustom berbasis C++/API CAD.</p>
<h4>Keterkaitan</h4><p>Pembuatan UDF pada Subbab B dilanjutkan dengan teknik penempatannya pada Subbab C.</p>
<h4>Kesalahan umum</h4><p>Jangan mengikat sketsa alur ke 5 tepi blok dasar, karena pengguna harus memilih 5 referensi tiap kali. Minimalkan referensi eksternal sebelum menyimpan UDF.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); Autodesk (2023)</p>
</details>

<details>
<summary><h3>C. Penempatan dan Pengikatan Referensi UDF pada Part Baru</h3></summary>
<p><strong>Catatan:</strong> Penyisipan UDF ke part baru, pemetaan referensi, dan penyesuaian parameter jika diperlukan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menyisipkan Library Feature ke part target, mengikat referensi lokasi, serta menimpa (override) parameter lokal tanpa mengubah master UDF.</p>
<h4>Poin bahasan</h4><p>Drag-and-drop UDF dari Design Library ke wajah part; pemetaan Locating References sesuai urutan pratinjau; opsi Override Dimension Values vs Link to Library Part.</p>
<h4>Definisi &amp; notasi</h4><p>Reference mapping adalah pencocokan referensi UDF, misalnya 1 wajah datar dan 1 tepi lurus, dengan geometri part tujuan.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: 1) seret UDF dari panel pustaka ke wajah target; 2) amati pratinjau yang menyorot referensi ke-1, ke-2, dan seterusnya; 3) klik wajah/tepi yang sesuai; 4) aktifkan Override Dimension Values jika dimensi, misalnya kedalaman, perlu disesuaikan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Sisipkan UDF 'Slot_Penyetel_M10' (lebar 11 mm, jarak pusat 30 mm) ke pelat dudukan motor dengan mengklik wajah atas, tepi acuan kiri (jarak 25 mm), dan tepi depan (jarak 40 mm). Untuk jarak geser lebih panjang, centang Override dan ubah jarak pusat menjadi 45 mm tanpa mengubah master UDF. Latihan: Apa keuntungan opsi 'Link to Library Part'? (jawab: revisi dimensi alur pada master UDF dapat memperbarui otomatis seluruh part tertaut).</p>
<h4>Batas Cakupan</h4><p>Subbab ini membahas penyisipan UDF ke part; penyisipan sub-rakitan standar dibahas pada Buku 22.</p>
<h4>Keterkaitan</h4><p>UDF bekerja efektif dengan template part dan penamaan feature tree yang terstandarisasi pada Subbab D dan E.</p>
<h4>Kesalahan umum</h4><p>Jangan memilih tepi dengan arah vektor berlawanan dari pratinjau, karena fitur dapat terbalik menembus ruang kosong. Periksa panah pratinjau sebelum klik OK.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026)</p>
</details>

<details>
<summary><h3>D. Standarisasi Template Part Baru: Satuan, Bidang Kerja, dan Properti Kustom</h3></summary>
<p><strong>Catatan:</strong> Penyiapan template part (.prtdot/.ipt) dengan satuan SI, standar proyeksi, material awal, dan properti kustom.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membuat template part standar agar setiap model baru memiliki satuan, standar gambar, dan metadata seragam.</p>
<h4>Poin bahasan</h4><p>Satuan dokumen MMGS (milimeter, gram, detik); standar drafting ISO untuk ulir dan proyeksi; properti kustom kosong (PartNo, Description, DrawnBy, Material); penyimpanan sebagai Part Template.</p>
<h4>Definisi &amp; notasi</h4><p>Part Template adalah berkas dasar kosong yang menyimpan pengaturan unit, toleransi tampilan, skema warna, bidang asal, dan kolom metadata untuk dokumen part baru.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: 1) buka part baru yang kosong; 2) atur satuan MMGS (mm, g, s) dan ketelitian desimal, misalnya 2 angka di belakang koma; 3) atur standar tampilan ke ISO; 4) tambahkan properti wajib (PartNo, Description, Material tertaut ke material model, Weight tertaut ke massa model); 5) simpan sebagai Template di folder template proyek.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Tautkan properti kustom 'Massa' ke variabel sistem SW-Mass / Mass pada template part. Komponen baru yang diberi material akan menampilkan massa akurat dalam gram atau kilogram pada etiket gambar 2D tanpa ketik manual. Latihan: Apa risiko jika sebagian tim memakai IPS (inci-pon-detik), sementara yang lain memakai MMGS? (jawab: kesalahan skala 25,4 kali lipat saat fitur atau gambar dipertukarkan serta kekacauan satuan massa pada perakitan).</p>
<h4>Batas Cakupan</h4><p>Subbab ini membahas template part 3D; template lembar gambar 2D dibahas pada Buku 20 dan Bab 15.</p>
<h4>Keterkaitan</h4><p>Template seragam menjadi fondasi kolaborasi bersama konvensi penamaan feature tree pada Subbab E.</p>
<h4>Kesalahan umum</h4><p>Jangan menyimpan template dari berkas bekas yang memiliki sketsa atau bodi tersembunyi. Buat template dari dokumen baru yang bersih.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); Autodesk (2023)</p>
</details>

<details>
<summary><h3>E. Penamaan Fitur, Sketsa, dan Folder pada Feature Tree untuk Kolaborasi Tim</h3></summary>
<p><strong>Catatan:</strong> Penamaan fitur, sketsa, dan folder pada feature tree agar model mudah dipahami dan disunting insinyur lain.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menerapkan konvensi penamaan dan pengelompokan folder pada feature tree untuk komponen dengan lebih dari 15 fitur.</p>
<h4>Poin bahasan</h4><p>Ganti nama default (Boss-Extrude1, Sketch4) dengan nama bermakna (Badan_Utama, Sketsa_Profil_Flens); kelompokkan fitur dalam Folder (Folder_Lubang_Baut, Folder_Fillet_Akhir); tambahkan komentar fitur (Feature Comments).</p>
<h4>Definisi &amp; notasi</h4><p>Feature Tree Hygiene adalah praktik memberi nama deskriptif pada fitur, sketsa penting, dan bidang referensi, lalu mengelompokkannya dalam folder sesuai fungsi mekanis.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: 1) beri nama sketsa dan fitur utama setelah dibuat, misalnya Revolve_Poros_Utama, Cut_Alur_Pasak; 2) kelompokkan fitur sejenis yang berurutan, seperti 6 fitur Fillet akhir atau 4 fitur lubang, dalam satu Folder; 3) tambahkan komentar singkat pada fitur dengan persamaan kompleks.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Rumah pompa memiliki 32 fitur. Tanpa penamaan, riwayat hanya berisi Boss-Extrude1 hingga Fillet9. Setelah diatur dalam 4 folder (01_Bodi_Utama, 02_Saluran_Alir, 03_Lubang_Baut_Flens, 04_Fillet_Chamfer), insinyur baru dapat menemukan dan mengubah diameter lubang flens dalam waktu kurang dari 10 detik. Latihan: Mengapa fitur dalam satu folder harus berurutan? (jawab: regenerasi berjalan dari atas ke bawah dan tidak dapat melompati urutan; folder membungkus fitur yang bersebelahan secara kronologis).</p>
<h4>Batas Cakupan</h4><p>Tidak membahas struktur folder Windows/Git atau manajemen revisi PDM, yang dibahas pada Buku 24.</p>
<h4>Keterkaitan</h4><p>Feature tree yang rapi mempermudah pemeriksaan model (Bab 14) dan diagnosis kegagalan (Bab 17).</p>
<h4>Kesalahan umum</h4><p>Jangan menunda penamaan hingga akhir proyek, karena fungsi sketsa di antara banyak fitur dapat terlupa. Namai setiap fitur kunci setelah selesai dibuat.</p>
<p><strong>Sumber:</strong> Autodesk (2026); Schilling &amp; Shih (2026)</p>
</details>

</details>
<details>
<summary><h2>Bab 14: Properti Massa, Material, dan Pemeriksaan Geometri Padat</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas material, massa, pusat massa, momen inersia, dan audit geometri padat sebelum gambar dan ekspor.</p>
<details>
<summary><h3>A. Penetapan Material dan Kepadatan pada Model Padat</h3></summary>
<p><strong>Catatan:</strong> Pemilihan material dari pustaka CAD, pengaturan densitas kustom, dan pengaitannya ke komponen.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menetapkan material standar (baja karbon, aluminium, nilon) pada part dan membuat material kustom dengan densitas terverifikasi.</p>
<h4>Poin bahasan</h4><p>Pustaka standar (AISI 1045, Al 6061-T6, ABS); densitas ρ dalam g/cm³ atau kg/m³; perbedaan Appearance dan Physical Material.</p>
<h4>Definisi &amp; notasi</h4><p>Material fisik memberi seluruh bodi padat massa jenis ρ (kg/m³ atau g/cm³) dan sifat mekanik melalui basis data. Appearance hanya mengubah warna atau tekstur permukaan.</p>
<h4>Rumus &amp; prosedur</h4><p>Penetapan material: 1) klik kanan node Material pada feature tree, pilih Edit Material; 2) pilih kategori dan material standar, misalnya Aluminium 6061, ρ = 2,70 g/cm³; 3) klik Apply dan verifikasi ikon serta densitas; 4) buat material khusus pabrikan berdasarkan lembar data teknis resmi.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Komponen bervolume V = 250 cm³ tanpa material memakai densitas default (sering 1,00 g/cm³ atau air = 250 g). Setelah ditetapkan sebagai Baja Karbon AISI 1045 (ρ = 7,85 g/cm³), massanya M = 7,85 × 250 = 1.962,5 g = 1,96 kg. Latihan: Berapa selisih massa komponen bervolume 400 cm³ dari Aluminium 6061 (ρ = 2,70 g/cm³) dan Baja AISI 1045 (ρ = 7,85 g/cm³)? (jawab: M_Al = 1.080 g = 1,08 kg; M_Baja = 3.140 g = 3,14 kg; selisih = 2,06 kg).</p>
<h4>Batas Cakupan</h4><p>Subbab ini membahas densitas untuk properti massa part; tegangan dan regangan material (modulus Young, yield strength) dibahas pada CAE di Buku 23.</p>
<h4>Keterkaitan</h4><p>Material harus ditetapkan sebelum menghitung massa, pusat massa, dan inersia pada Subbab B dan C.</p>
<h4>Kesalahan umum</h4><p>Mengubah warna (Appearance) menjadi abu-abu logam tidak mengaktifkan material baja, sehingga massa pada gambar tetap salah. Tetapkan Physical Material.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); Autodesk (2023)</p>
</details>

<details>
<summary><h3>B. Perhitungan Massa, Volume, Luas Permukaan, dan Pusat Massa (Center of Mass)</h3></summary>
<p><strong>Catatan:</strong> Mass Properties untuk memperoleh massa, volume, luas permukaan bagi kebutuhan cat atau pelapisan, dan koordinat pusat massa.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memakai Mass Properties untuk mengevaluasi massa, luas permukaan luar, dan lokasi Center of Mass relatif terhadap origin atau CSYS.</p>
<h4>Poin bahasan</h4><p>Mass (kg/g), Volume (cm³/mm³), Surface Area (cm²/mm²); koordinat Center of Mass (X_cm, Y_cm, Z_cm); penyisipan titik Center of Mass ke feature tree sebagai referensi.</p>
<h4>Definisi &amp; notasi</h4><p>Massa dihitung dengan m = ρ × V. Untuk bodi homogen, pusat massa (Center of Mass) berada di centroid, berkoordinat (x_c, y_c, z_c) terhadap sistem koordinat acuan.</p>
<h4>Rumus &amp; prosedur</h4><p>Membaca Mass Properties: 1) hapus bodi tambahan atau sisa uji dan tetapkan material; 2) buka Evaluate > Mass Properties; 3) atur akurasi (Highest) dan sistem koordinat (Origin atau CSYS); 4) catat massa, luas permukaan untuk estimasi cat atau pelapisan elektroplating, serta koordinat Center of Mass.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pelat baja (ρ = 7,85 g/cm³) berbentuk L terdiri atas bagian tegak (20 × 80 × 100 mm, V₁ = 160 cm³, pusat x₁ = 10 mm) dan datar (80 × 20 × 100 mm, V₂ = 160 cm³, pusat x₂ = 60 mm). Total V = 320 cm³, massa m = 320 × 7,85 = 2.512 g = 2,51 kg, dan pusat massa arah X: X_cm = (160×10 + 160×60) / 320 = 35 mm. Latihan: Mengapa Surface Area berguna bagi manufaktur meski data massa tersedia? (jawab: untuk menghitung kebutuhan pelapis permukaan seperti cat, pelapisan seng/nikel, atau perlakuan panas permukaan).</p>
<h4>Batas Cakupan</h4><p>Subbab ini membahas satu part homogen; pusat massa rakitan multi-material dibahas pada Buku 22.</p>
<h4>Keterkaitan</h4><p>Data massa dan pusat massa digunakan bersama momen inersia pada Subbab C dan studi kasus Bab 18.</p>
<h4>Kesalahan umum</h4><p>Koordinat Center of Mass dapat keliru dibaca jika sumbu CSYS aktif diabaikan, misalnya arah atas dianggap sumbu Y padahal gambar memakai Z. Pilih CSYS yang tepat di Mass Properties.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); Autodesk (2023)</p>
</details>

<details>
<summary><h3>C. Momen Inersia Utama dan Verifikasi Silang dengan Hitungan Tangan</h3></summary>
<p><strong>Catatan:</strong> Pembacaan Principal Moments of Inertia di CAD dan verifikasi analitik untuk komponen putar sederhana.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membaca momen inersia massa terhadap sumbu utama pusat massa pada Mass Properties dan memverifikasinya untuk geometri silindris sederhana.</p>
<h4>Poin bahasan</h4><p>Momen inersia massa terhadap pusat massa (I_xx, I_yy, I_zz dalam kg·m² atau g·mm²); Principal Axes; silinder pejal I_z = 0,5 × m × R² dan berongga I_z = 0,5 × m × (R_out² + R_in²).</p>
<h4>Definisi &amp; notasi</h4><p>Momen inersia massa I terhadap sumbu putar mengukur ketahanan terhadap percepatan sudut (I = ∫ r² dm). Untuk silinder pejal bermassa m dan berjari-jari R pada sumbu putar: I = (1/2) × m × R².</p>
<h4>Rumus &amp; prosedur</h4><p>Verifikasi momen inersia: 1) baca Principal Moments of Inertia (Px, Py, Pz) di Mass Properties; 2) konversi g·mm² ke kg·m² dengan membagi 10⁹ (1 kg = 1.000 g dan 1 m² = 10⁶ mm²); 3) hitung pendekatan manual dari massa dan jari-jari efektif; 4) cocokkan orde besaran hasil CAD dan hitungan tangan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Roda gila baja pejal berdiameter D = 200 mm (R = 0,10 m) dan tebal 30 mm memiliki volume V = π × 10² × 3 = 942,48 cm³ dan massa m = 942,48 × 7,85 = 7.398,45 g = 7,40 kg. Momen inersia pada sumbu putar: I_z = 0,5 × 7,40 × (0,10)² = 0,0370 kg·m² (= 3,70 × 10⁷ g·mm²). Latihan: Hitung momen inersia aksial cincin silinder bermassa 4,0 kg, dengan jari-jari luar R_out = 0,08 m dan dalam R_in = 0,05 m (jawab: I = 0,5 × 4,0 × (0,08² + 0,05²) = 2,0 × (0,0064 + 0,0025) = 0,0178 kg·m²).</p>
<h4>Batas Cakupan</h4><p>Tidak membahas dinamika rotasi mesin atau getaran torsi poros, yang dibahas pada buku dinamika mesin dan CAE Buku 23.</p>
<h4>Keterkaitan</h4><p>Verifikasi momen inersia menutup aspek kuantitatif massa sebelum pemeriksaan topologi pada Subbab D.</p>
<h4>Kesalahan umum</h4><p>Jangan tertukar antara momen inersia luas penampang (Area Moment of Inertia, mm⁴ untuk lenturan balok) dan momen inersia massa (Mass Moment of Inertia, kg·m² untuk rotasi). Periksa satuan keluaran.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026)</p>
</details>

<details>
<summary><h3>D. Pemeriksaan Geometri: Wajah Terbuka, Tepi Pendek, dan Self-Intersection</h3></summary>
<p><strong>Catatan:</strong> Check Geometry untuk mengaudit topologi B-rep sebelum file dirilis atau diekspor.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menjalankan Check Geometry untuk mendeteksi wajah terbuka, tepi mikro pendek, dan kesalahan kelengkungan sebelum ekspor.</p>
<h4>Poin bahasan</h4><p>Check Geometry / Geometry Check; deteksi Invalid Faces, Invalid Edges, Open Edges, Short Edges (&lt; 0,01 mm), Self-Intersecting Faces, dan jari-jari kelengkungan minimum.</p>
<h4>Definisi &amp; notasi</h4><p>Check Geometry memvalidasi keutuhan wajah, tepi, dan simpul bodi padat terhadap toleransi geometris kernel B-rep perangkat lunak.</p>
<h4>Rumus &amp; prosedur</h4><p>Audit geometri: 1) jalankan Check Geometry pada semua bodi padat aktif; 2) centang Invalid Entities, Short Edges, dan Minimum Radius of Curvature; 3) jika ada tepi pendek atau wajah rusak, sering di sekitar Fillet atau Loft kompleks, gulung Rollback Bar ke fitur penyebab dan perbaiki sketsa atau urutan Fillet; 4) ulangi hingga 0 Invalid Entities.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Setelah Loft dan Shell pada tutup bodi, Check Geometry melaporkan 2 tepi pendek (Short Edge) sepanjang 0,002 mm di sudut sambungan, yang dapat menggagalkan meshing CAE Buku 23. Perbaikan sinkronisasi konektor Loft menghilangkan kedua tepi mikro. Latihan: Mengapa model padat yang tampak utuh tetap harus lolos Check Geometry sebelum diekspor ke STEP atau simulasi CAE? (jawab: kesalahan mikro B-rep seperti wajah berpotongan diri atau tepi nol sering tak terlihat, tetapi dapat menggagalkan pembuatan mesh dan pemesinan CAM).</p>
<h4>Batas Cakupan</h4><p>Subbab ini membahas pemeriksaan satu part; interferensi antar-part dalam rakitan dibahas pada Buku 22.</p>
<h4>Keterkaitan</h4><p>Hasil Check Geometry yang bersih menjadi syarat pembuatan gambar kerja (Bab 15) dan ekspor data (Bab 16).</p>
<h4>Kesalahan umum</h4><p>Jangan abaikan peringatan Check Geometry hanya karena model tampak normal saat diputar. Jadikan pemeriksaan ini langkah wajib sebelum rilis part.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); FreeCAD Documentation (2025)</p>
</details>

<details>
<summary><h3>E. Penggunaan Alat Ukur Jarak Minimum, Sudut, dan Ketebalan Dinding</h3></summary>
<p><strong>Catatan:</strong> Measure dan Section View untuk memverifikasi dimensi akhir serta ruang bebas fitur dalam part.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengukur jarak pusat-ke-pusat, jarak minimum antar-tepi lengkung, sudut antar-wajah miring, dan bagian dalam part dengan Section View.</p>
<h4>Poin bahasan</h4><p>Measure: jarak normal, jarak minimum, proyeksi sumbu XYZ, diameter/radius busur, dan sudut antar-wajah; Section View untuk memeriksa kedalaman lubang buntu dan jarak bebas internal.</p>
<h4>Definisi &amp; notasi</h4><p>Measure Tool adalah alat inspeksi non-destruktif 3D yang menampilkan jarak Euclidean terpendek d_min dan komponennya (ΔX, ΔY, ΔZ) antara dua entitas.</p>
<h4>Rumus &amp; prosedur</h4><p>Inspeksi ukuran akhir: 1) aktifkan Measure dan pilih dua lubang atau wajah untuk memverifikasi jarak pusat serta jarak tepi minimum (Minimum Distance); 2) aktifkan Section View pada bidang tengah untuk melihat lubang ulir, alur o-ring, dan dinding tipis; 3) ukur sisa material di antara lubang silang yang tak terlihat dari luar.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Blok hidrolik memiliki lubang masuk vertikal D = 12 mm dan keluar horizontal D = 10 mm yang tak boleh bertemu langsung di bagian tertentu, tetapi harus terhubung melalui saluran tengah. Section View dan Measure (Minimum Distance) menunjukkan dinding pemisah 4,25 mm, memenuhi syarat aman minimal 3,0 mm. Latihan: Apa beda 'Center-to-Center' dan 'Minimum Distance' untuk dua lubang silinder sejajar berdiameter 10 mm dengan jarak sumbu 25 mm? (jawab: Center-to-Center = 25 mm, sedangkan Minimum Distance adalah ketebalan dinding antar-bibir lubang, yaitu 25 - 5 - 5 = 15 mm).</p>
<h4>Batas Cakupan</h4><p>Subbab ini membahas fitur dalam satu part; jarak bebas gerak komponen rakitan dibahas pada Buku 22.</p>
<h4>Keterkaitan</h4><p>Inspeksi ini melengkapi verifikasi ketebalan dinding Bab 7 dan mendahului pemanggilan dimensi ke gambar 2D pada Bab 15.</p>
<h4>Kesalahan umum</h4><p>Measure dapat menunjukkan jarak miring 3D, bukan horizontal, jika dua titik berada pada ketinggian berbeda. Periksa komponen ΔX, ΔY, dan ΔZ pada jendela Measure.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); Autodesk (2023)</p>
</details>

</details>
<details>
<summary><h2>Bab 15: Pembuatan Drawing 2D Dasar dan Tampak Asosiatif dari Model 3D</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas transisi model 3D parametrik ke lembar gambar kerja 2D asosiatif untuk satu komponen (part drawing), mencakup tampak proyeksi, potongan, detail, dimensi model, dan ekspor PDF.</p>
<details>
<summary><h3>A. Proyeksi Otomatis Tampak Utama, Proyeksi Tambahan, dan Isometrik dari Model 3D</h3></summary>
<p><strong>Catatan:</strong> Penurunan otomatis tampak 2D standar (depan, atas, samping, isometrik) dari model 3D sesuai standar proyeksi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memilih standar proyeksi (First Angle / Proyeksi Eropa atau Third Angle / Proyeksi Amerika) pada properti lembar, lalu menempatkan tampak utama dan proyeksi ortogonal dari model 3D.</p>
<h4>Poin bahasan</h4><p>Pemilihan proyeksi (First Angle ISO atau Third Angle ANSI) pada Sheet Properties; penempatan Tampak Depan (Front View) dan tampak proyeksi otomatis (Projected Views); garis tersembunyi (Hidden Lines Visible atau Removed) dan Isometrik (Shaded).</p>
<h4>Definisi &amp; notasi</h4><p>Tampak asosiatif ialah proyeksi 2D yang terhubung langsung ke model 3D, sehingga perubahan geometri otomatis memperbarui garis tampak 2D.</p>
<h4>Rumus &amp; prosedur</h4><p>Penempatan tampak: 1) buat Drawing baru dari template standar, misalnya A4/A3 lanskap; 2) periksa Sheet Properties dan pastikan metode proyeksi sesuai standar proyek, misalnya First Angle untuk ISO/Indonesia; 3) tempatkan Tampak Depan (Base View) dengan orientasi informatif dan skala tepat; 4) tarik kursor ke kanan/bawah untuk tampak proyeksi, atau diagonal untuk isometrik.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Braket berukuran 120 mm × 80 mm × 60 mm ditempatkan pada lembar A3 lanskap (420 mm × 297 mm), dengan 3 tampak ortogonal berskala 1:1 dan 1 tampak isometrik berbayang berskala 1:2 di pojok kanan atas. Hidden Lines Removed menjaga isometrik tetap bersih. Latihan: Pada First Angle (Eropa), di sisi mana Tampak Samping Kiri berada dari Tampak Depan? (jawab: di sebelah kanan Tampak Depan).</p>
<h4>Batas Cakupan</h4><p>Subbab ini membahas tampak part tunggal dari model 3D. Drafting 2D manual tanpa model 3D dibahas di Buku 20, sedangkan gambar rakitan dan balon item BOM dibahas di Buku 22.</p>
<h4>Keterkaitan</h4><p>Tampak ortogonal menjadi dasar penambahan potongan dan detail pada Subbab B dan C.</p>
<h4>Kesalahan umum</h4><p>Kesalahan yang sering terjadi ialah membuat proyeksi tanpa memeriksa First Angle atau Third Angle pada properti lembar, sehingga posisi tampak atas dan samping terbalik terhadap simbol di kop gambar. Selalu verifikasi Sheet Properties.</p>
<p><strong>Sumber:</strong> ISO 128-20 (1996); ISO 5457 (1999); Schilling &amp; Shih (2026)</p>
</details>

<details>
<summary><h3>B. Pembuatan Tampak Potongan Penuh, Setengah, dan Lokal Asosiatif</h3></summary>
<p><strong>Catatan:</strong> Pembuatan Section View dan Broken-out Section dari tampak 2D model 3D untuk memperlihatkan fitur internal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membuat garis potong pada tampak induk guna membentuk Full Section, Half Section, Offset Section, dan Broken-out Section asosiatif.</p>
<h4>Poin bahasan</h4><p>Garis bidang potong (Cutting Plane Line) dan panah arah pandang; Full Section untuk membelah penuh; Offset Section untuk melewati lubang tak segaris; Broken-out Section dengan profil spline tertutup dan kedalaman potong untuk menampilkan alur atau lubang buta lokal.</p>
<h4>Definisi &amp; notasi</h4><p>Section View asosiatif memotong model 3D secara virtual mengikuti garis potong pada tampak induk, lalu mengarsir (crosshatch) area penampang padat sesuai standar material.</p>
<h4>Rumus &amp; prosedur</h4><p>Pembuatan Section View: 1) aktifkan perintah dan pilih tampak induk; 2) gambar garis potong lurus melalui sumbu lubang, atau garis bertingkat (Offset Section) untuk melewati beberapa fitur; 3) arahkan kursor untuk menempatkan tampak potongan dan periksa panahnya; 4) gunakan Broken-out Section dengan kedalaman hingga sumbu tengah untuk fitur kecil tersembunyi di tengah poros, seperti kedalaman alur pasak atau lubang bor.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Rumah bantalan berflens memiliki 1 lubang pusat bertingkat, 1 alur circlip di dalam, dan lubang pelumasan miring yang tidak segaris dengan lubang baut flens. Offset Section melalui pusat lubang baut, poros, dan lubang pelumasan menampilkan seluruh kedalaman fitur internal dalam satu tampak. Latihan: Potongan apa yang paling ringkas untuk memperlihatkan kedalaman lubang baut buta di sudut pelat panjang tanpa tampak potongan penuh baru? (jawab: Broken-out Section / potongan lokal).</p>
<h4>Batas Cakupan</h4><p>Subbab ini membahas potongan part tunggal. Aturan arsiran multi-komponen pada potongan rakitan dibahas di Buku 22.</p>
<h4>Keterkaitan</h4><p>Tampak potongan berpadu dengan tampak detail pada Subbab C untuk memperjelas fitur presisi.</p>
<h4>Kesalahan umum</h4><p>Kesalahan yang sering terjadi ialah membuat garis potong Offset Section sejajar atau berbelok tanpa melewati pusat fitur simetris, sehingga diameter lubang tampak mengecil. Ikat garis potong tepat ke titik pusat atau garis sumbu.</p>
<p><strong>Sumber:</strong> ISO 128-50 (2001); Schilling &amp; Shih (2026)</p>
</details>

<details>
<summary><h3>C. Tampak Detail Berskala untuk Fitur Kecil dan Alur Presisi</h3></summary>
<p><strong>Catatan:</strong> Detail View dengan skala lebih besar untuk memperlihatkan fitur kecil, seperti alur circlip, chamfer mikro, atau ulir.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membuat lingkaran batas Detail View pada tampak induk dan menetapkan skala pembesaran serta label huruf.</p>
<h4>Poin bahasan</h4><p>Lingkaran atau profil batas detail (Detail Circle) pada tampak induk; skala pembesaran, misalnya 2:1 atau 5:1; label otomatis (DETAIL A, SKALA 5:1); dimensi presisi pada tampak detail.</p>
<h4>Definisi &amp; notasi</h4><p>Detail View ialah pembesaran lokal area terbatas pada tampak induk dengan skala m:1 (m &gt; 1), agar fitur berukuran milimeter terbaca saat diberi dimensi.</p>
<h4>Rumus &amp; prosedur</h4><p>Pembuatan Detail View: 1) aktifkan perintah dan gambar lingkaran di sekitar fitur kecil, misalnya alur cincin pengunci selebar 1,6 mm pada poros Ø30 mm; 2) tempatkan hasil pembesaran di area kosong lembar; 3) tetapkan skala standar (2:1, 5:1, atau 10:1); 4) beri dimensi lebar, kedalaman, dan radius pojok alur.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada tampak induk berskala 1:1, alur circlip selebar 1,6 mm dan sedalam 0,7 mm terlalu sempit untuk angka dimensi dan panah. Detail View A berskala 5:1 memperbesarnya di kertas menjadi lebar 8,0 mm dan dalam 3,5 mm, sehingga toleransi dan radius pojok R0,2 mm terbaca jelas. Latihan: Fitur sepanjang 4 mm pada model 3D memiliki tampak induk berskala 1:2. Berapa panjangnya di kertas pada Detail View berskala 5:1? (jawab: 4 mm × 5 = 20 mm di kertas, karena skala Detail View selalu mengacu ke ukuran model 1:1).</p>
<h4>Batas Cakupan</h4><p>Subbab ini membahas detail part. Standar simbol huruf detail dan aturan garis gambar 2D selengkapnya mengacu pada Buku 20.</p>
<h4>Keterkaitan</h4><p>Detail View menjadi tempat ideal untuk dimensi presisi pada Subbab D.</p>
<h4>Kesalahan umum</h4><p>Kesalahan yang sering terjadi ialah memakai skala non-standar seperti 3,7:1 agar pas di sisa ruang kertas. Pilih skala standar: 2:1, 5:1, atau 10:1.</p>
<p><strong>Sumber:</strong> ISO 5457 (1999); Schilling &amp; Shih (2026)</p>
</details>

<details>
<summary><h3>D. Pemanggilan Dimensi Model (Model Items) versus Dimensi Anotasi Gambar</h3></summary>
<p><strong>Catatan:</strong> Dimensi penggerak dari model 3D (Model Items) dengan dimensi acuan baru pada gambar 2D.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memanggil dimensi model dan Hole Callout secara selektif serta mengetahui kapan dimensi referensi gambar lebih rapi digunakan.</p>
<h4>Poin bahasan</h4><p>Model Items mengambil driving dimensions dan toleransi dari sketsa/fitur 3D; Hole Callout otomatis untuk lubang Hole Wizard; Reference/Annotation Dimensions pada gambar untuk dimensi gabungan atau jarak antarfitur yang tidak ada di sketsa.</p>
<h4>Definisi &amp; notasi</h4><p>Model Items ialah dimensi penggerak dari fitur 3D secara dua arah, sehingga perubahan nilai di gambar 2D mengubah model 3D. Annotation Dimension ialah dimensi satu arah (driven) yang hanya membaca ukuran proyeksi pada lembar 2D.</p>
<h4>Rumus &amp; prosedur</h4><p>Pemberian dimensi dari model 3D: 1) untuk lubang Hole Wizard, gunakan Hole Callout agar deskripsi diameter, counterbore, dan kedalaman tampil lengkap sesuai standar; 2) panggil Model Items untuk fitur utama yang perlu dikendalikan dua arah, atau tambahkan Reference Dimensions secara rapi pada tampak proyeksi; 3) atur jarak antargaris dimensi agar tidak bertumpuk.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Lubang Counterbore M8 dari Hole Wizard menghasilkan teks otomatis 'Ø9,0 THRU ALL / ⌴ Ø15,0 ↧ 8,6' saat diklik dengan Hole Callout, termasuk jumlah instansi '4×' jika berasal dari Circular Pattern. Latihan: Apa bahaya memanggil seluruh dimensi sketsa 3D sekaligus melalui Model Items tanpa seleksi? (jawab: puluhan dimensi konstruksi dan dimensi tumpang tindih membanjiri satu tampak, membuat gambar berantakan dan sulit dibaca).</p>
<h4>Batas Cakupan</h4><p>Subbab ini membahas mekanisme pemanggilan dimensi dari model 3D. Kaidah penempatan dimensi, simbol GD&amp;T, dan kekasaran permukaan 2D dibahas di Buku 20.</p>
<h4>Keterkaitan</h4><p>Ketahanan dimensi asosiatif saat model 3D direvisi dibahas pada Subbab E.</p>
<h4>Kesalahan umum</h4><p>Kesalahan yang sering terjadi ialah mengetik ulang angka sebagai teks statis (override text), bukan memperbarui dimensi model 3D. Hindari menimpa teks angka dimensi.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); ISO 128-20 (1996)</p>
</details>

<details>
<summary><h3>E. Pembaruan Otomatis Gambar 2D saat Parameter Model 3D Direvisi</h3></summary>
<p><strong>Catatan:</strong> Alur asosiatif saat model 3D direvisi dan cara menangani dimensi atau balon yang kehilangan tepi referensi di gambar 2D.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memperbarui gambar 2D setelah model 3D diedit dan menyambungkan kembali (re-attach) dimensi yang terputus akibat revisi topologi.</p>
<h4>Poin bahasan</h4><p>Sinkronisasi satu arah/dua arah antara berkas part dan drawing; deteksi dimensi peringatan (dangling dimension) setelah fitur model diubah; penyambungan kembali titik ujung dimensi ke tepi baru.</p>
<h4>Definisi &amp; notasi</h4><p>Asosiatif dua arah berarti berkas Drawing tertaut langsung ke berkas Part. Saat Part disimpan ulang dengan ukuran baru, Drawing meregenerasi geometri tampak dan memperbarui nilai dimensi.</p>
<h4>Rumus &amp; prosedur</h4><p>Pembaruan setelah revisi 3D: 1) ubah parameter model 3D dan simpan berkas Part; 2) buka Drawing terkait atau segarkan tampilan; 3) periksa semua tampak dan nilai dimensi baru, termasuk potensi tabrakan setelah tampak membesar; 4) jika dimensi berubah cokelat/kuning (dangling) karena tepi 3D berganti, seret titik ujungnya ke tepi baru.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Diameter flens diubah dari 120 mm menjadi 150 mm. Saat Drawing dibuka, lingkaran tampak depan otomatis membesar ke 150 mm, dimensi menjadi Ø150, dan garis potongan menyesuaikan. Geser sedikit teks dimensi Ø150 agar tidak menyentuh garis benda. Latihan: Mengapa memindahkan atau mengganti nama berkas Part lewat Windows Explorer merusak pembaruan otomatis Drawing? (jawab: Drawing menyimpan jalur tautan ke nama dan lokasi berkas Part).</p>
<h4>Batas Cakupan</h4><p>Tidak membahas manajemen revisi di sistem PDM atau skema penomoran revisi dokumen, yang dibahas di Buku 24.</p>
<h4>Keterkaitan</h4><p>Pembaruan asosiatif gambar 2D dipraktikkan pada studi kasus Bab 18 Subbab D.</p>
<h4>Kesalahan umum</h4><p>Kesalahan yang sering terjadi ialah mengekspor PDF produksi tanpa memeriksa tata letak dimensi setelah revisi model 3D. Periksa setiap lembar Drawing setelah revisi.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); Autodesk (2023)</p>
</details>

<details>
<summary><h3>F. Pengaturan Kop Gambar, Skala Lembar, dan Ekspor PDF Gambar Part</h3></summary>
<p><strong>Catatan:</strong> Penautan properti model 3D ke kop gambar (Title Block), pengaturan skala lembar, dan penerbitan PDF siap periksa.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menautkan metadata Part (PartNo, Material, Massa, Skala) ke Title Block dan mengekspor gambar sebagai PDF vektor berskala tepat.</p>
<h4>Poin bahasan</h4><p>Penautan otomatis field Title Block ke properti model 3D ($PRPSHEET); pengaturan Sheet Scale terhadap skala tampak utama; ekspor PDF vektor beresolusi tinggi dan pemeriksaan bobot garis.</p>
<h4>Definisi &amp; notasi</h4><p>Title Block Linking mengisi otomatis kolom kop gambar, seperti nama part, nomor gambar, material, massa, dan skala lembar, dari properti kustom model 3D tertaut.</p>
<h4>Rumus &amp; prosedur</h4><p>Finalisasi dan ekspor PDF: 1) periksa Title Block, pastikan PartNo, Material, Massa, Proyeksi, dan Skala Lembar terisi akurat; 2) periksa margin kertas dan ketebalan garis benda dibanding garis dimensi; 3) ekspor ke PDF pada skala 100% (tanpa Shrink to Fit) dan resolusi vektor minimal 600 dpi; 4) buka PDF untuk verifikasi akhir.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Lembar A4 (297 mm × 210 mm) memuat part berbahan AISI 1045 bermassa 1,96 kg. Title Block menampilkan otomatis 'Material: AISI 1045', 'Massa: 1,96 kg', dan 'Skala: 1:2'. PDF diekspor dengan Vector Output 600 dpi, sehingga garis benda 0,5 mm dan garis dimensi 0,25 mm tetap tajam saat diperbesar 400%. Latihan: Mengapa 'Fit to Page' harus dimatikan saat gambar teknik perlu diukur skalanya di kertas? (jawab: Fit to Page mengecilkan gambar sekitar 3%–5% mengikuti margin printer, sehingga skala 1:1 atau 1:2 meleset).</p>
<h4>Batas Cakupan</h4><p>Subbab ini membahas ekspor PDF gambar part 3D. Pengaturan plot style CTB/STB lanjutan dan batch publish 2D dibahas di Buku 20.</p>
<h4>Keterkaitan</h4><p>Ekspor PDF menutup dokumentasi desain komponen sebelum ekspor data 3D ke perangkat lunak lain pada Bab 16.</p>
<h4>Kesalahan umum</h4><p>Kesalahan yang sering terjadi ialah mengetik berat dan material secara manual di kop gambar, sehingga material tetap tertulis baja setelah model 3D diubah menjadi aluminium. Tautkan field kop gambar ke properti model.</p>
<p><strong>Sumber:</strong> ISO 7200 (2004); ISO 5457 (1999); Schilling &amp; Shih (2026)</p>
</details>

</details>
<details>
<summary><h2>Bab 16: Pertukaran Data 3D: Ekspor STEP AP242, IGES, STL, dan Parasolid</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas standar pertukaran model 3D lintas CAD, CAM, dan pencetakan 3D, termasuk impor geometri eksternal dan penyembuhan B-rep.</p>
<details>
<summary><h3>A. Perbedaan Format Netral B-rep (STEP AP242, IGES, Parasolid) dan Mesh (STL/3MF)</h3></summary>
<p><strong>Catatan:</strong> Subbab ini mengelompokkan format pertukaran 3D berdasarkan representasi geometri: B-rep presisi atau faset segitiga mesh.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memilih format ekspor 3D sesuai kebutuhan hilir, seperti CAD/CAM, perakitan lintas vendor, atau pencetakan 3D.</p>
<h4>Poin bahasan</h4><p>Format B-rep presisi: STEP AP203/AP214/AP242 (.stp/.step), Parasolid (.x_t/.x_b), IGES (.igs/.iges); mesh faset segitiga: STL (.stl) dan 3MF (.3mf); keterbatasan STL untuk pemesinan presisi CAD/CAM dan penyuntingan fitur.</p>
<h4>Definisi &amp; notasi</h4><p>B-rep menyimpan persamaan matematis eksak permukaan, seperti silinder, NURBS, dan bidang datar, sehingga kelengkungan sejati terjaga. Mesh STL mengaproksimasi permukaan dengan ribuan segitiga datar (facets), tanpa informasi jari-jari lingkaran sejati.</p>
<h4>Rumus &amp; prosedur</h4><p>Pemilihan format: 1) untuk CAD lain, pemasok CNC, atau simulasi CAE, pilih STEP AP242, atau Parasolid jika kedua sistem memakai kernel Parasolid; 2) hindari IGES untuk bodi padat karena hanya menjamin permukaan terpisah yang sering terbuka saat diimpor; 3) untuk pencetakan 3D (FDM/SLA/SLS), pilih 3MF atau STL.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Lubang bor presisi berdiameter 20,00 mm yang diekspor ke STEP tetap berupa silinder eksak berjari-jari 10,00 mm. Pada STL kasar, lubang menjadi poligon 32 sisi dengan diameter efektif sedikit mengecil di tengah sisi datar. Latihan: Format netral apa yang direkomendasikan untuk mengirim part ke bengkel CNC dengan CAD berbeda? (jawab: STEP AP242 atau STEP AP214).</p>
<h4>Batas Cakupan</h4><p>Subbab ini membahas ekspor geometri part; struktur paket berkas rakitan dan BOM antar-perusahaan dibahas pada Buku 22.</p>
<h4>Keterkaitan</h4><p>Pemilihan format menjadi dasar pengaturan ekspor STEP AP242 dan STL pada Subbab B dan C.</p>
<h4>Kesalahan umum</h4><p>Mengirim STL kepada vendor cetakan injeksi atau mesin bubut CNC, sehingga radius dan sumbu lubang tak dapat diukur presisi. Untuk manufaktur subtraktif/CAD, selalu kirim STEP.</p>
<p><strong>Sumber:</strong> ISO 10303-242 (2022); Schilling &amp; Shih (2026)</p>
</details>

<details>
<summary><h3>B. Pengaturan Ekspor STEP AP242 untuk Mempertahankan Geometri Presisi dan MBD Dasar</h3></summary>
<p><strong>Catatan:</strong> Ekspor STEP AP242 (ISO 10303-242) untuk menjaga bodi padat, warna, properti, dan anotasi 3D dasar (PMI/MBD).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengatur ekspor STEP AP242, termasuk koordinat, unit, dan penyertaan informasi manufaktur produk (PMI) dasar.</p>
<h4>Poin bahasan</h4><p>ISO 10303-242 (Managed Model-Based 3D Engineering); opsi Solid/Surface atau Wireframe; penyertaan warna wajah dan PMI (dimensi serta toleransi 3D dasar); pemilihan sistem koordinat keluaran.</p>
<h4>Definisi &amp; notasi</h4><p>STEP AP242 adalah standar internasional ISO 10303 terkini yang menggabungkan kemampuan AP203 dan AP214, serta mendukung B-rep presisi, tessellation, dan semantic/graphical PMI (Product and Manufacturing Information).</p>
<h4>Rumus &amp; prosedur</h4><p>Ekspor STEP AP242: 1) pastikan model lolos Check Geometry (0 wajah terbuka); 2) pilih Save As / Export STEP AP242 (.step/.stp); 3) aktifkan Solid Bodies dan warna wajah jika menandai toleransi khusus; 4) pilih koordinat acuan (Origin atau CSYS ekspor); 5) buka kembali berkas agar bodi terbaca sebagai Solid Body utuh.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Rumah katup diekspor dalam STEP AP242 dengan wajah biru untuk permukaan suaian H7 dan PMI dasar. Pada perangkat lunak penerima yang mendukung AP242, bodi padat, warna, dan anotasi tetap terbaca. Latihan: Apa verifikasi wajib setelah ekspor STEP sebelum berkas dikirim? (jawab: buka kembali berkas STEP di sesi CAD agar jumlah Solid Bodies sama dan tidak berubah menjadi Surface Bodies).</p>
<h4>Batas Cakupan</h4><p>Tidak membahas implementasi penuh infrastruktur Model-Based Enterprise (MBE) pada sistem PLM.</p>
<h4>Keterkaitan</h4><p>Ekspor STEP AP242 memakai CSYS tambahan yang dipelajari pada Bab 6 Subbab D.</p>
<h4>Kesalahan umum</h4><p>Memilih versi STEP tanpa memastikan opsi Solid, bukan hanya Surface atau Wireframe, tercentang, sehingga penerima memperoleh model berongga tanpa massa. Selalu uji buka berkas hasil ekspor.</p>
<p><strong>Sumber:</strong> ISO 10303-242 (2022); ISO 10303-242 (2025)</p>
</details>

<details>
<summary><h3>C. Pengaturan Resolusi Chord Height dan Angle Tolerance pada Ekspor STL untuk Pencetakan 3D</h3></summary>
<p><strong>Catatan:</strong> Pengendalian faset segitiga pada ekspor STL/3MF melalui Chord Height (Deviation) dan Angle Tolerance.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menghitung dan mengatur Chord Height serta Angle Tolerance agar permukaan lengkung cetak 3D halus tanpa berkas terlalu besar.</p>
<h4>Poin bahasan</h4><p>Chord Height / Chordal Deviation, yaitu jarak maksimum antara permukaan asli dan sisi datar segitiga; Angle Tolerance, yaitu sudut maksimum dua segitiga bersebelahan; keseimbangan kehalusan dan ukuran berkas; satuan mm pada ekspor STL.</p>
<h4>Definisi &amp; notasi</h4><p>Chord Height (deviasi tali busur) adalah penyimpangan maksimum δ antara busur berjari-jari R dan segmen garis poligon dengan sudut pusat α: δ = R × (1 - cos(α/2)).</p>
<h4>Rumus &amp; prosedur</h4><p>Pengaturan ekspor STL: 1) pilih Binary, bukan ASCII, agar berkas 5× lebih kecil; 2) setel unit ke Millimeters; 3) sesuaikan Chord Height/Deviation dengan resolusi printer, umumnya 0,01 mm hingga 0,05 mm untuk komponen mekanikal presisi; 4) atur Angle Tolerance 5° hingga 10°; 5) periksa kerapatan mesh di lubang dan fillet kecil.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Lubang berdiameter 20 mm (R = 10 mm) diekspor dengan Angle Tolerance 10° (sekitar 36 sisi). Penyimpangan tali busur δ = 10 × (1 - cos(5°)) = 10 × (1 - 0,99619) = 0,038 mm. Pada printer SLA beresolusi 0,025 mm, penyimpangan 0,038 mm tampak berfaset. Angle Tolerance 5° dan Chord Height 0,01 mm menurunkan δ menjadi 0,0095 mm, sehingga lingkaran tercetak mulus. Latihan: Mengapa STL Binary hampir selalu dipilih daripada ASCII? (jawab: Binary menyimpan koordinat dalam format biner padat, sehingga berkas lebih kecil dan lebih cepat dibaca slicer 3D).</p>
<h4>Batas Cakupan</h4><p>Tidak membahas parameter slicer, seperti infill, support, suhu nozzle, atau layer height.</p>
<h4>Keterkaitan</h4><p>Pemahaman parameter mesh STL juga berguna untuk membandingkan tampilan model padat pada Bab 14.</p>
<h4>Kesalahan umum</h4><p>Mengekspor STL dalam satuan bawaan sentimeter atau inci, sementara slicer membacanya sebagai milimeter, sehingga model 10 kali lebih kecil atau 25,4 kali lebih besar. Periksa satuan pada opsi ekspor.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); Autodesk (2023)</p>
</details>

<details>
<summary><h3>D. Impor Berkas STEP dari Pemasok dan Penyembuhan Geometri (Geometry Healing)</h3></summary>
<p><strong>Catatan:</strong> Impor STEP/IGES eksternal dan perbaikan permukaan terbuka menjadi bodi padat utuh.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memakai Import Diagnostics untuk menyembuhkan celah wajah (gap) dan wajah rusak pada STEP/IGES eksternal.</p>
<h4>Poin bahasan</h4><p>Opsi impor (Automatic Sewing/Knitting menjadi Solid Body); identifikasi Faulty Faces dan Gaps antar-permukaan melalui Import Diagnostics; perintah Heal Faces dan Stitch/Knit Surfaces.</p>
<h4>Definisi &amp; notasi</h4><p>Geometry Healing menjahit celah mikro antar-permukaan terbuka (Open Edges) dan memperbaiki kurva batas wajah yang melampaui toleransi, agar berkas impor kembali menjadi Solid Body B-rep tertutup.</p>
<h4>Rumus &amp; prosedur</h4><p>Impor dan penyembuhan STEP/IGES: 1) buka berkas dengan opsi 'Try forming solid(s)' aktif; 2) jika feature tree menampilkan Surface Bodies, bukan Solid Bodies, jalankan Import Diagnostics; 3) pilih 'Attempt to Heal All' untuk menutup celah di bawah toleransi impor; 4) jika wajah masih rusak, hapus wajah tersebut, tutup dengan Patch/Fill Surface, lalu Knit/Stitch menjadi Solid.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Berkas IGES katup pemasok terimpor sebagai 48 permukaan terpisah dengan 3 celah tepi selebar 0,04 mm. Stitch/Import Diagnostics dengan toleransi jahit 0,05 mm menggabungkan semuanya menjadi 1 Solid Body utuh bervolume 312,5 cm³, siap diukur massanya atau dipotong lubang tambahan. Latihan: Apa akibat komponen impor berstatus Surface Body terbuka langsung dimasukkan ke rakitan atau simulasi? (jawab: komponen tidak memiliki volume/massa sah, tampak tembus pandang pada Section View, dan gagal diproses sebagian besar alat simulasi padat).</p>
<h4>Batas Cakupan</h4><p>Tidak membahas penyederhanaan ribuan komponen rakitan pemasok, yang dibahas di Buku 22.</p>
<h4>Keterkaitan</h4><p>Bodi yang disembuhkan dapat dikenali fiturnya melalui Feature Recognition pada Subbab E.</p>
<h4>Kesalahan umum</h4><p>Langsung menambahkan fitur potong pada berkas impor yang masih memiliki wajah rusak, sehingga error bertambah. Jalankan Import Diagnostics segera setelah impor.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); ISO 10303-242 (2022)</p>
</details>

<details>
<summary><h3>E. Pengenalan Fitur (Feature Recognition) pada Model Impor Tanpa Riwayat</h3></summary>
<p><strong>Catatan:</strong> Pemulihan riwayat parametrik model B-rep impor (dumb solid) dengan Feature Recognition dan Direct Editing.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengenali fitur standar, seperti lubang, extrude, fillet, dan chamfer, dari STEP impor menjadi fitur parametrik yang ukurannya dapat disunting.</p>
<h4>Poin bahasan</h4><p>Sifat 'dumb solid' STEP impor; pengenalan otomatis dan interaktif (FeatureWorks / Feature Recognition); urutan terbalik, mengenali Fillet dan lubang sebelum blok utama; kombinasi Direct Editing (Move Face / Delete Face).</p>
<h4>Definisi &amp; notasi</h4><p>Feature Recognition menganalisis topologi B-rep bodi impor tanpa riwayat untuk merekonstruksi pohon fitur parametrik, seperti sketsa, Extrude, Revolve, Hole, dan Fillet.</p>
<h4>Rumus &amp; prosedur</h4><p>Feature Recognition: 1) pastikan bodi impor berstatus Solid Body bersih dan lolos Import Diagnostics; 2) aktifkan mode interaktif, yang sering lebih akurat daripada Automatic pada model kompleks; 3) kenali fitur dari luar ke dalam, mulai dari Fillet dan Chamfer, lalu Hole dan Pattern, kemudian Extrude atau Revolve; 4) untuk mengubah diameter satu lubang, pertimbangkan Direct Editing (Delete Face / Move Face) agar lebih cepat.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Diameter lubang baut pada flens STEP impor perlu diubah dari Ø11 mm menjadi Ø13,5 mm, dan fillet leher dari R3 mm menjadi R5 mm. Mengenali Fillet R3 dan Circular Pattern lubang lebih dulu memungkinkan penyuntingan parameter langsung di feature tree hasil rekonstruksi. Latihan: Mengapa Fillet dan lubang dikenali serta dilepas sebelum blok dasar Extrude? (jawab: pengenalan bekerja mundur secara kronologis; tepi blok dasar yang mulus hanya dapat direkonstruksi setelah pembulatan dan lubang di atasnya dilepas).</p>
<h4>Batas Cakupan</h4><p>Subbab ini membahas rekonstruksi fitur part mekanikal dasar; pemindaian awan titik 3D (reverse engineering mesh scan) di luar cakupan buku ini.</p>
<h4>Keterkaitan</h4><p>Feature Recognition dan Direct Editing melengkapi diagnosis dan perbaikan model pada Bab 17.</p>
<h4>Kesalahan umum</h4><p>Memaksakan Automatic Feature Recognition pada model cor kompleks dengan ratusan wajah organik, sehingga pohon fitur sulit disunting. Gunakan Direct Editing untuk revisi lokal pada model kompleks.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); Autodesk (2023)</p>
</details>

</details>
<details>
<summary><h2>Bab 17: Diagnosis Kegagalan Sketsa, Kegagalan Fitur, dan Perbaikan Model</h2></summary>
<p><strong>Catatan:</strong> Bab ini memandu pemecahan masalah lima kategori galat yang paling sering menghentikan regenerasi model 3D parametrik.</p>
<details>
<summary><h3>A. Mengatasi Sketsa Terbuka, Garis Tumpang Tindih, dan Titik Sudut Tak Bertemu</h3></summary>
<p><strong>Catatan:</strong> Diagnosis dan perbaikan cacat topologi sketsa 2D yang menggagalkan Extrude atau Revolve.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memakai Repair Sketch dan Validate Sketch untuk menemukan celah mikro, garis ganda bertumpuk, dan cabang T pada kontur 2D.</p>
<h4>Poin bahasan</h4><p>Celah ujung garis (Open Contour); garis bertumpuk berpanjang nol (Overlapping/Degenerate Geometry); cabang T (lebih dari 2 segmen aktif bertemu di satu titik); Magnifying Glass / Validate Sketch.</p>
<h4>Definisi &amp; notasi</h4><p>Degenerate geometry ialah entitas sketsa dengan panjang atau radius mendekati nol, misalnya akibat solver memendekkan garis, yang merusak loop tertutup.</p>
<h4>Rumus &amp; prosedur</h4><p>Perbaikan sketsa gagal: 1) jalankan Check Sketch for Feature / Validate Sketch; 2) periksa Open Endpoints, lalu sambungkan dengan Coincident atau Extend/Trim; 3) hapus garis ganda dengan memilihnya satu per satu atau memakai Delete Overlap; 4) jadikan garis pembagi Construction Geometry jika tidak membentuk dua wilayah terpisah.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Sketsa pelat 100 mm × 50 mm gagal diekstrusi dengan pesan 'Unable to create extruded feature from open or self-intersecting sketch'. Validate Sketch menemukan 1 titik sudut terbuka sebesar 0,02 mm dan 1 garis ganda sepanjang 5 mm tersembunyi di bawah tepi atas. Menghapus garis ganda dan menutup titik sudut membuat sketsa siap di-Extrude. Latihan: Mengapa garis sumbu simetri di tengah kontur persegi panjang yang tidak dijadikan garis konstruksi sering menyebabkan galat saat Revolve atau Extrude? (jawab: garis aktif di tengah menciptakan dua loop berdampingan dengan cabang T di ujungnya, sehingga solver kesulitan menentukan satu batas luar).</p>
<h4>Batas Cakupan</h4><p>Subbab ini membahas perbaikan sketsa 2D sebelum fitur dijalankan; pemulihan fitur 3D dibahas pada Subbab B hingga E.</p>
<h4>Keterkaitan</h4><p>Pengecekan sketsa melengkapi gerbang pemeriksaan awal di Bab 2 Subbab E.</p>
<h4>Kesalahan umum</h4><p>Jangan menghapus dan menggambar ulang seluruh sketsa setiap kali muncul pesan open contour jika celahnya hanya satu titik belum Coincident; gunakan Validate Sketch / Check Sketch.</p>
<p><strong>Sumber:</strong> FreeCAD Documentation (2025), Sketcher ValidateSketch; Schilling &amp; Shih (2026)</p>
</details>

<details>
<summary><h3>B. Memperbaiki Kegagalan Extrude/Revolve Akibat Kontur Bersilangan Diri</h3></summary>
<p><strong>Catatan:</strong> Penyebab kontur bersilangan diri (Self-Intersecting Contour) pada Extrude dan Revolve serta cara memperbaikinya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengenali persilangan diri pada sketsa, seperti bentuk angka 8 atau profil yang melewati sumbu Revolve, lalu memecahnya menjadi fitur terpisah.</p>
<h4>Poin bahasan</h4><p>Profil angka 8 (Self-Intersecting Loop); profil Revolve yang melintasi sumbu putar; Selected Contours untuk memilih wilayah terpisah tanpa menggambar ulang sketsa.</p>
<h4>Definisi &amp; notasi</h4><p>Kontur bersilangan diri terjadi saat batas profil sketsa memotong dirinya sendiri, atau setengah penampang Revolve memiliki titik di kedua sisi sumbu putar.</p>
<h4>Rumus &amp; prosedur</h4><p>Perbaikan kontur bersilangan: 1) cari tanda persilangan (X) di area sketsa; 2) Trim bagian berlebih atau pecah menjadi dua sketsa; 3) untuk Revolve, pastikan semua entitas aktif berada di satu sisi sumbu (r ≥ 0) dan tidak melintasinya; 4) jika dua kontur sengaja bersentuhan di satu titik, seperti dua kotak beradu sudut, pisahkan menjadi dua fitur Extrude.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Dua bos silinder dengan tepi luar bersinggungan di satu titik dalam satu sketsa Extrude ditolak kernel B-rep karena titik singgung menghasilkan geometri non-manifold (ketebalan nol). Memisahkan silinder kedua ke fitur Extrude lain yang sedikit tumpang tindih atau menggabungkannya lewat Combine mengatasi kegagalan. Latihan: Apa akibatnya jika profil trapesium untuk Revolve melintasi sumbu putar sejauh 2 mm? (jawab: Revolve gagal karena bagian yang melewati sumbu bertabrakan dengan sisi putaran lainnya saat diputar 360°).</p>
<h4>Batas Cakupan</h4><p>Tidak membahas self-intersection pada kurva jalur Sweep, yang dibahas di Bab 5 Subbab B.</p>
<h4>Keterkaitan</h4><p>Geometri non-manifold di titik singgung berkaitan langsung dengan Zero-Thickness pada Subbab D.</p>
<h4>Kesalahan umum</h4><p>Jangan menumpuk seluruh profil rumit dalam satu sketsa lalu memaksa Extrude dengan kontur acak; buat sketsa sederhana untuk satu tujuan fitur.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); FreeCAD Documentation (2025)</p>
</details>

<details>
<summary><h3>C. Menangani Kegagalan Fillet dan Shell pada Sudut Tajam atau Radius Terlalu Besar</h3></summary>
<p><strong>Catatan:</strong> Penyebab umum kegagalan Fillet dan Shell serta teknik perbaikannya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mendiagnosis Fillet yang radiusnya melebihi lebar wajah dan Shell yang ketebalan dindingnya melebihi radius lengkung luar.</p>
<h4>Poin bahasan</h4><p>Radius Fillet > lebar wajah tetangga atau > radius kurva lawan; pertemuan 3 atau lebih tepi fillet di satu simpul; Shell gagal ketika ketebalan t ≥ R_luar minimum; urutkan ulang Fillet setelah Shell.</p>
<h4>Definisi &amp; notasi</h4><p>Pada Shell ke dalam (inward) setebal t, permukaan cembung luar berjari-jari R_luar menghasilkan permukaan dalam R_dalam = R_luar - t. Agar R_dalam > 0 dan tidak melipat, wajib R_luar > t.</p>
<h4>Rumus &amp; prosedur</h4><p>Perbaikan Fillet dan Shell: 1) jika Fillet gagal, turunkan radius bertahap, misalnya dari R10 mm ke R5 mm lalu R2 mm, untuk menemukan tepi pembatas; 2) pecah Fillet besar menjadi dua fitur dengan urutan berbeda; 3) jika Shell gagal, periksa radius luar yang lebih kecil dari atau sama dengan t (R_luar ≤ t), hapus atau tunda Fillet kecil hingga setelah Shell, atau perbesar R_luar hingga R_luar > t.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Tutup kotak dengan Fillet sudut luar R4 mm akan di-Shell ke dalam setebal t = 5 mm. Karena R_luar (4 mm) < t (5 mm), radius dalam teoritis negatif (-1 mm) dan Shell gagal. Geser Rollback Bar ke atas Fillet R4, terapkan Shell t = 5 mm lebih dulu, atau perbesar Fillet luar menjadi R8 mm (R_dalam = 8 - 5 = 3 mm). Latihan: Jika ketebalan Shell 3,5 mm dan radius sudut dalam minimal 1,5 mm diperlukan agar cetakan plastik tidak retak, berapa radius sudut luar minimum sebelum Shell? (jawab: R_luar = 1,5 + 3,5 = 5,0 mm).</p>
<h4>Batas Cakupan</h4><p>Subbab ini membahas Fillet dan Shell pada part padat; ketebalan minimum cetak injeksi dibahas di Bab 7 Subbab E.</p>
<h4>Keterkaitan</h4><p>Perbaikan Fillet dan Shell sering digunakan bersama Rollback Bar dari Bab 10 Subbab D.</p>
<h4>Kesalahan umum</h4><p>Jangan menambahkan puluhan tepi ke satu Fillet sampai gagal lalu menghapus semuanya tanpa mengetahui tepi bermasalah; uji kelompok tepi bertahap, mulai dari radius terbesar.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); Autodesk (2023)</p>
</details>

<details>
<summary><h3>D. Mendiagnosis Geometri Zero-Thickness dan Cara Menghindarinya</h3></summary>
<p><strong>Catatan:</strong> Geometri ketebalan nol (Zero-Thickness Geometry / Non-Manifold) pada CAD B-rep dan tiga cara praktis menghindarinya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengenali kondisi yang menghasilkan geometri ketebalan nol dan memodifikasi sketsa atau fitur agar sambungan memiliki volume penampang nyata.</p>
<h4>Poin bahasan</h4><p>Zero-Thickness terjadi saat dua volume padat hanya bertemu pada satu garis tepi atau titik simpul; lubang bersinggungan dengan tepi dinding; dua silinder bersinggungan; penyesuaian ukuran 0,1 mm atau penambahan fitur penggabung.</p>
<h4>Definisi &amp; notasi</h4><p>Zero-Thickness Geometry ialah kondisi topologi non-manifold saat dua permukaan padat bersentuhan pada satu tepi atau titik tanpa ketebalan material di antaranya (tebal = 0 mm), sehingga ditolak kernel B-rep.</p>
<h4>Rumus &amp; prosedur</h4><p>Hindari Zero-Thickness: 1) saat memotong lubang atau alur dekat tepi bodi, jangan buat jarak ke tepi dinding tepat 0,00 mm; sisakan dinding ≥ 1 mm atau lebihkan potongan hingga menembus tepi; 2) jika dua bos silinder hanya bersentuhan garis, gabungkan dengan jembatan pengisi (web) atau geser pusat agar beririsan; 3) aktifkan Merge Result setelah celah diatasi.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Lubang berdiameter 20 mm (R = 10 mm) dibuat tepat di tengah pelat selebar 20 mm (jarak sumbu ke tepi kiri = 10 mm dan ke tepi kanan = 10 mm). Bibir lubang menyentuh kedua tepi, menyisakan tebal = 0 mm, sehingga Extrude Cut gagal dengan pesan Zero-Thickness Geometry. Lebarkan pelat menjadi 24 mm (sisa dinding 2 mm tiap sisi) atau perbesar lubang menjadi 22 mm hingga menembus tepi. Latihan: Rusuk segitiga menyentuh ujung silinder pada satu garis tepi tanpa tumpang tindih; bagaimana mencegah Zero-Thickness? (jawab: perpanjang ujung sketsa rusuk 1–2 mm ke dalam tubuh silinder atau gunakan kondisi batas Up To Next).</p>
<h4>Batas Cakupan</h4><p>Subbab ini membahas validitas topologi B-rep satu part; celah antar-komponen dalam rakitan dibahas pada Buku 22.</p>
<h4>Keterkaitan</h4><p>Penghindaran Zero-Thickness melengkapi Check Geometry di Bab 14 Subbab D.</p>
<h4>Kesalahan umum</h4><p>Ukuran yang tepat menyentuh tepi luar tampak rapi, tetapi ditolak kernel CAD karena ketebalan nol; beri kelonggaran potong (overcut) atau jarak aman pada sisa dinding.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); Autodesk (2023)</p>
</details>

<details>
<summary><h3>E. Alur Sistematis Membaca Pesan Galat Solver dan Memulihkan Feature Tree</h3></summary>
<p><strong>Catatan:</strong> Protokol 5 langkah untuk mendiagnosis dan memulihkan feature tree part yang rusak setelah revisi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membaca pesan galat 'What's Wrong' sistematis dan memulihkan feature tree dari fitur induk paling atas hingga paling bawah.</p>
<h4>Poin bahasan</h4><p>Baca dialog 'What's Wrong' untuk membedakan Error merah yang menghentikan regenerasi dari Warning kuning yang hanya kehilangan referensi opsional; perbaiki Top-Down; gunakan Suppress sementara untuk mengisolasi fitur bermasalah.</p>
<h4>Definisi &amp; notasi</h4><p>Top-Down Feature Recovery ialah metode perbaikan feature tree dengan menelusuri fitur paling atas berstatus Error/Warning sebelum fitur anak di bawahnya.</p>
<h4>Rumus &amp; prosedur</h4><p>Pemulihan 5 langkah: 1) baca dialog 'What's Wrong' pada fitur gagal paling atas; 2) gulung Rollback Bar tepat di bawah fitur gagal pertama; 3) periksa penyebabnya, seperti bidang sketsa hilang, sketsa dangling, atau batas Extrude tidak menyentuh wajah; 4) perbaiki fitur hingga tanda galat hilang; 5) turunkan Rollback Bar fitur demi fitur sambil membereskan peringatan tersisa.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Tinggi dasar braket diubah dari 40 mm menjadi 15 mm. Plane2 offset 35 mm untuk fitur ke-7 berada di ruang kosong, sehingga fitur ke-7 hingga ke-12 merah; Cut_Slot fitur ke-4 dengan Blind 20 mm tidak bermasalah. Gulung Rollback Bar ke Plane2 dan ubah offset menjadi parameter tinggi_dasar - 5 mm untuk memulihkan fitur ke-7 hingga ke-12 sekaligus. Latihan: Apa perbedaan ikon Error (silang merah) dan Warning (tanda seru kuning) pada feature tree? (jawab: Error berarti fitur gagal dibangun atau tidak menghasilkan geometri, sedangkan Warning berarti fitur masih dapat dibangun tetapi referensi atau kendala kecil rusak/terlepas).</p>
<h4>Batas Cakupan</h4><p>Tidak membahas pemulihan berkas rusak akibat kegagalan perangkat keras atau korupsi media penyimpanan.</p>
<h4>Keterkaitan</h4><p>Prosedur ini menutup keterampilan teknis pemodelan sebelum proyek studi kasus terpadu di Bab 18.</p>
<h4>Kesalahan umum</h4><p>Jangan abaikan Warning karena model masih tampak utuh; masalah dapat muncul saat dipakai pada gambar kerja atau rakitan. Bersihkan setiap Warning sebelum menyimpan versi final.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); FreeCAD Documentation (2025)</p>
</details>

</details>
<details>
<summary><h2>Bab 18: Studi Kasus Terpadu dan Integrasi ke Perakitan Digital serta CAE</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini mengintegrasikan prinsip pemodelan parametrik melalui dua studi kasus komponen mesin, poros bertingkat dan rumah bantalan berflens. Bab ini menguji revisi dimensi penggerak, menerbitkan gambar 2D, serta menyiapkan model untuk Perakitan Digital (Buku 22) dan CAE (Buku 23).</p>
<details>
<summary><h3>A. Perancangan Model Parametrik Poros Bertingkat dengan Alur Pasak dan Ulir</h3></summary>
<p><strong>Catatan:</strong> Pembuatan model parametrik poros bertingkat dengan alur pasak, alur cincin pengunci, dan ulir ujung.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membangun model parametrik poros bertingkat dengan satu Revolve, fitur alur pasak dan circlip groove, chamfer, serta ulir kosmetik.</p>
<h4>Poin bahasan</h4><p>Feature plan poros (Revolve base -> alur pasak -> alur circlip -> chamfer ujung -> ulir kosmetik); pengaitan diameter alur dan chamfer dengan parameter diameter poros; penamaan parameter kunci.</p>
<h4>Definisi &amp; notasi</h4><p>Model poros bertingkat parametrik mengikat fitur hilir, yaitu kedalaman alur pasak, posisi bidang tangensial, dan ukuran chamfer, pada parameter utama D_poros melalui persamaan atau bidang referensi stabil.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: 1) gambar setengah penampang poros 3 tingkat pada Front Plane dan ikat ujung kiri ke Origin; 2) eksekusi Revolve 360°; 3) buat Tangent Plane pada tingkat tengah D = 30 mm (jarak 15 mm dari sumbu = D_poros / 2); 4) gambar slot lebar 8 mm dan Extrude Cut sedalam 4,0 mm untuk alur pasak; 5) tambahkan Revolve Cut alur circlip lebar 1,6 mm, Chamfer C2 di ujung, dan Cosmetic Thread M20 × 1,5.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Poros sepanjang total 160 mm terdiri atas segmen ulir (Ø20 mm, L = 25 mm), segmen bantalan (Ø25 mm, L = 35 mm), segmen roda gigi dengan alur pasak (Ø30 mm, L = 60 mm), dan bahu penahan (Ø40 mm, L = 40 mm). Volume kasar sebelum potongan alur adalah V = π×(10²×25 + 12,5²×35 + 15²×60 + 20²×40) = π×(2.500 + 5.468,75 + 13.500 + 16.000) = 117.711,55 mm³ (117,71 cm³). Latihan: Mengapa Tangent Plane untuk alur pasak poros Ø30 mm lebih aman dibuat dengan Offset Plane berjarak '= D_poros / 2' dari bidang asal daripada dengan mengklik wajah silinder? (jawab: karena jarak terikat pada parameter D_poros / 2 mengikuti prinsip BORN dan menjaga arah normal tetap stabil meski fitur lain diedit).</p>
<h4>Batas Cakupan</h4><p>Subbab ini membahas geometri poros; perhitungan kekuatan puntir dan lendutan dibahas pada elemen mesin dan Buku 23.</p>
<h4>Keterkaitan</h4><p>Poros ini diuji perubahan diameternya pada Subbab C dan disiapkan untuk rakitan dengan rumah bantalan pada Subbab E.</p>
<h4>Kesalahan umum</h4><p>Memotong alur pasak sebelum chamfer ujung atau lupa menyertakan radius ujung alur; ikuti feature plan secara berurutan.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); Autodesk (2023)</p>
</details>

<details>
<summary><h3>B. Perancangan Rumah Bantalan (Bearing Housing) Berflens dengan Pola Lubang Baut</h3></summary>
<p><strong>Catatan:</strong> Pemodelan pasangan poros, yaitu rumah bantalan berflens bundar dengan lubang baut berpola lingkaran, rusuk pengaku, dan fillet cor.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membangun model parametrik rumah bantalan berflens dengan Revolve, Rib, Hole Wizard, Circular Pattern, dan Fillet sesuai urutan manufaktur.</p>
<h4>Poin bahasan</h4><p>Pemodelan badan dan flens dengan Revolve simetris atau berpusat origin; lubang dudukan bantalan (bearing bore) bertoleransi H7; 4 rusuk pengaku (Rib) dan 6 lubang baut flens (Circular Pattern); urutan Fillet luar dan dalam.</p>
<h4>Definisi &amp; notasi</h4><p>Bearing housing berflens adalah komponen penumpu poros dengan lubang pusat presisi (suaian H7), flens pemasangan berlubang baut pada PCD standar, dan rusuk pengaku radial.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: 1) gambar profil setengah penampang badan silinder dan flens pada Front Plane terhadap sumbu putar vertikal, lalu Revolve 360°; 2) buat 1 fitur Rib pada Front Plane dan gandakan dengan Circular Pattern 4 instansi (90°); 3) buat 1 lubang baut Ø11 mm (M10 Clearance) dengan Hole Wizard pada PCD 130 mm, lalu gandakan dengan Circular Pattern 6 instansi (60°); 4) sematkan toleransi H7 pada diameter lubang bantalan Ø52 mm; 5) terapkan Fillet R4 mm pada leher flens.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Rumah bantalan memiliki lubang bantalan Ø52 mm (+0,030 / 0 mm), diameter luar flens Ø160 mm, tebal flens 16 mm, tinggi total 55 mm, dan 6 lubang baut Ø11 mm pada PCD 130 mm (sudut antar-lubang 60°). Circular Pattern pada 1 lubang induk dan 1 rusuk induk menjaga feature tree ringkas, hanya 7 fitur utama. Latihan: Jika lubang bantalan Ø52 mm H7 (+0,030 / 0 mm), berapa diameter batas atas dan nilai tengahnya? (jawab: D_maks = 52,030 mm, D_min = 52,000 mm, D_mean = 52,015 mm).</p>
<h4>Batas Cakupan</h4><p>Tidak membahas pemasangan fisik bantalan gelinding ke rumah bantalan, yang dibahas pada perakitan Buku 22.</p>
<h4>Keterkaitan</h4><p>Konsistensi parameter rumah bantalan diuji pada Subbab C dan modelnya diekspor ke gambar kerja 2D pada Subbab D.</p>
<h4>Kesalahan umum</h4><p>Menerapkan Fillet leher flens sebelum Rib, sehingga rusuk menumpuk di kurva fillet dan memicu tepi mikro. Letakkan seluruh Fillet pada langkah akhir setelah Rib selesai.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); ISO 286-1 (2010)</p>
</details>

<details>
<summary><h3>C. Uji Perubahan Dimensi Penggerak Diameter Poros dan Validasi Regenerasi</h3></summary>
<p><strong>Catatan:</strong> Ketahanan desain poros dan rumah bantalan dengan mengubah dimensi penggerak utama dan memeriksa fitur.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengubah diameter segmen poros dan lubang bantalan pada kedua model, menjalankan Rebuild All, dan memastikan seluruh relasi parameter mengikuti perubahan.</p>
<h4>Poin bahasan</h4><p>Pengujian revisi ukuran (D_poros_bantalan naik dari 25 mm menjadi 30 mm, lubang bantalan dari 52 mm menjadi 62 mm); verifikasi posisi Tangent Plane, lebar alur pasak, jarak PCD flens, dan kebersihan feature tree.</p>
<h4>Definisi &amp; notasi</h4><p>Uji revisi parametrik mengukur keberhasilan design intent dan teknik BORN: perubahan satu atau dua dimensi penggerak harus memperbarui semua fitur anak tanpa Error atau Warning.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: 1) pada tabel Parameters model Poros Bertingkat, ubah D_bantalan dari 25 mm ke 30 mm dan D_roda_gigi dari 30 mm ke 35 mm; 2) periksa Tangent Plane alur pasak bergeser ke jari-jari 17,5 mm dan kedalaman alur tetap akurat; 3) pada Rumah Bantalan, ubah D_lubang_bantalan dari 52 mm ke 62 mm dan sesuaikan D_flens dengan rumus, lalu pastikan 6 lubang baut tetap konsentris pada PCD dan 4 Rib menempel rapat tanpa celah.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Saat D_roda_gigi berubah dari 30 mm menjadi 35 mm, bidang tangensial yang diikat dengan rumus '= D_roda_gigi / 2' bergeser dari 15,0 mm menjadi 17,5 mm dari sumbu; alur pasak tetap tepat di permukaan luar silinder dengan kedalaman 4,0 mm. Latihan: Apa akibatnya jika Tangent Plane berjarak angka tetap 15 mm tanpa persamaan saat D_roda_gigi diperbesar menjadi 35 mm? (jawab: alur pasak terbenam 2,5 mm di dalam silinder, sehingga bagian atasnya tertutup material dan tidak membentuk alur terbuka).</p>
<h4>Batas Cakupan</h4><p>Subbab ini menguji revisi pada tiap part; pembaruan otomatis rakitan yang memuat keduanya dibahas pada Buku 22.</p>
<h4>Keterkaitan</h4><p>Model yang lulus uji revisi dilanjutkan ke pembuatan gambar kerja 2D pada Subbab D.</p>
<h4>Kesalahan umum</h4><p>Mengedit ukuran di sketsa awal tanpa memeriksa seluruh fitur di bawahnya dan jarak bebas tepi. Selalu jalankan Check Geometry dan inspeksi visual setelah uji revisi.</p>
<p><strong>Sumber:</strong> Autodesk (2026); Schilling &amp; Shih (2026)</p>
</details>

<details>
<summary><h3>D. Pemeriksaan Properti Massa dan Ekspor Tampak Gambar 2D Part</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menuntaskan dokumentasi tiap part dengan menetapkan material, memeriksa massa, membuat drawing 2D asosiatif, dan mengekspor PDF.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menetapkan material AISI 1045 pada poros dan besi cor kelabu pada rumah bantalan, membaca massa serta pusat massa, dan menerbitkan gambar kerja 2D PDF.</p>
<h4>Poin bahasan</h4><p>Penetapan material dan pemeriksaan Mass Properties; lembar A4/A3 dengan Tampak Depan, Tampak Potongan, Detail View alur circlip, Hole Callout lubang baut, dan Title Block otomatis; ekspor PDF vektor.</p>
<h4>Definisi &amp; notasi</h4><p>Paket dokumentasi part siap produksi terdiri atas model 3D bersih (0 error, material aktif) dan gambar 2D PDF berskala, dengan dimensi serta metadata kop gambar tertaut ke model 3D.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: 1) tetapkan Baja AISI 1045 (ρ = 7,85 g/cm³) pada Poros dan Besi Cor ASTM A48 / EN-GJL-200 (ρ = 7,20 g/cm³) pada Rumah Bantalan; 2) catat massa dan pusat massa tiap part melalui Mass Properties; 3) buat gambar 2D dengan 1 Tampak Depan, 1 Section View (Rumah Bantalan), 1 Detail View skala 5:1 untuk alur circlip (Poros), dan Hole Callout; 4) verifikasi Title Block dan ekspor ke PDF.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Volume poros setelah dipotong alur pasak dan circlip sekitar 115,8 cm³. Pada Baja AISI 1045 (ρ = 7,85 g/cm³), massa terukur m = 115,8 × 7,85 = 909,03 g = 0,91 kg, dan tampil otomatis pada Title Block gambar 2D skala 1:1. Latihan: Tampak khusus apa yang paling efektif ditambahkan pada gambar kerja 2D Poros Bertingkat agar alur circlip selebar 1,6 mm dan dalam 0,7 mm terbaca jelas? (jawab: Detail View dengan skala pembesaran 5:1).</p>
<h4>Batas Cakupan</h4><p>Tidak membahas gambar perakitan dua komponen maupun daftar material BOM rakitan, yang dibahas pada Buku 22.</p>
<h4>Keterkaitan</h4><p>Setelah dokumentasi part selesai, keduanya disiapkan untuk Perakitan Digital dan CAE pada Subbab E dan F.</p>
<h4>Kesalahan umum</h4><p>Mengirim PDF sebelum model 3D diberi material, sehingga kolom berat pada kop gambar tertulis 0,00 kg. Periksa Mass Properties sebelum menerbitkan gambar.</p>
<p><strong>Sumber:</strong> ISO 5457 (1999); ISO 7200 (2004); Schilling &amp; Shih (2026)</p>
</details>

<details>
<summary><h3>E. Menyiapkan Geometri Part yang Bersih untuk Perakitan Digital (Buku 22)</h3></summary>
<p><strong>Catatan:</strong> Subbab ini berisi daftar periksa persiapan part tunggal sebelum dimasukkan ke perakitan multi-komponen pada Buku 22.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memeriksa orientasi origin, bidang simetri, penamaan sumbu/wajah mate, dan penyederhanaan ulir kosmetik agar part siap dirakit di Buku 22.</p>
<h4>Poin bahasan</h4><p>Pemeriksaan kecocokan ukuran nominal lubang H7 dan poros g6 pada model 3D; kejelasan bidang asal dan sumbu putar untuk mate; menyembunyikan sketsa dan bidang kerja tambahan; pengecekan STEP AP242 untuk rakitan lintas platform.</p>
<h4>Definisi &amp; notasi</h4><p>Assembly-Ready Part adalah berkas part 3D yang lolos Check Geometry, memakai ukuran nominal, memiliki sumbu dan bidang simetri jelas di origin, serta menyembunyikan sketsa dan bidang referensi.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: 1) pastikan dimensi antarmuka (diameter poros dan diameter dalam bantalan) memakai ukuran nominal yang cocok (misalnya sama-sama Ø25 mm atau Ø52 mm); 2) sembunyikan (Hide) semua sketsa, bidang kerja, dan sumbu tambahan; 3) verifikasi part hanya memiliki 1 Solid Body aktif, kecuali memang diniatkan multi-bodi; 4) simpan dengan konfigurasi standar aktif.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Poros bertingkat dan rumah bantalan disiapkan dengan sumbu putar berimpit dengan sumbu koordinat Z dan semua bidang kerja tambahan dalam keadaan Hide. Di rakitan Buku 22, kedua komponen langsung diikat dengan Mate Concentric pada sumbu utama dalam dua klik tanpa terganggu garis sketsa atau bidang bantu. Latihan: Mengapa part dianjurkan memakai ukuran nominal (misalnya lubang Ø52,00 mm untuk bantalan Ø52,00 mm), bukan batas maksimum toleransi (+0,03 mm)? (jawab: ukuran nominal memudahkan pemeriksaan kecocokan antarmuka dan analisis interferensi tanpa memicu celah semu atau tabrakan palsu).</p>
<h4>Batas Cakupan</h4><p>Subbab ini hanya menyiapkan berkas part; prosedur perakitan, mates, collision detection, dan BOM dibahas pada Buku 22.</p>
<h4>Keterkaitan</h4><p>Persiapan ini menjadi serah terima dari Buku 21 ke Buku 22, sejalan dengan persiapan simulasi CAE pada Subbab E.</p>
<h4>Kesalahan umum</h4><p>Membiarkan banyak sketsa dan bidang bantu Visible, sehingga layar penuh garis konstruksi saat 30 part digabungkan. Sembunyikan elemen bantu sebelum menyimpan part final.</p>
<p><strong>Sumber:</strong> Autodesk (2026); Schilling &amp; Shih (2026)</p>
</details>

<details>
<summary><h3>F. Penyederhanaan Fitur Kosmetik Sebelum Analisis Elemen Hingga CAE (Buku 23)</h3></summary>
<p><strong>Catatan:</strong> Konfigurasi khusus CAE (Defeaturing) dengan menekan fitur kosmetik kecil yang tidak memengaruhi kekuatan struktur, tetapi membebani pembuatan mesh.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu melakukan defeaturing, yaitu menghilangkan teks timbul, chamfer mikro, dan ulir kosmetik/3D, melalui konfigurasi analisis tanpa merusak model produksi.</p>
<h4>Poin bahasan</h4><p>Defeaturing untuk penyederhanaan geometri mesh elemen hingga; fitur yang dipertahankan (fillet penahan konsentrasi tegangan di leher poros) dan ditekan/dihapus (teks logo timbul, chamfer C0,5, lubang baut kecil yang tidak menahan beban); konfigurasi khusus 'Simulasi_CAE'.</p>
<h4>Definisi &amp; notasi</h4><p>Defeaturing menyederhanakan geometri part dengan menekan (Suppress) detail kosmetik kecil relatif terhadap ukuran elemen mesh, agar tidak menghasilkan ribuan elemen mikro atau kegagalan meshing pada CAE.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: 1) buat konfigurasi baru bernama 'CAE_Simplified' di berkas part, tanpa menghapus fitur konfigurasi produksi; 2) tekan (Suppress) teks timbul/ukiran nomor part, chamfer kecil di tepi bebas beban, dan ulir heliks 3D; 3) pertahankan fillet fungsional pada akar bahu poros atau pangkal flens karena mengalami konsentrasi tegangan kritis; 4) ekspor konfigurasi 'CAE_Simplified' ke STEP atau kirim langsung ke modul CAE.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Rumah bantalan memiliki ukiran kode seri setinggi 0,4 mm dan chamfer tepi luar 0,5 mm × 45°. Jika langsung di-mesh pada CAE di Buku 23, ukiran memaksa generator membuat lebih dari 45.000 elemen tetrahedron kecil di sekitar huruf. Dengan konfigurasi 'CAE_Simplified' yang meng-Suppress teks dan chamfer kecil, tetapi mempertahankan Fillet leher R4 mm, jumlah elemen mesh turun drastis dan hasil analisis tegangan tetap akurat. Latihan: Mengapa Fillet R4 mm pada transisi diameter poros bertingkat TIDAK boleh dihapus sebelum analisis tegangan lentur di CAE? (jawab: transisi tajam tanpa fillet pada model CAE menghasilkan singularitas tegangan tak hingga dan menyembunyikan nilai konsentrasi tegangan sebenarnya).</p>
<h4>Batas Cakupan</h4><p>Subbab ini membahas penyederhanaan geometri CAD pada part; penetapan kondisi batas beban, tumpuan, ukuran mesh, dan pembacaan hasil tegangan von Mises dibahas pada Buku 23.</p>
<h4>Keterkaitan</h4><p>Subbab ini menjadi serah terima resmi dari Buku 21 menuju analisis simulasi CAE pada Buku 23.</p>
<h4>Kesalahan umum</h4><p>Menghapus fitur kosmetik permanen dari model utama, sehingga gambar produksi kehilangan detail chamfer dan logo, atau meng-Suppress fillet kritis di akar poros, sehingga hasil simulasi tegangan tidak valid. Gunakan konfigurasi CAE terpisah.</p>
<p><strong>Sumber:</strong> Schilling &amp; Shih (2026); ISO 10303-242 (2022)</p>
</details>

</details>
<h2>Daftar Pustaka</h2>
<ul>
<li>Autodesk (2023). <em>About Part Modeling in Autodesk Inventor</em>. Autodesk Help Documentation.</li>
<li>Autodesk (2026). <em>How Inventor Supports Parametric Parts and Assemblies</em>. Autodesk Design and Manufacturing.</li>
<li>FreeCAD Documentation (2025). <em>Basic Part Design Tutorial, Sketcher Workbench, PartDesign Workbench, Sketcher ValidateSketch, dan Topological Naming</em>. wiki.freecad.org.</li>
<li>ISO 128-20 (1996). <em>Technical drawings: General principles of presentation: Part 20: Basic conventions for lines</em>. International Organization for Standardization.</li>
<li>ISO 128-50 (2001). <em>Technical drawings: General principles of presentation: Part 50: Basic conventions for representing areas on cuts and sections</em>. International Organization for Standardization.</li>
<li>ISO 273 (1979). <em>Fasteners: Clearance holes for bolts and screws</em>. International Organization for Standardization.</li>
<li>ISO 286-1 (2010). <em>Geometrical product specifications (GPS): ISO code system for tolerances on linear sizes</em>. International Organization for Standardization.</li>
<li>ISO 5457 (1999). <em>Technical product documentation: Sizes and layout of drawing sheets</em>. International Organization for Standardization.</li>
<li>ISO 7200 (2004). <em>Technical product documentation: Data fields in title blocks and document headers</em>. International Organization for Standardization.</li>
<li>ISO 10303-242 (2022) &amp; (2025). <em>Industrial automation systems and integration: Product data representation and exchange: Part 242: Application protocol: Managed model-based 3D engineering (STEP AP242)</em>. International Organization for Standardization.</li>
<li>Schilling, P. J., &amp; Shih, R. H. (2026). <em>Parametric Modeling with SOLIDWORKS 2026</em>. SDC Publications.</li>
</ul>
