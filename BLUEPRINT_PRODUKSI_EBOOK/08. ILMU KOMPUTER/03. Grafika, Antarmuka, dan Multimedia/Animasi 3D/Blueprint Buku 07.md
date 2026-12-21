<h1>Animasi 3D: Keyframe dan Rigging</h1>

<h2>Daftar Bab Buku 07</h2>

<p><strong>Batas Cakupan:</strong> Animasi 3D (keyframe, interpolation, Graph Editor/F-Curve, Euler/Gimbal Lock/Quaternion, prinsip gerak mekanis dasar, rigging: skeleton, armature, bone roll, FK/IK, solver analitik &amp; iteratif, constraints, space switching, driver, skinning LBS &amp; DQS, weight painting, corrective shape keys dasar &amp; helper bones, baking, serta ekspor glTF/FBX untuk game, film, dan iklan). <strong>Di luar cakupan:</strong> siklus jalan/lari karakter &amp; animasi wajah/lip sync (Buku 08), simulasi kain/rambut/rigid body/fluida (Buku 09), motion capture &amp; retargeting (Buku 10), serta rendering/pencahayaan Cycles/Eevee/Lumen (Buku 11).</p>

<p><strong>Standar Produksi:</strong> 18 bab, 91 subbab, Bahasa Indonesia penuh, contoh numerik terverifikasi pada setiap subbab, serta rujukan buku teks dan spesifikasi resmi.</p>

<details>
<summary><h2>Bab 1: Ruang Lingkup Animasi 3D, Laju Frame, dan Pipa Waktu</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka ini memetakan batas bahasan Animasi 3D: Keyframe dan Rigging pada bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia. Pembaca membangun kerangka waktu diskrit berbasis FPS, membedakan evaluasi waktu di film, iklan, dan game real-time, lalu menetapkan posisi buku ini terhadap animasi karakter detail (Buku 08), simulasi fisika (Buku 09), motion capture (Buku 10), dan rendering (Buku 11).</p>
<details>
<summary><h3>A. Peta Cakupan Keyframe dan Rigging terhadap Buku Terkait</h3></summary>
<p><strong>Catatan:</strong> Membahas cara memisahkan materi inti keyframe serta rigging dari materi buku tetangga agar rancangan proyek tidak melebar ke luar batas teknis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memisahkan materi inti keyframe serta rigging dari materi buku tetangga agar rancangan proyek tidak melebar ke luar batas teknis.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pilar animasi transformasi mencakup keyframe, interpolasi, Graph Editor/F-Curve, serta rotasi Euler dan Quaternion.</li>
<li>Pilar rigging mencakup hierarki skeleton/armature, bone roll, FK, IK, constraints, space switching, dan driver.</li>
<li>Pilar deformasi mencakup skinning LBS, DQS, weight painting, serta corrective shape keys dasar.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Demarkasi produksi memisahkan cakupan Buku 07 (keyframe &amp; rigging) dari Buku 08 (siklus karakter &amp; wajah), Buku 09 (fisika), Buku 10 (mocap), dan Buku 11 (rendering).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur klasifikasi tugas: (1) identifikasi apakah artefak berupa kurva transformasi, hierarki tulang, atau bobot mesh, (2) alihkan tugas wajah penuh ke Buku 08, dinamika ke Buku 09, BVH ke Buku 10, dan shader ke Buku 11.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah tim iklan produk membutuhkan animasi lengan robot membuka kemasan selama 4 detik lalu merender pantulan logam. Tugas memetakan keyframe engsel, membangun IK lengan, dan melukis bobot kabel masuk cakupan Buku 07; pengaturan ray tracing shader logam dialihkan ke Buku 11. Latihan: klasifikasikan 6 tugas berikut ke Buku 07 atau buku tetangga: (1) perbaikan gimbal lock bahu, (2) simulasi selendang tertiup angin, (3) ekspor glTF 30 FPS, (4) siklus lari dua kaki, (5) pembuatan pole vector siku, dan (6) retargeting data BVH.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada Peta Cakupan Keyframe dan Rigging terhadap Buku Terkait; lanjut ke Laju Frame (FPS), Timecode, dan Konversi Waktu ke Frame. Di luar: karakter/wajah (Buku 08), fisika (Buku 09), render (Buku 11).</p>
<h4>Keterkaitan</h4>
<p>Menjadi pijakan seluruh Bab 2–Bab 18 serta antarmuka teknis ke Buku 08 dan Buku 11. Sumber: Rick Parent (2012), Computer Animation: Algorithms and Techniques, edisi ke-3 (Elsevier / Morgan Kaufmann).</p>
<h4>Kesalahan umum</h4>
<p>Mencampur simulasi dinamika atau ekspresi wajah penuh ke tahap rigging dasar sehingga anggaran waktu dan jumlah node rig membengkak sebelum transformasi utama stabil.</p>
</details>
<details>
<summary><h3>B. Laju Frame (FPS), Timecode, dan Konversi Waktu ke Frame</h3></summary>
<p><strong>Catatan:</strong> Membahas cara mengonversi durasi detik menjadi indeks frame eksak serta memahami implikasi laju 24, 25, 30, dan 60 FPS pada penjadwalan keyframe.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengonversi durasi detik menjadi indeks frame eksak serta memahami implikasi laju 24, 25, 30, dan 60 FPS pada penjadwalan keyframe.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Laju 24 FPS lazim di film bioskop; 25 FPS di siaran PAL; 30 FPS di iklan/video web; 60 FPS di game kompetitif.</li>
<li>Perbedaan indeks frame awal 0 (glTF/engine game tertentu) dan frame awal 1 (Blender/Maya) dapat menggeser durasi 1 frame bila tidak disepakati.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Frame Rate (FPS) adalah jumlah sampel diskrit per detik dengan interval waktu dt = 1/FPS detik; timecode merepresentasikan waktu dalam format HH:MM:SS:FF.</p>
<h4>Rumus &amp; prosedur</h4>
<p>nomor_frame = frame_awal + (t * FPS). Untuk resampling antar-FPS tanpa mengubah durasi detik: f_baru = frame_awal + ((f_lama - frame_awal) / FPS_lama) * FPS_baru.</p>
<h4>Contoh &amp; latihan</h4>
<p>Klip iklan berdurasi 3,5 detik pada 24 FPS dimulai dari frame 1. Jumlah total frame penuh adalah 3,5 * 24 = 84 frame, sehingga rentang frame adalah 1 sampai 84 (bila indeks mulai 0 maka 0 sampai 83). Jika klip yang sama diekspor ke game 60 FPS, keyframe di frame 13 (t = 12/24 = 0,5 detik) berpindah ke t = 0,5 * 60 = 30, yaitu frame 31 (basis 1). Latihan: hitung frame tujuan (basis 1) di 30 FPS dan 60 FPS untuk ketukan 1,25 detik dan 2,4 detik dari proyek 24 FPS.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada Laju Frame (FPS), Timecode, dan Konversi Waktu ke Frame; lanjut ke Evaluasi Waktu Kontinu vs Sampling Diskrit. Di luar: karakter/wajah (Buku 08), fisika (Buku 09), render (Buku 11).</p>
<h4>Keterkaitan</h4>
<p>Menentukan sumbu waktu t pada Bab 3 (keyframe), Bab 4 (interpolasi), dan Bab 17 (baking serta ekspor glTF/FBX). Sumber: Richard Williams (2001; rev. 2009), The Animator's Survival Kit (Faber and Faber).</p>
<h4>Kesalahan umum</h4>
<p>Menganggap 1 detik pada 24 FPS sama dengan frame 1 ke frame 24 padahal selisihnya hanya 23 interval (23/24 = 0,958 detik); satu siklus detik penuh berakhir di frame 25 (basis 1) untuk loop yang mulus.</p>
</details>
<details>
<summary><h3>C. Evaluasi Waktu Kontinu vs Sampling Diskrit</h3></summary>
<p><strong>Catatan:</strong> Membahas cara membedakan penyimpanan waktu kontinu (detik/kurva) dari sampling diskrit (frame tetap) beserta dampak motion aliasing.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membedakan penyimpanan waktu kontinu (detik/kurva) dari sampling diskrit (frame tetap) beserta dampak motion aliasing.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Representasi kontinu mengevaluasi fungsi f(t) pada sembarang nilai real t, ideal untuk perubahan delta time pada mesin game.</li>
<li>Sub-stepping atau interpolasi runtime mengatasi perbedaan antara laju pembaruan fisika/animasi dan laju render layar.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Waktu kontinu t ∈ ℝ (detik), laju sampling f_s (FPS), frekuensi sinyal f_sig (Hz), dan batas Nyquist f_N = f_s / 2.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Sampling diskrit mengambil nilai pada titik t_k = k / FPS, digunakan saat ekspor baked animation dan pemutaran film.</li>
<li>Menurut batas Nyquist, frekuensi gerak di atas FPS / 2 tampak bergetar atau berbalik arah (wagon-wheel effect).</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah baling-baling berputar 15 putaran per detik (15 Hz) direkam pada 24 FPS (batas Nyquist = 12 Hz). Dalam satu frame (1/24 detik), baling-baling berputar 15/24 = 0,625 putaran (225 derajat), yang tampak sebagai rotasi mundur -135 derajat per frame (-9 Hz). Agar gerak terbaca searah tanpa aliasing sudut ekstrem, laju putar harus &lt;= 12 Hz atau FPS dinaikkan di atas 30 FPS. Latihan: hitung sudut tempuh per frame dan sudut tampak aliasing jika roda berputar 20 Hz pada 30 FPS.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada Evaluasi Waktu Kontinu vs Sampling Diskrit; lanjut ke Frame-Rate Independence dan Delta Time di Game Real-Time. Di luar: karakter/wajah (Buku 08), fisika (Buku 09), render (Buku 11).</p>
<h4>Keterkaitan</h4>
<p>Dasar pemilihan laju baking pada Bab 17 dan pembacaan F-Curve pada Bab 5. Sumber: Rick Parent (2012), Computer Animation: Algorithms and Techniques, edisi ke-3 (Elsevier / Morgan Kaufmann).</p>
<h4>Kesalahan umum</h4>
<p>Mengekspor baked animation pada 12 FPS untuk ayunan pedang cepat sehingga gerak di mesin 60 FPS terasa patah meski runtime sudah melakukan lerp antarsampel.</p>
</details>
<details>
<summary><h3>D. Frame-Rate Independence dan Delta Time di Game Real-Time</h3></summary>
<p><strong>Catatan:</strong> Membahas cara menghitung kemajuan waktu animasi yang konsisten pada perangkat dengan laju render berbeda memakai delta time.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung kemajuan waktu animasi yang konsisten pada perangkat dengan laju render berbeda memakai delta time.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Peluruhan eksponensial untuk blending halus memakai faktor 1 - exp(-lambda * dt), bukan faktor konstanta per frame.</li>
<li>Lonjakan dt (frame spike) saat pindah tab atau beban GPU berat perlu dibatasi (clamping) agar tidak melompati event keyframe.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Delta time (Δt): selang waktu nyata antar-frame yang dipakai untuk menjaga laju animasi independen dari frame-rate (frame-rate independence), dengan waktu ternormalisasi u ∈ [0, 1] dan batas atas Δt_max (clamping) untuk mencegah lonjakan saat jeda frame.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Pembaruan waktu memakai akumulasi t += dt, bukan penambahan tetap t += 1/60.</li>
<li>Waktu ternormalisasi u = clamp((t - t0) / (t1 - t0), 0, 1) memisahkan durasi klip dari laju layar.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah animasi membuka pintu berdurasi 0,8 detik. Pada perangkat A (60 FPS, dt = 1/60 = 0,0167 detik), setelah 18 frame nilai t = 18 * 0,0167 = 0,30 detik dan u = 0,30 / 0,8 = 0,375. Pada perangkat B (30 FPS, dt = 1/30 = 0,0333 detik), setelah 9 frame nilai t = 9 * 0,0333 = 0,30 detik dan u tetap 0,375. Latihan: hitung nilai faktor lerp frame-rate independent 1 - exp(-6 * dt) untuk dt = 1/60 dan dt = 1/30, lalu buktikan bahwa 2 langkah di 60 FPS setara dengan 1 langkah di 30 FPS.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada Frame-Rate Independence dan Delta Time di Game Real-Time; lanjut ke Standar Penamaan, Satuan Dunia, dan Disiplin Skala. Di luar: karakter/wajah (Buku 08), fisika (Buku 09), render (Buku 11).</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan teori kurva Bab 4 dengan eksekusi glTF di Bab 17. Sumber: Rick Parent (2012), Computer Animation: Algorithms and Techniques, edisi ke-3 (Elsevier / Morgan Kaufmann).</p>
<h4>Kesalahan umum</h4>
<p>Memakai rumus p = lerp(p, target, 0.1) setiap frame; pada 120 FPS objek bergerak dua kali lebih cepat daripada pada 60 FPS.</p>
</details>
<details>
<summary><h3>E. Standar Penamaan, Satuan Dunia, dan Disiplin Skala</h3></summary>
<p><strong>Catatan:</strong> Membahas cara menetapkan konvensi satuan meter, sumbu atas (+Y atau +Z), serta penamaan node sebelum memulai rigging.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menetapkan konvensi satuan meter, sumbu atas (+Y atau +Z), serta penamaan node sebelum memulai rigging.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kesepakatan arah depan (Forward) dan atas (Up) sejak awal proyek mencegah karakter terbalik 90° saat impor ke engine.</li>
<li>Terapkan Apply Scale (1,1,1) dan satuan meter konsisten sebelum mulai rigging agar nilai constraint tidak terdistorsi.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Sistem koordinat tangan kanan: Blender memakai +Z ke atas (-Y depan), sedangkan glTF 2.0/Maya umumnya memakai +Y ke atas (+Z/-Z depan).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur validasi ruang ekspor: (1) tetapkan unit 1,0 m, (2) arahkan karakter sesuai sumbu depan DCC, (3) terapkan skala objek S=(1,1,1), (4) uji rotasi konversi ±90° pada file ekspor sampel.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah objek produk memiliki dimensi tinggi 0,25 m di CAD namun diimpor sebagai 25 unit (sentimeter) ke DCC berskala meter. Faktor koreksi skala adalah 0,01. Jika tinggi pintu 2,0 m diimpor tanpa apply scale (scale = 0,01), jarak IK target 1,8 m di ruang lokal akan terbaca 180 unit sebelum konversi. Latihan: rancang matriks transformasi pemetaan sumbu dari Blender (+X kanan, +Y depan, +Z atas) ke glTF (+X kanan, +Y atas, -Z depan) dan terapkan ke titik (2, 5, 3).</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada Standar Penamaan, Satuan Dunia, dan Disiplin Skala; lanjut ke Bab 2. Di luar: karakter/wajah (Buku 08), fisika (Buku 09), render (Buku 11).</p>
<h4>Keterkaitan</h4>
<p>Prasyarat langsung bagi Bab 2 (transformasi matriks), Bab 8 (rest pose), dan Bab 17 (ekspor glTF/FBX). Sumber: Khronos Group, glTF 2.0 Specification (Animation &amp; Skins), https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html.</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan non-uniform scale (misalnya 1, 2, 1) pada parent armature sehingga anak tulang mengalami shear saat berotasi.</p>
</details>
</details>
<details>
<summary><h2>Bab 2: Transformasi 3D, Sistem Koordinat, dan Hierarki Matriks</h2></summary>
<p><strong>Catatan:</strong> Bab ini meletakkan fondasi aljabar linear animasi 3D: vektor, titik, koordinat homogen 4x4, urutan perkalian TRS, serta propagasi matriks lokal ke dunia di sepanjang pohon parent-child. Semua perilaku keyframe, constraint, dan skinning bertumpu pada persamaan bab ini.</p>
<details>
<summary><h3>A. Koordinat Homogen 4x4 untuk Translasi, Rotasi, dan Skala</h3></summary>
<p><strong>Catatan:</strong> Membahas cara menulis matriks translasi T, rotasi R, dan skala S dalam bentuk 4x4 homogen dan menerapkannya pada titik maupun vektor arah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menulis matriks translasi T, rotasi R, dan skala S dalam bentuk 4x4 homogen dan menerapkannya pada titik maupun vektor arah.</p>
<h4>Poin bahasan</h4>
<p>Matriks skala diagonal S(sx, sy, sz) memperbesar atau memperkecil sumbu lokal; skala negatif membalik orientasi normal.</p>
<h4>Definisi &amp; notasi</h4>
<p>Matriks rotasi R adalah matriks ortogonal (R^T * R = I dan det(R) = +1) sehingga menjaga panjang vektor dan sudut.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Titik ditulis dengan komponen keempat w = 1 sehingga terpengaruh translasi; vektor arah memakai w = 0 sehingga bebas translasi.</li>
<li>Matriks translasi T(tx, ty, tz) menyimpan pergeseran pada kolom keempat (konvensi vektor kolom).</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Diberikan titik P = (2, 1, 0, 1)^T dan vektor arah V = (2, 1, 0, 0)^T. Dengan translasi T(5, -2, 3), hasil T * P = (7, -1, 3, 1)^T, sedangkan T * V = (2, 1, 0, 0)^T tidak berubah. Jika S(2, 3, 1) diterapkan lebih dahulu lalu T(5, -2, 3), maka S * P = (4, 3, 0, 1)^T dan T * S * P = (9, 1, 3, 1)^T. Latihan: hitung matriks T * S untuk titik (1, -1, 4, 1)^T dan bandingkan dengan urutan terbalik S * T.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada Koordinat Homogen 4x4 untuk Translasi, Rotasi, dan Skala; lanjut ke Urutan Perkalian TRS dan Sifat Non-Komutatif Matriks. Di luar: karakter/wajah (Buku 08), fisika (Buku 09), render (Buku 11).</p>
<h4>Keterkaitan</h4>
<p>Dipakai langsung dalam penurunan forward kinematics (Bab 10) dan Linear Blend Skinning (Bab 13). Sumber: Rick Parent (2012), Computer Animation: Algorithms and Techniques, edisi ke-3 (Elsevier / Morgan Kaufmann).</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan w = 1 saat mentransformasikan vektor normal atau arah tulang sehingga ikut tergeser oleh nilai translasi matriks.</p>
</details>
<details>
<summary><h3>B. Urutan Perkalian TRS dan Sifat Non-Komutatif Matriks</h3></summary>
<p><strong>Catatan:</strong> Membahas cara membuktikan secara numerik mengapa urutan M = T * R * S berbeda dari S * R * T atau R * T * S.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membuktikan secara numerik mengapa urutan M = T * R * S berbeda dari S * R * T atau R * T * S.</p>
<h4>Poin bahasan</h4>
<p>Non-uniform scale di atas rotasi memicu kemiringan (shearing) pada objek anak karena sumbu skala induk tidak sejajar dengan sumbu anak.</p>
<h4>Definisi &amp; notasi</h4>
<p>Urutan standar TRS berarti titik diskalakan di ruang lokal, diputar di sekitar pivot lokal, lalu digeser ke posisi dunia.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Pada konvensi vektor kolom (M * p), transformasi paling kanan dieksekusi lebih dahulu terhadap titik p.</li>
<li>Urutan R * T mengorbitkan objek mengelilingi titik asal dunia pada radius sepanjang vektor T.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Ambil titik P = (1, 0, 0, 1)^T, translasi T(3, 0, 0), dan rotasi Rz(90 derajat) yang memetakan (x, y) ke (-y, x). Dengan M1 = T * Rz: Rz * P = (0, 1, 0, 1)^T, lalu T memberi (3, 1, 0, 1)^T. Dengan M2 = Rz * T: T * P = (4, 0, 0, 1)^T, lalu Rz memberi (0, 4, 0, 1)^T. Jarak Euclidean kedua hasil adalah sqrt((3-0)^2 + (1-4)^2) = sqrt(18) = 4,243 unit. Latihan: ulangi perhitungan untuk P = (0, 2, 0, 1)^T dengan Rx(90 derajat) dan T(0, 0, 4).</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada Urutan Perkalian TRS dan Sifat Non-Komutatif Matriks; lanjut ke Ruang Lokal, Ruang Induk (Parent), dan Ruang Dunia. Di luar: karakter/wajah (Buku 08), fisika (Buku 09), render (Buku 11).</p>
<h4>Keterkaitan</h4>
<p>Menjelaskan perilaku orbit pivot di Bab 3 dan jebakan non-uniform scale di Bab 8 serta Bab 13. Sumber: Rick Parent (2012), Computer Animation: Algorithms and Techniques, edisi ke-3 (Elsevier / Morgan Kaufmann).</p>
<h4>Kesalahan umum</h4>
<p>Mengekstrak sudut rotasi dari matriks yang mengandung shear akibat skala tak seragam induk lalu menerapkannya langsung ke channel rotasi.</p>
</details>
<details>
<summary><h3>C. Ruang Lokal, Ruang Induk (Parent), dan Ruang Dunia</h3></summary>
<p><strong>Catatan:</strong> Membahas cara membedakan koordinat Local, Parent, dan World serta menghitung konversi antar-ruang dengan invers matriks.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membedakan koordinat Local, Parent, dan World serta menghitung konversi antar-ruang dengan invers matriks.</p>
<h4>Poin bahasan</h4>
<p>Konsep ini menjadi dasar matematika space switching dan constraint Child Of di rigor produksi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Channel keyframe (location, rotation, scale) sebuah objek atau tulang disimpan relatif terhadap ruang induk (Parent Space).</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Matriks dunia diperoleh melalui perkalian berantai W_child = W_parent * L_child.</li>
<li>Untuk memindahkan objek ke posisi dunia target W_target tanpa mengubah induk, matriks lokal barunya adalah L_child = inv(W_parent) * W_target.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Tulang bahu (parent) berada di posisi dunia (2, 4, 0) tanpa rotasi (W_parent = T(2, 4, 0)). Target posisi dunia untuk siku (child) adalah W_target = T(5, 3, 1). Invers W_parent adalah T(-2, -4, 0). Jadi L_child = T(-2, -4, 0) * T(5, 3, 1) = T(3, -1, 1). Latihan: jika parent berotasi Rz(90 derajat) di posisi (2, 4, 0), hitung invers W_parent (gunakan R^T dan -R^T * t) lalu temukan L_child untuk target dunia (5, 4, 1).</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada Ruang Lokal, Ruang Induk (Parent), dan Ruang Dunia; lanjut ke Normal Matrix dan Inverse-Transpose untuk Deformasi. Di luar: karakter/wajah (Buku 08), fisika (Buku 09), render (Buku 11).</p>
<h4>Keterkaitan</h4>
<p>Fondasi utama hierarki skeleton (Bab 8), IK target (Bab 11), dan space switching (Bab 12). Sumber: Khronos Group, glTF 2.0 Specification (Animation &amp; Skins), https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html.</p>
<h4>Kesalahan umum</h4>
<p>Menyalin nilai translasi World Space langsung ke channel lokal objek berinduk sehingga posisinya terlempar sebesar offset dan rotasi induk.</p>
</details>
<details>
<summary><h3>D. Normal Matrix dan Inverse-Transpose untuk Deformasi</h3></summary>
<p><strong>Catatan:</strong> Membahas cara menjelaskan mengapa vektor normal permukaan ditransformasikan oleh (M_3x3^-1)^T alih-alih matriks M_3x3 biasa.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menjelaskan mengapa vektor normal permukaan ditransformasikan oleh (M_3x3^-1)^T alih-alih matriks M_3x3 biasa.</p>
<h4>Poin bahasan</h4>
<p>Untuk transformasi rigid murni (rotasi dan translasi saja), N = R sehingga tidak memerlukan invers matriks.</p>
<h4>Definisi &amp; notasi</h4>
<p>Vektor normal permukaan n dan vektor singgung u memenuhi sifat ortogonalitas n^T · u = 0. Normal matrix N = (M_{3x3}^{-1})^T adalah invers-transpose dari submatriks linier 3×3 transformasi M yang menjaga n' = N · n tetap tegak lurus setelah skala non-seragam.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Vektor singgung (tangent) u ditransformasikan oleh M_3x3, sedangkan normal n wajib mempertahankan syarat ortogonalitas n^T * u = 0.</li>
<li>Dengan N = (M_3x3^-1)^T, hasil n' = N * n tetap memenuhi (n')^T * (M_3x3 * u) = n^T * M^-1 * M * u = 0.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Bidang miring memiliki vektor singgung u = (1, -1, 0)^T dan normal n = (1, 1, 0)^T (uji: n^T * u = 0). Terapkan skala S = diag(2, 1, 1). Vektor singgung baru u' = S * u = (2, -1, 0)^T. Jika salah memakai S pada n, diperoleh (2, 1, 0)^T dengan dot product 2*2 + (-1)*1 = 3 != 0. Dengan inverse-transpose N = diag(0.5, 1, 1), diperoleh n' = (0.5, 1, 0)^T dengan dot product 2*0.5 + (-1)*1 = 0 (setelah normalisasi: (0.447, 0.894, 0)). Latihan: hitung normal baru untuk S = diag(3, 1, 2) dan n = (1, 1, 1)^T.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada Normal Matrix dan Inverse-Transpose untuk Deformasi; lanjut ke Pivot Point, Offset Transform, dan Zero-Out Pose. Di luar: karakter/wajah (Buku 08), fisika (Buku 09), render (Buku 11).</p>
<h4>Keterkaitan</h4>
<p>Menjaga keabsahan arah shading ketika mesh dideformasi oleh bone scaling di Bab 13 dan Bab 14. Sumber: Rick Parent (2012), Computer Animation: Algorithms and Techniques, edisi ke-3 (Elsevier / Morgan Kaufmann).</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan matriks skinning LBS secara langsung pada normal tanpa normalisasi atau inverse-transpose saat tulang memakai squash-and-stretch.</p>
</details>
<details>
<summary><h3>E. Pivot Point, Offset Transform, dan Zero-Out Pose</h3></summary>
<p><strong>Catatan:</strong> Membahas cara merancang node offset agar kontroler animasi memiliki nilai kanal istirahat (0, 0, 0) tanpa kehilangan orientasi dunia.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu merancang node offset agar kontroler animasi memiliki nilai kanal istirahat (0, 0, 0) tanpa kehilangan orientasi dunia.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Reset pose cepat ke posisi netral (T=0, R=0, S=1) memudahkan animator mengembalikan kontrol yang rusak.</li>
<li>Nilai offset parent/rest transform harus dipisahkan dari nilai kanal animasi agar zero-out pose selalu akurat.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pivot point adalah titik pusat rotasi/skala lokal objek; rest offset transform (matrix_parent_inverse) adalah selisih acuan statis antara kontrol dan induknya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur zero-out kontrol: (1) tempatkan empty/bone induk sebagai penahan offset statis, (2) biarkan kanal transformasi kontrol lokal bernilai (0,0,0) saat rest pose, (3) verifikasi operasi Alt+G/R/S mengembalikan pose netral.</p>
<h4>Contoh &amp; latihan</h4>
<p>Kontroler tuas mesin dipasang pada posisi dunia (4, 1.5, -2) dengan sudut awal miring Rx = 30 derajat. Bila disimpan langsung di kontroler, nilai reset 0 akan melompatkan tuas ke (0, 0, 0) datar. Dengan parent Offset pada T(4, 1.5, -2) * Rx(30 derajat) dan child Control pada L = I, nilai kanal animasi bersih: lokasi (0, 0, 0), rotasi (0, 0, 0), skala (1, 1, 1). Rotasi ayun +15 derajat cukup mengisi Rx = 15. Latihan: rancang pasangan matriks Offset dan Control untuk engsel jendela selebar 1,2 m yang bertumpu di tepi kiri x = -0,6 m.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada Pivot Point, Offset Transform, dan Zero-Out Pose; lanjut ke Bab 3. Di luar: karakter/wajah (Buku 08), fisika (Buku 09), render (Buku 11).</p>
<h4>Keterkaitan</h4>
<p>Mendasari konsep Rest Pose vs Pose Mode pada Bab 8 dan orientasi sendi pada Bab 9. Sumber: Blender Foundation, Blender Official Manual — Animation &amp; Rigging: Armatures &amp; Transform.</p>
<h4>Kesalahan umum</h4>
<p>Menganimasikan tuas langsung dari transformasi dunia tak ter-offset sehingga nilai kurva F-Curve sulit dibaca, dicerminkan, atau direset.</p>
</details>
</details>
<details>
<summary><h2>Bab 3: Keyframe, Blocking, Timing, dan Spacing</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghubungkan prinsip klasik animasi tradisional dengan struktur data keyframe digital. Fokusnya adalah penempatan pose ekstrem, breakdown, in-between, pemisahan timing vs spacing, serta disiplin blocking agar alur kerja produksi cepat direvisi.</p>
<details>
<summary><h3>A. Pose Key, Extreme, Breakdown, dan In-Between</h3></summary>
<p><strong>Catatan:</strong> Membahas cara menyusun hierarki peran keyframe sehingga jumlah kunci minimal mampu menghasilkan gerak yang terbaca jelas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menyusun hierarki peran keyframe sehingga jumlah kunci minimal mampu menghasilkan gerak yang terbaca jelas.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Extreme menandai titik terjauh sebuah lintasan (puncak lompatan atau titik terbawah pantulan).</li>
<li>Breakdown mengatur bagaimana tubuh atau objek berpindah dari satu extreme ke extreme berikutnya (busur gerak, urutan ayunan).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Key pose: pose bercerita utama pada momen penting. Extreme: pose batas terjauh atau titik balik arah gerak. Breakdown: pose penghubung pembentuk arc serta bobot di antara dua Extreme. In-between: frame pengisi yang mengatur kepadatan spacing.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Urutan blocking standar: (1) kunci seluruh Key pose pada ketukan utama dalam mode Stepped, (2) tambahkan Extreme pembalik arah gerak, (3) sisipkan Breakdown penentu busur dan preferensi waktu, (4) lengkapi In-between sesuai ritme spacing.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada ayunan bandul selama 2 detik (24 FPS, frame 1–49): key/extreme kiri di frame 1 (-40 derajat), extreme kanan di frame 25 (+40 derajat), kembali ke kiri di frame 49 (-40 derajat). Dua breakdown berada di frame 13 (0 derajat, melaju ke kanan) dan frame 37 (0 derajat, melaju ke kiri). Dengan hanya 5 pose berlabel tersebut, seluruh 44 frame sisanya dapat dievaluasi oleh interpolasi kurva (Bab 4). Latihan: tentukan posisi frame key, extreme, dan breakdown untuk piston yang turun cepat (0,3 detik), diam (0,2 detik), lalu naik lambat (0,5 detik) pada 30 FPS.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada Pose Key, Extreme, Breakdown, dan In-Between; lanjut ke Perbedaan Timing dan Spacing dalam Angka. Di luar: karakter/wajah (Buku 08), fisika (Buku 09), render (Buku 11).</p>
<h4>Keterkaitan</h4>
<p>Menjadi bahasa perencanaan visual sebelum membuat kurva di Bab 4 dan Bab 5. Sumber: Richard Williams (2001; rev. 2009), The Animator's Survival Kit (Faber and Faber).</p>
<h4>Kesalahan umum</h4>
<p>Meletakkan keyframe di setiap 2 frame sejak tahap blocking sehingga revisi timing sutradara memaksa animator menghapus puluhan kunci.</p>
</details>
<details>
<summary><h3>B. Perbedaan Timing dan Spacing dalam Angka</h3></summary>
<p><strong>Catatan:</strong> Membahas cara membedakan timing (kapan pose terjadi) dari spacing (seberapa jauh objek berpindah per frame).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membedakan timing (kapan pose terjadi) dari spacing (seberapa jauh objek berpindah per frame).</p>
<h4>Poin bahasan</h4>
<p>Pola spacing divisualisasikan pada chart timing tradisional atau motion path / onion skin di viewport 3D.</p>
<h4>Definisi &amp; notasi</h4>
<p>Spacing adalah jarak perubahan posisi atau sudut di antara dua frame berurutan; ia menentukan akselerasi dan deselerasi.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Timing adalah jumlah frame atau detik antar-event kunci; ia menentukan tempo, ritme, dan berat semu.</li>
<li>Dua klip dengan timing identik (misalnya 12 frame) dapat terasa sangat berbeda: linear terasa mekanis, ease-out terasa berat.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah balok bergeser dari x = 0 ke x = 10 m dalam 5 interval (frame 1 ke 6). Spacing linear memberi posisi [0, 2, 4, 6, 8, 10] dengan delta tetap 2 m/frame. Spacing slow-out kuadratik (x = 10 * u^2) memberi posisi pada u = [0, 0.2, 0.4, 0.6, 0.8, 1.0]: [0, 0.4, 1.6, 3.6, 6.4, 10.0] m dengan delta [0.4, 1.2, 2.0, 2.8, 3.6] m/frame. Timing sama-sama 5 frame, namun nuansa percepatannya kontras. Latihan: hitung daftar posisi dan delta per frame untuk slow-in x = 10 * (1 - (1 - u)^2).</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada Perbedaan Timing dan Spacing dalam Angka; lanjut ke Stepped Blocking vs Spline Polish. Di luar: karakter/wajah (Buku 08), fisika (Buku 09), render (Buku 11).</p>
<h4>Keterkaitan</h4>
<p>Diterjemahkan ke fungsi easing pada Bab 4 dan manipulasi handle tangen di Bab 5. Sumber: Richard Williams (2001; rev. 2009), The Animator's Survival Kit (Faber and Faber).</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan jarak tempuh tinggi dengan timing lambat tanpa mengatur ulang spacing sehingga gerakan tampak melayang (floaty).</p>
</details>
<details>
<summary><h3>C. Stepped Blocking vs Spline Polish</h3></summary>
<p><strong>Catatan:</strong> Membahas cara menjalankan alur kerja bertahap dari mode stepped (constant) menuju spline (Bezier/auto) tanpa kehilangan kontrol.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menjalankan alur kerja bertahap dari mode stepped (constant) menuju spline (Bezier/auto) tanpa kehilangan kontrol.</p>
<h4>Poin bahasan</h4>
<p>Dalam produksi game, animasi aksi cepat sering memakai stepped blocking singkat lalu langsung beralih ke linear/spline untuk uji responsivitas.</p>
<h4>Definisi &amp; notasi</h4>
<p>Proses spline polish mengaktifkan kurva halus, kemudian membersihkan overshoot, drifting, dan frame mati.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Mode stepped menahan nilai keyframe konstan sampai kunci berikutnya sehingga pose dan timing dievaluasi bersih tanpa gangguan interpolasi.</li>
<li>Prinsip posing-on-twos (kunci di frame ganjil setiap 2 frame) lazim dipakai untuk gaya film/iklan terstilasi.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Dalam klip 1 detik (24 FPS), animator menaruh 4 pose blocking di frame 1, 7, 13, dan 19 dengan interpolasi Constant (stepped). Durasi tahan tiap pose adalah 6 frame (0,25 detik). Setelah disetujui, mode diubah ke Bezier dan ditambah 2 breakdown di frame 10 dan 16 agar lintasan membentuk busur. Total kunci naik hanya dari 4 menjadi 6, bukan 24. Latihan: identifikasi bagian klip pintu otomatis yang harus tetap memakai stepped selama blocking dan mana yang langsung siap masuk spline.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada Stepped Blocking vs Spline Polish; lanjut ke Struktur Data Track, Channel, dan Keyframe. Di luar: karakter/wajah (Buku 08), fisika (Buku 09), render (Buku 11).</p>
<h4>Keterkaitan</h4>
<p>Dukungan langsung untuk mode interpolasi Constant dan Bezier pada Bab 4. Sumber: Richard Williams (2001; rev. 2009), The Animator's Survival Kit (Faber and Faber).</p>
<h4>Kesalahan umum</h4>
<p>Langsung menyalakan auto-spline di awal pengerjaan sehingga tubuh/objek berayun tak sengaja saat pose diam (floating hold).</p>
</details>
<details>
<summary><h3>D. Struktur Data Track, Channel, dan Keyframe</h3></summary>
<p><strong>Catatan:</strong> Membahas cara merancang struktur data animasi (time, value, interpolation, in/out tangent) untuk penyimpanan memori efisien.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu merancang struktur data animasi (time, value, interpolation, in/out tangent) untuk penyimpanan memori efisien.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Satu animasi terdiri atas banyak channel (misalnya location.x, rotation.y, scale.z).</li>
<li>Pencarian sampel saat runtime memanfaatkan binary search O(log n) atau cursor hint O(1) untuk pemutaran berurutan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Setiap keyframe menyimpan pasangan (t, v) serta metadata tangen masuk/keluar dan tipe interpolasi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rumus estimasi ukuran buffer animasi dense (float32, 4 byte/skalar): memori_byte = N_frame × (4 + N_tulang × F_kanal × 4), dengan F_kanal = 10 untuk TRS (3 posisi + 4 kuaternion + 3 skala). Bandingkan dengan mode sparse yang hanya menyimpan timestamp dan nilai pada keyframe aktif.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah klip 5 detik (30 FPS = 151 frame) memiliki 10 tulang. Bila setiap tulang menyimpan Translation (3 float), Rotation Quaternion (4 float), dan Scale (3 float) = 10 float (40 byte) per frame, data baked mentah membutuhkan 151 * 10 * 40 = 60.400 byte (~59 KB) ditambah array waktu 151 * 4 = 604 byte (total ~61.004 byte). Jika dikompresi ke 10 keyframe sparse saja, data turun menjadi 10 * 10 * 40 + 40 = 4.040 byte (hemat 93,4%). Latihan: hitung ukuran memori untuk 60 tulang, 30 FPS, durasi 12 detik.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada Struktur Data Track, Channel, dan Keyframe; lanjut ke Penanganan Moving Hold dan Eliminasi Drifting. Di luar: karakter/wajah (Buku 08), fisika (Buku 09), render (Buku 11).</p>
<h4>Keterkaitan</h4>
<p>Menentukan efisiensi format ekspor dan ukuran buffer memori pada Bab 17. Sumber: Khronos Group, glTF 2.0 Specification (Animation &amp; Skins), https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpan channel statis (scale 1,1,1 yang tidak pernah berubah) pada setiap tulang dan setiap frame di ratusan klip game.</p>
</details>
<details>
<summary><h3>E. Penanganan Moving Hold dan Eliminasi Drifting</h3></summary>
<p><strong>Catatan:</strong> Membahas cara membedakan tahanan pose mati (dead hold) dari moving hold serta mengunci nilai kanal saat kontak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membedakan tahanan pose mati (dead hold) dari moving hold serta mengunci nilai kanal saat kontak.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Dead hold memiliki nilai persis sama di dua keyframe berurutan sehingga gerak berhenti mendadak dan terasa kaku di layar.</li>
<li>Moving hold mempertahankan variasi posisi/rotasi sangat kecil (1–3%) searah momentum agar subjek tetap terasa hidup.</li>
<li>Overshoot tak disengaja akibat tangen Bezier otomatis dapat membuat bagian objek mundur atau menembus lantai (drifting).</li>
<li>Penggunaan tangen datar (flat/clamped) atau pemotongan nilai linear pada kontak mencegah penetrasi geometri.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Dead hold: pengulangan nilai keyframe identik tanpa variasi sehingga objek tampak beku. Moving hold: penahanan pose dengan variasi mikro 1–3% agar tetap hidup. Drifting/overshoot: pergeseran liar kurva spline di luar nilai yang dimaksud pada rentang tahan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur mengunci kontak dan menghilangkan drifting: (1) sisipkan keyframe penahan pada frame awal dan akhir rentang hold, (2) setel tipe tangen ke Flat atau Auto Clamped agar turunan kecepatan nol di ujung hold, (3) untuk moving hold tambahkan drift terkendali 1–3% menuju pose akhir.</p>
<h4>Contoh &amp; latihan</h4>
<p>Tuas mekanis mencapai batas sudut 60 derajat di frame 20 dan harus bertahan hingga frame 36 sebelum kembali. Pada dead hold: frame 20 = 60,0 derajat, frame 36 = 60,0 derajat (tanpa getaran). Pada moving hold bermomentum: frame 20 = 60,0 derajat, frame 24 = 61,2 derajat (overshoot 2%), frame 36 = 60,3 derajat. Perubahan sudut kecil 0,9 derajat dalam 12 frame memberi kesan pegas mekanis tanpa merusak batas. Latihan: gambarkan posisi nilai untuk pintu baja yang memantul 1,5 derajat setelah menutup rapat di frame 15.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada Penanganan Moving Hold dan Eliminasi Drifting; lanjut ke Bab 4. Di luar: karakter/wajah (Buku 08), fisika (Buku 09), render (Buku 11).</p>
<h4>Keterkaitan</h4>
<p>Diterapkan pada penyetelan tangen di Bab 5 dan prinsip follow-through mekanis di Bab 7. Sumber: Richard Williams (2001; rev. 2009), The Animator's Survival Kit (Faber and Faber).</p>
<h4>Kesalahan umum</h4>
<p>Membiarkan dua keyframe bernilai 0 di antara dua keyframe besar memakai tangen auto-smooth sehingga kurva melesat ke bawah 0.</p>
</details>
</details>
<details>
<summary><h2>Bab 4: Kurva Interpolasi: Constant, Linear, Bezier, Hermite, dan Spline</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah matematika interpolasi di balik perangkat lunak 3D dan engine game. Pembaca menghitung sendiri hasil Constant, Linear, Smoothstep, Kubik Bezier, Hermite, serta Catmull-Rom untuk memahami trade-off antara akurasi, kehalusan kecepatan, dan risiko overshoot.</p>
<details>
<summary><h3>A. Interpolasi Constant (Step) dan Linear (Lerp)</h3></summary>
<p><strong>Catatan:</strong> Membahas cara menghitung nilai antara dari fungsi Step dan Lerp beserta batas turunan pertama (kecepatan) yang diskontinu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung nilai antara dari fungsi Step dan Lerp beserta batas turunan pertama (kecepatan) yang diskontinu.</p>
<h4>Poin bahasan</h4>
<p>Titik sambungan dua segmen Lerp dengan kemiringan berbeda menghasilkan patahan kecepatan mendadak (hanya kontinu C0).</p>
<h4>Definisi &amp; notasi</h4>
<p>Lerp didefinisikan sebagai P(u) = (1 - u) * p0 + u * p1 dengan kecepatan konstan p1 - p0.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Step menahan nilai p0 untuk seluruh 0 &lt;= u &lt; 1 dan melompat ke p1 tepat saat u = 1.</li>
<li>Lerp selalu berada dalam convex hull antara p0 dan p1 sehingga mustahil mengalami overshoot.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Diketahui keyframe p0 = 10 di t0 = 0 s dan p1 = 50 di t1 = 2 s. Pada t = 0,5 s, nilai u = 0,5 / 2 = 0,25. Dengan Step: P(0,5) = 10. Dengan Lerp: P(0,5) = 0,75 * 10 + 0,25 * 50 = 7,5 + 12,5 = 20. Kecepatan segmen konstan (50 - 10) / 2 = 20 unit/s. Latihan: hitung P(t) pada t = 1,2 s jika p0 = -15 dan p1 = 35 dengan durasi 2 s memakai Step dan Lerp.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada Interpolasi Constant (Step) dan Linear (Lerp); lanjut ke Easing Polinomial: Smoothstep dan Smootherstep. Di luar: karakter/wajah (Buku 08), fisika (Buku 09), render (Buku 11).</p>
<h4>Keterkaitan</h4>
<p>Dasar komparasi dengan kurva kubik di subbab berikutnya dan sampler STEP/LINEAR pada glTF (Bab 17). Sumber: Rick Parent (2012), Computer Animation: Algorithms and Techniques, edisi ke-3 (Elsevier / Morgan Kaufmann).</p>
<h4>Kesalahan umum</h4>
<p>Memakai Lerp untuk ayunan kamera atau pintu iklan yang membutuhkan perlambatan di awal dan akhir sehingga gerak tampak robotik.</p>
</details>
<details>
<summary><h3>B. Easing Polinomial: Smoothstep dan Smootherstep</h3></summary>
<p><strong>Catatan:</strong> Membahas cara menurunkan dan mengevaluasi fungsi easing polinomial untuk menghasilkan akselerasi lembut tanpa parameter tangen tambahan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menurunkan dan mengevaluasi fungsi easing polinomial untuk menghasilkan akselerasi lembut tanpa parameter tangen tambahan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Polinomial easing mudah dievaluasi di GPU shader dan skrip runtime tanpa menyimpan handle tangen.</li>
<li>Keduanya bersifat monoton naik pada [0, 1] sehingga bebas overshoot.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Waktu ternormalisasi u = clamp((t - t_0)/(t_1 - t_0), 0, 1) pada interval [t_0, t_1]. Smoothstep S_1(u) memenuhi syarat batas S_1(0)=0, S_1(1)=1, S_1'(0)=S_1'(1)=0; Smootherstep S_2(u) menambahkan S_2''(0)=S_2''(1)=0 untuk kelengkungan nol di kedua ujung.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rumus easing polinomial: Smoothstep S_1(u) = 3u² - 2u³ (kontinuitas C1) dan Smootherstep S_2(u) = 6u⁵ - 15u⁴ + 10u³ (kontinuitas C2). Prosedur: hitung u dari t, evaluasi S_k(u), lalu petakan hasil y = y_0 + (y_1 - y_0) · S_k(u).</p>
<h4>Contoh &amp; latihan</h4>
<p>Evaluasi pada u = 0,25 untuk transisi dari p0 = 0 ke p1 = 100. Linear: 25,0. Smoothstep: 3(0,0625) - 2(0,015625) = 0,1875 - 0,03125 = 0,15625 -&gt; posisi 15,625. Smootherstep: 6(0,0009765625) - 15(0,00390625) + 10(0,015625) = 0,005859 - 0,058594 + 0,15625 = 0,103516 -&gt; posisi 10,352. Pada u = 0,5 semua bernilai 50. Latihan: hitung nilai Smoothstep dan Smootherstep pada u = 0,75 lalu periksa sifat simetri S(1 - u) = 1 - S(u).</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada Easing Polinomial: Smoothstep dan Smootherstep; lanjut ke Kurva Kubik Bezier 1D (Channel Waktu-Nilai) dan 2D/3D. Di luar: karakter/wajah (Buku 08), fisika (Buku 09), render (Buku 11).</p>
<h4>Keterkaitan</h4>
<p>Alternatif ringan bagi Bezier saat menganimasikan nilai skalar melalui driver (Bab 12). Sumber: Rick Parent (2012), Computer Animation: Algorithms and Techniques, edisi ke-3 (Elsevier / Morgan Kaufmann).</p>
<h4>Kesalahan umum</h4>
<p>Menginput u di luar rentang [0, 1] tanpa clamping sehingga polinomial kubik/kuintik melaju liar ke tak hingga.</p>
</details>
<details>
<summary><h3>C. Kurva Kubik Bezier 1D (Channel Waktu-Nilai) dan 2D/3D</h3></summary>
<p><strong>Catatan:</strong> Membahas cara menghitung titik kurva Bezier kubik dari empat titik kontrol serta membedakan Bezier parametrik dari F-Curve 1D.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung titik kurva Bezier kubik dari empat titik kontrol serta membedakan Bezier parametrik dari F-Curve 1D.</p>
<h4>Poin bahasan</h4>
<p>Handle yang melewati waktu keyframe tetangga membuat kurva melipat mundur dalam waktu (bukan fungsi tunggal).</p>
<h4>Definisi &amp; notasi</h4>
<p>Dalam Graph Editor, P0 dan P3 adalah keyframe, sedangkan P1 dan P2 adalah posisi handle kanan P0 dan handle kiri P3.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Rumus Bernstein: B(s) = (1-s)^3 P0 + 3(1-s)^2 s P1 + 3(1-s) s^2 P2 + s^3 P3 untuk s dalam [0, 1].</li>
<li>Untuk F-Curve (sumbu X adalah waktu), pencarian nilai s dari waktu target t memerlukan inversi X(s) = t (misalnya Newton-Raphson atau bisection).</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Hitung kurva Bezier dengan P0 = 0, P1 = 0, P2 = 100, P3 = 100 pada s = 0,5. Bobot Bernstein di s = 0,5 adalah [0,125, 0,375, 0,375, 0,125]. Jadi B(0,5) = 0 + 0 + 37,5 + 12,5 = 50. Jika P1 diubah menjadi 40 dan P2 menjadi 120 (overshoot handle), B(0,5) = 0 + 0,375*40 + 0,375*120 + 12,5 = 15 + 45 + 12,5 = 72,5. Latihan: hitung B(0,25) untuk P0=0, P1=20, P2=110, P3=100 dan identifikasi apakah nilai berada di luar [0, 100].</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada Kurva Kubik Bezier 1D (Channel Waktu-Nilai) dan 2D/3D; lanjut ke Kurva Kubik Hermite dan Spesifikasi glTF CUBICSPLINE. Di luar: karakter/wajah (Buku 08), fisika (Buku 09), render (Buku 11).</p>
<h4>Keterkaitan</h4>
<p>Langsung digunakan pada manipulasi handle di Graph Editor (Bab 5). Sumber: Rick Parent (2012), Computer Animation: Algorithms and Techniques, edisi ke-3 (Elsevier / Morgan Kaufmann).</p>
<h4>Kesalahan umum</h4>
<p>Menganggap parameter kurva s selalu sama dengan waktu ternormalisasi u padahal handle horizontal tidak merata membuat kecepatan non-linear.</p>
</details>
<details>
<summary><h3>D. Kurva Kubik Hermite dan Spesifikasi glTF CUBICSPLINE</h3></summary>
<p><strong>Catatan:</strong> Membahas cara mengevaluasi kurva Hermite memakai pasangan nilai dan tangen (p0, m0, p1, m1) sesuai format glTF 2.0.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengevaluasi kurva Hermite memakai pasangan nilai dan tangen (p0, m0, p1, m1) sesuai format glTF 2.0.</p>
<h4>Poin bahasan</h4>
<p>Kesalahan mengalikan atau melupakan faktor td saat konversi Bezier ke Hermite merusak kelengkungan saat interval tidak seragam.</p>
<h4>Definisi &amp; notasi</h4>
<p>glTF 2.0 menyimpan tiga nilai per keyframe dalam mode CUBICSPLINE: [inTangent, value, outTangent].</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Basis Hermite: H00(u)=2u^3-3u^2+1, H10(u)=u^3-2u^2+u, H01(u)=-2u^3+3u^2, H11(u)=u^3-u^2.</li>
<li>Persamaan: P(u) = H00*p0 + H10*td*m0 + H01*p1 + H11*td*m1, dengan td = t1 - t0 (detik) menskalakan turunan terhadap waktu.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Diketahui t0 = 0, t1 = 2 s (td = 2 s), p0 = 0, p1 = 10, tangen awal m0 = 0, tangen akhir m1 = 0. Pada u = 0,5: H00=0,5, H10=0,125, H01=0,5, H11=-0,125. Nilai P(0,5) = 0,5*0 + 0 + 0,5*10 + 0 = 5. Sekarang ubah m0 = 10 dan m1 = 0: P(0,5) = 0,125 * 2 * 10 + 0,5 * 10 = 2,5 + 5 = 7,5. Latihan: hitung P(0,5) bila td = 0,5 s, p0 = 4, p1 = 12, m0 = 8, m1 = -4.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada Kurva Kubik Hermite dan Spesifikasi glTF CUBICSPLINE; lanjut ke Spline Catmull-Rom, TCB, dan Mitigasi Overshoot. Di luar: karakter/wajah (Buku 08), fisika (Buku 09), render (Buku 11).</p>
<h4>Keterkaitan</h4>
<p>Format wajib bagi ekspor kurva non-linear ke glTF 2.0 pada Bab 17. Sumber: Khronos Group, glTF 2.0 Specification (Animation &amp; Skins), https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html.</p>
<h4>Kesalahan umum</h4>
<p>Lupa mengalikan tangen m0 dan m1 dengan durasi segmen td ketika mengimplementasikan decoder CUBICSPLINE glTF.</p>
</details>
<details>
<summary><h3>E. Spline Catmull-Rom, TCB, dan Mitigasi Overshoot</h3></summary>
<p><strong>Catatan:</strong> Membahas cara menghitung tangen otomatis Catmull-Rom serta menjelaskan risiko lonjakan (overshoot) pada loncatan interval tajam.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung tangen otomatis Catmull-Rom serta menjelaskan risiko lonjakan (overshoot) pada loncatan interval tajam.</p>
<h4>Poin bahasan</h4>
<p>Alternatif bebas overshoot adalah interpolasi monotonik (Fritsch-Carlson / auto-clamped handles di Blender).</p>
<h4>Definisi &amp; notasi</h4>
<p>Spline TCB (Kochanek-Bartels) menambah kontrol Tension, Continuity, dan Bias untuk membentuk ketegangan kurva.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Tangen Catmull-Rom seragam pada titik k dihitung dari tetangganya: m_k = (p_{k+1} - p_{k-1}) / 2.</li>
<li>Bentuk tak seragam (centripetal, alpha = 0,5) mencegah munculnya loop atau cusp saat jarak waktu/nilai sangat timpang.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Diberikan 4 titik nilai berjarak waktu sama: p0 = 0, p1 = 0, p2 = 10, p3 = 10. Tangen Catmull-Rom di p1 adalah m1 = (10 - 0) / 2 = 5, dan di p2 adalah m2 = (10 - 0) / 2 = 5. Evaluasi Hermite segmen [p1, p2] pada u = 0,25 (H00=0,84375, H10=0,140625, H01=0,15625, H11=-0,046875): P(0,25) = 0 + 0,140625*5 + 0,15625*10 - 0,046875*5 = 0,703 + 1,5625 - 0,234 = 2,031. Untuk p0=0, p1=0, p2=1, p3=100, m2 = 50 memicu overshoot parah di atas 1. Latihan: hitung nilai di u = 0,5 pada segmen p1=0, p2=1 dengan m1=0,5 dan m2=50.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada Spline Catmull-Rom, TCB, dan Mitigasi Overshoot; lanjut ke Bab 5. Di luar: karakter/wajah (Buku 08), fisika (Buku 09), render (Buku 11).</p>
<h4>Keterkaitan</h4>
<p>Dasar algoritma Auto Clamped handle pada Graph Editor (Bab 5). Sumber: Rick Parent (2012), Computer Animation: Algorithms and Techniques, edisi ke-3 (Elsevier / Morgan Kaufmann).</p>
<h4>Kesalahan umum</h4>
<p>Mengaktifkan Catmull-Rom seragam untuk jalur kaki yang berhenti menempel lantai sehingga telapak kaki tenggelam di bawah y = 0.</p>
</details>
</details>
<details>
<summary><h2>Bab 5: Graph Editor, F-Curve, dan Kontinuitas C0–C2</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerjemahkan persamaan kurva menjadi keterampilan membaca serta menyunting F-Curve di Graph Editor. Pembaca menguji kontinuitas C0, C1, dan C2, mengontrol jenis tangen, mendiagnosis lonjakan akselerasi (pop), serta mengolah siklus perulangan dan noise.</p>
<details>
<summary><h3>A. Membaca Kurva Posisi, Kecepatan, dan Akselerasi</h3></summary>
<p><strong>Catatan:</strong> Membahas cara menerjemahkan kemiringan (turunan pertama) dan kelengkungan (turunan kedua) F-Curve menjadi fenomena gerak nyata di layar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menerjemahkan kemiringan (turunan pertama) dan kelengkungan (turunan kedua) F-Curve menjadi fenomena gerak nyata di layar.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kecepatan adalah kemiringan tangen f'(t); kurva curam berarti cepat, perubahan tanda kemiringan berarti berbalik arah.</li>
<li>Akselerasi adalah kelengkungan f''(t); perubahan tajam pada sudut kurva terasa sebagai sentakan (jerk).</li>
<li>Membaca kurva secara terpisah per sumbu (X, Y, Z) mempercepat isolasi bug drift dibanding hanya menonton viewport.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Posisi adalah nilai vertikal kurva f(t); garis datar berarti objek diam terhadap channel tersebut.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rumus kinematika kurva: kecepatan v(t) = f'(t) dan percepatan a(t) = f''(t); titik ekstrem memiliki v(t) = 0, sedangkan hentakan tajam ditandai lonjakan diskontinu pada a(t).</p>
<h4>Contoh &amp; latihan</h4>
<p>Grafik posisi Y sebuah lift menunjukkan kenaikan dari 0 m ke 6 m pada t = 0–3 s, datar di 6 m pada t = 3–5 s, lalu turun ke 0 m pada t = 5–7 s. Kecepatan rata-rata naik = +2 m/s, diam = 0 m/s, turun = -3 m/s. Bila segmen turun memakai tangen curam di t = 5 s lalu datar di t = 7 s, benturan berhenti terasa lembut namun awal turun terasa mengentak. Latihan: tentukan rentang waktu dengan kecepatan negatif tertinggi dan titik balik akselerasi pada fungsi f(t) = t^3 - 6t^2 + 9t untuk t in [0, 4].</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada Membaca Kurva Posisi, Kecepatan, dan Akselerasi; lanjut ke Kontinuitas Geometris dan Parametris (C0, C1, C2). Di luar: karakter/wajah (Buku 08), fisika (Buku 09), render (Buku 11).</p>
<h4>Keterkaitan</h4>
<p>Prasyarat inspeksi kualitas kurva pada Bab 7 dan optimasi kurva pada Bab 18. Sumber: Richard Williams (2001; rev. 2009), The Animator's Survival Kit (Faber and Faber).</p>
<h4>Kesalahan umum</h4>
<p>Mengevaluasi kehalusan animasi hanya dari garis viewport (motion path) tanpa membuka kurva kecepatan untuk menemukan patahan.</p>
</details>
<details>
<summary><h3>B. Kontinuitas Geometris dan Parametris (C0, C1, C2)</h3></summary>
<p><strong>Catatan:</strong> Membahas cara memeriksa syarat kontinuitas C0 (posisi), C1 (kecepatan), dan C2 (akselerasi) di titik sambung dua segmen kurva.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memeriksa syarat kontinuitas C0 (posisi), C1 (kecepatan), dan C2 (akselerasi) di titik sambung dua segmen kurva.</p>
<h4>Poin bahasan</h4>
<ul>
<li>C2: turunan kedua sama, f''_-(t) = f''_+(t); dibutuhkan untuk gerak kamera iklan dan transisi kecepatan halus.</li>
<li>G1 hanya menyamakan arah tangen (bukan besar vektornya), sedangkan C1 menyamakan arah dan magnitudo.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Kurva kecepatan v(t) = dx/dt dan percepatan a(t) = d²x/dt²; kelengkungan halus menuntut tidak adanya lonjakan tajam pada turunan pertama.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>C0: nilai kiri dan kanan sama, f_-(t) = f_+(t); gagal C0 menimbulkan lompatan teleportasi.</li>
<li>C1: turunan pertama sama, f'_-(t) = f'_+(t); gagal C1 menimbulkan patahan sudut kecepatan mendadak (pop).</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Dua segmen bersambung di t = 1: kiri f1(t) = 2t^2 dan kanan f2(t) = 4t - 2. Uji C0: f1(1) = 2, f2(1) = 2 (lulus). Uji C1: f1'(1) = 4(1) = 4, f2'(1) = 4 (lulus). Uji C2: f1''(1) = 4, f2''(1) = 0 (gagal C2, terjadi perubahan percepatan mendadak 4 unit/s^2). Latihan: tentukan konstanta a dan b agar f2(t) = a(t-1)^2 + b(t-1) + 2 memenuhi C0, C1, dan C2 dengan f1(t) = 2t^2 di t = 1.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada Kontinuitas Geometris dan Parametris (C0, C1, C2); lanjut ke Tipe Handle Tangen: Aligned, Free, Vector, Auto, dan Auto Clamped. Di luar: karakter/wajah (Buku 08), fisika (Buku 09), render (Buku 11).</p>
<h4>Keterkaitan</h4>
<p>Menjadi metrik audit kelancaran transisi klip dan kamera pada Bab 18. Sumber: Rick Parent (2012), Computer Animation: Algorithms and Techniques, edisi ke-3 (Elsevier / Morgan Kaufmann).</p>
<h4>Kesalahan umum</h4>
<p>Menganggap dua kurva sudah mulus hanya karena posisi titik keyframe terhubung rapat (C0) padahal kemiringan tangennya patah.</p>
</details>
<details>
<summary><h3>C. Tipe Handle Tangen: Aligned, Free, Vector, Auto, dan Auto Clamped</h3></summary>
<p><strong>Catatan:</strong> Membahas cara memilih tipe handle tangen yang tepat untuk gerak benturan tajam, tahanan datar, dan kurva mulus.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memilih tipe handle tangen yang tepat untuk gerak benturan tajam, tahanan datar, dan kurva mulus.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Aligned mengunci dua handle segaris agar C1 selalu terjaga sambil tetap mengizinkan panjang berbeda.</li>
<li>Free memisahkan arah kedua handle untuk mematahkan kecepatan (ideal pada pantulan bola di lantai).</li>
<li>Auto Clamped menjaga kurva mulus sekaligus mendatar otomatis pada puncak/lembah untuk mencegah overshoot.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Vector mengarah tepat ke keyframe tetangga untuk segmen lurus lokal tanpa mengubah tipe interpolasi global.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur handle Bezier: (1) pilih Aligned untuk kontinuitas C1 halus, (2) gunakan Free untuk sudut patah saat pantulan, (3) gunakan Vector untuk segmen linier, (4) batasi Auto Clamped guna mencegah overshoot.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada bola memantul vertikal, ketinggian Y bernilai 4 m (frame 1), 0 m (frame 13), dan 2,5 m (frame 25). Jika frame 13 memakai handle Aligned datar, bola seolah berhenti melayang di lantai sebelum naik. Dengan handle Free, tangen masuk diarahkan turun tajam (kemiringan -0,67 m/frame) dan tangen keluar naik tajam (+0,42 m/frame) sehingga kontak lantai tajam dan meyakinkan. Latihan: sebutkan tipe handle terbaik untuk (a) pintu mengenai kusen, (b) puncak loncatan, dan (c) gerak konveyor tetap.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada Tipe Handle Tangen: Aligned, Free, Vector, Auto, dan Auto Clamped; lanjut ke Ekstrapolasi, Siklus Loop (Cycle), dan Seamless Seam. Di luar: karakter/wajah (Buku 08), fisika (Buku 09), render (Buku 11).</p>
<h4>Keterkaitan</h4>
<p>Diterapkan langsung pada latihan mekanis Bab 7 dan penyuntingan pose Bab 10. Sumber: Blender Foundation, Blender Official Manual — Editors: Graph Editor / F-Curves.</p>
<h4>Kesalahan umum</h4>
<p>Memakai handle Free di puncak lintasan gravitasi (apeks) sehingga bola tampak berbelok patah di udara.</p>
</details>
<details>
<summary><h3>D. Ekstrapolasi, Siklus Loop (Cycle), dan Seamless Seam</h3></summary>
<p><strong>Catatan:</strong> Membahas cara membuat perulangan gerak mulus tanpa jeda satu frame dengan menyamakan nilai serta tangen ujung siklus.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membuat perulangan gerak mulus tanpa jeda satu frame dengan menyamakan nilai serta tangen ujung siklus.</p>
<h4>Poin bahasan</h4>
<p>Mode Constant extrapolation menghentikan nilai di ujung kurva, sedangkan Linear meneruskan laju terakhir tanpa henti.</p>
<h4>Definisi &amp; notasi</h4>
<p>Mode Cycle with Offset menambahkan selisih nilai akhir-awal tiap putaran (berguna untuk roda berputar atau konveyor).</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Syarat loop sempurna: nilai frame awal = nilai frame akhir DAN tangen keluar frame awal = tangen masuk frame akhir.</li>
<li>Jika siklus berdurasi N interval (misalnya frame 1–25 untuk 24 FPS), pemutaran loop dijalankan pada rentang 1–24 agar frame 1 tidak tampil dua kali.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Roda gigi berputar 360 derajat dalam 24 frame. Keyframe 1 = 0 derajat (tangen keluar +15 deg/frame), keyframe 25 = 360 derajat (tangen masuk +15 deg/frame). Dengan mode Cycle with Offset, di frame 49 nilainya otomatis 720 derajat dan di frame 73 bernilai 1080 derajat. Jika diekspor sebagai loop, rentang ekspor adalah frame 1–24 (nilai frame 24 = 345 derajat, jarak ke 0/360 tepat 15 derajat). Latihan: hitung besar sudut pada frame 20 dan frame 50 bila periode 30 frame dengan putaran 180 derajat per siklus.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada Ekstrapolasi, Siklus Loop (Cycle), dan Seamless Seam; lanjut ke Layering Kurva, Noise Prosedural, dan Simplifikasi Kunci. Di luar: karakter/wajah (Buku 08), fisika (Buku 09), render (Buku 11).</p>
<h4>Keterkaitan</h4>
<p>Menjamin siklus kipas, piston, dan idle prop mulus sebelum diekspor di Bab 17. Sumber: Blender Foundation, Blender Official Manual — Editors: Graph Editor / F-Curves.</p>
<h4>Kesalahan umum</h4>
<p>Mengekspor frame 1 sampai 25 sebagai loop sehingga nilai 0 derajat dan 360 derajat muncul berurutan dan menimbulkan jeda mikro (hitch).</p>
</details>
<details>
<summary><h3>E. Layering Kurva, Noise Prosedural, dan Simplifikasi Kunci</h3></summary>
<p><strong>Catatan:</strong> Membahas cara menggabungkan kurva utama dengan variasi mikro prosedural serta mereduksi kunci berlebih tanpa merusak siluet.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menggabungkan kurva utama dengan variasi mikro prosedural serta mereduksi kunci berlebih tanpa merusak siluet.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Layering animasi memisahkan gerak utama (base layer) dari getaran mesin atau goyangan tangan (additive layer).</li>
<li>Pembersihan kurva menjaga ukuran berkas glTF/FBX tetap kecil sekaligus memudahkan revisi manual.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Penyederhanaan kurva (Ramer-Douglas-Peucker / decimate keyframes) menghapus titik yang penyimpangannya di bawah toleransi epsilon.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Modifier Noise F-Curve menambahkan osilasi parametrik (amplitude, scale, phase) yang dapat dibekukan (bake) sebelum ekspor game.</p>
<h4>Contoh &amp; latihan</h4>
<p>Kurva baked memiliki 5 titik berurutan (t, v): (0, 0), (1, 1.02), (2, 1.99), (3, 3.01), (4, 4.00). Garis lurus antara titik awal (0, 0) dan akhir (4, 4.00) adalah v = t. Penyimpangan maksimum titik tengah masing-masing: |1,02-1| = 0,02; |1,99-2| = 0,01; |3,01-3| = 0,01. Dengan toleransi epsilon = 0,05, ketiga kunci tengah aman dihapus sehingga 5 kunci terkompresi menjadi 2 kunci (pengurangan 60%). Latihan: uji apakah titik (2, 2,08) bertahan atau terhapus pada toleransi epsilon = 0,05.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada Layering Kurva, Noise Prosedural, dan Simplifikasi Kunci; lanjut ke Bab 6. Di luar: karakter/wajah (Buku 08), fisika (Buku 09), render (Buku 11).</p>
<h4>Keterkaitan</h4>
<p>Menjadi teknik kompresi utama sebelum pengemasan aset game pada Bab 17. Sumber: Rick Parent (2012), Computer Animation: Algorithms and Techniques, edisi ke-3 (Elsevier / Morgan Kaufmann).</p>
<h4>Kesalahan umum</h4>
<p>Menerapkan modifier noise non-destruktif tanpa baking ke mesin game karena format ekspor seperti glTF tidak membaca modifier DCC.</p>
</details>
</details>
<details>
<summary><h2>Bab 6: Rotasi 3D: Euler, Gimbal Lock, dan Quaternion</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas salah satu sumber bug paling terkenal dalam animasi 3D: orientasi spasial. Pembaca membedakan konvensi urutan Euler, membuktikan munculnya gimbal lock melalui matriks, menghitung konversi axis-angle ke quaternion, serta menjalankan interpolasi SLERP.</p>
<details>
<summary><h3>A. Sudut Euler, Urutan Sumbu (XYZ vs ZYX), dan Kelemahan Interpolasi</h3></summary>
<p><strong>Catatan:</strong> Membahas cara memilih urutan rotasi Euler yang sesuai arah gerak dominan sebuah sendi serta mengenali efek ayunan tak wajar saat interpolasi kanal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memilih urutan rotasi Euler yang sesuai arah gerak dominan sebuah sendi serta mengenali efek ayunan tak wajar saat interpolasi kanal.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Ada 12 konvensi Euler (6 Tait-Bryan berlainan sumbu dan 6 Proper Euler mengulang sumbu).</li>
<li>Interpolasi linear tiap kanal Euler secara terpisah sering menghasilkan lintasan busur melengkung aneh (euler wobble).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Rotasi Euler menyusun orientasi dari tiga rotasi sumbu berurutan (misalnya XYZ, ZXY, atau YXZ).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Urutan terbaik meletakkan sumbu utama gerak di paling luar (paling dekat ke parent) atau paling dalam sesuai peran sendi agar sumbu tengah jarang mendekati +-90 derajat.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada urutan intrinsik YXZ (umum di kamera FPS dan kepala): Yaw (Y) paling luar, Pitch (X) di tengah, Roll (Z) paling dalam. Untuk rotasi Y = 90 derajat, X = 0, Z = 0, arah pandang awal (0, 0, -1) berputar ke (-1, 0, 0). Bila Y dan Z ditukar ke urutan ZXY, sudut yang sama memberi arah pandang berbeda karena sumbu lokal berubah setelah rotasi pertama. Latihan: tentukan urutan Euler terbaik bagi leher kamera tripod yang dominan menoleh kiri-kanan (yaw) dan menunduk-menengadah (pitch) hingga +-60 derajat.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada Sudut Euler, Urutan Sumbu (XYZ vs ZYX), dan Kelemahan Interpolasi; lanjut ke Analisis Gimbal Lock: Kehilangan Satu Derajat Kebebasan. Di luar: karakter/wajah (Buku 08), fisika (Buku 09), render (Buku 11).</p>
<h4>Keterkaitan</h4>
<p>Dasar pemilihan rotation order setiap tulang pada Bab 9 (bone roll dan orientasi sendi). Sumber: Ken Shoemake (1985), Animating Rotation with Quaternion Curves (SIGGRAPH 1985), https://www.engr.colostate.edu/ECE481A2/Readings/Rotation_Animation.pdf.</p>
<h4>Kesalahan umum</h4>
<p>Membiarkan seluruh tulang memakai urutan XYZ bawaan meski gerak utamanya berada pada sumbu X sehingga sumbu Y/Z mudah bertabrakan.</p>
</details>
<details>
<summary><h3>B. Analisis Gimbal Lock: Kehilangan Satu Derajat Kebebasan</h3></summary>
<p><strong>Catatan:</strong> Membahas cara membuktikan secara matematis bahwa rotasi sumbu tengah +-90 derajat menyatukan sumbu luar dan sumbu dalam.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membuktikan secara matematis bahwa rotasi sumbu tengah +-90 derajat menyatukan sumbu luar dan sumbu dalam.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perubahan sudut alpha (X) dan gamma (Z) hanya menghasilkan rotasi pada bidang yang sama (hanya selisih alpha - gamma yang berarti).</li>
<li>Gimbal lock tidak hanya muncul di 90 derajat tepat; pada sudut 80–89 derajat kontrol sudah terasa sangat tidak sensitif.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Gimbal lock: hilangnya satu derajat kebebasan (DOF) saat dua sumbu rotasi Euler (α, β, γ) berhimpit akibat sudut sumbu tengah β = ±90°.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Pada urutan XYZ (R = Rz * Ry * Rx), ketika sudut tengah beta (Y) bernilai +90 derajat, sumbu lokal X dan sumbu global Z sejajar.</li>
<li>Akibat praktisnya, animator kehilangan satu derajat kebebasan (tinggal 2 DOF) dan objek tersentak saat mencoba berputar tegak lurus.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Substitusikan beta = +90 derajat (cos beta = 0, sin beta = 1) ke matriks R = Rz(g) * Ry(90) * Rx(a). Baris pertama menjadi [0, sin(a-g), cos(a-g)], baris kedua [0, cos(a-g), -sin(a-g)], baris ketiga [-1, 0, 0]. Pasangan (a=30, g=10) dan (a=50, g=30) sama-sama memiliki a - g = 20 derajat sehingga menghasilkan matriks identik persis. Latihan: buktikan bahwa pada beta = -90 derajat, matriks hanya bergantung pada penjumlahan a + g.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada Analisis Gimbal Lock: Kehilangan Satu Derajat Kebebasan; lanjut ke Aljabar Quaternion Unit dan Konversi Axis-Angle. Di luar: karakter/wajah (Buku 08), fisika (Buku 09), render (Buku 11).</p>
<h4>Keterkaitan</h4>
<p>Mendasari alasan penggunaan quaternion pada tulang bahu, pinggul, dan ekspor game (Bab 17). Sumber: Rick Parent (2012), Computer Animation: Algorithms and Techniques, edisi ke-3 (Elsevier / Morgan Kaufmann).</p>
<h4>Kesalahan umum</h4>
<p>Mengira gimbal lock adalah bug perangkat lunak DCC, padahal ia adalah sifat topologis inheren dari koordinat tiga sudut Euler.</p>
</details>
<details>
<summary><h3>C. Aljabar Quaternion Unit dan Konversi Axis-Angle</h3></summary>
<p><strong>Catatan:</strong> Membahas cara membangun quaternion unit dari sumbu-sudut, menghitung perkalian Hamilton, dan memutar vektor 3D dengan q * v * q^-1.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membangun quaternion unit dari sumbu-sudut, menghitung perkalian Hamilton, dan memutar vektor 3D dengan q * v * q^-1.</p>
<h4>Poin bahasan</h4>
<p>Rotasi titik v dihitung via v' = q * (0, v) * q* (hemat memori: hanya 4 float vs 9 float matriks 3x3).</p>
<h4>Definisi &amp; notasi</h4>
<p>Sifat double cover: q dan -q merepresentasikan orientasi 3D fisik yang sama persis.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Quaternion q = (w, x, y, z) mewakili rotasi sudut theta mengitari sumbu satuan n = (nx, ny, nz) melalui q = [cos(theta/2), n * sin(theta/2)].</li>
<li>Quaternion unit memiliki norma ||q|| = sqrt(w^2 + x^2 + y^2 + z^2) = 1 sehingga inversnya cukup konjugat q* = (w, -x, -y, -z).</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Bangun quaternion untuk rotasi 90 derajat mengitari sumbu Z (0, 0, 1). Setengah sudut = 45 derajat; cos(45) = sin(45) = 0,7071. Maka q = (0,7071, 0, 0, 0,7071). Uji norma: 0,7071^2 + 0,7071^2 = 0,5 + 0,5 = 1,0. Terapkan pada vektor v = (1, 0, 0): v' = q * (0, 1, 0, 0) * q* = (0, 0, 1, 0), yaitu (0, 1, 0). Latihan: bentuk quaternion untuk rotasi 120 derajat mengitari sumbu (1, 1, 1)/sqrt(3) lalu periksa normanya.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada Aljabar Quaternion Unit dan Konversi Axis-Angle; lanjut ke Interpolasi Quaternion: NLERP vs SLERP dan Jalur Terpendek. Di luar: karakter/wajah (Buku 08), fisika (Buku 09), render (Buku 11).</p>
<h4>Keterkaitan</h4>
<p>Fondasi Dual Quaternion Skinning (Bab 14) dan kanal rotasi glTF (Bab 17). Sumber: Ken Shoemake (1985), Animating Rotation with Quaternion Curves (SIGGRAPH 1985), https://www.engr.colostate.edu/ECE481A2/Readings/Rotation_Animation.pdf.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpan atau menggabungkan quaternion tanpa menormalisasi ulang (drift norma) sehingga objek perlahan berubah skala atau terdistorsi.</p>
</details>
<details>
<summary><h3>D. Interpolasi Quaternion: NLERP vs SLERP dan Jalur Terpendek</h3></summary>
<p><strong>Catatan:</strong> Membahas cara menghitung hasil NLERP dan SLERP serta menerapkan uji dot product negatif untuk mencegah putaran panjang 360 derajat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung hasil NLERP dan SLERP serta menerapkan uji dot product negatif untuk mencegah putaran panjang 360 derajat.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Jika q0 . q1 &lt; 0, balik tanda q1 menjadi -q1 sebelum interpolasi agar mengambil jalur terpendek (sudut &lt;= 180 derajat).</li>
<li>NLERP (Normalized Lerp) lebih murah secara komputasi dan bersifat komutatif pada blending banyak pose, tetapi kecepatan sudut sedikit berfluktuasi di sudut besar.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>SLERP(q_0, q_1; u): interpolasi busur besar pada hypersphere satuan S³ dengan sudut θ = arccos(q_0 · q_1) dan kecepatan sudut konstan.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>SLERP (Spherical Linear Interpolation) menjaga kecepatan sudut konstan sepanjang busur lingkaran besar di bola satuan S^3.</li>
<li>Rumus: SLERP(q0, q1, u) = [sin((1-u)theta)/sin(theta)] * q0 + [sin(u*theta)/sin(theta)] * q1, dengan cos(theta) = q0 . q1.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Ambil q0 = (1, 0, 0, 0) (0 derajat) dan q1 = (0,7071, 0, 0, 0,7071) (90 derajat sumbu Z). Dot product = 0,7071 -&gt; theta = acos(0,7071) = 45 derajat (sin 45 = 0,7071). Pada u = 0,5: bobot SLERP masing-masing sin(22,5)/sin(45) = 0,3827 / 0,7071 = 0,5412. Hasil SLERP = (0,9239, 0, 0, 0,3827), tepat rotasi 45 derajat. Latihan: hitung hasil NLERP pada u = 0,25 untuk q0 dan q1 yang sama lalu bandingkan sudutnya dengan SLERP (22,5 derajat).</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada Interpolasi Quaternion: NLERP vs SLERP dan Jalur Terpendek; lanjut ke Euler Filter, Unwrapping, dan Trade-Off Kurva F-Curve. Di luar: karakter/wajah (Buku 08), fisika (Buku 09), render (Buku 11).</p>
<h4>Keterkaitan</h4>
<p>Menjadi algoritma utama blending rotasi tulang di engine game dan format glTF 2.0 (Bab 17). Sumber: Ken Shoemake (1985), Animating Rotation with Quaternion Curves (SIGGRAPH 1985), https://www.engr.colostate.edu/ECE481A2/Readings/Rotation_Animation.pdf.</p>
<h4>Kesalahan umum</h4>
<p>Melupakan negasi q1 saat dot(q0, q1) &lt; 0 sehingga lengan karakter berputar 300 derajat ke belakang alih-alih menempuh 60 derajat ke depan.</p>
</details>
<details>
<summary><h3>E. Euler Filter, Unwrapping, dan Trade-Off Kurva F-Curve</h3></summary>
<p><strong>Catatan:</strong> Membahas cara memilih kapan memakai Euler (untuk editing di Graph Editor) dan kapan memakai Quaternion (untuk sendi bola dan runtime).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memilih kapan memakai Euler (untuk editing di Graph Editor) dan kapan memakai Quaternion (untuk sendi bola dan runtime).</p>
<h4>Poin bahasan</h4>
<p>Euler Filter memperbaiki lonjakan +-180 derajat (wrapping flip) hasil baking dari solver IK atau konversi quaternion.</p>
<h4>Definisi &amp; notasi</h4>
<p>Strategi hibrida produksi: animator mengedit Euler di DCC untuk kontrol kurva tajam, lalu pipeline membekukan ke Quaternion untuk ekspor game.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Euler menampilkan 3 kurva intuitif dan mendukung putaran penuh di atas 360 derajat (misalnya baling-baling 720 derajat).</li>
<li>Quaternion bebas gimbal lock namun 4 komponennya (w, x, y, z) saling terkait dan sulit diedit manual di Graph Editor.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah baling-baling dikonversi dari Quaternion ke Euler pada frame 12 (sudut +175 derajat) dan frame 13 (-175 derajat). Selisih mentah adalah -350 derajat (tampak berbalik arah cepat). Euler Filter mendeteksi lompatan &gt; 180 derajat lalu menambahkan +360 derajat ke frame 13 menjadi +185 derajat sehingga selisih sebenarnya +10 derajat/frame. Latihan: terapkan aturan unwrap pada deret sudut [150, 170, -170, -150, -130].</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada Euler Filter, Unwrapping, dan Trade-Off Kurva F-Curve; lanjut ke Bab 7. Di luar: karakter/wajah (Buku 08), fisika (Buku 09), render (Buku 11).</p>
<h4>Keterkaitan</h4>
<p>Menutup jembatan konversi rotasi sebelum masuk ke prinsip gerak (Bab 7) dan baking (Bab 17). Sumber: Blender Foundation, Blender Official Manual — Editors: Graph Editor (Discontinuity / Euler Filter).</p>
<h4>Kesalahan umum</h4>
<p>Memakai mode Quaternion untuk roda berputar lebih dari 180 derajat per segmen keyframe sehingga roda berbalik arah ke jalur terpendek.</p>
</details>
</details>
<details>
<summary><h2>Bab 7: Prinsip Gerak Mekanis Dasar</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerjemahkan prinsip animasi klasik ke parameter numerik untuk objek mekanis dan prop sederhana sebelum membahas rig karakter penuh. Fokusnya adalah menjaga volume pada squash-and-stretch, menggeser fase pada follow-through, menjaga busur gerak, serta menyusun antisipasi.</p>
<details>
<summary><h3>A. Squash and Stretch dengan Pelestarian Volume</h3></summary>
<p><strong>Catatan:</strong> Membahas cara menghitung faktor skala sumbu X, Y, dan Z agar deformasi squash-and-stretch mempertahankan volume objek.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung faktor skala sumbu X, Y, dan Z agar deformasi squash-and-stretch mempertahankan volume objek.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Untuk objek kaku seperti balok logam atau roda gigi, squash-and-stretch dihindari agar keabsahan material tetap terjaga.</li>
<li>Pada bola karet atau produk iklan terstilasi, deformasi puncak diterapkan tepat saat kecepatan terbesar atau momen tumbukan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Jika sumbu regang utama adalah Y dengan faktor sy, maka kedua sumbu melintang seragam dihitung via sx = sz = 1 / sqrt(sy).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pelestarian volume pada skala tiga sumbu menuntut syarat sx * sy * sz = 1.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah bola karet memiliki volume dasar 1 unit. Saat menumbuk lantai, tinggi Y dimampatkan menjadi sy = 0,64. Agar volume tetap 1, faktor skala X dan Z harus sx = sz = 1 / sqrt(0,64) = 1 / 0,8 = 1,25. Uji: 1,25 * 0,64 * 1,25 = 1,00. Saat melesat naik dengan regangan sy = 1,44, skala melintang menjadi 1 / sqrt(1,44) = 1 / 1,2 = 0,8333. Latihan: hitung sx dan sz untuk sy = 0,81 dan sy = 1,21 serta verifikasi perkalian ketiganya.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada Squash and Stretch dengan Pelestarian Volume; lanjut ke Anticipation, Action, dan Follow-Through Berbasis Frame. Di luar: karakter/wajah (Buku 08), fisika (Buku 09), render (Buku 11).</p>
<h4>Keterkaitan</h4>
<p>Menjadi aturan deformasi skala yang aman sebelum dihubungkan ke tulang pada Bab 8 dan Bab 13. Sumber: Richard Williams (2001; rev. 2009), The Animator's Survival Kit (Faber and Faber).</p>
<h4>Kesalahan umum</h4>
<p>Mengecilkan skala Y menjadi 0,5 tanpa memperbesar X dan Z sehingga bola tampak menyusut kehilangan setengah massanya.</p>
</details>
<details>
<summary><h3>B. Anticipation, Action, dan Follow-Through Berbasis Frame</h3></summary>
<p><strong>Catatan:</strong> Membahas cara membagi durasi total sebuah aksi menjadi fase antisipasi, aksi utama, serta tindak lanjut yang proporsional.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membagi durasi total sebuah aksi menjadi fase antisipasi, aksi utama, serta tindak lanjut yang proporsional.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Antisipasi menggerakkan objek berlawanan arah sesaat sebelum aksi utama untuk mempersiapkan mata penonton dan memberi kesan massa.</li>
<li>Aksi utama menempuh lintasan terbesar dalam waktu relatif singkat (energi kinetik puncak).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Antisipasi: gerak awal berlawanan arah vektor aksi utama; overshoot: lintasan melampaui target sebelum settle kembali ke posisi akhir.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Follow-through dan overshoot melanjutkan momentum melewati titik henti sebelum meredam ke pose akhir.</li>
<li>Untuk interaksi game responsif, fase antisipasi sering dipangkas menjadi 1–3 frame agar kontrol pemain tidak terasa lamban.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah piston melontarkan kotak dengan total anggaran 24 frame (30 FPS = 0,8 detik). Pembagian fase: antisipasi tarik mundur 5 frame (20,8%), aksi dorong maju 4 frame (16,7%), overshoot &amp; pantulan kecil 6 frame (25,0%), dan settle diam 9 frame (37,5%). Jarak dorong utama +1,2 m, tarik antisipasi -0,15 m (12,5% jarak utama), overshoot +0,08 m (6,7%). Latihan: susun jadwal frame untuk animasi tombol pegas ditekan berdurasi 0,6 detik pada 60 FPS.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada Anticipation, Action, dan Follow-Through Berbasis Frame; lanjut ke Overlapping Action dan Pergeseran Fase (Phase Offset). Di luar: karakter/wajah (Buku 08), fisika (Buku 09), render (Buku 11).</p>
<h4>Keterkaitan</h4>
<p>Memanfaatkan penguasaan moving hold dan tangen pada Bab 5. Sumber: Richard Williams (2001; rev. 2009), The Animator's Survival Kit (Faber and Faber).</p>
<h4>Kesalahan umum</h4>
<p>Memberi antisipasi 12 frame pada serangan cepat dalam game aksi sehingga input pemain terasa terlambat dan tidak responsif.</p>
</details>
<details>
<summary><h3>C. Overlapping Action dan Pergeseran Fase (Phase Offset)</h3></summary>
<p><strong>Catatan:</strong> Membahas cara menciptakan gerak berantai yang alami pada antena, kabel, atau rantai mekanis dengan menggeser waktu keyframe antar-sendi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menciptakan gerak berantai yang alami pada antena, kabel, atau rantai mekanis dengan menggeser waktu keyframe antar-sendi.</p>
<h4>Poin bahasan</h4>
<p>Amplitudo sudut biasanya sedikit berkurang atau membesar terkendali di ujung rantai sesuai kekakuan bahan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk siklus loop, pergeseran fase wajib dibungkus (modulo periode siklus) agar ujung kurva tetap tersambung rapi.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Segmen pangkal memimpin gerak, sedangkan segmen anak tertinggal beberapa frame akibat inersia.</li>
<li>Offset fase seragam (misalnya +2 frame per tulang) cepat dibuat pada F-Curve dan langsung menghasilkan efek cambuk lembut.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Tiga ruas antena berputar dengan fungsi sinus amplitudo 20 derajat dan periode 24 frame. Offset per ruas adalah 3 frame (45 derajat fase). Pada frame 6: ruas 1 berada di sudut 20*sin(90 deg) = +20,0 derajat; ruas 2 tertinggal 3 frame (frame efektif 3) = 20*sin(45 deg) = +14,1 derajat; ruas 3 (frame efektif 0) = 0,0 derajat. Latihan: hitung sudut ketiga ruas tersebut pada frame 12 dan frame 18.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada Overlapping Action dan Pergeseran Fase (Phase Offset); lanjut ke Arcs (Busur Gerak) dan Diagnosis Lintasan Kaku. Di luar: karakter/wajah (Buku 08), fisika (Buku 09), render (Buku 11).</p>
<h4>Keterkaitan</h4>
<p>Konsep ini kelak diotomasi oleh hierarki skeleton Bab 8 dan constraint Copy Rotation bertunda (Bab 12). Sumber: Richard Williams (2001; rev. 2009), The Animator's Survival Kit (Faber and Faber).</p>
<h4>Kesalahan umum</h4>
<p>Menganimasikan seluruh ruas rantai dengan puncak keyframe di frame yang persis sama sehingga terlihat seperti batang kayu kaku.</p>
</details>
<details>
<summary><h3>D. Arcs (Busur Gerak) dan Diagnosis Lintasan Kaku</h3></summary>
<p><strong>Catatan:</strong> Membahas cara memeriksa motion path untuk memastikan ujung lengan atau prop mengikuti lintasan lengkung, bukan garis patah segitiga.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memeriksa motion path untuk memastikan ujung lengan atau prop mengikuti lintasan lengkung, bukan garis patah segitiga.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Rotasi di sekitar sendi secara alami membentuk busur lingkaran; gerak lurus hanya terjadi pada mekanisme rel/piston.</li>
<li>Interpolasi linear posisi Cartesian pada ujung kontroler IK sering memotong tali busur (chord) sehingga lengan terlihat memendek di tengah gerak.</li>
<li>Pengecekan arc dilakukan baik dari kamera utama (screen space) maupun tampilan ortografis 3D.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Arc (busur gerak): lintasan lengkung alami ujung anggota tubuh yang berputar di sekitar sendi. Chord (tali busur): jalur lurus pemotong busur yang terjadi akibat interpolasi kartesian linier antara dua posisi ujung, dengan deviasi radius ΔR = R - R · cos(θ/2).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur perbaikan arc: (1) aktifkan motion path pada ujung tangan/kaki di viewport, (2) periksa titik patahan atau garis lurus tali busur (chord) di antara pose ekstrem, (3) sisipkan Breakdown pada titik tengah busur dengan radius R tetap.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah lengan berpanjang R = 1,0 m berayun dari sudut 0 derajat ke 90 derajat. Posisi awal (1, 0) dan akhir (0, 1). Pada u = 0,5, lintasan busur sebenarnya berada di (cos 45, sin 45) = (0,7071, 0,7071) berjarak 1,0 m dari bahu. Jika kontroler IK digerakkan linear, titik tengah jatuh di (0,5, 0,5) berjarak sqrt(0,5) = 0,7071 m — lengan menyusut 29,3% di tengah gerak! Latihan: hitung persentase pemendekan pada interpolasi linear untuk ayunan 120 derajat.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada Arcs (Busur Gerak) dan Diagnosis Lintasan Kaku; lanjut ke Slow-In, Slow-Out, dan Balistik Gravitasi Parabola. Di luar: karakter/wajah (Buku 08), fisika (Buku 09), render (Buku 11).</p>
<h4>Keterkaitan</h4>
<p>Menjelaskan keunggulan FK untuk ayunan melengkung dibanding IK linear pada Bab 10. Sumber: Richard Williams (2001; rev. 2009), The Animator's Survival Kit (Faber and Faber).</p>
<h4>Kesalahan umum</h4>
<p>Hanya mengandalkan dua keyframe IK pada ayunan tangan lebar sehingga siku menekuk masuk ke badan di frame tengah.</p>
</details>
<details>
<summary><h3>E. Slow-In, Slow-Out, dan Balistik Gravitasi Parabola</h3></summary>
<p><strong>Catatan:</strong> Membahas cara memodelkan gerak jatuh bebas dan pantulan elastis memakai persamaan kinematika gravitasi eksak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memodelkan gerak jatuh bebas dan pantulan elastis memakai persamaan kinematika gravitasi eksak.</p>
<h4>Poin bahasan</h4>
<p>Setiap pantulan bola memiliki koefisien restitusi e = sqrt(h_baru / h_lama) yang mengurangi tinggi dan durasi pantulan berikutnya.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pada Graph Editor, kurva parabola pantulan membentuk lengkungan cembung di udara dan sudut tajam berbentuk V di titik kontak lantai.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Lintasan proyektil di bawah gravitasi konstan g mengikuti y(t) = y0 + v0*t - 0,5*g*t^2.</li>
<li>Nilai gravitasi standar dunia nyata g = 9,81 m/s^2; dalam film/game nilai ini sering dipercepat (15–25 m/s^2) agar terasa lebih dinamis.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Bola dijatuhkan dari y0 = 4,905 m (v0 = 0) dengan g = 9,81 m/s^2. Waktu menyentuh tanah: t = sqrt(2 * 4,905 / 9,81) = 1,0 detik (24 frame pada 24 FPS). Dengan koefisien restitusi e = 0,7, tinggi pantulan pertama adalah h1 = e^2 * h0 = 0,49 * 4,905 = 2,403 m, dan durasi udara pantulan pertama t1 = e * (2 * 1,0) = 1,4 detik (33,6 frame). Latihan: hitung tinggi h2 dan durasi t2 pada pantulan kedua serta posisi y pada t = 0,5 detik saat jatuh pertama.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada Slow-In, Slow-Out, dan Balistik Gravitasi Parabola; lanjut ke Bab 8. Di luar: karakter/wajah (Buku 08), fisika (Buku 09), render (Buku 11).</p>
<h4>Keterkaitan</h4>
<p>Menerapkan pembacaan kurva percepatan dari Bab 5 ke simulasi keyframe manual sebelum beralih ke rigid body (Buku 09). Sumber: Rick Parent (2012), Computer Animation: Algorithms and Techniques, edisi ke-3 (Elsevier / Morgan Kaufmann).</p>
<h4>Kesalahan umum</h4>
<p>Menggambar setiap pantulan bola dengan lebar timing yang sama meski tingginya makin rendah sehingga gravitasi tampak melemah.</p>
</details>
</details>
<details>
<summary><h2>Bab 8: Arsitektur Skeleton, Armature, dan Rest Pose</h2></summary>
<p><strong>Catatan:</strong> Bab ini memindahkan fokus dari objek tunggal ke kerangka deformasi (skeleton/armature). Pembaca merancang struktur pohon tulang, membedakan rest pose dari pose mode, mengatur posisi root bone, serta memisahkan tulang deformasi dari tulang kontrol.</p>
<details>
<summary><h3>A. Anatomi Tulang (Head, Tail, Length) dan Pohon Hierarki</h3></summary>
<p><strong>Catatan:</strong> Membahas cara memodelkan sebuah tulang sebagai segmen berarah dengan head, tail, dan roll beserta hubungan parent-child bertipe Connected vs Keep Offset.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memodelkan sebuah tulang sebagai segmen berarah dengan head, tail, dan roll beserta hubungan parent-child bertipe Connected vs Keep Offset.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Relasi Connected memaksa head anak menempel tepat di tail induk (translasi lokal terkunci).</li>
<li>Relasi Keep Offset mengizinkan celah spasial sambil tetap mewariskan rotasi dan skala induk (berguna untuk tulang bahu, mata, atau kontroler IK).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Anatomi tulang: titik pangkal Head (H), ujung Tail (T), panjang L = ||T - H||, dan relasi induk-anak dalam pohon hierarki armature.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Setiap tulang memiliki pangkal (head), ujung (tail), panjang vektor ||tail - head||, serta orientasi rotasi lokal (roll).</li>
<li>Skeleton membentuk pohon asiklik berarah (DAG tanpa siklus); siklus parent-child memicu dependency cycle yang merusak evaluasi.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Tulang UpperArm memiliki head (0,2, 0, 1,4) dan tail (0,5, 0, 1,4), sehingga panjangnya L1 = 0,3 m. Tulang Forearm Connected memiliki head otomatis di (0,5, 0, 1,4) dan tail di (0,75, 0, 1,4) dengan panjang L2 = 0,25 m. Jika UpperArm diputar 90 derajat ke atas di sumbu Y, tail UpperArm dan head Forearm berpindah bersama ke (0,2, 0, 1,7). Latihan: hitung posisi tail Forearm dalam koordinat dunia bila UpperArm diputar 90 derajat ke atas dan Forearm tidak berputar secara lokal.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada Anatomi Tulang (Head, Tail, Length) dan Pohon Hierarki; lanjut ke Peran Root Bone dan Pemisahan Motion Dunia vs Lokal. Di luar: wajah/lip sync (Buku 08), kain/rambut (Buku 09), mocap (Buku 10).</p>
<h4>Keterkaitan</h4>
<p>Dasar geometri untuk penetapan sumbu lokal Bab 9 dan solver IK 2-tulang Bab 11. Sumber: Blender Foundation, Blender Official Manual — Animation &amp; Rigging: Armatures &amp; Transform.</p>
<h4>Kesalahan umum</h4>
<p>Membangun tulang tanpa memvalidasi arah head-to-tail sehingga ujung lengan dan poros sendi terbalik saat skinning.</p>
</details>
<details>
<summary><h3>B. Peran Root Bone dan Pemisahan Motion Dunia vs Lokal</h3></summary>
<p><strong>Catatan:</strong> Membahas cara menempatkan root bone di titik asal dunia (0, 0, 0) untuk mengelola posisi keseluruhan rig, tabrakan game, dan root motion.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menempatkan root bone di titik asal dunia (0, 0, 0) untuk mengelola posisi keseluruhan rig, tabrakan game, dan root motion.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pelvis/Hips menjadi anak root bone (Keep Offset) agar pinggul bebas naik-turun dan bergoyang saat root tetap di lantai.</li>
<li>Di mesin game, pemisahan root memungkinkan opsi in-place animation (root diam) maupun root motion (root menggeser kapsul karakter).</li>
<li>Menempatkan root di pusat geometri pinggul menyulitkan penempatan kaki di permukaan lantai yang presisi.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Root bone diletakkan datar di lantai (0, 0, 0) sebagai induk tertinggi seluruh hierarki deformasi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur penempatan Root Bone: (1) letakkan tulang Root di titik asal dunia (0, 0, 0) menghadap sumbu depan standar tanpa kemiringan, (2) jadikan Hips/Pelvis sebagai anak Root (Keep Offset), (3) untuk root motion pindahkan translasi maju dari Hips ke Root; untuk in-place kunci translasi Root di 0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Karakter berjalan maju 2,0 m sepanjang sumbu depan (-Z di glTF) dalam 1 detik. Pada mode root motion, root berpindah dari (0, 0, 0) ke (0, 0, -2,0) sementara hips hanya mengayun naik-turun +-0,04 m relatif terhadap root. Pada mode in-place, root tetap di (0, 0, 0) dan kecepatan 2,0 m/s dikendalikan kode mesin game. Latihan: gambar pohon minimal 5 tulang dari Root ke kedua kaki dan identifikasi mana yang Connected dan mana yang Keep Offset.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada Peran Root Bone dan Pemisahan Motion Dunia vs Lokal; lanjut ke Rest Pose (Bind Pose) vs Pose Mode dan T-Pose vs A-Pose. Di luar: wajah/lip sync (Buku 08), kain/rambut (Buku 09), mocap (Buku 10).</p>
<h4>Keterkaitan</h4>
<p>Menjadi syarat kompatibilitas rig dengan sistem kapsul fisika saat ekspor ke game pada Bab 17. Sumber: Khronos Group, glTF 2.0 Specification (Animation &amp; Skins), https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html.</p>
<h4>Kesalahan umum</h4>
<p>Menempatkan tulang deformasi pinggul sebagai root teratas sehingga saat karakter miring atau jatuh, seluruh referensi lantai ikut miring.</p>
</details>
<details>
<summary><h3>C. Rest Pose (Bind Pose) vs Pose Mode dan T-Pose vs A-Pose</h3></summary>
<p><strong>Catatan:</strong> Membahas cara membedakan T-Pose dan A-Pose sebagai bind pose beserta dampaknya pada deformasi bahu dan panggul.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membedakan T-Pose dan A-Pose sebagai bind pose beserta dampaknya pada deformasi bahu dan panggul.</p>
<h4>Poin bahasan</h4>
<p>Perubahan rest pose setelah weight painting memerlukan re-bind atau pembaruan inverse bind matrix.</p>
<h4>Definisi &amp; notasi</h4>
<p>T-Pose merentangkan lengan 90 derajat mendatar sehingga sumbu X/Y/Z mudah disejajarkan secara matematis untuk rigging otomatis.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Rest pose (bind pose) adalah konfigurasi tulang saat mesh pertama kali diikat; transformasi kulit diukur sebagai selisih dari posisi ini.</li>
<li>A-Pose menurunkan lengan sekitar 30–45 derajat agar lipatan bahu dekat posisi alami dan mengurangi distorsi ekstrem saat lengan diturunkan.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah karakter diikat pada T-Pose (lengan 0 derajat horizontal). Saat berdiri santai (lengan turun 75 derajat), sudut deformasi bahu adalah 75 derajat. Jika karakter diikat pada A-Pose (lengan turun 40 derajat), sudut deformasi saat berdiri santai hanya 35 derajat dan saat diangkat horizontal ke atas hanya 40 derajat — deviasi maksimum berkurang hampir separuh (46,7%). Latihan: tentukan bind pose terbaik untuk (a) karakter mecha berlengan silinder dan (b) karakter baju berlengan panjang untuk iklan.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada Rest Pose (Bind Pose) vs Pose Mode dan T-Pose vs A-Pose; lanjut ke Pemisahan Layer: Deform (DEF), Mechanism (MCH), dan Control (CTL). Di luar: wajah/lip sync (Buku 08), kain/rambut (Buku 09), mocap (Buku 10).</p>
<h4>Keterkaitan</h4>
<p>Menjadi input langsung Inverse Bind Matrix pada algoritma skinning Bab 13. Sumber: Rick Parent (2012), Computer Animation: Algorithms and Techniques, edisi ke-3 (Elsevier / Morgan Kaufmann).</p>
<h4>Kesalahan umum</h4>
<p>Menganimasikan pose karakter lalu tidak sengaja menekan Apply Pose as Rest Pose di tengah produksi tanpa mengikat ulang mesh.</p>
</details>
<details>
<summary><h3>D. Pemisahan Layer: Deform (DEF), Mechanism (MCH), dan Control (CTL)</h3></summary>
<p><strong>Catatan:</strong> Membahas cara mengorganisasi rig ke dalam tiga lapisan fungsional agar animator hanya menyentuh kontroler yang aman.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengorganisasi rig ke dalam tiga lapisan fungsional agar animator hanya menyentuh kontroler yang aman.</p>
<h4>Poin bahasan</h4>
<p>Pemisahan ini membuat baking game bersih (hanya DEF yang dibake) sekaligus mencegah animator merusak constraint internal.</p>
<h4>Definisi &amp; notasi</h4>
<p>Tulang CTL (Control) adalah gagang visual (custom shape) yang dianimasikan dan diberi keyframe oleh animator.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Tulang DEF (Deform) adalah satu-satunya tulang yang membawa bobot vertex mesh dan diekspor ke mesin game.</li>
<li>Tulang MCH (Mechanism) menjalankan tugas internal seperti solver IK, space switching, dan twist helper tanpa diekspor atau diedit animator.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah rig lengan lengkap memiliki 3 tulang DEF (Upper, Lower, Hand), 6 tulang MCH (rantai FK, rantai IK, twist), dan 5 tulang CTL (FK3, IK_Hand, Pole). Total internal 14 tulang. Saat ekspor glTF ke game mobile, opsi 'Deform Bones Only' memangkas tulang dari 14 menjadi 3 tulang (hemat 78,6% node tulang dan biaya skinning matrix di GPU). Latihan: hitung penghematan jumlah matriks skinning jika rig penuh memiliki 180 tulang total dan 65 tulang DEF.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada Pemisahan Layer: Deform (DEF), Mechanism (MCH), dan Control (CTL); lanjut ke Segmentasi Tulang Deformasi dan Twist Bone Dasar. Di luar: wajah/lip sync (Buku 08), kain/rambut (Buku 09), mocap (Buku 10).</p>
<h4>Keterkaitan</h4>
<p>Menjadi arsitektur standar rigging Bab 10–Bab 12 dan ekspor bersih Bab 17. Sumber: Blender Foundation, Blender Official Manual — Animation &amp; Rigging: Armatures &amp; Transform.</p>
<h4>Kesalahan umum</h4>
<p>Mengikat bobot mesh langsung ke tulang kontrol IK/FK sehingga saat animator mengganti ruang kontrol, geometri ikut hancur atau melompat.</p>
</details>
<details>
<summary><h3>E. Segmentasi Tulang Deformasi dan Twist Bone Dasar</h3></summary>
<p><strong>Catatan:</strong> Membahas cara memecah satu tulang panjang menjadi beberapa segmen untuk mendistribusikan rotasi puntir (twist) di lengan bawah atau paha.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memecah satu tulang panjang menjadi beberapa segmen untuk mendistribusikan rotasi puntir (twist) di lengan bawah atau paha.</p>
<h4>Poin bahasan</h4>
<p>Membagi forearm menjadi 2 atau 3 segmen twist memungkinkan distribusi sudut bertahap (misalnya 33%, 66%, 100%).</p>
<h4>Definisi &amp; notasi</h4>
<p>Sudut puntir diukur pada sumbu memanjang tulang (biasanya sumbu Y lokal di Blender).</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Memutar pergelangan tangan 90 derajat tanpa twist bone membuat seluruh puntiran menumpuk di satu titik sendi sehingga mesh mengerut (candy-wrapper).</li>
<li>Twist bone tetap memakai parent-child linear tanpa merusak panjang atau IK solver dua tulang.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Pergelangan tangan diputar pronasi sebesar 90 derajat mengitari sumbu Y tulang lengan bawah. Dengan 1 tulang tunggal, cincin vertex di dekat pergelangan berputar 90 derajat sementara cincin dekat siku 0 derajat (gradien ekstrem). Dengan 3 twist bone (T1, T2, T3), distribusi sudut menjadi: T1 = 30 derajat, T2 = 60 derajat, T3 = 90 derajat; tegangan puntir per segmen turun 66,7%. Latihan: hitung distribusi sudut per segmen jika lengan bawah memakai 4 twist bone untuk rotasi 120 derajat.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada Segmentasi Tulang Deformasi dan Twist Bone Dasar; lanjut ke Bab 9. Di luar: wajah/lip sync (Buku 08), kain/rambut (Buku 09), mocap (Buku 10).</p>
<h4>Keterkaitan</h4>
<p>Berperan besar mengurangi artefak Linear Blend Skinning pada Bab 13 sebelum perlu memakai DQS (Bab 14). Sumber: Blender Foundation, Blender Official Manual — Animation &amp; Rigging: Armatures &amp; Transform.</p>
<h4>Kesalahan umum</h4>
<p>Menghubungkan bobot mesh 100% ke satu tulang lengan bawah meski rig sudah memiliki twist bone karena lupa memperbarui vertex group.</p>
</details>
</details>
<details>
<summary><h2>Bab 9: Orientasi Sendi, Bone Roll, dan Sumbu Lokal</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengupas masalah paling halus namun menentukan dalam rigging: konsistensi arah sumbu lokal (bone roll / joint orient). Orientasi yang rapi menjamin pencerminan pose simetris, tekukan engsel satu sumbu, dan pencegahan gimbal flip di seluruh rantai tulang.</p>
<details>
<summary><h3>A. Konvensi Sumbu Lokal Tulang dan Primary/Secondary Axis</h3></summary>
<p><strong>Catatan:</strong> Membahas cara menetapkan konvensi sumbu memanjang (primary) dan sumbu tekuk (secondary) yang seragam pada seluruh rig.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menetapkan konvensi sumbu memanjang (primary) dan sumbu tekuk (secondary) yang seragam pada seluruh rig.</p>
<h4>Poin bahasan</h4>
<p>Menyelaraskan satu sumbu tekuk utama (misalnya +X untuk fleksi siku dan lutut) memudahkan pembacaan satu kurva di Graph Editor.</p>
<h4>Definisi &amp; notasi</h4>
<p>Di Maya/Unreal, sumbu +X lazim dipakai sebagai primary axis memanjang tulang.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Di Blender, sumbu +Y lokal selalu memanjang dari head menuju tail; X dan Z ditentukan oleh nilai bone roll.</li>
<li>Ketidakkonsistenan roll antar-segmen membuat rotasi bersama pada banyak tulang (misalnya menggulung jari) bergerak berantakan.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah rantai 3 ruas jari memiliki sumbu +Y menuju ujung jari. Jika seluruh ruas memiliki sumbu +X sejajar ke samping kanan telapak, perintah rotasi lokal Rx = +45 derajat pada ketiganya langsung menekuk jari secara rapi membentuk genggaman. Bila ruas kedua memiliki roll melenceng 90 derajat, perintah yang sama menekuk ruas kedua ke samping. Latihan: tentukan orientasi sumbu primary, bend, dan side untuk lengan kanan dan lengan kiri agar pencerminan pose berjalan konsisten.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada Konvensi Sumbu Lokal Tulang dan Primary/Secondary Axis; lanjut ke Menghitung Bone Roll dari Vektor Normal Bidang Tekuk. Di luar: wajah/lip sync (Buku 08), kain/rambut (Buku 09), mocap (Buku 10).</p>
<h4>Keterkaitan</h4>
<p>Prasyarat langsung bagi penentuan sudut pole vector IK (Bab 11) dan kurva rapi (Bab 5). Sumber: Blender Foundation, Blender Official Manual — Animation &amp; Rigging: Armatures &amp; Transform.</p>
<h4>Kesalahan umum</h4>
<p>Membangun tulang dengan arah roll acak hasil duplikasi lalu mengoreksinya dengan rotasi Pose Mode alih-alih mengedit bone roll di Edit Mode.</p>
</details>
<details>
<summary><h3>B. Menghitung Bone Roll dari Vektor Normal Bidang Tekuk</h3></summary>
<p><strong>Catatan:</strong> Membahas cara menurunkan basis ortonormal 3x3 sebuah tulang memakai cross product dari arah tulang dan vektor bidang acuan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menurunkan basis ortonormal 3x3 sebuah tulang memakai cross product dari arah tulang dan vektor bidang acuan.</p>
<h4>Poin bahasan</h4>
<p>Jika y_hat hampir sejajar dengan u (|dot(y_hat, u)| mendekati 1), pilih vektor acuan cadangan agar cross product tidak menjadi vektor nol.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pilih vektor acuan bidang tekuk u (misalnya arah sumbu global +Z atau normal bidang siku).</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Vektor primary y_hat = normalize(tail - head).</li>
<li>Hitung sumbu samping x_hat = normalize(cross(y_hat, u)) dan sumbu depan z_hat = normalize(cross(x_hat, y_hat)).</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Tulang vertikal berdiri dari head (0, 0, 0) ke tail (0, 0, 1), sehingga y_hat = (0, 0, 1). Ambil vektor acuan u = (0, -1, 0) (arah depan). Maka x_hat = cross((0,0,1), (0,-1,0)) = (1, 0, 0). Lalu z_hat = cross((1,0,0), (0,0,1)) = (0, -1, 0). Matriks orientasi kolom [x_hat, y_hat, z_hat] adalah ortogonal dengan determinan +1. Latihan: hitung basis ortonormal (x_hat, y_hat, z_hat) untuk tulang miring dari (0, 0, 0) ke (1, 0, 1) dengan acuan u = (0, 1, 0).</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada Menghitung Bone Roll dari Vektor Normal Bidang Tekuk; lanjut ke Simetri Kiri-Kanan (.L/.R) dan Perilaku Pencerminan Pose. Di luar: wajah/lip sync (Buku 08), kain/rambut (Buku 09), mocap (Buku 10).</p>
<h4>Keterkaitan</h4>
<p>Algoritma geometris di balik fitur Recalculate Roll otomatis pada DCC. Sumber: Rick Parent (2012), Computer Animation: Algorithms and Techniques, edisi ke-3 (Elsevier / Morgan Kaufmann).</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan kondisi kolinear antara arah tulang dan vektor acuan sehingga hasil cross product menghasilkan NaN atau roll tak terduga.</p>
</details>
<details>
<summary><h3>C. Simetri Kiri-Kanan (.L/.R) dan Perilaku Pencerminan Pose</h3></summary>
<p><strong>Catatan:</strong> Membahas cara memverifikasi apakah bone roll kiri dan kanan benar-benar simetris agar fitur Copy/Paste Flipped Pose bekerja akurat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memverifikasi apakah bone roll kiri dan kanan benar-benar simetris agar fitur Copy/Paste Flipped Pose bekerja akurat.</p>
<h4>Poin bahasan</h4>
<p>Uji simetri paling cepat adalah memutar kedua bahu +30 derajat di sumbu lokal X lalu memeriksa apakah kedua lengan terangkat setara.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pencerminan sumbu X membalik tanda translasi X serta tanda dua komponen rotasi yang tidak melintasi bidang cermin YZ.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Untuk roll simetris standar: bila sisi kiri memiliki roll +alpha, sisi kanan umumnya memiliki roll -alpha (atau di-symmetrize lewat tool DCC).</li>
<li>Kesalahan roll sebesar 180 derajat pada salah satu sisi menyebabkan tangan kanan menekuk ke belakang saat pose kiri di-paste flipped.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Pada karakter menghadap -Y (bidang cermin YZ), UpperArm.L memiliki bone roll +18 derajat dan pose lokal (Rx=+40, Ry=0, Rz=+15). Setelah Paste Flipped ke UpperArm.R (roll -18 derajat), rotasi yang dicerminkan membalik Rz menjadi -15 dan Ry menjadi -0 sementara Rx tetap +40 (karena sumbu X menunjuk ke luar kedua sisi secara simetris). Latihan: uji apa yang terjadi jika UpperArm.R tidak sengaja memiliki roll +18 derajat alih-alih -18 derajat.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada Simetri Kiri-Kanan (.L/.R) dan Perilaku Pencerminan Pose; lanjut ke Joint Orient, Pre-Rotation, dan Pemilihan Rotation Order. Di luar: wajah/lip sync (Buku 08), kain/rambut (Buku 09), mocap (Buku 10).</p>
<h4>Keterkaitan</h4>
<p>Mempercepat tahap blocking (Bab 3) dan memastikan weight painting mirror (Bab 15) akurat. Sumber: Blender Foundation, Blender Official Manual — Animation &amp; Rigging: Armatures &amp; Transform.</p>
<h4>Kesalahan umum</h4>
<p>Mengubah bone roll pada sisi kiri setelah animasi dibuat tanpa memperbarui sisi kanan sehingga kedua sisi keluar dari keselarasan.</p>
</details>
<details>
<summary><h3>D. Joint Orient, Pre-Rotation, dan Pemilihan Rotation Order</h3></summary>
<p><strong>Catatan:</strong> Membahas cara memetakan kombinasi Joint Orient (rest) dengan Rotation Order agar tulang bebas gimbal flip pada rentang kerja normalnya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memetakan kombinasi Joint Orient (rest) dengan Rotation Order agar tulang bebas gimbal flip pada rentang kerja normalnya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Joint orient (atau rest matrix tulang di Blender) memutar kerangka referensi sendi ke posisi 0 sebelum channel animasi dievaluasi.</li>
<li>Tulang tulang belakang (spine) dan leher (neck) sering memilih urutan YXZ/ZXY agar tekukan depan-belakang dan putaran kiri-kanan tidak saling mengunci.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Tulang lengan/paha umumnya memakai urutan dengan sumbu ayun utama di luar dan sumbu puntir (Y di Blender) di dalam atau tengah sesuai gerakan dominan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rotation order menentukan urutan rotasi Euler yang paling jauh dari titik gimbal lock +-90 derajat untuk anatomi sendi tersebut.</p>
<h4>Contoh &amp; latihan</h4>
<p>Tulang bahu sering diangkat 90 derajat ke depan/samping, namun jarang melakukan putaran roll 90 derajat pada sumbu depan-belakang secara bersamaan dengan sudut ekstrem. Bila memakai urutan Euler XYZ dengan sumbu tengah Y (puntir lengan), putaran pronasi penuh 90 derajat langsung mengunci gimbal. Mengubah sumbu puntir ke posisi paling dalam (atau menggunakan Quaternion) menghilangkan masalah tersebut. Latihan: pilih urutan Euler paling aman untuk pergelangan kaki yang dominan fleksi-ekstensi (Rx) dan jarang roll samping (Rz).</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada Joint Orient, Pre-Rotation, dan Pemilihan Rotation Order; lanjut ke Audit Pre-Rig: Skala, Orientasi, dan Pembersihan Bone Transform. Di luar: wajah/lip sync (Buku 08), kain/rambut (Buku 09), mocap (Buku 10).</p>
<h4>Keterkaitan</h4>
<p>Menerapkan pembuktian gimbal lock Bab 6 langsung ke struktur sendi Bab 8. Sumber: Rick Parent (2012), Computer Animation: Algorithms and Techniques, edisi ke-3 (Elsevier / Morgan Kaufmann).</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan urutan Euler tulang panggul, bahu, dan jari menjadi XYZ tanpa menguji rentang gerak ekstremnya.</p>
</details>
<details>
<summary><h3>E. Audit Pre-Rig: Skala, Orientasi, dan Pembersihan Bone Transform</h3></summary>
<p><strong>Catatan:</strong> Membahas cara menjalankan daftar periksa pra-skinning untuk menangkap error bone roll, skala, dan offset yang tersembunyi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menjalankan daftar periksa pra-skinning untuk menangkap error bone roll, skala, dan offset yang tersembunyi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Periksa skala armature bernilai tepat (1, 1, 1) dan lokasi/rotasi objek armature bersih di (0, 0, 0).</li>
<li>Uji putar setiap engsel satu sumbu (siku, lutut, jari) lalu cek apakah menekuk di bidang yang benar tanpa miring.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Tampilkan axes lokal seluruh tulang di viewport dan pastikan sumbu tekuk semua sendi searah.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pastikan tidak ada bone dengan panjang mendekati nol (&lt; 0,001 m) yang memicu pembagian nol pada solver IK atau skinning.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dari audit 24 tulang lengan dan tangan, ditemukan 2 masalah: skala objek armature (1, 1, 1,05) dan panjang tulang ujung jari 0,0004 m. Dampak skala 1,05 membuat semua keyframe lokasi di sumbu Z meleset +5% saat diekspor ke glTF. Perbaikan: terapkan Apply Scale menjadi (1, 1, 1) dan panjangkan ujung tulang jari menjadi 0,02 m sebelum proses skinning. Latihan: susun checklist 5 langkah verifikasi cepat sebelum menekan tombol Parent With Automatic Weights.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada Audit Pre-Rig: Skala, Orientasi, dan Pembersihan Bone Transform; lanjut ke Bab 10. Di luar: wajah/lip sync (Buku 08), kain/rambut (Buku 09), mocap (Buku 10).</p>
<h4>Keterkaitan</h4>
<p>Mencegah bug merambat ke solver IK (Bab 11) dan audit final rig (Bab 18). Sumber: Blender Foundation, Blender Official Manual — Animation &amp; Rigging: Armatures &amp; Transform.</p>
<h4>Kesalahan umum</h4>
<p>Langsung melakukan weight painting berjam-jam di atas armature yang sumbu dan skalanya belum bersih.</p>
</details>
</details>
<details>
<summary><h2>Bab 10: Forward Kinematics (FK) vs Inverse Kinematics (IK)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan dua paradigma pengendalian rantai tulang: Forward Kinematics (FK) yang menghitung posisi ujung dari sudut tiap sendi, dan Inverse Kinematics (IK) yang mencari sudut sendi dari posisi target ujung. Pembaca memilih pendekatan terbaik per tugas animasi dan membangun arsitektur FK/IK switching.</p>
<details>
<summary><h3>A. Persamaan Forward Kinematics pada Rantai Planar 2-Tulang</h3></summary>
<p><strong>Catatan:</strong> Membahas cara menghitung posisi siku dan ujung tangan (end-effector) dari panjang tulang dan sudut sendi memakai trigonometri dasar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung posisi siku dan ujung tangan (end-effector) dari panjang tulang dan sudut sendi memakai trigonometri dasar.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Dalam FK, sudut sendi (theta1, theta2) menjadi input bebas dan posisi ujung (x, y) dihitung langsung secara deterministik.</li>
<li>FK bersifat selalu memiliki satu solusi unik, biaya komputasi sangat murah, dan bebas singularitas atau lompatan (pop).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Forward Kinematics (FK): pemetaan posisi end-effector (x, y, z) dari parameter sudut sendi lokal (θ_1, θ_2, ..., θ_n) melalui kali matriks berantai.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Posisi siku: x1 = L1*cos(theta1), y1 = L1*sin(theta1).</li>
<li>Posisi ujung tangan: x2 = x1 + L2*cos(theta1 + theta2), y2 = y1 + L2*sin(theta1 + theta2).</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Diketahui panjang lengan atas L1 = 0,30 m dan lengan bawah L2 = 0,25 m. Sudut bahu theta1 = 30 derajat, sudut lokal siku theta2 = 60 derajat (total sudut global L2 = 90 derajat). Posisi siku: x1 = 0,30*cos(30) = 0,2598 m, y1 = 0,30*sin(30) = 0,1500 m. Posisi tangan: x2 = 0,2598 + 0,25*cos(90) = 0,2598 m, y2 = 0,1500 + 0,25*sin(90) = 0,4000 m. Latihan: hitung posisi siku dan tangan jika theta1 = 45 derajat dan theta2 = -45 derajat.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada Persamaan Forward Kinematics pada Rantai Planar 2-Tulang; lanjut ke Konsep Inverse Kinematics dan Ruang Jangkauan (Workspace). Di luar: wajah/lip sync (Buku 08), kain/rambut (Buku 09), mocap (Buku 10).</p>
<h4>Keterkaitan</h4>
<p>Dasar perhitungan invers untuk solver analitik 2-tulang pada Bab 11. Sumber: Rick Parent (2012), Computer Animation: Algorithms and Techniques, edisi ke-3 (Elsevier / Morgan Kaufmann).</p>
<h4>Kesalahan umum</h4>
<p>Menganggap theta2 adalah sudut global terhadap sumbu X dunia padahal dalam hierarki parent-child ia adalah sudut relatif terhadap tulang induk.</p>
</details>
<details>
<summary><h3>B. Konsep Inverse Kinematics dan Ruang Jangkauan (Workspace)</h3></summary>
<p><strong>Catatan:</strong> Membahas cara menentukan apakah suatu target IK berada dalam jangkauan fisik rantai tulang atau di luar batas singularitas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menentukan apakah suatu target IK berada dalam jangkauan fisik rantai tulang atau di luar batas singularitas.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Jika d &gt; L1 + L2 (overextension), rantai meregang lurus di batas luar dan berisiko tersentak (IK pop).</li>
<li>Jika sebuah rantai memiliki lebih dari 2 sendi planar atau banyak DOF, solusi IK bersifat tidak unik (redundant) sehingga butuh constraint tambahan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Inverse Kinematics (IK): penentuan sudut sendi (θ_1, ..., θ_n) dari target posisi end-effector p_target pada ruang kerja (workspace) rantai.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>IK menyelesaikan masalah invers: diberikan posisi target (x, y), temukan sudut sendi (theta1, theta2) yang menempatkan ujung tepat di target.</li>
<li>Untuk rantai 2-tulang dengan panjang L1 dan L2, jarak jangkauan valid d memenuhi |L1 - L2| &lt;= d &lt;= L1 + L2.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Lengan memiliki L1 = 0,35 m dan L2 = 0,30 m. Jangkauan maksimum = 0,35 + 0,30 = 0,65 m; jangkauan minimum = |0,35 - 0,30| = 0,05 m. Target A di (0,4, 0,3) berjarak d = sqrt(0,16 + 0,09) = 0,50 m (valid). Target B di (0,6, 0,4) berjarak d = sqrt(0,36 + 0,16) = 0,721 m (melebihi batas 0,65 m sebesar 0,071 m). Latihan: hitung jarak jangkauan minimum dan maksimum serta status validitas target (0,02, 0,01) untuk lengan tersebut.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada Konsep Inverse Kinematics dan Ruang Jangkauan (Workspace); lanjut ke Perbandingan Praktis FK vs IK untuk Lengan, Kaki, dan Mekanis. Di luar: wajah/lip sync (Buku 08), kain/rambut (Buku 09), mocap (Buku 10).</p>
<h4>Keterkaitan</h4>
<p>Menentukan syarat clamping dan soft IK untuk mencegah sendi meletup di Bab 11. Sumber: Rick Parent (2012), Computer Animation: Algorithms and Techniques, edisi ke-3 (Elsevier / Morgan Kaufmann).</p>
<h4>Kesalahan umum</h4>
<p>Menarik kontroler IK melampaui panjang total tulang tanpa membatasi jarak sehingga lutut/siku patah lurus mendadak.</p>
</details>
<details>
<summary><h3>C. Perbandingan Praktis FK vs IK untuk Lengan, Kaki, dan Mekanis</h3></summary>
<p><strong>Catatan:</strong> Membahas cara memilih mode FK atau IK berdasarkan kebutuhan interaksi kontak lingkungan vs lintasan ayunan bebas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memilih mode FK atau IK berdasarkan kebutuhan interaksi kontak lingkungan vs lintasan ayunan bebas.</p>
<h4>Poin bahasan</h4>
<ul>
<li>FK unggul untuk ayunan bebas (lengan mengayun saat berjalan, ekor, rambut) karena menghasilkan busur alami secara otomatis.</li>
<li>IK unggul untuk titik tumpu terkunci (kaki menempel tanah, tangan memegang gagang pintu atau stir mobil).</li>
<li>Menggunakan IK untuk ayunan tangan lebar sering memaksa animator membuat banyak breakdown manual agar lintasan tidak memotong badan.</li>
<li>Menggunakan FK untuk kaki menapak tanah menyulitkan pencegahan selip kaki (foot sliding) saat pinggul bergerak.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Kriteria pemilihan FK vs IK: pemetaan mode kinematika berdasarkan apakah ujung rantai (end-effector) harus terkunci pada titik kontak lingkungan (dunia) atau bebas mengayun mengikuti busur rotasi lokal dari pangkal tulang.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Aturan keputusan produksi: (1) pilih IK bila posisi ujung wajib menempel tetap (kaki di lantai, tangan memegang tuas/dinding, piston mekanis terikat); (2) pilih FK bila gerak didominasi ayunan busur bebas atau overlap berantai (lengan saat berjalan, ekor, antena); (3) terapkan FK/IK switch dengan matching posisi–rotasi sebelum berpindah mode.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah adegan iklan menampilkan tangan meraih cangkir di meja, mengangkatnya, lalu mengayun santai di udara. Tahap 1 (meraih &amp; memegang cangkir diam di meja): gunakan IK agar telapak terkunci tepat di gagang walau bahu ikut condong. Tahap 2 (ayunan bebas setelah meletakkan cangkir): beralih ke FK agar bahu bergerak dalam busur mulus. Latihan: pilih FK atau IK beserta alasannya untuk (a) ekskavator menggali tanah, (b) sayap burung mengepak, dan (c) kaki menaiki tangga.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada Perbandingan Praktis FK vs IK untuk Lengan, Kaki, dan Mekanis; lanjut ke Arsitektur Tiga Rantai (FK, IK, dan Result/Deform) serta Blending. Di luar: wajah/lip sync (Buku 08), kain/rambut (Buku 09), mocap (Buku 10).</p>
<h4>Keterkaitan</h4>
<p>Mendasari alasan hampir seluruh rig produksi menyediakan kedua sistem sekaligus (Bab 12). Sumber: Richard Williams (2001; rev. 2009), The Animator's Survival Kit (Faber and Faber).</p>
<h4>Kesalahan umum</h4>
<p>Menganimasikan kaki yang menumpu lantai memakai FK penuh sehingga telapak kaki terus bergeser (sliding) setiap kali pinggul diturunkan.</p>
</details>
<details>
<summary><h3>D. Arsitektur Tiga Rantai (FK, IK, dan Result/Deform) serta Blending</h3></summary>
<p><strong>Catatan:</strong> Membahas cara merancang sistem switching FK/IK menggunakan tiga rantai paralel dan constraint Copy Transforms berbasis faktor pengaruh.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu merancang sistem switching FK/IK menggunakan tiga rantai paralel dan constraint Copy Transforms berbasis faktor pengaruh.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Properti kustom float IK_FK_Switch dalam [0, 1] mengatur bobot Copy Transforms (0 = FK penuh, 1 = IK penuh).</li>
<li>Animasi transisi nilai 0 ke 1 selama 1 frame (snap) atau 4–8 frame (blend) wajib memperhatikan posisi kedua rantai agar tidak terjadi loncatan visual.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Arsitektur tiga rantai: rantai kontrol FK, rantai solver IK, dan rantai deformasi Result/DEF yang mencampur keduanya via bobot faktor f ∈ [0, 1].</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Rantai FK hanya dikendalikan animator secara rotasi; rantai IK hanya dikendalikan solver IK target dan pole vector.</li>
<li>Rantai ketiga (DEF/Result) tidak dianimasikan langsung, melainkan membaca campuran kedua rantai lewat constraint Copy Transforms.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Pada satu frame, tulang lengan DEF memiliki rotasi FK = 20 derajat dan rotasi IK = 80 derajat. Jika nilai blend faktor alpha = 0,25 (mendekati FK), interpolasi sudut linear menghasilkan (1 - 0,25)*20 + 0,25*80 = 15 + 20 = 35 derajat. Jika beralih instan dari 0 ke 1 dalam 1 frame tanpa menyamakan pose (snapping), lengan melompat 60 derajat seketika. Latihan: hitung matriks bobot untuk alpha = 0,0, 0,5, dan 1,0 beserta perubahan sudut tiap frame pada transisi 4 frame.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada Arsitektur Tiga Rantai (FK, IK, dan Result/Deform) serta Blending; lanjut ke FK/IK Matching (Snapping) Tanpa Lompatan Visual. Di luar: wajah/lip sync (Buku 08), kain/rambut (Buku 09), mocap (Buku 10).</p>
<h4>Keterkaitan</h4>
<p>Implementasi praktis memakai constraint dan custom property driver dibahas rinci di Bab 12. Sumber: Blender Foundation, Blender Official Manual — Animation &amp; Rigging: Armatures &amp; Transform.</p>
<h4>Kesalahan umum</h4>
<p>Meletakkan Copy Transforms hanya ke salah satu tulang pangkal tanpa menerapkannya pada seluruh rantai (Upper, Lower, Hand).</p>
</details>
<details>
<summary><h3>E. FK/IK Matching (Snapping) Tanpa Lompatan Visual</h3></summary>
<p><strong>Catatan:</strong> Membahas cara menghitung langkah matematis penyelarasan pose IK ke FK dan FK ke IK tepat sebelum perpindahan mode.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung langkah matematis penyelarasan pose IK ke FK dan FK ke IK tepat sebelum perpindahan mode.</p>
<h4>Poin bahasan</h4>
<p>Untuk ekspor game, seluruh proses switching ini dibekukan (bake) menjadi keyframe tunggal pada tulang DEF.</p>
<h4>Definisi &amp; notasi</h4>
<p>FK/IK snapping: penyamaan transformasi matriks dunia M_FK = M_IK pada frame transisi agar tidak terjadi lompatan visual saat sakelar diubah.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Snap FK to IK: salin matriks orientasi dunia dari setiap tulang IK ke tulang FK sepadan, lalu set IK_FK_Switch ke 0.</li>
<li>Snap IK to FK: letakkan IK target di posisi dunia pergelangan FK dan letakkan pole vector pada perpanjangan normal bidang bahu-siku-tangan FK.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Sebelum tangan melepaskan gagang pintu di frame 40, posisi FK adalah 0 sementara IK aktif (switch = 1) dengan pose dunia siku (0,3, 0,2, 1,2) dan tangan (0,5, 0,1, 1,0). Di frame 39 (saat switch masih 1), skrip Snap FK-to-IK menyalin transformasi dunia tersebut ke tulang FK dan menaruh keyframe FK. Di frame 40, switch diturunkan ke 0: lengan tidak bergeser sedikit pun, siap diayunkan dengan FK di frame 41. Latihan: jelaskan ke mana pole vector diletakkan saat melakukan Snap IK-to-FK pada lutut yang menekuk ke depan.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada FK/IK Matching (Snapping) Tanpa Lompatan Visual; lanjut ke Bab 11. Di luar: wajah/lip sync (Buku 08), kain/rambut (Buku 09), mocap (Buku 10).</p>
<h4>Keterkaitan</h4>
<p>Menjadi fitur wajib rig siap produksi pada studi kasus akhir Bab 18. Sumber: Blender Foundation, Blender Official Manual — Animation &amp; Rigging: Armatures &amp; Transform.</p>
<h4>Kesalahan umum</h4>
<p>Menempatkan pole vector sembarangan di belakang siku saat melakukan Snap IK-to-FK sehingga siku terpelintir 180 derajat.</p>
</details>
</details>
<details>
<summary><h2>Bab 11: Solver IK: Analitik 2-Tulang, Pole Vector, CCD, dan FABRIK</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah cara kerja mesin solver IK di balik layar: hukum kosinus untuk solver analitik 2-tulang, orientasi bidang tekuk melalui pole vector, serta dua solver iteratif populer untuk rantai multi-sendi (CCD dan FABRIK).</p>
<details>
<summary><h3>A. Solver Analitik 2-Tulang Menggunakan Hukum Kosinus</h3></summary>
<p><strong>Catatan:</strong> Membahas cara menghitung sudut bahu dan siku secara eksak dalam waktu konstan O(1) memakai hukum kosinus.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung sudut bahu dan siku secara eksak dalam waktu konstan O(1) memakai hukum kosinus.</p>
<h4>Poin bahasan</h4>
<p>Clamping nilai argumen acos ke rentang [-1, 1] wajib dilakukan agar galat floating-point tidak memicu nilai NaN.</p>
<h4>Definisi &amp; notasi</h4>
<p>Sudut dalam siku beta memenuhi cos(beta) = (L1^2 + L2^2 - d^2) / (2 * L1 * L2); sudut tekuk lokal adalah pi - beta.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Misalkan jarak dari pangkal bahu ke target adalah d = clamp(||target - root||, |L1 - L2| + eps, L1 + L2 - eps).</li>
<li>Sudut koreksi bahu alpha memenuhi cos(alpha) = (L1^2 + d^2 - L2^2) / (2 * L1 * d).</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Diketahui L1 = 3, L2 = 4, dan target berada tepat di (5, 0) sehingga jarak d = 5 (segitiga siku-siku 3-4-5). Uji sudut siku: cos(beta) = (9 + 16 - 25) / (2*3*4) = 0 -&gt; beta = 90 derajat (tekuk siku lokal 90 derajat). Uji sudut bahu: cos(alpha) = (9 + 25 - 16) / (2*3*5) = 18 / 30 = 0,6 -&gt; alpha = 53,13 derajat. Latihan: hitung sudut siku dan bahu untuk L1 = 0,4 m, L2 = 0,4 m, dan jarak target d = 0,6 m.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada Solver Analitik 2-Tulang Menggunakan Hukum Kosinus; lanjut ke Pole Vector dan Pengendalian Bidang Tekuk (Swivel Angle). Di luar: wajah/lip sync (Buku 08), kain/rambut (Buku 09), mocap (Buku 10).</p>
<h4>Keterkaitan</h4>
<p>Algoritma inti yang dipakai engine game modern untuk foot IK dan arm IK cepat. Sumber: Rick Parent (2012), Computer Animation: Algorithms and Techniques, edisi ke-3 (Elsevier / Morgan Kaufmann).</p>
<h4>Kesalahan umum</h4>
<p>Lupa melakukan clamping nilai argumen acos ke [-1, 1] sehingga nilai 1,0000001 saat tangan lurus penuh menghasilkan NaN.</p>
</details>
<details>
<summary><h3>B. Pole Vector dan Pengendalian Bidang Tekuk (Swivel Angle)</h3></summary>
<p><strong>Catatan:</strong> Membahas cara mencegah siku atau lutut terpelintir (flip) dengan mendefinisikan bidang tekuk menggunakan pole vector.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mencegah siku atau lutut terpelintir (flip) dengan mendefinisikan bidang tekuk menggunakan pole vector.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Jika garis root-target menembus tepat lokasi pole target, normal bidang menjadi nol (singularitas flip).</li>
<li>Penempatan pole vector yang aman berjarak sekitar 1–2 panjang lengan di arah tekuk alami sendi (depan untuk lutut, belakang untuk siku).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pole vector (p_pole): titik acuan yang mendefinisikan normal bidang tekuk (swivel plane) sendi tengah seperti siku atau lutut pada solver IK dua tulang.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Pole vector adalah titik acuan eksternal yang menentukan ke arah mana sendi tengah (siku/lutut) menghadap.</li>
<li>Secara geometris, bidang tekuk dibangun dari tiga titik: root, target, dan pole target.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Lutut berada di bidang vertikal. Root pinggul di (0, 0, 1,0), target kaki di (0, 0, 0,1), sehingga sumbu tulang v = (0, 0, -0,9). Pole vector diletakkan di depan (0, -0,8, 0,55). Jika pergelangan kaki diangkat tinggi ke (0, -0,8, 0,55) hingga sejajar pole vector, bidang tekuk hilang dan lutut mendadak berputar 180 derajat ke belakang. Latihan: tentukan jarak aman dan posisi pole vector relatif terhadap pinggul dan kaki ketika karakter menendang ke depan setinggi pinggang.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada Pole Vector dan Pengendalian Bidang Tekuk (Swivel Angle); lanjut ke IK Pop, Soft IK, dan Batas Peregangan (Stretch Factor). Di luar: wajah/lip sync (Buku 08), kain/rambut (Buku 09), mocap (Buku 10).</p>
<h4>Keterkaitan</h4>
<p>Sangat erat dengan keselarasan sumbu bone roll yang disiapkan di Bab 9. Sumber: Blender Foundation, Blender Official Manual — Animation &amp; Rigging: Armatures &amp; Transform.</p>
<h4>Kesalahan umum</h4>
<p>Menempatkan pole vector terlalu dekat dengan lutut (misalnya 0,1 m) sehingga saat lutut menekuk tajam ia melewati titik pole dan membalik.</p>
</details>
<details>
<summary><h3>C. IK Pop, Soft IK, dan Batas Peregangan (Stretch Factor)</h3></summary>
<p><strong>Catatan:</strong> Membahas cara merancang pelunakan kurva jarak (Soft IK) untuk menghilangkan sentakan saat lengan hampir lurus penuh.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu merancang pelunakan kurva jarak (Soft IK) untuk menghilangkan sentakan saat lengan hampir lurus penuh.</p>
<h4>Poin bahasan</h4>
<ul>
<li>IK pop terjadi karena saat target melaju dengan kecepatan tetap mendekati L1 + L2, kecepatan sudut siku menuju tak hingga.</li>
<li>Soft IK mulai meredam jarak efektif d pada zona ambang (misalnya 90–100% dari L1 + L2) memakai fungsi peluruhan eksponensial.</li>
<li>Pada rigging realistis tanpa stretch, menjaga bahu tetap bergerak 2–3 cm mengikuti target mencegah lutut mengunci kaku.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Alternatif kartun/iklan adalah stretchy IK yang membolehkan skala tulang memanjang saat target &gt; L1 + L2.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rumus Soft IK: d_eff = d_soft + δ · (1 - e^{-(d - d_soft)/δ}) untuk d &gt; d_soft, dengan d_soft = 0,95·(L_1+L_2) dan zona redaman δ &gt; 0 guna mencegah snap lutut/siku.</p>
<h4>Contoh &amp; latihan</h4>
<p>Panjang total lengan L = L1 + L2 = 0,60 m, dengan zona pelunakan Soft IK mulai pada d_soft = 0,54 m (sisa zona 0,06 m). Rumus eksponensial sederhana: d_eff = d_soft + delta * (1 - exp(-(d - d_soft) / delta)) untuk d &gt; d_soft, dengan delta = 0,06. Bila target tepat di d = 0,60 m, d_eff = 0,54 + 0,06*(1 - e^-1) = 0,54 + 0,0379 = 0,5779 m (sisa sedikit tekuk alami, bebas pop). Latihan: hitung d_eff ketika d = 0,66 m.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada IK Pop, Soft IK, dan Batas Peregangan (Stretch Factor); lanjut ke Solver Iteratif CCD (Cyclic Coordinate Descent). Di luar: wajah/lip sync (Buku 08), kain/rambut (Buku 09), mocap (Buku 10).</p>
<h4>Keterkaitan</h4>
<p>Memperbaiki masalah singularitas ujung jangkauan yang dibahas pada Bab 10. Sumber: Rick Parent (2012), Computer Animation: Algorithms and Techniques, edisi ke-3 (Elsevier / Morgan Kaufmann).</p>
<h4>Kesalahan umum</h4>
<p>Mengaktifkan stretchy IK pada rig mekanis besi atau karakter realistis saat ekspor game tanpa menormalkan skala tulang.</p>
</details>
<details>
<summary><h3>D. Solver Iteratif CCD (Cyclic Coordinate Descent)</h3></summary>
<p><strong>Catatan:</strong> Membahas cara menjalankan langkah iterasi CCD dari sendi paling ujung menuju root untuk mendekati posisi target pada rantai multi-sendi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menjalankan langkah iterasi CCD dari sendi paling ujung menuju root untuk mendekati posisi target pada rantai multi-sendi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Batasan sudut (hinge limit atau cone limit) dapat disisipkan langsung setelah tiap langkah rotasi sendi.</li>
<li>Kelemahan CCD: sendi ujung cenderung menekuk berlebihan di iterasi awal, menghasilkan lengkungan kurang alami tanpa pembobotan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Cyclic Coordinate Descent (CCD): solver IK iteratif yang memutar tiap sendi dari ujung ke pangkal dengan sudut δ = arccos(v_cur · v_tgt) hingga galat ε kecil.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>CCD memproses satu sendi per langkah, dimulai dari sendi terdekat ke end-effector dan mundur hingga root.</li>
<li>Pada tiap sendi i, hitung vektor v_eff = end - joint_i dan v_tar = target - joint_i, lalu putar sendi i sebesar sudut antara keduanya.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Rantai 2-tulang datar: J0=(0,0), J1=(1,0), end=(2,0), target=(0,2). Iterasi 1 langkah A (di J1): v_eff=(1,0), v_tar=(-1,2). Sudut atan2(2,-1) = 116,57 derajat. Putar J1 sebesar +116,57 derajat -&gt; end baru ada di (1 + cos 116,57, sin 116,57) = (0,5528, 0,8944). Langkah B (di J0): arahkan J0 agar end baru menuju (0,2). Jarak ke target turun drastis hanya dalam 1 siklus! Latihan: hitung sudut rotasi langkah B di J0 untuk konfigurasi tersebut.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada Solver Iteratif CCD (Cyclic Coordinate Descent); lanjut ke Solver Iteratif FABRIK (Forward And Backward Reaching IK). Di luar: wajah/lip sync (Buku 08), kain/rambut (Buku 09), mocap (Buku 10).</p>
<h4>Keterkaitan</h4>
<p>Alternatif umum solver rantai panjang seperti tentakel, lengan robot 6-DOF, dan ekor. Sumber: Rick Parent (2012), Computer Animation: Algorithms and Techniques, edisi ke-3 (Elsevier / Morgan Kaufmann).</p>
<h4>Kesalahan umum</h4>
<p>Memasang CCD tanpa batas iterasi maksimum atau toleransi epsilon sehingga terjadi loop berlebih saat target berada di luar jangkauan.</p>
</details>
<details>
<summary><h3>E. Solver Iteratif FABRIK (Forward And Backward Reaching IK)</h3></summary>
<p><strong>Catatan:</strong> Membahas cara mengeksekusi satu siklus penuh FABRIK (fase mundur dan fase maju) untuk mencapai posisi target dengan konvergensi cepat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengeksekusi satu siklus penuh FABRIK (fase mundur dan fase maju) untuk mencapai posisi target dengan konvergensi cepat.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Fase Backward (ujung ke pangkal): letakkan ujung di target, lalu tarik tiap sendi sebelumnya agar tetap berjarak L_i dari anak.</li>
<li>Fase Forward (pangkal ke ujung): kunci pangkal kembali di root asal, lalu dorong tiap sendi anak sejauh L_i dari induk.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>FABRIK: solver IK berbasis proyeksi maju-mundur (forward-backward reaching) yang mempertahankan panjang tulang L_i tanpa invers matriks Jacobian.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>FABRIK bekerja langsung pada posisi titik sendi 3D tanpa perhitungan sudut/matriks rumit pada setiap iterasi.</li>
<li>FABRIK umumnya konvergen jauh lebih mulus dan cepat daripada CCD dengan biaya per iterasi O(n).</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Rantai 2 segmen: L1 = 2, L2 = 2, P0=(0,0), P1=(2,0), P2=(4,0), target=(2,2). Backward: P2'=(2,2). Arah P1 ke P2' adalah (0, 2) -&gt; satuan (0,1); jadi P1' = P2' - 2*(0,1) = (2,0). Arah P0 ke P1' adalah (2,0) -&gt; satuan (1,0); P0' = (0,0). Forward: kunci P0''=(0,0). P1'' tetap (2,0), P2'' tetap (2,2). Error akhir = 0,0 tepat dalam 1 iterasi! Latihan: jalankan 1 siklus penuh FABRIK untuk P0=(0,0), P1=(1,0), P2=(2,0), target=(1, 1,5).</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada Solver Iteratif FABRIK (Forward And Backward Reaching IK); lanjut ke Bab 12. Di luar: wajah/lip sync (Buku 08), kain/rambut (Buku 09), mocap (Buku 10).</p>
<h4>Keterkaitan</h4>
<p>Standar efisien bagi tulang ekor panjang, selang mekanis, atau lengan karakter di game real-time. Sumber: Rick Parent (2012), Computer Animation: Algorithms and Techniques, edisi ke-3 (Elsevier / Morgan Kaufmann).</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan konversi akhir dari posisi titik hasil FABRIK ke rotasi lokal tulang saat mengikat kembali ke hierarki skeleton.</p>
</details>
</details>
<details>
<summary><h2>Bab 12: Constraints, Space Switching, dan Driver</h2></summary>
<p><strong>Catatan:</strong> Bab ini berisi 6 subbab yang merangkai perilaku otomatis di dalam rig. Pembaca mempelajari jenis constraint transformasi, pola space switching tanpa loncatan (Child Of), penggunaan driver berbasis ekspresi matematika, serta pencegahan dependency cycle.</p>
<details>
<summary><h3>A. Constraint Transformasi Dasar (Copy Location, Rotation, Scale, Transforms)</h3></summary>
<p><strong>Catatan:</strong> Membahas cara membedakan ruang evaluasi World Space vs Local Space pada constraint penyalinan transformasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membedakan ruang evaluasi World Space vs Local Space pada constraint penyalinan transformasi.</p>
<h4>Poin bahasan</h4>
<p>Mengatur slider Influence dalam [0, 1] memungkinkan transisi halus tanpa memutus hierarki parent-child.</p>
<h4>Definisi &amp; notasi</h4>
<p>Copy Location/Rotation/Scale menyalin kanal secara terpisah dan menyediakan opsi offset serta pencampuran (Add/Replace).</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Copy Transforms menyalin posisi, rotasi, dan skala sekaligus dalam satu operasi matriks.</li>
<li>Pilihan ruang Owner/Target (World Space vs Local Space vs Pose Space) menentukan apakah pergeseran dihitung dari asal dunia atau dari tulang induk.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah piston penutup harus mengikuti 50% rotasi pintu agar tetap miring simetris di tengah. Pasang Copy Rotation pada tulang piston dengan target tulang pintu dan Influence = 0,5 (World/Local Space sesuai orientasi). Ketika pintu membuka 80 derajat, piston otomatis miring 40 derajat. Latihan: tentukan constraint dan ruang evaluasi (Local vs World) untuk roda depan dan belakang gerobak yang terhubung satu poros.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada Constraint Transformasi Dasar (Copy Location, Rotation, Scale, Transforms); lanjut ke Constraint Arah dan Batas Gerak (Track To, Damped Track, Limit). Di luar: wajah/lip sync (Buku 08), kain/rambut (Buku 09), mocap (Buku 10).</p>
<h4>Keterkaitan</h4>
<p>Mekanisme utama penyatuan rantai FK/IK/DEF dari Bab 10. Sumber: Blender Foundation, Blender Official Manual — Animation &amp; Rigging: Constraints.</p>
<h4>Kesalahan umum</h4>
<p>Mengaktifkan Copy Location di World Space ketika karakter akan dipindahkan memakai root bone sehingga objek tertinggal atau berlipat ganda offsetnya.</p>
</details>
<details>
<summary><h3>B. Constraint Arah dan Batas Gerak (Track To, Damped Track, Limit)</h3></summary>
<p><strong>Catatan:</strong> Membahas cara menjaga arah bidik kamera/piston dengan Damped Track serta membatasi rentang rotasi sendi memakai Limit Rotation.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menjaga arah bidik kamera/piston dengan Damped Track serta membatasi rentang rotasi sendi memakai Limit Rotation.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Damped Track selalu mengambil rotasi terpendek (swing-only) untuk mengarahkan satu sumbu ke target sehingga bebas flip atas-bawah.</li>
<li>Limit Location/Rotation/Scale memagari rentang mekanis agar siku tidak menekuk terbalik atau piston tidak keluar dari silinder.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Track To mempertahankan satu sumbu menghadap target sambil menjaga sumbu atas (up axis), namun rentan flip saat target melewati atas kepala.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Urutan evaluasi tumpukan constraint (stack order) sangat memengaruhi hasil akhir.</p>
<h4>Contoh &amp; latihan</h4>
<p>Silinder hidrolik ekskavator dipasang di dua engsel A (pangkal) dan B (ujung lengan). Dua tulang masing-masing ditaruh di A dan B lalu saling diarahkan memakai Damped Track (sumbu +Y menuju ujung lawan). Saat lengan berputar 60 derajat, kedua bagian silinder tetap segaris tepat tanpa memanjang tak wajar. Latihan: hitung batas minimum dan maksimum Limit Rotation lokal siku yang hanya boleh menekuk dari 0 derajat (lurus) hingga 140 derajat.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada Constraint Arah dan Batas Gerak (Track To, Damped Track, Limit); lanjut ke Constraint Child Of dan Pola Space Switching. Di luar: wajah/lip sync (Buku 08), kain/rambut (Buku 09), mocap (Buku 10).</p>
<h4>Keterkaitan</h4>
<p>Dipakai pada rig mekanis iklan/film dan penyangga piston sebelum baking Bab 17. Sumber: Blender Foundation, Blender Official Manual — Animation &amp; Rigging: Constraints.</p>
<h4>Kesalahan umum</h4>
<p>Memakai Limit Rotation pada Local Space padahal orientasi rest bone melenceng sehingga batas sudut tampak tidak simetris.</p>
</details>
<details>
<summary><h3>C. Constraint Child Of dan Pola Space Switching</h3></summary>
<p><strong>Catatan:</strong> Membahas cara merancang perpindahan induk dinamis (misalnya pedang pindah dari sarung ke tangan) memakai space switching.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu merancang perpindahan induk dinamis (misalnya pedang pindah dari sarung ke tangan) memakai space switching.</p>
<h4>Poin bahasan</h4>
<p>Child Of berfungsi seperti parenting dinamis yang dapat dinyalakan/dimatikan melalui slider Influence.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pola Space Switching memakai beberapa tulang dummy ruang (World, Root, Chest, Hand) dan memilih salah satu memakai properti enum/integer.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Inverse Matrix di dalam Child Of menyimpan offset awal agar objek tidak melompat saat constraint aktif.</li>
<li>Space switching di luar masa perpindahan harus dijaga agar hanya satu ruang memiliki bobot 1 (atau total bobot 1).</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Karakter mengambil kotak di meja (frame 1–20 di World Space), mengangkatnya (frame 21–60 di Hand Space), lalu menaruhnya kembali di lantai (frame 61+). Rig kotak diberi dua Child Of: ke Hand (Influence 0 di f20, 1 di f21) dan ke World. Pada frame 20–21, transformasi dunia kotak disimpan sementara lalu dikompensasi dengan keyframe lokal agar tidak melompat saat berpindah induk. Latihan: urutkan langkah penempatan keyframe di frame 20 dan frame 21 saat kotak dilepas dari tangan.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada Constraint Child Of dan Pola Space Switching; lanjut ke Driver Berbasis Ekspresi Matematika dan Kurva Respons. Di luar: wajah/lip sync (Buku 08), kain/rambut (Buku 09), mocap (Buku 10).</p>
<h4>Keterkaitan</h4>
<p>Membangun langsung konsep konversi matriks L_child = inv(W_parent) * W_target dari Bab 2. Sumber: Blender Foundation, Blender Official Manual — Animation &amp; Rigging: Constraints.</p>
<h4>Kesalahan umum</h4>
<p>Menurunkan Influence Child Of dari 1 ke 0 secara tiba-tiba tanpa mengunci visual transformasi terlebih dahulu sehingga kotak teleport ke titik asal dunia.</p>
</details>
<details>
<summary><h3>D. Driver Berbasis Ekspresi Matematika dan Kurva Respons</h3></summary>
<p><strong>Catatan:</strong> Membahas cara menghubungkan perubahan satu kanal input ke kanal output lain memakai ekspresi linear, trigonometri, atau kurva kustom.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghubungkan perubahan satu kanal input ke kanal output lain memakai ekspresi linear, trigonometri, atau kurva kustom.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Driver mendukung fungsi pembatas (clamp, min, max) agar output tetap aman saat input melampaui rentang uji.</li>
<li>Driver kompleks khusus DCC tidak diekspor langsung ke glTF/FBX dan wajib dibake menjadi keyframe sebelum ekspor game.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Driver: ekspresi matematis d = g(x_1, x_2, ...) yang menghubungkan properti sumber (mis. rotasi sendi θ) ke parameter target (mis. shape key w).</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Driver menggantikan keyframe manual untuk hubungan deterministik seperti roda menggelinding terhadap jarak tempuh.</li>
<li>Hubungan roda tanpa selip: sudut_rad = jarak / radius (atau dalam derajat: (jarak / radius) * 180 / pi).</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah roda kendaraan memiliki radius r = 0,40 m (keliling 2 * pi * 0,40 = 2,5133 m). Jika mobil bergerak maju d = 5,0265 m sepanjang sumbu X, driver memutar roda sebesar theta = d / r = 5,0265 / 0,40 = 12,566 rad = 720 derajat (tepat 2 putaran penuh). Untuk perpindahan 1,0 m, sudut rotasi adalah 1,0 / 0,40 = 2,5 rad = 143,24 derajat. Latihan: tulis ekspresi driver roda beradius 0,32 m dan hitung sudut putar untuk jarak tempuh 3,2 m.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada Driver Berbasis Ekspresi Matematika dan Kurva Respons; lanjut ke Custom Properties, Rig UI, dan Kontrol Terpusat. Di luar: wajah/lip sync (Buku 08), kain/rambut (Buku 09), mocap (Buku 10).</p>
<h4>Keterkaitan</h4>
<p>Otomasi ini menjadi dasar pemicu corrective shape keys di Bab 16. Sumber: Blender Foundation, Blender Official Manual — Animation &amp; Rigging: Drivers &amp; Custom Properties.</p>
<h4>Kesalahan umum</h4>
<p>Memakai tanda positif/negatif terbalik pada driver roda sehingga roda berputar mundur saat mobil melaju ke depan.</p>
</details>
<details>
<summary><h3>E. Custom Properties, Rig UI, dan Kontrol Terpusat</h3></summary>
<p><strong>Catatan:</strong> Membahas cara mengelompokkan kontrol tingkat tinggi (IK/FK switch, follow head, visibility layer) ke dalam custom property pada kontroler utama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengelompokkan kontrol tingkat tinggi (IK/FK switch, follow head, visibility layer) ke dalam custom property pada kontroler utama.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Custom property bertindak sebagai panel kendali terpusat (misalnya pada tulang Root atau Properti Karakter).</li>
<li>Menetapkan batas min/max dan nilai default menjaga animator tidak memasukkan angka di luar spesifikasi.</li>
<li>Kejelasan nama properti mempercepat alih tangan rig ke animator lain dalam tim produksi.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Custom property: atribut skalar/boolean buatan pengguna pada bone/object untuk mengendalikan rig UI, switch FK/IK, dan space switching.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Visibility driver menyembunyikan kontroler FK saat mode IK aktif sehingga viewport tetap rapi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah rig karakter memiliki properti kustom bertipe float 'Arm_IK_L' (min 0,0, max 1,0, default 1,0). Dua driver membaca nilai ini: (1) Influence Copy Transforms pada DEF menuju IK = var; (2) Hide kontroler FK = (var &gt;= 0,99). Saat animator menggeser 'Arm_IK_L' ke 0,0, kontroler FK otomatis muncul dan menguasai lengan. Latihan: rancang daftar 4 custom property minimal untuk rig tangan robotik industri.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada Custom Properties, Rig UI, dan Kontrol Terpusat; lanjut ke Mendeteksi dan Memutus Dependency Cycle pada Rig. Di luar: wajah/lip sync (Buku 08), kain/rambut (Buku 09), mocap (Buku 10).</p>
<h4>Keterkaitan</h4>
<p>Menyatukan kontrol FK/IK (Bab 10) dan Space Switching (Bab 12.C) dalam satu antarmuka. Sumber: Blender Foundation, Blender Official Manual — Animation &amp; Rigging: Drivers &amp; Custom Properties.</p>
<h4>Kesalahan umum</h4>
<p>Menyebar properti sakelar di belasan tulang berbeda sehingga animator kesulitan mencari lokasi pengaturan switch.</p>
</details>
<details>
<summary><h3>F. Mendeteksi dan Memutus Dependency Cycle pada Rig</h3></summary>
<p><strong>Catatan:</strong> Membahas cara mengenali gejala siklus evaluasi (getaran satu frame / lag saat scrubbing) dan memutusnya memakai arsitektur satu arah (DAG).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengenali gejala siklus evaluasi (getaran satu frame / lag saat scrubbing) dan memutusnya memakai arsitektur satu arah (DAG).</p>
<h4>Poin bahasan</h4>
<p>Solusi baku: perkenalkan tulang perantara netral (MCH) sehingga aliran data selalu searah dari input ke output.</p>
<h4>Definisi &amp; notasi</h4>
<p>Dependency cycle (siklus ketergantungan): lintasan tertutup pada graf evaluasi rig (A → B → … → A) yang melanggar sifat graf asiklik berarah (Directed Acyclic Graph / DAG), sehingga urutan evaluasi tulang menjadi tak tentu.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Audit log konsol sistem DCC wajib diperiksa setiap kali menambah constraint baru atau driver antar-tulang; putus siklus dengan memindahkan target ke tulang perantara atau lapisan hierarki terpisah (DAG satu arah).</li>
<li>Dependency cycle muncul ketika tulang A membaca transformasi tulang B, sementara B bergantung kembali pada A (melalui parent atau constraint).</li>
<li>Gejala di viewport: objek tertinggal 1 frame saat playback, bergetar, atau posisinya berubah saat timeline dihentikan lalu diperbarui.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Tulang Target_IK dijadikan anak dari tulang Hand_DEF, padahal solver IK pada Forearm_DEF membaca posisi Target_IK. Rantai siklus terbentuk: Forearm_DEF -&gt; Hand_DEF -&gt; Target_IK -&gt; Forearm_DEF. Saat diputar, tangan selalu tertinggal 1 frame dan terus melayang. Perbaikan: pindahkan parent Target_IK menjadi Root bone sehingga aliran kembali searah: Root -&gt; Target_IK -&gt; Forearm_DEF -&gt; Hand_DEF. Latihan: temukan dan perbaiki siklus pada pasangan constraint Track To timbal balik antara piston A dan piston B.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada Mendeteksi dan Memutus Dependency Cycle pada Rig; lanjut ke Bab 13. Di luar: wajah/lip sync (Buku 08), kain/rambut (Buku 09), mocap (Buku 10).</p>
<h4>Keterkaitan</h4>
<p>Prasyarat lulus uji stabilitas evaluasi rig pada audit Bab 18. Sumber: Blender Foundation, Blender Official Manual — Animation &amp; Rigging: Constraints.</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan peringatan 'Dependency cycle detected' di konsol karena secara kasatmata rig tampak diam saat frame tidak diputar.</p>
</details>
</details>
<details>
<summary><h2>Bab 13: Konsep Skinning dan Linear Blend Skinning (LBS)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghubungkan skeleton kaku dengan permukaan mesh berpoligon. Pembaca menurunkan persamaan Linear Blend Skinning (LBS), menghitung Inverse Bind Matrix (IBM), mengelola syarat normalisasi bobot, dan mendiagnosis artefak volume loss klasik (candy-wrapper).</p>
<details>
<summary><h3>A. Hubungan Mesh, Skeleton, dan Matriks Skinning</h3></summary>
<p><strong>Catatan:</strong> Membahas cara menjelaskan alur matematis perpindahan setiap vertex mesh dari posisi rest pose ke posisi terdeformasi melalui pengaruh beberapa tulang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menjelaskan alur matematis perpindahan setiap vertex mesh dari posisi rest pose ke posisi terdeformasi melalui pengaruh beberapa tulang.</p>
<h4>Poin bahasan</h4>
<p>Deformasi dijalankan real-time di vertex shader GPU untuk game atau di CPU evaluator untuk DCC film.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pengaruh maksimum per vertex lazim dibatasi 4 tulang di GPU/glTF agar muat dalam satu atribut vec4 JOINTS_0 dan vec4 WEIGHTS_0.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Skinning (smooth binding) memetakan setiap vertex v pada mesh ke satu atau lebih tulang beserta bobot pengaruh w_i.</li>
<li>Setiap tulang menyumbangkan transformasi relatif dari rest pose ke pose aktif saat ini.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Satu vertex v di dekat siku dipengaruhi oleh 2 tulang: UpperArm (w1 = 0,65) dan Forearm (w2 = 0,35). Dalam satu frame, UpperArm memindahkan v ke (1,0, 2,0, 0,0) sementara Forearm memindahkannya ke (1,4, 1,6, 0,0). Posisi akhir LBS adalah v' = 0,65*(1,0, 2,0, 0,0) + 0,35*(1,4, 1,6, 0,0) = (0,65+0,49, 1,30+0,56, 0) = (1,14, 1,86, 0,0). Latihan: hitung v' untuk 3 tulang dengan bobot [0,5, 0,3, 0,2] dan posisi target [(0,0,0), (2,0,0), (0,2,0)].</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada Hubungan Mesh, Skeleton, dan Matriks Skinning; lanjut ke Inverse Bind Matrix (IBM) dan Ruang Bind Pose. Di luar: blendshape wajah (Buku 08), fisika (Buku 09), shader (Buku 11).</p>
<h4>Keterkaitan</h4>
<p>Dasar perhitungan shader skinning GPU dan pembandingan dengan DQS pada Bab 14. Sumber: Khronos Group, glTF 2.0 Specification (Animation &amp; Skins), https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html.</p>
<h4>Kesalahan umum</h4>
<p>Mengekspor mesh dengan 8 pengaruh tulang per vertex ke engine mobile yang hanya membaca 4 bobot terbesar tanpa renormalisasi.</p>
</details>
<details>
<summary><h3>B. Inverse Bind Matrix (IBM) dan Ruang Bind Pose</h3></summary>
<p><strong>Catatan:</strong> Membahas cara menghitung skinning matrix M_skin = W_pose * inv(W_bind) dan memahami mengapa tanpa IBM seluruh mesh melompat berlipat ganda.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung skinning matrix M_skin = W_pose * inv(W_bind) dan memahami mengapa tanpa IBM seluruh mesh melompat berlipat ganda.</p>
<h4>Poin bahasan</h4>
<p>Dalam glTF 2.0, array matriks ini disimpan sebagai properti inverseBindMatrices di dalam objek skin.</p>
<h4>Definisi &amp; notasi</h4>
<p>Ketika pose aktif berubah menjadi W_i, matriks skinning tulang i adalah M_i = W_i * B_i^-1.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Matriks dunia tulang pada bind pose dicatat sebagai B_i; inversnya B_i^-1 memetakan vertex dari ruang dunia mesh ke ruang lokal tulang i.</li>
<li>Pada saat rest pose (W_i = B_i), hasil M_i = B_i * B_i^-1 = I sehingga vertex tidak bergeser sama sekali.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Tulang lengan berada pada posisi rest pose B = T(2, 0, 0) dan vertex bahu ada di v = (2,5, 0, 0). Maka B^-1 = T(-2, 0, 0), memetakan vertex ke ruang lokal tulang B^-1 * v = (0,5, 0, 0). Jika pada pose aktif tulang bergeser ke W = T(3, 1, 0), maka M_skin * v = W * (0,5, 0, 0) = (3,5, 1, 0). Jika rest pose W = B = T(2, 0, 0), hasil tepat (2,5, 0, 0). Latihan: hitung M_skin * v jika tulang berotasi 90 derajat sumbu Z pada pose aktif di posisi (2, 0, 0).</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada Inverse Bind Matrix (IBM) dan Ruang Bind Pose; lanjut ke Syarat Normalisasi Bobot (Sum w_i = 1) dan Batas 4 Pengaruh. Di luar: blendshape wajah (Buku 08), fisika (Buku 09), shader (Buku 11).</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan langsung konsep ruang lokal Bab 2 dan bind pose Bab 8 ke pipeline GPU. Sumber: Khronos Group, glTF 2.0 Specification (Animation &amp; Skins), https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html.</p>
<h4>Kesalahan umum</h4>
<p>Menukar urutan perkalian menjadi B_i^-1 * W_i sehingga transformasi dunia diterapkan dalam ruang yang salah.</p>
</details>
<details>
<summary><h3>C. Syarat Normalisasi Bobot (Sum w_i = 1) dan Batas 4 Pengaruh</h3></summary>
<p><strong>Catatan:</strong> Membahas cara membersihkan bobot mentah agar non-negatif, maksimal 4 pengaruh per vertex, dan berjumlah tepat 1,0.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membersihkan bobot mentah agar non-negatif, maksimal 4 pengaruh per vertex, dan berjumlah tepat 1,0.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Jika sum(w_i) &gt; 1, vertex terlempar menjauhi rangka dan tampak membesar tidak wajar.</li>
<li>glTF 2.0 menyimpan bobot terkuantisasi (float32 atau uint8/uint16 ternormalisasi) yang mensyaratkan jumlah tepat 1,0.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Influence limit: batas maksimum jumlah tulang k yang memengaruhi satu vertex (umumnya k = 4 pada glTF/GPU) dengan syarat Σ w_i = 1.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Persamaan LBS merupakan kombinasi afine; jika jumlah bobot sum(w_i) &lt; 1, vertex tertarik menuju titik asal dunia (0, 0, 0).</li>
<li>Langkah pembersihan: (1) buang bobot di bawah ambang (misalnya &lt; 0,01), (2) ambil 4 terbesar, (3) bagi tiap bobot dengan jumlah totalnya.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah vertex memiliki 5 bobot mentah: [0,42, 0,30, 0,18, 0,08, 0,02]. Langkah 1 &amp; 2 memotong 4 terbesar -&gt; [0,42, 0,30, 0,18, 0,08] dengan jumlah = 0,98. Langkah 3 menormalisasi dengan membagi 0,98: [0,4286, 0,3061, 0,1837, 0,0816]. Uji jumlah: 0,4286 + 0,3061 + 0,1837 + 0,0816 = 1,0000. Latihan: bersihkan dan normalisasi vektor bobot [0,50, 0,25, 0,15, 0,05, 0,04, 0,01] menjadi 4 pengaruh.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada Syarat Normalisasi Bobot (Sum w_i = 1) dan Batas 4 Pengaruh; lanjut ke Persamaan LBS Lengkap dan Penurunan Volume pada Puntiran. Di luar: blendshape wajah (Buku 08), fisika (Buku 09), shader (Buku 11).</p>
<h4>Keterkaitan</h4>
<p>Wajib dijalankan sebelum ekspor game pada Bab 17 dan selama weight painting Bab 15. Sumber: Khronos Group, glTF 2.0 Specification (Animation &amp; Skins), https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html.</p>
<h4>Kesalahan umum</h4>
<p>Mengecat bobot manual dengan fitur Auto Normalize mati sehingga satu area lutut memiliki total bobot 0,7 dan tertarik ke lantai (0,0,0).</p>
</details>
<details>
<summary><h3>D. Persamaan LBS Lengkap dan Penurunan Volume pada Puntiran</h3></summary>
<p><strong>Catatan:</strong> Membahas cara membuktikan secara numerik mengapa kombinasi linear dua matriks rotasi tidak menghasilkan matriks ortogonal murni.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membuktikan secara numerik mengapa kombinasi linear dua matriks rotasi tidak menghasilkan matriks ortogonal murni.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pada puntiran penuh 180 derajat antara dua tulang (w1 = 0,5, w2 = 0,5), matriks hasil R_blend memiliki elemen melintang nol sehingga penampang melingkar runtuh menjadi satu garis (volume = 0).</li>
<li>Inilah penyebab matematis artefak candy-wrapper pada pergelangan tangan, bahu, dan pinggang.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Linear Blend Skinning (LBS): v' = Σ_{i=1}^k w_i · (M_i · B_i^{-1}) · v, dengan B_i matriks rest pose (inverse bind matrix) tulang ke-i.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Rumus LBS: v' = sum_i w_i * M_i * v.</li>
<li>Secara umum, rata-rata linear dua matriks rotasi orthogonal R1 dan R2 BUKAN matriks rotasi; determinannya menyusut di bawah 1.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Dua matriks rotasi sumbu Z: R1 = Rz(0) = diag(1, 1, 1) dan R2 = Rz(180) = diag(-1, -1, 1). Pada titik tengah (w1 = 0,5, w2 = 0,5): R_blend = 0,5*R1 + 0,5*R2 = diag(0, 0, 1). Vertex penampang lengan di (0,1, 0,0, 0,5) terdeformasi menjadi (0,0, 0,0, 0,5) — jari-jari lengan runtuh 100%! Pada sudut 90 derajat, cos(45) = 0,7071 sehingga jari-jari menyusut 29,3%. Latihan: hitung jari-jari penampang sisa (penyusutan volume) untuk sudut puntir 60 derajat dan 120 derajat pada bobot 50/50.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada Persamaan LBS Lengkap dan Penurunan Volume pada Puntiran; lanjut ke Biaya Komputasi GPU LBS vs Keunggulan Praktisnya. Di luar: blendshape wajah (Buku 08), fisika (Buku 09), shader (Buku 11).</p>
<h4>Keterkaitan</h4>
<p>Mendasari alasan lahirnya Dual Quaternion Skinning (Bab 14) serta twist bone (Bab 8). Sumber: Ladislav Kavan dkk. (2007), Skinning with Dual Quaternions (I3D 2007), https://users.cs.utah.edu/~ladislav/kavan07skinning/kavan07skinning.pdf.</p>
<h4>Kesalahan umum</h4>
<p>Menambah jumlah poligon di pergelangan tangan untuk mencoba memperbaiki kerutan candy-wrapper padahal sumbernya adalah sifat linear LBS.</p>
</details>
<details>
<summary><h3>E. Biaya Komputasi GPU LBS vs Keunggulan Praktisnya</h3></summary>
<p><strong>Catatan:</strong> Membahas cara menimbang mengapa LBS tetap dominan di industri game meskipun memiliki artefak volume loss.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menimbang mengapa LBS tetap dominan di industri game meskipun memiliki artefak volume loss.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kombinasi LBS + twist bone + 1–2 corrective shape keys sering lebih cepat dan lebih mudah dikontrol daripada DQS di pipeline tertentu.</li>
<li>Hampir seluruh mesin game dan spesifikasi inti glTF 2.0 mendukung LBS secara native tanpa plugin tambahan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Artefak volume LBS: penyusutan penampang (candy-wrapper / collapsing elbow) akibat pencampuran linier matriks rotasi berlawanan sudut besar.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>LBS hanya membutuhkan 4 perkalian matriks-vektor dan penjumlahan tertimbang per vertex (sangat cepat dan ramah instruksi SIMD/GPU).</li>
<li>LBS mendukung bone scaling (squash-and-stretch) secara alami, sedangkan DQS standar hanya untuk transformasi rigid.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah karakter game memiliki 15.000 vertex dengan 4 pengaruh tulang per vertex. Total operasi perkalian matriks 4x4 terhadap vektor per frame adalah 15.000 * 4 = 60.000 perkalian mat4*vec4. Jika jumlah pengaruh diperketat menjadi 2 tulang per vertex di area kaku (baju zirah/prop), biaya turun 50% menjadi 30.000 perkalian. Latihan: bandingkan anggaran memori uniform buffer matriks untuk 40 tulang (mat4 = 64 byte) vs 120 tulang.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada Biaya Komputasi GPU LBS vs Keunggulan Praktisnya; lanjut ke Bab 14. Di luar: blendshape wajah (Buku 08), fisika (Buku 09), shader (Buku 11).</p>
<h4>Keterkaitan</h4>
<p>Menjadi dasar keputusan pemilihan LBS vs DQS pada Bab 14 dan optimasi Bab 18. Sumber: Ladislav Kavan dkk. (2007), Skinning with Dual Quaternions (I3D 2007), https://users.cs.utah.edu/~ladislav/kavan07skinning/kavan07skinning.pdf.</p>
<h4>Kesalahan umum</h4>
<p>Menghindari LBS sepenuhnya tanpa mengukur anggaran frame-rate perangkat target atau kebutuhan bone squash-and-stretch.</p>
</details>
</details>
<details>
<summary><h2>Bab 14: Dual Quaternion Skinning (DQS) dan Mitigasi Artefak</h2></summary>
<p><strong>Catatan:</strong> Bab ini memaparkan solusi matematis terhadap penyusutan volume LBS: Dual Quaternion Skinning (DQS) oleh Kavan dkk. (2007). Pembaca mempelajari aljabar bilangan dual, konversi transformasi rigid ke dual quaternion, blending DLB, serta keterbatasannya pada efek bulging dan skala.</p>
<details>
<summary><h3>A. Konsep Bilangan Dual dan Dual Quaternion Rigid</h3></summary>
<p><strong>Catatan:</strong> Membahas cara merepresentasikan satu transformasi rigid (rotasi + translasi) sebagai pasangan dual quaternion unit q_r + epsilon * q_d.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu merepresentasikan satu transformasi rigid (rotasi + translasi) sebagai pasangan dual quaternion unit q_r + epsilon * q_d.</p>
<h4>Poin bahasan</h4>
<p>Memori dual quaternion hanya 8 float (32 byte), tepat separuh ukuran matriks 4x4 (16 float / 64 byte).</p>
<h4>Definisi &amp; notasi</h4>
<p>Bagian real q_r adalah quaternion unit rotasi standar dari Bab 6.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Bilangan dual memakai unit imajiner epsilon dengan sifat epsilon^2 = 0 (epsilon != 0).</li>
<li>Bagian dual q_d menyandikan translasi t = (0, tx, ty, tz) melalui rumus q_d = 0,5 * t * q_r.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Transformasi rigid berupa rotasi identitas q_r = (1, 0, 0, 0) dan translasi t = (0, 4, -2, 6). Bagian dual: q_d = 0,5 * (0, 4, -2, 6) * (1, 0, 0, 0) = (0, 2, -1, 3). Jadi dual quaternion lengkapnya adalah [(1, 0, 0, 0), (0, 2, -1, 3)]. Uji syarat ortogonalitas: dot(q_r, q_d) = 1*0 + 0*2 + 0*(-1) + 0*3 = 0 (valid!). Latihan: hitung q_d jika translasi t = (0, 0, 2, 0) dan rotasi q_r adalah 90 derajat sumbu Z (0,7071, 0, 0, 0,7071).</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada Konsep Bilangan Dual dan Dual Quaternion Rigid; lanjut ke Dual Quaternion Linear Blending (DLB) dan Antipodal Check. Di luar: blendshape wajah (Buku 08), fisika (Buku 09), shader (Buku 11).</p>
<h4>Keterkaitan</h4>
<p>Memperluas langsung materi aljabar quaternion dari Bab 6 ke deformasi kulit 3D. Sumber: Ladislav Kavan dkk. (2007), Skinning with Dual Quaternions (I3D 2007), https://users.cs.utah.edu/~ladislav/kavan07skinning/kavan07skinning.pdf.</p>
<h4>Kesalahan umum</h4>
<p>Lupa mengalikan faktor 0,5 pada bagian dual q_d sehingga setiap tulang mentranslasikan mesh sejauh dua kali lipat jarak sebenarnya.</p>
</details>
<details>
<summary><h3>B. Dual Quaternion Linear Blending (DLB) dan Antipodal Check</h3></summary>
<p><strong>Catatan:</strong> Membahas cara menjalankan blending DLB serta mengatasi pembalikan tanda double cover (q vs -q) agar tulang tidak melilit terbalik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menjalankan blending DLB serta mengatasi pembalikan tanda double cover (q vs -q) agar tulang tidak melilit terbalik.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Hasil normalisasi DLB menjamin hasil selalu tetap berupa transformasi rigid murni tanpa penyusutan volume.</li>
<li>Hasil DQS pada puntiran 180 derajat mempertahankan 100% jari-jari penampang lengan (bebas candy-wrapper).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Dual quaternion q̂ = q_r + ε q_d dengan unit ganda ε² = 0; q_r menyandikan rotasi dan q_d = ½ t q_r menyandikan translasi.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Rumus DLB: b = sum(w_i * dq_i), kemudian dinormalisasi dengan membagi seluruh 8 komponen oleh norma bagian real ||b_r||.</li>
<li>Karena q dan -q mewakili rotasi yang sama, apabila dot(q_r0, q_ri) &lt; 0, maka seluruh dual quaternion dq_i (baik real maupun dual) wajib dinegasikan.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Lengan bawah berputar 180 derajat dari dq1 = [(1,0,0,0), (0,0,0,0)] ke dq2 = [(0,0,0,1), (0,0,0,0)] dengan bobot 50/50. Dot product bagian real = 0 (&gt;= 0, tanda aman). Penjumlahan b = [(0,5, 0, 0, 0,5), (0,0,0,0)]. Norma ||b_r|| = sqrt(0,25 + 0,25) = 0,7071. Normalisasi menghasilkan b_norm = [(0,7071, 0, 0, 0,7071), (0,0,0,0)], yaitu rotasi tepat 90 derajat tanpa penyusutan 1% pun! Latihan: uji apa yang terjadi jika bobot 50/50 dicampurkan dengan -dq2 tanpa antipodal check.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada Dual Quaternion Linear Blending (DLB) dan Antipodal Check; lanjut ke Efek Joint Bulging dan Keterbatasan Skala pada DQS. Di luar: blendshape wajah (Buku 08), fisika (Buku 09), shader (Buku 11).</p>
<h4>Keterkaitan</h4>
<p>Menjawab kelemahan volume collapse LBS yang dibuktikan di Bab 13. Sumber: Ladislav Kavan dkk. (2007), Skinning with Dual Quaternions (I3D 2007), https://users.cs.utah.edu/~ladislav/kavan07skinning/kavan07skinning.pdf.</p>
<h4>Kesalahan umum</h4>
<p>Membalik tanda hanya bagian real q_r saat dot product negatif tanpa ikut membalik bagian dual q_d sehingga translasi melonjak salah arah.</p>
</details>
<details>
<summary><h3>C. Efek Joint Bulging dan Keterbatasan Skala pada DQS</h3></summary>
<p><strong>Catatan:</strong> Membahas cara mengidentifikasi artefak pembengkakan (bulging) pada tekukan siku/lutut DQS dan memahami keterbatasannya terhadap skala tak seragam.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengidentifikasi artefak pembengkakan (bulging) pada tekukan siku/lutut DQS dan memahami keterbatasannya terhadap skala tak seragam.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Untuk mengatasi bulging di DCC (misalnya opsi Preserve Volume di Blender), bobot DQS sering dicampur dengan LBS atau dikoreksi dengan shape key.</li>
<li>Di beberapa engine game, DQS membutuhkan shader khusus sehingga pastikan dukungan platform sebelum menetapkan standar proyek.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Artefak joint bulging: penggembungan volume pada sisi luar lipatan sendi tajam dalam Dual Quaternion Skinning (DQS) akibat jalur rotasi busur mempertahankan jarak radial vertex konstan dari pusat sendi, serta keterbatasan DQS murni terhadap skala tak seragam (non-uniform scale).</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Saat siku menekuk tajam (&gt; 90 derajat), DQS mempertahankan radius tetap sehingga sisi luar siku dapat menggelembung menyerupai bantal (bulging).</li>
<li>DQS murni hanya mendukung rotasi dan translasi (rigid); ia tidak menangani non-uniform scale seperti squash-and-stretch.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Pada tekukan siku 135 derajat, radius lengan atas 0,06 m. Di bawah LBS murni, tebal siku menyusut menjadi ~0,035 m (tampak terjepit). Di bawah DQS murni, jarak vertex luar sedikit membesar menjadi ~0,072 m (+20% bulging). Solusi campuran 60% DQS + 40% LBS menghasilkan tebal ~0,057 m yang mendekati volume anatomi asli. Latihan: identifikasi bagian tubuh mana yang lebih diuntungkan oleh DQS murni vs campuran DQS/LBS.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada Efek Joint Bulging dan Keterbatasan Skala pada DQS; lanjut ke Strategi Hibrida: LBS + Twist Bone + DQS Selektif. Di luar: blendshape wajah (Buku 08), fisika (Buku 09), shader (Buku 11).</p>
<h4>Keterkaitan</h4>
<p>Menjadi landasan perancangan corrective shape key pada Bab 16. Sumber: Ladislav Kavan dkk. (2007), Skinning with Dual Quaternions (I3D 2007), https://users.cs.utah.edu/~ladislav/kavan07skinning/kavan07skinning.pdf.</p>
<h4>Kesalahan umum</h4>
<p>Menyalakan Preserve Volume (DQS) di Blender lalu mengira hasil eksport glTF/FBX otomatis terlihat persis sama padahal engine tujuan memakai shader LBS.</p>
</details>
<details>
<summary><h3>D. Strategi Hibrida: LBS + Twist Bone + DQS Selektif</h3></summary>
<p><strong>Catatan:</strong> Membahas cara memilih arsitektur skinning hibrida yang sesuai target film, iklan, atau game mobile.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memilih arsitektur skinning hibrida yang sesuai target film, iklan, atau game mobile.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Game Mobile: umumnya memilih LBS + twist bone ekstra karena shader LBS lebih ringan dan dukungan glTF 2.0 universal.</li>
<li>Keputusan skinning wajib diuji pada perangkat sasaran sebelum puluhan aset karakter masuk tahap weight painting.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Hybrid LBS/DQS: strategi skinning campuran v_hyb = (1 - α) v_LBS + α v_DQS berbasis bobot α ∈ [0, 1] per vertex atau per wilayah tulang, dipadukan twist bone untuk menyeimbangkan retensi volume bahu/lengan dan efisiensi runtime.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Film/Iklan (render offline): bebas memakai DQS (Preserve Volume) ditambah corrective shape key padat untuk kualitas siluet maksimal.</li>
<li>Game PC/Konsol: dapat memakai DQS pada bahu/pinggul atau shader campuran LBS-DQS yang dikontrol per vertex.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah tim game menargetkan 60 FPS di ponsel kelas menengah. Pengujian menunjukkan DQS memakai 2,4 ms waktu vertex shader sementara LBS + 2 twist bone memakai 1,1 ms (hemat 54,2%) dengan tampilan puntiran lengan yang sudah layak. Tim menetapkan standar LBS + twist bone untuk seluruh rig mobile. Latihan: susun matriks keputusan pemilihan LBS, DQS, atau LBS+Corrective untuk proyek iklan 4K, game VR, dan game mobile.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada Strategi Hibrida: LBS + Twist Bone + DQS Selektif; lanjut ke Konversi Matriks ke Dual Quaternion di Pipeline Runtime. Di luar: blendshape wajah (Buku 08), fisika (Buku 09), shader (Buku 11).</p>
<h4>Keterkaitan</h4>
<p>Menentukan pilihan spesifikasi ekspor shader pada Bab 17. Sumber: Khronos Group, glTF 2.0 Specification (Animation &amp; Skins), https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html.</p>
<h4>Kesalahan umum</h4>
<p>Mengerjakan weight painting di DCC dengan DQS menyala lalu baru menyadari saat impor akhir bahwa engine game hanya menjalankan LBS.</p>
</details>
<details>
<summary><h3>E. Konversi Matriks ke Dual Quaternion di Pipeline Runtime</h3></summary>
<p><strong>Catatan:</strong> Membahas cara memvalidasi bahwa matriks pose yang akan dikonversi ke DQS bersifat ortonormal dan bebas shear.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memvalidasi bahwa matriks pose yang akan dikonversi ke DQS bersifat ortonormal dan bebas shear.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Memeriksa determinan rotasi det(R) = +1 mencegah cerminan negatif merusak konversi quaternion.</li>
<li>Dalam shader, interpolasi akhir menggunakan DQS kemudian memutar normal dengan q_r agar pencahayaan tetap akurat.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Matriks ortonormal rigid (R ∈ SO(3)): matriks rotasi 3×3 bebas shear dengan determinan det(R) = +1 dan RᵀR = I, sebagai prasyarat sah untuk konversi pasangan (R, t) ke dual quaternion unit (q_r, q_d) dengan q_d = ½ t q_r.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Urutan konversi aman: (1) pastikan skala seragam atau pisahkan skala ke pass terpisah, (2) konversi rotasi 3x3 ke quaternion unit, (3) bangun q_d = 0,5 * t * q_r.</li>
<li>Skala seragam opsional dapat diaplikasikan ke posisi vertex sebelum masuk ke jalur DQS.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Diketahui matriks pose tulang memiliki det(R) = -1 akibat skala negatif (-1, 1, 1). Konversi langsung ke quaternion gagal karena rotasi kanan murni selalu berdeterminan +1. Solusi: terapkan transformasi cermin pada mesh di Edit Mode sehingga skala kembali (+1, 1, 1) dan det(R) = +1. Latihan: tuliskan 3 langkah validasi cepat pada skrip ekspor sebelum membangun dual quaternion array untuk GPU.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada Konversi Matriks ke Dual Quaternion di Pipeline Runtime; lanjut ke Bab 15. Di luar: blendshape wajah (Buku 08), fisika (Buku 09), shader (Buku 11).</p>
<h4>Keterkaitan</h4>
<p>Menutup teori deformasi matematis sebelum masuk ke praktik weight painting Bab 15. Sumber: Ladislav Kavan dkk. (2007), Skinning with Dual Quaternions (I3D 2007), https://users.cs.utah.edu/~ladislav/kavan07skinning/kavan07skinning.pdf.</p>
<h4>Kesalahan umum</h4>
<p>Memasukkan matriks berisi shear dari skala tak seragam induk langsung ke konverter quaternion sehingga menghasilkan deformasi pecah.</p>
</details>
</details>
<details>
<summary><h2>Bab 15: Weight Painting, Topologi Deformasi, dan Cleanup</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerjemahkan teori bobot menjadi keterampilan artistik dan teknis: topologi edge loop pada sendi, pemberian bobot awal otomatis, teknik painting halus, transfer bobot antar-lapisan pakaian, dan pembersihan vertex group.</p>
<details>
<summary><h3>A. Topologi Mesh Ramah Deformasi (Edge Loop Sendi)</h3></summary>
<p><strong>Catatan:</strong> Membahas cara menilai apakah kepadatan dan susunan edge loop di siku, lutut, dan bahu siap menerima deformasi tajam.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menilai apakah kepadatan dan susunan edge loop di siku, lutut, dan bahu siap menerima deformasi tajam.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Sendi engsel sederhana membutuhkan minimal 3 edge loop berdekatan agar tekukan tidak memotong volume secara tajam (loop tengah tepat di poros sendi).</li>
<li>Arah aliran loop bahu mengikuti otot melingkar agar saat lengan terangkat ke atas, lipatan ketiak tidak terpelintir.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Topologi deformasi: susunan edge loop konsentris di sekitar sendi (minimal 3 loop pada lipatan siku/lutut) agar volume terjaga saat menekuk.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Penempatan loop dengan jarak tak merata (lebih rapat di tengah engsel) mempertahankan siluet saat ditekuk hingga 120–140 derajat.</li>
<li>Dominasi quad (poligon empat sisi) memudahkan distribusi smooth weight dibandingkan segitiga acak atau n-gon.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Dua model silinder lengan sama-sama memiliki panjang 0,5 m. Model A hanya memiliki 1 edge loop di siku; saat ditekuk 90 derajat, garis melintang menipis tajam sebesar ~45% sehingga terlihat patah. Model B memiliki 3 loop (siku -0,03 m, poros 0 m, siku +0,03 m) dengan bobot bertahap 85/15, 50/50, 15/85; tekukan 90 derajat membentuk kurva bulat rapi. Latihan: rancang distribusi jarak 5 loop di area lutut karakter berproporsi manusia.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada Topologi Mesh Ramah Deformasi (Edge Loop Sendi); lanjut ke Binding Awal: Automatic Weights, Envelope, dan Heat Weighting. Di luar: blendshape wajah (Buku 08), fisika (Buku 09), shader (Buku 11).</p>
<h4>Keterkaitan</h4>
<p>Prasyarat geometris langsung sebelum melakukan weight painting otomatis maupun manual. Sumber: Blender Foundation, Blender Official Manual — Sculpting &amp; Painting: Weight Paint.</p>
<h4>Kesalahan umum</h4>
<p>Mencoba menutupi kurangnya edge loop sendi dengan mengoleskan blur weight yang lebar sehingga seluruh lengan ikut melengkung lembek.</p>
</details>
<details>
<summary><h3>B. Binding Awal: Automatic Weights, Envelope, dan Heat Weighting</h3></summary>
<p><strong>Catatan:</strong> Membahas cara memilih metode binding awal yang sesuai jenis aset (organik, mekanis, atau modular).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memilih metode binding awal yang sesuai jenis aset (organik, mekanis, atau modular).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Bone Heat (Automatic Weights) menghitung difusi panas dari tiap tulang ke permukaan mesh untuk menghasilkan gradien halus awal.</li>
<li>Automatic Weights gagal bila mesh memiliki vertex bertumpuk (non-manifold) atau bagian berongga yang saling menembus.</li>
<li>Envelope weights cocok sebagai estimasi cepat pada bentuk silinder kasar namun jarang siap pakai tanpa perbaikan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Automatic binding: inisialisasi bobot w_i memakai metode heat diffusion atau bone envelope jarak sebelum koreksi manual oleh rigger.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rigid/Mechanical binding (parenting 100% bobot per bagian ke satu tulang) lebih bersih untuk robot, pintu, dan armor keras.</p>
<h4>Contoh &amp; latihan</h4>
<p>Aset robotik memiliki 12 komponen terpisah (baut, pelat baja, piston). Mengikatnya dengan Automatic Weights membuat pelat baja melengkung seperti karet saat engsel berputar. Solusinya adalah memilih tiap pelat lalu mengikat 100% bobot ke satu tulang (rigid bind). Sebaliknya, sarung tangan organik menggunakan Automatic Weights lalu dipoles di sela jari. Latihan: jelaskan mengapa pesan 'Bone Heat Weighting: failed to find solution' muncul dan 2 cara mengatasinya.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada Binding Awal: Automatic Weights, Envelope, dan Heat Weighting; lanjut ke Teknik Weight Painting: Add, Subtract, Smooth, dan Auto Normalize. Di luar: blendshape wajah (Buku 08), fisika (Buku 09), shader (Buku 11).</p>
<h4>Keterkaitan</h4>
<p>Langkah awal operasional sebelum masuk ke penyuntingan bobot manual dan corrective shape key (Bab 16). Sumber: Blender Foundation, Blender Official Manual — Sculpting &amp; Painting: Weight Paint.</p>
<h4>Kesalahan umum</h4>
<p>Memakai Automatic Weights pada benda mekanis kaku atau pada mesh duplikat yang belum dijalankan Merge by Distance.</p>
</details>
<details>
<summary><h3>C. Teknik Weight Painting: Add, Subtract, Smooth, dan Auto Normalize</h3></summary>
<p><strong>Catatan:</strong> Membahas cara mengedit bobot menggunakan kuas secara disiplin dengan Auto Normalize aktif dan verifikasi pose ekstrem.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengedit bobot menggunakan kuas secara disiplin dengan Auto Normalize aktif dan verifikasi pose ekstrem.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Alat Smooth mengaverasi bobot vertex terhadap tetangga topologi; gunakan tipis agar transisi tidak menyebar melampaui sendi.</li>
<li>Koreksi presisi di sudut sempit (jari, ketiak) lebih cepat menggunakan panel angka Vertex Weights dibanding kuas lebar.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Operasi weight painting: kuas Add (+Δw), Subtract (-Δw), Mix, Smooth (rata-rata tetangga), serta opsi Auto-Normalize agar Σ w_i = 1.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Selalu aktifkan Auto Normalize agar saat menaikkan bobot satu tulang, bobot tulang lain di vertex tersebut otomatis turun menjaga jumlah = 1,0.</li>
<li>Uji bobot sambil menjalankan pose test range of motion (ROM): angkat lengan maksimal, tekuk siku 135 derajat, jongkok penuh.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Satu vertex di lipatan siku memiliki bobot awal UpperArm = 0,80 dan Forearm = 0,20. Saat animator melukis +0,30 ke Forearm dengan Auto Normalize aktif, bobot Forearm menjadi 0,50 dan bobot UpperArm otomatis diturunkan menjadi 0,50 (jumlah tetap 1,00). Tanpa Auto Normalize, bobot berubah menjadi 0,80 + 0,50 = 1,30 sehingga siku tampak menonjol aneh. Latihan: hitung nilai kedua tulang setelah operasi +0,25 pada Forearm dengan Auto Normalize.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada Teknik Weight Painting: Add, Subtract, Smooth, dan Auto Normalize; lanjut ke Mirror Weight Painting dan Transfer Bobot Pakaian. Di luar: blendshape wajah (Buku 08), fisika (Buku 09), shader (Buku 11).</p>
<h4>Keterkaitan</h4>
<p>Menegakkan langsung syarat normalisasi sum(w_i) = 1 yang diturunkan pada Bab 13. Sumber: Blender Foundation, Blender Official Manual — Sculpting &amp; Painting: Weight Paint.</p>
<h4>Kesalahan umum</h4>
<p>Melakukan weight painting hanya saat karakter berdiri diam di rest pose sehingga masalah sobek baru ketahuan di tengah produksi animasi.</p>
</details>
<details>
<summary><h3>D. Mirror Weight Painting dan Transfer Bobot Pakaian</h3></summary>
<p><strong>Catatan:</strong> Membahas cara menghemat waktu rigging dengan mencerminkan bobot simetris serta menyalin bobot tubuh ke pakaian/aksesoris.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghemat waktu rigging dengan mencerminkan bobot simetris serta menyalin bobot tubuh ke pakaian/aksesoris.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Setelah transfer bobot pakaian, lakukan Smooth pass ringan agar kain tidak kaku mengikuti lekukan otot kecil.</li>
<li>Untuk kancing atau pelindung bahu keras, kunci bobot ke satu tulang dominan (average per island) agar tidak melar.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Mirror &amp; transfer weight: penyalinan simetris bobot .L ↔ .R berdasarkan sumbu X=0 serta proyeksi data bobot dari body mesh ke mesh pakaian.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Symmetry/Mirror Weights menyalin bobot dari vertex group .L ke .R menggunakan pemetaan simetri sumbu X dan penamaan pasangan.</li>
<li>Data Transfer modifier (Nearest Face Interpolated) menyalin bobot mulus dari tubuh dasar ke jaket, celana, atau baju dalam.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Setelah selesai melukis bobot lengan kiri (420 vertex), fitur Mirror Weights memetakan seluruh nilai ke lengan kanan dalam &lt; 1 detik dibanding melukis ulang 45 menit. Untuk jaket berisi 3.200 vertex di atas tubuh 5.000 vertex, Data Transfer menyalin bobot awal dalam beberapa detik lalu diselesaikan dengan 10 menit pemolesan kerah dan lengan. Latihan: sebutkan syarat topologi dan penamaan agar mirror bobot berjalan 100% akurat.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada Mirror Weight Painting dan Transfer Bobot Pakaian; lanjut ke Cleanup Bobot: Limit Total, Clean Zero, dan Deteksi Stray Weights. Di luar: blendshape wajah (Buku 08), fisika (Buku 09), shader (Buku 11).</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan konvensi penamaan simetris Bab 1 dan Bab 9 ke kecepatan produksi. Sumber: Blender Foundation, Blender Official Manual — Sculpting &amp; Painting: Weight Paint.</p>
<h4>Kesalahan umum</h4>
<p>Menjalankan transfer bobot ke kancing logam memakai interpolasi wajah tanpa menguncinya ke satu tulang sehingga kancing tampak memanjang seperti kain.</p>
</details>
<details>
<summary><h3>E. Cleanup Bobot: Limit Total, Clean Zero, dan Deteksi Stray Weights</h3></summary>
<p><strong>Catatan:</strong> Membahas cara membersihkan bobot liar (stray weights) yang menempel di area jauh dari tulang asalnya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membersihkan bobot liar (stray weights) yang menempel di area jauh dari tulang asalnya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Uji stres pemisahan: pindahkan seluruh anggota tubuh satu per satu menjauh dari badan untuk menangkap vertex yang tertinggal seperti benang karet.</li>
<li>Hapus vertex group kosong atau tulang MCH/CTL yang tidak sengaja memiliki bobot.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Cleanup bobot: pemangkasan bobot kecil di bawah ambang ε (mis. w &lt; 0,01), pembatasan max 4 influence, dan normalisasi akhir sebelum ekspor.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Stray weight adalah bobot sangat kecil (misalnya 0,02) di kaki kiri yang tidak sengaja terbawa ke tulang tangan kanan.</li>
<li>Jalankan Clean (hapus bobot &lt; 0,01), Limit Total (maksimum 4 tulang per vertex), dan Normalize All sebelum ekspor.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Audit menemukan 6 vertex di ujung sepatu memiliki bobot 0,03 dari tulang LowerArm.L akibat sapuan kuas tembus (front-faces-only mati). Saat lengan diayunkan sejauh 1,0 m, ujung sepatu ikut ditarik sebesar 0,03 m sehingga terlihat patah di lantai. Setelah Clean (threshold 0,05) dan Normalize All, sepatu kembali diam 100% stabil. Latihan: susun urutan 3 perintah pembersihan bobot final sebelum ekspor ke format glTF.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada Cleanup Bobot: Limit Total, Clean Zero, dan Deteksi Stray Weights; lanjut ke Bab 16. Di luar: blendshape wajah (Buku 08), fisika (Buku 09), shader (Buku 11).</p>
<h4>Keterkaitan</h4>
<p>Langkah akhir QA deformasi sebelum corrective shape key (Bab 16) dan audit (Bab 18). Sumber: Khronos Group, glTF 2.0 Specification (Animation &amp; Skins), https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html.</p>
<h4>Kesalahan umum</h4>
<p>Lupa mengaktifkan opsi X-Ray / Front Faces Only dengan hati-hati sehingga sapuan kuas bagian dada ikut mewarnai punggung belakang.</p>
</details>
</details>
<details>
<summary><h2>Bab 16: Corrective Shape Keys Dasar dan Helper Bones</h2></summary>
<p><strong>Catatan:</strong> Bab ini fokus pada teknik koreksi tingkat lanjut namun tetap dalam batas rig tubuh dasar (tanpa animasi wajah/lip sync yang dibahas di Buku 08). Pembaca mempelajari corrective shape keys (PSD), helper bones untuk menjaga siluet bahu/pinggul, dan pemicu berbasis driver.</p>
<details>
<summary><h3>A. Kapan Membutuhkan Corrective Shape Key (vs Memperbaiki Bobot)</h3></summary>
<p><strong>Catatan:</strong> Membahas cara memutuskan kapan suatu cacat deformasi cukup dibereskan lewat weight painting dan kapan membutuhkan shape key korektif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memutuskan kapan suatu cacat deformasi cukup dibereskan lewat weight painting dan kapan membutuhkan shape key korektif.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Contoh kasus ideal: lipatan siku yang terlalu pipih, tonjolan otot bahu saat diangkat, atau jepitan selangkangan saat jongkok penuh.</li>
<li>Cakupan buku ini terbatas pada koreksi sendi tubuh/mekanis; ekspresi wajah dan lip sync dibahas tuntas di Buku 08.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Corrective shape key (blendshape): delta posisi vertex Δv yang ditambahkan di atas hasil deformasi skeleton pada pose ekstrem tertentu.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Selalu optimalkan weight painting, topologi, dan twist bone terlebih dahulu sebelum menambah shape key korektif.</li>
<li>Corrective shape key (Pose Space Deformation / PSD) dipakai ketika LBS/DQS secara geometris tidak dapat mempertahankan volume di sudut ekstrem (&gt; 90 derajat).</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Siku ditekuk 135 derajat. Setelah dicoba 3 kombinasi weight painting dan 2 twist bone, sisi dalam siku masih saling menembus sebesar 1,2 cm. Solusinya adalah menambah satu corrective shape key 'Elbow_Bend_135_L' yang menggeser vertex dalam siku sedikit ke samping dan ke luar untuk mengembalikan siluet. Latihan: tentukan apakah masalah berikut diperbaiki dengan weight painting, twist bone, atau corrective shape key: (a) sepatu ikut ditarik tangan, (b) pergelangan tangan melintir seperti permen, (c) lipatan ketiak pipih di sudut 110 derajat.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada Kapan Membutuhkan Corrective Shape Key (vs Memperbaiki Bobot); lanjut ke Matematika Delta Vector dan Transformasi Pose Space ke Rest Space. Di luar: blendshape wajah (Buku 08), fisika (Buku 09), shader (Buku 11).</p>
<h4>Keterkaitan</h4>
<p>Bekerja sebagai lapisan penyempurnaan di atas skinning Bab 13–Bab 15. Sumber: Blender Foundation, Blender Official Manual — Modeling: Shape Keys &amp; Rigging Helper Bones.</p>
<h4>Kesalahan umum</h4>
<p>Langsung membuat puluhan shape key korektif untuk menutupi weight painting yang belum selesai sehingga setiap revisi bobot merusak koreksi.</p>
</details>
<details>
<summary><h3>B. Matematika Delta Vector dan Transformasi Pose Space ke Rest Space</h3></summary>
<p><strong>Catatan:</strong> Membahas cara menjelaskan mengapa delta shape key harus disimpan dalam ruang rest pose sebelum melewati tahap skinning.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menjelaskan mengapa delta shape key harus disimpan dalam ruang rest pose sebelum melewati tahap skinning.</p>
<h4>Poin bahasan</h4>
<p>Alat otomatis seperti 'Add Corrective Shape Key' di DCC menjalankan invers ini di balik layar.</p>
<h4>Definisi &amp; notasi</h4>
<p>Karena koreksi dipahat saat tulang berada di pose tertekuk, delta pahatan di ruang dunia harus dipetakan balik melalui invers matriks skinning (M_skin^-1) agar hasilnya tepat di rest pose.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Shape key menyimpan vektor selisih delta_v = v_koreksi - v_dasar untuk tiap vertex yang berubah.</li>
<li>Pada alur evaluasi standar, shape key dievaluasi SEBELUM matriks skinning armature.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Di rest pose, sebuah vertex siku berada di v_rest = (0, 0, 0). Saat siku ditekuk 90 derajat (rotasi Rz = 90), vertex perlu digeser ke atas sepanjang +Y dunia sebesar (0, 0,1, 0). Jika delta (0, 0,1, 0) langsung dimasukkan tanpa invers, Rz(90) akan memutar delta tersebut menjadi (-0,1, 0, 0) — salah arah! Dengan mengalikan invers Rz(-90), delta disimpan sebagai (0,1, 0, 0), yang setelah diputar Rz(90) mendarat tepat di (0, 0,1, 0). Latihan: hitung delta tersimpan jika koreksi dunia yang diinginkan adalah (0, 0, 0,2) pada rotasi tulang Rx(90).</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada Matematika Delta Vector dan Transformasi Pose Space ke Rest Space; lanjut ke Menghubungkan Corrective Shape Key ke Sudut Sendi Memakai Driver. Di luar: blendshape wajah (Buku 08), fisika (Buku 09), shader (Buku 11).</p>
<h4>Keterkaitan</h4>
<p>Menjelaskan urutan tumpukan modifier: Shape Keys -&gt; Armature Skinning. Sumber: Rick Parent (2012), Computer Animation: Algorithms and Techniques, edisi ke-3 (Elsevier / Morgan Kaufmann).</p>
<h4>Kesalahan umum</h4>
<p>Memahat koreksi langsung ke Basis Shape Key saat pose aktif sehingga rest pose seluruh karakter menjadi bengkok.</p>
</details>
<details>
<summary><h3>C. Menghubungkan Corrective Shape Key ke Sudut Sendi Memakai Driver</h3></summary>
<p><strong>Catatan:</strong> Membahas cara mengatur driver otomatis dengan pemetaan rentang sudut [min, max] menuju bobot shape key [0, 1].</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengatur driver otomatis dengan pemetaan rentang sudut [min, max] menuju bobot shape key [0, 1].</p>
<h4>Poin bahasan</h4>
<p>Untuk efek paling alami, ganti pemetaan linear dengan Smoothstep agar koreksi masuk dan keluar secara lembut.</p>
<h4>Definisi &amp; notasi</h4>
<p>Gunakan Rotational Difference (bukan kanal Euler mentah) agar pembacaan sudut sendi bebas dari masalah gimbal lock.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Pemetaan linear terbatas: weight = clamp((angle - start) / (end - start), 0, 1).</li>
<li>Semua pemicu otomatis diberi nama jelas (misalnya PSD_Knee_L_120) untuk memudahkan proses ekspor game.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Koreksi siku 'Elbow_Bend_120_L' harus mulai aktif pada sudut tekuk 30 derajat (weight = 0) dan mencapai puncak pada 120 derajat (weight = 1). Rentang = 120 - 30 = 90 derajat. Pada tekukan 75 derajat, u = (75 - 30) / 90 = 0,5 -&gt; linear weight = 0,5 (Smoothstep juga 0,5). Pada tekukan 52,5 derajat, u = 0,25 -&gt; linear = 0,25, sedangkan Smoothstep = 3(0,0625) - 2(0,015625) = 0,156. Latihan: hitung weight linear dan Smoothstep pada sudut 15 derajat, 97,5 derajat, dan 135 derajat.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada Menghubungkan Corrective Shape Key ke Sudut Sendi Memakai Driver; lanjut ke Helper Bones (Corrective Bones) sebagai Alternatif Ramah Game. Di luar: blendshape wajah (Buku 08), fisika (Buku 09), shader (Buku 11).</p>
<h4>Keterkaitan</h4>
<p>Menerapkan fungsi easing Bab 4 dan driver Bab 12 untuk otomasi deformasi. Sumber: Blender Foundation, Blender Official Manual — Modeling: Shape Keys &amp; Rigging Helper Bones.</p>
<h4>Kesalahan umum</h4>
<p>Mengaitkan shape key langsung ke sumbu Euler X tanpa clamping sehingga saat lengan diputar ke belakang, nilai shape key menjadi negatif.</p>
</details>
<details>
<summary><h3>D. Helper Bones (Corrective Bones) sebagai Alternatif Ramah Game</h3></summary>
<p><strong>Catatan:</strong> Membahas cara menggunakan tulang bantu (helper bone) untuk menjaga volume sendi tanpa memerlukan penyimpanan data vertex morph tambahan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menggunakan tulang bantu (helper bone) untuk menjaga volume sendi tanpa memerlukan penyimpanan data vertex morph tambahan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Contoh klasik: tulang pengangkat deltoid bahu, helper bokong/paha, dan tulang penjaga ketebalan siku.</li>
<li>Setiap helper bone tetap terhitung dalam batas jumlah tulang aktif GPU dan maksimal 4 pengaruh per vertex.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Helper bone (corrective bone): tulang bantu mekanis yang menerima sebagian rotasi sendi (mis. 50% twist) untuk memperbaiki volume tanpa shape key.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Helper bone adalah tulang deformasi kecil yang digerakkan oleh constraint/driver untuk mengangkat area otot atau menjaga lipatan siku/lutut.</li>
<li>Kelebihannya: tidak menambah memori morph target di berkas game dan bekerja lancar di seluruh renderer yang mendukung LBS.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Satu corrective shape key pada mesh 10.000 vertex dapat menyimpan delta posisi dan normal untuk 600 vertex terpengaruh (~14,4 KB per klip). Sebaliknya, 1 helper bone hanya menambah 1 matriks 4x4 (64 byte) pada rig dan dibake sebagai kanal rotasi/translasi ringan. Untuk game mobile dengan puluhan karakter, helper bone sering menghemat memori VRAM secara signifikan. Latihan: hitung perbandingan memori jika sebuah rig memiliki 12 corrective shape key vs 4 helper bone.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada Helper Bones (Corrective Bones) sebagai Alternatif Ramah Game; lanjut ke Ekspor Corrective Shape Key (Morph Target) ke glTF dan FBX. Di luar: blendshape wajah (Buku 08), fisika (Buku 09), shader (Buku 11).</p>
<h4>Keterkaitan</h4>
<p>Komplementer penting terhadap LBS+twist bone pada Bab 14 dan efisiensi memori Bab 17. Sumber: Blender Foundation, Blender Official Manual — Modeling: Shape Keys &amp; Rigging Helper Bones.</p>
<h4>Kesalahan umum</h4>
<p>Menambah belasan helper bone di satu area kecil sehingga satu vertex melebihi batas 4 pengaruh tulang GPU.</p>
</details>
<details>
<summary><h3>E. Ekspor Corrective Shape Key (Morph Target) ke glTF dan FBX</h3></summary>
<p><strong>Catatan:</strong> Membahas cara memverifikasi apakah driver shape key berhasil dibake menjadi kurva morph target yang terbaca di mesin game.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memverifikasi apakah driver shape key berhasil dibake menjadi kurva morph target yang terbaca di mesin game.</p>
<h4>Poin bahasan</h4>
<p>Hanya ekspor shape key yang benar-benar aktif dalam klip animasi terkait.</p>
<h4>Definisi &amp; notasi</h4>
<p>glTF 2.0 menyimpan shape key sebagai morph targets dengan kanal animasi 'weights'.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Ekspor ke FBX/glTF tidak mengekspor logika driver DCC; bobot shape key harus dibake per frame atau disambungkan ulang di anim graph engine tujuan.</li>
<li>Matikan ekspor normal morph target jika tidak dibutuhkan untuk memangkas ukuran file hingga hampir separuh.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Satu karakter memiliki 50.000 vertex, tetapi hanya 400 vertex yang bergerak pada corrective shape key bahu. Dalam format sparse accessor glTF 2.0, hanya ke-400 indeks delta yang disimpan (sekitar 400 * 16 byte = 6,4 KB), bukan seluruh 50.000 vertex (600 KB) — penghematan 98,9%! Latihan: jelaskan dua opsi integrasi koreksi bahu di mesin game: (1) baking kanal morph weight di file animasi vs (2) evaluasi ulang driver sudut di animation blueprint engine.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada Ekspor Corrective Shape Key (Morph Target) ke glTF dan FBX; lanjut ke Bab 17. Di luar: blendshape wajah (Buku 08), fisika (Buku 09), shader (Buku 11).</p>
<h4>Keterkaitan</h4>
<p>Menjadi jembatan langsung ke optimasi pipeline ekspor pada Bab 17. Sumber: Khronos Group, glTF 2.0 Specification (Animation &amp; Skins), https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html.</p>
<h4>Kesalahan umum</h4>
<p>Mengekspor file dengan driver shape key yang belum dibake lalu heran mengapa koreksi siku tidak pernah muncul di dalam engine game.</p>
</details>
</details>
<details>
<summary><h2>Bab 17: Pipeline Produksi Game, Film, Iklan, serta Ekspor glTF/FBX</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyatukan seluruh komponen animasi dan rig ke dalam alur pengiriman nyata untuk tiga target industri berbeda: game real-time, film/serial, dan iklan produk. Fokus teknisnya adalah baking NLA/constraint, konfigurasi glTF 2.0 dan FBX, serta verifikasi impor ulang.</p>
<details>
<summary><h3>A. Baking Animasi: Membekukan Constraints, IK, dan Driver</h3></summary>
<p><strong>Catatan:</strong> Membahas cara menjalankan baking animasi agar seluruh logika rig kompleks berubah menjadi keyframe TRS sederhana pada tulang deformasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menjalankan baking animasi agar seluruh logika rig kompleks berubah menjadi keyframe TRS sederhana pada tulang deformasi.</p>
<h4>Poin bahasan</h4>
<p>Setelah baking selesai, salin berkas kerja asli terlebih dahulu lalu nonaktifkan/hapus constraint pada versi ekspor (atau ekspor 'Deform Bones Only').</p>
<h4>Definisi &amp; notasi</h4>
<p>Baking (visual keying): proses mengevaluasi dan merekam transformasi lokal/dunia akhir setiap tulang deformasi (DEF) per frame menjadi keyframe statis, sehingga animasi bebas dari ketergantungan constraint, IK, atau driver spesifik DCC.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Engine game dan format pertukaran (glTF/FBX) tidak menjalankan constraint IK, Damped Track, Child Of, atau driver spesifik DCC.</li>
<li>Proses baking mengevaluasi hasil akhir pose pada setiap frame dan menuliskan keyframe lokasi/rotasi/skala langsung ke tulang DEF.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Klip aksi berdurasi 2 detik pada 30 FPS memiliki 60 interval (frame 1–61) dan 40 tulang DEF. Baking menulis 61 * 40 = 2.440 sampel matriks lokal. Jika opsi 'Clear Constraints' dicentang pada file produksi asli alih-alih salinan ekspor, animator kehilangan kontrol IK untuk revisi berikutnya. Latihan: tuliskan 4 langkah aman baking non-destruktif menggunakan NLA Action atau file duplikat ekspor.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada Baking Animasi: Membekukan Constraints, IK, dan Driver; lanjut ke Ekspor glTF 2.0: Struktur Skin, Sampler, dan Kuantisasi. Di luar: render (Buku 11), retargeting (Buku 10), fisika (Buku 09).</p>
<h4>Keterkaitan</h4>
<p>Menutup ketergantungan pada solver IK (Bab 11) dan constraint/driver (Bab 12). Sumber: Blender Foundation, Blender Official Manual — Animation &amp; Rigging: Bake Action.</p>
<h4>Kesalahan umum</h4>
<p>Lupa mencentang opsi Visual Keying saat baking sehingga yang tersimpan adalah kanal lokal kosong bernilai nol, bukan hasil evaluasi IK.</p>
</details>
<details>
<summary><h3>B. Ekspor glTF 2.0: Struktur Skin, Sampler, dan Kuantisasi</h3></summary>
<p><strong>Catatan:</strong> Membahas cara mengonfigurasi ekspor glTF 2.0 yang valid dengan sampler tepat (STEP, LINEAR, CUBICSPLINE) dan jumlah node minimal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengonfigurasi ekspor glTF 2.0 yang valid dengan sampler tepat (STEP, LINEAR, CUBICSPLINE) dan jumlah node minimal.</p>
<h4>Poin bahasan</h4>
<p>Format .glb mengemas JSON, buffer biner, dan tekstur ke satu berkas ringkas siap muat web/mobile.</p>
<h4>Definisi &amp; notasi</h4>
<p>Sampler animasi glTF 2.0: pasangan array timestamp masukan (input) dan nilai kanal keluaran (output) yang dipadukan dengan mode interpolasi (LINEAR, STEP, atau CUBICSPLINE), serta skin berupa daftar node joint dan inverseBindMatrices.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>glTF 2.0 memakai sumbu +Y atas, satuan meter, dan mendukung animasi kanal translation (vec3), rotation (vec4 quaternion), scale (vec3), dan weights (morph).</li>
<li>Aktifkan opsi pembatasan bobot maksimal 4 per vertex serta ekspor hanya tulang deformasi.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Pada ekspor klip 3 detik (30 FPS = 91 frame) dengan 30 tulang DEF dan sampler LINEAR: kanal rotasi quaternion membutuhkan 91 * 30 * 16 byte = 43.680 byte. Karena skala selalu (1, 1, 1) dan tulang anak bertipe Connected tidak bergeser, membuang kanal scale dan translation statis memangkas data dari ~109 KB menjadi ~44 KB (hemat 59,6%). Latihan: tentukan mode sampler glTF paling hemat untuk pintu gerbang yang diam selama 4 detik lalu terbuka mulus selama 1 detik.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada Ekspor glTF 2.0: Struktur Skin, Sampler, dan Kuantisasi; lanjut ke Ekspor FBX: Konvensi Sumbu, Skala, dan Leaf Bones. Di luar: render (Buku 11), retargeting (Buku 10), fisika (Buku 09).</p>
<h4>Keterkaitan</h4>
<p>Realisasi langsung struktur data Bab 3, interpolasi Hermite Bab 4, dan skinning Bab 13. Sumber: Khronos Group, glTF 2.0 Specification (Animation &amp; Skins), https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html.</p>
<h4>Kesalahan umum</h4>
<p>Mengekspor ratusan klip animasi dengan seluruh channel skala dan translasi tetap dihidupkan meski tidak pernah berubah sepanjang klip.</p>
</details>
<details>
<summary><h3>C. Ekspor FBX: Konvensi Sumbu, Skala, dan Leaf Bones</h3></summary>
<p><strong>Catatan:</strong> Membahas cara mengatur parameter ekspor FBX agar tidak muncul tulang ekstra (leaf bones), lompatan skala 100x, atau rotasi miring 90 derajat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengatur parameter ekspor FBX agar tidak muncul tulang ekstra (leaf bones), lompatan skala 100x, atau rotasi miring 90 derajat.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Matikan opsi 'Add Leaf Bones' karena menambahkan tulang ujung kosong yang hanya memboroskan jumlah bone aktif di game.</li>
<li>Periksa pengaturan sumbu (misalnya Forward -Z, Up +Y) dan Apply Scalings (FBX All / All Local) agar karakter tidak muncul berukuran 100x lipat atau tertidur miring.</li>
<li>Atur Simplify factor kecil (misalnya 0,0) jika ingin menjaga presisi kontak kaki yang ketat, atau 0,5–1,0 untuk memangkas keyframe redundan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Leaf bones dan konvensi sumbu FBX: tulang ujung tambahan (leaf bone) yang disisipkan eksportir untuk menandai panjang tulang terakhir, serta pemetaan vektor sumbu depan/atas (mis. +Y up vs +Z up) dan faktor skala satuan saat bertukar aset lintas-DCC.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur ekspor FBX: (1) bake semua constraint ke keyframe lokal, (2) atur skala 1,0 &amp; sumbu depan/atas target engine, (3) matikan Add Leaf Bones bila tidak diperlukan, (4) verifikasi ulang file hasil impor.</p>
<h4>Contoh &amp; latihan</h4>
<p>Karakter dengan 25 tulang memiliki 5 cabang ujung (kepala, 2 tangan, 2 kaki). Jika 'Add Leaf Bones' dibiarkan aktif, eksportir menambah 5 tulang ujung ekstra menjadi 30 tulang (+20% node kosong). Pada skala satuan, jika DCC mengirim 1 m sebagai 100 cm tanpa Apply Scalings tepat, tinggi karakter 1,8 m terbaca 180 m di scene tujuan. Latihan: sebutkan 3 parameter FBX paling kritis yang wajib dicek saat pertama kali memindahkan rig baru ke engine game.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada Ekspor FBX: Konvensi Sumbu, Skala, dan Leaf Bones; lanjut ke Perbedaan Kebutuhan Pipeline: Game vs Film vs Iklan. Di luar: render (Buku 11), retargeting (Buku 10), fisika (Buku 09).</p>
<h4>Keterkaitan</h4>
<p>Alternatif standar terhadap glTF 2.0 bagi pipeline Unreal Engine, Unity, dan studio film. Sumber: Blender Foundation, Blender Official Manual — Files: Import/Export FBX Add-on.</p>
<h4>Kesalahan umum</h4>
<p>Meninggalkan opsi 'Add Leaf Bones' menyala sehingga struktur nama dan indeks tulang berubah dibandingkan file master.</p>
</details>
<details>
<summary><h3>D. Perbedaan Kebutuhan Pipeline: Game vs Film vs Iklan</h3></summary>
<p><strong>Catatan:</strong> Membahas cara menyesuaikan anggaran jumlah tulang, FPS, kompresi kurva, dan strategi deformasi sesuai target media akhir.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menyesuaikan anggaran jumlah tulang, FPS, kompresi kurva, dan strategi deformasi sesuai target media akhir.</p>
<h4>Poin bahasan</h4>
<p>Menyalin pengaturan game ke film membuat deformasi tampak kasar; menyalin pengaturan film ke game menghancurkan performa GPU.</p>
<h4>Definisi &amp; notasi</h4>
<p>Profil pipeline produksi: spesifikasi target teknis (laju frame, anggaran jumlah tulang, metode skinning, serta format ekspor) yang membedakan kebutuhan game real-time, film/serial offline, dan iklan produk presisi tinggi.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Game real-time menuntut frame-rate stabil (30/60/120 FPS), batas tulang ketat (sering 30–120 tulang), LBS/twist bone, siklus loop bersih, dan ukuran file terkompresi.</li>
<li>Iklan produk menuntut presisi gerak kamera dan produk (25/30 FPS, timing tajam untuk durasi 15–30 detik, bebas drift pada kontak permukaan).</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Perbandingan target tiga proyek: (1) Game Mobile: 28 tulang DEF, LBS, 30 FPS baked, &lt; 50 KB/klip. (2) Iklan Botol Mekanis: 12 tulang, 30 FPS spline halus C2, skala rig bersih tanpa kompresi. (3) Film Pendek: 140 tulang, DQS + corrective shape key, 24 FPS, rig kontrol penuh dengan caching geometri. Latihan: tentukan batas jumlah tulang, FPS, metode skinning, dan format ekspor untuk sebuah proyek game VR kooperatif.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada Perbedaan Kebutuhan Pipeline: Game vs Film vs Iklan; lanjut ke Verifikasi Round-Trip (Re-Import Test) dan Deteksi Error. Di luar: render (Buku 11), retargeting (Buku 10), fisika (Buku 09).</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan kembali batas cakupan di Bab 1 ke keputusan teknis produksi nyata. Sumber: Rick Parent (2012), Computer Animation: Algorithms and Techniques, edisi ke-3 (Elsevier / Morgan Kaufmann).</p>
<h4>Kesalahan umum</h4>
<p>Menerapkan arsitektur rig 200 tulang dari proyek film ke puluhan karakter latar belakang (NPC) di dalam game real-time.</p>
</details>
<details>
<summary><h3>E. Verifikasi Round-Trip (Re-Import Test) dan Deteksi Error</h3></summary>
<p><strong>Catatan:</strong> Membahas cara memvalidasi berkas ekspor dengan mengimpornya kembali ke scene kosong sebelum dikirim ke tim pemrogram atau klien.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memvalidasi berkas ekspor dengan mengimpornya kembali ke scene kosong sebelum dikirim ke tim pemrogram atau klien.</p>
<h4>Poin bahasan</h4>
<p>Catat checksum, FPS, jumlah tulang, dan daftar klip dalam lembar serah terima aset (asset manifest).</p>
<h4>Definisi &amp; notasi</h4>
<p>Verifikasi round-trip (re-import test): pengujian impor ulang berkas hasil ekspor (glTF/FBX) ke proyek kosong untuk memastikan lima parameter—skala/sumbu, jumlah tulang DEF, panjang frame/FPS, kontak lantai bebas selip, dan integritas bobot vertex—identik dengan adegan sumber.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Re-import test selalu dilakukan di berkas kosong baru agar referensi material, constraint, atau cache lama tidak menutupi error.</li>
<li>Validasi struktur glTF dapat diotomatisasi dengan Khronos glTF Validator untuk mendeteksi bobot tak ternormalisasi atau NaN.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Berkas karakter_run.glb gagal uji re-import: tinggi karakter tepat 1,75 m (lulus), jumlah tulang 32 (lulus), namun durasi klip 1,0 detik padahal master berdurasi 0,8 detik karena pengaturan FPS ekspor tidak cocok (24 vs 30 FPS -&gt; 24/30 = 0,8). Setelah FPS ekspor diselaraskan ke 30 FPS, durasi kembali tepat 0,8 detik. Latihan: susun lembar uji re-import 6 baris untuk berkas ekspor iklan produk.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada Verifikasi Round-Trip (Re-Import Test) dan Deteksi Error; lanjut ke Bab 18. Di luar: render (Buku 11), retargeting (Buku 10), fisika (Buku 09).</p>
<h4>Keterkaitan</h4>
<p>Menjadi gerbang kualitas praktis menuju audit menyeluruh pada Bab 18. Sumber: Khronos Group, glTF 2.0 Specification (Animation &amp; Skins), https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html.</p>
<h4>Kesalahan umum</h4>
<p>Langsung menyerahkan file ekspor ke programmer atau klien tanpa pernah membukanya kembali di scene kosong atau validator.</p>
</details>
</details>
<details>
<summary><h2>Bab 18: Optimasi Rig, Audit Kualitas, dan Studi Kasus End-to-End</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum seluruh perjalanan buku melalui teknik optimasi evaluasi rig, rubrik audit teknis-artistik, katalog kesalahan produksi paling mahal, serta satu studi kasus end-to-end rig lengan mekanis industri dari konsep hingga berkas glTF siap pakai.</p>
<details>
<summary><h3>A. Optimasi Evaluasi Rig dan Anggaran Performa Viewport/Game</h3></summary>
<p><strong>Catatan:</strong> Membahas cara meningkatkan FPS viewport DCC dan waktu CPU/GPU runtime dengan memangkas node, modifier, serta ekspresi berlebih.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu meningkatkan FPS viewport DCC dan waktu CPU/GPU runtime dengan memangkas node, modifier, serta ekspresi berlebih.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pada runtime game, kurangi jumlah tulang aktif pada LOD (Level of Detail) jauh dengan membuang jari/twist bone yang tidak terlihat.</li>
<li>Pengurangan pengaruh bobot (maks 2–4 tulang per vertex) mempercepat bandwidth memori shader GPU secara terukur.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Anggaran performa rig: jumlah maksimum bone deformasi, total constraints, driver, dan ekspresi evaluasi per frame pada target platform.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Dalam DCC, matikan modifier berat (Subdivision Surface, Boolean) atau gunakan proxy low-poly selama proses animasi agar playback mencapai FPS target.</li>
<li>Di sisi rig, hindari rantai constraint berlapis panjang atau driver Python kompleks yang dijalankan di setiap evaluasi frame.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah karakter utama memiliki 65 tulang (LOD0 untuk close-up). Untuk jarak 15 m (LOD1), 30 tulang jari dan 8 twist bone dilebur ke tulang telapak/lengan menjadi 27 tulang (hemat 58,5% evaluasi matriks tulang). Untuk kerumunan 40 NPC di kejauhan, penghematan total mencapai 40 * 38 = 1.520 evaluasi matriks per frame! Latihan: hitung persentase penghematan operasi vertex shader jika satu mesh beralih dari 4 tulang/vertex menjadi 2 tulang/vertex.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada Optimasi Evaluasi Rig dan Anggaran Performa Viewport/Game; lanjut ke Rubrik Audit Kualitas Animasi (Timing, Arcs, Kontinuitas, Kontak). Di luar: render (Buku 11), retargeting (Buku 10), fisika (Buku 09).</p>
<h4>Keterkaitan</h4>
<p>Menyempurnakan optimasi kurva (Bab 5) dan strategi memori ekspor (Bab 17). Sumber: Rick Parent (2012), Computer Animation: Algorithms and Techniques, edisi ke-3 (Elsevier / Morgan Kaufmann).</p>
<h4>Kesalahan umum</h4>
<p>Menganimasikan dengan modifier Subdivision level 3 aktif lalu menurunkan kualitas animasi karena playback tersendat di 7 FPS.</p>
</details>
<details>
<summary><h3>B. Rubrik Audit Kualitas Animasi (Timing, Arcs, Kontinuitas, Kontak)</h3></summary>
<p><strong>Catatan:</strong> Membahas cara menilai kualitas klip animasi secara objektif menggunakan rubrik terukur sebelum dikirim ke tahap review akhir.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menilai kualitas klip animasi secara objektif menggunakan rubrik terukur sebelum dikirim ke tahap review akhir.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Periksa timing &amp; spacing: apakah berat dan ritme terbaca jelas tanpa jeda mati tak disengaja?</li>
<li>Periksa arcs: apakah lintasan ujung lengan/prop membentuk busur halus tanpa patahan segitiga?</li>
<li>Periksa kontinuitas C0/C1 di Graph Editor: tidak ada teleportasi posisi atau patahan kecepatan (pop) yang tak direncanakan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pengujian stres rig (ROM): rentang gerak ekstrem (Range of Motion) yang mengetes semua sendi pada sudut maksimum fisiologis dalam 1 klip uji.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Periksa kontak dan loop: kaki/tangan tidak menembus lantai (ground penetration) dan batas siklus tidak menghasilkan frame ganda.</p>
<h4>Contoh &amp; latihan</h4>
<p>Audit klip ayunan lengan robot 60 frame (30 FPS) mencatat: (1) timing &amp; spacing = lulus, (2) arcs = ditemukan pemendekan 18% di frame 30 akibat IK linear (perlu 1 breakdown), (3) kontinuitas C1 = ditemukan lonjakan kecepatan di frame 45 akibat handle Free tak sengaja (perlu diubah ke Aligned), (4) loop = frame 1 dan 61 identik, diekspor rentang 1–60 (lulus). Latihan: gunakan rubrik 4 poin ini untuk mengaudit satu klip pintu otomatis berdurasi 2 detik.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada Rubrik Audit Kualitas Animasi (Timing, Arcs, Kontinuitas, Kontak); lanjut ke Rubrik Audit Kualitas Rigging (Hirarki, Roll, Switch, Skinning). Di luar: render (Buku 11), retargeting (Buku 10), fisika (Buku 09).</p>
<h4>Keterkaitan</h4>
<p>Menyatukan seluruh materi Bab 3–Bab 7 menjadi daftar periksa mutu yang dapat diulang. Sumber: Richard Williams (2001; rev. 2009), The Animator's Survival Kit (Faber and Faber).</p>
<h4>Kesalahan umum</h4>
<p>Mengandalkan perasaan subjektif saat meninjau animasi tanpa mengecek kurva kecepatan dan titik kontak frame demi frame.</p>
</details>
<details>
<summary><h3>C. Rubrik Audit Kualitas Rigging (Hirarki, Roll, Switch, Skinning)</h3></summary>
<p><strong>Catatan:</strong> Membahas cara menjalankan inspeksi teknis rig secara sistematis untuk mendeteksi cacat tersembunyi sebelum diserahkan ke animator.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menjalankan inspeksi teknis rig secara sistematis untuk mendeteksi cacat tersembunyi sebelum diserahkan ke animator.</p>
<h4>Poin bahasan</h4>
<p>Cek Konsol &amp; Dependency Cycle: nol peringatan siklus ketergantungan saat scrubbing maju-mundur.</p>
<h4>Definisi &amp; notasi</h4>
<p>Cek ROM (Range of Motion) &amp; Deformasi: semua sendi menekuk pada sumbu benar tanpa candy-wrapper, flipping pole vector, atau stray weight.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Cek Zero-Out: reset semua kontroler mengembalikan rig ke rest pose sempurna dengan skala (1, 1, 1).</li>
<li>Cek Ekspor: hanya tulang DEF terikat bobot, total bobot vertex tepat 1,0, dan maksimal 4 pengaruh per vertex.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Audit pra-rilis rig menemukan 2 kegagalan kritis dari 10 item: (1) 1 dependency cycle antara IK pole dan parent kepala, (2) 14 vertex dada memiliki total bobot 0,92 (&lt; 1,0). Keduanya diperbaiki sebelum diserahkan kepada tim 5 animator, mencegah pemborosan waktu perbaikan di seluruh 30 klip animasi produksi. Latihan: buat tabel audit 8 butir dengan kolom Status dan Tindakan Perbaikan untuk rig kaki dua sendi.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada Rubrik Audit Kualitas Rigging (Hirarki, Roll, Switch, Skinning); lanjut ke Katalog Bug Mahal di Animasi 3D dan Protokol Troubleshooting. Di luar: render (Buku 11), retargeting (Buku 10), fisika (Buku 09).</p>
<h4>Keterkaitan</h4>
<p>Menutup seluruh rangkaian arsitektur rigging Bab 8–Bab 16. Sumber: Blender Foundation, Blender Official Manual — Animation &amp; Rigging: Armatures &amp; Quality Checks.</p>
<h4>Kesalahan umum</h4>
<p>Merilis rig ke banyak animator sebelum menyelesaikan uji stres ROM penuh dan uji re-import ekspor.</p>
</details>
<details>
<summary><h3>D. Katalog Bug Mahal di Animasi 3D dan Protokol Troubleshooting</h3></summary>
<p><strong>Catatan:</strong> Membahas cara mendiagnosis gejala visual aneh secara cepat langsung menuju akar masalah matematisnya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mendiagnosis gejala visual aneh secara cepat langsung menuju akar masalah matematisnya.</p>
<h4>Poin bahasan</h4>
<p>Empat gejala bug rig paling umum: flipped knee/elbow saat IK ekstrem, mesh meledak akibat skala tak diterapkan, dependency cycle lambat, dan kaki melayang saat impor engine.</p>
<h4>Definisi &amp; notasi</h4>
<p>Matriks triase bug rig mengelompokkan akar masalah ke empat domain: solver/orientasi tulang, transformasi/skala objek, grafik evaluasi dependensi, dan konvensi ekspor.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur diagnosis 4 langkah: (1) reproduksi gejala pada pose netral dan ekstrem, (2) cek console untuk peringatan dependency cycle, (3) verifikasi skala (1,1,1) dan bone roll, (4) isolasi constraint penyebab satu per satu.</p>
<h4>Contoh &amp; latihan</h4>
<p>Tim game melaporkan bahwa saat karakter menunduk, bahu kiri mendadak berputar liar ke belakang hanya di frame 18–21. Analisis langkah demi langkah: (1) cek konsol -&gt; nol dependency cycle, (2) cek F-Curve bahu -&gt; sudut Y melewati +89 derajat dengan urutan Euler XYZ -&gt; gimbal lock! (3) Solusi: ubah ke Quaternion atau ganti urutan rotasi dan bake ulang. Latihan: petakan 3 gejala baru (mesh mengembang 2x, jeda 1 frame di loop, siku pipih) ke bab akar masalahnya.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada Katalog Bug Mahal di Animasi 3D dan Protokol Troubleshooting; lanjut ke Studi Kasus End-to-End: Rig Lengan Mekanis Industri ke glTF 2.0. Di luar: render (Buku 11), retargeting (Buku 10), fisika (Buku 09).</p>
<h4>Keterkaitan</h4>
<p>Rujukan pemecahan masalah cepat lintas-bab (Bab 1 sampai Bab 17). Sumber: Rick Parent (2012), Computer Animation: Algorithms and Techniques, edisi ke-3 (Elsevier / Morgan Kaufmann).</p>
<h4>Kesalahan umum</h4>
<p>Menebak-nebak perbaikan dengan menghapus keyframe atau mengubah mesh tanpa mengisolasi apakah bug berasal dari kurva, rig, skinning, atau eksportir.</p>
</details>
<details>
<summary><h3>E. Studi Kasus End-to-End: Rig Lengan Mekanis Industri ke glTF 2.0</h3></summary>
<p><strong>Catatan:</strong> Membahas cara mengintegrasikan seluruh konsep Buku 07 dalam satu proyek utuh dari spesifikasi awal hingga berkas .glb tervalidasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengintegrasikan seluruh konsep Buku 07 dalam satu proyek utuh dari spesifikasi awal hingga berkas .glb tervalidasi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Tahap 1 — Spesifikasi aset: tetapkan skala 1 m, 24/30 FPS, anggaran tulang ≤ 40, dan target ekspor glTF 2.0.</li>
<li>Tahap 2 — Rigging &amp; skinning: bangun hierarki DEF/MCH/CTL, pole vector siku, driver corrective, dan normalisasi bobot Σ w_i = 1.</li>
<li>Tahap 3 — Keyframe &amp; polish: susun blocking 4 pose, spline Bezier C1, kurva Quaternion bebas gimbal lock, dan bake constraint.</li>
<li>Tahap 4 — Ekspor &amp; verifikasi: ekspor glTF 2.0, validasi tidak ada galat skala/bobot, dan uji pemutaran ulang di viewer/engine.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Kriteria lulus studi kasus: evaluasi end-to-end mencakup kebenaran hierarki, bebas foot sliding, Σ w_i = 1, galat ekspor glTF nol, dan FPS target.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Alur verifikasi berurutan: jalankan Tahap 1 → Tahap 2 → Tahap 3 → Tahap 4; catat hasil metrik (jumlah tulang, ukuran byte file, jumlah pengaruh bobot maks, dan deviasi pose hasil impor) di lembar QA akhir.</p>
<h4>Contoh &amp; latihan</h4>
<p>Proyek lengan robot memiliki L1 = 0,6 m dan L2 = 0,5 m (jangkauan maksimum 1,1 m). Klip 4 detik (frame 1–121, 30 FPS): f1–15 diam/antisipasi, f16–45 turun meraih balok di (0,7, 0,0, 0,2) berjarak d = 0,728 m (valid &lt;= 1,1 m), f46–60 capit menutup (driver 0 -&gt; 1), f61–95 angkat busur halus ke (0,5, 0,4, 0,6), f96–120 lepas &amp; kembali. Setelah baking dan penghapusan kanal scale statis, berkas .glb hanya berisi 5 tulang DEF dan 120 sampel per tulang (~24 KB). Latihan: rancang variasi studi kasus ini untuk lengan kamera iklan dengan tambahan target Damped Track.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada Studi Kasus End-to-End: Rig Lengan Mekanis Industri ke glTF 2.0; lanjut ke serah terima produksi. Di luar: render (Buku 11), retargeting (Buku 10), fisika (Buku 09).</p>
<h4>Keterkaitan</h4>
<p>Puncak integrasi Buku 07 sekaligus jembatan siap pakai menuju animasi karakter penuh (Buku 08). Sumber: Khronos Group, glTF 2.0 Specification (Animation &amp; Skins), https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html.</p>
<h4>Kesalahan umum</h4>
<p>Melewatkan salah satu gerbang verifikasi (apply scale, batas jangkauan IK, baking Visual Keying, atau re-import test) saat menuju pengiriman akhir.</p>
</details>
</details>


