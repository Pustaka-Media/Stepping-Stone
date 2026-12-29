<h1>Blueprint Buku 34 — AR: Markerless, Marker-Based, dan SLAM</h1>

<h2>Daftar Bab Buku 34</h2>
<p><strong>Batas Cakupan:</strong> Realitas Tertambah (AR) berbasis ponsel dan perangkat genggam: marker-based AR (ArUco, AprilTag, image tracking, homografi, PnP), markerless AR (deteksi bidang datar/plane detection, feature points, hit-test/raycast), algoritma SLAM dan Visual-Inertial SLAM (ORB-SLAM3, loop closure, bundle adjustment, relocalization), estimasi kedalaman monokular dan LiDAR, oklusi dan estimasi pencahayaan, ARCore (Depth API, Cloud Anchors, Geospatial API) dan ARKit (World Tracking, Scene Reconstruction, ARWorldMap), serta pola aplikasi navigasi dalam ruang dan pratinjau furnitur/IKEA. TIDAK membahas perangkat keras VR/HMD, optik Fresnel/pancake, dan cybersickness (dibahas di Buku 33), TIDAK membahas WebXR/A-Frame/Three.js di peramban (dibahas di Buku 35), TIDAK mengulas studi kasus domain luas medis/pendidikan/industri (dibahas di Buku 36), dan TIDAK membahas Metaverse/NFT (dibahas di Buku 37).</p>

<details open><summary><h2>Bab 1: Fondasi dan Taksonomi Realitas Tertambah (AR)</h2></summary>
<p><strong>Catatan:</strong> Memetakan definisi formal, spektrum realitas campuran, dan arsitektur dasar aplikasi AR ponsel.</p>
<details open><summary><h3>A. Definisi Formal AR Menurut Azuma dan Tiga Syarat Utama</h3></summary>
<p><em>Kriteria baku yang membedakan aplikasi AR sejati dari sekadar hamparan grafis 2D statis.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan sistem Realitas Tertambah dari video berefek khusus berdasarkan tiga syarat formal Azuma (Azuma, 1997).</p>
<h4>Poin bahasan</h4>
<p>Penggabungan dunia nyata dan virtual; interaktivitas waktu-nyata (real-time); registrasi geometris 3D akurat; tidak terbatas hanya pada penglihatan melainkan juga audio dan haptik.</p>
<h4>Definisi &amp; notasi</h4>
<p>Realitas Tertambah adalah sistem yang menggabungkan konten nyata dan virtual, interaktif secara waktu-nyata, serta terdaftar secara tepat dalam ruang tiga dimensi (Azuma, 1997).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Laju pembaruan minimum interaktif ponsel AR: f &ge; 30 FPS (anggaran waktu bingkai T &le; 33,3 ms); target mulus modern 60 FPS (T &le; 16,7 ms).</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah aplikasi meletakkan model kursi 3D di lantai pada 60 FPS (16,7 ms/bingkai) dengan galat geser di bawah 5 mm saat ponsel digerakkan. Latihan: Tentukan anggaran waktu per bingkai dalam milidetik bila sistem AR ditargetkan berjalan pada laju 45 FPS.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas pengalaman tertutup penuh VR maupun headset HMD optik yang dibahas pada Buku 33.</p>
<h4>Keterkaitan</h4>
<p>Menjadi kerangka kerja konseptual untuk seluruh pembahasan pelacakan marker, markerless, dan SLAM di buku ini.</p>
<h4>Kesalahan umum</h4>
<p>Menyebut filter video pasca-produksi atau stiker 2D statis di tengah layar tanpa registrasi 3D sebagai sistem AR.</p>
</details>
<details open><summary><h3>B. Kontinum Realitas-Virtualitas Milgram dan Posisi AR</h3></summary>
<p><em>Menempatkan AR secara tepat di antara dunia fisik murni dan lingkungan virtual penuh.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengklasifikasikan aplikasi ke dalam segmen dunia nyata, Augmented Reality, Augmented Virtuality, dan Virtual Reality (Schmalstieg &amp; Höllerer, 2016).</p>
<h4>Poin bahasan</h4>
<p>Sumbu proporsi konten nyata terhadap virtual; posisi AR dekat dengan dunia nyata; Augmented Virtuality memasukkan objek nyata ke ruang virtual; transisi perangkat ponsel versus headset tembus pandang.</p>
<h4>Definisi &amp; notasi</h4>
<p>Kontinum Realitas-Virtualitas adalah skala spektral yang membentang dari lingkungan fisik sepenuhnya hingga lingkungan simulasi digital sepenuhnya (Schmalstieg &amp; Höllerer, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rasio konten virtual r_v = N_virtual / (N_nyata + N_virtual); aplikasi AR khas berada pada rentang 0,05 &le; r_v &le; 0,45.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika sebuah ruang pamer menampilkan 85% piksel video kamar nyata dan 15% piksel sofa digital, maka rasio virtualnya r_v = 0,15 (kategori AR). Latihan: Hitung rasio r_v apabila sebuah aplikasi menutup 30% area layar dengan model 3D dan menyisakan 70% umpan kamera nyata.</p>
<h4>Batas Cakupan</h4>
<p>Tidak mengulas protokol sosial dunia virtual Metaverse dan aset NFT yang dibahas pada Buku 37.</p>
<h4>Keterkaitan</h4>
<p>Membantu memilih apakah masalah pengguna cukup diselesaikan AR ponsel atau membutuhkan VR tertutup di Buku 33.</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan seluruh pengalaman Mixed Reality dengan VR penuh yang memblokir total pandangan lingkungan sekitar.</p>
</details>
<details open><summary><h3>C. Perbandingan Video See-Through dan Optical See-Through</h3></summary>
<p><em>Dua cara menyajikan lapisan digital di atas dunia nyata beserta konsekuensi latensi dan oklusinya.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan kelebihan dan kompromi arsitektur video see-through pada ponsel terhadap optical see-through pada kacamata AR (Azuma, 1997).</p>
<h4>Poin bahasan</h4>
<p>Video see-through merekam dunia dengan kamera lalu menggabungnya dengan grafis di GPU; optical see-through memproyeksikan cahaya virtual melalui kaca transparan; perbandingan sinkronisasi latensi dan kualitas oklusi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Video See-Through AR adalah arsitektur tampilan yang menyatukan citra video kamera dengan objek grafis 3D secara digital sebelum dikirim ke layar (Azuma, 1997).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Latensi total video see-through: L_total = L_kamera + L_tracking + L_render + L_display; bila berturut-turut 12 ms, 8 ms, 9 ms, dan 8 ms maka L_total = 37 ms.</p>
<h4>Contoh &amp; latihan</h4>
<p>Ponsel modern dengan sensor 60 Hz mencatat L_kamera = 16 ms, pelacakan VIO 6 ms, rendering 7 ms, dan layar 5 ms sehingga total latensi sistem 34 ms. Latihan: Hitung total latensi jika waktu rendering meningkat dari 7 ms menjadi 14 ms sementara komponen lain tidak berubah.</p>
<h4>Batas Cakupan</h4>
<p>Fokus buku ini berada pada video see-through ponsel; desain optik waveguide kacamata tidak dibahas rinci.</p>
<h4>Keterkaitan</h4>
<p>Sinkronisasi kamera dan grafis memengaruhi kualitas oklusi nyata-virtual pada Bab 14.</p>
<h4>Kesalahan umum</h4>
<p>Menampilkan objek virtual di atas layar video tanpa menyamakan jeda bingkai sehingga objek terlihat meluncur tertinggal saat ponsel diputar.</p>
</details>
<details open><summary><h3>D. Pipeline End-to-End Aplikasi AR Ponsel Waktu-Nyata</h3></summary>
<p><em>Urutan tahap komputasi dari pembacaan sensor kamera dan IMU hingga gambar akhir tampil di layar.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memetakan alur kerja lima tahap utama sistem AR dari akuisisi sensor hingga compositing akhir (Schmalstieg &amp; Höllerer, 2016).</p>
<h4>Poin bahasan</h4>
<p>Akuisisi citra kamera dan IMU; ekstraksi fitur atau deteksi marker; estimasi pose 6DoF; pemahaman adegan (bidang, kedalaman, pencahayaan); rendering dan penggabungan bingkai.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pipeline AR adalah rangkaian modul berurutan yang mengubah sinyal sensor mentah menjadi tampilan objek 3D yang terdaftar dan terintegrasi secara fotometrik di layar (Schmalstieg &amp; Höllerer, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Throughput pipeline dibatasi tahap paling lambat (bottleneck): FPS_efektif = 1.000 / max(T_sensor, T_track, T_render) dalam milidetik.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika akuisisi sensor memakan 8 ms, pelacakan 12 ms, dan rendering GPU 25 ms, maka FPS efektif dibatasi oleh tahap rendering yaitu 1.000 / 25 = 40 FPS. Latihan: Tentukan FPS efektif apabila waktu pelacakan 18 ms, sensor 10 ms, dan rendering 15 ms.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas optimalisasi shader tingkat driver kernel Android atau Metal rendah.</p>
<h4>Keterkaitan</h4>
<p>Setiap tahap dalam pipeline ini diuraikan mendalam secara berurutan pada Bab 2 hingga Bab 17.</p>
<h4>Kesalahan umum</h4>
<p>Mengoptimalkan kecepatan deteksi marker hingga 1 ms namun membiarkan model 3D berjuta poligon menahan GPU pada 50 ms per bingkai.</p>
</details>
<details open><summary><h3>E. Taksonomi Pelacakan AR: Marker-Based, Markerless, dan Berbasis SLAM</h3></summary>
<p><em>Memilih pendekatan pelacakan yang tepat berdasarkan stabilitas lingkungan dan kebutuhan pengguna.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan akurasi, jangkauan, dan kesiapan pakai metode marker-based, markerless, dan Visual-Inertial SLAM (Schmalstieg &amp; Höllerer, 2016).</p>
<h4>Poin bahasan</h4>
<p>Marker-based unggul dalam presisi lokal dan pengenalan objek spesifik; markerless mudah dipakai pengguna tanpa mencetak penanda; Visual-Inertial SLAM menjaga konsistensi peta skala besar dan relokalisasi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Taksonomi pelacakan AR mengelompokkan metode estimasi pose 6DoF berdasarkan ketergantungannya pada penanda fisik buatan, fitur alami permukaan, atau peta ruangan berkelanjutan (Schmalstieg &amp; Höllerer, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Indeks efisiensi persiapan skenario: t_setup = t_kalibrasi + t_scan; marker cetak memiliki t_scan mendekati 0 s namun memerlukan t_cetak di awal.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah pameran museum memakai marker gambar pada tiap poster (t_scan 0,5 s per karya), sedangkan aplikasi belanja furnitur rumah memakai markerless SLAM tanpa stiker dengan pemindaian lantai awal sekitar 3,0 s. Latihan: Hitung total waktu kesiapan bagi 10 pengunjung jika tiap sesi memerlukan pemindaian awal 4,5 detik.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas pelacakan luar ruang berbasis antena RTK GPS sentimeter.</p>
<h4>Keterkaitan</h4>
<p>Menjadi peta jalan pemilihan algoritma yang dibahas pada Bab 4 (marker), Bab 11 (markerless), dan Bab 8–10 (SLAM).</p>
<h4>Kesalahan umum</h4>
<p>Memaksa penggunaan marker cetak untuk aplikasi ruang tamu konsumen atau sebaliknya mengharapkan SLAM tanpa tekstur bekerja pada meja kaca polos.</p>
</details>
</details>

<details open><summary><h2>Bab 2: Geometri Kamera Pinhole dan Kalibrasi Intrinsik</h2></summary>
<p><strong>Catatan:</strong> Model matematika yang menghubungkan titik dunia tiga dimensi dengan posisi piksel pada sensor kamera ponsel.</p>
<details open><summary><h3>A. Model Kamera Pinhole dan Matriks Intrinsik K</h3></summary>
<p><em>Representasi proyeksi perspektif ideal yang mengubah koordinat kamera 3D menjadi koordinat piksel 2D.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun matriks intrinsik K dan memproyeksikan titik 3D ruang kamera ke bidang citra (Hartley &amp; Zisserman, 2004).</p>
<h4>Poin bahasan</h4>
<p>Panjang fokus efektif (f_x, f_y) dalam satuan piksel; titik utama optik (c_x, c_y); faktor kemiringan piksel (skew) biasanya nol pada sensor modern; pembagian perspektif oleh kedalaman Z.</p>
<h4>Definisi &amp; notasi</h4>
<p>Matriks intrinsik K adalah matriks segitiga atas 3 × 3 yang merangkum parameter optik internal kamera untuk memetakan sinar 3D ternormalisasi ke piksel sensor (Hartley &amp; Zisserman, 2004).</p>
<h4>Rumus &amp; prosedur</h4>
<p>u = f_x · (X / Z) + c_x dan v = f_y · (Y / Z) + c_y.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dengan f_x = f_y = 800 piksel dan (c_x, c_y) = (640, 360), titik 3D (0,4; 0,2; 2,0) m terproyeksi ke u = 800(0,2) + 640 = 800 dan v = 800(0,1) + 360 = 440. Latihan: Hitung koordinat piksel (u, v) untuk titik 3D (-0,5; 0,3; 2,5) m dengan matriks K yang sama.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas pemodelan lensa fisheye dengan sudut pandang di atas 150 derajat.</p>
<h4>Keterkaitan</h4>
<p>Menjadi prasyarat bagi PnP (Bab 3), matriks esensial (Bab 6), dan raycasting (Bab 12).</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan nilai panjang fokus dalam milimeter dari brosur lensa langsung ke rumus proyeksi tanpa mengonversinya ke satuan piksel.</p>
</details>
<details open><summary><h3>B. Sudut Pandang (FoV) dan Hubungan dengan Panjang Fokus</h3></summary>
<p><em>Menghubungkan dimensi sensor fisik dan panjang fokus dengan lebar cakupan pandangan kamera.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung sudut pandang horizontal dan vertikal kamera dari parameter intrinsik (Szeliski, 2022).</p>
<h4>Poin bahasan</h4>
<p>Pengaruh FoV lebar terhadap kecepatan gerak fitur di layar; trade-off resolusi sudut versus luas cakupan ruangan; keselarasan FoV kamera virtual engine 3D dengan kamera fisik.</p>
<h4>Definisi &amp; notasi</h4>
<p>Field of View (FoV) adalah ukuran sudut cakupan adegan dunia nyata yang terekam oleh sensor kamera secara horizontal maupun vertikal (Szeliski, 2022).</p>
<h4>Rumus &amp; prosedur</h4>
<p>FoV_H = 2 · arctan(W / (2 · f_x)), dengan W lebar citra dalam piksel dan f_x panjang fokus piksel.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk citra selebar W = 1.280 piksel dengan f_x = 800 piksel, rasio W / (2·f_x) = 0,80 sehingga FoV_H = 2 × arctan(0,80) ≈ 77,3 derajat. Latihan: Hitung sudut pandang vertikal FoV_V dalam derajat bila tinggi citra H = 720 piksel dan f_y = 800 piksel.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas pemodelan optik Fresnel atau pancake pada headset VR (Buku 33).</p>
<h4>Keterkaitan</h4>
<p>Menentukan matriks proyeksi virtual yang disinkronkan di ARCore dan ARKit.</p>
<h4>Kesalahan umum</h4>
<p>Membiarkan FoV kamera engine 3D tetap bawaan 60 derajat padahal kamera ponsel memiliki FoV vertikal 52 derajat sehingga objek tampak meleset saat digeser.</p>
</details>
<details open><summary><h3>C. Distorsi Lensa Radial dan Tangensial (Model Brown-Conrady)</h3></summary>
<p><em>Koreksi kelengkungan garis lurus dekat tepi gambar akibat ketidaksempurnaan lensa tipis ponsel.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengkarakterisasi koefisien distorsi radial (k_1, k_2, k_3) dan tangensial (p_1, p_2) agar registrasi tepi akurat (Hartley &amp; Zisserman, 2004).</p>
<h4>Poin bahasan</h4>
<p>Distorsi barel (k_1 negatif) versus bantalan jarum (k_1 positif); distorsi tangensial akibat ketidaksejajaran lensa terhadap sensor; prosedur undistort sebelum estimasi pose presisi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Distorsi lensa adalah penyimpangan proyeksi piksel dari model pinhole linear akibat kelengkungan optik dan perakitan lensa (Hartley &amp; Zisserman, 2004).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Koreksi radial orde kedua: x_dist = x · (1 + k_1 · r^2 + k_2 · r^4) dengan r^2 = x^2 + y^2 pada koordinat ternormalisasi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada koordinat ternormalisasi (x, y) = (0,5; 0,0) sehingga r^2 = 0,25 dengan k_1 = -0,12 dan k_2 = 0,02, faktor distorsi adalah 1 - 0,03 + 0,00125 = 0,97125, menggeser x menjadi 0,4856. Latihan: Hitung x_dist untuk titik (x, y) = (0,4; 0,3) dengan r^2 = 0,25 bila k_1 = -0,20 dan k_2 = 0.</p>
<h4>Batas Cakupan</h4>
<p>Tidak mengulas koreksi distorsi kromatik warna merah-biru pada fotografi profesional.</p>
<h4>Keterkaitan</h4>
<p>Menjamin sudut marker ArUco di pinggir layar (Bab 4) tidak melenceng saat dihitung pose PnP-nya.</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan distorsi lensa ultra-wide ponsel sehingga objek virtual terlihat terlepas dari lantai saat berada di dekat sudut layar.</p>
</details>
<details open><summary><h3>D. Kalibrasi Kamera Menggunakan Papan Catur (Metode Zhang)</h3></summary>
<p><em>Prosedur praktis mengukur matriks intrinsik K dan parameter distorsi memakai pola planar berulang.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan langkah kalibrasi papan catur multi-sudut serta kriteria kualitas galat reproyeksi akhir (Szeliski, 2022).</p>
<h4>Poin bahasan</h4>
<p>Pengambilan 15–25 foto pola papan catur dari beragam sudut dan jarak; deteksi sudut sub-piksel; estimasi homografi awal lalu optimasi Levenberg-Marquardt; target galat reproyeksi kalibrasi di bawah 0,5 piksel.</p>
<h4>Definisi &amp; notasi</h4>
<p>Kalibrasi kamera Zhang adalah metode estimasi parameter intrinsik dan distorsi lensa menggunakan pengamatan beberapa orientasi berbeda dari bidang pola kalibrasi datar (Szeliski, 2022).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Setiap tampak pola memberikan 2 persamaan linear terhadap parameter intrinsik; minimal diperlukan 3 sudut pandang non-paralel untuk menyelesaikan 5 parameter intrinsik.</p>
<h4>Contoh &amp; latihan</h4>
<p>Satu sesi kalibrasi 20 foto papan catur 9 × 6 sudut dalam (54 sudut per foto = 1.080 titik) menghasilkan RMSE reproyeksi 0,32 piksel, layak digunakan untuk pelacakan marker presisi tinggi. Latihan: Berapa total titik sudut terdeteksi jika 18 foto papan catur berukuran 8 × 5 sudut dalam digunakan seluruhnya?</p>
<h4>Batas Cakupan</h4>
<p>Pada aplikasi ARCore/ARKit modern, kalibrasi pabrik umumnya sudah disediakan otomatis melalui API sistem.</p>
<h4>Keterkaitan</h4>
<p>Parameter intrinsik terukur digunakan di seluruh pipeline homografi (Bab 3) dan triangulasi (Bab 6).</p>
<h4>Kesalahan umum</h4>
<p>Memotret papan catur hanya tegak lurus di tengah bingkai tanpa variasi kemiringan sehingga parameter panjang fokus sulit dibedakan secara terpisah dari jarak.</p>
</details>
<details open><summary><h3>E. Transformasi Sistem Koordinat Dunia, Kamera, dan Layar</h3></summary>
<p><em>Menghindari kekeliruan orientasi sumbu kanan-kiri antar pustaka grafis dan visi komputer.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Melakukan konversi koordinat kaku 3D antar kerangka dunia (World), kamera (Camera), dan tampilan layar (NDC/Screen) (Hartley &amp; Zisserman, 2004).</p>
<h4>Poin bahasan</h4>
<p>Perbedaan konvensi sumbu OpenCV (Y ke bawah, Z ke depan) terhadap OpenGL/ARKit/ARCore (Y ke atas, Z ke belakang); matriks ekstrinsik [R | t]; transformasi invers untuk perpindahan dunia ke kamera.</p>
<h4>Definisi &amp; notasi</h4>
<p>Matriks ekstrinsik [R | t] adalah transformasi kaku SE(3) yang memetakan titik dalam sistem koordinat dunia menjadi sistem koordinat kamera lokal (Hartley &amp; Zisserman, 2004).</p>
<h4>Rumus &amp; prosedur</h4>
<p>P_cam = R · P_world + t; invers posisi pusat kamera di ruang dunia adalah C_world = -R^T · t.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika kamera berorientasi identitas R = I dan translasi t = (0, -1,5, -2,0) m, maka pusat kamera berada di C_world = (0, +1,5, +2,0) m dalam koordinat dunia. Latihan: Hitung C_world apabila R = I dan t = (-1,0; 0,5; -3,0) m.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas konversi proyeksi geodetik WGS84 ke koordinat lokal ENU yang hanya disinggung ringkas pada Bab 16.</p>
<h4>Keterkaitan</h4>
<p>Menjamin pose objek AR tidak muncul terbalik atau tenggelam saat diimpor antar OpenCV dan Unity/SceneKit.</p>
<h4>Kesalahan umum</h4>
<p>Lupa membalik tanda sumbu Y dan Z ketika mengirim pose hasil solvePnP OpenCV ke mesin render 3D berbasis OpenGL.</p>
</details>
</details>

<details open><summary><h2>Bab 3: Homografi Planar, DLT, dan Estimasi Pose PnP</h2></summary>
<p><strong>Catatan:</strong> Dasar geometris untuk menempelkan objek 3D secara akurat pada poster, kartu, atau bidang datar.</p>
<details open><summary><h3>A. Transformasi Homografi 2D-ke-2D untuk Objek Planar</h3></summary>
<p><em>Pemetaan proyeksi sempurna antara bidang referensi datar dan tampilan perspektifnya di layar kamera.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memodelkan hubungan titik planar melalui matriks homografi 3 × 3 serta memverifikasi derajat kebebasannya (Hartley &amp; Zisserman, 2004).</p>
<h4>Poin bahasan</h4>
<p>Homografi mempertahankan garis lurus tetap lurus; memiliki 8 derajat kebebasan (9 elemen dikurangi faktor skala); dapat diestimasi dari minimal 4 pasang titik non-kolinear.</p>
<h4>Definisi &amp; notasi</h4>
<p>Homografi planar H adalah matriks non-singular 3 × 3 yang memetakan titik homogen pada satu bidang datar ke titik homogen proyeksinya pada bidang citra kamera (Hartley &amp; Zisserman, 2004).</p>
<h4>Rumus &amp; prosedur</h4>
<p>s · [u, v, 1]^T = H · [X, Y, 1]^T; pembagian oleh komponen ketiga menghasilkan koordinat piksel terproyeksi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah matriks homografi memetakan sudut poster (0, 0, 1) ke vektor homogen (120, 240, 1) dan sudut (1, 0, 1) ke (640, 480, 2) yang setelah normalisasi menjadi piksel (320, 240). Latihan: Tentukan koordinat piksel akhir apabila hasil perkalian homografi menghasilkan vektor homogen (900, 450, 3).</p>
<h4>Batas Cakupan</h4>
<p>Hanya berlaku untuk objek datar atau rotasi kamera murni di tempat; tidak akurat untuk permukaan berelief dalam.</p>
<h4>Keterkaitan</h4>
<p>Menjadi fondasi deteksi marker ArUco (Bab 4) dan pelacakan poster NFT (Bab 5).</p>
<h4>Kesalahan umum</h4>
<p>Mencoba menghitung homografi dari empat titik sudut yang tiga di antaranya terletak segaris sehingga matriks menjadi singular.</p>
</details>
<details open><summary><h3>B. Algoritma Direct Linear Transformation (DLT) untuk Homografi</h3></summary>
<p><em>Metode aljabar linear baku untuk menyelesaikan elemen matriks H dari pasangan korespondensi titik.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun sistem persamaan homogen A·h = 0 dari N &ge; 4 pasang titik dan menyelesaikannya lewat SVD (Hartley &amp; Zisserman, 2004).</p>
<h4>Poin bahasan</h4>
<p>Setiap pasang korespondensi menghasilkan 2 baris persamaan linear independen; 4 pasang titik membentuk matriks A berukuran 8 × 9; solusi diperoleh dari vektor singular kanan terakhir pada dekomposisi SVD.</p>
<h4>Definisi &amp; notasi</h4>
<p>Direct Linear Transformation (DLT) adalah prosedur aljabar linear yang mengekstrak vektor parameter homografi h sebagai solusi null-space sistem persamaan homogen A · h = 0 (Hartley &amp; Zisserman, 2004).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jumlah baris matriks A adalah 2 · N untuk N pasang korespondensi titik, sehingga untuk N = 12 diperoleh matriks 24 × 9.</p>
<h4>Contoh &amp; latihan</h4>
<p>Saat mencocokkan sampul buku dengan 25 pasangan fitur terverifikasi, matriks desain DLT berukuran 50 × 9 dan dekomposisi SVD menemukan solusi kuadrat terkecil terbaik. Latihan: Tentukan ukuran matriks desain A pada algoritma DLT jika terdapat 18 pasang titik korespondensi.</p>
<h4>Batas Cakupan</h4>
<p>DLT murni rentan terhadap outlier sehingga harus dibungkus RANSAC pada lingkungan dunia nyata.</p>
<h4>Keterkaitan</h4>
<p>Struktur normalisasi yang sama digunakan kembali pada algoritma 8-titik matriks fundamental di Bab 6.B.</p>
<h4>Kesalahan umum</h4>
<p>Menjalankan DLT langsung pada ratusan pasangan fitur mentah tanpa normalisasi dan penyaringan pencilan.</p>
</details>
<details open><summary><h3>C. RANSAC untuk Penolakan Outlier Pencocokan Fitur</h3></summary>
<p><em>Menemukan estimasi geometri benar di tengah puluhan pencocokan fitur yang salah akibat pantulan atau pola berulang.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung jumlah iterasi RANSAC yang dibutuhkan berdasarkan rasio inlier dan tingkat keyakinan target (Szeliski, 2022).</p>
<h4>Poin bahasan</h4>
<p>Pengambilan sampel minimal (4 titik untuk homografi); pengukuran galat transfer simetris; penyimpanan konsensus terbesar; estimasi ulang (refit) DLT hanya memakai seluruh inlier terbaik.</p>
<h4>Definisi &amp; notasi</h4>
<p>RANSAC (Random Sample Consensus) adalah algoritma estimasi iteratif yang memisahkan pasangan data valid (inlier) dari data salah (outlier) melalui pengujian hipotesis acak (Szeliski, 2022).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jumlah iterasi minimum: N = log(1 - p) / log(1 - w^s), dengan p probabilitas sukses, w rasio inlier, dan s ukuran sampel minimal.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk homografi (s = 4) dengan keyakinan p = 0,99 dan rasio inlier w = 0,50, peluang satu sampel bersih adalah 0,0625 sehingga dibutuhkan N = log(0,01) / log(0,9375) ≈ 72 iterasi. Latihan: Hitung jumlah iterasi minimum N (dibulatkan ke atas) jika s = 4, p = 0,99, dan w = 0,70.</p>
<h4>Batas Cakupan</h4>
<p>Semakin kecil rasio inlier (di bawah 20%), jumlah iterasi melonjak tajam dan berisiko melebihi anggaran waktu bingkai.</p>
<h4>Keterkaitan</h4>
<p>Digunakan secara luas pada homografi, matriks esensial (Bab 6), dan deteksi bidang (Bab 11).</p>
<h4>Kesalahan umum</h4>
<p>Membatasi iterasi terlalu kecil (misalnya 10 kali) pada lingkungan bising sehingga solusi homografi sering gagal ditemukan.</p>
</details>
<details open><summary><h3>D. Estimasi Pose Kamera 6DoF dengan Perspective-n-Point (PnP)</h3></summary>
<p><em>Menentukan posisi dan orientasi penuh kamera 3D dari titik-titik sudut objek yang sudah diketahui koordinat fisiknya.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memahami formulasi PnP (P3P, EPnP, dan iteratif) untuk memperoleh matriks ekstrinsik [R | t] (Hartley &amp; Zisserman, 2004).</p>
<h4>Poin bahasan</h4>
<p>P3P memberikan solusi cepat minimal 3 titik (hingga 4 kandidat); EPnP efisien secara O(n) untuk banyak titik; penyempurnaan akhir menggunakan optimasi iteratif Levenberg-Marquardt.</p>
<h4>Definisi &amp; notasi</h4>
<p>Perspective-n-Point (PnP) adalah persoalan menentukan pose 6DoF kamera relatif terhadap kerangka objek 3D dari n pasang korespondensi titik 3D-ke-2D dengan intrinsik K diketahui (Hartley &amp; Zisserman, 2004).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Minimasi galat reproyeksi: (R*, t*) = argmin Σ ||π(K, R, t, X_i) - u_i||^2.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah marker cetak persegi berukuran sisi 0,10 m menyediakan empat sudut 3D koplanar yang diproses EPnP diikuti iterasi Gauss-Newton untuk menghasilkan jarak translasi akurat 0,65 m dengan galat sudut di bawah 0,8 derajat. Latihan: Jika panjang sisi marker digandakan dari 0,10 m menjadi 0,20 m namun ukuran pikselnya di layar tetap sama, berapakah perkiraan jarak baru kamera ke marker tersebut?</p>
<h4>Batas Cakupan</h4>
<p>Konfigurasi sudut koplanar dari kejauhan dapat memunculkan ambiguitas flip orientasi yang perlu dicek dengan konsistensi temporal.</p>
<h4>Keterkaitan</h4>
<p>Menjadi mesin hitung pose utama bagi ArUco/AprilTag pada Bab 4 serta pelacakan kunci bingkai SLAM pada Bab 7.</p>
<h4>Kesalahan umum</h4>
<p>Memasukkan ukuran fisik marker dalam sentimeter padahal ruang render aplikasi memakai satuan meter sehingga objek tampil 100 kali lebih jauh.</p>
</details>
<details open><summary><h3>E. Penghalusan Temporal Pose untuk Mengurangi Getaran (Jitter)</h3></summary>
<p><em>Menjaga objek virtual tampak kokoh menempel di atas marker meski ada derau piksel kecil antar-bingkai.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan filter pemulusan posisi dan orientasi berbasis SLERP quaternion agar getaran mikro tidak terlihat pengguna (Schmalstieg &amp; Höllerer, 2016).</p>
<h4>Poin bahasan</h4>
<p>Sumber jitter dari kuantisasi sudut piksel dan gerak tangan mikro; pemisahan interpolasi translasi (lerp) dan rotasi (slerp); penyesuaian koefisien adaptif (One Euro Filter) antara stabilitas saat diam dan responsivitas saat gerak cepat.</p>
<h4>Definisi &amp; notasi</h4>
<p>Penghalusan temporal pose adalah penyaringan deret waktu atas estimasi translasi dan rotasi kamera guna menekan osilasi frekuensi tinggi tanpa menambah kelambatan berarti (Schmalstieg &amp; Höllerer, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Low-pass eksponensial translasi: p_smooth = (1 - α) · p_prev + α · p_raw dengan α di rentang 0,15–0,40.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika posisi sebelumnya 1,000 m, pembacaan baru melonjak akibat derau ke 1,020 m, dan α = 0,25, maka posisi tersaring menjadi 0,75(1,000) + 0,25(1,020) = 1,005 m. Latihan: Hitung nilai p_smooth apabila p_prev = 2,40 m, p_raw = 2,48 m, dan α = 0,25.</p>
<h4>Batas Cakupan</h4>
<p>Terlalu rendahnya faktor α memicu efek karet (lag) yang terasa jelas ketika kamera digeser cepat.</p>
<h4>Keterkaitan</h4>
<p>Digunakan pada seluruh sistem pelacakan marker (Bab 4–5) sebelum dirender di layar.</p>
<h4>Kesalahan umum</h4>
<p>Melakukan interpolasi linear rata-rata pada sudut Euler sehingga terjadi lonjakan putaran mendadak saat melewati batas ±180 derajat.</p>
</details>
</details>

<details open><summary><h2>Bab 4: Pelacakan Berbasis Marker Fidusial: ArUco dan AprilTag</h2></summary>
<p><strong>Catatan:</strong> Mendeteksi dan mengidentifikasi penanda biner hitam-putih berkeandalan tinggi dalam hitungan milidetik.</p>
<details open><summary><h3>A. Struktur Kamus ArUco dan Jarak Hamming Antar-ID</h3></summary>
<p><em>Desain kode matriks biner yang memaksimalkan ketahanan terhadap kesalahan baca dan rotasi.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memilih kamus ArUco (seperti DICT_4X4_50 atau DICT_6X6_250) berdasarkan kompromi jarak deteksi dan kapasitas ID (Garrido-Jurado et al., 2014).</p>
<h4>Poin bahasan</h4>
<p>Bingkai hitam luar satu bit untuk segmentasi kontur cepat; grid bit dalam (4×4 hingga 7×7) sebagai payload identitas; konsep jarak Hamming minimum antar kode termasuk empat rotasi 90 derajat.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jarak Hamming adalah jumlah posisi bit yang berbeda di antara dua pola kode biner marker yang saling dibandingkan (Garrido-Jurado et al., 2014).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jumlah kesalahan bit maksimum yang masih dapat dikoreksi otomatis: e_max = floor((d_min - 1) / 2), dengan d_min jarak Hamming minimum kamus.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada kamus ArUco yang memiliki jarak Hamming minimum d_min = 5 antar kode dan rotasinya, sistem mampu mengoreksi secara pasti hingga floor((5 - 1) / 2) = 2 bit salah baca akibat bayangan tipis. Latihan: Tentukan jumlah maksimum kesalahan bit yang dapat dikoreksi otomatis apabila suatu kamus memiliki d_min = 7.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas penanda QR Code standar konsumen yang dirancang untuk tautan teks padat dan bukan estimasi pose cepat.</p>
<h4>Keterkaitan</h4>
<p>Bekerja berdampingan dengan algoritma kontur dan dekode biner pada subbab B dan C.</p>
<h4>Kesalahan umum</h4>
<p>Memakai kamus 7×7 pada jarak deteksi jauh sehingga tiap kotak bit berukuran kurang dari 2 piksel dan gagal terbaca.</p>
</details>
<details open><summary><h3>B. Segmentasi Ambang Adaptif dan Ekstraksi Kandidat Persegi</h3></summary>
<p><em>Menemukan kontur segiempat hitam di bawah pencahayaan ruangan yang tidak merata.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengonfigurasi adaptive thresholding dan penyaringan poligon Douglas-Peucker untuk menemukan kandidat marker (Garrido-Jurado et al., 2014).</p>
<h4>Poin bahasan</h4>
<p>Mengapa ambang batas global Otsu gagal saat sebagian marker terkena bayangan; ukuran jendela lokal adaptif; penyaringan rasio aspek, konveksitas, dan keliling minimum kontur; penghalusan sudut sub-piksel.</p>
<h4>Definisi &amp; notasi</h4>
<p>Adaptive thresholding adalah teknik binerisasi citra yang menghitung ambang lokal secara terpisah pada setiap jendela kecil di sekitar piksel untuk mengatasi gradasi pencahayaan (Garrido-Jurado et al., 2014).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Syarat piksel putih pada jendela lokal rata-rata μ_local dan konstanta offset C: I(x, y) &gt; μ_local - C.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada area terkena bayangan dengan rata-rata lokal μ_local = 70 dan C = 7, ambang lokal menjadi 63 sehingga tepi putih marker bernilai 85 tetap terdeteksi putih dengan bersih. Latihan: Tentukan nilai ambang binerisasi lokal bila μ_local = 140 dan offset C = 10.</p>
<h4>Batas Cakupan</h4>
<p>Tidak mampu memisahkan marker dari latar belakang bila garis tepi hitam marker terputus lebih dari separuh sisinya oleh oklusi.</p>
<h4>Keterkaitan</h4>
<p>Kandidat persegi tervalidasi langsung diteruskan ke tahap rektifikasi homografi pada subbab C.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan binerisasi global tetap pada nilai 127 sehingga marker yang sedikit redup di dekat sudut ruangan hilang total.</p>
</details>
<details open><summary><h3>C. Rektifikasi Homografi, Pembacaan Bit, dan Koreksi Galat</h3></summary>
<p><em>Meluruskan kandidat marker yang tampak miring menjadi bujur sangkar baku untuk diekstraksi matriks binernya.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan warp perspektif dan pencocokan pola kanonik empat rotasi untuk mengidentifikasi ID marker valid (Garrido-Jurado et al., 2014).</p>
<h4>Poin bahasan</h4>
<p>Transformasi perspektif ke grid seragam; pengambilan sampel nilai piksel median per sel untuk menekan derau; pengecekan batas bingkai hitam; pengujian jarak Hamming terhadap 4 orientasi rotasi kamus.</p>
<h4>Definisi &amp; notasi</h4>
<p>Rektifikasi marker adalah pemetaan perspektif mundur kandidat segiempat citra menuju ruang kanonik bujur sangkar datar agar grid kode biner dapat dibaca secara ortogonal (Garrido-Jurado et al., 2014).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk marker 4×4 dengan bingkai hitam 1 sel di tiap sisi, ukuran grid keseluruhan adalah (4 + 2) × (4 + 2) = 36 sel.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah marker DICT_6X6 dengan bingkai luar 1 sel memiliki 8 × 8 = 64 sel total; saat direktifikasi menjadi 64 × 64 piksel, setiap sel bit diwakili oleh blok rata-rata 8 × 8 = 64 piksel sehingga sangat tahan noise. Latihan: Hitung total jumlah sel (termasuk bingkai hitam luar 1 sel) pada marker berdimensi data 5 × 5.</p>
<h4>Batas Cakupan</h4>
<p>Pembacaan bit gagal jika gerak kamera menimbulkan motion blur lebih lebar dari satu sel bit.</p>
<h4>Keterkaitan</h4>
<p>ID yang terverifikasi memicu pengambilan ukuran fisik marker untuk estimasi pose PnP (Bab 3.D).</p>
<h4>Kesalahan umum</h4>
<p>Menguji kode biner hanya pada satu arah orientasi tanpa memeriksa rotasi 90, 180, dan 270 derajat.</p>
</details>
<details open><summary><h3>D. AprilTag dan Papan Multi-Marker (ArUco Board)</h3></summary>
<p><em>Meningkatkan ketahanan oklusi dan jangkauan sudut deteksi melalui susunan beberapa marker terkalibrasi.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memanfaatkan konfigurasi papan multi-marker agar pelacakan tetap bertahan meski sebagian marker tertutup tangan (Garrido-Jurado et al., 2014).</p>
<h4>Poin bahasan</h4>
<p>Keunggulan ketahanan gradien AprilTag dibanding threshold sederhana; tata letak grid papan dengan jarak antar-marker tetap; estimasi pose gabungan memakai seluruh sudut yang masih terlihat.</p>
<h4>Definisi &amp; notasi</h4>
<p>Multi-marker board adalah sekumpulan marker fidusial yang ditempatkan dengan jarak geometris relatif tetap sehingga berfungsi sebagai satu target pelacakan 3D besar (Garrido-Jurado et al., 2014).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pada papan M × N marker, jumlah sudut 3D korespondensi yang tersedia ketika seluruh marker terlihat adalah 4 · M · N titik.</p>
<h4>Contoh &amp; latihan</h4>
<p>Papan 3 × 2 marker memiliki 24 sudut acuan; bahkan jika 2 marker tertutup total oleh tangan pengguna, masih tersisa 4 marker (16 sudut) yang cukup untuk menjaga estimasi pose PnP tetap stabil. Latihan: Hitung jumlah sudut yang masih terbaca apabila papan berukuran 4 × 3 marker dan 3 marker sedang tertutup.</p>
<h4>Batas Cakupan</h4>
<p>Memerlukan ketepatan cetak skala 100% tanpa fitur 'fit-to-page' dari pencetak.</p>
<h4>Keterkaitan</h4>
<p>Solusi jembatan menuju keandalan ruang besar sebelum beralih ke SLAM markerless di Bab 8.</p>
<h4>Kesalahan umum</h4>
<p>Mencetak papan multi-marker dengan skala mengecil otomatis tanpa mengukur ulang jarak antar-marker dengan penggaris.</p>
</details>
<details open><summary><h3>E. Desain Fisik Marker: Ukuran Cetak, Kontras, dan Jarak Deteksi</h3></summary>
<p><em>Panduan praktis mencetak penanda AR agar mudah terbaca dari jarak yang diinginkan tanpa silau lampu.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung ukuran fisik minimum marker cetak berdasarkan jarak kerja kamera dan panjang fokus sensor (Garrido-Jurado et al., 2014).</p>
<h4>Poin bahasan</h4>
<p>Kertas matte anti-silau dibanding kertas foto mengilap; margin zona tenang putih (quiet zone) di sekeliling bingkai hitam; perhitungan lebar piksel minimum marker di layar.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jarak deteksi maksimum marker ditentukan oleh batas resolusi sudut ketika setiap sel bit masih terpetakan cukup lebar pada piksel sensor kamera (Garrido-Jurado et al., 2014).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ukuran lebar marker di citra: w_px = (f_x · W_fisik) / Z.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk f_x = 800 piksel, jarak baca Z = 2,0 m, dan target ukuran marker minimum w_px = 40 piksel, lebar cetak fisik minimalnya adalah W_fisik = (40 × 2,0) / 800 = 0,10 m (10 cm). Latihan: Hitung lebar fisik marker minimal dalam sentimeter jika harus terbaca pada jarak 3,0 m dengan f_x = 900 piksel dan target w_px = 60 piksel.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas penanda retro-reflektif inframerah yang digunakan pada sistem motion capture studio.</p>
<h4>Keterkaitan</h4>
<p>Menentukan keberhasilan deteksi awal pada Bab 4.B sebelum optimasi pose dijalankan.</p>
<h4>Kesalahan umum</h4>
<p>Mencetak marker pada kertas stiker glossy tepat di bawah lampu sorot sehingga pantulan putih menghapus garis batas hitam.</p>
</details>
</details>

<details open><summary><h2>Bab 5: Pelacakan Citra Alami (NFT / Image Tracking) dan Fitur ORB</h2></summary>
<p><strong>Catatan:</strong> Menjadikan poster, kartu nama, atau sampul buku sebagai jangkar AR tanpa bingkai hitam-putih kaku.</p>
<details open><summary><h3>A. Detektor Sudut FAST dan Orientasi Kunci pada ORB</h3></summary>
<p><em>Menemukan ratusan titik fitur tajam di citra warna dalam waktu beberapa milidetik di prosesor ponsel.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan cara detektor oFAST menemukan titik sudut berkecepatan tinggi beserta estimasi orientasi centroid intensitasnya (Szeliski, 2022).</p>
<h4>Poin bahasan</h4>
<p>Pengujian lingkaran 16 piksel sekeliling kandidat sudut; percepatan uji 4 titik arah mata angin; piramida skala (scale pyramid) untuk invariansi jarak; perhitungan sudut orientasi momen intensitas.</p>
<h4>Definisi &amp; notasi</h4>
<p>ORB (Oriented FAST and Rotated BRIEF) adalah ekstraktor fitur biner cepat yang menggabungkan detektor sudut multi-skala dengan deskriptor biner tahan rotasi (Szeliski, 2022).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ukuran citra piramida skala level l dengan faktor s = 1,2: W_l = W_0 / (1,2^l); untuk W_0 = 1.280 dan l = 2 diperoleh sekitar 889 piksel.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah citra berukuran 1.280 × 720 diproses dalam 4 level piramida (1,0; 0,83; 0,69; 0,58) sehingga fitur sampul buku tetap terdeteksi baik dari jarak 20 cm maupun 1 m. Latihan: Hitung perkiraan lebar citra pada level piramida l = 3 bila lebar awal 1.000 piksel dan faktor skala s = 1,25.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas deskriptor floating-point berat seperti SIFT atau SURF yang lambat untuk ponsel tanpa GPU.</p>
<h4>Keterkaitan</h4>
<p>ORB juga dipakai sebagai tulang punggung ekstraksi fitur dalam arsitektur ORB-SLAM3 di Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Mengekstrak fitur hanya pada resolusi asli tanpa piramida skala sehingga pelacakan gagal seketika pengguna mendekat atau menjauh.</p>
</details>
<details open><summary><h3>B. Deskriptor Biner BRIEF Berotasi dan Pencocokan Cepat</h3></summary>
<p><em>Mengodekan karakteristik tekstur sekitar titik fitur menjadi untaian bit ringkas berkecepatan tinggi.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan efisiensi pencocokan jarak Hamming pada deskriptor biner 256-bit terhadap jarak Euclidean float (Szeliski, 2022).</p>
<h4>Poin bahasan</h4>
<p>Perbandingan intensitas sepasang piksel acak terrotasi; pengemasan 256 bit menjadi hanya 32 byte per fitur; instruksi hardware POPCNT CPU ponsel untuk jarak Hamming super cepat.</p>
<h4>Definisi &amp; notasi</h4>
<p>Deskriptor biner rBRIEF mewakili pola kecerahan sekitar titik kunci sebagai vektor biner yang diputar sesuai orientasi fitur agar invarian terhadap rotasi (Szeliski, 2022).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rasio penghematan memori rBRIEF (32 byte) terhadap SIFT (128 float × 4 byte = 512 byte): 512 / 32 = 16 kali lebih ringkas.</p>
<h4>Contoh &amp; latihan</h4>
<p>Menyimpan 1.000 deskriptor ORB hanya memerlukan memori 32.000 byte (32 KB), dibandingkan 512 KB untuk SIFT pada jumlah fitur sama. Latihan: Hitung kebutuhan memori dalam kilobyte (basis 1.000 byte) untuk menyimpan 2.500 deskriptor ORB 256-bit.</p>
<h4>Batas Cakupan</h4>
<p>Kurang stabil dibanding deskriptor jaringan saraf modern saat menghadapi perubahan sudut kemiringan ekstrem di atas 60 derajat.</p>
<h4>Keterkaitan</h4>
<p>Menyediakan pasangan titik korespondensi yang difilter uji rasio Lowe dan RANSAC.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan jarak Euclidean floating-point pada deskriptor biner ORB alih-alih jarak Hamming berbasis XOR dan POPCNT.</p>
</details>
<details open><summary><h3>C. Uji Rasio Lowe dan Penyaringan Korespondensi Ganda</h3></summary>
<p><em>Membuang pencocokan ambigu ketika banyak bagian poster memiliki tekstur yang tampak mirip.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan uji rasio jarak terhadap dua kandidat terdekat guna meningkatkan kemurnian inlier sebelum RANSAC (Szeliski, 2022).</p>
<h4>Poin bahasan</h4>
<p>Pencarian 2-nearest-neighbor (k = 2); perbandingan jarak kandidat terbaik d_1 terhadap kandidat terbaik kedua d_2; ambang batas khas 0,70–0,80; uji silang simetris (cross-check).</p>
<h4>Definisi &amp; notasi</h4>
<p>Uji rasio Lowe menolak pasangan fitur jika jarak kemiripan terbaik pertama terlalu dekat dengan kandidat kedua terbaik, menandakan pola lokal yang ambigu atau berulang (Szeliski, 2022).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kriteria lolos: d_1 / d_2 &lt; τ, dengan ambang τ biasanya dipilih pada rentang 0,70 hingga 0,75.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah fitur memiliki jarak Hamming terbaik d_1 = 22 dan kedua d_2 = 40; rasionya 0,55 &lt; 0,75 sehingga diterima sebagai pasangan unik yang kuat. Latihan: Tentukan apakah pasangan fitur dengan d_1 = 36 dan d_2 = 42 lolos uji rasio Lowe dengan ambang τ = 0,75.</p>
<h4>Batas Cakupan</h4>
<p>Dapat ikut membuang fitur benar pada pola ubin atau dinding bata yang sangat repetitif.</p>
<h4>Keterkaitan</h4>
<p>Mengurangi beban iterasi RANSAC homografi yang telah dihitung pada Bab 3.C.</p>
<h4>Kesalahan umum</h4>
<p>Melewatkan uji rasio dan langsung memasukkan semua pencocokan terdekat pertama ke perhitungan homografi.</p>
</details>
<details open><summary><h3>D. Penilaian Kualitas Citra Referensi (Trackability Score)</h3></summary>
<p><em>Menentukan mengapa beberapa poster sangat mudah dilacak sedangkan logo minimalis sering gagal.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengevaluasi kelayakan desain grafis target pelacakan berdasarkan kekayaan sudut, distribusi spasial, dan kontras lokal (Google ARCore &amp; Apple ARKit Docs, 2024–2026).</p>
<h4>Poin bahasan</h4>
<p>Hindari area putih polos luas dan pola berulang simetris; sebar fitur merata di empat kuadran gambar; jaga ketajaman kontras tepi dan hilangkan kompresi artefak JPEG berlebihan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Skor trackability adalah indikator kualitas yang menilai kerapatan, keunikan, dan sebaran spasial titik fitur pada suatu citra target AR (Google ARCore &amp; Apple ARKit Docs, 2024–2026).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Metrik sebaran sederhana pada 4 kuadran citra: U = min(N_q) / max(N_q), idealnya U mendekati 1,0 (merata).</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika jumlah fitur di empat kuadran poster adalah (45, 50, 40, 48), maka sebarannya U = 40 / 50 = 0,80 (sangat baik). Sebaliknya poster berlogo di tengah bawah (8, 5, 95, 12) memiliki U = 0,05 sehingga pelacakan mudah oleng. Latihan: Hitung nilai sebaran U untuk empat kuadran dengan distribusi fitur (30, 60, 45, 50).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas deteksi objek 3D volumetrik seperti patung atau mesin yang memerlukan pemindaian penuh.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi fitur Image Tracking ARCore dan ARImageTrackingConfiguration ARKit (Bab 16–17).</p>
<h4>Kesalahan umum</h4>
<p>Memilih logo vektor minimalis satu warna di atas latar putih sebagai target pelacakan lalu bingung mengapa objek 3D selalu melayang.</p>
</details>
<details open><summary><h3>E. Optical Flow KLT untuk Pelacakan Ringan Antar-Bingkai</h3></summary>
<p><em>Mempertahankan pelacakan cepat setelah homografi awal ditemukan tanpa harus menghitung ulang deskriptor di setiap bingkai.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengombinasikan deteksi deskriptor ORB berkala dengan pelacakan Lucas-Kanade (KLT) antar-bingkai untuk menghemat baterai ponsel (Szeliski, 2022).</p>
<h4>Poin bahasan</h4>
<p>Asumsi kekonstanan kecerahan lokal; jendela piramida KLT menangani perpindahan sedikit lebih besar; pendeteksian titik hilang dan penyegaran ulang dengan ORB setiap 10–15 bingkai.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pelacakan Optical Flow KLT mengikuti pergeseran posisi koordinat piksel fitur dari bingkai sebelumnya ke bingkai terkini menggunakan gradien intensitas lokal (Szeliski, 2022).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Persamaan aliran optik: I_x · v_x + I_y · v_y + I_t = 0 pada jendela lokal kecil (misalnya 15 × 15 piksel).</p>
<h4>Contoh &amp; latihan</h4>
<p>Bila ekstraksi dan pencocokan ORB penuh memakan 14 ms per bingkai sedangkan KLT hanya 3 ms, pola 1 bingkai ORB diikuti 9 bingkai KLT menurunkan waktu rerata menjadi (14 + 27) / 10 = 4,1 ms per bingkai. Latihan: Hitung waktu rerata per bingkai jika digunakan 1 bingkai ORB (16 ms) diikuti 4 bingkai KLT (3 ms per bingkai).</p>
<h4>Batas Cakupan</h4>
<p>Rentan hanyut akibat perubahan eksposur mendadak atau blur gerak besar apabila tidak dikoreksi berkala oleh ORB.</p>
<h4>Keterkaitan</h4>
<p>Menjadi teknik optimasi beban CPU penting yang diulas lebih lanjut pada Bab 18.</p>
<h4>Kesalahan umum</h4>
<p>Menjalankan KLT terus-menerus tanpa verifikasi ulang pencocokan fitur sehingga posisi objek AR perlahan bergeser keluar dari poster.</p>
</details>
</details>

<details open><summary><h2>Bab 6: Geometri Epipolar, Matriks Esensial, dan Triangulasi 3D</h2></summary>
<p><strong>Catatan:</strong> Menghubungkan pasangan citra dua pandangan untuk memulihkan struktur tiga dimensi dan gerak relatif kamera.</p>
<details open><summary><h3>A. Kendala Epipolar, Titik Epipol, dan Garis Epipolar</h3></summary>
<p><em>Penyempitan ruang pencarian korespondensi fitur dari bidang 2D menjadi satu garis lurus.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan bagaimana geometri dua pandangan menyederhanakan pencocokan fitur menggunakan garis epipolar (Hartley &amp; Zisserman, 2004).</p>
<h4>Poin bahasan</h4>
<p>Bidang epipolar dibentuk oleh dua pusat kamera dan satu titik 3D; garis epipolar adalah irisan bidang epipolar dengan bidang citra; epipol adalah proyeksi pusat kamera lain; reduksi kompleksitas pencocokan dari kuadratik ke linear.</p>
<h4>Definisi &amp; notasi</h4>
<p>Titik epipol e dan e' adalah titik temu seluruh garis epipolar pada masing-masing citra ketika kedua kamera memiliki garis dasar (baseline) tak nol (Hartley &amp; Zisserman, 2004).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Koplanarity vektor kamera: x_2^T · (t × (R · x_1)) = 0; pencarian korespondensi pada lebar citra W piksel turun dari W · H kandidat menjadi sekitar W kandidat di sepanjang garis epipolar.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada citra 1.280 × 720 piksel, pencarian naif memeriksa 921.600 lokasi piksel, sedangkan kendala garis epipolar horizontal hanya memeriksa 1.280 kandidat (percepatan 720 kali). Latihan: Hitung faktor pengurangan kandidat pencarian pada citra 640 × 480 piksel ketika kendala epipolar membatasi pemeriksaan hanya pada satu baris.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas kalibrasi intrinsik kamera tunggal maupun distorsi lensa radial yang telah dibahas pada Bab 2.</p>
<h4>Keterkaitan</h4>
<p>Menjadi dasar aljabar bagi penurunan matriks fundamental, matriks esensial, dan triangulasi sinar 3D.</p>
<h4>Kesalahan umum</h4>
<p>Mencari korespondensi fitur secara seragam pada seluruh luas citra tanpa memanfaatkan garis epipolar untuk memfilter pencilan.</p>
</details>
<details open><summary><h3>B. Matriks Fundamental dan Algoritma Delapan Titik Ternormalisasi</h3></summary>
<p><em>Representasi aljabar geometri dua pandangan untuk kamera yang belum terkalibrasi intrinsiknya.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun persamaan matriks fundamental F dan memahami pentingnya normalisasi koordinat sebelum SVD (Hartley &amp; Zisserman, 2004).</p>
<h4>Poin bahasan</h4>
<p>Matriks F berukuran 3 × 3 dengan rank 2 dan 7 derajat kebebasan; sifat det(F) = 0; algoritma 8-titik memerlukan normalisasi Hartley agar nilai singular terdistribusi stabil; penegakan kendala rank-2 melalui SVD.</p>
<h4>Definisi &amp; notasi</h4>
<p>Matriks fundamental F adalah operator proyeksi rank-2 yang memetakan titik homogen pada citra pertama ke garis epipolar korespondennya l' = F · x pada citra kedua (Hartley &amp; Zisserman, 2004).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Persamaan epipolar: x'^T · F · x = 0 dengan rank(F) = 2; normalisasi memusatkan sentroid ke (0, 0) dan menskalakan jarak rerata titik ke akar 2 ≈ 1,414.</p>
<h4>Contoh &amp; latihan</h4>
<p>Empat titik citra yang awalnya memiliki koordinat sekitar (640, 360) dengan simpangan 200 piksel diskalakan sehingga jarak reratanya menjadi 1,414, memangkas angka kondisi matriks desain dari sekitar 10^6 menjadi di bawah 100. Latihan: Jika jarak rerata sekelompok titik terhadap sentroid adalah 250 piksel, berapa faktor skala normalisasi yang diperlukan agar jarak reratanya menjadi 1,414?</p>
<h4>Batas Cakupan</h4>
<p>Tidak menggunakan parameter matriks kalibrasi K secara eksplisit; untuk kamera terkalibrasi beralih ke matriks esensial.</p>
<h4>Keterkaitan</h4>
<p>Digunakan pada pencocokan citra mentah dan estimasi outlier dengan RANSAC sebelum intrinsik kamera diketahui.</p>
<h4>Kesalahan umum</h4>
<p>Menjalankan algoritma 8-titik langsung pada koordinat piksel mentah tanpa normalisasi sehingga solusi SVD menjadi tidak stabil secara numerik.</p>
</details>
<details open><summary><h3>C. Matriks Esensial dan Dekomposisi Pose Kamera (R, t)</h3></summary>
<p><em>Pemulihan rotasi relatif dan arah translasi pada kamera ponsel yang sudah terkalibrasi.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghubungkan matriks esensial E dengan matriks intrinsik K serta mendekomposisikannya menjadi empat kandidat pose (Hartley &amp; Zisserman, 2004).</p>
<h4>Poin bahasan</h4>
<p>Hubungan E = K^T · F · K = [t]_× · R; E memiliki 5 derajat kebebasan (3 rotasi, 2 arah translasi); empat pasangan solusi (R, ±t) hasil dekomposisi SVD; uji keiralitas (cheirality check) memilih satu pose dengan kedalaman positif.</p>
<h4>Definisi &amp; notasi</h4>
<p>Matriks esensial E adalah spesialisasi matriks fundamental untuk koordinat kamera ternormalisasi yang memenuhi syarat dua nilai singular kembar dan satu nilai nol (Hartley &amp; Zisserman, 2004).</p>
<h4>Rumus &amp; prosedur</h4>
<p>E = [t]_× · R dengan nilai singular (σ, σ, 0); dari empat kandidat pose, solusi sah memaksimalkan jumlah titik triangulasi dengan kedalaman Z_1 &gt; 0 dan Z_2 &gt; 0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dari 120 titik fitur terinlier, uji keiralitas menunjukkan kandidat 1 menempatkan 114 titik di depan kedua kamera, sedangkan tiga kandidat lain masing-masing hanya menempatkan 12, 6, dan 0 titik di depan kedua kamera. Latihan: Hitung persentase inlier yang memenuhi syarat kedalaman positif pada kandidat terbaik jika total titik adalah 150 dan 138 titik berada di depan kedua kamera.</p>
<h4>Batas Cakupan</h4>
<p>Translasi t yang diperoleh hanya berupa vektor satuan tanpa satuan meter karena ambiguitas skala monokular.</p>
<h4>Keterkaitan</h4>
<p>Menjadi langkah inisialisasi utama dalam Visual Odometry monokular pada Bab 7 dan SLAM berbasis kunci bingkai.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap norm vektor translasi t dari dekomposisi matriks esensial sudah langsung bernilai dalam satuan meter nyata.</p>
</details>
<details open><summary><h3>D. Triangulasi Linier DLT dan Efek Sudut Paralaks</h3></summary>
<p><em>Rekonstruksi posisi titik 3D dari dua atau lebih sinar proyeksi yang berpotongan.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung koordinat titik 3D menggunakan triangulasi DLT dan mengevaluasi ketelitiannya terhadap sudut paralaks (Szeliski, 2022).</p>
<h4>Poin bahasan</h4>
<p>Metode triangulasi titik tengah dan DLT; matriks proyeksi P = K · [R | t]; kepekaan galat kedalaman terhadap garis dasar kecil; peran sudut paralaks minimum sebelum menerima titik ke peta AR.</p>
<h4>Definisi &amp; notasi</h4>
<p>Triangulasi adalah proses mengestimasi koordinat 3D X dari pengamatan proyeksi 2D pada minimal dua posisi kamera yang diketahui matriks proyeksinya (Szeliski, 2022).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk setiap kamera i berlaku x_i × (P_i · X) = 0; galat kedalaman sebanding dengan ΔZ ≈ (Z^2 / (f · B)) · Δd, dengan B garis dasar dan Δd galat disparitas piksel.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada f = 800 piksel, jarak objek Z = 4,0 m, garis dasar B = 0,20 m, dan galat fitur Δd = 1,0 piksel, ketidakpastian kedalaman mencapai ΔZ ≈ (16 / 160) · 1,0 = 0,10 m (10 cm). Latihan: Hitung galat kedalaman ΔZ bila garis dasar diperbesar menjadi 0,40 m sementara parameter f = 800 piksel, Z = 4,0 m, dan Δd = 1,0 piksel tetap sama.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas rekonstruksi permukaan mesh padat (dense meshing) yang diulas pada Bab 13 dan Bab 14.</p>
<h4>Keterkaitan</h4>
<p>Peta titik jarang (sparse point cloud) hasil triangulasi menjadi jangkar pelacakan pada Bab 7 hingga Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Menerima titik hasil triangulasi ketika pengguna hanya memutar ponsel di tempat (rotasi murni tanpa translasi garis dasar).</p>
</details>
<details open><summary><h3>E. Galat Reproyeksi dan Validasi Geometri Pasangan Bingkai</h3></summary>
<p><em>Mengukur konsistensi geometris antara titik peta 3D dan lokasi piksel hasil deteksi aktual.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menggunakan galat reproyeksi untuk menyaring titik rusak dan menilai kualitas triangulasi (Hartley &amp; Zisserman, 2004).</p>
<h4>Poin bahasan</h4>
<p>Definisi jarak Euclidean antara titik pengamatan 2D dan proyeksi titik 3D; ambang batas inlier RANSAC umumnya 1,0–3,0 piksel; metrik RMSE reproyeksi per bingkai; penghapusan titik dengan galat tinggi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Galat reproyeksi adalah selisih jarak piksel antara fitur yang terdeteksi pada citra dan proyeksi ulang estimasi titik 3D menggunakan pose kamera terkini (Hartley &amp; Zisserman, 2004).</p>
<h4>Rumus &amp; prosedur</h4>
<p>e_i = akar((u_obs,i - u_proj,i)^2 + (v_obs,i - v_proj,i)^2); RMSE = akar((1 / N) · Σ e_i^2).</p>
<h4>Contoh &amp; latihan</h4>
<p>Empat titik fitur memiliki galat reproyeksi 0,8 px, 1,2 px, 0,6 px, dan 1,4 px; rata-rata kuadrat galat adalah (0,64 + 1,44 + 0,36 + 1,96) / 4 = 1,10, sehingga RMSE = 1,05 piksel. Latihan: Hitung RMSE reproyeksi dari tiga titik dengan galat masing-masing 1,0 px, 2,0 px, dan 2,0 px.</p>
<h4>Batas Cakupan</h4>
<p>Hanya mengukur konsistensi geometris proyeksi 2D, tidak secara langsung mengukur akurasi skala absolut dalam meter.</p>
<h4>Keterkaitan</h4>
<p>Menjadi fungsi biaya inti yang diminimalkan secara iteratif dalam Bundle Adjustment pada Bab 10.</p>
<h4>Kesalahan umum</h4>
<p>Menetapkan ambang batas inlier terlalu longgar (misalnya 15 piksel) sehingga titik latar bergerak lolos masuk ke peta AR.</p>
</details>
</details>

<details open><summary><h2>Bab 7: Visual Odometry Monokular dan Ambiguitas Skala</h2></summary>
<p><strong>Catatan:</strong> Estimasi lintasan kamera bingkai demi bingkai dari aliran video kamera tunggal ponsel.</p>
<details open><summary><h3>A. Alur Kerja Visual Odometry Berbasis Fitur Bingkai-ke-Bingkai</h3></summary>
<p><em>Rangkaian komputasi berurutan untuk melacak gerak kamera secara waktu-nyata tanpa peta global.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang pipeline Visual Odometry monokular yang stabil dari ekstraksi fitur hingga pembaruan lintasan (Szeliski, 2022).</p>
<h4>Poin bahasan</h4>
<p>Deteksi dan pencocokan fitur (ORB/FAST); penolakan outlier dengan RANSAC matriks esensial; estimasi gerak relatif (R_k, t_k); akumulasi transformasi SE(3) untuk membentuk lintasan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Visual Odometry (VO) adalah proses memperkirakan perubahan posisi dan orientasi kamera secara inkremental dari urutan citra berurutan dengan meminimalkan drift lokal (Szeliski, 2022).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Akumulasi pose global terhadap bingkai awal: T_(0,k) = T_(0,k-1) · T_(k-1,k), dengan setiap T adalah matriks transformasi homogen 4 × 4 dalam grup SE(3).</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika kamera bergerak maju 0,5 m per detik selama 10 bingkai pada laju 2 bingkai/detik (selang 0,5 s/bingkai), langkah translasi per bingkai adalah 0,25 m sehingga total lintasan ideal 2,50 m. Latihan: Jika lintasan terakumulasi selama 40 bingkai dengan kecepatan konstan 0,15 m per bingkai tanpa drift, berapakah jarak tempuh total kamera?</p>
<h4>Batas Cakupan</h4>
<p>VO tidak menjalankan mekanisme penutupan loop (loop closure) untuk mengoreksi akumulasi drift jangka panjang seperti pada SLAM.</p>
<h4>Keterkaitan</h4>
<p>Menyediakan komponen pelacakan depan (front-end tracking) yang dipakai ulang dalam Visual-Inertial SLAM pada Bab 8 dan 9.</p>
<h4>Kesalahan umum</h4>
<p>Menghitung gerak hanya dari pasangan bingkai yang saling berdekatan tanpa cukup paralaks sehingga matriks esensial sering kolaps.</p>
</details>
<details open><summary><h3>B. Pemilihan Keyframe dan Manajemen Window Pelacakan</h3></summary>
<p><em>Menentukan kapan sebuah bingkai video cukup informatif untuk disimpan sebagai referensi baru.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan kriteria pemilihan keyframe guna menjaga keseimbangan antara akurasi paralaks dan beban komputasi ponsel (Campos et al., 2021).</p>
<h4>Poin bahasan</h4>
<p>Ambang batas jumlah fitur yang berhasil dilacak; perpindahan sudut atau translasi minimum; jarak waktu minimum antar-keyframe; penghapusan keyframe redundan ketika pengguna berhenti bergerak.</p>
<h4>Definisi &amp; notasi</h4>
<p>Keyframe adalah bingkai video terpilih yang dijadikan simpul referensi geometris untuk triangulasi titik baru dan optimasi peta lokal (Campos et al., 2021).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Aturan penyisipan keyframe khas: rasio fitur terlacak r = N_tracked / N_ref &lt; 0,75 atau perpindahan median fitur d_med &gt; 20 piksel.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika keyframe referensi memiliki 400 fitur terverifikasi dan pada bingkai berjalan hanya 280 fitur yang masih terlacak (r = 0,70 &lt; 0,75), sistem memicu penyisipan keyframe baru. Latihan: Tentukan apakah keyframe baru harus dibuat jika jumlah fitur referensi 500, fitur terlacak saat ini 390, dan ambang r adalah 0,75.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas penyimpanan jangka panjang keyframe antar-sesi seperti pada Cloud Anchors atau ARWorldMap.</p>
<h4>Keterkaitan</h4>
<p>Kualitas keyframe langsung menentukan kepadatan graf pose yang dioptimasi pada Bab 8 dan Bab 10.</p>
<h4>Kesalahan umum</h4>
<p>Menjadikan setiap bingkai 30 FPS sebagai keyframe sehingga memori ponsel cepat penuh dan optimasi lokal macet.</p>
</details>
<details open><summary><h3>C. Ambiguitas Skala Monokular dan Drift Skala Beruntun</h3></summary>
<p><em>Keterbatasan mendasar kamera tunggal yang tidak mampu membedakan benda kecil dekat dari benda besar jauh.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menganalisis sumber ambiguitas skala serta mekanisme merambatnya drift skala sepanjang lintasan monokular (Hartley &amp; Zisserman, 2004).</p>
<h4>Poin bahasan</h4>
<p>Invariansi proyeksi perspektif terhadap perkalian skala s; pergeseran skala antar-pasangan keyframe; cara menjaga konsistensi skala internal melalui triangulasi terhadap titik peta bersama; kebutuhan sensor tambahan untuk skala metrik.</p>
<h4>Definisi &amp; notasi</h4>
<p>Ambiguitas skala monokular adalah sifat geometris ketika dua adegan yang berbeda ukuran sebesar faktor s &gt; 0 menghasilkan citra 2D yang identik apabila posisi kamera juga diskalakan sebesar s (Hartley &amp; Zisserman, 2004).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika estimasi skala per segmen menyimpang sebesar faktor 1 + ε, maka setelah K segmen faktor skala menjadi (1 + ε)^K; misalnya ε = 0,02 dan K = 20 menghasilkan (1,02)^20 ≈ 1,49.</p>
<h4>Contoh &amp; latihan</h4>
<p>Bila setiap keyframe mengalami galat skala +1,5% selama 15 kali pembaruan peta beruntun, objek AR yang semula berukuran 1,00 m akan tampak meleset menjadi sekitar (1,015)^15 = 1,25 m. Latihan: Hitung perkiraan faktor penyimpangan skala kumulatif setelah 10 segmen jika masing-masing segmen memiliki galat skala +2%.</p>
<h4>Batas Cakupan</h4>
<p>Pemulihan skala absolut dalam satuan meter dengan fusi IMU atau sensor kedalaman dibahas pada Bab 9 dan Bab 13.</p>
<h4>Keterkaitan</h4>
<p>Menjadi motivasi teknis utama mengapa ARCore dan ARKit mewajibkan fusi Visual-Inertial dibandingkan kamera monokular murni.</p>
<h4>Kesalahan umum</h4>
<p>Menampilkan ukuran furnitur AR menggunakan estimasi jarak kamera tunggal tanpa inisialisasi skala IMU atau marker berukuran diketahui.</p>
</details>
<details open><summary><h3>D. Metode Langsung (Direct VO) versus Metode Berbasis Fitur</h3></summary>
<p><em>Perbandingan pendekatan fotometrik berbasis intensitas piksel terhadap pendekatan geometris berbasis titik kunci.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan kelebihan dan kelemahan Direct VO dan Feature-Based VO pada kondisi pencahayaan dan tekstur ponsel (Szeliski, 2022).</p>
<h4>Poin bahasan</h4>
<p>Feature-Based tangguh terhadap perubahan pencahayaan kecil dan cocok untuk rotasi besar; Direct VO meminimalkan galat fotometrik piksel sehingga unggul di area minim sudut namun sensitif terhadap perubahan eksposur otomatis dan rolling shutter.</p>
<h4>Definisi &amp; notasi</h4>
<p>Direct Visual Odometry mengestimasi pose kamera dengan meminimalkan selisih intensitas piksel secara langsung berdasarkan asumsi kekonstanan kecerahan (Szeliski, 2022).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Fungsi biaya fotometrik: E_foto = Σ |I_2(π(T · X_i)) - I_1(π(X_i))|^2 pada himpunan piksel bergradien tinggi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada dinding plaster halus dengan sedikit sudut, detektor ORB hanya menemukan 25 fitur sehingga tidak cukup untuk PnP, sementara pendekatan langsung masih dapat memanfaatkan 450 piksel tepi gradasi halus. Latihan: Bandingkan jumlah piksel/fitur valid jika suatu adegan hanya memiliki 40 fitur sudut tetapi 600 piksel gradien; berapa rasio kelimpahan informasi metode langsung terhadap metode fitur?</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas metode deep learning end-to-end VO karena fokus buku berada pada algoritma geometris waktu-nyata produksi ponsel.</p>
<h4>Keterkaitan</h4>
<p>Memperkuat pemahaman pemilihan ekstraktor fitur ORB pada arsitektur ORB-SLAM3 di Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Mengaktifkan auto-exposure agresif pada kamera ponsel saat menjalankan pelacakan fotometrik langsung sehingga nilai kecerahan berubah mendadak.</p>
</details>
<details open><summary><h3>E. Akumulasi Drift Translasi dan Metrik ATE serta RPE</h3></summary>
<p><em>Standar kuantitatif evaluasi ketelitian lintasan kamera terhadap data acuan (ground truth).</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung Absolute Trajectory Error (ATE) dan Relative Pose Error (RPE) untuk menilai performa odometri (Campos et al., 2021).</p>
<h4>Poin bahasan</h4>
<p>Penyelarasan lintasan estimasi ke ground truth menggunakan transformasi Sim(3) untuk monokular atau SE(3) untuk VIO; ATE menilai konsistensi global; RPE menilai drift lokal per selang waktu tetap.</p>
<h4>Definisi &amp; notasi</h4>
<p>ATE adalah akar rata-rata kuadrat selisih posisi antara lintasan estimasi yang telah diselaraskan dan lintasan acuan pada setiap cap waktu (Campos et al., 2021).</p>
<h4>Rumus &amp; prosedur</h4>
<p>ATE_RMSE = akar((1 / N) · Σ ||p_est,i - p_gt,i||^2); persentase drift relatif = (ATE_RMSE / panjang_lintasan) × 100%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada uji jalan sepanjang 20,0 m dengan empat titik kontrol yang memiliki selisih posisi 0,10 m, 0,20 m, 0,15 m, dan 0,25 m, maka rerata kuadrat galat adalah (0,01 + 0,04 + 0,0225 + 0,0625) / 4 = 0,03375, menghasilkan ATE_RMSE ≈ 0,184 m (drift 0,92%). Latihan: Hitung persentase drift relatif jika sebuah sistem memperoleh ATE_RMSE 0,36 m pada lintasan sepanjang 30,0 m.</p>
<h4>Batas Cakupan</h4>
<p>Tidak merinci protokol pengambilan ground truth menggunakan sistem motion capture optik atau total station survei.</p>
<h4>Keterkaitan</h4>
<p>Digunakan kembali pada Bab 20 saat melakukan pengujian akurasi registrasi proyek akhir AR.</p>
<h4>Kesalahan umum</h4>
<p>Membandingkan dua lintasan monokular tanpa penyelarasan skala Sim(3) terlebih dahulu sehingga galat tampak ratusan persen lebih buruk.</p>
</details>
</details>

<details open><summary><h2>Bab 8: Fondasi SLAM dan Optimasi Graf Faktor</h2></summary>
<p><strong>Catatan:</strong> Memecahkan estimasi pose kamera sekaligus pemetaan lingkungan secara serentak dan konsisten.</p>
<details open><summary><h3>A. Paradigma SLAM: Perbedaan Fundamental terhadap Odometri</h3></summary>
<p><em>Menjelaskan bagaimana pembentukan peta lingkungan dan relokalisasi menghentikan pertumbuhan galat tanpa batas.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan karakteristik sistem SLAM penuh dari Visual Odometry biasa (Schmalstieg &amp; Höllerer, 2016).</p>
<h4>Poin bahasan</h4>
<p>Estimasi serentak pose (localization) dan struktur 3D (mapping); keterkaitan korelasi antara pose dan landmark; peran peta global untuk menekan drift saat kamera meninjau ulang area lama.</p>
<h4>Definisi &amp; notasi</h4>
<p>Simultaneous Localization and Mapping (SLAM) adalah teknik estimasi yang membangun peta lingkungan baru sekaligus menentukan posisi sensor di dalam peta tersebut secara berkelanjutan (Schmalstieg &amp; Höllerer, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Distribusi posterior gabungan SLAM: P(X_(0:k), M | Z_(1:k), U_(1:k)) dengan X lintasan pose, M peta landmark, Z pengamatan kamera, dan U masukan gerak/IMU.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada lintasan tertutup sepanjang 50 m, VO murni meninggalkan celah akhir 1,8 m saat kembali ke titik awal, sedangkan SLAM mendeteksi lokasi lama dan mengoreksi celah tersebut menjadi 0,08 m (penurunan galat 95,6%). Latihan: Hitung persentase penurunan galat jika drift akhir turun dari 2,5 m menjadi 0,15 m setelah koreksi peta global.</p>
<h4>Batas Cakupan</h4>
<p>Tidak mengulas LiDAR SLAM pada kendaraan otonom berskala kota; fokus tetap pada SLAM visual-inersia ponsel AR.</p>
<h4>Keterkaitan</h4>
<p>Menjadi kerangka payung untuk pembahasan ORB-SLAM3 (Bab 9) dan Loop Closure/Bundle Adjustment (Bab 10).</p>
<h4>Kesalahan umum</h4>
<p>Mengasumsikan penambahan fitur baru terus-menerus tanpa memperbarui posisi landmark lama sudah cukup disebut SLAM.</p>
</details>
<details open><summary><h3>B. Arsitektur Dua Utas: Tracking (Front-End) dan Mapping (Back-End)</h3></summary>
<p><em>Pemisahan komputasi laju tinggi dan optimasi berat agar antarmuka AR tetap mulus 60 FPS.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang pembagian beban kerja paralel antara utas pelacakan waktu-nyata dan utas pemetaan asinkron (Campos et al., 2021).</p>
<h4>Poin bahasan</h4>
<p>Utas Tracking berjalan sinkron per bingkai (anggaran 10–16 ms); utas Local Mapping menriangulasi titik baru dan memangkas outlier di latar belakang; utas Loop Closing mendeteksi kunjungan ulang; sinkronisasi mutex yang minim hambatan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Arsitektur front-end dan back-end memisahkan ekstraksi pengamatan cepat per bingkai dari penyelesaian optimasi nonlinear global yang lebih lambat (Campos et al., 2021).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Anggaran waktu bingkai 60 FPS: T_track &le; 16,7 ms; bila ekstraksi fitur memakan 5,2 ms dan pencocokan PnP memakan 4,8 ms, sisa margin anggaran adalah 6,7 ms untuk rendering grafis AR.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika proses optimasi lokal memakan 120 ms pada utas latar belakang sementara Tracking berjalan 12 ms per bingkai, pengguna tetap menikmati tampilan sekitar 60 FPS tanpa jeda visual. Latihan: Hitung sisa anggaran waktu untuk rendering jika T_total = 33,3 ms (30 FPS), ekstraksi fitur = 8,5 ms, dan estimasi pose = 6,2 ms.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas penjadwalan thread tingkat kernel sistem operasi Android atau iOS secara mendalam.</p>
<h4>Keterkaitan</h4>
<p>Pola multi-utas ini diwujudkan langsung pada desain tiga utas paralel ORB-SLAM3 di Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Menjalankan Bundle Adjustment penuh secara sinkron di dalam utas render utama sehingga bingkai AR membeku selama ratusan milidetik.</p>
</details>
<details open><summary><h3>C. Representasi Graf Faktor (Factor Graph) untuk Estimasi Pose dan Peta</h3></summary>
<p><em>Model graf bipartit yang mengubah persoalan SLAM menjadi optimasi kuadrat terkecil jarang (sparse).</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memodelkan variabel pose, titik 3D, serta faktor pengukuran kamera dan IMU dalam bentuk graf faktor (Szeliski, 2022).</p>
<h4>Poin bahasan</h4>
<p>Simpul variabel menyatakan pose kamera SE(3) dan koordinat titik 3D; simpul faktor menyatakan kendala pengukuran atau odometri; struktur jarang (sparsity) memudahkan pemfaktoran Cholesky cepat; sifat modular untuk menambah sensor baru.</p>
<h4>Definisi &amp; notasi</h4>
<p>Graf faktor adalah graf bipartit yang memfaktorkan fungsi kemungkinan gabungan menjadi hasil kali fungsi kendala lokal atas subset kecil variabel (Szeliski, 2022).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Estimasi MAP (Maximum A Posteriori): X* = argmin_X Σ ||h_k(X_k) - z_k||^2_(Σ_k), dengan matriks kovarians Σ_k membobot ketidakpastian tiap faktor pengukuran.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah graf kecil dengan 10 pose dan 100 landmark yang tiap landmark terlihat rata-rata pada 4 pose membentuk 400 faktor proyeksi dari kemungkinan 1.000 pasangan penuh (tingkat kepadatan 40%). Latihan: Jika terdapat 20 pose dan 150 landmark dengan tiap landmark rata-rata diamati oleh 5 pose, berapa jumlah faktor proyeksi yang terbentuk?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada konsep dan struktur sparsity graf faktor; derivasi analitik Jacobian penuh dibahas pada literatur optimasi khusus.</p>
<h4>Keterkaitan</h4>
<p>Menyediakan bahasa pemodelan untuk menggabungkan faktor IMU pra-integrasi pada Bab 9 dan kendala loop closure pada Bab 10.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan bobot kovarians seragam pada semua pengukuran meski akurasi fitur tepi jauh lebih rendah dibandingkan fitur sudut tajam.</p>
</details>
<details open><summary><h3>D. Perbandingan Filter EKF-SLAM versus Optimasi Smoothing Berbasis Graf</h3></summary>
<p><em>Alasan historis dan komputasi mengapa sistem AR modern beralih dari filter Kalman ke optimasi nonlinear.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan kompleksitas komputasi dan keakuratan EKF-SLAM terhadap SLAM berbasis graf kunci bingkai (Schmalstieg &amp; Höllerer, 2016).</p>
<h4>Poin bahasan</h4>
<p>EKF-SLAM memelihara matriks kovarians padat berukuran O(N^2) terhadap jumlah landmark N sehingga melambat drastis untuk peta besar; linearisasi satu kali di EKF mengakumulasi galat; Graph-SLAM memungkinkan relinearisasi berulang dengan biaya lebih efisien.</p>
<h4>Definisi &amp; notasi</h4>
<p>EKF-SLAM memperbarui estimasi pose dan seluruh landmark melalui satu langkah linearisasi filter Kalman diperluas secara rekursif setiap bingkai (Schmalstieg &amp; Höllerer, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kompleksitas pembaruan memori EKF-SLAM adalah O(N^2) dan waktu O(N^2) per langkah; menaikkan landmark dari N = 100 ke N = 1.000 menaikkan ukuran kovarians sebesar 100 kali lipat.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk peta berisi 500 landmark (masing-masing 3 koordinat = 1.500 variabel) dengan matriks float 64-bit (8 byte), kovarians padat EKF saja memerlukan 1.500 × 1.500 × 8 = 18.000.000 byte (18 MB) hanya untuk satu jendela kecil. Latihan: Hitung kebutuhan memori dalam megabyte (basis 10^6) untuk kovarians padat float 64-bit bila peta berisi 1.000 landmark 3D.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas varian filter hibrida seperti MSCKF secara rinci di luar perbandingan konseptualnya.</p>
<h4>Keterkaitan</h4>
<p>Menjelaskan pilihan desain optimasi nonlinear pada ORB-SLAM3 (Bab 9) dan kerangka ARKit/ARCore modern.</p>
<h4>Kesalahan umum</h4>
<p>Memaksa EKF-SLAM konvensional menyimpan ribuan landmark ruang besar pada ponsel kelas menengah.</p>
</details>
<details open><summary><h3>E. Manajemen Peta Jarang, Culling Titik, dan Efisiensi Memori</h3></summary>
<p><em>Menjaga peta AR tetap bersih dari titik berisik, sementara, dan objek bergerak agar akurasi tidak merosot.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan aturan penyaringan (culling) landmark dan keyframe redundan guna menjaga kelangsingan peta SLAM (Campos et al., 2021).</p>
<h4>Poin bahasan</h4>
<p>Menghapus titik peta yang hanya muncul kurang dari 3 bingkai; rasio terlihat terhadap ditemukan (found/visible ratio); penghapusan keyframe yang 90% titik petanya telah tercakup oleh minimal 3 keyframe lain.</p>
<h4>Definisi &amp; notasi</h4>
<p>Map culling adalah proses sistematis menyingkirkan titik 3D berkepercayaan rendah dan keyframe redundan agar struktur graf optimasi tetap ringkas dan akurat (Campos et al., 2021).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Aturan titik layak dipertahankan: r_found = N_found / N_visible &ge; 0,25 dan pengamatan keyframe &ge; 3.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dari 1.200 titik hasil triangulasi awal dalam ruangan, 240 titik gagal lolos ambang r_found &ge; 0,25 (termasuk pantulan kaca dan orang lewat), sehingga peta bersih menyisakan 960 titik andal (penghematan 20%). Latihan: Jika sebuah titik diprediksi terlihat pada 20 bingkai namun hanya berhasil dicocokkan pada 4 bingkai, hitung rasio r_found dan tentukan apakah titik tersebut dipertahankan atau dibuang.</p>
<h4>Batas Cakupan</h4>
<p>Tidak mencakup pemrosesan mesh padat atau penghapusan objek dinamis berbasis segmentasi saraf dalam.</p>
<h4>Keterkaitan</h4>
<p>Membantu mempertahankan laju bingkai stabil dalam optimasi jangka panjang pada Bab 10 dan Bab 18.</p>
<h4>Kesalahan umum</h4>
<p>Mempertahankan seluruh titik hasil deteksi dari orang atau kendaraan yang melintas sehingga pose kamera ikut terseret saat objek bergerak.</p>
</details>
</details>

<details open><summary><h2>Bab 9: Visual-Inertial SLAM dan Arsitektur ORB-SLAM3</h2></summary>
<p><strong>Catatan:</strong> Penggabungan kamera dan sensor inersia (IMU) untuk skala metrik sejati dan ketahanan gerak cepat.</p>
<details open><summary><h3>A. Sensor IMU Ponsel: Akselerometer, Giroskop, dan Karakteristik Bias</h3></summary>
<p><em>Memahami sinyal frekuensi tinggi dari sensor inersia beserta sumber derau dan pergeseran biasnya.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengkarakterisasi keluaran akselerometer serta giroskop ponsel untuk keperluan fusi Visual-Inertial (Campos et al., 2021).</p>
<h4>Poin bahasan</h4>
<p>Laju cuplik IMU tinggi (200–400 Hz) dibandingkan kamera (30–60 Hz); bias giroskop (rad/s) dan akselerometer (m/s^2) yang bergeser perlahan; pengaruh vektor gravitasi g ≈ 9,81 m/s^2; ketidakstabilan suhu.</p>
<h4>Definisi &amp; notasi</h4>
<p>Inertial Measurement Unit (IMU) mengukur percepatan linear spesifik dan kecepatan sudut tiga sumbu dalam kerangka koordinat tubuh perangkat pada frekuensi tinggi (Campos et al., 2021).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Model pengukuran giroskop: ω_meas = ω_true + b_g + η_g; model akselerometer: a_meas = R^T · (a_world - g) + b_a + η_a.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada laju kamera 30 FPS dan IMU 200 Hz, terdapat rata-rata 200 / 30 ≈ 6,67 sampel IMU di antara dua bingkai citra berurutan yang siap memandu prediksi rotasi selama blur gerak. Latihan: Berapa jumlah sampel IMU yang terkumpul di antara dua bingkai kamera apabila kamera berjalan 60 FPS dan IMU berfrekuensi 240 Hz?</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas kalibrasi magnetometer maupun kompas digital dalam navigasi luar ruang.</p>
<h4>Keterkaitan</h4>
<p>Data IMU ini menjadi masukan langsung untuk proses pra-integrasi pada subbab B dan inisialisasi skala metrik pada subbab C.</p>
<h4>Kesalahan umum</h4>
<p>Mengintegrasikan dua kali percepatan mentah akselerometer tanpa mengestimasi bias sehingga posisi hanyut puluhan meter dalam hitungan detik.</p>
</details>
<details open><summary><h3>B. Pra-Integrasi IMU Antar-Keyframe</h3></summary>
<p><em>Merangkum ratusan sampel IMU menjadi satu faktor gerak relatif yang tidak perlu dihitung ulang saat iterasi optimasi.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan tujuan dan manfaat matematis pra-integrasi IMU dalam optimasi graf faktor (Campos et al., 2021).</p>
<h4>Poin bahasan</h4>
<p>Penggabungan pengukuran akselerometer dan giroskop dalam kerangka lokal keyframe awal; pembaruan orde pertama menggunakan Jacobian bias saat koreksi bias berubah kecil; menghemat waktu komputasi Bundle Adjustment inersia.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pra-integrasi IMU adalah teknik merangkum seluruh sampel inersia di antara dua keyframe berurutan menjadi satu kendala gerak relatif (ΔR, Δv, Δp) yang independen dari pose global (Campos et al., 2021).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Delta posisi pra-integrasi untuk gerak konstan a tanpa bias selama selang Δt: Δp = 0,5 · a · (Δt)^2; koreksi Jacobian linier terhadap perubahan bias Δb_g dan Δb_a menghindari integrasi ulang.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dengan selang antar-keyframe Δt = 0,5 s dan percepatan konstan bersih 1,2 m/s^2, perubahan kecepatan adalah Δv = 0,60 m/s dan perpindahan lokal Δp = 0,5 × 1,2 × 0,25 = 0,15 m. Latihan: Hitung Δp dan Δv pada selang antar-keyframe 0,4 s jika percepatan bersih konstan sebesar 2,0 m/s^2.</p>
<h4>Batas Cakupan</h4>
<p>Tidak menurunkan seluruh persamaan grup Lie SO(3) untuk propagasi kovarians IMU secara mendalam.</p>
<h4>Keterkaitan</h4>
<p>Menyediakan faktor inersia yang digabungkan bersama faktor reproyeksi visual pada optimasi Visual-Inertial ORB-SLAM3.</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan perbedaan selisih cap waktu (time offset) antara sensor kamera dan IMU yang menyebabkan osilasi estimasi kecepatan.</p>
</details>
<details open><summary><h3>C. Inisialisasi Visual-Inertial dan Pemulihan Skala Metrik</h3></summary>
<p><em>Menyelaraskan peta visual monokular yang tak berskala dengan arah gravitasi dan skala meter nyata dari IMU.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menguraikan langkah estimasi arah gravitasi, bias sensor, kecepatan, serta faktor skala metrik saat memulai sesi AR (Campos et al., 2021).</p>
<h4>Poin bahasan</h4>
<p>Tahap awal membangun peta visual murni selama 1–2 detik gerak terakselerasi; estimasi bias giroskop terlebih dahulu; penyelarasan arah gravitasi dan skala s melalui optimasi MAP; konfirmasi eksitasi gerak cukup.</p>
<h4>Definisi &amp; notasi</h4>
<p>Inisialisasi Visual-Inertial adalah proses mengestimasi parameter fisika tersembunyi (faktor skala s, vektor gravitasi g, bias giroskop, bias akselerometer, dan kecepatan) agar sistem visual dan inersia sinkron (Campos et al., 2021).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Vektor gravitasi norm ||g|| = 9,81 m/s^2 mengunci orientasi sumbu atas (roll dan pitch); jarak dunia nyata X_metric = s · X_visual.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika sebuah meja memiliki lebar 0,80 unit pada peta visual awal dan hasil inisialisasi Visual-Inertial menemukan faktor skala s = 1,50 m/unit, maka lebar fisiknya adalah 1,20 m. Latihan: Apabila jarak dua sudut lantai terbaca 1,40 unit visual dan faktor skala hasil inisialisasi adalah 1,85 m/unit, berapakah jarak sebenarnya dalam satuan meter?</p>
<h4>Batas Cakupan</h4>
<p>Memerlukan sedikit gerak translasi dengan akselerasi bervariasi; tidak dapat mengamati skala saat ponsel diam di atas tripod.</p>
<h4>Keterkaitan</h4>
<p>Menjawab keterbatasan ambiguitas skala monokular yang diidentifikasi pada Bab 7.C.</p>
<h4>Kesalahan umum</h4>
<p>Menggeser ponsel hanya secara sangat pelan dan seragam ke satu arah sehingga percepatan bersih nol dan inisialisasi skala gagal.</p>
</details>
<details open><summary><h3>D. Arsitektur Multi-Peta Atlas pada ORB-SLAM3</h3></summary>
<p><em>Kemampuan menyimpan beberapa sub-peta terpisah ketika pelacakan sempat terputus lalu menggabungkannya kembali.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan mekanisme Atlas pada ORB-SLAM3 untuk menangani kehilangan pelacakan di lingkungan dunia nyata (Campos et al., 2021).</p>
<h4>Poin bahasan</h4>
<p>Satu peta aktif dan kumpulan peta non-aktif di memori; penciptaan peta baru saat pelacakan hilang berkepanjangan; pengenalan tempat lintas peta untuk penggabungan (map merging); optimasi bersama pasca-penggabungan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Atlas adalah struktur basis data multi-peta pada ORB-SLAM3 yang menyimpan himpunan peta tidak terhubung sekaligus memungkinkan penyatuan otomatis saat kamera mengenali lokasi bersama (Campos et al., 2021).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Transformasi penggabungan antara peta aktif A dan peta tersimpan B: T_(B,A) dalam SE(3) (atau Sim(3) untuk monokular murni) setelah verifikasi minimal N_inlier korespondensi geometris.</p>
<h4>Contoh &amp; latihan</h4>
<p>Saat kamera menutup sebentar ketika masuk lorong, Atlas menyimpan Peta 1 (320 keyframe) dan membuka Peta 2; ketika keluar ke lobi lama setelah 80 keyframe di Peta 2, sistem menggabungkan keduanya menjadi satu peta terpadu berisi 400 keyframe. Latihan: Jika Peta A memiliki 180 keyframe dan Peta B memiliki 95 keyframe dengan 5 keyframe duplikat dibuang saat merging, berapa jumlah keyframe akhir?</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas sinkronisasi peta antar-banyak pengguna di server awan seperti ARCore Cloud Anchors (Bab 16).</p>
<h4>Keterkaitan</h4>
<p>Meningkatkan ketahanan relokalisasi yang dibahas lebih mendalam pada Bab 18.</p>
<h4>Kesalahan umum</h4>
<p>Menghapus seluruh peta lama secara permanen begitu kamera sesaat tertutup tangan sehingga semua objek AR langsung hilang.</p>
</details>
<details open><summary><h3>E. Kalibrasi Ekstrinsik Kamera-IMU dan Sinkronisasi Cap Waktu</h3></summary>
<p><em>Menentukan transformasi kaku T_(cam,imu) agar kedua sensor berada dalam satu kerangka rujukan ruang dan waktu.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengukur pentingnya ketepatan rotasi, translasi, dan offset waktu antara modul kamera dan chip IMU pada ponsel (Campos et al., 2021).</p>
<h4>Poin bahasan</h4>
<p>Jarak tuas fisik (lever arm) kamera ke IMU biasanya hanya 1–3 cm pada ponsel namun krusial saat rotasi cepat; kalibrasi offset waktu Δt_(cam-imu) dalam orde milidetik; pembacaan parameter pabrik di API ARCore/ARKit.</p>
<h4>Definisi &amp; notasi</h4>
<p>Kalibrasi ekstrinsik kamera-IMU adalah estimasi matriks transformasi kaku T_(C,I) dan pergeseran cap waktu Δt yang menyelaraskan bingkai optik kamera dengan pusat akselerometer/giroskop (Campos et al., 2021).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Galat posisi akibat offset waktu Δt saat kecepatan sudut ω dan radius tuas r: e_rot ≈ ω · r · Δt; pada ω = 3 rad/s, r = 0,03 m, dan Δt = 0,02 s terjadi galat 1,8 mm di tuas.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk rotasi kepala cepat 2,5 rad/s, selisih cap waktu 15 ms (0,015 s) memicu ketidakcocokan sudut sebesar 2,5 × 0,015 = 0,0375 rad atau sekitar 2,15 derajat, cukup untuk menggeser objek AR di layar. Latihan: Hitung ketidakcocokan sudut dalam derajat apabila kamera berputar 4,0 rad/s dan terdapat offset waktu 10 ms (0,01 s).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas prosedur laboratorium meja putar dan papan kalibrasi Kalibr secara rinci untuk perakitan perangkat keras.</p>
<h4>Keterkaitan</h4>
<p>Menjadi prasyarat kualitas sebelum menjalankan pra-integrasi IMU dan inisialisasi skala metrik.</p>
<h4>Kesalahan umum</h4>
<p>Memakai cap waktu kedatangan bingkai di sisi aplikasi alih-alih cap waktu perangkat keras dari sensor kamera dan IMU.</p>
</details>
</details>

<details open><summary><h2>Bab 10: Loop Closure, Bag-of-Words, dan Bundle Adjustment</h2></summary>
<p><strong>Catatan:</strong> Menutup siklus lintasan untuk menghapus drift kumulatif dan mengoptimalkan seluruh geometri peta secara global.</p>
<details open><summary><h3>A. Deteksi Kunjungan Ulang dengan Bag-of-Words (DBoW2)</h3></summary>
<p><em>Pencarian cepat keyframe masa lalu yang memiliki kemiripan visual dengan lokasi saat ini.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memahami bagaimana kosakata visual pohon (vocabulary tree) mempercepat pengenalan tempat secara waktu-nyata (Campos et al., 2021).</p>
<h4>Poin bahasan</h4>
<p>Kuantisasi deskriptor ORB menjadi kata visual diskret; representasi vektor jarang berbasis bobot TF-IDF; indeks terbalik (inverted index) menghindari perbandingan semua-lawan-semua; verifikasi konsistensi waktu berurutan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Bag-of-Words (BoW) untuk citra mengubah sekumpulan deskriptor fitur lokal menjadi vektor histogram frekuensi kata visual yang dapat dibandingkan dalam hitungan milidetik (Campos et al., 2021).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ukuran pohon kosakata dengan faktor cabang k dan kedalaman L menghasilkan N_words = k^L kata daun; contoh k = 10 dan L = 6 membentuk 1.000.000 kata visual.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika perbandingan deskriptor mentah terhadap 500 keyframe memakan 150 ms, pencarian melalui inverted index BoW hanya memeriksa rata-rata 25 kandidat relevan dalam waktu sekitar 3 ms (50 kali lebih cepat). Latihan: Hitung jumlah kata visual pada daun pohon kosakata jika faktor cabang k = 8 dan kedalaman L = 5.</p>
<h4>Batas Cakupan</h4>
<p>Sensitif terhadap perubahan tampilan drastis seperti pergantian siang-malam atau renovasi ruangan.</p>
<h4>Keterkaitan</h4>
<p>Menyediakan kandidat lokasi untuk diverifikasi secara geometris sebelum optimasi graf pose pada subbab B dan C.</p>
<h4>Kesalahan umum</h4>
<p>Menerima kemiripan skor BoW tinggi tanpa verifikasi geometris sehingga dua lorong gedung bertingkat yang identik salah digabungkan.</p>
</details>
<details open><summary><h3>B. Verifikasi Geometris Loop Closure dengan Sim(3) dan SE(3)</h3></summary>
<p><em>Memastikan kecocokan visual kandidat kunjungan ulang benar-benar konsisten secara geometri tiga dimensi.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Melakukan pemeriksaan geometris RANSAC menggunakan transformasi Sim(3) atau SE(3) untuk menyingkirkan false positive (Campos et al., 2021).</p>
<h4>Poin bahasan</h4>
<p>Untuk monokular murni digunakan Sim(3) (7 derajat kebebasan termasuk skala); untuk Visual-Inertial digunakan SE(3) (6 derajat kebebasan); uji jumlah minimum inlier serta proyeksi timbal balik antar-keyframe.</p>
<h4>Definisi &amp; notasi</h4>
<p>Verifikasi geometris loop closure adalah tahap pembuktian matematis bahwa dua keyframe kandidat mengamati struktur titik 3D yang sama melalui satu transformasi ruang konsisten (Campos et al., 2021).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Transformasi kesebangunan Sim(3): x_target = s · R · x_source + t, dengan s = 1 khusus pada kasus SE(3) Visual-Inertial.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada kandidat loop closure di lobi kantor, pencocokan awal menemukan 85 pasangan fitur, lalu RANSAC Sim(3) menemukan 58 inlier dengan faktor skala koreksi s = 0,94 dan galat reproyeksi median 1,1 piksel sehingga loop diterima. Latihan: Jika terdapat 60 pasangan fitur kandidat dan RANSAC meloloskan 18 inlier, berapa persentase inlier tersebut dan apakah aman diterima bila ambang minimal adalah 40%?</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas metode deep learning global descriptor (misalnya NetVLAD) untuk perubahan sudut pandang ekstrem.</p>
<h4>Keterkaitan</h4>
<p>Setelah verifikasi lolos, kendala tepi baru disuntikkan ke optimasi graf pose (subbab C).</p>
<h4>Kesalahan umum</h4>
<p>Menetapkan jumlah inlier minimum terlalu rendah (misalnya 5 fitur) sehingga false positive merusak seluruh geometri peta AR.</p>
</details>
<details open><summary><h3>C. Optimasi Graf Pose (Pose Graph Optimization)</h3></summary>
<p><em>Mendistribusikan koreksi galat penutupan loop secara merata ke seluruh lintasan keyframe.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan cara menyebarkan koreksi celah loop sepanjang rantai keyframe tanpa harus mengoptimalkan ratusan ribu titik sekaligus (Szeliski, 2022).</p>
<h4>Poin bahasan</h4>
<p>Hanya pose keyframe yang menjadi simpul optimasi; tepi odometri menghubungkan keyframe berurutan dan tepi loop menghubungkan kunjungan ulang; mengurangi dimensi persoalan ratusan kali lipat dibanding Bundle Adjustment penuh.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pose Graph Optimization adalah teknik optimasi kuadrat terkecil nonlinear yang hanya menyetel pose kamera dengan kendala gerak relatif antar-keyframe untuk menghilangkan diskontinuitas loop (Szeliski, 2022).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika terdapat M = 200 keyframe dan P = 10.000 titik peta, dimensi variabel PGO hanya 6 × 200 = 1.200 parameter dibandingkan 1.200 + 30.000 = 31.200 parameter pada Full BA.</p>
<h4>Contoh &amp; latihan</h4>
<p>Apabila sebuah celah loop sebesar 0,60 m ditemukan di akhir lintasan 60 keyframe seragam, optimasi graf pose menyebarkan koreksi rata-rata sekitar 0,01 m per keyframe sepanjang rantai sehingga lintasan tetap mulus. Latihan: Hitung pengurangan jumlah parameter (dalam persen) dari Full BA ke PGO jika M = 100 keyframe (6 parameter/pose) dan P = 4.000 titik 3D (3 parameter/titik).</p>
<h4>Batas Cakupan</h4>
<p>PGO mengabaikan posisi internal titik 3D saat optimasi berlangsung sehingga masih perlu diikuti penyempurnaan akhir.</p>
<h4>Keterkaitan</h4>
<p>Berfungsi sebagai inisialisasi yang sudah dekat ke solusi optimal sebelum Bundle Adjustment penuh dijalankan.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan bobot kaku berlebihan pada satu tepi loop yang menyisakan patahan tajam pada posisi objek AR pengguna.</p>
</details>
<details open><summary><h3>D. Bundle Adjustment Lokal dan Global dengan Schur Complement</h3></summary>
<p><em>Penyempurnaan presisi tertinggi atas seluruh pose kamera dan koordinat titik 3D secara serentak.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan mekanisme Bundle Adjustment menggunakan algoritma Levenberg-Marquardt dan trik Schur complement (Hartley &amp; Zisserman, 2004).</p>
<h4>Poin bahasan</h4>
<p>Minimasi gabungan galat reproyeksi; sifat matriks Hessian blok jarang (sparse block structure); eliminasi variabel titik 3D menggunakan Schur complement agar hanya menyelesaikan sistem pose kecil; penggunaan fungsi kerugian kokoh (Huber/Cauchy).</p>
<h4>Definisi &amp; notasi</h4>
<p>Bundle Adjustment adalah optimasi nonlinear serentak yang menyempurnakan seluruh parameter pose kamera dan posisi 3D titik peta agar total galat reproyeksi kuadrat minimum (Hartley &amp; Zisserman, 2004).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ukuran sistem tereduksi setelah Schur complement untuk M keyframe (6 DoF): (6M) × (6M), tidak lagi bergantung pada ribuan jumlah titik 3D P.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada jendela lokal berisi M = 12 keyframe dan P = 1.500 titik 3D, Schur complement mereduksi matriks normal dari 4.572 × 4.572 menjadi hanya 72 × 72 sehingga satu iterasi selesai dalam beberapa milidetik. Latihan: Hitung dimensi matriks tereduksi Schur complement bila terdapat M = 15 keyframe (masing-masing 6 DoF) dan P = 2.000 titik 3D.</p>
<h4>Batas Cakupan</h4>
<p>Full Global BA bersifat mahal dan hanya dijalankan di utas terpisah setelah kejadian loop closure besar.</p>
<h4>Keterkaitan</h4>
<p>Menyempurnakan hasil triangulasi awal (Bab 6.D) dan hasil Pose Graph Optimization (Bab 10.C).</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan fungsi kerugian kuadrat murni tanpa pembobotan kokoh Huber sehingga satu outlier reproyeksi menarik seluruh solusi peta.</p>
</details>
<details open><summary><h3>E. Fungsi Kerugian Kokoh (Robust Loss) dan Penanganan Outlier</h3></summary>
<p><em>Melindungi solusi optimasi graf dari pencocokan fitur keliru yang masih lolos penyaringan awal.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memilih fungsi kerugian Huber atau Cauchy untuk membatasi pengaruh pengamatan pencilan saat optimasi (Szeliski, 2022).</p>
<h4>Poin bahasan</h4>
<p>Fungsi kuadrat standar memberi penalti tumbuh kuadratik pada outlier; fungsi Huber bertindak kuadratik untuk galat kecil dan linear untuk galat besar; ambang batas δ disesuaikan dengan simpangan baku piksel.</p>
<h4>Definisi &amp; notasi</h4>
<p>Fungsi kerugian kokoh (M-estimator) adalah fungsi penalti yang menekan pertumbuhan gradien dari residu galat besar sehingga pencilan tidak mendominasi hasil optimasi SLAM (Szeliski, 2022).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Fungsi Huber ρ(e): 0,5 · e^2 jika |e| &le; δ, dan δ · (|e| - 0,5 · δ) jika |e| &gt; δ.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk ambang δ = 2,0 piksel dan satu outlier besar e = 10,0 piksel, penalti kuadrat biasa bernilai 0,5 × 100 = 50,0, sedangkan penalti Huber hanya bernilai 2,0 × (10,0 - 1,0) = 18,0 (turun 64%). Latihan: Hitung nilai penalti Huber dan penalti kuadrat biasa untuk residu e = 8,0 piksel jika digunakan ambang δ = 2,0 piksel.</p>
<h4>Batas Cakupan</h4>
<p>Tidak menggantikan tahap penolakan outlier geometris RANSAC sebelum optimasi dijalankan.</p>
<h4>Keterkaitan</h4>
<p>Menjaga stabilitas Bundle Adjustment (subbab D) dan estimasi pencocokan marker (Bab 3–4).</p>
<h4>Kesalahan umum</h4>
<p>Memilih nilai ambang δ terlalu besar (misalnya 20 piksel) sehingga fungsi Huber berperilaku persis seperti kuadrat biasa yang rentan outlier.</p>
</details>
</details>

<details open><summary><h2>Bab 11: AR Markerless: Deteksi Bidang Datar dan RANSAC</h2></summary>
<p><strong>Catatan:</strong> Menemukan permukaan fisik horizontal dan vertikal tanpa penanda visual buatan untuk penempatan objek AR.</p>
<details open><summary><h3>A. Konsep AR Markerless dan Pembentukan Awan Titik Fitur</h3></summary>
<p><em>Memanfaatkan tekstur alami ruangan sebagai titik acuan geometris sementara.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan bagaimana awan titik fitur (feature points) mendukung penempatan objek AR tanpa marker fidusial (Schmalstieg &amp; Höllerer, 2016).</p>
<h4>Poin bahasan</h4>
<p>Peran fitur sudut alami lantai, karpet, dan kayu meja; perbedaan antara awan titik jarang (sparse point cloud) dan mesh padat; kebutuhan tekstur permukaan dan pencahayaan cukup; ketiadaan ketergantungan pada stiker cetak.</p>
<h4>Definisi &amp; notasi</h4>
<p>AR Markerless adalah paradigma pelacakan dan registrasi objek virtual yang memanfaatkan fitur alami lingkungan nyata serta sensor gerak perangkat tanpa memerlukan penanda fidusial khusus (Schmalstieg &amp; Höllerer, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kepadatan fitur permukaan ρ_f = N_fitur / A_bidang; permukaan yang andal untuk pelacakan bidang biasanya memiliki ρ_f &ge; 25 fitur/m^2.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada meja kayu berpola serat berukuran 1,2 m × 0,6 m (luas 0,72 m^2), detektor menemukan 42 titik fitur sehingga kepadatannya 58,3 fitur/m^2 (sangat layak). Sebaliknya, meja kaca polos hanya menghasilkan 4 titik (5,6 fitur/m^2). Latihan: Hitung kepadatan fitur pada area lantai keramik seluas 4,5 m^2 jika terdeteksi 135 titik fitur.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas penanda fidusial cetak ArUco/AprilTag yang telah dirinci pada Bab 4.</p>
<h4>Keterkaitan</h4>
<p>Awan titik hasil SLAM pada Bab 8 dan 9 menjadi masukan utama algoritma segmentasi bidang RANSAC.</p>
<h4>Kesalahan umum</h4>
<p>Mencoba melakukan deteksi bidang instan pada lantai keramik putih mengilap atau dinding polos tanpa menyarankan gerakan sapuan ponsel.</p>
</details>
<details open><summary><h3>B. Persamaan Bidang 3D dan Deteksi Bidang Menggunakan RANSAC</h3></summary>
<p><em>Menemukan bidang dominan di antara awan titik 3D yang mengandung banyak noise dan objek pengganggu.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan algoritma RANSAC tiga titik untuk mengestimasi parameter bidang normal (a, b, c, d) secara kokoh (Szeliski, 2022).</p>
<h4>Poin bahasan</h4>
<p>Sampling acak 3 titik tak segaris per iterasi; perhitungan vektor normal melalui hasil kali silang; pengukuran jarak tegak lurus seluruh titik ke kandidat bidang; pemilihan model dengan jumlah inlier terbanyak.</p>
<h4>Definisi &amp; notasi</h4>
<p>RANSAC bidang adalah prosedur iteratif stokastik untuk menemukan persamaan bidang datar dominan dalam awan titik 3D yang tercemar outlier (Szeliski, 2022).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Persamaan bidang: a·x + b·y + c·z + d = 0 dengan ||(a, b, c)|| = 1; jarak titik p ke bidang adalah r = |a·x_p + b·y_p + c·z_p + d|.</p>
<h4>Contoh &amp; latihan</h4>
<p>Misalkan bidang lantai memiliki persamaan 0·x + 1·y + 0·z + 0 = 0 dan satu titik kursi berada di (0,5, 0,04, 1,2), maka jaraknya ke lantai adalah 0,04 m (4 cm). Jika ambang inlier 2,0 cm, titik tersebut ditolak sebagai outlier. Latihan: Hitung jarak tegak lurus titik (1,0, 0,015, -2,0) terhadap bidang 0·x + 1·y + 0·z - 0,005 = 0 dalam satuan milimeter.</p>
<h4>Batas Cakupan</h4>
<p>RANSAC tunggal hanya menghasilkan satu bidang dominan per eksekusi; beberapa bidang memerlukan ekstraksi iteratif berulang.</p>
<h4>Keterkaitan</h4>
<p>Menyediakan geometri bidang datar yang dikonsumsi mekanisme hit-testing dan raycasting pada Bab 12.</p>
<h4>Kesalahan umum</h4>
<p>Memilih ambang toleransi jarak bidang terlalu besar (misalnya 15 cm) sehingga kaki kursi dan bagian bawah meja ikut terserap menjadi lantai.</p>
</details>
<details open><summary><h3>C. Klasifikasi Bidang Horizontal, Vertikal, dan Orientasi Gravitasi</h3></summary>
<p><em>Membedakan lantai/meja dari dinding berdasarkan arah vektor normal relatif terhadap gravitasi.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengklasifikasikan orientasi bidang menggunakan sudut antara vektor normal bidang dan vektor atas dunia dari IMU (Google ARCore &amp; Apple ARKit Docs, 2024–2026).</p>
<h4>Poin bahasan</h4>
<p>Bidang horizontal menghadap ke atas (lantai, meja) atau ke bawah (langit-langit); bidang vertikal memiliki normal tegak lurus terhadap gravitasi (dinding); toleransi sudut kemiringan sekitar 10–15 derajat.</p>
<h4>Definisi &amp; notasi</h4>
<p>Klasifikasi orientasi bidang adalah pelabelan semantik geometri datar berdasarkan nilai dot product vektor normal bidang terhadap sumbu gravitasi global (Google ARCore &amp; Apple ARKit Docs, 2024–2026).</p>
<h4>Rumus &amp; prosedur</h4>
<p>cos(θ) = |n · g_hat|; bila θ &le; 15 derajat (cos θ &ge; 0,966) maka bidang horizontal, sedangkan bila 75 &le; θ &le; 105 derajat maka bidang vertikal.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah bidang hasil estimasi memiliki vektor normal n = (0,08, 0,99, 0,11) terhadap sumbu atas g_hat = (0, 1, 0), sehingga cos θ = 0,99 dan θ = 8,1 derajat; bidang diklasifikasikan sebagai horizontal. Latihan: Tentukan nilai |n · g_hat| dan klasifikasi bidang jika n = (0,98, 0,12, 0,16) terhadap g_hat = (0, 1, 0).</p>
<h4>Batas Cakupan</h4>
<p>Tidak mencakup deteksi objek 3D semantik non-bidang seperti kursi berlekuk atau tangga melingkar.</p>
<h4>Keterkaitan</h4>
<p>Menentukan aturan penempatan aset AR, misalnya karpet hanya menempel di horizontal-up sementara lukisan hanya di vertikal.</p>
<h4>Kesalahan umum</h4>
<p>Membiarkan aplikasi menempelkan model sofa 3D ke dinding vertikal karena tidak memfilter tipe orientasi bidang.</p>
</details>
<details open><summary><h3>D. Konveks Hull, Pembaruan Inkremental, dan Penggabungan Bidang</h3></summary>
<p><em>Mengubah himpunan titik inlier menjadi poligon bidang rapi dan menggabungkan potongan lantai yang sama.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memelihara batas poligon bidang datar agar terus membesar dan menyatu secara halus seiring gerakan pengguna (Google ARCore &amp; Apple ARKit Docs, 2024–2026).</p>
<h4>Poin bahasan</h4>
<p>Pembentukan poligon batas luar (convex hull atau concave hull) pada bidang lokal 2D; penggabungan dua bidang (plane merging) jika normal hampir sejajar dan jarak offset dekat; penghindaran tumpang tindih poligon.</p>
<h4>Definisi &amp; notasi</h4>
<p>Penggabungan bidang (plane merging) adalah proses menyatukan dua atau lebih bidang terpisah yang memiliki kesamaan normal dan ketinggian offset menjadi satu bidang induk (Google ARCore &amp; Apple ARKit Docs, 2024–2026).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Syarat penggabungan dua bidang horizontal: selisih ketinggian |d_1 - d_2| &le; 0,03 m dan selisih sudut normal Δθ &le; 5 derajat.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dua potongan lantai terdeteksi dengan ketinggian y = 0,00 m dan y = 0,02 m serta selisih normal 2,4 derajat; karena memenuhi batas 0,03 m dan 5 derajat, keduanya disatukan menjadi satu bidang seluas gabungan 6,4 m^2. Latihan: Tentukan apakah dua bidang dengan d_1 = 0,00 m, d_2 = 0,05 m, dan Δθ = 3,0 derajat boleh digabungkan berdasarkan ambang standar di atas.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas rekonstruksi geometri permukaan lengkung yang dibahas pada Bab 14.</p>
<h4>Keterkaitan</h4>
<p>Memastikan batas penempatan furnitur AR pada Bab 19 tidak terpotong di tengah ruangan akibat fragmentasi bidang.</p>
<h4>Kesalahan umum</h4>
<p>Merender seluruh poligon bidang mentah yang saling tumpang tindih dengan efek z-fighting sehingga tampilan lantai berkedip.</p>
</details>
<details open><summary><h3>E. Evaluasi Keandalan Bidang dan Umpan Balik Pemindaian (Coaching UI)</h3></summary>
<p><em>Memandu pengguna memindai ruangan secara efektif tanpa membuat mereka bingung pada layar kosong.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang indikator kesiapan pelacakan bidang dan panduan gerak kamera bagi pengguna pemula (Schmalstieg &amp; Höllerer, 2016).</p>
<h4>Poin bahasan</h4>
<p>Deteksi kondisi gagal (ruangan gelap, gerak terlalu cepat, fitur minim); animasi coaching overlay untuk menggeser ponsel melingkar; transisi halus dari status memindai ke bidang siap pakai; pencegahan penempatan sebelum skala stabil.</p>
<h4>Definisi &amp; notasi</h4>
<p>Coaching UI AR adalah elemen antarmuka panduan kontekstual yang memberi tahu pengguna gerakan fisik apa yang diperlukan agar sistem pelacakan bidang mencapai konvergensi (Schmalstieg &amp; Höllerer, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Indeks kesiapan permukaan sederhana: S_ready = 0,5 · min(1, A_plane / 0,5) + 0,5 · min(1, N_inlier / 40), dengan A_plane dalam m^2.</p>
<h4>Contoh &amp; latihan</h4>
<p>Bila bidang terdeteksi baru seluas 0,25 m^2 dengan 20 titik inlier, maka S_ready = 0,5(0,5) + 0,5(0,5) = 0,50 (status masih memindai, coaching UI aktif). Latihan: Hitung skor S_ready bila luas bidang sudah mencapai 0,80 m^2 dan jumlah titik inlier sebanyak 32.</p>
<h4>Batas Cakupan</h4>
<p>Tidak mengulas perancangan antarmuka WebXR pada peramban yang dibahas di Buku 35.</p>
<h4>Keterkaitan</h4>
<p>Menjembatani keandalan deteksi teknis (Bab 11.B–D) dengan kenyamanan pengalaman pengguna aplikasi AR nyata (Bab 19).</p>
<h4>Kesalahan umum</h4>
<p>Menampilkan tombol letakkan objek secara permanen meski belum ada satu pun bidang valid yang terdeteksi sehingga objek melayang acak.</p>
</details>
</details>

<details open><summary><h2>Bab 12: Hit-Testing, Raycasting, dan Sistem Anchor 3D</h2></summary>
<p><strong>Catatan:</strong> Mengubah sentuhan jari 2D pada layar ponsel menjadi koordinat dunia 3D dan menguncinya agar tidak hanyut.</p>
<details open><summary><h3>A. Proyeksi Balik Piksel ke Sinar Dunia (Raycasting)</h3></summary>
<p><em>Membentuk sinar tiga dimensi yang berangkat dari pusat optik kamera menembus titik sentuh pengguna.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung vektor arah sinar 3D ternormalisasi dari koordinat piksel sentuh layar (u, v) menggunakan invers matriks intrinsik K (Hartley &amp; Zisserman, 2004).</p>
<h4>Poin bahasan</h4>
<p>Konversi koordinat piksel layar ke koordinat kamera ternormalisasi; rotasi arah sinar ke sistem koordinat dunia memakai matriks R; normalisasi vektor arah sinar; antisipasi perbedaan rasio aspek layar dan resolusi kamera.</p>
<h4>Definisi &amp; notasi</h4>
<p>Raycasting adalah proses membentuk sinar parametrik r(t) = o + t·d yang bermula di pusat kamera o dan menembus piksel layar terpilih menuju ruang 3D (Hartley &amp; Zisserman, 2004).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Arah sinar lokal kamera: d_cam = normalize(K^-1 · [u, v, 1]^T); arah sinar dunia: d_world = R · d_cam.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada kamera dengan f_x = f_y = 800 piksel dan titik utama (c_x, c_y) = (640, 360), sentuhan di (800, 360) menghasilkan koordinat lokal (0,20, 0,00, 1,00) yang setelah dinormalisasi menjadi vektor (0,196, 0,000, 0,981). Latihan: Hitung vektor arah sinar lokal ternormalisasi untuk sentuhan pada piksel (640, 520) dengan parameter K yang sama.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas deteksi tumbukan poligon kompleks untuk fisika permainan 3D penuh.</p>
<h4>Keterkaitan</h4>
<p>Menjadi langkah pertama sebelum mencari perpotongan sinar terhadap bidang lantai pada subbab B.</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan perbedaan orientasi potret versus lanskap ponsel sehingga sinar raycast melenceng 90 derajat dari jari pengguna.</p>
</details>
<details open><summary><h3>B. Perpotongan Sinar-Bidang (Hit-Testing) pada Geometri Datar</h3></summary>
<p><em>Menghitung titik tepat ketika sinar sentuhan menembus permukaan lantai atau dinding hasil deteksi.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menurunkan dan menerapkan rumus perpotongan parametrik antara sinar raycast dan bidang datar tak terhingga maupun terbatas poligon (Schmalstieg &amp; Höllerer, 2016).</p>
<h4>Poin bahasan</h4>
<p>Uji sejajar sinar terhadap bidang (|d · n| mendekati nol); syarat perpotongan di depan kamera (t &gt; 0); pengujian apakah titik potong jatuh di dalam poligon batas bidang; urutan prioritas jika beberapa bidang tertembus.</p>
<h4>Definisi &amp; notasi</h4>
<p>Hit-testing AR adalah kueri geometris yang mengembalikan pose 3D titik potong pertama antara sinar sentuhan pengguna dan representasi lingkungan nyata (Schmalstieg &amp; Höllerer, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Parameter jarak sinar t = -((n · o + d) / (n · d_ray)); titik potong 3D adalah p_hit = o + t · d_ray untuk t &gt; 0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Kamera berada di ketinggian o = (0, 1,50, 0) m di atas lantai y = 0 (n = (0, 1, 0), d = 0) dengan arah sinar miring d_ray = (0, -0,6, 0,8); maka t = -1,50 / (-0,6) = 2,50 m dan titik potong berada di (0, 0, 2,00) m. Latihan: Hitung jarak parametrik t dan koordinat titik potong lantai y = 0 bila kamera di (0, 1,20, 0) m dan arah sinar (0, -0,8, 0,6).</p>
<h4>Batas Cakupan</h4>
<p>Hit-testing berbasis bidang datar kurang presisi pada benda melengkung seperti bantal atau pot bulat dibanding hit-testing berbasis mesh.</p>
<h4>Keterkaitan</h4>
<p>Menghasilkan pose penempatan awal yang kemudian dikunci menggunakan objek Anchor pada subbab C.</p>
<h4>Kesalahan umum</h4>
<p>Menerima nilai t negatif (perpotongan di belakang kamera) sehingga objek muncul terbalik atau sangat jauh di balik pengguna.</p>
</details>
<details open><summary><h3>C. Sistem Anchor 3D dan Koreksi Pose Lokal Otomatis</h3></summary>
<p><em>Mengunci posisi objek AR terhadap pemahaman dunia SLAM agar objek tetap menempel saat peta terus disempurnakan.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan penyimpanan koordinat transformasi statis dari penggunaan Anchor terkelola pada mesin AR (Google ARCore &amp; Apple ARKit Docs, 2024–2026).</p>
<h4>Poin bahasan</h4>
<p>Perubahan sistem koordinat peta saat loop closure terjadi; Anchor memperbarui matriks transformasinya otomatis mengikuti optimasi back-end; perbedaan Anchor titik, Anchor bidang, dan Anchor gambar; batas jumlah Anchor aktif demi performa.</p>
<h4>Definisi &amp; notasi</h4>
<p>Anchor 3D adalah referensi pose spasial dinamis yang dipelihara oleh sistem pelacakan agar objek virtual tetap terdaftar pada titik fisik yang sama meskipun peta dunia dikoreksi ulang (Google ARCore &amp; Apple ARKit Docs, 2024–2026).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika koreksi peta global sebesar ΔT diterapkan pada wilayah suatu anchor, pose dunia terbarunya adalah T_anchor,baru = ΔT · T_anchor,lama, menjaga posisi relatif terhadap permukaan fisik tetap konstan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Setelah pengguna berjalan memutar sejauh 12 m dan terjadi koreksi peta sebesar +4 cm pada sumbu X, sebuah kursi yang diikat ke Anchor ikut bergeser +4 cm bersama lantai nyatanya sehingga kaki kursi tidak terbenam ke karpet. Latihan: Jika sebuah lukisan virtual diikat pada dinding tanpa Anchor lalu peta dinding bergeser -6 cm pada sumbu Z akibat loop closure, berapa selisih jarak melayang lukisan terhadap dinding nyata?</p>
<h4>Batas Cakupan</h4>
<p>Tidak mencakup Cloud Anchor lintas perangkat yang akan dibahas secara khusus pada Bab 16.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan stabilitas SLAM (Bab 10) langsung ke konsistensi tata letak antarmuka AR (Bab 19).</p>
<h4>Kesalahan umum</h4>
<p>Membuat ratusan Anchor baru setiap bingkai selama pengguna menggeser jari (drag) alih-alih memperbarui satu pose preview dan membuat Anchor saat jari dilepas.</p>
</details>
<details open><summary><h3>D. Instant Placement dan Transisi ke Anchor Terkunci</h3></summary>
<p><em>Memungkinkan pengguna segera meletakkan objek virtual pada detik pertama sebelum deteksi bidang selesai penuh.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang alur penempatan instan berbasis perkiraan jarak lalu melakukan transisi halus ke bidang nyata setelah konvergen (Google ARCore &amp; Apple ARKit Docs, 2024–2026).</p>
<h4>Poin bahasan</h4>
<p>Menempatkan objek dengan jarak asumsi awal (misalnya 2,0 m); interpolasi posisi vertikal (lerping) saat bidang lantai ditemukan; menjaga kontinuitas visual tanpa loncatan tajam; status pelacakan jarak estimasi versus akurat.</p>
<h4>Definisi &amp; notasi</h4>
<p>Instant Placement adalah fitur penempatan sementara yang langsung membuat Anchor pada estimasi jarak kasar sebelum deteksi bidang datar mencapai konvergensi penuh (Google ARCore &amp; Apple ARKit Docs, 2024–2026).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Interpolasi halus per bingkai: p_render = (1 - α) · p_sebelumnya + α · p_target dengan faktor α di rentang 0,10–0,25.</p>
<h4>Contoh &amp; latihan</h4>
<p>Bila estimasi awal menempatkan lampu pada jarak 2,00 m dan bidang nyata ditemukan pada 2,20 m (selisih 20 cm), dengan α = 0,20 per bingkai pada langkah pertama posisi berpindah sebesar 0,20 × 20 = 4 cm menuju target. Latihan: Hitung sisa jarak ke target setelah dua langkah pembaruan berurutan dengan α = 0,25 jika selisih awal sebesar 40 cm.</p>
<h4>Batas Cakupan</h4>
<p>Hanya berguna sebagai jembatan pengalaman pengguna singkat selama fase awal pemindaian ruangan.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi Coaching UI pada Bab 11.E agar pengguna tidak merasa tertahan menunggu deteksi lantai.</p>
<h4>Kesalahan umum</h4>
<p>Membiarkan objek bergerak melompat seketika 50 cm saat status pelacakan berubah dari estimasi ke bidang akurat.</p>
</details>
<details open><summary><h3>E. Manipulasi Spasial Interaktif: Translasi, Rotasi, dan Penskalaan</h3></summary>
<p><em>Aturan gestur layar sentuh yang alami agar pengguna mudah menggeser, memutar, dan mengubah ukuran objek AR.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan gestur satu jari dan dua jari yang menjaga objek tetap terkunci pada bidang fisik pendukungnya (Schmalstieg &amp; Höllerer, 2016).</p>
<h4>Poin bahasan</h4>
<p>Geser satu jari menggunakan raycast kontinu ke bidang induk; putar dua jari memutar sekitar sumbu normal bidang; cubit dua jari membatasi skala pada rentang aman (misalnya 0,5x–2,0x); opsi mengunci skala 1:1 untuk pratinjau furnitur nyata.</p>
<h4>Definisi &amp; notasi</h4>
<p>Manipulasi spasial AR adalah pemetaan gestur layar 2D menjadi transformasi geometris 3D yang dibatasi kendala fisik permukaan (Schmalstieg &amp; Höllerer, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Skala baru s_baru = clamp(s_awal · (d_pinch,kini / d_pinch,awal), s_min, s_max).</p>
<h4>Contoh &amp; latihan</h4>
<p>Saat jarak awal dua jari di layar sebesar 120 piksel lalu melebar menjadi 180 piksel pada objek berskala 1,0 dengan batas [0,5; 1,4], skala mentah 1,50 dipangkas menjadi 1,40. Latihan: Hitung skala akhir jika jarak dua jari berubah dari 200 piksel menjadi 110 piksel pada objek berskala awal 1,0 dengan batas bawah 0,60.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas interaksi tangan bebas tanpa layar seperti hand-tracking di perangkat headset VR (Buku 33).</p>
<h4>Keterkaitan</h4>
<p>Menjadi komponen UX penting pada skenario aplikasi pratinjau furnitur dan tata ruang di Bab 19.</p>
<h4>Kesalahan umum</h4>
<p>Membiarkan fitur penskalaan bebas aktif pada aplikasi belanja furnitur sehingga pengguna salah mengira ukuran sofa sebenarnya muat di ruang tamu.</p>
</details>
</details>

<details open><summary><h2>Bab 13: Estimasi Kedalaman Monokular dan Sensor LiDAR</h2></summary>
<p><strong>Catatan:</strong> Mengukur jarak tiap piksel pemandangan untuk memahami geometri 3D padat di depan kamera ponsel.</p>
<details open><summary><h3>A. Peta Kedalaman (Depth Map) dan Pengodean Nilai Jarak</h3></summary>
<p><em>Representasi gambar skala keabuan atau float di mana nilai setiap piksel menyimpan jarak fisik ke kamera.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memahami format representasi depth map, resolusi tipikal, dan konversi nilai biner 16-bit menjadi jarak dalam meter (Valentin et al., 2018).</p>
<h4>Poin bahasan</h4>
<p>Resolusi depth map ponsel lebih kecil daripada RGB (misalnya 160 × 120 hingga 640 × 360) demi efisiensi; pengodean uint16 milimeter versus float32 meter; perbedaan jarak z (kedalaman bidang optik) dan jarak Euclidean sinar.</p>
<h4>Definisi &amp; notasi</h4>
<p>Depth map adalah citra matriks dua dimensi di mana setiap elemen piksel menyimpan estimasi jarak dari bidang kamera ke titik permukaan fisik yang terproyeksi pada piksel tersebut (Valentin et al., 2018).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk format uint16 milimeter (DEPTH16): Z_meter = nilai_uint16 / 1.000; contohnya nilai 2.450 berarti jarak permukaan 2,45 m.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada peta kedalaman 160 × 120 piksel berformat uint16 (2 byte per piksel), ukuran memori satu bingkai adalah 160 × 120 × 2 = 38.400 byte (38,4 KB). Latihan: Hitung ukuran memori dalam byte untuk satu bingkai depth map beresolusi 320 × 240 piksel yang disimpan dalam format float32 (4 byte per piksel).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas rekonstruksi kamera stereo industri dengan kalibrasi rig ganda tetap.</p>
<h4>Keterkaitan</h4>
<p>Menyediakan masukan langsung bagi algoritma oklusi nyata-virtual pada Bab 14.</p>
<h4>Kesalahan umum</h4>
<p>Membaca buffer uint16 depth map seolah-olah citra RGB 8-bit sehingga jarak di atas 255 mm terpotong dan menghasilkan artefak.</p>
</details>
<details open><summary><h3>B. Depth from Motion pada Kamera Tunggal Ponsel</h3></summary>
<p><em>Memperkirakan kedalaman padat menggunakan pergerakan kamera pengguna tanpa memerlukan sensor keras tambahan.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menguraikan prinsip estimasi kedalaman dari gerak (depth from motion) dan ketergantungannya pada translasi kamera (Valentin et al., 2018).</p>
<h4>Poin bahasan</h4>
<p>Membangun pasangan bingkai multi-view dari lintasan VIO terkini; mencocokkan koridor intensitas sepanjang garis epipolar; penghalusan spasial-temporal (bilateral filtering) menjaga ketajaman tepi objek; efektif pada rentang 0,5 m hingga 5,0 m.</p>
<h4>Definisi &amp; notasi</h4>
<p>Depth from Motion adalah teknik estimasi peta kedalaman padat dari kamera monokular dengan memadukan paralaks antar-bingkai berurutan hasil gerakan pengguna bersama informasi pose SLAM (Valentin et al., 2018).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hubungan disparitas d terhadap kedalaman Z pada baseline B dan panjang fokus f: Z = (f · B) / d.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dengan panjang fokus f = 700 piksel dan translasi ponsel B = 0,10 m, sebuah objek dengan disparitas d = 35 piksel berada pada kedalaman Z = (700 × 0,10) / 35 = 2,00 m. Latihan: Hitung kedalaman Z bila disparitas yang terukur sebesar 28 piksel sementara f = 700 piksel dan B = 0,12 m.</p>
<h4>Batas Cakupan</h4>
<p>Tidak akurat pada benda yang bergerak cepat atau permukaan transparan seperti kaca dan air.</p>
<h4>Keterkaitan</h4>
<p>Menjadi fondasi algoritma ARCore Depth API pada perangkat Android tanpa sensor LiDAR (Bab 16).</p>
<h4>Kesalahan umum</h4>
<p>Mengharapkan estimasi depth from motion segera akurat saat pengguna menahan ponsel diam total di satu titik.</p>
</details>
<details open><summary><h3>C. Prinsip Kerja Sensor ToF dan Pemindai LiDAR Ponsel</h3></summary>
<p><em>Pengukuran jarak langsung dengan waktu tempuh pulsa cahaya inframerah yang tetap akurat meski ruangan gelap.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung jarak fisik berdasarkan waktu tempuh cahaya (Time-of-Flight) serta mengevaluasi kelebihan LiDAR ponsel (Google ARCore &amp; Apple ARKit Docs, 2024–2026).</p>
<h4>Poin bahasan</h4>
<p>Pengiriman pulsa cahaya inframerah dekat (sekitar 940 nm); perhitungan waktu pulang-pergi foton menuju detektor SPAD; bekerja seketika tanpa perlu menggerakkan kamera; jangkauan efektif ponsel umumnya hingga sekitar 5 m.</p>
<h4>Definisi &amp; notasi</h4>
<p>Sensor LiDAR ponsel adalah perangkat Time-of-Flight aktif yang memancarkan pulsa cahaya inframerah dan mengukur waktu pantulannya untuk memperoleh peta kedalaman metrik secara instan (Google ARCore &amp; Apple ARKit Docs, 2024–2026).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jarak objek: Z = (c · Δt) / 2, dengan kecepatan cahaya c ≈ 3 × 10^8 m/s (0,3 m per nanodetik).</p>
<h4>Contoh &amp; latihan</h4>
<p>Apabila pulsa cahaya inframerah kembali ke detektor setelah selang waktu pulang-pergi Δt = 20 nanodetik, jarak objek ke ponsel adalah Z = (0,3 × 20) / 2 = 3,00 m. Latihan: Hitung selang waktu pulang-pergi Δt dalam nanodetik untuk objek yang berjarak 4,50 m dari sensor LiDAR ponsel.</p>
<h4>Batas Cakupan</h4>
<p>Terpengaruh oleh radiasi inframerah matahari kuat di luar ruangan dan pantulan cermin/kaca bening.</p>
<h4>Keterkaitan</h4>
<p>Mempercepat secara drastis rekonstruksi mesh ARKit (Bab 17) dibanding metode monokular murni.</p>
<h4>Kesalahan umum</h4>
<p>Mengandalkan sensor LiDAR ponsel untuk mengukur jarak jauh puluhan meter di luar ruangan saat siang hari terik.</p>
</details>
<details open><summary><h3>D. Peta Keyakinan Kedalaman (Depth Confidence Map) dan Penyaringan</h3></summary>
<p><em>Mengetahui piksel mana yang jaraknya tepercaya dan piksel mana yang harus diabaikan karena derau.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memanfaatkan buffer keyakinan kedalaman (confidence map) untuk menyaring artefak permukaan mengilap atau minim tekstur (Google ARCore &amp; Apple ARKit Docs, 2024–2026).</p>
<h4>Poin bahasan</h4>
<p>Nilai keyakinan umumnya dikodekan 0–255 (ARCore) atau tingkat rendah/sedang/tinggi (ARKit); penyaringan bilateral menjaga batas tepi tajam sambil menghaluskan noise dalam satu permukaan; menolak piksel berkeyakinan rendah.</p>
<h4>Definisi &amp; notasi</h4>
<p>Confidence map adalah citra pendamping depth map yang menunjukkan tingkat kepastian statistik setiap pengukuran kedalaman piksel terhadap potensi derau atau kesalahan pencocokan (Google ARCore &amp; Apple ARKit Docs, 2024–2026).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Normalisasi keyakinan 8-bit: c_norm = c_byte / 255; piksel sering kali diterima untuk oklusi jika c_norm &ge; 0,50.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika ambang keyakinan ditetapkan 0,50, piksel dengan nilai biner 180 (c_norm = 0,71) diterima, sedangkan piksel kaca jendela bernilai 60 (c_norm = 0,24) dibuang dari uji tabrakan oklusi. Latihan: Hitung nilai c_norm untuk piksel berkeyakinan 102 dan tentukan apakah lolos jika ambang batasnya adalah 0,45.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas jaringan saraf dalam penyempurnaan depth map (depth completion networks) berskala server.</p>
<h4>Keterkaitan</h4>
<p>Mengurangi efek tepi berkedip (flickering) saat menerapkan oklusi objek virtual di Bab 14.</p>
<h4>Kesalahan umum</h4>
<p>Memperlakukan semua piksel depth map sebagai sama akurat tanpa memeriksa peta keyakinan sehingga lubang atau kabut muncul di depan objek AR.</p>
</details>
<details open><summary><h3>E. Fusi Depth dari Gerak, LiDAR, dan Data Geospasial</h3></summary>
<p><em>Perbandingan arsitektural pemilihan sumber kedalaman sesuai kemampuan perangkat keras pengguna.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memilih strategi pengadaan kedalaman yang tepat antara monokular pasif, LiDAR aktif, dan kedalaman geospasial luar ruang (Valentin et al., 2018).</p>
<h4>Poin bahasan</h4>
<p>Deteksi ketersediaan sensor saat aplikasi berjalan (graceful fallback); keunggulan akurasi LiDAR dalam ruangan gelap; peran depth from motion pada mayoritas ponsel Android; akurasi rentang jarak jauh.</p>
<h4>Definisi &amp; notasi</h4>
<p>Fusi kedalaman multi-sumber adalah pendekatan adaptif yang memadukan atau memilih data kedalaman terbaik sesuai perangkat keras dan jarak adegan (Valentin et al., 2018).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pemilihan berbobot variansi terbalik: Z_fusi = (w_1 · Z_1 + w_2 · Z_2) / (w_1 + w_2), dengan w_i = 1 / σ_i^2.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika pengukuran monokular memiliki simpangan baku σ_1 = 0,20 m (w_1 = 25) dan LiDAR memiliki σ_2 = 0,05 m (w_2 = 400) untuk Z_1 = 2,20 m dan Z_2 = 2,00 m, maka Z_fusi = (55 + 800) / 425 = 2,01 m. Latihan: Hitung Z_fusi jika Z_1 = 3,10 m (w_1 = 10) dan Z_2 = 3,00 m (w_2 = 90).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas integrasi data GIS 3D Tiles kota untuk skala kilometer secara rinci.</p>
<h4>Keterkaitan</h4>
<p>Menjadi dasar arsitektur kompatibilitas lintas perangkat pada ARCore Depth API (Bab 16) dan ARKit (Bab 17).</p>
<h4>Kesalahan umum</h4>
<p>Memaksa aplikasi hanya berjalan pada ponsel bersensor LiDAR tanpa menyediakan jalur mundur monokular bagi pengguna ponsel standar.</p>
</details>
</details>

<details open><summary><h2>Bab 14: Oklusi Nyata-Virtual dan Rekonstruksi Mesh</h2></summary>
<p><strong>Catatan:</strong> Membuat objek virtual benar-benar bersembunyi di balik meja, tiang, atau tubuh manusia agar ilusi AR terasa meyakinkan.</p>
<details open><summary><h3>A. Uji Kedalaman Piksel (Z-Buffer Occlusion) Nyata terhadap Virtual</h3></summary>
<p><em>Membandingkan jarak tiap piksel objek virtual terhadap jarak fisik ruangan pada depth map.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan uji oklusi per-piksel menggunakan shader GPU sehingga objek virtual yang lebih jauh tertutup oleh objek nyata (Valentin et al., 2018).</p>
<h4>Poin bahasan</h4>
<p>Pengambilan sampel depth map ruangan Z_real di koordinat UV layar; perbandingan terhadap kedalaman fragment objek virtual Z_virtual; pembuangan piksel (discard) atau penulisan alpha transparan saat Z_virtual &gt; Z_real; kompensasi offset bias kecil.</p>
<h4>Definisi &amp; notasi</h4>
<p>Oklusi AR adalah teknik penyembunyian bagian piksel objek virtual yang secara fisik berada di belakang permukaan benda nyata dari sudut pandang kamera (Valentin et al., 2018).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Aturan oklusi biner dengan toleransi ε: jika Z_virtual &gt; Z_real + ε maka piksel disembunyikan; sebaliknya piksel virtual dirender di atas citra kamera.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada suatu piksel, kaki meja nyata berjarak Z_real = 1,80 m dengan bias ε = 0,03 m; bila piksel karakter virtual berada pada Z_virtual = 2,10 m (&gt; 1,83 m), maka piksel karakter disembunyikan di balik kaki meja. Latihan: Tentukan apakah piksel virtual ditampilkan atau disembunyikan jika Z_real = 2,40 m, Z_virtual = 2,42 m, dan bias ε = 0,03 m.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas oklusi berbasis segmentasi rangka tubuh manusia (people occlusion) tingkat lanjut.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan langsung buffer peta kedalaman hasil Bab 13.</p>
<h4>Kesalahan umum</h4>
<p>Menetapkan bias ε = 0 sehingga terjadi z-fighting berkedip parah tepat pada bagian bawah objek virtual yang menempel di lantai.</p>
</details>
<details open><summary><h3>B. Penghalusan Tepi Oklusi (Soft Occlusion) dengan Sigmoid Alpha</h3></summary>
<p><em>Menghindari potongan tepi bergerigi kasar antara objek virtual dan benda nyata beresolusi depth map rendah.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan transisi alpha lembut di sekitar batas selisih kedalaman guna mengurangi efek halo dan tepi kotak-kotak (Valentin et al., 2018).</p>
<h4>Poin bahasan</h4>
<p>Kelemahan potongan keras (hard cutoff) pada depth map 160 × 120; fungsi smoothstep atau ramp linear berbasis selisih kedalaman ΔZ = Z_real - Z_virtual; penggunaan lebar pita transisi w sekitar 5–15 cm.</p>
<h4>Definisi &amp; notasi</h4>
<p>Soft occlusion adalah teknik pencampuran alpha bertahap di sekitar perbatasan kedalaman nyata-virtual agar siluet oklusi tampak halus dan alami (Valentin et al., 2018).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ramp linear tersaturasi: α = clamp((Z_real - Z_virtual + w) / (2 · w), 0, 1).</p>
<h4>Contoh &amp; latihan</h4>
<p>Dengan lebar transisi w = 0,05 m dan Z_real = 2,00 m, saat piksel virtual berada di Z_virtual = 2,02 m, maka nilai α = clamp((2,00 - 2,02 + 0,05) / 0,10, 0, 1) = 0,30 (tampak 30% transparan halus). Latihan: Hitung nilai α soft occlusion jika Z_real = 1,50 m, Z_virtual = 1,48 m, dan w = 0,04 m.</p>
<h4>Batas Cakupan</h4>
<p>Terlalu lebarnya nilai w membuat objek virtual tampak seperti hantu semi-transparan menembus tembok.</p>
<h4>Keterkaitan</h4>
<p>Meningkatkan kualitas visual oklusi biner pada subbab A saat ditampilkan di layar resolusi tinggi.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan pemotongan keras tanpa interpolasi bilinear pada depth map sehingga tepi lengan atau meja tampak bergerigi tangga.</p>
</details>
<details open><summary><h3>C. Rekonstruksi Mesh Padat (Dense Meshing) dan Struktur Voxel</h3></summary>
<p><em>Menggabungkan banyak pengamatan kedalaman menjadi jaring segitiga tiga dimensi yang merepresentasikan bentuk ruangan.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan cara sistem AR membangun dan memperbarui mesh permukaan menggunakan volume voxel dan TSDF (Google ARCore &amp; Apple ARKit Docs, 2024–2026).</p>
<h4>Poin bahasan</h4>
<p>Representasi grid voxel berjarak tetap (misalnya 3–5 cm); Truncated Signed Distance Function (TSDF) menyimpan jarak bertanda ke permukaan; ekstraksi segitiga melalui algoritma Marching Cubes; klasifikasi wajah segitiga menjadi lantai, dinding, atau meja.</p>
<h4>Definisi &amp; notasi</h4>
<p>Rekonstruksi mesh AR adalah proses mengintegrasikan urutan peta kedalaman ke dalam struktur jaring segitiga kontinu untuk oklusi, pantulan cahaya, dan simulasi fisika tumbukan (Google ARCore &amp; Apple ARKit Docs, 2024–2026).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jumlah voxel dalam kubus ruangan berukuran sisi L dengan ukuran sel v: N_voxel = (L / v)^3; pada L = 4 m dan v = 0,1 m terdapat 40^3 = 64.000 sel.</p>
<h4>Contoh &amp; latihan</h4>
<p>Memperkecil ukuran voxel dari 0,10 m menjadi 0,05 m (dua kali lebih detail) meningkatkan kebutuhan jumlah sel sebesar 2^3 = 8 kali lipat (dari 64.000 menjadi 512.000 sel dalam volume 4 m × 4 m × 4 m). Latihan: Hitung jumlah voxel pada ruangan 3 m × 3 m × 3 m apabila ukuran sisi setiap voxel adalah 0,10 m.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas pemodelan fotogrametri offline resolusi sub-milimeter untuk arsip cagar budaya.</p>
<h4>Keterkaitan</h4>
<p>Menjadi tulang punggung fitur Scene Reconstruction pada ARKit (Bab 17).</p>
<h4>Kesalahan umum</h4>
<p>Menetapkan ukuran voxel terlalu kecil secara global sehingga memori RAM ponsel cepat habis dan laju bingkai anjlok.</p>
</details>
<details open><summary><h3>D. Fisika Tumbukan dan Interaksi Objek Virtual dengan Mesh Nyata</h3></summary>
<p><em>Membuat bola virtual dapat memantul dari dinding nyata dan jatuh tepat di atas permukaan sofa.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memanfaatkan mesh hasil rekonstruksi sebagai collider tak terlihat untuk simulasi fisika benda kaku (Schmalstieg &amp; Höllerer, 2016).</p>
<h4>Poin bahasan</h4>
<p>Pemisahan mesh visual (tidak digambar, hanya menulis depth) dan mesh fisika (collider); optimasi pembaruan collider secara asinkron per potongan (chunk); pengaturan koefisien restitusi pantulan; pencegahan objek jatuh menembus lantai.</p>
<h4>Definisi &amp; notasi</h4>
<p>Physics collider AR adalah representasi geometri tak terlihat dari dunia nyata yang memungkinkan simulasi gravitasi, tumbukan, dan gesekan bekerja alami bersama objek virtual (Schmalstieg &amp; Höllerer, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kecepatan pantul vertikal setelah tumbukan elastis sebagian: v_pantul = -e · v_datang, dengan koefisien restitusi e antara 0 dan 1.</p>
<h4>Contoh &amp; latihan</h4>
<p>Bola virtual yang menumbuk lantai kayu nyata dengan kecepatan -4,0 m/s dan koefisien restitusi e = 0,75 akan memantul ke atas dengan kecepatan +3,0 m/s. Latihan: Hitung kecepatan pantul bola virtual jika menumbuk karpet berkoefisien restitusi 0,40 pada kecepatan datang -5,0 m/s.</p>
<h4>Batas Cakupan</h4>
<p>Tidak mengulas simulasi kain atau fluida waktu-nyata pada perangkat genggam.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi sistem oklusi (subbab A) agar objek virtual tidak hanya terlihat berada di belakang sofa, tetapi juga dapat mendarat di atasnya.</p>
<h4>Kesalahan umum</h4>
<p>Membangun ulang collider mesh seluruh ruangan setiap kali ada satu bingkai baru sehingga mesin fisika mengalami stutter parah.</p>
</details>
<details open><summary><h3>E. Occlusion Material (Depth Mask) dan Optimasi Performa GPU</h3></summary>
<p><em>Trik shader ringan untuk menulis kedalaman mesh ruangan ke depth buffer tanpa mengganggu gambar kamera asli.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan material penulisan depth saja (colorMask 0, depthWrite on) serta memangkas segitiga redundan di GPU ponsel (Schmalstieg &amp; Höllerer, 2016).</p>
<h4>Poin bahasan</h4>
<p>Mematikan penulisan warna RGB pada shader mesh ruangan; merender mesh oklusi sebelum seluruh objek virtual utama (render queue lebih awal); teknik frustum culling untuk membuang potongan mesh di luar pandangan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Depth mask shader adalah material tak berwarna yang hanya mengisi nilai z-buffer guna menyembunyikan piksel objek virtual yang terletak di belakang geometri nyata (Schmalstieg &amp; Höllerer, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Penghematan fill-rate piksel saat membuang bagian teroklusi: pengurangan pekerjaan fragment shader ≈ rasio piksel tertutup terhadap total luas layar proyeksi objek.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah objek virtual menempati 40.000 piksel di layar, dan 60% bagiannya tertutup oleh sofa berkat early-Z occlusion mask; GPU dapat menghindari perhitungan bayangan kompleks pada 24.000 piksel tersembunyi. Latihan: Hitung jumlah piksel virtual yang tidak perlu dishade apabila objek menempati 25.000 piksel dan 32% bagiannya teroklusi meja nyata.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas ray tracing perangkat keras tingkat desktop maupun path tracing sinematik.</p>
<h4>Keterkaitan</h4>
<p>Menjaga konsumsi daya dan suhu ponsel tetap stabil saat digabung dengan efek pencahayaan di Bab 15.</p>
<h4>Kesalahan umum</h4>
<p>Menempatkan urutan render mesh oklusi setelah objek virtual transparan sehingga mekanisme early-Z tidak bekerja.</p>
</details>
</details>

<details open><summary><h2>Bab 15: Estimasi Pencahayaan, Bayangan, dan Koherensi Visual</h2></summary>
<p><strong>Catatan:</strong> Menyelaraskan terang, warna, bayangan, dan pantulan agar objek virtual tampak menyatu secara fisik dengan ruangan.</p>
<details open><summary><h3>A. Estimasi Intensitas Ambien dan Suhu Warna (White Balance)</h3></summary>
<p><em>Mencegah objek virtual terlihat bersinar terang seperti stiker di tengah kamar yang redup atau kekuningan.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengadaptasi intensitas cahaya ambien serta koreksi warna lampu ruangan berdasarkan keluaran API estimasi pencahayaan AR (Schmalstieg &amp; Höllerer, 2016).</p>
<h4>Poin bahasan</h4>
<p>Pengukuran kecerahan rata-rata bingkai kamera (lumen atau faktor intensitas piksel); suhu warna dalam Kelvin (lampu hangat 2.700–3.200 K, cahaya siang 5.500–6.500 K); perkalian warna koreksi pada shader objek virtual.</p>
<h4>Definisi &amp; notasi</h4>
<p>Estimasi pencahayaan ambien adalah proses memperkirakan intensitas dan komposisi warna cahaya lingkungan dari citra kamera ponsel untuk mencocokkan pencahayaan objek AR (Schmalstieg &amp; Höllerer, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Warna permukaan virtual terkoreksi: C_out = C_albedo · I_ambient · K_tint, dengan seluruh nilai kanal RGB berada pada rentang [0, 1] linear.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah kotak putih (albedo 0,90) di bawah lampu kamar redup berintensitas 0,50 dan rona hangat (1,00; 0,88; 0,72) menghasilkan pantulan warna linear (0,45; 0,40; 0,32) sehingga tampak menyatu alami. Latihan: Hitung nilai kanal merah (R) terkoreksi jika albedo R = 0,80, intensitas ambien = 0,60, dan rona warna R = 0,95.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas pemodelan pencahayaan global multi-pantulan (radiosity) waktu-nyata.</p>
<h4>Keterkaitan</h4>
<p>Menjadi lapisan penyempurnaan visual pertama sebelum menambahkan cahaya arah dan bayangan di subbab B–D.</p>
<h4>Kesalahan umum</h4>
<p>Menerapkan nilai kecerahan sRGB langsung tanpa konversi ke ruang warna linear sehingga objek tampak terlalu pudar atau terlalu gelap.</p>
</details>
<details open><summary><h3>B. Directional Light Estimation dan Spherical Harmonics</h3></summary>
<p><em>Menangkap arah datangnya sumber cahaya utama seperti jendela atau lampu gantung beserta gradasi ambiennya.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menggunakan vektor arah lampu utama dan koefisien Spherical Harmonics (SH) untuk merender sisi terang-gelap objek 3D (Google ARCore &amp; Apple ARKit Docs, 2024–2026).</p>
<h4>Poin bahasan</h4>
<p>Penggunaan 9 koefisien SH (orde 2) untuk merangkum pencahayaan difus 360 derajat secara ringan; ekstraksi satu arah cahaya utama (main directional light) untuk bayangan tajam; pembaruan lambat agar pencahayaan tidak berkedip.</p>
<h4>Definisi &amp; notasi</h4>
<p>Spherical Harmonics adalah basis fungsi ortogonal pada permukaan bola yang memadatkan informasi distribusi pencahayaan lingkungan menjadi sedikit koefisien numerik (Google ARCore &amp; Apple ARKit Docs, 2024–2026).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hukum difus Lambertian untuk arah lampu utama L dan normal permukaan n: I_difus = max(0, n · L) · I_light.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada bidang meja menghadap atas n = (0, 1, 0) yang disinari cahaya matahari miring L = (0,6, 0,8, 0) dengan intensitas 1,2, kontribusi cahaya difusnya sebesar max(0, 0,8) × 1,2 = 0,96. Latihan: Hitung intensitas difus I_difus apabila normal permukaan n = (0, 1, 0), arah cahaya L = (0,8, 0,6, 0), dan I_light = 1,5.</p>
<h4>Batas Cakupan</h4>
<p>SH orde 2 hanya akurat untuk cahaya difus lembut dan tidak menggantikan peta pantulan cermin tajam.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi estimasi pantulan lingkungan cubemap pada subbab C.</p>
<h4>Kesalahan umum</h4>
<p>Memperbarui arah cahaya utama tanpa smoothing temporal sehingga bayangan objek bergetar saat kamera bergerak sedikit.</p>
</details>
<details open><summary><h3>C. Environmental HDR dan Environment Probes (Cubemap)</h3></summary>
<p><em>Menghasilkan pantulan permukaan logam dan kaca virtual yang benar-benar mencerminkan seisi ruangan.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan environment probe atau cubemap HDR untuk material PBR (Physically Based Rendering) mengilap (Google ARCore &amp; Apple ARKit Docs, 2024–2026).</p>
<h4>Poin bahasan</h4>
<p>Pembuatan tekstur cubemap 6 sisi dari pengamatan kamera dan prediksi konteks ruangan; pemetaan kekasaran material (roughness) ke tingkat mipmap pantulan; integrasi dengan shader metallic-roughness PBR.</p>
<h4>Definisi &amp; notasi</h4>
<p>Environment probe HDR adalah sumber pencahayaan berbasis citra (IBL) yang menyimpan peta pantulan rentang dinamis tinggi agar material logam dan kaca AR terlihat realistis (Google ARCore &amp; Apple ARKit Docs, 2024–2026).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Total memori cubemap 6 sisi beresolusi S × S dengan format RGBA16F (8 byte/piksel): M = 6 · S^2 · 8 byte.</p>
<h4>Contoh &amp; latihan</h4>
<p>Satu environment cubemap berukuran 128 × 128 piksel per sisi dalam format RGBA16F membutuhkan 6 × 16.384 × 8 = 786.432 byte (sekitar 0,79 MB). Latihan: Hitung ukuran memori dalam byte untuk cubemap 64 × 64 piksel berformat RGBA16F (8 byte/piksel).</p>
<h4>Batas Cakupan</h4>
<p>Area di luar pandangan kamera masih bersifat estimasi prediktif, bukan rekaman 360 derajat nyata.</p>
<h4>Keterkaitan</h4>
<p>Mendukung material furnitur mengilap seperti bingkai logam atau meja kaca pada Bab 19.</p>
<h4>Kesalahan umum</h4>
<p>Memakai cubemap beresolusi sangat besar (1.024 × 1.024) yang membebani pembaruan tekstur CPU-GPU pada ponsel kelas menengah.</p>
</details>
<details open><summary><h3>D. Shadow Catcher dan Bayangan Kontak di Permukaan Nyata</h3></summary>
<p><em>Membuat objek virtual benar-benar tampak menapak di atas lantai alih-alih melayang seperti hologram.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menggunakan bidang transparan penangkap bayangan (shadow catcher) untuk memproyeksikan bayangan objek virtual ke atas video kamera (Schmalstieg &amp; Höllerer, 2016).</p>
<h4>Poin bahasan</h4>
<p>Bidang planar transparan yang hanya merender kegelapan bayangan; kombinasi bayangan kontak (ambient occlusion) di dasar objek dan bayangan terarah; penyesuaian opasitas bayangan terhadap kecerahan ruangan (umumnya 0,25–0,50).</p>
<h4>Definisi &amp; notasi</h4>
<p>Shadow catcher adalah shader khusus pada geometri bidang tak terlihat yang hanya mewarnai piksel di daerah bayangan objek virtual agar video dunia nyata di luar bayangan tetap utuh (Schmalstieg &amp; Höllerer, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Nilai piksel komposit pada area bayangan dengan faktor kegelapan s in [0, 1]: C_final = (1 - s) · C_kamera + s · C_bayangan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika warna lantai pada video kamera bernilai (0,80, 0,76, 0,70), warna bayangan hitam (0, 0, 0), dan opasitas bayangan s = 0,35, maka piksel lantai di bawah kursi berubah menjadi (0,52, 0,49, 0,46). Latihan: Hitung nilai kanal biru (B) hasil komposit bayangan jika C_kamera,B = 0,60, C_bayangan,B = 0, dan s = 0,40.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas soft shadow berbasis ray tracing multipel.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi oklusi geometri (Bab 14) dalam menciptakan persepsi kedalaman visual yang meyakinkan.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan opasitas bayangan 1,0 (hitam pekat) pada ruangan terang berjendela sehingga bayangan tampak seperti lubang di lantai.</p>
</details>
<details open><summary><h3>E. Grain Kamera, Fokus Kedalaman, dan Koherensi Fotometrik</h3></summary>
<p><em>Menyamakan tekstur derau sensor dan ketajaman fokus agar perbedaan antara citra kamera dan grafis 3D tersamarkan.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menilai dan menambahkan penyesuaian derau sensor halus, tone mapping, serta ketajaman agar objek AR tidak terlihat terlalu steril (Schmalstieg &amp; Höllerer, 2016).</p>
<h4>Poin bahasan</h4>
<p>Penyesuaian sedikit film grain atau sensor noise pada kondisi cahaya redup; pencocokan saturasi dan kontras kamera; simulasi ketajaman tepi sedikit melunak agar selaras dengan kompresi lensa ponsel; pemantauan anggaran GPU.</p>
<h4>Definisi &amp; notasi</h4>
<p>Koherensi fotometrik adalah derajat keselarasan statistik antara karakteristik optik citra kamera nyata dan rendering grafis virtual pada warna, kontras, serta derau (Schmalstieg &amp; Höllerer, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Simulasi noise aditif ringan pada shader fragment: C_noisy = clamp(C_clean + α_noise · (u - 0,5), 0, 1), dengan u bilangan acak [0, 1].</p>
<h4>Contoh &amp; latihan</h4>
<p>Di dalam ruangan redup dengan amplitudo noise sensor sekitar α_noise = 0,04, sebuah piksel objek bernilai 0,50 akan bervariasi tipis di rentang 0,48–0,52 sehingga menyatu dengan tekstur butiran kamera. Latihan: Tentukan rentang nilai akhir piksel jika C_clean = 0,75 dan α_noise = 0,06.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas teknik grading film pasca-produksi maupun komposisi visual efek bioskop.</p>
<h4>Keterkaitan</h4>
<p>Menutup rantai pemrosesan visual lokal (Bab 13–15) sebelum masuk ke integrasi SDK ARCore dan ARKit pada Bab 16 dan 17.</p>
<h4>Kesalahan umum</h4>
<p>Merender objek virtual dengan ketajaman anti-aliasing ekstrem dan warna jenuh berlebihan sementara umpan kamera ponsel tampak lembut dan redup.</p>
</details>
</details>

<details open><summary><h2>Bab 16: Platform Google ARCore: Depth API, Cloud Anchors, dan Geospatial API</h2></summary>
<p><strong>Catatan:</strong> Arsitektur dan fitur inti SDK AR Android untuk pelacakan, kedalaman, berbagi jangkar lintas perangkat, dan AR luar ruang.</p>
<details open><summary><h3>A. Siklus Hidup ARCore Session, Frame, dan Trackable</h3></summary>
<p><em>Pola pengelolaan objek inti ARCore agar aplikasi Android tidak mengalami kebocoran memori atau kamera macet.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengelola siklus hidup Session ARCore (onResume, onPause, update) serta membaca daftar Trackable aktif setiap bingkai (Google ARCore &amp; Apple ARKit Docs, 2024–2026).</p>
<h4>Poin bahasan</h4>
<p>Pengecekan ketersediaan Google Play Services for AR; konfigurasi mode fokus, estimasi cahaya, dan kedalaman; pemanggilan session.update() sinkron dengan OpenGL; pemilahan status PAUSED, TRACKING, dan STOPPED.</p>
<h4>Definisi &amp; notasi</h4>
<p>ARCore Session adalah pengendali utama siklus hidup pelacakan gerak, pemahaman lingkungan, dan estimasi pencahayaan pada perangkat Android (Google ARCore &amp; Apple ARKit Docs, 2024–2026).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Anggaran waktu bingkai pada kamera 30 FPS: T_frame = 33,3 ms; apabila pemrosesan session.update() memakan 11 ms dan render adegan 14 ms, sisa margin CPU/GPU adalah 8,3 ms.</p>
<h4>Contoh &amp; latihan</h4>
<p>Saat aplikasi berada di latar belakang, pemanggilan session.pause() membebaskan akses kamera dalam waktu di bawah 100 ms agar baterai tidak terkuras dan aplikasi lain tetap bisa membuka kamera. Latihan: Hitung sisa margin waktu bingkai jika target laju adalah 60 FPS (16,7 ms), session.update() memakan 6,2 ms, dan render adegan memakan 7,5 ms.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas pemrograman Android Jetpack Compose di luar keterkaitannya dengan tampilan permukaan AR.</p>
<h4>Keterkaitan</h4>
<p>Menjadi wadah integrasi praktis dari seluruh algoritma SLAM (Bab 8–10) dan bidang datar (Bab 11) pada ekosistem Android.</p>
<h4>Kesalahan umum</h4>
<p>Lupa memanggil session.close() saat aktivitas dihancurkan sehingga sesi kamera tetap terkunci di sistem operasi.</p>
</details>
<details open><summary><h3>B. ARCore Depth API dan Raw Depth untuk Oklusi dan Pengukuran</h3></summary>
<p><em>Mengakses buffer peta kedalaman terhalus maupun mentah lengkap dengan tingkat keyakinan tiap piksel.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan penggunaan Depth Image (terhalus untuk oklusi) dari Raw Depth Image (mentah lengkap dengan confidence map untuk pengukuran jarak) (Google ARCore &amp; Apple ARKit Docs, 2024–2026).</p>
<h4>Poin bahasan</h4>
<p>Pengambilan citra dengan acquireDepthImage16Bits() dan acquireRawDepthImage16Bits(); perbedaan smoothing spasial antar keduanya; pengecekan dukungan perangkat melalui isDepthModeSupported(); penerapan pada shader oklusi.</p>
<h4>Definisi &amp; notasi</h4>
<p>ARCore Depth API menyediakan peta kedalaman 16-bit per piksel dari algoritma depth from motion maupun sensor ToF perangkat yang mendukungnya (Google ARCore &amp; Apple ARKit Docs, 2024–2026).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Konversi nilai uint16 piksel kedalaman ARCore (milimeter) ke meter: Z_m = (d_high &lt;&lt; 8 | d_low) / 1.000.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika nilai pembacaan byte rendah dan tinggi membentuk bilangan uint16 sebesar 1.850 pada koordinat tengah layar, maka jarak fisik objek tepat di depan kamera adalah 1,85 m. Latihan: Hitung jarak dalam meter apabila nilai mentah uint16 ARCore yang terbaca adalah 3.240.</p>
<h4>Batas Cakupan</h4>
<p>Kualitas kedalaman menurun drastis pada ruangan tanpa tekstur sama sekali atau pada objek yang bergerak cepat.</p>
<h4>Keterkaitan</h4>
<p>Implementasi langsung konsep Depth Map dan Oklusi yang telah diulas pada Bab 13 dan Bab 14.</p>
<h4>Kesalahan umum</h4>
<p>Mengaktifkan mode kedalaman wajib tanpa mengecek dukungan perangkat keras terlebih dahulu sehingga aplikasi crash pada ponsel Android kelas dasar.</p>
</details>
<details open><summary><h3>C. ARCore Cloud Anchors untuk Pengalaman AR Multi-Pengguna</h3></summary>
<p><em>Mengunggah tanda tangan fitur visual lokal ke server awan agar pengguna lain melihat objek AR di titik fisik yang sama.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang alur hostCloudAnchor dan resolveCloudAnchor beserta persyaratan kualitas pemetaan sudut pandang (Google ARCore &amp; Apple ARKit Docs, 2024–2026).</p>
<h4>Poin bahasan</h4>
<p>Pemindaian area sekitar jangkar dari sudut berbeda selama beberapa detik (feature map quality); pengiriman deskriptor ke server awan; pengembalian Cloud Anchor ID unik untuk dibagikan lintas Android dan iOS; masa aktif TTL (Time-To-Live).</p>
<h4>Definisi &amp; notasi</h4>
<p>ARCore Cloud Anchors adalah layanan jangkar spasial berbasis awan yang memungkinkan banyak perangkat memulihkan sistem koordinat AR bersama di lokasi fisik yang sama (Google ARCore &amp; Apple ARKit Docs, 2024–2026).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Masa simpan Cloud Anchor API dapat diatur dari TTL = 1 hari hingga 365 hari (maksimum dengan autentikasi OAuth); pada proyek tim 14 hari setara 336 jam.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada pameran ruang kelas, satu ponsel memindai meja dari sudut 180 derajat hingga indikator kualitas mencukupi lalu memperoleh Cloud Anchor ID; tiga ponsel lain berhasil me-resolve jangkar yang sama dengan galat posisi di bawah 5 cm. Latihan: Hitung total durasi dalam jam apabila masa aktif Cloud Anchor dikonfigurasi selama 30 hari.</p>
<h4>Batas Cakupan</h4>
<p>Memerlukan koneksi internet aktif saat proses unggah dan resolusi awal jangkar.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi Anchor lokal (Bab 12.C) dengan kemampuan persistensi lintas sesi dan lintas perangkat.</p>
<h4>Kesalahan umum</h4>
<p>Mengunggah Cloud Anchor saat baru mengarahkan kamera dari satu titik diam sehingga kualitas peta fitur rendah dan perangkat lain gagal me-resolve.</p>
</details>
<details open><summary><h3>D. ARCore Geospatial API dan Visual Positioning System (VPS)</h3></summary>
<p><em>Menambatkan objek AR ke koordinat lintang, bujur, dan ketinggian nyata di ruang luar menggunakan citra jalanan.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memanfaatkan VPS dan Geospatial Pose untuk navigasi kota serta pengalaman AR luar ruang berskala kilometer (Google ARCore &amp; Apple ARKit Docs, 2024–2026).</p>
<h4>Poin bahasan</h4>
<p>Penggabungan GPS, kompas, dan pencocokan visual terhadap peta citra global; akurasi horizontal sub-meter saat VPS terkunci; tiga jenis anchor geospasial (WGS84, Terrain, Rooftop); pengecekan akurasi heading yaw.</p>
<h4>Definisi &amp; notasi</h4>
<p>ARCore Geospatial API adalah sistem lokalisasi luar ruang yang memanfaatkan Visual Positioning System untuk menyelaraskan pose kamera ke koordinat bumi WGS84 dengan presisi tinggi (Google ARCore &amp; Apple ARKit Docs, 2024–2026).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Batas ketelitian horizontal tipikal VPS di area tercakup berkisar Δp_h &le; 1,0 m dan ketelitian sudut hadap Δψ &le; 5 derajat, jauh melampaui GPS standar (3–10 m).</p>
<h4>Contoh &amp; latihan</h4>
<p>Ketika pengguna berdiri di persimpangan kota, GPS ponsel menunjukkan ketidakpastian 6,5 m, namun setelah VPS mencocokkan fasad gedung, akurasi horizontal membaik menjadi 0,6 m (peningkatan presisi sekitar 10,8 kali). Latihan: Hitung rasio perbaikan akurasi apabila ketidakpastian posisi turun dari 8,0 m menjadi 0,8 m.</p>
<h4>Batas Cakupan</h4>
<p>Akurasi VPS bergantung pada cakupan pemetaan jalan di wilayah tersebut dan pencahayaan cukup untuk melihat fasad bangunan.</p>
<h4>Keterkaitan</h4>
<p>Memperluas skenario navigasi AR dalam ruang (Bab 19) ke navigasi luar ruang di kawasan wisata atau kampus.</p>
<h4>Kesalahan umum</h4>
<p>Meletakkan panah penunjuk arah pada awal sesi saat nilai headingAccuracy masih di atas 25 derajat sehingga arah belok melenceng jauh.</p>
</details>
<details open><summary><h3>E. ARCore Geospatial Depth dan Penanganan Keterbatasan Perangkat</h3></summary>
<p><em>Memanfaatkan geometri bangunan kota untuk oklusi jarak jauh hingga ratusan meter di ruang terbuka.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menggabungkan depth lokal berjarak pendek dengan model kedalaman geospasial bangunan agar objek AR kota tertutup gedung asli (Google ARCore &amp; Apple ARKit Docs, 2024–2026).</p>
<h4>Poin bahasan</h4>
<p>Jangkauan depth lokal hanya sekitar 5 m; Geospatial Depth menggunakan data 3D bangunan kota untuk jarak 10–100+ m; validasi cakupan wilayah; fallback halus bila pengguna masuk ke dalam gedung.</p>
<h4>Definisi &amp; notasi</h4>
<p>Geospatial Depth adalah fitur kedalaman luar ruang yang memadukan peta kedalaman lokal perangkat dengan geometri 3D bangunan sekitar berbasis VPS untuk oklusi skala kota (Google ARCore &amp; Apple ARKit Docs, 2024–2026).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rentang efektif gabungan: dekat (0,5–5 m) ditangani sensor/depth from motion, jauh (5–150 m) ditangani geometri geospasial bangunan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah papan penunjuk virtual berjarak 45 m dari pengguna di balik gedung bertingkat berjarak 30 m berhasil dioklusi rapi oleh data Geospatial Depth sehingga tampak benar-benar berada di belakang gedung. Latihan: Tentukan sumber kedalaman utama untuk dua objek virtual yang masing-masing berjarak 2,5 m dan 60 m dari kamera ponsel.</p>
<h4>Batas Cakupan</h4>
<p>Tidak akurat pada bangunan baru yang belum tercakup pada basis data model 3D kota.</p>
<h4>Keterkaitan</h4>
<p>Menutup kesenjangan jangkauan depth map lokal pada Bab 13.</p>
<h4>Kesalahan umum</h4>
<p>Mengasumsikan Geospatial Depth tersedia di seluruh area pedesaan atau di dalam gedung tertutup.</p>
</details>
</details>

<details open><summary><h2>Bab 17: Platform Apple ARKit: World Tracking, LiDAR, dan ARWorldMap</h2></summary>
<p><strong>Catatan:</strong> Ekosistem AR native iOS/iPadOS yang mengintegrasikan chip Neural Engine, IMU, dan pemindai LiDAR terkalibrasi pabrik.</p>
<details open><summary><h3>A. Arsitektur ARSession dan ARWorldTrackingConfiguration</h3></summary>
<p><em>Pengaturan konfigurasi pelacakan 6DoF, orientasi dunia, dan deteksi bidang pada perangkat iOS.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengonfigurasi ARWorldTrackingConfiguration untuk pelacakan bidang horizontal/vertikal, pencahayaan otomatis, dan orientasi gravitasi (Google ARCore &amp; Apple ARKit Docs, 2024–2026).</p>
<h4>Poin bahasan</h4>
<p>Properti planeDetection (.horizontal, .vertical); worldAlignment (.gravity vs .gravityAndHeading); frameSemantics untuk kedalaman; pembacaan status pelacakan (normal, limited, notAvailable) beserta alasan keterbatasan.</p>
<h4>Definisi &amp; notasi</h4>
<p>ARWorldTrackingConfiguration adalah konfigurasi pelacakan ARKit yang menggunakan kamera belakang dan sensor gerak untuk melacak posisi serta orientasi perangkat 6DoF di ruang fisik (Google ARCore &amp; Apple ARKit Docs, 2024–2026).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Sama dengan laju bingkai kamera iOS modern 60 Hz, selang waktu antar ARFrame adalah Δt = 1 / 60 ≈ 16,67 ms.</p>
<h4>Contoh &amp; latihan</h4>
<p>Saat pengguna menutupi kamera dengan tangan, status camera.trackingState berubah menjadi limited(.insufficientFeatures) sehingga antarmuka memberi peringatan halus untuk menjauhkan halangan. Latihan: Hitung selang waktu antar pembaruan ARFrame dalam milidetik apabila perangkat dikonfigurasi pada laju 30 Hz.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas integrasi ARKit pada perangkat headset visionOS (di luar cakupan ponsel/tablet buku ini).</p>
<h4>Keterkaitan</h4>
<p>Sejajar fungsional dengan siklus hidup ARCore Session di Bab 16.A.</p>
<h4>Kesalahan umum</h4>
<p>Membiarkan seluruh ARAnchor tetap aktif meski aplikasi sudah mengalami relokasi besar tanpa memeriksa perubahan ARCamera.trackingState.</p>
</details>
<details open><summary><h3>B. Scene Reconstruction Berbasis LiDAR dan Klasifikasi Mesh</h3></summary>
<p><em>Pemetaan topologi ruangan waktu-nyata menjadi jaring segitiga berlabel semantik pada iPhone Pro dan iPad Pro.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengaktifkan sceneReconstruction (.meshWithClassification) untuk mengekstrak mesh lantai, dinding, meja, kursi, dan jendela secara langsung (Google ARCore &amp; Apple ARKit Docs, 2024–2026).</p>
<h4>Poin bahasan</h4>
<p>Pembaruan potongan ARMeshAnchor asinkron saat pengguna menoleh; klasifikasi otomatis per wajah segitiga (floor, wall, ceiling, table, seat, door, window); dukungan langsung bagi oklusi dan fisika RealityKit.</p>
<h4>Definisi &amp; notasi</h4>
<p>Scene Reconstruction ARKit adalah kapabilitas pemetaan poligon 3D padat berbasis sensor LiDAR yang membentuk ARMeshAnchor beserta label kelas semantik objek ruangan (Google ARCore &amp; Apple ARKit Docs, 2024–2026).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika satu ARMeshAnchor rata-rata berisi 2.400 segitiga dan sebuah ruangan terbagi atas 15 potongan anchor, total geometri adegan adalah 36.000 segitiga.</p>
<h4>Contoh &amp; latihan</h4>
<p>Aplikasi perencana interior iOS dapat langsung memfilter hanya wajah segitiga berlabel seat atau table untuk membatasi lokasi penempatan lampu meja virtual secara otomatis. Latihan: Hitung total jumlah segitiga dalam memori apabila sistem menghasilkan 22 ARMeshAnchor dengan rata-rata 1.800 segitiga per anchor.</p>
<h4>Batas Cakupan</h4>
<p>Fitur ini hanya berjalan pada perangkat Apple yang memiliki pemindai LiDAR terpasang.</p>
<h4>Keterkaitan</h4>
<p>Implementasi langsung konsep Dense Meshing dan Occlusion Mask dari Bab 14.</p>
<h4>Kesalahan umum</h4>
<p>Memaksa seluruh aplikasi iOS membutuhkan sceneReconstruction tanpa menyediakan fallback planeDetection bagi model iPhone non-Pro.</p>
</details>
<details open><summary><h3>C. Persistensi Spasial Menggunakan ARWorldMap</h3></summary>
<p><em>Menyimpan kondisi pemetaan ruang lengkap ke berkas lokal agar sesi AR berikutnya dapat melanjutkan tepat di posisi sama.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyerialisasi dan memulihkan objek ARWorldMap beserta seluruh ARAnchor kustom antara dua sesi aplikasi (Google ARCore &amp; Apple ARKit Docs, 2024–2026).</p>
<h4>Poin bahasan</h4>
<p>Memantau worldMappingStatus (.notAvailable, .limited, .extending, .mapped) sebelum menyimpan; serialisasi menggunakan NSKeyedArchiver; pemuatan kembali sebagai initialWorldMap saat sesi baru; berbagi berkas peta melalui jaringan lokal peer-to-peer.</p>
<h4>Definisi &amp; notasi</h4>
<p>ARWorldMap adalah representasi data terkompresi dari pemahaman ruang, awan titik fitur, dan daftar anchor ARKit yang dapat disimpan maupun dikirim antar perangkat (Google ARCore &amp; Apple ARKit Docs, 2024–2026).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ukuran berkas ARWorldMap untuk satu ruang tamu berukuran sedang berkisar antara 1,5 MB hingga 8,0 MB tergantung kekayaan tekstur dan jumlah anchor.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah aplikasi penataan pameran menyimpan ARWorldMap berukuran 4,2 MB ketika status sudah mencapai .mapped; keesokan harinya petugas membuka kembali berkas itu dan seluruh label informasi karya seni kembali muncul akurat dalam 2 detik. Latihan: Jika sebuah ruang pamer dibagi menjadi 5 zona dengan rata-rata ukuran ARWorldMap 3,6 MB per zona, berapa total ruang penyimpanan yang diperlukan?</p>
<h4>Batas Cakupan</h4>
<p>ARWorldMap sangat sensitif terhadap perubahan drastis tata letak furnitur atau pencahayaan siang-malam yang jauh berbeda.</p>
<h4>Keterkaitan</h4>
<p>Alternatif persistensi lokal/peer-to-peer terhadap layanan Cloud Anchors berbasis server awan ARCore (Bab 16.C).</p>
<h4>Kesalahan umum</h4>
<p>Menyimpan ARWorldMap saat worldMappingStatus masih .limited sehingga relokalisasi pada sesi berikutnya selalu gagal.</p>
</details>
<details open><summary><h3>D. Pelacakan Citra dan Objek 3D (ARImageAnchor &amp; ARObjectAnchor)</h3></summary>
<p><em>Mengenali sampul buku, poster pameran, maupun benda fisik 3D seperti patung untuk memicu konten AR.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengonfigurasi kelompok referensi ARReferenceImage dan ARReferenceObject dengan ukuran fisik tepat untuk pelacakan stabil (Google ARCore &amp; Apple ARKit Docs, 2024–2026).</p>
<h4>Poin bahasan</h4>
<p>Pentingnya memasukkan dimensi lebar fisik gambar yang akurat dalam meter; batas jumlah gambar yang dilacak serentak demi menjaga performa 60 FPS; pemindaian awan titik awal untuk objek 3D.</p>
<h4>Definisi &amp; notasi</h4>
<p>ARReferenceImage dan ARReferenceObject adalah deskripsi fitur terkalibrasi yang digunakan ARKit untuk mengenali serta memasang anchor pada target fisik 2D maupun 3D (Google ARCore &amp; Apple ARKit Docs, 2024–2026).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Bila lebar fisik gambar dimasukkan keliru sebesar faktor k (misalnya 0,20 m alih-alih 0,10 m), maka estimasi jarak kamera terhadap gambar juga meleset sebesar faktor k = 2 kali lebih jauh.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah buku panduan berlebar 0,15 m didaftarkan ke ARReferenceImage dengan ukuran tepat 0,15 m sehingga objek animasi 3D muncul tepat menempel pada jarak aktual 0,40 m dari kamera. Latihan: Jika poster selebar 0,60 m tidak sengaja didaftarkan dengan lebar 0,30 m, pada jarak berapa sistem akan memperkirakan posisi poster bila jarak sebenarnya 1,20 m?</p>
<h4>Batas Cakupan</h4>
<p>Pelacakan objek 3D ARKit bekerja optimal pada objek kaku dan bertekstur kaya, bukan objek fleksibel atau reflektif.</p>
<h4>Keterkaitan</h4>
<p>Penerapan langsung konsep Image Tracking ORB/NFT dari Bab 5 ke dalam SDK produksi iOS.</p>
<h4>Kesalahan umum</h4>
<p>Mengaktifkan pelacakan simultan 50 gambar sekaligus sehingga beban CPU naik tajam dan respons deteksi melambat.</p>
</details>
<details open><summary><h3>E. Perbandingan Strategis ARCore versus ARKit dan Abstraksi AR Foundation</h3></summary>
<p><em>Memilih pendekatan native atau lintas platform agar tim pengembang tidak membangun kode pelacakan dua kali.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan kesepadanan fitur ARCore dan ARKit serta keuntungan memakai lapisan abstraksi lintas platform seperti Unity AR Foundation (Google ARCore &amp; Apple ARKit Docs, 2024–2026).</p>
<h4>Poin bahasan</h4>
<p>Kesepadanan Plane Detection, Raycast, Anchor, Depth, dan Light Estimation; keunggulan unik ARCore Geospatial VPS versus ARKit LiDAR Scene Reconstruction; arsitektur provider plug-in AR Foundation.</p>
<h4>Definisi &amp; notasi</h4>
<p>Lapisan abstraksi AR lintas platform menyediakan satu API terpadu untuk kode aplikasi yang di bawahnya memanggil ARCore pada Android dan ARKit pada iOS (Google ARCore &amp; Apple ARKit Docs, 2024–2026).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rasio penghematan pemeliharaan logika bisnis: bila 80% kode (UI, raycast, manipulasi objek) bersifat bersama dan 20% spesifik platform, beban penulisan kode untuk dua OS turun dari 200% menjadi 120%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah tim studio membangun aplikasi katalog furnitur untuk Android dan iOS sekaligus menggunakan satu basis kode lintas platform, hanya menulis modul kondisi khusus saat mengaktifkan klasifikasi mesh LiDAR pada iPhone Pro. Latihan: Hitung persentase penghematan total upaya pengembangan dua OS apabila 75% kode dapat dipakai bersama melalui lapisan abstraksi dibandingkan menulis dua aplikasi terpisah penuh (200%).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas pembangunan aplikasi berbasis peramban WebXR yang diuraikan lengkap pada Buku 35.</p>
<h4>Keterkaitan</h4>
<p>Membantu keputusan arsitektural sebelum menerapkan proyek akhir pada Bab 20.</p>
<h4>Kesalahan umum</h4>
<p>Menulis ulang seluruh logika interaksi sentuh secara terpisah ketika fitur standar AR lintas platform sudah mencukupi kebutuhan proyek.</p>
</details>
</details>

<details open><summary><h2>Bab 18: Ketahanan Pelacakan, Relokalisasi, dan Optimasi Mobile</h2></summary>
<p><strong>Catatan:</strong> Menghadapi tantangan nyata seperti ruangan gelap, gerak cepat, baterai boros, dan panas berlebih pada ponsel pengguna.</p>
<details open><summary><h3>A. Deteksi Kehilangan Pelacakan (Tracking Loss) dan Penyebab Umum</h3></summary>
<p><em>Mengenali dengan cepat kapan estimasi pose tidak lagi layak dipercaya agar objek virtual tidak beterbangan.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengklasifikasikan kondisi gagal pelacakan (cahaya minim, tekstur miskin, gerak kabur, oklusi lensa) dan meresponsnya dengan aman (Campos et al., 2021).</p>
<h4>Poin bahasan</h4>
<p>Penurunan drastis jumlah inlier di bawah ambang minimum; lonjakan galat reproyeksi; deteksi permukaan tanpa tekstur seperti dinding putih; pemberitahuan UI terarah untuk pemulihan cepat.</p>
<h4>Definisi &amp; notasi</h4>
<p>Tracking loss adalah kondisi ketika sistem SLAM atau pelacakan marker gagal menemukan cukup korespondensi geometris valid untuk mempertahankan estimasi pose 6DoF (Campos et al., 2021).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Aturan pemicu status hilang pelacakan: N_inlier &lt; N_min (umumnya 15–20 fitur) atau lonjakan translasi antar-bingkai &gt; 0,5 m dalam 33 ms.</p>
<h4>Contoh &amp; latihan</h4>
<p>Saat pengguna tiba-tiba menutup lensa kamera selama 1 detik, jumlah fitur inlier jatuh dari 140 menjadi 3 (&lt; 15), sehingga sistem segera membekukan posisi objek virtual dan menampilkan pesan pemulihan. Latihan: Tentukan apakah sistem harus masuk status tracking loss jika jumlah fitur inlier turun menjadi 12 dengan ambang N_min = 18.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas pemulihan otomatis menggunakan sistem kamera eksternal tetap di ruang laboratorium.</p>
<h4>Keterkaitan</h4>
<p>Menjadi prasyarat untuk memicu algoritma relokalisasi pada subbab B.</p>
<h4>Kesalahan umum</h4>
<p>Membiarkan posisi objek AR terus melayang acak menggunakan ekstrapolasi kecepatan IMU saat pelacakan visual sudah terputus lama.</p>
</details>
<details open><summary><h3>B. Mekanisme Relokalisasi Cepat dan Pemulihan Pose Peta</h3></summary>
<p><em>Menemukan kembali posisi ponsel di dalam peta ruang lama setelah pelacakan sempat terputus.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan pencarian tempat cepat Bag-of-Words diikuti estimasi EPnP RANSAC untuk memulihkan sesi AR tanpa mulai dari nol (Campos et al., 2021).</p>
<h4>Poin bahasan</h4>
<p>Pengindeksan keyframe lama dengan kata visual DBoW2; pencocokan fitur ke beberapa kandidat keyframe terbaik; verifikasi EPnP RANSAC dan penyempurnaan pose; transisi halus kamera kembali ke peta utama.</p>
<h4>Definisi &amp; notasi</h4>
<p>Relokalisasi AR adalah proses mengenali kembali lokasi kamera di dalam peta yang telah ada tanpa mengandalkan estimasi pose bingkai sebelumnya (Campos et al., 2021).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Waktu relokalisasi rata-rata: t_reloc = t_bow + K · t_pnp; dengan t_bow = 4 ms, K = 3 kandidat, dan t_pnp = 6 ms diperoleh t_reloc = 22 ms.</p>
<h4>Contoh &amp; latihan</h4>
<p>Setelah kamera sempat menghadap dinding polos lalu kembali diarahkan ke meja kerja, pencarian BoW menemukan 3 keyframe kandidat dan EPnP berhasil mengunci kembali pose dalam 25 ms dengan 64 inlier. Latihan: Hitung total waktu relokalisasi jika t_bow = 5 ms, jumlah kandidat K = 4, dan waktu verifikasi t_pnp = 4 ms per kandidat.</p>
<h4>Batas Cakupan</h4>
<p>Gagal apabila pengguna berpindah ke ruangan lain yang belum pernah dipindai sebelumnya.</p>
<h4>Keterkaitan</h4>
<p>Memanfaatkan kembali struktur vocabulary tree dari Bab 10.A.</p>
<h4>Kesalahan umum</h4>
<p>Tidak memberikan petunjuk visual arah pemindaian ulang kepada pengguna sehingga mereka terus menatap sudut ruang kosong.</p>
</details>
<details open><summary><h3>C. Penanganan Lingkungan Dinamis dan Objek Bergerak</h3></summary>
<p><em>Mencegah orang yang berjalan lewat atau kipas angin yang berputar menarik posisi kamera virtual.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengurangi pengaruh titik fitur dinamis menggunakan kombinasi uji konsistensi geometris dan pemangkasan outlier temporal (Campos et al., 2021).</p>
<h4>Poin bahasan</h4>
<p>Menghindari inisialisasi peta pada area kerumunan; peran RANSAC ketika sebagian besar pemandangan statis; penyaringan titik yang sering gagal proyeksi ulang; penolakan fitur pada layar TV atau cermin.</p>
<h4>Definisi &amp; notasi</h4>
<p>Lingkungan dinamis dalam AR adalah adegan yang memuat elemen non-statis (orang, kendaraan, bayangan bergerak) yang melanggar asumsi kekakuan dunia pada SLAM (Campos et al., 2021).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rasio titik statis minimum agar RANSAC efisien: w_statis = N_statis / (N_statis + N_dinamis); sebaiknya w_statis &ge; 0,60.</p>
<h4>Contoh &amp; latihan</h4>
<p>Di lobi stasiun dengan 180 fitur dinding/lantai statis dan 60 fitur penumpang berjalan, rasio statisnya 180 / 240 = 0,75 sehingga pelacakan tetap bertahan stabil berkat penyaringan RANSAC. Latihan: Hitung rasio fitur statis w_statis apabila terdeteksi 90 fitur statis dan 60 fitur dari orang yang melintas.</p>
<h4>Batas Cakupan</h4>
<p>Tidak mengulas model segmentasi semantik deep learning berat untuk menghapus kendaraan secara penuh per piksel.</p>
<h4>Keterkaitan</h4>
<p>Berkaitan erat dengan aturan map culling pada Bab 8.E.</p>
<h4>Kesalahan umum</h4>
<p>Menempatkan fitur pelacakan pada layar monitor yang memutar video bergerak atau permukaan kaca eskalator.</p>
</details>
<details open><summary><h3>D. Profil CPU, GPU, Memori, dan Anggaran Termal Ponsel</h3></summary>
<p><em>Menjaga ponsel tidak panas berlebih (thermal throttling) sehingga performa AR tidak anjlok setelah 5 menit pemakaian.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengevaluasi alokasi beban kerja CPU-GPU dan dampak thermal throttling pada sesi AR berdurasi panjang (Schmalstieg &amp; Höllerer, 2016).</p>
<h4>Poin bahasan</h4>
<p>Beban simultan kamera, pelacakan VIO, depth estimation, dan rendering PBR; penurunan clock CPU/GPU saat suhu melewati ambang termal; penurunan resolusi render dinamis (dynamic resolution scaling); pembatasan jumlah segitiga dan ukuran tekstur.</p>
<h4>Definisi &amp; notasi</h4>
<p>Anggaran termal AR adalah batas konsumsi daya berkelanjutan perangkat genggam yang dapat dipertahankan tanpa memicu penurunan kecepatan prosesor akibat panas (Schmalstieg &amp; Höllerer, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Konsumsi daya estimasi sesi: P_total = P_kamera + P_slam + P_gpu + P_layar; kapasitas baterai E_batt / P_total menghasilkan perkiraan durasi aktif.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada ponsel dengan baterai 15,0 Wh dan konsumsi daya AR total 5,0 W, durasi pemakaian penuh teoretis hanya 3,0 jam (sekitar 33% baterai habis dalam 1 jam). Latihan: Hitung perkiraan durasi pemakaian AR penuh jika baterai berkapasitas 18,0 Wh dan daya rata-rata sesi AR sebesar 4,5 W.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas desain perangkat keras pendingin kipas eksternal maupun manajemen daya chip tingkat pabrikan.</p>
<h4>Keterkaitan</h4>
<p>Menentukan batas poligon dan ukuran cubemap yang layak dipilih pada Bab 14 dan Bab 15.</p>
<h4>Kesalahan umum</h4>
<p>Memuat model 3D mentah dari desktop berukuran 500.000 poligon dengan tekstur 4K tanpa kompresi ke dalam aplikasi AR ponsel.</p>
</details>
<details open><summary><h3>E. Optimasi Aset 3D, Level-of-Detail (LOD), dan Kompresi Tekstur</h3></summary>
<p><em>Memangkas ukuran berkas dan beban GPU agar pengalaman AR cepat terbuka di jaringan seluler Indonesia.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan penyederhanaan geometri, kompresi tekstur ASTC/KTX2, dan LOD otomatis pada model 3D AR (Schmalstieg &amp; Höllerer, 2016).</p>
<h4>Poin bahasan</h4>
<p>Penggunaan format glTF 2.0 / USDZ untuk aset produksi; kompresi geometri Draco; batas ideal poligon per model furnitur AR (10.000–50.000 segitiga); tekstur atlas dan ukuran maksimum 1.024–2.048 piksel.</p>
<h4>Definisi &amp; notasi</h4>
<p>Level-of-Detail (LOD) adalah teknik menampilkan versi model 3D berpoligon lebih rendah secara otomatis ketika jarak objek terhadap kamera menjauh guna menghemat waktu render GPU (Schmalstieg &amp; Höllerer, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rasio penghematan ukuran tekstur dari RGBA tak terkompresi (4 byte/piksel) ke ASTC 6×6 (0,44 byte/piksel): 4 / 0,44 ≈ 9,1 kali lebih kecil.</p>
<h4>Contoh &amp; latihan</h4>
<p>Satu tekstur 1.024 × 1.024 piksel memakan 4,19 MB saat tak terkompresi, tetapi turun menjadi sekitar 0,46 MB di memori GPU dengan kompresi ASTC 6×6 sehingga lancar dimuat pada ponsel kelas menengah. Latihan: Hitung penghematan ukuran memori dalam persen apabila satu tekstur 2.048 × 2.048 turun dari 16,78 MB menjadi 1,86 MB.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas pemodelan artistik sculpting karakter di Blender atau Maya secara rinci.</p>
<h4>Keterkaitan</h4>
<p>Menjamin kecepatan unduh katalog produk pada aplikasi furnitur AR di Bab 19.</p>
<h4>Kesalahan umum</h4>
<p>Memakai gambar PNG 4K mentah untuk tiap material kecil sehingga total memori VRAM melebihi 300 MB hanya untuk satu produk.</p>
</details>
<details open><summary><h3>F. Strategi Graceful Degradation dan Kompatibilitas Perangkat Menengah</h3></summary>
<p><em>Memastikan aplikasi tetap berjalan nyaman baik di ponsel flagship terbaru maupun ponsel Android RAM 4 GB.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang tingkatan kualitas adaptif berdasarkan spesifikasi perangkat keras tanpa merusak fungsi inti AR (Schmalstieg &amp; Höllerer, 2016).</p>
<h4>Poin bahasan</h4>
<p>Deteksi ketersediaan Depth API dan LiDAR saat start-up; pengurangan bertahap (shadow catcher sederhana, nonaktif HDR cubemap, target 30 FPS stabil); menghindari penutupan paksa bila fitur tambahan tidak tersedia.</p>
<h4>Definisi &amp; notasi</h4>
<p>Graceful degradation adalah pola rekayasa perangkat lunak yang menurunkan kompleksitas efek visual sekunder secara terkendali pada perangkat berspesifikasi terbatas sambil menjaga fungsi utama tetap berjalan (Schmalstieg &amp; Höllerer, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ambang penyesuaian kualitas otomatis: jika rerata waktu bingkai T_avg &gt; 22 ms selama 30 bingkai beruntun pada target 60 FPS, turunkan resolusi render sebesar faktor 0,85.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada ponsel flagship, aplikasi menampilkan 60 FPS dengan oklusi soft-depth dan bayangan HDR; pada ponsel kelas menengah, aplikasi otomatis beralih ke 30 FPS stabil tanpa oklusi penuh sehingga pengalaman tetap mulus dan bebas crash. Latihan: Jika resolusi lebar render awal adalah 1.080 piksel dan diturunkan satu tingkat dengan faktor 0,80, berapakah lebar resolusi render barunya?</p>
<h4>Batas Cakupan</h4>
<p>Tidak menggantikan kebutuhan pengujian perangkat keras fisik di berbagai merek Android.</p>
<h4>Keterkaitan</h4>
<p>Menjembatani seluruh pembahasan optimasi Bab 18 menuju perancangan aplikasi siap rilis pada Bab 19–20.</p>
<h4>Kesalahan umum</h4>
<p>Menguji aplikasi AR hanya pada satu ponsel unggulan terbaru sehingga gagal total saat dipasang oleh mayoritas pengguna umum.</p>
</details>
</details>

<details open><summary><h2>Bab 19: Pola Aplikasi AR: Navigasi Dalam Ruang, Furnitur, dan Konteks Lokal</h2></summary>
<p><strong>Catatan:</strong> Menerapkan seluruh blok bangunan teknis menjadi arsitektur aplikasi AR nyata yang mudah digunakan dan bernilai guna.</p>
<details open><summary><h3>A. Pola Pratinjau Furnitur 1:1 (Model IKEA / E-Commerce Interior)</h3></summary>
<p><em>Memungkinkan pembeli memeriksa ukuran, warna, dan keserasian meja atau sofa langsung di ruang tamu rumah.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang arsitektur aplikasi pratinjau furnitur skala nyata lengkap dengan validasi dimensi lantai dan pencahayaan (Schmalstieg &amp; Höllerer, 2016).</p>
<h4>Poin bahasan</h4>
<p>Penguncian skala fisik 1:1 tanpa fitur cubit bebas; deteksi bidang lantai horizontal; shadow catcher lembut di bawah kaki furnitur; tombol pengukur jarak bebas ke dinding; pergantian varian warna/kain instan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pola aplikasi pratinjau furnitur AR adalah rancangan UX yang menempatkan model 3D produk berskala metrik akurat di atas bidang lantai fisik dengan indikator kecocokan ruang (Schmalstieg &amp; Höllerer, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pemeriksaan muat ruang (clearance check): sisa jarak jalan = L_dinding - L_furnitur; umumnya disarankan minimal 0,60 m untuk lorong lalu lintas orang.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk ruang tamu selebar 3,00 m dan sofa berukuran panjang 2,20 m, sisa ruang gerak samping adalah 0,80 m (aman dan nyaman untuk dilalui). Latihan: Hitung sisa lebar ruang jalan jika sebuah lemari sepanjang 1,85 m diletakkan di kamar selebar 2,40 m dan tentukan apakah memenuhi ambang minimal 0,60 m.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas integrasi sistem pembayaran e-commerce maupun manajemen logistik pengiriman barang.</p>
<h4>Keterkaitan</h4>
<p>Menggabungkan deteksi bidang (Bab 11), Anchor (Bab 12), oklusi (Bab 14), pencahayaan (Bab 15), dan LOD aset (Bab 18).</p>
<h4>Kesalahan umum</h4>
<p>Memakai model 3D furnitur yang titik tumpunya (pivot) berada di tengah badan kursi alih-alih di dasar kaki sehingga separuh kursi tenggelam ke lantai.</p>
</details>
<details open><summary><h3>B. Pola Navigasi Dalam Ruang (Indoor AR Wayfinding)</h3></summary>
<p><em>Memandu pengunjung mall, bandara, atau rumah sakit dengan panah 3D melayang langsung di jalur koridor.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang sistem penunjuk arah AR dalam ruang berbasis graf rute, relokalisasi marker/anchor, dan penyelarasan arah lantai (Schmalstieg &amp; Höllerer, 2016).</p>
<h4>Poin bahasan</h4>
<p>Graf titik jalur (waypoint graph) dan pencarian rute terpendek A*; inisialisasi posisi awal menggunakan marker QR/ArUco atau Cloud Anchor di pintu masuk; pembatasan tampilan panah agar tidak menghalangi pandangan pengguna.</p>
<h4>Definisi &amp; notasi</h4>
<p>Indoor AR Wayfinding adalah sistem panduan navigasi pejalan kaki di dalam gedung yang memproyeksikan indikator arah dan tujuan langsung ke atas umpan kamera secara waktu-nyata (Schmalstieg &amp; Höllerer, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Total jarak rute sepanjang K segmen waypoint berurutan: D_total = Σ ||p_(i+1) - p_i||; estimasi waktu jalan kaki t = D_total / v_jalan (v_jalan ≈ 1,2 m/s).</p>
<h4>Contoh &amp; latihan</h4>
<p>Rute menuju ruang poliklinik terdiri dari tiga segmen masing-masing 15 m, 24 m, dan 21 m sehingga total jarak 60 m dengan perkiraan waktu tempuh jalan kaki 60 / 1,2 = 50 detik. Latihan: Hitung perkiraan waktu tempuh dalam detik untuk rute sepanjang 96 m pada kecepatan jalan kaki normal 1,2 m/s.</p>
<h4>Batas Cakupan</h4>
<p>Tidak mencakup manajemen basis data denah CAD bertingkat multi-gedung secara mendalam.</p>
<h4>Keterkaitan</h4>
<p>Menggabungkan Cloud Anchors (Bab 16.C), ARWorldMap (Bab 17.C), dan relokalisasi cepat (Bab 18.B).</p>
<h4>Kesalahan umum</h4>
<p>Meminta pengunjung terus menatap layar ponsel sambil berjalan di tangga tanpa peringatan keselamatan pandangan sekitar.</p>
</details>
<details open><summary><h3>C. Pola Pengukuran Jarak dan Luas Ruangan (AR Measure)</h3></summary>
<p><em>Mengubah ponsel menjadi pita ukur digital praktis untuk mengestimasi lebar pintu atau luas lantai kamar.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan raycasting dua titik berurutan serta poligon tertutup untuk menghitung panjang, keliling, dan luas permukaan dalam meter (Google ARCore &amp; Apple ARKit Docs, 2024–2026).</p>
<h4>Poin bahasan</h4>
<p>Penguncian titik sudut pada bidang yang sama guna menghindari galat perspektif tinggi; perhitungan jarak Euclidean 3D; algoritma shoelace untuk luas poligon 2D planar; tampilan rentang ketidakpastian hasil ukur.</p>
<h4>Definisi &amp; notasi</h4>
<p>AR Measure adalah aplikasi estimasi dimensi fisik yang menggunakan koordinat titik hasil hit-testing atau depth map untuk menghitung panjang dan luas secara waktu-nyata (Google ARCore &amp; Apple ARKit Docs, 2024–2026).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jarak antar dua titik: d = akar((x_2 - x_1)^2 + (y_2 - y_1)^2 + (z_2 - z_1)^2); untuk lantai persegi panjang L = panjang × lebar.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dua titik terdeteksi pada bidang lantai y = 0 di (0,0; 0; 0,0) m dan (2,4; 0; 1,8) m menghasilkan jarak ukur akar(5,76 + 3,24) = akar(9,00) = 3,00 m. Latihan: Hitung jarak Euclidean antara titik (1,0; 0; 0,5) m dan (4,0; 0; 4,5) m pada bidang lantai yang sama.</p>
<h4>Batas Cakupan</h4>
<p>Pengukuran AR ponsel cocok untuk estimasi kasar (±1–3 cm), bukan pengganti alat ukur konstruksi presisi milimeter.</p>
<h4>Keterkaitan</h4>
<p>Memanfaatkan hit-testing presisi dari Bab 12.B dan data kedalaman Bab 13.</p>
<h4>Kesalahan umum</h4>
<p>Mengukur panjang meja dengan menjatuhkan satu titik di permukaan meja dan titik kedua di lantai jauh di belakangnya.</p>
</details>
<details open><summary><h3>D. Adaptasi Aplikasi AR untuk Konteks Pengguna dan Infrastruktur Indonesia</h3></summary>
<p><em>Menyesuaikan desain teknis dan pengalaman pengguna terhadap variasi ponsel, konektivitas, dan ruang fisik lokal.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang strategi produk AR yang realistis untuk distribusi ponsel kelas menengah, pencahayaan tropis, dan kondisi jaringan Indonesia (Schmalstieg &amp; Höllerer, 2016).</p>
<h4>Poin bahasan</h4>
<p>Pengutamaan ukuran unduhan awal ramping (aset 3D diunduh bertahap sesuai kebutuhan); dukungan lantai keramik polos mengilap melalui Coaching UI jelas; ketahanan terhadap silau matahari siang dan ruangan sempit; penggunaan satuan meter/sentimeter.</p>
<h4>Definisi &amp; notasi</h4>
<p>Adaptasi lokal AR adalah penyesuaian parameter UX, ukuran aset, dan fallback pelacakan agar aplikasi tetap efektif pada karakteristik perangkat dan lingkungan dominan suatu wilayah (Schmalstieg &amp; Höllerer, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Estimasi waktu unduh model furnitur berukuran S MB pada kecepatan efektif v Mbps: t_dl = (S × 8) / v detik.</p>
<h4>Contoh &amp; latihan</h4>
<p>Satu model kursi AR berukuran 2,5 MB (20 megabit) pada jaringan seluler 4 Mbps selesai diunduh dalam 5,0 detik; bila aset dibiarkan 25 MB, pengguna harus menunggu 50 detik dan cenderung menutup aplikasi. Latihan: Hitung waktu unduh dalam detik untuk aset 3D berukuran 4,0 MB pada koneksi 8 Mbps.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas kajian pasar ritel atau regulasi perpajakan perdagangan elektronik.</p>
<h4>Keterkaitan</h4>
<p>Memadukan teknik kompresi aset Bab 18.E dengan pola produk e-commerce dan navigasi Bab 19.A–B.</p>
<h4>Kesalahan umum</h4>
<p>Mewajibkan unduhan paket 200 MB di awal pemasangan hanya untuk melihat satu buah katalog produk AR.</p>
</details>
<details open><summary><h3>E. Privasi Kamera, Izin Pengguna, dan Keselamatan Ruang Fisik</h3></summary>
<p><em>Menjaga kepercayaan pengguna terkait rekaman kamera serta mencegah kecelakaan saat berinteraksi sambil berjalan.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan prinsip privasi-sejak-desain (privacy by design) dan peringatan keselamatan fisik pada aplikasi AR ponsel (Schmalstieg &amp; Höllerer, 2016).</p>
<h4>Poin bahasan</h4>
<p>Permintaan izin kamera kontekstual sebelum sesi dimulai; pemrosesan citra di perangkat lokal (on-device) tanpa mengunggah video mentah pengguna tanpa persetujuan eksplisit; pengingat memperhatikan sekitar saat bernavigasi; perlindungan anak di bawah umur.</p>
<h4>Definisi &amp; notasi</h4>
<p>Privasi dan keselamatan AR adalah rangkaian kebijakan desain serta kontrol teknis yang melindungi data visual ruangan pengguna sekaligus meminimalkan risiko fisik saat menggunakan layar tembus kamera (Schmalstieg &amp; Höllerer, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Metrik minimalisasi data: rasio citra mentah yang meninggalkan perangkat idealnya 0% untuk pelacakan lokal; hanya deskriptor abstrak teranonimisasi yang dikirim bila memakai Cloud Anchors.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada aplikasi belanja furnitur rumah, seluruh deteksi lantai dan rendering berjalan 100% di dalam ponsel tanpa pernah mengirim tangkapan ruang tamu pengguna ke server eksternal. Latihan: Sebutkan berapa persen citra kamera mentah yang harus dikirim ke server untuk skenario deteksi bidang datar lokal dan jelaskan satu risiko jika aturan ini dilanggar.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas kepatuhan hukum perlindungan data pribadi secara pasal per pasal lintas yurisdiksi.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi kelayakan produksi aplikasi akhir sebelum evaluasi kualitas di Bab 20.</p>
<h4>Kesalahan umum</h4>
<p>Langsung menampilkan kotak dialog izin kamera begitu aplikasi dibuka tanpa menjelaskan manfaatnya, serta tidak memberi peringatan batas aman saat pengguna mundur.</p>
</details>
</details>

<details open><summary><h2>Bab 20: Proyek Akhir, Evaluasi Akurasi Registrasi, dan Katalog Referensi</h2></summary>
<p><strong>Catatan:</strong> Menyatukan seluruh materi ke dalam purwarupa AR teruji lengkap dengan protokol metrik dan rujukan primer resmi.</p>
<details open><summary><h3>A. Perancangan Purwarupa AR Terpadu (Marker-Based hingga Markerless)</h3></summary>
<p><em>Cetak biru proyek akhir yang menggabungkan pengenalan lokasi awal dan penempatan objek 3D presisi.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun arsitektur purwarupa aplikasi AR lengkap dengan pemilihan mode pelacakan, struktur adegan, dan alur UX akhir (Schmalstieg &amp; Höllerer, 2016).</p>
<h4>Poin bahasan</h4>
<p>Inisialisasi mode markerless untuk penempatan objek atau marker ArUco untuk referensi cepat; penerapan oklusi kedalaman dan shadow catcher; indikator status pelacakan dan tombol reset aman; target performa stabil 30–60 FPS.</p>
<h4>Definisi &amp; notasi</h4>
<p>Purwarupa AR terpadu adalah aplikasi fungsional yang mengintegrasikan pelacakan 6DoF, pemahaman permukaan, interaksi sentuh, dan penyesuaian pencahayaan dalam satu alur kerja koheren (Schmalstieg &amp; Höllerer, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Cakupan pengujian fungsi inti: S_fitur = (N_lulus / N_total) × 100%; purwarupa layak produksi bila mencapai minimal 90% skenario kritis lulus.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dari 10 skenario uji inti (izin kamera, deteksi lantai, hit-test, anchor, drag/rotate, oklusi, estimasi cahaya, relokalisasi, reset, graceful fallback), 9 skenario lulus penuh sehingga skor kesiapan 90%. Latihan: Hitung skor persentase kelulusan purwarupa apabila 11 dari 12 skenario uji inti berhasil dijalankan tanpa galat.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas proses pengajuan aplikasi ke Google Play Store atau Apple App Store secara administratif.</p>
<h4>Keterkaitan</h4>
<p>Menjadi puncak sintesis teknis dari Bab 1 hingga Bab 19.</p>
<h4>Kesalahan umum</h4>
<p>Menumpuk semua fitur eksperimental sekaligus tanpa mengunci kestabilan deteksi bidang dan anchor terlebih dahulu.</p>
</details>
<details open><summary><h3>B. Protokol Pengujian Akurasi Registrasi dan Drift Spasial</h3></summary>
<p><em>Mengukur secara objektif seberapa jauh objek AR bergeser dari titik fisik sebenarnya setelah pengguna berkeliling.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjalankan uji kuantitatif galat posisi (drift), galat sudut, dan galat dimensi pada lingkungan dalam ruang terkontrol (Azuma, 1997).</p>
<h4>Poin bahasan</h4>
<p>Penandaan titik acuan lantai menggunakan penggaris/meteran fisik; pencatatan posisi awal anchor dan posisi ulang setelah berjalan melingkar 10 m; perhitungan galat translasi absolut (cm) dan relatif (% lintasan); pengulangan minimal 3 kondisi pencahayaan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Akurasi registrasi AR adalah ukuran kedekatan posisi dan orientasi objek virtual terhadap posisi fisik target sebenarnya pada dunia nyata dalam satuan metrik dan sudut (Azuma, 1997).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Galat drift relatif terhadap panjang lintasan L: d_rel = (Δp / L) × 100%, dengan target yang baik di bawah 1,5% pada pelacakan VIO ponsel.</p>
<h4>Contoh &amp; latihan</h4>
<p>Setelah pengguna berjalan memutar sejauh 10,0 m lalu kembali ke titik awal, kaki kursi AR bergeser sebesar Δp = 0,09 m (9 cm) sehingga galat drift relatifnya 0,90% (memenuhi target di bawah 1,5%). Latihan: Hitung persentase galat drift relatif apabila pergeseran akhir terukur sebesar 18 cm pada lintasan uji sepanjang 15,0 m.</p>
<h4>Batas Cakupan</h4>
<p>Protokol uji lapangan sederhana tidak menggantikan peralatan motion capture optik presisi sub-milimeter.</p>
<h4>Keterkaitan</h4>
<p>Mengaplikasikan ulang metrik ATE dan RPE yang telah diperkenalkan pada Bab 7.E.</p>
<h4>Kesalahan umum</h4>
<p>Menilai akurasi registrasi hanya dari kesan visual di layar tanpa mengukur pergeseran fisik dengan meteran atau titik acuan tetap.</p>
</details>
<details open><summary><h3>C. Audit Pengalaman Pengguna, Ergonomi, dan Daftar Periksa Rilis</h3></summary>
<p><em>Evaluasi menyeluruh sebelum aplikasi AR dibagikan kepada pengguna nyata di beragam perangkat.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Melaksanakan uji kegunaan singkat (usability test) serta memverifikasi daftar periksa stabilitas memori, baterai, dan privasi (Schmalstieg &amp; Höllerer, 2016).</p>
<h4>Poin bahasan</h4>
<p>Kecepatan waktu pengguna menemukan cara menempatkan objek pertama kali (time-to-first-placement); kejelasan pesan Coaching UI; suhu perangkat setelah 10 menit pemakaian; tidak ada crash pada izin kamera ditolak.</p>
<h4>Definisi &amp; notasi</h4>
<p>Audit kesiapan rilis AR adalah evaluasi sistematis aspek fungsional, performa termal, ergonomi fisik, dan keamanan data sebelum peluncuran aplikasi (Schmalstieg &amp; Höllerer, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Waktu rerata penempatan pertama: T_avg = (1 / N) · Σ T_i; target UX yang baik untuk pemula umumnya T_avg &le; 12 detik.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dari 5 penguji baru dengan waktu penempatan pertama berturut-turut 8, 10, 12, 9, dan 11 detik, nilai reratanya adalah 50 / 5 = 10,0 detik (memenuhi target). Latihan: Hitung nilai rerata waktu penempatan pertama untuk 4 penguji yang mencatat waktu 14, 10, 12, dan 16 detik.</p>
<h4>Batas Cakupan</h4>
<p>Tidak mencakup survei kepuasan pasca-rilis skala ribuan pengguna atau analitik monetisasi.</p>
<h4>Keterkaitan</h4>
<p>Menyempurnakan aspek produk dan privasi dari Bab 18.F dan Bab 19.E.</p>
<h4>Kesalahan umum</h4>
<p>Melewatkan skenario pengujian pengguna yang menolak izin kamera atau memutar layar di tengah sesi aktif.</p>
</details>
<details open><summary><h3>D. Ringkasan Batas Cakupan dan Jembatan ke Buku 35–37</h3></summary>
<p><em>Memetakan posisi pengetahuan Buku 34 dalam rangkaian besar rumpun Realitas Virtual dan Tertambah.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengidentifikasi materi lanjutan yang berada di luar cakupan buku ini agar pembaca dapat memilih referensi kelanjutan yang tepat (Schmalstieg &amp; Höllerer, 2016).</p>
<h4>Poin bahasan</h4>
<p>Kembali ke Buku 33 untuk perangkat keras headset VR, optik Fresnel/pancake, dan pencegahan cybersickness; lanjut ke Buku 35 untuk implementasi WebXR, A-Frame, dan Three.js di peramban; lanjut ke Buku 36 untuk studi kasus medis, pendidikan, dan industri; lanjut ke Buku 37 untuk Metaverse dan NFT.</p>
<h4>Definisi &amp; notasi</h4>
<p>Peta kesinambungan kurikulum menjelaskan pembagian batas teknis antar-buku dalam cabang yang sama agar tidak terjadi tumpang tindih atau celah kompetensi (Schmalstieg &amp; Höllerer, 2016).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Proporsi pencapaian rumpun apabila Buku 33 dan 34 tuntas dari total 5 buku (Buku 33–37): 2 / 5 = 40% cakupan rumpun VR/AR.</p>
<h4>Contoh &amp; latihan</h4>
<p>Setelah menyelesaikan Buku 34 tentang pelacakan marker, markerless, dan SLAM ponsel, pengembang yang ingin mendistribusikan pengalaman AR tanpa instalasi aplikasi di Play Store dapat langsung melanjutkan ke Buku 35 (WebXR). Latihan: Hitung persentase penyelesaian rumpun VR/AR (total 5 buku: Buku 33–37) apabila seorang pembaca telah menuntaskan Buku 33, 34, dan 35.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas ulang rincian teknis dari Buku 33 maupun kode WebXR dari Buku 35.</p>
<h4>Keterkaitan</h4>
<p>Menjaga konsistensi batas cakupan dokumen yang ditetapkan sejak Daftar Bab Buku 34.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap materi ARCore dan ARKit sudah mencakup keseluruhan standar WebXR peramban tanpa mempelajari lapisan API browser tersendiri.</p>
</details>
<details open><summary><h3>E. Katalog 8 Referensi Primer Terverifikasi</h3></summary>
<p><em>Daftar lengkap delapan buku teks, makalah ilmiah ber-DOI, dan dokumentasi resmi yang menjadi landasan teori seluruh bab.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyajikan delapan rujukan primer terverifikasi untuk penelusuran lanjutan teori geometri visi, SLAM, deteksi marker, estimasi kedalaman, serta SDK AR ponsel (Schmalstieg &amp; Höllerer, 2016).</p>
<h4>Poin bahasan</h4>
<p>(1) Schmalstieg, D., &amp; Höllerer, T. (2016). Augmented Reality: Principles and Practice. Addison-Wesley Professional, ISBN 978-0-321-88357-5. (2) Azuma, R. T. (1997). A Survey of Augmented Reality. Presence: Teleoperators and Virtual Environments, 6(4), 355–385, DOI 10.1162/pres.1997.6.4.355. (3) Campos, C., Elvira, R., Gómez Rodríguez, J. J., Montiel, J. M. M., &amp; Tardós, J. D. (2021). ORB-SLAM3: An Accurate Open-Source Library for Visual, Visual-Inertial and Multi-Map SLAM. IEEE Transactions on Robotics, DOI 10.1109/TRO.2021.3075644. (4) Garrido-Jurado, S., Muñoz-Salinas, R., Madrid-Cuevas, F. J., &amp; Marín-Jiménez, M. J. (2014). Automatic generation and detection of highly reliable fiducial markers under occlusion (ArUco). Pattern Recognition, 47(6), 2280–2292. (5) Hartley, R., &amp; Zisserman, A. (2004). Multiple View Geometry in Computer Vision (ed. ke-2). Cambridge University Press, ISBN 978-0-521-54051-3, DOI 10.1017/CBO9780511811685. (6) Szeliski, R. (2022). Computer Vision: Algorithms and Applications (ed. ke-2). Springer Nature, ISBN 978-3-030-34372-9. (7) Valentin, J., Kowdle, A., et al. (2018). Depth from Motion for Smartphone AR. ACM Transactions on Graphics (SIGGRAPH Asia 2018), DOI 10.1145/3272127.3275041. (8) Google ARCore &amp; Apple ARKit Docs (2024–2026). Dokumentasi resmi ARCore Depth API, Cloud Anchors, Geospatial Depth (developers.google.com/ar) dan Apple ARKit ARWorldTrackingConfiguration / Scene Reconstruction (developer.apple.com/documentation/arkit).</p>
<h4>Definisi &amp; notasi</h4>
<p>Referensi primer terverifikasi adalah publikasi ilmiah, buku teks standar akademik, atau dokumentasi resmi vendor SDK yang identitas bibliografisnya telah diperiksa langsung (Azuma, 1997).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Distribusi komposisi 8 rujukan primer: 3 buku teks standar (37,5%), 4 makalah ilmiah inti (50,0%), dan 1 pasangan dokumentasi resmi SDK (12,5%).</p>
<h4>Contoh &amp; latihan</h4>
<p>Saat mengaudit klaim matematis triangulasi dan homografi di Bab 3 dan Bab 6, pembaca dapat merujuk langsung ke buku teks Hartley &amp; Zisserman (2004) yang memiliki DOI 10.1017/CBO9780511811685. Latihan: Hitung persentase komposisi makalah ilmiah dari total 8 referensi primer apabila 2 referensi buku teks juga dihitung bersama 4 makalah ilmiah (total 6 dari 8 sumber akademik cetak/jurnal).</p>
<h4>Batas Cakupan</h4>
<p>Tidak mencantumkan artikel blog tak tertelaah sejawat atau tautan forum tanpa validasi penerbit resmi.</p>
<h4>Keterkaitan</h4>
<p>Menjadi daftar pustaka terpadu yang dikutip di seluruh 101 subbab Blueprint Buku 34.</p>
<h4>Kesalahan umum</h4>
<p>Mengutip nomor ISBN, tahun terbit, atau DOI secara perkiraan tanpa memverifikasi kecocokan sumber aslinya.</p>
</details>
</details>

