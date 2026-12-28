<h1>Blueprint Buku 33 — VR: Perangkat, Pelacakan 6DoF, dan Desain Kenyamanan</h1>

<h2>Daftar Bab Buku 33</h2>
<p><strong>Batas Cakupan:</strong> Realitas Virtual (headset standalone seperti Quest dan PC VR; optik Fresnel dan pancake; layar dan persistence; pelacakan 6DoF inside-out/outside-in, IMU, sensor fusion; rendering stereoskopik dan reprojection; interaksi dan audio spasial; kenyamanan: motion sickness, cybersickness, VAC, comfort mode, SSQ; standar OpenXR 1.1; pola aplikasi game, training, terapi secara arsitektur teknis; konteks industri VR lokal Indonesia). TIDAK membahas AR markerless/ARCore/ARKit (dibahas di Buku 34), TIDAK membahas WebXR di browser (dibahas di Buku 35), TIDAK mengulas studi kasus domain luas medis/pendidikan/industri (dibahas di Buku 36), dan TIDAK membahas Metaverse/NFT (dibahas di Buku 37).</p>

<details open><summary><h2>Bab 1: Fondasi Realitas Virtual dan Arsitektur Sistem Imersif</h2></summary>
<p><strong>Catatan:</strong> Memperkenalkan definisi formal Realitas Virtual, konsep imersi dan kehadiran (presence), taksonomi derajat kebebasan, serta blok arsitektur perangkat keras-lunak VR.</p>
<details open><summary><h3>A. Definisi Virtual Reality dan Kontinum Realitas-Virtualitas</h3></summary>
<p><strong>Catatan:</strong> Memetakan posisi VR penuh di antara lingkungan fisik nyata dan realitas campuran.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu membedakan VR, AR, dan MR secara teknis berdasarkan sumber stimulasi visual serta tingkat oklusi dunia fisik.</p>
<h4>Poin bahasan</h4>
<p>Stimulasi sensorik buatan tertutup; isolasi pandangan eksternal pada HMD; pembedaan VR dari AR passthrough; definisi operasional sistem VR (LaValle, 2023).</p>
<h4>Definisi &amp; notasi</h4>
<p>Virtual Reality (VR) adalah teknik menghasilkan stimulasi buatan terkoordinasi yang membuat otak pengguna merasa berada dalam lingkungan sintetik interaktif.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rasio oklusi fisik O = luas_FOV_tertutup / luas_FOV_total. Pada HMD VR tertutup penuh, O = 100%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Seorang pengguna memakai headset VR tertutup penuh yang mengganti 100% bidang pandang 110 derajat horizontal dengan ruang simulasi penerbangan, sementara headset MR passthrough menampilkan 65% objek virtual di atas latar fisik (O = 65%). Latihan: Tentukan nilai rasio oklusi O jika jendela virtual menutupi 72 derajat dari bidang pandang total 120 derajat.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas sistem AR optik see-through atau ARCore/ARKit yang dikaji di Buku 34.</p>
<h4>Keterkaitan</h4>
<p>Menjadi pijakan awal seluruh bab perangkat keras, pelacakan, dan kenyamanan VR.</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan video 360 derajat pasif dengan pengalaman VR 6DoF interaktif penuh.</p>
</details>
<details open><summary><h3>B. Imersi, Place Illusion (PI), dan Plausibility Illusion (Psi)</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan kerangka teoretis Mel Slater mengenai faktor teknis dan psikologis yang memicu respons realistis pengguna di VR.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu membedakan imersi objektif sistem dari pengalaman subjektif kehadiran (PI dan Psi).</p>
<h4>Poin bahasan</h4>
<p>Imersi sebagai sifat teknis perangkat; Place Illusion (sensasi berada di tempat nyata); Plausibility Illusion (sensasi kejadian benar-benar terjadi); sensorimotor contingencies (Slater, 2009).</p>
<h4>Definisi &amp; notasi</h4>
<p>Place Illusion (PI) adalah ilusi spasial keberadaan di lingkungan virtual. Plausibility Illusion (Psi) adalah ilusi kredibilitas peristiwa virtual.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Respons realistis tercapai ketika kedua indikator ambang PI dan Psi terpenuhi bersama dalam satu skenario interaksi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dalam simulasi jembatan tinggi VR, resolusi 25 PPD dan pelacakan 6DoF stabil menghasilkan PI tinggi (skor kuesioner 6,1 dari 7), sedangkan hembusan angin dan getaran papan virtual memperkuat Psi (skor 5,8 dari 7) sehingga denyut jantung pengguna naik dari 72 bpm menjadi 96 bpm (+33,3%). Latihan: Hitung persentase kenaikan denyut jantung bila seorang pengguna naik dari 68 bpm menjadi 85 bpm saat mengalami skenario ketinggian VR.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas studi klinis terapi fobia mendalam karena dikaji pada Buku 36.</p>
<h4>Keterkaitan</h4>
<p>Menjelaskan alasan latensi rendah (Bab 12) dan audio spasial (Bab 14) wajib menjaga PI.</p>
<h4>Kesalahan umum</h4>
<p>Mengira grafis fotorealistis otomatis menghasilkan Psi tinggi meskipun respons fisika dan interaksi benda virtual terasa patah-patah.</p>
</details>
<details open><summary><h3>C. Derajat Kebebasan: 3DoF dibanding 6DoF</h3></summary>
<p><strong>Catatan:</strong> Membedakan pelacakan rotasi kepala saja dari pelacakan rotasi sekaligus translasi posisi di ruang 3D.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu mengidentifikasi sumbu rotasi (pitch, yaw, roll) dan sumbu translasi (X, Y, Z) serta dampak ketiadaan translasi terhadap kenyamanan.</p>
<h4>Poin bahasan</h4>
<p>3DoF rotasi (pitch, yaw, roll); tambahan 3DoF translasi (maju-mundur, kiri-kanan, atas-bawah); efek parallax saat kepala bergeser; risiko mual pada headset 3DoF (LaValle, 2023).</p>
<h4>Definisi &amp; notasi</h4>
<p>6DoF (Six Degrees of Freedom) menyatakan kemampuan sistem melacak penuh orientasi 3 sumbu dan posisi 3 sumbu objek di ruang 3D.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ruang konfigurasi pose SE(3) = R^3 x SO(3) memiliki tepat 6 parameter bebas.</p>
<h4>Contoh &amp; latihan</h4>
<p>Ketika pengguna duduk diam lalu menggeser tubuh ke kiri sejauh 0,25 m untuk mengintip di balik pilar virtual, sistem 6DoF menghitung pergeseran paralaks sebesar atan(0,25 / 1,5) = 9,46 derajat untuk objek berjarak 1,5 m. Headset 3DoF gagal memperbarui posisi ini sehingga menimbulkan sensasi dunia ikut menempel pada wajah. Latihan: Hitung sudut paralaks (derajat) saat pengguna menggeser kepala 0,30 m ke samping untuk melihat objek pada jarak 2,0 m.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas manipulasi kinematika robot lengan 7DoF.</p>
<h4>Keterkaitan</h4>
<p>Menjadi pengantar bagi matematika pose Bab 6 dan arsitektur pelacakan Bab 8–9.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan aplikasi simulasi berdiri/berjalan pada perangkat 3DoF yang tidak melacak perpindahan fisik tubuh.</p>
</details>
<details open><summary><h3>D. Arsitektur End-to-End Sistem VR</h3></summary>
<p><strong>Catatan:</strong> Memetakan alur data dari sensor fisik hingga tampilan optik ke retina dalam satu siklus tertutup.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu memetakan komponen sensor, prosesor pelacakan, engine 3D, compositor, layar, dan optik dalam satu diagram blok mental.</p>
<h4>Poin bahasan</h4>
<p>Loop persepsi-aksi tertutup; pembacaan IMU dan kamera; simulasi fisika/logika; rendering stereoskopik; distorsi lensa dan timewarp; umpan balik haptik/audio (Jerald, 2015).</p>
<h4>Definisi &amp; notasi</h4>
<p>Motion-to-Photon (MTP) latency adalah jeda waktu total sejak gerakan fisik kepala terjadi hingga piksel yang sesuai memancarkan cahaya di layar HMD.</p>
<h4>Rumus &amp; prosedur</h4>
<p>T_MTP = t_sensor + t_tracking + t_app + t_render + t_compositor + t_display.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika t_sensor = 1,0 ms, t_tracking = 2,5 ms, t_app = 3,0 ms, t_render = 6,5 ms, t_compositor = 2,0 ms, dan t_display = 3,5 ms, maka total T_MTP = 18,5 ms (memenuhi target kenyamanan kurang dari 20 ms). Latihan: Hitung total T_MTP jika t_render meningkat menjadi 11,0 ms dan tentukan selisihnya dari ambang batas 20,0 ms.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas perancangan papan sirkuit PCB headset secara elektronik.</p>
<h4>Keterkaitan</h4>
<p>Menjadi cetak biru untuk pendalaman rendering Bab 11 dan reprojection Bab 12.</p>
<h4>Kesalahan umum</h4>
<p>Hanya mengukur waktu render GPU sebagai latensi VR tanpa menghitung jeda sensor, compositor, dan scanout layar.</p>
</details>
<details open><summary><h3>E. Tantangan Rekayasa dan Sejarah Singkat Headset Modern</h3></summary>
<p><strong>Catatan:</strong> Merangkum lompatan teknis dari prototipe laboratorium menuju headset konsumen mandiri beresolusi tinggi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu mengevaluasi evolusi spesifikasi resolusi, berat, latensi, dan harga dari era 1990-an hingga headset generasi terkini.</p>
<h4>Poin bahasan</h4>
<p>Konsep Ultimate Display Ivan Sutherland; transisi dari headset tertambat PC berat ke standalone all-in-one; faktor kunci keberhasilan: refresh rate tinggi, optik ringkas, dan harga terjangkau (LaValle, 2023).</p>
<h4>Definisi &amp; notasi</h4>
<p>Sweet spot ergonomis adalah kombinasi bobot ringan, distribusi seimbang, resolusi tajam, dan kebebasan tanpa kabel untuk pemakaian nyaman di atas 30 menit.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kerapatan piksel sudut (PPD) rata-rata = resolusi_horizontal_mata / FOV_horizontal_derajat.</p>
<h4>Contoh &amp; latihan</h4>
<p>Headset generasi 2016 memiliki resolusi 1.080 piksel lebar pada FOV 90 derajat sehingga hanya mencapai 12,0 PPD. Headset modern seperti Meta Quest 3 (2.064 piksel lebar pada sekitar 110 derajat) mencapai puncak 25 PPD di tengah bidang pandang. Latihan: Hitung rata-rata PPD horizontal untuk headset dengan resolusi 1.832 piksel per mata dan FOV horizontal 96 derajat.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas sejarah media sinema 3D anaglyph di luar konteks VR.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi analisis hardware standalone vs PC VR pada Bab 5.</p>
<h4>Kesalahan umum</h4>
<p>Menilai kelayakan headset modern hanya dari spesifikasi mentah tahun rilis tanpa mempertimbangkan optik dan kenyamanan strap.</p>
</details>
</details>

<details open><summary><h2>Bab 2: Persepsi Visual, Stereoskopi, dan Ruang Warna HMD</h2></summary>
<p><strong>Catatan:</strong> Membahas mekanisme penglihatan binokular manusia, perhitungan disparitas stereo, jarak antar-pupil (IPD), dan kepekaan warna pada layar dekat mata.</p>
<details open><summary><h3>A. Mekanisme Penglihatan Binokular dan Isyarat Kedalaman</h3></summary>
<p><strong>Catatan:</strong> Menguraikan gabungan isyarat monokular dan binokular yang dipakai otak membangun persepsi kedalaman 3D.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu mengklasifikasikan isyarat kedalaman fisiologis dan piktorial serta memahami perannya pada jarak dekat vs jauh.</p>
<h4>Poin bahasan</h4>
<p>Isyarat monokular (oklusi, perspektif, bayangan, motion parallax); isyarat binokular (disparitas retina, vergensi); akomodasi mata; efektivitas stereopsis terutama di jarak kurang dari 10 m (LaValle, 2023).</p>
<h4>Definisi &amp; notasi</h4>
<p>Stereopsis adalah persepsi kedalaman tiga dimensi yang muncul dari penggabungan dua citra retina yang sedikit berbeda akibat jarak horizontal kedua mata.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Sudut konvergensi theta (radian) sekitar IPD / d, dengan d jarak pandang objek (meter).</p>
<h4>Contoh &amp; latihan</h4>
<p>Bagi pengguna dengan IPD 64 mm (0,064 m) yang memandang tombol virtual pada jarak 0,80 m, sudut konvergensi mata adalah 0,064 / 0,80 = 0,08 rad (sekitar 4,58 derajat). Untuk objek di jarak 8,0 m, sudutnya turun menjadi 0,46 derajat. Latihan: Hitung sudut konvergensi (radian dan derajat) untuk pengguna ber-IPD 62 mm saat memandang objek berjarak 0,50 m.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas patologi oftalmologi strabismus atau ambliopia secara klinis.</p>
<h4>Keterkaitan</h4>
<p>Menjadi dasar teoretis kamera stereoskopik Bab 11 dan konflik vergensi-akomodasi Bab 15.</p>
<h4>Kesalahan umum</h4>
<p>Menumpuk objek antarmuka (UI) terlalu dekat pada jarak kurang dari 0,4 m sehingga memicu kelelahan mata tajam.</p>
</details>
<details open><summary><h3>B. Geometri Stereoskopik dan Perhitungan Disparitas</h3></summary>
<p><strong>Catatan:</strong> Menghitung pergeseran horizontal antara citra mata kiri dan kanan pada bidang layar virtual.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu menghitung disparitas layar dari jarak objek dan memahami batas zona fusi Panum.</p>
<h4>Poin bahasan</h4>
<p>Proyeksi asimetris (off-axis frustum) vs toe-in yang salah; disparitas positif (jauh) dan negatif (dekat); batas fusi binokular (LaViola et al., 2017).</p>
<h4>Definisi &amp; notasi</h4>
<p>Disparitas horizontal d_x adalah selisih koordinat x proyeksi suatu titik 3D di citra mata kiri dikurangi mata kanan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>d_x = f x IPD / Z, dengan f panjang fokus efektif (piksel) dan Z kedalaman objek (meter).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada kamera VR dengan f = 900 piksel dan IPD = 0,064 m, sebuah cangkir di jarak Z = 1,0 m memiliki disparitas d_x = 900 x 0,064 / 1,0 = 57,6 piksel. Untuk gunung di jarak Z = 100 m, disparitas menyusut menjadi 0,58 piksel (hampir nol). Latihan: Hitung disparitas layar d_x (piksel) untuk objek pada jarak Z = 2,4 m jika f = 960 piksel dan IPD = 0,065 m.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas algoritma estimasi stereo depth matching dari foto kamera.</p>
<h4>Keterkaitan</h4>
<p>Diterapkan langsung pada konfigurasi dua kamera render stereoskopik Bab 11.A.</p>
<h4>Kesalahan umum</h4>
<p>Memiringkan kamera kiri dan kanan saling menghadap (toe-in) yang menciptakan disparitas vertikal memicu sakit kepala.</p>
</details>
<details open><summary><h3>C. Interpupillary Distance (IPD) dan Penyesuaian Eye Box</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan pengaruh keselarasan jarak antar-lensa headset dengan jarak pupil pengguna terhadap ketajaman dan distorsi skala dunia.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu menghitung kesalahan skala persepsi bila IPD perangkat lunak tidak cocok dengan IPD fisik pengguna.</p>
<h4>Poin bahasan</h4>
<p>Distribusi populasi IPD dewasa (sekitar 55–75 mm); penyetelan mekanis vs perangkat lunak; lebar eye box lensa pancake pada Meta Quest 3 (Meta Quest 3 Specs, 2025).</p>
<h4>Definisi &amp; notasi</h4>
<p>Eye box adalah area spasial di belakang lensa tempat mata pengguna masih dapat melihat seluruh layar dengan tajam tanpa vinyet atau blur tepi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Faktor skala semu S = IPD_kamera_virtual / IPD_pengguna.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika aplikasi menetapkan IPD tetap 68 mm bagi pengguna dengan IPD fisik 58 mm, faktor skala semu S = 68 / 58 = 1,17 sehingga ruangan virtual terasa sekitar 17% lebih kecil (efek miniatur) dan jarak terasa terlalu dekat. Meta Quest 3 menyediakan penyetelan kontinu untuk rentang IPD luas agar eye box tetap selaras. Latihan: Hitung faktor skala semu S apabila IPD virtual 60 mm dipakai oleh pengguna ber-IPD 72 mm.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas pembuatan lensa resep korektif (prescription insert) secara optik.</p>
<h4>Keterkaitan</h4>
<p>Terhubung dengan perancangan optik pancake pada Bab 3.</p>
<h4>Kesalahan umum</h4>
<p>Mengunci nilai IPD virtual hardcoded 63 mm di dalam engine game alih-alih membaca nilai dari runtime OpenXR.</p>
</details>
<details open><summary><h3>D. Bidang Pandang (FoV) Monokular, Binokular, dan Overlap Stereo</h3></summary>
<p><strong>Catatan:</strong> Menganalisis hubungan antara bidang pandang tiap mata, wilayah tumpang tindih stereoskopik, dan rasa terkurung (teropong).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu menghitung FOV total gabungan dan persentase wilayah stereo overlap dari sudut horizontal tiap mata.</p>
<h4>Poin bahasan</h4>
<p>FOV monokular asimetris (lebih lebar ke arah pelipis); FOV binokular gabungan; pentingnya stereo overlap tinggi agar tidak muncul bayangan tepi hidung; spesifikasi Quest 3 110° x 96° (Meta Quest 3 Specs, 2025).</p>
<h4>Definisi &amp; notasi</h4>
<p>Stereo overlap adalah wilayah tengah bidang pandang yang dapat dilihat secara simultan oleh kedua mata sehingga mendukung persepsi stereoskopik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>FOV_binokular = 2 x FOV_monokular - FOV_overlap. Persentase overlap = FOV_overlap / FOV_binokular x 100%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Misalkan setiap mata memiliki FOV horizontal 95 derajat dan FOV binokular total terukur 110 derajat. Maka wilayah stereo overlap = 2(95) - 110 = 80 derajat, atau 80 / 110 = 72,7% dari seluruh pandangan horizontal. Latihan: Hitung FOV binokular total dan persentase overlap jika FOV monokular 92 derajat dan overlap diketahui 74 derajat.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas desain headset ultra-wide 200 derajat bersegmen khusus industri.</p>
<h4>Keterkaitan</h4>
<p>Memengaruhi perhitungan kebutuhan kepadatan piksel (PPD) pada Bab 4.</p>
<h4>Kesalahan umum</h4>
<p>Mengurangi stereo overlap terlalu ekstrem demi memamerkan angka FOV horizontal besar yang justru melemahkan kedalaman 3D.</p>
</details>
<details open><summary><h3>E. Kecerahan, Kontras, dan Persepsi Warna di Lingkungan Gelap</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan kebutuhan kalibrasi gamma sRGB, kontras hitam lokal, dan keterbatasan panel LCD dibanding OLED di dalam HMD.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu membandingkan rasio kontras serta efek adaptasi gelap mata saat melihat adegan malam di VR.</p>
<h4>Poin bahasan</h4>
<p>Perbedaan rasio kontras OLED vs Fast-Switch LCD; efek mura pada adegan gelap; pencahayaan nits HMD di balik lensa pancake; konsistensi ruang warna linear saat rendering (Jerald, 2015).</p>
<h4>Definisi &amp; notasi</h4>
<p>Rasio kontras C = L_maks / L_min dengan L luminansi dalam satuan candela per meter persegi (nits).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Efisiensi transmisi optik: L_mata = L_panel x T_optik.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah panel LCD memancarkan kecerahan puncak 800 nits. Karena susunan lensa pancake memantulkan dan menyerap sebagian cahaya (transmisi efektif T_optik = 12%), kecerahan yang sampai ke mata adalah L_mata = 800 x 0,12 = 96 nits—masih sangat nyaman karena lingkungan dalam HMD kedap cahaya luar. Latihan: Hitung kecerahan efektif di mata jika panel micro-OLED menghasilkan 2.500 nits melalui lensa pancake dengan transmisi 10%.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas teori fotometri LED atau produksi panel semikonduktor display.</p>
<h4>Keterkaitan</h4>
<p>Berkaitan langsung dengan efisiensi cahaya optik pancake pada Bab 3.B.</p>
<h4>Kesalahan umum</h4>
<p>Merender tekstur dan pencahayaan VR pada mode gamma alih-alih linear color space sehingga bayangan tampak pecah dan pudar.</p>
</details>
</details>

<details open><summary><h2>Bab 3: Optik Headset VR: Fresnel, Pancake, dan Distorsi Lensa</h2></summary>
<p><strong>Catatan:</strong> Membahas prinsip pembiasan lensa dekat mata, perbandingan fisik Fresnel dan pancake, serta kompensasi distorsi dan aberasi kromatik oleh GPU.</p>
<details open><summary><h3>A. Fungsi Lensa Pembesar dan Lensa Fresnel pada VR</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan mengapa mata manusia tidak dapat fokus langsung pada layar sejauh 4–5 cm tanpa bantuan lensa pemfokus.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu menghitung jarak citra virtual dan pembesaran angular dari persamaan lensa tipis sederhana.</p>
<h4>Poin bahasan</h4>
<p>Batas titik dekat mata manusia (~25 cm); penempatan panel mendekati titik fokus lensa f untuk menciptakan citra virtual di jarak nyaman 1,5–2 m; pengurangan bobot dengan alur konsentris Fresnel; kelemahan god rays (LaValle, 2023).</p>
<h4>Definisi &amp; notasi</h4>
<p>Focal distance (jarak fokus optik) adalah jarak semu layar virtual yang mengharuskan mata berakomodasi secara nyaman.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1/f = 1/s_o + 1/s_i, dengan s_o jarak panel ke lensa dan s_i jarak bayangan virtual (negatif).</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah lensa HMD memiliki panjang fokus f = 40 mm. Jika panel layar ditempatkan pada s_o = 39,2 mm di depan lensa, maka 1/s_i = 1/40 - 1/39,2 = -0,00051 mm^-1 sehingga s_i = -1.960 mm (citra virtual nyaman di jarak 1,96 m). Latihan: Hitung jarak citra virtual s_i (meter) jika lensa memiliki f = 50 mm dan panel berada pada s_o = 48,5 mm.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas fabrikasi cetakan mikro-optik polimer.</p>
<h4>Keterkaitan</h4>
<p>Menentukan jarak akomodasi tetap yang memicu konflik VAC pada Bab 15.B.</p>
<h4>Kesalahan umum</h4>
<p>Menempatkan layar tepat melebihi titik fokus f sehingga bayangan menjadi terbalik dan kabur.</p>
</details>
<details open><summary><h3>B. Optik Pancake (Polarisasi Lipat) dan Keunggulannya</h3></summary>
<p><strong>Catatan:</strong> Menguraikan bagaimana lintasan cahaya terlipat di antara polarisator reflektif menghasilkan headset ramping bertepi sangat tajam.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu membandingkan ketebalan tumpukan optik, kejernihan tepi, serta efisiensi cahaya lensa pancake dibanding Fresnel.</p>
<h4>Poin bahasan</h4>
<p>Prinsip optical folding melalui quarter-wave plate dan half-mirror; pengurangan ketebalan bodi sekitar 40% pada Quest 3; peningkatan ketajaman tepi FOV (~70% lebih tajam dibanding Fresnel Quest 2); konsekuensi kehilangan cahaya 85–90% (Meta Quest 3 Specs, 2025).</p>
<h4>Definisi &amp; notasi</h4>
<p>Lensa pancake adalah susunan optik terpolarisasi yang memantulkan cahaya bolak-balik di dalam ruang tipis sehingga jalur optik fisik lebih pendek dari panjang fokus efektifnya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Faktor pemadatan = panjang_lintasan_optik / ketebalan_fisik_lensa.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada headset Fresnel lama, jarak panel ke lensa mencapai sekitar 42 mm. Dengan pelipatan 3 lintasan di dalam lensa pancake, ketebalan tumpukan optik menyusut menjadi sekitar 18 mm (penghematan ruang 57,1%) sehingga momen puntir di leher pengguna berkurang signifikan. Latihan: Jika panjang jalur optik efektif 45 mm dipadatkan menjadi ketebalan fisik 15 mm, hitung faktor pemadatan dan persentase pengurangan ketebalan.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas fisika kristal cair polarisator atau desain antireflection coating nano.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi analisis spesifikasi Quest 3 pada Bab 5.A.</p>
<h4>Kesalahan umum</h4>
<p>Mengasumsikan efisiensi energi baterai lensa pancake setara Fresnel padahal panel harus didorong jauh lebih terang.</p>
</details>
<details open><summary><h3>C. Distorsi Pincushion dan Pre-Distortion Barrel pada GPU</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan cara GPU menerapkan lengkungan terbalik agar citra yang melewati lensa tampak lurus sempurna bagi mata.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu menerapkan model polinomial radial Brown-Conrady untuk menghitung koordinat pre-distortion barrel.</p>
<h4>Poin bahasan</h4>
<p>Penyebab pincushion distortion pada lensa sudut lebar; pra-distorsi barrel di tahap compositor GPU; oversampling render target (~1,2–1,4x) agar tengah layar tetap tajam (LaValle, 2023).</p>
<h4>Definisi &amp; notasi</h4>
<p>Barrel distortion mengerutkan piksel ke arah tengah di sudut layar guna membatalkan tarikan pincushion dari lensa fisik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>r_d = r x (1 + k_1 x r^2 + k_2 x r^4), dengan r jarak ternormalisasi dari pusat lensa.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada sudut pandang r = 0,80 dengan koefisien barrel k_1 = -0,22 dan k_2 = 0,05, jari-jari terdistorsi menjadi r_d = 0,80 x (1 - 0,22(0,64) + 0,05(0,4096)) = 0,80 x 0,8797 = 0,704. Latihan: Hitung nilai r_d untuk r = 0,60 dengan koefisien k_1 = -0,25 dan k_2 = 0,04.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas kalibrasi matriks kamera fisheye photogrammetry.</p>
<h4>Keterkaitan</h4>
<p>Diterapkan tepat di tahap akhir compositor rendering pada Bab 11.D.</p>
<h4>Kesalahan umum</h4>
<p>Melewatkan tahap pre-distortion barrel sehingga garis lurus arsitektur melengkung mengganggu kenyamanan.</p>
</details>
<details open><summary><h3>D. Aberasi Kromatik Lateral dan Koreksi Kanal Warna</h3></summary>
<p><strong>Catatan:</strong> Menganalisis pemisahan spektrum merah, hijau, dan biru di tepi lensa serta cara shader compositor menyatukannya kembali.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu menjelaskan penyebab pembiasan berbeda tiap panjang gelombang dan merancang faktor skala koreksi kanal R/G/B.</p>
<h4>Poin bahasan</h4>
<p>Indeks bias kaca/polimer berbeda untuk panjang gelombang merah, hijau, biru; kemunculan pinggiran pelangi di tepi FOV; sampling koordinat UV terpisah per kanal di shader distorsi (LaValle, 2023).</p>
<h4>Definisi &amp; notasi</h4>
<p>Aberasi kromatik lateral adalah ketidakselarasan posisi radial bayangan kanal R, G, dan B akibat sifat dispersi optik lensa.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Skala koreksi radial: r_R = s_R x r_G, r_B = s_B x r_G terhadap pusat optik lensa.</p>
<h4>Contoh &amp; latihan</h4>
<p>Bila pada tepi layar (r_G = 1.000 piksel) sinar merah bergeser keluar +4 piksel dan sinar biru bergeser masuk -5 piksel, maka shader mengambil sampel merah dengan skala s_R = 996/1.000 = 0,996 dan biru dengan s_B = 1.005/1.000 = 1,005 sehingga ketiga warna kembali bertemu tepat. Latihan: Tentukan faktor skala koreksi s_R dan s_B jika pada radius r_G = 800 piksel terdapat pergeseran merah +3 piksel dan biru -4 piksel.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas perancangan lensa doublet akromatik laboratorium.</p>
<h4>Keterkaitan</h4>
<p>Menyatu dengan shader distorsi pada Bab 3.C.</p>
<h4>Kesalahan umum</h4>
<p>Menaruh teks kontras tinggi putih di ujung tepi FOV lensa Fresnel tanpa koreksi aberasi kromatik.</p>
</details>
<details open><summary><h3>E. Mekanisme Kalibrasi Optik dan Verifikasi Profil Lensa</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan bagaimana produsen HMD mengukur koefisien distorsi setiap unit dan meneruskannya ke runtime OpenXR.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu merancang prosedur pengujian visual distorsi menggunakan pola grid (checkerboard/kisi lurus) di dalam headset.</p>
<h4>Poin bahasan</h4>
<p>Pemetaan titik uji kamera robotik; penyimpanan profil kalibrasi di EEPROM/firmware headset; efek kesalahan profil pada pergeseran garis saat menoleh (swim effect) (Jerald, 2015).</p>
<h4>Definisi &amp; notasi</h4>
<p>Pupil swim adalah efek distorsi gelombang halus ketika mata berputar mengamati tepi layar karena ketidaksempurnaan pemetaan distorsi optik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Galat angular rata-rata E_ang = (1/N) x sum|theta_ukur - theta_ideal| dalam satuan arcminute.</p>
<h4>Contoh &amp; latihan</h4>
<p>Hasil uji kisi 100 titik menunjukkan simpangan sudut rata-rata 0,08 derajat atau 4,8 arcminute setelah koreksi polinomial orde 4. Saat profil kalibrasi pabrik di-reset salah, galat melonjak ke 22 arcminute yang langsung memicu pusing saat pengguna memutar kepala. Latihan: Konversikan galat angular 0,15 derajat menjadi satuan arcminute (1 derajat = 60 arcminute).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas sistem robotik lini perakitan massal di pabrik.</p>
<h4>Keterkaitan</h4>
<p>Menjamin stabilitas spasial sebelum masuk ke pelacakan 6DoF pada Bab 8–9.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan parameter distorsi tetap satu model untuk model headset berbeda dengan jarak lensa berlainan.</p>
</details>
</details>

<details open><summary><h2>Bab 4: Layar VR, Resolusi PPD, Refresh Rate, dan Persistence</h2></summary>
<p><strong>Catatan:</strong> Membahas karakteristik panel tampilan dekat mata seperti kepadatan piksel sudut, efek screen-door, laju penyegaran tinggi, dan teknik low persistence.</p>
<details open><summary><h3>A. Pixels Per Inch (PPI) dibanding Pixels Per Degree (PPD)</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan mengapa PPD jauh lebih relevan dari PPI untuk menilai ketajaman teks di dalam headset VR.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu menghitung nilai PPD rata-rata dan kebutuhan resolusi panel untuk mencapai ketajaman retina 60 PPD.</p>
<h4>Poin bahasan</h4>
<p>Hubungan resolusi panel fisik, FOV optik, dan PPD; batas ketajaman visual manusia 20/20 sekitar 60 PPD; Quest 3 dengan 1.218 PPI dan 25 PPD (Meta Quest 3 Specs, 2025).</p>
<h4>Definisi &amp; notasi</h4>
<p>PPD (Pixels Per Degree) adalah jumlah piksel tampilan yang jatuh pada satu derajat sudut pandang mata pengguna.</p>
<h4>Rumus &amp; prosedur</h4>
<p>PPD = N_piksel / FOV_derajat. Target resolusi 60 PPD untuk FOV 100° = 6.000 piksel per mata.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada FOV horizontal 100 derajat, headset dengan lebar 2.000 piksel per mata menghasilkan 20 PPD, sedangkan layar 3.600 piksel menghasilkan 36 PPD. Untuk menyamai ketajaman retina normal (60 PPD) pada FOV 110 derajat diperlukan lebar 6.600 piksel per mata. Latihan: Hitung resolusi horizontal minimum per mata untuk mencapai 45 PPD pada FOV horizontal 104 derajat.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas teknologi pencetakan OLED tandem atau laser scanning retina.</p>
<h4>Keterkaitan</h4>
<p>Menentukan beban piksel GPU yang diolah pada Bab 11.</p>
<h4>Kesalahan umum</h4>
<p>Membaca spesifikasi resolusi gabungan kedua mata sebagai resolusi per mata sehingga menaksir ketajaman dua kali terlalu tinggi.</p>
</details>
<details open><summary><h3>B. Screen-Door Effect (SDE) dan Tata Letak Subpiksel</h3></summary>
<p><strong>Catatan:</strong> Menganalisis celah hitam antar-piksel fisik yang diperbesar lensa VR dan peran tata letak RGB stripe dibanding PenTile.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu menghitung fill factor efektif dan membandingkan jumlah subpiksel aktif pada layar RGB stripe dibanding PenTile.</p>
<h4>Poin bahasan</h4>
<p>Definisi screen-door effect akibat fill factor rendah; perbandingan 3 subpiksel/piksel (RGB stripe LCD) vs 2 subpiksel/piksel (PenTile OLED); mitigasi optik diffuser (LaValle, 2023).</p>
<h4>Definisi &amp; notasi</h4>
<p>Fill factor adalah rasio luas area aktif pemancar cahaya piksel terhadap total luas satu sel piksel termasuk celah hitam di sekitarnya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jumlah subpiksel horizontal total = N_piksel x jumlah_subpiksel_per_piksel.</p>
<h4>Contoh &amp; latihan</h4>
<p>Layar 2.000 x 2.000 RGB stripe memuat 2.000 x 2.000 x 3 = 12.000.000 subpiksel. Bandingkan dengan OLED PenTile beresolusi sama yang hanya memuat 2.000 x 2.000 x 2 = 8.000.000 subpiksel (33,3% lebih sedikit subpiksel sehingga teks tipis tampak lebih bergerigi). Latihan: Hitung selisih total subpiksel antara layar LCD RGB stripe dan OLED PenTile beresolusi 1.800 x 1.920 per mata.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas pembuatan mask bayangan mikro FMM pada lini manufaktur OLED.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi pertimbangan panel LCD vs OLED di Bab 2.E.</p>
<h4>Kesalahan umum</h4>
<p>Hanya membandingkan resolusi piksel nominal tanpa memeriksa susunan subpiksel yang menentukan ketajaman font.</p>
</details>
<details open><summary><h3>C. Refresh Rate (72, 90, 120 Hz) dan Anggaran Waktu Bingkai</h3></summary>
<p><strong>Catatan:</strong> Menghitung jendela waktu maksimum (frame time budget) yang tersedia bagi CPU dan GPU agar tidak terjadi frame drop.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu menghitung anggaran milidetik per frame pada setiap refresh rate HMD dan implikasinya terhadap performa.</p>
<h4>Poin bahasan</h4>
<p>Transisi 60 Hz tradisional ke 72/90/120 Hz standar VR; anggaran waktu frame ketat; bahaya frame drop terhadap kenyamanan dan mual pengguna (Jerald, 2015).</p>
<h4>Definisi &amp; notasi</h4>
<p>Frame time budget adalah batas durasi maksimum penyelesaian satu bingkai gambar sebelum tenggat sinkronisasi layar berikutnya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>t_frame (ms) = 1.000 / refresh_rate_Hz.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada 72 Hz tersedia 1.000 / 72 = 13,89 ms per frame; pada 90 Hz hanya 11,11 ms; dan pada 120 Hz menyusut menjadi 8,33 ms. Jika render GPU memakan 9,5 ms pada mode 120 Hz, bingkai melewati tenggat sehingga jatuh ke 60 fps yang terasa patah-patah. Latihan: Hitung anggaran waktu frame dalam ms untuk layar 144 Hz dan selisihnya terhadap mode 90 Hz.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas variable refresh rate monitor desktop konvensional.</p>
<h4>Keterkaitan</h4>
<p>Menjadi kendala keras utama pipeline optimasi rendering pada Bab 11.</p>
<h4>Kesalahan umum</h4>
<p>Menargetkan 120 Hz pada adegan kompleks yang rata-rata membutuhkan 11 ms sehingga terus-menerus memicu reprojection.</p>
</details>
<details open><summary><h3>D. Low Persistence Display untuk Menghilangkan Motion Blur</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan cara menyalakan piksel hanya dalam durasi sangat singkat (~1–2 ms) tiap frame guna menjaga ketajaman saat kepala menoleh.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu menghitung besarnya smear/blur retina akibat full persistence dibanding low persistence.</p>
<h4>Poin bahasan</h4>
<p>Mekanisme sample-and-hold yang mengaburkan dunia saat mata mengikuti objek (vestibulo-ocular reflex); duty cycle singkat 1–2 ms; konsekuensi kebutuhan kecerahan puncak tinggi (LaValle, 2023).</p>
<h4>Definisi &amp; notasi</h4>
<p>Persistence adalah lamanya cahaya piksel tetap menyala selama satu siklus bingkai. Duty cycle D = t_nyala / t_frame.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pergeseran blur retina (derajat) = kecepatan_putar_kepala (derajat/detik) x t_nyala (detik).</p>
<h4>Contoh &amp; latihan</h4>
<p>Ketika pengguna menoleh pada kecepatan 180 derajat/detik di layar 90 Hz full persistence (t_nyala = 11,11 ms), piksel bergeser di retina sejauh 180 x 0,01111 = 2,0 derajat (sekitar 50 piksel blur pada 25 PPD). Dengan low persistence t_nyala = 1,5 ms (duty cycle 13,5%), blur menyusut drastis menjadi 0,27 derajat sehingga dunia tetap tajam. Latihan: Hitung sudut blur retina pada kecepatan putar kepala 150 derajat/detik untuk layar 72 Hz full persistence dibanding low persistence 2,0 ms.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas sirkuit driver LED PWM frekuensi tinggi.</p>
<h4>Keterkaitan</h4>
<p>Menjadi syarat fisik kenyamanan visual pada gerakan cepat Bab 15.</p>
<h4>Kesalahan umum</h4>
<p>Mengaktifkan panel monitor desktop biasa di dalam prototipe VR tanpa strobing low persistence sehingga menimbulkan motion smear parah.</p>
</details>
<details open><summary><h3>E. Mode Global Refresh dibanding Rolling Scanout</h3></summary>
<p><strong>Catatan:</strong> Membedakan pembaruan seluruh piksel serentak dari pembaruan baris demi baris serta koreksinya di pipeline kompositor.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu menghitung kemiringan geometris (shear artifact) akibat rolling scanout pada rotasi kepala cepat.</p>
<h4>Poin bahasan</h4>
<p>Rolling scanout dari baris atas ke bawah; kebutuhan prediksi rotasi per baris/bagian pada late latching; keunggulan panel global shutter (LaValle, 2023).</p>
<h4>Definisi &amp; notasi</h4>
<p>Rolling scanout memperbarui layar secara berurutan dari baris pertama hingga terakhir selama satu periode bingkai sehingga bagian atas dan bawah berada pada waktu yang sedikit berbeda.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Selisih sudut atas-bawah = kecepatan_putar_kepala x durasi_scanout.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika durasi scanout 9,0 ms dan kepala menoleh horizontal 200 derajat/detik, baris terbawah terlambat 200 x 0,009 = 1,8 derajat dibanding baris teratas sehingga garis vertikal gedung tampak miring bila tidak dikoreksi oleh compositor. Latihan: Hitung selisih sudut antara baris atas dan bawah untuk durasi scanout 7,5 ms pada kecepatan rotasi kepala 120 derajat/detik.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas efek rolling shutter sensor kamera CMOS video.</p>
<h4>Keterkaitan</h4>
<p>Terhubung dengan koreksi late-latching dan timewarp pada Bab 12.B.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap seluruh piksel layar LCD menerima foton pada milidetik yang sama persis.</p>
</details>
</details>

<details open><summary><h2>Bab 5: Platform Perangkat Keras: Standalone VR dibanding PC VR</h2></summary>
<p><strong>Catatan:</strong> Membandingkan arsitektur, batas daya termal, kualitas grafis, dan pola distribusi antara headset mandiri all-in-one dan headset tertambat PC.</p>
<details open><summary><h3>A. Arsitektur Standalone VR (Contoh: Meta Quest 3)</h3></summary>
<p><strong>Catatan:</strong> Menguraikan komponen SoC mobile, manajemen panas aktif, memori terpadu, dan baterai terintegrasi pada headset mandiri.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu menghitung anggaran daya termal (TDP) dan perkiraan durasi baterai untuk beban kerja game/training standalone.</p>
<h4>Poin bahasan</h4>
<p>SoC Snapdragon XR2 Gen 2; batas pendinginan kepala sekitar 8–12 W; kapasitas baterai rata-rata 2,4 jam gaming; arsitektur Horizon OS; tanpa kabel (Meta Quest 3 Specs, 2025).</p>
<h4>Definisi &amp; notasi</h4>
<p>Standalone VR adalah headset mandiri yang menggabungkan layar, sensor, baterai, CPU, dan GPU mobile langsung di dalam unit kepala.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Durasi baterai (jam) = kapasitas_baterai_Wh / daya_rata2_W.</p>
<h4>Contoh &amp; latihan</h4>
<p>Meta Quest 3 memiliki baterai sekitar 19,4 Wh dan daya rata-rata saat bermain game sekitar 8,1 W sehingga durasi baterai mencapai 19,4 / 8,1 = 2,40 jam. Bila beban grafis diperberat hingga 10,8 W, durasi turun ke 1,80 jam. Latihan: Hitung durasi baterai (jam dan menit) jika kapasitas 21 Wh dikuras pada daya rata-rata 7,5 W.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas perbandingan merek dagang pemasaran selain sebagai contoh spesifikasi teknis.</p>
<h4>Keterkaitan</h4>
<p>Menentukan batas poligon dan resolusi tekstur optimal pada Bab 11.</p>
<h4>Kesalahan umum</h4>
<p>Menerapkan shader pasca-proses desktop berat langsung pada headset standalone tanpa profil daya termal.</p>
</details>
<details open><summary><h3>B. Arsitektur PC VR Tertambat (Tethered DisplayPort)</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan keunggulan bandwidth DisplayPort langsung, daya komputasi GPU desktop, serta keterbatasan kabel fisik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu menghitung kebutuhan bandwidth video mentah DisplayPort untuk dua mata beresolusi tinggi pada 90/120 Hz.</p>
<h4>Poin bahasan</h4>
<p>Koneksi DisplayPort/HDMI langsung tanpa kompresi lossy; GPU desktop 200–450 W; kualitas visual tinggi untuk simulasi presisi; hambatan mobilitas kabel dan kebutuhan ruang PC (LaValle, 2023).</p>
<h4>Definisi &amp; notasi</h4>
<p>Tethered PC VR memproses rendering 3D penuh di komputer desktop eksternal lalu mengirim sinyal piksel siap pakai ke HMD melalui kabel bandwidth tinggi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Bandwidth mentah (Gbps) = W_total x H x refresh_rate x bpp / 10^9.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dua layar 2.160 x 2.160 (total lebar 4.320 piksel) pada 90 Hz dengan warna 24-bit (RGB) membutuhkan 4.320 x 2.160 x 90 x 24 / 10^9 = 20,16 Gbps bandwidth mentah, masih dapat ditangani DisplayPort 1.4 dengan DSC. Latihan: Hitung bandwidth mentah dalam Gbps untuk dua layar 2.064 x 2.208 pada 120 Hz dengan kedalaman 24-bit.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas spesifikasi kartu grafis PC tertentu secara komersial.</p>
<h4>Keterkaitan</h4>
<p>Dibandingkan dengan streaming nirkabel Bab 5.C.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan kabel HDMI lama 1.4 untuk headset beresolusi tinggi sehingga membatasi refresh rate ke 60 Hz.</p>
</details>
<details open><summary><h3>C. Wireless PC VR Streaming (Wi-Fi 6E dan Kompresi Video Latensi Rendah)</h3></summary>
<p><strong>Catatan:</strong> Menguraikan teknik mengompresi bingkai PC VR secara instan menjadi HEVC/AV1 dan mengirimkannya melalui jaringan Wi-Fi lokal ke headset standalone.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu menghitung anggaran latensi streaming nirkabel dan pengaruh bitrate terhadap kualitas visual serta stabilitas.</p>
<h4>Poin bahasan</h4>
<p>Encode GPU (NVENC/AMF) HEVC/AV1; transmisi Wi-Fi 6/6E pita 5 GHz atau 6 GHz; decode perangkat keras di headset; tambahan latensi 15–35 ms; trade-off artefak kompresi pada vegetasi padat (Jerald, 2015).</p>
<h4>Definisi &amp; notasi</h4>
<p>Wireless PC VR streaming menggabungkan kualitas grafis PC dengan kebebasan bergerak tanpa kabel menggunakan kompresi video real-time.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ukuran rata-rata 1 frame terkompresi (KB) = (bitrate_Mbps x 1.000) / (8 x fps).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada bitrate streaming 200 Mbps dan laju 90 fps, rata-rata ukuran data tiap bingkai adalah (200 x 1.000) / (8 x 90) = 277,8 KB. Total tambahan latensi nirkabel tipikal terdiri dari encode 5 ms + Wi-Fi 4 ms + decode 8 ms + jitter buffer 5 ms = 22 ms. Latihan: Hitung rata-rata ukuran frame terkompresi (KB) pada bitrate 150 Mbps dengan laju 120 fps.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas detail codec video H.264/HEVC/AV1 mendalam karena dibahas pada Buku 25.</p>
<h4>Keterkaitan</h4>
<p>Menyambung manajemen latensi dan reprojection pada Bab 12.</p>
<h4>Kesalahan umum</h4>
<p>Menghubungkan PC server melalui Wi-Fi ke router yang sama alih-alih kabel Ethernet Gigabit sehingga menggandakan latensi.</p>
</details>
<details open><summary><h3>D. Distribusi Panas, Ergonomi Bobot, dan Keseimbangan Pusat Massa</h3></summary>
<p><strong>Catatan:</strong> Menganalisis faktor fisik yang menentukan seberapa lama pengguna betah mengenakan headset VR tanpa pegal leher.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu menghitung torsi leher dari bobot bagian depan headset dan manfaat penyeimbang baterai belakang (counterweight).</p>
<h4>Poin bahasan</h4>
<p>Massa total ideal kurang dari 500 g; pergeseran titik berat ke belakang dengan baterai strap; desain bantalan wajah (facial interface) dan ventilasi mencegah pengembunan lensa (Jerald, 2015).</p>
<h4>Definisi &amp; notasi</h4>
<p>Torsi leher tau = F x r_perp = m x g x d, dengan m massa depan (kg), g percepatan gravitasi (9,81 m/s^2), dan d lengan momen (m).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pengurangan torsi efektif = (tau_awal - tau_akhir) / tau_awal x 100%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Headset standalone dengan massa depan 0,51 kg pada jarak rata-rata 0,09 m dari poros leher menimbulkan torsi 0,51 x 9,81 x 0,09 = 0,450 N·m. Jika ditambahkan counterweight baterai 0,25 kg di belakang pada jarak 0,09 m, torsi bersih turun menjadi (0,51 - 0,25) x 9,81 x 0,09 = 0,230 N·m (beban putar leher berkurang 49,0%). Latihan: Hitung torsi bersih (N·m) jika headset depan bermassa 0,48 kg (jarak 0,08 m) diberi penyeimbang 0,24 kg di jarak 0,08 m belakang.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas biomekanika tulang belakang leher secara medis.</p>
<h4>Keterkaitan</h4>
<p>Berhubungan dengan kenyamanan sesi panjang pada Bab 15–17.</p>
<h4>Kesalahan umum</h4>
<p>Menambahkan aksesori baterai eksternal besar di bagian depan headset yang memperparah nyeri tengkuk.</p>
</details>
<details open><summary><h3>E. Matriks Pemilihan Platform: Standalone vs PC VR vs Hybrid</h3></summary>
<p><strong>Catatan:</strong> Menyusun kriteria objektif bagi tim pengembang dan organisasi dalam memilih arsitektur perangkat keras VR.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu merekomendasikan platform VR tepat berdasarkan anggaran unit, kebutuhan visual, ruang fisik, dan skalabilitas pelatihan.</p>
<h4>Poin bahasan</h4>
<p>Biaya kepemilikan total (TCO) per stasiun; kemudahan penyebaran massal (classroom/training center); kebutuhan akurasi visual tingkat tinggi (CAD/simulasi medis); dukungan OpenXR lintas platform (Khronos OpenXR 1.1, 2024).</p>
<h4>Definisi &amp; notasi</h4>
<p>TCO (Total Cost of Ownership) stasiun VR mencakup biaya headset, PC pendukung (bila tethered), router khusus, dan perawatan tahunan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>TCO_N_stasiun = N x (biaya_HMD + biaya_PC + biaya_aksesori).</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk ruang pelatihan 20 peserta, pilihan Standalone (USD 500/unit) membutuhkan modal perangkat keras 20 x USD 500 = USD 10.000. Pilihan PC VR (HMD USD 800 + PC USD 1.700) membutuhkan 20 x USD 2.500 = USD 50.000 (5 kali lipat). Latihan: Hitung selisih TCO untuk 12 stasiun antara Standalone USD 550/unit dibanding PC VR USD 2.200/unit.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas skema pengadaan tender perangkat keras instansi tertentu.</p>
<h4>Keterkaitan</h4>
<p>Menjadi acuan pada studi arsitektur aplikasi lokal Bab 19.</p>
<h4>Kesalahan umum</h4>
<p>Membeli stasiun PC VR mahal untuk aplikasi pelatihan sederhana yang berjalan lancar di perangkat standalone.</p>
</details>
</details>

<details open><summary><h2>Bab 6: Matematika Pose 3D: Transformasi, Kuaternion, dan Kinematika</h2></summary>
<p><strong>Catatan:</strong> Fondasi aljabar ruang 3D untuk merepresentasikan posisi dan orientasi kepala maupun kontroler VR.</p>
<details open><summary><h3>A. Sistem Koordinat Tangan Kanan, Translasi, dan Matriks Transformasi Homogen</h3></summary>
<p><strong>Catatan:</strong> Konvensi sumbu lokal dan global pada mesin rendering dan runtime VR.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun transformasi posisi dan orientasi benda kaku menggunakan matriks homogen 4 kali 4 dalam ruang 3D (LaValle, 2023).</p>
<h4>Poin bahasan</h4>
<p>Konvensi sumbu tangan kanan (X kanan, Y atas, Z menghadap pengguna); koordinat homogen; komposisi matriks berurutan; invers matriks kaku SE(3); konversi ruang lokal ke ruang dunia.</p>
<h4>Definisi &amp; notasi</h4>
<p>Titik homogen p = [x, y, z, 1]T; matriks transformasi kaku T di SE(3) memuat matriks rotasi ortogonal R (3 kali 3) dan vektor translasi t (3 kali 1); determinan R bernilai +1.</p>
<h4>Rumus &amp; prosedur</h4>
<p>p' = T * p = R * p + t; invers matriks kaku T^(-1) = [R^T, -R^T * t; 0, 1]; komposisi T_dunia = T_induk * T_lokal.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah kontroler berada di posisi lokal [0,20, -0,10, -0,40] m terhadap kepala pengguna yang bergeser sejauh [1,50, 1,65, 0,30] m tanpa rotasi. Posisi dunia kontroler menjadi [1,70, 1,55, -0,10] m. Latihan: Hitung posisi dunia kontroler jika kepala bergeser ke [2,10, 1,70, -0,50] m dan posisi lokal kontroler adalah [-0,25, -0,15, -0,35] m tanpa rotasi.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas transformasi proyektif kamera perspektif dan pemotongan frustum yang diuraikan pada Bab 11.</p>
<h4>Keterkaitan</h4>
<p>Menjadi prasyarat untuk representasi rotasi Euler, kuaternion, serta kalibrasi sensor pada Bab 7 hingga Bab 10.</p>
<h4>Kesalahan umum</h4>
<p>Menukar urutan perkalian matriks T_induk * T_lokal sehingga objek berputar mengelilingi titik asal dunia alih-alih poros lokalnya.</p>
</details>
<details open><summary><h3>B. Sudut Euler: Pitch, Yaw, Roll dan Fenomena Gimbal Lock</h3></summary>
<p><strong>Catatan:</strong> Analisis representasi rotasi intuitif dan alasan keterbatasannya pada pelacakan kepala bebas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung rotasi tiga sumbu dengan sudut Euler serta mengidentifikasi kondisi gimbal lock yang melumpuhkan satu derajat kebebasan (Jerald, 2015).</p>
<h4>Poin bahasan</h4>
<p>Definisi pitch (sumbu X), yaw (sumbu Y), dan roll (sumbu Z); ketergantungan urutan rotasi (YXZ vs ZYX); hilangnya satu derajat kebebasan saat pitch mencapai plus atau minus 90 derajat; ketidakstabilan interpolasi sudut Euler.</p>
<h4>Definisi &amp; notasi</h4>
<p>Sudut Euler menyatakan orientasi sebagai tiga rotasi berurutan; gimbal lock adalah kondisi sejajarnya dua sumbu putar yang menyebabkan matriks Jacobian menjadi singular.</p>
<h4>Rumus &amp; prosedur</h4>
<p>R_yaw(y) * R_pitch(p) * R_roll(r); kondisi gimbal lock terjadi pada urutan YXZ saat |p| = 90 derajat (pi/2 radian), sehingga variasi y dan r memutar objek pada sumbu yang sama.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pengguna menengadah hingga pitch = +90 derajat sambil memutar yaw sebesar 35 derajat dan roll 15 derajat; perubahan efektif hanya terjadi pada satu bidang dengan sudut gabungan 50 derajat (selisih tergantung konvensi tanda). Latihan: Tentukan apakah sudut pitch = -89,5 derajat sudah rawan singularitas numerik dan hitung selisihnya terhadap batas 90 derajat dalam radian.</p>
<h4>Batas Cakupan</h4>
<p>Tidak menguraikan detail penurunan trigonometri matriks rotasi elementer secara penuh di luar kebutuhan pemetaan orientasi VR.</p>
<h4>Keterkaitan</h4>
<p>Mendasari peralihan menuju kuaternion satuan pada Subbab 6.C untuk menghindari gimbal lock saat pelacakan kepala 6DoF.</p>
<h4>Kesalahan umum</h4>
<p>Menginterpolasi sudut yaw dari 355 derajat ke 5 derajat secara linear sehingga kamera berputar memutar balik 350 derajat ke arah yang salah.</p>
</details>
<details open><summary><h3>C. Kuaternion Satuan dan Interpolasi Orientasi SLERP</h3></summary>
<p><strong>Catatan:</strong> Representasi standar rotasi 3D yang ringkas, bebas gimbal lock, dan mulus untuk prediksi pose.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan aljabar kuaternion satuan dan interpolasi linear sferis (SLERP) untuk menyambung dua orientasi kepala secara mulus (LaValle, 2023).</p>
<h4>Poin bahasan</h4>
<p>Komponen skalar dan vektor kuaternion q = (w, x, y, z); konversi axis-angle ke kuaternion; normalisasi norma satuan; perkalian Hamilton untuk komposisi rotasi; interpolasi SLERP dan NLERP untuk prediksi antar bingkai.</p>
<h4>Definisi &amp; notasi</h4>
<p>Kuaternion satuan memenuhi ||q|| = akar(w^2 + x^2 + y^2 + z^2) = 1; konjugat q* = (w, -x, -y, -z) mewakili rotasi balik; sifat double cover berarti q dan -q merepresentasikan orientasi identik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>q = (cos(theta/2), u_x*sin(theta/2), u_y*sin(theta/2), u_z*sin(theta/2)); SLERP(q1, q2, t) = [sin((1-t)*omega)/sin(omega)]*q1 + [sin(t*omega)/sin(omega)]*q2 dengan cos(omega) = q1 dot q2.</p>
<h4>Contoh &amp; latihan</h4>
<p>Rotasi 60 derajat mengelilingi sumbu Y (0, 1, 0) menghasilkan q = (cos 30°, 0, sin 30°, 0) = (0,866, 0, 0,500, 0), dengan norma kuadrat 0,866^2 + 0,500^2 = 0,99995 mendekati 1. Latihan: Bentuk kuaternion satuan untuk rotasi 90 derajat mengelilingi sumbu Z (0, 0, 1) dan verifikasi bahwa normanya bernilai tepat 1.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas dual quaternion untuk perpaduan translasi dan animasi kerangka karakter 3D kompleks.</p>
<h4>Keterkaitan</h4>
<p>Digunakan langsung oleh filter fusi IMU (Bab 10) dan tahap reprojection orientasi ATW (Bab 12).</p>
<h4>Kesalahan umum</h4>
<p>Lupa membalik tanda q2 ketika hasil titik q1 dot q2 bernilai negatif sehingga kepala berputar menempuh busur panjang di atas 180 derajat.</p>
</details>
<details open><summary><h3>D. Model Kinematik Kepala-Leher dan Offset Pusat Mata</h3></summary>
<p><strong>Catatan:</strong> Keterkaitan geometris antara poros putar leher pengguna dengan posisi kedua lensa dan titik pelacakan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memodelkan pergeseran translasi kecil kedua mata ketika kepala menoleh akibat offset antara poros leher dan titik tengah pupil (Jerald, 2015).</p>
<h4>Poin bahasan</h4>
<p>Panjang lengan leher vertikal dan horizontal; pergeseran paralaks mikro saat yaw dan pitch; penempatan titik referensi HMD terhadap pusat mata kiri dan kanan; dampak offset yang keliru terhadap kenyamanan visual.</p>
<h4>Definisi &amp; notasi</h4>
<p>Model kepala-leher memperlakukan pusat mata sebagai titik yang berjarak vektor offset d dari sendi leher C7-T1; jarak interpupilar (IPD) membagi pusat mata ke kiri dan kanan sebesar setengah IPD.</p>
<h4>Rumus &amp; prosedur</h4>
<p>p_mata = p_leher + R_kepala * d_offset; p_kiri = p_mata + R_kepala * [-IPD/2, 0, 0]; p_kanan = p_mata + R_kepala * [+IPD/2, 0, 0].</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika offset ke depan d_z = -0,08 m dan pengguna menoleh yaw = 45 derajat ke kanan, pergeseran lateral mata ke sumbu X sebesar 0,08 * sin(45°) = 0,0566 m atau 5,66 cm. Latihan: Hitung pergeseran vertikal mata ketika pengguna mendongak pitch = 30 derajat dengan offset ke depan 0,09 m dan offset vertikal 0,10 m.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas pemodelan biomekanika otot leher penuh atau postur tulang belakang pengguna.</p>
<h4>Keterkaitan</h4>
<p>Menjelaskan mengapa sistem 3DoF kuno terasa datar dan melengkapi perhitungan IPD pada Bab 2 serta pelacakan 6DoF Bab 8–9.</p>
<h4>Kesalahan umum</h4>
<p>Memutar kamera tepat di pusat titik tengah kedua mata pada aplikasi VR 6DoF sehingga menghilangkan paralaks alami jarak dekat.</p>
</details>
<details open><summary><h3>E. Transformasi Ruang Pelacakan, Ruang Lantai, dan Ruang Kamera</h3></summary>
<p><strong>Catatan:</strong> Pemetaan berantai dari koordinat sensor mentah hingga ruang pandang lokal tiap mata di GPU.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memetakan rantai transformasi antar ruang koordinat sistem VR mulai dari ruang sensor hingga ruang pandang (view space) mata kiri dan kanan (LaViola et al., 2017).</p>
<h4>Poin bahasan</h4>
<p>Hierarki ruang: lokal objek, dunia virtual, ruang lantai (stage), ruang pelacakan (tracking origin), ruang kepala (HMD), dan ruang mata; penyelarasan batas area aman (guardian/chaperone); reset orientasi (recentering).</p>
<h4>Definisi &amp; notasi</h4>
<p>Origin lantai menempatkan Y = 0 pada permukaan fisik ruangan pengguna; transformasi view adalah invers dari pose dunia tiap mata sehingga objek di depan mata berada di sumbu -Z.</p>
<h4>Rumus &amp; prosedur</h4>
<p>T_dunia_mata = T_dunia_stage * T_stage_hmd * T_hmd_mata; matriks pandangan V_mata = (T_dunia_mata)^(-1).</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah sensor tracking dipasang miring 1,2 m di atas lantai dan pengguna berdiri 2,0 m di depan sensor. Setelah kalibrasi lantai, posisi Y lantai berada pada 0,00 m dan posisi kepala berdiri rata-rata terukur pada Y = 1,68 m. Latihan: Jika pengguna berjongkok sehingga posisi Y turun 0,55 m dari posisi berdiri 1,72 m, berapa koordinat Y kepala baru dalam ruang lantai?</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas pemetaan jangkar ruang persisten AR atau sinkronisasi multi-pengguna jarak jauh lintas ruangan.</p>
<h4>Keterkaitan</h4>
<p>Diaplikasikan langsung pada manajemen ruang referensi OpenXR (STAGE, LOCAL, VIEW) di Bab 18.</p>
<h4>Kesalahan umum</h4>
<p>Mencampur koordinat eye-level dan floor-level saat merancang tinggi meja virtual sehingga benda tampak melayang atau tenggelam.</p>
</details>
</details>

<details open><summary><h2>Bab 7: Sensor Inersia (IMU), Drift, dan Kalibrasi Perangkat VR</h2></summary>
<p><strong>Catatan:</strong> Mekanisme pengukuran kecepatan sudut dan percepatan linear berfrekuensi tinggi pada headset serta kontroler.</p>
<details open><summary><h3>A. Prinsip Kerja Giroskop MEMS dan Integrasi Orientasi</h3></summary>
<p><strong>Catatan:</strong> Sensor utama berlatensi rendah untuk menangkap perubahan arah kepala hingga 1.000 Hz.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan cara giroskop MEMS mengukur kecepatan sudut tiga sumbu serta menghitung akumulasi perubahan orientasi lewat integrasi numerik (LaValle, 2023).</p>
<h4>Poin bahasan</h4>
<p>Efek Coriolis pada massa bergetar MEMS; laju pencuplikan 500–1.000 Hz pada HMD modern; integrasi Euler versus Runge-Kutta untuk pembaruan kuaternion; rentang dinamis dalam derajat per detik.</p>
<h4>Definisi &amp; notasi</h4>
<p>Giroskop mengukur vektor kecepatan sudut omega = [w_x, w_y, w_z] dalam rad/detik; orientasi didapat dari integrasi waktu dengan selang pencuplikan delta_t.</p>
<h4>Rumus &amp; prosedur</h4>
<p>theta(t + delta_t) = theta(t) + omega * delta_t; pembaruan kuaternion kecil dq = (cos(||omega||*dt/2), (omega/||omega||)*sin(||omega||*dt/2)).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada laju pencuplikan 1.000 Hz (dt = 0,001 s) dan kecepatan menoleh omega_y = 180 derajat/detik, setiap sampel memutar orientasi sebesar 0,18 derajat. Latihan: Hitung perubahan sudut per sampel jika headset beroperasi pada giroskop 800 Hz saat pengguna menoleh dengan kecepatan 240 derajat/detik.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas fabrikasi mikromekanis silikon maupun desain rangkaian ASIC penguat muatan MEMS.</p>
<h4>Keterkaitan</h4>
<p>Menjadi tulang punggung prediksi pose cepat pada Bab 10 dan koreksi latensi ATW pada Bab 12.</p>
<h4>Kesalahan umum</h4>
<p>Mengandalkan giroskop murni tanpa koreksi eksternal sehingga orientasi yaw terus bergeser puluhan derajat dalam hitungan menit.</p>
</details>
<details open><summary><h3>B. Akselerometer, Deteksi Vektor Gravitasi, dan Batas Dinamis</h3></summary>
<p><strong>Catatan:</strong> Pengukuran percepatan linear sekaligus penentu arah vertikal bumi untuk menstabilkan pitch dan roll.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memisahkan komponen gravitasi statis dan percepatan gerak kepala menggunakan data akselerometer tiga sumbu (Jerald, 2015).</p>
<h4>Poin bahasan</h4>
<p>Pengukuran percepatan spesifik a = a_linear - g; estimasi pitch dan roll dalam kondisi diam; gangguan getaran dan hentakan cepat; ketidakmampuan mendeteksi rotasi yaw terhadap sumbu gravitasi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Akselerometer membaca gaya spesifik dalam m/s^2 atau satuan g (1 g = 9,81 m/s^2); dalam keadaan statis, norma vektor bernilai tepat 1 g mengarah ke atas sebagai reaksi tumpuan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>pitch = atan2(a_y, akar(a_x^2 + a_z^2)); roll = atan2(-a_x, a_z); galat statis diindikasikan oleh | ||a|| - 9,81 | melebihi ambang toleransi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dalam kondisi diam, akselerometer membaca a = [0, 4,905, 8,496] m/s^2. Nilai pitch sebesar atan2(4,905, 8,496) = 30,0 derajat dengan norma 9,81 m/s^2. Latihan: Jika akselerometer diam membaca [1,70, 0, 9,66] m/s^2, tentukan sudut roll dalam derajat dan periksa apakah normanya mendekati 9,81 m/s^2.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas integrasi ganda akselerometer jangka panjang karena pertumbuhan galat kuadratik yang ekstrem.</p>
<h4>Keterkaitan</h4>
<p>Dikombinasikan dengan giroskop dalam filter komplementer atau EKF pada Bab 10.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan pembacaan akselerometer langsung saat pengguna berlari atau mengangguk keras sebagai patokan gravitasi absolut.</p>
</details>
<details open><summary><h3>C. Magnetometer, Koreksi Yaw, dan Gangguan Medan Feromagnetik</h3></summary>
<p><strong>Catatan:</strong> Peran kompas digital sebagai referensi utara magnetik serta kelemahannya di dalam ruangan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengevaluasi keandalan magnetometer untuk mengoreksi drift yaw di lingkungan dalam ruangan yang penuh logam dan kabel listrik (LaValle, 2023).</p>
<h4>Poin bahasan</h4>
<p>Vektor medan magnet bumi (25–65 mikrotesla); inklinasi magnetik; distorsi hard-iron (offset konstan) dan soft-iron (perubahan bentuk elipsoid); alasan HMD 6DoF modern lebih mengutamakan kamera optik daripada magnetometer.</p>
<h4>Definisi &amp; notasi</h4>
<p>Hard-iron menggeser pusat bola pengukuran magnetometer, sedangkan soft-iron merentangkan dan memutar bola menjadi elipsoid akibat material logam di sekitar sensor.</p>
<h4>Rumus &amp; prosedur</h4>
<p>m_terkalibrasi = A_soft * (m_mentah - b_hard); koreksi yaw magnetik berlaku bila inklinasi dan kekuatan medan ||m|| masih dalam rentang wajar.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika medan magnet normal ruangan sebesar 45 mikrotesla dan sebuah speaker di dekat headset menambahkan gangguan offset sebesar 30 mikrotesla ke sumbu lateral, sudut yaw bisa melenceng atan2(30, 45) = 33,7 derajat. Latihan: Hitung besar deviasi sudut yaw jika komponen gangguan lateral sebesar 12 mikrotesla memengaruhi medan referensi 40 mikrotesla.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas survei geofisika maupun pemetaan navigasi magnetik luar ruangan.</p>
<h4>Keterkaitan</h4>
<p>Menjelaskan transisi industri dari HMD 3DoF bermagnetometer menuju pelacakan optik inside-out di Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Mengaktifkan koreksi magnetometer secara paksa di dekat motor listrik atau meja rangka baja tanpa deteksi anomali medan.</p>
</details>
<details open><summary><h3>D. Analisis Bias, Random Walk, dan Akumulasi Drift Sensor</h3></summary>
<p><strong>Catatan:</strong> Model statistik derau sensor IMU untuk menghitung seberapa cepat estimasi posisi dan sudut menyimpang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung pertumbuhan drift sudut dan posisi akibat bias konstan, derau putih, dan temperature drift pada IMU VR (LaValle, 2023).</p>
<h4>Poin bahasan</h4>
<p>Perbedaan bias statis dan drift acak; Angular Random Walk (ARW); Velocity Random Walk (VRW); pemodelan Allan Variance; pengaruh suhu papan sirkuit terhadap pergeseran nol giroskop.</p>
<h4>Definisi &amp; notasi</h4>
<p>Bias b_g adalah offset nol rata-rata giroskop; ARW dinyatakan dalam derajat per akar jam yang menggambarkan simpangan baku sudut acak seiring berjalannya waktu.</p>
<h4>Rumus &amp; prosedur</h4>
<p>galat_sudut_bias = b_g * t; galat_sudut_arw = ARW * akar(t); galat_posisi_aksel = 0,5 * b_a * t^2.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah akselerometer memiliki bias residu kecil b_a = 0,01 m/s^2. Tanpa koreksi eksternal, dalam t = 10 detik saja posisi akan bergeser sejauh 0,5 * 0,01 * 100 = 0,50 m. Latihan: Hitung pergeseran posisi setelah 20 detik jika bias akselerometer hanya 0,005 m/s^2 tanpa koreksi optik.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas derivasi teoretis estimasi spektrum densitas daya derau tingkat lanjut.</p>
<h4>Keterkaitan</h4>
<p>Mendasari perlunya pembaruan optik outside-in (Bab 8) dan inside-out (Bab 9) setiap beberapa puluh milidetik.</p>
<h4>Kesalahan umum</h4>
<p>Mengasumsikan kalibrasi pabrik IMU berlaku permanen pada seluruh rentang suhu kerja headset.</p>
</details>
<details open><summary><h3>E. Prosedur Kalibrasi IMU Pabrik dan Kalibrasi Ulang Pengguna</h3></summary>
<p><strong>Catatan:</strong> Teknik kalibrasi intrinsik untuk menghilangkan bias nol, galat skala, dan ketidaksejajaran sumbu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang urutan kalibrasi enam posisi dan estimasi bias diam agar sensor IMU memenuhi akurasi sub-derajat (Jerald, 2015).</p>
<h4>Poin bahasan</h4>
<p>Kalibrasi bias saat perangkat diam di permukaan rata; estimasi faktor skala dan matriks non-ortogonalitas sumbu; kompensasi kurva suhu; penyimpanan parameter di memori non-volatil HMD.</p>
<h4>Definisi &amp; notasi</h4>
<p>Model pengukuran linear sensor mencakup vektor bias b, matriks skala-ketidaksejajaran M (3 kali 3), dan derau putih n: y_ukur = M * x_benar + b + n.</p>
<h4>Rumus &amp; prosedur</h4>
<p>b_i = (y_atas_i + y_bawah_i) / 2; s_i = (y_atas_i - y_bawah_i) / (2 * g) untuk kalibrasi enam sisi statis akselerometer.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sumbu Z akselerometer membaca +9,91 m/s^2 saat menghadap atas dan -9,73 m/s^2 saat dibalik ke bawah. Bias sumbu Z adalah (9,91 - 9,73)/2 = +0,09 m/s^2, dengan faktor skala 9,82/9,81 = 1,0010. Latihan: Hitung bias dan faktor skala sumbu X jika pembacaan +g adalah +9,76 m/s^2 dan -g adalah -9,88 m/s^2.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas kalibrasi ekstrinsik kamera ke IMU yang tercakup pada Bab 9.</p>
<h4>Keterkaitan</h4>
<p>Menjamin kualitas data mentah sebelum memasuki tahap pelacakan gabungan pada Bab 10.</p>
<h4>Kesalahan umum</h4>
<p>Menjalankan kalibrasi giroskop awal ketika headset sedang dipegang pengguna sehingga bias yang tersimpan ikut merekam getaran tangan.</p>
</details>
</details>

<details open><summary><h2>Bab 8: Pelacakan 6DoF Outside-In: Inframerah dan Base Station</h2></summary>
<p><strong>Catatan:</strong> Arsitektur pelacakan dengan stasiun basis atau kamera eksternal statis di lingkungan ruangan.</p>
<details open><summary><h3>A. Arsitektur Outside-In: Kamera Eksternal dan Penanda Aktif-Pasif</h3></summary>
<p><strong>Catatan:</strong> Pemisahan antara pemancar/kamera terpasang di dinding dan perangkat bergerak di kepala pengguna.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan dua pendekatan utama outside-in: kamera inframerah yang melihat LED aktif dan pemindai laser ke fotodioda pada HMD (LaViola et al., 2017).</p>
<h4>Poin bahasan</h4>
<p>Konsep penanda aktif (LED IR terpulsasi) versus pasif (bola retroreflektif); penempatan tripod atau braket dinding; jangkauan ruang bermain 2 kali 2 m hingga 5 kali 5 m; kestabilan absolut tanpa bergantung tekstur dinding.</p>
<h4>Definisi &amp; notasi</h4>
<p>Outside-in menempatkan sensor pengamat pada koordinat ruang tetap (dinding/tiang) atau memancarkan acuan ruang terkalibrasi dari titik tetap untuk mengukur pose HMD.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Cakupan volume pelacakan aproximasi = luas lantai aktif * tinggi zona bebas halangan; kepadatan piksel pada jarak d: r = d / f_piksel.</p>
<h4>Contoh &amp; latihan</h4>
<p>Kamera pelacak dengan panjang fokus f = 600 piksel mengamati bola penanda berdiameter 14 mm dari jarak 3,0 m. Ukuran bola di sensor hanya sekitar 600 * 0,014 / 3,0 = 2,8 piksel. Latihan: Berapa ukuran bayangan bola penanda 16 mm jika dilihat kamera f = 800 piksel dari jarak 4,0 m?</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas sistem motion capture optik studio film berharga tinggi dengan puluhan kamera sinkron.</p>
<h4>Keterkaitan</h4>
<p>Menjadi pembanding langsung terhadap arsitektur inside-out mandiri tanpa stasiun basis pada Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Memasang stasiun basis terlalu rendah di bawah tinggi bahu sehingga tubuh pengguna sering menghalangi garis pandang kontroler.</p>
</details>
<details open><summary><h3>B. Prinsip Kerja Base Station Laser (Lighthouse) dan Pengukuran Sudut</h3></summary>
<p><strong>Catatan:</strong> Mekanisme sapuan laser inframerah horizontal dan vertikal untuk penentuan pose berpresisi sub-milimeter.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung sudut azimut dan elevasi tiap fotodioda berdasarkan selisih waktu antara kilatan sinkronisasi dan sapuan sinar laser (LaValle, 2023).</p>
<h4>Poin bahasan</h4>
<p>Frekuensi sapuan rotor laser (60 Hz pada generasi awal, 100 Hz pada V2.0); pulsa sinkronisasi OOTX; urutan pemindaian bergantian horizontal dan vertikal; pengkodean sync-on-beam pada SteamVR Tracking 2.0.</p>
<h4>Definisi &amp; notasi</h4>
<p>Stasiun basis menyapu ruang dengan bidang laser tipis berkecepatan sudut tetap omega_rotor; selisih waktu dt antara acuan siklus dan saat fotodioda terpapar sinar menentukan sudut arah.</p>
<h4>Rumus &amp; prosedur</h4>
<p>theta = omega_rotor * dt - theta_tengah; dengan putaran 60 Hz penuh (1/60 s = 16,67 ms), resolusi sudut untuk pengukur waktu 48 MHz (20,83 ns) bernilai sekitar 0,00045 derajat.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika durasi satu putaran rotor adalah 16.667 mikrodetik dan fotodioda menerima sapuan laser 4.167 mikrodetik setelah pulsa sinkronisasi (tepat seperempat putaran), sudut sapuan dari awal siklus adalah 90,0 derajat. Latihan: Tentukan sudut sapuan jika fotodioda terkena laser 5.556 mikrodetik setelah sinkronisasi pada sistem rotor 60 Hz.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas perancangan optik dioda laser industri maupun mekanisme motor penggerak presisi tinggi.</p>
<h4>Keterkaitan</h4>
<p>Menyediakan pengukuran sudut presisi tinggi untuk diselesaikan melalui algoritma PnP pada Subbab 8.C.</p>
<h4>Kesalahan umum</h4>
<p>Menempatkan cermin besar atau televisi layar mengilap di ruangan Lighthouse sehingga pantulan laser membingungkan estimasi pose.</p>
</details>
<details open><summary><h3>C. Penyelesaian Pose 6DoF dengan Perspektif-n-Titik (PnP)</h3></summary>
<p><strong>Catatan:</strong> Algoritma geometris untuk mencari posisi dan orientasi HMD dari sekumpulan titik LED atau fotodioda.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan kebutuhan minimal titik fitur tidak sebidang dan prinsip iteratif penyelesaian masalah Perspective-n-Point (PnP) (LaValle, 2023).</p>
<h4>Poin bahasan</h4>
<p>Minimal 3 titik untuk P3P (dengan ambiguitas ganda) dan 4 titik untuk solusi unik; tata letak penanda 3D yang telah diketahui akurat; minimisasi galat reproyeksi lewat Gauss-Newton atau Levenberg-Marquardt.</p>
<h4>Definisi &amp; notasi</h4>
<p>PnP mencari pasangan rotasi R dan translasi t yang meminimalkan jumlah kuadrat selisih antara arah atau koordinat proyeksi terukur dan proyeksi teoretis model LED/fotodioda.</p>
<h4>Rumus &amp; prosedur</h4>
<p>E(R, t) = jumlah dari i=1 hingga n untuk || u_ukur_i - pi(R * X_i + t) ||^2, dengan pi(.) adalah fungsi proyeksi sudut atau kamera.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika 12 fotodioda pada headset memiliki galat proyeksi individu masing-masing 0,0008 radian, akar rata-rata kuadrat galat (RMS) tetap bernilai 0,0008 radian namun ketidakpastian posisi berkurang proporsional terhadap akar(12) sekitar 3,46 kali lipat. Latihan: Berapa faktor penurunan ketidakpastian teoretis jika jumlah titik terdeteksi meningkat dari 4 menjadi 16 titik?</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas pembuktian matematis lengkap konvergensi metode EPnP atau algoritma RANSAC tingkat lanjut.</p>
<h4>Keterkaitan</h4>
<p>Hasil pose PnP langsung dipadukan dengan data prediksi IMU berkecepatan tinggi pada Bab 10.</p>
<h4>Kesalahan umum</h4>
<p>Merancang tata letak seluruh LED pada satu bidang datar sempurna sehingga menimbulkan ambiguitas pantulan pose depan-belakang.</p>
</details>
<details open><summary><h3>D. Oklusi, Multi-Base Station, dan Penyelarasan Ruang</h3></summary>
<p><strong>Catatan:</strong> Strategi menjaga kelangsungan pelacakan ketika salah satu stasiun basis terhalang tubuh pengguna.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang penempatan dua atau lebih stasiun basis untuk menghilangkan zona buta serta memahami batas waktu transisi antar-stasiun (Jerald, 2015).</p>
<h4>Poin bahasan</h4>
<p>Pemasangan diagonal pada sudut ruangan berlawanan; sudut pandang (FoV) pemancar sekitar 120–160 derajat; cakupan 4 base station pada ruangan besar; penyatuan koordinat dalam satu bidang referensi tunggal.</p>
<h4>Definisi &amp; notasi</h4>
<p>Oklusi terjadi saat tidak ada garis pandang bebas antara pemancar/kamera dan minimal 4 sensor pada perangkat yang dilacak.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jumlah minimum pemancar n untuk menjamin cakupan 360 derajat satu titik ruang: minimal 2 pemancar diagonal berseberangan pada tinggi 2,0–2,5 m.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dua base station berjarak diagonal 5,0 m di sudut ruangan masing-masing memiliki jarak efektif maksimum 4,5 m, sehingga di titik tengah ruangan (jarak 2,5 m ke keduanya) sinyal terjamin tumpang tindih penuh. Latihan: Berapa jarak diagonal antara dua base station di ruangan persegi panjang berukuran 4,0 m kali 3,0 m?</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas instalasi rig arena VR komersial berskala gudang dengan belasan stasiun basis.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi pertimbangan kepraktisan instalasi saat membandingkan outside-in dan inside-out pada Bab 5 dan Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Menggeser posisi meja atau tripod base station setelah kalibrasi selesai tanpa menjalankan ulang penataan ruang lantai.</p>
</details>
<details open><summary><h3>E. Akurasi, Jitter, dan Pembandingan Kinerja Outside-In</h3></summary>
<p><strong>Catatan:</strong> Tolok ukur kuantitatif presisi posisi dan stabilitas diam pada sistem pelacakan berbasis stasiun eksternal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengevaluasi metrik presisi (pengulangan), akurasi absolut, dan jitter statis pada perangkat pelacakan outside-in (LaViola et al., 2017).</p>
<h4>Poin bahasan</h4>
<p>Definisi jitter sebagai simpangan baku posisi saat perangkat diletakkan diam di lantai; drift jangka panjang mendekati nol; pemanfaatan untuk aplikasi sim-racing dan pelatihan bedah presisi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jitter adalah fluktuasi acak berfrekuensi tinggi pada estimasi pose diam; akurasi adalah jarak rata-rata antara pose terukur dan posisi sebenarnya di dunia fisik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>jitter_RMS = akar( rata-rata( (p_i - p_rata2)^2 ) ); galat sudut ekuivalen pada jarak pandang d: delta_theta = atan(jitter / d).</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah HMD outside-in diam di meja menunjukkan jitter posisi 0,4 mm. Pada jarak objek virtual 1,0 m di depan mata, pergeseran sudut akibat jitter tersebut hanya atan(0,0004 / 1,0) = 0,023 derajat (1,38 menit busur). Latihan: Hitung pergeseran sudut dalam derajat jika jitter meningkat menjadi 1,5 mm pada objek virtual berjarak 0,5 m.</p>
<h4>Batas Cakupan</h4>
<p>Tidak memuat hasil benchmark merek komersial tertentu selain prinsip pengukuran statistik standar.</p>
<h4>Keterkaitan</h4>
<p>Menjadi acuan pembanding kinerja untuk evaluasi pelacakan inside-out pada Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan rendahnya jitter statis dengan ketiadaan distorsi skala ketika ruang antar base station kurang terkalibrasi.</p>
</details>
</details>

<details open><summary><h2>Bab 9: Pelacakan 6DoF Inside-Out: Kamera dan Visual-Inertial Odometry</h2></summary>
<p><strong>Catatan:</strong> Arsitektur pelacakan mandiri pada headset modern tanpa membutuhkan stasiun basis eksternal.</p>
<details open><summary><h3>A. Arsitektur Kamera Inside-Out: Penempatan dan Sudut Pandang</h3></summary>
<p><strong>Catatan:</strong> Konfigurasi empat atau lebih kamera monokrom sudut lebar pada bingkai depan dan samping headset.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang penempatan kamera pelacakan pada cangkang HMD untuk memaksimalkan tumpang tindih bidang pandang sekaligus melacak posisi kontroler di sisi tubuh (Meta Quest 3 Specs, 2025).</p>
<h4>Poin bahasan</h4>
<p>Penggunaan kamera global shutter monokrom untuk menghindari efek rolling shutter; FoV lebar 140–160 derajat per kamera; penempatan sudut bawah-samping untuk menangkap kontroler saat tangan pengguna turun; sinkronisasi lampu strobo IR.</p>
<h4>Definisi &amp; notasi</h4>
<p>Global shutter mengekspos seluruh piksel sensor secara serentak sehingga bebas distorsi geser saat kepala menoleh cepat, berbeda dari rolling shutter per baris.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Waktu eksposur maksimum agar blur gerak tidak melebihi b piksel: t_exp &le; b / (f_piksel * omega_rad_s).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada kamera f = 300 piksel dan kepala menoleh omega = 3,0 rad/detik (172 derajat/detik), batas eksposur untuk blur maksimal 1,0 piksel adalah 1,0 / (300 * 3,0) = 1,11 milidetik. Latihan: Tentukan waktu eksposur maksimum dalam milidetik bila panjang fokus kamera 400 piksel, kecepatan putar kepala 2,5 rad/detik, dan batas blur 0,8 piksel.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas pemrosesan kamera warna passthrough MR resolusi tinggi yang terintegrasi untuk pengalaman campuran.</p>
<h4>Keterkaitan</h4>
<p>Menyediakan citra mentah untuk deteksi fitur visual dan VIO pada Subbab 9.B hingga 9.E.</p>
<h4>Kesalahan umum</h4>
<p>Mengoperasikan kamera pelacakan dalam ruangan terlalu gelap atau terlalu silau cahaya matahari langsung sehingga fitur hilang.</p>
</details>
<details open><summary><h3>B. Deteksi Fitur Visual dan Pelacakan Titik Antar Bingkai</h3></summary>
<p><strong>Catatan:</strong> Ekstraksi sudut dan tekstur kontras tinggi pada dinding dan perabotan ruangan sebagai acuan gerak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan cara detektor sudut seperti FAST dan deskriptor biner mengekstraksi serta melacak fitur visual dari bingkai ke bingkai (LaValle, 2023).</p>
<h4>Poin bahasan</h4>
<p>Kriteria fitur baik (sudut meja, bingkai foto, tepi rak); ketidakefektifan dinding putih polos; ekstraksi FAST dan pencocokan aliran optik Lucas-Kanade (KLT); penyaringan outlier memakai RANSAC.</p>
<h4>Definisi &amp; notasi</h4>
<p>Fitur visual adalah lokasi piksel 2D yang memiliki perubahan intensitas tajam ke segala arah (nilai eigen matriks gradien besar) sehingga mudah dikenali ulang.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Matriks struktur M = jumlah jendela * [I_x^2, I_x*I_y; I_x*I_y, I_y^2]; sudut kuat muncul saat nilai eigen terkecil lambda_min melampaui ambang batas.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dari 250 titik sudut FAST yang terdeteksi di satu bingkai, sebanyak 180 titik berhasil dilacak dengan KLT dan 156 titik lulus uji RANSAC. Rasio inlier sebesar 156 / 180 = 86,7%. Latihan: Jika 210 titik dilacak dan 168 titik dinyatakan inlier, hitung persentase inlier dan jumlah outlier yang dibuang.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas deteksi fitur berbasis jaringan saraf tiruan mendalam untuk lingkungan ekstrem.</p>
<h4>Keterkaitan</h4>
<p>Input titik fitur ini dipakai langsung dalam tahap estimasi gerak kamera dan VIO di Subbab 9.C.</p>
<h4>Kesalahan umum</h4>
<p>Menguji performa pelacakan inside-out di depan dinding polos tanpa tekstur lalu menganggap perangkat keras rusak.</p>
</details>
<details open><summary><h3>C. Prinsip Visual-Inertial Odometry (VIO) Ketat dan Longgar</h3></summary>
<p><strong>Catatan:</strong> Penggabungan data fitur visual 30–60 Hz dengan sampel IMU 500–1.000 Hz untuk memulihkan skala metrik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan arsitektur loosely-coupled dan tightly-coupled VIO dalam menyelesaikan ambiguitas skala kamera tunggal serta ketahanan terhadap kehilangan fitur sesaat (LaValle, 2023).</p>
<h4>Poin bahasan</h4>
<p>Skala metrik absolut dari akselerometer; keunggulan tightly-coupled (optimasi gabungan dalam satu vektor keadaan); mekanisme MSCKF (Multi-State Constraint Kalman Filter); ketahanan terhadap oklusi singkat.</p>
<h4>Definisi &amp; notasi</h4>
<p>VIO tightly-coupled mengoptimalkan parameter pose, kecepatan, bias IMU, dan posisi titik fitur secara simultan menggunakan galat reproyeksi visual serta residu praintegrasi IMU.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Minimisasi gabungan J = jumlah ||e_visual||^2_SigmaV + jumlah ||e_IMU||^2_SigmaI; ambiguitas skala monokular teratasi ketika ||a_linear|| lebih dari 0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Saat kamera hanya berjalan pada 60 Hz (selang 16,67 ms) dan IMU berjalan pada 1.000 Hz (selang 1 ms), setiap pembaruan visual membimbing sekitar 16 sampai 17 sampel IMU praintegrasi. Latihan: Berapa jumlah sampel IMU yang dipraintegrasi per bingkai kamera jika kamera melacak pada 50 Hz dan IMU pada 800 Hz?</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas penuh algoritma SLAM pemetaan kota atau kendaraan otonom berskala besar.</p>
<h4>Keterkaitan</h4>
<p>Menyediakan dasar estimasi pose real-time untuk integrasi penuh bersama filter fusi Bab 10.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap pelacakan monokular tanpa IMU sudah mampu mengukur jarak translasi dalam meter secara akurat.</p>
</details>
<details open><summary><h3>D. Kalibrasi Ekstrinsik Kamera-IMU dan Sinkronisasi Waktu</h3></summary>
<p><strong>Catatan:</strong> Keselarasan ruang dan waktu mikrodetik antara pusat optik kamera dengan pusat sumbu inersia.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung dampak selisih waktu stempel (time offset) antara bingkai kamera dan paket IMU terhadap akurasi estimasi pose (Jerald, 2015).</p>
<h4>Poin bahasan</h4>
<p>Transformasi kaku T_imu_cam (rotasi dan lever arm); penanda waktu perangkat keras (hardware timestamping); efek selisih 1–2 ms saat gerakan menoleh cepat; kalibrasi bersama pola papan catur dan gerakan acak.</p>
<h4>Definisi &amp; notasi</h4>
<p>Lever arm adalah vektor jarak fisik antara pusat optik sensor kamera dan pusat massa akselerometer/giroskop di dalam kerangka PCB headset.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Galat sudut akibat selisih stempel waktu dt_off saat berputar pada kecepatan omega: delta_theta = omega * dt_off.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika kamera dan IMU memiliki selisih stempel waktu sebesar 2,0 milidetik saat kepala menoleh pada kecepatan 250 derajat/detik, maka muncul ketidakcocokan sudut sebesar 250 * 0,002 = 0,50 derajat antara gambar dan sensor. Latihan: Hitung ketidakcocokan sudut dalam derajat jika selisih waktu hanya 0,8 milidetik saat kecepatan putar kepala 300 derajat/detik.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas arsitektur bus MIPI CSI-2 maupun detail firmware sinkronisasi pulsa listrik.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi prosedur kalibrasi intrinsik IMU yang telah dipelajari pada Subbab 7.E.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan stempel waktu penerimaan sistem operasi (software arrival time) untuk menyandingkan gambar kamera dengan sampel IMU.</p>
</details>
<details open><summary><h3>E. Pelacakan Kontroler Inside-Out dan Pemetaan Ruang Ulang (Relocalization)</h3></summary>
<p><strong>Catatan:</strong> Metode pelacakan cincin atau titik LED inframerah kontroler serta pemulihan peta ruangan yang tersimpan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memahami sinergi konstelasi LED IR pada kontroler dengan kamera headset serta mekanisme relokalisasi cepat ketika headset dipakai kembali di ruangan lama (Meta Quest 3 Specs, 2025).</p>
<h4>Poin bahasan</h4>
<p>Pola kedipan unik tiap LED kontroler untuk identifikasi; transisi prediksi IMU murni saat kontroler berada di luar FoV kamera (belakang punggung); penyimpanan peta fitur terkompresi (guardian map); relokalisasi menggunakan bag-of-words.</p>
<h4>Definisi &amp; notasi</h4>
<p>Relokalisasi adalah proses mencocokkan fitur visual aktif saat headset dinyalakan kembali ke peta fitur ruangan tersimpan untuk memulihkan batas aman tanpa menggambar ulang.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika jarak perpindahan kontroler dari pusat kamera adalah 0,6 m dan kontroler keluar FoV selama 0,25 s, drift kuadratik akibat bias akselerometer kecil b_a = 0,02 m/s^2 sebesar 0,5 * 0,02 * 0,0625 = 0,000625 m (0,63 mm).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada contoh di atas, oklusi singkat seperempat detik hanya menambah galat sekitar 0,63 mm; namun setelah 2,0 detik di luar pandangan, galat membengkak menjadi 0,5 * 0,02 * 4,0 = 0,040 m atau 4,0 cm. Latihan: Hitung perkiraan drift posisi kontroler setelah 1,5 detik berada di luar bidang pandang jika bias akselerometer residunya 0,03 m/s^2.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas teknologi kontroler self-tracked dengan prosesor kamera tertanam secara penuh di luar gambaran konsep.</p>
<h4>Keterkaitan</h4>
<p>Menjadi pembanding langsung bagi sistem AR markerless dan pemetaan persisten lintas perangkat yang dikaji di Buku 34.</p>
<h4>Kesalahan umum</h4>
<p>Memindahkan sebagian besar perabotan besar atau mengganti tata cahaya ruangan secara drastis dan berharap relokalisasi instan tetap mulus.</p>
</details>
</details>

<details open><summary><h2>Bab 10: Fusi Sensor, Prediksi Pose, dan Pemodelan Latensi Pelacakan</h2></summary>
<p><strong>Catatan:</strong> Menyatukan kecepatan IMU dan ketepatan optik untuk memprediksi posisi kepala di masa depan.</p>
<details open><summary><h3>A. Filter Komplementer untuk Estimasi Orientasi Ringan</h3></summary>
<p><strong>Catatan:</strong> Metode penggabungan frekuensi tinggi giroskop dan frekuensi rendah akselerometer dengan biaya komputasi minimal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang dan menyetel koefisien filter komplementer guna mendapatkan estimasi pitch dan roll yang responsif sekaligus stabil (LaValle, 2023).</p>
<h4>Poin bahasan</h4>
<p>Konsep low-pass untuk akselerometer dan high-pass untuk giroskop; penyetelan konstanta alfa terhadap selang waktu dt; perbandingan latensi terhadap filter kompleks; kegunaan pada kontroler atau perangkat berdaya rendah.</p>
<h4>Definisi &amp; notasi</h4>
<p>Filter komplementer menggabungkan integrasi sudut cepat dari giroskop dengan bobot alfa mendekati 1 dan referensi gravitasi stabil dari akselerometer dengan bobot (1 - alfa).</p>
<h4>Rumus &amp; prosedur</h4>
<p>theta_t = alfa * (theta_(t-1) + omega_t * dt) + (1 - alfa) * theta_aksel; dengan konstanta waktu tau = (alfa * dt) / (1 - alfa).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada laju 500 Hz (dt = 0,002 s) dengan alfa = 0,98, konstanta waktu filter bernilai tau = (0,98 * 0,002) / 0,02 = 0,098 s atau 98 milidetik. Latihan: Hitung nilai alfa yang diperlukan agar konstanta waktu bernilai tepat 0,198 detik pada pencuplikan 500 Hz.</p>
<h4>Batas Cakupan</h4>
<p>Tidak mampu mengestimasi bias giroskop secara adaptif maupun menggabungkan data posisi 6DoF secara langsung.</p>
<h4>Keterkaitan</h4>
<p>Menjadi batu loncatan intuitif menuju Kalman Filter dan EKF pada Subbab 10.B dan 10.C.</p>
<h4>Kesalahan umum</h4>
<p>Memilih alfa terlalu kecil (misalnya 0,70) sehingga guncangan akselerasi saat pengguna melangkah langsung menggoyangkan horizon virtual.</p>
</details>
<details open><summary><h3>B. Filter Kalman Dasar untuk Estimasi Keadaan Linear</h3></summary>
<p><strong>Catatan:</strong> Pendekatan stokastik optimal berbasis matriks kovariansi untuk memperkirakan posisi dan kecepatan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan siklus prediksi dan pembaruan pada Filter Kalman diskrit satu dimensi guna meredam derau pengukuran posisi VR (LaValle, 2023).</p>
<h4>Poin bahasan</h4>
<p>Vektor keadaan x dan kovariansi galat P; kovariansi derau proses Q dan pengukuran R; perhitungan Kalman Gain K; keseimbangan antara responsivitas terhadap gerakan baru dan kelembutan meredam jitter.</p>
<h4>Definisi &amp; notasi</h4>
<p>Kalman Gain K dalam rentang 0 sampai 1 menentukan seberapa besar koreksi dari pengukuran baru dibanding estimasi prediksi model dinamika.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prediksi: x^- = A*x + B*u, P^- = A*P*A^T + Q; Pembaruan: K = P^- * H^T / (H*P^-*H^T + R), x = x^- + K*(z - H*x^-), P = (I - K*H)*P^-.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk estimasi skalar dengan P^- = 4,0 mm^2 dan R = 1,0 mm^2 (H = 1), nilai Kalman Gain adalah K = 4,0 / (4,0 + 1,0) = 0,80. Jika prediksi 100,0 mm dan sensor membaca 105,0 mm, estimasi akhir menjadi 100,0 + 0,80 * 5,0 = 104,0 mm. Latihan: Hitung Kalman Gain dan estimasi akhir apabila R naik menjadi 12,0 mm^2 dengan nilai prediksi serta sensor yang sama.</p>
<h4>Batas Cakupan</h4>
<p>Hanya eksak untuk sistem linear berderau Gaussian dan memerlukan perluasan EKF pada rotasi kuaternion 3D.</p>
<h4>Keterkaitan</h4>
<p>Menyediakan kerangka kerja koreksi statistik untuk Extended Kalman Filter (Subbab 10.C).</p>
<h4>Kesalahan umum</h4>
<p>Menetapkan nilai Q terlalu kecil sehingga filter terlalu lamban mengikuti akselerasi mendadak gerakan kepala atau kontroler.</p>
</details>
<details open><summary><h3>C. Extended Kalman Filter (EKF) pada Manifold Kuaternion</h3></summary>
<p><strong>Catatan:</strong> Metode standar industri untuk memadukan orientasi 3D, posisi, kecepatan, dan bias IMU.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memahami alasan penggunaan Error-State EKF (ESKF) yang memisahkan keadaan nominal kuaternion dengan vektor galat tangen kecil (LaValle, 2023).</p>
<h4>Poin bahasan</h4>
<p>Linierisasi fungsi non-linear menggunakan matriks Jacobian; pemeliharaan kendala norma kuaternion satuan lewat ruang tangen 3D; estimasi online bias giroskop dan akselerometer; penggabungan pembaruan optik tak seragam.</p>
<h4>Definisi &amp; notasi</h4>
<p>Error-State EKF mempropagasi orientasi nominal q dengan aljabar kuaternion penuh, sementara matriks kovariansi P melacak galat sudut kecil 3 komponen agar bebas singularitas.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Vektor galat x_err = [delta_p, delta_v, delta_theta, delta_b_g, delta_b_a] berukuran 15 dimensi; pembaruan orientasi q_baru = q_nom * exp(0,5 * delta_theta).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada sistem ESKF 15 keadaan, matriks kovariansi P berukuran 15 kali 15 = 225 elemen (120 elemen unik karena simetris), jauh lebih ringan dibanding menyimpan korelasi penuh ratusan titik fitur mentah. Latihan: Jika vektor keadaan ditambah 3 parameter selisih skala akselerometer, berapa jumlah total elemen dan elemen unik matriks kovariansi simetrisnya?</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas penurunan simbolik matriks Jacobian 15 kali 15 baris demi baris.</p>
<h4>Keterkaitan</h4>
<p>Mengintegrasikan model drift Bab 7 dengan pengukuran sudut/titik Bab 8 dan Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Melakukan penjumlahan komponen kuaternion linear biasa pada tahap koreksi Kalman sehingga merusak kendala satuan ||q|| = 1.</p>
</details>
<details open><summary><h3>D. Prediksi Pose Jangka Pendek (Motion Prediction)</h3></summary>
<p><strong>Catatan:</strong> Mengekstrapolasi posisi dan orientasi beberapa puluh milidetik ke depan demi mengompensasi jeda render.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung proyeksi orientasi dan translasi masa depan berdasarkan kecepatan sudut dan percepatan terakhir untuk meminimalkan lag visual (Jerald, 2015).</p>
<h4>Poin bahasan</h4>
<p>Horizon prediksi ideal 15–35 ms pada HMD modern; ekstrapolasi kecepatan konstan versus percepatan konstan; batas aman overshoot ketika pengguna berhenti mendadak; koreksi ulang oleh ATW tepat sebelum scan-out layar.</p>
<h4>Definisi &amp; notasi</h4>
<p>Prediksi pose mengestimasi x(t + delta_t_pred) agar bingkai yang selesai dirender tepat saat foton keluar dari layar sesuai dengan arah pandang terbaru pengguna.</p>
<h4>Rumus &amp; prosedur</h4>
<p>theta_pred = theta + omega * dt + 0,5 * alfa * dt^2; p_pred = p + v * dt + 0,5 * a * dt^2.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pengguna mulai menoleh cepat dengan kecepatan 120 derajat/detik dan percepatan 400 derajat/detik^2. Untuk horizon prediksi 20 ms (0,02 s), perubahan sudut terprediksi adalah 120*0,02 + 0,5*400*0,0004 = 2,40 + 0,08 = 2,48 derajat. Latihan: Hitung prediksi sudut untuk horizon 30 ms jika kecepatan awal 90 derajat/detik dan perlambatan (percepatan negatif) -300 derajat/detik^2.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas prediksi gerak berbasis pembelajaran mesin untuk latensi jaringan cloud VR di atas 60 ms.</p>
<h4>Keterkaitan</h4>
<p>Bekerja berpasangan dengan tahap Asynchronous Timewarp pada Bab 12 untuk menekan latensi persepsi.</p>
<h4>Kesalahan umum</h4>
<p>Memasang horizon prediksi terlalu panjang sehingga tepi gambar bergetar atau memantul (overshoot) saat kepala berhenti tiba-tiba.</p>
</details>
<details open><summary><h3>E. Anggaran Latensi dan Evaluasi Galat Pelacakan End-to-End</h3></summary>
<p><strong>Catatan:</strong> Analisis keterlambatan total dari gerakan fisik hingga pembacaan pose di mesin aplikasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun anggaran latensi jalur pelacakan serta mengukur selisih keterlambatan menggunakan metode referensi optik eksternal (LaViola et al., 2017).</p>
<h4>Poin bahasan</h4>
<p>Komponen latensi: integrasi sensor, transfer bus USB/MIPI, pemrosesan VIO/PnP, dan penjadwalan baca aplikasi; target di bawah 20 ms untuk sensasi menempel alami; efek lonjakan jitter waktu terhadap mual pengguna.</p>
<h4>Definisi &amp; notasi</h4>
<p>Latensi pelacakan end-to-end adalah selang waktu antara terjadinya pergerakan fisik nyata dan tersedianya data pose terbaru di memori aplikasi VR.</p>
<h4>Rumus &amp; prosedur</h4>
<p>L_track = t_sensor + t_transport + t_ekstraksi_pose + t_fusi + t_antrean_app.</p>
<h4>Contoh &amp; latihan</h4>
<p>Rincian jalur pelacakan mencakup eksposur IMU 1,0 ms, transfer 0,5 ms, komputasi EKF 1,2 ms, dan penjadwalan aplikasi 1,8 ms sehingga latensi orientasi murni sebesar 4,5 ms (ditambah kamera optik korektif yang berjalan asinkron setiap 16,7 ms). Latihan: Hitung total latensi pelacakan jika waktu transfer naik menjadi 1,5 ms, komputasi menjadi 2,8 ms, dan penjadwalan 2,2 ms dengan eksposur 1,0 ms.</p>
<h4>Batas Cakupan</h4>
<p>Tidak memasukkan waktu render GPU, komposisi, dan pemindaian panel layar yang dibahas lengkap pada Bab 12.</p>
<h4>Keterkaitan</h4>
<p>Menjadi masukan langsung untuk perhitungan anggaran penuh Motion-to-Photon di Bab 12.</p>
<h4>Kesalahan umum</h4>
<p>Hanya mengukur waktu eksekusi rata-rata algoritma tanpa memantau lonjakan persentil ke-99 (p99) yang terasa sebagai patah-patah.</p>
</details>
</details>

<details open><summary><h2>Bab 11: Pipeline Rendering Stereoskopik dan Optimasi GPU VR</h2></summary>
<p><strong>Catatan:</strong> Teknik merender dua sudut pandang mata beresolusi tinggi dengan anggaran waktu bingkai ketat.</p>
<details open><summary><h3>A. Anggaran Waktu Bingkai dan Proyeksi Frustum Asimetris</h3></summary>
<p><strong>Catatan:</strong> Perbedaan kamera perspektif simetris biasa dengan kamera mata kiri dan kanan HMD yang tidak sejajar pusat lensa.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung anggaran waktu render GPU pada 72, 90, serta 120 Hz dan menyusun matriks proyeksi asimetris berdasarkan sudut pandang lensa (LaValle, 2023).</p>
<h4>Poin bahasan</h4>
<p>Batas keras 13,89 ms (72 Hz), 11,11 ms (90 Hz), dan 8,33 ms (120 Hz); penggunaan sudut left, right, up, down asimetris akibat desain hidung dan overlap binokular; pencegahan frame drop.</p>
<h4>Definisi &amp; notasi</h4>
<p>Frustum asimetris adalah piramida pandang yang titik pusat proyeksinya bergeser dari tengah layar agar sejajar dengan sumbu optik lensa dan pusat pupil.</p>
<h4>Rumus &amp; prosedur</h4>
<p>T_frame = 1.000 / f_Hz (ms); batas bidang dekat: l = n * tan(theta_l), r = n * tan(theta_r), t = n * tan(theta_u), b = n * tan(theta_d).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada bidang potong dekat n = 0,10 m dengan sudut dalam (hidung) 42 derajat dan sudut luar (temporal) 55 derajat, maka r = 0,10 * tan(42°) = 0,0900 m dan l = -0,10 * tan(55°) = -0,1428 m untuk mata kiri. Latihan: Hitung anggaran waktu bingkai dalam milidetik untuk layar 96 Hz serta lebar bidang dekat l dan r jika sudut dalam 40 derajat dan luar 52 derajat pada n = 0,05 m.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas pemrograman API grafis tingkat rendah seperti konfigurasi descriptor set Vulkan dari nol.</p>
<h4>Keterkaitan</h4>
<p>Menyambung geometri lensa pada Bab 3 dan menjadi landasan teknik optimasi Subbab 11.B–11.E.</p>
<h4>Kesalahan umum</h4>
<p>Memakai matriks proyeksi simetris standar game monitor datar sehingga objek di tepi layar tampak terdistorsi dan memicu mata lelah.</p>
</details>
<details open><summary><h3>B. Single Pass Instanced dan Multi-View Rendering</h3></summary>
<p><strong>Catatan:</strong> Pemangkasan beban CPU draw call ketika menggambar pemandangan yang hampir sama untuk kedua mata.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan efisiensi Multi-Pass, Single-Pass Instanced, dan ekstensi GPU Multi-View dalam mengurangi duplikasi perintah rendering (Meta Quest 3 Specs, 2025).</p>
<h4>Poin bahasan</h4>
<p>Kelemahan render dua kali terpisah (CPU terbebani 2 kali draw call); pemanfaatan vertex shader instancing dengan indeks SV_RenderTargetArrayIndex; penghematan besar pada SoC seluler seperti Snapdragon XR2 Gen 2.</p>
<h4>Definisi &amp; notasi</h4>
<p>Multi-View Rendering (OVR_multiview / VK_KHR_multiview) mengeksekusi vertex shader sekali per geometri untuk beberapa lapisan array tekstur (mata kiri dan kanan) dalam satu lintasan render.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Penghematan draw call CPU = (N_multipass - N_multiview) / N_multipass * 100%, mendekati 50% untuk adegan simetris penuh.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah adegan VR memiliki 1.200 objek unik. Dengan Multi-Pass, CPU mengirim 2.400 draw call per bingkai; dengan Multi-View hanya 1.200 draw call (hemat 50%), memangkas waktu CPU dari 5,4 ms menjadi 3,0 ms. Latihan: Hitung jumlah draw call yang dihemat dan rasio penghematannya jika adegan memiliki 850 objek yang seluruhnya dirender dengan Multi-View.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas detail mikroarsitektur pipeline shader driver GPU vendor tertentu.</p>
<h4>Keterkaitan</h4>
<p>Sangat penting bagi arsitektur standalone VR pada Bab 5 yang terbatas anggaran daya dan panas.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan efek post-processing screen-space yang tidak sadar array indeks mata sehingga hanya mata kiri yang mendapat efek visual.</p>
</details>
<details open><summary><h3>C. Fixed dan Eye-Tracked Foveated Rendering</h3></summary>
<p><strong>Catatan:</strong> Eksploitasi penurunan ketajaman retina di tepi bidang pandang untuk menghemat beban pixel shader.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung penghematan beban pengisian piksel (fill-rate) saat menerapkan Fixed Foveated Rendering (FFR) maupun Eye-Tracked Foveated Rendering (Jerald, 2015).</p>
<h4>Poin bahasan</h4>
<p>Resolusi puncak pada fovea (2–5 derajat pusat) dan penurunan tajam di perifer; implementasi Variable Rate Shading (VRS) 1x1, 2x2, 4x4; ketajaman perifer FFR statis di tengah layar versus ETFR yang mengikuti pupil.</p>
<h4>Definisi &amp; notasi</h4>
<p>Foveated rendering menurunkan laju pengeksekusian fragment shader pada wilayah perifer layar tanpa mengubah posisi geometri utama demi memangkas kerja GPU.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Piksel ter-shade efektif = jumlah (Luas_zona_i / Faktor_VRS_i); efisiensi = 1 - (Efektif / Total_asli).</p>
<h4>Contoh &amp; latihan</h4>
<p>Suatu layar berjumlah 4.000.000 piksel dibagi menjadi zona tengah 25% (1x1), zona menengah 35% (2x2), dan zona tepi 40% (4x4). Beban shading efektif: 0,25 + 0,35/4 + 0,40/16 = 0,25 + 0,0875 + 0,025 = 0,3625 atau hemat 63,75%. Latihan: Hitung persentase penghematan shading jika zona tengah 20% (1x1), menengah 40% (2x2), dan tepi 40% (4x4).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas desain perangkat keras kamera pelacak mata inframerah secara mendetail.</p>
<h4>Keterkaitan</h4>
<p>Berinteraksi erat dengan karakteristik ketajaman tepi lensa Fresnel dan pancake pada Bab 3.</p>
<h4>Kesalahan umum</h4>
<p>Menyetel level FFR terlalu agresif pada teks antarmuka tepi sehingga huruf terlihat pecah berpetak ketika pengguna melirik.</p>
</details>
<details open><summary><h3>D. Render Target Oversampling, MSAA, dan Anti-Aliasing VR</h3></summary>
<p><strong>Catatan:</strong> Mengatasi hilangnya detail akibat pemetaan ulang distorsi barel lensa dan kerlipan tepi stereoskopik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung ukuran buffer render target ideal dengan faktor oversampling dan mengevaluasi keunggulan MSAA dibandingkan TAA di lingkungan VR (LaValle, 2023).</p>
<h4>Poin bahasan</h4>
<p>Faktor skala resolusi tipikal 1,2 sampai 1,4 kali ukuran panel asli untuk menjaga kerapatan piksel 1:1 di pusat lensa; keunggulan MSAA 4x dalam ketajaman tepi; risiko keburaman gerak dari Temporal Anti-Aliasing (TAA).</p>
<h4>Definisi &amp; notasi</h4>
<p>Oversampling merender citra pada resolusi lebih tinggi daripada panel fisik agar kompresi ruang akibat koreksi distorsi optik tidak mengaburkan bagian tengah gambar.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Resolusi_render = s * Resolusi_panel per sumbu; jumlah piksel total meningkat sebesar s^2 per mata.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika satu mata beresolusi 2.000 kali 2.000 (4,0 megapiksel) dan diberi skala oversampling s = 1,3, target render menjadi 2.600 kali 2.600 = 6,76 megapiksel (naik 69%). Latihan: Tentukan resolusi render dan total megapiksel per mata apabila panel 1.800 kali 1.920 diberi skala oversampling 1,25.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas algoritma super-resolution berbasis jaringan saraf tiruan proprietary seperti DLSS.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi pembahasan PPD layar (Bab 4) dan pra-distorsi optik (Bab 3).</p>
<h4>Kesalahan umum</h4>
<p>Mematikan anti-aliasing sama sekali pada perangkat seluler sehingga garis-garis halus berkerlip berbeda antara mata kiri dan kanan.</p>
</details>
<details open><summary><h3>E. Komposisi Lapisan (Compositor Layers) untuk Teks dan UI Tajam</h3></summary>
<p><strong>Catatan:</strong> Merender panel antarmuka datar atau lengkung langsung ke kompositor tanpa sampel ganda dari adegan 3D.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memanfaatkan Quad Layers dan Cylinder Layers pada kompositor VR untuk menjaga keterbacaan teks kecil sekaligus meringankan GPU (Khronos OpenXR 1.1, 2024/2025).</p>
<h4>Poin bahasan</h4>
<p>Keuntungan pemrosesan satu kali resampling langsung dari tekstur UI ke layar fisik; dukungan overlay dan underlay; penempatan teks di ruang 3D yang bebas artefak distorsi ganda.</p>
<h4>Definisi &amp; notasi</h4>
<p>Compositor Layer adalah tekstur terpisah yang dikirim langsung ke sistem runtime VR agar digabungkan pada tahap koreksi distorsi akhir bersamaan dengan bingkai dunia 3D.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Efisiensi ketajaman UI meningkat karena menghilangkan satu tahap interpolasi bilinear dari buffer adegan sebelum warp lensa.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah panel teks berukuran 1.024 kali 512 piksel yang diletakkan di jarak 2 m menggunakan Quad Layer hanya memakan sekitar 2,1 MB memori tekstur RGBA8, namun mempertahankan ketajaman tiap huruf meski resolusi dunia 3D diturunkan 20%. Latihan: Hitung kebutuhan memori tekstur RGBA8 (4 byte/piksel) untuk satu Cylinder Layer berukuran 2.048 kali 1.024 piksel.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas kerangka kerja tata letak UI web atau CSS 3D yang dikaji pada Buku 35.</p>
<h4>Keterkaitan</h4>
<p>Terhubung langsung dengan panduan ergonomi tipografi antarmuka 3D (Bab 17) dan arsitektur komposisi OpenXR (Bab 18).</p>
<h4>Kesalahan umum</h4>
<p>Merender ratusan teks kecil melayang di dalam tekstur adegan utama yang resolusinya dinamis sehingga menjadi buram saat GPU penuh.</p>
</details>
</details>

<details open><summary><h2>Bab 12: Latensi Motion-to-Photon dan Teknik Reprojection</h2></summary>
<p><strong>Catatan:</strong> Menjaga persepsi dunia tetap kokoh meski terjadi jeda render maupun penurunan laju bingkai sesaat.</p>
<details open><summary><h3>A. Anatomi Latensi Motion-to-Photon (MTP)</h3></summary>
<p><strong>Catatan:</strong> Menelusuri setiap milidetik sejak kepala pengguna bergerak hingga foton baru keluar dari panel layar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memecah komponen latensi Motion-to-Photon (MTP) dan menentukan batas ambang agar dunia virtual terasa statis serta tidak berayun (Jerald, 2015).</p>
<h4>Poin bahasan</h4>
<p>Tahap MTP: akuisisi sensor IMU, transfer data, simulasi CPU, antrean GPU, rendering bingkai, komposisi warp, dan scan-out panel layar; ambang ideal di bawah 20 ms; hubungan MTP dengan cybersickness.</p>
<h4>Definisi &amp; notasi</h4>
<p>Motion-to-Photon (MTP) adalah total jeda waktu dari saat kepala fisik berubah pose hingga piksel baru yang sesuai terpancar ke retina pengguna.</p>
<h4>Rumus &amp; prosedur</h4>
<p>MTP = L_track + L_simulasi_CPU + L_render_GPU + L_antrean + L_kompositor + L_scanout_display.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah sistem VR berjalan pada 90 Hz (11,1 ms/bingkai) dengan pelacakan 3,0 ms, CPU 4,0 ms, GPU 9,0 ms, komposisi 2,0 ms, dan rata-rata waktu scan-out setengah bingkai 5,5 ms sehingga MTP mentah tanpa prediksi mencapai 23,5 ms. Latihan: Hitung MTP mentah pada sistem 120 Hz (scan-out tengah 4,17 ms) jika pelacakan 2,5 ms, CPU 3,0 ms, GPU 6,5 ms, dan komposisi 1,5 ms.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas pengukuran latensi jaringan nirkabel Wi-Fi 6E streaming PC VR secara mendalam.</p>
<h4>Keterkaitan</h4>
<p>Menyambung langsung anggaran latensi pelacakan pada Subbab 10.E dengan mekanisme kompensasi di Subbab 12.B–12.E.</p>
<h4>Kesalahan umum</h4>
<p>Hanya menguji MTP dari log perangkat lunak tanpa memverifikasi kedatangan foton sebenarnya memakai fotodioda layar.</p>
</details>
<details open><summary><h3>B. Asynchronous Timewarp (ATW): Reprojection Rotasi</h3></summary>
<p><strong>Catatan:</strong> Penyelamat darurat berbasis homografi 3DoF yang memutar ulang bingkai terakhir tepat sebelum layar memindai.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan cara ATW mengambil sampel pose kepala terbaru dan menerapkan transformasi rotasi 2D pada tekstur bingkai yang sudah selesai dirender (LaValle, 2023).</p>
<h4>Poin bahasan</h4>
<p>Eksekusi pada utas prioritas tinggi (preemptive GPU queue) 1–2 ms sebelum vsync; mengoreksi selisih yaw, pitch, roll antara saat render dan saat tampil; kegagalan ATW terhadap pergeseran translasi paralaks.</p>
<h4>Definisi &amp; notasi</h4>
<p>Asynchronous Timewarp adalah proses penyesuaian akhir orientasi citra 2D melalui matriks homografi rotasi berbasis selisih kuaternion pose render dan pose terbaru.</p>
<h4>Rumus &amp; prosedur</h4>
<p>H_warp = K * (R_tampil * R_render^(-1)) * K^(-1); selisih waktu koreksi mendekati nol terhadap gerak rotasi kepala terakhir.</p>
<h4>Contoh &amp; latihan</h4>
<p>Saat render selesai, kepala menghadap yaw 10,0 derajat. Dua belas milidetik kemudian tepat sebelum scan-out, giroskop mencatat yaw 11,8 derajat. ATW menggeser tekstur sebesar -1,8 derajat sehingga gambar tetap selaras di retina. Latihan: Jika waktu render berlangsung 15 ms dan pengguna menoleh konstan 160 derajat/detik, berapa derajat sudut koreksi yang harus diterapkan ATW?</p>
<h4>Batas Cakupan</h4>
<p>Tidak dapat menggeser posisi objek depan relatif terhadap latar belakang akibat gerak translasi badan.</p>
<h4>Keterkaitan</h4>
<p>Bekerja berdampingan dengan prediksi pose Subbab 10.D dan diperluas menjadi reprojection translasi pada Subbab 12.C.</p>
<h4>Kesalahan umum</h4>
<p>Mengandalkan ATW sebagai pengganti optimasi aplikasi sehingga objek yang bergerak di dunia virtual selalu tampak berbayang ganda.</p>
</details>
<details open><summary><h3>C. Asynchronous Spacewarp (ASW) dan Reprojection Kedalaman</h3></summary>
<p><strong>Catatan:</strong> Interpolasi gerak translasi serta animasi menggunakan buffer kedalaman (Z-buffer) atau vektor aliran gerak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan sintesis bingkai perantara menggunakan vektor gerak optik (ASW) dan pemetaan kedalaman (Positional Timewarp/PTW) saat laju bingkai anjlok setengahnya (Meta Quest 3 Specs, 2025).</p>
<h4>Poin bahasan</h4>
<p>Penurunan otomatis aplikasi dari 90 Hz ke 45 Hz lalu disisipi bingkai sintetis untuk menjaga tampilan 90 Hz; estimasi motion vector antar dua bingkai berurutan; pemanfaatan Z-buffer untuk paralaks translasi; artefak disoklusi di tepi objek.</p>
<h4>Definisi &amp; notasi</h4>
<p>ASW adalah teknik sintesis bingkai antara dengan mengekstrapolasi posisi piksel dari pasangan bingkai sebelumnya menggunakan vektor gerak dan informasi kedalaman.</p>
<h4>Rumus &amp; prosedur</h4>
<p>p_sintetis = p_t + 0,5 * v_gerak (untuk interpolasi) atau p_t + v_gerak (untuk ekstrapolasi); beban render aplikasi berkurang tepat 50%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Aplikasi gagal mempertahankan 90 Hz (11,1 ms) karena butuh 14,0 ms per bingkai. Saat ASW aktif, aplikasi diberi anggaran 22,2 ms (45 Hz) sementara kompositor mengisi setiap bingkai genap dengan bingkai sintetis untuk tetap menampilkan 90 Hz. Latihan: Berapa anggaran waktu render per bingkai aplikasi saat mode Spacewarp aktif pada panel 72 Hz dan 120 Hz?</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas teknologi frame generation AI untuk game monitor datar berkecepatan tinggi.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi perlindungan kenyamanan ATW (Subbab 12.B) dan strategi profil grafis pada Bab 11.</p>
<h4>Kesalahan umum</h4>
<p>Mengaktifkan ASW permanen pada aplikasi dengan teks tipis berkecepatan tinggi karena tepi huruf rentan melengkung atau bergetar.</p>
</details>
<details open><summary><h3>D. Late Latching dan Penjadwalan Preemption GPU</h3></summary>
<p><strong>Catatan:</strong> Memperbarui pose kamera sedekat mungkin dengan awal proses vertex shading untuk menekan selisih prediksi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan pola late latching dalam alur render VR agar data pose terbaru dibaca GPU tepat sebelum eksekusi perintah gambar dimulai (Jerald, 2015).</p>
<h4>Poin bahasan</h4>
<p>Pembacaan pose konstan buffer di GPU alih-alih di awal siklus logika CPU; pengurangan horizon prediksi 5–10 ms; isolasi antrean GPU berprioritas tinggi agar kompositor tidak terjepit beban render berat.</p>
<h4>Definisi &amp; notasi</h4>
<p>Late latching menunda penyalinan matriks kamera ke GPU hingga detik terakhir sebelum pipeline grafis mengeksekusi draw call sehingga meminimalkan jeda antara pengukuran dan gambar.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pengurangan horizon prediksi: delta_t_hemat = t_render_mulai - t_simulasi_mulai.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika simulasi CPU dimulai pada t = 0 ms dan eksekusi draw GPU baru dimulai pada t = 7,0 ms, late latching memangkas horizon prediksi sebesar 7,0 ms sehingga galat overshoot sudut saat kepala menoleh cepat turun drastis. Latihan: Hitung persentase pengurangan horizon prediksi jika horizon awal adalah 25 ms dan late latching menghemat 8 ms.</p>
<h4>Batas Cakupan</h4>
<p>Tidak mengulas mekanisme penjadwalan kernel sistem operasi maupun konfigurasi hardware queue driver.</p>
<h4>Keterkaitan</h4>
<p>Sangat efektif bila dipadukan bersama prediksi pose di Subbab 10.D.</p>
<h4>Kesalahan umum</h4>
<p>Mengambil pose kepala untuk logika fisika di awal bingkai lalu memakai pose berbeda lagi saat merender tangan virtual tanpa sinkronisasi.</p>
</details>
<details open><summary><h3>E. Dampak Artefak Reprojection terhadap Persepsi Visual</h3></summary>
<p><strong>Catatan:</strong> Mengenali batasan kompensasi bingkai sintetis berupa tepi hitam, judder, dan distorsi disoklusi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mendiagnosis artefak visual akibat kegagalan anggaran waktu bingkai serta merancang langkah pencegahan desain visual yang aman (LaValle, 2023).</p>
<h4>Poin bahasan</h4>
<p>Black smear atau tepi hitam (vignette) saat ATW berputar melewati batas bingkai; judder objek bergerak saat aplikasi berjalan di 45 Hz; efek halo disoklusi di sekeliling tiang tipis pada PTW.</p>
<h4>Definisi &amp; notasi</h4>
<p>Disoklusi terjadi ketika piksel latar belakang yang semula tertutup oleh objek depan tiba-tiba terlihat akibat pergeseran kepala tanpa informasi warna di tekstur asli.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Lebar celah tepi hitam maksimum akibat rotasi cepat delta_theta = omega * dt: delta_piksel = f_piksel * tan(delta_theta).</p>
<h4>Contoh &amp; latihan</h4>
<p>Saat pengguna menoleh sangat cepat 300 derajat/detik dan terjadi stall render 20 ms, sudut selisih mencapai 6,0 derajat. Pada kamera dengan f = 900 piksel, tepi hitam selebar 900 * tan(6°) = 94,6 piksel akan tampak di sisi layar jika tanpa margin overscan. Latihan: Berapa lebar celah tepi hitam dalam piksel jika stall render 15 ms, kecepatan menoleh 200 derajat/detik, dan f = 1.000 piksel?</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas teknik inpainting generatif waktu-nyata untuk menambal wilayah disoklusi.</p>
<h4>Keterkaitan</h4>
<p>Menjembatani kinerja grafis Bab 11–12 dengan ambang kenyamanan manusia pada Bab 15.</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan uji putar kepala cepat saat QA sehingga tepi hitam hanya baru diketahui pengguna akhir.</p>
</details>
</details>

<details open><summary><h2>Bab 13: Interaksi 3D: Kontroler, Pelacakan Tangan, dan Umpan Balik Haptik</h2></summary>
<p><strong>Catatan:</strong> Cara pengguna menunjuk, menggenggam, memanipulasi objek virtual, dan merasakan tekstur sentuhan.</p>
<details open><summary><h3>A. Ergonomi Kontroler 6DoF, Pemetaan Tombol, dan Kapasitif</h3></summary>
<p><strong>Catatan:</strong> Tata letak pemicu, grip, joystick, dan sensor sentuh jari untuk menunjuk serta menggenggam secara alami.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang skema kontrol VR berbasis kontroler 6DoF yang meminimalkan beban kognitif serta kelelahan jari pengguna (LaViola et al., 2017).</p>
<h4>Poin bahasan</h4>
<p>Trigger indeks versus grip tengah untuk aksi menggenggam; sensor sentuh kapasitif untuk animasi gestur ibu jari dan telunjuk; sudut kemiringan pointer alami (15–30 derajat dari sumbu pegangan); penempatan tombol menu terhindar salah tekan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pemetaan ergonomis menyelaraskan fungsi tombol dengan anatomi alami tangan sehingga aksi mengambil barang diwakili tekanan jari tengah (grip) dan menembak/memilih oleh telunjuk (trigger).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Torsi pegangan akibat pergeseran titik berat kontroler dari telapak: tau = m * g * d_cm.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah kontroler bermassa 0,130 kg dengan pusat massa berjarak 0,045 m di depan poros pergelangan menghasilkan torsi statis 0,130 * 9,81 * 0,045 = 0,0574 N*m. Latihan: Hitung torsi statis pada pergelangan jika massa kontroler meningkat menjadi 0,180 kg dengan jarak pusat massa 0,055 m.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas perancangan casing plastik injeksi maupun sirkuit PCB pengisi daya kontroler.</p>
<h4>Keterkaitan</h4>
<p>Menjadi prasyarat bagi perancangan teknik seleksi dan manipulasi 3D pada Subbab 13.B dan 13.C.</p>
<h4>Kesalahan umum</h4>
<p>Memaksa pengguna menahan tombol grip berpegas keras selama puluhan menit untuk memegang pedang atau obor tanpa opsi toggle.</p>
</details>
<details open><summary><h3>B. Teknik Seleksi 3D: Ray-Casting, Go-Go, dan Virtual Hand</h3></summary>
<p><strong>Catatan:</strong> Paradigma utama untuk memilih dan memindahkan benda virtual baik dalam jangkauan lengan maupun jarak jauh.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memilih teknik interaksi optimal antara Virtual Hand, Ray-Casting, dan Go-Go non-linear berdasarkan ukuran target serta jarak objek (LaViola et al., 2017).</p>
<h4>Poin bahasan</h4>
<p>Ray-casting untuk panel UI dan benda jauh; virtual hand untuk manipulasi presisi jarak dekat; pemetaan Go-Go untuk menjangkau benda sedang tanpa berjalan; Hukum Fitts 3D untuk memprediksi waktu seleksi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Hukum Fitts memodelkan waktu seleksi T berdasarkan jarak menuju target D dan lebar sudut atau ukuran target W melalui indeks kesulitan ID.</p>
<h4>Rumus &amp; prosedur</h4>
<p>T = a + b * log2(1 + D / W); lebar sudut target pada jarak d: theta_W = 2 * atan(W / (2 * d)).</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah tombol berlebar 0,10 m berada pada jarak 2,0 m sehingga membentuk sudut 2,86 derajat. Jika pengguna harus mengarahkan sinar sejauh sudut 20 derajat ke tombol tersebut (a = 0,15 s, b = 0,18 s/bit), ID = log2(1 + 20/2,86) = 3,00 bit dan waktu pilih T = 0,15 + 0,18 * 3,00 = 0,69 detik. Latihan: Hitung indeks kesulitan ID dan waktu pilih T apabila ukuran tombol diperbesar dua kali lipat menjadi 0,20 m pada jarak yang sama.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas manipulasi berbasis suara atau perintah bahasa alami.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi desain antarmuka ergonomi dan tata letak panel menu di Bab 17.</p>
<h4>Kesalahan umum</h4>
<p>Membuat target tombol sinar jauh terlalu kecil sehingga getaran alami tangan membuat pengguna kesulitan mengklik.</p>
</details>
<details open><summary><h3>C. Pelacakan Tangan (Hand Tracking) Tanpa Kontroler</h3></summary>
<p><strong>Catatan:</strong> Estimasi posisi 21–26 sendi jari menggunakan kamera optik monokrom untuk interaksi natural tanpa perangkat genggam.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengevaluasi keunggulan dan batasan hand tracking optik dalam aplikasi kolaborasi, presentasi, serta menu harian (Meta Quest 3 Specs, 2025).</p>
<h4>Poin bahasan</h4>
<p>Kerangka tulang tangan 26 titik sendi; gestur dasar pinch (ibu jari-telunjuk) dan telapak terbuka; latensi deteksi 25–45 ms; oklusi antar jari; ketiadaan umpan balik haptik fisik.</p>
<h4>Definisi &amp; notasi</h4>
<p>Hand tracking optik mengekstraksi titik sendi 3D (pose skeleton) dari citra inframerah atau kamera tampak tanpa mengharuskan pengguna mengenakan sarung tangan sensor.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pengenalan gestur pinch aktif ketika jarak Euclidean ujung ibu jari p_t dan ujung telunjuk p_i memenuhi ||p_t - p_i|| &lt; ambang (tipikal 15–20 mm).</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika ujung ibu jari berada pada [0,102, 0,045, -0,310] m dan ujung telunjuk berada pada [0,111, 0,051, -0,305] m, jaraknya akar(0,009^2 + 0,006^2 + 0,005^2) = 0,0119 m atau 11,9 mm sehingga status pinch aktif. Latihan: Hitung jarak antara kedua ujung jari dan tentukan status pinch (ambang 18 mm) jika posisinya [0,200, 0,030, -0,250] m dan [0,214, 0,042, -0,258] m.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas sarung tangan VR berpneumatik atau eksoskeleton jari khusus industri.</p>
<h4>Keterkaitan</h4>
<p>Menjadi bagian penting dalam dukungan ekstensi standar XR_EXT_hand_tracking pada Bab 18.</p>
<h4>Kesalahan umum</h4>
<p>Merancang tombol virtual melayang untuk hand tracking yang membutuhkan penekanan cepat terus-menerus tanpa suara atau kilau visual konfirmasi.</p>
</details>
<details open><summary><h3>D. Fisika Genggaman dan Penyelarasan Benda Virtual</h3></summary>
<p><strong>Catatan:</strong> Mencegah objek menembus tangan atau berputar janggal saat diangkat dengan satu maupun dua tangan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan metode attachment kaku (parenting), pegas-peredam fisika (spring-damper), dan titik snap otomatis untuk genggaman objek berat maupun ringan (Jerald, 2015).</p>
<h4>Poin bahasan</h4>
<p>Parenting kaku untuk benda ringan tanpa tabrakan; simulasi gaya pegas-peredam untuk benda berat dan interaksi meja; genggaman dua tangan (two-handed grab) untuk tuas atau alat besar; penyesuaian jari ke permukaan mesh.</p>
<h4>Definisi &amp; notasi</h4>
<p>Genggaman pegas-peredam menerapkan gaya F = k * x - c * v menuju target tangan agar benda dapat berhenti di dinding meja alih-alih menembus permukaan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>F = k * (p_tangan - p_benda) - c * v_benda; peredaman kritis tercapai saat c = 2 * akar(k * m).</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah kotak bermassa m = 2,0 kg digenggam dengan pegas kekakuan k = 800 N/m. Koefisien redaman kritis bernilai c = 2 * akar(800 * 2,0) = 2 * 40 = 80 N*s/m agar tidak memantul berlebihan. Latihan: Hitung koefisien redaman kritis untuk menggenggam palu bermassa 0,5 kg dengan kekakuan pegas 450 N/m.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas simulasi benda lunak (soft-body) atau fluida partikel saat interaksi genggaman.</p>
<h4>Keterkaitan</h4>
<p>Menyambung logika transformasi hierarki pada Subbab 6.A.</p>
<h4>Kesalahan umum</h4>
<p>Memindahkan benda kaku hanya memakai transformasi lokal saat fisika tabrakan aktif sehingga menghasilkan getaran atau lontaran tak terkendali.</p>
</details>
<details open><summary><h3>E. Umpan Balik Haptik Vibrotaktil dan Pseudo-Haptik</h3></summary>
<p><strong>Catatan:</strong> Merancang pola getaran motor resonansi linear serta ilusi visual untuk memperkuat rasa sentuhan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun kurva amplitudo, frekuensi, dan durasi getaran haptik (LRA/ERM) serta memanfaatkan efek pseudo-haptik guna menyimulasikan berat atau gesekan (LaViola et al., 2017).</p>
<h4>Poin bahasan</h4>
<p>Perbedaan motor ERM lambat versus Linear Resonant Actuator (LRA) cepat (frekuensi optimal 150–250 Hz); efek click pendek 10–30 ms saat menyentuh tombol; ilusi pseudo-haptik lewat perlambatan kursor dan audio.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pseudo-haptik adalah ilusi sensasi resistensi atau tekstur yang dibangun tanpa gaya fisik nyata, melainkan dengan memodulasi gerakan visual kursor dan suara gesekan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Periode satu siklus getaran LRA: T = 1.000 / f_Hz (ms); jumlah gelombang dalam pulsa durasi d = d * f_Hz / 1.000.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah pulsa klik tombol memakai aktuator LRA pada frekuensi 200 Hz selama 25 ms menghasilkan tepat 5 siklus getaran tajam yang langsung terasa tanpa dengung berkepanjangan. Latihan: Hitung jumlah siklus getaran jika pulsa haptik benturan pedang berlangsung selama 80 ms pada frekuensi 175 Hz.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas perancangan rompi haptik seluruh tubuh maupun perangkat force-feedback robotik desktop.</p>
<h4>Keterkaitan</h4>
<p>Bekerja berpasangan dengan audio spasial kontak pada Bab 14 untuk menciptakan sensasi koheren.</p>
<h4>Kesalahan umum</h4>
<p>Memberi getaran beramplitudo 100% terus-menerus selama interaksi panjang yang membuat tangan kebas dan boros baterai.</p>
</details>
</details>

<details open><summary><h2>Bab 14: Audio Spasial Binaural dan Integrasi Multi-Sensori</h2></summary>
<p><strong>Catatan:</strong> Membangun kedalaman ruang suara 360 derajat yang mengunci arah kepala guna meningkatkan kehadiran.</p>
<details open><summary><h3>A. Petunjuk Pendengaran Manusia: ITD, ILD, dan Warna Spektrum</h3></summary>
<p><strong>Catatan:</strong> Bagaimana otak manusia menentukan arah kiri-kanan serta atas-bawah sumber bunyi dengan dua telinga.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung selisih waktu antar telinga (ITD) dan memahami peran perbedaan level (ILD) serta bentuk daun telinga dalam lokalisasi bunyi 3D (LaValle, 2023).</p>
<h4>Poin bahasan</h4>
<p>Interaural Time Difference (ITD) dominan di bawah 1,5 kHz; Interaural Level Difference (ILD) dominan di atas 1,5 kHz; kerucut kebingungan (cone of confusion); peran refleksi daun telinga (pinna) untuk elevasi.</p>
<h4>Definisi &amp; notasi</h4>
<p>ITD adalah jeda kedatangan gelombang suara antara telinga dekat dan telinga jauh akibat diameter kepala; ILD adalah peredaman intensitas suara oleh bayangan akustik kepala.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Model kepala bola Woodworth: ITD = (r / c) * (theta + sin(theta)), dengan jari-jari kepala r sekitar 0,0875 m dan cepat rambat bunyi c = 343 m/s.</p>
<h4>Contoh &amp; latihan</h4>
<p>Suara datang tepat dari arah samping kanan (theta = pi/2 radian). Menggunakan model Woodworth: ITD = (0,0875 / 343) * (1,5708 + 1) = 0,000656 s atau 656 mikrodetik (0,66 ms). Latihan: Hitung estimasi ITD dalam mikrodetik jika sumber suara berada pada sudut 30 derajat (pi/6 radian) dari depan dengan r = 0,0875 m dan c = 343 m/s.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas pemodelan akustik ruang konser fisik atau pengukuran klinis gangguan pendengaran.</p>
<h4>Keterkaitan</h4>
<p>Menjadi dasar teoretis fungsi alih HRTF pada Subbab 14.B.</p>
<h4>Kesalahan umum</h4>
<p>Hanya mengandalkan panning stereo volume kiri-kanan biasa sehingga suara terasa menempel di dalam kepala alih-alih di ruangan.</p>
</details>
<details open><summary><h3>B. Head-Related Transfer Function (HRTF) dan Konvolusi Binaural</h3></summary>
<p><strong>Catatan:</strong> Penyaringan spektral arah bunyi agar headphone biasa mampu mensimulasikan suara dari seluruh penjuru bola.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan proses konvolusi sinyal mono dengan filter impuls HRIR kiri-kanan serta dampak ketidakcocokan HRTF generik terhadap persepsi elevasi (Jerald, 2015).</p>
<h4>Poin bahasan</h4>
<p>Pasangan filter HRIR untuk azimut dan elevasi; beban komputasi konvolusi domain waktu versus FFT; keterbatasan database generik (KEMAR); penyelesaian kerucut kebingungan lewat gerakan kecil kepala.</p>
<h4>Definisi &amp; notasi</h4>
<p>HRTF adalah representasi domain frekuensi dari respons impuls kepala, telinga, dan torso (HRIR) yang memodifikasi bunyi mono menjadi pasangan binaural stereoskopik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>y_L[n] = x[n] * h_L(theta, phi)[n]; y_R[n] = x[n] * h_R(theta, phi)[n], di mana * adalah operasi konvolusi diskrit.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika 16 sumber suara binaural diproses pada laju 48 kHz menggunakan filter HRIR 128 tap dalam domain waktu langsung, jumlah operasi perkalian per detik mencapai 16 * 2 * 128 * 48.000 = 196,6 juta MAC/detik. Latihan: Hitung jumlah operasi perkalian per detik jika jumlah sumber suara aktif ditingkatkan menjadi 24 dengan panjang filter 64 tap pada 48 kHz.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas prosedur pemindaian bentuk daun telinga 3D untuk HRTF personalisasi komersial.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan orientasi kepala terbaru dari sistem pelacakan Bab 6–10 untuk memperbarui filter arah.</p>
<h4>Kesalahan umum</h4>
<p>Mencampur suara efek musik latar (non-diegetic) ke dalam pemroses HRTF sehingga ikut berputar aneh saat pengguna menoleh.</p>
</details>
<details open><summary><h3>C. Atenuasi Jarak, Ambisonik, dan Pemodelan Gema Ruangan</h3></summary>
<p><strong>Catatan:</strong> Menambahkan isyarat jarak fisik lewat hukum kuadrat terbalik, pantulan awal dinding, dan peredaman udara.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang kurva atenuasi jarak dan memahami kelebihan encoding suara medan Ambisonik untuk latar 360 derajat (LaValle, 2023).</p>
<h4>Poin bahasan</h4>
<p>Hukum kuadrat terbalik (-6 dB tiap dua kali lipat jarak); penyerapan frekuensi tinggi oleh udara; pantulan awal (early reflections) sebagai penentu ukuran ruang; format First-Order Ambisonics (4 kanal W, X, Y, Z).</p>
<h4>Definisi &amp; notasi</h4>
<p>Atenuasi jarak menurunkan tekanan suara seiring menjauhnya sumber, sementara pantulan awal memisahkan antara suara langsung dan gema permukaan dinding terdekat.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Delta_SPL = 20 * log10(d_ref / d) desibel; rasio jumlah kanal Ambisonik orde N adalah (N + 1)^2.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sumber suara terukur 70 dB SPL pada jarak referensi 1,0 m. Pada jarak 4,0 m di ruang terbuka, penurunannya 20 * log10(1/4) = -12,04 dB sehingga terdengar sekitar 58,0 dB SPL. Latihan: Hitung tingkat tekanan suara pada jarak 8,0 m dan jumlah kanal untuk format Ambisonik orde ke-3.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas sintesis ray-tracing akustik berbasis GPU multi-pantulan kompleks.</p>
<h4>Keterkaitan</h4>
<p>Berinteraksi erat dengan pemetaan ukuran ruangan virtual dari pelacakan lantai Bab 6.</p>
<h4>Kesalahan umum</h4>
<p>Memasang suara latar ruang gua tanpa mengubah pantulan ketika pengguna melangkah masuk ke dalam lemari atau koridor sempit.</p>
</details>
<details open><summary><h3>D. Latensi Audio, Sinkronisasi Mulut, dan Koherensi Multi-Sensori</h3></summary>
<p><strong>Catatan:</strong> Batas toleransi jeda waktu antara peristiwa visual, getaran haptik, dan terdengarnya bunyi benturan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan anggaran buffer audio agar selisih waktu audio-visual tetap berada di dalam jendela integrasi persepsi otak (Jerald, 2015).</p>
<h4>Poin bahasan</h4>
<p>Batas deteksi asinkroni: audio tidak boleh mendahului visual lebih dari 45 ms atau tertinggal lebih dari 100–125 ms; ukuran buffer audio (128–512 sampel pada 48 kHz); kompensasi latensi nirkabel Bluetooth.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jendela integrasi temporal adalah rentang waktu di mana dua rangsangan berbeda (misalnya benturan gambar dan suara) tetap dipersepsikan sebagai satu peristiwa tunggal.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Latensi_buffer = (N_sampel / f_sampling) * 1.000 milidetik.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada sistem audio 48.000 Hz dengan buffer 256 sampel dan 2 antrean buffer ganda, latensi penyangga audio sebesar (2 * 256 / 48.000) * 1.000 = 10,67 ms. Latihan: Hitung latensi penyangga audio dalam milidetik bila sistem memakai 3 antrean buffer masing-masing 512 sampel pada laju 48 kHz.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas perancangan driver kartu suara ASIO atau protokol transmisi audio Bluetooth LE tingkat chip.</p>
<h4>Keterkaitan</h4>
<p>Menyambung anggaran waktu MTP visual Bab 12 dan respons haptik Bab 13.</p>
<h4>Kesalahan umum</h4>
<p>Membiarkan pengguna memakai earphone Bluetooth berlatensi 180 ms saat bermain gim ritme VR sehingga sinkronisasi suara rusak.</p>
</details>
<details open><summary><h3>E. Peran Audio Spasial dalam Kehadiran (Presence) dan Navigasi</h3></summary>
<p><strong>Catatan:</strong> Pemanfaatan suara sebagai pemandu perhatian pengguna di luar sudut pandang layar 110 derajat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengevaluasi bagaimana isyarat audio spasial memperkuat Place Illusion dan Plausibility Illusion sekaligus membantu navigasi tanpa panah UI penuh (Slater, 2009).</p>
<h4>Poin bahasan</h4>
<p>Menarik pandangan ke arah peristiwa di belakang bahu; kontribusi suara terhadap rasa berada di dalam ruangan; pengurangan beban visual di lingkungan VR yang ramai; aksesibilitas bagi pengguna berpenglihatan terbatas.</p>
<h4>Definisi &amp; notasi</h4>
<p>Place Illusion adalah perasaan berada di tempat yang direpresentasikan dunia virtual, sedangkan Plausibility Illusion adalah keyakinan bahwa peristiwa di dalamnya benar-benar sedang terjadi (Slater, 2009).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Sudut buta horizontal rata-rata di luar FoV 110 derajat mencapai 360 - 110 = 250 derajat, seluruhnya dapat dicakup oleh isyarat suara spasial 360 derajat.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dalam lingkungan pelatihan darurat dengan FoV HMD 110 derajat, sebanyak 69,4% arah ruang berada di luar penglihatan langsung; bunyi alarm terlokalisasi di sudut 150 derajat belakang-kanan dapat mengarahkan kepala pengguna secara refleks. Latihan: Hitung persentase arah horizontal yang tidak terlihat langsung apabila headset memiliki FoV horizontal sebesar 98 derajat.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas desain musik komposisi atau narasi drama audio interaktif.</p>
<h4>Keterkaitan</h4>
<p>Menjadi jembatan menuju evaluasi kehadiran dan kenyamanan manusia di Bab 15 dan Bab 17.</p>
<h4>Kesalahan umum</h4>
<p>Menumpuk belasan sumber suara peringatan bersamaan tanpa prioritas sehingga menutupi instruksi utama pengguna.</p>
</details>
</details>

<details open><summary><h2>Bab 15: Kenyamanan VR: Cybersickness, VAC, dan Konflik Sensori</h2></summary>
<p><strong>Catatan:</strong> Mekanisme fisiologis penyebab pusing, mual, dan mata lelah dalam pengalaman imersif.</p>
<details open><summary><h3>A. Teori Konflik Sensori: Visual vs Sistem Vestibular</h3></summary>
<p><strong>Catatan:</strong> Akar biologis munculnya motion sickness ketika mata melihat gerakan namun telinga dalam merasakan tubuh diam.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan teori konflik sensori antara input optik (aliran optik) dan organ keseimbangan vestibular (kanal semisirkularis serta otolit) (LaValle, 2023).</p>
<h4>Poin bahasan</h4>
<p>Deteksi percepatan linear oleh otolit dan rotasi oleh kanal semisirkularis; ilusi gerak diri (vection) dari aliran optik lebar; teori ketidakstabilan postur; perbedaan kerentanan antar individu.</p>
<h4>Definisi &amp; notasi</h4>
<p>Konflik sensori terjadi saat otak menerima isyarat gerak dari penglihatan yang bertentangan dengan sinyal diam atau arah percepatan berbeda dari sistem vestibular.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Besar ilusi vection berkorelasi positif dengan kecepatan aliran optik dan persentase luas bidang pandang perifer yang bergerak.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pengguna duduk diam di kursi namun kamera VR melaju pada percepatan virtual 4,0 m/s^2. Vestibular membaca 0 m/s^2 sedangkan mata memperkirakan 4,0 m/s^2; selisih absolut 4,0 m/s^2 ini memicu gejala mual jauh lebih cepat daripada kecepatan konstan tanpa percepatan. Latihan: Bandingkan tingkat konflik percepatan antara kamera melaju konstan 5,0 m/s (a = 0) dengan kamera yang berakselerasi dari 0 ke 5,0 m/s dalam 0,5 detik.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas resep farmakologis atau perawatan medis terhadap gangguan keseimbangan kronis.</p>
<h4>Keterkaitan</h4>
<p>Menjadi dasar teoretis perancangan seluruh teknik comfort mode dan lokomosi pada Bab 16.</p>
<h4>Kesalahan umum</h4>
<p>Memindahkan kamera pengguna secara tiba-tiba dengan percepatan tinggi dalam adegan sinematik pembuka tanpa kendali pengguna.</p>
</details>
<details open><summary><h3>B. Konflik Vergence-Accommodation (VAC) dan Kelelahan Mata</h3></summary>
<p><strong>Catatan:</strong> Ketidaksesuaian antara jarak fokus mata (akomodasi) pada layar virtual dan titik silang kedua bola mata (vergence).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung selisih dioptri antara bidang fokus tetap HMD dan objek virtual jarak dekat untuk menghindari kelelahan mata (Hoffman et al., 2008).</p>
<h4>Poin bahasan</h4>
<p>Jarak fokus optik tetap HMD komersial (tipikal 1,3–2,0 m atau 0,5–0,77 dioptri); batas nyaman sekitar plus atau minus 0,33 dioptri (zona Percival); gejala penglihatan kabur dan sakit kepala akibat VAC.</p>
<h4>Definisi &amp; notasi</h4>
<p>Vergence adalah gerak memutar kedua mata ke dalam atau keluar untuk menyatukan citra stereoskopik, sedangkan akomodasi adalah perubahan kelengkungan lensa mata untuk memfokuskan gambar (Hoffman et al., 2008).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Daya dioptri D = 1 / d (meter); konflik VAC = | D_objek - D_layar_virtual | = | 1/d_objek - 1/d_fokus | dioptri.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada headset dengan jarak fokus virtual 2,0 m (0,50 dioptri), sebuah buku dipegang pada jarak 0,40 m (2,50 dioptri). Selisih VAC mencapai |2,50 - 0,50| = 2,00 dioptri, jauh melampaui zona nyaman sehingga memicu tegang mata cepat. Latihan: Hitung selisih VAC dalam dioptri jika objek diletakkan pada jarak 0,80 m pada headset berjarak fokus optik 1,50 m.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas prototipe layar varifokal atau multifokal penelitian masa depan secara teknis penuh.</p>
<h4>Keterkaitan</h4>
<p>Menyambung geometri lensa Bab 3 dan pedoman jarak panel teks di Bab 17.</p>
<h4>Kesalahan umum</h4>
<p>Menempatkan teks petunjuk HUD tepat 25 cm di depan wajah pengguna sepanjang permainan berlangsung.</p>
</details>
<details open><summary><h3>C. Gejala Cybersickness dan Faktor Pemicu Teknis</h3></summary>
<p><strong>Catatan:</strong> Pola gejala mual, disorientasi, dan oculomotor serta hubungannya dengan kesalahan pipeline grafis dan pelacakan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memetakan pemicu perangkat keras dan perangkat lunak terhadap tiga klaster gejala cybersickness (mual, okulomotor, disorientasi) (Jerald, 2015).</p>
<h4>Poin bahasan</h4>
<p>MTP di atas 20 ms; ketidakstabilan laju bingkai (frame drop/stutter); kesalahan skala IPD dan distorsi barel; ketidaksejajaran horizon; durasi pemakaian bertahap bagi pemula.</p>
<h4>Definisi &amp; notasi</h4>
<p>Cybersickness adalah variasi motion sickness akibat paparan lingkungan virtual visual yang dapat terjadi meski pengguna tidak mengalami perpindahan fisik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Risiko paparan naik seiring rasio bingkai terlambat (dropped frame rate) = (N_drop / N_total) * 100%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada sesi 5 menit (300 detik) di laju 90 Hz terdapat 27.000 bingkai. Jika aplikasi mengalami 135 frame drop, rasio bingkai terlambat adalah 0,50% yang mulai terasa mengganggu bagi pengguna sensitif. Latihan: Hitung rasio bingkai terlambat selama sesi 2 menit pada 72 Hz jika tercatat 216 bingkai yang terlewat.</p>
<h4>Batas Cakupan</h4>
<p>Tidak menyusun diagnosis klinis maupun terapi bagi pasien fobia visual.</p>
<h4>Keterkaitan</h4>
<p>Mengaitkan langsung metrik teknis Bab 10–12 dengan protokol pengujian pengguna SSQ pada Bab 17.</p>
<h4>Kesalahan umum</h4>
<p>Melakukan demonstrasi VR kepada pengguna baru langsung dengan wahana roller coaster berputar selama sepuluh menit.</p>
</details>
<details open><summary><h3>D. Adaptasi Pengguna, Variabilitas Individu, dan Efek Setelah Pakai</h3></summary>
<p><strong>Catatan:</strong> Mengapa sebagian pengguna kebal sementara sebagian lain pusing dalam hitungan menit, serta aturan pemulihan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang sesi perkenalan bertahap dan memahami fenomena aftereffects seperti gangguan keseimbangan singkat setelah melepas headset (LaValle, 2023).</p>
<h4>Poin bahasan</h4>
<p>Pengaruh pengalaman sebelumnya, usia, dan kelelahan fisik; kurva adaptasi habituasi lintas beberapa sesi pendek (10–15 menit); pemulihan sensorimotor seusai keluar VR; etika penghentian sesi seketika.</p>
<h4>Definisi &amp; notasi</h4>
<p>Aftereffects adalah persistensi adaptasi sensorimotor sementara seusai melepas headset yang dapat memengaruhi koordinasi tangan-mata atau keseimbangan berdiri.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pedoman durasi pemula aman: sesi pertama dibatasi 10–15 menit diikuti jeda istirahat minimal 10 menit sebelum kembali masuk.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika sebuah laboratorium menyelenggarakan demo VR untuk 30 peserta pemula dengan waktu aman 12 menit pakai dan 3 menit sanitasi/istirahat per siklus menggunakan 3 headset paralel, total waktu yang dibutuhkan adalah (30 / 3) * 15 = 150 menit atau 2,5 jam. Latihan: Hitung total waktu operasional untuk 40 peserta memakai 4 headset dengan siklus 10 menit pakai dan 5 menit jeda/sanitasi.</p>
<h4>Batas Cakupan</h4>
<p>Tidak mencakup studi psikologi klinis jangka panjang tentang disosiasi.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi SOP pengujian kenyamanan dan penyaringan peserta pada Bab 17.</p>
<h4>Kesalahan umum</h4>
<p>Menyarankan pengguna yang sudah merasa pusing untuk memaksakan diri agar cepat terbiasa.</p>
</details>
<details open><summary><h3>E. Daftar Periksa Audit Kenyamanan Pra-Rilis VR</h3></summary>
<p><strong>Catatan:</strong> Metrik terukur yang wajib dilalui sebuah aplikasi sebelum didistribusikan ke pengguna luas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun daftar periksa verifikasi kenyamanan kuantitatif mencakup stabilitas laju bingkai, batas VAC, cakrawala tetap, dan kendali kamera penuh (Jerald, 2015).</p>
<h4>Poin bahasan</h4>
<p>Zero unrequested camera motion; horizon terkunci sejajar gravitasi; jarak baca teks minimal 1,2 m; opsi duduk dan berdiri; konsistensi skala 1:1 antara ruang nyata dan virtual.</p>
<h4>Definisi &amp; notasi</h4>
<p>Audit kenyamanan pra-rilis adalah rangkaian inspeksi sistematis terhadap seluruh adegan untuk menghilangkan pemicu mual yang dapat dicegah secara desain maupun teknis.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Skor kelulusan teknis wajib: 0 frame drop berkepanjangan, MTP kurang dari 20 ms, dan jarak UI berada pada rentang 1,2–3,0 m.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dari 5 kriteria wajib pra-rilis (MTP, frame stability, horizon lock, jarak UI, kendali pengguna), sebuah adegan tutorial yang memiliki kamera zoom otomatis tanpa izin langsung gugur meskipun laju bingkainya stabil 90 Hz. Latihan: Identifikasi dua parameter kuantitatif yang wajib diukur saat mengaudit adegan ruang rapat virtual dengan 8 panel UI melayang.</p>
<h4>Batas Cakupan</h4>
<p>Tidak menggantikan uji coba lapangan menggunakan sampel pengguna nyata dengan kuesioner SSQ.</p>
<h4>Keterkaitan</h4>
<p>Merangkum seluruh prinsip kenyamanan Bab 15 sebagai tolok ukur bagi solusi desain Bab 16 dan Bab 17.</p>
<h4>Kesalahan umum</h4>
<p>Meloloskan rilis aplikasi hanya berdasarkan kenyamanan pengembang yang sudah terbiasa memakai headset setiap hari.</p>
</details>
</details>

<details open><summary><h2>Bab 16: Desain Lokomosi dan Mode Kenyamanan (Comfort Mode)</h2></summary>
<p><strong>Catatan:</strong> Strategi memindahkan pengguna melintasi dunia virtual luas tanpa memicu konflik vestibular.</p>
<details open><summary><h3>A. Lokomosi Alami: Room-Scale dan Redirected Walking</h3></summary>
<p><strong>Catatan:</strong> Berjalan kaki langsung di dalam batas ruang aman maupun pembelokan jalur halus untuk memperluas ruangan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan batas ruang fisik room-scale dengan teknik redirected walking menggunakan kurvatur dan penguatan rotasi yang tidak disadari pengguna (LaValle, 2023).</p>
<h4>Poin bahasan</h4>
<p>Kecocokan 1:1 visual-vestibular pada jalan nyata; batas aman Guardian/Chaperone; konsep curvature gain dan rotation gain; jari-jari lintasan minimum sekitar 22 m untuk belokan tanpa terasa.</p>
<h4>Definisi &amp; notasi</h4>
<p>Redirected walking memutar atau membelokkan dunia virtual sedikit demi sedikit saat pengguna berjalan atau menoleh agar lintasan fisiknya tetap di dalam batas ruangan nyata.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rotation gain g_r = theta_virtual / theta_fisik (rentang tak terdeteksi tipikal 0,67–1,24); curvature gain g_c = 1 / R_meter.</p>
<h4>Contoh &amp; latihan</h4>
<p>Saat pengguna menoleh fisik sebesar 90 derajat, penerapan rotation gain 1,20 memutar dunia virtual sebesar 90 * 1,20 = 108 derajat tanpa memicu kesadaran atau mual berlebih. Latihan: Hitung sudut putar virtual yang dihasilkan bila pengguna berputar fisik 120 derajat dengan rotation gain sebesar 0,80.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas perangkat omni-directional treadmill mekanis berbiaya tinggi.</p>
<h4>Keterkaitan</h4>
<p>Menyambung batasan area pelacakan ruangan pada Bab 8 dan Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Menerapkan curvature gain ekstrem pada ruangan sempit 2 kali 2 m sehingga pengguna langsung sadar jalurnya dibelokkan.</p>
</details>
<details open><summary><h3>B. Teleportasi, Blink, dan Dash Locomotion</h3></summary>
<p><strong>Catatan:</strong> Perpindahan diskrit instan yang memotong fase akselerasi penyebab utama motion sickness.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang mekanisme teleportasi parabolik beserta transisi blink atau dash pendek untuk menjamin kenyamanan pemula (Jerald, 2015).</p>
<h4>Poin bahasan</h4>
<p>Kurva bidik parabolik untuk jangkauan; penanda arah hadap tujuan di lantai; jeda fade-to-black singkat 100–200 ms (blink); perbandingan kenyamanan blink vs perpindahan cepat (dash).</p>
<h4>Definisi &amp; notasi</h4>
<p>Teleportasi diskrit mengganti posisi kamera secara seketika dari titik awal ke titik tujuan tanpa menampilkan aliran optik akselerasi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jangkauan horizontal parabola pada sudut elevasi theta dengan kecepatan awal v0: R = (v0^2 * sin(2 * theta)) / g.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dengan kecepatan luncur bidik virtual v0 = 8,0 m/s dan sudut 45 derajat (g = 9,81 m/s^2), jangkauan maksimum teleportasi sebesar 64,0 / 9,81 = 6,52 m. Latihan: Hitung jangkauan maksimum teleportasi jika kecepatan luncur virtual diubah menjadi 10,0 m/s pada sudut 30 derajat.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas perancangan mekanik platforming atau desain level kompetitif.</p>
<h4>Keterkaitan</h4>
<p>Menjadi pilihan utama comfort mode pada sistem kendali interaksi Bab 13.</p>
<h4>Kesalahan umum</h4>
<p>Melakukan teleportasi berjarak jauh tanpa transisi gelap singkat atau tanpa memperjelas indikator arah hadap tujuan.</p>
</details>
<details open><summary><h3>C. Lokomosi Halus (Smooth Locomotion) dan Reduksi FoV Vignette</h3></summary>
<p><strong>Catatan:</strong> Menyediakan pergerakan joystick mulus bagi pengguna berpengalaman disertai terowongan pembatas pandangan perifer.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengonfigurasi kecepatan jelajah konstan serta ukuran bukaan vignette dinamis (tunneling) saat pengguna bergerak dengan joystick (LaViola et al., 2017).</p>
<h4>Poin bahasan</h4>
<p>Kecepatan konstan 1,4–3,0 m/s tanpa akselerasi lambat; pembatasan strafe dan mundur berkecepatan tinggi; penyempitan FoV perifer menjadi 50–70 derajat secara bertahap ketika bergerak; opsi mati-hidup vignette.</p>
<h4>Definisi &amp; notasi</h4>
<p>Vignette atau tunneling adalah masker hitam lembut di tepi bidang pandang yang menyala saat kamera bergerak untuk menekan aliran optik pemicu vection.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Persentase pengurangan luas aliran optik pada penyempitan FoV lingkaran dari R1 ke R2: 1 - (tan(R2/2) / tan(R1/2))^2.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada headset FoV 110 derajat (setengah sudut 55°), penyempitan vignette menjadi 70 derajat (setengah sudut 35°) memangkas luas aliran optik sebesar 1 - (tan 35° / tan 55°)^2 = 1 - (0,7002 / 1,4281)^2 = 76,0%. Latihan: Hitung persentase pengurangan luas aliran optik apabila vignette menyempit dari 100 derajat menjadi 60 derajat.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas variasi kecepatan kendaraan balap VR atau simulasi terbang bebas.</p>
<h4>Keterkaitan</h4>
<p>Mengaplikasikan langsung prinsip aliran optik perifer dari teori konflik sensori Subbab 15.A.</p>
<h4>Kesalahan umum</h4>
<p>Membuat masker vignette muncul dan hilang seketika secara kasar tanpa kurva transisi halus 100–150 ms.</p>
</details>
<details open><summary><h3>D. Rotasi Diskrit (Snap Turn) dibanding Smooth Turn</h3></summary>
<p><strong>Catatan:</strong> Mengatasi pusing hebat akibat rotasi yaw buatan memakai lompatan sudut tetap 30 atau 45 derajat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan interval sudut snap turn yang optimal agar pengguna tetap menjaga orientasi ruang tanpa merasa pusing akibat putaran kamera (Jerald, 2015).</p>
<h4>Poin bahasan</h4>
<p>Opsi standar snap turn 30°, 45°, dan 90°; jeda cooldown 0,2–0,3 s untuk mencegah putaran tak sengaja; alasan rotasi halus (smooth turn) paling rawan memicu cybersickness; rekomendasi snap turn sebagai bawaan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Snap turn memutar kamera secara instan dengan langkah sudut diskrit guna menghindari sensasi aliran optik rotasi horizontal yang menipu kanal semisirkularis.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jumlah langkah untuk berbalik penuh 180 derajat = 180 / sudut_snap.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dengan snap turn 45 derajat, pengguna cukup menggeser tuas kanan sebanyak 4 kali untuk berbalik arah 180 derajat (atau 8 kali untuk 360 derajat). Latihan: Berapa kali langkah snap turn yang diperlukan untuk berbalik tepat 180 derajat jika pengguna memilih opsi 30 derajat dan opsi 60 derajat?</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas orientasi fisik menggunakan kursi putar bermotor.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi kenyamanan navigasi bersama teleportasi (16.B) dan vignette (16.C).</p>
<h4>Kesalahan umum</h4>
<p>Menjadikan smooth turn lambat 60 derajat/detik sebagai setelan awal tanpa memberi peringatan atau pilihan snap turn.</p>
</details>
<details open><summary><h3>E. Bingkai Referensi Statis (Rest Frame) dan Kokpit Virtual</h3></summary>
<p><strong>Catatan:</strong> Menyediakan jangkar visual tetap seperti rangka mobil, helm, atau lantai kisi agar otak merasa stabil.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang rest frame visual yang tidak menghalangi interaksi namun efektif menurunkan ketidaknyamanan gerak virtual (LaValle, 2023).</p>
<h4>Poin bahasan</h4>
<p>Konsep independen rest frame (hidung virtual, lantai grid, kokpit kendaraan); rasio cakupan rest frame yang ideal (10–25% tepi pandang); warna kontras sedang agar tidak mencuri perhatian fokus.</p>
<h4>Definisi &amp; notasi</h4>
<p>Rest frame adalah elemen visual di dalam dunia virtual yang bergerak serentak mengikuti posisi tubuh fisik pengguna sehingga menjadi patokan diam di depan mata.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rasio cakupan layar aman rest frame: A_rest / A_total berada pada rentang 0,10 hingga 0,25.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada bidang pandang seluas 10.000 derajat persegi, pemasangan dasbor dan pilar kokpit virtual seluas 1.800 derajat persegi memberikan cakupan rest frame 18% yang ampuh menstabilkan persepsi diam. Latihan: Tentukan apakah jangkar referensi seluas 3.500 derajat persegi pada bidang pandang 10.000 derajat persegi masih masuk rentang ideal atau sudah terlalu menutupi pandangan.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas pemodelan interior kendaraan realistis atau tekstur kokpit fotorealistik.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi teknik comfort mode sebelum dievaluasi kuantitatif dengan kuesioner SSQ pada Bab 17.</p>
<h4>Kesalahan umum</h4>
<p>Menggoyangkan kokpit secara penuh mengikuti setiap gundukan jalan tanpa peredaman sehingga merusak fungsi rest frame sebagai acuan stabil.</p>
</details>
</details>

<details open><summary><h2>Bab 17: Antarmuka Pengguna 3D, Ergonomi, dan Evaluasi SSQ</h2></summary>
<p><strong>Catatan:</strong> Prinsip penempatan panel UI nyaman, tipografi tajam, serta metodologi pengukuran kenyamanan terstandar.</p>
<details open><summary><h3>A. Zona Pandang Ergonomi dan Jarak Aman Antarmuka 3D</h3></summary>
<p><strong>Catatan:</strong> Menempatkan informasi penting di kerucut pandang alami agar leher dan mata tidak cepat pegal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memetakan zona pandang horizontal dan vertikal nyaman serta memilih jarak penempatan panel UI antara 1,2 hingga 3,0 meter (LaViola et al., 2017).</p>
<h4>Poin bahasan</h4>
<p>Zona baca nyaman horizontal plus atau minus 30 derajat; vertikal 0 hingga -20 derajat di bawah garis horison; pencegahan gorilla arm syndrome saat tangan terlalu lama diangkat; pemilihan UI world-space vs head-locked.</p>
<h4>Definisi &amp; notasi</h4>
<p>Zona ergonomi VR adalah wilayah ruang 3D di depan kepala yang dapat diamati dan dijangkau tanpa menekuk leher secara ekstrem atau merentangkan lengan terus-menerus.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Lebar maksimum panel nyaman pada jarak d dengan sudut total alpha: W = 2 * d * tan(alpha / 2).</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk panel melayang di jarak d = 2,0 m yang muat dalam sudut nyaman total 60 derajat (±30°), lebar panel maksimum adalah 2 * 2,0 * tan(30°) = 2,31 m. Latihan: Hitung lebar maksimum panel nyaman pada jarak 1,5 m jika batas sudut pandang nyaman dibatasi total 50 derajat.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas desain grafis ikonografi merek atau sistem warna pemasaran aplikasi.</p>
<h4>Keterkaitan</h4>
<p>Menyambung batasan VAC pada Subbab 15.B dan dukungan Compositor Layers pada Subbab 11.E.</p>
<h4>Kesalahan umum</h4>
<p>Menempelkan HUD status bar tepat di sudut kanan atas penglihatan sehingga pengguna harus melirik tajam ke sudut lensa yang paling buram.</p>
</details>
<details open><summary><h3>B. Tipografi VR dan Kalkulasi Ukuran Huruf dalam Menit Busur</h3></summary>
<p><strong>Catatan:</strong> Menentukan ukuran teks minimal dalam satuan sudut visual berdasarkan kerapatan piksel per derajat (PPD).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung tinggi fisik huruf minimal agar keterbacaan tetap jernih pada headset beresolusi 20 hingga 25 PPD (Meta Quest 3 Specs, 2025).</p>
<h4>Poin bahasan</h4>
<p>Ketajaman minimum huruf tubuh sekitar 20–30 menit busur (0,33–0,50 derajat); konversi tinggi piksel terhadap PPD; pilihan fon sans-serif tebal bersih; kontras tinggi di latar gelap lembut alih-alih putih silau.</p>
<h4>Definisi &amp; notasi</h4>
<p>Menit busur (arcminute) adalah 1/60 derajat; ukuran sudut menentukan besar bayangan huruf di retina terlepas dari seberapa jauh panel diletakkan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>h_meter = 2 * d * tan(theta_menit / (2 * 60)); jumlah piksel vertikal huruf = (theta_menit / 60) * PPD.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada headset 25 PPD, teks berukuran 24 menit busur (0,40 derajat) membutuhkan 0,40 * 25 = 10 piksel tinggi huruf x-height. Pada jarak d = 2,0 m, tinggi fisiknya 2 * 2,0 * tan(0,20°) = 0,0140 m atau 14,0 mm. Latihan: Hitung tinggi piksel dan tinggi fisik (mm) untuk huruf berukuran 30 menit busur pada jarak 1,8 m menggunakan headset 25 PPD.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas lisensi fon komersial atau dukungan skrip kaligrafi kompleks.</p>
<h4>Keterkaitan</h4>
<p>Mengaplikasikan langsung metrik resolusi PPD yang telah dibahas pada Bab 4.</p>
<h4>Kesalahan umum</h4>
<p>Menyalin ukuran fon monitor desktop 12 pt begitu saja ke ruang 3D tanpa memperhitungkan jarak baca dan batas PPD.</p>
</details>
<details open><summary><h3>C. Simulator Sickness Questionnaire (SSQ): Skala dan Pembobotan</h3></summary>
<p><strong>Catatan:</strong> Instrumen ilmiah standar untuk mengukur tingkat mual, ketegangan mata, dan disorientasi pengguna VR.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung skor subskala Nausea (N), Oculomotor (O), Disorientation (D), dan Total Score (TS) menggunakan rumus pembobotan SSQ (Kennedy et al., 1993).</p>
<h4>Poin bahasan</h4>
<p>16 gejala terbagi dalam tiga klaster; skala keparahan 0 (tidak ada), 1 (ringan), 2 (sedang), 3 (berat); faktor pengali standar Kennedy (N: 9,54; O: 7,58; D: 13,92; TS: 3,74); interpretasi ambang kenyamanan.</p>
<h4>Definisi &amp; notasi</h4>
<p>SSQ adalah kuesioner laporan mandiri yang memetakan intensitas 16 gejala ketidaknyamanan simulator ke dalam empat skor standar (Kennedy et al., 1993).</p>
<h4>Rumus &amp; prosedur</h4>
<p>N = jumlah_N * 9,54; O = jumlah_O * 7,58; D = jumlah_D * 13,92; TS = (jumlah_N + jumlah_O + jumlah_D) * 3,74.</p>
<h4>Contoh &amp; latihan</h4>
<p>Seorang peserta setelah uji VR mencatat jumlah skor mentah N = 2, O = 3, dan D = 1. Skor subskalanya adalah N = 19,08; O = 22,74; D = 13,92; serta Total Score TS = (2 + 3 + 1) * 3,74 = 22,44. Latihan: Hitung skor N, O, D, dan TS apabila seorang peserta lain melaporkan jumlah skor mentah N = 1, O = 4, dan D = 2.</p>
<h4>Batas Cakupan</h4>
<p>Tidak digunakan sebagai alat diagnosis medis klinis bagi pasien gangguan saraf atau vertigo.</p>
<h4>Keterkaitan</h4>
<p>Menjadi instrumen evaluasi resmi bagi keberhasilan mitigasi Bab 15 dan Bab 16.</p>
<h4>Kesalahan umum</h4>
<p>Menjumlahkan skor mentah 16 item secara langsung tanpa menerapkan faktor pembobotan Kennedy sehingga skor tidak dapat dibandingkan antar riset.</p>
</details>
<details open><summary><h3>D. Desain Uji Coba Pengguna: Pra-Paparan dan Pasca-Paparan</h3></summary>
<p><strong>Catatan:</strong> Merancang protokol pengujian kenyamanan yang etis, bebas bias, dan dapat direproduksi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun tahapan eksperimen uji kenyamanan VR dengan membandingkan skor SSQ sebelum dan sesudah sesi (LaViola et al., 2017).</p>
<h4>Poin bahasan</h4>
<p>Pengisian baseline pra-uji (atau skrining kondisi sehat); randomisasi urutan kondisi (counterbalancing); ukuran sampel minimal 15–20 peserta untuk perbandingan awal; hak peserta berhenti kapan saja.</p>
<h4>Definisi &amp; notasi</h4>
<p>Delta SSQ adalah selisih skor pasca-paparan dikurangi skor pra-paparan untuk mengisolasi dampak murni aplikasi dari kelelahan bawaan peserta.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Delta_TS = TS_pasca - TS_pra; rata-rata kelompok = jumlah(Delta_TS_i) / n.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada uji A/B mode lokomosi (n = 20), mode teleportasi mencatat rata-rata Delta_TS = 6,5 sedangkan smooth locomotion tanpa vignette mencatat Delta_TS = 28,4. Penurunan ketidaknyamanan sebesar (28,4 - 6,5)/28,4 = 77,1%. Latihan: Hitung persentase penurunan Delta_TS bila penggunaan vignette berhasil menurunkan rata-rata skor dari 30,0 menjadi 12,0.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas analisis statistik inferensial multivariat lanjutan di luar perbandingan selisih rata-rata.</p>
<h4>Keterkaitan</h4>
<p>Mengintegrasikan konsep adaptasi dan etika keamanan pengguna pada Subbab 15.D.</p>
<h4>Kesalahan umum</h4>
<p>Hanya menguji teman tim internal pengembang dan mengabaikan populasi pengguna awam yang rentan terhadap cybersickness.</p>
</details>
<details open><summary><h3>E. Pengukuran Kehadiran (Presence) dan Beban Kerja Kognitif</h3></summary>
<p><strong>Catatan:</strong> Menyeimbangkan kenyamanan dengan rasa benar-benar berada di dunia virtual dan kemudahan tugas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengombinasikan evaluasi kenyamanan SSQ dengan kuesioner Presence serta indeks beban kerja agar aplikasi tetap imersif sekaligus ringan dipelajari (Slater, 2009).</p>
<h4>Poin bahasan</h4>
<p>Keseimbangan comfort vs immersion (terlalu banyak vignette dapat mengurangi kehadiran); pemantauan jumlah salah tekan tombol; observasi gerakan menoleh alami; dokumentasi umpan balik kualitatif pasca-sesi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Evaluasi holistik UX VR menilai tiga sumbu bersamaan: kenyamanan fisiologis, efisiensi tugas (kecepatan dan galat), serta intensitas rasa kehadiran.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tingkat keberhasilan tugas = (N_berhasil_tanpa_bantuan / N_total_percobaan) * 100%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dari 25 peserta uji coba tugas membuka panel kontrol, sebanyak 22 peserta berhasil menyelesaikannya dalam waktu di bawah 15 detik tanpa bantuan pemandu (rasio keberhasilan 88,0%), namun 3 orang gagal karena ikon terlalu kecil. Latihan: Hitung rasio keberhasilan tugas apabila 27 dari 32 peserta mampu menyelesaikan simulasi prosedur evakuasi tanpa bantuan.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas pengukuran gelombang otak EEG atau respons kulit galvanik (GSR) secara laboratorium.</p>
<h4>Keterkaitan</h4>
<p>Menyambung konsep Place Illusion dan Plausibility Illusion dari Subbab 14.E.</p>
<h4>Kesalahan umum</h4>
<p>Hanya memaksimalkan efek dramatis yang mengejutkan sambil mengabaikan lonjakan skor mual peserta.</p>
</details>
</details>

<details open><summary><h2>Bab 18: Standar Lintas Platform OpenXR 1.1</h2></summary>
<p><strong>Catatan:</strong> Arsitektur lapisan abstraksi terbuka yang menyatukan aplikasi VR lintas produsen perangkat keras.</p>
<details open><summary><h3>A. Arsitektur OpenXR: Aplikasi, Loader, dan Runtime</h3></summary>
<p><strong>Catatan:</strong> Mengakhiri fragmentasi SDK vendor lewat antarmuka C terbuka yang dikelola Khronos Group.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan alur komunikasi antara aplikasi VR, OpenXR Loader, lapisan API (API layers), dan runtime vendor seperti Quest, SteamVR, atau Windows XR (Khronos OpenXR 1.1, 2024/2025).</p>
<h4>Poin bahasan</h4>
<p>Pembuatan XrInstance dan XrSystemId; peran Loader memilih runtime aktif sistem operasi; API layer untuk validasi dan debugging; dukungan inti baru di OpenXR 1.1 (ruang lokal lantai, ekstensi yang dipromosikan).</p>
<h4>Definisi &amp; notasi</h4>
<p>OpenXR adalah standar API terbuka bebas royalti yang memisahkan kode aplikasi dari spesifikasi perangkat keras headset dan kontroler tertentu.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rasio pengurangan pemeliharaan SDK untuk M aplikasi lintas N platform turun dari M * N jalur kode menjadi M + N implementasi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah studio mengembangkan 3 aplikasi VR yang harus berjalan di 4 headset berbeda. Tanpa OpenXR diperlukan 3 * 4 = 12 integrasi SDK terpisah; dengan OpenXR cukup 3 + 4 = 7 modul (hemat 5 jalur integrasi atau 41,7%). Latihan: Hitung jumlah jalur integrasi yang dihemat bila 4 aplikasi dijalankan di 5 ekosistem headset menggunakan OpenXR.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas sejarah penuh API grafis web atau antarmuka WebXR pada browser (lihat Buku 35).</p>
<h4>Keterkaitan</h4>
<p>Menyatukan konsep platform standalone dan PC VR (Bab 5) dalam satu arsitektur perangkat lunak portabel.</p>
<h4>Kesalahan umum</h4>
<p>Memanggil API khusus satu merek headset secara langsung untuk fungsi dasar padahal sudah tersedia padanannya di inti OpenXR 1.1.</p>
</details>
<details open><summary><h3>B. Siklus Hidup Sesi (XrSession) dan Loop Bingkai Standar</h3></summary>
<p><strong>Catatan:</strong> Urutan sinkronisasi ketepatan waktu antara runtime, penjadwalan CPU, dan kompositor GPU.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memetakan alur xrWaitFrame, xrBeginFrame, render swapchain, dan xrEndFrame beserta transisi state sesi OpenXR (Khronos OpenXR 1.1, 2024/2025).</p>
<h4>Poin bahasan</h4>
<p>State sesi: IDLE, READY, SYNCHRONIZED, VISIBLE, FOCUSED, STOPPING; pengambilan predictedDisplayTime dari xrWaitFrame; pengambilan dan pelepasan XrSwapchainImage; pengiriman lapisan proyeksi pada xrEndFrame.</p>
<h4>Definisi &amp; notasi</h4>
<p>Siklus bingkai OpenXR adalah kontrak sinkronisasi ketat agar aplikasi merender adegan tepat untuk waktu tampil yang diprediksi runtime.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Durasi selang prediksi tampil ideal: predictedDisplayPeriod = 1.000 / refresh_rate_Hz milidetik.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada headset 90 Hz, xrWaitFrame mengembalikan predictedDisplayPeriod = 11,11 ms dan aplikasi wajib menyelesaikan xrBeginFrame hingga xrEndFrame sebelum tenggat tersebut agar tidak melewatkan vsync. Latihan: Tentukan nilai predictedDisplayPeriod dalam milidetik untuk sesi OpenXR pada headset 72 Hz dan 120 Hz.</p>
<h4>Batas Cakupan</h4>
<p>Tidak menyertakan kode sumber bahasa C++ penuh untuk inisialisasi Vulkan atau Direct3D 12.</p>
<h4>Keterkaitan</h4>
<p>Mengimplementasikan anggaran waktu bingkai (Bab 11) dan latensi MTP (Bab 12) dalam protokol industri nyata.</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan pemeriksaan boolean shouldRender dari xrWaitFrame sehingga GPU tetap merender penuh saat headset sedang dilepas pengguna.</p>
</details>
<details open><summary><h3>C. Ruang Referensi OpenXR: VIEW, LOCAL, dan STAGE</h3></summary>
<p><strong>Catatan:</strong> Standarisasi titik asal koordinat untuk pengalaman duduk, berdiri, hingga room-scale penuh.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memilih tipe XrReferenceSpace yang tepat (VIEW, LOCAL, STAGE, dan LOCAL_FLOOR pada OpenXR 1.1) sesuai kebutuhan aplikasi (Khronos OpenXR 1.1, 2024/2025).</p>
<h4>Poin bahasan</h4>
<p>VIEW (terkunci di mata pengguna); LOCAL (origin setinggi kepala saat mulai, untuk duduk); STAGE (lantai datar tengah batas aman, untuk berdiri room-scale); LOCAL_FLOOR (dipromosikan inti OpenXR 1.1).</p>
<h4>Definisi &amp; notasi</h4>
<p>XrReferenceSpace mendefinisikan sistem koordinat acuan agar fungsi xrLocateViews dan xrLocateSpace menghasilkan posisi 6DoF yang konsisten antar headset.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tinggi lantai virtual pada ruang LOCAL_FLOOR selalu memenuhi koordinat Y = 0,00 m terlepas dari tinggi badan pengguna.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pengguna setinggi 1,75 m dan pengguna anak 1,35 m masuk ke simulasi lab memakai ruang LOCAL_FLOOR; keduanya melihat permukaan lantai sejajar lantai nyata dan tinggi meja 0,80 m akurat sesuai tubuh masing-masing. Latihan: Sebutkan perbedaan posisi Y kepala pengguna saat duduk (tinggi mata 1,20 m) pada ruang LOCAL dibandingkan ruang STAGE.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas spatial anchor AR persisten lintas sesi yang berada di cakupan Buku 34.</p>
<h4>Keterkaitan</h4>
<p>Menyambung langsung hierarki transformasi ruang lantai dan ruang mata pada Subbab 6.E.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan ruang LOCAL untuk game room-scale yang mengharuskan pengguna mengambil barang di lantai sehingga tinggi benda meleset.</p>
</details>
<details open><summary><h3>D. Sistem Aksi (Action System) dan Profil Interaksi Kontroler</h3></summary>
<p><strong>Catatan:</strong> Memisahkan logika tombol di game dari merek fisik kontroler melalui pengikatan semantik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang Action Set, Action (boolean, float, pose, haptic), serta pengikatan saran interaksi (interaction profile) lintas perangkat (Khronos OpenXR 1.1, 2024/2025).</p>
<h4>Poin bahasan</h4>
<p>Pemetaan semantik (misalnya 'ambil_objek', 'lompat') dibanding kode tombol keras; dukungan otomatis kontroler Quest Touch, Valve Index, dan Vive; pengiriman getaran lewat xrApplyHapticFeedback.</p>
<h4>Definisi &amp; notasi</h4>
<p>Action System OpenXR mengabstraksikan masukan perangkat keras menjadi niat interaksi logis sehingga aplikasi tetap berjalan pada kontroler generasi baru tanpa kompilasi ulang.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Satu Action bertipe float berada pada rentang terstandardisasi [0,0; 1,0] untuk tarikan pemicu analog.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika sebuah aplikasi memiliki 12 aksi pengguna dan mendukung 3 profil kontroler standar lewat OpenXR interaction profiles, pemetaan hanya perlu ditulis sebagai 3 tabel binding deklaratif tanpa percabangan if-else vendor di dalam logika gim. Latihan: Berapa jumlah entri pemetaan deklaratif total jika 15 aksi masing-masing memiliki binding untuk 4 profil kontroler?</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas desain antarmuka pengaturan ulang tombol (remapping) khusus pengguna akhir.</p>
<h4>Keterkaitan</h4>
<p>Mempermudah penerapan ergonomi kontroler dan haptik yang dirancang pada Bab 13.</p>
<h4>Kesalahan umum</h4>
<p>Menulis logika aplikasi berdasarkan nama tombol fisik spesifik satu vendor sehingga kontroler merek lain gagal merespons.</p>
</details>
<details open><summary><h3>E. Ekstensi Kunci OpenXR: Hand Tracking, Passthrough, dan Performance</h3></summary>
<p><strong>Catatan:</strong> Memanfaatkan fitur modern di luar spesifikasi inti tanpa merusak portabilitas lintas perangkat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengelola deteksi ketersediaan ekstensi OpenXR secara aman (graceful fallback) untuk fitur seperti hand tracking, pelacakan mata, dan mode performa (Khronos OpenXR 1.1, 2024/2025).</p>
<h4>Poin bahasan</h4>
<p>XR_EXT_hand_tracking untuk 26 titik sendi; XR_EXT_eye_gaze_interaction untuk foveated rendering dan seleksi pandangan; XR_FB_display_refresh_rate untuk perpindahan 72/90/120 Hz; mekanisme pemeriksaan ekstensi saat inisialisasi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Ekstensi OpenXR memperkaya kemampuan aplikasi pada perangkat keras yang mendukung sembari mewajibkan aplikasi memeriksa ketersediaannya agar tidak gagal berjalan pada headset dasar.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Logika kompatibilitas wajib: jika ekstensi aktif maka gunakan jalur fitur lanjut, jika tidak aktif maka beralih otomatis ke jalur kontroler standar.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah aplikasi memeriksa 3 ekstensi opsional (hand tracking, eye gaze, refresh rate). Dengan pengecekan graceful fallback, aplikasi tetap berjalan lancar pada 100% populasi perangkat baik yang hanya memiliki 0 ekstensi maupun seluruh 3 ekstensi. Latihan: Berapa banyak kombinasi status ketersediaan biner yang mungkin muncul dari 4 ekstensi opsional OpenXR?</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas ekstensi eksperimental vendor yang belum distandardisasi lintas ekosistem.</p>
<h4>Keterkaitan</h4>
<p>Menyambung pelacakan tangan (Subbab 13.C) dan foveated rendering (Subbab 11.C).</p>
<h4>Kesalahan umum</h4>
<p>Mengaktifkan nama ekstensi opsional saat membuat XrInstance tanpa memeriksa daftar ekstensi yang didukung runtime sehingga aplikasi langsung tertutup.</p>
</details>
<details open><summary><h3>F. Lapisan Validasi API OpenXR dan Pengujian Kompatibilitas Lintas Runtime</h3></summary>
<p><strong>Catatan:</strong> Deteksi dini kesalahan penggunaan pointer, sinkronisasi swapchain, dan pelanggaran spesifikasi sebelum rilis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengaktifkan OpenXR API Validation Layer untuk memverifikasi kesesuaian pemanggilan fungsi runtime di berbagai ekosistem headset (Khronos OpenXR 1.1, 2024/2025).</p>
<h4>Poin bahasan</h4>
<p>Aktivasi XR_APILAYER_LUNARG_core_validation; pemeriksaan kode balik XrResult setiap panggilan API; pengujian silang antara runtime Quest, SteamVR, dan simulator headless; penangkapan memory leak XrSpace dan XrSwapchain.</p>
<h4>Definisi &amp; notasi</h4>
<p>API Validation Layer adalah lapisan perantara opsional antara aplikasi dan OpenXR Loader yang memeriksa kebenaran argumen, urutan siklus hidup sesi, serta manajemen memori sumber daya XR.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rasio cakupan uji kompatibilitas runtime = (N_runtime_lulus / N_runtime_target) * 100%, dengan target 100% tanpa pesan error validasi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Saat menguji sebuah aplikasi pada 3 runtime (Quest Link, SteamVR, dan simulator OpenXR), lapisan validasi menangkap 1 pelanggaran urutan karena xrEndFrame dipanggil sebelum xrReleaseSwapchainImage. Setelah diperbaiki, ketiga runtime lulus dengan 0 error validasi (cakupan 100%). Latihan: Hitung persentase cakupan uji kompatibilitas jika aplikasi telah lulus validasi penuh pada 4 dari 5 runtime target dan jelaskan risiko merilis saat masih terdapat error XR_ERROR_CALL_ORDER_INVALID.</p>
<h4>Batas Cakupan</h4>
<p>Tidak menggantikan pengujian performa GPU fisik maupun uji kenyamanan fisiologis SSQ di perangkat asli.</p>
<h4>Keterkaitan</h4>
<p>Menyambung seluruh kontrak siklus hidup sesi OpenXR 1.1 pada Subbab 18.A–18.E serta tahap QA pra-rilis Bab 20.C.</p>
<h4>Kesalahan umum</h4>
<p>Menjalankan lapisan validasi penuh hanya di build rilis atau mengabaikan kode balik XrResult saat mengembangkan fitur baru.</p>
</details>
</details>

<details open><summary><h2>Bab 19: Pola Aplikasi VR dan Lanskap Industri Lokal Indonesia</h2></summary>
<p><strong>Catatan:</strong> Penerjemahan arsitektur teknis VR ke dalam produk permainan, pelatihan, terapi, dan pasar Indonesia.</p>
<details open><summary><h3>A. Arsitektur Teknis Gim VR: Fisika, Performa, dan Kenyamanan</h3></summary>
<p><strong>Catatan:</strong> Keseimbangan visual atraktif, interaksi fisika responsif, dan disiplin laju bingkai konstan 90–120 Hz.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang arsitektur teknis gim VR berfokus pada pemangkasan anggaran waktu CPU/GPU, pooling objek, dan pilihan kenyamanan modular (Jerald, 2015).</p>
<h4>Poin bahasan</h4>
<p>Laju pembaruan fisika sinkron terhadap laju layar (72/90/120 Hz); penggunaan object pooling untuk menghindari jeda garbage collection; pencahayaan baked lightmap alih-alih bayangan dinamis penuh; menu kenyamanan wajib.</p>
<h4>Definisi &amp; notasi</h4>
<p>Baked lightmap menyimpan hasil perhitungan pencahayaan tidak langsung ke dalam tekstur statis agar GPU seluler tidak terbebani perhitungan cahaya real-time berbiaya tinggi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kapasitas anggaran segitiga per bingkai pada standalone VR tipikal berada di kisaran 300.000–750.000 segitiga agar waktu GPU tetap di bawah 11 ms.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika satu adegan permainan memiliki 180 objek masing-masing 2.500 segitiga, total geometri mencapai 450.000 segitiga yang masih aman untuk SoC standalone; namun jika ditambah partikel ledakan tanpa batas hingga 1.200.000 segitiga, laju bingkai akan turun ke 45 Hz. Latihan: Hitung total segitiga adegan dengan 120 objek berdetail 4.000 segitiga dan tentukan apakah masih berada di batas atas 750.000 segitiga.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas perancangan narasi, monetisasi toko aplikasi, atau strategi pemasaran gim.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan seluruh teknik optimasi GPU pada Bab 11 dan kenyamanan lokomosi pada Bab 16.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan lampu bayangan dinamis beresolusi tinggi di setiap ruangan sehingga memicu frame drop hebat pada headset standalone.</p>
</details>
<details open><summary><h3>B. Arsitektur Simulasi Pelatihan (Training) Berbasis VR</h3></summary>
<p><strong>Catatan:</strong> Struktur pencatatan metrik keterampilan, skenario bercabang, dan verifikasi prosedur keselamatan kerja.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang arsitektur modul pelatihan VR yang mencakup state machine prosedur langkah kerja, perekaman log kesalahan, dan evaluasi pasca-latihan (LaViola et al., 2017).</p>
<h4>Poin bahasan</h4>
<p>Representasi SOP dalam finite state machine (FSM); perekaman telemetri waktu penyelesaian dan kesalahan urutan; mode demonstrasi (guided) vs mode ujian (unassisted); laporan dasbor instruktur.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pelatihan berbasis VR menggabungkan lingkungan kerja 1:1 dengan pencatatan kuantitatif terhadap kepatuhan prosedur keselamatan dan ketepatan motorik peserta.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Skor kompetensi pelatihan: S = jumlah(bobot_i * lulus_i) - penalti_kesalahan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah modul K3 memiliki 5 langkah masing-masing berbobot 20 poin dengan penalti 5 poin tiap salah urutan. Peserta menyelesaikan seluruh 5 langkah namun sekali lupa memakai sarung tangan isolasi sehingga skornya 100 - 5 = 95 poin. Latihan: Hitung skor akhir peserta jika 4 dari 5 langkah diselesaikan benar (bobot 20 poin) dengan 2 kali kesalahan urutan (penalti 5 poin per kejadian).</p>
<h4>Batas Cakupan</h4>
<p>Tidak mengulas kurikulum keselamatan kerja industri spesifik maupun studi kasus domain luas (lihat Buku 36).</p>
<h4>Keterkaitan</h4>
<p>Memanfaatkan fisika genggaman presisi Bab 13 dan metode evaluasi UX pada Bab 17.</p>
<h4>Kesalahan umum</h4>
<p>Membangun visual pabrik yang indah tetapi tidak memiliki sistem logging kesalahan untuk mengukur peningkatan kompetensi peserta.</p>
</details>
<details open><summary><h3>C. Arsitektur Aplikasi Terapi Eksposur dan Relaksasi VR</h3></summary>
<p><strong>Catatan:</strong> Desain kendali terapis secara real-time, parameter intensitas bertahap, dan jaminan keamanan emosional.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan komponen teknis utama aplikasi terapi VR seperti panel kendali terapis terpisah, graduasi stimulus bertahap, serta tombol henti darurat (Slater, 2009).</p>
<h4>Poin bahasan</h4>
<p>Layar cermin dan kontrol parameter intensitas di PC/tablet terapis; skenario bertingkat dari paparan rendah hingga tinggi; prioritas mutlak kenyamanan visual bebas lag; privasi penyimpanan data sesi pengguna.</p>
<h4>Definisi &amp; notasi</h4>
<p>Aplikasi terapi VR menyediakan lingkungan terkendali yang memfasilitasi regulasi intensitas pemicu secara bertahap di bawah pengawasan tenaga profesional.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Protokol graduasi stimulus dibagi menjadi K level intensitas dengan langkah kenaikan seragam atau eksponensial sesuai ambang toleransi peserta.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dalam simulasi latihan pernapasan dan pengurangan rasa gugup ruang tinggi, intensitas ketinggian dibagi menjadi 5 tingkat dari 1 m, 3 m, 6 m, 12 m, hingga 25 m dengan tombol fade-to-safe-room berlatensi di bawah 1 detik. Latihan: Susun 4 tingkat ketinggian linier antara lantai dasar (0 m) dan puncak latihan (18 m) beserta selisih tiap tingkatnya.</p>
<h4>Batas Cakupan</h4>
<p>Tidak memberikan panduan psikoterapi klinis, protokol medis, atau menggantikan peran tenaga kesehatan berlisensi.</p>
<h4>Keterkaitan</h4>
<p>Bergantung kuat pada Place Illusion (Bab 14.E) dan standar audit kenyamanan (Bab 15.E).</p>
<h4>Kesalahan umum</h4>
<p>Tidak menyediakan tombol penghentian instan atau ruang aman netral sehingga pengguna terjebak saat merasa tidak nyaman.</p>
</details>
<details open><summary><h3>D. Optimalisasi Aset dan Pengemasan untuk Distribusi Lintas Headset</h3></summary>
<p><strong>Catatan:</strong> Kompresi tekstur ASTC, penyesuaian profil LOD, dan pengelolaan anggaran penyimpanan aplikasi standalone.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung penghematan ukuran file APK dan memori GPU menggunakan kompresi tekstur perangkat keras ASTC serta Level of Detail (LOD) (Meta Quest 3 Specs, 2025).</p>
<h4>Poin bahasan</h4>
<p>Format kompresi ASTC 4x4 hingga 8x8 yang didukung GPU mobile; penyederhanaan poligon bertingkat (LOD0, LOD1, LOD2); pemisahan aset audio terkompresi Ogg/Vorbis; pemantauan konsumsi baterai dan suhu SoC.</p>
<h4>Definisi &amp; notasi</h4>
<p>ASTC (Adaptive Scalable Texture Compression) adalah metode kompresi tekstur lossy fleksibel yang disimpan langsung terkompresi di memori VRAM GPU seluler.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Laju bit ASTC 4x4 = 8 bit/piksel (1 byte/piksel); ASTC 6x6 = 3,56 bit/piksel; ASTC 8x8 = 2,00 bit/piksel.</p>
<h4>Contoh &amp; latihan</h4>
<p>Satu tekstur 2.048 kali 2.048 (4,19 juta piksel) dalam format RGBA8 tak terkompresi memakan 16,78 MB. Dengan kompresi ASTC 6x6 (3,56 bit/piksel), ukurannya menyusut menjadi hanya 1,87 MB (hemat 88,9%). Latihan: Hitung ukuran memori tekstur 1.024 kali 1.024 piksel bila dikompresi dengan format ASTC 8x8 dibandingkan RGBA8 (4 byte/piksel).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas prosedur administrasi submisi sertifikasi toko aplikasi komersial.</p>
<h4>Keterkaitan</h4>
<p>Mendukung efisiensi memori dan termal perangkat keras standalone pada Bab 5.</p>
<h4>Kesalahan umum</h4>
<p>Membiarkan seluruh tekstur dinding beresolusi 4K tanpa kompresi sehingga aplikasi standalone cepat kehabisan RAM dan crash.</p>
</details>
<details open><summary><h3>E. Konteks Industri VR Lokal Indonesia: Adopsi, Biaya, dan Tantangan</h3></summary>
<p><strong>Catatan:</strong> Peluang nyata pengembangan ekosistem VR di Indonesia dengan mempertimbangkan perangkat keras, iklim, dan literasi pengguna.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengevaluasi faktor praktis implementasi VR di Indonesia meliputi biaya impor headset, pemeliharaan suhu dan kelembapan ruangan tropis, serta kesiapan infrastruktur lokal (Jerald, 2015).</p>
<h4>Poin bahasan</h4>
<p>Dominasi adopsi headset standalone dibandingkan rig PC VR berbiaya tinggi; pengaruh kelembapan tropis terhadap perawatan bantalan wajah dan jamur lensa; penyusunan panduan pemakaian dalam Bahasa Indonesia; peluang sektor pelatihan vokasi dan pariwisata digital.</p>
<h4>Definisi &amp; notasi</h4>
<p>Adaptasi lokal merujuk pada penyesuaian perangkat, ergonomi, sanitasi, dan konten VR terhadap kondisi ekonomi, iklim, serta bahasa pengguna di Indonesia.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Total biaya kepemilikan per stasiun VR: TCO = harga_perangkat + aksesoris_baterai_sanitasi + biaya_pemeliharaan_tahunan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah laboratorium kampus yang menyiapkan 5 unit standalone VR termasuk tali pengaman baterai tambahan, pelindung wajah silikon yang mudah dibersihkan, dan kotak penyimpanan ber-silica gel untuk iklim lembap memiliki keawetan lensa jauh lebih baik dibanding penyimpanan terbuka. Latihan: Jika anggaran pengadaan satu unit headset Rp 9.000.000 ditambah aksesori sanitasi Rp 1.000.000, hitung total biaya investasi untuk 6 stasiun latihan lengkap beserta cadangan 10% untuk pemeliharaan tahun pertama.</p>
<h4>Batas Cakupan</h4>
<p>Tidak menyajikan daftar harga resmi distributor terbaru maupun regulasi impor bea cukai.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan seluruh keputusan teknis platform (Bab 5) dan kenyamanan (Bab 15–17) dengan realitas penerapan di Indonesia.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpan headset VR di ruangan tanpa pendingin atau tanpa penyerap kelembapan sehingga lensa berjamur dalam beberapa bulan.</p>
</details>
</details>

<details open><summary><h2>Bab 20: Proyek Akhir, Evaluasi Kinerja Sistem VR, dan Katalog Referensi</h2></summary>
<p><strong>Catatan:</strong> Integrasi seluruh lapisan sistem VR dalam proyek terpadu beserta daftar sumber pustaka terverifikasi.</p>
<details open><summary><h3>A. Perancangan Spesifikasi Sistem VR End-to-End</h3></summary>
<p><strong>Catatan:</strong> Menyusun dokumen arsitektur terpadu mulai dari pemilihan HMD, target MTP, hingga metode interaksi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merangkum spesifikasi teknis aplikasi VR lengkap mencakup platform sasaran, laju bingkai, metode pelacakan 6DoF, comfort mode, dan target beban GPU (LaViola et al., 2017).</p>
<h4>Poin bahasan</h4>
<p>Pemilihan target OpenXR 1.1; penetapan anggaran waktu bingkai 11,11 ms (90 Hz); perancangan skema teleportasi + snap turn bawaan; penetapan jarak UI aman 1,5–2,0 m; rencana sanitasi dan uji pengguna.</p>
<h4>Definisi &amp; notasi</h4>
<p>Spesifikasi sistem VR end-to-end adalah dokumen cetak biru rekayasa yang mengikat seluruh target kuantitatif kenyamanan, kinerja grafis, dan fungsionalitas sebelum produksi dimulai.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Cadangan keamanan (headroom) anggaran waktu bingkai GPU minimal 15%: T_target &le; 0,85 * (1.000 / f_Hz).</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk target laju bingkai stabil 90 Hz (11,11 ms), batas desain aman dengan headroom 15% adalah T_target = 0,85 * 11,11 = 9,44 ms agar lonjakan adegan sesaat tidak langsung memicu ASW atau frame drop. Latihan: Hitung batas waktu render GPU aman (headroom 15%) untuk target layar 72 Hz dan 120 Hz.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas pengelolaan anggaran biaya produksi tim atau jadwal manajemen proyek perangkat lunak.</p>
<h4>Keterkaitan</h4>
<p>Merangkum keputusan desain Bab 1 sampai Bab 19 menjadi satu dokumen kesiapan implementasi.</p>
<h4>Kesalahan umum</h4>
<p>Memulai pembuatan aset 3D detail tinggi sebelum menetapkan target resolusi, laju bingkai, dan batas segitiga platform sasaran.</p>
</details>
<details open><summary><h3>B. Pemrofilan Kinerja GPU/CPU dan Deteksi Bottleneck</h3></summary>
<p><strong>Catatan:</strong> Membaca metrik diagnostik waktu-nyata untuk menentukan apakah hambatan berada di CPU, GPU, atau memori.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menggunakan indikator waktu CPU, waktu GPU, jumlah draw call, dan rasio pemanfaatan memori untuk mendiagnosis penyebab penurunan laju bingkai (Meta Quest 3 Specs, 2025).</p>
<h4>Poin bahasan</h4>
<p>Identifikasi CPU-bound vs GPU-bound vs memory-bandwidth bound; pemantauan suhu SoC (thermal throttling); verifikasi aktivasi Multi-View dan FFR; uji stres di adegan terpadat.</p>
<h4>Definisi &amp; notasi</h4>
<p>Bottleneck adalah komponen tunggal dalam jalur render yang waktu penyelesaiannya paling lama sehingga menentukan laju bingkai maksimum sistem.</p>
<h4>Rumus &amp; prosedur</h4>
<p>T_aktual_bingkai = max(T_CPU, T_GPU); FPS_maksimum = 1.000 / T_aktual_bingkai.</p>
<h4>Contoh &amp; latihan</h4>
<p>Hasil profil menunjukkan T_CPU = 6,2 ms dan T_GPU = 12,8 ms pada aplikasi 90 Hz. Sistem berada dalam kondisi GPU-bound dengan laju maksimum hanya 1.000 / 12,8 = 78,1 FPS sehingga memicu reprojection ASW ke 45 Hz. Latihan: Tentukan kondisi bottleneck (CPU-bound atau GPU-bound) dan FPS maksimum teoretis jika terukur T_CPU = 10,5 ms dan T_GPU = 8,2 ms.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas penggunaan alat profiler berlisensi proprietary tingkat driver silikon.</p>
<h4>Keterkaitan</h4>
<p>Mengevaluasi keberhasilan optimasi Bab 11 dan pencegahan artefak reprojection Bab 12.</p>
<h4>Kesalahan umum</h4>
<p>Mengecilkan resolusi tekstur secara sia-sia saat aplikasi sebenarnya sedang mengalami hambatan CPU-bound akibat terlalu banyak objek dinamis.</p>
</details>
<details open><summary><h3>C. Integrasi Protokol Uji Kenyamanan dan Validasi Pengguna</h3></summary>
<p><strong>Catatan:</strong> Menjalankan rangkaian uji fungsional, optik, latensi, dan kuesioner SSQ sebelum peluncuran.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menggabungkan hasil profiling teknis dengan data uji pengguna SSQ guna memutuskan apakah proyek layak rilis atau memerlukan iterasi perbaikan (Kennedy et al., 1993).</p>
<h4>Poin bahasan</h4>
<p>Pengujian silang oleh pemula dan pengguna berpengalaman; pemeriksaan seluruh sudut ruangan terhadap objek melayang atau tembus; evaluasi Delta SSQ rata-rata; verifikasi keterbacaan teks pada jarak baca normal.</p>
<h4>Definisi &amp; notasi</h4>
<p>Validasi rilis memadukan ambang keras teknis (0 frame drop berkepanjangan, MTP di bawah 20 ms) dengan ambang kenyamanan manusia (rata-rata Delta SSQ rendah).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tingkat kelulusan uji menyeluruh = (jumlah_kriteria_lulus / total_kriteria) * 100%, harus mencapai 100% pada kriteria keselamatan dasar.</p>
<h4>Contoh &amp; latihan</h4>
<p>Proyek prototipe mencatat 90 Hz stabil pada 99,8% waktu, rata-rata Delta SSQ sebesar 8,2 (kategori sangat nyaman), dan tingkat penyelesaian tugas 92%, sehingga lulus ke tahap distribusi terbatas. Latihan: Evaluasi apakah aplikasi layak rilis bila FPS rata-rata 89 Hz namun terjadi 12 kali lonjakan lag di atas 40 ms dan Delta SSQ mencapai 32,0.</p>
<h4>Batas Cakupan</h4>
<p>Tidak menggantikan prosedur sertifikasi hukum atau regulasi alat kesehatan jika aplikasi ditujukan untuk layanan medis.</p>
<h4>Keterkaitan</h4>
<p>Mengintegrasikan audit kenyamanan Bab 15.E dan metodologi SSQ Bab 17.C–17.D.</p>
<h4>Kesalahan umum</h4>
<p>Meluncurkan versi final setelah memperbaiki bug kinerja tanpa mengulang uji SSQ pada perubahan yang memengaruhi kamera.</p>
</details>
<details open><summary><h3>D. Peta Jalan Pembelajaran Lanjutan: Menuju AR, WebXR, dan Aplikasi</h3></summary>
<p><strong>Catatan:</strong> Menyambungkan fondasi VR murni pada buku ini ke rangkaian buku pendamping di ekosistem XR.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memetakan hubungan kompetensi teknis VR terhadap pengembangan AR markerless, aplikasi WebXR di peramban, serta studi kasus industri dan metaverse (LaValle, 2023).</p>
<h4>Poin bahasan</h4>
<p>Peralihan dari lingkungan tertutup VR ke pemetaan SLAM ruangan nyata (Buku 34); penerapan grafika dan interaksi 3D di peramban (Buku 35); analisis studi kasus domain medis, pendidikan, dan industri (Buku 36); ekosistem sosial virtual dan digital twin (Buku 37).</p>
<h4>Definisi &amp; notasi</h4>
<p>Peta jalan XR menggambarkan kesinambungan konsep matematika pose 6DoF, rendering, dan kenyamanan manusia dari VR menuju spektrum realitas campuran yang lebih luas.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Sekitar 70% fondasi buku ini (pose 3D, IMU, VIO, OpenXR, kenyamanan) dapat digunakan kembali secara langsung saat berpindah ke pengembangan AR atau MR.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pengembang yang sudah menguasai VIO (Bab 9) dan kenyamanan antarmuka (Bab 17) telah menguasai 7 dari 10 komponen utama yang juga dibutuhkan untuk merancang navigasi AR dalam ruangan. Latihan: Sebutkan tiga topik utama dari Buku 33 yang paling langsung dipakai kembali ketika membangun pengalaman WebXR di browser.</p>
<h4>Batas Cakupan</h4>
<p>Tidak mengajarkan sintaks ARCore, ARKit, A-Frame, ataupun Three.js secara operasional pada bab penutup ini.</p>
<h4>Keterkaitan</h4>
<p>Menjaga batas cakupan tegas antara Buku 33 dengan Buku 34, 35, 36, dan 37.</p>
<h4>Kesalahan umum</h4>
<p>Mempelajari kerangka kerja web atau platform metaverse tingkat tinggi tanpa memahami prinsip dasar optik, pelacakan 6DoF, dan kenyamanan.</p>
</details>
<details open><summary><h3>E. Katalog Referensi Primer dan Sumber Terverifikasi</h3></summary>
<p><strong>Catatan:</strong> Daftar pustaka resmi yang dirujuk secara konsisten pada seluruh dua puluh bab Blueprint Buku 33.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyediakan katalog rujukan primer berlisensi, jurnal ilmiah peer-reviewed, dan dokumentasi spesifikasi resmi sebagai landasan penulisan naskah final.</p>
<h4>Poin bahasan</h4>
<p>1. LaValle, S. M. (2023). Virtual Reality. Cambridge University Press, ISBN 978-1-107-19893-7. 2. LaViola, J. J. Jr., Kruijff, E., McMahan, R. P., Bowman, D. A., dan Poupyrev, I. (2017). 3D User Interfaces: Theory and Practice (ed. ke-2). Addison-Wesley Professional, ISBN 978-0-13-403432-4. 3. Jerald, J. (2015). The VR Book: Human-Centered Design for Virtual Reality. ACM Books / Morgan &amp; Claypool, ISBN 978-1-97000-112-9, DOI 10.1145/2792790. 4. Kennedy, R. S., Lane, N. E., Berbaum, K. S., dan Lilienthal, M. G. (1993). Simulator Sickness Questionnaire: An Enhanced Method for Quantifying Simulator Sickness. Int. J. Aviation Psychology, 3(3), 203-220, DOI 10.1207/s15327108ijap0303_3. 5. Hoffman, D. M., Girshick, A. R., Akeley, K., dan Banks, M. S. (2008). Vergence-accommodation conflicts hinder visual performance and cause visual fatigue. Journal of Vision, 8(3):33, DOI 10.1167/8.3.33. 6. Slater, M. (2009). Place illusion and plausibility can lead to realistic behaviour in immersive virtual environments. Phil. Trans. R. Soc. B, 364(1535), 3549-3557, DOI 10.1098/rstb.2009.0138. 7. The Khronos Group (2024/2025). OpenXR Specification 1.1 (rilis April 2024; pembaruan 1.1.54 Desember 2025). 8. Meta Store / Developer Docs (2025). Meta Quest 3 Technical Specifications (2.064 x 2.208 per mata, 25 PPD, 1.218 PPI, lensa pancake, 72/90/120 Hz, 110 x 96 derajat FoV, Snapdragon XR2 Gen 2).</p>
<h4>Definisi &amp; notasi</h4>
<p>Referensi primer adalah sumber resmi asli berupa buku teks akademik, makalah jurnal yang ditelaah sejawat, atau spesifikasi teknis resmi dari organisasi standar.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Cakupan sitasi = (8 sumber terverifikasi) yang dirujuk merata pada 101 subbab di 20 bab (minimal satu sitasi inline pada setiap subbab).</p>
<h4>Contoh &amp; latihan</h4>
<p>Saat mengutip rumus pembobotan SSQ (9,54; 7,58; 13,92; 3,74), penulis wajib mencantumkan sitasi inline (Kennedy et al., 1993) yang terhubung ke entri nomor 4 pada daftar di atas. Latihan: Cocokkan dua klaim kuantitatif dari Bab 4 dan Bab 15 dengan entri sumber primer yang tepat pada katalog referensi ini.</p>
<h4>Batas Cakupan</h4>
<p>Tidak mencantumkan blog opini tanpa tinjauan sejawat atau spesifikasi perangkat keras yang belum diumumkan secara resmi.</p>
<h4>Keterkaitan</h4>
<p>Menjadi acuan verifikasi fakta dan validasi kepustakaan bagi seluruh 20 bab pada Blueprint Buku 33.</p>
<h4>Kesalahan umum</h4>
<p>Mencantumkan nomor edisi, tahun terbit, atau DOI fiktif tanpa memverifikasi langsung ke katalog penerbit maupun organisasi standar.</p>
</details>
</details>
