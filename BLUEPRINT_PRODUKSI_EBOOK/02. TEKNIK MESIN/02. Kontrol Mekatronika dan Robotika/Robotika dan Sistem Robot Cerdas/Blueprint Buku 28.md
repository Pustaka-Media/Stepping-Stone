<h1>Dari Titik ke Sudut Sendi: Inverse Kinematics dan Solusi untuk 6-DOF</h1>

<h2>Identitas Buku 28</h2>
<ul>
  <li><strong>Bidang:</strong> 02. Teknik Mesin</li>
  <li><strong>Cabang:</strong> Kontrol Mekatronika dan Robotika</li>
  <li><strong>Rumpun:</strong> Robotika dan Sistem Robot Cerdas</li>
  <li><strong>Nomor Buku:</strong> Buku 28</li>
  <li><strong>Judul:</strong> Dari Titik ke Sudut Sendi: Inverse Kinematics dan Solusi untuk 6-DOF</li>
  <li><strong>Total Bab &amp; Subbab:</strong> 19 bab, 97 subbab (variasi 5–6 subbab per bab)</li>
</ul>

<h2>Daftar Bab Buku 28</h2>

<p><strong>Batas Cakupan:</strong> Inverse kinematics: solusi tertutup (geometrik dan aljabar untuk geometri standar PUMA 560, robot artikulasi modern, serta tipe UR tiga sumbu sejajar), solusi numerik pengantar (Newton–Raphson dan Damped Least Squares / Levenberg–Marquardt); konfigurasi ganda (elbow up/down, shoulder left/right, wrist flip/no-flip) dan pemilihan cabang solusi; singularitas pergelangan (wrist singularity), siku, dan bahu secara geometris; ketersediaan solusi dan jumlah DOF; contoh terhitung pada manipulator 2R, 3R, SCARA, dan 6-DOF tipikal industri; serta verifikasi solusi dengan forward kinematics (FK). TIDAK membahas derivasi penuh Jacobian, manipulabilitas, conditioning, dan statika robot (milik Buku 29), tidak membahas dinamika manipulator (milik Buku 30), tidak membahas kinematika mobile robot (milik Buku 31), tidak membahas algoritma path planning (milik Buku 35), dan tidak membahas optimasi trajektori mendalam (di luar cakupan seri ini).</p>

<details>
<summary><h2>Bab 1: Merumuskan Masalah Inverse Kinematics pada Manipulator Industri</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan perbedaan arah antara forward kinematics dan inverse kinematics, mendefinisikan ruang kerja serta pose target 6-DOF, dan menetapkan kontrak verifikasi numerik tanpa mengulang derivasi matriks transformasi homogen dari Buku 27.</p>
  <details>
  <summary><h3>A. Pemetaan Ruang Tugas ke Ruang Sendi dan Kontrak Solusi IK</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan arah balik pemetaan kinematika dari pose ujung-efektor ke vektor sudut sendi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merumuskan masalah inverse kinematics (IK) sebagai pencarian vektor sendi q yang menghasilkan pose target T_target pada batas toleransi posisi dan orientasi.</p>
  <h4>Poin bahasan</h4><p>Perbedaan input-output FK dan IK; persamaan pemetaan nonlinier f(q) = T_target; kriteria residu posisi e_p dan orientasi e_R; alur verifikasi tertutup dengan FK.</p>
  <h4>Definisi &amp; notasi</h4><p>Vektor sendi q ∈ R^n dalam rad (sendi putar) atau m (sendi prismatik); pose target T_target ∈ SE(3) memuat vektor posisi p ∈ R^3 (m) dan matriks rotasi R ∈ SO(3). Sumber: Craig (2022), Bab 4.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan T_target = [R_d, p_d; 0, 1], lalu selesaikan f(q) = T_target sehingga ||p(q) - p_d|| &lt;= eps_p dan sudut error orientasi theta_e &lt;= eps_R. Langkah: (1) kunci kerangka basis dan TCP; (2) nyatakan target dalam basis robot; (3) pilih metode analitik atau numerik; (4) uji kembali via FK.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lengan 6R diminta menempatkan TCP di p_d = (0,45; 0,20; 0,30) m dengan toleransi eps_p = 0,0005 m dan eps_R = 0,002 rad. Jika hasil FK memberi p(q) = (0,4502; 0,1999; 0,3001) m, maka ||e_p|| = 0,000245 m, dinyatakan lolos. Latihan: hitung ||e_p|| untuk p(q) = (0,4506; 0,2000; 0,3000) m dan putuskan status penerimaan.</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk manipulator serial rantai terbuka 6-DOF; tidak menurunkan ulang matriks rotasi atau tabel DH yang merupakan materi Buku 27.</p>
  <h4>Keterkaitan</h4><p>Mengambil keluaran FK dari Buku 27 sebagai fungsi referensi dan mendasari Subbab 1B tentang keberadaan solusi. Sumber: Craig (2022), Bab 4; Lynch &amp; Park (2017), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan ukuran galat posisi dalam milimeter dengan toleransi sudut dalam radian tanpa pemisahan metrik.</p>
  </details>
  <details>
  <summary><h3>B. Keberadaan Solusi, Batas Jangkauan, dan Ruang Kerja Manipulator</h3></summary>
  <p><strong>Catatan:</strong> Menguji apakah suatu pose target berada di dalam ruang kerja yang dapat dijangkau secara kinematik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan ruang kerja cekatan (dexterous workspace) dan ruang kerja jangkauan (reachable workspace) untuk menyaring target mustahil sebelum solver IK dijalankan.</p>
  <h4>Poin bahasan</h4><p>Reachable vs dexterous workspace; batas panjang tautan r_max dan r_min; pemeriksaan ketaksamaan segitiga pada jarak target; dampak batas fisik sudut sendi q_min hingga q_max.</p>
  <h4>Definisi &amp; notasi</h4><p>r_w adalah jarak radial pusat pergelangan dari sumbu bahu (m); L_2 dan L_3 adalah panjang lengan atas dan lengan bawah (m); q_i ∈ [q_{i,min}, q_{i,max}] menyatakan batas mekanik sendi ke-i. Sumber: Spong, Hutchinson, &amp; Vidyasagar (2020), Bab 5.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk lengan 2-tautan planar efektif, syarat keberadaan posisi adalah |L_2 - L_3| &lt;= r_w &lt;= L_2 + L_3. Langkah: (1) hitung pusat pergelangan p_w; (2) ukur jarak r_w dari pusat bahu; (3) bandingkan terhadap [|L_2 - L_3|, L_2 + L_3]; (4) tolak target di luar interval sebelum menghitung arccos.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan L_2 = 0,40 m dan L_3 = 0,35 m, rentang radial sah adalah 0,05 m &lt;= r_w &lt;= 0,75 m. Target r_w = 0,82 m menghasilkan argumen kosinus &gt; 1 dan harus ditolak sejak prapemeriksaan. Latihan: uji kelayakan r_w = 0,03 m dan r_w = 0,68 m.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada syarat perlu geometris ruang kerja; tidak mencakup perencanaan lintasan bebas tabrakan yang dibahas di Buku 35.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat bagi seluruh cabang solver tertutup pada Bab 4 hingga Bab 9 dan mengantisipasi kegagalan domain trigonometri. Sumber: Spong, Hutchinson, &amp; Vidyasagar (2020), Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Langsung memanggil fungsi acos tanpa mengecek apakah argumen berada pada selang [-1, 1], sehingga memicu galat NaN.</p>
  </details>
  <details>
  <summary><h3>C. Hubungan Jumlah Derajat Kebebasan (DOF) terhadap Solusi IK</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis pengaruh jumlah sendi terhadap tipe solusi unik, berhingga, tak hingga, atau tak ada.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengklasifikasikan manipulator under-actuated (n &lt; m), non-redundant (n = m), dan redundant (n &gt; m) berdasarkan dimensi ruang tugas m.</p>
  <h4>Poin bahasan</h4><p>Dimensi ruang tugas SE(3) bernilai m = 6; perbandingan n &lt; 6, n = 6, dan n &gt; 6; ruang nol (null space) sederhana pada manipulator 7R; implikasi jumlah persamaan nonlinier vs variabel.</p>
  <h4>Definisi &amp; notasi</h4><p>n adalah jumlah sendi aktif independen; m adalah jumlah kendala posisi dan orientasi tugas (m = 6 untuk pose 3D penuh, m = 3 untuk posisi 3D saja). Sumber: Siciliano et al. (2009), Bab 2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi selisih r = n - m: jika r &lt; 0 sistem over-constrained (hanya pose subruang khusus yang eksak); jika r = 0 solusi terisolasi dan berhingga (umumnya hingga 16 solusi untuk 6R umum); jika r &gt; 0 terdapat himpunan solusi kontinu berdimensi r. Langkah: tetapkan tugas dulu sebelum menilai kecukupan sendi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: robot 4-DOF SCARA diberi target posisi (x, y, z) dan yaw phi (m = 4), sehingga r = 0 dan solusi posisi/yaw berhingga; jika dipaksa memenuhi roll dan pitch bebas (m = 6), maka r = -2 dan solusi eksak umumnya tidak ada. Latihan: tentukan nilai r untuk robot 6R yang hanya diminta menjaga posisi (x, y, z).</p>
  <h4>Batas Cakupan</h4><p>Membahas konsekuensi aljabar jumlah DOF pada pencarian pose statis; tidak menurunkan kendali null-space kecepatan (milik Buku 29).</p>
  <h4>Keterkaitan</h4><p>Menjelaskan mengapa manipulator industri standar memakai 6 sendi untuk tugas ruang 3D penuh sebelum masuk ke kriteria Pieper di Bab 3. Sumber: Siciliano et al. (2009), Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menganggap robot 6-DOF selalu memiliki solusi unik hanya karena jumlah variabel sama dengan jumlah persamaan.</p>
  </details>
  <details>
  <summary><h3>D. Multiplisitas Solusi Nonlinier dan Fenomena Konfigurasi Ganda</h3></summary>
  <p><strong>Catatan:</strong> Mengenali mengapa persamaan trigonometri dalam IK menghasilkan beberapa himpunan sudut untuk satu pose.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan asal cabang solusi ganda (shoulder left/right, elbow up/down, wrist flip/no-flip) pada manipulator artikulasi 6R.</p>
  <h4>Poin bahasan</h4><p>Simetri sinus dan kosinus; perubahan tanda akar kuadrat pada persamaan kuadrat IK; 8 cabang tipikal lengan PUMA/6R spherical wrist; batas atas 16 solusi untuk 6R umum.</p>
  <h4>Definisi &amp; notasi</h4><p>s_b ∈ {+1, -1} penanda cabang bahu (left/right); s_e ∈ {+1, -1} penanda siku (up/down); s_w ∈ {+1, -1} penanda pergelangan (flip/no-flip). Sumber: Craig (2022), Bab 4.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kombinasi tiga sakelar biner pada robot 6R dengan pergelangan sferis menghasilkan maksimum 2 x 2 x 2 = 8 cabang konfigurasi: K = (s_b, s_e, s_w). Langkah: (1) catat setiap langkah akar plus-minus saat eliminasi aljabar; (2) petakan ke flag konfigurasi; (3) simpan seluruh cabang valid sebelum seleksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika sebuah lengan 6R memiliki dua nilai theta_1 valid, masing-masing melahirkan dua nilai theta_3 valid, dan masing-masing melahirkan dua pasangan (theta_4, theta_5, theta_6), total kandidat adalah 2 x 2 x 2 = 8 solusi. Latihan: berapa kandidat tersisa jika batas sendi menolak salah satu nilai theta_1?</p>
  <h4>Batas Cakupan</h4><p>Pengenalan konseptual cabang ganda; mekanisme kuantitatif seleksi cabang dibahas terpisah pada Bab 12.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar langsung bagi Bab 12 (Pemilihan Cabang Solusi) dan mencegah lonjakan sendi mendadak saat pindah pose. Sumber: Craig (2022), Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Mengembalikan solusi pertama yang ditemukan solver tanpa menandai indeks konfigurasi (s_b, s_e, s_w).</p>
  </details>
  <details>
  <summary><h3>E. Kriteria Kinerja dan Toleransi Presisi Mengacu ISO 9283:1998</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan target toleransi algoritmik IK terhadap spesifikasi akurasi dan repeatability robot industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan galat numerik solver IK dari galat mekanik/kalibrasi robot sesuai terminologi ISO 9283:1998.</p>
  <h4>Poin bahasan</h4><p>Pose accuracy (AP) vs pose repeatability (RP); pemisahan anggaran galat solver IK dari defleksi mekanik dan backlash; ukuran residu posisi sub-mikrometer pada implementasi perangkat lunak.</p>
  <h4>Definisi &amp; notasi</h4><p>AP_p adalah deviasi posisi rata-rata terhadap pose perintah (mm); RP_l adalah radius bola sebaran keterulangan pose (mm) per ISO 9283:1998. Sumber: ISO 9283:1998.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan anggaran toleransi solver jauh lebih kecil dari RP_l pabrikan, misal eps_p &lt;= 0,01 x RP_l untuk solver numerik. Langkah: (1) baca spesifikasi RP robot dari lembar data; (2) tentukan eps_p dan eps_R solver; (3) verifikasi bahwa galat pembulatan float64 berada jauh di bawah eps_p.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: robot industri memiliki RP = ±0,02 mm. Agar algoritme IK tidak menyumbang galat berarti, solver numerik ditargetkan berhenti pada eps_p &lt;= 0,0002 mm (2 x 10^-7 m). Latihan: tentukan batas eps_p untuk robot paletisasi dengan RP = ±0,10 mm.</p>
  <h4>Batas Cakupan</h4><p>Hanya mengatur target toleransi perhitungan IK; tidak membahas prosedur uji metrologi lengkap laser tracker ISO 9283 di lantai pabrik.</p>
  <h4>Keterkaitan</h4><p>Melengkapi kontrak verifikasi pada Subbab 1A dan menjadi acuan uji konvergensi solver iteratif pada Bab 15 hingga Bab 17. Sumber: ISO 9283:1998.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan akurasi pose hasil solver FK/IK matematis (orde mikrometer) dengan akurasi aktual lengan fisik di lapangan.</p>
  </details>
  <details>
  <summary><h3>F. Taksonomi Metode Penyelesaian: Analitik, Geometrik, dan Numerik</h3></summary>
  <p><strong>Catatan:</strong> Menyusun peta keputusan pemilihan metode IK berdasarkan arsitektur mekanik dan kendala waktu nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih antara metode tertutup (aljabar/geometrik) dan metode numerik iteratif sesuai geometri robot serta kebutuhan siklus kontrol.</p>
  <h4>Poin bahasan</h4><p>Perbandingan kecepatan, kelengkapan cabang, generalitas geometri, dan kerentanan terhadap singularitas antara closed-form dan numerik; alur keputusan arsitektur solver.</p>
  <h4>Definisi &amp; notasi</h4><p>Closed-form berarti solusi eksplisit berbasis fungsi elementer (atan2, sqrt, acos); numerik berarti iterasi q_{k+1} = q_k + delta_q menuju toleransi. Sumber: Lynch &amp; Park (2017), Bab 6.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan pohon keputusan: (1) apakah robot memenuhi kriteria Pieper (Bab 3)? Jika ya, utamakan closed-form; (2) apakah seluruh cabang dibutuhkan untuk optimasi lintasan global? Jika ya, gunakan closed-form; (3) jika geometri non-standar (offset bahu/pergelangan kompleks), gunakan numerik Newton-Raphson atau DLS.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sel las menggunakan robot 6R pergelangan sferis dengan siklus kontrol 4 ms membutuhkan 8 cabang konsisten -&gt; pilih closed-form. Prototipe lengan 6R asimetris untuk riset tanpa offset perpotongan -&gt; pilih DLS numerik. Latihan: pilih metode untuk manipulator 7R kolaboratif.</p>
  <h4>Batas Cakupan</h4><p>Tinjauan komparatif tingkat arsitektur; derivasi penuh masing-masing metode dilakukan pada Bab 4 hingga Bab 11.</p>
  <h4>Keterkaitan</h4><p>Menjadi peta jalan bagi seluruh sisa buku, memetakan Bab 4–9 (tertutup) dan Bab 10–11 (numerik). Sumber: Lynch &amp; Park (2017), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Memakai solver iteratif lambat secara membabi buta pada robot 6R standar yang sebenarnya memiliki solusi eksak cepat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Alat Trigonometri dan Representasi Target untuk IK</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengemas fungsi trigonometri dua argumen, persamaan linear harmonik, dan penyiapan pose target dalam kerangka kerja yang siap dipakai pada derivasi IK tanpa mengulang teori matriks rotasi dasar.</p>
  <details>
  <summary><h3>A. Keunggulan Fungsi atan2 Dibandingkan asin dan acos</h3></summary>
  <p><strong>Catatan:</strong> Menjamin pemulihan kuadran sudut penuh pada rentang (-pi, pi] dalam persamaan IK.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengganti panggilan asin atau acos mentah dengan atan2(y, x) untuk menjaga keunikan kuadran dan kestabilan numerik dekat sudut ekstrem.</p>
  <h4>Poin bahasan</h4><p>Ambiguitas tanda pada asin dan acos; kepekaan turunan acos(u) saat |u| mendekati 1; konversi pasangan (sin theta, cos theta) ke theta tunggal.</p>
  <h4>Definisi &amp; notasi</h4><p>atan2(y, x) ∈ (-pi, pi] (rad) memetakan koordinat kartesius (x, y) ke sudut polar penuh dengan mempertimbangkan tanda kedua argumen. Sumber: Craig (2022), Bab 4.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila cos theta = c dan sin theta = ±sqrt(1 - c^2), hitung theta = atan2(±sqrt(max(0, 1 - c^2)), c). Langkah: (1) pastikan |c| &lt;= 1 (atau clamp ringan untuk residu 10^-15); (2) hitung akar non-negatif; (3) pilih tanda + atau - untuk dua cabang; (4) panggil atan2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk c = -0,5, akar memberi s = ±0,866025. atan2(+0,866025, -0,5) = +2,0944 rad (+120°), sedangkan atan2(-0,866025, -0,5) = -2,0944 rad (-120°). Latihan: hitung kedua sudut untuk c = 0,8.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada aplikasi fungsi trigonometri untuk ekstraksi sudut sendi; tidak membahas implementasi pustaka matematika IEEE 754 internal.</p>
  <h4>Keterkaitan</h4><p>Dipakai berulang kali pada Bab 4 (lengan planar), Bab 6 (PUMA 560), dan Bab 8 (pergelangan sferis). Sumber: Craig (2022), Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan atan(y/x) yang memicu pembagian dengan nol saat x = 0 dan gagal membedakan kuadran II dari IV.</p>
  </details>
  <details>
  <summary><h3>B. Menyelesaikan Persamaan Linear Harmonik a cos θ + b sin θ = c</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan pola persamaan trigonometri paling sering muncul pada eliminasi aljabar IK.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan dua solusi tertutup untuk persamaan a cos theta + b sin theta = c menggunakan substitusi polar maupun setengah-sudut.</p>
  <h4>Poin bahasan</h4><p>Syarat eksistensi c^2 &lt;= a^2 + b^2; substitusi polar a = r cos phi, b = r sin phi; verifikasi kesetaraan dengan substitusi setengah-sudut Weierstrass t = tan(theta/2).</p>
  <h4>Definisi &amp; notasi</h4><p>r = sqrt(a^2 + b^2) &gt;= 0; phi = atan2(b, a) (rad); dua cabang solusi dibedakan tanda akar sqrt(a^2 + b^2 - c^2). Sumber: Craig (2022), Lampiran C.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung r = sqrt(a^2 + b^2). Jika |c| &gt; r, tidak ada solusi riil. Jika |c| &lt;= r, hitung phi = atan2(b, a) dan theta = phi ± atan2(sqrt(r^2 - c^2), c). Langkah: (1) uji |c| &lt;= r; (2) hitung phi; (3) keluarkan dua sudut dan bungkus ke (-pi, pi].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: selesaikan 3 cos theta + 4 sin theta = 5. Didapat r = 5, phi = atan2(4, 3) = 0,9273 rad, sqrt(25 - 25) = 0, sehingga theta unik = 0,9273 rad (53,13°). Latihan: cari dua solusi untuk 3 cos theta + 4 sin theta = 0.</p>
  <h4>Batas Cakupan</h4><p>Hanya menangani persamaan satu variabel sudut; sistem kopel dua variabel diselesaikan dengan metode eliminasi di Bab 7.</p>
  <h4>Keterkaitan</h4><p>Menjadi rumus inti penyelesaian theta_1 pada lengan dengan offset bahu d_3 maupun theta_2 pada geometri 3R spasial. Sumber: Craig (2022), Lampiran C.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan cabang tanda negatif pada akar sehingga kehilangan separuh solusi konfigurasi robot yang valid.</p>
  </details>
  <details>
  <summary><h3>C. Substitusi Setengah-Sudut dan Eliminasi Polinomial Derajat Rendah</h3></summary>
  <p><strong>Catatan:</strong> Mengubah persamaan trigonometri IK menjadi persamaan polinomial aljabar melalui variabel u = tan(theta/2).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan identitas Weierstrass untuk mengubah ekspresi sinus-kosinus menjadi bentuk kuadratik atau kuartik.</p>
  <h4>Poin bahasan</h4><p>Identitas sin theta = 2u/(1+u^2) dan cos theta = (1-u^2)/(1+u^2); penanganan khusus kasus theta = ±pi (u -&gt; tak hingga); hubungan derajat polinomial dengan jumlah cabang solusi.</p>
  <h4>Definisi &amp; notasi</h4><p>u = tan(theta/2) ∈ R; transformasi mengubah a cos theta + b sin theta = c menjadi (c + a) u^2 - 2 b u + (c - a) = 0. Sumber: Siciliano et al. (2009), Bab 2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusikan sin theta dan cos theta ke persamaan target, kalikan dengan (1 + u^2), lalu kumpulkan koefisien pangkat u. Langkah: (1) selesaikan akar riil u_i; (2) kembalikan theta_i = 2 atan(u_i); (3) periksa secara terpisah apakah c + a = 0 (kasus theta = pi).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: selesaikan cos theta = -1. Diperoleh a=1, b=0, c=-1 sehingga koefisien u^2 adalah c+a=0. Pemeriksaan kasus khusus mengonfirmasi theta = pi rad. Latihan: ubah 2 cos theta + 1 sin theta = 1 menjadi persamaan kuadrat dalam u.</p>
  <h4>Batas Cakupan</h4><p>Dibatasi pada manipulasi simbolik pengantar; tidak membahas eliminasi resultan dialitik 16x16 untuk manipulator 6R umum.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan secara aljabar mengapa 6R sederhana melahirkan persamaan kuadrat (2 cabang) per submasalah. Sumber: Siciliano et al. (2009), Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Lupa memeriksa kemungkinan solusi theta = ±pi ketika koefisien suku u^2 bernilai nol.</p>
  </details>
  <details>
  <summary><h3>D. Normalisasi Kerangka Base, Flange, dan Tool Center Point (TCP)</h3></summary>
  <p><strong>Catatan:</strong> Mengonversi pose kerja di ruang meja atau benda kerja ke pose flange mekanik sebelum dipecahkan solver IK.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung matriks target flange T_0^6 dari pose TCP dalam kerangka user frame T_w^TCP.</p>
  <h4>Poin bahasan</h4><p>Rantai perkalian balik T_0^6 = (T_0^w) (T_w^TCP) (T_6^TCP)^(-1); perbedaan posisi ujung pahat vs titik potong sumbu pergelangan; pemeriksaan ortonormalitas R_0^6.</p>
  <h4>Definisi &amp; notasi</h4><p>T_0^w transformasi basis robot ke meja kerja; T_6^TCP offset pahat/gripper dari flange; R^(-1) = R^T karena sifat ortogonal SO(3). Sumber: Spong, Hutchinson, &amp; Vidyasagar (2020), Bab 5.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan invers blok SE(3): T^(-1) = [R^T, -R^T p; 0, 1]. Langkah: (1) inversikan T_6^TCP secara analitik tanpa invers matriks numerik umum; (2) kalikan berurutan dari kanan atau kiri sesuai konvensi kerangka; (3) periksa det(R_0^6) ≈ +1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika T_6^TCP hanya berupa translasi z sebesar d_t = 0,15 m (R = I), maka p_6 = p_TCP - 0,15 r_z, dengan r_z adalah kolom ketiga R_0^6. Latihan: hitung p_6 bila p_TCP = (0,5; 0,0; 0,4) m dan r_z = (1, 0, 0)^T.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan kalibrasi TCP sudah diketahui; tidak membahas prosedur kalibrasi 4-titik di lantai pabrik.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan definisi frame dari Buku 27 langsung ke input pusat pergelangan p_w pada Bab 3 dan Bab 8. Sumber: Spong, Hutchinson, &amp; Vidyasagar (2020), Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengurangkan panjang pahat pada sumbu z basis robot padahal pahat sedang menghadap miring atau horizontal.</p>
  </details>
  <details>
  <summary><h3>E. Pembungkusan Sudut (Angle Wrapping) dan Toleransi Residu Numerik</h3></summary>
  <p><strong>Catatan:</strong> Menjaga konsistensi representasi sudut kontinu di sekitar diskontinuitas -pi dan +pi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan operasi wrapToPi serta menghitung jarak sudut terpendek antar dua konfigurasi sendi.</p>
  <h4>Poin bahasan</h4><p>Diskontinuitas cabang -180° dan +180°; fungsi modulo sudut; penanganan galat pembulatan floating-point pada batas 1,0000000000000002 di dalam fungsi acos.</p>
  <h4>Definisi &amp; notasi</h4><p>wrap(theta) = ((theta + pi) mod 2pi) - pi ∈ [-pi, pi); jarak sudut terpendek delta_theta = wrap(theta_2 - theta_1). Sumber: Lynch &amp; Park (2017), Bab 6.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung d = wrap(q_kandidat - q_sekarang) untuk setiap sendi putar saat membandingkan cabang solusi. Langkah: (1) bungkus sudut ke [-pi, pi); (2) cek apakah sendi memiliki batas mekanik lebih dari ±pi (multi-turn); (3) lakukan clamping c ∈ [-1, 1] hanya bila |c| - 1 &lt;= 10^-9.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: selisih aritmetika antara q_1 = +3,10 rad dan q_2 = -3,10 rad tampak sebesar 6,20 rad, tetapi setelah wrap(q_2 - q_1) jarak terpendeknya hanya +0,0832 rad. Latihan: hitung jarak sudut terpendek antara +175° dan -172°.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada aritmetika sudut skalar untuk solver IK; tidak membahas interpolasi kuaternion SLERP (di luar cakupan).</p>
  <h4>Keterkaitan</h4><p>Prasyarat mutlak untuk fungsi biaya pemilihan cabang terdekat pada Bab 12 dan deteksi konvergensi iterasi di Bab 10. Sumber: Lynch &amp; Park (2017), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menghitung |q_2 - q_1| secara mentah sehingga robot memilih memutar 355° alih-alih 5° melewati garis ±180°.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Kriteria Pieper dan Pemisahan Kinematika (Kinematic Decoupling)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan syarat struktural klasik yang memungkinkan masalah IK 6-DOF dipecah menjadi submasalah posisi 3-DOF dan submasalah orientasi 3-DOF secara eksak.</p>
  <details>
  <summary><h3>A. Pernyataan Kriteria Pieper (1968) pada Manipulator 6R</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi syarat geometris perpotongan tiga sumbu sendi berurutan untuk menjamin solusi tertutup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi tabel DH sebuah manipulator 6-DOF untuk memastikan apakah robot memenuhi kriteria Pieper.</p>
  <h4>Poin bahasan</h4><p>Sejarah singkat disertasi Donald L. Pieper (1968); dua kasus umum Pieper: tiga sumbu berpotongan di satu titik (spherical wrist) atau tiga sumbu sejajar; implikasi pada industri.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada spherical wrist, sumbu sendi 4, 5, dan 6 berpotongan di satu titik pusat pergelangan p_w sehingga d_6 hanya menggeser flange sepanjang z_6. Sumber: Pieper (1968); Craig (2022), Bab 4.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa parameter DH: apakah a_4 = 0, a_5 = 0, dan d_5 = 0 (konfigurasi ZYZ/ZXZ tipikal dengan pergeseran akhir d_6)? Jika ya, titik potong sendi 4–5–6 tetap diam relatif terhadap link 3 dan memenuhi kriteria Pieper. Langkah: inspeksi baris 4–6 tabel DH dan verifikasi secara skematis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: manipulator PUMA 560 dan banyak lengan industri ABB/FANUC/KUKA klasik memiliki spherical wrist (a_4=a_5=0, d_5=0) sehingga memenuhi Pieper. Sebaliknya, UR5 tidak memiliki spherical wrist namun punya tiga sumbu sejajar (2, 3, 4) yang juga memenuhi kasus paralel Pieper. Latihan: periksa apakah lengan dengan d_5 = 0,08 m masih memiliki spherical wrist.</p>
  <h4>Batas Cakupan</h4><p>Menilai keterpecahan tertutup struktural; tidak menurunkan polinomial derajat-16 untuk manipulator 6R tanpa kriteria Pieper.</p>
  <h4>Keterkaitan</h4><p>Landasan teoretis seluruh pemisahan Bab 6 hingga Bab 8. Sumber: Pieper (1968); Craig (2022), Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Mengira semua robot 6R yang dijual di pasar otomatis punya spherical wrist dan bisa langsung dihitung dengan rumus wrist center tunggal.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung Posisi Pusat Pergelangan (Wrist Center Position)</h3></summary>
  <p><strong>Catatan:</strong> Menentukan koordinat 3D titik potong sumbu pergelangan p_w hanya dari pose target T_0^6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung vektor posisi pusat pergelangan p_w dari posisi flange p_d, arah sumbu pendekatan r_z, dan panjang offset d_6.</p>
  <h4>Poin bahasan</h4><p>Geometri vektor p_w = p_d - d_6 * r_z; independensi p_w dari sudut sendi 4, 5, dan 6; perbedaan antara d_6 flange dan jarak total hingga TCP.</p>
  <h4>Definisi &amp; notasi</h4><p>p_w = (w_x, w_y, w_z)^T ∈ R^3 (m); p_d = (p_x, p_y, p_z)^T ∈ R^3 (m); r_z = (r_{13}, r_{23}, r_{33})^T adalah kolom ketiga matriks rotasi R_0^6. Sumber: Spong, Hutchinson, &amp; Vidyasagar (2020), Bab 5.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan persamaan decoupling posisi: p_w = p_d - d_6 * R_0^6 * [0, 0, 1]^T = p_d - d_6 * r_z. Langkah: (1) pastikan kerangka 6 memiliki sumbu z_6 searah sumbu sendi 6; (2) tarik mundur sejauh d_6 sepanjang r_z; (3) jika ada TCP offset pada z_6 sebesar d_t, gunakan d_total = d_6 + d_t.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: diberikan p_d = (0,60; 0,20; 0,50) m, r_z = (0, 0, -1)^T (menghadap lurus ke bawah), dan d_6 = 0,10 m. Maka p_w = (0,60; 0,20; 0,50) - 0,10(0, 0, -1) = (0,60; 0,20; 0,60) m. Latihan: hitung p_w jika r_z = (1, 0, 0)^T.</p>
  <h4>Batas Cakupan</h4><p>Berlaku ketat untuk lengan dengan pergelangan sferis; tidak berlaku jika a_5 atau d_5 tidak nol.</p>
  <h4>Keterkaitan</h4><p>Menyediakan input langsung bagi submasalah posisi 3-DOF pada Bab 6 dan Bab 7. Sumber: Spong, Hutchinson, &amp; Vidyasagar (2020), Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan d_6 alih-alih mengurangkannya sehingga pusat pergelangan terdorong maju melewati flange.</p>
  </details>
  <details>
  <summary><h3>C. Pemisahan Matriks Orientasi R_3^6 untuk Submasalah Pergelangan</h3></summary>
  <p><strong>Catatan:</strong> Mengisolasi rotasi tiga sendi terakhir setelah tiga sendi pertama diketahui.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan persamaan R_3^6 = (R_0^3(q_1, q_2, q_3))^T * R_0^6 untuk menjadi input penyelesaian theta_4, theta_5, dan theta_6.</p>
  <h4>Poin bahasan</h4><p>Rantai perkalian rotasi R_0^6 = R_0^3 * R_3^6; sifat ortogonal invers rotasi; ketergantungan cabang orientasi pada cabang posisi yang dipilih.</p>
  <h4>Definisi &amp; notasi</h4><p>R_0^3(theta_1, theta_2, theta_3) ∈ SO(3) berasal dari FK tiga sendi pertama; R_3^6 ∈ SO(3) adalah matriks rotasi relatif pergelangan. Sumber: Craig (2022), Bab 4.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung R_0^3 untuk setiap kandidat triplet (theta_1, theta_2, theta_3) yang valid. Kemudian hitung R_3^6 = (R_0^3)^T * R_0^6. Langkah: (1) pastikan R_0^3 sudah dinormalisasi; (2) lakukan perkalian matriks 3x3; (3) periksa determinan R_3^6 mendekati +1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila satu pose target memiliki 4 kandidat posisi (theta_1, theta_2, theta_3) yang valid, maka harus dihitung 4 matriks R_3^6 yang berbeda sebelum diekstraksi ke (theta_4, theta_5, theta_6). Latihan: jelaskan mengapa transpose dapat menggantikan invers pada R_0^3.</p>
  <h4>Batas Cakupan</h4><p>Penurunan rumus sudut Euler pergelangan ZYZ/ZXZ dari R_3^6 dilakukan secara khusus pada Bab 8.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan langsung dari Bab 6/7 (posisi) ke Bab 8 (orientasi). Sumber: Craig (2022), Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan satu R_3^6 yang sama untuk cabang elbow up dan elbow down padahal orientasi link 3 berbeda.</p>
  </details>
  <details>
  <summary><h3>D. Menghadapi Manipulator Tanpa Spherical Wrist (Kasus Offset Pergelangan)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan dampak pergeseran sumbu pergelangan non-nol terhadap pemisahan kinematika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan arsitektur lengan sumbu-sejajar (seperti tipe UR) dari manipulator 6R umum yang kehilangan kemampuan decoupling titik tunggal.</p>
  <h4>Poin bahasan</h4><p>Mengapa d_5 ≠ 0 atau a_4 ≠ 0 mengaitkan posisi dan orientasi; alternatif dekomposisi untuk 3 sumbu sejajar; kapan beralih ke solver numerik.</p>
  <h4>Definisi &amp; notasi</h4><p>Offset pergelangan d_5 atau a_4 (m) menyebabkan posisi p_w bergantung pada theta_4 atau theta_5 sehingga p_w ≠ p_d - d_6 r_z. Sumber: Lynch &amp; Park (2017), Bab 6.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi norma offset ||[a_4, a_5, d_5]||: jika 0 -&gt; pakai decoupling spherical wrist; jika bukan 0 tetapi tiga sumbu sejajar (z_2 || z_3 || z_4) -&gt; pakai pemisahan berbasis bidang lengan (Bab 9); jika keduanya gagal -&gt; pakai solver numerik iteratif (Bab 10–11).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada lengan tipe UR5, tiga sumbu paralel berada di sendi 2, 3, dan 4 sehingga decoupling spherical wrist gagal, tetapi solusi tertutup tetap mungkin dengan menggeser kerangka ke bidang sendi 5. Latihan: sebutkan syarat yang membedakan lengan tipe PUMA dari lengan tipe UR.</p>
  <h4>Batas Cakupan</h4><p>Pengenalan klasifikasi arsitektur; penyelesaian spesifik tipe UR dirinci pada Bab 9 dan solver numerik pada Bab 10.</p>
  <h4>Keterkaitan</h4><p>Mencegah pemaksaan rumus spherical wrist pada manipulator kolaboratif modern yang memiliki offset sendi. Sumber: Lynch &amp; Park (2017), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan offset d_5 kecil (~5 cm) lalu tetap memakai decoupling spherical wrist, menghasilkan galat posisi permanen 5 cm.</p>
  </details>
  <details>
  <summary><h3>E. Arsitektur Pipa Komputasi IK Terpisah (Decoupled Pipeline)</h3></summary>
  <p><strong>Catatan:</strong> Merancang alur kerja perangkat lunak modular untuk solver tertutup 6-DOF.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun urutan modul komputasi dari penerimaan pose TCP hingga keluaran himpunan solusi yang terverifikasi FK.</p>
  <h4>Poin bahasan</h4><p>Tahapan: validasi input SO(3) -&gt; konversi TCP ke flange -&gt; hitung p_w -&gt; pecahkan (q_1, q_2, q_3) -&gt; saring batas sendi -&gt; hitung R_3^6 -&gt; pecahkan (q_4, q_5, q_6) -&gt; verifikasi FK.</p>
  <h4>Definisi &amp; notasi</h4><p>Struktur data kandidat q_cand[k] memuat 6 sudut sendi (rad), bendera status validitas, dan nilai residu verifikasi (e_p, e_R). Sumber: Siciliano et al. (2009), Bab 2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan setiap tahap secara berurutan dengan pemangkasan dini (early pruning): jika p_w berada di luar ruang kerja, hentikan segera; jika q_2 melanggar batas fisik, jangan hitung R_3^6 untuk cabang tersebut. Langkah: catat kode status kegagalan agar mudah didebug.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pemangkasan dini menghemat sekitar 50–75% komputasi orientasi ketika dua cabang siku melanggar batas sudut sendi. Latihan: gambar blok alur pipa IK dengan tiga titik pemeriksaan validitas dini.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada logika pemrosesan data dan antarmuka fungsi; tidak membahas arsitektur RTOS atau bus komunikasi EtherCAT.</p>
  <h4>Keterkaitan</h4><p>Menjadi cetak biru perangkat lunak yang dipakai ulang pada studi kasus industri di Bab 15 dan Bab 16. Sumber: Siciliano et al. (2009), Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menyimpan cabang yang gagal verifikasi FK bersama cabang sah tanpa kode galat yang jelas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Solusi Geometrik Lengan Planar 2R dan 3R</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun intuisi geometrik hukum kosinus dan konfigurasi elbow up/down pada mekanisme planar sebagai fondasi seluruh lengan artikulasi 3D.</p>
  <details>
  <summary><h3>A. Hukum Kosinus untuk Sudut Siku pada Lengan Planar 2R</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan solusi analitik sudut sendi kedua q_2 dari jarak radial target.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung dua cabang sudut siku q_2 (elbow up dan elbow down) menggunakan hukum kosinus dan atan2.</p>
  <h4>Poin bahasan</h4><p>Konstruksi segitiga (0, p_elbow, p_target); penurunan D = cos q_2; tanda positif dan negatif untuk sin q_2; batas singularitas lipat penuh dan lurus penuh.</p>
  <h4>Definisi &amp; notasi</h4><p>L_1, L_2 panjang tautan (m); target (x, y) ∈ R^2 (m); D = (x^2 + y^2 - L_1^2 - L_2^2) / (2 L_1 L_2). Sumber: Craig (2022), Bab 4.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung r^2 = x^2 + y^2 dan D = (r^2 - L_1^2 - L_2^2)/(2 L_1 L_2). Jika |D| &gt; 1, target tak terjangkau. Jika |D| &lt;= 1, maka q_2 = atan2(±sqrt(1 - D^2), D). Langkah: (1) periksa domain D; (2) hitung kedua cabang q_2; (3) teruskan masing-masing ke perhitungan q_1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: L_1 = 0,5 m, L_2 = 0,4 m, target (x, y) = (0,6; 0,2) m -&gt; r^2 = 0,40. D = (0,40 - 0,25 - 0,16)/(2*0,5*0,4) = -0,01/0,40 = -0,025. Maka q_2 = atan2(±0,999687, -0,025) = ±1,5958 rad (±91,43°). Latihan: hitung q_2 untuk target (0,9; 0,0) m.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk lengan planar 2R tanpa offset sumbu z; tidak membahas gaya torsi statis (milik Buku 29).</p>
  <h4>Keterkaitan</h4><p>Prasyarat geometrik langsung bagi bidang lengan (r, z) manipulator 6R pada Bab 6 dan Bab 7. Sumber: Craig (2022), Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Melupakan faktor 2 pada penyebut 2*L_1*L_2 sehingga menghasilkan nilai D dua kali lebih besar dari semestinya.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung Sudut Bahu q_1 untuk Dua Cabang Siku</h3></summary>
  <p><strong>Catatan:</strong> Menentukan sudut pangkal q_1 yang berpasangan tepat dengan masing-masing cabang q_2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan dan menghitung q_1 secara eksak untuk konfigurasi elbow up (q_2 &lt; 0) maupun elbow down (q_2 &gt; 0).</p>
  <h4>Poin bahasan</h4><p>Dekomposisi sudut polar target atan2(y, x) dikurangi sudut dalam segitiga beta = atan2(k_2, k_1); konsistensi pasangan (q_1, q_2).</p>
  <h4>Definisi &amp; notasi</h4><p>k_1 = L_1 + L_2 cos q_2 (m); k_2 = L_2 sin q_2 (m); sudut bahu q_1 = atan2(y, x) - atan2(k_2, k_1). Sumber: Spong, Hutchinson, &amp; Vidyasagar (2020), Bab 5.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk setiap cabang q_2 yang valid, hitung k_1 dan k_2 lalu q_1 = wrap(atan2(y, x) - atan2(k_2, k_1)). Langkah: (1) pastikan tanda sin q_2 ikut terbawa ke k_2; (2) lakukan verifikasi FK x = L_1 cos q_1 + L_2 cos(q_1+q_2).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lanjut dari L_1 = 0,5, L_2 = 0,4, (x, y) = (0,6; 0,2) dengan q_2 = +1,5958 rad (elbow down): k_1 = 0,5 + 0,4(-0,025) = 0,49, k_2 = 0,4(0,999687) = 0,3999. Maka q_1 = atan2(0,2; 0,6) - atan2(0,3999; 0,49) = 0,3218 - 0,6845 = -0,3627 rad (-20,78°). Latihan: hitung q_1 untuk cabang q_2 = -1,5958 rad.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada mekanisme 2R ideal; tidak mempertimbangkan defleksi elastis tautan atau kelonggaran gearbox.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pasangan solusi planar 2R sebelum penambahan sendi orientasi pada Subbab 4C. Sumber: Spong, Hutchinson, &amp; Vidyasagar (2020), Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menghitung beta menggunakan nilai mutlak positif saja sehingga cabang q_2 negatif dipasangkan dengan q_1 yang salah.</p>
  </details>
  <details>
  <summary><h3>C. Reduksi Lengan Planar 3R dengan Orientasi Ujung-Efektor φ</h3></summary>
  <p><strong>Catatan:</strong> Mengubah masalah IK 3R menjadi 2R dengan menarik mundur tautan terakhir sejauh L_3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung titik pergelangan planar (x_w, y_w) dan menyelesaikan sudut sendi ketiga q_3 = phi - (q_1 + q_2).</p>
  <h4>Poin bahasan</h4><p>Definisi pose planar (x, y, phi); reduksi L_3; konsistensi tiga variabel (q_1, q_2, q_3); pengecekan batas jangkauan setelah pengurangan L_3.</p>
  <h4>Definisi &amp; notasi</h4><p>phi = q_1 + q_2 + q_3 (rad) adalah sudut orientasi tautan ujung relatif sumbu x basis; x_w = x - L_3 cos phi; y_w = y - L_3 sin phi. Sumber: Craig (2022), Bab 4.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) hitung x_w = x - L_3 cos phi dan y_w = y - L_3 sin phi; (2) pecahkan lengan 2R (L_1, L_2) menuju (x_w, y_w) untuk mendapat dua pasangan (q_1, q_2); (3) hitung q_3 = wrap(phi - q_1 - q_2) untuk tiap cabang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: L_1 = 0,5 m, L_2 = 0,4 m, L_3 = 0,2 m, target (x, y, phi) = (0,8; 0,2; 0 rad). Maka x_w = 0,8 - 0,2 = 0,6 m dan y_w = 0,2 m, sehingga langsung memakai solusi 2R sebelumnya dengan q_3 = -(q_1 + q_2). Latihan: hitung (x_w, y_w) untuk phi = pi/2 rad.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk pergerakan 2D bidang tunggal; tidak membahas penghindaran halangan di ruang kerja.</p>
  <h4>Keterkaitan</h4><p>Menjadi analogi 2D sempurna bagi pemisahan pusat pergelangan 3D pada Bab 3. Sumber: Craig (2022), Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Mengecek jangkauan hanya pada jarak total (L_1 + L_2 + L_3) tanpa mempertimbangkan sudut phi yang dipersyaratkan.</p>
  </details>
  <details>
  <summary><h3>D. Batas Singularitas Planar: Lengan Lurus Penuh dan Terlipat Penuh</h3></summary>
  <p><strong>Catatan:</strong> Mengenali konfigurasi batas ruang kerja pada lengan 2R di mana kedua cabang solusi menyatu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung kondisi batas |D| = 1 dan menjelaskan konsekuensi fisik hilangnya gerak radial.</p>
  <h4>Poin bahasan</h4><p>Konfigurasi q_2 = 0 (outstretched) dan q_2 = ±pi (folded); penyatuan cabang elbow up dan elbow down; kepekaan tinggi d q_2 / d r saat r mendekati L_1 + L_2.</p>
  <h4>Definisi &amp; notasi</h4><p>r_max = L_1 + L_2 (m) saat q_2 = 0; r_min = |L_1 - L_2| (m) saat q_2 = ±pi. Sumber: Lynch &amp; Park (2017), Bab 6.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji jarak ke batas singularitas delta_r = min(r_max - r, r - r_min). Langkah: (1) jika delta_r &lt;= 0,005 * r_max, tandai zona peringatan batas; (2) periksa sensitivitas sudut delta_q_2 akibat gangguan kecil posisi delta_r.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan L_1 = 0,5 m dan L_2 = 0,4 m (r_max = 0,90 m), pergeseran kecil 2 mm dari r = 0,900 m ke r = 0,898 m mengubah q_2 dari 0° menjadi 7,69° (0,134 rad) secara tiba-tiba (D = 0,99101). Latihan: hitung perubahan q_2 jika r turun dari 0,900 m ke 0,890 m.</p>
  <h4>Batas Cakupan</h4><p>Mengamati efek geometris posisi dekat batas; analisis nilai singular Jacobian dibahas di Buku 29.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan pemahaman praktis singularitas bahu dan siku manipulator 6R pada Bab 13. Sumber: Lynch &amp; Park (2017), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Merancang lintasan kerja lurus tepat menyentuh radius maksimum L_1 + L_2 sehingga motor siku mengalami lonjakan kecepatan ekstrem.</p>
  </details>
  <details>
  <summary><h3>E. Solusi Aljabar Planar 2R sebagai Pembanding Metode Geometrik</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan solusi 2R yang sama secara aljabar untuk memvalidasi metode geometrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengekspresikan x^2 + y^2 dari persamaan FK planar untuk menghasilkan cos q_2 yang identik.</p>
  <h4>Poin bahasan</h4><p>Ekspansi identitas kosinus dan sinus jumlah sudut; pembuktian silang cos(q_1 + q_2) dan sin(q_1 + q_2); perbandingan ringkas efisiensi komputasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan FK: x = L_1 c_1 + L_2 c_{12}, y = L_1 s_1 + L_2 s_{12}, dengan c_{12} = cos(q_1 + q_2). Sumber: Siciliano et al. (2009), Bab 2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kuadratkan x dan y lalu jumlahkan: x^2 + y^2 = L_1^2 + L_2^2 + 2 L_1 L_2 (c_1 c_{12} + s_1 s_{12}) = L_1^2 + L_2^2 + 2 L_1 L_2 cos q_2. Langkah: isolasi cos q_2 lalu selesaikan sistem linear 2x2 untuk (c_1, s_1).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan r^2 = 0,40, L_1 = 0,5, L_2 = 0,4, metode aljabar memberi cos q_2 = -0,025, sama persis dengan metode geometrik di Subbab 4A. Latihan: tulis matriks 2x2 yang menentukan (c_1, s_1) setelah q_2 diketahui.</p>
  <h4>Batas Cakupan</h4><p>Hanya digunakan untuk verifikasi konsistensi dua jalur penurunan pada sistem 2-DOF.</p>
  <h4>Keterkaitan</h4><p>Menguatkan transisi menuju teknik aljabar murni pada manipulator 3D di Bab 6 dan Bab 7. Sumber: Siciliano et al. (2009), Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan salah satu persamaan saja (hanya x) untuk menyelesaikan q_1 sehingga muncul solusi palsu yang melanggar persamaan y.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Solusi Tertutup untuk Manipulator 3-DOF dan 4-DOF Industri</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan metode geometrik dan aljabar pada manipulator tugas khusus seperti lengan 3R artikulasi, tipe Stanford RRP, dan SCARA 4-DOF.</p>
  <details>
  <summary><h3>A. Lengan Artikulasi 3R Spasial (Posisi Tanpa Offset Bahu)</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan posisi 3D ujung tautan pada konfigurasi pinggang putar plus lengan planar vertikal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan sudut basis theta_1 beserta dua cabang (theta_2, theta_3) dari koordinat Kartesius (x, y, z).</p>
  <h4>Poin bahasan</h4><p>Proyeksi bidang horizontal (x, y) untuk theta_1 (dua cabang: depan dan balik bahu); transformasi ke bidang vertikal (r, s) dengan s = z - d_1; penerapan solusi 2R.</p>
  <h4>Definisi &amp; notasi</h4><p>d_1 adalah tinggi sumbu bahu dari basis (m); r = ±sqrt(x^2 + y^2) (m); s = z - d_1 (m). Sumber: Spong, Hutchinson, &amp; Vidyasagar (2020), Bab 5.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung theta_1 = atan2(y, x) (depan) dan theta_1' = wrap(atan2(y, x) + pi) (belakang). Untuk cabang depan pakai r = +sqrt(x^2+y^2), untuk cabang belakang pakai r = -sqrt(x^2+y^2), lalu pecahkan 2R terhadap (r, s). Langkah: hasilkan hingga 4 cabang total.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: d_1 = 0,4 m, L_2 = 0,5 m, L_3 = 0,4 m, target (0,6; 0,0; 0,6) m -&gt; s = 0,2 m, r = ±0,6 m. Cabang depan memberi theta_1 = 0 rad dan memakai hasil 2R Bab 4; cabang belakang memberi theta_1 = pi rad dengan r = -0,6 m. Latihan: sebutkan empat kombinasi cabang (front/back x up/down).</p>
  <h4>Batas Cakupan</h4><p>Asumsi tanpa offset bahu (d_2 = d_3 = 0); kasus dengan offset bahu diselesaikan pada Bab 6.</p>
  <h4>Keterkaitan</h4><p>Menjadi struktur inti penentu posisi bagi mayoritas robot artikulasi industri 6R. Sumber: Spong, Hutchinson, &amp; Vidyasagar (2020), Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Lupa membalik tanda sudut theta_2 dan theta_3 atau tanda r ketika beralih ke cabang balik bahu (theta_1 + pi).</p>
  </details>
  <details>
  <summary><h3>B. Penanganan Offset Bahu Lateral d_2 pada Manipulator 3R</h3></summary>
  <p><strong>Catatan:</strong> Mengakomodasi pergeseran sumbu lengan dari pusat rotasi basis pada penyelesaian theta_1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan persamaan segitiga siku-siku dengan offset d_2 untuk memperoleh dua cabang bahu left/right.</p>
  <h4>Poin bahasan</h4><p>Lingkaran offset berjari-jari d_2 di sekitar origin; syarat jangkauan radial horizontal x^2 + y^2 &gt;= d_2^2; singularitas di atas sumbu z basis.</p>
  <h4>Definisi &amp; notasi</h4><p>d_2 adalah offset lateral tegak lurus bidang lengan (m); R_xy = sqrt(x^2 + y^2) (m). Sumber: Craig (2022), Bab 4.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa R_xy^2 &gt;= d_2^2. Hitung theta_1 = atan2(y, x) - atan2(d_2, ±sqrt(R_xy^2 - d_2^2)). Langkah: (1) pastikan tanda d_2 sesuai aturan tangan kanan sumbu z_1; (2) hitung jarak efektif bidang lengan r_eff = ±sqrt(R_xy^2 - d_2^2); (3) lanjutkan ke solusi 2R.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: d_2 = 0,15 m, target (x, y) = (0,40; 0,30) m -&gt; R_xy = 0,50 m, sqrt(0,25 - 0,0225) = 0,4770 m. Cabang kanan: theta_1 = atan2(0,3; 0,4) - atan2(0,15; 0,4770) = 0,6435 - 0,3047 = 0,3388 rad. Latihan: hitung cabang kiri (tanda minus pada akar).</p>
  <h4>Batas Cakupan</h4><p>Hanya menangani offset konstan lateral; tidak membahas kelengkungan tautan atau toleransi fabrikasi.</p>
  <h4>Keterkaitan</h4><p>Mengantar langsung pada geometri lengkap PUMA 560 di Bab 6. Sumber: Craig (2022), Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Memakai rumus theta_1 = atan2(y, x) tanpa mengoreksi sudut offset atan2(d_2, r_eff) sehingga ujung lengan bergeser sejauh 15 cm.</p>
  </details>
  <details>
  <summary><h3>C. Manipulator Sferis RRP (Tipe Stanford Arm)</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan IK lengan dengan dua sendi putar dan satu sendi prismatik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan sudut azimuth theta_1, elevasi theta_2, dan perpanjangan d_3 pada lengan tipe Stanford.</p>
  <h4>Poin bahasan</h4><p>Perubahan pasangan trigonometri ke koordinat bola; batas langkah silinder prismatik d_{3,min} hingga d_{3,max}; cabang shoulder offset.</p>
  <h4>Definisi &amp; notasi</h4><p>d_3 adalah panjang ekstensi prismatik (m); d_2 adalah offset bahu (m); s = z - d_1 (m). Sumber: Lynch &amp; Park (2017), Bab 6.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung theta_1 seperti pada Subbab 5B (dua cabang jika |d_2| &lt; R_xy). Hitung jarak efektif r = ±sqrt(x^2 + y^2 - d_2^2). Kemudian theta_2 = atan2(r, s) atau atan2(s, r) sesuai definisi nol DH, dan d_3 = sqrt(r^2 + s^2). Langkah: uji d_{3,min} &lt;= d_3 &lt;= d_{3,max}.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: d_1 = 0,4 m, d_2 = 0,1 m, target (0,3; 0,4; 0,7) m -&gt; r = sqrt(0,25 - 0,01) = 0,4899 m, s = 0,30 m. Didapat d_3 = sqrt(0,24 + 0,09) = 0,5745 m. Latihan: periksa validitas jika batas langkah prismatik adalah [0,30; 0,55] m.</p>
  <h4>Batas Cakupan</h4><p>Membahas 3 sendi posisi saja; penambahan pergelangan sferis RRP+RRR mengikuti Bab 8.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan kesatuan konsep pemisahan posisi antara sendi revolut (3R) dan prismatik (RRP). Sumber: Lynch &amp; Park (2017), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Tidak memeriksa batas maksimum langkah aktuator prismatik d_{3,max} sehingga menghasilkan perintah melebihi panjang silinder.</p>
  </details>
  <details>
  <summary><h3>D. Inverse Kinematics Robot SCARA 4-DOF (RRPR)</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan robot perakitan horizontal kecepatan tinggi secara tertutup dan cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyelesaikan keempat variabel sendi (theta_1, theta_2, d_3, theta_4) untuk tugas pick-and-place planar vertikal.</p>
  <h4>Poin bahasan</h4><p>Pemisahan alami sumbu z (d_3); dua cabang siku horizontal (theta_1, theta_2); pemulihan yaw akhir theta_4.</p>
  <h4>Definisi &amp; notasi</h4><p>d_1 tinggi dasar (m); d_3 langkah vertikal quill (m); phi sudut yaw TCP (rad); L_1, L_2 panjang dua lengan horizontal (m). Sumber: Spong, Hutchinson, &amp; Vidyasagar (2020), Bab 5.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung d_3 = d_1 - z (sesuai arah sumbu z_3 ke bawah). Pecahkan lengan planar 2R (L_1, L_2) untuk (x, y) sehingga mendapat dua cabang (theta_1, theta_2). Terakhir hitung theta_4 = wrap(theta_1 + theta_2 - phi) atau wrap(phi - theta_1 - theta_2) sesuai tanda sumbu z_4.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: d_1 = 0,40 m, L_1 = 0,35 m, L_2 = 0,25 m, target (x, y, z, phi) = (0,45; 0,15; 0,22; 0,50 rad). Didapat d_3 = 0,18 m; r^2 = 0,225; D = (0,225 - 0,1225 - 0,0625)/(2*0,35*0,25) = 0,2286 -&gt; theta_2 = ±1,340 rad. Latihan: cek berapa total cabang konfigurasi SCARA ini.</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk orientasi vertikal murni (4-DOF); tidak membahas pemiringan sumbu roll/pitch.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan aplikasi industri sebelum menangani robot 6R penuh pada Bab 6. Sumber: Spong, Hutchinson, &amp; Vidyasagar (2020), Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Salah tanda pada sumbu z_3 dan z_4 yang mengarah ke bawah, menyebabkan gerak naik-turun dan arah putar gripper terbalik.</p>
  </details>
  <details>
  <summary><h3>E. Verifikasi Domain dan Pengecekan Tabrakan Diri Dasar</h3></summary>
  <p><strong>Catatan:</strong> Menguji hasil solusi lengan 3R dan SCARA terhadap batas fisik mekanik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan filter batas sudut mekanik q_min hingga q_max serta memeriksa tabrakan diri lengan sederhana.</p>
  <h4>Poin bahasan</h4><p>Pemotongan cabang berdasarkan batas mekanik; deteksi lengan bawah menabrak kolom alas; kode status diagnosa setiap cabang.</p>
  <h4>Definisi &amp; notasi</h4><p>Indikator validitas b_k ∈ {0, 1} untuk setiap cabang k; batas ruang aman alas r_kolom (m). Sumber: ISO 9283:1998.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk setiap cabang q_k, periksa q_{i,min} &lt;= q_{k,i} &lt;= q_{i,max} untuk seluruh i = 1..n. Tambahkan uji silinder alas: r_elbow &gt;= r_kolom bila z_elbow &lt;= h_kolom. Langkah: tandai cabang gagal dengan alasan spesifik (batas sendi / tabrakan alas).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: cabang elbow down pada robot 3R menghasilkan q_2 = -2,3 rad padahal batas mekanik adalah [-1,8; +2,1] rad -&gt; cabang ditolak sehingga hanya tersisa cabang elbow up. Latihan: susun daftar aturan filter batas untuk robot SCARA dengan d_3 ∈ [0; 0,20] m.</p>
  <h4>Batas Cakupan</h4><p>Filter geometris dasar tingkat lengan; tidak menggantikan deteksi tabrakan mesh 3D penuh di Buku 35.</p>
  <h4>Keterkaitan</h4><p>Menutup rangkaian 3–4 DOF dengan kontrak verifikasi yang konsisten terhadap Bab 1. Sumber: ISO 9283:1998.</p>
  <h4>Kesalahan umum</h4><p>Melakukan clamping nilai sudut di luar batas mekanik ke q_max lalu tetap menganggap pose TCP masih tepat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Solusi Tertutup Manipulator 6R Klasik (Tipe PUMA 560) — Bagian Posisi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah secara bertahap solusi analitik posisi tiga sendi pertama pada manipulator 6R berstandar industri dengan pergelangan sferis dan offset bahu.</p>
  <details>
  <summary><h3>A. Parameter Geometri dan Konfigurasi 8 Cabang PUMA 560</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan variabel panjang tautan dan offset bahu sebagai input persamaan IK PUMA 560.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membaca tabel dimensi kritis (a_2, a_3, d_3, d_4) manipulator tipe PUMA dan memetakan tiga penanda konfigurasi.</p>
  <h4>Poin bahasan</h4><p>Peran masing-masing dimensi a_2, a_3, d_3, d_4; tiga flag biner ARM (left/right), ELBOW (up/down), WRIST (flip/no-flip); definisi posisi pusat pergelangan p_w.</p>
  <h4>Definisi &amp; notasi</h4><p>a_2 panjang lengan atas (m); a_3 offset siku (m); d_3 offset bahu lateral (m); d_4 jarak siku ke pusat pergelangan (m). Sumber: Craig (2022), Bab 4.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun vektor pusat pergelangan p_w = (p_x, p_y, p_z)^T dari pose target flange menggunakan p_w = p_d - d_6 r_z. Langkah: (1) pastikan satu set parameter DH konsisten (standard atau modified); (2) catat tanda d_3 sesuai konvensi sumbu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: parameter tipikal PUMA 560 (modifikasi Craig): a_2 = 0,4318 m, a_3 = -0,0203 m, d_3 = 0,1491 m, d_4 = 0,4318 m. Perhatikan a_3 ≠ 0 menyebabkan panjang efektif tautan lengan bawah adalah L_3eff = sqrt(a_3^2 + d_4^2) = 0,4323 m. Latihan: hitung L_3eff bila a_3 = 0,040 m dan d_4 = 0,400 m.</p>
  <h4>Batas Cakupan</h4><p>Mengikuti konvensi geometri PUMA 560 klasik; tabel DH lengkap FK merupakan materi Buku 27.</p>
  <h4>Keterkaitan</h4><p>Menyediakan data numerik terpadu yang digunakan ulang sepanjang Bab 6 hingga Bab 8. Sumber: Craig (2022), Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Mencampur persamaan IK hasil konvensi DH Modified (Craig) dengan parameter tabel DH Standard (Spong/Siciliano).</p>
  </details>
  <details>
  <summary><h3>B. Penurunan dan Penyelesaian Sudut Pinggang θ₁</h3></summary>
  <p><strong>Catatan:</strong> Mengisolasi persamaan sudut putar basis theta_1 dari komponen horizontal pusat pergelangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan dan menghitung kedua cabang sudut theta_1 (lefty dan righty) pada manipulator 6R ber-offset bahu d_3.</p>
  <h4>Poin bahasan</h4><p>Persamaan -s_1 p_x + c_1 p_y = d_3; penggunaan rumus linear harmonik Bab 2; syarat p_x^2 + p_y^2 &gt;= d_3^2.</p>
  <h4>Definisi &amp; notasi</h4><p>p_x, p_y komponen horizontal pusat pergelangan p_w (m); d_3 offset bahu (m); rho = sqrt(p_x^2 + p_y^2 - d_3^2). Sumber: Craig (2022), Bab 4.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari kesamaan elemen translasi y, diperoleh -s_1 p_x + c_1 p_y = d_3. Solusi tertutupnya: theta_1 = atan2(p_y, p_x) - atan2(d_3, ±sqrt(p_x^2 + p_y^2 - d_3^2)). Langkah: (1) uji p_x^2 + p_y^2 &gt;= d_3^2; (2) hasilkan cabang + (right arm) dan - (left arm).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan d_3 = 0,1491 m dan p_w = (0,40; 0,25; 0,30) m -&gt; p_x^2 + p_y^2 = 0,2225 &gt;= 0,02223. Akar rho = ±0,4475 m. Cabang + memberi theta_1 = atan2(0,25; 0,40) - atan2(0,1491; 0,4475) = 0,5586 - 0,3217 = 0,2369 rad. Latihan: hitung cabang - (theta_1 kedua).</p>
  <h4>Batas Cakupan</h4><p>Menghasilkan solusi eksak di luar silinder bahu; kasus p_x^2 + p_y^2 = d_3^2 masuk batas singularitas bahu (Bab 13).</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan langsung teknik linear harmonik dari Subbab 2B. Sumber: Craig (2022), Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menukar urutan argumen pada atan2(d_3, rho) sehingga menghasilkan pergeseran sudut komplemen 90 derajat.</p>
  </details>
  <details>
  <summary><h3>C. Penurunan Sudut Siku θ₃ dengan Memperhitungkan Offset a₃</h3></summary>
  <p><strong>Catatan:</strong> Mengeliminasi theta_2 untuk mendapatkan persamaan satu variabel pada sendi siku theta_3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung kedua cabang sudut theta_3 (elbow up dan elbow down) menggunakan faktor pengali jarak K.</p>
  <h4>Poin bahasan</h4><p>Kuadrat jarak dari pusat bahu ke pusat pergelangan; munculnya sudut geser akibat offset a_3; parameter perantara K.</p>
  <h4>Definisi &amp; notasi</h4><p>K = (p_x^2 + p_y^2 + p_z^2 - a_2^2 - a_3^2 - d_3^2 - d_4^2) / (2 a_2) (m). Sumber: Craig (2022), Bab 4.</p>
  <h4>Rumus &amp; prosedur</h4><p>Diperoleh persamaan a_3 c_3 - d_4 s_3 = K. Solusi tertutupnya: theta_3 = atan2(a_3, d_4) - atan2(K, ±sqrt(a_3^2 + d_4^2 - K^2)). Langkah: (1) uji K^2 &lt;= a_3^2 + d_4^2; (2) bila valid, ekstrak dua cabang siku (±) untuk tiap theta_1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lanjutan p_w = (0,40; 0,25; 0,30) m -&gt; ||p_w||^2 = 0,3125. Dengan a_2=0,4318, a_3=-0,0203, d_3=0,1491, d_4=0,4318 -&gt; K = (0,3125 - 0,18645 - 0,00041 - 0,02223 - 0,18645)/(0,8636) = -0,09616 m. Nilai |K| &lt;= 0,4323 sehingga solusi riil tersedia. Latihan: hitung dua nilai theta_3.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada lengan artikulasi dengan sumbu 2 dan 3 sejajar serta offset pergelangan nol.</p>
  <h4>Keterkaitan</h4><p>Menentukan jangkauan radial bola kerja manipulator 6R; memicu 4 kombinasi (theta_1, theta_3). Sumber: Craig (2022), Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan suku -d_3^2 pada pembilang K sehingga nilai K terlalu besar dan lengan tampak melampaui batas jangkauan.</p>
  </details>
  <details>
  <summary><h3>D. Menghitung Sudut Bahu θ₂ dari Pasangan (θ₁, θ₃)</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan sudut elevasi tautan utama theta_2 melalui substitusi balik sistem linear 2x2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung satu nilai theta_2 unik untuk setiap pasangan (theta_1, theta_3) yang valid.</p>
  <h4>Poin bahasan</h4><p>Persamaan ganda sin/cos untuk jumlah sudut theta_23 = theta_2 + theta_3; ekstraksi theta_2 = wrap(theta_23 - theta_3); verifikasi komponen p_x, p_y, p_z.</p>
  <h4>Definisi &amp; notasi</h4><p>r_1 = c_1 p_x + s_1 p_y (proyeksi radial bidang lengan, m); s_23 = sin(theta_2 + theta_3); c_23 = cos(theta_2 + theta_3). Sumber: Craig (2022), Bab 4.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung penyebut D_s = a_3^2 + d_4^2 + a_2^2 + 2 a_2 (a_3 c_3 - d_4 s_3). Gunakan persamaan atan2: theta_23 = atan2((-a_3 - a_2 c_3) p_z - (r_1)(d_4 - a_2 s_3), (a_2 s_3 - d_4) p_z + (a_3 + a_2 c_3) r_1), lalu theta_2 = wrap(theta_23 - theta_3). Langkah: wajib cek kembali dengan FK posisi!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: melanjutkan p_w = (0,40; 0,25; 0,30) m dari Subbab 6B–6C dengan cabang positif theta_1 = 0,2369 rad dan theta_3 = 0,1774 rad (K = -0,09616 m), diperoleh r_1 = c_1 p_x + s_1 p_y = 0,4475 m. Substitusi ke rumus atan2 menghasilkan theta_23 = atan2(-0,28056; 0,07444) = -1,3115 rad (-75,14°), sehingga theta_2 = wrap(theta_23 - theta_3) = -1,4888 rad (-85,30°). Uji balik FK memberi r_1 = 0,4475 m dan p_z = 0,3000 m (galat kurang dari 10^-6 m). Latihan: tuliskan rumus uji balik p_z dalam theta_2 dan theta_3 untuk mengonfirmasi tanda.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kecepatan sudut theta_2_dot atau akselerasi torsi motor bahu.</p>
  <h4>Keterkaitan</h4><p>Menyelesaikan seluruh submasalah posisi PUMA 560; keluaran triplet diteruskan ke Bab 8 untuk orientasi. Sumber: Craig (2022), Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan theta_23 yang sama untuk kedua cabang elbow up dan elbow down padahal c_3 dan s_3 berbeda tanda.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Verifikasi Empat Cabang Posisi (theta_1, theta_2, theta_3)</h3></summary>
  <p><strong>Catatan:</strong> Menguji secara numerik bahwa keempat cabang posisi menempatkan pusat pergelangan di koordinat p_w yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjalankan uji FK posisi terhadap keempat triplet dan mengklasifikasikan label ARM serta ELBOW.</p>
  <h4>Poin bahasan</h4><p>Pemetaan tanda akar ke label ARM dan ELBOW; toleransi residu ||p_w(FK) - p_w(target)||; penanganan kasus saat hanya 2 atau 0 cabang yang lolos batas sendi.</p>
  <h4>Definisi &amp; notasi</h4><p>Residu posisi e_w = ||p_0^3(q_1, q_2, q_3) - p_w|| (m) dengan target e_w &lt;= 10^-9 m pada aritmetika float64. Sumber: Lynch &amp; Park (2017), Bab 6.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun tabel verifikasi 4 baris berisi (cabang, theta_1, theta_2, theta_3, p_w_FK, e_w, status batas sendi). Langkah: (1) pastikan semua cabang sah punya e_w &lt; 10^-9 m; (2) bila satu cabang melanggar batas sendi, tetap simpan log kegagalannya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: empat cabang yang menghasilkan p_w = (0,400000; 0,250000; 0,300000) m dengan e_w &lt; 10^-12 m dinyatakan lolos tahap posisi, kemudian diteruskan ke tahap orientasi pergelangan untuk berkembang menjadi hingga 8 solusi penuh. Latihan: rancang fungsi unit test otomatis untuk verifikasi 100 pose acak.</p>
  <h4>Batas Cakupan</h4><p>Verifikasi hanya pada posisi pusat pergelangan p_w; verifikasi pose penuh dilakukan di Bab 8 dan Bab 15.</p>
  <h4>Keterkaitan</h4><p>Menjadi gerbang kontrol kualitas sebelum pemisahan matriks orientasi R_3^6 di Bab 8. Sumber: Lynch &amp; Park (2017), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kesalahan 1–2 mm pada FK float64 sebagai hal normal padahal itu menandakan bug tanda pada rumus tertutup.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Pendekatan Aljabar dan Pola Umum Manipulator 6R Industrial</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengabstraksikan metode eliminasi aljabar untuk keluarga robot industri 6R modern (tipe KUKA/FANUC/ABB dengan offset bahu depan a_1) agar pembaca tidak terpaku pada satu tipe PUMA.</p>
  <details>
  <summary><h3>A. Pengaruh Offset Maju Bahu a₁ pada Robot Artikulasi Modern</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan modifikasi persamaan posisi ketika sumbu 2 digeser maju sebesar a_1 dari sumbu 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan pergeseran radial efektif r' = r - a_1 sebelum menerapkan hukum kosinus lengan 2R.</p>
  <h4>Poin bahasan</h4><p>Perbandingan geometri PUMA (a_1 = 0, d_3 ≠ 0) vs lengan industri modern (a_1 ≠ 0, d_3 = 0); bentuk ruang kerja donat/toroid tanpa lubang offset lateral.</p>
  <h4>Definisi &amp; notasi</h4><p>a_1 adalah offset maju sumbu bahu dari sumbu pinggang z_0 (m); r = sqrt(p_x^2 + p_y^2) (m); r' = r - a_1 (cabang depan) atau -r - a_1 (cabang belakang). Sumber: Siciliano et al. (2009), Bab 2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung theta_1 = atan2(p_y, p_x) (depan) dan wrap(atan2(p_y, p_x) + pi) (belakang). Kemudian hitung r' = sqrt(p_x^2 + p_y^2) - a_1 (untuk depan) atau -sqrt(p_x^2 + p_y^2) - a_1 (untuk belakang), dan s = p_z - d_1. Pecahkan 2R terhadap (r', s). Langkah: uji apakah r'^2 + s^2 dalam batas lengan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada lengan paletisasi/las tipikal dengan d_1 = 0,40 m, a_1 = 0,15 m, target p_w = (0,75; 0,0; 0,60) m. Cabang depan: r' = 0,75 - 0,15 = 0,60 m, s = 0,20 m. Cabang belakang: r' = -0,75 - 0,15 = -0,90 m (jarak lebih jauh). Latihan: bandingkan jarak radial efektif depan dan belakang.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pergeseran a_1 dengan d_3 = 0; tidak mengulang kasus PUMA di Bab 6.</p>
  <h4>Keterkaitan</h4><p>Memperluas cakupan industri agar mencakup sebagian besar robot las dan handling modern (ABB IRB, FANUC M/R, KUKA KR). Sumber: Siciliano et al. (2009), Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan jarak r mentah tanpa mengurangi a_1 sehingga hasil sudut theta_2 dan theta_3 meleset sejauh a_1.</p>
  </details>
  <details>
  <summary><h3>B. Penanganan Offset Lengan Atas-Bawah a₃ pada Geometri Robot Modern</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan offset siku a_3 dengan panjang lengan bawah d_4 menjadi satu tautan miring efektif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung panjang efektif L_3eff dan sudut koreksi offset gamma pada lengan modern ber-offset siku.</p>
  <h4>Poin bahasan</h4><p>Konstruksi segitiga siku-siku pada link 3–4; definisi gamma = atan2(a_3, d_4); penyederhanaan ke solusi 2R standar.</p>
  <h4>Definisi &amp; notasi</h4><p>L_3eff = sqrt(a_3^2 + d_4^2) (m); gamma = atan2(a_3, d_4) (rad). Sumber: Craig (2022), Bab 4.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gantikan lengan bawah dengan batang lurus virtual sepanjang L_3eff. Pecahkan theta_3_eff menggunakan hukum kosinus pada segitiga (a_2, L_3eff, sqrt(r'^2 + s^2)), lalu kurangi sudut offset gamma untuk mendapat theta_3 fisik. Langkah: pastikan tanda gamma cocok dengan arah fisik offset a_3.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika a_3 = 0,050 m dan d_4 = 0,420 m, maka L_3eff = 0,4230 m dan gamma = atan2(0,050; 0,420) = 0,1185 rad (6,79°). Koreksi ini wajib agar titik pergelangan tidak bergeser sebesar 5 cm. Latihan: hitung L_3eff dan gamma bila a_3 = -0,030 m dan d_4 = 0,500 m.</p>
  <h4>Batas Cakupan</h4><p>Membahas kompensasi geometris satu offset konstan; kelenturan beban dinamis di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menyambung Subbab 7A sehingga robot modern (d_1, a_1, a_2, a_3, d_4) terpecahkan tuntas. Sumber: Craig (2022), Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menganggap sudut siku nol terjadi saat lengan lurus terhadap d_4 padahal referensi geometrisnya tergeser oleh sudut gamma.</p>
  </details>
  <details>
  <summary><h3>C. Metode Eliminasi Matriks Kiri-Ke-Kanan untuk Penurunan Aljabar</h3></summary>
  <p><strong>Catatan:</strong> Mengajarkan teknik mengalikan persamaan matriks FK dengan invers transformasi sendi awal satu per satu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun persamaan tereduksi (T_0^1)^(-1) T_0^6 = T_1^6 guna menemukan variabel sudut yang terpisah.</p>
  <h4>Poin bahasan</h4><p>Prinsip mengisolasi satu sudut per langkah perkalian; identifikasi elemen matriks yang hanya memuat satu variabel tidak diketahui; urutan eliminasi klasik.</p>
  <h4>Definisi &amp; notasi</h4><p>A_i(q_i) adalah transformasi homogen antar-link berurutan; persamaan tereduksi berbunyi A_1^(-1) T_0^6 = A_2 A_3 A_4 A_5 A_6. Sumber: Craig (2022), Bab 4.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) tulis persamaan FK penuh; (2) kalikan kedua sisi dengan A_1^(-1) di sebelah kiri; (3) bandingkan elemen sisi kiri (mengandung q_1 dan target) dengan sisi kanan (hanya q_2..q_6); (4) ulangi dengan A_2^(-1), A_3^(-1) sampai semua sudut terpecahkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan mengalikan A_1^(-1) ke kiri pada PUMA 560, elemen baris-2 kolom-4 sisi kanan menjadi konstanta d_3, sedangkan sisi kiri menjadi -s_1 p_x + c_1 p_y; dari satu elemen ini theta_1 langsung terpecahkan. Latihan: jelaskan mengapa elemen posisi (baris 1–3, kolom 4) lebih mudah dieliminasi daripada elemen rotasi.</p>
  <h4>Batas Cakupan</h4><p>Teknik aljabar simbolik untuk robot memenuhi kriteria Pieper; bukan pengganti eliminasi polinomial numerik.</p>
  <h4>Keterkaitan</h4><p>Memberikan alat umum agar pembaca dapat menurunkan sendiri persamaan IK bagi robot baru di luar PUMA. Sumber: Craig (2022), Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan invers matriks A_1 di sisi kanan alih-alih sisi kiri sehingga tidak menyederhanakan persamaan sama sekali.</p>
  </details>
  <details>
  <summary><h3>D. Mengidentifikasi Kopling Sendi dan Batas Mekanik Non-Standar</h3></summary>
  <p><strong>Catatan:</strong> Menyesuaikan keluaran sudut IK pada robot industri yang memiliki kopling paralelogram atau sabuk penggerak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan sudut sendi kinematik serial ke sudut motor aktual pada lengan dengan hubungan kopling linear.</p>
  <h4>Poin bahasan</h4><p>Perbedaan sudut koordinat DH vs sudut encoder motor; contoh kopling sendi 2–3 pada robot paletisasi atau paralelogram tertutup; transformasi balik.</p>
  <h4>Definisi &amp; notasi</h4><p>q_DH adalah vektor sudut model serial (rad); q_motor = C * q_DH + q_off adalah vektor sudut motor dengan matriks kopling C dan offset nol q_off. Sumber: Siciliano et al. (2009), Bab 2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Setelah solver IK menghasilkan q_DH, hitung q_motor = C * q_DH + q_off. Langkah: (1) periksa manual pabrikan apakah theta_3 diukur relatif terhadap horizontal (global) atau relatif terhadap link 2; (2) konversi sebelum menguji batas mekanik motor.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada mekanisme paralelogram sederhana, theta_motor3 = theta_2 + theta_3_DH. Jika theta_2 = 0,4 rad dan theta_3_DH = 0,2 rad, motor 3 berada di 0,6 rad. Batas mekanik harus dicek pada 0,6 rad, bukan 0,2 rad. Latihan: tuliskan matriks C 2x2 untuk kasus tersebut.</p>
  <h4>Batas Cakupan</h4><p>Hanya menangani kopling kinematik linear; tidak membahas dinamika pegas atau inersia batang paralelogram.</p>
  <h4>Keterkaitan</h4><p>Menghindari kesalahan implementasi umum saat memindahkan hasil simulasi DH ke robot fisik di pabrik. Sumber: Siciliano et al. (2009), Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan sudut theta_3 DH secara langsung dengan batas perangkat lunak robot yang memakai konvensi absolut terhadap alas.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Komparatif Arsitektur 6R Industri</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan variasi geometri posisi utama yang beredar di industri otomasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan profil geometri sebuah robot komersial ke template persamaan IK yang paling sesuai.</p>
  <h4>Poin bahasan</h4><p>Perbandingan tabel tipe PUMA (offset lateral d_3), tipe artikulasi modern (offset maju a_1), tipe 3-sumbu-sejajar (UR), dan tipe 6R umum.</p>
  <h4>Definisi &amp; notasi</h4><p>Kategori arsitektur ditandai oleh kombinasi nol/tak-nol dari (a_1, d_3, a_3, a_4, d_5). Sumber: Craig (2022), Bab 4; Lynch &amp; Park (2017), Bab 6.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi 4 indikator geometri: (1) apakah a_4 = a_5 = d_5 = 0 (spherical wrist)? (2) apakah a_1 ≠ 0? (3) apakah d_3 ≠ 0? (4) apakah tiga sumbu sejajar? Pilih template Bab 6, Bab 7, Bab 9, atau Bab 10.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: robot ABB IRB 120 memiliki a_1 = 0, a_2 = 0,270 m, a_3 = 0,070 m, d_3 = 0, d_4 = 0,302 m, spherical wrist -&gt; masuk template Bab 7 (Subbab 7B). Latihan: klasifikasikan robot dengan a_1 = 0,15 m, d_3 = 0, a_3 = 0,04 m, d_5 = 0.</p>
  <h4>Batas Cakupan</h4><p>Klasifikasi geometris saja; tidak membandingkan kapasitas muatan, kecepatan, atau harga komersial robot.</p>
  <h4>Keterkaitan</h4><p>Menjadi indeks rujukan cepat sebelum memasuki penyelesaian orientasi di Bab 8. Sumber: Craig (2022), Bab 4; Lynch &amp; Park (2017), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengira kesamaan merek pabrikan selalu menjamin parameter konvensi tanda sumbu yang sama pada tiap seri robot.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Solusi Orientasi Pergelangan Sferis (Euler ZYZ dan ZXZ)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menuntaskan separuh kedua solusi tertutup 6R dengan mengekstraksi sudut sendi 4, 5, dan 6 dari matriks rotasi relatif pergelangan R_3^6.</p>
  <details>
  <summary><h3>A. Ekstraksi Sudut Euler ZYZ untuk Pergelangan Sferis</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan solusi analitik (theta_4, theta_5, theta_6) dari elemen-elemen matriks R_3^6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan dan menghitung kedua cabang orientasi pergelangan (wrist no-flip dan wrist flip) dari R_3^6.</p>
  <h4>Poin bahasan</h4><p>Struktur matriks rotasi R_3^6 konvensi ZYZ; dua tanda akar untuk sin theta_5; ekstraksi theta_4 dan theta_6 menggunakan atan2.</p>
  <h4>Definisi &amp; notasi</h4><p>r_ij adalah elemen baris i kolom j dari matriks R_3^6 ∈ SO(3); theta_5 adalah sudut tekuk pergelangan (rad). Sumber: Craig (2022), Bab 4; Spong, Hutchinson, &amp; Vidyasagar (2020), Bab 5.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari r_33 = cos theta_5, hitung s_5 = ±sqrt(1 - r_33^2). Untuk cabang no-flip (s_5 &gt; 0): theta_5 = atan2(s_5, r_33), theta_4 = atan2(r_23, r_13), theta_6 = atan2(r_32, -r_31). Untuk cabang flip (s_5 &lt; 0): theta_5 = atan2(s_5, r_33), theta_4 = atan2(-r_23, -r_13), theta_6 = atan2(-r_32, r_31). Langkah: uji |s_5| &gt; eps_s terlebih dahulu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: diberikan r_33 = 0,5, r_13 = 0, r_23 = 0,8660, r_31 = -0,8660, r_32 = 0. Cabang + memberi theta_5 = +1,0472 rad (+60°), theta_4 = atan2(0,8660; 0) = +1,5708 rad, theta_6 = atan2(0; 0,8660) = 0 rad. Cabang - memberi theta_5 = -1,0472 rad, theta_4 = -1,5708 rad, theta_6 = pi rad. Latihan: cek bahwa FK R_ZYZ kedua cabang identik.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada pergelangan sferis konvensi ZYZ saat |sin theta_5| &gt; eps_s; kasus theta_5 ≈ 0 dibahas di Subbab 8C.</p>
  <h4>Keterkaitan</h4><p>Menerima langsung matriks R_3^6 dari Subbab 3C dan melipatgandakan 4 cabang posisi menjadi 8 solusi penuh. Sumber: Craig (2022), Bab 4; Spong, Hutchinson, &amp; Vidyasagar (2020), Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengubah tanda theta_5 menjadi negatif tetapi lupa menambahkan ±pi (membalik tanda kedua argumen atan2) pada theta_4 dan theta_6.</p>
  </details>
  <details>
  <summary><h3>B. Varian Konvensi Pergelangan ZXZ dan Pergeseran Offset Fase</h3></summary>
  <p><strong>Catatan:</strong> Menangani perbedaan susunan sumbu ortogonal lokal pada berbagai model robot 6R.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengadaptasi rumus ekstraksi orientasi apabila pergelangan memakai konvensi Euler ZXZ atau sumbu nol tergeser 90°.</p>
  <h4>Poin bahasan</h4><p>Perbandingan matriks ZYZ vs ZXZ; pemetaan elemen baris-kolom; penyesuaian konstanta offset fase ±pi/2 pada theta_4 dan theta_6.</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks R_ZXZ(theta_4, theta_5, theta_6) = R_z(theta_4) R_x(theta_5) R_z(theta_6) tetap memiliki r_33 = cos theta_5. Sumber: Siciliano et al. (2009), Bab 2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada ZXZ dengan s_5 &gt; 0: theta_5 = atan2(s_5, r_33), theta_4 = atan2(r_13, -r_23), theta_6 = atan2(r_31, r_32). Untuk s_5 &lt; 0 balik tanda kedua argumen atan2. Langkah: selalu verifikasi simbol elemen R_3^6 dari perkalian simbolik model DH robot Anda.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: perbedaan tanda antara r_23/r_13 (ZYZ) dan r_13/(-r_23) (ZXZ) setara dengan pergeseran sudut sebesar pi/2 rad pada theta_4. Latihan: kalikan R_z(theta_4) R_x(theta_5) R_z(theta_6) dan verifikasi elemen r_13 serta r_23.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang 24 konvensi sudut Euler yang di luar keperluan pergelangan sferis.</p>
  <h4>Keterkaitan</h4><p>Melengkapi fleksibilitas Subbab 8A agar cocok dengan tabel DH standar maupun modifikasi. Sumber: Siciliano et al. (2009), Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menyalin rumus ZYZ langsung ke model robot bertipe ZXZ sehingga orientasi pahat meleset tepat 90 derajat.</p>
  </details>
  <details>
  <summary><h3>C. Penanganan Kasus Degenerasi (Singularitas Pergelangan θ₅ = 0 dan ±π)</h3></summary>
  <p><strong>Catatan:</strong> Menangani kehilangan derajat kebebasan orientasi ketika sumbu sendi 4 dan 6 sejajar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendeteksi kondisi |sin theta_5| &lt;= eps_s dan menghitung jumlah atau selisih (theta_4 ± theta_6) yang konsisten.</p>
  <h4>Poin bahasan</h4><p>Penggabungan dua sumbu rotasi menjadi satu; solusi tak berhingga satu parameter; strategi mengunci theta_4 pada nilai sebelumnya (q_4,prev) untuk menjaga kelancaran gerak.</p>
  <h4>Definisi &amp; notasi</h4><p>eps_s ambang deteksi singularitas (misal 10^-5 atau sekitar 0,0006°); saat theta_5 = 0, hanya jumlah theta_4 + theta_6 yang unik. Sumber: Craig (2022), Bab 4; Spong, Hutchinson, &amp; Vidyasagar (2020), Bab 5.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika |r_33| &gt;= 1 - 10^-10 (theta_5 = 0): tetapkan theta_4 = q_4,prev (dari langkah waktu sebelumnya), lalu hitung theta_6 = wrap(atan2(r_21, r_11) - theta_4). Jika theta_5 = pi: tetapkan theta_4 = q_4,prev dan hitung theta_6 = wrap(theta_4 - atan2(-r_21, -r_11)). Langkah: catat bendera peringatan WRIST_SINGULAR.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat theta_5 = 0,0000 rad dan r_11 = 0,7071, r_21 = 0,7071 (jumlah theta_4 + theta_6 = 45°), bila q_4,prev = 20°, solver memilih theta_4 = 20° dan theta_6 = 25° alih-alih melompat ke 0° dan 45°. Latihan: hitung theta_6 bila theta_5 = 0, jumlah sudut 120°, dan q_4,prev = -30°.</p>
  <h4>Batas Cakupan</h4><p>Menangani penyelesaian aljabar di titik singular; strategi penghindaran jalur singular dibahas pada Bab 13.</p>
  <h4>Keterkaitan</h4><p>Mencegah galat atan2(0, 0) dan menjadi kunci kelancaran interpolasi lintasan dekat sumbu lurus pergelangan. Sumber: Craig (2022), Bab 4; Spong, Hutchinson, &amp; Vidyasagar (2020), Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengunci theta_4 = 0 tanpa memandang posisi sebelumnya sehingga pergelangan berputar mendadak saat melewati sudut theta_5 = 0.</p>
  </details>
  <details>
  <summary><h3>D. Dualitas Cabang Wrist Flip dan Wrist No-Flip terhadap Kabel Pahat</h3></summary>
  <p><strong>Catatan:</strong> Memilih pasangan orientasi pergelangan berdasarkan batas putaran kabel dan selang sudut sendi 4/6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi dampak perpindahan dari theta_5 positif ke negatif terhadap lonjakan 180° pada sendi 4 dan 6.</p>
  <h4>Poin bahasan</h4><p>Selisih pi rad antara dua cabang wrist; risiko lilitan selang/kabel sensor las atau pneumatik pada gripper; batasan multi-turn sendi 6.</p>
  <h4>Definisi &amp; notasi</h4><p>Dua cabang wrist memenuhi: theta_5' = -theta_5, theta_4' = wrap(theta_4 + pi), theta_6' = wrap(theta_6 + pi). Sumber: Craig (2022), Bab 4.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan biaya jarak sudut max(|wrap(theta_4 - q_4,prev)|, |wrap(theta_6 - q_6,prev)|) antara cabang no-flip dan flip. Langkah: selalu utamakan cabang yang mempertahankan tanda theta_5 sama kecuali batas mekanik memaksa sebaliknya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: robot melakukan pengelasan dengan theta_4 = 10°, theta_5 = 25°, theta_6 = -15°. Jika pada titik berikutnya solver tiba-tiba pindah ke cabang flip, motor 4 dan 6 terpaksa berputar ~180° di tempat sehingga berpotensi memutuskan kabel obor las. Latihan: cek apakah theta_4' = 190° lolos batas sendi [-180°, +180°].</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada pemilihan cabang orientasi; optimasi lintas seluruh 6 sendi disatukan pada Bab 12.</p>
  <h4>Keterkaitan</h4><p>Memperluas pertimbangan keselamatan kabel dari tahap orientasi menuju kriteria seleksi cabang global. Sumber: Craig (2022), Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Memilih cabang flip secara acak karena nilai absolut theta_5 sama besar tanpa memperhitungkan lompatan 180° pada sendi 4 dan 6.</p>
  </details>
  <details>
  <summary><h3>E. Verifikasi Pose Penuh 6-DOF dengan Forward Kinematics</h3></summary>
  <p><strong>Catatan:</strong> Menutup rangkaian solusi analitik dengan menguji kesamaan penuh posisi dan orientasi matriks 4x4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung metrik galat posisi e_p dan galat orientasi e_R (geodesik SO(3)) untuk setiap kandidat solusi 6-DOF.</p>
  <h4>Poin bahasan</h4><p>Perkalian FK lengkap T_0^6(q); perhitungan matriks galat R_e = R_d * R(q)^T; ekstraksi sudut galat orientasi dari trace matriks.</p>
  <h4>Definisi &amp; notasi</h4><p>e_p = ||p(q) - p_d|| (m); e_R = acos(clamp((trace(R_d R(q)^T) - 1)/2, -1, 1)) (rad). Sumber: Lynch &amp; Park (2017), Bab 6.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk setiap solusi q dari 8 kandidat: (1) hitung T_fk = FK(q); (2) hitung e_p dan e_R; (3) nyatakan VALID hanya bila e_p &lt;= 10^-6 m dan e_R &lt;= 10^-6 rad serta semua sendi di dalam batas mekanik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika R_d R(q)^T menghasilkan diagonal (1,000000; 0,999999; 0,999999), maka trace = 2,999998 -&gt; (trace - 1)/2 = 0,999999 -&gt; e_R = 0,001414 rad (~0,081°). Latihan: hitung e_R jika trace(R_e) = 2,99999998.</p>
  <h4>Batas Cakupan</h4><p>Mengukur kesesuaian matematis ideal; tidak mengukur galat elastisitas tautan fisik.</p>
  <h4>Keterkaitan</h4><p>Menjadi mekanisme jaminan mutu wajib bagi semua hasil closed-form Bab 6–9 maupun numerik Bab 10–11. Sumber: Lynch &amp; Park (2017), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Hanya memverifikasi posisi p_d tanpa memeriksa orientasi R_d sehingga bug pada pergelangan tidak pernah terdeteksi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Solusi Tertutup Manipulator Kolaboratif Tipe UR (Tiga Sumbu Sejajar)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan cara memperoleh 8 solusi analitik pada manipulator 6R tanpa spherical wrist yang sangat populer di industri modern (seperti keluarga Universal Robots UR5/UR10).</p>
  <details>
  <summary><h3>A. Karakteristik Geometri Tiga Sumbu Sejajar (UR-Type)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan struktur kinematika UR dari PUMA dan menjelaskan mengapa decoupling pergelangan tradisional tidak berlaku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali konfigurasi tiga sumbu sendi paralel (2, 3, 4) serta urutan pemecahan terbalik theta_1 -&gt; theta_5 -&gt; theta_6 -&gt; (theta_2, theta_3, theta_4).</p>
  <h4>Poin bahasan</h4><p>Parameter DH non-nol (d_1, a_2, a_3, d_4, d_5, d_6); alasan spherical wrist gagal; urutan substitusi analitik tanpa pusat pergelangan tunggal.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada robot UR, alpha_1 = pi/2, alpha_2 = 0, alpha_3 = 0, alpha_4 = pi/2, alpha_5 = -pi/2, sehingga z_2 || z_3 || z_4. Sumber: Lynch &amp; Park (2017), Bab 6.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alih-alih mencari p_w = p_d - d_6 r_z, hitung titik perpotongan sumbu 5 terlebih dahulu: p_0^5 = T_0^6 * [0, 0, -d_6, 1]^T. Dari p_0^5, selesaikan theta_1 (2 cabang). Langkah: lanjutkan berturut-turut ke theta_5, theta_6, dan mekanisme planar 3R.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada lengan kolaboratif tipe UR5, offset d_4 = 0,109 m, d_5 = 0,095 m, d_6 = 0,082 m membentuk pergelangan asimetris. Titik p_0^5 berada pada jarak d_6 ke belakang flange, sama secara aljabar tetapi masih berjarak d_4 dari bidang lengan bahu. Latihan: sebutkan mengapa d_5 tidak nol mencegah penggunaan rumus Bab 8.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada struktur matematis lengan tipe UR; tidak membahas fitur kendali torsi atau sertifikasi cobot ISO/TS 15066.</p>
  <h4>Keterkaitan</h4><p>Menjadi alternatif tertutup penting selain PUMA bagi manipulator industri kontemporer. Sumber: Lynch &amp; Park (2017), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan asumsi d_5 = 0 agar rumus Bab 6–8 bisa dipakai sehingga menimbulkan galat posisi hampir 10 cm.</p>
  </details>
  <details>
  <summary><h3>B. Menyelesaikan Sudut Basis θ₁ dari Posisi Pergelangan p₀⁵</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan offset lateral d_4 untuk memperoleh dua cabang bahu (shoulder left/right).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung dua nilai theta_1 menggunakan geometri lingkaran offset d_4 terhadap titik p_0^5.</p>
  <h4>Poin bahasan</h4><p>Persamaan lingkaran di bidang x-y dengan jari-jari d_4; kemiripan dan perbedaan dengan theta_1 PUMA; syarat keterjangkauan horizontal.</p>
  <h4>Definisi &amp; notasi</h4><p>p_0^5 = (p_{5x}, p_{5y}, p_{5z})^T (m); R_5 = sqrt(p_{5x}^2 + p_{5y}^2) (m). Sumber: Lynch &amp; Park (2017), Bab 6.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung psi = atan2(p_{5y}, p_{5x}) dan alpha = ±acos(d_4 / R_5) (dengan syarat R_5 &gt;= |d_4|). Maka theta_1 = psi + alpha + pi/2 (dibungkus ke (-pi, pi]). Langkah: kedua tanda ± menghasilkan cabang bahu kiri dan kanan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika p_{5x} = 0,40 m, p_{5y} = 0,20 m (R_5 = 0,4472 m) dan d_4 = 0,109 m, maka d_4 / R_5 = 0,2437 &lt;= 1 sehingga acos menghasilkan ±1,3247 rad. Dua sudut theta_1 valid tersedia. Latihan: periksa apakah titik p_0^5 tepat di atas alas (R_5 = 0,05 m) masih dapat diselesaikan.</p>
  <h4>Batas Cakupan</h4><p>Hanya menentukan theta_1; penentuan sudut 5 dan 6 dibahas pada Subbab 9C.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan penerapan langsung pola offset lateral dari Subbab 5B dan 6B pada geometri baru. Sumber: Lynch &amp; Park (2017), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan suku offset +pi/2 akibat arah sumbu x_1/z_1 pada tabel DH standar UR.</p>
  </details>
  <details>
  <summary><h3>C. Ekstraksi θ₅ dan θ₆ dari Proyeksi Sumbu Pergelangan</h3></summary>
  <p><strong>Catatan:</strong> Menghitung sudut tekuk sendi 5 dan putar flange sendi 6 segera setelah theta_1 diketahui.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan persamaan cos theta_5 dan ekstraksi atan2 untuk theta_6 dari matriks transformasi target relatif kerangka 1.</p>
  <h4>Poin bahasan</h4><p>Dekomposisi dua cabang pergelangan (wrist up/down) pada theta_5; deteksi kasus singularitas sin theta_5 = 0 pada tipe UR.</p>
  <h4>Definisi &amp; notasi</h4><p>p_1^6 = (p_{16x}, p_{16y}, p_{16z})^T adalah posisi target dalam kerangka 1; T_6^1 = (T_0^6)^(-1) T_0^1. Sumber: Lynch &amp; Park (2017), Bab 6.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung p_{16y} dari (T_0^1)^(-1) p_d. Persamaan proyeksi memberikan cos theta_5 = (p_{16y} - d_4) / d_6. Jika |(p_{16y}-d_4)/d_6| &lt;= 1, diperoleh dua cabang theta_5 = ±acos(...). Kemudian bila |sin theta_5| &gt; eps_s, hitung theta_6 dari elemen sumbu x_6/y_6 pada T_6^1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan d_4 = 0,109 m, d_6 = 0,082 m, bila p_{16y} = 0,150 m maka cos theta_5 = (0,150 - 0,109)/0,082 = 0,5000 -&gt; theta_5 = ±1,0472 rad (±60°). Empat kombinasi (theta_1, theta_5) mulai terbentuk. Latihan: uji nilai p_{16y} yang membuat cos theta_5 &gt; 1.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup kasus degenerasi gerak saat sendi 2, 3, 4 sejajar dengan sumbu sendi 6.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat bagi reduksi menjadi lengan planar 3R pada Subbab 9D. Sumber: Lynch &amp; Park (2017), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Membagi dengan sin theta_5 saat menghitung theta_6 tanpa terlebih dulu memeriksa apakah |sin theta_5| mendekati nol.</p>
  </details>
  <details>
  <summary><h3>D. Reduksi Sisa Tiga Sendi Sejajar Menjadi Lengan Planar 3R</h3></summary>
  <p><strong>Catatan:</strong> Mengisolasi bidang 2D tempat sendi 2, 3, dan 4 bergerak setelah (theta_1, theta_5, theta_6) diketahui.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung T_1^4 dan menyelesaikan triplet (theta_2, theta_3, theta_4) dengan rumus lengan planar 3R Bab 4.</p>
  <h4>Poin bahasan</h4><p>Menghitung T_1^4 = (T_0^1)^(-1) T_0^6 (T_4^6)^(-1); ekstraksi koordinat planar (p_{14x}, p_{14z}) dan sudut phi = atan2(-r_{14x}, r_{14z}); dua cabang siku.</p>
  <h4>Definisi &amp; notasi</h4><p>a_2, a_3 panjang dua tautan utama lengan (m); T_1^4 adalah transformasi relatif bidang gerak paralel 2–3–4. Sumber: Lynch &amp; Park (2017), Bab 6.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan posisi dan orientasi bidang dari T_1^4 untuk mengaplikasikan langsung Subbab 4C (reduksi 3R planar dengan d_5 telah diserap ke T_4^6). Langkah: hitung p_1^3 dari T_1^4 dengan menggeser mundur sejauh d_5, lalu pecahkan 2R (a_2, a_3) untuk mendapat 2 cabang siku.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: empat kombinasi (theta_1, theta_5, theta_6) masing-masing melahirkan hingga dua cabang siku (theta_2, theta_3, theta_4), sehingga total maksimum adalah 4 x 2 = 8 solusi analitik eksak, sama banyak dengan PUMA 560. Latihan: identifikasi penyebab hilangnya cabang bila jarak ||p_1^3|| melebihi |a_2| + |a_3|.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk 3 sendi paralel ideal; toleransi kesejajaran sumbu mekanik fisik di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan secara utuh konsep planar 3R dari Bab 4 ke manipulator kolaboratif 6-DOF modern. Sumber: Lynch &amp; Park (2017), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Lupa memperbarui sudut theta_6 ketika berpindah tanda theta_5 sebelum menghitung T_1^4.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Pengujian 8 Cabang dan Perbandingan Efisiensi UR vs PUMA</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi keakuratan dan waktu hitung solver tertutup robot kolaboratif terhadap PUMA.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan kompleksitas operasi titik-mengambang dan struktur singularitas antara tipe UR dan PUMA.</p>
  <h4>Poin bahasan</h4><p>Struktur 8 flag konfigurasi UR (shoulder, wrist, elbow); matriks verifikasi FK 4x4; perbedaan bentuk singularitas pergelangan.</p>
  <h4>Definisi &amp; notasi</h4><p>Residu e_p dan e_R dievaluasi dengan metrik geodesik Subbab 8E untuk seluruh k = 1..8. Sumber: Lynch &amp; Park (2017), Bab 6.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan pengujian pada pose uji standar dan verifikasi bahwa setiap cabang valid memenuhi e_p &lt; 10^-6 m dan e_R &lt; 10^-6 rad. Bandingkan waktu eksekusi keduanya terhadap target siklus kontrol 2 ms hingga 8 ms.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kedua solver analitik (PUMA dan UR) mengeksekusi evaluasi seluruh 8 cabang dalam hitungan puluhan mikrodetik pada prosesor industri standar, jauh lebih cepat dibanding iterasi numerik berulang. Latihan: susun daftar uji 5 pose (normal, dekat batas, theta_5=0, luar jangkauan, terlipat).</p>
  <h4>Batas Cakupan</h4><p>Perbandingan algoritmik IK tertutup; tidak membandingkan performa kontrol dinamis robot.</p>
  <h4>Keterkaitan</h4><p>Menutup bagian solusi tertutup (Bab 3–9) sebelum beralih ke metode numerik iteratif pada Bab 10. Sumber: Lynch &amp; Park (2017), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Hanya menguji satu pose di tengah ruang kerja sehingga bug penanganan cabang atau singularitas tidak terdeteksi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Solusi Numerik IK: Metode Newton–Raphson</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan pendekatan iteratif untuk manipulator non-Pieper, lengan dengan offset kompleks, atau struktur kinematika umum menggunakan linearisasi lokal orde pertama.</p>
  <details>
  <summary><h3>A. Motivasi Metode Numerik dan Formulasi Error Ruang Tugas</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kapan solver iteratif diperlukan dan bagaimana merumuskan vektor galat 6D antara pose aktual dan target.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merumuskan vektor galat pose e(q) = [e_p; e_w] ∈ R^6 yang akan dinolkan oleh proses iterasi Newton–Raphson.</p>
  <h4>Poin bahasan</h4><p>Kelemahan solusi tertutup untuk geometri 6R umum; galat posisi e_p = p_d - p(q); galat orientasi e_w berbasis vektor sumbu-sudut (logaritma SO(3)).</p>
  <h4>Definisi &amp; notasi</h4><p>e(q) ∈ R^6 terdiri dari e_p ∈ R^3 (m) dan e_w ∈ R^3 (rad); T_err = T_d * T(q)^(-1) atau T(q)^(-1) * T_d. Sumber: Lynch &amp; Park (2017), Bab 6.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung p_err = p_d - p(q). Untuk orientasi, hitung R_err = R_d * R(q)^T, lalu ekstrak vektor rotasi sumbu-sudut w_err = theta * omega_hat menggunakan rumus Rodrigues balik (theta = acos((trace(R_err)-1)/2)). Gabungkan e = [p_err; w_err]. Langkah: gunakan bobot skala jika satuan m dan rad berjauhan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika p_d = (0,5; 0,2; 0,3) m dan p(q_0) = (0,48; 0,21; 0,29) m, maka e_p = (0,02; -0,01; 0,01) m dengan norma 0,0245 m. Jika orientasi tepat, e_w = (0, 0, 0)^T. Latihan: mengapa selisih langsung sudut Euler (phi_d - phi) buruk dipakai sebagai e_w?</p>
  <h4>Batas Cakupan</h4><p>Membahas formulasi residu posisi dan orientasi untuk iterasi IK; tidak menurunkan teori grup Lie mendalam.</p>
  <h4>Keterkaitan</h4><p>Menjadi fungsi objektif utama bagi iterasi Newton–Raphson (Bab 10) dan Damped Least Squares (Bab 11). Sumber: Lynch &amp; Park (2017), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menghitung selisih matriks R_d - R(q) elemen demi elemen alih-alih vektor rotasi pada ruang tangen SO(3).</p>
  </details>
  <details>
  <summary><h3>B. Konsep Iterasi Newton–Raphson dengan Pemetaan Linear Lokal</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara ringkas ide linearisasi e(q + delta_q) ≈ e(q) - J(q) delta_q tanpa mendalami teori Jacobian Buku 29.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menulis dan menjalankan satu langkah pembaruan Newton–Raphson q_{k+1} = q_k + J^(-1)(q_k) e(q_k).</p>
  <h4>Poin bahasan</h4><p>Analogi metode Newton 1D ke sistem 6 persamaan nonlinier; penggunaan Jacobian lokal sebagai pengarah langkah (catatan: derivasi penuh dan manipulabilitas milik Buku 29); penyelesaian sistem linear J delta_q = e.</p>
  <h4>Definisi &amp; notasi</h4><p>q_k ∈ R^6 tebakan sudut iterasi ke-k; J(q_k) ∈ R^(6x6) matriks turunan parsial lokal (disajikan sebagai operator siap pakai dari Buku 29). Sumber: Lynch &amp; Park (2017), Bab 6.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada setiap iterasi k: (1) hitung FK(q_k) dan galat e(q_k); (2) hentikan jika ||e_p|| &lt;= eps_p dan ||e_w|| &lt;= eps_R; (3) selesaikan sistem linear J(q_k) * delta_q = e(q_k); (4) perbarui q_{k+1} = wrap(q_k + delta_q). Langkah: gunakan eliminasi Gauss/LU, jangan hitung invers matriks eksplisit bila tidak perlu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk lengan 2R planar (L_1=0,5, L_2=0,5), mulai dari tebakan q_0 = (0,5; 0,5) rad menuju target (0,7; 0,5) m. FK(0,5; 0,5) memberi p(q_0) = (0,70894; 0,66045) m sehingga residu awal e_p = (-0,00894; -0,16045) m (||e_p|| = 0,1607 m). Langkah Newton–Raphson pertama delta_q = J^(-1) e_p menghasilkan (-0,583; 0,937) rad, sehingga tebakan berikutnya menjadi q_1 = (-0,083; 1,437) rad dengan p(q_1) = (0,6060; 0,4466) m dan norma galat turun menjadi 0,1081 m. Latihan: berapa orde konvergensi lokal Newton–Raphson dekat akar?</p>
  <h4>Batas Cakupan</h4><p>Menggunakan J(q) secara fungsional sebatas alat pembaruan iterasi; tidak membahas manipulabilitas, kondisi matriks, atau statika (milik Buku 29).</p>
  <h4>Keterkaitan</h4><p>Menjembatani pembaca dari solusi tertutup ke metode numerik umum sekaligus memberi pengantar halus sebelum Buku 29. Sumber: Lynch &amp; Park (2017), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Memakai invers matriks mentah J^(-1) tanpa memantau apakah det(J) mendekati nol sehingga langkah delta_q meledak.</p>
  </details>
  <details>
  <summary><h3>C. Pemilihan Tebakan Awal (Initial Guess) dan Dampaknya pada Konvergensi</h3></summary>
  <p><strong>Catatan:</strong> Mengontrol cabang solusi dan kecepatan konvergensi melalui strategi inisialisasi q_0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih strategi warm-start, nominal posture, atau multi-start acak sesuai konteks pemakaian.</p>
  <h4>Poin bahasan</h4><p>Konvergensi lokal kuadratik vs divergensi jauh dari akar; warm-start dari posisi saat ini q_prev; multi-start untuk menemukan alternatif cabang.</p>
  <h4>Definisi &amp; notasi</h4><p>q_0 ∈ R^6 tebakan awal; k_max batas jumlah iterasi (misal 20–100 iterasi). Sumber: Lynch &amp; Park (2017), Bab 6.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan urutan: (1) untuk pelacakan lintasan kontinu, gunakan q_0 = q_sebelumnya (warm-start); (2) untuk pose baru acak, gunakan postur tengah nyaman q_nom; (3) jika gagal konvergen setelah k_max, coba multi-start hingga M kali dalam batas sendi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat robot mengikuti lintasan rapat berjarak 2 mm antar titik, warm-start umumnya konvergen hanya dalam 2–4 iterasi. Sebaliknya, tebakan nol q_0 = (0,0,0,0,0,0) sering memulai tepat di singularitas siku/pergelangan sehingga langsung gagal. Latihan: mengapa postur lurus nol berbahaya dijadikan tebakan awal default?</p>
  <h4>Batas Cakupan</h4><p>Fokus pada strategi inisialisasi titik awal solver lokal; bukan optimasi global metaheuristik.</p>
  <h4>Keterkaitan</h4><p>Menentukan keberhasilan praktis Newton–Raphson di Bab 10 maupun DLS di Bab 11. Sumber: Lynch &amp; Park (2017), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan tebakan awal q_0 = 0 secara konstan yang justru merupakan titik singularitas klasik hampir semua robot 6R.</p>
  </details>
  <details>
  <summary><h3>D. Kriteria Berhenti, Penskalaan Satuan, dan Penanganan Kegagalan</h3></summary>
  <p><strong>Catatan:</strong> Merancang kondisi terminasi yang aman agar solver tidak terjebak dalam loop tak hingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menetapkan dua kriteria konvergensi terpisah (posisi &amp; orientasi), batas iterasi, serta deteksi stagnasi.</p>
  <h4>Poin bahasan</h4><p>Toleransi ganda eps_p dan eps_R; deteksi perubahan langkah ||delta_q|| sangat kecil; penghentian dini saat target berada di luar ruang kerja.</p>
  <h4>Definisi &amp; notasi</h4><p>eps_p = 10^-4 m (0,1 mm), eps_R = 10^-3 rad (0,057°), delta_q_min = 10^-8 rad, k_max = 50. Sumber: Lynch &amp; Park (2017), Bab 6.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hentikan iterasi dan laporkan CONVERGED jika ||e_p|| &lt;= eps_p DAN ||e_w|| &lt;= eps_R. Laporkan STAGNATED jika ||delta_q|| &lt; delta_q_min padahal error belum kecil. Laporkan MAX_ITER jika k &gt;= k_max. Langkah: selalu kembalikan struktur hasil berisi (q, status, iterasi, ||e_p||, ||e_w||).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila target terletak 1,2 m pada lengan berjangkauan 0,9 m, residu ||e_p|| tidak mungkin turun di bawah 0,3 m. Kriteria deteksi stagnasi menghentikan loop secara bersih setelah beberapa langkah tanpa membuang waktu CPU. Latihan: mengapa kriteria gabungan ||e|| &lt;= 10^-3 tanpa pemisahan satuan bisa gagal mengontrol orientasi?</p>
  <h4>Batas Cakupan</h4><p>Mengatur stabilitas eksekusi algoritma numerik; tidak membahas kompensasi dinamis sistem kendali.</p>
  <h4>Keterkaitan</h4><p>Menjamin keamanan waktu nyata solver iteratif sebelum memodifikasi langkah pembaruan pada Bab 11. Sumber: Lynch &amp; Park (2017), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Memakai syarat ||e|| = sqrt(||e_p||^2 + ||e_w||^2) tanpa membedakan skala meter dan radian.</p>
  </details>
  <details>
  <summary><h3>E. Penghindaran Ledakan Langkah melalui Line Search dan Pembatasan Step</h3></summary>
  <p><strong>Catatan:</strong> Menstabilkan iterasi Newton–Raphson ketika tebakan awal cukup jauh dari target.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan pembatasan panjang langkah maksimum (step clamping) dan backtracking line search sederhana.</p>
  <h4>Poin bahasan</h4><p>Masalah overshoot pada langkah penuh alpha = 1; faktor peredam langkah alpha ∈ (0, 1]; syarat penurunan norma galat ||e(q_k + alpha delta_q)|| &lt; ||e(q_k)||.</p>
  <h4>Definisi &amp; notasi</h4><p>alpha faktor langkah skalar; delta_q_max batas sudut per iterasi (misal 0,5 rad). Sumber: Nakamura &amp; Hanafusa (1986).</p>
  <h4>Rumus &amp; prosedur</h4><p>Setelah menghitung delta_q, jika ||delta_q||_inf &gt; delta_q_max, skalakan ulang delta_q := delta_q * (delta_q_max / ||delta_q||_inf). Lakukan backtracking: coba alpha = 1, 0,5, 0,25 hingga ||e_baru|| &lt; ||e_lama||. Langkah: terima pembaruan hanya bila galat benar-benar menurun.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika langkah penuh delta_q = 1,4 rad memperbesar galat dari 0,15 menjadi 0,40, backtracking memangkas alpha = 0,25 sehingga delta_q menjadi 0,35 rad dan galat turun menjadi 0,09. Latihan: jelaskan konsekuensi jika backtracking mencapai batas bawah alpha &lt; 10^-3.</p>
  <h4>Batas Cakupan</h4><p>Menangani kontrol panjang langkah dasar; regularisasi matriks dekat singularitas dibahas khusus di Bab 11.</p>
  <h4>Keterkaitan</h4><p>Menjadi pengaman awal sebelum menerapkan Damped Least Squares (Levenberg–Marquardt) pada bab berikutnya. Sumber: Nakamura &amp; Hanafusa (1986).</p>
  <h4>Kesalahan umum</h4><p>Menerima pembaruan penuh delta_q begitu saja sehingga sudut sendi melompat ekstrem dan menjauh dari akar.</p>
  </details>
  <details>
  <summary><h3>F. Penanganan Batas Sendi (Joint Limit Clamping) dalam Iterasi</h3></summary>
  <p><strong>Catatan:</strong> Menjaga agar setiap tebakan iterasi tetap berada di dalam rentang gerak mekanik fisik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan proyeksi batas q_i = clamp(q_i, q_{i,min}, q_{i,max}) dan memahami risiko terjebak pada minimum lokal batas.</p>
  <h4>Poin bahasan</h4><p>Proyeksi sederhana (projected Newton); trade-off antara kepuasan batas fisik dan hilangnya arah penurunan murni; perbedaan gagal karena batas vs gagal karena jangkauan.</p>
  <h4>Definisi &amp; notasi</h4><p>Operator proyeksi P(q)_i = min(max(q_i, q_{i,min}), q_{i,max}). Sumber: Lynch &amp; Park (2017), Bab 6.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan q_{k+1} = P(q_k + alpha * delta_q) di akhir tiap iterasi. Jika beberapa iterasi berturut-turut terkunci pada batas yang sama dan ||e|| tidak turun, hentikan cabang dan coba tebakan awal baru dari konfigurasi lain. Langkah: simpan flag jumlah sendi yang menyentuh batas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah sendi siku mentok di q_{3,max} = +2,2 rad sementara error menuntut kenaikan lebih lanjut. Tanpa restart multi-start, iterasi hanya mondar-mandir di batas; restart dari cabang elbow down dapat langsung menemukan solusi sah. Latihan: tuliskan pseudocode proyeksi batas dengan deteksi sendi terkunci.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada proyeksi batas kotak sederhana; tidak membahas optimasi berkendala aktif-set atau QP.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan realitas perangkat keras ke solver iteratif dan melengkapi studi kasus Bab 16. Sumber: Lynch &amp; Park (2017), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan batas sendi selama iterasi dan baru memotong q di akhir sehingga posisi akhir tidak lagi mengenai target.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Solusi Numerik Tangguh: Damped Least Squares (Levenberg–Marquardt)</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan regularisasi redaman untuk mengatasi kegagalan Newton–Raphson di sekitar konfigurasi singular dan saat target berada sedikit di luar ruang kerja.</p>
  <details>
  <summary><h3>A. Mengapa Newton–Raphson Gagal Dekat Singularitas</h3></summary>
  <p><strong>Catatan:</strong> Mendiagnosis secara praktis ledakan nilai delta_q saat matriks pemetaan lokal mendekati singular.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali gejala nilai delta_q raksasa akibat det(J) ≈ 0 serta menjelaskan kebutuhan regularisasi.</p>
  <h4>Poin bahasan</h4><p>Kehilangan peringkat lokal; amplifikasi galat posisi kecil menjadi lonjakan sudut berpuluh-puluh radian; perbandingan invers biasa vs invers teredam.</p>
  <h4>Definisi &amp; notasi</h4><p>Singularity-robust inverse (SR-inverse) menjaga ||delta_q|| tetap terbatas dengan mengorbankan sedikit galat pelacakan sesaat. Sumber: Nakamura &amp; Hanafusa (1986).</p>
  <h4>Rumus &amp; prosedur</h4><p>Amati norma langkah ||delta_q|| selama iterasi: bila ||delta_q|| melonjak &gt; 10 rad sementara ||e|| hanya 0,01 m, sistem berada dekat singularitas. Langkah: ganti pemecahan J delta_q = e dengan persamaan teredam pada Subbab 11B.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat pergelangan 6R mendekati theta_5 = 0,001 rad, langkah Newton–Raphson untuk perubahan orientasi 0,01 rad dapat menuntut delta_q_4 = +10 rad dan delta_q_6 = -10 rad secara bersamaan. Damping menjaga perubahan tetap wajar. Latihan: bandingkan risiko kerusakan mekanik antara langkah tak teredam dan teredam.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada gejala numerik dan solusi solver IK; tidak menurunkan analisis nilai singular penuh (milik Buku 29).</p>
  <h4>Keterkaitan</h4><p>Melanjutkan langsung keterbatasan Bab 10 menuju algoritma industri Levenberg–Marquardt. Sumber: Nakamura &amp; Hanafusa (1986).</p>
  <h4>Kesalahan umum</h4><p>Memakai invers pseudoinverse Moore-Penrose J^+ biasa dengan mengira ia otomatis aman dari singularitas.</p>
  </details>
  <details>
  <summary><h3>B. Formulasi Damped Least Squares (DLS) dan Parameter Redaman λ</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan persamaan pembaruan sudut yang meminimalkan kombinasi galat pose dan ukuran langkah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun dan menyelesaikan sistem normal teredam (J J^T + lambda^2 I) y = e lalu delta_q = J^T y.</p>
  <h4>Poin bahasan</h4><p>Fungsi biaya ||J delta_q - e||^2 + lambda^2 ||delta_q||^2; peran lambda sebagai penukar akurasi vs stabilitas; penyelesaian Cholesky/LU.</p>
  <h4>Definisi &amp; notasi</h4><p>lambda &gt;= 0 adalah faktor redaman (damping factor); I adalah matriks identitas 6x6; delta_q = J^T (J J^T + lambda^2 I)^(-1) e. Sumber: Nakamura &amp; Hanafusa (1986).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) bentuk matriks simetris definit positif A = J J^T + lambda^2 I; (2) pecahkan A * y = e untuk y; (3) hitung delta_q = J^T * y; (4) perbarui q_{k+1} = q_k + delta_q. Karena lambda &gt; 0, matriks A selalu dapat dibalik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika sebuah nilai singular J adalah 0,001 dan lambda = 0,05, maka faktor penguatan pada invers biasa adalah 1/0,001 = 1000, sedangkan pada DLS menjadi 0,001/(0,001^2 + 0,05^2) = 0,40 saja — meredam lonjakan 2500 kali lipat. Latihan: hitung faktor penguatan bila nilai singular adalah 1,0 dan lambda = 0,05.</p>
  <h4>Batas Cakupan</h4><p>Menerapkan formulasi DLS dasar untuk ruang 6D; tidak membahas manipulasi bobot prioritas tugas multi-hirarki.</p>
  <h4>Keterkaitan</h4><p>Menjadi rumus inti solver numerik tangguh pada implementasi simulasi dan kendali robot. Sumber: Nakamura &amp; Hanafusa (1986).</p>
  <h4>Kesalahan umum</h4><p>Memilih nilai lambda terlalu besar (misal lambda = 10) sepanjang waktu sehingga konvergensi melambat menjadi langkah sangat kecil.</p>
  </details>
  <details>
  <summary><h3>C. Pemilihan Redaman Adaptif (Strategi Levenberg–Marquardt)</h3></summary>
  <p><strong>Catatan:</strong> Menyesuaikan besar lambda secara otomatis pada tiap iterasi berdasarkan perubahan galat aktual.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan aturan kenaikan/penurunan lambda agar cepat saat jauh dari singularitas dan aman saat dekat singularitas.</p>
  <h4>Poin bahasan</h4><p>Pengecilan lambda saat galat menurun (mendekati Newton cepat); pembesaran lambda saat galat memburuk (mendekati gradient descent stabil); batas aman lambda_min dan lambda_max.</p>
  <h4>Definisi &amp; notasi</h4><p>lambda_0 = 0,01; faktor kali rho_up = 3,0 atau 5,0; faktor bagi rho_dn = 2,0; lambda ∈ [10^-6, 1,0]. Sumber: Nakamura &amp; Hanafusa (1986).</p>
  <h4>Rumus &amp; prosedur</h4><p>Setelah menghitung kandidat q_c = q_k + delta_q: jika ||e(q_c)|| &lt; ||e(q_k)||, terima q_c dan perkecil lambda := max(lambda_min, lambda / rho_dn); jika tidak, tolak q_c dan perbesar lambda := min(lambda_max, lambda * rho_up). Langkah: ulangi sampai konvergen atau k_max.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mulai dari lambda = 0,01. Pada iterasi 1–3 galat turun terus -&gt; lambda mengecil ke 0,005, 0,0025, 0,00125 dan konvergensi melaju cepat seperti Newton–Raphson. Saat melintas dekat singularitas, iterasi ditolak -&gt; lambda naik sementara untuk melewati area bahaya dengan mulus. Latihan: simulasikan urutan nilai lambda untuk pola [terima, tolak, tolak, terima].</p>
  <h4>Batas Cakupan</h4><p>Heuristik adaptif standar; tidak membahas optimasi kuadratik trust-region tingkat lanjut.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan DLS konstan di Subbab 11B menjadi algoritma siap produksi industri. Sumber: Nakamura &amp; Hanafusa (1986).</p>
  <h4>Kesalahan umum</h4><p>Lupa menolak kandidat q_c yang memperburuk galat ketika memperbesar nilai lambda.</p>
  </details>
  <details>
  <summary><h3>D. Menghitung Matriks Pemetaan J Secara Numerik (Beda Hingga)</h3></summary>
  <p><strong>Catatan:</strong> Memberikan solusi cadangan praktis bila rumus turunan analitik Jacobian belum tersedia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengaproksimasi kolom ke-j dari J(q) menggunakan metode beda hingga maju (forward difference) atau tengah (central difference).</p>
  <h4>Poin bahasan</h4><p>Rumus forward vs central difference; trade-off ukuran perturbasi h (galat pemotongan vs pembulatan float64); biaya evaluasi FK ekstra.</p>
  <h4>Definisi &amp; notasi</h4><p>h = 10^-6 rad adalah ukuran perturbasi kecil tipikal; J_{:,j} ≈ (e(q + h u_j) - e(q)) / h dengan u_j vektor satuan ke-j. Sumber: Lynch &amp; Park (2017), Bab 6.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk setiap sendi j = 1..6: (1) geser q_j sebesar +h (atau ±h untuk central difference); (2) hitung vektor residu FK; (3) isi kolom j dengan selisih dibagi h (atau 2h). Langkah: perhatikan bahwa perturbasi e(q) memakai tanda negatif karena J = -de/dq.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan 6 sendi, forward difference membutuhkan 6 panggilan FK tambahan per iterasi, sedangkan central difference membutuhkan 12 panggilan FK tetapi galatnya sebanding O(h^2). Latihan: mengapa memilih h = 10^-14 justru merusak akurasi kolom J pada float64?</p>
  <h4>Batas Cakupan</h4><p>Hanya sebagai utilitas praktis solver numerik IK; bukan pengganti derivasi analitik Jacobian di Buku 29.</p>
  <h4>Keterkaitan</h4><p>Memungkinkan solver DLS berjalan pada sembarang model robot baru hanya bermodalkan fungsi FK. Sumber: Lynch &amp; Park (2017), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan tanda kolom J terbalik terhadap definisi vektor error e = p_d - p(q) sehingga iterasi bergerak menjauhi target.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan Kinerja: Closed-Form vs Newton–Raphson vs DLS</h3></summary>
  <p><strong>Catatan:</strong> Membantu insinyur memilih solver terbaik berdasarkan kebutuhan siklus waktu, ketepatan, dan fleksibilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan ketiga metode utama secara kuantitatif pada metrik kecepatan, keandalan dekat singularitas, dan kelengkapan cabang.</p>
  <h4>Poin bahasan</h4><p>Tabel perbandingan: jumlah solusi per panggilan, waktu komputasi tipikal, perilaku di luar ruang kerja, perilaku dekat singularitas, dan kemudahan pemeliharaan kode.</p>
  <h4>Definisi &amp; notasi</h4><p>Tiga kelas solver: CF (Closed-Form), NR (Newton–Raphson), dan DLS (Damped Least Squares). Sumber: Lynch &amp; Park (2017), Bab 6; Nakamura &amp; Hanafusa (1986).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan kriteria seleksi berurutan: (1) bila robot memenuhi kriteria Pieper dan butuh jaminan semua cabang -&gt; pilih CF; (2) bila robot non-Pieper dan jauh dari singularitas -&gt; pilih NR atau DLS adaptif; (3) bila robot harus tetap aman saat melewati singularitas atau target sedikit meleset -&gt; wajib DLS.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sel perakitan UR5 (Pieper) memilih CF untuk pemilihan cabang global optimal, lalu menyimpan DLS sebagai cadangan jika diperlukan relaksasi pose. Lengan riset 6R asimetris langsung memakai DLS adaptif. Latihan: pilih metode terbaik untuk simulasi lengan 7-DOF tanpa rumus tertutup.</p>
  <h4>Batas Cakupan</h4><p>Evaluasi komparatif algoritmik; tidak memasukkan perbandingan biaya lisensi perangkat lunak komersial.</p>
  <h4>Keterkaitan</h4><p>Menutup blok metode penyelesaian (Bab 4–11) sebelum masuk ke seleksi cabang (Bab 12) dan singularitas (Bab 13). Sumber: Lynch &amp; Park (2017), Bab 6; Nakamura &amp; Hanafusa (1986).</p>
  <h4>Kesalahan umum</h4><p>Memilih DLS saja untuk seluruh robot industri 6R karena merasa malas menurunkan rumus tertutup, lalu kehilangan kemampuan memilih cabang global terbaik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Pemilihan Cabang Solusi dan Kontinuitas Gerakan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menangani pengambilan keputusan rekayasa saat solver tertutup mengembalikan hingga 8 solusi valid untuk satu pose target.</p>
  <details>
  <summary><h3>A. Filter Tahap Pertama: Batas Mekanik, Kecepatan, dan Ruang Aman</h3></summary>
  <p><strong>Catatan:</strong> Menyaring himpunan kandidat mentah agar hanya menyisakan konfigurasi yang sah secara fisik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjalankan pipeline penyaringan keras (hard constraints) untuk mengeliminasi cabang yang melanggar batas sendi.</p>
  <h4>Poin bahasan</h4><p>Batas sudut mekanik q_min/q_max; batas keamanan perangkat lunak (software limit); margin aman dari ujung stop; pemisahan kendala keras vs lunak.</p>
  <h4>Definisi &amp; notasi</h4><p>Himpunan kandidat awal S_0 (hingga 8 vektor) disaring menjadi S_valid = {q ∈ S_0 | q_min &lt;= q &lt;= q_max}. Sumber: ISO 9283:1998.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) periksa setiap sendi terhadap rentang [q_{i,min}, q_{i,max}]; (2) jika margin keamanan delta_m = 2° diperlukan, perketat menjadi [q_min + delta_m, q_max - delta_m]; (3) tolak cabang yang gagal; (4) jika S_valid kosong, laporkan NO_FEASIBLE_BRANCH.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dari 8 solusi PUMA 560, 2 cabang ditolak karena theta_3 melanggar batas -135° dan 2 cabang ditolak karena theta_5 melewati batas -120° -&gt; tersisa 4 kandidat valid untuk penilaian biaya. Latihan: mengapa margin 2° berguna saat melakukan koreksi sensor di lini produksi?</p>
  <h4>Batas Cakupan</h4><p>Penyaringan posisi statis; tidak membahas kendali torsi puncak motor selama percepatan.</p>
  <h4>Keterkaitan</h4><p>Meneruskan hasil terverifikasi dari Bab 6–9 ke fungsi biaya pemilihan cabang pada Subbab 12B. Sumber: ISO 9283:1998.</p>
  <h4>Kesalahan umum</h4><p>Memilih cabang termurah terlebih dahulu tanpa memeriksa apakah cabang itu berada di dalam batas sendi.</p>
  </details>
  <details>
  <summary><h3>B. Fungsi Biaya Jarak Ruang Sendi Terbobot (Closest Configuration)</h3></summary>
  <p><strong>Catatan:</strong> Menentukan cabang terbaik yang meminimalkan pergerakan motor dari posisi saat ini q_prev.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merumuskan dan menghitung fungsi biaya kuadratik berbobot w_i untuk memilih solusi terdekat.</p>
  <h4>Poin bahasan</h4><p>Konsep jarak berbobot w_i (sendi pangkal lebih berat dari sendi pergelangan); penanganan angle wrapping pada jarak; pemecahan seri (tie-breaking).</p>
  <h4>Definisi &amp; notasi</h4><p>J(q) = sum_{i=1}^6 w_i * (wrap(q_i - q_{prev,i}))^2 dengan bobot w_i &gt; 0 (misal w = [4, 3, 2, 1, 1, 0,5]). Sumber: Craig (2022), Bab 4.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk setiap cabang q ∈ S_valid, hitung d_i = wrap(q_i - q_{prev,i}) dan skor J(q) = sum(w_i * d_i^2). Langkah: pilih q* = argmin J(q). Beri bobot besar pada sendi 1–3 karena inersia lengan pangkal jauh lebih besar dari pergelangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dua cabang tersisa memberi perpindahan sendi 1 sebesar 0,2 rad (cabang A) vs 2,8 rad (cabang B) sementara sendi 6 sama. Dengan w_1 = 4, kontribusi sendi 1 saja adalah 0,16 vs 31,36 sehingga cabang A langsung terpilih. Latihan: hitung J(q) untuk cabang A d=[0,1; 0,2; 0,1; 0,5; 0,1; 0,3] dengan w=[4,3,2,1,1,0.5].</p>
  <h4>Batas Cakupan</h4><p>Menggunakan jarak geometris terboboti; tidak memodelkan waktu tempuh dinamika motor secara eksak.</p>
  <h4>Keterkaitan</h4><p>Menjadi standar default untuk gerak titik-ke-titik (PTP) dan pelacakan kontinyu. Sumber: Craig (2022), Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Memberi bobot sama pada semua sendi sehingga lengan besar (sendi 1) berayun 160° hanya demi menghemat putaran kecil 10° di sendi 6.</p>
  </details>
  <details>
  <summary><h3>C. Menjaga Konsistensi Bendera Konfigurasi (Configuration Locking)</h3></summary>
  <p><strong>Catatan:</strong> Mencegah perubahan cabang elbow/wrist tak terduga selama interpolasi lintasan linear.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan aturan penguncian flag (s_b, s_e, s_w) selama pergerakan di ruang Kartesius.</p>
  <h4>Poin bahasan</h4><p>Bahaya flip konfigurasi di tengah lintasan garis lurus; cara pengontrol industri (misal ABB confdata, KUKA status/turn) menyimpan indeks cabang; kapan melepas kunci.</p>
  <h4>Definisi &amp; notasi</h4><p>Tuple konfigurasi K = (s_b, s_e, s_w) ∈ {-1, +1}^3 harus konstan sepanjang satu segmen lintasan linear. Sumber: Craig (2022), Bab 4.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) kunci K_target dari titik awal lintasan; (2) pada setiap titik antara, terima hanya solusi q dengan K(q) = K_target; (3) jika K_target hilang karena ruang kerja atau batas sendi, hentikan dan beri peringatan pergantian konfigurasi sebelum melanjutkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pengelasan seam lurus 500 mm wajib berjalan dengan flag K = (+1, +1, +1) dari awal sampai akhir. Jika di tengah jalan elbow up tiba-tiba berubah menjadi elbow down, obor las tetap di garis tetapi lengan menghantam benda kerja. Latihan: sebutkan perbedaan cara pemilihan cabang pada gerak PTP bebas vs gerak linear terkendali.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada penguncian flag kinematik IK; tidak membahas algoritme perencanaan lintasan global (Buku 35).</p>
  <h4>Keterkaitan</h4><p>Melengkapi fungsi biaya Subbab 12B dengan jaminan kontinuitas ruang kerja. Sumber: Craig (2022), Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Mengizinkan solver memilih argmin jarak secara bebas tanpa menyadari terjadinya lompatan melewati titik singular.</p>
  </details>
  <details>
  <summary><h3>D. Menghindari Batas Sendi Menggunakan Biaya Jarak Tengah Rentang</h3></summary>
  <p><strong>Catatan:</strong> Memberi penalti pada solusi yang terlalu dekat dengan ujung mekanik agar ruang gerak tetap leluasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menambahkan suku biaya kedekatan batas mekanik ke dalam skor seleksi cabang.</p>
  <h4>Poin bahasan</h4><p>Rumus penalti tengah rentang q_{mid,i} = (q_{max,i} + q_{min,i}) / 2; bobot campuran alpha antara kontinuitas dan kelonggaran batas.</p>
  <h4>Definisi &amp; notasi</h4><p>C_lim(q) = sum_{i=1}^6 ((q_i - q_{mid,i}) / (q_{max,i} - q_{min,i}))^2; skor total J_tot = J(q) + alpha * C_lim(q). Sumber: Siciliano et al. (2009), Bab 2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) normalisasi tiap deviasi terhadap total rentang sendi agar tidak bias satuan; (2) tambahkan alpha * C_lim ke J(q); (3) pilih q* terbaik untuk titik awal tugas baru (bukan segmen linear terkunci).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika cabang A tepat berada di batas theta_4 = 178° (dari batas ±180°) dan cabang B di -2°, suku C_lim pada sendi 4 jauh lebih kecil pada cabang B sehingga memberi ruang gerak aman untuk langkah berikutnya. Latihan: hitung nilai normalisasi deviasi bila q_i = q_{max,i}.</p>
  <h4>Batas Cakupan</h4><p>Pemilihan cabang pada pose awal statis; tidak membahas optimasi trajektori berkelanjutan.</p>
  <h4>Keterkaitan</h4><p>Menyediakan alternatif pemilihan cerdas saat tidak ada konfigurasi sebelumnya (q_prev). Sumber: Siciliano et al. (2009), Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan normalisasi rentang sehingga sendi dengan rentang 360° mendominasi sendi dengan rentang 180°.</p>
  </details>
  <details>
  <summary><h3>E. Pertimbangan Kabel, Selang, dan Ruang Bebas Sel Kerja</h3></summary>
  <p><strong>Catatan:</strong> Memasukkan batasan tata letak fisik sel robot industri ke dalam aturan prioritas cabang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menetapkan preferensi elbow up dibanding elbow down untuk menjauhi meja kerja dan mencegah lilitan selang.</p>
  <h4>Poin bahasan</h4><p>Alasan industri menyukai elbow up; pemeriksaan ketinggian titik siku z_elbow; preferensi menghindari singularitas pergelangan.</p>
  <h4>Definisi &amp; notasi</h4><p>z_elbow adalah elevasi pusat sendi 3 (m) di atas permukaan meja kerja z_meja. Sumber: ISO 9283:1998.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) berikan penalti tinggi bila z_elbow &lt; z_meja + margin; (2) pada tugas pick-and-place di atas meja, prioritaskan elbow up agar lengan tidak menyapu permukaan; (3) catat rotasi kumulatif sendi 6 (turn count) agar kabel tidak melintir melewati batas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk mengambil benda dari atas meja kerja setinggi z = 0,0 m, cabang elbow up menempatkan sendi siku di z = 0,65 m (aman), sedangkan elbow down menaruh siku di z = 0,08 m (berisiko membentur jig). Latihan: sebutkan 2 faktor fisik non-matematis yang memengaruhi pilihan cabang di lantai pabrik.</p>
  <h4>Batas Cakupan</h4><p>Aturan heuristik praktis sel robot; bukan pengganti deteksi tabrakan 3D lengkap.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan keputusan aljabar IK dengan keselamatan operasi mekanik di pabrik. Sumber: ISO 9283:1998.</p>
  <h4>Kesalahan umum</h4><p>Mengira semua cabang yang valid secara matematis sama amannya terhadap meja kerja dan kabel pahat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Singularitas Bahu, Siku, dan Pergelangan pada Robot 6-DOF</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas secara geometris dan praktis tiga jenis singularitas klasik robot 6R beserta dampaknya terhadap solver IK tanpa mengambil alih teori manipulabilitas Buku 29.</p>
  <details>
  <summary><h3>A. Singularitas Pergelangan (Wrist Singularity)</h3></summary>
  <p><strong>Catatan:</strong> Membedah kondisi sejajar sumbu sendi 4 dan 6 saat theta_5 mendekati 0 atau ±pi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendeteksi zona dekat singularitas pergelangan dan menjelaskan fenomena putaran berlawanan kecepatan tinggi pada sendi 4 dan 6.</p>
  <h4>Poin bahasan</h4><p>Geometri koaksial sumbu 4 dan 6; hilangnya kemampuan memutar terhadap satu sumbu lokal; margin keamanan sudut |theta_5| &gt;= 5°.</p>
  <h4>Definisi &amp; notasi</h4><p>Indikator jarak singularitas pergelangan s_w = |sin theta_5|; zona rawan ketika |theta_5| &lt;= 0,087 rad (5°). Sumber: Craig (2022), Bab 4; Spong, Hutchinson, &amp; Vidyasagar (2020), Bab 5.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) evaluasi |sin theta_5| pada setiap titik solusi; (2) jika |theta_5| &lt; 5°, tandai sebagai WRIST_NEAR_SINGULAR; (3) jika lintasan lurus harus melewati area itu, miringkan pose pahat (offset tilt 5°–10°) atau beralih ke gerak PTP.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: robot bergerak lurus melewati posisi theta_5 = 0°. Meskipun TCP hanya bergeser 10 mm, sendi 4 dan sendi 6 berputar ±90° berlawanan arah secara mendadak untuk mempertahankan orientasi flange. Latihan: mengapa gerak PTP (ruang sendi) tidak terpengaruh singularitas pergelangan?</p>
  <h4>Batas Cakupan</h4><p>Fokus pada gejala geometris dan mitigasi IK; tidak menurunkan nilai singular matriks Jacobian (milik Buku 29).</p>
  <h4>Keterkaitan</h4><p>Memperluas penanganan kasus theta_5 = 0 dari Subbab 8C ke level perencanaan tugas praktis. Sumber: Craig (2022), Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menganggap orientasi pahat tegak lurus sempurna terhadap sumbu lengan (theta_5 = 0°) sebagai pose ideal tanpa memeriksa gerakan lintas.</p>
  </details>
  <details>
  <summary><h3>B. Singularitas Siku (Elbow Singularity)</h3></summary>
  <p><strong>Catatan:</strong> Mengenali hilangnya mobilitas radial saat lengan atas dan lengan bawah terentang lurus penuh atau terlipat penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung jarak kritis pusat pergelangan p_w ke radius maksimum bola kerja.</p>
  <h4>Poin bahasan</h4><p>Kondisi geometris q_3 terkait sudut lurus; hilangnya gerak mendekat/menjauh secara radial; hubungan langsung dengan batas domain |K| = sqrt(a_3^2 + d_4^2).</p>
  <h4>Definisi &amp; notasi</h4><p>Margin siku delta_r = R_maks - ||p_w - p_bahu|| (m), dengan R_maks = a_2 + sqrt(a_3^2 + d_4^2). Sumber: Craig (2022), Bab 4.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) hitung R_maks lengan; (2) ukur jarak target pusat pergelangan ke pusat bahu; (3) pastikan margin delta_r &gt;= 0,03 * R_maks untuk menghindari saturasi domain dan lonjakan kecepatan siku.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada lengan 6R dengan a_2 = 0,432 m dan L_3eff = 0,432 m (R_maks = 0,864 m), jaga agar pusat pergelangan bekerja dalam radius &lt;= 0,838 m (margin 3%). Latihan: apa yang terjadi pada akar sqrt(a_3^2 + d_4^2 - K^2) tepat saat R = R_maks?</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup analisis kekakuan mekanik atau defleksi statis lengan terentang (milik Buku 29).</p>
  <h4>Keterkaitan</h4><p>Menggeneralisasi batas singularitas planar Subbab 4D ke ruang 3D manipulator 6R. Sumber: Craig (2022), Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan benda kerja tepat di ujung jangkauan maksimum katalog pabrikan tanpa menyisakan ruang untuk orientasi pergelangan.</p>
  </details>
  <details>
  <summary><h3>C. Singularitas Bahu (Shoulder / Overhead Singularity)</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi bahaya ketika pusat pergelangan p_w melintas tepat di atas sumbu putar sendi 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memeriksa jarak horizontal pusat pergelangan terhadap silinder offset d_3 dan menghindari area overhead.</p>
  <h4>Poin bahasan</h4><p>Geometri silinder radius d_3 di sekitar sumbu z_0; ketidaktentuan theta_1 saat p_w berada tepat di sumbu z_0; lonjakan 180° putaran basis.</p>
  <h4>Definisi &amp; notasi</h4><p>Jarak horizontal r_xy = sqrt(p_{wx}^2 + p_{wy}^2) (m); jarak kritis r_xy &gt;= |d_3| + margin. Sumber: Spong, Hutchinson, &amp; Vidyasagar (2020), Bab 5.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) hitung r_xy pusat pergelangan; (2) jika d_3 = 0, jaga r_xy &gt;= 0,05 m; (3) jika d_3 ≠ 0, jaga r_xy &gt;= |d_3| + 0,05 m; (4) geser dudukan robot bila lintasan kerja sering memotong sumbu vertikal basis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: robot tanpa offset bahu (d_3 = 0) diminta menggeser pahat lurus melewati (0, 0, 0,7) m dari (0,1; 0, 0,7) ke (-0,1; 0, 0,7) m. Saat melewati x=0, y=0, theta_1 harus melompat seketika 180°. Latihan: mengapa lengan tipe PUMA (d_3 ≠ 0) justru memiliki lubang silinder tak terjangkau di sekitar sumbu z_0?</p>
  <h4>Batas Cakupan</h4><p>Menangani lokasi geometris dan tata letak; bukan perhitungan torsi sendi basis.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan secara utuh kendala ruang kerja di dekat asal sistem koordinat basis yang muncul sejak Subbab 6B. Sumber: Spong, Hutchinson, &amp; Vidyasagar (2020), Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Memasang dudukan robot tepat di bawah pusat objek kerja besar sehingga lintasan utama terus memotong sumbu z_0.</p>
  </details>
  <details>
  <summary><h3>D. Perbedaan Singularitas Dalam (Internal) dan Batas (Boundary)</h3></summary>
  <p><strong>Catatan:</strong> Mengklasifikasikan jenis singularitas menurut lokasinya di dalam atau di tepi ruang kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan singularitas batas (siku terentang) dari singularitas internal (bahu dan pergelangan) saat mendiagnosis kegagalan IK.</p>
  <h4>Poin bahasan</h4><p>Singularitas batas membatasi jangkauan keluar; singularitas internal muncul tepat di tengah area kerja yang tampak aman dan mengacaukan pelacakan lurus.</p>
  <h4>Definisi &amp; notasi</h4><p>Boundary: p_w pada permukaan terluar ruang kerja; Internal: p_w di dalam ruang kerja tetapi dua sumbu sejajar atau berpotongan. Sumber: Siciliano et al. (2009), Bab 2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) jika IK gagal mengembalikan solusi riil -&gt; periksa batas ruang kerja (elbow/domain); (2) jika IK mengembalikan solusi sah tetapi sudut melompat ekstrem di antara dua titik rapat -&gt; periksa singularitas internal (wrist/shoulder).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sel pengelasan mengalami alarm kecepatan berlebih tepat di tengah meja yang jauh dari batas jangkauan; penyebabnya ternyata bukan jangkauan siku melainkan sudut theta_5 melintas di 0,2° (singularitas internal pergelangan). Latihan: klasifikasikan ketiga singularitas 6R (bahu, siku, pergelangan) ke dalam boundary atau internal.</p>
  <h4>Batas Cakupan</h4><p>Klasifikasi geometris kualitatif untuk diagnosa IK; klasifikasi aljabar rank Jacobian dibahas di Buku 29.</p>
  <h4>Keterkaitan</h4><p>Menyatukan pemahaman ketiga subbab sebelumnya menjadi kerangka diagnosa cepat. Sumber: Siciliano et al. (2009), Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua titik di bagian tengah ruang kerja pasti aman dari singularitas.</p>
  </details>
  <details>
  <summary><h3>E. Strategi Praktis Penghindaran Singularitas Saat Pemrograman</h3></summary>
  <p><strong>Catatan:</strong> Merangkum tindakan mitigasi tanpa perlu mengubah perangkat keras robot.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih salah satu dari empat strategi: orientasi miring (tilt), pindah ke PTP, geser posisi basis, atau aktifkan redaman DLS.</p>
  <h4>Poin bahasan</h4><p>Trade-off masing-masing strategi pada siklus waktu, presisi lintasan, dan perubahan desain jig/fixture.</p>
  <h4>Definisi &amp; notasi</h4><p>Empat tuas mitigasi: (1) tilt pahat 5–10°; (2) segmen PTP; (3) relokasi base/fixture; (4) DLS fallback. Sumber: Craig (2022), Bab 4; Nakamura &amp; Hanafusa (1986).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) jika lintasan tidak wajib linear, gunakan PTP; (2) jika linear tetapi orientasi pahat boleh miring (misal las atau deburring), beri tilt 5–10°; (3) jika lintasan sangat kaku dan sering memicu alarm, geser posisi base robot 100–200 mm saat fase desain sel.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memiringkan sudut obor las sebesar 8° menjaga theta_5 tetap berada di kisaran 12°–35° sepanjang garis las sehingga alarm kecepatan sendi 4 dan 6 hilang total tanpa mengubah kecepatan produksi. Latihan: pilih strategi mitigasi terbaik untuk operasi pick-and-place cepat yang hanya butuh titik awal dan akhir akurat.</p>
  <h4>Batas Cakupan</h4><p>Panduan rekayasa praktis di sisi IK; tidak menggantikan optimasi trajektori lintasan di Buku 35.</p>
  <h4>Keterkaitan</h4><p>Menjadi standar pemeriksaan pra-komisioning sel kerja yang dipakai pada studi kasus Bab 16 dan Bab 18. Sumber: Craig (2022), Bab 4; Nakamura &amp; Hanafusa (1986).</p>
  <h4>Kesalahan umum</h4><p>Mengatasi singularitas hanya dengan memperlambat kecepatan produksi hingga 10% alih-alih memperbaiki postur kerja.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Verifikasi Silang, Uji Konvergensi, dan Pengujian Unit Solver IK</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyusun metode pengujian otomatis untuk memastikan kode solver IK bebas bug tanda, tahan terhadap batas numerik, dan konsisten di seluruh ruang kerja.</p>
  <details>
  <summary><h3>A. Uji Round-Trip (FK -&gt; IK -&gt; FK) sebagai Standar Emas Verifikasi</h3></summary>
  <p><strong>Catatan:</strong> Membuat skema pengujian mandiri tanpa memerlukan alat ukur eksternal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membangun siklus uji acak FK -&gt; IK -&gt; FK untuk memvalidasi akurasi seluruh cabang solver.</p>
  <h4>Poin bahasan</h4><p>Pembangkitan pose uji dari sampel sendi valid q_true (menjamin pose selalu terjangkau); evaluasi residu ganda e_p dan e_R; pengecekan apakah q_true muncul di antara 8 solusi.</p>
  <h4>Definisi &amp; notasi</h4><p>q_true adalah vektor sendi sampel dalam batas mekanik; kriteria lulus: minimal satu q_sol memenuhi e_p &lt; 10^-6 m, e_R &lt; 10^-6 rad, dan ||q_sol - q_true|| &lt; 10^-5 rad. Sumber: Lynch &amp; Park (2017), Bab 6.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) bangkitkan N = 10.000 vektor q_true seragam di dalam [q_min, q_max]; (2) hitung T_target = FK(q_true); (3) panggil S = IK(T_target); (4) verifikasi setiap q ∈ S memberi FK(q) ≈ T_target; (5) verifikasi q_true ditemukan kembali di S (bila non-singular).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika dari 10.000 sampel ternyata 240 pose gagal menemukan kembali q_true dan seluruhnya berada pada nilai q_3 negatif, itu membuktikan adanya bug logika pada pemilihan tanda cabang elbow down. Latihan: mengapa pengujian FK -&gt; IK -&gt; FK jauh lebih andal daripada sekadar membandingkan q_sol dengan q_true tanpa uji balik FK?</p>
  <h4>Batas Cakupan</h4><p>Verifikasi kebenaran perangkat lunak solver; tidak mengukur defleksi atau akurasi kalibrasi mekanik fisik.</p>
  <h4>Keterkaitan</h4><p>Melengkapi verifikasi satu pose Subbab 8E menjadi uji statistik otomatis skala penuh. Sumber: Lynch &amp; Park (2017), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Hanya menguji 1–2 pose simetris mudah (seperti semua sudut nol atau 90°) sehingga bug tanda kuadran tidak terungkap.</p>
  </details>
  <details>
  <summary><h3>B. Kasus Uji Tepi (Edge Cases) untuk Memicu Kegagalan Tersembunyi</h3></summary>
  <p><strong>Catatan:</strong> Merancang daftar pose ekstrem untuk menguji ketahanan fungsi trigonometri dan percabangan logika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun himpunan uji deterministik yang mencakup batas jangkauan, singularitas, dan target tak terjangkau.</p>
  <h4>Poin bahasan</h4><p>Pose tepat di luar ruang kerja (+1 mm dari R_max); pose tepat pada R_max; pose theta_5 = 0 dan pi; pose overhead r_xy = |d_3|; sudut tepat ±180°.</p>
  <h4>Definisi &amp; notasi</h4><p>Himpunan uji tepi T_edge berisi minimal 6 kategori skenario kritis dengan hasil ekspektasi kode status (SUCCESS, SINGULAR, OUT_OF_REACH). Sumber: ISO 9283:1998.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: untuk setiap kategori tepi, pastikan program (1) tidak melempar exception/NaN/Inf; (2) mengembalikan kode status yang tepat; (3) mengembalikan himpunan kosong bersih ketika target di luar jangkauan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menguji target dengan R = R_max + 10^-6 m harus mengembalikan status OUT_OF_REACH secara bersih, sedangkan R = R_max - 10^-12 m harus lulus tanpa NaN pada fungsi sqrt. Latihan: tambahkan satu kasus uji tepi untuk matriks rotasi target yang sedikit tak ortogonal (det R = 1,0005).</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada ketahanan numerik perangkat lunak; tidak membahas uji beban mekanik atau uji ketahanan suhu.</p>
  <h4>Keterkaitan</h4><p>Menjamin kesiapan produksi sebelum solver diintegrasikan ke pengendali lintasan pada Bab 16. Sumber: ISO 9283:1998.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan uji input di luar ruang kerja sehingga sistem kontrol mengalami crash division-by-zero di lapangan.</p>
  </details>
  <details>
  <summary><h3>C. Validasi Input Pose Target (Ortonormalitas SO(3) dan Unit)</h3></summary>
  <p><strong>Catatan:</strong> Mencegah kesalahan halus akibat input matriks rotasi kotor atau satuan mm vs meter yang tertukar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuat gerbang sanitasi input untuk memastikan R ∈ SO(3) dan skala translasi benar sebelum solver bekerja.</p>
  <h4>Poin bahasan</h4><p>Pemeriksaan ||R^T R - I||_F &lt; eps_ort; pemeriksaan det(R) ≈ +1; proyeksi SVD ringan jika sedikit kotor; peringatan lonjakan satuan mm vs m.</p>
  <h4>Definisi &amp; notasi</h4><p>eps_ort = 10^-5 (batas toleransi penyimpangan ortonormalitas matriks rotasi input); norma Frobenius ||M||_F. Sumber: Spong, Hutchinson, &amp; Vidyasagar (2020), Bab 5.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) cek dimensi matriks 4x4 dan baris keempat [0,0,0,1]; (2) hitung |det(R) - 1| dan ||R^T R - I||_F; (3) jika melebihi eps_ort, tolak input dengan status INVALID_POSE_MATRIX; (4) periksa apakah ||p|| &gt; 10 * R_max sebagai indikator satuan mm yang belum diubah ke meter.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pengguna tidak sengaja mengirim p_d = (450; 200; 300) (milimeter) ke solver yang mengharapkan meter. Pemeriksaan ||p|| = 576,63 &gt; 10 * 0,9 langsung mendeteksi kesalahan satuan dengan pesan error jelas. Latihan: apa akibatnya jika det(R) = -1 (refleksi, bukan rotasi) lolos ke solver IK?</p>
  <h4>Batas Cakupan</h4><p>Sanitasi matematis dasar; tidak mengulas keamanan siber jaringan komunikasi robot.</p>
  <h4>Keterkaitan</h4><p>Mengurangi kasus debugging palsu pada tahap komisioning di Bab 18. Sumber: Spong, Hutchinson, &amp; Vidyasagar (2020), Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menerima matriks rotasi hasil ketikan manual yang tidak ortogonal sehingga menghasilkan galat residu permanen pada hasil IK.</p>
  </details>
  <details>
  <summary><h3>D. Benchmark Kecepatan Eksekusi dan Profil Distribusi Iterasi</h3></summary>
  <p><strong>Catatan:</strong> Mengukur kinerja komputasi solver tertutup dan iteratif terhadap anggaran waktu nyata (real-time budget).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung waktu rata-rata, persentil ke-99 (p99), dan distribusi jumlah iterasi untuk menjamin determinisme.</p>
  <h4>Poin bahasan</h4><p>Mengapa nilai rata-rata saja tidak cukup untuk kontrol real-time; waktu terburuk (worst-case) DLS dekat singularitas; perbandingan p99 CF vs DLS.</p>
  <h4>Definisi &amp; notasi</h4><p>Metrik: t_avg, t_p95, t_p99, t_max (µs per panggilan); anggaran siklus tipikal T_ctrl = 1–4 ms. Sumber: Lynch &amp; Park (2017), Bab 6.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) jalankan N = 10.000 panggilan pada pose acak representatif; (2) catat waktu per panggilan dan jumlah iterasi; (3) pastikan t_p99 &lt; 0,25 * T_ctrl agar CPU masih memiliki ruang untuk kontrol motor dan komunikasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: solver DLS mungkin punya t_avg = 120 µs, namun pada 1% pose dekat singularitas waktu melonjak menjadi t_p99 = 1,8 ms. Pada siklus kontrol 2 ms, hal ini memicu keterlambatan perintah (jitter). Latihan: bagaimana cara memangkas t_max pada DLS tanpa menurunkan akurasi pose normal?</p>
  <h4>Batas Cakupan</h4><p>Evaluasi waktu eksekusi tingkat perangkat lunak; bukan spesifikasi arsitektur perangkat keras PLC/IPC.</p>
  <h4>Keterkaitan</h4><p>Melengkapi perbandingan konseptual Subbab 11E dengan protokol pengukuran kuantitatif. Sumber: Lynch &amp; Park (2017), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengukur waktu eksekusi 1 kali pemanggilan sehingga tidak menyadari lonjakan waktu terburuk di pose sulit.</p>
  </details>
  <details>
  <summary><h3>E. Pelaporan Diagnostik dan Kode Status Solver Terstruktur</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan format keluaran standar agar kegagalan IK mudah ditelusuri di aplikasi industri maupun riset.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang struktur pengembalian hasil solver yang informatif dan dapat diintegrasikan dengan sistem kontrol.</p>
  <h4>Poin bahasan</h4><p>Kode enum status standar; log metrik residu akhir, indeks cabang, flag singularitas, dan jumlah iterasi; keterlacakan log produksi.</p>
  <h4>Definisi &amp; notasi</h4><p>Enum status: OK, OK_SINGULAR_LOCKED, OUT_OF_REACH, JOINT_LIMIT_VIOLATION, INVALID_POSE, MAX_ITER_EXCEEDED. Sumber: ISO 9283:1998.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: pastikan setiap jalur keluaran fungsi IK mengembalikan objek terstruktur berisi status enum, daftar solusi q[], vektor residu (e_p, e_R), dan metadata flag peringatan. Hindari mengembalikan array kosong tanpa alasan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat robot berhenti karena target tak terjangkau, log mencatat status OUT_OF_REACH, ||p_w|| = 0,921 m, dan R_maks = 0,864 m sehingga operator langsung tahu selisih 57 mm yang harus diperbaiki. Latihan: buat rancangan log untuk kasus JOINT_LIMIT_VIOLATION pada sendi 4.</p>
  <h4>Batas Cakupan</h4><p>Struktur data diagnostik perangkat lunak; tidak membahas antarmuka grafis HMI (milik rumpun PLC/SCADA).</p>
  <h4>Keterkaitan</h4><p>Menutup bab verifikasi dan menjadi fondasi integrasi pada studi kasus lengkap Bab 15–18. Sumber: ISO 9283:1998.</p>
  <h4>Kesalahan umum</h4><p>Mengembalikan nilai boolean false tunggal sehingga operator dan pengembang tidak mengetahui akar kegagalan IK.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Studi Kasus Lengkap 1: Manipulator 6R Spherical Wrist (Tipe Industri)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyatukan seluruh rumus Bab 3, 6, 8, 12, dan 14 pada satu contoh numerik utuh dari spesifikasi TCP hingga verifikasi 8 cabang.</p>
  <details>
  <summary><h3>A. Spesifikasi Geometri, Batas Sendi, dan Pose Target Pengelasan</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan seluruh parameter numerik nyata untuk studi kasus lengan 6R pengelasan industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun lembar data input lengkap mencakup dimensi tautan, batas sendi, offset obor las TCP, dan pose target.</p>
  <h4>Poin bahasan</h4><p>Parameter a_2, a_3, d_3, d_4, d_6; offset obor las miring; rentang q_min/q_max setiap sendi; matriks target T_0^TCP.</p>
  <h4>Definisi &amp; notasi</h4><p>Contoh dimensi berbasis keluarga PUMA: a_2 = 0,4318 m, a_3 = -0,0203 m, d_3 = 0,1491 m, d_4 = 0,4318 m, d_6 = 0,0560 m, panjang TCP = 0,1200 m. Sumber: Craig (2022), Bab 4.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) catat pose kerja obor dalam koordinat basis robot; (2) transformasikan ke pose flange T_0^6 = T_0^TCP * (T_6^TCP)^(-1); (3) validasi ortonormalitas R_0^6 sesuai Subbab 14C.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: target obor di p_TCP = (0,52; 0,18; 0,25) m dengan arah sumbu obor r_z = (0, 0, -1)^T. Setelah mundur sejauh d_TCP = 0,12 m, didapat flange p_6 = (0,52; 0,18; 0,37) m. Latihan: hitung p_6 jika arah obor miring 30° pada bidang x-z.</p>
  <h4>Batas Cakupan</h4><p>Satu konfigurasi contoh industri; parameter robot lain disesuaikan dari katalog pabrikan masing-masing.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan input Subbab 2D dan Subbab 6A dalam skenario produksi nyata. Sumber: Craig (2022), Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Mengukur jarak dari titik kerja meja langsung ke pusat pergelangan tanpa memperhitungkan panjang obor las.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung Pusat Pergelangan dan Empat Triplet Posisi</h3></summary>
  <p><strong>Catatan:</strong> Menjalankan tahap decoupling posisi secara berurutan pada angka nyata studi kasus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan koordinat p_w dan menyelesaikan seluruh 4 kombinasi (theta_1, theta_2, theta_3).</p>
  <h4>Poin bahasan</h4><p>Pengurangan d_6; uji keterjangkauan horizontal dan bola kerja; perhitungan parameter K dan dua cabang siku untuk masing-masing bahu.</p>
  <h4>Definisi &amp; notasi</h4><p>p_w = (0,52; 0,18; 0,37) - 0,056(0, 0, -1) = (0,52; 0,18; 0,426) m. Sumber: Craig (2022), Bab 4.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) hitung R_xy^2 = 0,52^2 + 0,18^2 = 0,3028 &gt;= d_3^2 (0,02223); (2) hitung dua sudut theta_1; (3) hitung K = (0,3028 + 0,426^2 - a_2^2 - a_3^2 - d_3^2 - d_4^2)/(2 a_2) dan dua nilai theta_3; (4) hitung theta_2 unik untuk tiap pasangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: diperoleh ||p_w||^2 = 0,484276, sehingga K = (0,484276 - 0,18645 - 0,00041 - 0,02223 - 0,18645)/0,8636 = 0,10275 m. Nilai |K| &lt;= 0,4323 mengonfirmasi keberadaan tepat 4 triplet posisi valid. Latihan: periksa apakah semua triplet lolos batas sendi theta_1 dan theta_2.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada tahap posisi; ekstraksi orientasi dikerjakan pada Subbab 15C.</p>
  <h4>Keterkaitan</h4><p>Menerapkan secara utuh langkah Subbab 3B serta Bab 6 dalam satu rangkaian hitung. Sumber: Craig (2022), Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Membulatkan nilai K menjadi dua angka di belakang koma di tengah perhitungan sehingga menghasilkan galat milimeter di hasil akhir.</p>
  </details>
  <details>
  <summary><h3>C. Ekstraksi Orientasi dan Penyusunan Tabel 8 Kandidat Solusi</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan matriks R_3^6 untuk tiap triplet posisi hingga memperoleh 8 solusi lengkap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung kedelapan vektor q_1..q_8 beserta status kelayakan batas mekaniknya.</p>
  <h4>Poin bahasan</h4><p>Perhitungan R_3^6 = (R_0^3)^T R_0^6 untuk tiap cabang posisi; ekstraksi cabang no-flip dan flip; pemeriksaan batas mekanik tiap sendi.</p>
  <h4>Definisi &amp; notasi</h4><p>Tabel hasil berformat (ID, ARM, ELBOW, WRIST, q_1..q_6, e_p, e_R, Status). Sumber: Craig (2022), Bab 4; Spong, Hutchinson, &amp; Vidyasagar (2020), Bab 5.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) pastikan |sin theta_5| &gt; eps_s; (2) hasilkan 2 triplet orientasi untuk setiap triplet posisi (total 8); (3) jalankan FK penuh untuk tiap kandidat dan catat e_p, e_R; (4) tandai cabang yang melanggar q_min/q_max.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dari 8 kandidat dengan residu e_p &lt; 10^-11 m, cabang dengan konfigurasi bahu kanan dan siku atas umumnya menempatkan sendi 2–4 paling jauh dari batas stop, sementara cabang siku bawah melanggar batas theta_3. Latihan: lengkapi klasifikasi status valid/tolak untuk 8 baris tabel kandidat.</p>
  <h4>Batas Cakupan</h4><p>Verifikasi matematis statis; tidak mengecek tabrakan bodi robot dengan fixture.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan langsung teori Bab 8 dengan filter batas Bab 12. Sumber: Craig (2022), Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menyajikan 8 solusi tanpa mencantumkan flag ARM/ELBOW/WRIST sehingga menyulitkan pemilihan oleh operator.</p>
  </details>
  <details>
  <summary><h3>D. Seleksi Cabang Terbaik dari Posisi Rumah (Home Position)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung skor biaya terboboti terhadap posisi awal robot untuk menetapkan satu solusi eksekusi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih satu konfigurasi optimal menggunakan fungsi biaya Subbab 12B dan 12D.</p>
  <h4>Poin bahasan</h4><p>Penerapan bobot w = [4, 3, 2, 1, 1, 0,5]; perbandingan cabang lolos; pemisahan pilihan terbaik saat PTP vs gerak linear.</p>
  <h4>Definisi &amp; notasi</h4><p>q_home = (0, -0,5, 0,8, 0, 0,5, 0) rad sebagai posisi awal referensi. Sumber: Craig (2022), Bab 4.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) ambil hanya cabang berstatus VALID; (2) hitung jarak sudut wrap(q_k - q_home); (3) hitung skor J(q_k); (4) pilih pemenang dengan skor terkecil dan pastikan elevasi siku aman di atas meja.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dari cabang yang valid, cabang A (right, up, no-flip) menghasilkan perpindahan sendi 1 terkecil sehingga skor J(A) menjadi paling rendah dan aman bergerak cepat dari posisi home. Latihan: evaluasi ulang pilihan jika posisi sebelumnya berubah menjadi q_prev = (2,8; -0,5; 0,8; 0; 0,5; 0) rad.</p>
  <h4>Batas Cakupan</h4><p>Pemilihan untuk satu titik akhir; rangkaian segmen lintasan dibahas pada Bab 17.</p>
  <h4>Keterkaitan</h4><p>Menutup studi kasus pertama dengan keputusan rekayasa lengkap yang dapat langsung dikirim ke pengendali robot. Sumber: Craig (2022), Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Memilih cabang termurah untuk sendi pergelangan namun mengabaikan ayunan besar sendi basis dari posisi home.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi Batas Ruang Kerja Sekitar Target dan Uji Robustness</h3></summary>
  <p><strong>Catatan:</strong> Menguji sensitivitas solusi terpilih terhadap pergeseran target ±50 mm di ketiga sumbu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan apakah area kerja di sekitar target aman dari singularitas dan batas sendi.</p>
  <h4>Poin bahasan</h4><p>Uji kisi 3x3x3 di sekitar p_TCP; pemantauan margin |theta_5| dan margin radius R_maks; penentuan apakah tata letak fixture perlu digeser.</p>
  <h4>Definisi &amp; notasi</h4><p>Margin aman minimum: |theta_5| &gt;= 5°, delta_r &gt;= 30 mm, margin batas sendi &gt;= 5°. Sumber: ISO 9283:1998.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) geser target pada sumbu x, y, z sebesar -50, 0, +50 mm (27 titik); (2) jalankan IK dengan konfigurasi terkunci sama seperti pemenang Subbab 15D; (3) catat titik yang memicu peringatan singularitas atau batas sendi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika seluruh 27 titik di sekitar target lolos tanpa pelanggaran margin dan theta_5 minimum adalah 18°, maka zona pengelasan dinyatakan kokoh (robust) terhadap variasi benda kerja. Latihan: apa rekomendasi Anda bila 4 titik di sudut +x memicu peringatan elbow singularity?</p>
  <h4>Batas Cakupan</h4><p>Analisis sensitivitas lokal area tugas; bukan optimasi desain tata letak pabrik global.</p>
  <h4>Keterkaitan</h4><p>Menjadi template uji pra-produksi untuk setiap tugas baru di lini otomasi. Sumber: ISO 9283:1998.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan tata letak sel aman hanya karena satu titik nominal berhasil dipecahkan oleh IK.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Studi Kasus Lengkap 2: Solver Numerik DLS untuk Lengan 6R Non-Pieper</h2></summary>
<p><strong>Catatan:</strong> Bab ini mendemonstrasikan penerapan Damped Least Squares adaptif pada robot asimetris tanpa spherical wrist yang tidak memiliki solusi tertutup sederhana.</p>
  <details>
  <summary><h3>A. Definisi Arsitektur 6R Asimetris Non-Pieper</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan parameter DH robot riset dengan offset ganda pada bahu dan pergelangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menunjukkan alasan kegagalan kriteria Pieper pada model studi kasus serta merancang antarmuka FK.</p>
  <h4>Poin bahasan</h4><p>Tabel parameter DH dengan a_4 ≠ 0 dan d_5 ≠ 0 serta tidak ada tiga sumbu paralel; penentuan batas sendi mekanik.</p>
  <h4>Definisi &amp; notasi</h4><p>Offset non-Pieper: a_4 = 0,06 m, d_5 = 0,08 m, a_5 = 0,04 m, d_6 = 0,07 m. Sumber: Lynch &amp; Park (2017), Bab 6.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) verifikasi bahwa syarat perpotongan tiga sumbu maupun tiga sumbu sejajar tidak terpenuhi; (2) implementasikan fungsi FK(q) sebagai acuan kebenaran; (3) tentukan postur awal nyaman q_nom jauh dari sudut nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kombinasi a_4 = 0,06 m dan a_5 = 0,04 m menghilangkan titik pusat pergelangan tunggal sehingga persamaan decoupling Bab 3 tidak dapat dipakai sama sekali. Solver DLS menjadi pilihan tepat. Latihan: jelaskan mengapa q_nom = (0; -0,6; 1,1; 0; 0,7; 0) rad lebih baik dari vektor nol.</p>
  <h4>Batas Cakupan</h4><p>Satu model asimetris ilustratif; metode yang sama berlaku untuk semua rantai serial 6R.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan langsung aturan pemilihan metode dari Subbab 1F dan Subbab 11E. Sumber: Lynch &amp; Park (2017), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Membuang waktu mencoba menurunkan rumus analitik sederhana pada struktur yang tidak memenuhi kriteria Pieper.</p>
  </details>
  <details>
  <summary><h3>B. Konfigurasi Parameter DLS Adaptif dan Penskalaan Error</h3></summary>
  <p><strong>Catatan:</strong> Menyiapkan toleransi, batas iterasi, bobot skala posisi/orientasi, dan aturan redaman lambda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun tabel konfigurasi solver DLS yang seimbang antara kecepatan dan ketahanan.</p>
  <h4>Poin bahasan</h4><p>Toleransi eps_p = 10^-4 m, eps_R = 10^-3 rad; faktor bobot rotasi terhadap translasi; aturan adaptasi lambda_0, rho_up, rho_dn.</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks bobot W = diag(1, 1, 1, w_R, w_R, w_R) dengan w_R = 0,3 m/rad untuk menyeimbangkan skala meter dan radian. Sumber: Nakamura &amp; Hanafusa (1986).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) kalikan e_w dengan w_R dan baris rotasi J dengan w_R agar sistem tidak bias ke posisi saja; (2) tetapkan lambda_0 = 0,01, rho_up = 4,0, rho_dn = 2,0, k_max = 60; (3) aktifkan proyeksi batas sendi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tanpa pembobotan, galat posisi 0,05 m tampak sama kecilnya dengan galat orientasi 0,05 rad (~2,9°), sehingga solver cenderung menyelesaikan posisi dulu dan lambat merapikan orientasi. Dengan w_R = 0,3–0,5, keduanya konvergen serentak. Latihan: hitung ulang norma e bila e_p = 0,01 m dan e_w = 0,1 rad.</p>
  <h4>Batas Cakupan</h4><p>Penyetelan praktis solver DLS tunggal; bukan optimasi hiperparameter otomatis.</p>
  <h4>Keterkaitan</h4><p>Mengimplementasikan prinsip Bab 10D dan Bab 11C secara terpadu. Sumber: Nakamura &amp; Hanafusa (1986).</p>
  <h4>Kesalahan umum</h4><p>Memakai bobot sama tanpa memeriksa perbandingan dimensi panjang lengan (m) terhadap sudut (rad).</p>
  </details>
  <details>
  <summary><h3>C. Pelacakan Iterasi Demi Iterasi pada Pose Target Normal</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis profil penurunan galat ||e_p||, ||e_w||, dan perubahan lambda sepanjang iterasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membaca tabel log iterasi untuk membedakan konvergensi sehat dari stagnasi.</p>
  <h4>Poin bahasan</h4><p>Tahapan konvergensi awal (linear) hingga akhir (kuadratik dekat akar); jumlah iterasi tipikal; validasi akhir terhadap FK.</p>
  <h4>Definisi &amp; notasi</h4><p>Target pose uji berada di tengah ruang kerja dengan tebakan q_0 = q_nom; kriteria konvergen eps_p = 10^-4 m, eps_R = 10^-3 rad. Sumber: Lynch &amp; Park (2017), Bab 6.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) cetak tabel (k, ||e_p||, ||e_w||, lambda, ||delta_q||, status_terima); (2) pastikan setiap iterasi diterima menurunkan galat; (3) verifikasi hasil akhir memenuhi kedua toleransi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pola khas pada pose normal menunjukkan galat posisi turun dari 0,24 m -&gt; 0,08 m -&gt; 0,019 m -&gt; 0,0021 m -&gt; 0,00004 m hanya dalam 6–8 iterasi sementara lambda mengecil menuju 10^-4. Latihan: identifikasi penyebab jika lambda terus membesar pada iterasi 3 hingga 10.</p>
  <h4>Batas Cakupan</h4><p>Pengujian satu pose representatif; pengujian statistik massal dibahas pada Subbab 16E.</p>
  <h4>Keterkaitan</h4><p>Memberikan pemahaman konkret cara kerja DLS di dalam perangkat lunak sebelum memasuki kasus sulit. Sumber: Lynch &amp; Park (2017), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan solver sudah konvergen hanya berdasarkan ||e_p|| sementara ||e_w|| masih berada di 0,05 rad.</p>
  </details>
  <details>
  <summary><h3>D. Perilaku Solver pada Pose Dekat Singularitas dan Multi-Start</h3></summary>
  <p><strong>Catatan:</strong> Menguji kemampuan DLS melewati zona singular dan keluar dari jebakan minimum lokal batas sendi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memicu mekanisme restart acak apabila tebakan pertama gagal konvergen.</p>
  <h4>Poin bahasan</h4><p>Perbedaan respons DLS vs Newton–Raphson murni saat melewati postur hampir lurus; strategi restart maksimal M = 5 kali; pemilihan hasil terbaik.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas restart M = 5; setiap restart mengambil sampel q_0 seragam dalam batas mekanik [q_min, q_max]. Sumber: Nakamura &amp; Hanafusa (1986).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) jalankan DLS dari q_nom (atau q_prev); (2) bila status != OK, bangkitkan q_0 baru dan ulangi hingga M kali; (3) hentikan segera pada restart pertama yang memberi status OK; (4) laporkan kegagalan hanya jika seluruh M+1 percobaan gagal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tebakan awal pertama terbentur batas mekanik theta_2 sehingga berhenti di ||e_p|| = 0,03 m. Restart kedua dari cabang lengan berlawanan mencapai konvergensi penuh pada iterasi ke-9 dengan ||e_p|| = 0,00002 m. Latihan: hitung dampak M = 5 terhadap waktu terburuk t_max solver.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada ketahanan pencarian lokal berbasis restart acak; bukan algoritma path planning RRT.</p>
  <h4>Keterkaitan</h4><p>Menyatukan teknik Bab 10C, 10F, dan 11C dalam skenario kegagalan nyata. Sumber: Nakamura &amp; Hanafusa (1986).</p>
  <h4>Kesalahan umum</h4><p>Menyerah langsung saat satu tebakan awal gagal padahal pose tersebut masih memiliki solusi valid di cabang konfigurasi lain.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi Statistik 1.000 Pose Acak pada Lengan Non-Pieper</h3></summary>
  <p><strong>Catatan:</strong> Mengukur tingkat keberhasilan, distribusi iterasi, dan waktu komputasi DLS secara kuantitatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun laporan benchmark ringkas untuk memvalidasi keandalan solver numerik.</p>
  <h4>Poin bahasan</h4><p>Persentase konvergensi; jumlah percobaan restart rata-rata; distribusi p50, p95, dan p99 iterasi dan waktu; pencatatan kasus gagal.</p>
  <h4>Definisi &amp; notasi</h4><p>Sampel N = 1.000 pose terjangkau hasil FK(q_true) dengan q_true acak dalam batas sendi. Sumber: Lynch &amp; Park (2017), Bab 6.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) jalankan DLS + multi-start M=5 pada seluruh 1.000 pose; (2) hitung tingkat sukses (%) = N_ok / N * 100%; (3) catat rata-rata dan p99 iterasi; (4) inspeksi secara manual sisa kasus gagal bila ada.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan DLS adaptif + M=5, tingkat sukses pada pose terjangkau umumnya melampaui 98% dengan median 7–10 iterasi per penyelesaian sukses. Latihan: tuliskan dua hipotesis teknis apabila tingkat sukses tiba-tiba anjlok ke 65%.</p>
  <h4>Batas Cakupan</h4><p>Statistik kinerja solver pada sampel sintetis; pengujian lapangan di pabrik memerlukan kalibrasi parameter DH aktual.</p>
  <h4>Keterkaitan</h4><p>Menerapkan metodologi pengujian Bab 14 secara penuh pada studi kasus non-Pieper. Sumber: Lynch &amp; Park (2017), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengevaluasi keberhasilan solver menggunakan 3 pose contoh buatan tangan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: IK Sepanjang Lintasan Diskrit (Tracking Titik-Ke-Titik Rapat)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penggunaan IK secara berulang pada deretan waypoint untuk pergerakan garis lurus atau kurva tanpa memasuki wilayah optimasi trajektori mendalam maupun algoritma path planning.</p>
  <details>
  <summary><h3>A. Diskretisasi Lintasan Lurus dan Pengambilan Sampel Waypoint</h3></summary>
  <p><strong>Catatan:</strong> Memecah garis lurus ruang Kartesius menjadi barisan pose target rapat untuk diselesaikan satu per satu oleh IK.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan jarak langkah interpolasi delta_s yang menjaga kelancaran solusi IK antar waypoint.</p>
  <h4>Poin bahasan</h4><p>Interpolasi posisi linear p(u) = (1-u) p_start + u p_end; hubungan kerapatan titik delta_s terhadap deviasi lintasan; pemanggilan IK berurutan.</p>
  <h4>Definisi &amp; notasi</h4><p>u ∈ [0, 1] parameter lintasan; N_step jumlah titik diskrit; delta_s = ||p_end - p_start|| / N_step (m). Sumber: Siciliano et al. (2009), Bab 2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) bagi segmen sepanjang L menjadi N_step = ceil(L / delta_s) langkah (misal delta_s = 2–5 mm); (2) bangkitkan pose target T_k pada tiap k = 0..N_step; (3) selesaikan IK pada tiap T_k memakai keluaran q_{k-1} sebagai referensi kontinuitas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lintasan lem sepanjang 200 mm dengan kerapatan delta_s = 4 mm membutuhkan N_step = 50 segmen (51 pose target). Jarak pendek antar titik menjaga perubahan sudut sendi tetap kecil dan mudah diverifikasi. Latihan: hitung N_step untuk lintasan 450 mm dengan delta_s = 5 mm.</p>
  <h4>Batas Cakupan</h4><p>Hanya mendiskretisasi pose ruang kerja untuk masukan IK; tidak membahas profil kecepatan trapesium atau S-curve mendalam.</p>
  <h4>Keterkaitan</h4><p>Menjadi konteks praktis penerapan penguncian konfigurasi (Subbab 12C) dan warm-start (Subbab 10C). Sumber: Siciliano et al. (2009), Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Memilih delta_s terlalu lebar (misal 150 mm) sehingga perubahan cabang atau tabrakan tersembunyi di antara dua waypoint.</p>
  </details>
  <details>
  <summary><h3>B. Menjaga Kontinuitas Cabang dan Memantau Lompatan Sendi</h3></summary>
  <p><strong>Catatan:</strong> Mendeteksi sejak dini apabila salah satu waypoint mengalami pergantian cabang atau lonjakan sudut mendadak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menetapkan ambang batas lonjakan sudut delta_q_jump untuk menghentikan lintasan berbahaya sebelum dieksekusi.</p>
  <h4>Poin bahasan</h4><p>Pemeriksaan ||wrap(q_k - q_{k-1})||_inf &lt;= delta_q_jump; pembuktian kontinuitas kecepatan implisit; pencatatan waypoint pertama yang bermasalah.</p>
  <h4>Definisi &amp; notasi</h4><p>delta_q_jump adalah perubahan sudut sendi maksimum yang diizinkan antar dua waypoint berurutan (misal 0,15 rad ≈ 8,6° untuk delta_s = 5 mm). Sumber: Craig (2022), Bab 4.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada tiap waypoint k &gt;= 1: (1) selesaikan IK dengan penguncian flag konfigurasi K_0; (2) hitung d_max = max_i |wrap(q_{k,i} - q_{k-1,i})|; (3) jika d_max &gt; delta_q_jump, tandai JUMP_DETECTED dan batalkan eksekusi lintasan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sepanjang titik 1–24, d_max berada di kisaran 0,01–0,03 rad. Di titik 25 dekat singularitas pergelangan, d_max melonjak ke 0,85 rad pada sendi 4 -&gt; lintasan ditolak sebelum robot fisik sempat bergerak. Latihan: mengapa deteksi JUMP_DETECTED perlu diterapkan bahkan ketika memakai solver closed-form?</p>
  <h4>Batas Cakupan</h4><p>Pemeriksaan kontinuitas kinematik posisi; tidak memeriksa torsi atau arus puncak motor.</p>
  <h4>Keterkaitan</h4><p>Melengkapi verifikasi satu pose pada Bab 14 dengan pemeriksaan lintasan berurutan. Sumber: Craig (2022), Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengecek apakah setiap titik punya solusi IK terpisah tanpa memeriksa jarak sudut antar titik berturutan.</p>
  </details>
  <details>
  <summary><h3>C. Menggunakan Warm-Start pada Solver Numerik untuk Tracking Cepat</h3></summary>
  <p><strong>Catatan:</strong> Mempercepat kinerja solver DLS pada urutan waypoint rapat dengan memanfaatkan hasil titik sebelumnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengurangi jumlah iterasi rata-rata DLS dari ~10 menjadi 2–3 iterasi per waypoint.</p>
  <h4>Poin bahasan</h4><p>Inisialisasi q_0^{(k)} = q^{(k-1)}; perbandingan biaya komputasi warm-start vs cold-start; menjaga posisi tetap di cabang yang sama secara alami.</p>
  <h4>Definisi &amp; notasi</h4><p>Warm-start menjamin q_0 berada pada lingkungan konvergensi lokal kuadratik di sekitar akar q^{(k)}. Sumber: Lynch &amp; Park (2017), Bab 6.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) pecahkan titik awal k = 0 dengan cold-start/multi-start; (2) untuk k = 1..N_step, gunakan q^{(k-1)} sebagai tebakan awal q_0^{(k)}; (3) tetap periksa ambang d_max agar solver tidak diam-diam melompat cabang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada lintasan 100 titik rapat, cold-start membutuhkan total ~1.000 iterasi, sedangkan warm-start hanya membutuhkan ~250 iterasi — mempercepat komputasi 4 kali lipat. Latihan: kapan warm-start justru gagal menyelamatkan lintasan?</p>
  <h4>Batas Cakupan</h4><p>Fokus pada efisiensi iterasi urutan pose; tidak menggantikan pengendali umpan-balik ruang waktu nyata.</p>
  <h4>Keterkaitan</h4><p>Menerapkan secara nyata konsep Subbab 10C pada masalah pelacakan industri. Sumber: Lynch &amp; Park (2017), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mereset tebakan awal kembali ke q_home di setiap titik lintasan sehingga kehilangan kontinuitas dan kecepatan.</p>
  </details>
  <details>
  <summary><h3>D. Validasi Lintasan Penuh Sebelum Pengiriman ke Robot</h3></summary>
  <p><strong>Catatan:</strong> Memastikan seluruh 100% waypoint lolos pemeriksaan batas sendi, singularitas, dan kontinuitas sebelum tombol Start ditekan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjalankan pemeriksaan kering (dry-run validation) terhadap array sudut q[0..N_step].</p>
  <h4>Poin bahasan</h4><p>Daftar periksa 4 gerbang lintasan: semua waypoint OK, flag konfigurasi konstan, margin batas sendi terpenuhi, dan tidak ada JUMP_DETECTED.</p>
  <h4>Definisi &amp; notasi</h4><p>Status lintasan hanya GO jika seluruh N_step + 1 waypoint memenuhi 4 syarat validasi secara serentak. Sumber: ISO 9283:1998.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) jalankan IK offline atas seluruh segmen; (2) catat statistik (min margin sendi, min |theta_5|, max d_max); (3) terbitkan laporan LULUS atau daftar nomor waypoint yang gagal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: operator melihat ringkasan validasi: 51/51 waypoint OK, min |theta_5| = 14,2°, min margin batas sendi = 11,5°, max d_max = 0,042 rad -&gt; lintasan dinyatakan aman dijalankan. Latihan: tindakan apa yang harus diambil bila 1 dari 51 titik gagal karena batas theta_6?</p>
  <h4>Batas Cakupan</h4><p>Validasi kinematik sebelum jalan; tidak mencakup pengujian tabrakan dinamis dengan pekerja manusia.</p>
  <h4>Keterkaitan</h4><p>Menjadi standar keselamatan rekayasa perangkat lunak sebelum komisioning sel robotik. Sumber: ISO 9283:1998.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan lintasan secara langsung titik demi titik tanpa memvalidasi bagian akhir garis sehingga robot terhenti di tengah pengelasan.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Batas IK Lintasan dan Transisi ke Buku Path Planning</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan batas cakupan buku ini terhadap topik penghindaran halangan dan optimasi trajektori lanjutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan peran solver IK (memetakan pose ke sudut) dari peran planner (mencari lintasan bebas tabrakan).</p>
  <h4>Poin bahasan</h4><p>Masukan-keluaran IK vs path planner (PRM/RRT); mengapa IK tidak bisa merencanakan rute memutari dinding; penanda bacaan lanjutan Buku 29 dan 35.</p>
  <h4>Definisi &amp; notasi</h4><p>IK adalah pemetaan pose lokal; path planning bekerja di ruang konfigurasi bebas halangan C_free (milik Buku 35). Sumber: Lynch &amp; Park (2017), Bab 6; Siciliano et al. (2009), Bab 2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) bila rute bebas halangan sudah diketahui sebagai daftar pose, gunakan prosedur Bab 17; (2) bila terdapat halangan kompleks yang menuntut rute memutar, serahkan pencarian waypoint ke modul path planning (Buku 35) sebelum diproses IK.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lengan harus memindahkan botol dari kiri ke kanan melewati sekat setinggi 300 mm. Solver IK dapat menyelesaikan pose awal, atas sekat, dan akhir, tetapi algoritma pencarian rute melewati sekat dikerjakan di luar cakupan IK. Latihan: sebutkan batas perbedaan utama antara Buku 28 (IK), Buku 29 (Jacobian/Statika), dan Buku 35 (Path Planning).</p>
  <h4>Batas Cakupan</h4><p>Penegasan batas seri buku Stepping-Stone agar tidak tumpang tindih dengan rumpun tetangga.</p>
  <h4>Keterkaitan</h4><p>Menutup materi pelacakan diskrit dan menyiapkan jembatan ke Bab 18 (implementasi praktis &amp; kalibrasi). Sumber: Lynch &amp; Park (2017), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengharapkan fungsi IK tunggal dapat otomatis menghindar dari tiang penyangga yang menghalangi jalur lurus.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Pemecahan Masalah (Troubleshooting) dan Jebakan Implementasi IK</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum pola bug paling sering terjadi saat menulis atau mengintegrasikan solver IK dari persamaan kertas ke kode program produksi.</p>
  <details>
  <summary><h3>A. Bug Konvensi Denavit–Hartenberg: Standard vs Modified</h3></summary>
  <p><strong>Catatan:</strong> Mendiagnosis selisih posisi dan sudut akibat tertukarnya dua konvensi DH utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali gejala salah konvensi DH dan menyelaraskan persamaan IK dengan tabel FK.</p>
  <h4>Poin bahasan</h4><p>Perbedaan letak sumbu i-1 vs i pada DH Standard (Spong/Siciliano) vs Modified (Craig); perbedaan urutan perkalian R_z, T_z, T_x, R_x; uji satu sendi tunggal.</p>
  <h4>Definisi &amp; notasi</h4><p>DH Standard: A_i = R_z(theta) T_z(d) T_x(a) R_x(alpha); DH Modified: A_i = R_x(alpha_{i-1}) T_x(a_{i-1}) R_z(theta_i) T_z(d_i). Sumber: Craig (2022), Bab 4; Spong, Hutchinson, &amp; Vidyasagar (2020), Bab 5.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah diagnosa: (1) setel seluruh sendi q = 0 dan bandingkan posisi ujung FK terhadap gambar mekanik; (2) gerakkan 1 sendi saja sebesar +pi/2 dan periksa arah gerak; (3) pastikan rumus IK diturunkan dari fungsi FK yang sama persis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menggabungkan parameter a_2, d_4 dari katalog Craig ke dalam kode FK bertipe Standard langsung menggeser posisi ujung sebesar satu panjang offset tautan. Latihan: sebutkan gejala khas bila arah sumbu z_3 pada model terbalik 180° dari robot asli.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pencegahan bug konvensi perangkat lunak; derivasi penuh DH adalah materi Buku 27.</p>
  <h4>Keterkaitan</h4><p>Menangani akar bug paling umum pada implementasi Bab 6 hingga Bab 9. Sumber: Craig (2022), Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menyalin rumus IK dari satu buku teks dan tabel parameter DH dari buku teks lain tanpa memeriksa kesamaan konvensi.</p>
  </details>
  <details>
  <summary><h3>B. Kesalahan Satuan (Derajat vs Radian, mm vs Meter) dan Tanda Sudut</h3></summary>
  <p><strong>Catatan:</strong> Mencegah kegagalan diam akibat pencampuran satuan pada fungsi trigonometri dan panjang tautan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan disiplin satuan SI internal (meter dan radian) serta melacak kesalahan tanda arah putar.</p>
  <h4>Poin bahasan</h4><p>Penggunaan satuan SI murni di dalam inti solver; konversi derajat dan milimeter hanya di antarmuka I/O; uji tanda cos/sin menggunakan sudut kecil 10°.</p>
  <h4>Definisi &amp; notasi</h4><p>Seluruh perhitungan internal wajib memakai meter (m) dan radian (rad); 1 rad = 180/pi ≈ 57,2958°. Sumber: ISO 9283:1998.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) beri penamaan variabel eksplisit seperti theta_deg vs theta_rad dan pos_mm vs pos_m; (2) konversi semua input ke (m, rad) di gerbang fungsi; (3) konversi kembali ke (mm, deg) hanya saat menampilkan log operator.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memasukkan nilai 45 (derajat) langsung ke sin(45) tanpa konversi radian menghasilkan sin(45 rad) = 0,8509 alih-alih 0,7071 — memicu kesalahan posisi hingga belasan sentimeter. Latihan: audit cuplikan rumus p_w = p_d - d_6 * r_z jika p_d dalam mm dan d_6 dalam m.</p>
  <h4>Batas Cakupan</h4><p>Praktik higienitas kode rekayasa; tidak membahas sistem tipe bahasa pemrograman tertentu.</p>
  <h4>Keterkaitan</h4><p>Melengkapi gerbang sanitasi input pada Subbab 14C. Sumber: ISO 9283:1998.</p>
  <h4>Kesalahan umum</h4><p>Mengirim sudut dalam derajat ke fungsi library standar matematika (C/Python/MATLAB) yang selalu mengharapkan radian.</p>
  </details>
  <details>
  <summary><h3>C. Galat Domain Floating-Point pada sqrt, acos, dan Pembagian Nol</h3></summary>
  <p><strong>Catatan:</strong> Menangani nilai residu mikroskopis seperti 1,0000000000000002 atau -10^-16 di dalam akar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan fungsi safe_sqrt dan safe_acos dengan ambang toleransi ketat tanpa menyembunyikan target tak terjangkau asli.</p>
  <h4>Poin bahasan</h4><p>Perbedaan galat pembulatan (~10^-15) vs pelanggaran domain nyata (&gt; 10^-6); pencegahan NaN merambat ke seluruh program.</p>
  <h4>Definisi &amp; notasi</h4><p>safe_acos(x, tol=1e-9): jika |x| &lt;= 1, kembalikan acos(x); jika 1 &lt; |x| &lt;= 1 + tol, clamp ke ±1; jika |x| &gt; 1 + tol, kembalikan error DOMAIN. Sumber: Lynch &amp; Park (2017), Bab 6.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) bungkus semua panggilan sqrt(v) dengan pemeriksaan v &gt;= -1e-12; (2) bungkus acos(x) dengan safe_acos; (3) hindari clamping diam-diam untuk toleransi lebar seperti 0,05 karena akan menyembunyikan target luar ruang kerja.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tepat di batas ruang kerja lurus penuh, perhitungan D = (r^2 - L_1^2 - L_2^2)/(2 L_1 L_2) dapat menghasilkan 1,0000000000000004. Tanpa safe_acos, acos mengembalikan NaN dan cabang valid hilang. Latihan: berapa ambang toleransi wajar untuk membedakan residu float64 dari pelanggaran jangkauan fisik 0,5 mm?</p>
  <h4>Batas Cakupan</h4><p>Kestabilan aritmetika titik mengambang IEEE 754 untuk IK.</p>
  <h4>Keterkaitan</h4><p>Memastikan lolos seluruh edge case Subbab 14B. Sumber: Lynch &amp; Park (2017), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Melakukan clamp(x, -1, 1) tanpa batas toleransi sehingga target yang berjarak 5 meter tetap menghasilkan sudut lurus tanpa pesan gagal.</p>
  </details>
  <details>
  <summary><h3>D. Perbedaan Pose Simulasi vs Robot Fisik (Kalibrasi dan Offset Zero)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa sudut IK yang tepat secara matematis masih meleset beberapa milimeter pada robot asli.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan sumber selisih fisik: offset nol encoder, kesalahan panjang tautan, kelengkungan beban, dan backlash.</p>
  <h4>Poin bahasan</h4><p>Pemisahan bug kode IK dari ketidakakuratan model mekanik; pentingnya kompensasi mastering/zeroing encoder; pemeriksaan TCP fisik.</p>
  <h4>Definisi &amp; notasi</h4><p>Residu model IK = 0,000 mm, sedangkan galat absolut robot tak terkalibrasi dapat mencapai 0,5–3,0 mm meski repeatability ±0,02 mm (ISO 9283:1998). Sumber: ISO 9283:1998.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah diagnosa: (1) verifikasi dulu FK(q) == target secara matematis; (2) jika sudah tepat &lt; 10^-6 m, periksa mastering nol setiap sendi robot; (3) periksa kalibrasi panjang TCP fisik; (4) jangan mengutak-atik rumus trigonometri IK untuk menambal offset mekanik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: solver IK memberi residu 10^-12 m, namun pahat di dunia nyata meleset 2,5 mm di arah x pada seluruh pose. Pemeriksaan menunjukkan TCP terkalibrasi lama sebelum gripper diganti. Latihan: jelaskan perbedaan antara repeatability tinggi dan akurasi rendah pada konteks ini.</p>
  <h4>Batas Cakupan</h4><p>Diagnosa kesenjangan sim-to-real tingkat pengantar; tidak membahas algoritma kalibrasi kinematik nonlinear.</p>
  <h4>Keterkaitan</h4><p>Menguatkan kembali pembedaan akurasi vs repeatability dari Subbab 1E. Sumber: ISO 9283:1998.</p>
  <h4>Kesalahan umum</h4><p>Mengubah konstanta panjang tautan di dalam kode IK secara serampangan untuk menutupi kesalahan mastering encoder.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Audit Kode IK Sebelum Produksi</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan checklist ringkas yang dapat dijalankan sebelum kode IK dipasang pada sistem kendali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu melakukan audit mandiri menyeluruh atas fungsi IK buatan sendiri.</p>
  <h4>Poin bahasan</h4><p>Verifikasi konvensi DH, disiplin satuan, safe math, uji round-trip 10.000 pose, uji tepi singularitas, batas mekanik, dan benchmark p99.</p>
  <h4>Definisi &amp; notasi</h4><p>Checklist 8 poin berstatus LULUS/GAGAL dengan bukti log uji otomatis. Sumber: Craig (2022), Bab 4; Lynch &amp; Park (2017), Bab 6; ISO 9283:1998.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: periksa satu per satu (1) DH konsisten dengan FK; (2) satuan SI internal; (3) sanitasi input SO(3); (4) safe_acos/safe_sqrt bertoleransi sempit; (5) deteksi &amp; lock singularitas; (6) uji 10.000 sampel round-trip lulus; (7) uji tepi tak terjangkau bersih; (8) waktu p99 memenuhi siklus kontrol.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: satu tim riset menemukan melalui audit poin ke-6 bahwa cabang theta_5 negatif gagal saat theta_4 mendekati ±pi; perbaikan dilakukan sebelum uji gerak pertama di lengan fisik. Latihan: lengkapi checklist ini dengan satu aturan pemeriksaan kabel/selang khusus sel kerja Anda.</p>
  <h4>Batas Cakupan</h4><p>Checklist rekayasa perangkat lunak IK; tidak menggantikan uji keselamatan fungsional sel robotik ISO 10218.</p>
  <h4>Keterkaitan</h4><p>Merangkum pembelajaran defensif sepanjang buku sebelum masuk ke bab sintesis terakhir. Sumber: Craig (2022), Bab 4; Lynch &amp; Park (2017), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Langsung menjalankan kode IK hasil prototipe pertama pada lengan industri bertenaga penuh tanpa uji simulasi round-trip.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Sintesis Desain Arsitektur IK dan Peta Jalan Lanjutan</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum pola desain arsitektur solver IK hibrida dan memetakan keterampilan pembaca ke topik robotika lanjutan pada buku-buku tetangga.</p>
  <details>
  <summary><h3>A. Pola Arsitektur Hibrida: Closed-Form dengan Cadangan Numerik</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan keunggulan kecepatan/kelengkapan closed-form dengan ketangguhan DLS saat mendekati kondisi degenerasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang alur pengendali IK hibrida yang cepat pada pose normal dan tetap aman saat menemui pengecualian.</p>
  <h4>Poin bahasan</h4><p>Jalur utama closed-form; pemicu perpindahan ke jalur cadangan DLS (mendekati batas singularitas atau toleransi orientasi dilonggarkan); transparansi kode status.</p>
  <h4>Definisi &amp; notasi</h4><p>Arsitektur dua lapis: L1 (Closed-Form cepat) -&gt; L2 (DLS Adaptif terbatas). Sumber: Craig (2022), Bab 4; Nakamura &amp; Hanafusa (1986).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) panggil solver CF untuk memperoleh seluruh cabang sah; (2) jika tidak ada cabang yang memenuhi margin singularitas dan tugas mengizinkan relaksasi kecil, jalankan DLS adaptif dari q_prev; (3) verifikasi hasil dengan FK dan beri status OK_FALLBACK_DLS.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: selama 99% waktu operasi, L1 menyelesaikan IK dalam ~30 µs dan memilih cabang global optimal. Pada 1% pose ekstrem dekat singularitas, L2 mencegah alarm lompatan mendadak tanpa menghentikan produksi. Latihan: kapan sebaiknya fallback L2 dinonaktifkan sama sekali?</p>
  <h4>Batas Cakupan</h4><p>Konsep desain arsitektur tingkat tinggi; implementasi spesifik disesuaikan dengan bahasa pemrograman target.</p>
  <h4>Keterkaitan</h4><p>Menyatukan seluruh materi Bab 3–13 ke dalam satu pola rekayasa industri modern. Sumber: Craig (2022), Bab 4; Nakamura &amp; Hanafusa (1986).</p>
  <h4>Kesalahan umum</h4><p>Mengaktifkan fallback DLS secara diam-diam pada operasi presisi tinggi tanpa memperingatkan operator tentang adanya galat pose kecil.</p>
  </details>
  <details>
  <summary><h3>B. Matriks Keputusan Pemilihan Algoritme IK untuk Proyek Baru</h3></summary>
  <p><strong>Catatan:</strong> Memberikan panduan praktis memilih solver berdasarkan spesifikasi robot dan tujuan proyek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjustifikasi pilihan arsitektur IK pada proyek robotika baru secara objektif.</p>
  <h4>Poin bahasan</h4><p>Klasifikasi proyek berdasarkan geometri (Pieper vs non-Pieper), jumlah DOF (4, 6, 7+), tuntutan siklus waktu, dan prioritas keamanan.</p>
  <h4>Definisi &amp; notasi</h4><p>Empat variabel keputusan proyek: geometri, DOF, T_ctrl, kebutuhan multi-cabang. Sumber: Siciliano et al. (2009), Bab 2; Lynch &amp; Park (2017), Bab 6.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) cek apakah n = 6 dan memenuhi Pieper -&gt; CF; (2) cek apakah n = 4 (SCARA/paletisasi) -&gt; CF Bab 5; (3) cek apakah non-Pieper atau n &gt;= 7 -&gt; DLS adaptif; (4) wajibkan uji round-trip Bab 14 untuk semua pilihan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: proyek lengan inspeksi 6R ringan dengan kamera terpasang miring (offset non-Pieper) memilih DLS adaptif karena siklus kontrol cukup longgar (20 ms) dan tidak ada rumus tertutup sederhana. Latihan: buat justifikasi algoritma IK untuk lengan las 6R kecepatan tinggi siklus 2 ms.</p>
  <h4>Batas Cakupan</h4><p>Panduan pengambilan keputusan desain; tidak membahas perbandingan biaya hardware kontroler.</p>
  <h4>Keterkaitan</h4><p>Membantu pembaca mentransfer pengetahuan Buku 28 ke proyek nyata pertama mereka. Sumber: Siciliano et al. (2009), Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Memilih algoritma karena popularitas pustaka tanpa memeriksa kesesuaian geometri dan kebutuhan waktu nyata proyek.</p>
  </details>
  <details>
  <summary><h3>C. Ringkasan Notasi, Persamaan Kunci, dan Indeks Kesalahan Utama</h3></summary>
  <p><strong>Catatan:</strong> Mengompilasi rumus utama buku ke dalam satu referensi cepat lintas bab.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengakses dengan cepat persamaan decoupling, hukum kosinus, ekstraksi ZYZ, DLS, dan metrik galat verifikasi.</p>
  <h4>Poin bahasan</h4><p>Daftar persamaan utama: p_w = p_d - d_6 r_z, hukum kosinus 2R, linear harmonik, ZYZ, pembaruan DLS, serta metrik e_p/e_R.</p>
  <h4>Definisi &amp; notasi</h4><p>Konsistensi notasi sepanjang Buku 28: q (rad/m), p (m), R ∈ SO(3), T ∈ SE(3), lambda &gt;= 0. Sumber: Craig (2022), Bab 4; Lynch &amp; Park (2017), Bab 6.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pemakaian cepat: gunakan tabel rujukan untuk memastikan kembali tanda trigonometri, kondisi domain, dan nomor bab penurunan saat menulis atau meninjau kode IK.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat menemukan galat posisi pada lengan dengan offset bahu, langsung rujuk persamaan linear harmonik Subbab 2B dan theta_1 Subbab 6B sebelum memeriksa komponen K. Latihan: susun satu kartu ringkasan satu halaman (cheat sheet) bagi robot yang paling sering Anda gunakan.</p>
  <h4>Batas Cakupan</h4><p>Sintesis rujukan tanpa menambahkan materi penurunan baru.</p>
  <h4>Keterkaitan</h4><p>Berfungsi sebagai indeks akhir yang mengikat Bab 1 hingga Bab 18. Sumber: Craig (2022), Bab 4; Lynch &amp; Park (2017), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menghafal rumus akhir tanpa mengingat syarat domain dan konvensi kerangka DH yang mendasarinya.</p>
  </details>
  <details>
  <summary><h3>D. Batas Penerapan Kinematika Invers dan Faktor Fisik Dunia Nyata</h3></summary>
  <p><strong>Catatan:</strong> Mengingatkan pembaca bahwa IK hanya menyelesaikan geometri ideal tanpa gaya, gesekan, atau kelenturan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan fenomena fisik apa saja yang tidak tertangani oleh solusi IK dan ke buku mana harus merujuk.</p>
  <h4>Poin bahasan</h4><p>Mengabaikan massa tautan, gravitasi, inersia, gaya kontak, defleksi, dan dinamika motor; perbedaan solusi posisi vs kemampuan torsi aktual.</p>
  <h4>Definisi &amp; notasi</h4><p>IK menyelesaikan f(q) = T_target; dinamika menyelesaikan M(q) q_ddot + C(q, q_dot) + g(q) = tau. Sumber: Spong, Hutchinson, &amp; Vidyasagar (2020), Bab 5.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) pastikan solusi IK valid secara geometris; (2) periksa kemampuan kecepatan dan statika/torsi beban pada tahap berikutnya (Buku 29); (3) periksa torsi dinamis saat percepatan tinggi (Buku 30).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: solver IK menyatakan sebuah pose menggenggam beban 15 kg dengan lengan terentang penuh valid secara geometris, namun secara statika/torsi motor bahu bisa mengalami kelebihan beban. Latihan: sebutkan 3 fenomena fisik yang harus diperiksa setelah IK selesai dihitung.</p>
  <h4>Batas Cakupan</h4><p>Penjelasan batas cakupan disiplin ilmu; bukan pengantar perhitungan dinamika atau statika.</p>
  <h4>Keterkaitan</h4><p>Menjaga batasan ketat terhadap Buku 29 (Jacobian &amp; Statika) dan Buku 30 (Dinamika Robot). Sumber: Spong, Hutchinson, &amp; Vidyasagar (2020), Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kelolosan solver IK sudah otomatis menjamin robot kuat mengangkat beban pada pose tersebut.</p>
  </details>
  <details>
  <summary><h3>E. Peta Jalan Lanjutan: Menuju Buku 29, 30, 31, dan 35</h3></summary>
  <p><strong>Catatan:</strong> Mengarahkan pembaca pada urutan belajar yang logis di dalam rumpun Robotika dan Sistem Robot Cerdas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan pengetahuan IK sebagai prasyarat langsung menuju analisis kecepatan, gaya, dinamika, dan perencanaan lintasan.</p>
  <h4>Poin bahasan</h4><p>Hubungan Buku 28 ke Buku 29 (Jacobian, manipulabilitas, statika), Buku 30 (dinamika), Buku 31 (mobile robot), dan Buku 35 (path planning).</p>
  <h4>Definisi &amp; notasi</h4><p>Urutan rantai belajar: Buku 27 (FK/DH) -&gt; Buku 28 (IK) -&gt; Buku 29 (Jacobian/Statika) -&gt; Buku 30 (Dinamika) -&gt; Buku 35 (Path Planning). Sumber: Siciliano et al. (2009), Bab 2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) kuasai implementasi CF dan DLS pada satu model robot 6R lengkap dengan uji 10.000 pose; (2) lanjutkan ke Buku 29 untuk memahami derivasi penuh J(q), nilai singular, dan pemetaan gaya ujung ke torsi sendi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pemahaman iterasi linear lokal e ≈ J delta_q pada Bab 10 akan membuat materi Jacobian kecepatan q_dot = J^(-1) v di Buku 29 jauh lebih intuitif dan mudah dikuasai. Latihan: pilih satu robot industri 6R nyata untuk dijadikan studi proyek lintas Buku 27–29.</p>
  <h4>Batas Cakupan</h4><p>Peta jalan konseptual; tidak membahas isi detail bab pada buku tetangga.</p>
  <h4>Keterkaitan</h4><p>Menutup seluruh rangkaian Blueprint Buku 28 secara utuh dan terintegrasi dalam seri Teknik Mesin. Sumber: Siciliano et al. (2009), Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Melompat langsung ke optimasi trajektori atau kendali gaya tanpa terlebih dahulu menguasai FK, IK, dan penanganan singularitas.</p>
  </details>
</details>

<h2>Daftar Pustaka Utama</h2>
<ul>
  <li>Craig, J. J. (2022). <em>Introduction to Robotics: Mechanics and Control</em> (4th Global ed.). Pearson Education Limited. ISBN 978-1-292-16493-9 (US ed. ISBN 978-0-13-348979-8).</li>
  <li>ISO 9283:1998. <em>Manipulating industrial robots — Performance criteria and related test methods</em>. International Organization for Standardization.</li>
  <li>Lynch, K. M., &amp; Park, F. C. (2017). <em>Modern Robotics: Mechanics, Planning, and Control</em> (updated 1st ed., 2019). Cambridge University Press. ISBN 978-1-107-15630-2. DOI: 10.1017/9781316661239.</li>
  <li>Nakamura, Y., &amp; Hanafusa, H. (1986). Inverse kinematic solutions with singularity robustness for robot manipulator control. <em>Journal of Dynamic Systems, Measurement, and Control</em>, 108(3), 163–171. DOI: 10.1115/1.3143764.</li>
  <li>Pieper, D. L. (1968). <em>The Kinematics of Manipulators under Computer Control</em> (PhD dissertation). Department of Mechanical Engineering, Stanford University.</li>
  <li>Siciliano, B., Sciavicco, L., Villani, L., &amp; Oriolo, G. (2009). <em>Robotics: Modelling, Planning and Control</em>. Springer-Verlag London. ISBN 978-1-84628-641-4.</li>
  <li>Spong, M. W., Hutchinson, S., &amp; Vidyasagar, M. (2020). <em>Robot Modeling and Control</em> (2nd ed.). John Wiley &amp; Sons. ISBN 978-1-119-52404-5.</li>
</ul>
