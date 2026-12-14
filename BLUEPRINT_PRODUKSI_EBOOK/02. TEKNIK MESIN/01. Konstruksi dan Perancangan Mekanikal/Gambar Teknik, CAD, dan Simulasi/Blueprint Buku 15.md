<h1>Proyeksi Aksonometri: Isometrik, Dimetrik, dan Proyeksi Miring</h1>
<h2>Daftar Bab Buku 15</h2>
<p><strong>Batas Cakupan:</strong> Keluarga proyeksi aksonometri menurut ISO 5456-3:1996 (isometrik, dimetrik, trimetrik); sudut sumbu 30 derajat dan koefisien pemendekan skala (0,8165 vs skala 1:1); proyeksi miring Cavalier dan Cabinet (faktor kedalaman 1,0 dan 0,5); teknik sketsa proporsional dan metode kotak batas (boxing-in); susunan elips isometrik empat pusat bagi lingkaran, silinder, kerucut, dan bola; potongan isometrik; menerjemahkan tiga tampak 2D menjadi isometrik dan sebaliknya; sketsa exploded sederhana; serta keterkaitan dengan pemodelan 3D di Buku 21. TIDAK membahas proyeksi ortogonal multiview (milik Buku 14), simbol las dan kekasaran (milik Buku 16), dan pemodelan CAD parametrik 3D (milik Buku 21).</p>
<details>
<summary><h2>Bab 1: Keluarga Proyeksi Aksonometri: Isometrik, Dimetrik, dan Trimetrik</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan klasifikasi proyeksi piktorial paralel menurut ISO 5456-3:1996 dan perbedaannya dengan proyeksi perspektif.</p>
<details><summary><h3>A. Prinsip Proyeksi Paralel Tak Berhingga vs Proyeksi Perspektif</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu bedakan proyeksi aksonometri paralel dengan proyeksi perspektif titik hilang.</p>
<h4>Poin bahasan</h4><ul><li>Pusat proyeksi pada tak berhingga hingga sinar proyektor tetap sejajar.</li><li>Garis-garis sejajar pada benda nyata tetap sejajar di gambar aksonometri.</li><li>Kemampuan pengukuran langsung di sumbu koordinat utama X, Y, Z.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Menurut ISO 5456-3:1996, proyeksi aksonometri adalah representasi piktorial satu bidang yang diperoleh dengan memproyeksikan benda dari titik tak berhingga memakai sinar sejajar ke satu bidang gambar.</p>
<h4>Rumus &amp; prosedur</h4><p>Berbeda dari perspektif linear (di mana garis menjauh mengecil ke titik hilang), proyeksi aksonometri menjaga kesejajaran seluruh rusuk yang sejajar dengan sumbu X, Y, dan Z.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Sebuah balok mesin berukuran 100 x 60 x 40 mm digambar dalam aksonometri. Rusuk depan panjang 100 mm dan rusuk belakang panjang 100 mm digambar sama panjang (atau sama-sama dikalikan faktor skala sumbu), tidak mengecil ke belakang. <strong>Latihan:</strong> Mengapa proyeksi aksonometri lebih dipilih daripada perspektif titik hilang dalam dokumentasi teknik mesin? <strong>Kunci:</strong> Karena garis sejajar tetap sejajar dan dimensi di sumbu utama menjaga rasio skala yang konsisten hingga proporsi teknis tetap akurat.</p>
<h4>Batas Cakupan</h4><p>Prinsip Proyeksi Paralel (1.A); ke 1.B.</p>
<h4>Keterkaitan</h4><p>pengantar ke 1.B. <strong>Sumber:</strong> ISO 5456-3:1996, Technical drawings — Projection methods — Part 3: Axonometric representations, Pendahuluan & Klausul 4; Giesecke et al., ed.15, Bab 15.</p>
<h4>Kesalahan umum</h4><p>Menggambar rusuk belakang lebih pendek daripada rusuk depan secara acak seolah-olah gambar perspektif seni.</p>
</details>
<details><summary><h3>B. Klasifikasi Berdasarkan Sudut Kemiringan Sumbu: Isometrik, Dimetrik, Trimetrik</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengklasifikasikan proyeksi aksonometri ortogonal sesuai kesamaan skala pada ketiga sumbunya.</p>
<h4>Poin bahasan</h4><ul><li>Isometrik: ketiga sumbu buat sudut sama ke bidang gambar (1 skala bersama).</li><li>Dimetrik: dua sumbu memiliki sudut dan skala sama, satu sumbu berbeda.</li><li>Trimetrik: ketiga sumbu memiliki sudut dan faktor pemendekan berbeda.</li></ul>
<h4>Definisi &amp; notasi</h4><p>ISO 5456-3 bedakan aksonometri ortogonal menjadi tiga kelompok sesuai hubungan sudut antara sumbu koordinat benda (X, Y, Z) dengan bidang gambar: isometrik, dimetrik, dan trimetrik.</p>
<h4>Rumus &amp; prosedur</h4><p>Hukum dasar aksonometri ortogonal: kuadrat faktor pemendekan ketiga sumbu memenuhi p_x^2 + p_y^2 + p_z^2 = 2.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada proyeksi isometrik karena p_x = p_y = p_z = p, diperoleh 3 * p^2 = 2 hingga p = sqrt(2/3) = 0,8165. Pada dimetrik dengan dua skala 1:1 dan satu skala 1:2, rasio sumbu mengikuti ISO 5456-3 Klausul 5.2. <strong>Latihan:</strong> Jika faktor pemendekan ketiga sumbu aksonometri ortogonal masing-masing bernilai sama, proyeksi jenis apakah itu dan berapa nilai eksaknya? <strong>Kunci:</strong> Proyeksi isometrik, dengan faktor pemendekan eksak p = sqrt(2/3) ≈ 0,8165.</p>
<h4>Batas Cakupan</h4><p>Klasifikasi Berdasarkan (1.B); ke 1.C.</p>
<h4>Keterkaitan</h4><p>1.A ke 1.C. <strong>Sumber:</strong> ISO 5456-3:1996, Klausul 5.1 & 5.2; Bertoline et al., ed.4, Bab 15.</p>
<h4>Kesalahan umum</h4><p>Menganggap proyeksi Cavalier atau Cabinet bagian dari aksonometri ortogonal padahal keduanya termasuk proyeksi miring (oblique).</p>
</details>
<details><summary><h3>C. Posisi Baku Sistem Koordinat dan Orientasi Benda Menurut ISO 5456-3</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menetapkan sumbu Z vertikal dan mengorientasikan bidang utama benda sejajar bidang koordinat.</p>
<h4>Poin bahasan</h4><ul><li>Sumbu Z selalu dipilih vertikal menurut konvensi ISO 5456-3 Klausul 4.1.</li><li>Penamaan sumbu koordinat dengan huruf kapital X, Y, Z.</li><li>Penempatan muka utama benda agar memperlihatkan fitur paling informatif.</li></ul>
<h4>Definisi &amp; notasi</h4><p>ISO 5456-3 Klausul 4.1 dan 4.2 mewajibkan salah satu sumbu koordinat (sumbu Z) berposisi vertikal, dan benda diletakkan dengan permukaan utamanya sejajar bidang koordinat agar tampak depan ortogonal terlihat jelas.</p>
<h4>Rumus &amp; prosedur</h4><p>Pemilihan orientasi: putar benda pada sumbu vertikal Z dalam kelipatan 90 derajat hingga wajah yang memiliki detail terbanyak menghadap ke sisi depan-kiri atau depan-kanan pengamat.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Sebuah rumah katup memiliki flens berlubang di sisi depan dan lubang buang di sisi kanan. Benda diposisikan dengan sumbu tinggi sejajar Z vertikal, panjang flens sejajar X (30 deg ke kiri), dan kedalaman ke kanan sejajar Y (30 deg ke kanan). <strong>Latihan:</strong> Menurut ISO 5456-3 Klausul 4.1, sumbu koordinat mana yang secara konvensional selalu digambar vertikal? <strong>Kunci:</strong> Sumbu Z (sumbu ketinggian benda).</p>
<h4>Batas Cakupan</h4><p>Posisi Baku Sistem (1.C); ke 1.D.</p>
<h4>Keterkaitan</h4><p>1.B ke 1.D. <strong>Sumber:</strong> ISO 5456-3:1996, Klausul 4.1 & 4.2.</p>
<h4>Kesalahan umum</h4><p>Meletakkan sumbu panjang silinder atau benda berdiri secara miring bebas tanpa acuan sumbu X, Y, Z.</p>
</details>
<details><summary><h3>D. Peran Proyeksi Aksonometri dalam Ekosistem Gambar Teknik</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu kuasai kapan gambar aksonometri digunakan pelengkap gambar ortogonal multiview.</p>
<h4>Poin bahasan</h4><ul><li>Visualisasi cepat bentuk 3D bagi pembaca non-teknis atau operator perakitan.</li><li>Ilustrasi katalog suku cadang, manual perawatan, dan sketsa ide desain awal.</li><li>Larangan umum mencantumkan dimensi manufaktur lengkap di gambar aksonometri (ISO 5456-3 §4.6).</li></ul>
<h4>Definisi &amp; notasi</h4><p>ISO 5456-3 Klausul 4.6 menyatakan pemberian ukuran di gambar aksonometri pada umumnya dihindari; jika tetap diperlukan bagi alasan khusus, harus mengikuti aturan proyeksi ortogonal (ISO 129 dan ISO 3098-1).</p>
<h4>Rumus &amp; prosedur</h4><p>Fungsi utama: gambar aksonometri melengkapi (bukan menggantikan) gambar ortogonal (Buku 14) alat komunikasi bentuk spasial 3D dan urutan rakit.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada lembar gambar perakitan meja mesin, gambar utama memakai proyeksi ortogonal berpenampang, sementara sudut kanan atas menyertakan satu gambar isometrik kecil tanpa ukuran berlabel 'PANDANGAN PIKTORIAL (TIDAK UNTUK DIUKUR)'. <strong>Latihan:</strong> Apa sikap standar ISO 5456-3 Klausul 4.6 ke pemberian dimensi manufaktur di gambar aksonometri? <strong>Kunci:</strong> Pemberian dimensi di gambar aksonometri pada umumnya dihindari, dan gambar ortogonal tetap menjadi acuan ukuran resmi.</p>
<h4>Batas Cakupan</h4><p>Peran Proyeksi (1.D); ke 1.E.</p>
<h4>Keterkaitan</h4><p>1.C ke 1.E. <strong>Sumber:</strong> ISO 5456-3:1996, Klausul 4.6; Simmons, Maguire & Phelps, Manual of Engineering Drawing, ed.5, Bab 6.</p>
<h4>Kesalahan umum</h4><p>Mencantumkan seluruh toleransi geometrik dan puluhan angka ukuran produksi di atas gambar isometrik hingga garis ukur bertabrakan dengan elips.</p>
</details>
<details><summary><h3>E. Kriteria Pemilihan Jenis Aksonometri Sesuai Tujuan Komunikasi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memilih antara isometrik, dimetrik, atau proyeksi miring sesuai geometri benda.</p>
<h4>Poin bahasan</h4><ul><li>Pilih isometrik: benda dengan detail merata pada ketiga sisi dan banyak lingkaran sejajar sumbu.</li><li>Pilih dimetrik: bila satu wajah depan lebih penting atau dua sudut miring perlu ditekankan.</li><li>Pilih proyeksi miring (Cavalier/Cabinet): bila muka depan penuh kurva kompleks dan lingkaran.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pemilihan jenis proyeksi piktorial menyeimbangkan kecepatan menggambar dengan tingkat distorsi visual fitur terpenting benda.</p>
<h4>Rumus &amp; prosedur</h4><p>Matriks keputusan: Jika fitur lingkaran banyak berada di satu bidang datar saja, proyeksi miring (menaruh bidang itu sejajar bidang gambar) cegah susunan banyak elips.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Sebuah pelat cam berprofil kurva kompleks dan 8 lubang melingkar pada bidang depannya namun ketebalan seragam 12 mm paling cepat dan jernih digambar memakai proyeksi miring Cabinet (bidang depan digambar lingkaran utuh asli, ketebalan ditarik ke belakang setengah skala pada 45 deg). <strong>Latihan:</strong> Jenis proyeksi piktorial apa yang paling efisien bagi menggambar pelat roda gigi tipis yang memiliki banyak lingkaran konsentris di muka depannya? <strong>Kunci:</strong> Proyeksi miring (Cabinet atau Cavalier), karena lingkaran di muka depan tetap digambar lingkaran sejati dengan jangka tanpa membuat elips.</p>
<h4>Batas Cakupan</h4><p>Kriteria Pemilihan Jenis (1.E); ke Bab 2.</p>
<h4>Keterkaitan</h4><p>1.D ke Bab 2. <strong>Sumber:</strong> Giesecke et al., ed.15, Bab 15; ISO 5456-3:1996.</p>
<h4>Kesalahan umum</h4><p>Memaksakan proyeksi trimetrik manual bagi sketsa bengkel sederhana yang jauh lebih cepat digambar dengan isometrik.</p>
</details>
</details>
<details>
<summary><h2>Bab 2: Sumbu Isometrik 30 Derajat dan Pemendekan Skala pada Ketiga Sumbunya</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas geometri sumbu isometrik bersudut 120 derajat (30 derajat ke horizontal), perbedaan Isometric Projection dan Isometric Drawing, serta garis non-isometrik.</p>
<details><summary><h3>A. Geometri Sudut Sumbu Isometrik 120 Derajat (30 Derajat Horizontal)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menggambar tiga sumbu isometrik utama memakai penggaris T dan penggaris segitiga 30-60-90 derajat.</p>
<h4>Poin bahasan</h4><ul><li>Sumbu Z vertikal (90 derajat ke garis horizontal).</li><li>Sumbu X miring 30 derajat ke kiri atas (atau kanan atas) dari garis horizontal.</li><li>Sumbu Y miring 30 derajat berlawanan arah hingga sudut antar ketiga sumbu tepat 120 derajat.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pada proyeksi isometrik (ISO 5456-3 Klausul 5.1), ketiga sumbu koordinat buat sudut yang sama besar ke bidang gambar, hingga proyeksinya terpisah tepat 120 derajat satu sama lain pada bidang gambar.</p>
<h4>Rumus &amp; prosedur</h4><p>Pengukuran sudut: dari titik pusat O pada garis horizontal referensi, tarik sumbu Z ke atas (90 deg), sumbu X miring 30 deg ke atas-kanan, dan sumbu Y miring 30 deg ke atas-kiri.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk menggambar kotak ukuran 60 x 40 x 30 mm pada kertas kisi segitiga sama sisi (isometric grid), seluruh garis panjang 60 mm mengikuti garis kisi 30 deg kanan, lebar 40 mm mengikuti garis kisi 30 deg kiri, dan tinggi 30 mm mengikuti garis kisi vertikal. <strong>Latihan:</strong> Berapa besar sudut antara sumbu X dan sumbu Y ke garis horizontal referensi di isometrik standar? <strong>Kunci:</strong> Masing-masing buat sudut 30 derajat ke atas dari garis horizontal (hingga sudut antara sumbu X dan Y adalah 120 derajat).</p>
<h4>Batas Cakupan</h4><p>Geometri Sudut Sumbu (2.A); ke 2.B.</p>
<h4>Keterkaitan</h4><p>Bab 1 ke 2.B; bagi Buku 16–21. <strong>Sumber:</strong> ISO 5456-3:1996, Klausul 5.1; Madsen & Madsen, ed.6, Bab 15.</p>
<h4>Kesalahan umum</h4><p>Menggambar sumbu X dan Y dengan sudut 45 derajat pada proyeksi isometrik hingga sudut di antara sumbu Y dan Z tidak lagi 120 derajat.</p>
</details>
<details><summary><h3>B. Perbedaan Proyeksi Isometrik (Skala 0,8165) vs Gambar Isometrik (Skala 1:1)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu bedakan Isometric Projection (terforesorten 81,65%) dengan Isometric Drawing (skala penuh 100%).</p>
<h4>Poin bahasan</h4><ul><li>Faktor pemendekan ortogonal eksak: u_x' = u_y' = u_z' = sqrt(2/3) = 0,8165 (~82%).</li><li>Isometric drawing (gambar isometrik): memakai skala penuh 1:1 di ketiga sumbu demi kepraktisan.</li><li>Perbedaan ukuran akhir: gambar isometrik 1:1 tampak 22,5% lebih besar secara linier daripada proyeksi isometrik sejati.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Secara matematis, proyeksi ortogonal sebuah kubus yang dimiringkan sama sudut memendekkan setiap rusuknya menjadi faktor sqrt(2/3) ≈ 0,8165. Namun dalam praktik bengkel (Isometric Drawing), ukuran asli 1:1 langsung dipakai sepanjang ketiga sumbu.</p>
<h4>Rumus &amp; prosedur</h4><p>Konversi ukuran: L_proyeksi = 0,8165 * L_asli; sebaliknya L_drawing / L_proyeksi = 1 / 0,8165 = 1,2247 (lebih besar 22,47%).</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Sebuah kubus 100 x 100 x 100 mm jika digambar Proyeksi Isometrik sejati (misal otomatis dari CAD 3D view Isometric) memiliki panjang rusuk terukur di kertas 81,65 mm. Jika digambar manual Gambar Isometrik (Isometric Drawing), panjang rusuk digambar penuh 100 mm. <strong>Latihan:</strong> Hitung panjang rusuk pada kertas jika sebuah balok panjang 120 mm digambar memakai Proyeksi Isometrik sejati (skala pemendekan 0,8165). <strong>Kunci:</strong> L_proyeksi = 120 × 0,8165 = 97,98 mm (dibulatkan 98 mm).</p>
<h4>Batas Cakupan</h4><p>Perbedaan Proyeksi (2.B); ke 2.C.</p>
<h4>Keterkaitan</h4><p>2.A ke 2.C. <strong>Sumber:</strong> ISO 5456-3:1996, Klausul 5.1; Giesecke et al., ed.15, Bab 15.</p>
<h4>Kesalahan umum</h4><p>Mencampur ukuran 0,8165 dan ukuran 1:1 dalam satu gambar yang sama hingga fitur berlubang tidak pas dengan kotaknya.</p>
</details>
<details><summary><h3>C. Garis Isometrik vs Garis Non-Isometrik dan Aturan Pengukurannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu bedakan garis yang sejajar sumbu isometrik dan garis miring non-isometrik yang panjangnya tidak boleh diukur langsung.</p>
<h4>Poin bahasan</h4><ul><li>Garis isometrik: sejajar salah satu dari tiga sumbu (skala seragam, bisa diukur langsung).</li><li>Garis non-isometrik: tidak sejajar ketiga sumbu (mengalami distorsi panjang bervariasi).</li><li>Cara menggambar garis non-isometrik: tentukan kedua titik ujungnya lewat koordinat sumbu X, Y, Z lalu hubungkan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pengukuran langsung sepanjang garis hanya sah dilakukan pada garis isometrik (yang sejajar X, Y, atau Z). Garis miring atau talang sudut (garis non-isometrik) mengalami pemendekan atau pemanjangan yang berbeda dari 0,8165 atau 1,0.</p>
<h4>Rumus &amp; prosedur</h4><p>Metode koordinat ujung: bagi menggambar bidang miring dari titik A ke titik B, ukur jarak dx, dy, dz dari tampak 2D di sumbu X, Y, Z guna menemukan titik A dan B, lalu tarik garis lurus AB.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Sebuah balok memiliki bidang miring dengan sudut 45 derajat di tampak depan (panjang datar 30 mm, tinggi tegak 30 mm, panjang sisi miring sejati 42,43 mm). Pada gambar isometrik 1:1, kita ukur 30 mm di sumbu X dan 30 mm di sumbu Z, lalu hubungkan ujungnya—panjang garis miring di gambar isometrik akan terukur 51,96 mm (diagonal miring ke atas) atau 30 mm (diagonal mendatar), BUKAN 42,43 mm. <strong>Latihan:</strong> Mengapa garis non-isometrik tidak boleh diukur langsung dengan penggaris di isometrik? <strong>Kunci:</strong> Karena faktor skalanya bergantung pada sudut garis ke bidang gambar; letaknya harus ditemukan melalui koordinat titik ujungnya di sumbu isometrik.</p>
<h4>Batas Cakupan</h4><p>Garis Isometrik vs Garis (2.C); ke 2.D.</p>
<h4>Keterkaitan</h4><p>2.B ke 2.D. <strong>Sumber:</strong> Giesecke et al., ed.15, Bab 15; Bertoline et al., ed.4, Bab 15.</p>
<h4>Kesalahan umum</h4><p>Mengukur panjang sisi miring 42,43 mm langsung dengan penggaris di atas garis miring isometrik hingga ujung balok tidak bertemu.</p>
</details>
<details><summary><h3>D. Pengukuran Sudut pada Bidang Isometrik dengan Metode Offset Koordinat</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memindahkan sudut dari gambar ortogonal ke gambar isometrik tanpa memakai busur derajat langsung pada bidang gambar.</p>
<h4>Poin bahasan</h4><ul><li>Sudut pada benda nyata (misal 30, 45, 60 derajat) terdistorsi pada bidang isometrik.</li><li>Busur derajat tidak boleh dipakai langsung di atas bidang miring isometrik.</li><li>Konversi sudut menjadi jarak offset dx dan dy memakai tangen sudut.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Karena bidang isometrik miring ke bidang gambar, sudut 90 derajat antar-sumbu tampak 120 derajat atau 60 derajat. Oleh karena itu, sudut apa pun di gambar ortogonal harus dikonversi menjadi jarak koordinat linier (offset) sebelum dipindahkan ke isometrik.</p>
<h4>Rumus &amp; prosedur</h4><p>Rumus offset: bagi sudut alpha ke sumbu X sepanjang jarak alas L, hitung tinggi tegak h = L * tan(alpha), lalu ukur L pada sumbu X isometrik dan h pada sumbu Z isometrik.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Sebuah lereng memiliki sudut 35 derajat pada panjang dasar L = 50 mm di tampak depan. Tinggi lereng dihitung h = 50 * tan(35) = 50 * 0,7002 = 35,01 mm. Pada isometrik, ukur 50 mm di sumbu X dan 35 mm vertikal di sumbu Z, lalu hubungkan titiknya. <strong>Latihan:</strong> Sebuah talang memiliki sudut 60 derajat ke alas horizontal dengan panjang alas 20 mm. Berapa tinggi vertikal yang harus diukur pada sumbu Z isometrik? <strong>Kunci:</strong> h = 20 × tan(60°) = 20 × 1,732 = 34,64 mm.</p>
<h4>Batas Cakupan</h4><p>Pengukuran Sudut pada (2.D); ke 2.E.</p>
<h4>Keterkaitan</h4><p>2.C ke 2.E. <strong>Sumber:</strong> Madsen & Madsen, ed.6, Bab 15; Simmons, Maguire & Phelps, ed.5, Bab 6.</p>
<h4>Kesalahan umum</h4><p>Meletakkan busur derajat langsung di atas kertas dan mengukur 35 derajat dari garis miring sumbu X isometrik.</p>
</details>
<details><summary><h3>E. Orientasi Isometrik Alternatif: Sumbu Terbalik (Reversed Axis) bagi Sisi Bawah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memakai orientasi sumbu isometrik terbalik saat detail terpenting berada di bagian bawah benda.</p>
<h4>Poin bahasan</h4><ul><li>Sumbu Z mengarah ke bawah (atau sumbu X dan Y miring 30 derajat ke bawah).</li><li>Menampilkan permukaan bawah alih-alih permukaan atas.</li><li>Penerapan pada pelat pemasangan langit-langit atau bagian bawah kepala mesin.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Dalam posisi standar, isometrik menampilkan tampak depan, samping, dan atas. Apabila fitur krusial (seperti lubang baut dudukan atau ceruk bawah) terletak di sisi bawah benda, sumbu isometrik dibalik (reversed axis) hingga sumbu X dan Y miring 30 derajat ke bawah.</p>
<h4>Rumus &amp; prosedur</h4><p>Pada orientasi terbalik, sumbu Z tetap vertikal, sementara garis dasar kiri dan kanan turun 30 derajat ke bawah dari titik puncak depan.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Sebuah braket gantung plafon memiliki alur pengunci dan 4 lubang counterbore di sisi bawah pelatnya. Dengan memakai sumbu isometrik terbalik, permukaan bawah pelat dan counterbore terlihat utuh tanpa tersembunyi. <strong>Latihan:</strong> Kapan sumbu isometrik terbalik (reversed axis) lebih baik digunakan daripada orientasi isometrik standar? <strong>Kunci:</strong> Ketika fitur utama atau detail fungsional benda berada di sisi bawah benda hingga perlu diperlihatkan langsung dari bawah.</p>
<h4>Batas Cakupan</h4><p>Orientasi Isometrik (2.E); ke 2.F.</p>
<h4>Keterkaitan</h4><p>2.D ke 2.F. <strong>Sumber:</strong> Giesecke et al., ed.15, Bab 15.</p>
<h4>Kesalahan umum</h4><p>Menggambar isometrik standar lalu memakai banyak garis putus-putus di bagian bawah hingga detail bawah sulit dipahami.</p>
</details>
<details><summary><h3>F. Penggunaan Garis Tersembunyi pada Gambar Isometrik</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menerapkan aturan penghilangan garis tersembunyi di gambar aksonometri sesuai ISO 5456-3.</p>
<h4>Poin bahasan</h4><ul><li>Garis tersembunyi (02.1) pada umumnya dihilangkan seluruhnya di isometrik.</li><li>Pengecualian hanya jika satu fitur belakang krusial tidak bisa dijelaskan tanpa garis putus-putus.</li><li>Alternatif terbaik bagi rongga dalam: potongan isometrik (Bab 9).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Menurut ISO 5456-3 dan praktik umum gambar piktorial, garis tepi tersembunyi (02.1) sebaiknya dihilangkan karena menumpuknya garis putus-putus di tiga sumbu membuat gambar 3D sangat membingungkan.</p>
<h4>Rumus &amp; prosedur</h4><p>Aturan pengganti: jika fitur internal harus diperlihatkan di gambar piktorial, gunakan potongan isometrik (isometric section) daripada menggambar garis putus-putus.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Sebuah blok berlubang tiga arah jika digambar dengan seluruh garis tersembunyi akan memunculkan 18 garis putus-putus saling silang. Dengan menghilangkan garis tersembunyi, gambar tampak bersih; bagi memperlihatkan kedalaman lubang, dipakai potongan seperempat isometrik. <strong>Latihan:</strong> Mengapa garis tersembunyi (02.1) pada umumnya tidak digambar pada proyeksi isometrik? <strong>Kunci:</strong> Karena garis-garis tersembunyi yang saling bertumpuk di ruang 3D merusak ilusi kedalaman visual dan menyulitkan pembacaan.</p>
<h4>Batas Cakupan</h4><p>Penggunaan Garis (2.F); ke Bab 3.</p>
<h4>Keterkaitan</h4><p>2.E ke Bab 3. <strong>Sumber:</strong> ISO 5456-3:1996, Klausul 4; Bertoline et al., ed.4, Bab 15.</p>
<h4>Kesalahan umum</h4><p>Membiarkan tampilan wireframe atau seluruh garis tersembunyi aktif saat mengekspor pandangan isometrik dari CAD.</p>
</details>
</details>
<details>
<summary><h2>Bab 3: Proyeksi Dimetrik dan Trimetrik serta Kapan Dipilih atas Isometrik</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas proyeksi dimetrik standar ISO 5456-3 Klausul 5.2 (sudut 7°/42° dan rasio skala 1/2 : 1 : 1) serta proyeksi trimetrik.</p>
<details><summary><h3>A. Prinsip Proyeksi Dimetrik ISO 5456-3 (Sudut 7°11' dan 41°25')</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu kuasai geometri sumbu dimetrik standar ISO 5456-3 dan rasio skala 1/2 : 1 : 1.</p>
<h4>Poin bahasan</h4><ul><li>Sudut sumbu X: 41°25' (praktis 42°) miring dari horizontal; sudut sumbu Y: 7°11' (praktis 7°).</li><li>Sumbu Z tetap vertikal 90 derajat.</li><li>Rasio skala terproyeksi: u_x' : u_y' : u_z' = 1/2 : 1 : 1.</li></ul>
<h4>Definisi &amp; notasi</h4><p>ISO 5456-3:1996 Klausul 5.2 menetapkan proyeksi dimetrik standar ketika satu muka benda (wajah Y-Z) memiliki kepentingan visual utama dibandingkan kedua muka lainnya.</p>
<h4>Rumus &amp; prosedur</h4><p>Nilai eksak rasio: dua sumbu (Y dan Z) memakai skala penuh 1:1 (nilai terproyeksi sebenarnya u_y' = u_z' = 0,9428) dan sumbu ketiga (X) menyusut menjadi setengahnya (u_x' = 0,4714), hingga rasio skalanya tepat 1/2 : 1 : 1.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Sebuah lemari kontrol listrik berukuran panjang (Y) = 800 mm, tinggi (Z) = 1.200 mm, dan kedalaman (X) = 400 mm digambar dengan dimetrik ISO skala gambar 1:10. Muka depan digambar selebar 80 mm (miring 7° ke kanan) dan setinggi 120 mm (vertikal), sementara kedalaman ke kiri (miring 42°) digambar setengah skala yaitu 400 / 10 * 0,5 = 20 mm. <strong>Latihan:</strong> Pada proyeksi dimetrik standar ISO 5456-3, berapa sudut kedua sumbu horizontal ke garis mendatar dan berapa rasio skalanya? <strong>Kunci:</strong> Sumbu satu miring ~7° (eksak 7°11') dengan skala 1, sumbu lainnya miring ~42° (eksak 41°25') dengan skala 1/2, dan sumbu vertikal Z berskala 1.</p>
<h4>Batas Cakupan</h4><p>Prinsip Proyeksi (3.A); ke 3.B.</p>
<h4>Keterkaitan</h4><p>Bab 2 ke 3.B; bagi Buku 16–21. <strong>Sumber:</strong> ISO 5456-3:1996, Klausul 5.2; DIN 5-10.</p>
<h4>Kesalahan umum</h4><p>Memakai skala 1:1 pada ketiga sumbu dimetrik 7°/42° hingga kedalaman benda tampak memanjang tidak wajar.</p>
</details>
<details><summary><h3>B. Proyeksi Dimetrik vs Isometrik: Keuntungan Penonjolan Muka Utama</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membandingkan efek visual proyeksi dimetrik ke isometrik pada benda memanjang.</p>
<h4>Poin bahasan</h4><ul><li>Dimetrik menonjolkan wajah depan yang kaya detail (misal panel instrumen atau sisi mesin).</li><li>Isometrik memberi bobot visual yang sama persis pada ketiga sisi (atas, kiri, kanan).</li><li>Penghindaran simetri visual palsu (optical illusion) yang kadang muncul pada isometrik.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Proyeksi isometrik memiliki kelemahan optik pada kubus atau komponen bersudut simetris tertentu karena rusuk belakang tepat berimpit dengan rusuk depan pada diagonal ruang. Dimetrik memecah simetri palsu.</p>
<h4>Rumus &amp; prosedur</h4><p>Keputusan pilih: gunakan dimetrik jika 70% fitur penting komponen terletak pada satu bidang muka utama (Y-Z), dan gunakan isometrik jika fitur tersebar seimbang di tiga bidang.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Sebuah rumah panel kontrol CNC memiliki banyak tombol dan layar di muka depan, sementara sisi samping kiri hanya berupa pelat ventilasi polos. Dengan dimetrik 7°/42°, muka depan tampil luas dan dominan hampir tanpa distorsi, jauh lebih informatif daripada isometrik 30°/30°. <strong>Latihan:</strong> Masalah visual apa pada isometrik yang bisa dihindari dengan memakai proyeksi dimetrik atau trimetrik? <strong>Kunci:</strong> Berimpitnya dua garis rusuk yang berseberangan secara diagonal pada benda simetris (simetri visual palsu) serta tampilan muka utama yang terlalu miring.</p>
<h4>Batas Cakupan</h4><p>Proyeksi Dimetrik vs (3.B); ke 3.C.</p>
<h4>Keterkaitan</h4><p>3.A ke 3.C. <strong>Sumber:</strong> ISO 5456-3:1996, Klausul 5.1 & 5.2; Simmons, Maguire & Phelps, ed.5, Bab 6.</p>
<h4>Kesalahan umum</h4><p>Menggunakan dimetrik pada komponen kubik kecil padahal susunan isometrik jauh lebih cepat dan mudah dibaca.</p>
</details>
<details><summary><h3>C. Konstruksi Elips pada Bidang Dimetrik ISO 5456-3</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu kuasai perbedaan orientasi dan rasio sumbu elips pada ketiga bidang dimetrik.</p>
<h4>Poin bahasan</h4><ul><li>Bidang Y-Z (muka utama, skala 1:1): elips mendekati lingkaran penuh (rasio sumbu minor/mayor ~0,94).</li><li>Bidang X-Z dan X-Y (melibatkan sumbu 1/2): elips jauh lebih pipih (rasio sumbu minor/mayor ~0,33).</li><li>Pemasangan sumbu mayor elips tegak lurus ke sumbu koordinat yang tidak berada pada bidang.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pada dimetrik ISO 5456-3, lingkaran pada ketiga bidang terproyeksi elips dengan tingkat kegepengan berbeda: elips pada muka utama Y-Z nyaris bulat (sumbu mayor 1,00 dan minor 0,94 dalam satuan tereduksi), sementara pada bidang X-Y dan X-Z jauh lebih pipih.</p>
<h4>Rumus &amp; prosedur</h4><p>Aturan umum aksonometri ortogonal: sumbu pendek (minor axis) sebuah elips selalu sejajar dengan sumbu koordinat yang tegak lurus ke bidang lingkaran.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada rumah panel berlubang kipas berdiameter 100 mm di muka utama Y-Z, elips dimetriknya tampak hampir bulat (sumbu mayor ≈ 100 mm, minor ≈ 94 mm di gambar 1:1), sementara lubang berdiameter 100 mm di sisi samping X-Z tampak pipih dengan lebar minor ≈ 33 mm. <strong>Latihan:</strong> Pada proyeksi dimetrik ISO 5456-3, bidang mana yang menampilkan bentuk lingkaran paling mendekati lingkaran sejati? <strong>Kunci:</strong> Bidang muka utama Y-Z (yang kedua sumbunya berskala 1:1 dan sumbu satunya miring 7°).</p>
<h4>Batas Cakupan</h4><p>Konstruksi Elips pada (3.C); ke 3.D.</p>
<h4>Keterkaitan</h4><p>3.B ke 3.D. <strong>Sumber:</strong> ISO 5456-3:1996, Gambar 8; Giesecke et al., ed.15, Bab 15.</p>
<h4>Kesalahan umum</h4><p>Memakai mal elips isometrik standar (35°16') bagi menggambar lubang pada bidang dimetrik 7°/42°.</p>
</details>
<details><summary><h3>D. Prinsip Proyeksi Trimetrik: Tiga Sudut dan Tiga Skala Berbeda</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu uraikan konsep proyeksi trimetrik beserta kegunaan utamanya di ilustrasi CAD dan katalog teknis.</p>
<h4>Poin bahasan</h4><ul><li>Ketiga sumbu memiliki sudut berbeda ke bidang gambar.</li><li>Ketiga sumbu memiliki tiga faktor pemendekan skala berbeda (u_x' != u_y' != u_z').</li><li>Kebebasan memutar kamera CAD ke sudut terbaik tanpa terikat simetri 30°/30°.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Proyeksi trimetrik adalah bentuk paling umum dari aksonometri ortogonal di mana pengamat memutar benda pada dua sumbu sembarang agar ketiga bidangnya terlihat dengan proporsi yang paling alami.</p>
<h4>Rumus &amp; prosedur</h4><p>Meskipun susunan manual trimetrik lambat karena membutuhkan tiga skala pengukuran berbeda, seluruh perangkat lunak CAD 3D modern mampu menghasilkan pandangan trimetrik seketika.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada ilustrasi produk mesin CNC 5-sumbu di katalog pemasaran, desainer memilih orientasi trimetrik (misal putaran horizontal 25° dan elevasi 18°) agar pintu depan, panel samping, dan atap mesin terlihat alami tanpa garis rusuk saling menutupi. <strong>Latihan:</strong> Mengapa proyeksi trimetrik jarang digambar secara manual dengan tangan tetapi sangat umum dipakai dalam tampilan CAD 3D? <strong>Kunci:</strong> Karena gambar manual butuh tiga skala pemendekan yang berbeda dan susunan elips yang rumit, sementara CAD 3D menghitung proyeksinya secara otomatis.</p>
<h4>Batas Cakupan</h4><p>Prinsip Proyeksi (3.D); ke 3.E.</p>
<h4>Keterkaitan</h4><p>3.C ke 3.E. <strong>Sumber:</strong> Bertoline et al., ed.4, Bab 15; Giesecke et al., ed.15, Bab 15.</p>
<h4>Kesalahan umum</h4><p>Mencoba menggambar trimetrik dengan penggaris manual bagi sketsa lapangan padahal tidak memiliki tiga skala penggaris berbeda.</p>
</details>
<details><summary><h3>E. Perbandingan Ringkas Skala, Sudut, dan Kasus Pakai Isometrik vs Dimetrik vs Trimetrik</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengevaluasi dan membandingkan ketiga metode aksonometri ortogonal dalam satu kerangka keputusan.</p>
<h4>Poin bahasan</h4><ul><li>Isometrik: 30°/30°/90°, skala 1:1:1 (atau 0,8165 seragam) — terbaik bagi umum.</li><li>Dimetrik: 7°/42°/90°, skala 1/2:1:1 — terbaik bagi menonjolkan muka depan.</li><li>Trimetrik: sudut bebas, 3 skala berbeda — terbaik bagi ilustrasi bebas bentrok garis di CAD.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kesesuaian metode aksonometri bergantung pada alat gambar (manual vs CAD), distribusi fitur pada ketiga wajah benda, dan audiens dokumen.</p>
<h4>Rumus &amp; prosedur</h4><p>Aturan praktis: gunakan isometrik bagi 85% sketsa dan gambar manual mekanik; beralih ke dimetrik jika sisi depan jauh lebih padat fitur; serahkan trimetrik bagi ekspor pandangan CAD.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Sebuah tim teknik memilih isometrik bagi sketsa tangan perakitan di bengkel (waktu gambar 5 menit), dimetrik bagi gambar instalasi lemari sakelar dinding, dan trimetrik bagi render katalog CAD. <strong>Latihan:</strong> Jika sebuah gambar piktorial memiliki sumbu X miring 7°, sumbu Y miring 42°, dan skala kedalaman sumbu Y setengah dari skala tinggi, apakah gambar itu boleh disebut isometrik? <strong>Kunci:</strong> Tidak boleh; itu adalah proyeksi dimetrik (ISO 5456-3 Klausul 5.2).</p>
<h4>Batas Cakupan</h4><p>Perbandingan Ringkas (3.E); ke Bab 4.</p>
<h4>Keterkaitan</h4><p>3.D ke Bab 4. <strong>Sumber:</strong> ISO 5456-3:1996, Klausul 5; Giesecke et al., ed.15, Bab 15.</p>
<h4>Kesalahan umum</h4><p>Menggunakan istilah 'isometrik' secara keliru bagi menyebut semua gambar 3D piktorial termasuk dimetrik dan trimetrik.</p>
</details>
</details>
<details>
<summary><h2>Bab 4: Proyeksi Miring Cavalier dan Cabinet bagi Benda Berkedalaman Jelas</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas proyeksi miring (oblique projection) menurut ISO 5456-3 Klausul 5.3, termasuk perbedaan proyeksi Cavalier dan Cabinet.</p>
<details><summary><h3>A. Prinsip Proyeksi Miring (Oblique): Bidang Depan Sejajar Bidang Gambar</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu uraikan mekanisme proyeksi miring di mana sinar proyektor menumbuk bidang gambar secara miring (tidak 90 derajat).</p>
<h4>Poin bahasan</h4><ul><li>Bidang depan (X-Z) diletakkan sejajar bidang gambar hingga tampil dalam bentuk dan ukuran sejati.</li><li>Sumbu kedalaman (Y) ditarik miring ke belakang pada sudut konvensional 45° (atau 30°/60°).</li><li>Lingkaran pada muka depan tetap berbentuk lingkaran sempurna tanpa elips.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Proyeksi miring (oblique axonometry, ISO 5456-3 Klausul 5.3) menempatkan muka utama benda sejajar dengan bidang gambar dan memakai sinar proyektor miring ke bidang gambar bagi memperlihatkan sisi samping dan atas.</p>
<h4>Rumus &amp; prosedur</h4><p>Keunggulan geometris: seluruh sudut 90° dan lingkaran pada bidang depan X-Z tidak mengalami distorsi sama sekali, hingga bisa digambar persis seperti tampak depan ortogonal.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Sebuah pelat engkol dengan 3 lingkaran dan 2 busur tangensial di muka depan digambar dalam proyeksi miring. Bagian depan digambar memakai jangka lingkaran murni dengan radius R25 dan R15 dalam waktu kurang dari 2 menit. <strong>Latihan:</strong> Apa keunggulan terbesar proyeksi miring dibandingkan proyeksi isometrik bagi benda dengan banyak lingkaran di satu sisi? <strong>Kunci:</strong> Sisi yang penuh lingkaran diletakkan sejajar bidang gambar (sebagai muka depan) hingga digambar lingkaran utuh memakai jangka, bukan elips.</p>
<h4>Batas Cakupan</h4><p>Prinsip Proyeksi Miring (4.A); ke 4.B.</p>
<h4>Keterkaitan</h4><p>Bab 3 ke 4.B; bagi Buku 16–21. <strong>Sumber:</strong> ISO 5456-3:1996, Klausul 5.3; Giesecke et al., ed.15, Bab 15.</p>
<h4>Kesalahan umum</h4><p>Menggambar muka utama yang tidak punya kurva di depan, sementara sisi penuh lingkaran diletakkan di bidang samping yang miring.</p>
</details>
<details><summary><h3>B. Proyeksi Cavalier: Skala Penuh 1:1:1 dan Efek Distorsi Kedalaman</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menggambar proyeksi Cavalier (u_x' = u_y' = u_z' = 1) dan uraikan kapan distorsi visualnya muncul.</p>
<h4>Poin bahasan</h4><ul><li>Sudut sumbu surut konvensional: 45° (ISO 5456-3 Klausul 5.3.1).</li><li>Faktor pemendekan kedalaman = 1,0 (ukuran kedalaman digambar penuh 100%).</li><li>Efek optik: benda kubik tampak terlalu panjang atau memanjang ke belakang.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Proyeksi Cavalier adalah jenis proyeksi miring dengan rasio skala identik pada ketiga sumbunya (u_x' = u_y' = u_z' = 1) dan sudut sumbu surut baku 45 derajat ke horizontal menurut ISO 5456-3 Klausul 5.3.1.</p>
<h4>Rumus &amp; prosedur</h4><p>Rumus titik Cavalier (bidang depan X-Z, sumbu surut Y bersudut alpha = 45°): X_gambar = x + y*cos(45°); Z_gambar = z + y*sin(45°).</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Sebuah kubus 50 x 50 x 50 mm digambar dalam Cavalier 45°. Sisi depan berukuran 50 x 50 mm dan garis kedalaman miring 45° ke kanan atas digambar sepanjang 50 mm penuh. Secara visual kubus tampak agak memanjang ke belakang seperti balok 50 x 70 x 50 mm. <strong>Latihan:</strong> Pada proyeksi Cavalier menurut ISO 5456-3, berapa besar sudut sumbu kedalaman dan faktor skalanya? <strong>Kunci:</strong> Sudut konvensional 45° dan faktor skala 1,0 (1:1:1 penuh di ketiga sumbu).</p>
<h4>Batas Cakupan</h4><p>Proyeksi Cavalier: Skala (4.B); ke 4.C.</p>
<h4>Keterkaitan</h4><p>4.A ke 4.C. <strong>Sumber:</strong> ISO 5456-3:1996, Klausul 5.3.1; Wikipedia/Textbooks on Oblique Projection.</p>
<h4>Kesalahan umum</h4><p>Menggunakan proyeksi Cavalier bagi benda yang sangat panjang ke belakang (misal batang 300 mm) hingga tampak seperti terdistorsi ekstrem.</p>
</details>
<details><summary><h3>C. Proyeksi Cabinet: Faktor Reduksi 0,5 bagi Proporsi Alami</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menerapkan faktor reduksi 0,5 pada sumbu kedalaman dalam proyeksi Cabinet (ISO 5456-3 Klausul 5.3.2).</p>
<h4>Poin bahasan</h4><ul><li>Sudut sumbu surut konvensional 45° (atau 30°/60°).</li><li>Faktor pemendekan kedalaman = 0,5 (panjang kedalaman digambar setengah ukuran asli).</li><li>Hasil visual tampak jauh lebih proporsional dan alami daripada Cavalier.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Proyeksi Cabinet (ISO 5456-3 Klausul 5.3.2) menyempurnakan proyeksi Cavalier dengan mereduksi skala pada sumbu kedalaman sebesar faktor 1/2 (0,5) hingga ilusi optik pemanjangan ke belakang hilang.</p>
<h4>Rumus &amp; prosedur</h4><p>Rumus titik Cabinet (sumbu surut Y bersudut alpha = 45°): X_gambar = x + 0,5*y*cos(45°); Z_gambar = z + 0,5*y*sin(45°).</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Kubus 50 x 50 x 50 mm yang sama kini digambar dalam proyeksi Cabinet 45°: muka depan tetap 50 x 50 mm, sementara garis kedalaman miring 45° digambar sepanjang 0,5 × 50 = 25 mm. Kubus langsung terlihat proporsional seperti kubus sejati. <strong>Latihan:</strong> Sebuah balok tebal 80 mm memiliki lubang di tengah ketebalannya. Berapa panjang jarak pusat lubang dari muka depan yang harus digambar pada sumbu surut proyeksi Cabinet? <strong>Kunci:</strong> Jarak asli 40 mm dikalikan faktor reduksi 0,5 = 20 mm di di sumbu miring 45°.</p>
<h4>Batas Cakupan</h4><p>Proyeksi Cabinet: Faktor (4.C); ke 4.D.</p>
<h4>Keterkaitan</h4><p>4.B ke 4.D. <strong>Sumber:</strong> ISO 5456-3:1996, Klausul 5.3.2; Giesecke et al., ed.15, Bab 15.</p>
<h4>Kesalahan umum</h4><p>Lupa membagi dua dimensi fitur (seperti jarak lubang dari muka depan) di di sumbu kedalaman di gambar Cabinet.</p>
</details>
<details><summary><h3>D. Empat Arah Proyeksi Miring dan Pemilihan Orientasi Benda Terbaik</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memilih satu dari empat arah sumbu surut (kanan-atas, kiri-atas, kanan-bawah, kiri-bawah) serta arah sumbu terpanjang benda.</p>
<h4>Poin bahasan</h4><ul><li>Empat kuadran arah sumbu surut 45° (ISO 5456-3 Gambar 10).</li><li>Aturan 1: Letakkan sisi dengan fitur lingkaran/kurva terbanyak sejajar bidang gambar (depan).</li><li>Aturan 2: Letakkan dimensi terpanjang sejajar sumbu horizontal X bagi meminimalkan distorsi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>ISO 5456-3 Gambar 10 memperlihatkan empat kemungkinan arah sumbu surut (kanan-atas bagi melihat sisi atas dan kanan, kiri-atas bagi atas dan kiri, serta bawah bagi menampilkan sisi bawah).</p>
<h4>Rumus &amp; prosedur</h4><p>Aturan komposisi: jika benda memiliki bentuk panjang tanpa kurva di kedua sisi, tempatkan dimensi terpanjang sejajar bidang gambar depan agar tidak ikut terdistorsi.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Sebuah silinder panjang 200 mm dan diameter 40 mm harus digambar miring: jika lingkaran 40 mm ditaruh di depan dan panjang 200 mm menjorok ke belakang (45°), tampak Cavaliernya aneh memanjang. Dengan meletakkan dimensi 200 mm horizontal dan memakai Cabinet (kedalaman 40 mm menjadi 20 mm) atau isometrik, proporsinya jauh lebih baik. <strong>Latihan:</strong> Apa dua aturan utama saat mengorientasikan komponen pada proyeksi miring? <strong>Kunci:</strong> (1) Letakkan muka dengan lingkaran atau profil lengkung terbanyak sejajar bidang gambar depan, dan (2) letakkan dimensi terpanjang benda sejajar bidang gambar depan (bukan ke sumbu surut) bila memungkinkan.</p>
<h4>Batas Cakupan</h4><p>Empat Arah Proyeksi (4.D); ke 4.E.</p>
<h4>Keterkaitan</h4><p>4.C ke 4.E. <strong>Sumber:</strong> ISO 5456-3:1996, Gambar 10; Madsen & Madsen, ed.6, Bab 15.</p>
<h4>Kesalahan umum</h4><p>Menaruh dimensi terpanjang ke arah sumbu surut 45° pada proyeksi Cavalier hingga gambar tampak sangat miring dan terpelintir.</p>
</details>
<details><summary><h3>E. Menggambar Lingkaran dan Busur pada Sisi Samping/Atas Proyeksi Miring</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengonstruksi lingkaran di sisi samping atau sisi atas pada proyeksi Cavalier/Cabinet dengan metode 4-pusat atau koordinat.</p>
<h4>Poin bahasan</h4><ul><li>Pada bidang depan (X-Z): lingkaran digambar langsung dengan jangka.</li><li>Pada bidang atas (X-Y) atau samping (Y-Z) Cavalier (skala 1:1): metode ketupat 4-pusat masih berlaku.</li><li>Pada bidang atas/samping Cabinet (skala 0,5): wajib memakai metode titik koordinat (offset) bagi buat elips miring.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Meskipun muka depan pada proyeksi miring bebas elips, lingkaran yang kebetulan berada di sisi atas atau sisi samping terproyeksi elips. Pada Cavalier (bujur sangkar tergambar ketupat sama sisi), susunan 4-pusat bisa dipakai; pada Cabinet (sisi tidak sama panjang), wajib memakai metode plot titik koordinat.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur plot titik Cabinet: buat lingkaran referensi pada bujur sangkar bantu, bagi menjadi 8 atau 12 titik berjarak x dan y, lalu pindahkan x penuh dan 0,5*y ke di sumbu surut.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Sebuah lubang berdiameter 40 mm berada di permukaan atas pelat yang digambar dalam Cabinet 45°. Dengan membagi lingkaran atas menjadi 8 titik (offset y = +-20 mm menjadi +-10 mm di sumbu 45°), kurva elips digambar mulus dengan mal kurva (French curve). <strong>Latihan:</strong> Mengapa susunan elips 4-pusat tidak bisa diterapkan langsung pada bidang samping proyeksi Cabinet? <strong>Kunci:</strong> Karena sumbu kedalaman Cabinet dipendekkan 0,5 hingga kotak batas lingkaran berbentuk jajar genjang tidak sama sisi, bukan ketupat sama sisi.</p>
<h4>Batas Cakupan</h4><p>Menggambar Lingkaran dan (4.E); ke 4.F.</p>
<h4>Keterkaitan</h4><p>4.D ke 4.F. <strong>Sumber:</strong> Giesecke et al., ed.15, Bab 15.</p>
<h4>Kesalahan umum</h4><p>Memaksakan susunan elips 4-pusat isometrik pada kotak jajar genjang Cabinet yang sisinya 40 x 20 mm (tidak sama sisi).</p>
</details>
<details><summary><h3>F. Proyeksi Planometrik (Planometric Axonometry) pada Tata Letak Pabrik</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengenali proyeksi planometrik (ISO 5456-3 Klausul 5.3.3) bagi denah ruang mesin dan pipa.</p>
<h4>Poin bahasan</h4><ul><li>Bidang horizontal (denah lantai X-Y) sejajar bidang gambar tanpa distorsi.</li><li>Denah diputar 30° atau 45°, sementara ketinggian vertikal Z ditarik tegak lurus.</li><li>Kegunaan pada tata letak instalasi perpipaan dan lantai bengkel.</li></ul>
<h4>Definisi &amp; notasi</h4><p>ISO 5456-3 Klausul 5.3.3 mendefinisikan planometric axonometry proyeksi miring di mana bidang gambar sejajar dengan bidang koordinat horizontal (denah lantai).</p>
<h4>Rumus &amp; prosedur</h4><p>Pada planometrik, seluruh ukuran panjang dan lebar lantai serta sudut ruang pada denah tetap 1:1 tanpa distorsi, sementara tinggi dinding/mesin ditarik vertikal ke atas (skala 1:1 atau 2/3).</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk menggambarkan tata letak 4 mesin bubut dan jalur pipa udara tekan di ruang bengkel 12 x 8 m, denah lantai diputar 30°/60° skala 1:100 dengan sudut ruang tetap 90°, lalu tinggi mesin dan pipa dinaikkan vertikal sesuai skala. <strong>Latihan:</strong> Bidang mana yang dipertahankan sejajar bidang gambar (tanpa distorsi sudut) pada proyeksi planometrik menurut ISO 5456-3? <strong>Kunci:</strong> Bidang horizontal (bidang denah X-Y).</p>
<h4>Batas Cakupan</h4><p>Proyeksi Planometrik (4.F); ke Bab 5.</p>
<h4>Keterkaitan</h4><p>4.E ke Bab 5. <strong>Sumber:</strong> ISO 5456-3:1996, Klausul 5.3.3.</p>
<h4>Kesalahan umum</h4><p>Menyebut denah miring 45°/45° bertinggi vertikal gambar isometrik padahal sudut sudut lantainya tetap 90°.</p>
</details>
</details>
<details>
<summary><h2>Bab 5: Sketsa Teknik Proporsional tanpa Alat Presisi di Atas Kertas Bergaris</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas teknik sketsa tangan bebas (freehand technical sketching) memakai kertas kotak, kertas isometrik, dan teknik proporsi visual.</p>
<details><summary><h3>A. Fungsi Sketsa Teknik di Bengkel, Lapangan, dan Fase Ideasi Desain</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu uraikan peran krusial sketsa tangan bebas proporsional dalam komunikasi rekayasa cepat.</p>
<h4>Poin bahasan</h4><ul><li>Menangkap geometri komponen rusak di lapangan bagi penggantian suku cadang (reverse engineering).</li><li>Eksplorasi cepat alternatif konsep desain sebelum masuk ke CAD 3D.</li><li>Prinsip utama: proporsional secara visual meski digambar tanpa penggaris.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Sketsa teknik bebas (freehand sketching) bukan gambar kasar tanpa aturan, melainkan representasi grafis yang menjaga proporsi rasio panjang-lebar-tinggi dan kesejajaran sumbu tanpa bantuan penggaris atau jangka.</p>
<h4>Rumus &amp; prosedur</h4><p>Standar sketsa bengkel yang baik: garis susunan tipis, garis benda tegas, sumbu sejajar konsisten, dan proporsi antar-fitur mendekati rasio ukuran aslinya (deviasi < 10%).</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Saat mesin konveyor mengalami patah poros penggerak di pabrik, insinyur membuat sketsa isometrik tangan bebas pada buku catatan kotak 5 mm lengkap dengan ukuran kaliper kasar dalam 10 menit sebelum membuat gambar kerja resmi. <strong>Latihan:</strong> Apa dua syarat utama agar sketsa teknik tangan bebas di lapangan tetap layak menjadi dasar gambar kerja? <strong>Kunci:</strong> (1) Proporsi relatif antar-dimensi benda akurat secara visual, dan (2) garis sumbu serta tepi sejajar konsisten menurut aturan proyeksi.</p>
<h4>Batas Cakupan</h4><p>Fungsi Sketsa Teknik di (5.A); ke 5.B.</p>
<h4>Keterkaitan</h4><p>Bab 4 ke 5.B; bagi Buku 16–21. <strong>Sumber:</strong> Giesecke et al., ed.15, Bab 3; Bertoline et al., ed.4, Bab 3.</p>
<h4>Kesalahan umum</h4><p>Menggambar sketsa yang rasio panjang dan tingginya jauh melenceng (misal komponen 100 x 20 mm digambar hampir bujur sangkar).</p>
</details>
<details><summary><h3>B. Teknik Menggambar Garis Lurus, Garis Sejajar, dan Sudut 30° Tanpa Penggaris</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu melatih kontrol tangan bagi menarik garis lurus panjang, sejajar, dan bersudut 30° .</p>
<h4>Poin bahasan</h4><ul><li>Teknik titik bidik: tandai titik awal dan akhir, lalu arahkan pandangan mata ke titik akhir saat menggerakkan pensil.</li><li>Penggunaan gerakan lengan bawah/bahu bagi garis panjang dan pergelangan tangan bagi garis pendek.</li><li>Pembagian ruang kertas atau sudut siku 90° menjadi tiga bagian sama (masing-masing 30°).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kunci garis lurus tangan bebas yang tidak melengkung adalah memusatkan pandangan mata pada titik tujuan (bukan pada ujung pensil) dan mengunci pergelangan tangan saat menggeser lengan.</p>
<h4>Rumus &amp; prosedur</h4><p>Trik sudut 30° tanpa busur: dari garis vertikal dan horizontal (90°), bagi sudut siku menjadi tiga sektor sama besar dengan perkiraan visual atau gunakan rasio gradien kotak grid 7 langkah horizontal : 4 langkah vertikal (tan^-1(4/7) = 29,74°).</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada kertas berpetak 5 mm, bagi menarik sumbu isometrik 30°, juru gambar menghitung 7 kotak ke kanan dan 4 kotak ke atas lalu menghubungkannya; sudut yang terbentuk adalah 29,74°, hanya meleset 0,26° dari 30° sejati. <strong>Latihan:</strong> Pada kertas berpetak bujur sangkar 5 mm, rasio kotak horizontal ke vertikal berapa yang paling akurat mendekati kemiringan 30°? <strong>Kunci:</strong> 7 kotak horizontal berbanding 4 kotak vertikal (arctan(4/7) = 29,74°), atau 5 kotak berbanding 3 kotak (30,96°).</p>
<h4>Batas Cakupan</h4><p>Teknik Menggambar Garis (5.B); ke 5.C.</p>
<h4>Keterkaitan</h4><p>5.A ke 5.C. <strong>Sumber:</strong> Giesecke et al., ed.15, Bab 3; Simmons, Maguire & Phelps, ed.5, Bab 6.</p>
<h4>Kesalahan umum</h4><p>Menggambar garis panjang dengan menumpukan pangkal telapak tangan di satu titik lalu memutar pergelangan hingga garis melengkung seperti busur.</p>
</details>
<details><summary><h3>C. Pemanfaatan Kertas Kisi Kotak (Grid) dan Kertas Kisi Isometrik</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memakai kertas kisi kotak bagi proyeksi ortogonal/miring dan kertas kisi segitiga bagi sketsa isometrik.</p>
<h4>Poin bahasan</h4><ul><li>Kertas kotak 5 mm bagi sketsa ortogonal dan proyeksi miring Cavalier/Cabinet.</li><li>Kertas kisi isometrik (garis vertikal + dua garis miring 30°) bagi sketsa 3D cepat.</li><li>Penetapan nilai skala per satuan kotak (misal 1 kotak = 10 mm).</li></ul>
<h4>Definisi &amp; notasi</h4><p>ISO 5456-3 Klausul 5.1 secara eksplisit menyebut proyeksi isometrik sangat nyaman digambar di atas kisi segitiga sama sisi (equilateral-triangle grid) karena ketiga arah sumbu sudah tercetak garis bantu tipis.</p>
<h4>Rumus &amp; prosedur</h4><p>Aturan skala kisi: tentukan nilai tetap tiap ruas kisi di awal sketsa (misal 1 ruas = 5 mm atau 10 mm) dan jaga konsistensinya di seluruh sumbu X, Y, Z.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk mensketsa braket berukuran 80 x 50 x 40 mm di atas kertas kisi isometrik 10 mm, juru gambar cukup menghitung 8 ruas ke kanan atas (X), 5 ruas ke kiri atas (Y), dan 4 ruas ke atas (Z). <strong>Latihan:</strong> Mengapa kertas kisi segitiga sama sisi (isometric grid) sangat efisien bagi sketsa tangan bebas isometrik? <strong>Kunci:</strong> Karena seluruh garis sumbu vertikal (90°) dan miring (±30°) beserta pembagian panjang yang sama sudah tersedia panduan langsung.</p>
<h4>Batas Cakupan</h4><p>Pemanfaatan Kertas Kisi (5.C); ke 5.D.</p>
<h4>Keterkaitan</h4><p>5.B ke 5.D. <strong>Sumber:</strong> ISO 5456-3:1996, Klausul 5.1 & Gambar 5; Bertoline et al., ed.4, Bab 3.</p>
<h4>Kesalahan umum</h4><p>Menghitung ruas kisi secara miring pada sudut lain yang bukan garis kisi hingga panjang fitur meleset.</p>
</details>
<details><summary><h3>D. Teknik Proporsi Visual dengan Metode Grid-Block dan Pembagian Setengah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menjaga proporsi objek tanpa kertas bergaris memakai metode kotak rasio dan pembagian tengah.</p>
<h4>Poin bahasan</h4><ul><li>Estimasi rasio P : L : T (misal 3 : 2 : 1) dari ukuran benda nyata.</li><li>Metode bagi dua berulang (1/2, 1/4, 1/8) dengan diagonal silang persegi panjang.</li><li>Penggunaan pensil alat ukur rasio visual langsung.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pada kertas polos, proporsi dijaga dengan mengunci rasio sisi terpendek ke sisi terpanjang terlebih dahulu, lalu memakai perpotongan diagonal segi empat bagi menemukan titik tengah secara geometris.</p>
<h4>Rumus &amp; prosedur</h4><p>Teknik diagonal tengah: dalam kotak batas jajar genjang apa pun di ruang 3D, perpotongan dua diagonalnya selalu tetapkan titik pusat geometris yang tepat tanpa perlu penggaris.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk meletakkan lubang tepat di tengah muka atas jajar genjang berukuran 80 x 50 mm pada kertas polos, juru gambar menarik dua garis diagonal tipis dari sudut ke sudut; titik silangnya menjadi pusat elips tanpa mengukur 40 mm dan 25 mm. <strong>Latihan:</strong> Bagaimana cara menemukan titik pusat eksak sebuah bidang persegi panjang di sketsa isometrik di kertas polos tanpa penggaris? <strong>Kunci:</strong> Dengan menarik kedua garis diagonal tipis jajar genjang pembatas bidang tersebut; titik perpotongannya adalah titik pusat sejati.</p>
<h4>Batas Cakupan</h4><p>Teknik Proporsi Visual (5.D); ke 5.E.</p>
<h4>Keterkaitan</h4><p>5.C ke 5.E. <strong>Sumber:</strong> Giesecke et al., ed.15, Bab 3 & 15.</p>
<h4>Kesalahan umum</h4><p>Menebak posisi tengah secara acak pada jajar genjang miring hingga lubang tampak bergeser ke salah satu sisi.</p>
</details>
<details><summary><h3>E. Sketsa Lingkaran dan Busur Tangan Bebas pada Bidang Persegi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mensketsa lingkaran dan elips tangan bebas yang rapi dengan teknik kotak singgung 8 titik.</p>
<h4>Poin bahasan</h4><ul><li>Pembuatan kotak persegi (atau jajar genjang isometrik) pembatas lingkaran.</li><li>Penandaan 4 titik singgung di tengah tiap sisi + 4 titik bantu pada diagonal.</li><li>Penyambungan 8 titik menjadi kurva mulus tanpa sudut lancip.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Lingkaran tangan bebas tidak digambar dalam satu tarikan bebas tanpa acuan; metode standar adalah menggambar kotak batas tipis, membagi sisi bagi mendapat 4 titik singgung, lalu menyambungkan busur di tiap kuadran.</p>
<h4>Rumus &amp; prosedur</h4><p>Pada sketsa elips isometrik: tandai 4 titik tengah sisi jajar genjang, lalu tarik busur lengkung yang menyentuh ke-4 titik tengah itu secara tangensial dengan kelengkungan tajam di dua sudut lancip dan landai di dua sudut tumpul.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk mensketsa lubang diameter 40 mm di muka atas balok isometrik, juru gambar membuat jajar genjang tipis 40 x 40 mm, menandai 4 titik tengah sisi, dan menarik lengkung mulus melewati keempat titik singgung. <strong>Latihan:</strong> Mengapa elips sketsa tangan bebas sering berbentuk lancip seperti ujung daun, dan bagaimana mencegahnya? <strong>Kunci:</strong> Karena lengkungan ditarik langsung menyudut ke titik tengah tanpa menjaga kelengkungan tangensial sejajar sisi jajar genjang di keempat titik singgungnya.</p>
<h4>Batas Cakupan</h4><p>Sketsa Lingkaran dan (5.E); ke Bab 6.</p>
<h4>Keterkaitan</h4><p>5.D ke Bab 6. <strong>Sumber:</strong> Bertoline et al., ed.4, Bab 3; Madsen & Madsen, ed.6, Bab 3.</p>
<h4>Kesalahan umum</h4><p>Menggambar elips tangan bebas berbentuk seperti mata kucing berujung runcing (almond shape) di kedua sudut tumpul atau lancipnya.</p>
</details>
</details>
<details>
<summary><h2>Bab 6: Kotak Pembungkus (Boxing-In) Kerangka Sketsa Benda Bersudut</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas metode kotak batas (boxing-in / crating method) bagi membangun sketsa isometrik benda bertingkat, bercoak, dan bersudut miring secara akurat.</p>
<details><summary><h3>A. Konsep Metode Boxing-In (Kotak Pembungkus Menyeluruh)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membangun kotak batas P x L x T kerangka awal sebelum memahat detail benda.</p>
<h4>Poin bahasan</h4><ul><li>Penentuan dimensi total Panjang (X), Lebar (Y), Tinggi (Z) dari tampak 2D.</li><li>Penggambaran balok utuh memakai garis susunan sangat tipis.</li><li>Manfaat: mengunci batas ruang agar bagian benda tidak melenceng.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Metode boxing-in (kotak batas) membangun gambar piktorial dari luar ke dalam: seluruh benda dianggap berada di dalam sebuah balok persegi panjang utuh berdimensi P x L x T, lalu bagian kosongnya dipotong.</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah awal: tarik sumbu X, Y, Z dari titik sudut terdepan bawah (origin), ukur panjang P, lebar L, dan tinggi T, lalu lengkapi ke-12 rusuk kotak batas.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Sebuah braket L bertingkat memiliki ukuran maksimum P = 90 mm, L = 50 mm, dan T = 60 mm. Balok susunan tipis 90 x 50 x 60 mm digambar lebih dulu dengan 12 garis tipis (2H), menjaga seluruh rusuk sejajar sumbu isometrik sebelum satu pun detail dipotong. <strong>Latihan:</strong> Apa prinsip utama metode boxing-in dalam menggambar proyeksi aksonometri benda bertingkat atau bersudut? <strong>Kunci:</strong> Membuat kerangka balok batas luar (P × L × T) secara tipis terlebih dahulu, lalu memotong/memahat bagian yang kosong sesuai koordinat sumbu utamanya.</p>
<h4>Batas Cakupan</h4><p>Konsep Metode Boxing-In (6.A); ke 6.B.</p>
<h4>Keterkaitan</h4><p>Bab 5 ke 6.B; bagi Buku 16–21. <strong>Sumber:</strong> Giesecke et al., ed.15, Bab 15; Bertoline et al., ed.4, Bab 15.</p>
<h4>Kesalahan umum</h4><p>Menggambar fitur demi fitur secara menyambung dari kiri ke kanan tanpa kotak batas hingga panjang total akhirnya tidak cocok dan miring.</p>
</details>
<details><summary><h3>B. Pemahatan Benda Bertingkat dan Bercoak di Dalam Kotak Pembungkus</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menandai batas langkah (step) dan coakan (notch) pada permukaan kotak batas lalu menarik garis potong dalamnya.</p>
<h4>Poin bahasan</h4><ul><li>Penandaan jarak pemotongan pada rusuk terluar kotak batas.</li><li>Penarikan garis sejajar sumbu X, Y, Z ke bagian dalam kotak.</li><li>Penghapusan atau pengabaian garis susunan yang tidak terpakai.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Setiap anak tangga atau coakan persegi pada benda memiliki permukaan yang sejajar dengan tiga bidang utama, hingga batas potongnya selalu ditarik sejajar sumbu X, Y, atau Z.</p>
<h4>Rumus &amp; prosedur</h4><p>Aturan proyeksi dalam kotak: dari setiap titik sudut coakan pada muka depan, tarik garis ke belakang sejajar sumbu kedalaman (Y) hingga bertemu dinding belakang atau batas kedalaman coakan.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada kotak 90 x 50 x 60 mm, terdapat takik persegi ukuran 30 x 50 x 25 mm di sudut kanan atas. Juru gambar mengukur 30 mm dari kanan pada rusuk atas dan 25 mm ke bawah pada rusuk kanan, menghubungkan garis siku, lalu menarik 3 garis kedalaman 50 mm sejajar sumbu Y. <strong>Latihan:</strong> Ketika sebuah takik persegi dipotong dari sudut atas kotak batas, ke arah mana garis kedalaman sudut dalam takik ditarik? <strong>Kunci:</strong> Sejajar dengan sumbu koordinat ketiga (sumbu yang tegak lurus bidang muka tempat takik digambar).</p>
<h4>Batas Cakupan</h4><p>Pemahatan Benda (6.B); ke 6.C.</p>
<h4>Keterkaitan</h4><p>6.A ke 6.C. <strong>Sumber:</strong> Simmons, Maguire & Phelps, Manual of Engineering Drawing, ed.5, Bab 6; Giesecke et al., ed.15, Bab 15.</p>
<h4>Kesalahan umum</h4><p>Menebalkan garis kotak batas terlalu dini sebelum pemotongan takik selesai hingga harus sering menghapus tinta/pensil.</p>
</details>
<details><summary><h3>C. Konstruksi Bidang Miring (Inclined Plane) di Dalam Kotak Pembungkus</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menggambar bidang miring tunggal pada balok melalui koordinat dua titik ujung pada rusuk kotak.</p>
<h4>Poin bahasan</h4><ul><li>Identifikasi permukaan bidang miring pada tampak 2D (tampak garis miring).</li><li>Penandaan titik pangkal dan titik ujung kemiringan pada rusuk kotak.</li><li>Penghubungan kedua pasangan titik di sisi kiri dan sisi kanan bagi buat bidang miring.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Bidang miring adalah bidang non-isometrik; metode boxing-in menyelesaikannya dengan menemukan dua titik ujungnya di muka depan kotak dan dua titik pasangannya di muka belakang kotak, lalu menghubungkannya.</p>
<h4>Rumus &amp; prosedur</h4><p>Uji kesejajaran bidang miring: dua garis miring yang berhadapan pada suatu bidang datar miring wajib selalu digambar saling sejajar di ruang isometrik.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Sebuah baji pada kotak 80 x 40 x 50 mm miring dari ketinggian penuh 50 mm di belakang ke ketinggian 20 mm di depan. Pada kedua rusuk depan vertikal diukur 20 mm ke atas, lalu dihubungkan lurus ke kedua sudut puncak belakang 50 mm; kedua garis miring tetap sejajar. <strong>Latihan:</strong> Bagaimana menguji ketepatan gambar sebuah bidang miring datar pada proyeksi isometrik? <strong>Kunci:</strong> Pastikan kedua garis tepi miring yang berhadapan (sisi depan dan belakang atau kiri dan kanan bidang tersebut) benar-benar sejajar dan sama panjang.</p>
<h4>Batas Cakupan</h4><p>Konstruksi Bidang Miring (6.C); ke 6.D.</p>
<h4>Keterkaitan</h4><p>6.B ke 6.D. <strong>Sumber:</strong> Madsen & Madsen, ed.6, Bab 15.</p>
<h4>Kesalahan umum</h4><p>Menggambar kedua garis miring sisi kiri dan kanan tidak sejajar karena salah membaca tinggi titik awal/akhir di kotak batas.</p>
</details>
<details><summary><h3>D. Konstruksi Bidang Serong (Oblique Plane) dan Potongan Piramida/Baji</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memakai kotak batas dan koordinat bertahap bagi menggambar bidang serong atau sudut terpotong.</p>
<h4>Poin bahasan</h4><ul><li>Pemetaan koordinat (x, y, z) tiap sudut bidang serong pada rusuk atau bidang kotak.</li><li>Penghubungan titik-titik sudut buat poligon tertutup.</li><li>Aplikasi pada komponen chamfer sudut, kerucut terpancung segi empat, dan piramida.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk benda berbentuk limas terpancung atau balok dengan sudut dipotong serong (oblique corner cut), seluruh titik sudutnya dipetakan di permukaan luar kotak batas terlebih dahulu.</p>
<h4>Rumus &amp; prosedur</h4><p>Contoh sudut potong: tiga jarak potong (dx, dy, dz) diukur dari satu titik sudut kotak batas, lalu ketiga titik hasil ukur dihubungkan buat bidang segitiga serong.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Sebuah kubus 60 x 60 x 60 mm dipotong sudut kanan-depan-atasnya sebesar dx = 25 mm ke kiri, dy = 30 mm ke belakang, dan dz = 35 mm ke bawah. Ketiga titik diukur di sepanjang tiga rusuk yang bertemu di sudut itu lalu dihubungkan buat segitiga serong. <strong>Latihan:</strong> Jika sebuah sudut balok dipotong miring pada jarak 20 mm di sumbu X, 20 mm di sumbu Y, dan 20 mm di sumbu Z dari titik sudut atas-depan, bentuk bidang potong apa yang dihasilkan? <strong>Kunci:</strong> Sebuah bidang segitiga sama sisi (pada benda nyata) yang memotong sudut kubus.</p>
<h4>Batas Cakupan</h4><p>Konstruksi Bidang Serong (6.D); ke 6.E.</p>
<h4>Keterkaitan</h4><p>6.C ke 6.E. <strong>Sumber:</strong> Giesecke et al., ed.15, Bab 15.</p>
<h4>Kesalahan umum</h4><p>Mencoba mengira-ngira kemiringan segitiga serong secara bebas tanpa mengukur tiga jarak potongnya dari titik sudut kotak.</p>
</details>
<details><summary><h3>E. Metode Offset bagi Fitur Menonjol di Luar Kotak Utama</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menangani komponen yang memiliki telinga/flens menonjol dengan memperluas kotak batas utama.</p>
<h4>Poin bahasan</h4><ul><li>Menetapkan kotak batas mencakup seluruh proyeksi terluar termasuk telinga/bos.</li><li>Atau membangun kotak batas lokal (sub-box) yang menempel pada badan utama.</li><li>Menjaga kesejajaran sumbu antara kotak utama dan kotak tambahan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Ketika komponen memiliki satu tonjolan kecil (misal lengan atau telinga pengikat) keluar dari badan utama, membuat satu kotak raksasa bisa memboroskan ruang konstruksi; alternatifnya adalah membangun sub-kotak (offset box) dari titik datum pada kotak utama.</p>
<h4>Rumus &amp; prosedur</h4><p>Prinsip datum bersama: ukur posisi awal sub-kotak dari bidang muka kotak utama memakai koordinat X, Y, Z agar tidak melenceng.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Sebuah rumah silinder berukuran utama 60 x 60 x 80 mm memiliki satu pipa cabang menonjol 30 mm ke kanan di ketinggian 40 mm. Sub-kotak cabang 30 x 24 x 24 mm ditarik keluar di sumbu X dari pusat sisi kanan kotak utama. <strong>Latihan:</strong> Kapan pakai sub-kotak (offset box) lebih efisien daripada satu kotak batas tunggal raksasa? <strong>Kunci:</strong> Ketika komponen memiliki satu atau dua tonjolan/cabang ramping yang menjulur jauh keluar dari badan utama yang kompak.</p>
<h4>Batas Cakupan</h4><p>Metode Offset bagi (6.E); ke 6.F.</p>
<h4>Keterkaitan</h4><p>6.D ke 6.F. <strong>Sumber:</strong> Bertoline et al., ed.4, Bab 15.</p>
<h4>Kesalahan umum</h4><p>Menempelkan sub-kotak tanpa mengukur jarak pusatnya ke muka kotak utama hingga cabang tampak bergeser.</p>
</details>
<details><summary><h3>F. Transisi Garis Konstruksi Tipis ke Penebalan Kontur Akhir</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membersihkan sketsa boxing-in dengan menebalkan hanya garis tepi nyata benda.</p>
<h4>Poin bahasan</h4><ul><li>Pengecekan kelengkapan seluruh rusuk terlihat sebelum penebalan.</li><li>Penghapusan atau pemudaran garis susunan kotak batas yang tidak lagi menjadi tepi benda.</li><li>Penebalan seragam memakai pensil lunak (HB/B) atau pena 0,5 mm.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Setelah seluruh geometri terpotong lengkap di dalam kotak batas, langkah akhir adalah menebalkan garis batas benda yang benar-benar terlihat dari arah pandang isometrik dan membiarkan garis kotak luar tetap tipis atau terhapus.</p>
<h4>Rumus &amp; prosedur</h4><p>Uji ketuntasan titik sudut: pada setiap titik sudut benda 3D padat (kecuali titik singgung lengkung), minimal harus bertemu tiga garis tepi nyata (01.2).</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada braket L bertingkat hasil boxing-in, garis kotak luar di bagian takik yang sudah dibuang tidak ditebalkan. Pemeriksaan titik sudut menjaga seluruh sudut memiliki 3 garis tepi tebal yang bertemu rapi. <strong>Latihan:</strong> Pada sebuah sudut polihedral benda 3D padat di gambar isometrik, berapa jumlah garis tepi nyata minimal yang harus bertemu? <strong>Kunci:</strong> Minimal tiga garis tepi nyata (kecuali pada titik perpotongan bidang lengkung/silinder).</p>
<h4>Batas Cakupan</h4><p>Transisi Garis (6.F); ke Bab 7.</p>
<h4>Keterkaitan</h4><p>6.E ke Bab 7. <strong>Sumber:</strong> Simmons, Maguire & Phelps, Manual of Engineering Drawing, ed.5, Bab 6; Giesecke et al., ed.15, Bab 15.</p>
<h4>Kesalahan umum</h4><p>Ikut menebalkan garis sudut luar kotak batas yang seharusnya sudah terpotong habis oleh takik.</p>
</details>
</details>
<details>
<summary><h2>Bab 7: Lingkaran pada Bidang Isometrik dan Konstruksi Elips Isometrik Empat Pusat</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas susunan elips isometrik sejati vs metode pendekatan empat pusat (four-center ellipse) pada ketiga bidang isometrik.</p>
<details><summary><h3>A. Geometri Elips Isometrik Sejati: Sumbu Mayor, Sumbu Minor, dan Sudut 35°16'</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu tetapkan arah serta panjang sumbu mayor dan sumbu minor sebuah elips isometrik.</p>
<h4>Poin bahasan</h4><ul><li>Pada Proyeksi Isometrik sejati (skala 0,8165): panjang sumbu mayor = 1,00 * D; sumbu minor = 0,577 * D.</li><li>Pada Gambar Isometrik (skala 1:1): sumbu mayor = 1,2247 * D; sumbu minor = 0,7071 * D.</li><li>Orientasi: sumbu minor selalu sejajar sumbu koordinat yang tegak lurus bidang lingkaran.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Sebuah lingkaran berdiameter D yang terletak pada salah satu bidang koordinat isometrik (atas, kiri, atau kanan) terproyeksi menjadi sebuah elips dengan rasio sumbu minor/mayor = 1 / sqrt(3) ≈ 0,5774 (sudut pandang 35°16').</p>
<h4>Rumus &amp; prosedur</h4><p>Pada Gambar Isometrik skala 1:1, panjang sumbu mayor elips = D * sqrt(3/2) ≈ 1,2247 * D dan sumbu minor = D / sqrt(2) ≈ 0,7071 * D. Sumbu mayor tegak lurus sumbu yang tidak ada di bidang itu (horizontal bagi bidang atas, miring 60° bagi bidang kiri/kanan).</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Sebuah lingkaran diameter D = 60 mm berada di bidang atas (X-Y) di isometrik skala 1:1. Panjang sumbu mayor horizontalnya = 60 × 1,2247 = 73,48 mm dan sumbu minor vertikalnya = 60 × 0,7071 = 42,43 mm. <strong>Latihan:</strong> Pada gambar isometrik skala 1:1 sebuah lingkaran berdiameter 80 mm di bidang atas (X-Y), berapa panjang sumbu mayor dan sumbu minor elips sejatinya? <strong>Kunci:</strong> Sumbu mayor (horizontal) = 80 × 1,2247 = 97,98 mm; sumbu minor (vertikal) = 80 × 0,7071 = 56,57 mm.</p>
<h4>Batas Cakupan</h4><p>Geometri Elips Isometrik (7.A); ke 7.B.</p>
<h4>Keterkaitan</h4><p>Bab 6 ke 7.B; bagi Buku 16–21. <strong>Sumber:</strong> ISO 5456-3:1996, Klausul 5.1 & Gambar 4; Giesecke et al., ed.15, Bab 15.</p>
<h4>Kesalahan umum</h4><p>Menggambar sumbu mayor elips berimpit dengan diagonal pendek ketupat isometrik hingga bentuk lubang terbalik tegak.</p>
</details>
<details><summary><h3>B. Konstruksi Elips Isometrik Empat Pusat (Four-Center Ellipse Method)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengonstruksi elips pendekatan empat pusat langkah demi langkah memakai penggaris dan jangka.</p>
<h4>Poin bahasan</h4><ul><li>Langkah 1: Gambar ketupat isometrik bersisi sama dengan diameter D.</li><li>Langkah 2: Tandai titik tengah keempat sisi, lalu tarik garis tegak lurus dari kedua sudut tumpul (120°) ke titik tengah sisi seberangnya.</li><li>Langkah 3: Dua sudut tumpul menjadi pusat busur besar R; dua titik potong di dalam menjadi pusat busur kecil r.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Konstruksi elips empat pusat adalah teknik gambar mekanik klasik yang menggantikan kurva elips sejati dengan empat busur lingkaran yang digambar mulus memakai jangka biasa.</p>
<h4>Rumus &amp; prosedur</h4><p>Proporsi matematis metode 4-pusat pada ketupat sisi D: jari-jari busur besar R = (sqrt(3)/2) * D ≈ 0,866 * D, dan jari-jari busur kecil r = (sqrt(3)/6) * D ≈ 0,2887 * D.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk lubang diameter D = 60 mm pada bidang atas, ketupat sisi 60 mm digambar. Dari sudut tumpul atas dan bawah ditarik garis ke titik tengah sisi berseberangan. Jari-jari busur besar R = 0,866 × 60 = 51,96 mm, dan jari-jari busur kecil r = 0,2887 × 60 = 17,32 mm. Keempat busur bertemu mulus di 4 titik tengah sisi. <strong>Latihan:</strong> Hitung jari-jari busur besar R dan busur kecil r pada metode elips empat pusat bagi diameter D = 80 mm. <strong>Kunci:</strong> R = 0,866 × 80 = 69,28 mm; r = 0,2887 × 80 = 23,09 mm.</p>
<h4>Batas Cakupan</h4><p>Konstruksi Elips (7.B); ke 7.C.</p>
<h4>Keterkaitan</h4><p>7.A ke 7.C. <strong>Sumber:</strong> Peachpit/Giesecke et al., ed.15, Bab 3 & 15; Madsen & Madsen, ed.6, Bab 15.</p>
<h4>Kesalahan umum</h4><p>Menarik garis tegak lurus dari kedua sudut lancip (60°) alih-alih dari kedua sudut tumpul (120°) hingga empat titik pusat jangka salah tempat.</p>
</details>
<details><summary><h3>C. Orientasi Empat-Pusat pada Ketiga Bidang Isometrik (Atas, Kiri, Kanan)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengarahkan sumbu mayor elips dengan benar pada bidang atas (X-Y), muka kiri (Y-Z), dan muka kanan (X-Z).</p>
<h4>Poin bahasan</h4><ul><li>Bidang atas (X-Y): sumbu mayor horizontal (0°), sumbu minor vertikal (90°).</li><li>Bidang kiri (Y-Z): sumbu mayor miring 60° ke kanan atas, sumbu minor miring 30° ke kiri atas.</li><li>Bidang kanan (X-Z): sumbu mayor miring 60° ke kiri atas, sumbu minor miring 30° ke kanan atas.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pada kubus isometrik dengan sudut tumpul 120° dan sudut lancip 60°, diagonal panjang ketupat selalu berposisi horizontal (bidang atas) atau miring 60° (bidang kiri dan kanan).</p>
<h4>Rumus &amp; prosedur</h4><p>Aturan cepat cek orientasi: garis penghubung kedua sudut lancip (diagonal panjang) selalu menjadi sumbu mayor elips; garis penghubung kedua sudut tumpul (diagonal pendek) selalu menjadi sumbu minor.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada sebuah balok isometrik dengan tiga lubang masing-masing di bidang atas, kiri, dan kanan: lubang atas memanjang horizontal; lubang kiri memanjang miring 60° ke kanan-atas; lubang kanan memanjang miring 60° ke kiri-atas. <strong>Latihan:</strong> Ke arah sudut mana sumbu mayor elips berorientasi pada bidang samping kanan (bidang X-Z)? <strong>Kunci:</strong> Miring 60° ke kiri atas dari garis horizontal (sejajar diagonal panjang ketupat bidang X-Z, atau tegak lurus sumbu Y).</p>
<h4>Batas Cakupan</h4><p>Orientasi Empat-Pusat (7.C); ke 7.D.</p>
<h4>Keterkaitan</h4><p>7.B ke 7.D. <strong>Sumber:</strong> Giesecke et al., ed.15, Bab 15; ISO 5456-3:1996.</p>
<h4>Kesalahan umum</h4><p>Menggambar elips pada bidang kanan dengan sumbu mayor miring 30° (sejajar sumbu X) padahal seharusnya miring 60°.</p>
</details>
<details><summary><h3>D. Konstruksi Busur dan Fillet Sudut Isometrik (Seperempat Elips)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menggambar sudut membulat (fillet) dan lengkung 90° memakai hanya seperempat bagian susunan empat pusat.</p>
<h4>Poin bahasan</h4><ul><li>Tandai jarak jari-jari R_fillet dari titik sudut sepanjang kedua rusuk pembentuk sudut.</li><li>Tarik dua garis tegak lurus dari kedua titik itu hingga berpotongan di satu pusat busur.</li><li>Gunakan satu busur jangka saja sesuai kuadran (busur kecil pada sudut 60°, busur besar pada sudut 120°).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk sudut pelat yang dibulatkan berjari-jari R_f, kita tidak perlu menggambar seluruh ketupat dan 4 busur; cukup temukan satu titik pusat busur dengan menarik garis tegak lurus dari kedua titik singgung pada rusuk sudut.</p>
<h4>Rumus &amp; prosedur</h4><p>Sudut tumpul 120° menghasilkan busur besar yang landai (R_busur = 1,732 * R_f), sementara sudut lancip 60° menghasilkan busur kecil yang tajam (r_busur = 0,577 * R_f).</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Sebuah pelat dasar tebal 10 mm memiliki keempat sudutnya dibulatkan R20 pada bidang atas isometrik. Dari setiap sudut diukur 20 mm di kedua sisi. Pada dua sudut 120° (kiri & kanan), pusat busurnya berjarak R_busur = 1,732 × 20 = 34,64 mm; pada dua sudut 60° (depan & belakang), jari-jari jangka r_busur = 0,577 × 20 = 11,55 mm. <strong>Latihan:</strong> Hitung jari-jari jangka bagi menggambar fillet R15 pada sudut tumpul 120° dan sudut lancip 60° di bidang atas isometrik. <strong>Kunci:</strong> Pada sudut 120°: R_busur = 1,732 × 15 = 25,98 mm; pada sudut 60°: r_busur = 0,577 × 15 = 8,66 mm.</p>
<h4>Batas Cakupan</h4><p>Konstruksi Busur dan (7.D); ke 7.E.</p>
<h4>Keterkaitan</h4><p>7.C ke 7.E. <strong>Sumber:</strong> Simmons, Maguire & Phelps, Manual of Engineering Drawing, ed.5, Bab 6; Giesecke et al., ed.15, Bab 15.</p>
<h4>Kesalahan umum</h4><p>Menggunakan jari-jari jangka tepat 20 mm bagi menggambar sudut R20 pada bidang isometrik hingga busur tidak menyinggung kedua rusuk.</p>
</details>
<details><summary><h3>E. Metode Plot Koordinat (Eight-Point / Multi-Point) bagi Elips Presisi Tinggi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memplot elips sejati memakai titik koordinat saat metode 4-pusat kurang akurat atau berada pada bidang miring.</p>
<h4>Poin bahasan</h4><ul><li>Keterbatasan metode 4-pusat: sedikit lebih pipih di ujung mayor dibandingkan elips sejati.</li><li>Pemindahan titik-titik dari lingkaran acuan 2D lewat koordinat (x, y) ke jajar genjang isometrik.</li><li>Wajib dipakai pada elips yang terletak di bidang miring non-isometrik.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Metode empat pusat hanya berlaku bagi bidang isometrik standar dan memiliki deviasi bentuk sekitar 5% di ujung sumbu mayor. Untuk gambar presisi atau lingkaran di bidang miring, digunakan metode 8-titik atau 12-titik koordinat.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur 8-titik: gambar persegi dan dua diagonal di lingkaran acuan 2D; empat titik tengah sisi dan empat titik potong diagonal (pada jarak 0,707*r dari pusat) ditransfer sejajar sumbu bidang ke isometrik.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk lingkaran diameter 100 mm (r = 50 mm), jarak titik potong diagonal dari sumbu tengah adalah 0,7071 × 50 = 35,36 mm. Ke-8 titik dipindahkan ke jajar genjang isometrik dan dihubungkan mulus memakai mal kurva. <strong>Latihan:</strong> Kapan metode plot koordinat (8-titik atau 12-titik) wajib menggantikan metode elips empat pusat? <strong>Kunci:</strong> Ketika lingkaran berada pada bidang miring (non-isometrik), proyeksi Cabinet, atau ketika dibutuhkan bentuk elips matematis yang presisi.</p>
<h4>Batas Cakupan</h4><p>Metode Plot Koordinat (7.E); ke 7.F.</p>
<h4>Keterkaitan</h4><p>7.D ke 7.F. <strong>Sumber:</strong> Giesecke et al., ed.15, Bab 15; Bertoline et al., ed.4, Bab 15.</p>
<h4>Kesalahan umum</h4><p>Memakai metode 4-pusat bagi lingkaran yang terletak di atas bidang miring 30° non-isometrik.</p>
</details>
<details><summary><h3>F. Pemakaian Mal Elips Isometrik (35°16') dan Lingkaran Konsentris</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memakai mal elips isometrik komersial serta menumpuk lingkaran konsentris seperti flens dan lubang baut.</p>
<h4>Poin bahasan</h4><ul><li>Identifikasi sudut proyeksi pada mal elips standar: 35°16' (atau 35°).</li><li>Penyelarasan garis indeks mal ke sumbu mayor dan sumbu minor elips.</li><li>Penggeseran pusat elips bagi ketebalan flens atau kedalaman lubang bor.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Mal elips isometrik komersial dicetak sesuai sudut pandang 35°16' yang menghasilkan elips sejati (rasio sumbu 0,577), bukan elips empat pusat. Label ukuran pada mal umumnya merujuk pada diameter sejati lingkaran benda bagi Isometric Drawing (1:1).</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk ketebalan dinding silinder atau flens sejajar berjarak t, keempat pusat jangka (pada metode 4-pusat) atau titik pusat mal elips cukup digeser sejajar sumbu kedalaman sejauh t.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Sebuah flens diameter luar 80 mm, tebal 15 mm, dan lubang tengah 40 mm pada bidang depan digambar dengan mal elips 35° ukuran 80 mm dan 40 mm pada pusat O1, lalu mal 80 mm digeser 15 mm di sumbu Y ke pusat O2 bagi sisi belakang flens, lalu dihubungkan garis singgung luar. <strong>Latihan:</strong> Bagaimana cara menggambar sisi belakang sebuah flens bundar setebal 12 mm di isometrik dengan cepat? <strong>Kunci:</strong> Geser titik pusat elips (atau keempat titik pusat jangka) sejauh 12 mm sejajar sumbu kedalaman flens, lalu gambar kembali busur terluarnya dan hubungkan dengan dua garis singgung.</p>
<h4>Batas Cakupan</h4><p>Pemakaian Mal Elips (7.F); ke Bab 8.</p>
<h4>Keterkaitan</h4><p>7.E ke Bab 8. <strong>Sumber:</strong> Madsen & Madsen, ed.6, Bab 15.</p>
<h4>Kesalahan umum</h4><p>Menghubungkan garis kontur luar dua elips di titik ujung sumbu mayornya bukan di titik singgung terluar saat menggambar silinder.</p>
</details>
</details>
<details>
<summary><h2>Bab 8: Silinder, Kerucut, dan Bola dalam Sketsa Isometrik</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas teknik susunan benda putar dasar (silinder, pipa berongga, kerucut, dan bola) beserta garis singgung batas konturnya di isometrik.</p>
<details><summary><h3>A. Konstruksi Silinder Isometrik (Sumbu Vertikal dan Horizontal)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menggambar silinder pejal maupun berongga secara lengkap dengan elips alas dan garis singgung batas sisi.</p>
<h4>Poin bahasan</h4><ul><li>Pembuatan dua ketupat identik di kedua ujung silinder sepanjang garis sumbu.</li><li>Penggambaran elips penuh di muka depan/atas dan setengah elips terluar di muka belakang/bawah.</li><li>Penarikan dua garis singgung (tangent lines) tegak lurus sumbu mayor kedua elips.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Silinder isometrik terdiri atas dua elips identik yang pusatnya terpisah sejauh panjang/tinggi silinder di sumbu putarnya, dihubungkan oleh dua garis lurus singgung pada titik terluar sumbu mayor masing-masing elips.</p>
<h4>Rumus &amp; prosedur</h4><p>Aturan garis singgung silinder: garis sisi luar silinder selalu bersinggungan tepat pada kedua ujung sumbu mayor elips (bukan di sudut ketupat!).</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Sebuah silinder tegak berdiameter 50 mm dan tinggi 70 mm digambar dengan membuat elips penuh 50 mm di bidang atas (Z = 70 mm), lalu menggeser pusat elips turun 70 mm ke Z = 0 mm bagi menggambar busur bagian bawah yang terlihat, dan menarik dua garis vertikal singgung di kedua ujung sumbu mayor horizontal. <strong>Latihan:</strong> Di titik mana pada elips ujung silinder kedua garis kontur lurus sisi silinder harus bersinggungan? <strong>Kunci:</strong> Tepat di kedua titik ujung sumbu mayor masing-masing elips.</p>
<h4>Batas Cakupan</h4><p>Konstruksi Silinder (8.A); ke 8.B.</p>
<h4>Keterkaitan</h4><p>Bab 7 ke 8.B; bagi Buku 16–21. <strong>Sumber:</strong> Giesecke et al., ed.15, Bab 15; Simmons, Maguire & Phelps, ed.5, Bab 6.</p>
<h4>Kesalahan umum</h4><p>Menarik garis tepi silinder menyentuh titik tengah sisi ketupat padahal titik terluar elips berada di ujung sumbu mayornya.</p>
</details>
<details><summary><h3>B. Lubang Tembus vs Lubang Buntu pada Pelat Isometrik</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu tetapkan apakah dasar lubang bor atau sisi belakang lubang terlihat di isometrik.</p>
<h4>Poin bahasan</h4><ul><li>Ketebalan pelat lebih kecil dari diameter efektif lubang: sebagian sisi bawah/belakang lubang terlihat.</li><li>Ketebalan pelat jauh lebih besar dari diameter lubang: bagian dalam lubang tertutup penuh dinding depan.</li><li>Penggeseran pusat elips dasar lubang sejauh ketebalan pelat t.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk mengetahui apakah tepi bawah lubang tembus terlihat di dalam lubang di isometrik, geser pusat elips sejauh ketebalan pelat t ke arah kedalaman dan cek apakah busur elips bawah masuk ke dalam area elips atas.</p>
<h4>Rumus &amp; prosedur</h4><p>Uji visibilitas tepi bawah lubang: jika busur elips belakang memotong area bukaan elips depan, bagian yang berada di dalam elips depan digambar nyata; jika seluruhnya di luar area bukaan depan, lubang tampak buntu gelap.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Sebuah lubang berdiameter 60 mm menembus pelat setebal 12 mm pada bidang atas. Saat elips 60 mm digeser turun 12 mm pada sumbu Z, bagian busur atas dari elips bawah muncul jelas di dalam bukaan lubang atas, menandakan lubang tembus tanpa perlu garis putus-putus. <strong>Latihan:</strong> Bagaimana cara menguji secara grafis apakah tepi bawah sebuah lubang tembus berdiameter 40 mm terlihat pada pelat tebal 15 mm di gambar isometrik? <strong>Kunci:</strong> Geser pusat elips 40 mm turun 15 mm sejajar sumbu ketebalan dan gambar busur tipisnya; bagian busur yang jatuh di dalam area elips atas adalah bagian yang terlihat nyata.</p>
<h4>Batas Cakupan</h4><p>Lubang Tembus vs Lubang (8.B); ke 8.C.</p>
<h4>Keterkaitan</h4><p>8.A ke 8.C. <strong>Sumber:</strong> Bertoline et al., ed.4, Bab 15; Giesecke et al., ed.15, Bab 15.</p>
<h4>Kesalahan umum</h4><p>Selalu menggambar garis lengkung di dasar lubang padahal tebal pelat 80 mm dan diameter lubang hanya 10 mm.</p>
</details>
<details><summary><h3>C. Konstruksi Kerucut dan Kerucut Terpancung dalam Isometrik</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menggambar kerucut (cone) dan kerucut terpancung (frustum) dengan garis singgung yang akurat ke elips alas.</p>
<h4>Poin bahasan</h4><ul><li>Penentuan elips alas dan titik puncak kerucut pada jarak tinggi T di sepanjang garis sumbu.</li><li>Penarikan dua garis lurus dari titik puncak P menyentuh elips alas secara tangensial.</li><li>Titik singgung kerucut TIDAK berada di ujung sumbu mayor elips alas.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Berbeda dengan silinder yang garis sisinya menyentuh ujung sumbu mayor, dua garis tepi kerucut ditarik dari titik puncak P dan menyentuh elips alas pada titik singgung yang bergeser ke arah belakang sumbu mayor.</p>
<h4>Rumus &amp; prosedur</h4><p>Pada kerucut terpancung (frustum), gambarlah elips alas besar dan elips puncak kecil pada ketinggian T, lalu tarik garis singgung luar yang menghubungkan kedua elips secara seragam.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Sebuah kerucut beralas diameter 60 mm dan tinggi 80 mm digambar dengan membuat elips alas di Z = 0, menaikkan titik puncak P ke Z = 80 mm pada garis sumbu vertikal pusat elips, lalu menarik garis lurus dari P menyentuh keliling terluar elips alas kanan dan kiri secara tangensial. <strong>Latihan:</strong> Mengapa garis tepi kerucut tegak tidak boleh ditarik ke ujung sumbu mayor elips alasnya seperti pada silinder? <strong>Kunci:</strong> Karena garis singgung dari titik puncak di atas sumbu elips menyentuh keliling elips di titik yang lebih tinggi daripada ujung sumbu mayor; menarik ke ujung sumbu mayor memotong bagian lengkung elips.</p>
<h4>Batas Cakupan</h4><p>Konstruksi Kerucut dan (8.C); ke 8.D.</p>
<h4>Keterkaitan</h4><p>8.B ke 8.D. <strong>Sumber:</strong> Giesecke et al., ed.15, Bab 15; Madsen & Madsen, ed.6, Bab 15.</p>
<h4>Kesalahan umum</h4><p>Menarik garis tepi kerucut ke ujung sumbu mayor horizontal elips alas hingga buat sudut patah di bawah elips.</p>
</details>
<details><summary><h3>D. Konstruksi Bola dan Ujung Bulat (Hemisphere) dalam Isometrik</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menggambar bola sejati dengan diameter sejati 1,2247 D pada Gambar Isometrik (atau D pada Proyeksi Isometrik).</p>
<h4>Poin bahasan</h4><ul><li>Kontur luar bola pada proyeksi ortogonal maupun aksonometri ortogonal selalu berupa LINGKARAN SEJATI.</li><li>Pada Proyeksi Isometrik (0,8165): diameter lingkaran bola = 1,00 * D.</li><li>Pada Gambar Isometrik (1:1): diameter lingkaran bola = 1,2247 * D (sama dengan sumbu mayor elips ekuator).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Karena simetri penuh ke segala arah, proyeksi ortogonal sebuah bola selalu berupa lingkaran sempurna. Pada Gambar Isometrik (skala sumbu 1:1, yang diperbesar 1,2247x ke proyeksi isometrik sejati), kontur bola wajib digambar lingkaran berdiameter 1,2247 * D.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur menggambar bola pada Gambar Isometrik (1:1): gambar dahulu elips ekuator berdiameter nominal D pada bidang X-Y, ukur panjang sumbu mayornya (= 1,2247 * D), lalu pakai panjang sumbu mayor itu diameter lingkaran terluar bola dengan jangka.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Sebuah ujung tuas berbentuk bola berdiameter D = 40 mm pada Gambar Isometrik 1:1 memiliki sumbu mayor elips ekuator 40 × 1,2247 = 49 mm. Maka lingkaran kontur luar bola digambar memakai jangka dengan diameter 49 mm (radius 24,5 mm), bukan 40 mm. <strong>Latihan:</strong> Pada Gambar Isometrik skala 1:1, berapa diameter lingkaran terluar bola jika diameter nominal bola adalah D = 50 mm? <strong>Kunci:</strong> Diameter lingkaran bola = 50 × 1,2247 = 61,24 mm (sama dengan panjang sumbu mayor elips diameter 50 mm).</p>
<h4>Batas Cakupan</h4><p>Konstruksi Bola dan (8.D); ke 8.E.</p>
<h4>Keterkaitan</h4><p>8.C ke 8.E. <strong>Sumber:</strong> Giesecke et al., ed.15, Bab 15; ISO 5456-3:1996.</p>
<h4>Kesalahan umum</h4><p>Menggambar lingkaran bola berdiameter 40 mm (sama dengan D nominal) di atas Gambar Isometrik 1:1 hingga bola tampak lebih kecil daripada silinder 40 mm yang menyambungnya.</p>
</details>
<details><summary><h3>E. Silinder Berpotongan dan Pipa Lengkung (Elbow) dalam Isometrik</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mensketsa pipa lengkung 90° dan sambungan T silinder secara proporsional.</p>
<h4>Poin bahasan</h4><ul><li>Pipa siku 90° (elbow): gambar garis sumbu busur seperempat elips beradius R_belok.</li><li>Penempatan beberapa lingkaran/elips penampang tegak lurus sumbu di sepanjang busur.</li><li>Penarikan selubung kurva singgung terluar menyelimuti elips-elips penampang.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk menggambar pipa siku 90° atau batang melengkung berpenampang bulat pada isometrik, tentukan dahulu busur lintasan sumbu pusatnya, lalu tempatkan penampang elips di titik awal, tengah (45°), dan akhir.</p>
<h4>Rumus &amp; prosedur</h4><p>Garis tepi pipa melingkar ditarik menyentuh titik terluar masing-masing elips penampang dengan lengkungan halus.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Sebuah pipa berdiameter 20 mm menekuk 90° dengan radius tekuk R40 pada bidang atas isometrik. Juru gambar menggambar seperempat elips busur sumbu beradius R40, lalu menggambar elips D20 di ujung masuk, titik tengah, dan ujung keluar, lalu menarik garis tepi pipa menyelimuti ketiganya. <strong>Latihan:</strong> Bagaimana urutan paling tepat menggambar pipa lengkung 90° berpenampang bulat dalam sketsa isometrik? <strong>Kunci:</strong> Gambar garis sumbu busur lintasan (seperempat elips radius tekuk) terlebih dahulu, tempatkan elips penampang pipa di ujung-ujung dan titik tengah busur, lalu tarik garis kontur luar menyentuh elips.</p>
<h4>Batas Cakupan</h4><p>Silinder Berpotongan dan (8.E); ke Bab 9.</p>
<h4>Keterkaitan</h4><p>8.D ke Bab 9. <strong>Sumber:</strong> Simmons, Maguire & Phelps, Manual of Engineering Drawing, ed.5, Bab 6; Bertoline et al., ed.4, Bab 15.</p>
<h4>Kesalahan umum</h4><p>Menggambar lengkungan siku pipa tanpa memutar orientasi elips penampang sesuai arah ujung pipa.</p>
</details>
</details>
<details>
<summary><h2>Bab 9: Potongan Isometrik bagi Memperlihatkan Rongga Dalam Benda</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas buat potongan penuh (full isometric section) dan potongan separuh/seperempat (half isometric section) sesuai ISO 5456-3 Klausul 4.5.</p>
<details><summary><h3>A. Prinsip Potongan Penuh Isometrik (Full Isometric Section)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menerapkan pemotongan penuh isometrik sepanjang bidang simetri bagi menyingkap rongga internal.</p>
<h4>Poin bahasan</h4><ul><li>Pemotongan benda tepat di sepanjang bidang koordinat tengah (misal X-Z atau Y-Z).</li><li>Penghilangan separuh benda depan agar penampang terpotong menghadap pengamat.</li><li>Kegunaan bagi komponen simetris atau silindris berongga bertingkat.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Potongan penuh isometrik membelah benda memakai satu bidang potong sejajar bidang koordinat utama hingga detail rongga dalam (seperti alur O-ring, lubang bertingkat, dan saluran oli) terlihat nyata dalam satu gambar 3D.</p>
<h4>Rumus &amp; prosedur</h4><p>Aturan gambar: gambar dahulu tampak penampang datarnya pada bidang potong tengah, baru tambahkan ketebalan ke belakang sejauh separuh kedalaman benda.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Sebuah rumah katup silindris panjang 100 mm dengan lubang bertingkat di dalam dipotong penuh sepanjang bidang sumbu X-Z. Seluruh separuh depan dihilangkan, menampakkan dinding atas-bawah serta dudukan pegas di tengah secara 3D. <strong>Latihan:</strong> Kapan potongan penuh isometrik lebih dipilih daripada potongan seperempat? <strong>Kunci:</strong> Ketika bentuk internal benda sangat kompleks atau tidak simetris kiri-kanan hingga butuh pembelahan seluruh panjang benda.</p>
<h4>Batas Cakupan</h4><p>Prinsip Potongan Penuh (9.A); ke 9.B.</p>
<h4>Keterkaitan</h4><p>Bab 8 ke 9.B; bagi Buku 16–21. <strong>Sumber:</strong> ISO 5456-3:1996, Klausul 4.5; Giesecke et al., ed.15, Bab 15.</p>
<h4>Kesalahan umum</h4><p>Menggambar potongan penuh isometrik pada benda yang jauh lebih efektif digambar dengan potongan seperempat (half section) karena menghilangkan terlalu banyak tampilan luar.</p>
</details>
<details><summary><h3>B. Potongan Seperempat / Separuh Isometrik (Half Isometric Section)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menggambar potongan seperempat isometrik dengan membuang seperempat bagian depan benda simetris.</p>
<h4>Poin bahasan</h4><ul><li>Dua bidang potong saling tegak lurus bertemu pada sumbu vertikal tengah (X-Z dan Y-Z).</li><li>Mempertahankan 3/4 tampilan luar benda sekaligus memperlihatkan irisan dalam.</li><li>Pilihan utama bagi flens, puli, rumah bantalan, dan katup simetris.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Potongan separuh isometrik (di dunia teknik sering disebut potongan seperempat karena 1/4 volume depan dihilangkan) memotong benda dengan dua bidang tegak lurus yang bertemu di sumbu simetri pusat.</p>
<h4>Rumus &amp; prosedur</h4><p>Keunggulan visual: pengamat langsung melihat kontur silinder luar di sisi kiri dan belakang sekaligus penampang rongga berarsir di kuadran depan.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Sebuah puli V-belt diameter 140 mm dipotong seperempat di bagian depan. Kuadran kiri-depan menampilkan alur sabuk luar penuh, sementara dua bidang potong tegak lurus di depan menampilkan penampang alur V, badan puli, hub, dan alur pasak. <strong>Latihan:</strong> Berapa bagian volume benda yang dibuang pada potongan separuh (half section) isometrik, dan berapa bidang potong yang membelahnya? <strong>Kunci:</strong> Seperempat (1/4) bagian depan volume benda dibuang memakai dua bidang potong yang saling tegak lurus.</p>
<h4>Batas Cakupan</h4><p>Potongan Seperempat / (9.B); ke 9.C.</p>
<h4>Keterkaitan</h4><p>9.A ke 9.C. <strong>Sumber:</strong> Giesecke et al., ed.15, Bab 15; Madsen & Madsen, ed.6, Bab 15.</p>
<h4>Kesalahan umum</h4><p>Menggambar kedua bidang potong saling tegak lurus dengan arah arsiran yang sama persis hingga tampak seperti satu bidang datar miring bukan sudut 90°.</p>
</details>
<details><summary><h3>C. Kaidah Sudut Arsiran pada Bidang Potong Isometrik Menurut ISO 5456-3</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menggambar garis arsiran pada bidang potong isometrik dengan sudut yang tepat menurut ISO 5456-3 Klausul 4.5.</p>
<h4>Poin bahasan</h4><ul><li>ISO 5456-3 Klausul 4.5: arsiran ditarik bersudut 45° ke sumbu proyeksi bidang potong (atau garis horizontal pada tampak isometrik ke sudut 60° ke horizontal).</li><li>Pada dua bidang potong tegak lurus (potongan seperempat): arah arsiran HARUS berlawanan (kiri miring +60°/kanan miring -60° atau horizontal) agar sudut siku 90° terbaca jelas.</li><li>Larangan mengarsir sejajar dengan salah satu rusuk bidang potong.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Menurut ISO 5456-3 Klausul 4.5, arsiran pada potongan aksonometri harus digambar sejajar dengan garis yang buat sudut 45° ke sumbu koordinat bidang potong (dalam isometrik, garis bersudut 45° pada bidang X-Z atau Y-Z terproyeksi garis bersudut 60° ke horizontal atau garis horizontal murni).</p>
<h4>Rumus &amp; prosedur</h4><p>Aturan praktis standar: pada bidang potong kanan (X-Z), tarik arsiran miring 60° ke kiri-atas (atau kanan-atas); pada bidang potong kiri (Y-Z), balik arah arsiran 60° berlawanan agar garis pertemuan vertikal di tengah terlihat tajam.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada potongan seperempat puli, bidang potong di sisi kanan-depan diarsir miring 60° ke kanan atas, sementara bidang potong di sisi kiri-depan diarsir miring 60° ke kiri atas; pertemuan kedua arah arsiran buat huruf V atau A terbalik tepat di sumbu pusat. <strong>Latihan:</strong> Mengapa arah garis arsiran harus berlawanan pada dua bidang potong yang bertemu di sumbu tengah pada potongan seperempat isometrik? <strong>Kunci:</strong> Agar perubahan sudut 90° antara kedua bidang potong itu langsung terbaca jelas secara visual dan tidak tampak seperti satu bidang datar tunggal.</p>
<h4>Batas Cakupan</h4><p>Kaidah Sudut Arsiran (9.C); ke 9.D.</p>
<h4>Keterkaitan</h4><p>9.B ke 9.D. <strong>Sumber:</strong> ISO 5456-3:1996, Klausul 4.5 & Gambar 2; Giesecke et al., ed.15, Bab 15.</p>
<h4>Kesalahan umum</h4><p>Mengarsir bidang potong isometrik dengan sudut 30° sejajar sumbu X atau Y hingga garis arsiran menyatu dengan rusuk tepi benda.</p>
</details>
<details><summary><h3>D. Potongan Sebagian (Broken-Out Isometric Section) bagi Detail Lokal</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membuat potongan sebagian di isometrik bagi memperlihatkan lubang kecil atau ulir lokal.</p>
<h4>Poin bahasan</h4><ul><li>Pemotongan area kecil dengan garis batas patahan bergelombang bebas (01.1).</li><li>Pengarsiran area padat di sekitar rongga lokal.</li><li>Menjaga keutuhan hampir seluruh benda luar.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Sama seperti di gambar ortogonal, potongan sebagian isometrik memecah hanya sedikit permukaan kulit luar dengan garis batas bebas 01.1 bagi menyingkap kedalaman lubang buntu, pasak, atau pen di dalam komponen.</p>
<h4>Rumus &amp; prosedur</h4><p>Garis batas patahan digambar tipis (01.1) melingkari area lokal pada permukaan isometrik dan diakhiri tepat pada tepi nyata benda atau tepi lubang.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada gambar isometrik sebuah poros pejal, ujung kanan poros dipecah sebagian dengan garis gelombang tipis bagi menampilkan lubang ulir M8 sedalam 16 mm beserta chamfer-nya. <strong>Latihan:</strong> Kapan potongan sebagian isometrik lebih baik daripada potongan seperempat penuh? <strong>Kunci:</strong> Ketika hanya ada satu fitur internal kecil (misal lubang pin atau pasak lokal) pada komponen yang hampir seluruhnya pejal.</p>
<h4>Batas Cakupan</h4><p>Potongan Sebagian (9.D); ke 9.E.</p>
<h4>Keterkaitan</h4><p>9.C ke 9.E. <strong>Sumber:</strong> Bertoline et al., ed.4, Bab 15.</p>
<h4>Kesalahan umum</h4><p>Menggambar garis batas patahan bebas terlalu lurus dan sejajar sumbu isometrik hingga terlihat seperti bagian benda yang memang terpotong rata.</p>
</details>
<details><summary><h3>E. Penerapan Aturan Bagian Tidak Diiris pada Potongan Isometrik Perakitan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menerapkan aturan konvensional tidak mengiris rusuk penguat, baut, dan poros pada potongan isometrik.</p>
<h4>Poin bahasan</h4><ul><li>Rusuk penguat tidak diarsir bila bidang potong membelah sejajar bidang rusuk.</li><li>Baut, mur, pin, dan poros pejal tetap utuh di dalam potongan isometrik rakitan.</li><li>Membedakan komponen bersebelahan lewat arah arsiran 60° yang berlawanan atau jarak berbeda.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Seluruh konvensi bagian yang tidak diiris di gambar ortogonal (Buku 14 Bab 11) tetap berlaku pada potongan isometrik: rusuk tipis tidak diarsir sejajar bidangnya dan pengikat standar dibiarkan utuh.</p>
<h4>Rumus &amp; prosedur</h4><p>Pada perakitan, dua komponen bersebelahan pada bidang potong yang sama dibedakan dengan mengubah sudut arsiran (misal +60° dan horizontal) atau kerapatan arsirannya.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada potongan seperempat rumah bantalan isometrik, rusuk penguat di tengah tampak utuh menonjol tanpa arsiran, sementara dinding rumah diarsir 60° dan bantalan bola di dalamnya tampak utuh tidak diarsir. <strong>Latihan:</strong> Bagaimana cara bedakan dua komponen bersebelahan pada satu bidang potong yang sama di gambar potongan isometrik? <strong>Kunci:</strong> Dengan memakai kemiringan arsiran yang berbeda (misal 60° ke kanan vs 60° ke kiri atau horizontal) serta jarak garis arsiran yang berbeda.</p>
<h4>Batas Cakupan</h4><p>Penerapan Aturan Bagian (9.E); ke Bab 10.</p>
<h4>Keterkaitan</h4><p>9.D ke Bab 10. <strong>Sumber:</strong> ISO 5456-3:1996, Klausul 4.5; Simmons, Maguire & Phelps, ed.5, Bab 6.</p>
<h4>Kesalahan umum</h4><p>Mengarsir penampang rusuk penguat atau memotong baut pengikat di gambar potongan isometrik perakitan.</p>
</details>
</details>
<details>
<summary><h2>Bab 10: Membaca Bentuk Tiga Dimensi dari Gambar Dua Dimensi Tampak Ortogonal</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih keterampilan menerjemahkan gambar kerja ortogonal (sudut pertama dan sudut ketiga) menjadi pemahaman struktur 3D sebelum mensketsa isometrik.</p>
<details><summary><h3>A. Verifikasi Simbol Proyeksi Sebelum Membaca Geometri 3D</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menjaga orientasi tampak atas dan tampak samping dari simbol proyeksi di kop sebelum membayangkan bentuk 3D.</p>
<h4>Poin bahasan</h4><ul><li>Pengecekan posisi lingkaran konsentris ke trapesium di kop ISO 7200.</li><li>Pemetaan sisi mana yang adalah muka depan, belakang, kiri, kanan, atas, bawah.</li><li>Pencegahan kesalahan membaca benda terbalik cermin.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Langkah mutlak sebelum mengonversi gambar 2D menjadi sketsa isometrik adalah mengidentifikasi apakah gambar memakai sudut pertama (Eropa) atau sudut ketiga (Amerika), agar sisi kanan dan kiri benda tidak tertukar.</p>
<h4>Rumus &amp; prosedur</h4><p>Pada sudut pertama, tampak kiri terletak di sebelah kanan tampak depan; pada sudut ketiga, tampak kanan terletak di sebelah kanan tampak depan.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Sebuah gambar kerja menampilkan simbol sudut ketiga. Tampak samping yang berada di sebelah kanan tampak depan langsung dikenali tampak dari arah kanan benda, hingga sisi kirinya adalah muka depan benda. <strong>Latihan:</strong> Jika sebuah tampak samping diletakkan di sebelah kanan tampak depan dan kop bertanda sudut pertama, dari arah mana tampak samping itu dilihat? <strong>Kunci:</strong> Dilihat dari sebelah KIRI benda (Tampak Samping Kiri).</p>
<h4>Batas Cakupan</h4><p>Verifikasi Simbol (10.A); ke 10.B.</p>
<h4>Keterkaitan</h4><p>Bab 9 ke 10.B; bagi Buku 16–21. <strong>Sumber:</strong> ISO 5456-2:1996; Buku 14 Bab 3.</p>
<h4>Kesalahan umum</h4><p>Langsung memulai sketsa isometrik dengan asumsi sudut ketiga padahal kop mencantumkan simbol sudut pertama.</p>
</details>
<details><summary><h3>B. Penentuan Orientasi Tampak Depan pada Kerangka Isometrik</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memposisikan tampak depan ortogonal pada bidang kanan-depan atau kiri-depan sumbu isometrik.</p>
<h4>Poin bahasan</h4><ul><li>Umumnya tampak depan ortogonal ditempatkan di bidang kiri-depan (Y-Z) atau kanan-depan (X-Z).</li><li>Pemilihan arah agar bagian benda yang paling banyak bercoak menghadap ke atas dan depan.</li><li>Menghindari fitur penting tersembunyi di sisi belakang kotak isometrik.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Tidak ada aturan kaku apakah tampak depan ortogonal harus ditaruh di kiri atau kanan sumbu Z pada isometrik; pilihan terbaik adalah orientasi yang membuat fitur terbanyak menghadap langsung ke pengamat.</p>
<h4>Rumus &amp; prosedur</h4><p>Prinsip orientasi: jika tampak samping kanan lebih detail daripada tampak samping kiri, taruh tampak depan di kiri sumbu Z dan tampak samping kanan di kanan sumbu Z.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Sebuah braket memiliki takik rumit di sisi kanan dan sisi atas. Maka tampak depan diletakkan di bidang kiri-depan (miring 30° ke kiri), hingga tampak samping kanan berada di bidang kanan-depan (miring 30° ke kanan) dan tampak atas berada di atasnya. <strong>Latihan:</strong> Bagaimana cara memilih apakah tampak depan ortogonal ditaruh di sisi kiri atau kanan sumbu vertikal Z di sketsa isometrik? <strong>Kunci:</strong> Taruh di sisi yang memungkinkan tampak samping yang lebih informatif (kanan atau kiri) ikut menghadap ke arah pengamat.</p>
<h4>Batas Cakupan</h4><p>Penentuan Orientasi (10.B); ke 10.C.</p>
<h4>Keterkaitan</h4><p>10.A ke 10.C. <strong>Sumber:</strong> Giesecke et al., ed.15, Bab 15.</p>
<h4>Kesalahan umum</h4><p>Meletakkan sisi yang bercoak menghadap ke belakang hingga seluruh detailnya tertutup badan balok di sketsa isometrik.</p>
</details>
<details><summary><h3>C. Pemetaan Permukaan Datar, Anak Tangga, dan Bidang Miring Antar-Tampak</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membaca kedalaman setiap permukaan tertutup pada tampak depan melalui proyeksi ke tampak atas dan tampak samping.</p>
<h4>Poin bahasan</h4><ul><li>Setiap area tertutup pada tampak depan adalah satu permukaan datar, miring, atau lengkung.</li><li>Mencari pasangan garis lurus atau area dari daerah tertutup itu di tampak atas.</li><li>Mengelompokkan fitur sesuai jarak kedalaman (sumbu Y) dari muka depan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Setiap garis batas di dalam siluet tampak depan berarti ada perubahan kedalaman (anak tangga) atau perubahan kemiringan (bidang miring). Nilai kedalaman eksaknya dibaca dari tampak atas atau tampak samping.</p>
<h4>Rumus &amp; prosedur</h4><p>Aturan identifikasi: persegi panjang di tampak depan + persegi panjang di tampak atas + trapesium/miring di tampak samping = bidang miring dari depan ke belakang.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada tampak depan terlihat dua persegi panjang berdampingan. Tampak atas di bawahnya memperlihatkan bagian kiri selebar penuh 50 mm, sementara bagian kanan hanya selebar 25 mm di sisi belakang. Maka bagian kanan adalah anak tangga yang mundur 25 mm dari muka depan. <strong>Latihan:</strong> Jika sebuah fitur tampak persegi panjang di tampak depan dan tampak atas, tetapi tampak garis miring tunggal pada tampak samping, bentuk permukaan apakah fitur tersebut? <strong>Kunci:</strong> Bidang miring datar yang melandai dari depan ke belakang (atau dari belakang ke depan).</p>
<h4>Batas Cakupan</h4><p>Pemetaan Permukaan (10.C); ke 10.D.</p>
<h4>Keterkaitan</h4><p>10.B ke 10.D. <strong>Sumber:</strong> Bertoline et al., ed.4, Bab 5 & 15.</p>
<h4>Kesalahan umum</h4><p>Mengira dua area tertutup pada tampak depan berada pada satu bidang datar yang sama.</p>
</details>
<details><summary><h3>D. Menafsirkan Fitur Silindris, Lubang, dan Alur dari Garis Tersembunyi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengenali posisi lubang, ceruk, dan bos silindris dari kombinasi garis lingkaran dan garis putus-putus.</p>
<h4>Poin bahasan</h4><ul><li>Lingkaran + dua garis putus-putus sejajar menembus = lubang tembus.</li><li>Lingkaran + dua garis putus-putus berhenti di garis horizontal = lubang buntu.</li><li>Dua lingkaran konsentris + garis putus-putus bertingkat = counterbore atau bos bertingkat.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Garis putus-putus pada dua tampak 2D memberi informasi kedalaman atau tembusnya lubang, yang di sketsa isometrik nanti digambarkan bukaan nyata (tanpa garis putus-putus).</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa tanda kedalaman (garis alas lubang atau tembus penuh) sebelum menggambar lingkaran elips di permukaan benda.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Tampak atas menampilkan dua lingkaran konsentris D30 dan D16. Tampak depan menampilkan garis putus-putus D30 turun sedalam 10 mm lalu menyempit menjadi D16 menembus hingga alas. Ini adalah lubang counterbore D30x10 dengan lubang tembus D16. <strong>Latihan:</strong> Bagaimana bedakan antara bos silindris menonjol dan lubang counterbore dari gambar tiga tampak 2D? <strong>Kunci:</strong> Bos silindris menonjol tampak garis nyata (01.2) menonjol keluar dari kontur bidang pada tampak depan/samping, sementara lubang counterbore tampak garis putus-putus (02.1) masuk ke dalam badan benda.</p>
<h4>Batas Cakupan</h4><p>Menafsirkan Fitur (10.D); ke 10.E.</p>
<h4>Keterkaitan</h4><p>10.C ke 10.E. <strong>Sumber:</strong> Madsen & Madsen, ed.6, Bab 5 & 15.</p>
<h4>Kesalahan umum</h4><p>Menggambar tonjolan bos keluar padahal garis putus-putus di tampak depan memperlihatkan lubang masuk ke dalam.</p>
</details>
<details><summary><h3>E. Latihan Dekomposisi Benda Kompleks Menjadi Primitif Geometri</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memecah gambar ortogonal kompleks menjadi gabungan balok, prisma, silinder, dan pengurangan lubang.</p>
<h4>Poin bahasan</h4><ul><li>Identifikasi komponen dasar (base block), penyangga tegak (upright), dan rusuk (rib).</li><li>Penentuan urutan perakitan mental: bangun badan dasar dulu, tambah tonjolan, baru kurangi lubang.</li><li>Pengecekan kesesuaian seluruh garis nyata dan tersembunyi ke model mental.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Dekomposisi primitif (CSG — Constructive Solid Geometry mental) memecah benda mesin rumit menjadi penjumlahan (union) dan pengurangan (subtraction) bentuk-bentuk dasar sederhana.</p>
<h4>Rumus &amp; prosedur</h4><p>Urutan dekomposisi: (1) Pelat dasar, (2) Dinding/bos tegak, (3) Rusuk/fillet penyambung, (4) Alur/lubang bor.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Sebuah braket bantalan dipecah menjadi: pelat dasar 100 x 50 x 15 mm + dua dinding tegak 15 x 50 x 45 mm + silinder bos D40 x 30 mm - lubang tembus D20 - dua lubang alas D12. <strong>Latihan:</strong> Mengapa memecah komponen rumit menjadi bentuk dasar (balok, silinder, lubang) mempermudah buat sketsa isometrik? <strong>Kunci:</strong> Karena setiap primitif dasar memiliki aturan susunan isometrik yang jelas (kotak batas bagi balok/prisma, empat-pusat bagi silinder) dan mudah dirangkai secara bertahap.</p>
<h4>Batas Cakupan</h4><p>Latihan Dekomposisi (10.E); ke 10.F.</p>
<h4>Keterkaitan</h4><p>10.D ke 10.F. <strong>Sumber:</strong> Bertoline et al., ed.4, Bab 15.</p>
<h4>Kesalahan umum</h4><p>Mencoba memvisualisasikan seluruh detail rumit secara serentak tanpa memecahnya menjadi primitif dasar.</p>
</details>
<details><summary><h3>F. Uji Silang Model Mental dengan Mengidentifikasi Jumlah Permukaan Benda</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menghitung dan memverifikasi kecocokan jumlah permukaan antara gambar ortogonal dan model 3D yang dibayangkan.</p>
<h4>Poin bahasan</h4><ul><li>Menghitung setiap permukaan tampak pada tampak depan, atas, dan samping.</li><li>Memastikan tidak ada garis nyata yang terlewat atau berlebih pada model mental.</li><li>Persiapan akhir sebelum menarik garis di kertas sketsa isometrik.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Setiap garis pada tampak 2D harus berkorespondensi dengan tepi pertemuan dua permukaan atau batas siluet pada model 3D yang dibayangkan.</p>
<h4>Rumus &amp; prosedur</h4><p>Jika model mental yang dibayangkan tidak menghasilkan salah satu garis yang ada di gambar ortogonal (atau memunculkan garis baru yang tidak ada di ortogonal), tinjau ulang interpretasi kedalaman fitur.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Setelah membayangkan bentuk 3D sebuah blok bercoak, pembaca menyadari ada satu garis vertikal tambahan di tampak depan yang belum terjelaskan. Pemeriksaan ulang di tampak atas memperlihatkan adanya alur dangkal selebar 10 mm di bagian belakang yang sebelumnya terlewat. <strong>Latihan:</strong> Apa yang harus dilakukan jika model 3D yang dibayangkan ternyata tidak memiliki garis yang sesuai salah satu garis nyata di gambar ortogonal? <strong>Kunci:</strong> Hentikan gambar dan periksa kembali proyeksi garis itu ke dua tampak lainnya bagi menemukan fitur anak tangga atau kemiringan yang terlewat.</p>
<h4>Batas Cakupan</h4><p>Uji Silang Model Mental (10.F); ke Bab 11.</p>
<h4>Keterkaitan</h4><p>10.E ke Bab 11. <strong>Sumber:</strong> Giesecke et al., ed.15, Bab 5 & 15.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan satu garis kecil pada tampak 2D saat memulai sketsa isometrik.</p>
</details>
</details>
<details>
<summary><h2>Bab 11: Menggambar Isometrik dari Tiga Tampak Ortogonal Langkah demi Langkah</h2></summary>
<p><strong>Catatan:</strong> Bab ini memandu penyusunan gambar isometrik utuh dari tiga tampak 2D (depan, atas, samping) .</p>
<details><summary><h3>A. Membangun Kotak Pembungkus (Boxing-In) dari Dimensi Ekstrem Tiga Tampak</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu tetapkan panjang, lebar, dan tinggi total dari gambar multiview bagi buat kotak batas isometrik.</p>
<h4>Poin bahasan</h4><ul><li>Ekstraksi nilai maksimum L, W, dan H dari tampak depan, atas, dan samping.</li><li>Konstruksi prisma kotak tipis dengan sudut sumbu 30 derajat kiri-kanan.</li><li>Verifikasi kesesuaian orientasi tampak depan ke sumbu X atau Y.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Metode kotak batas (bounding box) memetakan dimensi maksimum panjang (L), lebar (W), dan tinggi (H) dari tampak 2D ke kerangka balok isometrik tipis sebelum fitur dipahat atau ditambah.</p>
<h4>Rumus &amp; prosedur</h4><p>Penentuan sumbu kotak: L diambil dari tampak depan/atas ke sumbu X (30 deg kiri), W diambil dari tampak atas/samping ke sumbu Y (30 deg kanan), dan H diambil dari tampak depan/samping ke sumbu Z vertikal.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Dari tampak depan tercatat L = 120 mm dan H = 75 mm; dari tampak atas tercatat W = 60 mm. Kerangka balok isometrik tipis dibuat 120 x 60 x 75 mm dengan skala 1:1 sesuai konvensi sketsa teknik standar. <strong>Latihan:</strong> Dimensi apa saja yang harus diekstrak pertama kali dari tiga tampak 2D sebelum menggambar sketsa isometrik? <strong>Kunci:</strong> Panjang maksimum (L), lebar maksimum (W), dan tinggi maksimum (H) bagi buat kotak batas.</p>
<h4>Batas Cakupan</h4><p>Membangun Kotak (11.A); ke 11.B.</p>
<h4>Keterkaitan</h4><p>Bab 10 ke 11.B; bagi Buku 16–21. <strong>Sumber:</strong> Giesecke et al., ed.15, Bab 15; ISO 5456-3:1996, Klausul 5.1.</p>
<h4>Kesalahan umum</h4><p>Menggambar fitur langsung tanpa kotak batas hingga total tinggi atau lebar bagian belakang melenceng beberapa milimeter.</p>
</details>
<details><summary><h3>B. Memindahkan Fitur Bidang Utama (Bidang Depan, Atas, dan Samping) ke Sisi Kotak</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memetakan profil kontur luar dari tiap tampak 2D ke permukaan kotak batas.</p>
<h4>Poin bahasan</h4><ul><li>Pemindahan bidang datar yang menempel langsung pada muka kotak batas.</li><li>Penggunaan jarak offset dari tepi referensi kotak, bukan pengukuran sudut bebas.</li><li>Konsistensi garis susunan tipis sebelum penebalan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Setiap fitur yang terletak tepat pada bidang terluar benda dipindahkan terlebih dahulu ke permukaan kotak batas memakai jarak koordinat di sumbu X, Y, dan Z.</p>
<h4>Rumus &amp; prosedur</h4><p>Pemindahan koordinat: titik sudut P(x, y, z) diukur sejajar tepi kotak sejauh x dari asal, y ke dalam, dan z ke atas; tidak pernah memakai busur derajat bagi garis non-isometrik.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada tampak depan terdapat coakan kiri setinggi 25 mm dan lebar 40 mm yang menempel di muka depan. Pada muka depan kotak, ukur 40 mm sepanjang X dan 25 mm turun sepanjang Z bagi buat profil muka depan. <strong>Latihan:</strong> Bagaimana cara tetapkan posisi garis miring (non-isometrik) pada permukaan kotak batas? <strong>Kunci:</strong> Dengan tetapkan koordinat kedua titik ujungnya di sumbu utama X, Y, Z pada tepi kotak lalu menghubungkannya.</p>
<h4>Batas Cakupan</h4><p>Memindahkan Fitur Bidang (11.B); ke 11.C.</p>
<h4>Keterkaitan</h4><p>11.A ke 11.C. <strong>Sumber:</strong> Bertoline et al., ed.4, Bab 15; Giesecke et al., ed.15, Bab 15.</p>
<h4>Kesalahan umum</h4><p>Menebalkan seluruh sisi kotak batas pada tahap awal padahal sebagian sudut kotak akan terpotong oleh coakan.</p>
</details>
<details><summary><h3>C. Mengonstruksi Bidang Miring dan Bidang Oblik Menggunakan Koordinat Kotak</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menggambar chamfers, lereng (slope), dan bidang miring ganda di dalam kotak batas.</p>
<h4>Poin bahasan</h4><ul><li>Identifikasi titik awal dan titik akhir garis non-isometrik pada sumbu ortogonal.</li><li>Penarikan garis penghubung langsung antar titik ujung terkoordinat.</li><li>Pemastian kesejajaran tepi bidang miring yang berhadapan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Garis non-isometrik adalah garis yang tidak sejajar dengan sumbu X, Y, maupun Z; panjangnya di isometrik tidak sama dengan panjang sebenarnya hingga harus digambar melalui koordinat titik ujungnya.</p>
<h4>Rumus &amp; prosedur</h4><p>Jika bidang miring memiliki tinggi h dan alas b pada tampak depan, tandai jarak b sepanjang X dan h sepanjang Z dari titik sudut kotak, hubungkan kedua tanda, lalu salin segmen paralel sejauh ketebalan W sepanjang Y.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Sebuah blok penahan memiliki talang miring dengan alas 30 mm (sumbu X) dan tinggi 20 mm (sumbu Z) selebar 50 mm (sumbu Y). Panjang miring nyata sqrt(30^2 + 20^2) = 36,06 mm tidak diukur langsung, melainkan diplot dari titik (30,0) ke (0,20) lalu ditarik 50 mm sejajar Y. <strong>Latihan:</strong> Mengapa panjang garis miring tidak boleh diukur dan disalin langsung ke gambar isometrik? <strong>Kunci:</strong> Karena garis non-isometrik mengalami distorsi pemendekan atau pemanjangan yang berbeda dari rasio sumbu utama, hingga hanya akurat jika ditentukan lewat titik ujungnya.</p>
<h4>Batas Cakupan</h4><p>Mengonstruksi Bidang (11.C); ke 11.D.</p>
<h4>Keterkaitan</h4><p>11.B ke 11.D. <strong>Sumber:</strong> Giesecke et al., ed.15, Bab 15; ISO 5456-3:1996, Klausul 5.1.</p>
<h4>Kesalahan umum</h4><p>Mengukur panjang garis miring 36,06 mm dengan penggaris dan memasukkannya langsung pada sudut sembarang.</p>
</details>
<details><summary><h3>D. Menempatkan Lubang, Bos, dan Busur Bulat ke dalam Kerangka Isometrik</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengintegrasikan fitur silindris dan lengkung ke bidang isometrik yang terbentuk.</p>
<h4>Poin bahasan</h4><ul><li>Penentuan pusat elips melalui garis sumbu sejajar X, Y, atau Z.</li><li>Konstruksi ketupat batas berdiameter D pada bidang miring isometrik yang sesuai.</li><li>Penambahan garis kontur luar tangensial bagi silinder atau lubang tembus.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Fitur melingkar seperti lubang bor, pin, atau bos silindris ditempatkan dengan menggambar garis pusat sejajar sumbu isometrik bidang tempat fitur berada, lalu menyusun ketupat berukuran D x D.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk bos atau lubang berdiameter D dengan kedalaman t, buat ketupat D x D di permukaan atas, susunan elips empat pusat, geser titik pusat sebesar t di sumbu kedalaman bagi elips dasar/belakang, dan gambar garis singgung terluar.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Sebuah pelat alas tebal 15 mm memiliki lubang bor diameter 30 mm di tengah muka atas. Belah ketupat 30 x 30 mm dibuat di muka atas, digambar elips penuh, lalu lengkung dasar lubang digeser turun 15 mm di sumbu Z bagi memperlihatkan ketebalan dinding lubang yang terlihat. <strong>Latihan:</strong> Kapan busur dasar lubang tembus terlihat di isometrik? <strong>Kunci:</strong> Ketika ketebalan pelat t lebih kecil daripada jarak vertikal dari pusat elips atas ke tepi bawah busur elips bawah hingga bagian dinding belakang lubang masih masuk dalam bukaan elips atas.</p>
<h4>Batas Cakupan</h4><p>Menempatkan Lubang, Bos, (11.D); ke 11.E.</p>
<h4>Keterkaitan</h4><p>11.C ke 11.E. <strong>Sumber:</strong> Giesecke et al., ed.15, Bab 15; Madsen & Madsen, ed.6, Bab 16.</p>
<h4>Kesalahan umum</h4><p>Lupa menggambar busur bawah lubang tembus pada pelat tipis padahal bagian dalam lubang terlihat dari sudut pandang isometrik.</p>
</details>
<details><summary><h3>E. Pemeriksaan Silang Garis Terlihat, Garis Tersembunyi, dan Konsistensi Tiga Tampak</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memverifikasi hasil gambar isometrik ke ketiga tampak 2D asalnya.</p>
<h4>Poin bahasan</h4><ul><li>Pengecekan satu-per-satu setiap permukaan pada tampak depan, atas, dan samping.</li><li>Penghapusan garis susunan dan garis tersembunyi menurut konvensi ISO 5456-3.</li><li>Verifikasi penutupan sudut (vertex closure) pada semua pertemuan tiga rusuk.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Menurut ISO 5456-3 Klausul 4.5, garis tepi dan kontur tersembunyi umumnya dihilangkan dari gambar aksonometri kecuali sangat diperlukan bagi memperjelas bentuk internal.</p>
<h4>Rumus &amp; prosedur</h4><p>Aturan verifikasi simpul: pada setiap sudut luar balok atau pertemuan bidang datar ortogonal, umumnya bertemu tepat tiga garis batas permukaan yang terlihat; garis susunan kotak batas dihapus bersih sebelum penebalan.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Setelah selesai menggambar braket bertangga dari tiga tampak, lakukan audit: hitung jumlah bidang datar pada tampak depan (3 bidang), tampak atas (4 bidang), dan tampak samping (3 bidang), lalu pastikan seluruhnya tampak dan terhubung rapat pada isometrik. <strong>Latihan:</strong> Bagaimana perlakuan standar ISO 5456-3 ke garis tersembunyi di gambar aksonometri? <strong>Kunci:</strong> Garis tersembunyi pada umumnya tidak digambar pada proyeksi aksonometri kecuali bila tanpanya gambar menjadi ambigu.</p>
<h4>Batas Cakupan</h4><p>Pemeriksaan Silang Garis (11.E); ke 11.F.</p>
<h4>Keterkaitan</h4><p>11.D ke 11.F. <strong>Sumber:</strong> ISO 5456-3:1996, Klausul 4.5.</p>
<h4>Kesalahan umum</h4><p>Membiarkan garis putus-putus (hidden lines) memenuhi seluruh gambar isometrik hingga gambar tampak kusut dan sulit dibaca.</p>
</details>
<details><summary><h3>F. Penebalan Garis Akhir dan Dokumentasi Sketsa Tangan Maupun CAD</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menebalkan kontur akhir sesuai standar ketebalan garis ISO 128-2 dan menyiapkan anotasi minimal.</p>
<h4>Poin bahasan</h4><ul><li>Pembedaan ketebalan garis benda (0,5–0,7 mm) dan garis sumbu/susunan (0,25 mm).</li><li>Penambahan garis sumbu pusat elips pada lubang dan silinder sesuai ISO 5456-3.</li><li>Penulisan label orientasi atau keterangan tanpa ukuran produksi penuh.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Penebalan akhir memakai garis tipe A (tebal kontinu) bagi seluruh kontur benda yang terlihat dan garis tipe G (tipis bertitik-garis) bagi sumbu simetri lubang atau silinder.</p>
<h4>Rumus &amp; prosedur</h4><p>Rasio ketebalan garis mengikuti deret ISO 128-2 sebesar 2:1 (misalnya garis benda 0,5 mm dan garis sumbu 0,25 mm), dengan sambungan sudut tajam yang bersih tanpa garis berlebih (overhang).</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada sketsa isometrik flens poros, kontur luar flens dan lubang baut ditebalkan dengan pensil 2B atau pena 0,5 mm, sementara garis pusat sumbu lubang tetap memakai pena 0,25 mm berpola garis-titik. <strong>Latihan:</strong> Berapa rasio ketebalan standar antara garis kontur benda dan garis sumbu di gambar aksonometri akhir? <strong>Kunci:</strong> Rasio 2:1 menurut ISO 128-2, misalnya 0,5 mm bagi kontur terlihat dan 0,25 mm bagi garis sumbu.</p>
<h4>Batas Cakupan</h4><p>Penebalan Garis Akhir (11.F); ke Bab 12.</p>
<h4>Keterkaitan</h4><p>11.E ke Bab 12. <strong>Sumber:</strong> ISO 128-2:2020; ISO 5456-3:1996, Klausul 4.4.</p>
<h4>Kesalahan umum</h4><p>Menebalkan garis susunan kotak batas sama tebalnya dengan kontur benda hingga bentuk produk tenggelam di dalam kotak.</p>
</details>
</details>
<details>
<summary><h2>Bab 12: Anotasi Ringan pada Sketsa: Panah Aliran dan Penanda Permukaan Fungsi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pakai anotasi ringkas (panah aliran, penanda muka datum, dan catatan singkat) di gambar aksonometri tanpa melanggar larangan dimensi produksi.</p>
<details><summary><h3>A. Aturan Anotasi Ringan dan Prinsip Menghindari Dimensi Produksi Penuh</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menerapkan batasan anotasi di gambar aksonometri agar tetap komunikatif dan patuh standar.</p>
<h4>Poin bahasan</h4><ul><li>Larangan umum mencantumkan dimensi manufaktur lengkap di gambar piktorial.</li><li>Kapan dimensi total (overall dimensions) atau catatan singkat diperbolehkan.</li><li>Pemisahan fungsi antara gambar kerja ortogonal dan gambar ilustrasi aksonometri.</li></ul>
<h4>Definisi &amp; notasi</h4><p>ISO 5456-3 Klausul 4.6 menegaskan pemberian ukuran pada representasi aksonometri pada prinsipnya dihindari; dimensi produksi penuh selalu ditempatkan di gambar ortogonal (Buku 14).</p>
<h4>Rumus &amp; prosedur</h4><p>Jika ukuran terpaksa dicantumkan pada sketsa aksonometri (misal dimensi amplop ruang mesin L x W x H), garis ekstensi dan garis ukur harus terletak sejajar dengan sumbu utama bidang yang diukur (aligned with isometric planes).</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada gambar isometrik unit pompa, tidak dicantumkan toleransi lubang H7 atau ukuran chamfer 1x45 deg; cukup dicantumkan dimensi amplop 'Panjang Total 450 mm' dan 'Tinggi 320 mm' sejajar bidang isometrik bagi keperluan tata letak instalasi. <strong>Latihan:</strong> Apa prinsip utama ISO 5456-3 Klausul 4.6 terkait pencantuman ukuran di gambar aksonometri? <strong>Kunci:</strong> Pemberian ukuran di gambar aksonometri umumnya dihindari; jika tetap diperlukan, harus mengikuti aturan proyeksi ortogonal pada bidang isometrik.</p>
<h4>Batas Cakupan</h4><p>Aturan Anotasi Ringan (12.A); ke 12.B.</p>
<h4>Keterkaitan</h4><p>Bab 11 ke 12.B; bagi Buku 16–21. <strong>Sumber:</strong> ISO 5456-3:1996, Klausul 4.6; ISO 129-1:2018.</p>
<h4>Kesalahan umum</h4><p>Menjejalkan puluhan ukuran toleransi manufaktur ke di gambar isometrik hingga garis ekstensi saling bertabrakan.</p>
</details>
<details><summary><h3>B. Simbol Panah Aliran Fluida, Panah Arah Gerak, dan Gaya pada Sketsa</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menggambar panah aliran dan panah kinematik yang konsisten dengan sumbu isometrik.</p>
<h4>Poin bahasan</h4><ul><li>Orientasi panah aliran sejajar sumbu X, Y, atau Z benda.</li><li>Pembedaan visual antara panah aliran fluida, panah gerak rotasi/translasi, dan panah gaya.</li><li>Label singkat media atau arah putaran (CW/CCW).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Panah aliran dan panah gerak pada sketsa aksonometri membantu uraikan fungsi mekanisme atau jalur fluida dalam sistem mekanikal tanpa butuh teks panjang.</p>
<h4>Rumus &amp; prosedur</h4><p>Panah translasi dan aliran digambar sejajar sumbu isometrik jalur pipa/batang (30 deg kiri, 30 deg kanan, atau vertikal); panah rotasi digambar mengikuti lengkung busur elips isometrik yang tegak lurus sumbu putar poros.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada sketsa isometrik katup searah (check valve), panah aliran masuk digambar dari kiri di sumbu X (+30 deg) dengan label 'INLET', dan panah keluar ke kanan dengan label 'OUTLET'. <strong>Latihan:</strong> Bagaimana seharusnya arah panah rotasi digambar pada ujung poros dalam sketsa isometrik? <strong>Kunci:</strong> Mengikuti sebagian busur elips isometrik yang bidangnya tegak lurus ke sumbu putar poros.</p>
<h4>Batas Cakupan</h4><p>Simbol Panah Aliran (12.B); ke 12.C.</p>
<h4>Keterkaitan</h4><p>12.A ke 12.C. <strong>Sumber:</strong> ISO 5456-3:1996, Klausul 4.2; Giesecke et al., ed.15, Bab 15.</p>
<h4>Kesalahan umum</h4><p>Menggambar panah lurus horizontal mendatar di layar padahal pipa di isometrik miring 30 derajat.</p>
</details>
<details><summary><h3>C. Penanda Permukaan Fungsi, Bidang Kontak, dan Muka Pasang (Mating Surfaces)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menandai permukaan kritis seperti bidang dudukan bantalan, muka segel, atau datum perakitan pada sketsa.</p>
<h4>Poin bahasan</h4><ul><li>Teknik arsiran ringan atau penebalan tepi bidang kontak.</li><li>Penggunaan garis penunjuk (leader line) miring dengan titik atau panah di permukaan.</li><li>Kode singkat fungsi permukaan (misalnya 'Muka Mesin Halus' atau 'Bidang Kontak').</li></ul>
<h4>Definisi &amp; notasi</h4><p>Penanda permukaan fungsi memperlihatkan kepada teknisi atau perancang bagian mana yang menjadi referensi pasang (mating face) atau area penyegelan kritis.</p>
<h4>Rumus &amp; prosedur</h4><p>Garis penunjuk ditarik keluar pada sudut sekitar 45–60 derajat ke garis horizontal kertas agar tidak berimpit dengan sumbu isometrik 30 derajat, berujung titik bulat hitam jika menunjuk ke dalam area permukaan, atau panah jika menunjuk ke garis tepi.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada sketsa isometrik rumah pompa, permukaan datar tempat gasket dipasang ditunjuk oleh garis penunjuk berakhir titik hitam dengan catatan singkat 'Permukaan Segel Rata (Lihat Gambar Kerja)'. <strong>Latihan:</strong> Mengapa garis penunjuk (leader line) di isometrik sebaiknya tidak bersudut 30 derajat? <strong>Kunci:</strong> Agar tidak tertukar secara visual dengan rusuk benda yang sejajar sumbu isometrik 30 derajat.</p>
<h4>Batas Cakupan</h4><p>Penanda Permukaan (12.C); ke 12.D.</p>
<h4>Keterkaitan</h4><p>12.B ke 12.D. <strong>Sumber:</strong> ISO 128-2:2020; ISO 129-1:2018.</p>
<h4>Kesalahan umum</h4><p>Menarik garis penunjuk pada sudut tepat 30 derajat hingga terlihat seperti rusuk baru benda.</p>
</details>
<details><summary><h3>D. Balon Nomor Komponen (Item Callouts) dan Tata Letak Daftar Bagian Ringkas</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menempatkan balon nomor komponen secara rapi di sekeliling sketsa aksonometri.</p>
<h4>Poin bahasan</h4><ul><li>Penomoran berurutan searah jarum jam atau sesuai urutan perakitan.</li><li>Garis penunjuk tanpa persilangan antara balon dan komponen.</li><li>Sinkronisasi nomor balon dengan tabel daftar bagian (BOM) ringkas.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Balon nomor (item balloons) di isometrik rakitan menghubungkan bentuk visual komponen dengan nama dan jumlahnya pada daftar bagian (Bill of Materials).</p>
<h4>Rumus &amp; prosedur</h4><p>Balon berdiameter seragam (misalnya 8–10 mm) disejajarkan pada garis bantu vertikal atau horizontal di luar kontur gambar, dengan garis penunjuk tidak saling memotong dan berakhir dengan titik di permukaan komponen.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada sketsa rakitan kopling flens, komponen diberi balon 1 (Flens Kiri), 2 (Baut M10 x 4), 3 (Mur M10 x 4), dan 4 (Flens Kanan) tersusun rapi di sisi kanan dan kiri gambar. <strong>Latihan:</strong> Di mana ujung garis penunjuk balon komponen harus berakhir menurut konvensi gambar teknik? <strong>Kunci:</strong> Berakhir dengan titik hitam jika menunjuk ke dalam permukaan komponen, atau dengan panah jika menunjuk ke garis tepi komponen.</p>
<h4>Batas Cakupan</h4><p>Balon Nomor Komponen (12.D); ke 12.E.</p>
<h4>Keterkaitan</h4><p>12.C ke 12.E. <strong>Sumber:</strong> ISO 6433:2012, Technical product documentation — Part references.</p>
<h4>Kesalahan umum</h4><p>Meletakkan balon nomor bertumpuk di atas badan komponen hingga menutupi detail rusuk isometrik.</p>
</details>
<details><summary><h3>E. Penulisan Teks Miring Isometrik vs Teks Tegak pada Catatan Sketsa</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu bedakan kapan teks ditulis tegak (standar ISO 3098) dan kapan teks dibuat miring mengikuti bidang isometrik.</p>
<h4>Poin bahasan</h4><ul><li>Teks catatan luar dan balon nomor selalu tegak horizontal sesuai ISO 3098-2.</li><li>Teks ukuran atau label permukaan yang menempel di bidang isometrik dimiringkan 30 derajat.</li><li>Keterbacaan huruf pada ukuran kertas A4/A3.</li></ul>
<h4>Definisi &amp; notasi</h4><p>ISO 3098-2 mengatur standar huruf teknik agar tetap terbaca jelas; catatan umum dan label balon selalu ditulis horizontal tegak lurus ke bingkai gambar.</p>
<h4>Rumus &amp; prosedur</h4><p>Jika teks dimensi terpaksa ditulis di bidang isometrik, garis miring huruf disesuaikan agar sejajar sumbu bidang (kemiringan 30 deg dan sudut huruf 60 deg), namun bagi catatan sketsa ringkas selalu utamakan teks horizontal dengan garis penunjuk.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Nomor balon '1', '2', '3' dan catatan 'ARAH ALIRAN' di luar pipa ditulis horizontal tegak dengan tinggi huruf 3,5 mm agar mudah dibaca tanpa memiringkan kepala. <strong>Latihan:</strong> Bagaimana orientasi standar bagi teks catatan umum dan balon nomor komponen di isometrik? <strong>Kunci:</strong> Tetap ditulis horizontal tegak lurus ke bingkai gambar agar mudah dibaca.</p>
<h4>Batas Cakupan</h4><p>Penulisan Teks Miring (12.E); ke 12.F.</p>
<h4>Keterkaitan</h4><p>12.D ke 12.F. <strong>Sumber:</strong> ISO 3098-2:2000; ISO 5456-3:1996, Klausul 4.6.</p>
<h4>Kesalahan umum</h4><p>Memiringkan seluruh teks catatan umum 30 derajat secara berlebihan hingga sulit dibaca di lapangan.</p>
</details>
<details><summary><h3>F. Penandaan Arah Pandang Utama dan Hubungan ke Gambar Ortogonal Terkait</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menambahkan panah arah pandang depan di sketsa isometrik jembatan ke gambar multiview.</p>
<h4>Poin bahasan</h4><ul><li>Simbol panah besar berlabel 'A' atau 'TAMPAK DEPAN' di depan muka utama.</li><li>Referensi silang nomor lembar atau kode gambar kerja ortogonal.</li><li>Menghindari kerancuan orientasi antara sketsa piktorial dan tampak proyeksi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Menambahkan penanda arah tampak depan di sketsa isometrik menjaga pembaca langsung mengetahui sisi mana yang menjadi tampak utama di gambar ortogonal Buku 14.</p>
<h4>Rumus &amp; prosedur</h4><p>Tempatkan panah arah pandang tunggal berlabel huruf kapital (misalnya 'PANDANGAN A') sejajar sumbu X atau Y mengarah tegak lurus ke muka utama benda.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada sketsa isometrik blok bantalan, panah berlabel 'DEPAN' ditempatkan di depan sumbu X dengan catatan 'Detail dimensi lihat Gambar Kerja DWG-04'. <strong>Latihan:</strong> Apa manfaat mencantumkan panah arah pandang depan di isometrik pendamping? <strong>Kunci:</strong> Menghubungkan orientasi piktorial 3D langsung dengan tampak depan di gambar ortogonal terkait.</p>
<h4>Batas Cakupan</h4><p>Penandaan Arah Pandang (12.F); ke 12.G.</p>
<h4>Keterkaitan</h4><p>12.E ke 12.G. <strong>Sumber:</strong> ISO 5456-3:1996, Klausul 4.2; ISO 128-3:2022.</p>
<h4>Kesalahan umum</h4><p>Menggambar isometrik dari sudut belakang-kiri sementara tampak depan ortogonal diambil dari depan-kanan tanpa penanda arah.</p>
</details>
<details><summary><h3>G. Audit Anotasi Sketsa: Keseimbangan Informasi Tanpa Overcrowding</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengevaluasi kebersihan visual sketsa beranotasi agar tetap efektif.</p>
<h4>Poin bahasan</h4><ul><li>Aturan maksimal kepadatan teks dan garis penunjuk di sekitar benda.</li><li>Pemisahan antara informasi fungsi (panah, label) dan informasi fabrikasi (toleransi, kekasaran).</li><li>Daftar periksa kesiapan sketsa bagi komunikasi desain.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Sketsa aksonometri yang baik memprioritaskan kejelasan bentuk 3D; setiap anotasi tambahan harus memiliki tujuan fungsional yang jelas (arah aliran, urutan pasang, atau identifikasi komponen).</p>
<h4>Rumus &amp; prosedur</h4><p>Kriteria kebersihan: jarak bebas minimum 8–10 mm antara kontur terluar gambar benda dengan deretan balon atau catatan, serta tidak ada garis penunjuk yang melintasi teks lain.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada tinjauan sketsa katup pengaman, ditemukan 12 dimensi ulir dan kekasaran Ra 1,6 yang bertumpuk. Setelah diaudit, ke-12 info manufaktur dipindah ke gambar ortogonal dan sketsa hanya menyisakan 4 balon komponen dan 2 panah aliran. <strong>Latihan:</strong> Mengapa simbol kekasaran permukaan dan toleransi geometri sebaiknya tidak diletakkan di isometrik? <strong>Kunci:</strong> Karena gambar isometrik tidak bagi dimensi produksi penuh dan posisi simbol itu di sudut miring mudah menimbulkan salah tafsir; simbol itu tempatnya di gambar ortogonal (Buku 16).</p>
<h4>Batas Cakupan</h4><p>Audit Anotasi Sketsa: (12.G); ke Bab 13.</p>
<h4>Keterkaitan</h4><p>12.F ke Bab 13. <strong>Sumber:</strong> ISO 5456-3:1996, Klausul 4.6.</p>
<h4>Kesalahan umum</h4><p>Menjadikan sketsa isometrik pengganti gambar kerja lengkap dengan menaruh simbol kekasaran permukaan dan las di atasnya.</p>
</details>
</details>
<details>
<summary><h2>Bab 13: Kesalahan Sudut Sumbu dan Elips yang Lazim Terjadi pada Sketsa Isometrik</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengidentifikasi dan mengoreksi kesalahan geometri yang paling sering merusak proporsi dan keakuratan sketsa isometrik.</p>
<details><summary><h3>A. Penyimpangan Sudut Sumbu dari 30 Derajat dan Efek Distorsi Benda</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mendeteksi sudut sumbu yang meleset (terlalu landai atau curam) dan memperbaikinya.</p>
<h4>Poin bahasan</h4><ul><li>Efek sudut terlalu besar (> 35 derajat): tampak atas terlihat terlalu lebar dan tinggi tertekan.</li><li>Efek sudut terlalu kecil (< 20 derajat): tampak samping terlihat pipih dan sulit dibaca.</li><li>Teknik cepat mengkalibrasi sudut 30 derajat pada kertas polos memakai rasio 7:4.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kemiringan sumbu isometrik harus tepat 30 derajat ke garis horizontal; penyimpangan sudut menyebabkan bidang atas dan bidang samping tampak terdistorsi dan rusuk sejajar gagal bertemu rapi.</p>
<h4>Rumus &amp; prosedur</h4><p>Kalibrasi tanpa busur: tan(30 deg) = 0,5774 ≈ 4/7 = 0,5714 (galat sudut hanya -0,26 derajat). Tandai 7 satuan mendatar dan 4 satuan ke atas bagi menggambar sudut 30 derajat yang sangat akurat di atas kertas polos.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Seorang juru sketsa menggambar sudut kiri 42 derajat dan kanan 25 derajat secara bebas. Akibatnya balok simetris 50 x 50 x 50 mm terlihat miring ke kanan. Dengan memakai patokan 7 kotak kanan dan 4 kotak naik (sudut 29,7 deg), kerangka langsung simetris. <strong>Latihan:</strong> Bagaimana cara cepat menggambar garis bersudut mendekati 30 derajat pada kertas kotak atau polos tanpa busur derajat? <strong>Kunci:</strong> Gunakan rasio kemiringan 7 satuan mendatar berbanding 4 satuan tegak (tan^-1(4/7) ≈ 29,74 derajat).</p>
<h4>Batas Cakupan</h4><p>Penyimpangan Sudut Sumbu (13.A); ke 13.B.</p>
<h4>Keterkaitan</h4><p>Bab 12 ke 13.B; bagi Buku 16–21. <strong>Sumber:</strong> Giesecke et al., ed.15, Bab 15; ISO 5456-3:1996, Klausul 5.1.</p>
<h4>Kesalahan umum</h4><p>Menggambar sudut 45 derajat di kiri dan kanan karena mengira itu sudut isometrik, padahal menghasilkan distorsi tampak atas yang terlalu dominan.</p>
</details>
<details><summary><h3>B. Kesalahan Orientasi Sumbu Mayor dan Sumbu Minor pada Elips Isometrik</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengenali elips yang terbalik orientasinya ('elips gepeng salah arah') pada tiga bidang utama.</p>
<h4>Poin bahasan</h4><ul><li>Hukum tegak lurus: sumbu minor elips selalu sejajar dengan sumbu koordinat yang tidak buat bidang.</li><li>Posisi sumbu mayor pada muka atas (horizontal), muka kiri (60 deg kanan), dan muka kanan (60 deg kiri).</li><li>Dampak visual elips salah arah pada tampilan silinder dan lubang.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kesalahan paling fatal pada sketsa silinder isometrik adalah memutar sumbu mayor elips 90 derajat dari posisi seharusnya, hingga lubang terlihat mengambang atau melengkung keluar dari bidang.</p>
<h4>Rumus &amp; prosedur</h4><p>Aturan orientasi mutlak: pada bidang atas (X-Y), sumbu minor vertikal (sejajar Z) dan sumbu mayor horizontal; pada bidang depan-kiri (X-Z), sumbu minor miring 30 deg ke kanan (sejajar Y); pada bidang depan-kanan (Y-Z), sumbu minor miring 30 deg ke kiri (sejajar X).</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada muka samping kanan (bidang Y-Z) sebuah blok berlubang, sumbu minor elips harus sejajar sumbu X (miring 30 deg ke kiri atas), hingga sumbu mayor miring 60 deg ke kanan atas. Jika dibuat horizontal, lubang tampak seolah berada di bidang atas. <strong>Latihan:</strong> Pada bidang depan-kanan (bidang Y-Z) di isometrik, sejajar sumbu manakah sumbu minor elips tersebut? <strong>Kunci:</strong> Sejajar sumbu X (miring 30 derajat ke kiri atas / kanan bawah), tegak lurus ke bidang Y-Z.</p>
<h4>Batas Cakupan</h4><p>Kesalahan Orientasi (13.B); ke 13.C.</p>
<h4>Keterkaitan</h4><p>13.A ke 13.C. <strong>Sumber:</strong> Giesecke et al., ed.15, Bab 15; Bertoline et al., ed.4, Bab 15.</p>
<h4>Kesalahan umum</h4><p>Menggambar semua elips berlubang di sisi kiri maupun kanan dengan sumbu mayor mendatar horizontal.</p>
</details>
<details><summary><h3>C. Menggambar Lingkaran Penuh Elips Lancip ('Mata Ikan' / Football Shape)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memperbaiki lengkung elips yang ujungnya runcing akibat tidak mengikuti metode empat pusat atau titik singgung.</p>
<h4>Poin bahasan</h4><ul><li>Penyebab ujung lancip: penarikan busur tanpa singgung mulus di titik tengah sisi ketupat.</li><li>Prinsip tangensi pada keempat titik tengah ketupat isometrik.</li><li>Pemeriksaan kelengkungan mulus pada radius kecil dan radius besar.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Elips isometrik yang benar harus menyinggung keempat sisi ketupat pembatas tepat di titik tengah masing-masing sisi tanpa buat sudut patah atau ujung runcing seperti biji mata.</p>
<h4>Rumus &amp; prosedur</h4><p>Kontinuitas C1 pada metode empat pusat: busur radius besar R dan radius kecil r bertemu tepat di garis normal yang ditarik dari sudut tumpul ketupat ke titik tengah sisi seberang, menjamin gradien kemiringan yang identik di titik sambung.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada ketupat sisi 60 mm, sudut tumpul dihubungkan ke titik tengah sisi seberang. Jika juru gambar menarik dua busur bebas langsung dari sudut lancip ke sudut lancip, ujung elips menjadi runcing dan tampak tidak seperti lingkaran. <strong>Latihan:</strong> Di titik manakah pada ketupat pembatas sebuah elips isometrik harus bersinggungan secara mulus? <strong>Kunci:</strong> Tepat pada keempat titik tengah sisi ketupat pembatasnya.</p>
<h4>Batas Cakupan</h4><p>Menggambar Lingkaran (13.C); ke 13.D.</p>
<h4>Keterkaitan</h4><p>13.B ke 13.D. <strong>Sumber:</strong> Giesecke et al., ed.15, Bab 15; Madsen & Madsen, ed.6, Bab 16.</p>
<h4>Kesalahan umum</h4><p>Menghubungkan sudut lancip ketupat dengan dua lengkung simetris biasa tanpa memperhitungkan titik tengah sisi.</p>
</details>
<details><summary><h3>D. Ketidaksejajaran Rusuk Belakang (Divergensi/Konvergensi Tidak Sengaja)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mendeteksi dan mencegah garis belakang yang melebar atau menyempit secara tidak sengaja.</p>
<h4>Poin bahasan</h4><ul><li>Gejala perspektif tidak disengaja pada sketsa tangan bebas.</li><li>Teknik membandingkan jarak tegak lurus antar rusuk sejajar.</li><li>Pemeriksaan paralelisme pada tiga kelompok garis X, Y, dan Z.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Dalam proyeksi paralel aksonometri, rusuk yang sejajar pada benda nyata wajib tetap sejajar pada gambar; garis yang menyempit atau melebar merusak ilusi balok siku.</p>
<h4>Rumus &amp; prosedur</h4><p>Toleransi visual sketsa: pasangan rusuk sejajar pada panjang 100 mm tidak boleh menyimpang lebih dari 1–2 mm antara ujung depan dan belakang; gunakan teknik memutar kertas atau menggeser pensil sejajar tepi kertas pemandu.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Saat menggambar pelat panjang 150 mm, rusuk belakang sering turun ke bawah hingga ujung kanan terlihat lebih tipis. Periksa kembali tinggi ujung kiri (40 mm) dan ujung kanan (40 mm) di sumbu Z sebelum menebalkan. <strong>Latihan:</strong> Bagaimana cara cepat memeriksa apakah balok isometrik pada sketsa tangan bebas sudah bebas dari kesalahan konvergensi? <strong>Kunci:</strong> Periksa paralelisme setiap kelompok garis searah sumbu X, Y, dan Z serta pastikan sisi berhadapan memiliki panjang yang sama.</p>
<h4>Batas Cakupan</h4><p>Ketidaksejajaran Rusuk (13.D); ke 13.E.</p>
<h4>Keterkaitan</h4><p>13.C ke 13.E. <strong>Sumber:</strong> ISO 5456-3:1996, Klausul 4 & 5.1; Bertoline et al., ed.4, Bab 15.</p>
<h4>Kesalahan umum</h4><p>Menggambar rusuk sejajar hanya dengan perkiraan mata dari titik awal tanpa mengecek kesamaan panjang sisi seberang.</p>
</details>
<details><summary><h3>E. Kesalahan Penempatan Busur pada Filleted Corners dan Silinder Bertingkat</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menjaga kesepusatan (konsentrisitas) dan kelurusan tepi pada sudut tumpul dan poros bertingkat.</p>
<h4>Poin bahasan</h4><ul><li>Pemindahan pusat ketupat bertingkat sepanjang garis sumbu yang sama.</li><li>Penentuan sudut fillet isometrik yang bukan busur lingkaran biasa.</li><li>Penghindaran garis sambung patah antara silinder dan pelat dasar.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Poros bertingkat dan sudut pelat ber-fillet sering tampak bengkok jika pusat elips tiap tingkatan tidak terletak pada satu garis sumbu yang sama.</p>
<h4>Rumus &amp; prosedur</h4><p>Semua elips pada poros bertingkat berdiameter D1, D2, D3 harus memiliki pusat C1, C2, C3 yang segaris di sumbu pusat, dengan rasio sumbu minor/mayor konstan sebesar 0,5774 (1 : 1,732) bagi setiap tingkatan.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Poros bertingkat diameter 40 mm (panjang 30 mm) dan diameter 24 mm (panjang 40 mm) memiliki pusat C1 di (0,0,0), C2 di (30,0,0), dan C3 di (70,0,0) di sumbu X. Jika C2 meleset 3 mm ke atas, poros tampak patah. <strong>Latihan:</strong> Mengapa jari-jari busur fillet pada sudut 120 derajat dan sudut 60 derajat ketupat isometrik tidak sama besar? <strong>Kunci:</strong> Karena lingkaran terproyeksi menjadi elips pada bidang isometrik, hingga kelengkungan di sudut tumpul lebih landai (radius besar R) dan di sudut lancip lebih tajam (radius kecil r).</p>
<h4>Batas Cakupan</h4><p>Kesalahan Penempatan (13.E); ke Bab 14.</p>
<h4>Keterkaitan</h4><p>13.D ke Bab 14. <strong>Sumber:</strong> Giesecke et al., ed.15, Bab 15; Madsen & Madsen, ed.6, Bab 16.</p>
<h4>Kesalahan umum</h4><p>Menggambar lingkaran fillet sudut pelat dengan jari-jari konstan di semua sudut, padahal pada proyeksi isometrik sudut tumpul 120 derajat membutuhkan radius busur besar R sementara sudut lancip 60 derajat membutuhkan radius kecil r.</p>
</details>
</details>
<details>
<summary><h2>Bab 14: Sketsa Exploded Sederhana bagi Urutan Pasang Komponen</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penyusunan gambar isometrik terurai (exploded view) bagi memperlihatkan urutan perakitan dan hubungan antar-komponen mesin.</p>
<details><summary><h3>A. Prinsip Proyeksi Exploded Isometrik dan Garis Sumbu Perakitan (Trace Lines)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menyusun komponen terurai di di sumbu gerak perakitan dengan garis jejak yang jelas.</p>
<h4>Poin bahasan</h4><ul><li>Konsep pemisahan komponen di sumbu pasang X, Y, atau Z.</li><li>Penggunaan garis tipis bertitik atau putus-putus garis jejak (explosion/trace lines).</li><li>Menjaga seluruh komponen tetap sejajar orientasi isometrik aslinya.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Gambar exploded isometrik memisahkan komponen-komponen suatu rakitan di sepanjang jalur perakitan fisiknya bagi memperlihatkan hubungan kecocokan dan urutan pemasangan.</p>
<h4>Rumus &amp; prosedur</h4><p>Aturan garis jejak: setiap komponen yang digeser sejauh jarak pemisahan d di sumbu koordinat dihubungkan kembali ke lubang atau poros pasangannya dengan garis tipis lurus tipe G/B sejajar sumbu gerak.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada rakitan roda gigi pada poros, roda gigi digeser keluar 60 mm di sumbu X, pasak (key) digeser 30 mm ke atas di sumbu Z di atas alur pasak poros, dan cincin penahan (circlip) digeser 90 mm di sumbu X. <strong>Latihan:</strong> Mengapa komponen di gambar exploded harus digeser sejajar sumbu perakitan aslinya? <strong>Kunci:</strong> Agar jalur pemasangan fisik dan kesesuaian antar-fitur (poros-lubang, baut-ulir) tetap langsung terbaca melalui garis jejak sumbu.</p>
<h4>Batas Cakupan</h4><p>Prinsip Proyeksi (14.A); ke 14.B.</p>
<h4>Keterkaitan</h4><p>Bab 13 ke 14.B; bagi Buku 16–21. <strong>Sumber:</strong> ISO 5456-3:1996; Giesecke et al., ed.15, Bab 15 & 18.</p>
<h4>Kesalahan umum</h4><p>Menggeser komponen secara diagonal bebas atau memutar orientasinya hingga pembaca tidak bisa melihat lubang mana yang cocok dengan poros mana.</p>
</details>
<details><summary><h3>B. Menentukan Jarak Pemisahan dan Menghindari Tumpang-Tindih Komponen</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengatur jarak antar-bagian terurai agar tidak saling menutupi dan tetap muat di halaman.</p>
<h4>Poin bahasan</h4><ul><li>Perhitungan celah minimum antar-komponen yang berurutan.</li><li>Penyesuaian urutan kedalaman agar komponen depan tidak menutupi baut di belakangnya.</li><li>Pengaturan arah ledakan (satu sumbu vs multi-sumbu).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Jarak pemisahan di gambar exploded bukan jarak fungsional mesin, melainkan jarak visual yang dipilih cukup lebar hingga kontur setiap komponen terlihat utuh tanpa tumpang-tindih.</p>
<h4>Rumus &amp; prosedur</h4><p>Celah bersih minimum antar proyeksi komponen berdekatan sebaiknya minimal 15–20% dari dimensi panjang komponen terkait, kecuali bagi kelompok pengencang identik (baut-ring-mur) yang boleh berdekatan agar jelas satu kesatuan.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada rakitan rumah bantalan dengan tutup depan, jika tutup hanya digeser 20 mm sementara panjang poros menonjol 40 mm, tutup akan bertumpukan dengan ujung poros. Tutup harus digeser minimal 55 mm di sumbu X agar terpisah bersih 15 mm dari ujung poros. <strong>Latihan:</strong> Apa kriteria utama dalam tetapkan jarak pergeseran komponen pada sketsa exploded? <strong>Kunci:</strong> Cukup lebar agar setiap komponen terlihat utuh tanpa tumpang-tindih, namun tetap ringkas agar garis jejak perakitan tetap jelas terbaca.</p>
<h4>Batas Cakupan</h4><p>Menentukan Jarak (14.B); ke 14.C.</p>
<h4>Keterkaitan</h4><p>14.A ke 14.C. <strong>Sumber:</strong> Giesecke et al., ed.15, Bab 18; Bertoline et al., ed.4, Bab 15.</p>
<h4>Kesalahan umum</h4><p>Memberi jarak pemisahan terlalu sempit hingga tepi komponen belakang terpotong oleh komponen di depannya.</p>
</details>
<details><summary><h3>C. Pemilihan Orientasi Isometrik Terbaik bagi Rakitan Berpengencang</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memilih sudut pandang isometrik yang memperlihatkan arah masuk baut, pasak, dan gasket.</p>
<h4>Poin bahasan</h4><ul><li>Pemilihan orientasi Z vertikal dan arah muka baut menghadap pengamat.</li><li>Menghindari penumpukan garis jejak di belakang bodi utama.</li><li>Penempatan sub-rakitan kecil (washer, mur, pin) di sisi depan bila memungkinkan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Orientasi gambar exploded dipilih sedemikian rupa hingga mayoritas pengencang (baut, sekrup, pin) bergerak ke arah depan-kiri, depan-kanan, atau ke atas menuju pengamat, bukan tersembunyi di belakang badan rumah mesin.</p>
<h4>Rumus &amp; prosedur</h4><p>Jika komponen kecil (ring pegas, gasket) berada di antara dua pelat besar, geser kedua pelat cukup jauh agar gasket di tengah terlihat penuh tanpa terhalang flens pelat depan.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada tutup katup yang diikat 4 baut dari atas, pilih sudut pandang isometrik standar dari atas-depan hingga keempat baut, ring, dan gasket tutup terurai ke atas sejajar sumbu Z di atas bodi katup. <strong>Latihan:</strong> Mengapa komponen kecil seperti gasket dan ring pengaman harus dipastikan berada di ruang terbuka saat di-explode? <strong>Kunci:</strong> Karena komponen tipis mudah tertelan secara visual oleh flens besar di depannya jika jarak pemisahannya kurang lebar atau orientasinya membelakangi pengamat.</p>
<h4>Batas Cakupan</h4><p>Pemilihan Orientasi (14.C); ke 14.D.</p>
<h4>Keterkaitan</h4><p>14.B ke 14.D. <strong>Sumber:</strong> ISO 5456-3:1996, Klausul 4.2; Madsen & Madsen, ed.6, Bab 16.</p>
<h4>Kesalahan umum</h4><p>Memilih sudut pandang dari bawah atau memposisikan baut pengikat di sisi belakang rumah mesin yang tertutup bodi.</p>
</details>
<details><summary><h3>D. Menampilkan Urutan Pasang Komponen Standar (Baut, Ring, Bantalan, Cincin Penahan)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menyusun urutan komponen standar katalog secara benar di gambar terurai.</p>
<h4>Poin bahasan</h4><ul><li>Urutan logis pengencang: baut ke ring rata ke lubang ke ring pegas ke mur.</li><li>Penggambaran sederhana namun dikenali bagi ulir, kepala segi enam, dan bantalan gelinding.</li><li>Penomoran langkah perakitan atau balon komponen.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Sketsa exploded sangat berguna di manual bengkel karena memaksa penyusun menjaga urutan fisik pemasangan komponen standar (seperti posisi ring rata ke ring pegas atau arah bibir sil oli) sudah benar.</p>
<h4>Rumus &amp; prosedur</h4><p>Konvensi gambar komponen standar pada sketsa exploded: baut segi enam digambar dengan kepala heksagonal (elips atau poligon isometrik) dan tangkai silinder dengan simbol garis melingkar/arsir ringan bagi bagian berulir.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada pengikatan flens dengan baut M12, urutan di sepanjang garis jejak adalah: Baut M12 ke Ring Rata ke Flens Atas ke Gasket ke Flens Bawah ke Ring Pegas ke Mur M12. <strong>Latihan:</strong> Bagaimana cara bedakan baut dan pin polos pada sketsa exploded isometrik sederhana? <strong>Kunci:</strong> Baut digambar memiliki kepala (segi enam atau soket) dan penanda segmen ulir di ujung tangkai, serta diikuti komponen pasangannya seperti ring dan mur pada garis jejak yang sama.</p>
<h4>Batas Cakupan</h4><p>Menampilkan Urutan (14.D); ke 14.E.</p>
<h4>Keterkaitan</h4><p>14.C ke 14.E. <strong>Sumber:</strong> ISO 6410-1:1993; Giesecke et al., ed.15, Bab 18.</p>
<h4>Kesalahan umum</h4><p>Menempatkan ring pegas di antara mur dan ring rata dalam urutan terbalik atau melupakan gasket di antara dua flens.</p>
</details>
<details><summary><h3>E. Penggunaan Garis Jejak Berbelok (Jogged Trace Lines) bagi Rakitan Bertingkat</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memakai garis jejak berbelok siku 90 derajat saat komponen harus digeser keluar jalur utama.</p>
<h4>Poin bahasan</h4><ul><li>Kapan garis jejak lurus menyebabkan komponen saling menutupi.</li><li>Aturan belokan 90 derajat sejajar sumbu isometrik X, Y, Z.</li><li>Menjaga kejelasan alur pemasangan meski komponen digeser ke samping.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Apabila komponen di sisi belakang atau sumbu sejajar akan bertumpukan jika ditarik lurus, garis jejak bisa dibelokkan tegak lurus mengikuti sumbu koordinat isometrik (jogged line).</p>
<h4>Rumus &amp; prosedur</h4><p>Setiap segmen garis jejak berbelok harus tetap sejajar salah satu dari tiga sumbu isometrik (X, Y, atau Z) dengan sudut belokan tajam yang jelas.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Baut pengikat samping pada pompa bertumpukan dengan pipa keluaran jika ditarik lurus ke kanan. Garis jejak ditarik 40 mm di sumbu Y, lalu dibelokkan 35 mm ke atas di sumbu Z ke posisi baut. <strong>Latihan:</strong> Aturan geometri apa yang wajib dipatuhi saat membelokkan garis jejak (jogged trace line) di gambar exploded isometrik? <strong>Kunci:</strong> Setiap segmen belokan harus tetap sejajar dengan sumbu koordinat isometrik utama (X, Y, atau Z).</p>
<h4>Batas Cakupan</h4><p>Penggunaan Garis Jejak (14.E); ke 14.F.</p>
<h4>Keterkaitan</h4><p>14.D ke 14.F. <strong>Sumber:</strong> Giesecke et al., ed.15, Bab 18; Bertoline et al., ed.4, Bab 15.</p>
<h4>Kesalahan umum</h4><p>Menggambar garis jejak melengkung bebas atau miring diagonal hingga kehilangan kesan arah pemasangan ortogonal.</p>
</details>
<details><summary><h3>F. Integrasi Sketsa Exploded dengan Balon Komponen dan Instruksi Bengkel</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menggabungkan gambar exploded isometrik dengan penomoran bagian dan catatan torsi/arah pasang.</p>
<h4>Poin bahasan</h4><ul><li>Penempatan balon nomor (ISO 6433) yang tidak bertabrakan dengan garis jejak.</li><li>Penambahan tanda urutan langkah [1], [2], [3] jika urutan pasang bersifat kritis.</li><li>Ringkasan daftar bagian (BOM) pendamping.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Sketsa exploded menjadi dokumen siap pakai bagi bengkel atau manual pengguna jika dilengkapi balon nomor komponen (ISO 6433) dan daftar bagian singkat.</p>
<h4>Rumus &amp; prosedur</h4><p>Pisahkan secara visual antara garis jejak perakitan (garis putus-titik tipis di antara komponen) dan garis penunjuk balon nomor (garis tipis kontinu miring ke luar gambar menuju balon).</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada manual perakitan ragum meja, 6 komponen utama diberi balon 1–6 di tepi luar gambar dan dilengkapi kotak kecil berisi urutan: 'Pasang komponen 1 ke 2 ke 3, kencangkan baut (4) terakhir'. <strong>Latihan:</strong> Bagaimana cara bedakan secara visual antara garis jejak perakitan dan garis penunjuk balon nomor pada sketsa exploded? <strong>Kunci:</strong> Garis jejak memakai pola garis-titik atau putus-putus sejajar sumbu isometrik di antara komponen, sementara garis penunjuk balon memakai garis tipis kontinu miring keluar menuju balon.</p>
<h4>Batas Cakupan</h4><p>Integrasi Sketsa (14.F); ke Bab 15.</p>
<h4>Keterkaitan</h4><p>14.E ke Bab 15. <strong>Sumber:</strong> ISO 6433:2012; ISO 128-2:2020.</p>
<h4>Kesalahan umum</h4><p>Menggunakan gaya garis yang persis sama bagi garis jejak perakitan dan garis penunjuk balon hingga keduanya tampak bersambung membingungkan.</p>
</details>
</details>
<details>
<summary><h2>Bab 15: Hubungan Sketsa Aksonometri dengan Pemodelan 3D Buku 21</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjembatani pemahaman sketsa aksonometri manual dengan pemodelan CAD 3D parametrik yang akan dipelajari pada Buku 21.</p>
<details><summary><h3>A. Kesamaan Sistem Koordinat Dunia (WCS) dan Orientasi Pandangan Isometrik di CAD</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memetakan sumbu X, Y, Z di sketsa isometrik kertas ke sistem koordinat di perangkat lunak CAD 3D.</p>
<h4>Poin bahasan</h4><ul><li>Pemetaan sumbu Z vertikal (atau Y-up pada sebagian CAD) dan pandangan Isometric View standar.</li><li>Mengapa kamera ortografik 3D di CAD menghasilkan proyeksi isometrik sejati.</li><li>Perbedaan mode kamera Orthographic vs Perspective di viewport CAD.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Perangkat lunak CAD 3D (Buku 21) memakai proyeksi ortografik pada pandangan 'Isometric View' standar (sudut elevasi 35,264 derajat dan azimut 45 derajat), yang menghasilkan faktor pemendekan eksak 0,8165 sesuai ISO 5456-3.</p>
<h4>Rumus &amp; prosedur</h4><p>Ketika mode viewport CAD diatur ke 'Orthographic / Parallel', semua garis sejajar tetap sejajar persis seperti teori aksonometri; sebaliknya mode 'Perspective' meniru pandangan mata manusia dengan titik hilang.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Di CAD 3D, memilih tombol pandangan 'Isometric' memutar model hingga sudut rusuk X dan Y di layar tepat 30 derajat ke horizontal, identik dengan kisi isometrik manual. <strong>Latihan:</strong> Mode kamera viewport CAD mana yang menghasilkan proyeksi aksonometri sesuai ISO 5456-3? <strong>Kunci:</strong> Mode Orthographic (Parallel) dengan orientasi pandangan Isometric.</p>
<h4>Batas Cakupan</h4><p>Kesamaan Sistem (15.A); ke 15.B.</p>
<h4>Keterkaitan</h4><p>Bab 14 ke 15.B; bagi Buku 16–21. <strong>Sumber:</strong> ISO 5456-3:1996, Klausul 5.1; Bertoline et al., ed.4, Bab 15 & 7.</p>
<h4>Kesalahan umum</h4><p>Mengerjakan gambar teknik di viewport CAD dengan mode kamera 'Perspective' aktif lalu mengekspor tangkapan layarnya gambar aksonometri standar.</p>
</details>
<details><summary><h3>B. Konversi Teknik Kotak Pembungkus (Boxing-In) Menjadi Operasi Extrude dan Cut di CAD</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu melihat paralelisme langsung antara metode sketsa kotak batas dan pemodelan solid CSG/fitur.</p>
<h4>Poin bahasan</h4><ul><li>Metode aditif (Extrude Boss) vs metode subtraktif (Extrude Cut) dari kotak awal.</li><li>Pemilihan bidang sketsa (Sketch Plane: Front, Top, Right) di CAD dari sketsa tangan.</li><li>Efisiensi alur kerja: sketsa tangan isometrik rencana pemodelan (modeling plan).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Langkah menggambar kotak batas lalu memahat coakan pada sketsa tangan sama persis dengan paradigma pemodelan solid 3D: membuat balok dasar (Base Extrude) lalu jalankan pemotongan fitur (Extrude Cut).</p>
<h4>Rumus &amp; prosedur</h4><p>Setiap permukaan datar yang diidentifikasi di sketsa isometrik menjadi kandidat 'Sketch Plane' pada perangkat lunak CAD bagi operasi Extrude, Pocket, atau Hole.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk memodelkan braket bertangga dari sketsa isometrik 100 x 60 x 50 mm, perancang membuat sketsa profil L di bidang Front lalu jalankan Extrude sepanjang 60 mm, diikuti Extrude Cut bagi coakan dan Hole Wizard bagi lubang bor. <strong>Latihan:</strong> Operasi pemodelan CAD 3D apa yang secara konsep paling mirip dengan memahat sudut kotak batas di sketsa isometrik? <strong>Kunci:</strong> Operasi pemotongan solid seperti Extrude Cut / Pocket dari balok dasar (Base Extrude).</p>
<h4>Batas Cakupan</h4><p>Konversi Teknik Kotak (15.B); ke 15.C.</p>
<h4>Keterkaitan</h4><p>15.A ke 15.C. <strong>Sumber:</strong> Bertoline et al., ed.4, Bab 7 & 15; Giesecke et al., ed.15, Bab 15.</p>
<h4>Kesalahan umum</h4><p>Langsung membuka CAD dan menggambar fitur secara acak tanpa menyusun sketsa ide isometrik atau rencana urutan fitur terlebih dahulu.</p>
</details>
<details><summary><h3>C. Dari Sketsa Elips Empat Pusat ke Fitur Silinder, Fillet, dan Lubang Parametrik</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu kuasai bagaimana CAD menggambar elips secara matematis tepat saat benda diputar.</p>
<h4>Poin bahasan</h4><ul><li>CAD menghitung proyeksi elips matematis dari radius lingkaran asli tanpa perlu susunan empat pusat.</li><li>Mengapa pemahaman metode empat pusat tetap penting bagi verifikasi visual dan sketsa konsep.</li><li>Perbandingan rasio sumbu elips sejati (0,5774) dengan hasil CAD.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Di lingkungan CAD 3D, perancang cukup memasukkan diameter lingkaran nyata pada bidang sketsa 2D dan mesin grafis memproyeksikannya menjadi elips isometrik sejati secara otomatis.</p>
<h4>Rumus &amp; prosedur</h4><p>Rasio ketebalan elips sejati sin(35,264 deg) = 0,57735, sementara elips empat pusat memiliki sedikit beda kurva di titik sambung namun cepat digambar manual di lapangan saat CAD tidak tersedia.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Lubang berdiameter 40 mm pada bidang atas CAD akan tampil di layar elips dengan sumbu mayor 40 x 0,8165 x 1,2247 = 40,0 mm (atau 40 * sqrt(2/3) / cos(30) sesuai zoom layar) dan sumbu minor 40 x 0,5774 = 23,1 mm relatif ke skala piktorial. <strong>Latihan:</strong> Mengapa di dalam sketcher 2D CAD kita menggambar lingkaran (circle) bukan elips bagi membuat lubang silindris? <strong>Kunci:</strong> Karena sketsa 2D CAD merepresentasikan geometri nyata pada bidang kerja, dan proyeksi elipsnya akan terbentuk otomatis saat model dilihat dalam pandangan isometrik 3D.</p>
<h4>Batas Cakupan</h4><p>Dari Sketsa Elips Empat (15.C); ke 15.D.</p>
<h4>Keterkaitan</h4><p>15.B ke 15.D. <strong>Sumber:</strong> Giesecke et al., ed.15, Bab 15; ISO 5456-3:1996, Klausul 5.1.</p>
<h4>Kesalahan umum</h4><p>Menggambar sketsa bentuk elips secara manual di dalam sketcher CAD 2D padahal yang diinginkan adalah lubang lingkaran sejati.</p>
</details>
<details><summary><h3>D. Menghasilkan Gambar Kerja 2D dan Tampak Isometrik Otomatis dari Model 3D</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu kuasai alur kerja modern: Model 3D ke Gambar Ortogonal (Buku 14) + Pandangan Isometrik.</p>
<h4>Poin bahasan</h4><ul><li>Pembuatan drawing sheet dari model 3D dengan satu klik 'Projected / Isometric View'.</li><li>Pengaturan tampilan garis tersembunyi (Hidden Lines Removed) khusus bagi pandangan isometrik di CAD.</li><li>Kepatuhan otomatis ke skala dan ISO 5456-3.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pada perangkat lunak CAD modern (Buku 21), satu model solid 3D menghasilkan tiga tampak 2D sekaligus satu tampilan isometrik yang selalu sinkron jika ukuran model diubah.</p>
<h4>Rumus &amp; prosedur</h4><p>Saat menyisipkan pandangan isometrik pada lembar gambar kerja 2D di CAD, atur properti tampilan ke 'Hidden Lines Removed (HLR)' dan 'True / Projected Isometric Scale' sesuai standar perusahaan.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Setelah memodelkan blok katup di CAD, pengguna menempatkan Tampak Depan, Atas, dan Kanan pada lembar A3, lalu menambahkan Isometric View skala 1:2 di sudut kanan atas tanpa garis tersembunyi. <strong>Latihan:</strong> Pengaturan visibilitas garis apa yang sebaiknya dipilih saat menempatkan pandangan isometrik di lembar gambar kerja CAD 2D? <strong>Kunci:</strong> Hidden Lines Removed (garis tersembunyi dihilangkan) sesuai anjuran ISO 5456-3 Klausul 4.5.</p>
<h4>Batas Cakupan</h4><p>Menghasilkan Gambar (15.D); ke 15.E.</p>
<h4>Keterkaitan</h4><p>15.C ke 15.E. <strong>Sumber:</strong> ISO 5456-3:1996, Klausul 4.5; Bertoline et al., ed.4, Bab 15.</p>
<h4>Kesalahan umum</h4><p>Membiarkan opsi 'Hidden Lines Visible' aktif pada tampilan isometrik di lembar gambar kerja CAD hingga gambar tampak penuh garis putus-putus.</p>
</details>
<details><summary><h3>E. Pembuatan Potongan Isometrik dan Exploded View di CAD 3D</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membandingkan teknik manual potongan isometrik dan exploded dengan fitur otomatis di CAD.</p>
<h4>Poin bahasan</h4><ul><li>Fitur Section View / 3D Cutaway di CAD vs arsiran 60 derajat manual.</li><li>Fitur Exploded Configuration pada Assembly CAD beserta Auto-Explode Lines.</li><li>Kontrol manual tetap diperlukan bagi estetika posisi komponen.</li></ul>
<h4>Definisi &amp; notasi</h4><p>CAD 3D memiliki fitur '3D Section View' dan 'Exploded View' yang sangat mempercepat buat ilustrasi teknis, namun prinsip keterbacaan visual (jarak bebas, tidak tumpang-tindih, arah arsiran) tetap dikendalikan oleh perancang.</p>
<h4>Rumus &amp; prosedur</h4><p>Di CAD, gambar exploded disusun dalam mode Assembly dengan menggeser komponen di sumbu X, Y, Z (Explode Steps) dan menambahkan 'Explode Line Sketch' yang aturannya persis sama dengan Bab 14.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Saat membuat potongan seperempat di CAD pada model katup, perancang memilih dua bidang potong tegak lurus (Front Plane dan Right Plane) bagi membuang kuadran depan, lalu memeriksa bagian poros dan baut tetap utuh (tidak terpotong) sesuai ISO 128-3. <strong>Latihan:</strong> Aturan standar gambar teknik apa yang tetap harus diperhatikan saat membuat potongan isometrik di CAD 3D? <strong>Kunci:</strong> Elemen padat standar seperti poros pejal, baut, mur, dan rusuk penguat tidak ikut dipotong secara membujur (ISO 128-3).</p>
<h4>Batas Cakupan</h4><p>Pembuatan Potongan (15.E); ke 15.F.</p>
<h4>Keterkaitan</h4><p>15.D ke 15.F. <strong>Sumber:</strong> ISO 128-3:2022; Giesecke et al., ed.15, Bab 15 & 18.</p>
<h4>Kesalahan umum</h4><p>Membiarkan fitur Auto-Section CAD memotong batang poros pejal dan baut pengikat secara membujur di tampilan potongan isometrik.</p>
</details>
<details><summary><h3>F. Peran Sketsa Aksonometri Tangan dalam Komunikasi Cepat sebelum Pemodelan CAD</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memanfaatkan sketsa isometrik cepat alat diskusi desain sebelum menghabiskan waktu di CAD.</p>
<h4>Poin bahasan</h4><ul><li>Kecepatan sketsa kertas 2–5 menit bagi mengeksplorasi 3 alternatif bentuk.</li><li>Komunikasi ide di lantai produksi atau rapat desain tanpa komputer.</li><li>Dokumentasi sketsa lampiran awal proyek CAD.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Meskipun CAD 3D sangat presisi, kemampuan membuat sketsa isometrik proporsional dengan pensil di atas kertas tetap menjadi keterampilan utama insinyur mesin bagi bertukar ide secara cepat.</p>
<h4>Rumus &amp; prosedur</h4><p>Alur desain efisien: (1) Buat 2–3 sketsa konsep isometrik cepat di kertas bagi memilih arsitektur mekanisme terbaik, (2) Hitung dimensi kritis, (3) Baru bangun model parametrik presisi di CAD 3D (Buku 21).</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Dalam rapat perbaikan alat bantu jig di bengkel, insinyur membuat sketsa isometrik braket jepit dalam 3 menit di buku catatan bagi disepakati operator sebelum dibuatkan model CAD dan gambar kerjanya. <strong>Latihan:</strong> Mengapa kemampuan sketsa isometrik tangan tetap krusial di era perangkat lunak CAD 3D? <strong>Kunci:</strong> Karena sketsa tangan jauh lebih cepat bagi mengeksplorasi alternatif konsep, berdiskusi langsung di bengkel, dan merencanakan struktur fitur sebelum pemodelan CAD.</p>
<h4>Batas Cakupan</h4><p>Peran Sketsa Aksonometri (15.F); ke 15.G.</p>
<h4>Keterkaitan</h4><p>15.E ke 15.G. <strong>Sumber:</strong> Giesecke et al., ed.15, Bab 15; Ullman, The Mechanical Design Process, ed.6, Bab 5.</p>
<h4>Kesalahan umum</h4><p>Langsung membuat model CAD lengkap yang rumit bagi setiap gagasan mentah sebelum konsep bentuk dan urutan pasangnya disepakati.</p>
</details>
<details><summary><h3>G. Transisi Kompetensi dari Buku 15 (Aksonometri) ke Buku 21 (Pemodelan 3D)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memetakan keterampilan Buku 15 yang menjadi prasyarat langsung bagi Buku 21.</p>
<h4>Poin bahasan</h4><ul><li>Daftar konsep kunci: WCS, bidang sketsa, extrude/cut dari bounding box, assembly axes.</li><li>Kesiapan membaca model 3D dari tampak 2D tanpa kesalahan interpretasi.</li><li>Jembatan menuju simulasi dan gambar kerja terpadu.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Penguasaan proyeksi aksonometri pada Buku 15 melatih kecerdasan spasial 3D (kemampuan membayangkan benda utuh dari tampak 2D dan memutarnya dalam pikiran) yang mutlak diperlukan saat bekerja di ruang 3D CAD pada Buku 21.</p>
<h4>Rumus &amp; prosedur</h4><p>Checklist kesiapan Buku 21: mampu menerjemahkan 3 tampak 2D menjadi isometrik tanpa kebingungan kedalaman, mampu memetakan bidang X-Y, X-Z, Y-Z, serta kuasai urutan rakit exploded.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Seorang mahasiswa yang menguasai metode kotak batas dan proyeksi bidang miring Buku 15 bisa langsung tetapkan bidang kerja (datum plane) dan sudut arah extrude di CAD Buku 21 tanpa trial-and-error. <strong>Latihan:</strong> Keterampilan kognitif utama apa dari Buku 15 yang paling tetapkan kecepatan penguasaan pemodelan 3D di Buku 21? <strong>Kunci:</strong> Kemampuan visualisasi spasial 3D: menerjemahkan tampak 2D ke bentuk ruang 3D dan memetakan fitur pada bidang koordinat X, Y, Z yang tepat.</p>
<h4>Batas Cakupan</h4><p>Transisi Kompetensi dari (15.G); ke Bab 16.</p>
<h4>Keterkaitan</h4><p>15.F ke Bab 16. <strong>Sumber:</strong> Bertoline et al., ed.4, Bab 7 & 15; Giesecke et al., ed.15, Bab 15.</p>
<h4>Kesalahan umum</h4><p>Mempelajari tombol-tombol CAD 3D di Buku 21 tanpa kuasai orientasi sumbu X, Y, Z dan logika tiga tampak 2D.</p>
</details>
</details>
<details>
<summary><h2>Bab 16: Studi Penutup: Sketsa Isometrik Braket Berlubang dan Bertangga</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan studi kasus terintegrasi bagi menggambar sketsa isometrik braket bertangga lengkap dengan lubang bor dan tulang penguat (rib).</p>
<details><summary><h3>A. Analisis Tiga Tampak Ortogonal Braket Berlubang dan Bertangga</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengekstrak seluruh dimensi dan fitur utama braket dari gambar kerja 2D.</p>
<h4>Poin bahasan</h4><ul><li>Identifikasi pelat dasar, dinding tegak, tangga bertingkat, rib miring, dan lubang bor.</li><li>Penentuan ukuran total L, W, H kotak batas.</li><li>Pemeriksaan simetri benda ke bidang tengah.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Studi kasus memakai braket baja L-bertingkat dengan pelat dasar 100 x 60 x 15 mm, dinding vertikal belakang tinggi 70 mm dan tebal 15 mm, satu rusuk penguat (rib) miring di tengah tebal 12 mm, serta satu lubang bor diameter 24 mm di pelat dasar.</p>
<h4>Rumus &amp; prosedur</h4><p>Ekstraksi dimensi kotak batas: L = 100 mm (sumbu X), W = 60 mm (sumbu Y), dan H = 70 mm (sumbu Z); bidang simetri membagi lebar W = 60 mm tepat pada Y = 30 mm.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Dari tampak depan terlihat profil L dengan tinggi total 70 mm dan panjang 100 mm; dari tampak atas terlihat lebar 60 mm dengan lubang diameter 24 mm berpusat di (X = 35 mm, Y = 30 mm). <strong>Latihan:</strong> Berapa dimensi kotak batas (L x W x H) bagi braket pada studi kasus Bab 16 ini? <strong>Kunci:</strong> Panjang L = 100 mm, lebar W = 60 mm, dan tinggi H = 70 mm.</p>
<h4>Batas Cakupan</h4><p>Analisis Tiga Tampak (16.A); ke 16.B.</p>
<h4>Keterkaitan</h4><p>Bab 15 ke 16.B; bagi Buku 16–21. <strong>Sumber:</strong> Giesecke et al., ed.15, Bab 15.</p>
<h4>Kesalahan umum</h4><p>Langsung menggambar rusuk penguat miring sebelum menetapkan tebal dinding belakang dan tinggi pelat dasar.</p>
</details>
<details><summary><h3>B. Konstruksi Kotak Pembungkus dan Pembuatan Profil L Bertangga</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu buat kerangka dasar braket secara presisi di dalam kotak 100 x 60 x 70 mm.</p>
<h4>Poin bahasan</h4><ul><li>Menggambar balok batas tipis 100 x 60 x 70 mm dengan sumbu 30 derajat.</li><li>Menandai tebal pelat dasar 15 mm di muka bawah dan tebal dinding 15 mm di sisi belakang.</li><li>Membuang volume ruang kosong bagian atas-depan kotak.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pembuatan profil dasar L dilakukan dengan menggambar profil L pada muka depan-kanan atau depan-kiri kotak batas lalu menariknya sejajar sumbu lebar W.</p>
<h4>Rumus &amp; prosedur</h4><p>Jika panjang 100 mm diletakkan di sumbu X (ke kiri atas) dan lebar 60 mm di sumbu Y (ke kanan atas) dengan dinding tegak di sisi kanan-belakang (X = 85 hingga 100 mm), maka sisi dalam braket terbuka menghadap pengamat.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Dari sudut asal depan (0,0,0), ukur tinggi 15 mm sepanjang Z bagi pelat dasar, lalu tarik ke kanan-belakang hingga X = 85 mm dan naik 55 mm sepanjang Z bagi mencapai puncak dinding tegak pada Z = 70 mm. <strong>Latihan:</strong> Mengapa dinding tegak braket sebaiknya diorientasikan di sisi belakang-atas dalam sketsa isometrik? <strong>Kunci:</strong> Agar pelat dasar, lubang bor, dan rusuk penguat berada di sisi terbuka yang menghadap pengamat hingga terlihat jelas.</p>
<h4>Batas Cakupan</h4><p>Konstruksi Kotak (16.B); ke 16.C.</p>
<h4>Keterkaitan</h4><p>16.A ke 16.C. <strong>Sumber:</strong> ISO 5456-3:1996, Klausul 4.2; Giesecke et al., ed.15, Bab 15.</p>
<h4>Kesalahan umum</h4><p>Meletakkan dinding tegak tinggi 70 mm di sisi depan pengamat hingga menutupi seluruh pelat dasar, rib, dan lubang bor di belakangnya.</p>
</details>
<details><summary><h3>C. Penambahan Rusuk Penguat (Rib) Miring Melalui Koordinat Bidang Tengah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menggambar bidang miring rusuk penguat (rib) yang terletak tepat di tengah lebar braket.</p>
<h4>Poin bahasan</h4><ul><li>Menentukan bidang tengah Y = 30 mm dan offset setengah tebal rib (+6 mm dan -6 mm).</li><li>Menentukan titik pangkal atas rib (Z = 60 mm pada muka dinding) dan ujung bawah (X = 25 mm pada muka atas pelat dasar).</li><li>Menarik garis miring non-isometrik yang sejajar bagi sisi kiri dan kanan rib.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Rusuk penguat (rib) setebal 12 mm membentang simetris di tengah lebar braket (Y = 24 mm hingga Y = 36 mm), menghubungkan muka dinding tegak (X = 85 mm, Z = 60 mm) ke permukaan atas pelat dasar (X = 25 mm, Z = 15 mm).</p>
<h4>Rumus &amp; prosedur</h4><p>Karena panjang miring rib = sqrt((85-25)^2 + (60-15)^2) = sqrt(60^2 + 45^2) = 75,0 mm tidak sejajar sumbu utama, kedua sisi miringnya digambar dengan menghubungkan titik koordinat pangkal dan ujung masing-masing di Y = 24 mm dan Y = 36 mm.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Tandai titik A1(85, 24, 60) dan B1(25, 24, 15), hubungkan buat tepi kiri rib; lalu tandai A2(85, 36, 60) dan B2(25, 36, 15), hubungkan buat tepi kanan rib yang sejajar. <strong>Latihan:</strong> Berapa koordinat (X, Y, Z) ujung bawah sisi kanan rib jika tebal rib 12 mm simetris di Y = 30 mm dan ujungnya berhenti di X = 25 mm pada atas pelat dasar (Z = 15 mm)? <strong>Kunci:</strong> Titik ujung bawah sisi kanan berada pada (X = 25 mm, Y = 36 mm, Z = 15 mm).</p>
<h4>Batas Cakupan</h4><p>Penambahan Rusuk Penguat (16.C); ke 16.D.</p>
<h4>Keterkaitan</h4><p>16.B ke 16.D. <strong>Sumber:</strong> Giesecke et al., ed.15, Bab 15; Bertoline et al., ed.4, Bab 15.</p>
<h4>Kesalahan umum</h4><p>Menggambar garis miring rib hanya dengan menebak kemiringan 45 derajat tanpa mengukur titik koordinat ujung pada dinding dan pelat dasar.</p>
</details>
<details><summary><h3>D. Konstruksi Lubang Bor Diameter 24 mm dengan Metode Empat Pusat</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menggambar elips lubang bor pada permukaan atas pelat dasar beserta dinding bawah lubang.</p>
<h4>Poin bahasan</h4><ul><li>Penentuan pusat lubang di (X = 35 mm, Y = 30 mm, Z = 15 mm) atau di sisi terbuka depan rib.</li><li>Konstruksi ketupat 24 x 24 mm pada bidang Z = 15 mm.</li><li>Penurunan busur bawah sebesar tebal pelat 15 mm bagi memeriksa visibilitas dinding lubang.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Jika lubang berpusat di X = 15 mm (di depan ujung rib X = 25 mm agar tidak bertabrakan dengan rib) atau dua lubang simetris di kiri-kanan rib, ketupat susunan berukuran 24 x 24 mm digambar sejajar sumbu X dan Y pada bidang atas pelat dasar.</p>
<h4>Rumus &amp; prosedur</h4><p>Dengan sisi ketupat s = 24 mm pada bidang atas (sudut tumpul 120 deg), radius busur besar R = (s/2)*sqrt(3) = 12 * 1,732 = 20,78 mm dan radius busur kecil r = (s/2)/sqrt(3) = 12 / 1,732 = 6,93 mm.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Setelah elips atas diameter 24 mm digambar, pusat dua busur bagian belakang-bawah digeser turun 15 mm di sumbu Z bagi menggambar bagian tepi bawah lubang yang masih tampak mengintip di dalam lubang. <strong>Latihan:</strong> Berapa nilai radius besar R dan radius kecil r pada susunan elips empat pusat bagi lubang berdiameter 24 mm? <strong>Kunci:</strong> Radius besar R ≈ 20,78 mm dan radius kecil r ≈ 6,93 mm.</p>
<h4>Batas Cakupan</h4><p>Konstruksi Lubang Bor (16.D); ke 16.E.</p>
<h4>Keterkaitan</h4><p>16.C ke 16.E. <strong>Sumber:</strong> Giesecke et al., ed.15, Bab 15; ISO 5456-3:1996.</p>
<h4>Kesalahan umum</h4><p>Lupa memeriksa apakah jarak tepi lubang bertabrakan dengan ujung kaki rib di permukaan pelat dasar.</p>
</details>
<details><summary><h3>E. Penghapusan Garis Konstruksi, Penebalan Akhir, dan Daftar Periksa Audit Braket</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menyelesaikan sketsa akhir braket yang bersih, proporsional, dan terbebas dari cacat geometri.</p>
<h4>Poin bahasan</h4><ul><li>Penghapusan garis pembantu kotak batas dan ketupat.</li><li>Penebalan kontur luar braket, pertemuan kaki rib dengan pelat dasar, dan elips lubang.</li><li>Penambahan garis sumbu pusat lubang dan panah arah tampak depan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Tahap penutup menjaga semua garis tersembunyi (seperti tepi belakang bawah dinding yang tertutup rib dan dasar) dihapus sesuai ISO 5456-3 Klausul 4.5, serta kontur terlihat ditebalkan seragam 0,5 mm.</p>
<h4>Rumus &amp; prosedur</h4><p>Verifikasi akhir: (1) Semua rusuk sejajar sumbu X, Y, Z paralel; (2) Dua sisi miring rib paralel; (3) Elips lubang memiliki sumbu mayor horizontal dan menyinggung sisi ketupat 24 x 24 mm; (4) Garis sumbu tipis melewati pusat lubang.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada sketsa akhir braket, seluruh garis kotak batas dihapus, kontur L, rib miring, dan lubang ditebalkan 0,5 mm, garis sumbu lubang digambar 0,25 mm, dan panah 'TAMPAK DEPAN' ditambahkan di muka X. <strong>Latihan:</strong> Apa yang harus dilakukan pada garis batas pelat dasar yang tertutup oleh badan rusuk penguat (rib) pada hasil akhir sketsa isometrik? <strong>Kunci:</strong> Garis yang tertutup oleh badan rib tidak digambar tebal (dihapus sesuai aturan garis tersembunyi ISO 5456-3 Klausul 4.5).</p>
<h4>Batas Cakupan</h4><p>Penghapusan Garis (16.E); ke Bab 17.</p>
<h4>Keterkaitan</h4><p>16.D ke Bab 17. <strong>Sumber:</strong> ISO 5456-3:1996, Klausul 4.5; ISO 128-2:2020.</p>
<h4>Kesalahan umum</h4><p>Membiarkan garis rusuk pelat dasar di bagian yang tertutup oleh badan rib tetap digambar tebal menerus menembus rib.</p>
</details>
</details>
<details>
<summary><h2>Bab 17: Proporsi Tangan, Garis Konstruksi Tipis, dan Penebalan Garis Akhir Sketsa</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas teknik keterampilan tangan bebas (freehand sketching) bagi menghasilkan sketsa aksonometri yang proporsional, rapi, dan cepat.</p>
<details><summary><h3>A. Teknik Memegang Pensil dan Pengendalian Tekanan Garis Konstruksi vs Garis Akhir</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu bedakan tekanan tangan dan jenis pensil bagi garis susunan tipis serta garis kontur akhir.</p>
<h4>Poin bahasan</h4><ul><li>Penggunaan pensil keras (2H/H) dengan tekanan ringan bagi garis bantu.</li><li>Penggunaan pensil lunak (HB/B) bagi garis akhir kontur benda.</li><li>Gerakan lengan bawah bagi garis panjang vs gerakan pergelangan tangan bagi busur pendek.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kualitas visual sketsa teknik tangan bebas sangat ditentukan oleh kontras antara garis susunan yang sangat tipis (hampir tak terlihat saat selesai) dan garis objek yang tegas dan hitam.</p>
<h4>Rumus &amp; prosedur</h4><p>Aturan dua tahap (two-pass sketching): tahap 1 memakai goresan panjang ringan bersambung (pensil 2H) tanpa menghapus selama konstruksi; tahap 2 menebalkan hanya segmen kontur akhir (pensil HB/B) dengan tekanan mantap.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Saat menggambar kotak isometrik 120 x 80 x 60 mm di kertas A4 polos, juru sketsa memakai pensil 2H dengan pegangan agak jauh dari ujung (sekitar 40 mm) agar goresan kotak batas tipis dan mudah ditimpa. <strong>Latihan:</strong> Mengapa garis susunan kotak batas sebaiknya digambar dengan pensil keras (2H/H) dan tekanan ringan? <strong>Kunci:</strong> Agar garis bantu tetap mudah dibaca oleh penyusun selama susunan namun tidak mengganggu tampilan kontur akhir dan tidak meninggalkan bekas alur saat dibersihkan.</p>
<h4>Batas Cakupan</h4><p>Teknik Memegang Pensil (17.A); ke 17.B.</p>
<h4>Keterkaitan</h4><p>Bab 16 ke 17.B; bagi Buku 16–21. <strong>Sumber:</strong> Giesecke et al., ed.15, Bab 3 & 15; Bertoline et al., ed.4, Bab 3.</p>
<h4>Kesalahan umum</h4><p>Menekan pensil HB sekuat tenaga sejak garis kotak batas pertama hingga kertas berbekas alur dalam dan kotor saat dihapus.</p>
</details>
<details><summary><h3>B. Estimasi Proporsi Visual dan Metode Pembagian Segmen Sama Panjang</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memperkirakan rasio panjang 1:2, 1:3, dan 2:3 akurat tanpa penggaris.</p>
<h4>Poin bahasan</h4><ul><li>Teknik membagi dua segmen (halving) dengan mata bagi mendapatkan titik tengah.</li><li>Teknik membagi tiga atau memindahkan satuan panjang dengan ujung pensil (pencil-sighting).</li><li>Menjaga rasio proporsi L : W : H tetap konsisten di seluruh bagian sketsa.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Sketsa tangan bebas tidak menuntut ukuran milimeter eksak, tetapi menuntut ketepatan proporsi relatif antar bagian benda agar bentuk yang dihasilkan tidak tampak cacat.</p>
<h4>Rumus &amp; prosedur</h4><p>Metode pembagian bertingkat: bagilah sisi kotak menjadi dua sama besar (1/2), lalu bagi lagi menjadi seperempat (1/4) atau sepertiga (1/3) bagi menempatkan lubang dan tangga secara proporsional.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk menggambar benda berukuran 90 x 60 x 30 mm tanpa penggaris, tetapkan satuan dasar 30 mm 1 unit; panjang dibuat tepat 3 unit, lebar 2 unit, dan tinggi 1 unit dengan mengukur jarak jari pada batang pensil. <strong>Latihan:</strong> Bagaimana cara cepat menjaga konsistensi proporsi di sketsa isometrik tanpa penggaris? <strong>Kunci:</strong> Gunakan metode pembagian segmen (membagi dua dan sepertiga) serta gunakan jari dan batang pensil satuan ukur pembanding relatif.</p>
<h4>Batas Cakupan</h4><p>Estimasi Proporsi Visual (17.B); ke 17.C.</p>
<h4>Keterkaitan</h4><p>17.A ke 17.C. <strong>Sumber:</strong> Giesecke et al., ed.15, Bab 3; Ching, Architectural Graphics, ed.6, Bab 1.</p>
<h4>Kesalahan umum</h4><p>Menggambar dimensi 30 mm tampak hampir sama panjang dengan dimensi 50 mm karena tidak memakai satuan pembanding.</p>
</details>
<details><summary><h3>C. Teknik Menggambar Garis Lurus Panjang dan Busur Elips Halus Tanpa Penggaris</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menarik garis lurus yang stabil serta lengkung elips yang mulus dengan tangan bebas.</p>
<h4>Poin bahasan</h4><ul><li>Metode titik-ke-titik: menatap titik tujuan, bukan ujung pensil, saat menarik garis.</li><li>Rotasi kertas gambar agar arah tarikan selalu nyaman bagi pergelangan tangan.</li><li>Latihan goresan bayangan (ghosting) di atas kertas sebelum menyentuhkan pensil.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Garis lurus tangan bebas yang baik diperoleh dengan mengunci pergelangan tangan, menggerakkan bahu/siku, dan mengarahkan fokus mata ke titik akhir tujuan garis.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk lengkung elips kecil-menengah, lakukan 2–3 kali gerakan melayang (ghosting) mengikuti bentuk oval di dalam ketupat susunan sebelum menurunkan ujung pensil buat busur dalam 2 atau 4 tarikan halus.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk menarik garis sumbu X sejauh 100 mm ke kiri atas, putar kertas 30 derajat searah jarum jam hingga tarikan tangan bergerak mendatar dari kiri ke kanan secara alami. <strong>Latihan:</strong> Ke manakah fokus mata seharusnya diarahkan saat menarik garis lurus tangan bebas dari titik A ke titik B? <strong>Kunci:</strong> Diarahkan ke titik tujuan B, bukan mengikuti ujung pensil yang sedang bergerak.</p>
<h4>Batas Cakupan</h4><p>Teknik Menggambar Garis (17.C); ke 17.D.</p>
<h4>Keterkaitan</h4><p>17.B ke 17.D. <strong>Sumber:</strong> Giesecke et al., ed.15, Bab 3; Bertoline et al., ed.4, Bab 3.</p>
<h4>Kesalahan umum</h4><p>Menggambar garis panjang dalam potongan pendek-pendek berbulu (feathering/hairy lines) yang membuat kontur terlihat ragu-ragu.</p>
</details>
<details><summary><h3>D. Pemilihan Jenis Kertas Kisi (Isometric Grid) vs Kertas Polos bagi Efisiensi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memilih media sketsa yang tepat sesuai kebutuhan kecepatan dan kondisi lapangan.</p>
<h4>Poin bahasan</h4><ul><li>Kelebihan kertas kisi isometrik 30 derajat bagi pemula dan sketsa cepat rapi.</li><li>Penggunaan kertas polos dengan underlay kisi tipis di bawahnya.</li><li>Kapan kertas polos penuh lebih praktis (catatan lapangan, papan tulis).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kertas kisi isometrik (isometric grid paper) memiliki garis bantu segitiga sama sisi bersudut 30 derajat dan vertikal yang langsung memandu kemiringan sumbu X, Y, dan Z.</p>
<h4>Rumus &amp; prosedur</h4><p>Jika harus menghasilkan gambar akhir di kertas polos bersih tanpa garis kisi tercetak, letakkan lembar kisi isometrik cetak tebal tepat di bawah kertas HVS 70–80 gsm panduan tembus pandang (underlay).</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada sesi ujian atau dokumentasi konsep di meja kerja, pakai underlay kisi 5 mm di bawah kertas polos A4 menghasilkan sketsa isometrik bersudut tepat 30 derajat dengan latar belakang bersih siap pindai. <strong>Latihan:</strong> Bagaimana cara memanfaatkan kisi isometrik agar gambar akhir di kertas tetap bersih tanpa garis kisi yang mengganggu? <strong>Kunci:</strong> Dengan meletakkan lembar kisi isometrik alas tembus pandang (underlay) di bawah kertas polos putih.</p>
<h4>Batas Cakupan</h4><p>Pemilihan Jenis Kertas (17.D); ke 17.E.</p>
<h4>Keterkaitan</h4><p>17.C ke 17.E. <strong>Sumber:</strong> Giesecke et al., ed.15, Bab 3 & 15.</p>
<h4>Kesalahan umum</h4><p>Menggambar pada kertas kotak persegi biasa (grid ortogonal 90 derajat) bagi membuat isometrik lalu salah menarik garis diagonal kotak 45 derajat sumbu 30 derajat.</p>
</details>
<details><summary><h3>E. Audit Kualitas Goresan: Kontras Garis, Sambungan Sudut, dan Kebersihan Kertas</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengevaluasi dan memperbaiki kualitas grafis sketsa tangan bebas.</p>
<h4>Poin bahasan</h4><ul><li>Penilaian kontras ketebalan garis objek vs garis sumbu.</li><li>Sambungan sudut tajam (crisp corners) tanpa celah atau kelebihan ujung.</li><li>Pembersihan noda grafit memakai penghapus lunak tanpa mengaburkan garis akhir.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Sketsa profesional memiliki sudut-sudut pertemuan garis yang bertemu rapat (tidak terputus sebelum sudut dan tidak terlalu panjang melewati sudut) serta bebas noda usapan tangan.</p>
<h4>Rumus &amp; prosedur</h4><p>Aturan sambungan sudut (corner crispness): berikan sedikit penekanan tambahan di awal dan akhir garis lurus agar simpul sudut tampak tajam dan solid.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada pemeriksaan sketsa blok mesin, ditemukan sudut depan atas tidak bertemu (celah 1 mm) dan noda grafit akibat tangan menyapu gambar. Perbaiki dengan merapatkan ujung sudut dan meletakkan selembar kertas pelindung di bawah telapak tangan saat menebalkan. <strong>Latihan:</strong> Mengapa memberi sedikit penekanan pada titik awal dan akhir tarikan garis lurus membantu kualitas sketsa? <strong>Kunci:</strong> Karena menghasilkan titik sudut (vertex) yang tajam, rapat, dan tegas hingga bentuk 3D terlihat presisi.</p>
<h4>Batas Cakupan</h4><p>Audit Kualitas Goresan: (17.E); ke 17.F.</p>
<h4>Keterkaitan</h4><p>17.D ke 17.F. <strong>Sumber:</strong> Ching, Architectural Graphics, ed.6, Bab 1; Giesecke et al., ed.15, Bab 3.</p>
<h4>Kesalahan umum</h4><p>Menggosok seluruh permukaan gambar dengan telapak tangan atau lengan saat menebalkan garis di sisi kanan.</p>
</details>
<details><summary><h3>F. Digitalisasi Sketsa Tangan (Scan, Peningkatan Kontras, dan Pengarsipan)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengubah sketsa tangan di kertas menjadi dokumen digital yang tajam dan siap dilampirkan dalam laporan.</p>
<h4>Poin bahasan</h4><ul><li>Pemindaian atau pemotretan tegak lurus dengan pencahayaan merata.</li><li>Pengaturan kontras hitam-putih (B&W / Grayscale threshold) bagi menghilangkan bayangan kertas.</li><li>Penamaan berkas dan penyertaan skala referensi atau catatan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Di lingkungan kerja modern, sketsa tangan aksonometri sering didigitalisasi ke format PDF atau PNG bagi dilampirkan ke tiket proyek, email teknik, atau referensi pemodelan CAD.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk hasil pindai terbaik, gunakan mode 'Document / Black & White' atau atur kurva kontras hingga latar kertas bernilai putih bersih (RGB 255,255,255) sementara garis akhir tetap hitam pekat tanpa garis susunan tipis ikut menebal.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Foto sketsa isometrik A4 diproses dengan aplikasi pemindai dokumen: garis kotak susunan 2H menghilang alami di ambang putih, menyisakan gambar kontur HB yang tajam siap masuk ke laporan PDF. <strong>Latihan:</strong> Mode pemindaian atau pengaturan apa yang paling efektif agar garis susunan tipis tidak mengotori hasil digitalisasi sketsa? <strong>Kunci:</strong> Mode pemindaian dokumen dengan penyesuaian kontras/threshold hingga latar belakang kertas dan goresan pensil 2H yang sangat tipis tersapu bersih menjadi putih.</p>
<h4>Batas Cakupan</h4><p>Digitalisasi Sketsa (17.F); ke Bab 18.</p>
<h4>Keterkaitan</h4><p>17.E ke Bab 18. <strong>Sumber:</strong> Bertoline et al., ed.4, Bab 3.</p>
<h4>Kesalahan umum</h4><p>Memotret sketsa dari sudut miring (perspektif kamera) dengan bayangan ponsel menutupi separuh gambar lalu langsung mengirimkannya lampiran resmi.</p>
</details>
</details>
<details>
<summary><h2>Bab 18: Sketsa Isometrik Penampang Seperempat bagi Rongga Dalam yang Rumit</h2></summary>
<p><strong>Catatan:</strong> Bab ini mendalami teknik potongan seperempat (quarter section) pada proyeksi isometrik bagi benda simetris maupun kompleks yang memiliki banyak rongga bertingkat.</p>
<details><summary><h3>A. Konsep Bidang Potong Seperempat (Half Section dalam Istilah Ortogonal) di Isometrik</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu bedakan istilah quarter-cut pada isometrik yang membuang seperempat bagian depan benda.</p>
<h4>Poin bahasan</h4><ul><li>Dua bidang potong tegak lurus berpotongan di garis sumbu pusat benda.</li><li>Keunggulan utama: memperlihatkan sekaligus bentuk luar (sisi utuh) dan profil dalam (sisi terpotong).</li><li>Pemilihan kuadran depan-tengah yang menghadap pengamat bagi dibuang.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pada proyeksi isometrik, memotong dua bidang saling tegak lurus yang bertemu di sumbu simetri membuang tepat seperempat (90 derajat) bagian depan benda hingga detail internal dan eksternal terlihat bersamaan.</p>
<h4>Rumus &amp; prosedur</h4><p>Orientasi bidang potong: bidang potong 1 sejajar bidang X-Z dan bidang potong 2 sejajar bidang Y-Z, keduanya bertemu pada garis sumbu vertikal Z di pusat simetri benda.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada sketsa katup silindris atau puli bertingkat, kuadran depan yang berada antara sumbu +X dan +Y dibuang, menyisakan 270 derajat badan benda di bagian belakang, kiri, dan kanan. <strong>Latihan:</strong> Kuadran manakah yang harus dibuang di sketsa isometrik potongan 1/4 agar rongga dalam terlihat jelas? <strong>Kunci:</strong> Kuadran depan yang menghadap langsung ke arah pengamat (di antara kedua bidang potong yang bertemu di sumbu pusat).</p>
<h4>Batas Cakupan</h4><p>Konsep Bidang Potong (18.A); ke 18.B.</p>
<h4>Keterkaitan</h4><p>Bab 17 ke 18.B; bagi Buku 16–21. <strong>Sumber:</strong> Giesecke et al., ed.15, Bab 15; ISO 128-3:2022.</p>
<h4>Kesalahan umum</h4><p>Membuang seperempat bagian belakang benda hingga rongga dalam tetap tertutup oleh dinding depan yang masih utuh.</p>
</details>
<details><summary><h3>B. Konstruksi Geometri Busur 270 Derajat pada Silinder dan Rongga Konsentris</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menggambar elips yang terpotong tepat 90 derajat akurat pada permukaan atas dan bawah.</p>
<h4>Poin bahasan</h4><ul><li>Pemotongan ketupat menjadi empat kuadran melalui garis sumbu pusat X dan Y.</li><li>Penentuan kuadran mana yang dihilangkan (sisi antara +X dan +Y).</li><li>Penyambungan rapi ujung busur elips ke garis potong lurus pada kedua bidang potong.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Menggambar potongan seperempat pada silinder berarti elips lengkap pada muka atas dan muka bertingkat hanya digambar sepanjang 270 derajat, berhenti tepat di garis sumbu X dan Y yang membatasi bidang potong.</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah konstruksi: (1) Gambar ketupat penuh D x D dan kedua garis sumbu tengah sejajar X dan Y; (2) Gambar elips empat pusat penuh tipis; (3) Hapus seperempat busur elips di kuadran depan; (4) Tebalkan tiga perempat busur tersisa hingga menyentuh garis tengah.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada puli berdiameter luar 80 mm dan diameter lubang poros 20 mm, kedua garis sumbu memotong elips luar dan elips lubang di kuadran depan. Seperempat busur di antara sumbu +X dan +Y dihapus, lalu garis potong ditarik vertikal turun ke bidang bawah. <strong>Latihan:</strong> Di titik manakah pada elips isometrik sebuah garis batas potongan seperempat harus berhenti? <strong>Kunci:</strong> Tepat di perpotongan antara keliling elips dengan garis sumbu tengah sejajar X dan Y.</p>
<h4>Batas Cakupan</h4><p>Konstruksi Geometri (18.B); ke 18.C.</p>
<h4>Keterkaitan</h4><p>18.A ke 18.C. <strong>Sumber:</strong> Giesecke et al., ed.15, Bab 15; Bertoline et al., ed.4, Bab 15.</p>
<h4>Kesalahan umum</h4><p>Menghapus busur elips tidak tepat di garis sumbu X/Y melainkan memotong di sudut ketupat hingga bidang potong tampak miring bukan 90 derajat.</p>
</details>
<details><summary><h3>C. Arah Garis Arsiran 60 Derajat Berlawanan pada Kedua Bidang Potong Isometrik</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengarsir kedua bidang potong secara kontras agar sudut 90 derajat antar-bidang potong langsung terbaca.</p>
<h4>Poin bahasan</h4><ul><li>Bidang potong 1 (sejajar X-Z) diarsir miring 60 derajat ke kanan/kiri.</li><li>Bidang potong 2 (sejajar Y-Z) diarsir miring 60 derajat ke arah berlawanan (pola V / tulang ikan).</li><li>Penentuan kerapatan jarak arsiran yang seragam (2–3 mm).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk menegaskan kedua permukaan terpotong saling tegak lurus buat sudut siku di sumbu pusat, arah arsiran pada kedua bidang potong dibuat saling berlawanan arah (simetri cermin ke sumbu Z).</p>
<h4>Rumus &amp; prosedur</h4><p>Konvensi sudut arsiran isometrik: karena rusuk horizontal bidang X-Z miring +30 deg dan bidang Y-Z miring -30 deg, garis arsiran bersudut +60 deg pada satu bidang dan -60 deg pada bidang lainnya (keduanya buat sudut ~45–60 derajat ke tepi potong dan sumbu Z).</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada potongan seperempat rumah bantalan, bidang potong kiri diarsir miring ke kanan-atas (+60 deg) dan bidang potong kanan diarsir miring ke kiri-atas (-60 deg) hingga di garis pertemuan tengah (sumbu Z) arsiran buat pola huruf V terbalik. <strong>Latihan:</strong> Mengapa arah arsiran pada kedua bidang potong potongan 1/4 isometrik harus dibuat saling berlawanan? <strong>Kunci:</strong> Agar pengamat bisa langsung bedakan dua bidang potong yang saling tegak lurus (90 derajat) pada garis sumbu tengah.</p>
<h4>Batas Cakupan</h4><p>Arah Garis Arsiran 60 (18.C); ke 18.D.</p>
<h4>Keterkaitan</h4><p>18.B ke 18.D. <strong>Sumber:</strong> ISO 128-3:2022; Giesecke et al., ed.15, Bab 15.</p>
<h4>Kesalahan umum</h4><p>Mengarsir kedua bidang potong isometrik dengan sudut yang sama persis ke satu arah hingga kedua bidang terlihat datar sebidang.</p>
</details>
<details><summary><h3>D. Pengecualian Pemotongan (Poros, Pasak, Rusuk Penguat, dan Pengencang) di Potongan Isometrik</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menerapkan aturan standar ISO 128-3 ke bagian yang tidak boleh diarsir meski terlewati bidang potong.</p>
<h4>Poin bahasan</h4><ul><li>Poros pejal dan pin di dalam rongga tetap digambar utuh menonjol keluar.</li><li>Baut, mur, ring, dan bola bantalan tidak dipotong membujur.</li><li>Rusuk penguat (web/rib) yang terbelah sejajar ketebalannya tidak diarsir.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Sesuai ISO 128-3, jika bidang potong isometrik melewati sumbu memanjang poros, baut, pin, pasak, atau rusuk penguat tipis, komponen itu digambar utuh tidak terpotong dan tidak diarsir agar tidak menyesatkan pembaca seolah benda berongga.</p>
<h4>Rumus &amp; prosedur</h4><p>Dalam potongan seperempat rakitan rumah + poros + pasak, rumah luar dan selongsong (bushing) diarsir, sementara poros di tengah dan baut pengikat tutup digambar utuh penuh di depan arsiran bidang potong.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada sketsa potongan seperempat kopling flens terpasang di poros, flens dan pasak dipisahkan secara visual: flens diarsir di kedua bidang potong, sementara poros di dalamnya dibiarkan utuh ber diameter penuh. <strong>Latihan:</strong> Bagaimana seharusnya poros pejal digambar jika berada di tengah sumbu bidang potong seperempat pada rakitan isometrik? <strong>Kunci:</strong> Digambar utuh (tidak terpotong dan tidak diarsir) sesuai pengecualian standar ISO 128-3.</p>
<h4>Batas Cakupan</h4><p>Pengecualian Pemotongan (18.D); ke 18.E.</p>
<h4>Keterkaitan</h4><p>18.C ke 18.E. <strong>Sumber:</strong> ISO 128-3:2022; Madsen & Madsen, ed.6, Bab 16.</p>
<h4>Kesalahan umum</h4><p>Memotong dan mengarsir batang poros baja pejal di di gambar potongan rakitan hingga poros tampak seperti benda pipih terbelah.</p>
</details>
<details><summary><h3>E. Menangani Rongga Dalam Bertingkat, Alur O-Ring, dan Ulir Dalam pada Penampang</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menggambar detail rongga bertingkat (counterbore, alur snap ring, saluran silang) pada bidang potong isometrik.</p>
<h4>Poin bahasan</h4><ul><li>Pemetaan kontur anak tangga rongga di kanan dan kiri garis sumbu pusat.</li><li>Penggambaran busur belakang rongga bertingkat yang terlihat di ruang terbuka.</li><li>Representasi garis puncak dan akar ulir pada lubang berulir terpotong.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Rongga dalam yang rumit memiliki diameter bertingkat; di bidang potong, setiap perubahan diameter tampak profil bertangga yang simetris di kiri dan kanan sumbu Z, dihubungkan oleh busur elips 270 derajat di dinding belakang.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk setiap undakan kedalaman z_i dengan diameter D_i, gambar busur belakang elipsnya dari sumbu -X memutar ke -Y (atau kuadran belakang yang terlihat), lalu pastikan dinding vertikal rongga turun tegak lurus menghubungkan tepi tangga.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Sebuah rumah silinder memiliki lubang utama diameter 40 mm, alur O-ring diameter 46 mm selebar 4 mm, dan lubang tembus diameter 25 mm. Di potongan seperempat, profil tangga 40 ke 46 ke 40 ke 25 terlihat tegas di sisi terarsir dan lengkung dinding belakangnya mengikuti busur elips konsentris. <strong>Latihan:</strong> Selain profil tangga terarsir pada dua bidang potong, elemen geometri apa yang wajib digambar di bagian dalam rongga silindris berpotongan seperempat? <strong>Kunci:</strong> Busur-busur elips dinding belakang rongga pada setiap perubahan ketinggian/undakan diameter yang masih terlihat.</p>
<h4>Batas Cakupan</h4><p>Menangani Rongga Dalam (18.E); ke 18.F.</p>
<h4>Keterkaitan</h4><p>18.D ke 18.F. <strong>Sumber:</strong> Giesecke et al., ed.15, Bab 15; ISO 6410-1:1993.</p>
<h4>Kesalahan umum</h4><p>Menggambar profil tangga terarsir di bidang potong tetapi lupa menggambar busur melengkung dinding belakang rongga hingga rongga terlihat datar.</p>
</details>
<details><summary><h3>F. Potongan Lokal (Broken-Out Section) Alternatif bagi Benda Asimetris</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memilih potongan lokal isometrik jika benda tidak simetris hingga potongan seperempat tidak cocok.</p>
<h4>Poin bahasan</h4><ul><li>Kapan memakai potongan lokal vs potongan seperempat.</li><li>Penggunaan garis batas patahan bebas (freehand break line) tipe C/D ISO 128-2.</li><li>Arsiran di dalam area patahan bagi menyingkap satu lubang atau alur tersembunyi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Jika benda tidak simetris atau hanya memiliki satu fitur rongga kecil di sudut tertentu, potongan lokal (broken-out section) membuang sebagian kecil dinding luar dengan garis patahan bergelombang bagi membuka rongga.</p>
<h4>Rumus &amp; prosedur</h4><p>Garis batas potongan lokal digambar dengan garis tipis kontinu bergelombang bebas (freehand break line), tidak pernah lurus seperti bidang potong utama, dan area daging benda yang tersingkap diarsir 60 derajat.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Sebuah blok mesin besar memiliki satu saluran oli miring di sudut kanan depan. Daripada memotong seperempat seluruh blok, dibuat potongan lokal seukuran 40 x 40 mm tepat di sudut itu dengan garis patahan bebas dan arsiran tipis. <strong>Latihan:</strong> Jenis garis apa yang digunakan batas potongan lokal (broken-out section) di isometrik? <strong>Kunci:</strong> Garis tipis kontinu bergelombang/bebas (freehand break line) menurut ISO 128-2 agar tidak tertukar dengan rusuk desain benda.</p>
<h4>Batas Cakupan</h4><p>Potongan Lokal (18.F); ke 18.G.</p>
<h4>Keterkaitan</h4><p>18.E ke 18.G. <strong>Sumber:</strong> ISO 128-2:2020; ISO 128-3:2022.</p>
<h4>Kesalahan umum</h4><p>Menggambar garis batas potongan lokal dengan garis lurus tegak hingga pembaca mengira itu adalah tepi alur atau tangga desain benda.</p>
</details>
<details><summary><h3>G. Verifikasi Konsistensi Potongan Seperempat ke Tampak Potongan Ortogonal</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu jalankan pemeriksaan silang antara penampang isometrik dan gambar potongan ortogonal.</p>
<h4>Poin bahasan</h4><ul><li>Pencocokan jumlah daerah terarsir dan batas rongga.</li><li>Konsistensi arah arsiran antar komponen berbeda pada rakitan (jarak/arah berbeda).</li><li>Penghapusan garis tersembunyi di area belakang yang sudah diwakili potongan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Setiap bidang datar terarsir pada potongan seperempat isometrik harus memiliki profil penampang yang identik dengan penampang di gambar ortogonal (Buku 14).</p>
<h4>Rumus &amp; prosedur</h4><p>Pada rakitan multi-komponen (misalnya bodi besi cor dan bushing perunggu), ubah kerapatan atau sudut arsiran antara komponen yang bersebelahan pada bidang potong agar batas sambungan kedua komponen terlihat jelas.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada potongan seperempat bantalan selongsong: bodi luar diarsir 60 deg jarak 3 mm, sementara bushing perunggu di dalamnya diarsir berlawanan atau jarak lebih rapat 1,5 mm pada bidang potong yang sama. <strong>Latihan:</strong> Bagaimana cara bedakan dua komponen berbeda yang saling bersentuhan pada bidang potong yang sama dalam potongan isometrik? <strong>Kunci:</strong> Dengan bedakan arah sudut atau kerapatan jarak garis arsiran antara kedua komponen.</p>
<h4>Batas Cakupan</h4><p>Verifikasi Konsistensi (18.G); ke Bab 19.</p>
<h4>Keterkaitan</h4><p>18.F ke Bab 19. <strong>Sumber:</strong> ISO 128-3:2022; Giesecke et al., ed.15, Bab 15.</p>
<h4>Kesalahan umum</h4><p>Memberi jarak dan arah arsiran yang sama persis bagi dua komponen berbeda yang menempel pada bidang potong hingga tampak seperti satu benda utuh.</p>
</details>
</details>
<details>
<summary><h2>Bab 19: Latihan Visualisasi Balok Bercoak dari Isometrik ke Tiga Tampak</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini melatih kemampuan terbalik: membaca gambar isometrik balok bercoak dan menerjemahkannya kembali menjadi tiga tampak 2D yang lengkap dan akurat.</p>
<details><summary><h3>A. Strategi Membaca Arah Pandang dari Gambar Isometrik ke Proyeksi Ortogonal</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menetapkan arah Tampak Depan, Tampak Atas, dan Tampak Samping dari sketsa isometrik.</p>
<h4>Poin bahasan</h4><ul><li>Penentuan panah arah Tampak Depan (sering dari sisi kiri-bawah atau kanan-bawah).</li><li>Pemetaan sumbu X, Y, Z isometrik ke koordinat bidang ortogonal 2D (proyeksi sudut pertama atau ketiga).</li><li>Menghindari tertukarnya posisi tampak samping kiri dan kanan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Menerjemahkan isometrik ke tiga tampak 2D dimulai dengan tetapkan muka mana yang dipilih Tampak Depan (Front View) agar memperlihatkan profil paling informatif.</p>
<h4>Rumus &amp; prosedur</h4><p>Jika panah Tampak Depan melihat tegak lurus ke bidang X-Z (arah sumbu +Y), maka Tampak Depan menampilkan dimensi X (lebar horizontal gambar) dan Z (tinggi vertikal), Tampak Atas menampilkan X dan Y, serta Tampak Samping menampilkan Y dan Z.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada balok bercoak dengan panah Depan menunjuk bidang X-Z dari sisi kiri-bawah, Tampak Depan digambar selebar L_x dan setinggi H_z, lalu dalam Proyeksi Amerika (Sudut Ketiga) Tampak Atas diletakkan tepat di atasnya dan Tampak Samping Kanan di sebelah kanannya. <strong>Latihan:</strong> Jika Tampak Depan melihat tegak lurus ke bidang X-Z, pasangan dimensi sumbu apa yang muncul pada Tampak Atas? <strong>Kunci:</strong> Dimensi di sumbu X (horizontal) dan sumbu Y (kedalaman vertikal pada lembar 2D).</p>
<h4>Batas Cakupan</h4><p>Strategi Membaca Arah (19.A); ke 19.B.</p>
<h4>Keterkaitan</h4><p>Bab 18 ke 19.B; bagi Buku 16–21. <strong>Sumber:</strong> ISO 128-3:2022; ISO 5456-2:1996.</p>
<h4>Kesalahan umum</h4><p>Menggambar Tampak Samping Kanan di sebelah kiri Tampak Depan tanpa keterangan sistem Proyeksi Eropa (Sudut Pertama).</p>
</details>
<details><summary><h3>B. Mengidentifikasi Garis Terlihat dan Garis Tersembunyi dari Fitur Coakan Belakang</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memvisualisasikan rusuk-rusuk tersembunyi di balik benda isometrik saat membuat tampak 2D.</p>
<h4>Poin bahasan</h4><ul><li>Pelacakan setiap coakan, lubang, dan tangga yang tidak tampak dari arah depan/samping.</li><li>Konversi rusuk terhalang menjadi garis putus-putus (hidden lines) pada tampak 2D.</li><li>Aturan prioritas garis: garis terlihat menimpa garis tersembunyi bila berimpit.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Fitur seperti coakan di belakang atau dasar lubang buntu yang tidak terlihat pada salah satu tampak 2D wajib digambar dengan garis putus-putus (tipe E/F ISO 128-2).</p>
<h4>Rumus &amp; prosedur</h4><p>Aturan prioritas garis (Precedence of Lines): jika pada posisi yang sama terdapat garis benda terlihat (kontinu tebal) dan garis tersembunyi (putus-putus), yang digambar adalah garis benda terlihat; jika garis tersembunyi berimpit dengan garis sumbu, yang digambar adalah garis tersembunyi.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Balok 80 x 50 x 40 mm memiliki coakan belakang sedalam 15 mm pada ketinggian 20 mm. Pada Tampak Depan, batas bawah coakan 20 mm terhalang oleh muka depan hingga harus digambar garis putus-putus horizontal selebar coakan. <strong>Latihan:</strong> Menurut aturan prioritas garis di gambar ortogonal, garis mana yang menang jika garis benda terlihat berimpit dengan garis tersembunyi? <strong>Kunci:</strong> Garis benda terlihat (kontinu tebal) selalu didahulukan dan menimpa garis tersembunyi.</p>
<h4>Batas Cakupan</h4><p>Mengidentifikasi Garis (19.B); ke 19.C.</p>
<h4>Keterkaitan</h4><p>19.A ke 19.C. <strong>Sumber:</strong> ISO 128-2:2020; Giesecke et al., ed.15, Bab 5 & 15.</p>
<h4>Kesalahan umum</h4><p>Melupakan garis putus-putus pada tampak 2D hanya karena garis belakang itu tidak digambar pada referensi isometriknya.</p>
</details>
<details><summary><h3>C. Proyeksi Garis Sumbu dan Bidang Miring dari Isometrik ke Tampak Ortogonal</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memproyeksikan bidang miring dan lereng dari gambar isometrik menjadi garis atau bidang tereduksi di tiga tampak.</p>
<h4>Poin bahasan</h4><ul><li>Bidang miring tunggal tampak satu garis miring di satu tampak dan bidang persegi di dua tampak lainnya.</li><li>Bidang miring ganda (oblik) tampak bentuk bidang di ketiga tampak.</li><li>Penggunaan garis proyeksi bantu 45 derajat (miter line) bagi menyinkronkan kedalaman tampak atas dan tampak samping.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Setiap bidang miring pada balok isometrik akan tampil bentuk 'garis tepi' (edge view) pada tampak yang sejajar arah kemiringannya, dan tampak bidang tertutup pada dua tampak lainnya.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan garis bantu 45 derajat (miter line) di kuadran kanan-atas antara Tampak Atas dan Tampak Samping bagi memproyeksikan lebar kedalaman Y secara eksak tanpa kesalahan ukur.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Sebuah balok memiliki bidang miring tunggal dari atas ke muka depan. Di Tampak Samping, bidang itu muncul hanya satu garis miring tunggal; di Tampak Depan dan Tampak Atas muncul luasan persegi empat yang sejajar batas garis proyeksi. <strong>Latihan:</strong> Pada berapa tampak 2D sebuah bidang miring tunggal (inclined plane) akan tampil luasan bidang (bukan garis)? <strong>Kunci:</strong> Pada dua tampak 2D (tampak yang tegak lurus arah lereng akan menampilkannya satu garis miring, dua tampak lainnya bidang).</p>
<h4>Batas Cakupan</h4><p>Proyeksi Garis Sumbu dan (19.C); ke 19.D.</p>
<h4>Keterkaitan</h4><p>19.B ke 19.D. <strong>Sumber:</strong> Giesecke et al., ed.15, Bab 5; Bertoline et al., ed.4, Bab 5.</p>
<h4>Kesalahan umum</h4><p>Menggambar bidang miring tunggal hanya di Tampak Samping dan lupa menggambar garis batas awal-akhir kemiringan di Tampak Depan dan Tampak Atas.</p>
</details>
<details><summary><h3>D. Prosedur Latihan Bertahap: Menghitung Jumlah Bidang dan Titik Sudut</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memverifikasi kelengkapan tiga tampak 2D dengan mencocokkan jumlah permukaan dari gambar isometrik.</p>
<h4>Poin bahasan</h4><ul><li>Penandaan label huruf A, B, C pada setiap permukaan gambar isometrik.</li><li>Pelacakan letak proyeksi permukaan A, B, C pada Tampak Depan, Atas, dan Samping.</li><li>Deteksi dini garis atau tepi yang tertinggal sebelum penebalan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Metode pelabelan permukaan (surface identification) sangat efektif bagi menjaga tidak ada satu pun garis pembatas bidang yang hilang saat mengonversi gambar isometrik ke tiga tampak 2D.</p>
<h4>Rumus &amp; prosedur</h4><p>Setiap bidang datar tertutup di isometrik harus muncul di ketiga tampak 2D baik bidang tertutup maupun garis lurus (edge view) dengan proyeksi koordinat ujung yang persis sejajar antar tampak.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada latihan balok bercoak dengan 8 permukaan luar (diberi label A–H), permukaan miring C dilacak: tampak bidang segiempat di Tampak Depan, bidang segiempat di Tampak Atas, dan garis miring di Tampak Samping. <strong>Latihan:</strong> Bagaimana cara cepat memverifikasi semua permukaan di isometrik sudah terproyeksi ke ketiga tampak 2D? <strong>Kunci:</strong> Dengan memberi label huruf pada tiap permukaan di gambar isometrik dan melacak kemunculannya (sebagai bidang atau garis tepi) di Tampak Depan, Atas, dan Samping.</p>
<h4>Batas Cakupan</h4><p>Prosedur Latihan (19.D); ke Buku 16.</p>
<h4>Keterkaitan</h4><p>19.C ke Buku 16. <strong>Sumber:</strong> Giesecke et al., ed.15, Bab 5; Madsen & Madsen, ed.6, Bab 5.</p>
<h4>Kesalahan umum</h4><p>Menggambar garis pembagi bidang di Tampak Depan namun lupa meneruskannya garis proyeksi ke Tampak Atas.</p>
</details>
<details><summary><h3>E. Standar Penilaian Mandiri dan Penguasaan Keterampilan Dua Arah (2D < ke  3D)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menguji penguasaan konversi dua arah: dari tiga tampak ke isometrik dan dari isometrik ke tiga tampak.</p>
<h4>Poin bahasan</h4><ul><li>Kriteria kelulusan visualisasi: 100% kesesuaian topologi rusuk dan lubang.</li><li>Penggunaan sistem Proyeksi Sudut Pertama (Eropa) dan Sudut Ketiga (Amerika) secara sadar.</li><li>Kesiapan memasuki Buku 16 (Simbol dan Notasi pada Gambar Mesin) dan Buku 21 (CAD 3D).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kemampuan membaca dua arah (Ortogonal ke Isometrik dan Isometrik ke Ortogonal) menandakan penguasaan penuh bahasa grafik teknik bagi susunan mesin.</p>
<h4>Rumus &amp; prosedur</h4><p>Daftar uji mandiri penutup Buku 15: (1) Buat proyeksi isometrik dari 3 tampak lengkap dengan lubang; (2) Buat 3 tampak dengan garis tersembunyi yang lengkap dari gambar isometrik balok bercoak; (3) Pastikan seluruh dimensi sejajar tepat di ketiga tampak memakai garis proyeksi.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Sebagai ujian akhir mandiri, siswa mengerjakan konversi balok bercoak 80 x 50 x 50 mm dari gambar isometrik menjadi 3 tampak berstandar ISO Proyeksi Sudut Pertama lengkap dengan simbol proyeksi di kepala gambar, lalu membandingkan ulang bentuknya. <strong>Latihan:</strong> Mengapa penguasaan konversi dua arah (2D ke 3D dan 3D ke 2D) menjadi fondasi wajib sebelum mempelajari simbol gambar mesin di Buku 16 dan pemodelan CAD di Buku 21? <strong>Kunci:</strong> Karena perancang harus mampu membayangkan ruang fisik benda secara utuh sebelum menetapkan simbol manufaktur (las, kekasaran, toleransi) pada tampak 2D maupun membangun fitur parametrik di CAD 3D.</p>
<h4>Batas Cakupan</h4><p>Buku 15.</p>
<h4>Keterkaitan</h4><p>Ke Buku 16–21. <strong>Sumber:</strong> ISO 5456-2:1996; ISO 5456-3:1996; Giesecke et al., ed.15, Bab 5 & 15.</p>
<h4>Kesalahan umum</h4><p>Menghasilkan tampak atas dan tampak depan yang lebar totalnya tidak sejajar satu sama lain atau menempatkan fitur di sisi kiri padahal di isometrik ada di kanan.</p>
</details>
</details>
<h2>Daftar Pustaka</h2>
<ul>
<li>ISO 5456-3:1996, <em>Technical drawings — Projection methods — Part 3: Axonometric representations</em>, International Organization for Standardization.</li>
<li>ISO 5456-2:1996, <em>Technical drawings — Projection methods — Part 2: Orthographic representations</em>, International Organization for Standardization.</li>
<li>ISO 128-2:2020, <em>Technical product documentation (TPD) — General principles of representation — Part 2: Basic conventions for lines</em>, International Organization for Standardization.</li>
<li>ISO 128-3:2022, <em>Technical product documentation (TPD) — General principles of representation — Part 3: Views, sections and cuts</em>, International Organization for Standardization.</li>
<li>ISO 129-1:2018, <em>Technical product documentation (TPD) — Presentation of dimensions and tolerances — Part 1: General principles</em>, International Organization for Standardization.</li>
<li>ISO 3098-2:2000, <em>Technical product documentation — Lettering — Part 2: Latin alphabet, numerals and marks</em>, International Organization for Standardization.</li>
<li>ISO 6410-1:1993, <em>Technical drawings — Screw threads and threaded parts — Part 1: General conventions</em>, International Organization for Standardization.</li>
<li>ISO 6433:2012, <em>Technical product documentation — Part references</em>, International Organization for Standardization.</li>
<li>Giesecke, F. E., Mitchell, A., Spencer, H. C., Hill, I. L., Dygdon, J. T., Novak, J. E., Lockhart, S., &amp; Goodman, M. (2016), <em>Technical Drawing with Engineering Graphics</em> (15th ed.), Pearson.</li>
<li>Bertoline, G. R., Wiebe, E. N., Hartman, N. W., &amp; Ross, W. A. (2011), <em>Technical Graphics Communication</em> (4th ed.), McGraw-Hill.</li>
<li>Madsen, D. A., &amp; Madsen, D. P. (2017), <em>Engineering Drawing and Design</em> (6th ed.), Cengage Learning.</li>
<li>Ching, F. D. K. (2015), <em>Architectural Graphics</em> (6th ed.), John Wiley &amp; Sons.</li>
<li>Ullman, D. G. (2018), <em>The Mechanical Design Process</em> (6th ed.), David G. Ullman.</li>
</ul>
