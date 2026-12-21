<h1>Simulasi: Cloth, Hair, dan Rigid Body</h1>
<h2>Daftar Bab Buku 09</h2>
<p><strong>Batas Cakupan:</strong> Simulasi fisika animasi 3D (sistem massa-pegas, PBD/XPBD, cloth, hair/fur dynamics, rigid body, destruksi Voronoi, soft body, sistem partikel, pengantar fluida SPH, kopling multi-fisika, serta caching Alembic/OpenVDB/USD untuk film, game, dan iklan). Prasyarat: rigging/skinning dasar (Buku 07) dan animasi karakter/wajah (Buku 08). Di luar cakupan: mocap/retargeting (Buku 10) dan lighting/rendering (Buku 11).</p>
<details>
<summary><h2>Bab 1: Peta Cakupan dan Arsitektur Simulasi 3D</h2></summary>
<p><strong>Catatan:</strong> Menetapkan batas cakupan Buku 09 terhadap Buku 07–08 dan 10–11, spektrum kebutuhan film/game/iklan, serta tata kelola pipeline simulasi.</p>
<details>
<summary><h3>A. Posisi Buku 09 dalam Alur Produksi Animasi 3D</h3></summary>
<p><strong>Catatan:</strong> Pemetaan batas antara simulasi fisika dengan rigging dasar, animasi karakter, mocap, dan rendering.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memetakan batas kerja simulasi cloth, hair, rigid/soft body, partikel, dan pengantar fluida SPH agar terpisah tegas dari disiplin lain.</p>
<h4>Poin bahasan</h4><ul><li>Simulasi fisika menerima geometri animasi dari rigging (Buku 07) serta karakter/akting (Buku 08), lalu memasok cache siap render (Buku 11).</li><li>Perubahan pada mesh dasar atau FPS mengharuskan simulasi di-rebake agar tidak terjadi desinkronisasi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Urutan pipeline: Rigging (Buku 07) → Animasi/Mocap (Buku 08/10) → Simulasi (Buku 09) → Lighting/Rendering (Buku 11).</p>
<h4>Rumus &amp; prosedur</h4><p>Tentukan jenis keluaran per departemen: mesh animasi (<code>.abc</code>/<code>.usd</code>) ke departemen CFX, lalu cache final kembali ke lookdev/lighting.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Klip berdurasi <code>10 s</code> pada <code>24 FPS</code> memerlukan <code>240 frame</code> simulasi aktif ditambah <code>24 frame</code> pre-roll sehingga total evaluasi solver adalah <code>264 frame</code>. Latihan: Hitung total frame evaluasi untuk shot <code>15 s</code> pada <code>30 FPS</code> dengan pre-roll <code>1,5 s</code>.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada pemetaan posisi buku 09 dalam alur produksi animasi 3d terhadap Buku 07–08 dan 10–11; perhitungan anggaran waktu real-time vs offline dibahas pada Bab 1B.</p>
<h4>Keterkaitan</h4><p>Meneruskan aset siap animasi dari Buku 07 (rigging/skinning) dan Buku 08 (animasi karakter) menuju Bab 1B (Spektrum Real-Time Game vs Simulasi Offline Film). Sumber: Erleben et al. (2005), Physics-Based Animation.</p>
<h4>Kesalahan umum</h4><p>Jangan membongkar skinning karakter (Buku 07) atau pengaturan shader/ray tracing (Buku 11) pada tahap CFX.</p>
</details>
<details>
<summary><h3>B. Spektrum Real-Time Game vs Simulasi Offline Film</h3></summary>
<p><strong>Catatan:</strong> Perbandingan anggaran waktu komputasi per frame antara game interaktif dan produksi film/iklan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membandingkan target latensi, akurasi numerik, dan anggaran memori antara simulasi game (60 FPS) dan film offline (24 FPS).</p>
<h4>Poin bahasan</h4><ul><li>Game membatasi anggaran fisika sekitar 1–4 ms per frame pada CPU/GPU sehingga mengandalkan PBD/XPBD atau proxy ringan.</li><li>Film dan iklan memprioritaskan kualitas lipatan dan kolisi presisi meskipun satu frame memerlukan detik hingga menit.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Anggaran waktu per frame: <code>T_frame = 1000 / FPS</code> (ms). Pada 60 FPS, <code>T_frame ≈ 16,67 ms</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Pilih solver berdasarkan rasio anggaran fisika terhadap <code>T_frame</code> (mis. 15% untuk fisika pada game = <code>2,5 ms</code>).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Jika satu frame film berdurasi <code>12 s</code> untuk simulasi kain <code>50.000</code> segitiga pada <code>240 frame</code>, total waktu bake adalah <code>2.880 s = 48 menit</code>. Latihan: Hitung waktu bake total untuk <code>180 frame</code> dengan rata-rata <code>8,5 s/frame</code>.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada spektrum real-time game vs simulasi offline film; rincian posisi buku 09 dalam alur produksi animasi 3d telah ditutup pada Bab 1A, sedangkan kelanjutan menuju sistem satuan, skala dunia, dan gravitasi dibahas pada Bab 1C.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 1A (Posisi Buku 09 dalam Alur Produksi Animasi 3D) dan menjadi landasan langsung bagi Bab 1C (Sistem Satuan, Skala Dunia, dan Gravitasi). Sumber: Macklin et al. (2016), XPBD; Unreal Engine Chaos Physics Documentation.</p>
<h4>Kesalahan umum</h4><p>Hindari memakai parameter offline beriterasi tinggi langsung di engine game tanpa reduksi mesh kolisi.</p>
</details>
<details>
<summary><h3>C. Sistem Satuan, Skala Dunia, dan Gravitasi</h3></summary>
<p><strong>Catatan:</strong> Standarisasi skala meter, kilogram, dan detik (SI) agar konstanta fisika bekerja konsisten.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyeragamkan satuan panjang, massa, dan waktu antar aplikasi DCC dan game engine agar respons simulasi realistis.</p>
<h4>Poin bahasan</h4><ul><li>Perbedaan skala 10× atau 100× (cm vs m) mengubah kelengkungan kain, kecepatan jatuh, dan kekakuan pegas secara drastis.</li><li>Gravitasi standar bumi ditetapkan <code>g = 9,81 m/s²</code> ke arah sumbu vertikal negatif.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Jarak jatuh bebas: <code>y = 0,5 × g × t²</code> (m). Pada skala <code>1 unit = 1 cm</code>, nilai gravitasi numerik menjadi <code>981 unit/s²</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Selalu terapkan transformasi skala (<code>scale = 1,1,1</code>) pada collider dan mesh simulasi sebelum memulai solve.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah batu yang jatuh bebas selama <code>t = 1,2 s</code> menempuh <code>0,5 × 9,81 × 1,44 = 7,0632 m</code>. Latihan: Hitung jarak jatuh bebas pada <code>t = 0,8 s</code> dengan <code>g = 9,81 m/s²</code>.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada sistem satuan, skala dunia, dan gravitasi; rincian spektrum real-time game vs simulasi offline film telah ditutup pada Bab 1B, sedangkan kelanjutan menuju konvensi timestep, substep, dan pre-roll dibahas pada Bab 1D.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 1B (Spektrum Real-Time Game vs Simulasi Offline Film) dan menjadi landasan langsung bagi Bab 1D (Konvensi Timestep, Substep, dan Pre-Roll). Sumber: Erleben et al. (2005), Physics-Based Animation; Blender Manual (Physics Units).</p>
<h4>Kesalahan umum</h4><p>Jangan mengubah nilai gravitasi menjadi <code>-30</code> untuk menutupi kesalahan skala karakter 3× terlalu besar.</p>
</details>
<details>
<summary><h3>D. Konvensi Timestep, Substep, dan Pre-Roll</h3></summary>
<p><strong>Catatan:</strong> Pengaturan langkah waktu integrasi, pembagian substep, dan fase pemanasan posisi awal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung ukuran timestep dan jumlah substep optimal untuk mencegah penetrasi serta ledakan numerik.</p>
<h4>Poin bahasan</h4><ul><li>Timestep per frame <code>Δt_frame = 1 / FPS</code> sering terlalu besar bagi gerak cepat sehingga perlu dipecah menjadi <code>N</code> substep.</li><li>Pre-roll menenangkan posisi kain/rambut dari <em>T-pose</em> ke pose awal shot sebelum frame perekaman dimulai.</li></ul>
<h4>Definisi &amp; notasi</h4><p><code>Δt_sub = 1 / (FPS × N_substep)</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Tetapkan <code>N_substep = 4–10</code> untuk kain bergerak cepat; tambah <code>pre-roll = 15–30 frame</code> transisi halus dari pose referensi.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada <code>24 FPS</code> dengan <code>8 substep</code>, <code>Δt_sub = 1 / 192 ≈ 0,005208 s</code> (<code>5,21 ms</code>). Latihan: Hitung <code>Δt_sub</code> pada <code>30 FPS</code> dengan <code>6 substep</code>.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada konvensi timestep, substep, dan pre-roll; rincian sistem satuan, skala dunia, dan gravitasi telah ditutup pada Bab 1C, sedangkan kelanjutan menuju tata kelola versi cache dan reprodusibilitas dibahas pada Bab 1E.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 1C (Sistem Satuan, Skala Dunia, dan Gravitasi) dan menjadi landasan langsung bagi Bab 1E (Tata Kelola Versi Cache dan Reprodusibilitas). Sumber: Bridson (2015), Fluid Simulation for Computer Graphics, ed. 2.</p>
<h4>Kesalahan umum</h4><p>Jangan melompati pose karakter di frame pre-roll tanpa interpolasi halus karena dapat memicu impuls ekstrem.</p>
</details>
<details>
<summary><h3>E. Tata Kelola Versi Cache dan Reprodusibilitas</h3></summary>
<p><strong>Catatan:</strong> Pengorganisasian penamaan versi cache, seed deterministik, dan metadata scene simulasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan struktur penamaan cache dan penyimpanan seed agar hasil simulasi dapat diulang secara identik.</p>
<h4>Poin bahasan</h4><ul><li>Simulasi yang baik harus deterministik pada mesin dan versi solver yang sama.</li><li>Metadata minimal mencatat FPS, substep, iterasi constraint, dan rentang frame bake.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pola penamaan: <code>{shot}_{asset}_{sim}_{ver}.{####}.{ext}</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Simpan berkas parameter JSON bersama folder cache dan arsipkan versi lama sebelum melakukan iterasi ulang.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Folder shot <code>sh010</code> dengan <code>240 frame</code> kain (<code>1,8 MB/frame</code>) memakai ruang disk <code>432 MB</code> per versi; menyimpan 4 versi memerlukan <code>1.728 MB</code>. Latihan: Hitung kebutuhan ruang untuk 3 versi rambut <code>180 frame</code> berukuran <code>4,2 MB/frame</code>.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada tata kelola versi cache dan reprodusibilitas; rincian konvensi timestep, substep, dan pre-roll telah ditutup pada Bab 1D, sedangkan kelanjutan menuju hukum newton dan sistem massa-pegas dibahas pada Bab 2A.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 1D (Konvensi Timestep, Substep, dan Pre-Roll) dan menjadi landasan langsung bagi Bab 2A (Hukum Newton dan Sistem Massa-Pegas). Sumber: Alliance for OpenUSD Documentation; Alembic Specification.</p>
<h4>Kesalahan umum</h4><p>Jangan menimpa cache aktif secara langsung tanpa menaikkan nomor versi saat revisi sutradara berlangsung.</p>
</details>
</details>
<details>
<summary><h2>Bab 2: Fondasi Dinamika dan Integrasi Numerik</h2></summary>
<p><strong>Catatan:</strong> Membahas hukum gerak Newton, skema integrasi Euler eksplisit/semi-implisit/implisit, Verlet, dan kriteria stabilitas numerik.</p>
<details>
<summary><h3>A. Hukum Newton dan Sistem Massa-Pegas</h3></summary>
<p><strong>Catatan:</strong> Formulasi gaya gravitasi, pegas Hooke, dan redaman viskos pada jaringan titik massa.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Merumuskan gaya total pada partikel bermassa yang terhubung pegas elastis dan peredam linier.</p>
<h4>Poin bahasan</h4><ul><li>Setiap vertex simulasi dimodelkan sebagai massa titik <code>m_i</code> yang dipengaruhi gaya eksternal dan internal.</li><li>Pegas linier menentang perubahan panjang dari panjang diam <code>L_0</code>.</li></ul>
<h4>Definisi &amp; notasi</h4><p><code>F_spring = -k (|x_j - x_i| - L_0) d̂</code>; <code>F_damp = -c ((v_j - v_i) · d̂) d̂</code>; <code>a = F_total / m</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung gaya pegas dan redaman pada seluruh tepi mesh, lalu jumlahkan dengan gaya gravitasi dan angin.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pegas <code>k = 120 N/m</code> dengan panjang diam <code>L_0 = 0,10 m</code> meregang menjadi <code>0,12 m</code> menghasilkan gaya tarik <code>120 × 0,02 = 2,4 N</code>. Latihan: Hitung gaya pegas jika <code>k = 80 N/m</code> dan regangan <code>0,035 m</code>.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada hukum newton dan sistem massa-pegas; rincian tata kelola versi cache dan reprodusibilitas telah ditutup pada Bab 1E, sedangkan kelanjutan menuju euler eksplisit vs semi-implisit (symplectic) dibahas pada Bab 2B.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 1E (Tata Kelola Versi Cache dan Reprodusibilitas) dan menjadi landasan langsung bagi Bab 2B (Euler Eksplisit vs Semi-Implisit (Symplectic)). Sumber: Erleben et al. (2005), Physics-Based Animation.</p>
<h4>Kesalahan umum</h4><p>Jangan menyetel <code>k</code> ekstrem tanpa mengecilkan timestep karena memicu osilasi tak terbatas.</p>
</details>
<details>
<summary><h3>B. Euler Eksplisit vs Semi-Implisit (Symplectic)</h3></summary>
<p><strong>Catatan:</strong> Perbedaan urutan pembaruan posisi dan kecepatan serta dampaknya pada stabilitas energi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membandingkan pembaruan eksplisit dan semi-implisit pada sistem osilator harmonik.</p>
<h4>Poin bahasan</h4><ul><li>Euler eksplisit memakai kecepatan lama untuk memperbarui posisi sehingga energi mekanik cenderung bertambah terus.</li><li>Euler semi-implisit memperbarui kecepatan lebih dulu, lalu memakai kecepatan baru untuk posisi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Eksplisit: <code>x_{n+1} = x_n + v_n Δt</code>. Semi-implisit: <code>v_{n+1} = v_n + a_n Δt</code>, <code>x_{n+1} = x_n + v_{n+1} Δt</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan Euler semi-implisit sebagai basis minimum solver interaktif atau sebelum langkah proyeksi constraint.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Dengan <code>x_0 = 0 m</code>, <code>v_0 = 0 m/s</code>, <code>a = -9,81 m/s²</code>, <code>Δt = 0,05 s</code>: Euler semi-implisit memberi <code>v_1 = -0,4905 m/s</code> dan <code>x_1 = -0,024525 m</code> (eksplisit masih <code>0 m</code>). Latihan: Hitung <code>v_2</code> dan <code>x_2</code> dengan Euler semi-implisit.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada euler eksplisit vs semi-implisit (symplectic); rincian hukum newton dan sistem massa-pegas telah ditutup pada Bab 2A, sedangkan kelanjutan menuju integrasi verlet dan keunggulan posisi dibahas pada Bab 2C.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 2A (Hukum Newton dan Sistem Massa-Pegas) dan menjadi landasan langsung bagi Bab 2C (Integrasi Verlet dan Keunggulan Posisi). Sumber: Erleben et al. (2005), Physics-Based Animation.</p>
<h4>Kesalahan umum</h4><p>Hindari Euler eksplisit murni untuk kain kaku atau rantai pegas berfrekuensi tinggi.</p>
</details>
<details>
<summary><h3>C. Integrasi Verlet dan Keunggulan Posisi</h3></summary>
<p><strong>Catatan:</strong> Skema integrasi bebas kecepatan eksplisit yang populer untuk kain dan tali ringan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan pembaruan posisi berbasis selisih dua langkah waktu terakhir.</p>
<h4>Poin bahasan</h4><ul><li>Verlet menghitung kecepatan secara implisit dari <code>x_n - x_{n-1}</code>.</li><li>Modifikasi posisi langsung saat resolusi constraint mudah dikombinasikan dengan Verlet.</li></ul>
<h4>Definisi &amp; notasi</h4><p><code>x_{n+1} = 2x_n - x_{n-1} + a_n Δt²</code> (atau dengan redaman <code>d</code>: <code>x_n + (1-d)(x_n - x_{n-1}) + a_n Δt²</code>).</p>
<h4>Rumus &amp; prosedur</h4><p>Simpan posisi kini dan sebelumnya; setelah proyeksi jarak selesai, batasi simpangan agar tidak meledak.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk <code>x_n = 1,00 m</code>, <code>x_{n-1} = 0,95 m</code>, <code>a = -10 m/s²</code>, <code>Δt = 0,02 s</code>: <code>x_{n+1} = 2,00 - 0,95 + (-10)(0,0004) = 1,046 m</code>. Latihan: Ulangi dengan faktor redaman <code>d = 0,05</code>.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada integrasi verlet dan keunggulan posisi; rincian euler eksplisit vs semi-implisit (symplectic) telah ditutup pada Bab 2B, sedangkan kelanjutan menuju integrasi implisit (backward euler) untuk kain kaku dibahas pada Bab 2D.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 2B (Euler Eksplisit vs Semi-Implisit (Symplectic)) dan menjadi landasan langsung bagi Bab 2D (Integrasi Implisit (Backward Euler) untuk Kain Kaku). Sumber: Jakobsen (2001) dalam Erleben et al. (2005), Physics-Based Animation.</p>
<h4>Kesalahan umum</h4><p>Perhatikan bahwa perubahan <code>Δt</code> variabel merusak akurasi Verlet standar jika tidak diskalakan.</p>
</details>
<details>
<summary><h3>D. Integrasi Implisit (Backward Euler) untuk Kain Kaku</h3></summary>
<p><strong>Catatan:</strong> Penyelesaian sistem linear gaya pada akhir langkah waktu guna menjaga stabilitas pada stiffness tinggi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan prinsip Backward Euler yang dipopulerkan Baraff-Witkin untuk simulasi kain film.</p>
<h4>Poin bahasan</h4><ul><li>Gaya dievaluasi di posisi masa depan <code>x_{n+1}</code> sehingga timestep besar tetap stabil.</li><li>Membutuhkan perakitan matriks Jacobian dan penyelesaian sistem linear (mis. Conjugate Gradient).</li></ul>
<h4>Definisi &amp; notasi</h4><p><code>(I - Δt M⁻¹ ∂F/∂v - Δt² M⁻¹ ∂F/∂x) Δv = Δt M⁻¹ (F_0 + Δt ∂F/∂x v_0)</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Susun blok matriks jarang (sparse) per tepi, lalu selesaikan iterasi Conjugate Gradient sampai residu kecil.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Mesh kain <code>10.000</code> vertex memiliki <code>30.000</code> derajat kebebasan (DOF); menyimpan matriks Jacobian penuh memerlukan <code>30.000² × 4 B = 3,6 GB</code>, sehingga wajib memakai format sparse. Latihan: Hitung ukuran vektor kecepatan (3 float/vertex) untuk <code>10.000</code> vertex.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada integrasi implisit (backward euler) untuk kain kaku; rincian integrasi verlet dan keunggulan posisi telah ditutup pada Bab 2C, sedangkan kelanjutan menuju analisis stabilitas dan batas frekuensi alami dibahas pada Bab 2E.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 2C (Integrasi Verlet dan Keunggulan Posisi) dan menjadi landasan langsung bagi Bab 2E (Analisis Stabilitas dan Batas Frekuensi Alami). Sumber: Baraff & Witkin (1998), Large Steps in Cloth Simulation.</p>
<h4>Kesalahan umum</h4><p>Redaman numerik berlebih pada Backward Euler dapat membuat kain terasa seperti bergerak di dalam air.</p>
</details>
<details>
<summary><h3>E. Analisis Stabilitas dan Batas Frekuensi Alami</h3></summary>
<p><strong>Catatan:</strong> Hubungan kekakuan pegas, massa, dan batas timestep maksimum pada integrasi eksplisit.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan batas aman timestep berdasarkan frekuensi sudut alami pegas.</p>
<h4>Poin bahasan</h4><ul><li>Stabilitas eksplisit menuntut langkah waktu lebih kecil dari periode osilasi tercepat.</li><li>Benda sangat ringan yang terhubung pegas kaku adalah penyebab utama simulasi meledak.</li></ul>
<h4>Definisi &amp; notasi</h4><p><code>ω = sqrt(k / m)</code>; syarat stabilitas eksplisit orde pertama: <code>Δt < 2 / ω</code> (aman di praktik: <code>Δt ≤ 0,5 / ω</code>).</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa rasio <code>k/m</code> tertinggi pada mesh, lalu naikkan jumlah substep atau turunkan stiffness ekstrem.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Jika <code>k = 400 N/m</code> dan <code>m = 0,04 kg</code>, maka <code>ω = sqrt(10.000) = 100 rad/s</code> dan batas teoritis <code>2 / ω = 0,02 s</code>. Latihan: Hitung <code>ω</code> dan batas aman <code>0,5 / ω</code> untuk <code>k = 900 N/m</code>, <code>m = 0,09 kg</code>.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada analisis stabilitas dan batas frekuensi alami; rincian integrasi implisit (backward euler) untuk kain kaku telah ditutup pada Bab 2D, sedangkan kelanjutan menuju kerangka kerja position based dynamics dibahas pada Bab 3A.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 2D (Integrasi Implisit (Backward Euler) untuk Kain Kaku) dan menjadi landasan langsung bagi Bab 3A (Kerangka Kerja Position Based Dynamics). Sumber: Erleben et al. (2005), Physics-Based Animation.</p>
<h4>Kesalahan umum</h4><p>Jangan mengandalkan nilai massa nol pada partikel dinamis karena menyebabkan pembagian nol.</p>
</details>
</details>
<details>
<summary><h2>Bab 3: Position Based Dynamics (PBD) dan XPBD</h2></summary>
<p><strong>Catatan:</strong> Menguraikan metode proyeksi posisi PBD, ekstensi elastis XPBD dengan compliance independen timestep, serta strategi solver.</p>
<details>
<summary><h3>A. Kerangka Kerja Position Based Dynamics</h3></summary>
<p><strong>Catatan:</strong> Proyeksi posisi langsung sebagai alternatif stabil dan cepat terhadap integrasi gaya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan siklus prediksi posisi, proyeksi constraint geometris, dan pembaruan kecepatan pada PBD.</p>
<h4>Poin bahasan</h4><ul><li>PBD menghindari ledakan numerik karena setiap iterasi langsung memindahkan partikel ke posisi valid.</li><li>Banyak dipakai di engine modern (Chaos, PhysX, Houdini Vellum).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Prediksi: <code>p_i = x_i + Δt v_i</code>; koreksi posisi <code>Δp</code> memenuhi <code>C(p) = 0</code>; kecepatan baru <code>v_i = (p_i - x_i) / Δt</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Lakukan prediksi posisi dengan gaya eksternal, iterasikan seluruh constraint <code>K</code> kali, lalu perbarui kecepatan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Dua partikel bermassa sama berjarak <code>1,20 m</code> dengan panjang diam <code>1,00 m</code> mengalami galat <code>C = 0,20 m</code>; masing-masing bergeser <code>0,10 m</code> saling mendekat. Latihan: Hitung pergeseran masing-masing jika <code>m_1 = 1 kg</code> dan <code>m_2 = 3 kg</code> (bobot terbalik <code>w_1 = 1</code>, <code>w_2 = 1/3</code>).</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada kerangka kerja position based dynamics; rincian analisis stabilitas dan batas frekuensi alami telah ditutup pada Bab 2E, sedangkan kelanjutan menuju constraint jarak dan bend geometris dibahas pada Bab 3B.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 2E (Analisis Stabilitas dan Batas Frekuensi Alami) dan menjadi landasan langsung bagi Bab 3B (Constraint Jarak dan Bend Geometris). Sumber: Müller et al. (2007), Position Based Dynamics.</p>
<h4>Kesalahan umum</h4><p>Ingat bahwa kekakuan PBD murni ikut mengeras bila jumlah iterasi atau substep dinaikkan.</p>
</details>
<details>
<summary><h3>B. Constraint Jarak dan Bend Geometris</h3></summary>
<p><strong>Catatan:</strong> Formulasi constraint peregangan tepi dan sudut tekuk dihedral antar dua segitiga bertetangga.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Merancang kombinasi distance constraint dan dihedral bending constraint pada permukaan kain.</p>
<h4>Poin bahasan</h4><ul><li>Distance constraint menjaga panjang tepi segitiga/quad.</li><li>Bending constraint menahan sudut antara normal dua segitiga yang berbagi satu tepi.</li></ul>
<h4>Definisi &amp; notasi</h4><p><code>C_dist(p_1, p_2) = |p_1 - p_2| - d</code>; <code>C_bend = arccos(n_1 · n_2) - φ_0</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Terapkan distance constraint terlebih dahulu agar tidak melar berlebih, lalu selipkan bending constraint dengan kekakuan lebih kecil.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Segitiga kain persegi dengan <code>100 × 100</code> titik memiliki <code>10.000</code> partikel dan <code>19.800</code> tepi struktural (<code>9.900</code> horizontal + <code>9.900</code> vertikal). Latihan: Hitung jumlah tepi diagonal jika setiap quad dibelah satu diagonal.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada constraint jarak dan bend geometris; rincian kerangka kerja position based dynamics telah ditutup pada Bab 3A, sedangkan kelanjutan menuju xpbd dan konsep compliance fisik dibahas pada Bab 3C.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 3A (Kerangka Kerja Position Based Dynamics) dan menjadi landasan langsung bagi Bab 3C (XPBD dan Konsep Compliance Fisik). Sumber: Müller et al. (2007), Position Based Dynamics.</p>
<h4>Kesalahan umum</h4><p>Bending constraint terlalu tinggi menyebabkan lipatan kain menjadi kaku seperti papan karton.</p>
</details>
<details>
<summary><h3>C. XPBD dan Konsep Compliance Fisik</h3></summary>
<p><strong>Catatan:</strong> Pelepasan ketergantungan kekakuan terhadap ukuran timestep dan jumlah iterasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan parameter compliance <code>α = 1 / k</code> dan Lagrange multiplier total pada XPBD.</p>
<h4>Poin bahasan</h4><ul><li>XPBD memperkenalkan <code>α̃ = α / Δt²</code> sehingga kekakuan material tetap konsisten di 30 FPS maupun 120 FPS.</li><li>Memungkinkan estimasi gaya constraint nyata untuk memicu efek sobekan atau audio.</li></ul>
<h4>Definisi &amp; notasi</h4><p><code>Δλ = (-C - α̃ λ) / (Σ w_i |∇C_i|² + α̃)</code>; dengan <code>α = 1 / k</code> dan <code>α̃ = α / Δt²</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Reset <code>λ = 0</code> di awal setiap substep, lalu akumulasikan <code>Δλ</code> selama seluruh iterasi constraint.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Jika kekakuan <code>k = 100 N/m</code> maka <code>α = 0,01 m/N</code>. Pada <code>Δt = 0,01 s</code>, <code>α̃ = 0,01 / 0,0001 = 100</code>. Latihan: Hitung <code>α̃</code> jika <code>Δt = 0,005 s</code> dengan <code>α = 0,01</code>.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada xpbd dan konsep compliance fisik; rincian constraint jarak dan bend geometris telah ditutup pada Bab 3B, sedangkan kelanjutan menuju gauss-seidel, jacobi, dan graph coloring dibahas pada Bab 3D.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 3B (Constraint Jarak dan Bend Geometris) dan menjadi landasan langsung bagi Bab 3D (Gauss-Seidel, Jacobi, dan Graph Coloring). Sumber: Macklin et al. (2016), XPBD: Position-Based Simulation of Compliant Constrained Dynamics.</p>
<h4>Kesalahan umum</h4><p>Jangan lupa mereset akumulator <code>λ</code> tiap substep karena nilai sisa akan memicu pantulan liar.</p>
</details>
<details>
<summary><h3>D. Gauss-Seidel, Jacobi, dan Graph Coloring</h3></summary>
<p><strong>Catatan:</strong> Perbandingan kecepatan konvergensi serta paralelisasi constraint pada GPU.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih pola eksekusi iterasi constraint untuk CPU tunggal maupun GPU paralel.</p>
<h4>Poin bahasan</h4><ul><li>Gauss-Seidel memperbarui posisi langsung sehingga cepat konvergen namun sulit diparalelkan tanpa pewarnaan graf.</li><li>Jacobi merata-ratakan koreksi dari semua constraint paralel sehingga lebih lambat tetapi ramah GPU.</li></ul>
<h4>Definisi &amp; notasi</h4><p><code>N_warna</code> minimum = derajat simpul maksimum + 1 pada graf konflik constraint (batas atas heuristik).</p>
<h4>Rumus &amp; prosedur</h4><p>Kelompokkan tepi kain yang tidak berbagi vertex ke dalam batch warna yang sama sebelum dijalankan paralel.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada grid kain terstruktur, tepi horizontal dan vertikal dapat diwarnai dengan <code>4 batch</code> bebas konflik sehingga <code>20.000</code> tepi diproses GPU tanpa kondisi balapan. Latihan: Jelaskan mengapa dua tepi yang berbagi satu vertex tidak boleh berjalan paralel pada Gauss-Seidel.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada gauss-seidel, jacobi, dan graph coloring; rincian xpbd dan konsep compliance fisik telah ditutup pada Bab 3C, sedangkan kelanjutan menuju substepping kecil vs banyak iterasi constraint dibahas pada Bab 3E.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 3C (XPBD dan Konsep Compliance Fisik) dan menjadi landasan langsung bagi Bab 3E (Substepping Kecil vs Banyak Iterasi Constraint). Sumber: Macklin et al. (2016), XPBD; SideFX Houdini Vellum Documentation.</p>
<h4>Kesalahan umum</h4><p>Menjalankan Gauss-Seidel secara paralel tanpa graph coloring menghasilkan kedutan acak (race condition).</p>
</details>
<details>
<summary><h3>E. Substepping Kecil vs Banyak Iterasi Constraint</h3></summary>
<p><strong>Catatan:</strong> Strategi optimal membagi anggaran CPU antara pembagian waktu dan iterasi dalam satu substep.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan rasio substep terhadap iterasi constraint untuk mempercepat konvergensi material kaku.</p>
<h4>Poin bahasan</h4><ul><li>Dalam XPBD, meningkatkan jumlah substep jauh lebih efektif mengeraskan pegas daripada menambah iterasi pada timestep besar.</li><li>Substep kecil juga meningkatkan akurasi deteksi kolisi benda bergerak cepat.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Biaya kira-kira sebanding dengan <code>N_substep × (T_collision + K_iter × T_constraint)</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Uji konfigurasi <code>4 substep × 4 iter</code> dibanding <code>1 substep × 16 iter</code> pada adegan jatuhan kain berkecepatan sama.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Jika <code>T_collision = 1 ms</code> dan <code>T_constraint = 0,1 ms</code>: <code>4×(1+0,4) = 5,6 ms</code> vs <code>1×(1+1,6) = 2,6 ms</code>, namun konfigurasi pertama memangkas energi galat elastis lebih tajam. Latihan: Hitung total waktu untuk <code>6 substep × 2 iter</code>.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada substepping kecil vs banyak iterasi constraint; rincian gauss-seidel, jacobi, dan graph coloring telah ditutup pada Bab 3D, sedangkan kelanjutan menuju broad-phase: aabb, sap, dan bvh dibahas pada Bab 4A.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 3D (Gauss-Seidel, Jacobi, dan Graph Coloring) dan menjadi landasan langsung bagi Bab 4A (Broad-Phase: AABB, SAP, dan BVH). Sumber: Macklin et al. (2016), XPBD; Unreal Engine Chaos Physics Documentation.</p>
<h4>Kesalahan umum</h4><p>Jangan menaikkan substep berlebihan untuk adegan statis yang hanya membutuhkan penyelesaian kolisi pelan.</p>
</details>
</details>
<details>
<summary><h2>Bab 4: Deteksi dan Respons Kolisi untuk Simulasi</h2></summary>
<p><strong>Catatan:</strong> Membahas broad-phase BVH/Spatial Hash, narrow-phase primitif/SDF, continuous collision detection (CCD), dan gesekan Coulomb.</p>
<details>
<summary><h3>A. Broad-Phase: AABB, SAP, dan BVH</h3></summary>
<p><strong>Catatan:</strong> Penyaringan cepat pasangan objek berpotensi bertabrakan sebelum uji segitiga mahal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membandingkan kompleksitas Sweep-and-Prune (SAP) dan Bounding Volume Hierarchy (BVH).</p>
<h4>Poin bahasan</h4><ul><li>Uji pasangan naif memakan biaya <code>O(N²)</code> yang tidak skalabel di atas ratusan objek.</li><li>BVH dan Spatial Hash memangkas pasangan kandidat hingga mendekati <code>O(N log N)</code> atau <code>O(N)</code>.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pasangan naif untuk <code>N</code> objek: <code>N(N - 1) / 2</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Bangun AABB sedikit mengembang (margin <code>thickness</code>) agar objek cepat tidak terlewat di antara substep.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk <code>1.000</code> objek, uji naif memerlukan <code>499.500</code> pemeriksaan AABB, sedangkan BVH dengan rata-rata <code>12</code> kandidat per objek hanya butuh sekitar <code>12.000</code> uji (pangkas <code>97,6%</code>). Latihan: Hitung jumlah pasangan naif untuk <code>400</code> objek.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada broad-phase: aabb, sap, dan bvh; rincian substepping kecil vs banyak iterasi constraint telah ditutup pada Bab 3E, sedangkan kelanjutan menuju narrow-phase dan signed distance field (sdf) dibahas pada Bab 4B.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 3E (Substepping Kecil vs Banyak Iterasi Constraint) dan menjadi landasan langsung bagi Bab 4B (Narrow-Phase dan Signed Distance Field (SDF)). Sumber: Erleben et al. (2005), Physics-Based Animation.</p>
<h4>Kesalahan umum</h4><p>AABB yang terlalu ketat tanpa margin kecepatan dapat menyembunyikan kolisi pada gerak cepat.</p>
</details>
<details>
<summary><h3>B. Narrow-Phase dan Signed Distance Field (SDF)</h3></summary>
<p><strong>Catatan:</strong> Representasi volume jarak bertanda untuk kolisi karakter yang halus dan bebas lubang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menggunakan SDF dan uji vertex-triangle untuk mendeteksi penetrasi dengan presisi.</p>
<h4>Poin bahasan</h4><ul><li>SDF menyimpan jarak terdekat ke permukaan: negatif di dalam, nol di permukaan, positif di luar.</li><li>Sangat stabil sebagai collider tubuh untuk kain dan rambut.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Penetrasi terjadi jika <code>φ(x) < r_thickness</code>; normal dorongan adalah <code>n = ∇φ(x) / |∇φ(x)|</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Ubah mesh karakter menjadi volume SDF resolusi sedang, lalu dorong vertex keluar searah normal gradien.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Volume SDF <code>128 × 128 × 128</code> float32 memerlukan <code>2.097.152 × 4 B = 8.388.608 B</code> (<code>8,39 MB</code> desimal). Latihan: Hitung ukuran SDF <code>64³</code> dengan float32.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada narrow-phase dan signed distance field (sdf); rincian broad-phase: aabb, sap, dan bvh telah ditutup pada Bab 4A, sedangkan kelanjutan menuju continuous collision detection (ccd) anti-tunneling dibahas pada Bab 4C.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 4A (Broad-Phase: AABB, SAP, dan BVH) dan menjadi landasan langsung bagi Bab 4C (Continuous Collision Detection (CCD) Anti-Tunneling). Sumber: Bridson (2015), Fluid Simulation for Computer Graphics, ed. 2.</p>
<h4>Kesalahan umum</h4><p>SDF beresolusi terlalu rendah membulatkan ujung jari dan lipatan ketiak sehingga kain melayang.</p>
</details>
<details>
<summary><h3>C. Continuous Collision Detection (CCD) Anti-Tunneling</h3></summary>
<p><strong>Catatan:</strong> Pencegahan objek tipis menembus permukaan pada kecepatan tinggi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung waktu dampak (TOI) sepanjang lintasan gerak <code>x_n → x_{n+1}</code>.</p>
<h4>Poin bahasan</h4><ul><li>Discrete Collision Detection (DCD) gagal saat perpindahan satu substep melebihi ketebalan collider.</li><li>CCD menyapu lintasan titik atau tepi untuk menemukan kontak pertama.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Syarat rawan tunneling: <code>|v| × Δt_sub > thickness</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Aktifkan CCD pada kain tipis, proyektil cepat, atau lengan karakter yang mengayun keras.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Kain bergerak <code>v = 6 m/s</code> pada <code>24 FPS</code> (<code>1 substep</code>) berpindah <code>0,25 m</code>/frame, jauh melampaui ketebalan <code>0,01 m</code>; diperlukan minimal <code>25 substep</code> tanpa CCD. Latihan: Hitung perpindahan per substep untuk <code>v = 4 m/s</code> pada <code>48 Hz</code>.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada continuous collision detection (ccd) anti-tunneling; rincian narrow-phase dan signed distance field (sdf) telah ditutup pada Bab 4B, sedangkan kelanjutan menuju gesekan statis dan dinamis coulomb dibahas pada Bab 4D.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 4B (Narrow-Phase dan Signed Distance Field (SDF)) dan menjadi landasan langsung bagi Bab 4D (Gesekan Statis dan Dinamis Coulomb). Sumber: House & Breen (2000), Cloth Modeling and Animation.</p>
<h4>Kesalahan umum</h4><p>Jangan mematikan ketebalan margin (collision offset) saat menguji CCD pada kain satu lapis.</p>
</details>
<details>
<summary><h3>D. Gesekan Statis dan Dinamis Coulomb</h3></summary>
<p><strong>Catatan:</strong> Model penahanan tangensial agar kain tidak meluncur licin di bahu dan rigid body tidak selip.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan batas gaya/impuls gesekan tangensial berdasarkan gaya normal.</p>
<h4>Poin bahasan</h4><ul><li>Gesekan statis menahan objek tetap diam hingga gaya tangensial melewati ambang <code>μ_s F_n</code>.</li><li>Gesekan dinamis bekerja saat objek sudah bergeser menggunakan koefisien <code>μ_d ≤ μ_s</code>.</li></ul>
<h4>Definisi &amp; notasi</h4><p><code>|F_t| ≤ μ_s F_n</code> (statis); <code>F_t = -μ_d F_n t̂</code> (dinamis).</p>
<h4>Rumus &amp; prosedur</h4><p>Proyeksikan perpindahan relatif ke bidang tangen kontak, lalu batasi besarnya sesuai <code>μ × d_penetrasi</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Balok bermassa <code>5 kg</code> di lantai datar (<code>F_n = 49,05 N</code>) dengan <code>μ_s = 0,6</code> menahan gaya dorong hingga <code>29,43 N</code> sebelum mulai bergeser. Latihan: Hitung gaya gesek dinamis saat bergeser jika <code>μ_d = 0,4</code>.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada gesekan statis dan dinamis coulomb; rincian continuous collision detection (ccd) anti-tunneling telah ditutup pada Bab 4C, sedangkan kelanjutan menuju self-collision pada kain dan penanganan pinning dibahas pada Bab 4E.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 4C (Continuous Collision Detection (CCD) Anti-Tunneling) dan menjadi landasan langsung bagi Bab 4E (Self-Collision pada Kain dan Penanganan Pinning). Sumber: Erleben et al. (2005), Physics-Based Animation.</p>
<h4>Kesalahan umum</h4><p>Koefisien gesek nol membuat gaun terus merosot dari bahu meski karakter hanya berdiri.</p>
</details>
<details>
<summary><h3>E. Self-Collision pada Kain dan Penanganan Pinning</h3></summary>
<p><strong>Catatan:</strong> Resolusi tabrakan antar lipatan kain sendiri agar tidak saling menembus.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menonaktifkan pasangan vertex berdekatan secara topologis sambil memantau lipatan jauh.</p>
<h4>Poin bahasan</h4><ul><li>Self-collision memicu biaya komputasi tinggi namun wajib untuk gaun berlapis dan bendera berlipat.</li><li>Pasangan tepi yang terlalu rapat harus dikecualikan agar tidak saling mendorong permanen.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Jarak aman self-collision: <code>d_self < min_edge_length</code> agar vertex tetangga tidak berkonflik.</p>
<h4>Rumus &amp; prosedur</h4><p>Atur <code>d_self</code> sekitar <code>40%–60%</code> panjang tepi rata-rata mesh simulasi dan aktifkan deteksi hanya pada panel aktif.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Kain dengan panjang tepi rata-rata <code>1,2 cm</code> idealnya memakai radius self-collision <code>0,5–0,7 cm</code>. Latihan: Tentukan rentang radius aman untuk tepi <code>0,8 cm</code>.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada self-collision pada kain dan penanganan pinning; rincian gesekan statis dan dinamis coulomb telah ditutup pada Bab 4D, sedangkan kelanjutan menuju topologi mesh kain dan kepadatan segitiga dibahas pada Bab 5A.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 4D (Gesekan Statis dan Dinamis Coulomb) dan menjadi landasan langsung bagi Bab 5A (Topologi Mesh Kain dan Kepadatan Segitiga). Sumber: House & Breen (2000), Cloth Modeling and Animation.</p>
<h4>Kesalahan umum</h4><p>Radius self-collision lebih besar dari panjang tepi membuat kain langsung menggembung dan meledak.</p>
</details>
</details>
<details>
<summary><h2>Bab 5: Simulasi Kain (Cloth): Topologi dan Parameter Material</h2></summary>
<p><strong>Catatan:</strong> Membedah struktur mesh kain, jenis pegas (structural/shear/bending), karakteristik tekstil, anisotropy, dan proxy wrapping.</p>
<details>
<summary><h3>A. Topologi Mesh Kain dan Kepadatan Segitiga</h3></summary>
<p><strong>Catatan:</strong> Pengaruh bentuk quad, segitiga isotropik, dan resolusi poligon terhadap kealamian lipatan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih topologi seragam agar kerutan terbentuk halus tanpa bias arah grid.</p>
<h4>Poin bahasan</h4><ul><li>Grid quad berorientasi seragam cenderung memicu lipatan diagonal kaku.</li><li>Triangulasi isotropik atau remesh merata menghasilkan drape lebih organik.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kerapatan permukaan: <code>ρ_poly = N_tri / A_kain</code> (segitiga/m²).</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan ukuran sisi seragam di seluruh panel pakaian; hindari segitiga sangat tipis (sliver).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Jubah seluas <code>1,5 m²</code> dengan tepi rata-rata <code>2 cm</code> (luas segitiga <code>≈ 1,732 × 10⁻⁴ m²</code>) membutuhkan sekitar <code>8.660</code> segitiga. Latihan: Hitung perkiraan jumlah segitiga bila tepi diperkecil ke <code>1 cm</code>.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada topologi mesh kain dan kepadatan segitiga; rincian self-collision pada kain dan penanganan pinning telah ditutup pada Bab 4E, sedangkan kelanjutan menuju pegas structural, shear, dan bending dibahas pada Bab 5B.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 4E (Self-Collision pada Kain dan Penanganan Pinning) dan menjadi landasan langsung bagi Bab 5B (Pegas Structural, Shear, dan Bending). Sumber: House & Breen (2000), Cloth Modeling and Animation.</p>
<h4>Kesalahan umum</h4><p>Jangan memakai mesh render beresolusi tinggi berhiasan kancing 3D langsung sebagai mesh simulasi.</p>
</details>
<details>
<summary><h3>B. Pegas Structural, Shear, dan Bending</h3></summary>
<p><strong>Catatan:</strong> Tiga komponen mekanis pembentuk perilaku elastis lembaran tekstil.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan fungsi ketahanan tarik, geser bidang, dan tekukan pada model kain.</p>
<h4>Poin bahasan</h4><ul><li>Structural mengatur kelenturan tarik (stretch) sepanjang arah benang.</li><li>Shear menahan deformasi jajar genjang; bending mengendalikan radius lipatan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Energi elastis kira-kira <code>E = E_stretch + E_shear + E_bend</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Naikkan stiffness stretch hingga kain hampir tak melar, lalu sesuaikan bending sesuai ketebalan tekstil.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Kain sutra memakai rasio <code>k_bend / k_stretch</code> sangat kecil (<code>~0,001</code>) sehingga mudah berkerut halus, sedangkan kulit tebal memakai rasio jauh lebih tinggi. Latihan: Bandingkan jumlah jenis pegas yang aktif pada kain tenun dibanding tali 1D.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada pegas structural, shear, dan bending; rincian topologi mesh kain dan kepadatan segitiga telah ditutup pada Bab 5A, sedangkan kelanjutan menuju properti kain nyata: sutra, katun, denim, dan kulit dibahas pada Bab 5C.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 5A (Topologi Mesh Kain dan Kepadatan Segitiga) dan menjadi landasan langsung bagi Bab 5C (Properti Kain Nyata: Sutra, Katun, Denim, dan Kulit). Sumber: House & Breen (2000), Cloth Modeling and Animation.</p>
<h4>Kesalahan umum</h4><p>Membuat <code>k_stretch</code> terlalu rendah membuat celana panjang melorot seperti karet.</p>
</details>
<details>
<summary><h3>C. Properti Kain Nyata: Sutra, Katun, Denim, dan Kulit</h3></summary>
<p><strong>Catatan:</strong> Pemetaan massa per satuan luas (GSM), redaman, dan ketahanan lipat ke parameter solver.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerjemahkan spesifikasi fisik tekstil dunia nyata menjadi nilai awal simulasi.</p>
<h4>Poin bahasan</h4><ul><li>GSM (gram per meter persegi) memberi titik awal langsung untuk atribut massa per luas.</li><li>Redaman (damping) tinggi menghilangkan getaran pascagerak pada bahan berat.</li></ul>
<h4>Definisi &amp; notasi</h4><p><code>m_vertex = (GSM / 1000) × (A_total / N_vertex)</code> (kg).</p>
<h4>Rumus &amp; prosedur</h4><p>Mulai dengan preset densitas berbasis GSM nyata sebelum melakukan penyesuaian artistik.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Jaket denim <code>400 GSM</code> seluas <code>1,2 m²</code> memiliki massa total <code>0,48 kg</code>; pada <code>2.400</code> vertex, massa rata-rata per vertex adalah <code>0,0002 kg</code> (<code>0,2 g</code>). Latihan: Hitung massa per vertex untuk syal sutra <code>60 GSM</code> seluas <code>0,5 m²</code> dengan <code>1.000</code> vertex.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada properti kain nyata: sutra, katun, denim, dan kulit; rincian pegas structural, shear, dan bending telah ditutup pada Bab 5B, sedangkan kelanjutan menuju anisotropy arah warp/weft dan drag aerodinamis dibahas pada Bab 5D.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 5B (Pegas Structural, Shear, dan Bending) dan menjadi landasan langsung bagi Bab 5D (Anisotropy Arah Warp/Weft dan Drag Aerodinamis). Sumber: House & Breen (2000), Cloth Modeling and Animation; SideFX Houdini Vellum Documentation.</p>
<h4>Kesalahan umum</h4><p>Jangan menyamakan massa per vertex antara mesh rapat dan mesh renggang tanpa mengalikan luas lokal.</p>
</details>
<details>
<summary><h3>D. Anisotropy Arah Warp/Weft dan Drag Aerodinamis</h3></summary>
<p><strong>Catatan:</strong> Perbedaan kekakuan benang lusi/pakan serta pengaruh hambatan udara terhadap drape.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengatur kekakuan tak simetris (warp vs weft) dan gaya seret udara pada permukaan kain.</p>
<h4>Poin bahasan</h4><ul><li>Banyak kain tenun lebih kaku pada arah memanjang (warp) dan sedikit melar diagonal (bias).</li><li>Gaya drag udara memperlambat jatuhan kain ringan sehingga melayang alami.</li></ul>
<h4>Definisi &amp; notasi</h4><p><code>F_aero = -0,5 × ρ_udara × C_d × A × |v_rel| × (v_rel · n̂) n̂</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Pisahkan parameter drag normal (membuat kain menggelembung) dari drag tangensial (memperlambat geseran).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Dengan <code>ρ = 1,225 kg/m³</code>, <code>C_d = 1,0</code>, luas panel <code>0,5 m²</code>, dan kecepatan tegak lurus <code>2 m/s</code>: <code>F_aero = 0,5 × 1,225 × 1,0 × 0,5 × 4 = 1,225 N</code>. Latihan: Hitung <code>F_aero</code> bila kecepatan menjadi <code>4 m/s</code>.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada anisotropy arah warp/weft dan drag aerodinamis; rincian properti kain nyata: sutra, katun, denim, dan kulit telah ditutup pada Bab 5C, sedangkan kelanjutan menuju simulasi proxy dan surface deform / point deform dibahas pada Bab 5E.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 5C (Properti Kain Nyata: Sutra, Katun, Denim, dan Kulit) dan menjadi landasan langsung bagi Bab 5E (Simulasi Proxy dan Surface Deform / Point Deform). Sumber: House & Breen (2000), Cloth Modeling and Animation.</p>
<h4>Kesalahan umum</h4><p>Angin seragam tanpa variasi noise membuat bendera tampak kaku seperti digerakkan kipas datar.</p>
</details>
<details>
<summary><h3>E. Simulasi Proxy dan Surface Deform / Point Deform</h3></summary>
<p><strong>Catatan:</strong> Memindahkan gerak mesh simulasi ringan ke pakaian render berdetail tinggi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan alur kerja proxy simulation untuk menjaga kecepatan tanpa mengorbankan detail jahitan.</p>
<h4>Poin bahasan</h4><ul><li>Mesh proxy tanpa ketebalan dan tanpa kancing di-simulasikan lebih stabil.</li><li>Mesh render berketebalan diikat lewat bobot permukaan (surface/point deform).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Rasio percepatan kasar: jika sim turun dari <code>80.000</code> ke <code>8.000</code> poligon, jumlah tepi berkurang sekitar <code>10×</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Simulasikan pakaian dalam/lapisan luar sebagai proxy tunggal, lalu bake dan transfer deformasi ke aset final.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Mesh render <code>64.000</code> segitiga disetir proxy <code>6.400</code> segitiga menghemat waktu evaluasi sekitar <code>8–12×</code> per frame. Latihan: Jelaskan mengapa kancing kaku sebaiknya diikat ke satu titik permukaan, bukan ikut terdeformasi elastis.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada simulasi proxy dan surface deform / point deform; rincian anisotropy arah warp/weft dan drag aerodinamis telah ditutup pada Bab 5D, sedangkan kelanjutan menuju simulasi pakaian multilapis tipis vs tebal dibahas pada Bab 5F.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 5D (Anisotropy Arah Warp/Weft dan Drag Aerodinamis) dan menjadi landasan langsung bagi Bab 5F (Simulasi Pakaian Multilapis Tipis vs Tebal). Sumber: Blender Manual (Surface Deform); SideFX Houdini Vellum Documentation.</p>
<h4>Kesalahan umum</h4><p>Jangan lupa mengunci posisi istirahat (rest shape) sebelum mengikat Surface Deform.</p>
</details>
<details>
<summary><h3>F. Simulasi Pakaian Multilapis Tipis vs Tebal</h3></summary>
<p><strong>Catatan:</strong> Penyesuaian jumlah iterasi dan ketebalan efektif untuk perbedaan kain chiffon hingga wol tebal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membandingkan kebutuhan kekakuan tekuk dan kepadatan mesh antara bahan tipis melayang dan mantel tebal.</p>
<h4>Poin bahasan</h4><ul><li>Kain tipis seperti chiffon membutuhkan mesh rapat agar kerutan halus tidak patah bersegi.</li><li>Mantel wol tebal memiliki radius tekuk lebar sehingga mesh lebih jarang tetap menghasilkan siluet meyakinkan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Rasio kerapatan efektif: <code>r_bend_min ≈ 2 × L_avg</code> agar tidak muncul lipatan patah.</p>
<h4>Rumus &amp; prosedur</h4><p>Uji jatuhan selembar kain <code>1 × 1 m</code> di atas bola berjari-jari <code>0,25 m</code> sebelum memasang pola pakaian penuh.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Chiffon dengan tepi rata-rata <code>0,8 cm</code> menangkap lipatan beradius minimum <code>1,6 cm</code>, sedangkan wol bertepi <code>2,5 cm</code> menangkap lipatan mulai <code>5,0 cm</code>. Latihan: Tentukan ukuran tepi maksimum untuk sutra yang membutuhkan radius lipat <code>2,0 cm</code>.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada simulasi pakaian multilapis tipis vs tebal; rincian simulasi proxy dan surface deform / point deform telah ditutup pada Bab 5E, sedangkan kelanjutan menuju pinning, attach-to-geometry, dan rest shape dibahas pada Bab 6A.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 5E (Simulasi Proxy dan Surface Deform / Point Deform) dan menjadi landasan langsung bagi Bab 6A (Pinning, Attach-to-Geometry, dan Rest Shape). Sumber: House & Breen (2000), Cloth Modeling and Animation.</p>
<h4>Kesalahan umum</h4><p>Memakai mesh jarang untuk kain tipis menciptakan lipatan kaku segitiga yang merusak kesan ringan bahan.</p>
</details>
</details>
<details>
<summary><h2>Bab 6: Teknik Produksi Cloth Lanjutan</h2></summary>
<p><strong>Catatan:</strong> Menguraikan draping/pinning, layering pakaian, jahitan/sobekan (tearing), koreksi kolisi karakter, dan penggabungan dengan animasi.</p>
<details>
<summary><h3>A. Pinning, Attach-to-Geometry, dan Rest Shape</h3></summary>
<p><strong>Catatan:</strong> Pengikatan area bahu, pinggang, atau sabuk ke rig karakter selama simulasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menggunakan grup pin dan bobot transisi halus agar pakaian tidak robek atau tertarik kaku.</p>
<h4>Poin bahasan</h4><ul><li>Pin keras <code>w = 1,0</code> mengikuti tulang persis; pin lunak <code>0 < w < 1</code> memberi ruang bernapas.</li><li>Rest length scaling dapat mengencangkan atau melonggarkan lipatan tanpa memodel ulang.</li></ul>
<h4>Definisi &amp; notasi</h4><p><code>p_pin = lerp(p_sim, p_target, w_pin)</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Cat peta bobot <code>pin</code> di bahu dan ban pinggang dengan gradasi 2–3 cincin vertex menuju kain bebas.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada ban pinggang berjarak <code>10 cm</code> (5 interval × <code>2 cm</code>) dengan <code>6 cincin</code> vertex, bobot turun bertahap <code>1,0 → 0,8 → 0,6 → 0,4 → 0,2 → 0,0</code>. Latihan: Hitung selisih bobot per interval jika digunakan <code>5 cincin</code> (4 interval).</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada pinning, attach-to-geometry, dan rest shape; rincian simulasi pakaian multilapis tipis vs tebal telah ditutup pada Bab 5F, sedangkan kelanjutan menuju pakaian berlapis (layering) dan urutan solve dibahas pada Bab 6B.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 5F (Simulasi Pakaian Multilapis Tipis vs Tebal) dan menjadi landasan langsung bagi Bab 6B (Pakaian Berlapis (Layering) dan Urutan Solve). Sumber: SideFX Houdini Vellum Documentation; Blender Manual (Cloth Pinning).</p>
<h4>Kesalahan umum</h4><p>Transisi biner (1 langsung ke 0) memicu garis lipatan tajam buatan di batas pin.</p>
</details>
<details>
<summary><h3>B. Pakaian Berlapis (Layering) dan Urutan Solve</h3></summary>
<p><strong>Catatan:</strong> Penanganan kemeja di bawah jaket dan jubah agar tidak saling menembus.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengatur prioritas lapisan kolisi dari dalam ke luar untuk pakaian kompleks.</p>
<h4>Poin bahasan</h4><ul><li>Lapisan luar harus memperhitungkan ketebalan kumulatif lapisan di bawahnya.</li><li>Pendekatan berurutan (solve kemeja → jadikan collider → solve jaket) lebih stabil daripada satu solver raksasa.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Jarak offset lapisan ke-<code>k</code>: <code>offset_k = Σ (thickness_j + gap_j)</code> untuk <code>j < k</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Bake pakaian dalam terlebih dahulu, periksa bebas penetrasi, baru aktifkan sebagai collider bagi lapisan luar.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Kemeja (<code>2 mm</code>) + gap (<code>3 mm</code>) + rompi (<code>4 mm</code>) membutuhkan offset minimum jaket <code>9 mm</code> dari kulit karakter. Latihan: Hitung offset mantel jika ditambah lapisan sweter <code>5 mm</code> dan gap <code>2 mm</code>.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada pakaian berlapis (layering) dan urutan solve; rincian pinning, attach-to-geometry, dan rest shape telah ditutup pada Bab 6A, sedangkan kelanjutan menuju pola jahitan (seams), draping, dan plasticity dibahas pada Bab 6C.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 6A (Pinning, Attach-to-Geometry, dan Rest Shape) dan menjadi landasan langsung bagi Bab 6C (Pola Jahitan (Seams), Draping, dan Plasticity). Sumber: SideFX Houdini Vellum Documentation.</p>
<h4>Kesalahan umum</h4><p>Menjalankan seluruh 4 lapis pakaian dalam satu solver tanpa prioritas sering memicu getaran antar-lapisan.</p>
</details>
<details>
<summary><h3>C. Pola Jahitan (Seams), Draping, dan Plasticity</h3></summary>
<p><strong>Catatan:</strong> Pembentukan pakaian dari pola 2D datar serta lipatan permanen pada kain kusut.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menggunakan pegas jahitan untuk menyatukan pola pakaian di tubuh dan plasticity untuk kerutan menetap.</p>
<h4>Poin bahasan</h4><ul><li>Pola jahitan 2D menjamin ketegangan kain realistis dibanding memahat lipatan statis.</li><li>Plasticity mengubah rest shape sebagian ketika regangan melewati ambang batas.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pembaruan panjang diam plastis: <code>L_0 ← L_0 + η (L - L_0)</code> bila <code>|L - L_0| / L_0 > ε_yield</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Mulai dari pola datar yang melayang di sekitar tubuh, tarik pegas jahitan dalam pre-roll, lalu kunci rest pose.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Kertas atau foil dengan <code>ε_yield = 0,02</code> dan <code>η = 0,5</code> yang meregang dari <code>10 cm</code> ke <code>10,6 cm</code> (<code>6%</code>) memiliki <code>L_0</code> baru <code>10,3 cm</code>. Latihan: Hitung <code>L_0</code> baru bila <code>η = 0,3</code>.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada pola jahitan (seams), draping, dan plasticity; rincian pakaian berlapis (layering) dan urutan solve telah ditutup pada Bab 6B, sedangkan kelanjutan menuju sobekan kain (tearing) dan pengurangan constraint dibahas pada Bab 6D.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 6B (Pakaian Berlapis (Layering) dan Urutan Solve) dan menjadi landasan langsung bagi Bab 6D (Sobekan Kain (Tearing) dan Pengurangan Constraint). Sumber: House & Breen (2000), Cloth Modeling and Animation.</p>
<h4>Kesalahan umum</h4><p>Nilai plasticity tanpa ambang batas membuat kain perlahan melar jatuh hanya karena gravitasi.</p>
</details>
<details>
<summary><h3>D. Sobekan Kain (Tearing) dan Pengurangan Constraint</h3></summary>
<p><strong>Catatan:</strong> Pemutusan topologi atau pelepasan weld constraint ketika tegangan melebihi kekuatan bahan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan ambang tegangan untuk simulasi kain robek, bendera koyak, atau jaring putus.</p>
<h4>Poin bahasan</h4><ul><li>Pada XPBD/Vellum, gaya atau regangan tepi dibandingkan terhadap nilai <code>break_threshold</code>.</li><li>Memisahkan vertex (unweld) sepanjang jalur sobekan mengubah topologi mesh secara dinamis.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Putus tepi bila <code>(|p_j - p_i| - L_0) / L_0 > ε_break</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Tetapkan <code>break_threshold</code> bervariasi memakai noise agar sobekan mengikuti alur tak beraturan alami.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Jika <code>L_0 = 2,0 cm</code> dan <code>ε_break = 0,25</code>, tepi akan robek begitu panjangnya melewati <code>2,5 cm</code>. Latihan: Hitung panjang putus bila <code>ε_break = 0,15</code>.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada sobekan kain (tearing) dan pengurangan constraint; rincian pola jahitan (seams), draping, dan plasticity telah ditutup pada Bab 6C, sedangkan kelanjutan menuju hybrid animation-simulation dan corrective sculpt dibahas pada Bab 6E.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 6C (Pola Jahitan (Seams), Draping, dan Plasticity) dan menjadi landasan langsung bagi Bab 6E (Hybrid Animation-Simulation dan Corrective Sculpt). Sumber: SideFX Houdini Vellum Documentation; Macklin et al. (2016), XPBD.</p>
<h4>Kesalahan umum</h4><p>Jangan memakai ambang sobek seragam sangat rendah karena seluruh kain akan meledak menjadi serpihan di frame pertama.</p>
</details>
<details>
<summary><h3>E. Hybrid Animation-Simulation dan Corrective Sculpt</h3></summary>
<p><strong>Catatan:</strong> Pencampuran gerak art-directed dengan fisika serta perbaikan frame bermasalah pasca-bake.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menggabungkan keyframe manual dengan simulasi lalu melakukan perbaikan lokal tanpa mengulang seluruh bake.</p>
<h4>Poin bahasan</h4><ul><li>Sutradara sering meminta ayunan jubah spesifik yang sulit didapat murni dari angin acak.</li><li>Shape key korektif atau <em>delta smooth</em> pada cache dapat menghapus penetrasi minor 1–2 frame.</li></ul>
<h4>Definisi &amp; notasi</h4><p><code>x_final = (1 - α) x_anim + α x_sim</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan peta bobot spasial untuk menyatukan gerak keyframe di pinggang dengan simulasi bebas di ujung jubah.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk <code>x_anim = 1,0 m</code> dan <code>x_sim = 1,4 m</code> dengan bobot <code>α = 0,75</code>, hasil akhir adalah <code>1,30 m</code>. Latihan: Hitung <code>x_final</code> bila <code>α = 0,35</code>.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada hybrid animation-simulation dan corrective sculpt; rincian sobekan kain (tearing) dan pengurangan constraint telah ditutup pada Bab 6D, sedangkan kelanjutan menuju guide curves vs render strands dibahas pada Bab 7A.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 6D (Sobekan Kain (Tearing) dan Pengurangan Constraint) dan menjadi landasan langsung bagi Bab 7A (Guide Curves vs Render Strands). Sumber: Bridson (2015); SideFX Houdini Vellum Documentation.</p>
<h4>Kesalahan umum</h4><p>Jangan mengulang simulasi 1 jam penuh hanya untuk memperbaiki satu titik kecil tembus lutut pada frame 142.</p>
</details>
</details>
<details>
<summary><h2>Bab 7: Simulasi Rambut dan Bulu (Hair/Fur Dynamics)</h2></summary>
<p><strong>Catatan:</strong> Membahas pemodelan strand 1D, guide curves, elastisitas twist/bend (Cosserat/XPBD), klumping, serta interpolasi rambut render.</p>
<details>
<summary><h3>A. Guide Curves vs Render Strands</h3></summary>
<p><strong>Catatan:</strong> Arsitektur dua tingkat agar puluhan ribu helai rambut dapat disimulasikan secara efisien.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memisahkan jumlah guide curve yang disimulasikan dari jumlah helai rambut akhir yang dirender.</p>
<h4>Poin bahasan</h4><ul><li>Menyimulasikan langsung 100.000 helai rambut secara penuh terlalu berat bagi CPU/GPU.</li><li>Biasanya 500–3.000 guide curves di-simulasikan, lalu helai render diinterpolasi di sekelilingnya.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Rasio interpolasi: <code>R = N_render / N_guide</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Tempatkan guide curves lebih rapat di poni, pelipis, dan area siluet wajah tempat gerak paling terbaca.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Kepala karakter memiliki <code>80.000</code> helai render dan <code>1.600</code> guide curves → rasio <code>50 helai/guide</code>. Latihan: Hitung jumlah guide jika diinginkan rasio <code>40</code> untuk <code>100.000</code> helai render.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada guide curves vs render strands; rincian hybrid animation-simulation dan corrective sculpt telah ditutup pada Bab 6E, sedangkan kelanjutan menuju model rod 1d: stretch, bend, dan twist dibahas pada Bab 7B.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 6E (Hybrid Animation-Simulation dan Corrective Sculpt) dan menjadi landasan langsung bagi Bab 7B (Model Rod 1D: Stretch, Bend, dan Twist). Sumber: Blender Manual (Curves Hair); SideFX Houdini Vellum Hair Documentation.</p>
<h4>Kesalahan umum</h4><p>Guide curves yang terlalu jarang menyebabkan interpolasi memotong telinga atau pipi karakter.</p>
</details>
<details>
<summary><h3>B. Model Rod 1D: Stretch, Bend, dan Twist</h3></summary>
<p><strong>Catatan:</strong> Derajat kebebasan tambahan pada batang elastis dibanding rantai partikel biasa.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan constraint peregangan, tekukan, dan puntiran pada ikal rambut.</p>
<h4>Poin bahasan</h4><ul><li>Rantai jarak sederhana tidak dapat mempertahankan bentuk keriting atau spiral.</li><li>Orientasi frame (quaternion/Cosserat rod) menyimpan arah putar agar rambut ikal memantul kembali.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Jumlah segmen per guide: <code>N_seg</code> menentukan panjang tiap ruas <code>L_seg = L_total / N_seg</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan minimal <code>8–16 segmen</code> untuk rambut panjang sebahu dan <code>4–6 segmen</code> untuk rambut pendek.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Rambut panjang <code>0,40 m</code> dengan <code>16 segmen</code> memiliki ruas <code>0,025 m</code> (<code>2,5 cm</code>); dengan <code>1.500</code> guide, total segmen yang diselesaikan adalah <code>24.000</code>. Latihan: Hitung total segmen untuk <code>2.000</code> guide dengan <code>12 segmen</code>.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada model rod 1d: stretch, bend, dan twist; rincian guide curves vs render strands telah ditutup pada Bab 7A, sedangkan kelanjutan menuju kekakuan akar-ke-ujung dan redaman frizz dibahas pada Bab 7C.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 7A (Guide Curves vs Render Strands) dan menjadi landasan langsung bagi Bab 7C (Kekakuan Akar-ke-Ujung dan Redaman Frizz). Sumber: Macklin et al. (2016), XPBD; SideFX Houdini Vellum Hair Documentation.</p>
<h4>Kesalahan umum</h4><p>Jangan memakai 3 segmen untuk rambut panjang karena lekukan patah seperti kawat kaku.</p>
</details>
<details>
<summary><h3>C. Kekakuan Akar-ke-Ujung dan Redaman Frizz</h3></summary>
<p><strong>Catatan:</strong> Profil kekakuan bertahap sepanjang kurva dari kulit kepala menuju ujung rambut.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengatur kurva bobot stiffness dan damping dari akar (<code>t = 0</code>) ke ujung (<code>t = 1</code>).</p>
<h4>Poin bahasan</h4><ul><li>Akar rambut harus kaku agar volume rambut tidak kempis menempel kulit kepala.</li><li>Ujung rambut lebih lentur agar merespons angin dan gerakan kepala.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kurva eksponensial sederhana: <code>k(t) = k_root × (1 - t)^p + k_tip</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Kunci 2 titik pertama di kulit kepala dengan pin keras, lalu turunkan kekakuan secara halus ke ujung.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Jika <code>k_root = 1,0</code>, <code>k_tip = 0,1</code>, dan <code>p = 2</code>, maka di tengah rambut (<code>t = 0,5</code>), <code>k(0,5) = 0,25 + 0,1 = 0,35</code>. Latihan: Hitung <code>k(0,25)</code> dengan rumus yang sama.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada kekakuan akar-ke-ujung dan redaman frizz; rincian model rod 1d: stretch, bend, dan twist telah ditutup pada Bab 7B, sedangkan kelanjutan menuju clumping, frizz, dan kolisi kepala/bahu dibahas pada Bab 7D.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 7B (Model Rod 1D: Stretch, Bend, dan Twist) dan menjadi landasan langsung bagi Bab 7D (Clumping, Frizz, dan Kolisi Kepala/Bahu). Sumber: Blender Manual (Hair Dynamics); Unreal Engine Groom Documentation.</p>
<h4>Kesalahan umum</h4><p>Kekakuan ujung sama besar dengan akar membuat rambut bergerak seperti helm plastik.</p>
</details>
<details>
<summary><h3>D. Clumping, Frizz, dan Kolisi Kepala/Bahu</h3></summary>
<p><strong>Catatan:</strong> Pengelompokan helai agar membentuk massa siluet serta resolusi tabrakan terhadap kulit.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengelola gaya kohesi antar guide (clump) dan radius kolisi di sekitar kepala dan leher.</p>
<h4>Poin bahasan</h4><ul><li>Clumping menyatukan beberapa helai berdekatan sehingga gerakan terlihat menyatu dan tidak kusut liar.</li><li>Radius kolisi rambut harus sedikit lebih besar dari kulit kepala untuk mencegah tusukan akar.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Gaya/target clump mengarah ke kurva induk dengan bobot interpolasi <code>c ∈ [0,1]</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan proxy SDF kepala-leher-bahu yang dihaluskan untuk kolisi rambut, lalu tambahkan frizz pada tahap render.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Menambah <code>margin = 3 mm</code> pada kolisi rambut sepanjang <code>15 cm</code> menjaga akar tetap bersih tanpa terlihat mengambang di kamera medium. Latihan: Sebutkan 2 alasan tidak memodelkan frizz mikro langsung di solver fisika.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada clumping, frizz, dan kolisi kepala/bahu; rincian kekakuan akar-ke-ujung dan redaman frizz telah ditutup pada Bab 7C, sedangkan kelanjutan menuju hair cards vs strand-based untuk game dibahas pada Bab 7E.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 7C (Kekakuan Akar-ke-Ujung dan Redaman Frizz) dan menjadi landasan langsung bagi Bab 7E (Hair Cards vs Strand-Based untuk Game). Sumber: Unreal Engine Groom Documentation; SideFX Houdini Vellum Hair Documentation.</p>
<h4>Kesalahan umum</h4><p>Menyertakan self-collision penuh antar seluruh helai render dapat memperpanjang waktu solve puluhan kali lipat.</p>
</details>
<details>
<summary><h3>E. Hair Cards vs Strand-Based untuk Game</h3></summary>
<p><strong>Catatan:</strong> Perbandingan performa simulasi rambut kartu poligon dan Alembic strand real-time.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih metode representasi dan simulasi rambut yang tepat berdasarkan target platform.</p>
<h4>Poin bahasan</h4><ul><li>Game seluler dan konsol generasi lama dominan memakai hair cards dengan rantai tulang fisika ringan.</li><li>PC/konsol modern mulai memakai strand-based groom (Unreal Groom) pada karakter utama.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Anggaran memori strand: <code>M = N_points × (3 × 4 B)</code> untuk posisi float32 saja.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan rantai tulang pegas (Spring/AnimDynamics) untuk hair cards di game, dan cache Alembic untuk cutscene.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: <code>50.000</code> helai dengan rata-rata <code>12 titik</code> = <code>600.000 titik</code>; menyimpan posisi float32 satu frame saja memerlukan <code>7,2 MB</code>. Latihan: Hitung ukuran memori posisi untuk <code>20.000</code> helai × <code>10 titik</code>.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada hair cards vs strand-based untuk game; rincian clumping, frizz, dan kolisi kepala/bahu telah ditutup pada Bab 7D, sedangkan kelanjutan menuju representasi pose, kecepatan sudut, dan tensor inersia dibahas pada Bab 8A.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 7D (Clumping, Frizz, dan Kolisi Kepala/Bahu) dan menjadi landasan langsung bagi Bab 8A (Representasi Pose, Kecepatan Sudut, dan Tensor Inersia). Sumber: Unreal Engine Groom & Chaos Documentation.</p>
<h4>Kesalahan umum</h4><p>Jangan menaruh ribuan rantai tulang independen untuk hair cards pada karakter NPC latar belakang.</p>
</details>
</details>
<details>
<summary><h2>Bab 8: Dinamika Rigid Body: Massa, Inersia, dan Tumpukan</h2></summary>
<p><strong>Catatan:</strong> Membahas hukum Euler-Newton benda tegar, tensor inersia, impuls tabrakan dengan restitusi, solver kendala/constraint, dan sleeping.</p>
<details>
<summary><h3>A. Representasi Pose, Kecepatan Sudut, dan Tensor Inersia</h3></summary>
<p><strong>Catatan:</strong> Deskripsi enam derajat kebebasan (6 DOF) benda tegar beserta distribusi massa rotasinya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung posisi pusat massa, orientasi quaternion, dan momen inersia bentuk primitif.</p>
<h4>Poin bahasan</h4><ul><li>Rigid body tidak berubah bentuk sehingga hanya menyimpan posisi, orientasi, kecepatan linier, dan kecepatan sudut.</li><li>Tensor inersia <code>I</code> menentukan seberapa sulit benda diputar pada tiap sumbu lokal.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Balok pejal <code>m, w, h, d</code>: <code>I_x = (1/12) m (h² + d²)</code>; bola pejal: <code>I = (2/5) m r²</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Simpan <code>I_body⁻¹</code> pada ruang lokal dan transformasikan ke ruang dunia via <code>R I_body⁻¹ Rᵀ</code> tiap langkah.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Balok pejal <code>m = 6 kg</code> dengan <code>h = 1 m</code>, <code>d = 2 m</code> memiliki <code>I_x = 0,5 × (1 + 4) = 2,5 kg·m²</code>. Latihan: Hitung momen inersia bola pejal bermassa <code>5 kg</code> dan jari-jari <code>0,4 m</code>.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada representasi pose, kecepatan sudut, dan tensor inersia; rincian hair cards vs strand-based untuk game telah ditutup pada Bab 7E, sedangkan kelanjutan menuju impuls tabrakan dan koefisien restitusi dibahas pada Bab 8B.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 7E (Hair Cards vs Strand-Based untuk Game) dan menjadi landasan langsung bagi Bab 8B (Impuls Tabrakan dan Koefisien Restitusi). Sumber: Erleben et al. (2005), Physics-Based Animation.</p>
<h4>Kesalahan umum</h4><p>Jangan memutar orientasi dengan matriks Euler langsung saat kecepatan sudut tinggi untuk menghindari gimbal lock.</p>
</details>
<details>
<summary><h3>B. Impuls Tabrakan dan Koefisien Restitusi</h3></summary>
<p><strong>Catatan:</strong> Penyelesaian pantulan instan dua benda tegar yang bertumbukan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung besaran impuls normal <code>j</code> menggunakan koefisien restitusi <code>e</code>.</p>
<h4>Poin bahasan</h4><ul><li>Koefisien <code>e = 0</code> berarti tumbukan tak elastis (menempel); <code>e = 1</code> elastis sempurna (memantul penuh).</li><li>Impuls mengubah kecepatan linier dan kecepatan sudut secara serentak di titik kontak.</li></ul>
<h4>Definisi &amp; notasi</h4><p><code>j = -(1 + e) (v_rel · n) / (m_A⁻¹ + m_B⁻¹ + [(I_A⁻¹(r_A×n))×r_A + (I_B⁻¹(r_B×n))×r_B] · n)</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Evaluasi kecepatan relatif di titik kontak, hitung <code>j</code> positif, lalu terapkan ke kedua benda.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk tumbukan sentral 1D (tanpa rotasi) dua bola sama besar <code>m = 2 kg</code>, bola A <code>v = 4 m/s</code> menabrak bola B diam dengan <code>e = 0,5</code> (dengan normal kontak <code>n</code> mengarah dari bola A ke B sehingga <code>v_rel · n = -4 m/s</code>): penyebut <code>0,5 + 0,5 = 1,0</code>, sehingga <code>j = -1,5 × (-4) / 1 = 6 N·s</code>. Latihan: Hitung kecepatan baru kedua bola sesudah tumbukan.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada impuls tabrakan dan koefisien restitusi; rincian representasi pose, kecepatan sudut, dan tensor inersia telah ditutup pada Bab 8A, sedangkan kelanjutan menuju bentuk collider: primitif, convex hull, dan compound dibahas pada Bab 8C.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 8A (Representasi Pose, Kecepatan Sudut, dan Tensor Inersia) dan menjadi landasan langsung bagi Bab 8C (Bentuk Collider: Primitif, Convex Hull, dan Compound). Sumber: Erleben et al. (2005), Physics-Based Animation.</p>
<h4>Kesalahan umum</h4><p>Nilai <code>e > 1</code> menciptakan energi baru dari ketiadaan sehingga benda memantul makin tinggi tanpa henti.</p>
</details>
<details>
<summary><h3>C. Bentuk Collider: Primitif, Convex Hull, dan Compound</h3></summary>
<p><strong>Catatan:</strong> Pemilihan geometri tumbukan stabil yang meminimalkan beban narrow-phase.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membandingkan performa dan akurasi box/sphere, convex hull, compound shape, dan mesh cekung.</p>
<h4>Poin bahasan</h4><ul><li>Primitif analitis (box, sphere, capsule) paling cepat dan bebas artefak sisi tajam.</li><li>Mesh segitiga cekung (concave) umumnya hanya boleh dipakai untuk collider statis.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Jumlah simpul convex hull game biasanya dijaga di kisaran <code>16–64</code> simpul per objek.</p>
<h4>Rumus &amp; prosedur</h4><p>Pecah objek cekung dinamis (seperti kursi atau gerbang) menjadi gabungan beberapa kotak/convex hull.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Kursi kayu dinamis disusun dari <code>1</code> kotak dudukan + <code>1</code> kotak sandaran + <code>4</code> kotak kaki (<code>6 primitif</code>), jauh lebih stabil daripada mesh render <code>4.500</code> segitiga. Latihan: Rancang compound collider untuk bentuk huruf L.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada bentuk collider: primitif, convex hull, dan compound; rincian impuls tabrakan dan koefisien restitusi telah ditutup pada Bab 8B, sedangkan kelanjutan menuju stabilitas tumpukan (stacking) dan constraint joint dibahas pada Bab 8D.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 8B (Impuls Tabrakan dan Koefisien Restitusi) dan menjadi landasan langsung bagi Bab 8D (Stabilitas Tumpukan (Stacking) dan Constraint Joint). Sumber: Unity Physics / Unreal Engine Chaos Documentation.</p>
<h4>Kesalahan umum</h4><p>Jangan mengaktifkan concave trimesh dinamis pada tumpukan berat karena memicu getaran dan tunneling.</p>
</details>
<details>
<summary><h3>D. Stabilitas Tumpukan (Stacking) dan Constraint Joint</h3></summary>
<p><strong>Catatan:</strong> Penanganan tumpukan kotak tinggi dan sambungan engsel/bola-soket.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengatur jumlah iterasi solver impuls, warm-starting, dan batas sudut sendi.</p>
<h4>Poin bahasan</h4><ul><li>Sequential Impulse Solver memperbaiki kontak berulang kali hingga kecepatan penetrasi menuju nol.</li><li>Joint (hinge, ball-socket, slider) membatasi derajat kebebasan relatif dua rigid body.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Sendi engsel (hinge) menyisakan <code>1 DOF</code> rotasi dari <code>6 DOF</code> awal (mengunci 5 DOF).</p>
<h4>Rumus &amp; prosedur</h4><p>Aktifkan <em>warm starting</em> agar impuls tumpukan frame sebelumnya digunakan sebagai tebakan awal frame baru.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Menara <code>10</code> balok bertumpuk dengan massa atas-ke-bawah seragam (rasio <code>1:1</code>) jauh lebih stabil daripada balok <code>100 kg</code> di atas balok <code>1 kg</code> (rasio <code>100:1</code>). Latihan: Sebutkan 2 cara meredam getaran tumpukan tinggi.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada stabilitas tumpukan (stacking) dan constraint joint; rincian bentuk collider: primitif, convex hull, dan compound telah ditutup pada Bab 8C, sedangkan kelanjutan menuju sleeping, activation, dan deaktivasi awal dibahas pada Bab 8E.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 8C (Bentuk Collider: Primitif, Convex Hull, dan Compound) dan menjadi landasan langsung bagi Bab 8E (Sleeping, Activation, dan Deaktivasi Awal). Sumber: Erleben et al. (2005), Physics-Based Animation.</p>
<h4>Kesalahan umum</h4><p>Rasio massa ekstrem di atas <code>10:1</code> pada tumpukan/sendi menyebabkan objek bawah tergencet dan melompat.</p>
</details>
<details>
<summary><h3>E. Sleeping, Activation, dan Deaktivasi Awal</h3></summary>
<p><strong>Catatan:</strong> Penghematan CPU dengan menidurkan benda tegar yang sudah berhenti bergerak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan ambang kecepatan linier/sudut dan timer tidur sebelum simulasi kembali statis.</p>
<h4>Poin bahasan</h4><ul><li>Benda yang tidur tidak lagi dievaluasi di solver hingga terkena impuls dari benda aktif.</li><li>Fitur <em>start asleep</em> penting untuk menara bangunan sebelum dihantam proyektil.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Tidur bila <code>|v| < v_min</code> dan <code>|ω| < ω_min</code> selama <code>t ≥ t_sleep</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Setel ambang tidur ketat (mis. <code>0,05 m/s</code> dan <code>0,05 rad/s</code> selama <code>0,5 s</code>) untuk adegan kehancuran.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Dari <code>500</code> batu bata, jika <code>420</code> sudah tidur dan hanya <code>80</code> aktif, beban evaluasi solver turun <code>84%</code>. Latihan: Hitung persentase penghematan bila <code>375</code> dari <code>500</code> bata sedang tidur.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada sleeping, activation, dan deaktivasi awal; rincian stabilitas tumpukan (stacking) dan constraint joint telah ditutup pada Bab 8D, sedangkan kelanjutan menuju pre-fracture voronoi dan pengelompokan pecahan dibahas pada Bab 9A.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 8D (Stabilitas Tumpukan (Stacking) dan Constraint Joint) dan menjadi landasan langsung bagi Bab 9A (Pre-Fracture Voronoi dan Pengelompokan Pecahan). Sumber: Unreal Engine Chaos Documentation; SideFX Houdini RBD Documentation.</p>
<h4>Kesalahan umum</h4><p>Ambang tidur terlalu besar menghentikan benda yang sedang menggelinding pelan secara mendadak.</p>
</details>
</details>
<details>
<summary><h2>Bab 9: Destruksi (Fracture) dan Soft Body</h2></summary>
<p><strong>Catatan:</strong> Membahas pemecahan Voronoi, glue/cone-twist constraints, aktivasi bertahap, serta model elastis soft body (tetrahedral/pressure).</p>
<details>
<summary><h3>A. Pre-Fracture Voronoi dan Pengelompokan Pecahan</h3></summary>
<p><strong>Catatan:</strong> Pemisahan geometri utuh menjadi kepingan cembung siap simulasi kehancuran.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Merancang pola titik sebar (scatter) Voronoi agar retakan tampak alami di area benturan.</p>
<h4>Poin bahasan</h4><ul><li>Sel Voronoi membagi ruang berdasarkan jarak terdekat ke titik benih.</li><li>Kerapatan titik benih tinggi di dekat titik tumbukan menghasilkan serpihan kecil lebih realistis.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Jarak sebar lokal diperkecil di sekitar dampak agar jumlah pecahan per satuan volume meningkat.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan pemetaan tekstur internal (inside UVs) pada bidang belahan baru agar bagian dalam tembok tidak terlihat datar.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Dinding beton dibagi menjadi <code>300</code> kepingan utama; <code>200</code> kepingan terkonsentrasi di radius <code>1 m</code> sekitar ledakan dan <code>100</code> sisanya di tepi dinding. Latihan: Jelaskan keuntungan memisahkan <em>proxy fracture</em> dari mesh render ber-bevel.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada pre-fracture voronoi dan pengelompokan pecahan; rincian sleeping, activation, dan deaktivasi awal telah ditutup pada Bab 8E, sedangkan kelanjutan menuju glue constraints dan pelepasan bertahap dibahas pada Bab 9B.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 8E (Sleeping, Activation, dan Deaktivasi Awal) dan menjadi landasan langsung bagi Bab 9B (Glue Constraints dan Pelepasan Bertahap). Sumber: SideFX Houdini RBD Destruction Documentation.</p>
<h4>Kesalahan umum</h4><p>Jangan menyebar titik benih seragam sempurna karena pecahan tampak seperti pola ubin keramik buatan.</p>
</details>
<details>
<summary><h3>B. Glue Constraints dan Pelepasan Bertahap</h3></summary>
<p><strong>Catatan:</strong> Pengikatan pecahan agar tetap menyatu seperti benda utuh hingga gaya dampak cukup besar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengonfigurasi kekuatan rekat (glue strength) berdasarkan luas bidang temu antar kepingan.</p>
<h4>Poin bahasan</h4><ul><li>Tanpa glue constraint, dinding retak akan langsung runtuh oleh gravitasi sendiri sebelum ditabrak.</li><li>Propagasi gelombang kejut memecahkan ikatan lokal lebih dulu lalu menyebar.</li></ul>
<h4>Definisi &amp; notasi</h4><p><code>S_glue = σ_bahan × A_kontak</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Putus glue constraint di dalam radius impuls tumbukan terlebih dahulu, lalu biarkan momentum sisa merobohkan bagian atas.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Jika kuat rekat beton <code>500 N/m²</code> dan bidang kontak dua kepingan seluas <code>0,04 m²</code>, maka kekuatan glue-nya <code>20 N</code>. Latihan: Hitung kuat rekat jika luas bidang kontak <code>0,12 m²</code>.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada glue constraints dan pelepasan bertahap; rincian pre-fracture voronoi dan pengelompokan pecahan telah ditutup pada Bab 9A, sedangkan kelanjutan menuju secondary debris dan integrasi debu awal dibahas pada Bab 9C.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 9A (Pre-Fracture Voronoi dan Pengelompokan Pecahan) dan menjadi landasan langsung bagi Bab 9C (Secondary Debris dan Integrasi Debu Awal). Sumber: SideFX Houdini RBD Destruction Documentation; Unreal Engine Chaos Destruction.</p>
<h4>Kesalahan umum</h4><p>Nilai kekuatan glue seragam terlalu tinggi menyebabkan seluruh dinding jatuh utuh seperti satu batu bata raksasa.</p>
</details>
<details>
<summary><h3>C. Secondary Debris dan Integrasi Debu Awal</h3></summary>
<p><strong>Catatan:</strong> Penambahan serpihan kecil otomatis saat kepingan besar saling bergesekan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menggunakan kecepatan sudut dan lokasi kontak pecahan besar sebagai sumber emitter debris.</p>
<h4>Poin bahasan</h4><ul><li>Skala kehancuran terbaca jauh lebih meyakinkan bila disertai serpihan halus dan debu.</li><li>Serpihan sekunder biasanya tidak perlu saling bertabrakan penuh (cukup ke lantai/kepingan besar).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Laju emisi proporsional dengan impuls kontak di atas ambang <code>j_min</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Simpan daftar titik tumbukan dari cache RBD utama untuk memicu sistem partikel serpihan terpisah.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Satu ledakan menghasilkan <code>250</code> pecahan besar di RBD utama dan memicu <code>5.000</code> serpihan ringan sebagai sistem partikel sekunder tanpa memperlambat solver RBD. Latihan: Sebutkan 2 alasan memisahkan solver debris dari solver dinding utama.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada secondary debris dan integrasi debu awal; rincian glue constraints dan pelepasan bertahap telah ditutup pada Bab 9B, sedangkan kelanjutan menuju soft body: pressure/volume constraints dibahas pada Bab 9D.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 9B (Glue Constraints dan Pelepasan Bertahap) dan menjadi landasan langsung bagi Bab 9D (Soft Body: Pressure/Volume Constraints). Sumber: SideFX Houdini RBD Documentation.</p>
<h4>Kesalahan umum</h4><p>Jangan membiarkan ribuan kerikil mikro ikut menghitung kolisi dengan seluruh glue constraint dinding.</p>
</details>
<details>
<summary><h3>D. Soft Body: Pressure/Volume Constraints</h3></summary>
<p><strong>Catatan:</strong> Simulasi objek elastis berongga seperti balon, bola karet, atau bantal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjaga volume tertutup mesh dengan gaya tekanan internal atau constraint volume global.</p>
<h4>Poin bahasan</h4><ul><li>Cloth murni akan langsung kempis rata saat kehilangan dukungan.</li><li>Constraint volume menghitung volume bertanda dari segitiga permukaan dan mendorong vertex keluar jika menyusut.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Volume bertanda mesh tertutup: <code>V = (1/6) Σ (p_1 · (p_2 × p_3))</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Kombinasikan constraint jarak dan tekuk kain dengan satu volume constraint global (<code>V_target = V_0</code>).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Bola karet berjari-jari <code>0,20 m</code> memiliki volume awal <code>(4/3)π(0,20)³ ≈ 0,0335 m³</code>; jika tertekan hingga <code>0,0300 m³</code>, galat volume adalah <code>-0,0035 m³</code> (<code>-10,4%</code>). Latihan: Hitung volume awal bola berjari-jari <code>0,15 m</code>.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada soft body: pressure/volume constraints; rincian secondary debris dan integrasi debu awal telah ditutup pada Bab 9C, sedangkan kelanjutan menuju tetrahedral mesh dan deformasi kenyal (fem ringan) dibahas pada Bab 9E.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 9C (Secondary Debris dan Integrasi Debu Awal) dan menjadi landasan langsung bagi Bab 9E (Tetrahedral Mesh dan Deformasi Kenyal (FEM Ringan)). Sumber: Müller et al. (2007), Position Based Dynamics; Macklin et al. (2016), XPBD.</p>
<h4>Kesalahan umum</h4><p>Pastikan seluruh normal segitiga menghadap keluar dan mesh tertutup rapat (watertight) sebelum menghitung volume.</p>
</details>
<details>
<summary><h3>E. Tetrahedral Mesh dan Deformasi Kenyal (FEM Ringan)</h3></summary>
<p><strong>Catatan:</strong> Representasi volume padat untuk daging, jeli, ban, dan bantalan empuk.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membangun jaring tetrahedron di dalam mesh permukaan untuk mempertahankan bentuk padat.</p>
<h4>Poin bahasan</h4><ul><li>Constraint volume permukaan saja sulit menahan puntiran lokal di bagian dalam objek.</li><li>Tetrahedral mesh menambah strut internal dan constraint volume per elemen tetra.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Volume satu tetrahedron dengan simpul <code>p_0, p_1, p_2, p_3</code>: <code>V_t = (1/6) |(p_1-p_0) · ((p_2-p_0) × (p_3-p_0))|</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Isi mesh permukaan dengan tetrahedron kasar, simulasikan jaringan tetra, lalu ikat mesh render ke dalamnya.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah objek berisi <code>4.000</code> tetrahedron masing-masing menyimpan <code>4</code> indeks int32 sehingga array indeks elemen hanya berukuran <code>4.000 × 16 B = 64 KB</code>. Latihan: Hitung ukuran array indeks untuk <code>12.500</code> tetrahedron.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada tetrahedral mesh dan deformasi kenyal (fem ringan); rincian soft body: pressure/volume constraints telah ditutup pada Bab 9D, sedangkan kelanjutan menuju atribut dan siklus hidup partikel dibahas pada Bab 10A.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 9D (Soft Body: Pressure/Volume Constraints) dan menjadi landasan langsung bagi Bab 10A (Atribut dan Siklus Hidup Partikel). Sumber: Erleben et al. (2005), Physics-Based Animation; SideFX Houdini Vellum Tetrahedral.</p>
<h4>Kesalahan umum</h4><p>Jangan memakai tetrahedron bervolume mendekati nol (degenerate) karena menyebabkan pembagian nol di solver elastis.</p>
</details>
</details>
<details>
<summary><h2>Bab 10: Sistem Partikel (Particle Systems): Emisi dan Gaya</h2></summary>
<p><strong>Catatan:</strong> Membahas siklus hidup partikel, bentuk emitter, medan gaya (angin, vorteks, turbulensi), tabrakan sederhana, dan manajemen memori.</p>
<details>
<summary><h3>A. Atribut dan Siklus Hidup Partikel</h3></summary>
<p><strong>Catatan:</strong> Struktur data ringkas per partikel: posisi, kecepatan, umur, massa, dan status hidup.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Merancang atribut minimal dan kurva usia untuk efek percikan, debu, daun, atau salju.</p>
<h4>Poin bahasan</h4><ul><li>Partikel diperlakukan sebagai titik ringan tanpa matriks orientasi penuh bila tidak diperlukan.</li><li>Atribut <code>age / life</code> (<code>0→1</code>) mengendalikan ukuran, warna, dan gaya redaman sepanjang waktu.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Jumlah partikel steady-state: <code>N_max = rate × life_avg</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan variasi acak terkendali pada umur dan kecepatan awal agar emisi tidak terlihat seperti semprotan mekanis.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Emitter dengan laju <code>400 partikel/s</code> dan umur rata-rata <code>2,5 s</code> stabil di kisaran <code>1.000</code> partikel aktif. Latihan: Hitung <code>N_max</code> untuk laju <code>1.200 partikel/s</code> dan umur <code>3,2 s</code>.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada atribut dan siklus hidup partikel; rincian tetrahedral mesh dan deformasi kenyal (fem ringan) telah ditutup pada Bab 9E, sedangkan kelanjutan menuju emitter titik, permukaan, volume, dan subframe emission dibahas pada Bab 10B.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 9E (Tetrahedral Mesh dan Deformasi Kenyal (FEM Ringan)) dan menjadi landasan langsung bagi Bab 10B (Emitter Titik, Permukaan, Volume, dan Subframe Emission). Sumber: Erleben et al. (2005), Physics-Based Animation; Unreal Engine Niagara Documentation.</p>
<h4>Kesalahan umum</h4><p>Laju emisi terlalu besar dengan umur panjang menghabiskan memori tanpa menambah kejelasan visual.</p>
</details>
<details>
<summary><h3>B. Emitter Titik, Permukaan, Volume, dan Subframe Emission</h3></summary>
<p><strong>Catatan:</strong> Menghindari pola bergaris patah (stepping) saat emitter bergerak cepat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan interpolasi posisi emitter di antara frame saat melahirkan partikel.</p>
<h4>Poin bahasan</h4><ul><li>Jika emitter hanya melahirkan partikel di posisi tiap frame, asap/api akan tampak seperti titik-titik terputus.</li><li>Subframe emission menyebar waktu lahir sepanjang segmen lintasan <code>x_n → x_{n+1}</code>.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk partikel ke-<code>i</code> dengan faktor acak <code>u ∈ [0,1]</code>: <code>x_birth = lerp(x_n, x_{n+1}, u)</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Aktifkan interpolasi posisi emitter dan kecepatan bawaan (inherit velocity) untuk efek jejak roket atau obor.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Obor bergerak <code>0,60 m/frame</code> dan melahirkan <code>20 partikel/frame</code>; dengan subframe emission, jarak rata-rata antar titik lahir turun dari <code>0,60 m</code> menjadi <code>0,03 m</code>. Latihan: Hitung jarak rata-rata jika lahir <code>50 partikel/frame</code> pada perpindahan <code>0,50 m</code>.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada emitter titik, permukaan, volume, dan subframe emission; rincian atribut dan siklus hidup partikel telah ditutup pada Bab 10A, sedangkan kelanjutan menuju medan gaya: gravitasi, drag, wind, dan curl noise dibahas pada Bab 10C.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 10A (Atribut dan Siklus Hidup Partikel) dan menjadi landasan langsung bagi Bab 10C (Medan Gaya: Gravitasi, Drag, Wind, dan Curl Noise). Sumber: Unreal Engine Niagara Documentation; SideFX Houdini POPs.</p>
<h4>Kesalahan umum</h4><p>Tanpa inherit velocity, asap dari kendaraan melaju terasa kaku tertinggal di garis lurus.</p>
</details>
<details>
<summary><h3>C. Medan Gaya: Gravitasi, Drag, Wind, dan Curl Noise</h3></summary>
<p><strong>Catatan:</strong> Kombinasi gaya deterministik dan prosedural untuk gerak organik bebas divergensi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan gaya drag serta medan turbulensi <em>curl noise</em> agar partikel berputar alami.</p>
<h4>Poin bahasan</h4><ul><li>Noise vektor biasa dapat menumpuk partikel secara tak wajar di titik konvergensi.</li><li>Curl noise (<code>∇ × ψ</code>) bersifat bebas divergensi sehingga menyerupai pusaran udara asli.</li></ul>
<h4>Definisi &amp; notasi</h4><p><code>v_{n+1} = v_n + (g + F_ext / m) Δt</code>; redaman eksponensial: <code>v ← v × exp(-k_drag Δt)</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Lapisi angin dominan berarah dengan curl noise frekuensi ganda (besar untuk arus utama, kecil untuk detail).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Partikel berkecepatan <code>10 m/s</code> dengan <code>k_drag = 0,5 s⁻¹</code> selama <code>Δt = 0,2 s</code> mengalami faktor <code>exp(-0,1) ≈ 0,9048</code> sehingga kecepatan menjadi <code>9,05 m/s</code>. Latihan: Hitung kecepatan setelah <code>0,4 s</code> dari kondisi awal sama.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada medan gaya: gravitasi, drag, wind, dan curl noise; rincian emitter titik, permukaan, volume, dan subframe emission telah ditutup pada Bab 10B, sedangkan kelanjutan menuju kolisi partikel, restitusi, dan event spawn dibahas pada Bab 10D.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 10B (Emitter Titik, Permukaan, Volume, dan Subframe Emission) dan menjadi landasan langsung bagi Bab 10D (Kolisi Partikel, Restitusi, dan Event Spawn). Sumber: Bridson (2015), Fluid Simulation for Computer Graphics, ed. 2.</p>
<h4>Kesalahan umum</h4><p>Menumpuk terlalu banyak gaya besar tanpa drag menyebabkan kecepatan partikel terus naik melampaui batas.</p>
</details>
<details>
<summary><h3>D. Kolisi Partikel, Restitusi, dan Event Spawn</h3></summary>
<p><strong>Catatan:</strong> Respons tabrakan partikel ringan serta pemicuan percikan sekunder saat mendarat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengonfigurasi aturan bounce, slide, atau kill saat partikel menyentuh collider.</p>
<h4>Poin bahasan</h4><ul><li>Sebagian besar efek tidak memerlukan kolisi antar partikel (cukup partikel terhadap lingkungan).</li><li>Event spawn melahirkan cipratan baru tepat di lokasi benturan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kecepatan pantul: <code>v' = v_t - e (v · n) n</code> dengan komponen tangensial <code>v_t</code> teredam gesekan.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan event <em>Kill + Spawn</em> untuk efek tetesan hujan yang berubah menjadi riak kecil saat menyentuh lantai.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Percikan api jatuh dengan komponen normal <code>-6 m/s</code> dan <code>e = 0,4</code> memantul dengan komponen normal <code>+2,4 m/s</code>. Latihan: Hitung kecepatan normal pantul jika <code>e = 0,65</code>.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada kolisi partikel, restitusi, dan event spawn; rincian medan gaya: gravitasi, drag, wind, dan curl noise telah ditutup pada Bab 10C, sedangkan kelanjutan menuju simulasi partikel berbasis gpu dan anggaran memori dibahas pada Bab 10E.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 10C (Medan Gaya: Gravitasi, Drag, Wind, dan Curl Noise) dan menjadi landasan langsung bagi Bab 10E (Simulasi Partikel Berbasis GPU dan Anggaran Memori). Sumber: Unreal Engine Niagara Documentation; Unity VFX Graph.</p>
<h4>Kesalahan umum</h4><p>Jangan lupa membatasi jumlah event spawn turunan agar satu tabrakan tidak memicu ledakan rekursif.</p>
</details>
<details>
<summary><h3>E. Simulasi Partikel Berbasis GPU dan Anggaran Memori</h3></summary>
<p><strong>Catatan:</strong> Pemanfaatan compute shader dan struktur SoA (Structure of Arrays) untuk jutaan titik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung kebutuhan VRAM dan memilih CPU vs GPU simulation secara tepat.</p>
<h4>Poin bahasan</h4><ul><li>GPU particle sangat unggul untuk efek visual murni (ribuan hingga jutaan titik paralel).</li><li>CPU particle lebih cocok bila hasil harus memengaruhi logika permainan (gameplay collision/damage).</li></ul>
<h4>Definisi &amp; notasi</h4><p>VRAM per partikel (posisi 12 B + kecepatan 12 B + umur/hidup 8 B + warna 16 B = <code>48 B</code>).</p>
<h4>Rumus &amp; prosedur</h4><p>Kemas atribut dalam buffer padat float4 di GPU agar akses memori koalesen dan hemat bandwidth.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: <code>500.000</code> partikel aktif × <code>48 B</code> memerlukan <code>24.000.000 B</code> (<code>24,0 MB</code> desimal) per buffer; dengan <em>double buffering</em> total VRAM <code>48,0 MB</code>. Latihan: Hitung total VRAM double-buffered untuk <code>1.000.000</code> partikel dengan ukuran <code>64 B/partikel</code>.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada simulasi partikel berbasis gpu dan anggaran memori; rincian kolisi partikel, restitusi, dan event spawn telah ditutup pada Bab 10D, sedangkan kelanjutan menuju konsep lagrangian vs eulerian pada fluida dibahas pada Bab 11A.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 10D (Kolisi Partikel, Restitusi, dan Event Spawn) dan menjadi landasan langsung bagi Bab 11A (Konsep Lagrangian vs Eulerian pada Fluida). Sumber: Unity VFX Graph Documentation; Unreal Engine Niagara Documentation.</p>
<h4>Kesalahan umum</h4><p>Menjalankan jutaan partikel tanpa culling jarak pandang memboroskan overdraw shader meski berada di luar kamera.</p>
</details>
</details>
<details>
<summary><h2>Bab 11: Pengantar Fluida SPH (Smoothed Particle Hydrodynamics)</h2></summary>
<p><strong>Catatan:</strong> Membedah konsep kernel penghalusan SPH, estimasi densitas, gaya tekanan dan viskositas, kondisi batas, serta rekonstruksi permukaan.</p>
<details>
<summary><h3>A. Konsep Lagrangian vs Eulerian pada Fluida</h3></summary>
<p><strong>Catatan:</strong> Perbandingan pendekatan partikel bergerak (SPH) dan grid statis (Eulerian/FLIP).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih representasi fluida yang tepat untuk cipratan air kecil, sungai, atau asap.</p>
<h4>Poin bahasan</h4><ul><li>Pendekatan Lagrangian melacak paket fluida sebagai partikel sehingga cocok untuk percikan bebas dan domain luas.</li><li>Pendekatan Eulerian menggunakan grid tetap sehingga ideal untuk volume asap atau api terkurung.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Turunan material: <code>D/Dt = ∂/∂t + u · ∇</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Pilih SPH untuk percikan air kecil/interaktif dan FLIP/grid (Houdini/Mantaflow) untuk ombak atau asap berskala besar.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Volume cairan seluas <code>1 × 1 × 1 m</code> dengan spasi partikel <code>0,05 m</code> memuat <code>20³ = 8.000</code> partikel (<code>0,125 L/partikel</code>). Latihan: Hitung jumlah partikel bila spasi diperhalus ke <code>0,025 m</code>.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada konsep lagrangian vs eulerian pada fluida; rincian simulasi partikel berbasis gpu dan anggaran memori telah ditutup pada Bab 10E, sedangkan kelanjutan menuju kernel penghalusan dan estimasi densitas dibahas pada Bab 11B.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 10E (Simulasi Partikel Berbasis GPU dan Anggaran Memori) dan menjadi landasan langsung bagi Bab 11B (Kernel Penghalusan dan Estimasi Densitas). Sumber: Bridson (2015), Fluid Simulation for Computer Graphics, ed. 2.</p>
<h4>Kesalahan umum</h4><p>Menyamakan ukuran partikel terlalu kasar pada gelas minum membuat air tampak seperti kelereng besar.</p>
</details>
<details>
<summary><h3>B. Kernel Penghalusan dan Estimasi Densitas</h3></summary>
<p><strong>Catatan:</strong> Perhitungan massa jenis lokal menggunakan fungsi bobot radius <code>h</code> (Poly6).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengestimasi densitas partikel <code>ρ_i</code> dari seluruh tetangga di dalam radius dukungan <code>h</code>.</p>
<h4>Poin bahasan</h4><ul><li>SPH menginterpolasi besaran kontinu dari partikel diskrit memakai fungsi kernel simetris.</li><li>Spatial hashing wajib dipakai agar pencarian tetangga berjalan mendekati <code>O(N)</code>.</li></ul>
<h4>Definisi &amp; notasi</h4><p><code>ρ_i = Σ_j m_j W(r_i - r_j, h)</code>; Poly6 3D: <code>W = (315 / 64πh⁹)(h² - r²)³</code> untuk <code>r ≤ h</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Simpan tetangga per sel grid berukuran <code>h</code> sehingga hanya 27 sel (<code>3×3×3</code>) yang perlu diperiksa.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Jika 1 partikel memiliki rata-rata <code>20</code> tetangga dalam radius <code>h</code> pada total <code>50.000</code> partikel, jumlah evaluasi kernel adalah <code>1.000.000</code> per substep dibanding <code>2,5 miliar</code> uji naif. Latihan: Jelaskan mengapa ukuran sel spatial hash idealnya sama dengan <code>h</code>.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada kernel penghalusan dan estimasi densitas; rincian konsep lagrangian vs eulerian pada fluida telah ditutup pada Bab 11A, sedangkan kelanjutan menuju gaya tekanan, viskositas, dan persamaan gas ideal dibahas pada Bab 11C.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 11A (Konsep Lagrangian vs Eulerian pada Fluida) dan menjadi landasan langsung bagi Bab 11C (Gaya Tekanan, Viskositas, dan Persamaan Gas Ideal). Sumber: Müller, Charypar & Gross (2003), Particle-Based Fluid Simulation for Interactive Applications.</p>
<h4>Kesalahan umum</h4><p>Memilih <code>h</code> terlalu kecil menyebabkan partikel kehilangan tetangga dan menghasilkan densitas berlubang.</p>
</details>
<details>
<summary><h3>C. Gaya Tekanan, Viskositas, dan Persamaan Gas Ideal</h3></summary>
<p><strong>Catatan:</strong> Penerjemahan kelebihan densitas menjadi gaya tolak tekanan serta gesekan antar lapisan cairan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung gaya tekanan memakai kernel <em>Spiky</em> dan viskositas memakai kernel <em>Viscosity Laplacian</em>.</p>
<h4>Poin bahasan</h4><ul><li>Persamaan keadaan Tait/gas ideal mengaitkan tekanan <code>p</code> dengan selisih <code>ρ - ρ_0</code>.</li><li>Kernel Poly6 memiliki gradien nol di pusat sehingga gaya tekanan wajib memakai kernel Spiky.</li></ul>
<h4>Definisi &amp; notasi</h4><p><code>p_i = k_s (ρ_i - ρ_0)</code>; <code>F_press = -Σ_j m_j ((p_i + p_j)/(2ρ_j)) ∇W_spiky</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Tambahkan gaya tekanan, viskositas (mengurangi perbedaan kecepatan tetangga), dan tegangan permukaan sesuai jenis cairan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk air (<code>ρ_0 = 1.000 kg/m³</code>) dengan <code>k_s = 200</code> dan densitas lokal <code>1.050 kg/m³</code>, tekanan yang timbul adalah <code>200 × 50 = 10.000 Pa</code>. Latihan: Hitung tekanan bila <code>ρ = 1.020 kg/m³</code> dan <code>k_s = 150</code>.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada gaya tekanan, viskositas, dan persamaan gas ideal; rincian kernel penghalusan dan estimasi densitas telah ditutup pada Bab 11B, sedangkan kelanjutan menuju stabilitas sph dan syarat cfl (courant-friedrichs-lewy) dibahas pada Bab 11D.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 11B (Kernel Penghalusan dan Estimasi Densitas) dan menjadi landasan langsung bagi Bab 11D (Stabilitas SPH dan Syarat CFL (Courant-Friedrichs-Lewy)). Sumber: Müller, Charypar & Gross (2003), Particle-Based Fluid Simulation for Interactive Applications.</p>
<h4>Kesalahan umum</h4><p>Nilai <code>k_s</code> terlalu rendah membuat cairan terlihat kenyal dan mudah terkompresi seperti busa.</p>
</details>
<details>
<summary><h3>D. Stabilitas SPH dan Syarat CFL (Courant-Friedrichs-Lewy)</h3></summary>
<p><strong>Catatan:</strong> Pembatasan ukuran timestep agar partikel tidak melompat melampaui satu radius interaksi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan batas timestep maksimum dari kecepatan fluida tertinggi dan parameter <code>h</code>.</p>
<h4>Poin bahasan</h4><ul><li>Timestep SPH standar jauh lebih kecil daripada simulasi kain atau rigid body.</li><li>Kondisi CFL menjaga informasi tekanan tidak melewati sel grid dalam satu langkah.</li></ul>
<h4>Definisi &amp; notasi</h4><p><code>Δt ≤ C × (h / v_max)</code> (umumnya <code>C ≈ 0,4</code>).</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan timestep adaptif yang mengecil otomatis saat fluida menghantam dinding atau menyembur cepat.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Jika <code>h = 0,04 m</code>, <code>v_max = 8 m/s</code>, dan <code>C = 0,4</code>, maka <code>Δt ≤ 0,4 × 0,005 = 0,002 s</code> (<code>500 Hz</code> atau ~21 substep pada 24 FPS). Latihan: Hitung <code>Δt</code> maksimum bila <code>v_max = 4 m/s</code>.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada stabilitas sph dan syarat cfl (courant-friedrichs-lewy); rincian gaya tekanan, viskositas, dan persamaan gas ideal telah ditutup pada Bab 11C, sedangkan kelanjutan menuju rekonstruksi permukaan (meshing) dan render fluida dibahas pada Bab 11E.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 11C (Gaya Tekanan, Viskositas, dan Persamaan Gas Ideal) dan menjadi landasan langsung bagi Bab 11E (Rekonstruksi Permukaan (Meshing) dan Render Fluida). Sumber: Bridson (2015), Fluid Simulation for Computer Graphics, ed. 2.</p>
<h4>Kesalahan umum</h4><p>Jangan memakai 1 substep per frame (<code>0,0417 s</code>) pada SPH berkecepatan tinggi karena partikel langsung tercerai-berai.</p>
</details>
<details>
<summary><h3>E. Rekonstruksi Permukaan (Meshing) dan Render Fluida</h3></summary>
<p><strong>Catatan:</strong> Pengubahan awan partikel menjadi permukaan mesh halus memakai Marching Cubes atau OpenVDB.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan field densitas/SDF dan pemulusan permukaan sebelum diekspor ke renderer.</p>
<h4>Poin bahasan</h4><ul><li>Partikel SPH tidak memiliki topologi segitiga sehingga harus dibungkus isosurface.</li><li>Filter anisotropik dan smoothing Taubin mengurangi tampilan benjol (blobby).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Radius isosurface umumnya disetel <code>1,2–1,6 × r_partikel</code> agar permukaan mulus namun volume terjaga.</p>
<h4>Rumus &amp; prosedur</h4><p>Konversi partikel ke SDF OpenVDB, lakukan 1–2 iterasi smooth, lalu ekstrak mesh (atau simpan langsung <code>.vdb</code>).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Grid voxel ukuran <code>0,02 m</code> pada kotak fluida <code>2 × 1 × 1 m</code> memiliki <code>100 × 50 × 50 = 250.000</code> voxel total; struktur sparse OpenVDB hanya menyimpan voxel di sekitar permukaan. Latihan: Hitung jumlah voxel padat jika ukuran voxel diperkecil menjadi <code>0,01 m</code>.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada rekonstruksi permukaan (meshing) dan render fluida; rincian stabilitas sph dan syarat cfl (courant-friedrichs-lewy) telah ditutup pada Bab 11D, sedangkan kelanjutan menuju kondisi batas dinding dan pencegahan kebocoran partikel dibahas pada Bab 11F.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 11D (Stabilitas SPH dan Syarat CFL (Courant-Friedrichs-Lewy)) dan menjadi landasan langsung bagi Bab 11F (Kondisi Batas Dinding dan Pencegahan Kebocoran Partikel). Sumber: Bridson (2015), Fluid Simulation for Computer Graphics, ed. 2; OpenVDB Documentation.</p>
<h4>Kesalahan umum</h4><p>Smoothing berlebihan mengikis ujung cipratan air dan membuat tetesan tipis lenyap.</p>
</details>
<details>
<summary><h3>F. Kondisi Batas Dinding dan Pencegahan Kebocoran Partikel</h3></summary>
<p><strong>Catatan:</strong> Penanganan partikel fluida di dekat wadah, lantai, dan penghalang bergerak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan SDF collider dan partikel batas (boundary particles) agar cairan tidak menembus dinding tipis.</p>
<h4>Poin bahasan</h4><ul><li>Tanpa gaya tolak batas yang baik, fluida menumpuk di sepanjang dinding atau menembus keluar wadah.</li><li>Partikel batas menyumbang densitas tambahan agar cairan di dekat dinding tidak kekurangan tekanan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pantulan batas dengan redaman: <code>v_n' = -e_wall v_n</code> bila <code>φ(x) < r_partikel</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Pastikan ketebalan SDF wadah minimal <code>2–3 × h</code> agar tidak ada partikel yang melompati sisi belakang dinding.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada kernel <code>h = 0,04 m</code>, ketebalan dinding wadah minimum adalah <code>0,08–0,12 m</code> pada collider proxy (meski mesh render hanya <code>0,01 m</code>). Latihan: Hitung ketebalan collider minimum untuk <code>h = 0,025 m</code>.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada kondisi batas dinding dan pencegahan kebocoran partikel; rincian rekonstruksi permukaan (meshing) dan render fluida telah ditutup pada Bab 11E, sedangkan kelanjutan menuju one-way vs two-way coupling dibahas pada Bab 12A.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 11E (Rekonstruksi Permukaan (Meshing) dan Render Fluida) dan menjadi landasan langsung bagi Bab 12A (One-Way vs Two-Way Coupling). Sumber: Bridson (2015), Fluid Simulation for Computer Graphics, ed. 2.</p>
<h4>Kesalahan umum</h4><p>Menggunakan dinding satu lapis tanpa ketebalan (single-sided plane) sebagai wadah fluida SPH.</p>
</details>
</details>
<details>
<summary><h2>Bab 12: Kopling Multi-Fisika (Two-Way Coupling)</h2></summary>
<p><strong>Catatan:</strong> Membahas interaksi satu arah vs dua arah antara kain, rambut, rigid body, dan fluida agar seluruh elemen saling memengaruhi secara konsisten.</p>
<details>
<summary><h3>A. One-Way vs Two-Way Coupling</h3></summary>
<p><strong>Catatan:</strong> Perbedaan collider kinematik satu arah dan interaksi impuls saling balas dua arah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih tingkat kopling yang sesuai antara kebutuhan visual dan anggaran komputasi.</p>
<h4>Poin bahasan</h4><ul><li>One-way coupling lebih murah: tubuh karakter mendorong kain, tetapi kain tidak menarik tubuh.</li><li>Two-way coupling diperlukan saat benda besar (mis. batu berat di kain, atau perahu di atas air) saling memengaruhi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Keseimbangan impuls pada dua arah: <code>Δp_A = -Δp_B</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan one-way untuk pakaian karakter biasa dan two-way khusus untuk objek interaksi utama (seperti tali pengangkat beban).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Bola besi <code>10 kg</code> jatuh ke trampolin kain <code>0,5 kg</code> harus memakai two-way coupling agar bola memantul kembali; jika one-way, kain hanya tertarik tanpa menahan bola. Latihan: Beri 2 contoh interaksi di game yang cukup memakai one-way coupling.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada one-way vs two-way coupling; rincian kondisi batas dinding dan pencegahan kebocoran partikel telah ditutup pada Bab 11F, sedangkan kelanjutan menuju interaksi cloth dengan rigid body dibahas pada Bab 12B.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 11F (Kondisi Batas Dinding dan Pencegahan Kebocoran Partikel) dan menjadi landasan langsung bagi Bab 12B (Interaksi Cloth dengan Rigid Body). Sumber: Bridson (2015), Fluid Simulation for Computer Graphics, ed. 2.</p>
<h4>Kesalahan umum</h4><p>Memaksa seluruh rambut karakter memengaruhi tulang leher secara dua arah hanya menambah ketidakstabilan.</p>
</details>
<details>
<summary><h3>B. Interaksi Cloth dengan Rigid Body</h3></summary>
<p><strong>Catatan:</strong> Penanganan tirai yang terdorong pintu, bendera di tiang bergerak, atau jaring penangkap bola.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyatukan solver XPBD atau mentransfer gaya kontak kembali ke rigid body tiap substep.</p>
<h4>Poin bahasan</h4><ul><li>Solver terpadu (seperti Houdini Vellum atau Chaos) memudahkan kopling cloth-RBD dalam satu loop.</li><li>Jika solver terpisah, tukarkan buffer posisi dan impuls pada tiap substep kecil.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Gaya balik dari partikel kain ke rigid body: <code>F_RBD = -Σ F_kontak</code>; torsi <code>τ = Σ (r_i × (-F_i))</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Jaga rasio massa total kain terhadap rigid body agar impuls balik tidak memicu osilasi.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Jaring <code>4 kg</code> menahan bola <code>2 kg</code> memiliki rasio massa <code>2:1</code> (stabil), sedangkan sehelai syal <code>0,05 kg</code> mendorong meja <code>20 kg</code> (<code>1:400</code>) hampir tidak menggeser meja. Latihan: Hitung torsi jika gaya <code>10 N</code> bekerja tegak lurus <code>0,5 m</code> dari pusat massa.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada interaksi cloth dengan rigid body; rincian one-way vs two-way coupling telah ditutup pada Bab 12A, sedangkan kelanjutan menuju tali, rantai, dan constraint lampiran dinamis dibahas pada Bab 12C.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 12A (One-Way vs Two-Way Coupling) dan menjadi landasan langsung bagi Bab 12C (Tali, Rantai, dan Constraint Lampiran Dinamis). Sumber: Macklin et al. (2016), XPBD; SideFX Houdini Vellum Documentation.</p>
<h4>Kesalahan umum</h4><p>Menukar impuls hanya satu kali di akhir frame pada solver terpisah menyebabkan jaring melar menembus bola.</p>
</details>
<details>
<summary><h3>C. Tali, Rantai, dan Constraint Lampiran Dinamis</h3></summary>
<p><strong>Catatan:</strong> Pemodelan tali pengerek, kalung, atau kabel yang menghubungkan dua rigid body bergerak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghubungkan ujung constraint jarak/rod ke titik lokal (anchor) pada kedua benda tegar.</p>
<h4>Poin bahasan</h4><ul><li>Rantai dapat dimodelkan sebagai rangkaian rigid body bersendi atau satu rod XPBD tipis.</li><li>Lampiran ke titik lokal memastikan torsi terbentuk benar saat tali menegang.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Posisi titik jangkar dunia: <code>x_w = x_cm + R r_local</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Kurangi kepadatan segmen tali di area lurus dan hindari massa ujung yang jauh lebih kecil dari beban gantung.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Tali panjang <code>3 m</code> dengan <code>30 segmen</code> (ruas <code>0,1 m</code>) menggantung beban <code>10 kg</code> dengan massa tali <code>0,5 kg</code> (rasio <code>20:1</code>) memerlukan substep lebih tinggi agar tidak membal seperti karet. Latihan: Bagaimana menurunkan rasio efektif per segmen agar stabil?</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada tali, rantai, dan constraint lampiran dinamis; rincian interaksi cloth dengan rigid body telah ditutup pada Bab 12B, sedangkan kelanjutan menuju interaksi fluida dengan benda apung (buoyancy) dibahas pada Bab 12D.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 12B (Interaksi Cloth dengan Rigid Body) dan menjadi landasan langsung bagi Bab 12D (Interaksi Fluida dengan Benda Apung (Buoyancy)). Sumber: Macklin et al. (2016), XPBD.</p>
<h4>Kesalahan umum</h4><p>Tali terlalu elastis merusak kesan bobot beban berat di adegan aksi.</p>
</details>
<details>
<summary><h3>D. Interaksi Fluida dengan Benda Apung (Buoyancy)</h3></summary>
<p><strong>Catatan:</strong> Penerapan gaya apung Archimedes dan drag air pada rigid body ringan atau karakter.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung volume tercelup dan menerapkan gaya angkat ke atas serta hambatan linier/sudut.</p>
<h4>Poin bahasan</h4><ul><li>Gaya apung sama dengan berat fluida yang dipindahkan oleh bagian tercelup.</li><li>Menerapkan gaya apung di pusat volume tercelup (buoyancy center) menghasilkan olengan alami.</li></ul>
<h4>Definisi &amp; notasi</h4><p><code>F_buoy = ρ_fluida × V_submerged × g</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Sampel ketinggian permukaan fluida di beberapa titik dasar perahu (mis. 4 sudut) untuk menghitung gaya dan torsi oleng.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Balok kayu <code>0,2 m³</code> tercelup penuh dalam air (<code>ρ = 1.000 kg/m³</code>) menerima gaya apung <code>1.000 × 0,2 × 9,81 = 1.962 N</code>. Jika massa kayu <code>120 kg</code> (berat <code>1.177,2 N</code>), gaya resultan naik adalah <code>784,8 N</code>. Latihan: Hitung fraksi volume tercelup saat balok mengapung setimbang.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada interaksi fluida dengan benda apung (buoyancy); rincian tali, rantai, dan constraint lampiran dinamis telah ditutup pada Bab 12C, sedangkan kelanjutan menuju kain basah dan perubahan parameter dinamis dibahas pada Bab 12E.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 12C (Tali, Rantai, dan Constraint Lampiran Dinamis) dan menjadi landasan langsung bagi Bab 12E (Kain Basah dan Perubahan Parameter Dinamis). Sumber: Bridson (2015), Fluid Simulation for Computer Graphics, ed. 2.</p>
<h4>Kesalahan umum</h4><p>Melupakan drag air membuat benda apung terus memantul naik-turun tanpa pernah tenang.</p>
</details>
<details>
<summary><h3>E. Kain Basah dan Perubahan Parameter Dinamis</h3></summary>
<p><strong>Catatan:</strong> Simulasi kain yang menyerap air dengan menaikkan massa, gesekan, dan daya lekat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memetakan atribut kebasahan (<code>wetmap ∈ [0,1]</code>) ke properti massa dan stiffness kain.</p>
<h4>Poin bahasan</h4><ul><li>Kain basah terasa lebih berat, kurang mengembang karena angin, dan menempel ke kulit.</li><li>Nilai <code>wetmap</code> disimpan per vertex dan diakumulasi dari jarak ke partikel fluida.</li></ul>
<h4>Definisi &amp; notasi</h4><p><code>m(w) = m_dry × (1 + k_mass × w)</code>; <code>stiffness_bend(w) = lerp(k_dry, k_wet, w)</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Transfer kedekatan air ke atribut <code>wetmap</code> yang meluruh lambat (pengeringan), lalu sambungkan ke atribut solver kain.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Kemeja katun kering <code>200 g</code> yang mampu menyerap air hingga <code>1,5×</code> beratnya (<code>k_mass = 1,5</code>) saat basah penuh (<code>w = 1,0</code>) bermassa <code>500 g</code>. Latihan: Hitung massa kemeja pada tingkat kebasahan <code>w = 0,4</code>.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada kain basah dan perubahan parameter dinamis; rincian interaksi fluida dengan benda apung (buoyancy) telah ditutup pada Bab 12D, sedangkan kelanjutan menuju ekosistem houdini: vellum, rbd, pops, dan flip dibahas pada Bab 13A.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 12D (Interaksi Fluida dengan Benda Apung (Buoyancy)) dan menjadi landasan langsung bagi Bab 13A (Ekosistem Houdini: Vellum, RBD, POPs, dan FLIP). Sumber: SideFX Houdini Vellum Documentation; Bridson (2015).</p>
<h4>Kesalahan umum</h4><p>Jangan lupa meneruskan atribut <code>wetmap</code> ke shader render agar warna kain ikut menggelap.</p>
</details>
</details>
<details>
<summary><h2>Bab 13: Arsitektur Simulasi di Studio: Houdini, Blender, dan DCC</h2></summary>
<p><strong>Catatan:</strong> Membandingkan alur kerja Vellum/RBD/FLIP di Houdini, modifier Cloth/Hair/Mantaflow di Blender, serta Chaos Physics di Unreal Engine.</p>
<details>
<summary><h3>A. Ekosistem Houdini: Vellum, RBD, POPs, dan FLIP</h3></summary>
<p><strong>Catatan:</strong> Kekuatan solver terpadu berbasis atribut dan alur node prosedural untuk VFX film.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memetakan jenis efek simulasi ke konteks solver yang sesuai di SideFX Houdini.</p>
<h4>Poin bahasan</h4><ul><li>Vellum menyatukan cloth, hair, soft body, dan grain di atas mesin XPBD tunggal.</li><li>RBD Bullet menangani ribuan kepingan kehancuran; FLIP memadukan partikel dan grid untuk fluida besar.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Alur standar: Geometry Prep → Constraint Setup → Solver (DOP/SOP) → Post-Sim → File Cache.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan SOP-level Vellum/RBD wrapper untuk iterasi cepat sebelum masuk ke jaringan DOP penuh.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Satu graf Vellum dapat memproses <code>1</code> gaun, <code>1</code> syal, dan <code>500</code> guide rambut secara serentak dalam <code>1</code> loop substep. Latihan: Sebutkan 2 keunggulan workflow prosedural dibanding modifier manual saat model karakter berubah.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada ekosistem houdini: vellum, rbd, pops, dan flip; rincian kain basah dan perubahan parameter dinamis telah ditutup pada Bab 12E, sedangkan kelanjutan menuju alur kerja simulasi di blender: cloth, hair, dan mantaflow dibahas pada Bab 13B.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 12E (Kain Basah dan Perubahan Parameter Dinamis) dan menjadi landasan langsung bagi Bab 13B (Alur Kerja Simulasi di Blender: Cloth, Hair, dan Mantaflow). Sumber: SideFX Houdini Documentation (Vellum, RBD, FLIP).</p>
<h4>Kesalahan umum</h4><p>Jangan mencampur satuan skala Houdini (default <code>1 unit = 1 m</code>) dengan ekspor Maya (default <code>cm</code>) tanpa konversi <code>0,01</code>.</p>
</details>
<details>
<summary><h3>B. Alur Kerja Simulasi di Blender: Cloth, Hair, dan Mantaflow</h3></summary>
<p><strong>Catatan:</strong> Pemanfaatan modifier bawaan Blender untuk produksi independen, iklan, dan previsualisasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun urutan modifier tumpukan agar simulasi berjalan stabil di Blender.</p>
<h4>Poin bahasan</h4><ul><li>Urutan modifier sangat krusial: <em>Armature</em> harus berada di atas <em>Cloth</em>.</li><li>Mantaflow menjadi tulang punggung simulasi asap/api dan cairan berbasis grid-partikel (FLIP) di Blender.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Urutan stack aman: <code>Armature → Collision/Surface Prep → Cloth → Corrective Smooth → Subdivision</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Selalu kunci rentang <em>Disk Cache</em> secara eksplisit dan jalankan <em>Bake All Dynamics</em> sebelum render farm.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Menaruh <em>Subdivision Surface</em> level 2 di atas <em>Cloth</em> menaikkan jumlah segitiga <code>16×</code> sehingga waktu simulasi melonjak drastis. Latihan: Hitung peningkatan segitiga bila Subdiv level 1 (<code>4×</code>) dipindah ke bawah Cloth.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada alur kerja simulasi di blender: cloth, hair, dan mantaflow; rincian ekosistem houdini: vellum, rbd, pops, dan flip telah ditutup pada Bab 13A, sedangkan kelanjutan menuju unreal engine chaos physics dan niagara dibahas pada Bab 13C.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 13A (Ekosistem Houdini: Vellum, RBD, POPs, dan FLIP) dan menjadi landasan langsung bagi Bab 13C (Unreal Engine Chaos Physics dan Niagara). Sumber: Blender Manual (Physics, Cloth, Fluid Mantaflow).</p>
<h4>Kesalahan umum</h4><p>Jangan membiarkan modifier <em>Subdivision</em> berada sebelum <em>Cloth</em> pada karakter animasi kecuali memang disengaja.</p>
</details>
<details>
<summary><h3>C. Unreal Engine Chaos Physics dan Niagara</h3></summary>
<p><strong>Catatan:</strong> Simulasi real-time terintegrasi untuk game interaktif, virtual production, dan cinematics.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengatur aset Chaos Cloth, Geometry Collection (destruksi), dan Niagara untuk 60 FPS.</p>
<h4>Poin bahasan</h4><ul><li>Chaos Physics menggantikan PhysX sebagai mesin terpadu di Unreal Engine 5.</li><li>Pengecatan bobot (<em>weight painting</em>) <em>Max Distance</em> membatasi seberapa jauh vertex kain boleh menyimpang dari pose skinning.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Batas jarak aman kain game: <code>MaxDistance ∈ [0, d_max]</code> cm.</p>
<h4>Rumus &amp; prosedur</h4><p>Terapkan <em>Max Distance</em> = 0 pada jahitan/bahu dan naik bertahap di ujung jubah agar selalu responsif meski karakter berlari kencang.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada karakter berlari <code>8 m/s</code>, membatasi <code>MaxDistance</code> di keliman jubah ke <code>15–25 cm</code> mencegah jubah tertinggal jauh atau menembus punggung. Latihan: Jelaskan perbedaan tujuan Chaos Cloth vs Niagara Cloth.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada unreal engine chaos physics dan niagara; rincian alur kerja simulasi di blender: cloth, hair, dan mantaflow telah ditutup pada Bab 13B, sedangkan kelanjutan menuju pertimbangan lisensi, tim, dan pertukaran aset dibahas pada Bab 13D.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 13B (Alur Kerja Simulasi di Blender: Cloth, Hair, dan Mantaflow) dan menjadi landasan langsung bagi Bab 13D (Pertimbangan Lisensi, Tim, dan Pertukaran Aset). Sumber: Unreal Engine Chaos Physics & Niagara Documentation.</p>
<h4>Kesalahan umum</h4><p>Jangan menggunakan Geometry Collection beresolusi tinggi tanpa mengatur <em>LOD</em> atau cluster damage threshold.</p>
</details>
<details>
<summary><h3>D. Pertimbangan Lisensi, Tim, dan Pertukaran Aset</h3></summary>
<p><strong>Catatan:</strong> Pemilihan alat simulasi berdasarkan ukuran tim, anggaran lisensi, dan format ekspor terbuka.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyelaraskan pemilihan DCC dengan format interchange (Alembic, OpenVDB, USD).</p>
<h4>Poin bahasan</h4><ul><li>Pipeline campuran (animasi di Maya/Blender, simulasi di Houdini, render di Unreal/Cycles) sangat umum di studio.</li><li>Format terbuka mencegah ketergantungan pada satu vendor.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Format utama: Geometri berubah topologi/vertex (<code>.abc</code>/<code>.usd</code>), Volume (<code>.vdb</code>), Skeletal+Blend (<code>.fbx</code>/<code>.glb</code>).</p>
<h4>Rumus &amp; prosedur</h4><p>Buat dokumen kontrak nama objek, orientasi sumbu (Y-up vs Z-up), dan skala di awal proyek.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Ekspor dari Maya (<code>Y-up, cm</code>) ke Houdini/Blender (<code>Z-up/Y-up, m</code>) memerlukan faktor skala <code>0,01</code> agar baju <code>170 cm</code> tidak terbaca setinggi gedung <code>170 m</code>. Latihan: Identifikasi sumbu atas bawaan Blender, Maya, dan Unreal Engine.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada pertimbangan lisensi, tim, dan pertukaran aset; rincian unreal engine chaos physics dan niagara telah ditutup pada Bab 13C, sedangkan kelanjutan menuju studi kasus mini: memilih solver per jenis shot dibahas pada Bab 13E.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 13C (Unreal Engine Chaos Physics dan Niagara) dan menjadi landasan langsung bagi Bab 13E (Studi Kasus Mini: Memilih Solver per Jenis Shot). Sumber: Alliance for OpenUSD Documentation; Alembic Specification.</p>
<h4>Kesalahan umum</h4><p>Mengirim berkas scene asli (<code>.hip</code>/<code>.blend</code>) lintas departemen tanpa cache membuat hasil render tidak deterministik.</p>
</details>
<details>
<summary><h3>E. Studi Kasus Mini: Memilih Solver per Jenis Shot</h3></summary>
<p><strong>Catatan:</strong> Pengambilan keputusan praktis antara simulasi real-time, bake DCC, atau gerak sekunder rig.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengevaluasi kompleksitas shot iklan, film pendek, dan game untuk memilih solusi paling hemat.</p>
<h4>Poin bahasan</h4><ul><li>Tidak semua gerak sekunder membutuhkan simulasi fisika penuh.</li><li>Tulang pegas sederhana sering lebih dapat diprediksi untuk tali pendek atau antena.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Skor cepat: bandingkan <code>(kualitas visual / biaya iterasi)</code> antar kandidat solver.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan tulang pegas/driver untuk aksesori kaku kecil, PBD/Chaos untuk game, dan XPBD/Vellum untuk hero close-up film.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Iklan parfum <code>15 s</code> dengan percikan air macro memerlukan fluida offline (FLIP/SPH) beresolusi tinggi, sedangkan NPC penjaga dengan syal pendek di game cukup memakai <code>4</code> tulang pegas. Latihan: Tentukan solver paling tepat untuk bendera di latar jauh cutscene.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada studi kasus mini: memilih solver per jenis shot; rincian pertimbangan lisensi, tim, dan pertukaran aset telah ditutup pada Bab 13D, sedangkan kelanjutan menuju diagnosis ledakan numerik (explosion / nan) dibahas pada Bab 14A.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 13D (Pertimbangan Lisensi, Tim, dan Pertukaran Aset) dan menjadi landasan langsung bagi Bab 14A (Diagnosis Ledakan Numerik (Explosion / NaN)). Sumber: Bridson (2015); Erleben et al. (2005).</p>
<h4>Kesalahan umum</h4><p>Menggunakan solver fluida offline mahal untuk objek yang hanya menempati 20 piksel di layar.</p>
</details>
</details>
<details>
<summary><h2>Bab 14: Debugging dan Perbaikan Artefak Simulasi</h2></summary>
<p><strong>Catatan:</strong> Membahas diagnosis sistematis terhadap ledakan numerik, penetrasi, jittering, melar berlebih, dan ketidaksesuaian skala.</p>
<details>
<summary><h3>A. Diagnosis Ledakan Numerik (Explosion / NaN)</h3></summary>
<p><strong>Catatan:</strong> Identifikasi akar masalah ketika vertex melesat ke tak hingga dalam satu frame.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Melacak penyebab ledakan numerik: penetrasi awal, massa nol, stiffness ekstrem, atau teleportasi collider.</p>
<h4>Poin bahasan</h4><ul><li>Ledakan hampir selalu dimulai dari satu vertex atau satu frame loncatan besar.</li><li>Periksa posisi frame tepat sebelum artefak muncul (mode step frame-by-frame).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Indikator gerak tak wajar: perpindahan per substep <code>|Δx| > 2 × L_avg</code> atau muncul nilai <code>NaN/Inf</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Matikan gaya eksternal satu per satu (angin, self-collision, stiffness ekstrem) dengan metode eliminasi biner.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Jika karakter berpindah <code>1,2 m</code> antara frame 100 dan 101 akibat <em>camera cut</em> tanpa reset solver, kecepatan sesaat terbaca <code>28,8 m/s</code> (@ 24 FPS) dan langsung meledakkan kain. Latihan: Sebutkan solusi standar ketika terjadi perpindahan cut kamera dalam satu cache.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada diagnosis ledakan numerik (explosion / nan); rincian studi kasus mini: memilih solver per jenis shot telah ditutup pada Bab 13E, sedangkan kelanjutan menuju penanganan interpenetrasi dan ghosting collider dibahas pada Bab 14B.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 13E (Studi Kasus Mini: Memilih Solver per Jenis Shot) dan menjadi landasan langsung bagi Bab 14B (Penanganan Interpenetrasi dan Ghosting Collider). Sumber: Erleben et al. (2005), Physics-Based Animation.</p>
<h4>Kesalahan umum</h4><p>Jangan menutupi ledakan hanya dengan menaikkan damping ke 1,0 karena merusak seluruh rasa bobot simulasi.</p>
</details>
<details>
<summary><h3>B. Penanganan Interpenetrasi dan Ghosting Collider</h3></summary>
<p><strong>Catatan:</strong> Perbaikan kain atau rambut yang tersangkut di dalam siku, lutut, atau ketiak karakter.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengecek konsistensi normal, margin ketebalan, dan penetrasi pada pose awal pre-roll.</p>
<h4>Poin bahasan</h4><ul><li>Jika kain sudah menembus collider di frame pertama, dorongan normal justru menariknya makin masuk.</li><li>Jepit ketat di lipatan ketiak atau selangkangan adalah lokasi kegagalan nomor satu.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Aturan margin: <code>offset_collider ≥ 0,5 × thickness_cloth</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Buka pose karakter di awal pre-roll agar kain aman di luar kulit, lalu transisikan ke pose animasi frame 1.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Menambah <code>collision thickness</code> dari <code>1 mm</code> menjadi <code>4 mm</code> menghilangkan 90% penetrasi pada jaket denim tebal <code>3 mm</code>. Latihan: Jelaskan mengapa normal terbalik pada mesh collider menyebabkan kain tersedot masuk.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada penanganan interpenetrasi dan ghosting collider; rincian diagnosis ledakan numerik (explosion / nan) telah ditutup pada Bab 14A, sedangkan kelanjutan menuju menghilangkan jittering dan getaran mikro dibahas pada Bab 14C.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 14A (Diagnosis Ledakan Numerik (Explosion / NaN)) dan menjadi landasan langsung bagi Bab 14C (Menghilangkan Jittering dan Getaran Mikro). Sumber: SideFX Houdini Vellum Documentation; Blender Manual.</p>
<h4>Kesalahan umum</h4><p>Menyembunyikan penetrasi kulit dengan memotong bagian tubuh secara destruktif tanpa menguji gerakan kamera lain.</p>
</details>
<details>
<summary><h3>C. Menghilangkan Jittering dan Getaran Mikro</h3></summary>
<p><strong>Catatan:</strong> Stabilisasi objek diam atau kain yang terus bergetar meski karakter berhenti.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengatur rasio iterasi, damping kecepatan, dan ambang tidur untuk menghentikan osilasi kecil.</p>
<h4>Poin bahasan</h4><ul><li>Jittering sering timbul dari konflik dua constraint yang saling menarik (mis. pin keras vs collider terlalu dekat).</li><li>Substep tidak cukup pada self-collision yang rapat juga menimbulkan getaran terus-menerus.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Uji perbandingan: matikan self-collision sesaat; jika getaran lenyap, masalahnya ada di radius <code>d_self</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Turunkan jarak margin yang tumpang tindih, tambah sedikit velocity damping (<code>0,01–0,05</code>), dan naikkan substep.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pinning di bahu dengan jarak hanya <code>1 mm</code> dari kulit sementara margin collider <code>5 mm</code> menciptakan gaya dorong tak pernah selesai setiap substep. Latihan: Tentukan jarak aman minimum antara pin dan permukaan collider.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada menghilangkan jittering dan getaran mikro; rincian penanganan interpenetrasi dan ghosting collider telah ditutup pada Bab 14B, sedangkan kelanjutan menuju mengatasi efek melar berlebih (over-stretching) dibahas pada Bab 14D.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 14B (Penanganan Interpenetrasi dan Ghosting Collider) dan menjadi landasan langsung bagi Bab 14D (Mengatasi Efek Melar Berlebih (Over-Stretching)). Sumber: Macklin et al. (2016), XPBD.</p>
<h4>Kesalahan umum</h4><p>Memakai filter smoothing kuat pasca-sim tanpa memperbaiki konflik constraint justru membuat kain tampak melayang.</p>
</details>
<details>
<summary><h3>D. Mengatasi Efek Melar Berlebih (Over-Stretching)</h3></summary>
<p><strong>Catatan:</strong> Pengurangan kesan karet pada pakaian berat atau rambut panjang yang terus memanjang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Meningkatkan konvergensi constraint jarak melalui substepping, <em>Long Range Attachments</em>, atau penurunan massa ekstrem.</p>
<h4>Poin bahasan</h4><ul><li>Solver iteratif lokal merambatkan koreksi lambat sepanjang rantai vertex panjang.</li><li><em>Long Range Attachments</em> (LRA) langsung mengikat setiap vertex ke pin terdekat dengan batas jarak geodesik.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Batas LRA: <code>|p_i - p_pin| ≤ d_geodesic</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Tambahkan <code>2–4×</code> substep atau aktifkan constraint LRA agar kain panjang tetap kencang di bawah gravitasi.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Jubah sepanjang <code>100</code> baris vertex sering melar <code>15–20%</code> pada <code>4 iterasi</code> PBD biasa; menambah LRA memangkas pemanjangan hingga di bawah <code>2%</code>. Latihan: Mengapa menaikkan substep lebih efektif daripada menaikkan iterasi tunggal untuk mengatasi efek karet?</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada mengatasi efek melar berlebih (over-stretching); rincian menghilangkan jittering dan getaran mikro telah ditutup pada Bab 14C, sedangkan kelanjutan menuju daftar periksa audit pra-bake (checklist cfx) dibahas pada Bab 14E.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 14C (Menghilangkan Jittering dan Getaran Mikro) dan menjadi landasan langsung bagi Bab 14E (Daftar Periksa Audit Pra-Bake (Checklist CFX)). Sumber: Macklin et al. (2016), XPBD; SideFX Houdini Vellum Documentation.</p>
<h4>Kesalahan umum</h4><p>Jangan mengunci skala vertex dengan <em>hard clamp</em> ke pin memakai garis lurus jika kain seharusnya bisa menekuk.</p>
</details>
<details>
<summary><h3>E. Daftar Periksa Audit Pra-Bake (Checklist CFX)</h3></summary>
<p><strong>Catatan:</strong> Prosedur verifikasi 60 detik sebelum menjalankan bake panjang atau mengirim ke render farm.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memastikan skala, normal, frame range, pre-roll, substep, dan ruang disk sudah benar.</p>
<h4>Poin bahasan</h4><ul><li>Kesalahan kecil di awal membuang jam komputasi saat bake 500 frame selesai.</li><li>Verifikasi 10 frame pertama secara cepat memangkas 80% kegagalan farm.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Ambang uji awal: <code>0</code> penetrasi di pose pre-roll, <code>0</code> nilai NaN, laju perubahan volume <code>< 5%</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Lakukan <em>flipbook / playblast</em> rendah selama pre-roll + 24 frame pertama sebelum menekan tombol bake penuh.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Menjalankan tes <code>24 frame</code> (<code>12 s/frame = 4,8 menit</code>) sebelum bake penuh <code>480 frame</code> (<code>96 menit</code>) mencegah pemborosan 90 menit bila skala salah. Latihan: Susun 5 poin checklist pribadi untuk shot rambut panjang.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada daftar periksa audit pra-bake (checklist cfx); rincian mengatasi efek melar berlebih (over-stretching) telah ditutup pada Bab 14D, sedangkan kelanjutan menuju profil bottleneck: broad-phase, narrow-phase, atau solver dibahas pada Bab 15A.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 14D (Mengatasi Efek Melar Berlebih (Over-Stretching)) dan menjadi landasan langsung bagi Bab 15A (Profil Bottleneck: Broad-Phase, Narrow-Phase, atau Solver). Sumber: Erleben et al. (2005); SideFX Houdini Documentation.</p>
<h4>Kesalahan umum</h4><p>Langsung mengirim simulasi penuh ke render farm tanpa memverifikasi hasil playblast awal.</p>
</details>
</details>
<details>
<summary><h2>Bab 15: Optimasi Performa dan Anggaran Komputasi</h2></summary>
<p><strong>Catatan:</strong> Membahas paralelisasi CPU/GPU, optimasi jumlah poligon/substep, level of detail (LOD) simulasi, serta pemantauan bottleneck.</p>
<details>
<summary><h3>A. Profil Bottleneck: Broad-Phase, Narrow-Phase, atau Solver</h3></summary>
<p><strong>Catatan:</strong> Pengukuran waktu tiap tahap simulasi agar optimasi tepat sasaran.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membaca metrik profil waktu untuk membedakan hambatan kolisi, constraint, dan I/O cache.</p>
<h4>Poin bahasan</h4><ul><li>Mengurangi iterasi constraint tidak banyak membantu bila 80% waktu habis di self-collision.</li><li>Selalu ukur waktu per substep pada shot yang representatif.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Proporsi waktu: <code>T_total = T_broad + T_narrow + T_solve + T_io</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan profiler bawaan (Houdini Performance Monitor, Unreal Insights, Blender profiler) untuk mengurutkan biaya teratas.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Jika <code>T_broad = 2 ms</code>, <code>T_narrow = 18 ms</code>, <code>T_solve = 5 ms</code>, maka menyederhanakan collider memangkas waktu jauh lebih besar daripada menurunkan iterasi solver. Latihan: Hitung persentase kontribusi narrow-phase pada contoh tersebut.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada profil bottleneck: broad-phase, narrow-phase, atau solver; rincian daftar periksa audit pra-bake (checklist cfx) telah ditutup pada Bab 14E, sedangkan kelanjutan menuju reduksi mesh proxy dan collider cerdas dibahas pada Bab 15B.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 14E (Daftar Periksa Audit Pra-Bake (Checklist CFX)) dan menjadi landasan langsung bagi Bab 15B (Reduksi Mesh Proxy dan Collider Cerdas). Sumber: Unreal Engine Chaos Physics Documentation; SideFX Houdini Documentation.</p>
<h4>Kesalahan umum</h4><p>Mengoptimasi berdasarkan tebakan tanpa data profil sering menurunkan kualitas visual tanpa mempercepat frame.</p>
</details>
<details>
<summary><h3>B. Reduksi Mesh Proxy dan Collider Cerdas</h3></summary>
<p><strong>Catatan:</strong> Pemangkasan geometri tak terlihat untuk mempercepat kolisi dan evaluasi pegas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghapus poligon bagian dalam tubuh dan menjaga ukuran sisi mesh simulasi seefisien mungkin.</p>
<h4>Poin bahasan</h4><ul><li>Collider untuk rok panjang tidak membutuhkan geometri detail di telinga atau jari tangan.</li><li>Menjaga poligon proxy tetap isotropik memudahkan pemakaian substep lebih sedikit.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Estimasi penghematan tepi: bila resolusi grid linear dibagi 2, jumlah segitiga turun <code>4×</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Potong collider menjadi bagian relevan saja (mis. torso-panggul-paha untuk rok) dan buat proxy sim 25–40% dari mesh render.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Memangkas mesh collider karakter dari <code>45.000</code> menjadi <code>6.000</code> segitiga memangkas kandidat uji narrow-phase hingga <code>86,7%</code>. Latihan: Hitung rasio pengurangan segitiga jika mesh <code>80.000</code> dipangkas ke <code>10.000</code>.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada reduksi mesh proxy dan collider cerdas; rincian profil bottleneck: broad-phase, narrow-phase, atau solver telah ditutup pada Bab 15A, sedangkan kelanjutan menuju level of detail (lod) simulasi berdasarkan jarak kamera dibahas pada Bab 15C.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 15A (Profil Bottleneck: Broad-Phase, Narrow-Phase, atau Solver) dan menjadi landasan langsung bagi Bab 15C (Level of Detail (LOD) Simulasi Berdasarkan Jarak Kamera). Sumber: House & Breen (2000), Cloth Modeling and Animation.</p>
<h4>Kesalahan umum</h4><p>Jangan menghapus terlalu banyak segmen di area sendi tekuk (siku/lutut) agar siluet collider tetap akurat.</p>
</details>
<details>
<summary><h3>C. Level of Detail (LOD) Simulasi Berdasarkan Jarak Kamera</h3></summary>
<p><strong>Catatan:</strong> Penerapan detail simulasi tinggi hanya pada karakter utama yang berada dekat kamera.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Merancang 3 tingkat kualitas (Hero, Mid, Crowd) untuk efisiensi produksi massal.</p>
<h4>Poin bahasan</h4><ul><li>Penonton tidak dapat membedakan lipatan mikro pada karakter berjarak 50 meter.</li><li>Karakter crowd dapat beralih ke cache siklus berulang atau tulang pegas ringan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kriteria jarak umum game: Hero <code>< 10 m</code>, Mid <code>10–25 m</code>, Crowd <code>> 25 m</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Turunkan substep, matikan self-collision, dan beralih ke hair cards atau baked loop pada tingkat Mid/Crowd.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Adegan <code>100</code> tentara berjubah: <code>3</code> Hero disimulasikan penuh (<code>10 ms</code> total), <code>97</code> sisanya memakai animasi loop/tulang pegas (<code>2 ms</code> total) sehingga seluruh pasukan selesai dalam <code>12 ms</code>. Latihan: Hitung estimasi waktu bila seluruh 100 tentara memakai simulasi penuh.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada level of detail (lod) simulasi berdasarkan jarak kamera; rincian reduksi mesh proxy dan collider cerdas telah ditutup pada Bab 15B, sedangkan kelanjutan menuju multithreading cpu vs akselerasi gpu dibahas pada Bab 15D.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 15B (Reduksi Mesh Proxy dan Collider Cerdas) dan menjadi landasan langsung bagi Bab 15D (Multithreading CPU vs Akselerasi GPU). Sumber: Unreal Engine Chaos Physics Documentation.</p>
<h4>Kesalahan umum</h4><p>Pastikan transisi LOD tidak menimbulkan loncatan pose mendadak (popping) di tengah shot.</p>
</details>
<details>
<summary><h3>D. Multithreading CPU vs Akselerasi GPU</h3></summary>
<p><strong>Catatan:</strong> Pemahaman kapan memori transfer CPU-GPU membatalkan keunggulan komputasi paralel.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih backend CPU atau GPU berdasarkan jumlah partikel dan kebutuhan pembacaan balik.</p>
<h4>Poin bahasan</h4><ul><li>GPU sangat cepat di atas puluhan ribu partikel, tetapi transfer data kembali ke CPU mahal.</li><li>CPU lebih praktis untuk simulasi kecil dengan logika percabangan kompleks.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Waktu total GPU: <code>T_gpu = T_upload + T_kernel + T_readback</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Biarkan seluruh siklus (simulasi → render) tetap tinggal di GPU untuk partikel VFX atau cloth besar.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Jika <code>T_kernel = 0,4 ms</code> namun <code>T_readback = 3,5 ms</code> untuk membaca posisi ke CPU tiap frame, total menjadi <code>3,9 ms</code> — lebih lambat dibanding CPU langsung (<code>1,8 ms</code>). Latihan: Sebutkan 2 skenario yang paling diuntungkan oleh solver GPU.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada multithreading cpu vs akselerasi gpu; rincian level of detail (lod) simulasi berdasarkan jarak kamera telah ditutup pada Bab 15C, sedangkan kelanjutan menuju manajemen ruang disk dan kompresi cache dibahas pada Bab 15E.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 15C (Level of Detail (LOD) Simulasi Berdasarkan Jarak Kamera) dan menjadi landasan langsung bagi Bab 15E (Manajemen Ruang Disk dan Kompresi Cache). Sumber: Macklin et al. (2016), XPBD; SideFX Houdini Documentation.</p>
<h4>Kesalahan umum</h4><p>Menyalakan akselerasi GPU untuk 200 vertex kecil sering justru lebih lambat karena biaya overhead peluncuran kernel.</p>
</details>
<details>
<summary><h3>E. Manajemen Ruang Disk dan Kompresi Cache</h3></summary>
<p><strong>Catatan:</strong> Pengurangan ukuran berkas cache multi-frame dengan presisi half-float dan atribut selektif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membuang atribut sementara pasca-sim dan menyimpan hanya kanal yang diperlukan renderer.</p>
<h4>Poin bahasan</h4><ul><li>Simpan hanya <code>P</code> (posisi), <code>N</code> (normal opsional), dan <code>v</code> (untuk motion blur) pada cache final.</li><li>Presisi 16-bit half-float (atau kompresi Ogawa/Blosc) memangkas ukuran disk tanpa kehilangan visual.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Ukuran posisi per titik: float32 = <code>12 B</code>; float16 = <code>6 B</code> (hemat <code>50%</code>).</p>
<h4>Rumus &amp; prosedur</h4><p>Hapus atribut debug (<code>stretch</code>, <code>strain</code>, <code>cluster</code>) sebelum menulis cache produksi.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: <code>100.000</code> titik × <code>240 frame</code> menyimpan posisi + kecepatan float32 (<code>24 B/titik</code>) memakan <code>576 MB</code>; dengan menghapus <code>v</code> bila tidak memakai motion blur dan memakai float16 posisi (<code>6 B/titik</code>), ukuran turun menjadi <code>144 MB</code> (hemat <code>75%</code>). Latihan: Hitung ukuran cache float32 posisi saja untuk <code>50.000</code> titik × <code>180 frame</code>.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada manajemen ruang disk dan kompresi cache; rincian multithreading cpu vs akselerasi gpu telah ditutup pada Bab 15D, sedangkan kelanjutan menuju alembic (.abc) untuk geometri dinamis dan rambut dibahas pada Bab 16A.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 15D (Multithreading CPU vs Akselerasi GPU) dan menjadi landasan langsung bagi Bab 16A (Alembic (.abc) untuk Geometri Dinamis dan Rambut). Sumber: Alembic (Ogawa) Specification; OpenVDB Documentation.</p>
<h4>Kesalahan umum</h4><p>Jangan menghapus atribut kecepatan (<code>v</code>) jika departemen lighting mengaktifkan <em>velocity-based motion blur</em> pada fluida atau partikel.</p>
</details>
</details>
<details>
<summary><h2>Bab 16: Caching, Format Interchange, dan Integrasi Pipeline</h2></summary>
<p><strong>Catatan:</strong> Membahas standar berkas Alembic, OpenVDB, USD, dan vertex cache untuk menyerahkan hasil simulasi ke departemen lighting dan game engine.</p>
<details>
<summary><h3>A. Alembic (.abc) untuk Geometri Dinamis dan Rambut</h3></summary>
<p><strong>Catatan:</strong> Standar industri penyimpanan hasil simulasi mesh dan kurva rambut lintas DCC.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengekspor dan memverifikasi cache Alembic (backend Ogawa) dengan metadata frame rate tepat.</p>
<h4>Poin bahasan</h4><ul><li>Alembic mendukung topologi berubah (seperti sobekan kain atau meshing fluida) serta kurva strand.</li><li>Backend Ogawa jauh lebih cepat dan mendukung akses multithreaded dibanding format HDF5 lama.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Cek konsistensi: <code>FPS_sumber == FPS_tujuan</code> dan <code>frame_start == frame_cache_start</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Selalu gunakan backend Ogawa, sertakan UV statis serta atribut <code>v</code> bila motion blur aktif.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Ekspor <code>240 frame</code> pada <code>24 FPS</code> berdurasi <code>10 s</code>; jika diimpor ke scene <code>30 FPS</code> tanpa penyesuaian waktu, gerak simulasi akan berjalan <code>25%</code> lebih cepat (<code>8 s</code>). Latihan: Hitung durasi playback bila cache <code>24 FPS</code> diputar di scene <code>60 FPS</code> tanpa retiming.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada alembic (.abc) untuk geometri dinamis dan rambut; rincian manajemen ruang disk dan kompresi cache telah ditutup pada Bab 15E, sedangkan kelanjutan menuju openvdb (.vdb) untuk volume dan sdf sparse dibahas pada Bab 16B.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 15E (Manajemen Ruang Disk dan Kompresi Cache) dan menjadi landasan langsung bagi Bab 16B (OpenVDB (.vdb) untuk Volume dan SDF Sparse). Sumber: Alembic (Ogawa) Specification.</p>
<h4>Kesalahan umum</h4><p>Jangan menggunakan format FBX untuk simulasi fluida berubah topologi karena tidak dirancang untuk jumlah vertex dinamis.</p>
</details>
<details>
<summary><h3>B. OpenVDB (.vdb) untuk Volume dan SDF Sparse</h3></summary>
<p><strong>Catatan:</strong> Struktur data hierarkis pohon-B untuk menyimpan asap, api, kabut, dan volume jarak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih presisi voxel dan ambang pemangkasan (pruning) agar berkas VDB tetap ramping.</p>
<h4>Poin bahasan</h4><ul><li>VDB hanya mengalokasikan memori untuk voxel aktif di sekitar awan asap atau permukaan cairan.</li><li>Mendukung grid float (density, temperature) dan vektor (velocity).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Grid density umumnya cukup disimpan pada 16-bit half-float; aktifkan pruning nilai <code>< 1e-4</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Hapus grid pembantu solver (<code>divergence</code>, <code>pressure</code>) sebelum menyimpan cache VDB akhir.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Menghapus grid <code>pressure</code> dan <code>divergence</code> dari 4 grid total menurunkan ukuran tiap berkas <code>.vdb</code> sekitar <code>40–50%</code>. Latihan: Sebutkan 3 grid minimal yang biasanya tetap dibutuhkan renderer untuk asap dan api.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada openvdb (.vdb) untuk volume dan sdf sparse; rincian alembic (.abc) untuk geometri dinamis dan rambut telah ditutup pada Bab 16A, sedangkan kelanjutan menuju universal scene description (usd) untuk layering pipeline dibahas pada Bab 16C.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 16A (Alembic (.abc) untuk Geometri Dinamis dan Rambut) dan menjadi landasan langsung bagi Bab 16C (Universal Scene Description (USD) untuk Layering Pipeline). Sumber: OpenVDB Documentation.</p>
<h4>Kesalahan umum</h4><p>Menyimpan grid density pada ruang koordinat tidak seragam dapat membuat shader volume gagal membaca batas bounding box.</p>
</details>
<details>
<summary><h3>C. Universal Scene Description (USD) untuk Layering Pipeline</h3></summary>
<p><strong>Catatan:</strong> Komposisi non-destruktif yang memisahkan animasi, simulasi CFX, dan shader lookdev.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun struktur layer USD sehingga update simulasi tidak menimpa pengaturan material.</p>
<h4>Poin bahasan</h4><ul><li>USD memungkinkan departemen lighting tetap menautkan shader saat departemen CFX menerbitkan versi cache baru.</li><li><em>TimeSamples</em> menyimpan animasi vertex per frame secara efisien.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Urutan kekuatan layer (terkuat di atas): <code>Shot Override > Sim Cache > Animation > Asset Model</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Publikasikan hasil simulasi sebagai layer <code>cfx.usd</code> terpisah yang menimpa atribut posisi mesh tanpa menyentuh material.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Revisi cache kain versi <code>v04</code> cukup mengganti 1 baris referensi payload di layer shot tanpa membuka ulang file lighting <code>500 MB</code>. Latihan: Jelaskan mengapa struktur layer USD mempercepat kolaborasi paralel antar tim.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada universal scene description (usd) untuk layering pipeline; rincian openvdb (.vdb) untuk volume dan sdf sparse telah ditutup pada Bab 16B, sedangkan kelanjutan menuju vertex animation textures (vat) untuk game engine dibahas pada Bab 16D.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 16B (OpenVDB (.vdb) untuk Volume dan SDF Sparse) dan menjadi landasan langsung bagi Bab 16D (Vertex Animation Textures (VAT) untuk Game Engine). Sumber: Alliance for OpenUSD Documentation.</p>
<h4>Kesalahan umum</h4><p>Jangan menulis seluruh geometri statis lingkungan ke dalam layer cache simulasi karakter.</p>
</details>
<details>
<summary><h3>D. Vertex Animation Textures (VAT) untuk Game Engine</h3></summary>
<p><strong>Catatan:</strong> Pemanggangan simulasi kompleks (destruksi, kain, fluida) ke dalam tekstur posisi/normal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengonversi deformasi offline menjadi tekstur 2D yang dibaca vertex shader di GPU.</p>
<h4>Poin bahasan</h4><ul><li>VAT memungkinkan ribuan pecahan RBD atau lipatan kain film diputar murah di game tanpa solver fisika.</li><li>Tiap baris piksel tekstur merepresentasikan 1 frame; tiap kolom merepresentasikan 1 vertex.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Resolusi tekstur minimum: <code>lebar = N_vertex</code>, <code>tinggi = N_frame</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Encode posisi relatif terhadap bounding box agar dapat memakai tekstur 8-bit/16-bit terkompresi.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Simulasi kain <code>2.048</code> vertex selama <code>120 frame</code> disimpan ke tekstur <code>2048 × 120</code> RGBA half-float (<code>8 B/piksel</code>) hanya memakan <code>1.966.080 B</code> (<code>1,97 MB</code> desimal). Latihan: Hitung ukuran tekstur untuk <code>1.024</code> vertex selama <code>90 frame</code> (<code>8 B/piksel</code>).</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada vertex animation textures (vat) untuk game engine; rincian universal scene description (usd) untuk layering pipeline telah ditutup pada Bab 16C, sedangkan kelanjutan menuju validasi integritas cache otomatis (qa gate) dibahas pada Bab 16E.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 16C (Universal Scene Description (USD) untuk Layering Pipeline) dan menjadi landasan langsung bagi Bab 16E (Validasi Integritas Cache Otomatis (QA Gate)). Sumber: SideFX Houdini Labs VAT Documentation; Unreal Engine Documentation.</p>
<h4>Kesalahan umum</h4><p>Pastikan filter tekstur disetel ke <em>Point/Nearest</em> (atau clamp akurat) dan mipmap dimatikan agar vertex tidak melompat.</p>
</details>
<details>
<summary><h3>E. Validasi Integritas Cache Otomatis (QA Gate)</h3></summary>
<p><strong>Catatan:</strong> Skrip pengecekan cepat terhadap frame hilang, jumlah vertex berubah tak terduga, dan bounding box.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjalankan validasi otomatis setelah bake selesai sebelum menyerahkan aset ke departemen lain.</p>
<h4>Poin bahasan</h4><ul><li>Frame hilang atau ukuran berkas nol byte sering baru disadari saat render farm berjalan.</li><li>Pemeriksaan bounding box menangkap ledakan satu frame yang terlewat mata.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Aturan gagal otomatis: <code>size(frame) == 0</code>, <code>NaN count > 0</code>, atau <code>ΔBBox > 3× median</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Jalankan validator Python singkat setelah setiap proses cache berakhir dan tulis status ringkasan ke log.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Dari <code>240 frame</code>, <code>239</code> memiliki ukuran rata-rata <code>2,1 MB</code> dan <code>frame 137</code> hanya <code>4 KB</code>; QA gate langsung menandai frame 137 rusak sebelum masuk lighting. Latihan: Tentukan 3 metrik lain yang layak dicek otomatis pada cache Alembic rambut.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada validasi integritas cache otomatis (qa gate); rincian vertex animation textures (vat) untuk game engine telah ditutup pada Bab 16D, sedangkan kelanjutan menuju retiming cache simulasi untuk slow-motion dan ramp dibahas pada Bab 16F.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 16D (Vertex Animation Textures (VAT) untuk Game Engine) dan menjadi landasan langsung bagi Bab 16F (Retiming Cache Simulasi untuk Slow-Motion dan Ramp). Sumber: Alembic Specification; Alliance for OpenUSD Documentation.</p>
<h4>Kesalahan umum</h4><p>Menyerahkan cache tanpa memeriksa kelengkapan rentang frame dan ukuran berkas minimum.</p>
</details>
<details>
<summary><h3>F. Retiming Cache Simulasi untuk Slow-Motion dan Ramp</h3></summary>
<p><strong>Catatan:</strong> Interpolasi posisi vertex dan penanganan perubahan kecepatan pemutaran pasca-bake.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung interpolasi linier atau kubik antar frame cache saat sutradara meminta efek slow-motion.</p>
<h4>Poin bahasan</h4><ul><li>Interpolasi linier antar dua frame cache berdekatan sering cukup halus bila perbedaan gerak kecil.</li><li>Untuk slow-motion ekstrem (>2×), simulasi ulang pada substep lebih rapat menghasilkan busur gerak yang jauh lebih mulus.</li></ul>
<h4>Definisi &amp; notasi</h4><p><code>p(t) = (1 - f) p_k + f p_{k+1}</code> dengan <code>f ∈ [0,1]</code> fraksi waktu antara frame <code>k</code> dan <code>k+1</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa apakah jumlah vertex tetap konstan sebelum mengaktifkan interpolasi cache; matikan interpolasi pada frame sobekan atau cut.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk memperlambat cache <code>24 FPS</code> menjadi <code>0,5×</code>, frame antara <code>10</code> dan <code>11</code> dievaluasi pada <code>f = 0,5</code> (rata-rata posisi vertex kedua frame). Latihan: Sebutkan 2 risiko melakukan interpolasi linier pada simulasi fluida SPH berubah topologi.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada retiming cache simulasi untuk slow-motion dan ramp; rincian validasi integritas cache otomatis (qa gate) telah ditutup pada Bab 16E, sedangkan kelanjutan menuju studi kasus 1: gaun dan rambut karakter film pendek dibahas pada Bab 17A.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 16E (Validasi Integritas Cache Otomatis (QA Gate)) dan menjadi landasan langsung bagi Bab 17A (Studi Kasus 1: Gaun dan Rambut Karakter Film Pendek). Sumber: Alembic (Ogawa) Specification; Alliance for OpenUSD Documentation.</p>
<h4>Kesalahan umum</h4><p>Mengaktifkan retiming interpolasi melintasi perubahan topologi mesh mengakibatkan geometri pecah atau menghilang.</p>
</details>
</details>
<details>
<summary><h2>Bab 17: Studi Kasus Produksi: Iklan, Film Pendek, dan Game</h2></summary>
<p><strong>Catatan:</strong> Menerapkan seluruh konsep simulasi dalam tiga skenario nyata lengkap dengan anggaran frame, pilihan solver, dan titik kontrol kualitas.</p>
<details>
<summary><h3>A. Studi Kasus 1: Gaun dan Rambut Karakter Film Pendek</h3></summary>
<p><strong>Catatan:</strong> Alur produksi lengkap kostum berlapis dan rambut panjang dalam satu shot dramatis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Merencanakan pre-roll, urutan layering, dan cache final untuk adegan close-up 8 detik.</p>
<h4>Poin bahasan</h4><ul><li>Gaun terdiri dari furing dalam dan rok luar; rambut memakai 1.800 guide curves untuk 72.000 helai render.</li><li>Target kualitas tinggi memerlukan 8 substep dengan self-collision aktif.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Total evaluasi: <code>8 s × 24 FPS = 192 frame</code> aktif + <code>24 frame</code> pre-roll = <code>216 frame</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Selesaikan bake furing → jadikan collider → bake rok luar → bake rambut → validasi playblast → ekspor Alembic/USD.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Jika furing butuh <code>3 s/frame</code>, rok luar <code>7 s/frame</code>, dan rambut <code>5 s/frame</code>, total waktu bake <code>216 frame</code> adalah <code>216 × 15 = 3.240 s = 54 menit</code>. Latihan: Hitung waktu bake jika pre-roll dipersingkat ke <code>16 frame</code>.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada studi kasus 1: gaun dan rambut karakter film pendek; rincian retiming cache simulasi untuk slow-motion dan ramp telah ditutup pada Bab 16F, sedangkan kelanjutan menuju studi kasus 2: kehancuran menara pada trailer aksi dibahas pada Bab 17B.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 16F (Retiming Cache Simulasi untuk Slow-Motion dan Ramp) dan menjadi landasan langsung bagi Bab 17B (Studi Kasus 2: Kehancuran Menara pada Trailer Aksi). Sumber: House & Breen (2000); SideFX Houdini Vellum Documentation.</p>
<h4>Kesalahan umum</h4><p>Menyatukan seluruh furing, rok luar, dan rambut dalam satu pass tanpa cek antara membuat proses revisi lambat.</p>
</details>
<details>
<summary><h3>B. Studi Kasus 2: Kehancuran Menara pada Trailer Aksi</h3></summary>
<p><strong>Catatan:</strong> Penggabungan pre-fracture Voronoi, glue constraints bertahap, dan partikel debu sekunder.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengatur rasio kepingan besar/kecil serta strategi sleep awal agar kehancuran tampak berbobot.</p>
<h4>Poin bahasan</h4><ul><li>Menara setinggi 12 m dipecah menjadi 450 kepingan besar dengan aktivasi dipicu impuls proyektil.</li><li>Debu dan kerikil dijalankan sebagai sistem partikel sekunder memakai titik benturan RBD.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Durasi kehancuran: <code>5 s × 24 FPS = 120 frame</code> (<code>start asleep</code> pada frame 1–10 sebelum dampak).</p>
<h4>Rumus &amp; prosedur</h4><p>Kunci kepingan dengan glue berdasarkan luas bidang kontak, jalankan simulasi RBD, lalu simpan titik benturan untuk emitter debu.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada dampak frame <code>11</code>, hanya <code>180</code> kepingan teratas yang aktif; <code>270</code> kepingan pondasi tetap tidur hingga runtuhan jatuh mengenai dasar di frame <code>38</code>. Latihan: Mengapa menara sebaiknya menggunakan <em>start asleep</em> pada 10 frame pertama?</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada studi kasus 2: kehancuran menara pada trailer aksi; rincian studi kasus 1: gaun dan rambut karakter film pendek telah ditutup pada Bab 17A, sedangkan kelanjutan menuju studi kasus 3: jubah dan hair cards karakter game 60 fps dibahas pada Bab 17C.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 17A (Studi Kasus 1: Gaun dan Rambut Karakter Film Pendek) dan menjadi landasan langsung bagi Bab 17C (Studi Kasus 3: Jubah dan Hair Cards Karakter Game 60 FPS). Sumber: SideFX Houdini RBD Destruction Documentation.</p>
<h4>Kesalahan umum</h4><p>Melepaskan seluruh glue constraint secara serentak tanpa radius tumbukan membuat menara tampak hancur sendiri.</p>
</details>
<details>
<summary><h3>C. Studi Kasus 3: Jubah dan Hair Cards Karakter Game 60 FPS</h3></summary>
<p><strong>Catatan:</strong> Optimasi simulasi real-time untuk game aksi dunia terbuka dengan anggaran ketat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengonfigurasi proxy kain ringan, kapsul collider, dan Max Distance di Chaos Physics.</p>
<h4>Poin bahasan</h4><ul><li>Anggaran fisika per karakter utama dibatasi <code>≤ 0,8 ms</code> pada 60 FPS (<code>16,67 ms</code> total frame).</li><li>Seluruh jari dan telinga dikeluarkan dari collider; hanya torso, bahu, dan paha yang memakai kapsul.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kapasitas solver: <code>300–600</code> vertex kain proxy + <code>6</code> kapsul collider + <code>1</code> substep adaptif.</p>
<h4>Rumus &amp; prosedur</h4><p>Terapkan Max Distance 0 di bahu, naik gradual ke 20 cm di ujung jubah, lalu uji saat karakter melakukan roll dan lompat.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Dengan <code>400</code> vertex kain dan <code>6</code> kapsul (anggaran <code>0,6 ms/karakter</code>), tiga karakter hero di layar bersamaan memakan <code>1,8 ms</code> (<code>10,8%</code> dari anggaran frame 60 FPS). Latihan: Hitung persentase anggaran frame bila hanya tampil 1 karakter pada 30 FPS (<code>33,33 ms</code>).</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada studi kasus 3: jubah dan hair cards karakter game 60 fps; rincian studi kasus 2: kehancuran menara pada trailer aksi telah ditutup pada Bab 17B, sedangkan kelanjutan menuju studi kasus 4: percikan air produk iklan 15 detik dibahas pada Bab 17D.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 17B (Studi Kasus 2: Kehancuran Menara pada Trailer Aksi) dan menjadi landasan langsung bagi Bab 17D (Studi Kasus 4: Percikan Air Produk Iklan 15 Detik). Sumber: Unreal Engine Chaos Physics Documentation.</p>
<h4>Kesalahan umum</h4><p>Memakai self-collision penuh dan mesh render 20.000 segitiga pada jubah real-time menghabiskan seluruh anggaran frame.</p>
</details>
<details>
<summary><h3>D. Studi Kasus 4: Percikan Air Produk Iklan 15 Detik</h3></summary>
<p><strong>Catatan:</strong> Penggunaan simulasi SPH/FLIP resolusi tinggi untuk cairan bening dengan slow-motion.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung kepadatan partikel, skala waktu slow-motion, dan ukuran OpenVDB untuk render kaca.</p>
<h4>Poin bahasan</h4><ul><li>Efek slow-motion <code>4×</code> lebih baik disimulasikan pada frame rate tinggi (<code>96 FPS</code> atau substep setara) lalu diretime ke <code>24 FPS</code>.</li><li>Permukaan mesh harus halus agar refraksi cahaya di renderer tidak berkilau patah-patah.</li></ul>
<h4>Definisi &amp; notasi</h4><p><code>4 s</code> aksi nyata × <code>96 FPS</code> = <code>384 frame</code> → diputar <code>24 FPS</code> menjadi <code>16 s</code> slow-motion (dipotong <code>15 s</code>).</p>
<h4>Rumus &amp; prosedur</h4><p>Jalankan simulasi pada spasi partikel kasar dulu untuk menyetujui bentuk percikan, baru naikkan resolusi 2× pada pass final.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Menurunkan spasi partikel dari <code>8 mm</code> ke <code>4 mm</code> (<code>2×</code> lebih rapat) menaikkan jumlah partikel sekitar <code>2³ = 8×</code> lipat. Latihan: Jika pass kasar memakai <code>50.000</code> partikel, berapa perkiraan partikel pada pass final?</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada studi kasus 4: percikan air produk iklan 15 detik; rincian studi kasus 3: jubah dan hair cards karakter game 60 fps telah ditutup pada Bab 17C, sedangkan kelanjutan menuju evaluasi artistik dan fisika: kapan harus melanggar realisme dibahas pada Bab 17E.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 17C (Studi Kasus 3: Jubah dan Hair Cards Karakter Game 60 FPS) dan menjadi landasan langsung bagi Bab 17E (Evaluasi Artistik dan Fisika: Kapan Harus Melanggar Realisme). Sumber: Bridson (2015), Fluid Simulation for Computer Graphics, ed. 2.</p>
<h4>Kesalahan umum</h4><p>Langsung mensimulasikan resolusi final sebelum arah gerak percikan disetujui klien membuang berjam-jam waktu render.</p>
</details>
<details>
<summary><h3>E. Evaluasi Artistik dan Fisika: Kapan Harus Melanggar Realisme</h3></summary>
<p><strong>Catatan:</strong> Keseimbangan antara hukum fisika murni dan kebutuhan keterbacaan visual (appeal).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyesuaikan skala waktu, drag, dan gravitasi agar gerak terasa lebih ikonik dan dramatis.</p>
<h4>Poin bahasan</h4><ul><li>Simulasi yang 100% akurat secara fisik terkadang terasa lamban atau membosankan di layar.</li><li>Animator CFX sering menyesuaikan gravitasi (<code>0,7g–1,3g</code>) atau drag sesuai gaya artistik film.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Modulasi gaya artistik tetap konsisten dalam satu shot: simpan seluruh override parameter di catatan shot.</p>
<h4>Rumus &amp; prosedur</h4><p>Mulai dari parameter fisik nyata sebagai jangkar, lalu ubah satu parameter pada satu waktu sesuai catatan review sutradara.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Jubah pahlawan pada adegan dramatis sering menggunakan gravitasi <code>0,75g</code> (<code>-7,36 m/s²</code>) agar melayang lebih anggun saat karakter mendarat. Latihan: Sebutkan 2 risiko jika parameter gravitasi diubah acak antar shot dalam satu adegan.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada evaluasi artistik dan fisika: kapan harus melanggar realisme; rincian studi kasus 4: percikan air produk iklan 15 detik telah ditutup pada Bab 17D, sedangkan kelanjutan menuju skrip pre-flight check sebelum simulasi dibahas pada Bab 18A.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 17D (Studi Kasus 4: Percikan Air Produk Iklan 15 Detik) dan menjadi landasan langsung bagi Bab 18A (Skrip Pre-Flight Check Sebelum Simulasi). Sumber: Erleben et al. (2005); Bridson (2015).</p>
<h4>Kesalahan umum</h4><p>Menyimpang terlalu jauh dari fisika tanpa dasar membuat benda terasa tanpa bobot (floaty) dan kehilangan kredibilitas.</p>
</details>
</details>
<details>
<summary><h2>Bab 18: Otomasi Pipeline, Testing, dan Kontrol Kualitas</h2></summary>
<p><strong>Catatan:</strong> Membahas skrip otomasi pra-flight, rendering flipbook perbandingan versi, manajemen antrean bake farm, dan metrik kualitas CFX.</p>
<details>
<summary><h3>A. Skrip Pre-Flight Check Sebelum Simulasi</h3></summary>
<p><strong>Catatan:</strong> Pemeriksaan otomatis terhadap skala, transformasi beku, normal terbalik, dan nama aset.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menulis daftar uji otomatis sederhana agar masalah teknis terdeteksi dalam hitungan detik.</p>
<h4>Poin bahasan</h4><ul><li>Memeriksa 50 aset secara manual rentan terlewat.</li><li>Skrip pre-flight memeriksa <code>scale == (1,1,1)</code>, jumlah face tak-manifold, dan keutuhan rentang frame.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Syarat lolos: <code>error_count == 0</code> sebelum job dikirim ke antrean bake.</p>
<h4>Rumus &amp; prosedur</h4><p>Jalankan validator pada mesh karakter dan collider tiap kali menerima pembaruan animasi dari departemen rigging/layout.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Dari <code>12</code> aset pakaian dalam satu episode, validator mendeteksi <code>2</code> mesh memiliki skala <code>100,100,100</code> dalam <code>0,4 s</code> sebelum simulasi dimulai. Latihan: Sebutkan 3 uji pre-flight khusus untuk mesh kain tertutup (soft body).</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada skrip pre-flight check sebelum simulasi; rincian evaluasi artistik dan fisika: kapan harus melanggar realisme telah ditutup pada Bab 17E, sedangkan kelanjutan menuju perbandingan visual side-by-side (flipbook review) dibahas pada Bab 18B.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 17E (Evaluasi Artistik dan Fisika: Kapan Harus Melanggar Realisme) dan menjadi landasan langsung bagi Bab 18B (Perbandingan Visual Side-by-Side (Flipbook Review)). Sumber: Alliance for OpenUSD Documentation; SideFX Houdini Documentation.</p>
<h4>Kesalahan umum</h4><p>Melewati pre-flight check saat tenggat mepet hampir selalu memperpanjang total waktu kerja karena bake gagal.</p>
</details>
<details>
<summary><h3>B. Perbandingan Visual Side-by-Side (Flipbook Review)</h3></summary>
<p><strong>Catatan:</strong> Evaluasi objektif perubahan parameter memakai video perbandingan berlabel.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membandingkan versi <code>v02</code> vs <code>v03</code> dengan overlay nama parameter, substep, dan waktu bake.</p>
<h4>Poin bahasan</h4><ul><li>Mengandalkan ingatan visual antar iterasi sering menimbulkan regresi.</li><li>Burn-in metadata (versi, frame, FPS, substep, waktu/frame) mempercepat persetujuan supervisor.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Metrik review: kecepatan siluet, bebas penetrasi, keluwesan lipatan, dan waktu hitung per frame.</p>
<h4>Rumus &amp; prosedur</h4><p>Simpan video playblast ringan (<code>1280×720</code>) untuk tiap versi signifikan di folder review shot.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Perbandingan <code>4 substep</code> (<code>4,2 s/frame</code>) vs <code>8 substep</code> (<code>7,9 s/frame</code>) menunjukkan tidak ada perbedaan visual signifikan pada shot jarak jauh sehingga tim memilih <code>4 substep</code> dan menghemat <code>46,8%</code> waktu farm. Latihan: Hitung penghematan waktu untuk <code>300 frame</code>.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada perbandingan visual side-by-side (flipbook review); rincian skrip pre-flight check sebelum simulasi telah ditutup pada Bab 18A, sedangkan kelanjutan menuju antrean bake, checkpointing, dan recovery dibahas pada Bab 18C.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 18A (Skrip Pre-Flight Check Sebelum Simulasi) dan menjadi landasan langsung bagi Bab 18C (Antrean Bake, Checkpointing, dan Recovery). Sumber: Erleben et al. (2005); SideFX Houdini Documentation.</p>
<h4>Kesalahan umum</h4><p>Mengirim hasil simulasi ke review tanpa burn-in nomor versi dan nomor frame.</p>
</details>
<details>
<summary><h3>C. Antrean Bake, Checkpointing, dan Recovery</h3></summary>
<p><strong>Catatan:</strong> Strategi pembagian simulasi panjang dengan titik simpan berkala agar tahan gangguan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengatur penyimpanan checkpoint state solver tiap <code>N</code> frame untuk melanjutkan tanpa mulai dari nol.</p>
<h4>Poin bahasan</h4><ul><li>Simulasi panjang rawan terputus akibat listrik padam, crash memori, atau batas waktu node farm.</li><li>State checkpoint menyimpan posisi, kecepatan, dan kondisi constraint aktif.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Interval checkpoint ideal: sekitar tiap <code>20–50 frame</code> atau tiap <code>15–20 menit</code> waktu hitung.</p>
<h4>Rumus &amp; prosedur</h4><p>Aktifkan penulisan checkpoint hanya pada 2 titik terakhir (rotasi) agar tidak memenuhi ruang disk.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Bake <code>400 frame</code> mengalami crash di frame <code>360</code>; dengan checkpoint tiap <code>50 frame</code>, simulasi cukup dilanjutkan dari frame <code>350</code> (hanya mengulang <code>10 frame</code>, menghemat <code>350 frame</code> atau <code>87,5%</code> waktu). Latihan: Hitung penghematan waktu jika crash terjadi di frame <code>280</code> dengan interval <code>100 frame</code>.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada antrean bake, checkpointing, dan recovery; rincian perbandingan visual side-by-side (flipbook review) telah ditutup pada Bab 18B, sedangkan kelanjutan menuju rubrik audit kualitas cfx akhir dibahas pada Bab 18D.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 18B (Perbandingan Visual Side-by-Side (Flipbook Review)) dan menjadi landasan langsung bagi Bab 18D (Rubrik Audit Kualitas CFX Akhir). Sumber: SideFX Houdini Documentation; OpenVDB Documentation.</p>
<h4>Kesalahan umum</h4><p>Menyimpan checkpoint di seluruh 400 frame tanpa rotasi dapat melipatgandakan penggunaan disk hingga 3× lipat.</p>
</details>
<details>
<summary><h3>D. Rubrik Audit Kualitas CFX Akhir</h3></summary>
<p><strong>Catatan:</strong> Standar penilaian objektif sebelum cache simulasi dinyatakan siap masuk departemen lighting.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengukur enam dimensi kualitas teknis dan estetika untuk menyetujui cache final.</p>
<h4>Poin bahasan</h4><ul><li>Enam dimensi: (1) bebas penetrasi/interpenetrasi, (2) stabilitas (bebas jitter/NaN), (3) bobot & timing realistis, (4) kesinambungan loop/cut, (5) kesesuaian skala/FPS, (6) kelengkapan cache & atribut.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Nilai tiap dimensi <code>0–2</code> (maksimal <code>12</code>); ambang siap produksi: skor <code>≥ 10</code> tanpa nilai <code>0</code> di dimensi stabilitas dan bebas penetrasi.</p>
<h4>Rumus &amp; prosedur</h4><p>Isi rubrik bersama lead CFX sebelum menutup tiket shot di sistem manajemen produksi.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Shot dengan skor <code>[2, 2, 2, 2, 2, 1] = 11/12</code> (hanya kekurangan metadata kecepatan di 1 file opsional) dapat disetujui dengan catatan, sedangkan skor <code>0</code> di penetrasi wajib dikerjakan ulang. Latihan: Tentukan prioritas perbaikan bila skor stabilitas <code>1</code> dan skor estetika <code>2</code>.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada rubrik audit kualitas cfx akhir; rincian antrean bake, checkpointing, dan recovery telah ditutup pada Bab 18C, sedangkan kelanjutan menuju dokumentasi shot dan serah terima ke lighting dibahas pada Bab 18E.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 18C (Antrean Bake, Checkpointing, dan Recovery) dan menjadi landasan langsung bagi Bab 18E (Dokumentasi Shot dan Serah Terima ke Lighting). Sumber: House & Breen (2000); Bridson (2015).</p>
<h4>Kesalahan umum</h4><p>Meluluskan shot dengan jitter halus yang dianggap 'tak terlihat' hingga akhirnya menonjol di layar besar.</p>
</details>
<details>
<summary><h3>E. Dokumentasi Shot dan Serah Terima ke Lighting</h3></summary>
<p><strong>Catatan:</strong> Paket informasi minimal agar departemen render dapat memakai cache tanpa menebak parameter.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun ringkasan teknis serah terima yang memuat jalur cache, rentang frame, dan catatan motion blur.</p>
<h4>Poin bahasan</h4><ul><li>Departemen lighting perlu mengetahui apakah cache berisi atribut kecepatan (<code>v</code>) atau normal (<code>N</code>).</li><li>Catatan frame cut kamera mencegah motion blur merentangkan geometri secara ekstrem antar potongan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Daftar metadata serah terima: <code>path, version, frame_range, fps, attributes, camera_cuts, collider_ver</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Lampirkan catatan singkat JSON/Markdown tepat di folder rilis final shot bersama video playblast terakhir.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Menyertakan daftar <code>camera_cuts = [101, 245]</code> mencegah renderer menghitung velocity blur melintasi perpindahan kamera frame 100→101. Latihan: Sebutkan 2 risiko jika versi collider yang dipakai CFX berbeda dari versi animasi terbaru.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada dokumentasi shot dan serah terima ke lighting; rincian rubrik audit kualitas cfx akhir telah ditutup pada Bab 18D, sedangkan kelanjutan menuju peta keterkaitan materi buku 09 dibahas pada Bab 19A.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 18D (Rubrik Audit Kualitas CFX Akhir) dan menjadi landasan langsung bagi Bab 19A (Peta Keterkaitan Materi Buku 09). Sumber: Alliance for OpenUSD Documentation.</p>
<h4>Kesalahan umum</h4><p>Mengubah lokasi folder cache final setelah departemen lighting mulai membangun file render.</p>
</details>
</details>
<details>
<summary><h2>Bab 19: Sintesis, Tren Masa Depan, dan Pertanyaan Terbuka</h2></summary>
<p><strong>Catatan:</strong> Merangkum hubungan seluruh subsistem fisika grafika komputer, arah perkembangan machine learning/neural physics, dan proyek akhir integratif.</p>
<details>
<summary><h3>A. Peta Keterkaitan Materi Buku 09</h3></summary>
<p><strong>Catatan:</strong> Integrasi konsep dari hukum Newton dasar hingga pipeline USD dan simulasi multi-fisika.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyatukan pemahaman solver eksplisit, implisit, XPBD, RBD, rambut, partikel, dan SPH dalam satu peta keputusan.</p>
<h4>Poin bahasan</h4><ul><li>Setiap solver adalah kompromi antara kecepatan, stabilitas, kontrol artistik, dan akurasi fisik.</li><li>Tidak ada satu solver tunggal yang unggul di semua skenario industri.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Matriks pemilihan: <code>Real-Time (PBD/XPBD, Chaos)</code> | <code>Hero Film (Vellum/FEM/FLIP)</code> | <code>Mass Debris (RBD+Particle)</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Tinjau ulang keputusan solver tiap proyek berdasarkan tiga kendala utama: resolusi kamera, batas memori, dan jadwal revisi.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Satu adegan peperangan menggabungkan <code>3</code> domain sekaligus: kain jubah (XPBD), kehancuran dinding (RBD + partikel), dan kabut debu (grid/VDB). Latihan: Petakan tiap elemen dalam adegan kapal di badai ke solver yang paling tepat.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada peta keterkaitan materi buku 09; rincian dokumentasi shot dan serah terima ke lighting telah ditutup pada Bab 18E, sedangkan kelanjutan menuju neural physics dan surrogate model berbasis ml dibahas pada Bab 19B.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 18E (Dokumentasi Shot dan Serah Terima ke Lighting) dan menjadi landasan langsung bagi Bab 19B (Neural Physics dan Surrogate Model Berbasis ML). Sumber: Erleben et al. (2005); Bridson (2015); Macklin et al. (2016).</p>
<h4>Kesalahan umum</h4><p>Mempelajari tiap efek sebagai silo terpisah tanpa memahami cara mereka berbagi skala dan batas waktu.</p>
</details>
<details>
<summary><h3>B. Neural Physics dan Surrogate Model Berbasis ML</h3></summary>
<p><strong>Catatan:</strong> Pemanfaatan jaringan saraf untuk mempercepat deformasi pakaian dan fluida secara drastis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami peran model ML sebagai aproksimator cepat dari dataset simulasi offline.</p>
<h4>Poin bahasan</h4><ul><li>Neural cloth deformation dapat memprediksi kerutan realistis langsung dari pose tulang dalam < 1 ms.</li><li>Kekurangannya terletak pada kemampuan generalisasi di luar distribusi pose latihan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Biaya evaluasi inferensi jauh lebih rendah dari solve iteratif penuh: <code>T_infer << T_solve_offline</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan surrogate ML untuk previsualisasi cepat atau pakaian game hero sambil tetap mengaudit batas pose ekstrem.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Dataset <code>2.000</code> frame simulasi kain offline dipakai melatih model ringan yang berjalan <code>50×</code> lebih cepat saat playback interaktif. Latihan: Sebutkan 1 kelemahan utama neural physics saat karakter mengenakan bentuk pakaian baru.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada neural physics dan surrogate model berbasis ml; rincian peta keterkaitan materi buku 09 telah ditutup pada Bab 19A, sedangkan kelanjutan menuju differentiable physics dan optimasi otomatis dibahas pada Bab 19C.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 19A (Peta Keterkaitan Materi Buku 09) dan menjadi landasan langsung bagi Bab 19C (Differentiable Physics dan Optimasi Otomatis). Sumber: Santesteban, Otaduy & Casas (2019), Learning-Based Animation of Clothing for Virtual Try-On (Computer Graphics Forum); Macklin et al. (2016), XPBD.</p>
<h4>Kesalahan umum</h4><p>Menganggap ML sepenuhnya menggantikan pemahaman fisika numerik padahal dataset latih tetap berasal dari solver fisika.</p>
</details>
<details>
<summary><h3>C. Differentiable Physics dan Optimasi Otomatis</h3></summary>
<p><strong>Catatan:</strong> Perhitungan gradien melalui solver fisika untuk menemukan parameter terbaik secara otomatis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan bagaimana differentiable simulation memudahkan pencocokan gerak referensi nyata.</p>
<h4>Poin bahasan</h4><ul><li>Solver konvensional memproses input ke output secara satu arah.</li><li>Differentiable physics memungkinkan optimasi parameter (gesekan, kekakuan, gaya awal) lewat gradient descent.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Fungsi tujuan: <code>min_θ L(sim(θ), target)</code> dengan pembaruan <code>θ ← θ - α ∇_θ L</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Terapkan pada pencocokan karakter gerak kain terhadap rekaman video nyata atau kalibrasi parameter tekstil.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk menyamakan jatuhan kain virtual dengan video referensi <code>60 frame</code>, optimasi gradien mempersempit error posisi dari <code>8 cm</code> ke <code>1,2 cm</code> dalam beberapa puluh iterasi. Latihan: Mengapa tabrakan diskrit kaku sulit didiferensialkan?</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada differentiable physics dan optimasi otomatis; rincian neural physics dan surrogate model berbasis ml telah ditutup pada Bab 19B, sedangkan kelanjutan menuju pertanyaan terbuka: self-collision cepat dan skala besar dibahas pada Bab 19D.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 19B (Neural Physics dan Surrogate Model Berbasis ML) dan menjadi landasan langsung bagi Bab 19D (Pertanyaan Terbuka: Self-Collision Cepat dan Skala Besar). Sumber: Hu et al. (2020), DiffTaichi: Differentiable Programming for Physical Simulation (ICLR 2020); Liang, Lin & Koltun (2019), Differentiable Cloth Simulation for Inverse Problems (NeurIPS 2019).</p>
<h4>Kesalahan umum</h4><p>Mengasumsikan seluruh kontak tajam langsung memiliki gradien mulus tanpa penghalusan (soft contact).</p>
</details>
<details>
<summary><h3>D. Pertanyaan Terbuka: Self-Collision Cepat dan Skala Besar</h3></summary>
<p><strong>Catatan:</strong> Tantangan riset terkini pada pakaian sangat padat, rambut basah kusut, dan fluida berinteraksi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengidentifikasi batas komputasi saat ini agar pembaca siap mengikuti perkembangan standar baru.</p>
<h4>Poin bahasan</h4><ul><li>Self-collision bebas penetrasi pada kecepatan ekstrem dengan biaya konstan tetap menjadi masalah riset aktif.</li><li>Kopling penuh multi-fase (padat-cair-gas-rambut) pada skala film membutuhkan manajemen memori luar biasa.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Area riset aktif: <code>IPC (Incremental Potential Contact)</code>, unified GPU solvers, dan adaptive remeshing.</p>
<h4>Rumus &amp; prosedur</h4><p>Ikuti prosiding ACM SIGGRAPH dan jurnal TOG untuk memantau perbaikan stabilitas solver generasi berikutnya.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Simulasi jutaan helai rambut basah yang saling menempel melibatkan kopling gaya kapiler dan self-collision rapat yang masih memakan jam per detik animasi. Latihan: Bandingkan trade-off antara akurasi IPC dan kecepatan XPBD di game.</p>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi khusus pada pertanyaan terbuka: self-collision cepat dan skala besar; rincian differentiable physics dan optimasi otomatis telah ditutup pada Bab 19C, sedangkan kelanjutan menuju proyek akhir terpadu: shot multi-simulasi 10 detik dibahas pada Bab 19E.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dari Bab 19C (Differentiable Physics dan Optimasi Otomatis) dan menjadi landasan langsung bagi Bab 19E (Proyek Akhir Terpadu: Shot Multi-Simulasi 10 Detik). Sumber: Bridson (2015); House & Breen (2000).</p>
<h4>Kesalahan umum</h4><p>Menganggap seluruh masalah stabilitas simulasi sudah sepenuhnya tuntas di industri.</p>
</details>
<details>
<summary><h3>E. Proyek Akhir Terpadu: Shot Multi-Simulasi 10 Detik</h3></summary>
<p><strong>Catatan:</strong> Rancangan tugas puncak yang menggabungkan kain, rambut, rigid body, dan partikel dalam satu shot.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membangun, mengaudit, mem-bake, dan memaketkan satu shot multi-simulasi siap render.</p>
<h4>Poin bahasan</h4><ul><li>Shot menampilkan karakter berjalan melewati tirai (cloth) saat tiang/benda jatuh (RBD) memicu debu (partikel) dan rambut tergerai (hair).</li><li>Seluruh hasil diserahkan dalam cache terbuka (<code>.abc</code>/<code>.usd</code>) lengkap dengan laporan QA.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Target spesifikasi: <code>240 frame @ 24 FPS</code>, <code>0</code> NaN, penetrasi tak terlihat pada playblast 1080p, catatan ukuran cache lengkap.</p>
<h4>Rumus &amp; prosedur</h4><p>Kerjakan berurutan: (1) validasi pre-flight, (2) bake tirai + jubah, (3) bake rambut, (4) bake RBD + partikel debu, (5) review flipbook & QA gate.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Alokasi anggaran disk proyek akhir: jubah <code>180 MB</code>, tirai <code>120 MB</code>, rambut <code>260 MB</code>, RBD <code>45 MB</code>, debu <code>65 MB</code> → total <code>670 MB</code> per versi. Latihan: Buat jadwal waktu bake dan daftar risiko utama untuk shot 10 detik Anda.</p>
<h4>Batas Cakupan</h4><p>Pembahasan difokuskan pada integrasi akhir proyek akhir terpadu: shot multi-simulasi 10 detik dalam lingkungan produksi CFX; tahap retargeting mocap (Buku 10) serta pencahayaan/rendering (Buku 11) berada di luar buku ini.</p>
<h4>Keterkaitan</h4><p>Menyatukan seluruh materi mulai dari Bab 19D (Pertanyaan Terbuka: Self-Collision Cepat dan Skala Besar) hingga serah terima cache simulasi menuju Buku 11 (lighting dan rendering). Sumber: Erleben et al. (2005); Bridson (2015); Alliance for OpenUSD.</p>
<h4>Kesalahan umum</h4><p>Melompat langsung ke proses render final tanpa mengarsipkan metadata parameter solver dan versi cache.</p>
</details>
</details>
