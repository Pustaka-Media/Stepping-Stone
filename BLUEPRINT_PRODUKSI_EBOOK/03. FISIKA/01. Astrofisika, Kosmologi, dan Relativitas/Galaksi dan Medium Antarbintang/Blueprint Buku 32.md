<h1>Studi Kasus Galaksi: Mengukur Rotasi Spiral</h1>

<h2>Daftar Bab Buku 32</h2>

<p><strong>Batas Cakupan:</strong> Studi integrasi: akuisisi data rotasi spiral (H I 21 cm sebagai pelacak utama dan pelacak hibrida Hα/CO di wilayah dalam), fit kurva rotasi (<em>tilted-ring</em> 2D dan 3D, koreksi <em>beam smearing</em> serta <em>asymmetric drift</em>), dekomposisi massa piringan/bulge/gas/halo berbasis fotometri inframerah dekat (3,6 μm), analisis degenerasi piringan–halo (<em>maximum disk</em> vs <em>submaximal</em>), indikasi materi gelap serta uji empiris MOND/RAR/BTFR, studi kasus terintegrasi NGC 3198, perbandingan lintas morfologi galaksi (rujuk Buku 30), dan sintesis rumpun Galaksi dan Medium Antarbintang. TIDAK membahas teori maupun prosedur akuisisi/kalibrasi interferometri radio mentah (milik Buku 14), serta tidak membahas gaya, dinamika internal penuh (persamaan Jeans/episklik/gelombang densitas milik Buku 26 dan cabang Mekanika Klasik), atau evolusi kosmologis galaksi secara mendalam (milik Buku 27).</p>

<ol>
  <li>Bab 1: Peta Studi Integrasi Rotasi Spiral dan Kedudukannya dalam Cabang Galaksi</li>
  <li>Bab 2: Hidrogen Netral (H I 21 cm) dan Pelacak Kinematika Piringan</li>
  <li>Bab 3: Reduksi dan Interpretasi Kubus Data H I (RA–Dec–V)</li>
  <li>Bab 4: Geometri Piringan dan Model Tilted-Ring 2D (Metode Begeman)</li>
  <li>Bab 5: Pemodelan Kubus 3D dan Koreksi Efek Instrumen (Beam Smearing)</li>
  <li>Bab 6: Pengenalan Pola Kurva Rotasi dan Fit Empiris Parametrik</li>
  <li>Bab 7: Fotometri Permukaan dan Pemodelan Distribusi Cahaya Bintang</li>
  <li>Bab 8: Konversi Luminositas ke Massa Bintang (Rasio M/L dan Ketidakpastian SPS)</li>
  <li>Bab 9: Menghitung Kurva Rotasi Barionik (Disk, Bulge, dan Gas)</li>
  <li>Bab 10: Degenerasi Piringan–Halo dan Hipotesis Maximum Disk</li>
  <li>Bab 11: Model Profil Halo Materi Gelap (ISO, NFW, Burkert, dan Einasto)</li>
  <li>Bab 12: Optimasi Parameter, MCMC, dan Seleksi Model Dekomposisi Massa</li>
  <li>Bab 13: Indikasi Materi Gelap dan Eliminasi Alternatif Barionik</li>
  <li>Bab 14: Gravitasi Termodifikasi (MOND) dan Relasi Percepatan Radial (RAR)</li>
  <li>Bab 15: Relasi Tully–Fisher Barionik (BTFR) dan Konsekuensi Galaksi</li>
  <li>Bab 16: Studi Kasus Terintegrasi: NGC 3198 dari Kubus H I hingga Inferensi Halo</li>
  <li>Bab 17: Perbandingan Lintas Galaksi Spiral, Katai, dan Tipe Lain (Rujuk Buku 30)</li>
  <li>Bab 18: Sintesis Cabang Galaksi dan Medium Antarbintang serta Arah Riset Mutakhir</li>
</ol>

<details>
<summary><h2>Bab 1: Peta Studi Integrasi Rotasi Spiral dan Kedudukannya dalam Cabang Galaksi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menetapkan tujuan studi kasus pengukuran rotasi galaksi spiral, merangkum alur kerja ujung-ke-ujung dari data hingga inferensi halo materi gelap, dan mengunci batas cakupan terhadap Buku 14, Buku 26, Buku 30, serta cabang Mekanika Klasik.</p>
  <details>
  <summary><h3>A. Arsitektur Alur Kerja Studi Kasus Rotasi Galaksi Spiral</h3></summary>
  <p><strong>Catatan:</strong> Memetakan tahapan berurutan dari citra dan kubus spektral H I 21 cm menuju dekomposisi massa radial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun diagram alur integrasi lima tahap pengukuran rotasi spiral beserta luaran dan ketidakpastian utamanya.</p>
  <h4>Poin bahasan</h4><p>Lima tahap inti: (1) seleksi target dan kalibrasi jarak; (2) reduksi kubus data H I dan peta kecepatan; (3) pemodelan geometri piringan (tilted-ring) dan koreksi efek instrumen; (4) fotometri permukaan dan konversi luminositas ke massa barionik; (5) dekomposisi massa piringan-halo serta uji alternatif gravitasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Alur kerja ujung-ke-ujung (end-to-end pipeline); V_obs(R) kecepatan sirkular teramati; V_bar(R) kontribusi barionik; V_DM(R) kontribusi halo materi gelap.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan penjumlahan kuadrat V_obs^2(R) = V_bar^2(R) + V_DM^2(R) sebagai peta hubungan antar-tahap; setiap modul menghasilkan array radial R yang diseragamkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada NGC 3198 (d = 13,8 Mpc), alur kerja menghasilkan kurva rotasi hingga R ≈ 30 kpc (V_flat ≈ 150 km/s). Latihan: Identifikasi tahap yang paling sensitif jika galat jarak bertambah dari 5% menjadi 15%.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur kalibrasi interferometri radio mentah (domain Buku 14) maupun penurunan gaya sentripetal umum (domain Mekanika Klasik).</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi organisasi seluruh Bab 2–18 dan acuan saat menafsirkan perbandingan lintas galaksi di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Melompat langsung dari peta kecepatan ke fitting halo tanpa memverifikasi kualitas inklinasi dan jarak terlebih dahulu.</p>
  <p><strong>Sumber:</strong> van Albada et al. (1985), ApJ 295, 305; Lelli, McGaugh &amp; Schombert (2016), AJ 152, 157.</p>
  </details>
  <details>
  <summary><h3>B. Sejarah Pengukuran Kurva Rotasi dari M31 hingga Survei Modern</h3></summary>
  <p><strong>Catatan:</strong> Menelusuri tonggak empiris yang mengubah kurva rotasi dari uji massa galaksi menjadi bukti utama materi gelap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengurutkan evolusi bukti kurva rotasi datar dari pengamatan optik 1939 hingga survei interferometri H I modern.</p>
  <h4>Poin bahasan</h4><p>Pengukuran optik awal Babcock (1939) pada M31; kurva rotasi optik Hα Rubin &amp; Ford (1970) dan Rubin, Ford &amp; Thonnard (1980) pada 21 galaksi Sc; perluasan radio H I 21 cm oleh Roberts &amp; Whitehurst (1975), Bosma (1978, 1981), van Albada et al. (1985), dan Begeman (1989); basis data modern THINGS, HALOGAS, dan SPARC.</p>
  <h4>Definisi &amp; notasi</h4><p>Kurva rotasi datar (flat rotation curve); radius optik R_25 (isofot 25 mag/arcsec^2 di pita B); jangkauan radial R/R_d.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan jangkauan radial optik (biasanya R &lt; 0,8–1,2 R_25) terhadap radio H I (R ≈ 2–5 R_25) untuk menunjukkan mengapa H I krusial dalam mendeteksi ketidakcocokan massa di luar piringan bintang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada sampel Rubin, Ford &amp; Thonnard (1980), 21 galaksi Sc mencakup rentang radius 4 kpc (NGC 4605) hingga 122 kpc (UGC 2885) dan massa 10^10 hingga 2×10^12 M_sun. Latihan: Jelaskan mengapa sampel optik saja rentan terhadap degenerasi dengan piringan bintang.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sejarah kosmologi gelombang mikro CMB atau nukleosintesis Big Bang (di luar cakupan cabang Galaksi).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan konteks historis ke pemilihan pelacak H I pada Bab 2 dan pemodelan halo pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan bahwa seluruh kurva rotasi datar hanya ditemukan oleh satu penelitian tunggal tanpa mencatat kontribusi radio H I Bosma dan Roberts.</p>
  <p><strong>Sumber:</strong> Rubin, Ford &amp; Thonnard (1980), ApJ 238, 471; van Albada et al. (1985), ApJ 295, 305; Begeman (1989), A&amp;A 223, 47.</p>
  </details>
  <details>
  <summary><h3>C. Kriteria Seleksi Target Galaksi Spiral untuk Studi Kasus</h3></summary>
  <p><strong>Catatan:</strong> Menentukan syarat fisis dan geometris agar suatu galaksi spiral menghasilkan kurva rotasi yang dapat dipercaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi kelayakan galaksi spiral berdasarkan inklinasi, simetri, isolasi lingkungan, dan jangkauan H I.</p>
  <h4>Poin bahasan</h4><p>Rentang inklinasi optimal i = 50°–80° (kompromi antara galat koreksi 1/sin i dan penumpukan garis pandang/ketebalan); ketiadaan pendamping pasang surut dekat; simetri sisi mendekat-menjauh; rasio R_HI/R_opt besar; ketersediaan indikator jarak primer seperti Cepheid atau TRGB.</p>
  <h4>Definisi &amp; notasi</h4><p>Inklinasi i (0° = face-on, 90° = edge-on); galat relatif kecepatan akibat inklinasi δV/V = |cot i| δi (dalam radian).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung batas atas galat δV/V untuk δi = 3° (0,0524 rad) pada i = 20°, 40°, 60°, dan 75°. Pilih hanya target dengan δV/V &lt; 10% untuk pemodelan halo presisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada δi = 3° (0,0524 rad), galat kecepatan akibat inklinasi adalah 14,4% pada i = 20°, 6,2% pada i = 40°, 3,0% pada i = 60°, dan 1,4% pada i = 75°. Latihan: Hitung δV/V pada i = 55° untuk δi = 4°.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik survei galaksi berinteraksi berat atau merger aktif yang melanggar asumsi kesetimbangan sirkular.</p>
  <h4>Keterkaitan</h4><p>Menjadi saringan awal bagi studi kasus utama NGC 3198 (i ≈ 71,5°) pada Bab 16 dan pembanding lintas sampel SPARC pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Memilih galaksi hampir face-on (i &lt; 30°) lalu menganggap ketidakpastian inklinasi tidak memengaruhi bentuk dan amplitudo V(R).</p>
  <p><strong>Sumber:</strong> van Albada et al. (1985), ApJ 295, 305; Lelli, McGaugh &amp; Schombert (2016), AJ 152, 157.</p>
  </details>
  <details>
  <summary><h3>D. Konvensi Satuan, Konstanta Astrofisika, dan Ketidakpastian Jarak</h3></summary>
  <p><strong>Catatan:</strong> Menyeragamkan satuan panjang, kecepatan, massa, dan konstanta gravitasi sepanjang seluruh perhitungan studi kasus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengonversi besaran observasional ke satuan astrofisika baku (kpc, km/s, M_sun) serta merambatkan galat jarak.</p>
  <h4>Poin bahasan</h4><p>Konstanta gravitasi G = 4,3009 × 10^-6 kpc (km/s)^2 M_sun^-1; skala sudut-ke-fisik R(kpc) = 4,8481 × 10^-3 × d(Mpc) × θ(arcsec); ketergantungan parameter turunan terhadap jarak d: R ∝ d^1, M_dyn = R V^2/G ∝ d^1, L ∝ d^2, sehingga rasio massa-terhadap-cahaya dinamis (M/L)_dyn ∝ d^-1.</p>
  <h4>Definisi &amp; notasi</h4><p>G = 4,3009 × 10^-6 kpc (km/s)^2 M_sun^-1; d (Mpc); θ (arcsec); skala linear s (pc/arcsec) = 4,848 × d(Mpc).</p>
  <h4>Rumus &amp; prosedur</h4><p>Turunkan ketergantungan penskalaan jarak untuk setiap besaran fisis; nyatakan selalu apakah jarak berbasis Cepheid, TRGB, atau hukum Hubble dengan nilai H_0 eksplisit.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada d = 13,8 Mpc (NGC 3198), θ = 60&quot; bersesuaian dengan R = 4,8481 × 10^-3 × 13,8 × 60 = 4,01 kpc. Latihan: Jika d direvisi naik 10%, hitung perubahan relatif pada M_dyn, L, dan (M/L)_dyn.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metode kalibrasi tangga jarak kosmologis (domain buku Kosmologi dan Relativitas).</p>
  <h4>Keterkaitan</h4><p>Seluruh rumus massa di Bab 9–12 menggunakan nilai G dalam satuan astrofisika yang ditetapkan di sini.</p>
  <h4>Kesalahan umum</h4><p>Mencampur jarak berbasis H_0 = 50 km/s/Mpc dari makalah lama (misalnya 1985) dengan jarak Cepheid modern (d = 13,8 Mpc) tanpa penskalaan ulang.</p>
  <p><strong>Sumber:</strong> Begeman (1989), A&amp;A 223, 47; Freedman et al. (2001), ApJ 553, 47; Lelli, McGaugh &amp; Schombert (2016), AJ 152, 157.</p>
  </details>
  <details>
  <summary><h3>E. Batas Cakupan terhadap Buku 14, Buku 26, Buku 30, dan Mekanika Klasik</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan pemisahan tanggung jawab intelektual agar studi kasus ini terintegrasi tanpa mengulang buku tetangga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan setiap subtopik rotasi spiral ke buku yang tepat di dalam cabang Astrofisika, Kosmologi, dan Relativitas.</p>
  <h4>Poin bahasan</h4><p>Buku 14: perangkat keras teleskop radio, baseline interferometri, transformasi Fourier visibilitas, dan kalibrasi uv. Buku 26: teori dinamika internal penuh (persamaan Jeans, episklik, teori gelombang densitas spiral). Buku 30: konteks populasi galaksi aktif/katalog luas dan klasifikasi umum. Buku 32 (buku ini): integrasi pengukuran rotasi, dekomposisi massa, dan sintesis materi gelap.</p>
  <h4>Definisi &amp; notasi</h4><p>Peta antarmuka buku (interface map): masukan siap pakai (input boundary) vs luaran studi kasus (output boundary).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan daftar cek tiga kolom (Topik / Dikerjakan di Buku 32 / Dirujuk ke Buku Lain) sebelum menulis atau menganalisis bagian apa pun.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dekonvolusi CLEAN dari data visibilitas mentah dirujuk ke Buku 14; sedangkan pemeriksaan efek beam smearing pada kubus FITS bersih dikerjakan di Bab 5 Buku 32. Latihan: Tentukan buku pemilik untuk (a) kurva massa-radius Tully-Fisher, (b) penurunan syarat kestabilan Toomre Q.</p>
  <h4>Batas Cakupan</h4><p>Mengunci batas secara tegas agar bab-bab selanjutnya berfokus pada integrasi pengukuran dan pemodelan massa.</p>
  <h4>Keterkaitan</h4><p>Mencegah tumpang tindih dengan Bab 17 (sintesis lintas buku dalam cabang Galaksi).</p>
  <h4>Kesalahan umum</h4><p>Menulis ulang penurunan sintesis apertur radio atau teorema virial umum yang sudah menjadi topik inti buku lain.</p>
  <p><strong>Sumber:</strong> Dokumen Batas Cakupan Repositori Pustaka-Media/Stepping-Stone; Lelli, McGaugh &amp; Schombert (2016), AJ 152, 157.</p>
  </details>
  <details>
  <summary><h3>F. Indikator Keberhasilan Studi Kasus dan Checklist Kualitas</h3></summary>
  <p><strong>Catatan:</strong> Menyusun metrik kuantitatif untuk menilai apakah hasil kurva rotasi dan model massa layak dipakai sebagai kesimpulan fisis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi kualitas publikasi kurva rotasi menggunakan sistem grade Q (seperti skema SPARC).</p>
  <h4>Poin bahasan</h4><p>Skema mutu Q=1 (kualitas tinggi, kurva H I/Hα mulus dan simetris), Q=2 (sedang, asimetri minor atau inklinasi kurang kuat), Q=3 (rendah, warp berat atau data terbatas). Pemeriksaan residu kecepatan, chi-kuadrat tereduksi χ_ν^2, dan kompatibilitas fisik rasio M_star/L.</p>
  <h4>Definisi &amp; notasi</h4><p>Mutu data Q ∈ {1, 2, 3}; χ_ν^2 = Σ[(V_obs - V_mod)/σ_V]^2 / (N - p); N jumlah titik radial, p jumlah parameter bebas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi minimal lima syarat: (1) residu V_obs - V_mod tidak berstruktur sistematik; (2) konsistensi sisi mendekat-menjauh; (3) koreksi beam smearing dilakukan; (4) M_star/L wajar secara SPS; (5) ketidakpastian jarak dan inklinasi dilaporkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk model dengan N = 30 titik radial dan p = 3 parameter bebas (Υ_star, ρ_0, r_c), derajat bebas ν = 27. Nilai χ^2 = 29,7 memberi χ_ν^2 = 1,10 (sangat baik). Latihan: Mengapa χ_ν^2 = 0,15 mengindikasikan kesalahan estimasi galat σ_V?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik Bayesian model comparison lanjut (dibahas khusus pada Bab 12D).</p>
  <h4>Keterkaitan</h4><p>Menjadi rubrik evaluasi untuk hasil pemodelan pada Bab 11, 12, 16, dan 18.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan χ_ν^2 rendah sebagai satu-satunya bukti tanpa memeriksa apakah parameter halo atau M_star/L realistis secara fisis.</p>
  <p><strong>Sumber:</strong> Lelli, McGaugh &amp; Schombert (2016), AJ 152, 157; Li et al. (2020), ApJS 247, 31.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Hidrogen Netral (H I 21 cm) dan Pelacak Kinematika Piringan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan mengapa garis emisi H I 21 cm menjadi pelacak gravitasi terbaik di bagian luar galaksi spiral serta bagaimana melengkapinya dengan pelacak Hα dan CO di wilayah dalam.</p>
  <details>
  <summary><h3>A. Fisika Transisi Hiperfin H I 21 cm dan Hubungan Frekuensi–Kecepatan</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan hubungan antara pergeseran frekuensi garis hiperfin 21 cm dengan kecepatan garis pandang gas atomik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengonversi pergeseran frekuensi radio ke kecepatan Doppler radio dan optik secara akurat.</p>
  <h4>Poin bahasan</h4><p>Transisi spin paralel-antiparalel proton-elektron pada hidrogen netral menghasilkan frekuensi diam ν_0 = 1420,40575 MHz (λ_0 = 21,106 cm). Definisi kecepatan radio v_rad = c(ν_0 - ν)/ν_0 versus konvensi optik v_opt = c(ν_0 - ν)/ν dan koreksi relativistik pada v_sys besar.</p>
  <h4>Definisi &amp; notasi</h4><p>ν_0 = 1420,40575 MHz; λ_0 = 21,10612 cm; c = 299.792,458 km/s; Δv per MHz ≈ 211,06 km/s/MHz.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk galaksi dekat (v/c ≪ 1), gunakan v_rad = c(1 - ν/ν_0); untuk v &gt; 3.000 km/s konversikan ke v_opt atau relativistik agar selisih sistematik tidak bias.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika garis H I galaksi diamati pada ν = 1417,28 MHz, maka v_rad = 299.792,458 × (1420,40575 - 1417,28)/1420,40575 = 659,7 km/s. Latihan: Hitung selisih v_opt - v_rad untuk galaksi pada v_rad = 10.000 km/s.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas mekanika kuantum konstanta kopling hiperfin dari persamaan Dirac (domain Fisika Atom/Kuantum).</p>
  <h4>Keterkaitan</h4><p>Menyediakan sumbu spektral kecepatan pada kubus data H I yang diolah di Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Mencampur konvensi kecepatan radio dan optik dalam satu pemodelan kurva rotasi hibrida H I + Hα.</p>
  <p><strong>Sumber:</strong> Rohlfs &amp; Wilson (2004), Tools of Radio Astronomy; Lelli, McGaugh &amp; Schombert (2016), AJ 152, 157.</p>
  </details>
  <details>
  <summary><h3>B. Keunggulan Jangkauan Radial H I dibandingkan Pelacak Bintang</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara kuantitatif mengapa piringan H I memanjang jauh melampaui batas optik galaksi spiral.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan kedalaman potensial yang dijangkau H I, bintang, dan Hα pada galaksi spiral khas.</p>
  <h4>Poin bahasan</h4><p>Distribusi gas H I biasanya memanjang hingga 1,5–3,5 kali R_25 (pada NGC 3198 mencapai ~11 panjang skala piringan bintang). Selain itu, H I relatif bebas dari ekstingsi debu dan memiliki dispersi kecepatan termal/turbulen rendah (σ_gas ≈ 8–12 km/s) dibanding dispersi bintang (σ_star ≈ 30–100 km/s).</p>
  <h4>Definisi &amp; notasi</h4><p>R_HI (radius pada densitas permukaan Σ_HI = 1 M_sun/pc^2); R_25; rasio jangkauan R_HI/R_d.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan relasi skala massa-ukuran H I Broeils &amp; Rhee (1997) dan Lelli et al. (2016) log10(M_HI) ≈ 1,86 log10(D_HI) + 6,60 untuk memeriksa kewajaran jangkauan target.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada NGC 3198, panjang skala piringan bintang R_d ≈ 2,68 kpc, sedangkan kurva rotasi H I mencapai 30 kpc ≈ 11,2 R_d (di mana halo materi gelap mendominasi &gt;75% massa). Latihan: Bandingkan informasi potensial dari V(R) pada R = 2 R_d vs R = 10 R_d.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas fisika photodissociation region (PDR) atau transisi fase H I ke H_2 (domain Buku 28).</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar mengapa H I menjadi tulang punggung inferensi halo materi gelap di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan bahwa pada R &gt; R_25 kerapatan gas H I selalu cukup tinggi tanpa memperhitungkan batas sensitivitas kolom N_HI.</p>
  <p><strong>Sumber:</strong> van Albada et al. (1985), ApJ 295, 305; Broeils &amp; Rhee (1997), A&amp;A 324, 877; Lelli, McGaugh &amp; Schombert (2016), AJ 152, 157.</p>
  </details>
  <details>
  <summary><h3>C. Densitas Kolom N_HI, Kerapatan Permukaan Gas, dan Koreksi Helium</h3></summary>
  <p><strong>Catatan:</strong> Mengonversi fluks terintegrasi garis H I 21 cm menjadi densitas kolom atomik dan massa gas total galaksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung N_HI, Σ_gas(R), dan M_gas termasuk koreksi faktor helium dan logam berat.</p>
  <h4>Poin bahasan</h4><p>Dalam batas tipis optis (optically thin), N_HI(cm^-2) = 1,823 × 10^18 ∫ T_B dv (K km/s); massa total M_HI(M_sun) = 2,356 × 10^5 × d(Mpc)^2 × ∫ S_ν dv (Jy km/s); faktor koreksi helium primordial &amp; logam η_He = 1,33 sehingga Σ_gas = 1,33 Σ_HI dan M_gas = 1,33 M_HI.</p>
  <h4>Definisi &amp; notasi</h4><p>N_HI (cm^-2); T_B (K) suhu kecerahan; S_ν (Jy) rapat fluks; d (Mpc); η_He ≈ 1,33 (berasal dari X ≈ 0,75, Y ≈ 0,25).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur fluks terintegrasi per cincin radial; konversi ke Σ_HI (M_sun/pc^2) dengan faktor 1,2476 × 10^20 cm^-2 = 1 M_sun/pc^2, lalu kalikan 1,33 sebelum dimasukkan ke pemodelan potensial gas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika galaksi pada d = 10 Mpc memiliki fluks terintegrasi 100 Jy km/s, maka M_HI = 2,356 × 10^5 × 100 × 100 = 2,36 × 10^9 M_sun, dan M_gas (dengan He) ≈ 3,13 × 10^9 M_sun. Latihan: Konversi N_HI = 5 × 10^20 cm^-2 ke Σ_HI (M_sun/pc^2) dan Σ_gas.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas efek self-absorption H I optis tebal pada inti galaksi edge-on yang sangat padat.</p>
  <h4>Keterkaitan</h4><p>Profil Σ_gas(R) dari subbab ini langsung digunakan untuk menghitung V_gas(R) di Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Melupakan faktor 1,33 untuk helium sehingga meremehkan massa gas barionik sebesar ~25% pada galaksi katai kaya gas.</p>
  <p><strong>Sumber:</strong> Roberts &amp; Haynes (1994), ARA&amp;A 32, 115; Walter et al. (2008), AJ 136, 2563; Lelli, McGaugh &amp; Schombert (2016), AJ 152, 157.</p>
  </details>
  <details>
  <summary><h3>D. Pelacak Pelengkap di Wilayah Dalam: Hα Fabry–Perot, Slit, dan CO</h3></summary>
  <p><strong>Catatan:</strong> Menilai kapan kurva rotasi H I perlu digabungkan dengan data Hα atau CO untuk menghasilkan kurva hibrida beresolusi tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memadukan data H I resolusi rendah di luar dengan Hα/CO resolusi tinggi di pusat galaksi.</p>
  <h4>Poin bahasan</h4><p>Garis Hα (6562,8 Å) dan CO J=1–0 (115,27 GHz) melacak gas terionisasi dan molekuler pada resolusi 1&quot;–3&quot; di dalam R &lt; 5 kpc, jauh lebih tajam daripada berkas H I tradisional (10&quot;–30&quot;). Penggabungan keduanya membentuk kurva rotasi hibrida yang meniadakan beam smearing pada gradien dalam.</p>
  <h4>Definisi &amp; notasi</h4><p>λ_Hα = 6562,8 Å; ν_CO(1-0) = 115,271 GHz; FWHM berkas (arcsec); bobot penggabungan w_i = 1/σ_i^2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan keselarasan sistem koordinat, kecepatan sistemik v_sys, dan inklinasi i antara data H I dan Hα/CO; cek tumpang tindih pada radius transisi sebelum menggabungkan titik data.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada sampel SPARC (Lelli et al. 2016), 8 galaksi memakai kurva rotasi hibrida Hα Fabry-Perot + H I. Di zona tumpang tindih, selisih rata-rata V_Hα - V_HI harus &lt; σ_gas (~5–8 km/s). Latihan: Sebutkan dua risiko fisis jika Hα hanya diambil sepanjang satu celah (long-slit).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas spektroskopi bintang absorpsi (seperti Ca II triplet) yang dibahas singkat di Bab 8.</p>
  <h4>Keterkaitan</h4><p>Meningkatkan ketepatan kemiringan kurva rotasi dalam yang menentukan penaksiran maksimum disk dan slope inti halo (Bab 11).</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan data long-slit Hα yang salah posisi sudut (PA offset) dengan kurva H I 2D tanpa koreksi proyeksi cos θ.</p>
  <p><strong>Sumber:</strong> Swaters et al. (2009), A&amp;A 493, 871; Lelli, McGaugh &amp; Schombert (2016), AJ 152, 157.</p>
  </details>
  <details>
  <summary><h3>E. Asumsi Kesetimbangan Sirkular dan Gangguan Non-Sirkular</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi kapan kecepatan terukur gas H I menyimpang dari kecepatan sirkular murni v_c(R).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali tanda gangguan bar, lengan spiral, aliran masuk radial, dan gas ekstraplanar pada data H I.</p>
  <h4>Poin bahasan</h4><p>Pada piringan tipis setimbang, v_φ ≈ v_c. Namun potensi non-aksisimmetri (bar, lengan spiral kuat), angin bintang/supernova (superbubbles), dan gas ekstraplanar (lapisan halo lambat/lagging) menimbulkan komponen kecepatan radial v_R dan vertikal v_z.</p>
  <h4>Definisi &amp; notasi</h4><p>v_φ (azimutal), v_R (radial), v_z (vertikal); amplitudo gangguan harmonik m=1 (lopsidedness), m=2 (bar/oval).</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan dekomposisi Fourier bidang kecepatan sepanjang cincin azimut untuk mengukur suku c_1 (rotasi), s_1 (ekspansi/aliran radial), serta c_2, s_2 (oval/bar).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada galaksi NGC 3198, pengamatan HALOGAS mendeteksi komponen gas ekstraplanar dengan amplitudo vertikal/lag ~15 km/s di luar R = 510&quot;. Latihan: Mengapa gas yang jatuh radial (v_R &lt; 0) tampak jelas di sepanjang sumbu minor galaksi?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teori stabilitas dinamik bar atau pembentukan gas ekstraplanar secara hidrodinamik penuh.</p>
  <h4>Keterkaitan</h4><p>Menjadi syarat diagnostik penting sebelum menjalankan pemodelan tilted-ring simetris pada Bab 4 dan Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menafsirkan lekukan kurva rotasi lokal akibat aliran bar m=2 sebagai struktur cincin materi gelap eksotis.</p>
  <p><strong>Sumber:</strong> Schoenmakers, Franx &amp; de Zeeuw (1997), MNRAS 292, 349; Gentile et al. (2013), A&amp;A 554, A125.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Reduksi dan Interpretasi Kubus Data H I (RA–Dec–V)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan cara membaca, menapis, dan merangkum kubus data spektroskopi H I 3D siap pakai menjadi peta momen 0, 1, dan 2 serta diagram posisi–kecepatan.</p>
  <details>
  <summary><h3>A. Anatomi Kubus Data FITS (RA, Dec, V) dan Parameter Berkas</h3></summary>
  <p><strong>Catatan:</strong> Memahami struktur sumbu ruang-kecepatan dan metadata dasar dari kubus data interferometri H I yang telah dikalibrasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung jumlah kanal independen, resolusi linear fisik, dan batas derau RMS pada sebuah kubus data FITS.</p>
  <h4>Poin bahasan</h4><p>Dimensi (N_x, N_y, N_v); ukuran piksel (CDELT1, CDELT2) dan lebar kanal kecepatan Δv (CDELT3); parameter berkas sintesis (BMAJ, BMIN, BPA); faktor oversampling piksel per berkas Ω_beam = 1,1331 × BMAJ × BMIN.</p>
  <h4>Definisi &amp; notasi</h4><p>N_x, N_y (piksel); Δv (km/s); σ_RMS (Jy/beam atau mJy/beam); luas berkas Ω_beam (arcsec^2 atau piksel^2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Baca header FITS, hitung piksel per berkas (umumnya 3–5 piksel/FWHM), periksa apakah resolusi kecepatan memakai Hanning smoothing (lebar kanal efektif ≈ 2 Δv), dan ukur σ_RMS pada kanal kosong emisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika BMAJ = 15&quot;, BMIN = 12&quot;, dan ukuran piksel 3&quot;, maka Ω_beam = 1,1331 × 15 × 12 = 204 arcsec^2, atau 204 / 9 = 22,7 piksel per berkas. Latihan: Mengapa ketidakpastian fluks tidak boleh dibagi √(N_piksel) melainkan √(N_berkas)?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas proses imaging/CLEAN dari data visibilitas mentah (milik Buku 14).</p>
  <h4>Keterkaitan</h4><p>Menyediakan data masukan terstandar untuk pembuatan peta momen (Bab 3B–3C) dan fitting 3D (Bab 5).</p>
  <h4>Kesalahan umum</h4><p>Memperlakukan setiap piksel pada citra radio sebagai sampel statistik independen tanpa membagi dengan faktor berkas Ω_beam.</p>
  <p><strong>Sumber:</strong> Walter et al. (2008), AJ 136, 2563; de Blok et al. (2008), AJ 136, 2648.</p>
  </details>
  <details>
  <summary><h3>B. Penapisan Derau (Masking), S/N, dan Peta Momen 0 (Intensitas Terintegrasi)</h3></summary>
  <p><strong>Catatan:</strong> Membangun peta densitas permukaan H I bebas derau latar melalui teknik penapisan 3D adaptif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan smooth-and-clip masking dan menghitung peta momen 0 beserta ketidakpastiannya.</p>
  <h4>Poin bahasan</h4><p>Momen 0: M_0(x,y) = Δv Σ_k I_k(x,y) pada kanal yang lolos masker biner. Masker dibuat dengan menghaluskan kubus ke resolusi 2× lebih kasar, menerapkan ambang 3σ_smooth–4σ_smooth, lalu melebarkan (dilate) sedikit agar sayap emisi redup tidak terpotong.</p>
  <h4>Definisi &amp; notasi</h4><p>M_0 (Jy/beam · km/s); σ_M0 = σ_RMS Δv √N_k (untuk kanal independen di piksel tersebut).</p>
  <h4>Rumus &amp; prosedur</h4><p>Buat masker 3D pada kubus halus → buang pulau derau terisolasi di ruang-kecepatan → terapkan masker ke kubus resolusi penuh → integrasikan sepanjang sumbu kecepatan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika σ_RMS = 0,5 mJy/beam, Δv = 5 km/s, dan emisi terdeteksi di N_k = 16 kanal, maka σ_M0 = 0,5 × 5 × 4 = 10 mJy/beam · km/s. Latihan: Jelaskan bias negatif jika M_0 dihitung dengan memotong langsung piksel &lt; 3σ pada kubus penuh tanpa smoothing.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma pemrosesan citra umum atau pembelajaran mesin untuk segmentasi sumber besar.</p>
  <h4>Keterkaitan</h4><p>Peta M_0 digunakan langsung untuk mengukur profil radial Σ_HI(R) pada Bab 9B.</p>
  <h4>Kesalahan umum</h4><p>Mengintegrasikan seluruh rentang kanal tanpa masking sehingga derau termal menumpuk menjadi bias positif atau fluktuasi besar.</p>
  <p><strong>Sumber:</strong> Walter et al. (2008), AJ 136, 2563; Serra et al. (2015), MNRAS 448, 1922.</p>
  </details>
  <details>
  <summary><h3>C. Peta Momen 1 (Medan Kecepatan) dan Momen 2 (Dispersi Kecepatan)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan peta kecepatan rata-rata terbobot fluks dan lebar garis lokal serta membandingkannya dengan fit Gaussian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi pola spider diagram khas piringan berotasi dan membedakan momen 1 dari fit Gauss-Hermite.</p>
  <h4>Poin bahasan</h4><p>Momen 1: M_1(x,y) = Σ I_k v_k / Σ I_k; Momen 2: M_2(x,y) = √[Σ I_k (v_k - M_1)^2 / Σ I_k]. Untuk profil asimetris (akibat beam smearing atau gas ekstraplanar), momen 1 tergeser ke arah kecepatan sistemik v_sys dibanding puncak emisi sebenarnya.</p>
  <h4>Definisi &amp; notasi</h4><p>v_los (km/s); σ_los (km/s); v_sys (km/s); skewness h_3 pada deret Gauss-Hermite.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan peta momen 1 dengan peta kecepatan puncak (peak velocity) atau fit Gauss-Hermite h_3 (de Blok et al. 2008) untuk mendeteksi bias asimetri profil.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada profil miring di dekat inti galaksi, emisi berkekuatan 0,3 di sisi v_sys menarik M_1 sebesar ~15–25 km/s lebih rendah daripada puncak emisi rotasi. Latihan: Sketsakan bentuk kontur isovelositas spider diagram untuk kurva datar vs kurva benda tegar.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penurunan penuh deret polinomial Hermite orthogonal dalam ruang fungsi.</p>
  <h4>Keterkaitan</h4><p>Menjadi masukan utama bagi fitting tilted-ring 2D di Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan lebar garis M_2 mentah dengan dispersi termal murni σ_gas tanpa mengurangi kontribusi beam smearing.</p>
  <p><strong>Sumber:</strong> de Blok et al. (2008), AJ 136, 2648; Oh et al. (2011), AJ 141, 193.</p>
  </details>
  <details>
  <summary><h3>D. Diagram Posisi–Kecepatan (Position–Velocity / PV Diagram)</h3></summary>
  <p><strong>Catatan:</strong> Mengekstrak irisan 2D sepanjang sumbu mayor dan minor sebagai alat diagnostik visual paling jujur terhadap data 3D.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membaca tanda rotasi benda tegar, dataran rotasi, warp, dan komponen lag langsung dari diagram PV.</p>
  <h4>Poin bahasan</h4><p>Irisan PV sumbu mayor memetakan posisi sudut r sepanjang PA terhadap kecepatan garis pandang v_los; pada piringan tipis tanpa gangguan, tepi atas (envelope) dan puncak kontur langsung mendekati v_sys ± V(R) sin i. Irisan sumbu minor seharusnya datar pada v_sys.</p>
  <h4>Definisi &amp; notasi</h4><p>r (arcsec atau kpc sepanjang PA); v_los - v_sys (km/s); sudut posisi mayor PA (derajat, timur dari utara).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tumpangkan titik-titik kurva rotasi hasil model V_mod(R) sin i + v_sys di atas diagram PV sumbu mayor untuk menguji secara visual apakah model melewati punggungan (ridge) emisi sebenarnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika irisan PV sumbu minor menunjukkan gradien kemiringan 20 km/s dari satu sisi ke sisi lain, hal itu menandakan kesalahan PA atau aliran masuk/keluar radial yang kuat. Latihan: Tentukan tanda bias beam smearing pada diagram PV di R &lt; 2 FWHM.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan kubus 3D otomatis penuh (dibahas khusus pada Bab 5).</p>
  <h4>Keterkaitan</h4><p>Digunakan sebagai verifikasi visual wajib untuk seluruh hasil pemodelan Bab 4, 5, dan 16.</p>
  <h4>Kesalahan umum</h4><p>Hanya menampilkan grafik 1D V(R) tanpa memverifikasi kecocokannya pada diagram PV sumbu mayor dan minor.</p>
  <p><strong>Sumber:</strong> de Blok et al. (2008), AJ 136, 2648; Di Teodoro &amp; Fraternali (2015), MNRAS 451, 3021.</p>
  </details>
  <details>
  <summary><h3>E. Deteksi Profil Global Terintegrasi dan Pengukuran Lebar Garis W_20 / W_50</h3></summary>
  <p><strong>Catatan:</strong> Menghitung spektrum global H I terintegrasi dan mengekstrak lebar garis sebagai pembanding cepat untuk hubungan Tully–Fisher.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengukur profil tanduk ganda (double-horned profile), kecepatan sistemik v_sys, serta lebar garis W_20 dan W_50.</p>
  <h4>Poin bahasan</h4><p>Profil global S(v) = ∫∫ I(x,y,v) dΩ / Ω_beam. Piringan spiral dengan kurva rotasi datar menghasilkan profil tanduk ganda simetris. Lebar garis W_50 (pada 50% fluks puncak) dan W_20 (pada 20% fluks puncak) dikoreksi untuk resolusi instrumen, pelebaran turbulen, dan inklinasi: V_flat ≈ W_50^corr / (2 sin i).</p>
  <h4>Definisi &amp; notasi</h4><p>W_50, W_20 (km/s); v_sys ≈ 0,5 (v_low + v_high); koreksi instrumen Δv_inst.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan puncak sisi kiri dan kanan; ukur kecepatan pada 50% dan 20% puncak masing-masing; kurangi pelebaran turbulen/instrumen sebelum membagi 2 sin i.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Galaksi dengan W_50^corr = 285 km/s dan i = 71,5° (sin i = 0,948) memberi estimasi awal V_flat ≈ 285 / (2 × 0,948) = 150,3 km/s. Latihan: Jelaskan mengapa profil H I galaksi katai berkecepatan rendah sering berbentuk Gaussian tunggal alih-alih tanduk ganda.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas koreksi statistik bias Malmquist pada survei Tully-Fisher kosmologis.</p>
  <h4>Keterkaitan</h4><p>Memberi taksiran awal v_sys dan V_flat sebelum memulai fitting tilted-ring di Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan W_50 mentah pada spektrum ber-S/N rendah tanpa mengoreksi efek resolusi kecepatan dan turbulensi gas.</p>
  <p><strong>Sumber:</strong> Bottinelli et al. (1983), A&amp;A 118, 4; Tully &amp; Fisher (1977), A&amp;A 54, 661; Lelli et al. (2019), MNRAS 484, 3267.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Geometri Piringan dan Model Tilted-Ring 2D (Metode Begeman)</h2></summary>
<p><strong>Catatan:</strong> Bab ini memformalkan model cincin miring (tilted-ring) klasik untuk mengekstrak kurva rotasi dan parameter geometri radial dari peta kecepatan 2D.</p>
  <details>
  <summary><h3>A. Persamaan Proyeksi Cincin Miring pada Langit</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan persamaan transformasi dari koordinat bidang langit ke koordinat bidang piringan galaksi untuk setiap cincin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menulis hubungan v_los(x,y) terhadap V_rot(R), v_sys, pusat (x_0, y_0), posisi sudut PA(R), dan inklinasi i(R).</p>
  <h4>Poin bahasan</h4><p>Pada sistem koordinat bidang langit (x,y), sudut azimut θ di dalam bidang piringan memenuhi cos θ = [-(x-x_0) sin PA + (y-y_0) cos PA]/R dan sin θ = [-(x-x_0) cos PA - (y-y_0) sin PA]/(R cos i). Kecepatan garis pandang adalah v_los(x,y) = v_sys + V_rot(R) sin i cos θ + V_exp(R) sin i sin θ.</p>
  <h4>Definisi &amp; notasi</h4><p>x_0, y_0 (pusat kinematik); PA (position angle); i (inklinasi); θ (sudut azimut pada bidang galaksi); V_exp (komponen radial, sering diset 0 untuk rotasi murni).</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi bahwa saat θ = 0° (sumbu mayor), cos θ = 1 sehingga sensitivitas rotasi maksimum; saat θ = 90° (sumbu minor), cos θ = 0 sehingga v_los = v_sys.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika galaksi memiliki v_sys = 660 km/s, V_rot = 150 km/s, dan i = 71,5°, maka pada θ = 0° diperoleh v_los = 802,2 km/s, dan pada θ = 60° (cos θ = 0,5) diperoleh v_los = 731,1 km/s. Latihan: Turunkan bentuk v_los(x,y) saat terdapat V_exp = 10 km/s di sepanjang sumbu minor.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas transformasi rotasi Euler penuh untuk piringan dengan presesi tiga dimensi.</p>
  <h4>Keterkaitan</h4><p>Menjadi persamaan inti perangkat lunak ROTCUR dan algoritma fitting berulang pada Bab 4B–4E.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan sudut azimut bidang langit tanpa dibagi faktor cos i saat memproyeksikan titik ke bidang piringan.</p>
  <p><strong>Sumber:</strong> Begeman (1989), A&amp;A 223, 47; de Blok et al. (2008), AJ 136, 2648.</p>
  </details>
  <details>
  <summary><h3>B. Pembobotan Azimut |cos θ| dan Degenerasi V_rot sin i</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa piksel di dekat sumbu mayor diberi bobot lebih tinggi dan bagaimana mengatasi korelasi kuat antara V_rot dan sin i.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih fungsi bobot yang tepat serta mengenali kapan inklinasi tidak dapat ditentukan hanya dari peta kecepatan.</p>
  <h4>Poin bahasan</h4><p>Fungsi bobot standar w(θ) = |cos θ|^p (biasanya p = 1 atau p = 2) menekan pengaruh piksel di dekat sumbu minor yang tidak membawa informasi V_rot tetapi rentan terhadap gangguan radial. Di bagian dalam tempat kurva naik hampir linear (V_rot ∝ R), V_rot dan sin i berdegenerasi sempurna.</p>
  <h4>Definisi &amp; notasi</h4><p>w(θ) = |cos θ|^p; sudut eksklusi (free angle) di sekitar sumbu minor (biasanya ±15°–±20°).</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan pembobotan cos θ atau cos^2 θ; periksa matriks kovarians parameter V_rot dan i pada setiap cincin untuk mendeteksi korelasi tinggi (|r| &gt; 0,9).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk piksel pada θ = 80° (cos θ = 0,174), bobot |cos θ|^2 hanya 0,030 dibanding bobot 1,0 pada sumbu mayor. Latihan: Jelaskan mengapa pada kurva rotasi benda tegar sempurna (V = Ω R), kontur isovelositas berbentuk garis lurus sejajar sehingga i tak dapat dipecahkan secara kinematik.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas optimasi bobot non-linear dalam ruang visibilitas interferometri.</p>
  <h4>Keterkaitan</h4><p>Digunakan langsung dalam strategi fitting iteratif bertahap di Bab 4C.</p>
  <h4>Kesalahan umum</h4><p>Melakukan fitting V_rot dan i secara simultan bebas di setiap cincin dalam (benda tegar) sehingga menghasilkan lompatan inklinasi tak fisis.</p>
  <p><strong>Sumber:</strong> Begeman (1989), A&amp;A 223, 47; Oh et al. (2011), AJ 141, 193.</p>
  </details>
  <details>
  <summary><h3>C. Prosedur Fitting Iteratif Bertahap (ROTCUR Strategy)</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan urutan penguncian parameter yang baku agar solusi tilted-ring stabil dan tidak terjebak di minimum lokal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengeksekusi lima langkah iterasi ROTCUR dari estimasi awal fotometri menuju kurva rotasi final.</p>
  <h4>Poin bahasan</h4><p>Langkah 1: bebaskan seluruh parameter (x_0, y_0, v_sys, PA, i, V_rot) dengan tebakan awal fotometri. Langkah 2: tetapkan x_0, y_0, dan v_sys dari median cincin baik. Langkah 3: bebaskan PA, i, V_rot lalu haluskan kurva PA(R) untuk menghindari derau. Langkah 4: kunci PA(R), tentukan dan haluskan i(R). Langkah 5: kunci seluruh geometri, pecahkan V_rot(R) akhir.</p>
  <h4>Definisi &amp; notasi</h4><p>Lebar cincin ΔR ≈ 0,5–1,0 × FWHM berkas; estimasi awal (x_0, y_0) dari pusat massa optik/NIR.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu periksa apakah perubahan v_sys dan (x_0, y_0) yang dihasilkan memiliki residu simetris; simpan kurva geometri terhalus (biasanya polinomial orde rendah atau rata-rata konstan jika tak ada warp).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada NGC 3198 (Begeman 1989), v_sys ditemukan konstan di 660,0 ± 1,0 km/s, sementara inklinasi hanya bervariasi halus di sekitar 71,5° (meningkat sedikit di luar akibat warp minor). Latihan: Rancang urutan iterasi jika galaksi diketahui memiliki warp kuat di R &gt; R_25.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas fitting 3D penuh pada kubus data (dibahas pada Bab 5).</p>
  <h4>Keterkaitan</h4><p>Memberikan baseline 2D yang dibandingkan dengan hasil 3D-Barolo pada Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan semua 6 parameter bebas bersama-sama pada iterasi akhir sehingga derau inklinasi langsung disuntikkan ke dalam bentuk kurva V_rot(R).</p>
  <p><strong>Sumber:</strong> Begeman (1989), A&amp;A 223, 47; de Blok et al. (2008), AJ 136, 2648.</p>
  </details>
  <details>
  <summary><h3>D. Pemodelan Warp Piringan Luar (Variasi PA(R) dan i(R))</h3></summary>
  <p><strong>Catatan:</strong> Membedakan warp kinematik sejati dari gangguan non-sirkular atau kesalahan pusat galaksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali tanda warp geometris tipe-S dan tipe-U serta mengukurnya dengan kurva PA(R) dan i(R).</p>
  <h4>Poin bahasan</h4><p>Warp piringan luar muncul sebagai putaran sistematis garis node (pergeseran PA(R)) dan/atau perubahan kemiringan i(R) mulai dekat R_25. Pada peta momen 1, ini tampak sebagai lengkungan S pada sumbu mayor kinematik.</p>
  <h4>Definisi &amp; notasi</h4><p>ΔPA(R) = PA(R) - PA_in; Δi(R) = i(R) - i_in; kurva tipikal warp dimulai pada R ≈ R_25–1,5 R_25.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan PA(R) dan i(R) antara sisi mendekat dan sisi menjauh secara terpisah; warp geometris sejati bersifat simetris di kedua sisi, sedangkan lopsidedness atau interaksi sering asimetris.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Galaksi NGC 3198 memperlihatkan warp ringan dengan pergeseran inklinasi sekitar 3°–6° dan variasi PA kecil di bagian terluar R &gt; 20 kpc. Latihan: Jelaskan dampak kesalahan mengabaikan warp Δi = -10° pada R luar (dari 60° menjadi 50°) terhadap nilai V_rot yang disimpulkan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penyebab dinamik warp seperti torsi halo triaksial atau akresi gas miring (domain Buku 26/27).</p>
  <h4>Keterkaitan</h4><p>Diperlukan agar penurunan V_rot pada R luar tidak disalahartikan sebagai pemotongan halo materi gelap.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan i dan PA konstan di seluruh radius pada galaksi ber-warp kuat sehingga menghasilkan penurunan semu kurva rotasi (artificial Keplerian drop).</p>
  <p><strong>Sumber:</strong> Bosma (1981), AJ 86, 1791; Briggs (1990), ApJ 352, 15; Begeman (1989), A&amp;A 223, 47.</p>
  </details>
  <details>
  <summary><h3>E. Asimetri Sisi Mendekat vs Sisi Menjauh dan Estimasi Galat Kurva Rotasi</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan ketidakpastian statistik fit dengan selisih sistematis antar-belahan galaksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung galat total σ_V(R) yang realistis dengan memperhitungkan perbedaan sisi mendekat dan menjauh.</p>
  <h4>Poin bahasan</h4><p>Fit terpisah sisi mendekat V_app(R) dan sisi menjauh V_rec(R). Galat formal fit ROTCUR sering terlalu kecil (1–2 km/s) karena tidak menangkap asimetri fisik. Skema THINGS/SPARC mendefinisikan σ_V = √[σ_fit^2 + ((V_app - V_rec)/4)^2] atau memasukkan suku galat inklinasi.</p>
  <h4>Definisi &amp; notasi</h4><p>V_app(R), V_rec(R); ΔV_asym = |V_app - V_rec|; σ_fit; σ_V,tot.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan ROTCUR tiga kali (keduanya, sisi mendekat saja, sisi menjauh saja) dengan geometri terkunci; plot ketiga kurva bersama untuk menilai konsistensi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika σ_fit = 2,0 km/s, V_app = 142 km/s, dan V_rec = 154 km/s pada satu cincin, maka suku asimetri = |142 - 154|/4 = 3,0 km/s, sehingga σ_V,tot = √(4 + 9) = 3,6 km/s. Latihan: Mengapa ΔV_asym dibagi 4 (setara standar deviasi dua nilai ekstrem)?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas korelasi galat antar-cincin radial akibat lebar berkas (oversampling).</p>
  <h4>Keterkaitan</h4><p>Array σ_V(R) final ini digunakan sebagai bobot dalam chi-kuadrat dekomposisi massa di Bab 11–12.</p>
  <h4>Kesalahan umum</h4><p>Hanya memakai galat statistik formal dari fit piksel-per-piksel sehingga menghasilkan χ_ν^2 sangat besar meski model fisis sudah baik.</p>
  <p><strong>Sumber:</strong> de Blok et al. (2008), AJ 136, 2648; Swaters et al. (2009), A&amp;A 493, 871; Lelli, McGaugh &amp; Schombert (2016), AJ 152, 157.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Pemodelan Kubus 3D dan Koreksi Efek Instrumen (Beam Smearing)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas bagaimana efek resolusi spasial terbatas meratakan kurva rotasi 2D di pusat galaksi dan bagaimana pemodelan 3D (seperti 3D-Barolo dan TiRiFiC) mengatasinya.</p>
  <details>
  <summary><h3>A. Mekanisme Beam Smearing pada Gradien Kecepatan Dalam</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara fisis mengapa konvolusi dengan berkas teleskop menurunkan kemiringan kurva rotasi bagian dalam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memprediksi keparahan beam smearing dari rasio ukuran berkas terhadap panjang skala piringan.</p>
  <h4>Poin bahasan</h4><p>Berkas teleskop (PSF radio) mencampur emisi gas cepat pada radius lebih besar dengan emisi lambat atau nol di pusat galaksi. Akibatnya, peta momen 1 menjadi terlalu landai dan lebar garis momen 2 meningkat tajam secara artifisial di dalam R &lt; 2–3 FWHM berkas.</p>
  <h4>Definisi &amp; notasi</h4><p>R_beam (radius HWHM/FWHM berkas); rasio resolusi R_d / FWHM; pelebaran semu σ_bs.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung jumlah berkas independen per radius optik (R_opt / FWHM). Jika &lt; 5 berkas di seluruh diameter, koreksi 3D wajib dilakukan agar slope dalam halo materi gelap tidak terdistorsi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Galaksi dengan R_d = 2,0 kpc pada d = 15 Mpc (1&quot; = 72,7 pc) diamati dengan FWHM = 20&quot; (1,45 kpc) hanya memiliki R_d/FWHM ≈ 1,38 sehingga sangat rentan beam smearing di R &lt; 4 kpc. Latihan: Jelaskan mengapa beam smearing dapat membuat halo NFW yang runcing (cuspy) terlihat seperti halo berinti datar (cored).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik super-resolusi dekonvolusi optik atau interferometri VLBI.</p>
  <h4>Keterkaitan</h4><p>Menjadi motivasi langsung bagi penggunaan pemodelan kubus 3D pada Bab 5B–5C.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan inti halo materi gelap datar dari data 2D yang belum dikoreksi beam smearing.</p>
  <p><strong>Sumber:</strong> Swaters et al. (2000), ApJ 531, L107; de Blok &amp; McGaugh (1997), MNRAS 290, 533; Di Teodoro &amp; Fraternali (2015), MNRAS 451, 3021.</p>
  </details>
  <details>
  <summary><h3>B. Algoritma Pemodelan Cincin Miring 3D (3D-Barolo)</h3></summary>
  <p><strong>Catatan:</strong> Memahami cara kerja konstruksi kubus model 6D→3D untuk langsung membandingkan data terhadap observasi terkonvolusi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang konfigurasi dasar dan menginterpretasi luaran 3D-Barolo pada data beresolusi rendah maupun tinggi.</p>
  <h4>Poin bahasan</h4><p>Berbeda dari 2D ROTCUR yang bekerja pada peta momen, 3D-Barolo mensimulasikan partikel gas pada cincin konsentris dengan ketebalan berhingga z_0, memproyeksikannya menjadi kubus (RA, Dec, V), mengonvolusi setiap kanal dengan PSF berkas teleskop, lalu meminimalkan residu langsung di ruang 3D.</p>
  <h4>Definisi &amp; notasi</h4><p>Ketebalan piringan z_0; dispersi intrinsik σ_gas; fungsi residu |M - O| (L1 norm); normalisasi fluks cincin lokal atau azimut.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan dua tahap: (1) estimasi awal parameter geometri; (2) kunci PA dan i terhalus lalu optimalkan V_rot dan σ_gas secara simultan pada tiap cincin.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada simulasi Di Teodoro &amp; Fraternali (2015), galaksi yang hanya memiliki 3 elemen resolusi melintasi diameternya masih dapat dipulihkan kurva rotasinya dengan akurasi ~5–10% oleh 3D-Barolo, sementara metode 2D meleset &gt;30% di bagian dalam. Latihan: Sebutkan dua keuntungan meminimalkan |M - O| dibanding (M - O)^2 pada data ber-S/N rendah.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas arsitektur kode C++ internal atau paralelisasi OpenMP di balik perangkat lunak.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan hasil 2D Bab 4 dengan menangani efek PSF secara maju (forward modeling).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan efek ketebalan piringan z_0 saat memodelkan galaksi berinklinasi sangat tinggi (i &gt; 82°).</p>
  <p><strong>Sumber:</strong> Di Teodoro &amp; Fraternali (2015), MNRAS 451, 3021; Józsa et al. (2007), A&amp;A 468, 731.</p>
  </details>
  <details>
  <summary><h3>C. Pengaruh Ketebalan Piringan, Warp Kompleks, dan Gas Ekstraplanar (TiRiFiC)</h3></summary>
  <p><strong>Catatan:</strong> Menangani kasus khusus di mana model cincin tipis sederhana tidak lagi memadai untuk menjelaskan seluruh emisi kubus data.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan tanda ketebalan skala z_0 dan lapisan gas ekstraplanar pada galaksi edge-on atau hampir edge-on.</p>
  <h4>Poin bahasan</h4><p>Pada i &gt; 80°, satu garis pandang menembus rentang radius R yang lebar sehingga menciptakan profil ganda atau ekor kecepatan rendah. Perangkat lunak seperti TiRiFiC memungkinkan penambahan komponen lapisan kedua (thick disk/halo gas) yang berotasi lebih lambat (lagging) dengan amplitudo gradien vertikal dV/dz.</p>
  <h4>Definisi &amp; notasi</h4><p>Tinggi skala gas z_0 (kpc atau arcsec); gradien kecepatan vertikal dV/dz (km/s/kpc).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan kubus model piringan tipis satu lapis dengan model dua lapis pada kanal dekat kecepatan sistemik v_sys dan diagram PV sumbu minor/mayor.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Lapisan gas ekstraplanar tipikal pada galaksi spiral besar memiliki gradien vertikal dV/dz ≈ -10 hingga -20 km/s/kpc di luar bidang tengah. Latihan: Jelaskan mengapa pada galaksi edge-on murni (i = 90°), metode envelope tracing lebih sering dipakai daripada momen 1.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas mekanisme air mancur galaksi (galactic fountain) sebagai asal fisis gas ekstraplanar.</p>
  <h4>Keterkaitan</h4><p>Melengkapi cakupan kasus geometris ekstrem selain inklinasi ideal 50°–80°.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan model piringan tipis satu lapis pada kubus edge-on sehingga V_rot(R) yang diturunkan terlalu rendah di seluruh radius.</p>
  <p><strong>Sumber:</strong> Józsa et al. (2007), A&amp;A 468, 731; Gentile et al. (2013), A&amp;A 554, A125.</p>
  </details>
  <details>
  <summary><h3>D. Koreksi Drift Asimetris (Asymmetric Drift Correction)</h3></summary>
  <p><strong>Catatan:</strong> Mengubah kecepatan rotasi teramati gas V_rot(R) menjadi kecepatan sirkular gravitasi sejati V_c(R) saat tekanan gas tidak lagi dapat diabaikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan persamaan asymmetric drift untuk galaksi katai atau wilayah luar dengan σ_gas sebanding V_rot.</p>
  <h4>Poin bahasan</h4><p>Dari persamaan kesetimbangan radial hidrostatik/Jeans: V_c^2(R) = V_rot^2(R) + V_AD^2(R), dengan V_AD^2 = -R σ_gas^2 [∂ln(Σ_gas)/∂R + 2 ∂ln(σ_gas)/∂R] (untuk ketebalan konstan).</p>
  <h4>Definisi &amp; notasi</h4><p>V_c (kecepatan sirkular potensial); V_rot (rotasi gas teramati); V_AD (suku koreksi asymmetric drift); Σ_gas(R) dan σ_gas(R).</p>
  <h4>Rumus &amp; prosedur</h4><p>Haluskan profil Σ_gas(R) dan σ_gas(R) sebelum mengambil turunan numerik logaritmik terhadap R agar derau data tidak meledak menjadi lonjakan V_AD tak fisis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika V_rot = 30 km/s, σ_gas = 9 km/s, dan ∂ln(Σ_gas)/∂ln R = -2,0 (σ_gas konstan), maka V_AD^2 = -81 × (-2,0) = 162 (km/s)^2, sehingga V_c = √(900 + 162) = 32,6 km/s (+8,6%). Latihan: Hitung pengaruh V_AD pada spiral besar dengan V_rot = 200 km/s dan σ_gas = 10 km/s untuk kemiringan yang sama.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas koreksi asymmetric drift untuk populasi bintang panas (dibahas singkat pada konteks perbandingan di Bab 8).</p>
  <h4>Keterkaitan</h4><p>Menjamin bahwa V_c(R) yang dimasukkan ke persamaan Poisson pada Bab 9–11 murni mewakili potensi gravitasi.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan data mentah tanpa smoothing saat menghitung turunan d ln Σ_gas/d ln R sehingga menghasilkan nilai V_AD^2 negatif yang tidak fisis.</p>
  <p><strong>Sumber:</strong> Bureau &amp; Carignan (2002), AJ 123, 1316; Oh et al. (2011), AJ 141, 193; Lelli, McGaugh &amp; Schombert (2016), AJ 152, 157.</p>
  </details>
  <details>
  <summary><h3>E. Validasi Peta Residu 3D dan Diagram Posisi–Kecepatan Model vs Data</h3></summary>
  <p><strong>Catatan:</strong> Menyusun protokol verifikasi visual dan statistik wajib sebelum mengunci kurva rotasi final untuk dekomposisi massa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendiagnosis kesalahan inklinasi, PA, v_sys, dan profil vertikal langsung dari peta kanal residu dan PV overlay.</p>
  <h4>Poin bahasan</h4><p>Pemeriksaan dilakukan melalui tiga produk: (1) kontur kanal demi kanal data vs model; (2) diagram PV sumbu mayor dan minor dengan overlay V_mod sin i; (3) peta residu momen 1 (Data - Model). Kesalahan PA tampak sebagai pola dipole sepanjang sumbu minor; kesalahan v_sys tampak sebagai bias seragam positif/negatif.</p>
  <h4>Definisi &amp; notasi</h4><p>Residu kanal ΔI = I_data - I_model; residu kecepatan Δv = M_1,data - M_1,model; standar deviasi residu σ_res.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur σ_res pada peta residu momen 1 (target: mendekati σ_gas/√N); pastikan tidak ada kontur residu sistematis &gt; 3σ yang tersisa di sepanjang sumbu mayor maupun minor.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pola kuadran berselang-seling (+/-/+/-) pada peta residu kecepatan merupakan tanda klasik kesalahan PA atau aliran radial bar (m=2). Latihan: Buat tabel kunci diagnostik untuk membedakan residu akibat kesalahan v_sys, PA, i, dan pusat (x_0, y_0).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik inspeksi residu dekomposisi fotometri 2D (dibahas khusus di Bab 7).</p>
  <h4>Keterkaitan</h4><p>Menutup blok akuisisi kinematika (Bab 2–5) dan menyerahkan array V_c(R) tervalidasi ke blok dekomposisi massa.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan kurva rotasi akhir tanpa melampirkan overlay PV atau peta kanal sebagai bukti kecocokan 3D.</p>
  <p><strong>Sumber:</strong> Di Teodoro &amp; Fraternali (2015), MNRAS 451, 3021; de Blok et al. (2008), AJ 136, 2648.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Pengenalan Pola Kurva Rotasi dan Fit Empiris Parametrik</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengklasifikasikan bentuk kurva rotasi spiral dan memperkenalkan fungsi parametrik empiris untuk meringkas gradien dalam dan kecepatan dataran asimtotik.</p>
  <details>
  <summary><h3>A. Taksonomi Bentuk Kurva Rotasi (Naik, Datar, dan Sedikit Menurun)</h3></summary>
  <p><strong>Catatan:</strong> Mengaitkan bentuk kualitatif kurva rotasi dengan tipe morfologi Hubble dan kerapatan permukaan bintang pusat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memprediksi apakah sebuah galaksi memiliki kurva naik lambat, datar cepat, atau menurun ringan dari sifat fotometrinya.</p>
  <h4>Poin bahasan</h4><p>Galaksi tipe awal masif/ber-bulge besar (Sa–Sb) menunjukkan kenaikan curam cepat lalu mendatar atau sedikit menurun (declining); spiral tipe menengah (Sc) mendatar halus di V_flat; galaksi katai dan LSB (Sd–Im) menunjukkan kenaikan lambat hampir linear (solid-body) hingga radius terukur terakhir.</p>
  <h4>Definisi &amp; notasi</h4><p>Gradien awal (dV/dR)_0; V_max; V_flat; rasio V_last / V_max.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan kurva ternormalisasi (V/V_flat vs R/R_d) untuk mengelompokkan galaksi ke dalam rezim dominasi bulge, piringan masif, atau halo LSB.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada sampel SPARC, galaksi HSB masif seperti UGC 2953 memperlihatkan puncak awal tinggi lalu sedikit menurun ke V_flat, sedangkan galaksi LSB seperti DDO 154 terus naik lambat hingga ~50 km/s. Latihan: Jelaskan hubungan empiris ini dengan hukum Renzo (Bab 6E).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan teoretis mengapa galaksi memiliki hubungan konsentrasi-massa tertentu.</p>
  <h4>Keterkaitan</h4><p>Menjembatani data kurva rotasi Bab 5 ke parameterisasi empiris Bab 6B–6D.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan setiap galaksi spiral selalu memiliki puncak tajam atau selalu datar sempurna sejak R = 1 kpc.</p>
  <p><strong>Sumber:</strong> Casertano &amp; van Gorkom (1991), AJ 101, 1231; Noordermeer et al. (2007), MNRAS 376, 1513; Lelli, McGaugh &amp; Schombert (2016), AJ 152, 157.</p>
  </details>
  <details>
  <summary><h3>B. Fungsi Empiris Arctangent, Hyperbolic Tangent, dan Courteau</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan fungsi parametrik halus yang biasa dipakai untuk memodelkan bentuk kurva rotasi satu dimensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyesuaikan dan menafsirkan parameter skala transisi R_t dan kecepatan asimtotik V_c dari tiga fungsi empiris populer.</p>
  <h4>Poin bahasan</h4><p>Model arctangent: V(R) = (2/π) V_a arctan(R/R_t); model tanh: V(R) = V_a tanh(R/R_t); model Courteau multi-parameter: V(R) = V_0 + V_c [(1 + R_t/R)^β / (1 + (R_t/R)^γ)^(1/γ)].</p>
  <h4>Definisi &amp; notasi</h4><p>V_a / V_c (kecepatan asimtotik); R_t (radius transisi); β (kemiringan luar); γ (ketajaman belokan lutut).</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan regresi non-linear terbobot (1/σ_V^2) untuk menentukan R_t dan V_a; periksa apakah parameter β ≠ 0 diperlukan untuk menangkap kurva yang terus naik atau sedikit turun.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk model arctangent dengan V_a = 160 km/s dan R_t = 2,0 kpc, diperoleh V(2 kpc) = 80 km/s dan V(10 kpc) = 139,9 km/s (mencapai 87,4% nilai asimtotik). Latihan: Bandingkan nilai V/V_a pada R/R_t = 2 untuk fungsi arctan dan tanh.</p>
  <h4>Batas Cakupan</h4><p>Menekankan bahwa parameter R_t dan V_a bersifat deskriptif empiris, bukan langsung parameter massa halo fisik.</p>
  <h4>Keterkaitan</h4><p>Digunakan sebagai fungsi tebakan awal dan pembandingan cepat di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan bahwa kecepatan asimtotik V_a selalu sama dengan V_flat teramati tanpa memeriksa apakah galaksi sudah benar-benar mencapai dataran.</p>
  <p><strong>Sumber:</strong> Courteau (1997), AJ 114, 2402; Lelli et al. (2019), MNRAS 484, 3267.</p>
  </details>
  <details>
  <summary><h3>C. Definisi Operasional Kecepatan Datar (V_flat)</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan algoritma baku yang dapat direproduksi untuk mendefinisikan V_flat dari kurva rotasi terdiskretisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung V_flat dan mengklasifikasikan apakah sebuah galaksi benar-benar memiliki bagian datar (flat part).</p>
  <h4>Poin bahasan</h4><p>Algoritma Lelli et al. (2016/2019): mulai dari tiga titik terluar kurva rotasi dan hitung rata-ratanya; tambahkan titik lebih dalam selama deviasi relatif |V_i - V_mean|/V_mean ≤ 5%. Jika syarat ini terpenuhi minimal pada tiga titik terluar, V_flat adalah rata-rata terbobotnya; jika tidak, galaksi tidak diberi nilai V_flat.</p>
  <h4>Definisi &amp; notasi</h4><p>V_flat (km/s); ambang kedataran Δ = 5%; himpunan titik terluar {R_N, R_{N-1}, ...}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji kriteria 5% secara iteratif dari luar ke dalam; laporkan ketidakpastian V_flat yang mencakup dispersi titik dalam bagian datar dan galat inklinasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Lima titik terluar suatu galaksi adalah 148, 151, 150, 149, dan 152 km/s; rata-ratanya 150,0 km/s dan seluruh deviasi ≤ 1,33% (&lt; 5%), sehingga V_flat = 150,0 km/s sah. Latihan: Tentukan apakah galaksi dengan titik terluar 40, 48, 55, 62 km/s memenuhi kriteria V_flat.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas koreksi bias seleksi sampel untuk survei hubungan Tully-Fisher.</p>
  <h4>Keterkaitan</h4><p>Menjadi sumbu kecepatan utama pada Baryonic Tully–Fisher Relation (BTFR) di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan V_max pada puncak bulge bagian dalam sebagai pengganti V_flat sehingga menimbulkan bias besar pada BTFR.</p>
  <p><strong>Sumber:</strong> Lelli, McGaugh &amp; Schombert (2016), AJ 152, 157; Lelli et al. (2019), MNRAS 484, 3267.</p>
  </details>
  <details>
  <summary><h3>D. Model Universal Rotation Curve (URC) Persic, Salucci &amp; Stel</h3></summary>
  <p><strong>Catatan:</strong> Menilai konsep kurva rotasi universal sebagai fungsi dari luminositas total galaksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan kurva rotasi individual terhadap prediksi parametrik URC berdasarkan luminositas absolut.</p>
  <h4>Poin bahasan</h4><p>URC (Persic, Salucci &amp; Stel 1996) menyatakan bahwa bentuk ternormalisasi V(R/R_opt)/V(R_opt) bervariasi secara kontinu terhadap luminositas B-band: galaksi redup didominasi suku halo menanjak, galaksi terang didominasi suku piringan Freeman dan halo lemah.</p>
  <h4>Definisi &amp; notasi</h4><p>R_opt = 3,2 R_d; rasio luminositas λ = L/L_*; parameter bentuk β(L).</p>
  <h4>Rumus &amp; prosedur</h4><p>Normalisasi radius terhadap R_opt dan kecepatan terhadap V(R_opt), lalu bandingkan dengan lengkung URC untuk menguji deviasi fitur lokal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Galaksi terang (L ≈ 5 L_*) cenderung memiliki kemiringan luar sedikit negatif dalam URC, sedangkan galaksi redup (L ≈ 0,05 L_*) menunjukkan kemiringan luar positif tajam. Latihan: Sebutkan satu kelemahan utama URC pada galaksi LSB yang sangat bervariasi kerapatan permukaannya.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengadopsi URC sebagai pengganti dekomposisi massa individual berbasis fotometri 3,6 μm.</p>
  <h4>Keterkaitan</h4><p>Membantu kontekstualisasi lintas morfologi di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menganggap URC mampu menjelaskan lekukan lokal akibat spiral atau bulge tanpa melihat profil cahaya galaksi itu sendiri.</p>
  <p><strong>Sumber:</strong> Persic, Salucci &amp; Stel (1996), MNRAS 281, 27; Salucci et al. (2007), MNRAS 378, 41.</p>
  </details>
  <details>
  <summary><h3>E. Aturan Renzo (Korespondensi Fitur Cahaya dan Kecepatan)</h3></summary>
  <p><strong>Catatan:</strong> Memahami bukti empiris kuat bahwa fitur di profil kecerahan permukaan tercemin langsung pada kurva rotasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendeteksi pasangan bump/wiggle antara profil μ(R) dan V_obs(R) sebagai uji kemaksimuman barionik lokal.</p>
  <h4>Poin bahasan</h4><p>Aturan Renzo (Sancisi 2004): &#x27;Untuk setiap fitur dalam profil luminositas, terdapat fitur yang berkorespondensi dalam kurva rotasi, dan sebaliknya.&#x27; Ini menunjukkan bahwa barion berkontribusi signifikan di radius tempat fitur terjadi atau sangat terkopel dengan distribusi massa total.</p>
  <h4>Definisi &amp; notasi</h4><p>Fitur radial Δμ(R) dan respons ΔV(R); lokasi radius fitur R_feat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Plot profil kecerahan permukaan (dibalik) sejajar terhadap kurva rotasi pada sumbu R yang sama; identifikasi lekukan tajam pada radius bulge, cincin, atau batas tepi piringan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada galaksi NGC 1560 atau NGC 6946, lekukan kecil di profil cahaya berkorespondensi satu-ke-satu dengan lonjakan atau cekungan 5–15 km/s pada kurva rotasi. Latihan: Mengapa aturan Renzo menantang model halo materi gelap yang sama sekali tidak peka terhadap distribusi barion?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas mekanisme umpan balik supernova/coupling hidro-kosmologis secara simulasi.</p>
  <h4>Keterkaitan</h4><p>Menjadi petunjuk kualitatif sebelum melakukan analisis maksimum disk (Bab 10) dan uji RAR (Bab 14).</p>
  <h4>Kesalahan umum</h4><p>Menghaluskan fitur nyata di kurva rotasi dengan fungsi empiris kaku sehingga menghapus sinyal fisik aturan Renzo.</p>
  <p><strong>Sumber:</strong> Sancisi (2004), IAU Symp. 220, 233; Lelli, McGaugh &amp; Schombert (2016), AJ 152, 157.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Fotometri Permukaan dan Pemodelan Distribusi Cahaya Bintang</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan pengukuran profil kecerahan permukaan bintang dari citra optik/NIR (khususnya pita Spitzer 3,6 μm) dan dekomposisi struktur bulge–piringan.</p>
  <details>
  <summary><h3>A. Keunggulan Fotometri Inframerah Dekat (3,6 μm) untuk Menaksir Massa Bintang</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa pita inframerah dekat jauh lebih unggul daripada pita optik biru (B/V) dalam memetakan distribusi massa bintang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan tingkat ekstingsi debu dan variasi rasio massa-terhadap-cahaya (Υ_star) pada pita B, R, K, dan 3,6 μm.</p>
  <h4>Poin bahasan</h4><p>Pita optik B sangat dipengaruhi bintang muda masif berumur pendek dan serapan debu, menghasilkan rentang Υ_star selebar ~10×. Sebaliknya, pita 3,6 μm (Spitzer IRAC1) didominasi bintang raksasa tua yang menyusun sebagian besar massa bintang, hampir kebal debu, dan memiliki variasi Υ_star^[3.6] jauh lebih sempit (~0,5 M_sun/L_sun).</p>
  <h4>Definisi &amp; notasi</h4><p>Υ_star^[3.6] (M_sun/L_sun pada 3,6 μm); luminositas Surya absolut M_sun^[3.6] ≈ 3,24 mag (Vega); ekstingsi A_3.6 ≈ 0,06 A_V.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih citra 3,6 μm (atau K_s/WISE W1 jika tidak tersedia) untuk membangun profil densitas permukaan bintang sebelum dekomposisi massa.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Galaksi spiral yang tampak tidak teratur di pita B akibat jalur debu sering tampak memiliki piringan eksponensial sangat mulus di pita 3,6 μm. Latihan: Jelaskan sumber kontaminasi utama non-bintang di pita 3,6 μm (debu panas/PAH 3,3 μm).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kalibrasi detektor astronomi inframerah ruang angkasa secara teknis.</p>
  <h4>Keterkaitan</h4><p>Menyediakan profil cahaya terkalibrasi bagi dekomposisi bulge-disk di Bab 7C dan konversi massa di Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan citra pita B atau Hα sebagai proksi langsung distribusi massa bintang sehingga menimbulkan puncak semu akibat wilayah pembentukan bintang.</p>
  <p><strong>Sumber:</strong> Lelli, McGaugh &amp; Schombert (2016), AJ 152, 157; Meidt et al. (2014), ApJ 788, 144.</p>
  </details>
  <details>
  <summary><h3>B. Fit Elips Isofot dan Ekstraksi Profil Kecerahan Permukaan μ(R)</h3></summary>
  <p><strong>Catatan:</strong> Mengekstrak profil radial cahaya galaksi dari citra 2D dengan mengoreksi latar belakang langit, bintang depan, dan inklinasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan fitting elips isofot (metode Jedrzejewski) dan mengonversi magnitudo per detik busur kuadrat ke L_sun/pc^2.</p>
  <h4>Poin bahasan</h4><p>Pengukuran fluks rata-rata azimut sepanjang elips konsentris (menghindari bintang latar depan lewat masking). Konversi luminositas permukaan: Σ_L (L_sun/pc^2) = 10^[-0,4 (μ - M_sun - 21,572)]. Koreksi proyeksi piringan tipis optis tipis: Σ_L,face-on = Σ_L,obs × cos i.</p>
  <h4>Definisi &amp; notasi</h4><p>μ (mag/arcsec^2); Σ_L (L_sun/pc^2); faktor konstanta magnitudo-ke-pc^2 = 21,572; cos i.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan pengurangan langit lokal → tutup bintang depan &amp; galaksi latar → jalankan ellipse fitting → konversi μ(R) ke Σ_L(R) dengan koreksi proyeksi cos i dan ekstingsi galaksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk μ^[3.6] = 20,0 mag/arcsec^2 dengan M_sun^[3.6] = 3,24 mag, maka log10(Σ_L) = -0,4(20,0 - 3,24 - 21,572) = 1,9248, sehingga Σ_L = 84,1 L_sun/pc^2. Latihan: Jika i = 60° (cos i = 0,5), berapakah nilai Σ_L,face-on?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas fotometri multi-objek berkerumun di inti gugus bola.</p>
  <h4>Keterkaitan</h4><p>Menghasilkan tabel numerik (R, Σ_L(R)) yang digunakan pada integrasi numerik Casertano (Bab 9).</p>
  <h4>Kesalahan umum</h4><p>Mengalikan Σ_L dengan cos i dua kali atau melupakan koreksi magnitudo absolut Matahari pada filter yang digunakan.</p>
  <p><strong>Sumber:</strong> Jedrzejewski (1987), MNRAS 226, 747; Schombert &amp; McGaugh (2014), PASA 31, e011.</p>
  </details>
  <details>
  <summary><h3>C. Dekomposisi Bulge–Piringan (Sérsic + Eksponensial)</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan komponen sferoid pusat (bulge) dari komponen pipih (piringan) karena keduanya memiliki geometri potensial berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memodelkan profil radial 1D maupun 2D sebagai jumlahan piringan eksponensial dan bulge Sérsic.</p>
  <h4>Poin bahasan</h4><p>Piringan eksponensial (Freeman 1970): I_d(R) = I_0 exp(-R/R_d). Bulge Sérsic: I_b(R) = I_e exp{-b_n [(R/R_e)^(1/n) - 1]}, dengan n = 1 (pseudo-bulge eksponensial) hingga n = 4 (bulge de Vaucouleurs klasik).</p>
  <h4>Definisi &amp; notasi</h4><p>R_d (panjang skala piringan); R_e (radius efektif bulge); n (indeks Sérsic); b_n ≈ 1,9992 n - 0,3271; rasio bulge-to-total B/T.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji dulu model satu komponen (piringan murni); tambahkan komponen bulge Sérsic hanya jika residu pusat menunjukkan kelebihan cahaya signifikan; laporkan rasio B/T serta geometri masing-masing.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Galaksi dengan R_d = 3,0 kpc dan I_0 = 200 L_sun/pc^2 memiliki luminositas piringan total L_d = 2π I_0 R_d^2 = 2π × 200 × 9 × 10^6 = 1,13 × 10^10 L_sun. Latihan: Mengapa bulge sferis menghasilkan puncak kecepatan lebih tinggi di R kecil dibanding piringan tipis bermassa sama?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan struktur halus bar 2D penuh dengan Fourier modes di GALFIT.</p>
  <h4>Keterkaitan</h4><p>Profil terpisah Σ_bulge(R) dan Σ_disk(R) diperlukan di Bab 8 dan Bab 9 untuk menetapkan Υ_bulge vs Υ_disk.</p>
  <h4>Kesalahan umum</h4><p>Memperlakukan bulge yang hampir bulat sebagai piringan datar sehingga menurunkan kecepatan puncak pusat dan mengganggu penentuan Υ_star.</p>
  <p><strong>Sumber:</strong> Freeman (1970), ApJ 160, 811; Peng et al. (2010), AJ 139, 2097; Lelli, McGaugh &amp; Schombert (2016), AJ 152, 157.</p>
  </details>
  <details>
  <summary><h3>D. Koreksi Ketebalan Piringan Vertikal (Profil z_0)</h3></summary>
  <p><strong>Catatan:</strong> Memperhitungkan ketebalan piringan bintang berhingga yang sedikit melemahkan gaya gravitasi radial di bidang tengah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih profil kepadatan vertikal yang sesuai (eksponensial atau sech^2) dan mengestimasi rasio ketebalan q_0 = z_0/R_d.</p>
  <h4>Poin bahasan</h4><p>Profil vertikal eksponensial ρ(R,z) = Σ(R)/(2 z_0) exp(-|z|/z_0) atau isotermal sech^2: ρ(R,z) = Σ(R)/(2 z_0) sech^2(z/z_0). Hubungan empiris ketebalan piringan spiral: z_0 ≈ 0,196 R_d^0,633 (Bershady et al. 2010) atau pendekatan praktis z_0 ≈ 0,1 R_d–0,2 R_d.</p>
  <h4>Definisi &amp; notasi</h4><p>z_0 (tinggi skala vertikal); rasio aspek q_0 = z_0 / R_d.</p>
  <h4>Rumus &amp; prosedur</h4><p>Masukkan profil vertikal sebagai kernel ketebalan pada integrasi potensial Casertano (Bab 9C) untuk mencegah puncak V_disk yang sedikit terlalu tajam.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Piringan tebal dengan z_0/R_d = 0,2 menurunkan puncak kecepatan V_disk sebesar ~5–8% dibanding piringan tipis tak terhingga (z_0 = 0). Latihan: Jelaskan mengapa efek ketebalan paling penting pada R &lt; R_d dan hampir lenyap pada R &gt; 3 R_d.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan dinamik flare vertikal piringan luar secara hidrostatik.</p>
  <h4>Keterkaitan</h4><p>Digunakan langsung sebagai parameter masukan kode integrasi potensial gravitasi di Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus piringan tipis nol (Freeman) pada galaksi edge-on yang jelas memiliki tebal skala besar.</p>
  <p><strong>Sumber:</strong> Casertano (1983), MNRAS 203, 735; Bershady et al. (2010), ApJ 716, 198.</p>
  </details>
  <details>
  <summary><h3>E. Pengaruh Debu, Sisa Emisi PAH, dan Ketidakpastian Fotometri Luar</h3></summary>
  <p><strong>Catatan:</strong> Menilai kesalahan sistematik pada profil cahaya luar akibat pemotongan latar langit dan kontaminasi debu pada panjang gelombang berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung sensitivitas magnitudo luar terhadap galat penentuan langit sebesar 1%.</p>
  <h4>Poin bahasan</h4><p>Pada radius luar tempat kecerahan permukaan galaksi jatuh jauh di bawah kecerahan langit (μ_gal &gt; μ_sky + 4), galat kecil δI_sky pada pengurangan langit menimbulkan pembelokan artifisial profil eksponensial (truncation atau upturn palsu).</p>
  <h4>Definisi &amp; notasi</h4><p>δI_sky / I_sky; radius pemotongan (truncation radius) R_trunc; ekstingsi internal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur distribusi nilai langit di beberapa kotak kosong yang terdistribusi acak di sekeliling galaksi; rambatkan deviasi standarnya sebagai pita galat pada ekor μ(R).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika langit lokal memiliki kesalahan pengurangan 0,5%, profil di batas μ = μ_sky + 5 (1% dari langit) akan meleset sebesar 50% dalam fluks linear (±0,4–0,7 mag). Latihan: Jelaskan bagaimana galat truncating berlebih di pita optik memengaruhi estimasi V_disk(R) di R &gt; 4 R_d.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan transfer radiatif debu 3D penuh (domain Buku 28).</p>
  <h4>Keterkaitan</h4><p>Menjamin bahwa kurva Σ_star(R) yang dipakai untuk perhitungan potensial di Bab 9 bebas dari bias pemotongan langit.</p>
  <h4>Kesalahan umum</h4><p>Memotong profil cahaya secara sewenang-wenang pada radius pendek lalu mengasumsikan kepadatan bintang langsung nol di luar titik potong.</p>
  <p><strong>Sumber:</strong> Schombert &amp; McGaugh (2014), PASA 31, e011; Pohlen &amp; Trujillo (2006), A&amp;A 454, 759.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Konversi Luminositas ke Massa Bintang (Rasio M/L dan Ketidakpastian SPS)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghubungkan profil cahaya bintang dengan massa bintang Σ_star(R) melalui model sintesis populasi bintang (SPS), IMF, serta pengukuran dinamik langsung.</p>
  <details>
  <summary><h3>A. Model Sintesis Populasi Bintang (SPS) dan Relasi Warna–M/L</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana indeks warna optik/NIR memprediksi rasio massa-terhadap-cahaya populasi bintang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung Υ_star dari warna galaksi dan memahami sumber dispersi utamanya.</p>
  <h4>Poin bahasan</h4><p>Persamaan linear Bell &amp; de Jong (2001) dan Bell et al. (2003): log10(Υ_star) = a_λ + b_λ × (warna). Bintang merah tua memiliki Υ_star tinggi, bintang biru muda memiliki Υ_star rendah. Pada pita 3,6 μm, ketergantungan warna sangat datar sehingga sering didekati nilai tunggal atau fungsi warna [3.6]-[4.5] kecil.</p>
  <h4>Definisi &amp; notasi</h4><p>Υ_star = M_star / L (M_sun/L_sun); koefisien regresi a_λ, b_λ; indeks warna (B-V), (g-r), atau [3.6]-[4.5].</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih set koefisien (a_λ, b_λ) yang konsisten dengan pita fotometri dan IMF target; hitung profil radial Υ_star(R) bila ada gradien warna bulge-piringan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan relasi pita r terhadap (g-r) Bell et al. (2003) (a_r = -0,306, b_r = 1,097), galaksi ber-warna (g-r) = 0,60 memiliki log10(Υ_r) = 0,3522 sehingga Υ_r = 2,25 M_sun/L_sun. Latihan: Bandingkan perubahan Υ_r vs Υ_[3.6] saat warna berubah +0,1 mag.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas fisika evolusi bintang AGB/TP-AGB secara mendetail (domain Buku Evolusi Bintang).</p>
  <h4>Keterkaitan</h4><p>Memberikan tebakan prior fisis bagi Υ_star dalam dekomposisi massa di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan koefisien Bell &amp; de Jong pita B pada data pita r atau mencampur sistem magnitudo Vega dan AB.</p>
  <p><strong>Sumber:</strong> Bell &amp; de Jong (2001), ApJ 550, 212; Bell et al. (2003), ApJS 149, 289; McGaugh &amp; Schombert (2014), AJ 148, 77.</p>
  </details>
  <details>
  <summary><h3>B. Sensitivitas terhadap Fungsi Massa Awal (IMF)</h3></summary>
  <p><strong>Catatan:</strong> Mengkuantifikasi pergeseran sistematik nilai Υ_star akibat pilihan bentuk IMF di ujung massa rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengonversi nilai Υ_star antar-IMF Salpeter, Kroupa, dan Chabrier secara konsisten.</p>
  <h4>Poin bahasan</h4><p>Bintang bermassa rendah (&lt; 0,5 M_sun) menyumbang sebagian besar massa tetapi hampir nol cahaya. Oleh karena itu, IMF Salpeter tunggal menghasilkan Υ_star ~1,6–1,8× (atau ~0,20–0,25 dex) lebih berat daripada IMF Chabrier (2003) atau Kroupa (2001).</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor konversi IMF: log10(Υ_Chabrier) ≈ log10(Υ_Salpeter) - 0,24; Υ_Kroupa ≈ 0,65 Υ_Salpeter.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa basis IMF dari setiap makalah SPS; selalu skalakan seluruh Υ_star ke IMF referensi yang sama sebelum membandingkan fraksi materi gelap lintas sampel.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika model IMF Salpeter memprediksi Υ_K = 0,90 M_sun/L_sun, maka konversi ke IMF Kroupa (~0,65×) menghasilkan Υ_K ≈ 0,58 M_sun/L_sun (nilai yang konsisten dengan survei SPARC 3,6 μm ~0,5). Latihan: Mengapa perubahan IMF menggeser posisi kurva V_disk secara vertikal tetapi tidak mengubah bentuk radialnya?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kemungkinan IMF tidak universal (top-heavy/bottom-heavy) pada galaksi eliptis masif.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan salah satu sumber utama ketidakpastian sistematik degenerasi piringan–halo (Bab 10).</p>
  <h4>Kesalahan umum</h4><p>Membandingkan Υ_star hasil dinamik dengan prediksi SPS tanpa menyamakan basis IMF terlebih dahulu.</p>
  <p><strong>Sumber:</strong> Salpeter (1955), ApJ 121, 161; Kroupa (2001), MNRAS 322, 231; Chabrier (2003), PASP 115, 763.</p>
  </details>
  <details>
  <summary><h3>C. Nilai Acuan Υ_star pada Pita 3,6 μm (SPARC vs Populasi Berbeda)</h3></summary>
  <p><strong>Catatan:</strong> Merangkum konsensus empiris Υ_disk^[3.6] dan Υ_bulge^[3.6] pada galaksi spiral lokal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih nilai acuan dan rentang ketidakpastian Υ^[3.6] untuk pemodelan standar berbasis SPARC.</p>
  <h4>Poin bahasan</h4><p>Pada SPARC (Lelli et al. 2016; Schombert et al. 2019), nilai fidusial Υ_disk^[3.6] = 0,5 M_sun/L_sun dan Υ_bulge^[3.6] = 0,7 M_sun/L_sun (mengingat bulge umumnya lebih tua dan merah). Dispersi intrinsik antar-galaksi di sekitar nilai ini diperkirakan ~0,11 dex (~25–30%).</p>
  <h4>Definisi &amp; notasi</h4><p>Υ_disk^[3.6] = 0,50 M_sun/L_sun; Υ_bulge^[3.6] = 0,70 M_sun/L_sun; dispersi σ_log Υ ≈ 0,11 dex.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan Υ_disk = 0,5 dan Υ_bulge = 0,7 sebagai model tetap awal (fixed M/L), lalu bandingkan dengan model di mana Υ diizinkan bervariasi di bawah prior Gaussian berpusat di 0,5 (σ = 0,1 dex).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan σ = 0,11 dex pada nilai pusat 0,50, rentang 1σ mencakup 0,39 hingga 0,64 M_sun/L_sun. Latihan: Jelaskan dampak memilih Υ_bulge = Υ_disk = 0,5 pada galaksi spiral awal bertipe Sa terhadap perkiraan kerapatan inti halo.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan spektrum penuh SED fitting pixel-by-pixel untuk tiap galaksi individual.</p>
  <h4>Keterkaitan</h4><p>Nilai fidusial 0,5 dan 0,7 menjadi tolok ukur tetap di Bab 11, 14, dan 16.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan Υ_bulge lebih kecil daripada Υ_disk pada spiral klasik tanpa bukti keberadaan starburst nuklir kuat.</p>
  <p><strong>Sumber:</strong> McGaugh &amp; Schombert (2014), AJ 148, 77; Lelli, McGaugh &amp; Schombert (2016), AJ 152, 157; McGaugh, Lelli &amp; Schombert (2016), PRL 117, 201101.</p>
  </details>
  <details>
  <summary><h3>D. Pengukuran Dinamik Langsung: Survei DiskMass dan Dispersi Vertikal</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan bagaimana dispersi kecepatan vertikal bintang σ_z pada galaksi face-on memutus degenerasi massa piringan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan relasi keseimbangan hidrostatik vertikal untuk menaksir Σ_disk secara independen dari kurva rotasi.</p>
  <h4>Poin bahasan</h4><p>Untuk piringan isotermal self-gravitating berlaku Σ_disk = σ_z^2 / (π G z_0) (untuk profil vertikal sech^2). Survei DiskMass (Bershady et al. 2011; Martinsson et al. 2013) mengukur σ_z menggunakan spektroskopi medan integral (IFS) pada 30 spiral face-on dan menemukan bahwa piringan cenderung submaximal (Υ_K ≈ 0,31 M_sun/L_sun).</p>
  <h4>Definisi &amp; notasi</h4><p>σ_z (km/s); z_0 (pc atau kpc); rasio f_disk = V_disk(2,2 R_d) / V_obs(2,2 R_d).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan konstanta G dalam satuan astrofisika untuk menghitung Σ_disk = σ_z^2 / (π G z_0); diskusikan sensitivitasnya terhadap asumsi rasio z_0/R_d dan perdebatan bias populasi bintang raksasa K muda (Aniyan et al. 2015).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika σ_z = 25 km/s dan z_0 = 0,40 kpc, maka Σ_disk = 625 / (π × 4,3009 × 10^-6 × 0,40) = 1,16 × 10^8 M_sun/kpc^2 = 116 M_sun/pc^2. Latihan: Jika z_0 sebenarnya 25% lebih tipis, bagaimana Σ_disk berubah?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penurunan penuh tensor dispersi kecepatan bintang 3D (domain Buku 26).</p>
  <h4>Keterkaitan</h4><p>Memberi batas independen bagi perdebatan maximum disk vs submaximal di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menerima hasil σ_z sebagai satu-satunya jawaban mutlak tanpa mencatat bias penimbangan cahaya bintang muda vs tinggi skala bintang tua.</p>
  <p><strong>Sumber:</strong> Martinsson et al. (2013), A&amp;A 557, A130; Aniyan et al. (2016), MNRAS 456, 1484.</p>
  </details>
  <details>
  <summary><h3>E. Gradien Warna Radial dan Variasi Spasial Υ_star(R)</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi kapan asumsi Υ_star konstan terhadap radius R gagal dan perlu diganti dengan profil radial Υ_star(R).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung efek gradien warna &#x27;merah di dalam, biru di luar&#x27; terhadap bentuk kurva rotasi barionik.</p>
  <h4>Poin bahasan</h4><p>Mayoritas spiral memiliki gradien warna negatif (pusat lebih tua/merah, tepi luar lebih muda/biru), sehingga Υ_star(R) menurun seiring R. Akibatnya, kurva V_disk(R) sebenarnya sedikit lebih terkonsentrasi di dalam dan lebih rendah di luar daripada asumsi Υ konstan.</p>
  <h4>Definisi &amp; notasi</h4><p>Gradien warna Δ(g-r)/ΔR; profil massa Σ_star(R) = Υ_star(R) × Σ_L(R).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung profil warna radial dari fotometri dua pita, terapkan relasi warna–M/L lokal, lalu perbandingkan V_disk yang dihasilkan dengan kurva V_disk konstan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika warna berubah dari (g-r) = 0,70 di pusat ke 0,40 di R = 4 R_d, maka Υ_r turun dari ~2,9 ke ~1,35 (rasio &gt;2× di pita optik), sedangkan pada pita 3,6 μm perubahan biasanya hanya ~10–20%. Latihan: Jelaskan mengapa gradien M/L justru dapat memperlemah kebutuhan halo di bagian dalam spiral masif.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rekonstruksi sejarah pembentukan bintang spasial penuh dengan IFU MaNGA.</p>
  <h4>Keterkaitan</h4><p>Melengkapi prasyarat input profil densitas massa sebelum integrasi potensial gravitasi di Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan perbedaan M/L antara wilayah bulge merah dan piringan biru pada galaksi spiral awal.</p>
  <p><strong>Sumber:</strong> Portinari &amp; Salucci (2010), A&amp;A 521, A82; Meidt et al. (2014), ApJ 788, 144.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Menghitung Kurva Rotasi Barionik (Disk, Bulge, dan Gas)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan kurva rotasi ekspektasi dari masing-masing komponen tampak — piringan bintang, bulge, dan gas H I — menggunakan solusi analitik maupun integrasi numerik.</p>
  <details>
  <summary><h3>A. Kurva Rotasi Piringan Eksponensial Tipis (Solusi Freeman)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan dan mengevaluasi rumus analitik klasik untuk kecepatan sirkular piringan eksponensial tipis nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung V_disk(R) menggunakan fungsi Bessel termodifikasi I_n dan K_n serta mengidentifikasi lokasi puncak R_peak = 2,15 R_d.</p>
  <h4>Poin bahasan</h4><p>Solusi Freeman (1970): V_d^2(R) = 4π G Σ_0 R_d y^2 [I_0(y) K_0(y) - I_1(y) K_1(y)], dengan y = R / (2 R_d). Puncak kecepatan terjadi di R ≈ 2,15 R_d (y = 1,075) dengan nilai maksimum V_d,max ≈ 0,623 √(G M_d / R_d).</p>
  <h4>Definisi &amp; notasi</h4><p>y = R/(2 R_d); I_0, I_1, K_0, K_1 (fungsi Bessel termodifikasi orde 0 dan 1); M_d = 2π Σ_0 R_d^2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung y untuk setiap titik R; evaluasi kombinasi Bessel (nilainya mencapai maksimum ≈ 0,194 di y ≈ 1,075); periksa konvergensi ke batas Keplerian V ≈ √(G M_d / R) saat R ≫ 2 R_d.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk piringan bermassa M_d = 5 × 10^10 M_sun dan R_d = 3,0 kpc, diperoleh √(G M_d / R_d) = √(4,3009×10^-6 × 5×10^10 / 3) = 267,7 km/s, sehingga V_d,max = 0,623 × 267,7 = 166,8 km/s pada R = 6,45 kpc. Latihan: Bandingkan V_d(2,15 R_d) terhadap kecepatan Keplerian √(G M_d / 2,15 R_d) untuk membuktikan efek pipih (~15% lebih cepat).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penurunan penuh integral fungsi Bessel dari persamaan Poisson silinder.</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan verifikasi wajib untuk keluaran kode integrasi numerik Casertano pada Bab 9C.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus bola M(&lt;R)/R untuk piringan pipih sehingga meremehkan puncak kecepatan piringan sebesar ~15%.</p>
  <p><strong>Sumber:</strong> Freeman (1970), ApJ 160, 811; Binney &amp; Tremaine (2008), Galactic Dynamics, Ed. 2.</p>
  </details>
  <details>
  <summary><h3>B. Kontribusi Gas H I/He dan Kasus Kecepatan Kuadrat Negatif</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kontribusi gravitasi gas V_gas(R) dari profil radial Σ_gas(R) dan menjelaskan asal nilai V_gas^2 negatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menafsirkan secara fisis mengapa V_gas(R) sering dilaporkan bernilai negatif di wilayah lubang H I pusat.</p>
  <h4>Poin bahasan</h4><p>Karena galaksi spiral kerap memiliki penurunan tajam atau lubang kerapatan H I di dekat pusat, cincin gas di luar R menarik materi ke arah luar (gaya radial bersih mengarah keluar!). Dalam dekomposisi massa, konvensinya adalah menuliskan V_gas = sign(V_gas^2) √(|V_gas^2|) agar saat dikuadratkan tanda negatifnya tetap dipertahankan: sign(V_gas)|V_gas|^2.</p>
  <h4>Definisi &amp; notasi</h4><p>Σ_gas(R) = 1,33 Σ_HI(R); V_gas(R) bertanda; gaya radial bersih F_R = -dΦ/dR.</p>
  <h4>Rumus &amp; prosedur</h4><p>Masukkan profil Σ_gas(R) dengan ketebalan kecil ke integrator piringan Casertano; simpan tanda asli V_gas^2 saat melakukan penjumlahan kuadrat V_bar^2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Di pusat NGC 3198 tempat kerapatan H I turun drastis, V_gas bernilai sekitar -5 hingga -10 km/s sehingga V_gas^2 kontribusinya = -25 hingga -100 (km/s)^2 sebelum kembali positif di R luar. Latihan: Mengapa bola massa seragam tidak pernah menghasilkan kecepatan kuadrat negatif, sedangkan piringan tipis berlubang bisa?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kontribusi gas molekuler H_2 secara terpisah jika data CO tidak tersedia (umumnya dianggap terintegrasi atau kecil di luar pusat).</p>
  <h4>Keterkaitan</h4><p>Menjamin keakuratan penjumlahan V_bar^2 di Bab 9E.</p>
  <h4>Kesalahan umum</h4><p>Mengkuadratkan nilai negatif V_gas sebagai angka positif sehingga justru menambah gaya tarik ke dalam di zona lubang H I.</p>
  <p><strong>Sumber:</strong> Casertano (1983), MNRAS 203, 735; Begeman (1989), A&amp;A 223, 47; Lelli, McGaugh &amp; Schombert (2016), AJ 152, 157.</p>
  </details>
  <details>
  <summary><h3>C. Integrasi Numerik Casertano untuk Profil Piringan Sembarang dan Tebal</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan algoritma integrasi potensial gravitasi dari tabel densitas permukaan radial diskret Σ(R) dengan ketebalan z_0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan metode Casertano (1983) / ROTMOD untuk mengubah profil fotometri nyata menjadi V(R).</p>
  <h4>Poin bahasan</h4><p>Pada metode Casertano (1983), gaya radial di bidang tengah z = 0 dihitung melalui integrasi tiga dimensi menggunakan integral eliptik lengkap K(k) dan E(k) terhadap profil radial numerik Σ(R&#x27;) yang tidak harus eksponensial ideal dan memiliki ketebalan berhingga ρ(z).</p>
  <h4>Definisi &amp; notasi</h4><p>Kernel potensial integral eliptik lengkap; profil diskret (R_i, Σ_i); parameter ketebalan z_0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan uji tolok ukur kode dengan memasukkan profil eksponensial murni z_0 = 0 dan verifikasi kecocokannya dengan rumus analitik Freeman (Bab 9A) hingga galat &lt; 1%.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Perangkat lunak GIPSY (task ROTMOD) dan Galpy/SPARC memakai algoritma Casertano untuk mengubah profil 3,6 μm berlekuk (mematuhi aturan Renzo) langsung menjadi array V_disk(R). Latihan: Sebutkan bahaya efek tepi (edge truncation) saat Σ(R) dipotong tiba-tiba pada radius terakhir R_last.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metode ekspansi multipol bola harmonik 3D untuk galaksi triaksial penuh.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan utama dari tabel fotometri Bab 7 ke dekomposisi massa Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan ekstrapolasi eksponensial halus di luar R_last sehingga menimbulkan lonjakan tak fisis pada titik terluar V_disk.</p>
  <p><strong>Sumber:</strong> Casertano (1983), MNRAS 203, 735; Lelli, McGaugh &amp; Schombert (2016), AJ 152, 157.</p>
  </details>
  <details>
  <summary><h3>D. Kontribusi Komponen Bulge Sferis (Hernquist dan Sérsic)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kecepatan sirkular dari komponen sferoid pusat yang simetris bola.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan V_bulge(R) dari model Hernquist analitik dan memahami inversi Abel untuk bulge Sérsic.</p>
  <h4>Poin bahasan</h4><p>Untuk bulge sferis bermassa total M_b dan radius skala a dalam model Hernquist: V_b(R) = √(G M_b R) / (R + a), mencapai puncak di R = a sebesar V_b,max = 0,5 √(G M_b / a). Untuk profil Sérsic umum, profil kerapatan 3D ρ_b(r) diperoleh lewat inversi integral Abel lalu diintegrasikan menjadi M_b(&lt;R).</p>
  <h4>Definisi &amp; notasi</h4><p>M_b (M_sun); a = R_e / 1,8153 (skala Hernquist); ρ_b(r) dari inversi Abel.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan V_b^2(R) = G M_b(&lt;R) / R untuk setiap komponen sferis; pastikan M_b dihitung dengan rasio Υ_bulge yang sesuai.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bulge Hernquist dengan M_b = 1 × 10^10 M_sun dan a = 0,80 kpc memberi puncak di R = 0,80 kpc sebesar V_b,max = 0,5 × √(4,3009×10^-6 × 10^10 / 0,80) = 115,9 km/s. Latihan: Mengapa bulge selalu menurunkan kontribusi relatif halo materi gelap di R &lt; 2 kpc?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas lubang hitam supermasif pusat M_BH yang hanya dominan pada skala pc (jauh di dalam resolusi H I).</p>
  <h4>Keterkaitan</h4><p>Melengkapi tiga komponen barionik yang dijumlahkan pada Bab 9E.</p>
  <h4>Kesalahan umum</h4><p>Memakai rumus V_disk Freeman untuk bulge sferis sehingga meremehkan puncak kecepatan di dekat pusat.</p>
  <p><strong>Sumber:</strong> Hernquist (1990), ApJ 356, 359; Graham &amp; Driver (2005), PASA 22, 118.</p>
  </details>
  <details>
  <summary><h3>E. Penjumlahan Kuadrat Kurva Barionik Total (V_bar)</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan kontribusi disk, bulge, dan gas menjadi satu kurva prediksi gravitasi Newtonian dari materi tampak saja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun array V_bar(R) yang benar beserta ketidakpastian penskalaan Υ_disk dan Υ_bulge.</p>
  <h4>Poin bahasan</h4><p>Berdasarkan prinsip superposisi potensial gravitasi Poisson linear: V_bar^2(R) = Υ_disk v_disk^2(R) + Υ_bulge v_bulge^2(R) + sign(V_gas) V_gas^2(R), di mana v_disk dan v_bulge adalah kurva kecepatan per satuan rasio massa-terhadap-cahaya (Υ = 1).</p>
  <h4>Definisi &amp; notasi</h4><p>v_disk(R), v_bulge(R) (satuan km/s pada Υ = 1); V_gas(R) (sudah termasuk η_He = 1,33); V_bar(R).</p>
  <h4>Rumus &amp; prosedur</h4><p>Simpan v_disk dan v_bulge ternormalisasi pada Υ = 1 agar saat melakukan optimasi parameter halo/M/L (Bab 11–12), integrasi potensial Casertano tidak perlu diulang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika pada R = 10 kpc diketahui v_disk = 140 km/s (pada Υ = 1), Υ_disk = 0,50, bulge = 0, dan V_gas = 40 km/s, maka V_bar^2 = 0,50×19.600 + 1.600 = 11.400 (km/s)^2, sehingga V_bar = 106,8 km/s. Latihan: Jika V_obs = 150 km/s pada radius yang sama, berapakah V_DM yang dibutuhkan?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas koreksi kinematika relativistik (galaksi lokal berkecepatan v ≪ c).</p>
  <h4>Keterkaitan</h4><p>Kurva V_bar(R) ini menjadi inti perbandingan langsung dengan V_obs(R) di Bab 10, 11, dan 14.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan kecepatan secara linear (V_disk + V_bulge + V_gas) alih-alih penjumlahan kuadrat percepatan sentripetal.</p>
  <p><strong>Sumber:</strong> van Albada et al. (1985), ApJ 295, 305; Lelli, McGaugh &amp; Schombert (2016), AJ 152, 157.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Degenerasi Piringan–Halo dan Hipotesis Maximum Disk</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkaji mengapa kombinasi piringan bintang dan halo materi gelap dapat menghasilkan kecocokan kurva rotasi yang sama baiknya, serta bagaimana kriteria maximum disk dan batas submaximal mendiagnosisnya.</p>
  <details>
  <summary><h3>A. Anatomi Matematis Degenerasi Piringan–Halo</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan secara eksplisit bagaimana penskalaan naik Υ_disk dapat dikompensasi oleh peningkatan radius inti halo r_c.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa data kurva rotasi V(R) saja tidak dapat memisahkan massa piringan dan massa halo secara unik.</p>
  <h4>Poin bahasan</h4><p>Jika nilai Υ_disk diturunkan, defisit kecepatan di R dalam dapat diisi dengan memperkecil radius inti halo r_c dan menaikkan kerapatan pusat halo ρ_0. Sebaliknya, jika Υ_disk dinaikkan ke batas atasnya, halo menjadi lebih berinti lebar (hollow core). Akibatnya, ruang solusi (Υ_disk, r_c, ρ_0) membentuk lembah panjang pada permukaan χ^2.</p>
  <h4>Definisi &amp; notasi</h4><p>Korelasi parameter cov(Υ_disk, r_c); kurva degenerasi χ^2 konstan; batas bawah minimum halo.</p>
  <h4>Rumus &amp; prosedur</h4><p>Buat grid 2D (Υ_disk vs r_c) dan plot kontur Δχ^2 = 2,30 (68%) serta 6,18 (95%) untuk memvisualisasikan lebar lembah degenerasi pada galaksi target.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada NGC 3198 (van Albada et al. 1985), model dengan Υ_disk/Υ_max = 1,0 maupun Υ_disk = 0,25 sama-sama menghasilkan kecocokan visual memuaskan terhadap V_obs(R) hingga 30 kpc, meski radius inti halo bergeser dari ~12,5 kpc ke ~1,7 kpc. Latihan: Mengapa kurva rotasi yang hanya mencapai 2 R_d jauh lebih degenerat dibanding yang mencapai 10 R_d?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metode MCMC sampling penuh untuk menelusuri lembah degenerasi (dibahas di Bab 12C).</p>
  <h4>Keterkaitan</h4><p>Menjadi motivasi mengapa nilai prior SPS (Bab 8) dan batas dinamik vertikal (Bab 8D) mutlak dibutuhkan.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan satu nilai tunggal Υ_disk terbaik tanpa menyatakan pita rentang degenerasinya.</p>
  <p><strong>Sumber:</strong> van Albada et al. (1985), ApJ 295, 305; Lelli, McGaugh &amp; Schombert (2016), AJ 152, 157.</p>
  </details>
  <details>
  <summary><h3>B. Kriteria Maximum Disk (Sackett 1997)</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan aturan kuantitatif untuk menentukan batas atas kontribusi massa piringan bintang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji apakah suatu galaksi spiral memenuhi kriteria kuantitatif maximum disk.</p>
  <h4>Poin bahasan</h4><p>Definisi Sackett (1997): sebuah piringan bintang disebut &#x27;maksimal&#x27; apabila kontribusi kecepatannya pada radius puncak Freeman R = 2,2 R_d berada dalam rentang f_disk = V_disk(2,2 R_d) / V_obs(2,2 R_d) = 0,85 ± 0,10. Pada kondisi ini, piringan menyumbang ~72% dari percepatan gravitasi sentripetal total di 2,2 R_d.</p>
  <h4>Definisi &amp; notasi</h4><p>f_disk = V_disk(2,2 R_d) / V_obs(2,2 R_d); batas maksimum disk 0,75 ≤ f_disk ≤ 0,95; rasio daya f_disk^2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Skalakan Υ_disk setinggi mungkin tanpa membuat V_disk melebihi V_obs - 1σ pada titik mana pun di dalam R &lt; 2,2 R_d (tanpa menciptakan halo negatif).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika V_obs(2,2 R_d) = 150 km/s, maka batas maximum disk Sackett (f_disk = 0,85) menuntut V_disk(2,2 R_d) = 127,5 km/s (menyumbang 72,3% dari V_obs^2). Latihan: Mengapa nilai f_disk = 0,95 secara praktis masih membutuhkan sedikit ruang untuk gas dan halo?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma maximum disk untuk galaksi ber-bulge besar tanpa mengontrol Υ_bulge.</p>
  <h4>Keterkaitan</h4><p>Menjadi pembanding utama terhadap batas submaximal DiskMass pada Bab 10C.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kontribusi gas V_gas saat menaikkan Υ_disk maksimum sehingga V_disk^2 + V_gas^2 &gt; V_obs^2.</p>
  <p><strong>Sumber:</strong> Sackett (1997), ApJ 483, 103; Starkman, Lelli, McGaugh &amp; Schombert (2018), MNRAS 480, 2292.</p>
  </details>
  <details>
  <summary><h3>C. Bukti Piringan Submaximal dan Perbandingan Galaksi HSB vs LSB</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan tingkat dominasi barionik di bagian dalam antara galaksi berkecerahan permukaan tinggi (HSB) dan rendah (LSB).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menginterpretasikan korelasi f_disk terhadap kerapatan permukaan bintang pusat.</p>
  <h4>Poin bahasan</h4><p>Galaksi HSB terang cenderung mendekati maksimal (atau sedikit submaximal, f_disk ≈ 0,6–0,85 pada Υ^[3.6] = 0,5). Sebaliknya, galaksi LSB dan katai hampir selalu sangat submaximal (f_disk &lt; 0,5): bila dipaksa menjadi maximum disk, Υ_star yang dibutuhkan menjadi terlalu tinggi dan tidak fisis bagi populasi bintang muda mereka.</p>
  <h4>Definisi &amp; notasi</h4><p>Kecerahan permukaan pusat μ_0 (mag/arcsec^2); f_disk; galaksi HSB vs LSB.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan nilai Υ_max hasil skala kurva rotasi dengan Υ_SPS dari warna/3,6 μm: hitung Γ_disk = Υ_max / Υ_SPS. Jika Γ_disk &gt; 2,0, galaksi tersebut didominasi materi gelap sejak pusat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Survei DiskMass (Martinsson et al. 2013) menemukan rata-rata f_disk ≈ 0,57 ± 0,07 pada spiral face-on, jauh di bawah ambang 0,85 Sackett (meskipun masih diperdebatkan bias populasi vertikalnya). Latihan: Jelaskan mengapa pada galaksi LSB, halo materi gelap mendominasi bahkan di R = 1 R_d.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teori pembentukan piringan LSB dalam kosmologi ΛCDM.</p>
  <h4>Keterkaitan</h4><p>Menguatkan pola percepatan universal yang diuji lebih lanjut di Bab 14 (RAR).</p>
  <h4>Kesalahan umum</h4><p>Menggeneralisasi aturan maximum disk dari spiral HSB masif ke galaksi katai kaya gas atau LSB.</p>
  <p><strong>Sumber:</strong> de Blok &amp; McGaugh (1997), MNRAS 290, 533; Martinsson et al. (2013), A&amp;A 557, A130; Lelli, McGaugh &amp; Schombert (2016), AJ 152, 157.</p>
  </details>
  <details>
  <summary><h3>D. Konspirasi Piringan–Halo (Disk–Halo Conspiracy)</h3></summary>
  <p><strong>Catatan:</strong> Menelaah fenomena luar biasa di mana kurva rotasi tetap mulus dan datar tanpa lekukan tajam di zona transisi piringan-ke-halo.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa keselarasan V_disk,max ≈ V_halo,asym menimbulkan teka-teki &#x27;fine-tuning&#x27; pada galaksi spiral.</p>
  <h4>Poin bahasan</h4><p>Dalam spiral HSB, piringan bintang menurun tepat di sekitar R ≈ 2,2–3 R_d bersamaan dengan naiknya kurva rotasi halo materi gelap sehingga jumlah kuadrat keduanya tetap konstan (V_obs ≈ konstan). Tidak ada mekanisme gravitasi sederhana yang mengharuskan V_disk,max dan V_halo,flat bernilai nyaris sama.</p>
  <h4>Definisi &amp; notasi</h4><p>V_disk,max / V_halo,asym; radius perpotongan R_cross tempat V_disk = V_halo.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur lokasi R_cross dan rasio V_disk(R_cross) / V_obs(R_cross) untuk beberapa galaksi HSB guna melihat seberapa halus transisi tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada NGC 3198 (maximum disk), perpotongan V_disk = V_halo terjadi di sekitar R ≈ 10–12 kpc (~4 R_d), tetapi V_obs tetap datar di 150 km/s tanpa lekukan berarti dari R = 6 hingga 30 kpc. Latihan: Bagaimana relasi percepatan radial (RAR, Bab 14) memandang &#x27;konspirasi&#x27; ini?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas simulasi umpan balik AGN/SN sebagai solusi konspirasi secara rinci (milik Buku 27).</p>
  <h4>Keterkaitan</h4><p>Menjembatani pembahasan klasik materi gelap (Bab 11) ke diskusi hubungan empiris baru (Bab 14–15).</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan bahwa konspirasi piringan–halo hanya terjadi karena kebetulan numerik satu galaksi tunggal.</p>
  <p><strong>Sumber:</strong> van Albada &amp; Sancisi (1986), Phil. Trans. R. Soc. A 320, 447; McGaugh (2014), Galaxies 2, 601.</p>
  </details>
  <details>
  <summary><h3>E. Batas Minimum Halo dan Jumlah Minimum Materi Gelap</h3></summary>
  <p><strong>Catatan:</strong> Menghitung batas bawah tak terbantahkan atas massa materi gelap yang berada di dalam radius terukur terakhir R_last.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan rasio minimum M_DM(&lt;R_last) / M_bar(&lt;R_last) dari model maximum disk.</p>
  <h4>Poin bahasan</h4><p>Karena maximum disk memberikan massa barionik sebesar mungkin yang diizinkan kurva dalam, maka sisa V_DM^2 = V_obs^2 - V_bar,max^2 menghasilkan batas bawah mutlak massa materi gelap. Di luar piringan bintang, bahkan maximum disk tetap membutuhkan halo ekstensif.</p>
  <h4>Definisi &amp; notasi</h4><p>R_last (radius terukur terakhir); f_DM(&lt;R_last) = M_DM(&lt;R_last) / M_tot(&lt;R_last); M_DM/M_bar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung M_tot(&lt;R_last) = R_last V_obs^2 / G; kurangi M_bar,max(&lt;R_last) = M_disk,max + M_bulge,max + M_gas untuk mendapatkan batas bawah M_DM.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada NGC 3198 di R_last = 30 kpc dengan V_obs = 150 km/s, diperoleh M_tot = 30 × 22.500 / (4,3009×10^-6) = 1,57 × 10^11 M_sun. Dari van Albada et al. (1985), rasio minimum M_DM / M_bar di dalam 30 kpc adalah ~3,9–4,0 (yakni ~80% massa adalah materi gelap). Latihan: Mengapa di dalam R = 50 kpc (ekstrapolasi halo datar) rasionya melonjak menjadi ≥ 6?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas massa virial halo M_200 jauh di luar R_last yang bergantung pada bentuk ekstrapolasi profil halo.</p>
  <h4>Keterkaitan</h4><p>Memberikan argumen paling konservatif dan kuat untuk keberadaan materi gelap di Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengklaim bahwa fraksi materi gelap di dalam 30 kpc adalah sama dengan fraksi materi gelap kosmologis total Ω_DM / Ω_b ≈ 5,4.</p>
  <p><strong>Sumber:</strong> van Albada et al. (1985), ApJ 295, 305; Begeman (1989), A&amp;A 223, 47.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Model Profil Halo Materi Gelap (ISO, NFW, Burkert, dan Einasto)</h2></summary>
<p><strong>Catatan:</strong> Bab ini merumuskan empat profil halo materi gelap utama yang diuji terhadap kurva rotasi galaksi spiral dan membandingkan perilaku inti pusatnya (cusp vs core).</p>
  <details>
  <summary><h3>A. Halo Pseudo-Isothermal Sphere (ISO)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan profil kerapatan dan kecepatan sirkular dari model halo klasik berinti kerapatan konstan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi V_ISO(R) dan memahami sifat asimtotiknya pada R ≪ R_c dan R ≫ R_c.</p>
  <h4>Poin bahasan</h4><p>Profil kerapatan: ρ_ISO(r) = ρ_0 / [1 + (r/R_c)^2]. Integrasi massa menghasilkan kecepatan sirkular: V_ISO(R) = V_∞ √[1 - (R_c/R) arctan(R/R_c)], dengan V_∞ = √(4π G ρ_0 R_c^2).</p>
  <h4>Definisi &amp; notasi</h4><p>ρ_0 (kerapatan pusat, M_sun/pc^3); R_c (radius inti, kpc); V_∞ (kecepatan asimtotik datar, km/s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan ρ_0 &gt; 0 dan R_c &gt; 0; pada R ≫ R_c, V_ISO → V_∞ (datar sempurna); pada R ≪ R_c, V_ISO ∝ R (rotasi benda tegar).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika ρ_0 = 0,020 M_sun/pc^3 (2×10^7 M_sun/kpc^3) dan R_c = 5,0 kpc, maka V_∞ = √(4π × 4,3009×10^-6 × 2×10^7 × 25) = 164,4 km/s. Pada R = 10 kpc (R/R_c = 2), V_ISO = 164,4 √(1 - 0,5 × 1,107) = 109,8 km/s. Latihan: Mengapa massa total halo ISO divergen secara linear terhadap r saat r → ∞?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas fisika kestabilan termodinamika bola isotermal self-gravitating.</p>
  <h4>Keterkaitan</h4><p>Menjadi model pembanding berinti datar (cored) utama terhadap profil NFW di Bab 11B.</p>
  <h4>Kesalahan umum</h4><p>Melupakan konversi satuan ρ_0 dari M_sun/pc^3 ke M_sun/kpc^3 (faktor 10^9) saat menghitung V_∞.</p>
  <p><strong>Sumber:</strong> Begeman (1989), A&amp;A 223, 47; de Blok et al. (2008), AJ 136, 2648.</p>
  </details>
  <details>
  <summary><h3>B. Halo Navarro–Frenk–White (NFW) dari Simulasi ΛCDM</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan profil halo universal hasil simulasi N-body materi gelap dingin dan hubungan konsentrasi–massa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung V_NFW(R) dari parameter virial (c_200, V_200) atau (ρ_s, r_s).</p>
  <h4>Poin bahasan</h4><p>Profil kerapatan: ρ_NFW(r) = ρ_s / [(r/r_s)(1 + r/r_s)^2]. Kecepatan sirkular: V_NFW(R) = V_200 √{[ln(1 + c x) - c x/(1 + c x)] / [x (ln(1 + c) - c/(1 + c))]}, dengan x = R / R_200 dan konsentrasi c_200 = R_200 / r_s.</p>
  <h4>Definisi &amp; notasi</h4><p>r_s (radius skala); ρ_s (kerapatan karakteristik); R_200 (radius rata-rata 200 ρ_crit); c_200 (konsentrasi); V_200 (km/s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi kesesuaian parameter c_200 dan M_200 hasil fit dengan prediksi relasi c–M kosmologi ΛCDM (Dutton &amp; Macciò 2014): log10(c_200) ≈ 0,905 - 0,101 log10(M_200 / 10^12 h^-1 M_sun).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Halo NFW dengan V_200 = 150 km/s dan c_200 = 10 memiliki R_200 = V_200 / (10 H_0) ≈ 222,6 kpc (untuk H_0 = 67,4 km/s/Mpc) dan r_s = 22,3 kpc. Pada R = 22,3 kpc (c x = 1), V_NFW = 150 √(0,1931 / [0,1 × 1,4888]) = 170,9 km/s. Latihan: Periksa kemiringan logaritmik d ln ρ / d ln r di r ≪ r_s (-1) dan r ≫ r_s (-3).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas modifikasi kontraksi adiabatik barionik secara rinci (disinggung di Bab 11E).</p>
  <h4>Keterkaitan</h4><p>Digunakan langsung dalam perbandingan statistik ISO vs NFW di Bab 12D dan 16D.</p>
  <h4>Kesalahan umum</h4><p>Memakai nilai konsentrasi tak realistis (misalnya c_200 = 1 atau c_200 = 50) tanpa membandingkannya dengan relasi c–M ΛCDM.</p>
  <p><strong>Sumber:</strong> Navarro, Frenk &amp; White (1997), ApJ 490, 493; Dutton &amp; Macciò (2014), MNRAS 441, 3359.</p>
  </details>
  <details>
  <summary><h3>C. Halo Burkert dan Profil DC14 (Pengaruh Umpan Balik Barionik)</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan profil empiris berinti datar dengan ekor luar r^-3 (Burkert) serta profil yang bergantung pada rasio massa bintang/halo (DC14).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan profil Burkert dari ISO dan NFW pada bagian dalam maupun bagian terluar galaksi.</p>
  <h4>Poin bahasan</h4><p>Profil Burkert (1995): ρ_B(r) = ρ_0 r_0^3 / [(r + r_0)(r^2 + r_0^2)]. Pada r ≪ r_0, ρ_B → konstan (mirip ISO); pada r ≫ r_0, ρ_B ∝ r^-3 (mirip NFW sehingga massa konvergen secara logaritmik seperti NFW). Profil Di Cintio et al. (2014, DC14) memodifikasi kemiringan dalam α, β, γ berdasarkan rasio M_star/M_halo.</p>
  <h4>Definisi &amp; notasi</h4><p>ρ_0, r_0 (parameter Burkert); log10(M_star/M_halo) untuk memilih bentuk profil DC14.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan Burkert sebagai model kompromi yang menyatukan inti datar empiris dengan ekor kosmologis r^-3; uji apakah data H I terluar cukup panjang untuk membedakan ISO dari Burkert.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Galaksi katai dengan log10(M_star/M_halo) ≈ -2,5 pada simulasi umpan balik bintang DC14 membentuk inti datar signifikan akibat semburan supernova berulang, sedangkan galaksi masif (-1,5) tetap lebih runcing. Latihan: Jelaskan perbedaan perilaku V(R) pada R &gt; 3 r_0 antara halo ISO dan halo Burkert.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas fisika mikro peniupan gas supernova hidrodinamik penuh (domain Buku 27).</p>
  <h4>Keterkaitan</h4><p>Menyajikan alternatif fisis bagi penyelesaian masalah cusp-core di Bab 11E.</p>
  <h4>Kesalahan umum</h4><p>Menganggap halo Burkert selalu bebas dari degenerasi parameter dengan piringan bintang.</p>
  <p><strong>Sumber:</strong> Burkert (1995), ApJ 447, L25; Di Cintio et al. (2014), MNRAS 437, 415; Li et al. (2020), ApJS 247, 31.</p>
  </details>
  <details>
  <summary><h3>D. Profil Halo Einasto</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan profil tiga-parameter yang secara presisi mereproduksi halo simulasi N-body modern tanpa mengasumsikan kemiringan dalam tunggal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggunakan parameter bentuk α_E pada profil Einasto untuk menjembatani inti datar dan cusp.</p>
  <h4>Poin bahasan</h4><p>Profil Einasto: ρ_E(r) = ρ_-2 exp{-2/α_E [(r/r_-2)^α_E - 1]}, di mana r_-2 adalah radius saat kemiringan logaritmik d ln ρ / d ln r = -2. Untuk α_E ≈ 0,17–0,20, Einasto menyerupai NFW; untuk α_E lebih besar (0,5–1,0), profil menjadi jauh lebih datar di pusat.</p>
  <h4>Definisi &amp; notasi</h4><p>r_-2 (radius skala); ρ_-2 (kerapatan di r_-2); α_E (parameter bentuk kelengkungan).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi massa terkurung M_E(&lt;r) dengan fungsi Gamma tak lengkap bawah γ(3/α_E, x), lalu hitung V_E(R) = √(G M_E(&lt;R)/R).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika α_E = 0,18 (nilai tipikal ΛCDM), profil Einasto memiliki kemiringan lebih landai di pusat daripada NFW pada skala r &lt; 0,05 r_-2. Latihan: Mengapa penambahan satu parameter bebas α_E pada Einasto harus dihukum melalui BIC/AIC saat dibandingkan dengan NFW?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penurunan matematis fungsi entropi ruang fase untuk profil Einasto.</p>
  <h4>Keterkaitan</h4><p>Menjadi opsi model tingkat lanjut dalam benchmark perbandingan SPARC (Li et al. 2020).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan parameter α_E bebas penuh tanpa prior sehingga menyebabkan overfitting pada galaksi dengan sedikit titik data radial.</p>
  <p><strong>Sumber:</strong> Navarro et al. (2004), MNRAS 349, 1039; Li et al. (2020), ApJS 247, 31.</p>
  </details>
  <details>
  <summary><h3>E. Masalah Cusp–Core dan Efek Kontraksi Adiabatik</h3></summary>
  <p><strong>Catatan:</strong> Mensintesis kontroversi astrofisika utama antara prediksi cusp NFW (ρ ∝ r^-1) dan observasi kurva rotasi galaksi katai/LSB.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menilai tiga kandidat penjelasan utama bagi perbedaan cusp–core berdasarkan bukti kurva rotasi.</p>
  <h4>Poin bahasan</h4><p>Galaksi katai dan LSB secara konsisten menunjukkan kemiringan dalam d ln ρ / d ln r ≈ 0 hingga -0,4 (core), bertentangan dengan prediksi N-body murni NFW (-1,0). Selain itu, pendinginan gas barionik seharusnya menarik materi gelap ke dalam (kontraksi adiabatik), memperburuk cusp! Solusi yang diajukan meliputi umpan balik supernova, materi gelap berinteraksi sendiri (SIDM), atau kesalahan sistematik kinematika (non-sirkular/beam smearing).</p>
  <h4>Definisi &amp; notasi</h4><p>Kemiringan dalam γ_in = -d ln ρ / d ln r pada r = 0,5 kpc; penampang hamburan SIDM σ/m (cm^2/g).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan nilai χ_ν^2 dan kewajaran parameter kosmologi antara ISO, NFW, dan Burkert khusus pada galaksi katai beresolusi tinggi (seperti THINGS/LITTLE THINGS).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada sampel THINGS (de Blok et al. 2008), galaksi berkecepatan tinggi (&gt;100 km/s) cocok sama baiknya dengan ISO maupun NFW, tetapi galaksi katai (&lt;80 km/s) secara sistematis lebih menyukai halo berinti datar (ISO). Latihan: Mengapa masalah cusp–core tidak mudah diselesaikan hanya dengan mengasumsikan galat jarak?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas fisika partikel WIMP, axion, atau fuzzy dark matter di luar konteks implikasi profil radialnya.</p>
  <h4>Keterkaitan</h4><p>Menjadi ringkasan puncak blok pemodelan halo (Bab 11) sebelum menguji model dengan metode statistik ketat di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan masalah cusp–core sudah sepenuhnya tertutup oleh satu simulasi tunggal tanpa meninjau ketidakpastian sistematis data nyata.</p>
  <p><strong>Sumber:</strong> de Blok et al. (2008), AJ 136, 2648; Oh et al. (2011), AJ 141, 193; Li et al. (2020), ApJS 247, 31.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Optimasi Parameter, MCMC, dan Seleksi Model Dekomposisi Massa</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengubah dekomposisi massa dari sekadar pencocokan kurva visual menjadi prosedur inferensi statistik yang ketat, termasuk perambatan galat jarak, inklinasi, dan Υ_star.</p>
  <details>
  <summary><h3>A. Fungsi Likelihood χ^2 dan Penanganan Parameter Nuisance (Jarak, i, Υ)</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan fungsi objektif penuh yang memperhitungkan ketidakpastian parameter tambahan (nuisance parameters) secara bersamaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menulis log-likelihood Gaussian yang memasukkan prior jarak d, inklinasi i, dan rasio M/L.</p>
  <h4>Poin bahasan</h4><p>Selain suku kecocokan kecepatan Σ[(V_obs(R_k) - V_mod(R_k))/σ_V,k]^2, model modern (Li et al. 2020) menambahkan suku prior Gaussian: [(d - d_0)/σ_d]^2 + [(i - i_0)/σ_i]^2 + [(log Υ - log Υ_0)/σ_Υ]^2. Perubahan jarak d otomatis menskalakan ulang R dan V_bar; perubahan i menskalakan V_obs secara 1/sin i.</p>
  <h4>Definisi &amp; notasi</h4><p>Log-likelihood ln L = -0,5 χ^2; parameter nuisance θ_nuis = {d, i, Υ_disk, Υ_bulge}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bangun fungsi evaluasi V_mod(R; θ_halo, θ_nuis) yang menerapkan penskalaan ulang d dan sin i di setiap iterasi optimasi agar ketidakpastian tidak tersembunyi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika suatu galaksi memiliki jarak d_0 = 13,8 ± 0,5 Mpc dan inklinasi i_0 = 71,5 ± 3,0°, membiarkan d dan i bervariasi di dalam prior ini melebarkan interval kredibilitas parameter halo secara realistis. Latihan: Mengapa membiarkan d bebas tanpa prior sama sekali bersifat berbahaya?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas korelasi galat non-diagonal penuh antar-titik radial akibat oversampling berkas.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar fungsi target bagi optimasi non-linear (Bab 12B) dan sampling MCMC (Bab 12C).</p>
  <h4>Kesalahan umum</h4><p>Mengunci d dan i sebagai konstanta sempurna sehingga meremehkan ketidakpastian c_200 dan V_200 secara drastis.</p>
  <p><strong>Sumber:</strong> Li et al. (2020), ApJS 247, 31; Foreman-Mackey et al. (2013), PASP 125, 306.</p>
  </details>
  <details>
  <summary><h3>B. Optimasi Non-Linear (Levenberg–Marquardt) dan Jebakan Minimum Lokal</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan algoritma optimasi gradien cepat untuk mencari solusi awal serta memverifikasi kestabilan terhadap tebakan awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjalankan fit Levenberg–Marquardt dengan multi-start agar tidak terjebak di minimum lokal.</p>
  <h4>Poin bahasan</h4><p>Algoritma Levenberg–Marquardt meminimalkan jumlah kuadrat residu dengan menginterpolasi antara metode Gauss–Newton dan gradient descent. Karena parameter halo sangat berkorelasi (terutama ρ_0 vs r_c), gunakan inisialisasi acak dari beberapa titik awal (multi-start) dan terapkan batas domain fisik (bounds).</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks Jacobian; parameter peredaman λ; multi-start grid.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan minimal 10 inisialisasi acak dalam rentang logaritmik parameter halo; bandingkan nilai χ^2 akhir dan matriks kovarians lokalnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Melakukan fit pada log10(ρ_0) dan log10(r_c) jauh lebih stabil secara numerik daripada fitting pada skala linear ρ_0 ~ 10^-3 M_sun/pc^3 dan r_c ~ 10 kpc yang berbeda 4 orde magnitudo. Latihan: Jelaskan mengapa galat formal dari matriks kovarians LM sering terlalu sempit untuk degenerasi non-linear.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas arsitektur internal algoritma optimasi orde kedua seperti BFGS atau Nelder–Mead.</p>
  <h4>Keterkaitan</h4><p>Memberikan titik awal optimal bagi rantai Markov pada Bab 12C.</p>
  <h4>Kesalahan umum</h4><p>Mengambil hasil optimasi tunggal tanpa memeriksa apakah nilai batas (boundary hitting) telah tersentuh.</p>
  <p><strong>Sumber:</strong> Press et al. (2007), Numerical Recipes, Ed. 3; de Blok et al. (2008), AJ 136, 2648.</p>
  </details>
  <details>
  <summary><h3>C. Inferensi Bayesian dan Sampling MCMC untuk Ruang Parameter Halo</h3></summary>
  <p><strong>Catatan:</strong> Memetakan distribusi posterior penuh dan korelasi non-Gaussian antar-parameter piringan dan halo.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang sampling MCMC (seperti emcee), memeriksa konvergensi, dan membaca plot sudut (corner plot).</p>
  <h4>Poin bahasan</h4><p>Dengan teorema Bayes p(θ|D) ∝ p(D|θ) p(θ), ensemble sampler (misalnya Foreman-Mackey et al. 2013) menjelajahi ruang parameter menggunakan puluhan walker. Evaluasi konvergensi memakai waktu autokorelasi τ atau statistik Gelman–Rubin R̂ &lt; 1,05, serta buang fase burn-in awal.</p>
  <h4>Definisi &amp; notasi</h4><p>Distribusi posterior p(θ|D); interval kredibilitas 68% (persentil ke-16, 50, 84); diagnostik R̂.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan transformasi log untuk parameter skala positif; jalankan burn-in hingga rantai stasioner; periksa apakah bentuk kontur di corner plot miring memanjang (tanda degenerasi kuat).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Corner plot dari NGC 3198 memperlihatkan korelasi anti-korelasi kuat antara log10(ρ_s) dan log10(r_s) pada model NFW, serta korelasi negatif antara Υ_disk dan V_DM di R dalam. Latihan: Mengapa melaporkan nilai median dan kuartil (16%–84%) lebih aman daripada rata-rata ± standar deviasi untuk posterior yang sangat miring?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metode nested sampling seperti MultiNest/dynesty secara matematis penuh.</p>
  <h4>Keterkaitan</h4><p>Menghasilkan estimasi parameter dan ketidakpastian akhir bagi studi kasus NGC 3198 di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengambil sampel dari fase burn-in atau tidak memeriksa apakah jumlah langkah sudah jauh melebihi 50× waktu autokorelasi.</p>
  <p><strong>Sumber:</strong> Foreman-Mackey et al. (2013), PASP 125, 306; Li et al. (2020), ApJS 247, 31.</p>
  </details>
  <details>
  <summary><h3>D. Seleksi Model: χ_ν^2, AIC, BIC, dan Faktor Bayes</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan secara adil kualitas kecocokan antar-model dengan jumlah parameter bebas yang berbeda (misalnya NFW vs ISO vs Einasto vs MOND).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung AIC dan BIC untuk menentukan apakah kompleksitas tambahan benar-benar dibenarkan oleh data.</p>
  <h4>Poin bahasan</h4><p>Kriteria informasi Akaike: AIC = χ^2 + 2 k. Kriteria informasi Bayesian: BIC = χ^2 + k ln(N), di mana k adalah jumlah parameter bebas dan N adalah jumlah titik data radial. Selisih ΔBIC &gt; 6 dianggap bukti kuat, dan ΔBIC &gt; 10 bukti sangat kuat terhadap model ber-BIC lebih tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>k (jumlah parameter bebas); N (jumlah titik data); ΔAIC, ΔBIC; log-evidence ln Z.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung χ^2 minimum pada data dan σ_V yang persis sama untuk setiap model; gunakan ΔBIC untuk menghukum model dengan parameter tambahan seperti α_E pada Einasto atau parameter fleksibel lain.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika model 2-parameter (NFW, k=2) memberi χ^2 = 30 dan model 3-parameter (Einasto, k=3) memberi χ^2 = 28 pada N = 25 titik (ln 25 = 3,22), maka BIC_NFW = 36,44 sedangkan BIC_Ein = 37,66 (ΔBIC = +1,22, sehingga tambahan parameter tidak dibenarkan!). Latihan: Hitung ΔAIC untuk kedua model tersebut.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas validasi silang (cross-validation) khusus untuk model deret waktu.</p>
  <h4>Keterkaitan</h4><p>Menjadi wasit objektif ketika membandingkan ISO, NFW, Burkert, dan MOND di Bab 14 dan 16.</p>
  <h4>Kesalahan umum</h4><p>Memilih model hanya karena χ^2 mentahnya paling kecil tanpa menghukum jumlah parameter bebas ekstra.</p>
  <p><strong>Sumber:</strong> Liddle (2007), MNRAS 377, L74; Li et al. (2018), A&amp;A 615, A3.</p>
  </details>
  <details>
  <summary><h3>E. Analisis Sensitivitas dan Reprodusibilitas Pipeline</h3></summary>
  <p><strong>Catatan:</strong> Melakukan uji ketahanan (robustness test) untuk memverifikasi bahwa kesimpulan halo tidak berubah tajam oleh asumsi minor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun matriks sensitivitas untuk menguji variasi pilihan jarak, inklinasi, profil vertikal, dan pemotongan radius dalam.</p>
  <h4>Poin bahasan</h4><p>Uji minimal empat variasi: (1) menghapus 2–3 titik paling dalam (sensitif beam smearing); (2) mengganti profil vertikal eksponensial vs sech^2; (3) menggeser inklinasi ±1σ_i; (4) mengganti Υ_disk antara 0,4, 0,5, dan 0,6 M_sun/L_sun.</p>
  <h4>Definisi &amp; notasi</h4><p>Pergeseran parameter Δc_200, ΔM_200, Δχ_ν^2 akibat perubahan asumsi sistematis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sajikan hasil utama bersama tabel perbandingan uji sensitivitas agar pembaca dapat melihat langsung sumber ketidakpastian sistematis dominan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika menghapus dua titik terdalam pada galaksi LSB mengubah status kecocokan dari &#x27;ISO menang kuat&#x27; menjadi &#x27;ISO dan NFW setara&#x27;, maka kesimpulan inti datar sangat bergantung pada akurasi resolusi pusat. Latihan: Rancang eksperimen sensitivitas terhadap faktor koreksi helium η_He (1,33 vs 1,40) pada galaksi kaya gas.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas orkestrasi alur kerja perangkat lunak Docker/Snakemake.</p>
  <h4>Keterkaitan</h4><p>Menutup blok inferensi statistik (Bab 10–12) sebelum masuk ke interpretasi fisika fundamental.</p>
  <h4>Kesalahan umum</h4><p>Menyajikan satu angka pasti tanpa membedakan galat statistik murni dari galat sistematis pemodelan.</p>
  <p><strong>Sumber:</strong> de Blok et al. (2008), AJ 136, 2648; Lelli, McGaugh &amp; Schombert (2016), AJ 152, 157.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Indikasi Materi Gelap dan Eliminasi Alternatif Barionik</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyintesiskan bukti dari kurva rotasi spiral yang menuntut keberadaan komponen massa tak tampak dan menilai mengapa materi biasa (barionik gelap) tidak mencukupi.</p>
  <details>
  <summary><h3>A. Ketidakcukupan Massa Barionik Tampak pada Radius Besar</h3></summary>
  <p><strong>Catatan:</strong> Menghitung secara langsung defisit percepatan gravitasi antara kurva rotasi teramati dan prediksi Newtonian dari bintang serta gas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menunjukkan rasio massa dinamis terhadap massa barionik M_dyn/M_bar sebagai fungsi radius R.</p>
  <h4>Poin bahasan</h4><p>Jika seluruh massa berada di dalam piringan bintang dan gas, kurva rotasi harus mulai menurun mengikuti hukum Kepler V(R) ∝ R^-1/2 di luar R ≈ 3 R_d. Fakta bahwa V(R) tetap datar hingga R ≈ 10–15 R_d menuntut adanya massa terkurung M(&lt;R) ∝ R yang tumbuh jauh melampaui batas cahaya.</p>
  <h4>Definisi &amp; notasi</h4><p>Discrepancy massa D(R) = V_obs^2(R) / V_bar^2(R) = M_dyn(&lt;R) / M_bar(&lt;R).</p>
  <h4>Rumus &amp; prosedur</h4><p>Plot rasio D(R) terhadap R dan terhadap percepatan gravitasi barionik g_bar = V_bar^2 / R untuk memperlihatkan kapan deviasi mulai terjadi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada R = 30 kpc di NGC 3198, jika V_obs = 150 km/s dan V_bar = 75 km/s, maka D(30 kpc) = (150/75)^2 = 4,0 (yakni massa total 4× lebih besar daripada massa barionik tampak). Latihan: Hitung nilai D(R) jika V_bar turun ke 60 km/s pada R = 45 kpc sementara V_obs tetap 150 km/s.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas bukti materi gelap dari gugus galaksi (efek lensa gravitasi/sinar-X) secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Menjadi bukti utama bagi keberadaan halo tak tampak sebelum menguji alternatif gravitasi di Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan bahwa &#x27;tidak ada penurunan Keplerian berarti materi gelap pasti homogen di seluruh alam semesta&#x27;.</p>
  <p><strong>Sumber:</strong> van Albada et al. (1985), ApJ 295, 305; Rubin, Ford &amp; Thonnard (1980), ApJ 238, 471; McGaugh (2004), ApJ 609, 652.</p>
  </details>
  <details>
  <summary><h3>B. Sifat Geometris Halo Materi Gelap: Mengapa Bola/Triaksial, Bukan Piringan Pipih?</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan batas kestabilan dinamis yang mengharuskan sebagian besar materi gelap berada dalam halo hampir sferis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merangkum argumen kestabilan piringan Ostriker–Peebles dan kriteria Efstathiou–Lake–Negroponte (ELN).</p>
  <h4>Poin bahasan</h4><p>Piringan dingin yang hanya ditopang rotasi tanpa halo sferis sangat rentan terhadap ketidakstabilan pembentukan bar global (Ostriker &amp; Peebles 1973). Kriteria ELN: parameter ε_m = V_max / √(G M_d / R_d) harus ≥ 1,1 agar piringan bintang stabil terhadap pembentukan bar berat.</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter kestabilan ELN ε_m; rasio energi rotasi terhadap energi potensial t = T_rot / |W|.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung ε_m dari V_max dan massa piringan M_d pada galaksi spiral tanpa bar; nilai ε_m &lt; 0,8 mengindikasikan kebutuhan halo penstabil masif di sekitar piringan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Piringan Freeman terisolasi murni memiliki V_max / √(G M_d / R_d) = 0,623, jauh di bawah ambang stabilitas 1,1! Menambahkan halo sferis menaikkan V_max ke nilai yang menstabilkan piringan. Latihan: Sebutkan satu bukti observasional lain tentang kebulatan halo (misalnya flaring lapisan gas H I luar atau arus bintang pasang surut).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penurunan linearisasi tensor virial Ostriker-Peebles (domain Buku 26).</p>
  <h4>Keterkaitan</h4><p>Memperkuat alasan mengapa halo dimodelkan simetris bola pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan peran energi dispersi vertikal/radial bintang saat mengevaluasi kestabilan piringan nyata.</p>
  <p><strong>Sumber:</strong> Ostriker &amp; Peebles (1973), ApJ 186, 467; Efstathiou, Lake &amp; Negroponte (1982), MNRAS 199, 1069.</p>
  </details>
  <details>
  <summary><h3>C. Uji Alternatif Barionik Gelap: Bintang Redup, MACHO, dan Gas H_2 Dingin</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi mengapa objek kompak barionik atau gas dingin tidak dapat menjadi komponen utama halo materi gelap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merangkum batas observasional dari mikrolensa gravitasi, BBN, dan emisi CO/debu yang menyingkirkan halo barionik penuh.</p>
  <h4>Poin bahasan</h4><p>Tiga bukti penyingkir: (1) Survei mikrolensa gravitasi (MACHO/EROS/OGLE) ke arah LMC membatasi objek kompak bermassa 10^-7–30 M_sun maksimal &lt; 20% massa halo Bima Sakti; (2) Nukleosintesis Big Bang (BBN) dan CMB membatasi Ω_b h^2 ≈ 0,0224 jauh di bawah Ω_m h^2 ≈ 0,143; (3) Gas H_2 dingin dalam halo ekstensif seharusnya menghasilkan emisi atau serapan/flaring yang terdeteksi.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio Ω_DM / Ω_b ≈ 5,4 (Planck 2018); kedalaman optik mikrolensa τ.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan batas fraksi f_MACHO dengan fraksi materi gelap dinamis minimum dari kurva rotasi (f_DM ≥ 75% pada 30 kpc) untuk membuktikan kesenjangan masif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan parameter Planck 2018 (Ω_m = 0,315, Ω_b ≈ 0,049), seluruh materi barionik alam semesta hanya ~15,6% dari massa total, jauh lebih kecil dari yang dibutuhkan kurva rotasi di R &gt; 20 kpc. Latihan: Mengapa gas H I dingin di luar R_HI tidak dapat dihindarkan dari radiasi latar UV ekstragalaksi?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas fisika mikrolensa secara optik geometris penuh.</p>
  <h4>Keterkaitan</h4><p>Mengonfirmasi bahwa hipotesis materi gelap non-barionik lebih konsisten dengan batas kosmologis.</p>
  <h4>Kesalahan umum</h4><p>Menyebutkan bahwa seluruh materi gelap masih mungkin berupa planet pengembara atau katai coklat tanpa memeriksa batas BBN dan mikrolensa.</p>
  <p><strong>Sumber:</strong> Alcock et al. (2000), ApJ 542, 281; Planck Collaboration (2020), A&amp;A 641, A6.</p>
  </details>
  <details>
  <summary><h3>D. Hubungan Rasio Massa–Cahaya Dinamis (M/L)_dyn terhadap Radius</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan secara kuantitatif bagaimana M/L meningkat drastis dari pusat ke tepi terluar galaksi spiral.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung profil radial kumulatif (M/L)_dyn(&lt;R) dan membandingkannya dengan batas populasi bintang normal.</p>
  <h4>Poin bahasan</h4><p>Untuk sistem yang sepenuhnya tersusun dari bintang tua, (M/L)_B ≤ 4–6 M_sun/L_sun dan (M/L)_[3.6] ≤ 0,8 M_sun/L_sun. Dalam galaksi spiral, (M/L)_dyn(&lt;R) naik terus seiring R karena L(&lt;R) melandai eksponensial menuju konstan sementara M(&lt;R) ∝ R terus naik.</p>
  <h4>Definisi &amp; notasi</h4><p>(M/L)_dyn(&lt;R) = [R V_obs^2(R) / G] / L(&lt;R).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung L(&lt;R) kumulatif dari integrasi profil cahaya Bab 7; bagi M_dyn(&lt;R) dengan L(&lt;R) pada beberapa titik radius (1 R_d, 3 R_d, 6 R_d, R_last).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada NGC 3198, di R = 30 kpc (van Albada et al. 1985), rasio (M/L_B)_dyn mencapai ~18 M_sun/L_sun (dan melampaui 25 jika diekstrapolasi ke 50 kpc), berlipat ganda dibanding nilai maksimum piringan bintang M/L_B ≈ 3,6. Latihan: Mengapa nilai (M/L)_dyn lokal pada R = 25 kpc bisa melebihi 100 M_sun/L_sun?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas M/L galaksi eliptis raksasa atau gugus galaksi.</p>
  <h4>Keterkaitan</h4><p>Menjadi diagnostik numerik pelengkap bagi rasio D(R) di Bab 13A.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan (M/L)_dyn pita B terhadap nilai SPS pita 3,6 μm tanpa menyesuaikan pita fotometrinya.</p>
  <p><strong>Sumber:</strong> van Albada et al. (1985), ApJ 295, 305; Roberts &amp; Haynes (1994), ARA&amp;A 32, 115.</p>
  </details>
  <details>
  <summary><h3>E. Keterbatasan Kurva Rotasi dalam Membedakan Sifat Mikro Materi Gelap</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara jujur apa yang dapat dan tidak dapat disimpulkan dari kurva rotasi spiral mengenai sifat partikel materi gelap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membatasi klaim ilmiah studi kasus agar tidak melampaui daya resolusi kinematika gas H I.</p>
  <h4>Poin bahasan</h4><p>Kurva rotasi hanya mengukur komponen percepatan radial total g_obs(R) = V_obs^2(R)/R di bidang tengah galaksi. Oleh sebab itu, data rotasi sangat kuat menguji *distribusi massa* (profil kerapatan), tetapi tidak mampu langsung mendeteksi massa partikel WIMP/axion, penampang interaksi dengan barion biasa, atau memisahkan secara mutlak materi gelap dari modifikasi hukum gravitasi hanya dari satu galaksi.</p>
  <h4>Definisi &amp; notasi</h4><p>Daya kendala observasional (observational constraining power); percepatan radial g_obs(R).</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun tabel dua kolom: &#x27;Hal yang Terbukti Kuat oleh Kurva Rotasi&#x27; vs &#x27;Hal yang Memerlukan Pengamatan Pelengkap (CMB/Lensa/Deteksi Langsung)&#x27;.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Data kurva rotasi galaksi spiral dapat membedakan profil berinti datar dari cusp runcing pada galaksi katai, tetapi memerlukan batas kosmologis untuk memisahkan materi gelap dingin dari alternatif gravitasi pada skala &gt; 1 Mpc. Latihan: Sebutkan satu pengamatan non-spiral yang paling melengkapi batas kurva rotasi (misalnya Bullet Cluster).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas eksperimen deteksi langsung bawah tanah seperti LZ/XENONnT.</p>
  <h4>Keterkaitan</h4><p>Membuka ruang objektif untuk membahas gravitasi termodifikasi MOND dan RAR di Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan bahwa kurva rotasi spiral sendiri telah membuktikan sifat partikel WIMP tanpa bukti tambahan.</p>
  <p><strong>Sumber:</strong> McGaugh (2014), Galaxies 2, 601; Lelli, McGaugh &amp; Schombert (2016), AJ 152, 157.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Gravitasi Termodifikasi (MOND) dan Relasi Percepatan Radial (RAR)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkaji korelasi empiris paling ketat dalam dinamika galaksi spiral — Radial Acceleration Relation (RAR) — serta interpretasinya dalam kerangka materi gelap ΛCDM dan Modified Newtonian Dynamics (MOND).</p>
  <details>
  <summary><h3>A. Formulasi Dasar MOND (Milgrom 1983)</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan hipotesis percepatan karakteristik a_0 yang mampu memprediksi bentuk kurva rotasi hanya dari distribusi barion.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung prediksi kecepatan rotasi MOND pada rezim Newtonian (g ≫ a_0) dan rezim MOND dalam (g ≪ a_0).</p>
  <h4>Poin bahasan</h4><p>Hukum Milgrom (1983): g_obs = g_bar / μ(g_obs/a_0) atau versi invers g_obs = ν(g_bar/a_0) g_bar, dengan skala percepatan universal a_0 ≈ 1,2 × 10^-10 m/s^2 (≈ 3.700 (km/s)^2 / kpc). Dalam batas percepatan rendah (g ≪ a_0), g_obs ≈ √(g_bar a_0) sehingga V_flat^4 = G M_bar a_0.</p>
  <h4>Definisi &amp; notasi</h4><p>a_0 ≈ 1,2 × 10^-10 m/s^2 ≈ 3.703 (km/s)^2 / kpc; fungsi interpolasi standar μ(x) = x/√(1+x^2) atau simple μ(x) = x/(1+x).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji rasio g_bar(R)/a_0 di seluruh radius galaksi untuk melihat di radius mana efek deviasi mulai muncul (umumnya tepat di sekitar tepi piringan optik!).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Galaksi bermassa barionik M_bar = 1 × 10^10 M_sun memiliki prediksi kecepatan datar MOND V_flat = (G M_bar a_0)^(1/4) = (4,3009×10^-6 × 10^10 × 3703)^(1/4) = (1,593×10^8)^(1/4) = 112,3 km/s. Latihan: Mengapa kurva rotasi MOND menjadi datar secara otomatis tanpa memerlukan halo tambahan?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas ekstensi relativistik MOND (seperti TeVeS atau AeST) untuk kosmologi CMB.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan matematis bagi pembacaan RAR empiris pada Bab 14B–14C.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan satuan SI (m/s^2) dan satuan astrofisika ((km/s)^2/kpc) secara tercampur tanpa faktor konversi 1 (km/s)^2/kpc = 3,2408 × 10^-14 m/s^2.</p>
  <p><strong>Sumber:</strong> Milgrom (1983), ApJ 270, 365; Famaey &amp; McGaugh (2012), Living Rev. Relativ. 15, 10.</p>
  </details>
  <details>
  <summary><h3>B. Relasi Percepatan Radial (RAR) — McGaugh, Lelli &amp; Schombert (2016)</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan temuan empiris universal pada 153–175 galaksi SPARC yang mengaitkan percepatan teramati langsung ke percepatan barionik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi persamaan RAR dan menghitung prediksi g_obs dari g_bar pada radius mana pun.</p>
  <h4>Poin bahasan</h4><p>Pada 2.693 titik data independen dari 153 galaksi rotasi (McGaugh et al. 2016), percepatan sentripetal teramati g_obs = V_obs^2/R berkorelasi sangat rapat dengan g_bar = V_bar^2/R mengikuti fungsi: g_obs = g_bar / [1 - exp(-√(g_bar / g_†))], dengan skala percepatan g_† = (1,20 ± 0,02) × 10^-10 m/s^2.</p>
  <h4>Definisi &amp; notasi</h4><p>g_obs (m/s^2); g_bar (m/s^2); g_† = 1,20 × 10^-10 m/s^2; sebaran rms teramati 0,13 dex.</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversi V_obs^2/R dan V_bar^2/R dari seluruh titik radial ke m/s^2; bandingkan residu log10(g_obs) - log10(g_RAR) terhadap ekspektasi galat pengukuran dan variasi Υ_star.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika g_bar = 1,20 × 10^-10 m/s^2 (= g_†), maka 1 - exp(-1) = 0,6321, sehingga g_obs = 1,90 × 10^-10 m/s^2 (sekitar 1,58× lebih besar dari barion saja). Pada g_bar = 1,2 × 10^-11 m/s^2 (0,1 g_†), g_obs ≈ 4,43 × 10^-11 m/s^2 (~3,7× lebih besar). Latihan: Hitung residu dex jika galaksi teramati memiliki g_obs = 5,0 × 10^-11 m/s^2.</p>
  <h4>Batas Cakupan</h4><p>Menegaskan bahwa RAR adalah *hukum empiris* pada data galaksi berotasi, terpisah dari perdebatan interpretasi teoretisnya.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan secara langsung pengamatan aturan Renzo (Bab 6E) ke dalam satu persamaan kuantitatif universal.</p>
  <h4>Kesalahan umum</h4><p>Menyebutkan bahwa RAR bersifat trivial karena g_obs dan g_bar sama-sama memuat pembagi R; padahal keduanya diukur secara independen (kinematika vs fotometri).</p>
  <p><strong>Sumber:</strong> McGaugh, Lelli &amp; Schombert (2016), PRL 117, 201101; Lelli et al. (2017), ApJ 836, 152.</p>
  </details>
  <details>
  <summary><h3>C. Analisis Sebaran Intrinsik RAR dan Sumber Galat Observasional</h3></summary>
  <p><strong>Catatan:</strong> Membedah apakah sebaran 0,13 dex di sekitar kurva RAR sepenuhnya berasal dari galat pengukuran atau mengandung variasi intrinsik halo.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung anggaran galat (error budget) yang menyusun dispersi RAR.</p>
  <h4>Poin bahasan</h4><p>Sumber galat utama: variasi Υ_star (~0,11 dex pada pita 3,6 μm yang merambat menjadi ~0,06 dex pada g_obs), ketidakpastian jarak d, ketidakpastian inklinasi i, dan galat V_obs. Setelah seluruh anggaran galat dijumlahkan secara kuadrat (~0,12 dex), hampir tidak ada ruang tersisa bagi sebaran intrinsik RAR (&lt; 0,05 dex).</p>
  <h4>Definisi &amp; notasi</h4><p>σ_obs ≈ 0,13 dex; σ_expected ≈ 0,12 dex; batas atas σ_int.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah residu Δ(log g) berkorelasi dengan radius R, luminositas L, kecerahan permukaan Σ, atau tipe Hubble T.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ketiadaan korelasi residu RAR terhadap tipe Hubble maupun kecerahan permukaan (HSB vs LSB) menunjukkan bahwa deviasi materi gelap ditentukan oleh *percepatan gravitasi*, bukan sekadar radius fisik R. Latihan: Jelaskan mengapa pada galaksi quase face-on (i &lt; 30°), sebaran RAR akan meningkat tajam.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis statistik hierarkis penuh untuk seluruh sampel SPARC.</p>
  <h4>Keterkaitan</h4><p>Menjadi bukti kuat bagi keteraturan luar biasa dinamika galaksi spiral sebelum diuji di skala gugus.</p>
  <h4>Kesalahan umum</h4><p>Melupakan kontribusi ketidakpastian jarak d saat menghitung batas atas sebaran intrinsik RAR.</p>
  <p><strong>Sumber:</strong> McGaugh, Lelli &amp; Schombert (2016), PRL 117, 201101; Li et al. (2018), A&amp;A 615, A3.</p>
  </details>
  <details>
  <summary><h3>D. Interpretasi ΛCDM vs MOND atas RAR</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan secara objektif bagaimana kosmologi materi gelap dingin (ΛCDM) dan MOND menjelaskan ketatnya RAR.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyajikan kekuatan sekaligus tantangan empiris dari kedua paradigma secara seimbang.</p>
  <h4>Poin bahasan</h4><p>Dalam ΛCDM, RAR muncul secara alami dari hubungan skala massa halo–bintang (abundance matching) ditambah umpan balik barionik pada simulasi hidrodinamika (misalnya EAGLE, FIRE, NIHAO), namun menantang untuk menjelaskan rendahnya sebaran intrinsik dan kemunculan skala universal a_0. Dalam MOND, RAR adalah konsekuensi langsung dari hukum gaya dasar (dengan 1 parameter global a_0 dan M/L), namun MOND masih kesulitan menjelaskan dinamika gugus galaksi dan spektrum CMB tanpa komponen gelap tambahan.</p>
  <h4>Definisi &amp; notasi</h4><p>Skala a_0 ≈ c H_0 / (2π); perbandingan jumlah parameter bebas per galaksi (halo 2–3 vs MOND 0–1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan nilai χ_ν^2 dan sebaran residu kedua paradigma pada galaksi individual yang sama dengan standar prior M/L dan jarak seragam.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada sampel SPARC (Li et al. 2018), model MOND dengan prior jarak/inklinasi/M/L menghasilkan kecocokan ketat pada mayoritas galaksi ber-Q=1, sedangkan beberapa galaksi seperti NGC 3198 menunjukkan ketegangan ringan pada jarak lama yang membaik bila memakai jarak Cepheid. Latihan: Sebutkan satu prediksi unik MOND yang tidak mudah ditiru ΛCDM (misalnya External Field Effect / EFE).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas deteksi langsung EFE secara statistik rinci di luar konsep pengenalannya.</p>
  <h4>Keterkaitan</h4><p>Menjaga keseimbangan ilmiah studi kasus sebagaimana dituntut standar bidang Fisika.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan secara dogmatis bahwa salah satu paradigma sudah 100% mati pada seluruh skala kosmik hanya dari data kurva rotasi.</p>
  <p><strong>Sumber:</strong> Famaey &amp; McGaugh (2012), Living Rev. Relativ. 15, 10; Navarro et al. (2017), MNRAS 471, 1841; Li et al. (2018), A&amp;A 615, A3.</p>
  </details>
  <details>
  <summary><h3>E. Pembandingan Langsung Fit Halo NFW vs MOND pada Kurva Rotasi</h3></summary>
  <p><strong>Catatan:</strong> Menyusun prosedur evaluasi head-to-head antara model halo dua parameter dan model MOND satu parameter pada satu galaksi target.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menginterpretasikan grafik perbandingan kurva rotasi dan residu ternormalisasi (V_obs - V_mod)/σ_V.</p>
  <h4>Poin bahasan</h4><p>Jalankan fit MCMC dengan prior jarak d, inklinasi i, dan Υ_star yang identik untuk keduanya. Bandingkan χ_ν^2, BIC, serta apakah parameter Υ_star yang diperlukan masuk akal secara SPS.</p>
  <h4>Definisi &amp; notasi</h4><p>Residu ternormalisasi z_k = (V_obs,k - V_mod,k) / σ_V,k; nilai BIC_NFW vs BIC_MOND.</p>
  <h4>Rumus &amp; prosedur</h4><p>Inspeksi visual residu z_k terhadap radius R: apakah kedua model menghasilkan residu acak di sekitar 0, atau muncul tren gelombang (S-shape) sistematis di bagian dalam?</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pola gelombang S-shape pada residu NFW sering menandakan bahwa cusp r^-1 terlalu tajam di bagian dalam dibanding data galaksi katai. Latihan: Mengapa model MOND sering memiliki keunggulan otomatis pada kriteria BIC karena hanya memakai Υ_star tanpa 2 parameter halo?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas uji komparatif di luar galaksi spiral (seperti eliptis raksasa atau gugus).</p>
  <h4>Keterkaitan</h4><p>Prosedur ini diterapkan secara konkret pada studi kasus NGC 3198 di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan fit MOND yang jaraknya dibiarkan bebas melawan fit NFW yang jaraknya dikunci.</p>
  <p><strong>Sumber:</strong> Li et al. (2018), A&amp;A 615, A3; Li et al. (2020), ApJS 247, 31.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Relasi Tully–Fisher Barionik (BTFR) dan Konsekuensi Galaksi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghubungkan pengukuran kurva rotasi individual (V_flat) ke salah satu hukum penskalaan paling presisi di astrofisika ekstragalaksi: Baryonic Tully–Fisher Relation.</p>
  <details>
  <summary><h3>A. Dari Tully–Fisher Klasik ke Tully–Fisher Barionik</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa mengganti luminositas L dengan massa barionik total M_bar menghilangkan patahan pada ujung galaksi katai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung M_bar = M_star + M_gas dan mengevaluasi kelurusan BTFR di seluruh rentang massa.</p>
  <h4>Poin bahasan</h4><p>Relasi Tully–Fisher klasik (1977) mengaitkan luminositas optik L ∝ V^α (α ≈ 3–4), tetapi melengkung turun pada galaksi katai kaya gas. McGaugh et al. (2000) menemukan bahwa dengan memakai massa barionik total M_bar = M_star + 1,33 M_HI, hubungan kembali lurus sempurna melintasi ~5 orde magnitudo massa: M_bar = A V_flat^s.</p>
  <h4>Definisi &amp; notasi</h4><p>M_bar = M_star + M_gas (M_sun); V_flat (km/s); kemiringan s ≈ 3,7–4,0; normalisasi A ≈ 47–50 M_sun (km/s)^-4.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan V_flat dihitung dengan algoritma kedataran 5% (Bab 6C) dan M_star memakai pita NIR (3,6 μm) dengan Υ fidusial seragam.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan relasi s = 4 dan A = 47 M_sun/(km/s)^4, galaksi ber-V_flat = 150 km/s diprediksi memiliki M_bar = 47 × (150)^4 = 2,38 × 10^10 M_sun. Untuk galaksi katai V_flat = 50 km/s, M_bar = 47 × (50)^4 = 2,94 × 10^8 M_sun. Latihan: Mengapa relasi klasik L–V melengkung turun di V_flat = 50 km/s?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas koreksi evolusi BTFR terhadap redshift tinggi (z &gt; 0,5, domain Buku 27).</p>
  <h4>Keterkaitan</h4><p>Menempatkan studi kasus NGC 3198 pada peta populasi galaksi spiral luas (Bab 17).</p>
  <h4>Kesalahan umum</h4><p>Mencampur lebar garis W_50 yang belum dikoreksi dengan V_flat dari kurva rotasi terurai pada satu regresi BTFR.</p>
  <p><strong>Sumber:</strong> Tully &amp; Fisher (1977), A&amp;A 54, 661; McGaugh et al. (2000), ApJ 533, L99; Lelli et al. (2019), MNRAS 484, 3267.</p>
  </details>
  <details>
  <summary><h3>B. Penentuan Kemiringan, Titik Nol, dan Sebaran Intrinsik BTFR</h3></summary>
  <p><strong>Catatan:</strong> Memahami sensitivitas kemiringan s BTFR terhadap definisi kecepatan (V_max vs V_flat vs W_50) dan rasio M/L.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan hasil BTFR berbasis V_flat terhadap prediksi teori ΛCDM dan MOND.</p>
  <h4>Poin bahasan</h4><p>Pada sampel SPARC (Lelli et al. 2019), penggunaan V_flat memberi kemiringan s = 3,85 ± 0,09 dengan sebaran ortogonal intrinsik luar biasa kecil (~0,026 dex atau &lt; 0,10 dex dalam massa!). Penggunaan V_max pada puncak dalam menghasilkan kemiringan lebih landai (s ≈ 3,5) dan sebaran lebih lebar.</p>
  <h4>Definisi &amp; notasi</h4><p>Kemiringan s; titik nol (zero point) log10(A); sebaran intrinsik σ_int (dex).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan regresi ortogonal (orthogonal distance regression) yang memasukkan galat di kedua sumbu (log V_flat dan log M_bar) secara simetris.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Galat 0,03 dex dalam log10(V_flat) (~7% dalam kecepatan) akibat galat inklinasi merambat 4× lebih besar menjadi 0,12 dex (~32%) dalam log10(M_bar). Latihan: Bandingkan kemiringan s = 3,85 dengan prediksi MOND (s = 4,0 eksak) dan prediksi virial ΛCDM murni (s = 3,0 jika fraksi barion f_b konstan).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik regresi Bayesian bivariat penuh untuk sensor data tak lengkap.</p>
  <h4>Keterkaitan</h4><p>Menjadi metrik kalibrasi penting ketika mengevaluasi konsistensi jarak suatu galaksi (Bab 15C).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan korelasi antar-sumbu (bias jarak memengaruhi M_bar ∝ d^2 tetapi tidak memengaruhi V_flat).</p>
  <p><strong>Sumber:</strong> Lelli et al. (2019), MNRAS 484, 3267; McGaugh (2012), AJ 143, 40.</p>
  </details>
  <details>
  <summary><h3>C. Penggunaan BTFR sebagai Indikator Jarak Independen</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan BTFR yang telah dikalibrasi untuk menaksir jarak galaksi spiral di luar jangkauan indikator Cepheid.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung jarak d_BTFR dan ketidakpastiannya dari fluks total dan kecepatan datar V_flat.</p>
  <h4>Poin bahasan</h4><p>Karena M_bar ∝ d^2 sementara V_flat tidak bergantung pada jarak, perbandingan antara massa barionik teramati pada jarak uji d_0 dan massa prediksi M_BTFR(V_flat) menghasilkan jarak: d_BTFR = d_0 √(M_BTFR / M_bar(d_0)).</p>
  <h4>Definisi &amp; notasi</h4><p>d_BTFR (Mpc); modulus jarak μ = 5 log10(d_BTFR) + 25; galat relatif jarak σ_d / d.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan koefisien BTFR terkalibrasi Cepheid/TRGB; rambatkan galat inklinasi δi sebagai penyumbang galat terbesar bagi d_BTFR.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika galaksi pada jarak asumsi d_0 = 20 Mpc memiliki M_bar = 1,6 × 10^10 M_sun tetapi V_flat-nya memprediksi M_BTFR = 2,5 × 10^10 M_sun, maka jarak BTFR-nya adalah d_BTFR = 20 × √(2,5/1,6) = 25,0 Mpc. Latihan: Hitung galat jarak σ_d/d jika galat V_flat adalah 5%.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penentuan konstanta Hubble H_0 dari sampel BTFR skala kosmologis.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan mengapa ketidaksesuaian BTFR sering mendeteksi kesalahan jarak atau inklinasi pada galaksi target.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan galaksi berinklinasi rendah (i &lt; 35°) untuk penentuan jarak BTFR sehingga galat δd melonjak &gt; 25%.</p>
  <p><strong>Sumber:</strong> Schombert, McGaugh &amp; Lelli (2020), AJ 160, 71; Tully et al. (2013), AJ 146, 86.</p>
  </details>
  <details>
  <summary><h3>D. Ketiadaan Residu Kecerahan Permukaan pada BTFR</h3></summary>
  <p><strong>Catatan:</strong> Memahami paradoks historis mengapa galaksi HSB padat dan galaksi LSB renggang bermassa sama berputar dengan kecepatan yang persis sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merumuskan argumen ketidakpekaan BTFR terhadap radius piringan R_d dan Σ_0.</p>
  <h4>Poin bahasan</h4><p>Pada prediksi Newtonian tanpa halo, V^2 ∝ G M / R_d ∝ √(M Σ_0), sehingga galaksi HSB harus berputar lebih cepat daripada galaksi LSB bermassa sama. Faktanya, residu BTFR sama sekali tidak berkorelasi dengan kerapatan permukaan pusat Σ_0 atau radius R_d!</p>
  <h4>Definisi &amp; notasi</h4><p>Residu BTFR Δlog M_bar; korelasi terhadap log Σ_0 dan log R_d.</p>
  <h4>Rumus &amp; prosedur</h4><p>Plot residu BTFR terhadap kecerahan permukaan pusat μ_0^[3.6] dari 16 hingga 24 mag/arcsec^2 untuk memverifikasi kemiringan nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Galaksi raksasa LSB seperti Malin 1 atau UGC 128 memiliki R_d jauh lebih besar dari galaksi HSB bermassa setara, tetapi menempati garis BTFR yang sama dengan deviasi &lt; 0,1 dex. Latihan: Mengapa hal ini menuntut adanya korelasi ketat antara kerapatan permukaan halo materi gelap dan kerapatan permukaan barion?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penjelasan hidro-kosmologis lengkap dalam simulasi pembentukan galaksi.</p>
  <h4>Keterkaitan</h4><p>Melengkapi teka-teki konspirasi piringan–halo (Bab 10D) dari sisi statistik sampel.</p>
  <h4>Kesalahan umum</h4><p>Mengira sebaran BTFR disebabkan oleh perbedaan Σ_0 sebelum memeriksa korelasi terhadap galat inklinasi.</p>
  <p><strong>Sumber:</strong> Zwaan et al. (1995), MNRAS 273, L35; Lelli et al. (2019), MNRAS 484, 3267.</p>
  </details>
  <details>
  <summary><h3>E. Integrasi BTFR dengan Relasi Massa Halo–Bintang (SHMR)</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan sumbu V_flat pada BTFR dengan hubungan kosmologi antara massa bintang M_star dan massa virial halo M_200.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menaksir fraksi efisiensi pembentukan bintang f_b = M_bar / (f_c M_200) dari posisi galaksi di BTFR.</p>
  <h4>Poin bahasan</h4><p>Dalam ΛCDM, massa halo M_200 ∝ V_200^3, sedangkan M_bar ∝ V_flat^3,85. Selisih eksponen ~0,85 ini menyiratkan bahwa efisiensi penyimpanan barionik f_b menurun sistematis menuju galaksi bermassa lebih kecil (akibat ejeksi angin supernova di sumur potensial dangkal).</p>
  <h4>Definisi &amp; notasi</h4><p>Fraksi barionik kosmik f_c = Ω_b / Ω_m ≈ 0,156; rasio M_bar / M_200; rasio V_flat / V_200.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan relasi abundance matching (Moster et al. 2013) bersama relasi BTFR untuk memperkirakan M_200 galaksi spiral dari M_star.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Galaksi spiral seperti Bima Sakti/NGC 3198 (M_200 ≈ 10^12 M_sun) mengubah sekitar ~20–25% barion kosmiknya menjadi bintang dan gas dingin, sedangkan katai (M_200 ≈ 10^10 M_sun) hanya &lt; 5%. Latihan: Jelaskan mengapa pada galaksi sangat masif (M_200 &gt; 10^13 M_sun), efisiensi kembali turun akibat umpan balik AGN.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas fisika umpan balik AGN pada galaksi eliptis raksasa (domain Buku 27).</p>
  <h4>Keterkaitan</h4><p>Menjadi penghubung kuantitatif menuju sintesis studi kasus di Bab 16 dan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan secara langsung V_flat dengan kecepatan virial V_200 tanpa mengoreksi efek konsentrasi halo c_200.</p>
  <p><strong>Sumber:</strong> McGaugh et al. (2010), ApJ 708, L14; Moster, Naab &amp; White (2013), MNRAS 428, 3121.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Studi Kasus Terintegrasi: NGC 3198 dari Kubus H I hingga Inferensi Halo</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjalankan seluruh alur kerja Bab 1–15 secara konkret dan terpadu pada galaksi tolok ukur klasik paling ikonik dalam sejarah materi gelap: NGC 3198.</p>
  <details>
  <summary><h3>A. Profil Dasar NGC 3198, Jarak Cepheid, dan Kualitas Data H I</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan seluruh parameter observasional dan metadata multi-survei NGC 3198 sebagai fondasi analisis terintegrasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merangkum sifat morfologi, jarak, inklinasi, serta jangkauan data WSRT, THINGS, dan HALOGAS untuk NGC 3198.</p>
  <h4>Poin bahasan</h4><p>NGC 3198 adalah galaksi spiral berpalang lemah tipe SB(rs)c (tanpa pendamping terang dekat), jarak Cepheid HST d = 13,8 ± 0,5 Mpc (Kelson et al. 1999; Freedman et al. 2001), kecepatan sistemik v_sys ≈ 660 km/s, inklinasi kinematik rata-rata i ≈ 71,5°, PA ≈ 215°, R_d ≈ 2,7–3,1 kpc (tergantung pita). Piringan H I terukur mulus hingga R &gt; 30–48 kpc.</p>
  <h4>Definisi &amp; notasi</h4><p>Tipe SB(rs)c; d = 13,8 ± 0,5 Mpc; skala 1&quot; = 66,9 pc; M_HI ≈ 1,0 × 10^10 M_sun (pada d = 13,8 Mpc).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan kurva rotasi historis Begeman (1989, WSRT) dengan de Blok et al. (2008, THINGS) dan Gentile et al. (2013, HALOGAS) untuk menunjukkan kestabilan hasil lintas dekade.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada jarak d = 13,8 Mpc (skala 66,9 pc/&quot;), jangkauan 450&quot; bersesuaian dengan R = 30,1 kpc. Latihan: Skala ulang radius R = 30 kpc yang dilaporkan van Albada et al. (1985) pada d_lama = 9,2 Mpc ke jarak Cepheid modern 13,8 Mpc.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas detail teknis konfigurasi antena WSRT/VLA (domain Buku 14).</p>
  <h4>Keterkaitan</h4><p>Menjadi input tervalidasi bagi pemodelan tilted-ring di Bab 16B dan dekomposisi massa di Bab 16C–16D.</p>
  <h4>Kesalahan umum</h4><p>Mencampur nilai massa atau R_d dari van Albada et al. (1985, d = 9,2 Mpc) langsung dengan data THINGS (d = 13,8 Mpc) tanpa penskalaan ulang 1,5×.</p>
  <p><strong>Sumber:</strong> van Albada et al. (1985), ApJ 295, 305; Begeman (1989), A&amp;A 223, 47; de Blok et al. (2008), AJ 136, 2648; Gentile et al. (2013), A&amp;A 554, A125.</p>
  </details>
  <details>
  <summary><h3>B. Rekonstruksi Kurva Rotasi Tilted-Ring dan Komponen Ekstraplanar</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan hasil ekstraksi kurva rotasi NGC 3198 dari metode 2D dan 3D beserta verifikasi diagram PV dan gas ekstraplanar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi kesimetrian sisi mendekat-menjauh dan mengkuantifikasi efek gas ekstraplanar pada NGC 3198.</p>
  <h4>Poin bahasan</h4><p>Kurva rotasi naik cepat dari 0 ke ~150 km/s di dalam R ≈ 6 kpc, lalu bertahan datar sangat stabil di V_flat ≈ 150 ± 3 km/s hingga R ≈ 30–40 kpc. Data HALOGAS yang lebih dalam mendeteksi emisi gas ekstraplanar redup (lagging ~15 km/s di atas bidang tengah di R &gt; 510&quot;), namun kurva rotasi bidang tengah utama tetap konsisten dengan Begeman (1989) dan THINGS.</p>
  <h4>Definisi &amp; notasi</h4><p>V_flat ≈ 150 km/s; variasi warp Δi ~ 3°–6° di luar R &gt; 20 kpc; komponen lag V_2,rot ≈ 15 km/s.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa konsistensi tiga kurva: Begeman (1989), THINGS (2008), dan HALOGAS (2013) pada radius tumpang tindih 5–30 kpc.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Selisih rata-rata antara kurva rotasi THINGS dan Begeman di seluruh rentang 10–30 kpc hanya &lt; 3–4 km/s (lebih kecil dari σ_gas lokal ~8 km/s). Latihan: Mengapa deteksi komponen gas ekstraplanar yang berotasi lebih lambat justru penting agar ia tidak menurunkan V_rot momen 1 bidang tengah?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan dinamik air mancur galaksi pembentuk gas ekstraplanar.</p>
  <h4>Keterkaitan</h4><p>Menyediakan array (R, V_obs, σ_V) final NGC 3198 untuk dekomposisi massa di Bab 16C–16D.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan perbedaan resolusi berkas di R &lt; 3 kpc antara data lama WSRT dan data resolusi tinggi THINGS.</p>
  <p><strong>Sumber:</strong> Begeman (1989), A&amp;A 223, 47; de Blok et al. (2008), AJ 136, 2648; Gentile et al. (2013), A&amp;A 554, A125.</p>
  </details>
  <details>
  <summary><h3>C. Dekomposisi Barionik NGC 3198 (Spitzer 3,6 μm + H I)</h3></summary>
  <p><strong>Catatan:</strong> Membangun kurva V_disk(R), V_bulge(R), dan V_gas(R) NGC 3198 dari fotometri inframerah dekat dan peta momen 0 H I.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung massa bintang dan massa gas NGC 3198 serta menyusun V_bar(R) total.</p>
  <h4>Poin bahasan</h4><p>Di pita 3,6 μm (SPARC), piringan bintang NGC 3198 sangat mulus dengan sedikit kelebihan cahaya pusat (pseudo-bulge minor). Pada Υ_disk^[3.6] = 0,5 M_sun/L_sun, diperoleh V_disk,max ≈ 105–115 km/s dan massa bintang M_star ≈ 1,9–2,5 × 10^10 M_sun, sedangkan M_gas = 1,33 M_HI ≈ 1,3 × 10^10 M_sun (berkontribusi dominan di R &gt; 20 kpc di antara komponen barionik).</p>
  <h4>Definisi &amp; notasi</h4><p>M_star, M_gas, M_bar; V_disk(R), V_gas(R), V_bar(R).</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan integrator Casertano (Bab 9C) dengan ketebalan piringan z_0 ≈ 0,5 kpc dan kalikan Υ_disk = 0,5; jumlahkan kuadrat bersama V_gas(R) (mempertahankan tanda negatif di pusat lubang H I bila ada).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada R = 30 kpc, V_gas (~55 km/s) dan V_disk (~65 km/s) menghasilkan V_bar ≈ √(55^2 + 65^2) = 85,1 km/s, sementara V_obs = 150 km/s sehingga V_DM = √(150^2 - 85,1^2) = 123,5 km/s. Latihan: Hitung persentase kontribusi halo materi gelap terhadap V_obs^2 di R = 30 kpc (≈ 67,8%).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan populasi bintang spektroskopi bintang demi bintang pada NGC 3198.</p>
  <h4>Keterkaitan</h4><p>Menyediakan V_bar(R) tervalidasi untuk perbandingan model halo dan MOND di Bab 16D.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan pita B tanpa koreksi ekstingsi debu untuk menaksir V_disk pusat.</p>
  <p><strong>Sumber:</strong> de Blok et al. (2008), AJ 136, 2648; Lelli, McGaugh &amp; Schombert (2016), AJ 152, 157.</p>
  </details>
  <details>
  <summary><h3>D. Fit Halo ISO, NFW, dan MOND pada NGC 3198</h3></summary>
  <p><strong>Catatan:</strong> Menjalankan perbandingan head-to-head ketiga model utama terhadap kurva rotasi NGC 3198 hingga radius terluar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi trade-off χ_ν^2, BIC, dan kewajaran parameter fisik (Υ_disk, r_c, c_200) pada NGC 3198.</p>
  <h4>Poin bahasan</h4><p>Pada analisis modern (de Blok et al. 2008; Gentile et al. 2013; Li et al. 2020), baik model ISO (berinti datar) maupun model NFW (c_200 ≈ 6–10) sama-sama mampu mereproduksi bentuk kurva datar NGC 3198 dengan baik (χ_ν^2 ≈ 1–2), meski ISO sedikit lebih unggul pada titik-titik terdalam bila Υ_disk dinaikkan. Model MOND juga cocok secara garis besar di bagian luar pada jarak Cepheid 13,8 Mpc dengan sedikit ketegangan lokal di bagian dalam.</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter halo (ρ_0, r_c) ISO; (c_200, V_200) NFW; (d, Υ_disk) MOND; χ_ν^2 dan BIC.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun tabel perbandingan hasil fit: Nama Model / k / Υ_disk / Parameter Halo / χ_ν^2 / BIC / Catatan Fisis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada R = 30 kpc, massa halo materi gelap terkurung NGC 3198 sekitar ~1,1 × 10^11 M_sun, dibanding massa barionik ~3,5 × 10^10 M_sun (rasio M_DM/M_bar ≈ 3,1–4,0 bergantung pada pilihan Υ_disk). Latihan: Mengapa NGC 3198 sangat ikonik sebagai bukti eksistensi materi gelap namun kurang sensitif dibanding galaksi katai dalam membedakan cusp vs core?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas fitting model SIDM atau fuzzy dark matter eksotis pada NGC 3198.</p>
  <h4>Keterkaitan</h4><p>Merangkum seluruh rangkaian metodologi Bab 1–15 ke dalam satu contoh tuntas yang dapat direproduksi.</p>
  <h4>Kesalahan umum</h4><p>Mengutip hasil kecocokan MOND lama sebelum jarak Cepheid 13,8 Mpc ditetapkan.</p>
  <p><strong>Sumber:</strong> de Blok et al. (2008), AJ 136, 2648; Gentile et al. (2013), A&amp;A 554, A125; Li et al. (2020), ApJS 247, 31.</p>
  </details>
  <details>
  <summary><h3>E. Reproduksi Studi Kasus dan Checklist Laporan Publikasi</h3></summary>
  <p><strong>Catatan:</strong> Menyusun paket pelaporan standar agar hasil pengukuran rotasi galaksi spiral dapat diaudit dan direproduksi peneliti lain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghasilkan daftar artefak wajib dari studi kasus rotasi spiral lengkap.</p>
  <h4>Poin bahasan</h4><p>Artefak minimal: (1) metadata FITS kubus data dan referensi jarak/inklinasi; (2) peta momen 0/1/2 dan diagram PV dengan overlay kurva rotasi; (3) tabel (R, V_obs, σ_V, V_gas, v_disk, v_bulge); (4) plot dekomposisi massa + panel residu; (5) posteriors MCMC/tabel parameter + uji sensitivitas; (6) posisi galaksi di BTFR dan RAR.</p>
  <h4>Definisi &amp; notasi</h4><p>Format tabel ASCII/FITS standar (mengikuti konvensi SPARC `Rotmod_LTG`); panel residu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan uji reproduksi mandiri: pastikan pembaca lain hanya dengan tabel (R, V_obs, σ_V, V_gas, v_disk, v_bulge) dapat memperoleh ulang nilai χ^2 yang persis sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tabel SPARC NGC 3198 menyajikan 43 titik radial berformat 8 kolom baku (Rad, Vobs, errV, Vgas, Vdisk, Vbul, SBdisk, SBbul) yang terbuka untuk umum. Latihan: Periksa kolom mana yang hilang jika seseorang hanya menerbitkan gambar grafik kurva rotasi PNG.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas manajemen repositori kode Git/Zenodo secara teknis.</p>
  <h4>Keterkaitan</h4><p>Menjadi standar keluaran sebelum membandingkan NGC 3198 dengan galaksi lain di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menerbitkan grafik kurva rotasi tanpa menyertakan nilai σ_V dan tabel profil barionik terpisah.</p>
  <p><strong>Sumber:</strong> Lelli, McGaugh &amp; Schombert (2016), AJ 152, 157; Li et al. (2020), ApJS 247, 31.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Perbandingan Lintas Galaksi Spiral, Katai, dan Tipe Lain (Rujuk Buku 30)</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas temuan studi kasus tunggal NGC 3198 ke spektrum penuh populasi galaksi — dari katai kaya gas, spiral raksasa, hingga perbandingan terhadap eliptis dan lentikular (rujuk Buku 30).</p>
  <details>
  <summary><h3>A. Bima Sakti (Milky Way) sebagai Pembanding Rumah Kita</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kurva rotasi eksternal NGC 3198 terhadap pengukuran kurva rotasi internal Bima Sakti (rujuk Buku 26).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan metode kinematika eksternal (H I 21 cm) dari metode internal (Gaia, maser VLBI, metode kurva tangen).</p>
  <h4>Poin bahasan</h4><p>Bima Sakti memiliki kecepatan sirkular lokal di radius Matahari R_0 ≈ 8,18 kpc sebesar Θ_0 ≈ 230–236 km/s dan kurva rotasi datar hingga R ≈ 20–25 kpc yang sedikit menurun pelan di luar. Berbeda dari galaksi eksternal, pengukurannya harus mengoreksi gerak Matahari dan bergantung pada astrometri presisi.</p>
  <h4>Definisi &amp; notasi</h4><p>R_0 = 8,18 kpc; Θ_0 ≈ 230–236 km/s; V_LSR.</p>
  <h4>Rumus &amp; prosedur</h4><p>Plot kurva rotasi NGC 3198 dan Bima Sakti bersama dalam satuan ternormalisasi R/R_d dan V/V_flat untuk menilai keseragaman bentuknya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan M_bar Bima Sakti ≈ 6 × 10^10 M_sun dan V_flat ≈ 220–230 km/s, Bima Sakti duduk tepat di atas relasi BTFR yang sama dengan NGC 3198 (M_bar ≈ 3,5 × 10^10 M_sun, V_flat ≈ 150 km/s). Latihan: Sebutkan satu keuntungan dan satu kesulitan utama mengukur kurva rotasi dari dalam Bima Sakti.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang profil lengkap struktur lengan spiral dan bulge Bima Sakti (milik Buku 26).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan secara langsung temuan Buku 32 dengan Buku 26 di rumpun yang sama.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan konstanta IAU lama (R_0 = 8,5 kpc, Θ_0 = 220 km/s) tanpa menyelaraskan ke referensi Gaia/GRAVITY terbaru.</p>
  <p><strong>Sumber:</strong> Eilers et al. (2019), ApJ 871, 120; Reid et al. (2019), ApJ 885, 131.</p>
  </details>
  <details>
  <summary><h3>B. Galaksi Spiral Masif vs Spiral Katai dan LSB (DDO 154, NGC 2403, NGC 6503)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan empat rezim massa dan kerapatan permukaan di sepanjang deret utama galaksi cakram.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan pergeseran dominasi barionik-ke-materi gelap dari spiral besar ke katai gas.</p>
  <h4>Poin bahasan</h4><p>NGC 2403 (V_flat ≈ 134 km/s, spiral Sc sedang), NGC 6503 (V_flat ≈ 116 km/s, spiral Sc kompak), NGC 3198 (V_flat ≈ 150 km/s, SBc klasik), dan DDO 154 (V_flat ≈ 47 km/s, katai Ir sangat kaya gas dengan M_gas/M_star &gt; 3 dan f_DM &gt; 90% di luar). Pada galaksi katai seperti DDO 154, V_star sangat kecil sehingga koreksi ketidakpastian Υ_star nyaris tak relevan.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio gas-ke-bintang M_gas / M_star; fraksi materi gelap pusat f_DM(R_d).</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun matriks perbandingan 4 kolom (Galaksi / V_flat / M_gas/M_star / Dominasi Halo di 2 R_d) untuk memvisualisasikan tren massa.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada DDO 154 (d ≈ 4,0 Mpc), massa gas H I+He (~4 × 10^8 M_sun) berkali-kali lipat melebihi massa bintang, menjadikannya laboratorium paling bersih bagi uji profil halo (bebas degenerasi Υ_star!). Latihan: Mengapa DDO 154 sangat disukai untuk menguji masalah cusp–core dibanding NGC 3198?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas proses pendinginan gas atau evolusi metalisitas galaksi katai (milik Buku 27).</p>
  <h4>Keterkaitan</h4><p>Memperluas validitas prosedur studi kasus NGC 3198 ke rezim ekstrem LSB dan katai.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan galaksi katai kaya gas juga memiliki bulge sferis masif seperti spiral Sa–Sb.</p>
  <p><strong>Sumber:</strong> de Blok et al. (2008), AJ 136, 2648; Oh et al. (2011), AJ 141, 193; Lelli, McGaugh &amp; Schombert (2016), AJ 152, 157.</p>
  </details>
  <details>
  <summary><h3>C. Galaksi Lentikular (S0) dan Perbandingan dengan Galaksi Eliptis (Rujuk Buku 30)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan batas penerapan metode kurva rotasi H I saat beralih dari spiral kaya gas ke galaksi tipe awal miskin gas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan perbedaan pelacak kinematika utama antara spiral, S0, dan eliptis.</p>
  <h4>Poin bahasan</h4><p>Galaksi eliptis (E) dan sebagian besar S0 memiliki sedikit gas H I dingin dan didominasi oleh gerak acak bintang (V/σ &lt; 1), sehingga diteliti lewat spektroskopi bintang medan integral (IFS, misalnya ATLAS3D/MaNGA) dan pemodelan Jeans/Schwarzschild — bukan tilted-ring H I. Namun, sejumlah kecil S0 kaya gas (dan data cincin H I luar) tetap mematuhi BTFR dan RAR yang sama (rujuk Buku 30).</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter dukungan rotasi λ_R atau V/σ; pemodelan Jeans Anisotropic Multi-Gaussian Expansion (JAM).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan posisi galaksi tipe awal (S0/E dari data X-ray/IFS) pada bidang percepatan radial RAR terhadap spiral SPARC.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Survei Lelli et al. (2017) menunjukkan bahwa sampel galaksi tipe awal dengan kinematika gas CO/H I atau sinar-X jatuh sejajar pada hubungan RAR yang sama dengan galaksi spiral. Latihan: Jelaskan mengapa pada galaksi eliptis murni, kita tidak dapat langsung menyetarakan V_rot dengan V_c = √(R dΦ/dR).</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan secara detail morfologi atau populasi galaksi aktif/eliptis (domain Buku 25 dan Buku 30).</p>
  <h4>Keterkaitan</h4><p>Menjalankan rujukan silang eksplisit yang diminta Batas Cakupan menuju Buku 30.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan rumus asymmetric drift tipis gas pada galaksi eliptis panas yang ditopang tekanan 3D.</p>
  <p><strong>Sumber:</strong> Cappellari et al. (2011), MNRAS 416, 1680; Lelli et al. (2017), ApJ 836, 152.</p>
  </details>
  <details>
  <summary><h3>D. Galaksi Spiral Berinteraksi, Asimetris, dan Di Dalam Gugus</h3></summary>
  <p><strong>Catatan:</strong> Menilai kapan asumsi dasar kesetimbangan gravitasi terisolasi runtuh akibat lingkungan padat gugus galaksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi tanda ram-pressure stripping dan pemotongan ekor H I pada kurva rotasi galaksi gugus.</p>
  <h4>Poin bahasan</h4><p>Di dalam gugus padat (seperti Virgo atau Coma), galaksi spiral mengalami ram-pressure stripping yang menyapu gas H I luar dan memotong kurva rotasi pada radius kecil (R_HI &lt; R_25), sehingga menghalangi deteksi V_flat asimtotik. Interaksi pasang surut juga memicu lopsidedness dan aliran non-sirkular berat.</p>
  <h4>Definisi &amp; notasi</h4><p>Radius pemotongan H I R_HI / R_opt; parameter defisiensi H I DEF_HI.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan nilai DEF_HI dan simetri peta momen 0/1 galaksi target terhadap populasi lapangan terisolasi (field galaxies).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Galaksi spiral di inti Gugus Virgo sering memiliki DEF_HI &gt; 0,5 (kehilangan &gt; 70% gas H I normalnya) sehingga hanya memiliki kurva rotasi pendek di R &lt; 10 kpc. Latihan: Mengapa galaksi gugus tidak boleh dimasukkan tanpa penyaringan ketat ke dalam kalibrasi BTFR?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas hidrodinamika simulasi ram-pressure stripping (domain Buku 27 dan 29).</p>
  <h4>Keterkaitan</h4><p>Menjelaskan kembali alasan kriteria isolasi lingkungan pada seleksi target Bab 1C.</p>
  <h4>Kesalahan umum</h4><p>Menafsirkan kurva rotasi pendek yang terpotong ram-pressure sebagai bukti ketiadaan halo materi gelap.</p>
  <p><strong>Sumber:</strong> Haynes &amp; Giovanelli (1984), AJ 89, 758; Chung et al. (2009), AJ 138, 1741.</p>
  </details>
  <details>
  <summary><h3>E. Kurva Rotasi pada Redshift Tinggi (z ≈ 1–2,5)</h3></summary>
  <p><strong>Catatan:</strong> Meninjau tantangan instrumen dan temuan mutakhir tentang kurva rotasi galaksi cakram di era puncak pembentukan bintang (cosmic noon).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan kurva rotasi spiral lokal (z = 0) dengan galaksi pembentuk bintang pada z ≈ 1–2.</p>
  <h4>Poin bahasan</h4><p>Pada z &gt; 1, garis H I 21 cm terlalu redup untuk terdeteksi secara resolusi spasial, sehingga studi menggunakan garis Hα (SINS/KMOS3D) atau [C II]/CO (ALMA). Banyak galaksi masif pada z ≈ 1–2 tampak memiliki kurva rotasi *menurun* di bagian luar akibat tingginya fraksi barionik pusat, dispersi turbulen gas besar (σ_gas ≈ 30–80 km/s), dan koreksi asymmetric drift yang sangat besar.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio V_rot / σ_gas; koreksi asymmetric drift tinggi; pengaruh beam smearing ekstrem.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung besarnya koreksi V_AD^2 pada σ_gas = 50 km/s dan V_rot = 150 km/s (sangat jauh lebih besar dibanding spiral lokal yang σ_gas ≈ 10 km/s!).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Studi Genzel et al. (2017) pada enam galaksi masif z ≈ 0,9–2,4 melaporkan fraksi materi gelap yang lebih rendah di dalam R_e dibanding galaksi lokal, meski perdebatan tentang efek asymmetric drift dan ketebalan piringan masih berlangsung. Latihan: Mengapa 3D-Barolo sangat esensial untuk kubus data IFU z ≈ 2?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembentukan galaksi pertama pada z &gt; 6 oleh JWST (domain Kosmologi/Buku 27).</p>
  <h4>Keterkaitan</h4><p>Menempatkan pengukuran z = 0 dalam perspektif evolusi kosmik.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan kurva rotasi z = 2 yang belum dikoreksi asymmetric drift langsung terhadap kurva H I z = 0.</p>
  <p><strong>Sumber:</strong> Genzel et al. (2017), Nature 543, 397; Di Teodoro &amp; Fraternali (2015), MNRAS 451, 3021.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Sintesis Cabang Galaksi dan Medium Antarbintang serta Arah Riset Mutakhir</h2></summary>
<p><strong>Catatan:</strong> Sebagai penutup studi kasus dan buku terakhir dalam rumpun Galaksi dan Medium Antarbintang, bab ini menyatukan seluruh benang merah Buku 25–32 dan menatap era survei interferometri radio generasi berikutnya.</p>
  <details>
  <summary><h3>A. Peta Sintesis Rumpun Galaksi dan Medium Antarbintang (Buku 25–32)</h3></summary>
  <p><strong>Catatan:</strong> Mengintegrasikan pemahaman morfologi (Buku 25), struktur Bima Sakti (Buku 26), evolusi (Buku 27), medium antarbintang (Buku 28–29), populasi galaksi (Buku 30–31), dan bukti kinematika rotasi (Buku 32).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merangkum bagaimana setiap buku dalam rumpun ini menyumbangkan satu potongan teka-teki astrofisika galaksi.</p>
  <h4>Poin bahasan</h4><p>Morfologi Hubble (Buku 25) mencerminkan distribusi cahaya dan momentum sudut; Bima Sakti (Buku 26) memberi pandangan bintang demi bintang lokal; evolusi galaksi (Buku 27) mengurai transisi biru-ke-merah; ISM/debu/nebula/gas panas (Buku 28–29) menyediakan bahan bakar dan pelacak H I; katalog/interaksi (Buku 30–31) memetakan keragaman populasi; studi kasus rotasi spiral (Buku 32) mengunci bukti massa dinamis dan materi gelap.</p>
  <h4>Definisi &amp; notasi</h4><p>Peta pengetahuan lintas buku (knowledge graph rumpun Galaksi dan Medium Antarbintang).</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun tabel ringkasan satu baris per buku (Buku 25 hingga 32): Objek / Pelacak Utama / Hukum Kunci / Hubungannya dengan Buku 32.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Gas H I yang dibahas sifat fisika dan fasenya di Buku 28 berperan sebagai pelacak gravitasi utama hingga 11 R_d pada studi kasus NGC 3198 di Buku 32. Latihan: Gambarkan panah keterkaitan antara aturan Renzo, BTFR, dan morfologi piringan vs bulge.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang materi teknis bab-bab buku lain secara detail.</p>
  <h4>Keterkaitan</h4><p>Berfungsi sebagai penutup resmi rumpun Galaksi dan Medium Antarbintang sebelum transisi ke rumpun Kosmologi (Buku 33).</p>
  <h4>Kesalahan umum</h4><p>Memperlakukan studi kasus rotasi spiral sebagai teknik terisolasi yang tidak terhubung dengan morfologi, ISM, maupun evolusi galaksi.</p>
  <p><strong>Sumber:</strong> Sintesis internal rumpun Galaksi dan Medium Antarbintang, Pustaka-Media/Stepping-Stone; Lelli, McGaugh &amp; Schombert (2016), AJ 152, 157.</p>
  </details>
  <details>
  <summary><h3>B. Rekapitulasi Bukti Utama Materi Gelap dari Galaksi Spiral</h3></summary>
  <p><strong>Catatan:</strong> Menyusun ringkasan padat berbasis data tentang rantai pembuktian dari kurva rotasi hingga kebutuhan halo tak tampak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyampaikan argumen ilmiah kurva rotasi spiral secara runtut, kuantitatif, dan tahan uji skeptisisme.</p>
  <h4>Poin bahasan</h4><p>Lima pilar pembuktian: (1) piringan H I datar jauh melampaui R_opt; (2) keselarasan kurva H I, Hα, dan CO menyingkirkan bias satu pelacak; (3) model 3D menghilangkan keraguan beam smearing; (4) defisit massa tetap masif bahkan di batas maximum disk; (5) keselarasan global dengan BBN, CMB, dan lensa gravitasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Rantai inferensi observasi → geometri → fotometri → potensial barionik → defisit massa.</p>
  <h4>Rumus &amp; prosedur</h4><p>Audit setiap mata rantai dengan menanyakan ketidakpastian terbesarnya (jarak d, inklinasi i, dan rasio Υ_star) serta cara mengujinya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada NGC 3198 di R = 30 kpc, meski seluruh parameter konservatif dipilih (maximum disk), masih diperlukan massa tak tampak minimal ~4× lebih besar daripada materi tampak. Latihan: Susun ringkasan 5 kalimat untuk pembaca non-spesialis mengenai mengapa galaksi spiral menuntut materi gelap atau gravitasi termodifikasi.</p>
  <h4>Batas Cakupan</h4><p>Menghindari klaim absolut yang tidak memperhitungkan keterbukaan uji alternatif gravitasi (Bab 14).</p>
  <h4>Keterkaitan</h4><p>Menjadi rangkuman eksekutif ilmiah untuk bagian penutup buku.</p>
  <h4>Kesalahan umum</h4><p>Melupakan kontribusi radio H I dan fotometri NIR saat meringkas sejarah penemuan materi gelap.</p>
  <p><strong>Sumber:</strong> van Albada et al. (1985), ApJ 295, 305; Begeman (1989), A&amp;A 223, 47; Lelli, McGaugh &amp; Schombert (2016), AJ 152, 157.</p>
  </details>
  <details>
  <summary><h3>C. Era Survei H I Generasi Berikutnya: MeerKAT, ASKAP, dan SKA</h3></summary>
  <p><strong>Catatan:</strong> Meninjau lompatan ukuran sampel dari ratusan galaksi (SPARC) menuju puluhan ribu kubus H I beresolusi tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan perubahan metodologi yang dibutuhkan saat analisis beralih dari studi kasus manual ke pipeline otomatis skala besar.</p>
  <h4>Poin bahasan</h4><p>Survei MIGHTEE-HI (MeerKAT), WALLABY (ASKAP), dan masa depan Square Kilometre Array (SKA) akan menghasilkan ribuan kubus H I yang teresolusi spasial melintasi rentang redshift hingga z ≈ 0,5. Alur kerja manual (ROTCUR interaktif) digantikan pipeline otomatis seperti SoFiA (source finding) + 3D-Barolo/FAT.</p>
  <h4>Definisi &amp; notasi</h4><p>Sensitivitas kolom N_HI (~10^19 cm^-2); pipeline otomatis SoFiA + 3D-Barolo.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi hambatan utama otomatisasi: penentuan inklinasi awal pada galaksi beresolusi rendah, identifikasi warp/interaksi otomatis, dan pengendalian kesalahan katalogisasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dibandingkan SPARC (175 galaksi terpilih) atau THINGS (34 galaksi), survei WALLABY diproyeksikan mendeteksi &gt;200.000 galaksi H I dan ribuan di antaranya dapat diurai kinematika 3D-nya. Latihan: Mengapa pemeriksaan visual acak (spot-check) diagram PV tetap diperlukan bahkan pada pipeline otomatis?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas spesifikasi teknis antena parabola SKA-Mid/Low (domain Buku 14).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan metodologi Bab 3–5 ke skala survei dekade mendatang.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan pipeline otomatis 3D selalu benar tanpa memeriksa tingkat kegagalan pada galaksi hampir face-on atau ber-interaksi.</p>
  <p><strong>Sumber:</strong> Koribalski et al. (2020), Ap&amp;SS 365, 118; Di Teodoro &amp; Fraternali (2015), MNRAS 451, 3021.</p>
  </details>
  <details>
  <summary><h3>D. Sinergi Multi-Gelombang: JWST, Euclid, Vera C. Rubin (LSST), dan ALMA</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana citra dalam inframerah/optik baru memecahkan bottleneck fotometri dan jarak pada pengukuran rotasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan kontribusi tiap observatorium baru terhadap pengurangan galat d, Υ_star, dan Σ_gas.</p>
  <h4>Poin bahasan</h4><p>JWST dan Euclid menyediakan fotometri inframerah dekat beresolusi tajam (menekan galat dekomposisi bulge–disk dan ekstingsi debu). Survei Rubin/LSST akan mendeteksi fitur pasang surut ultra-redup (μ &gt; 29 mag/arcsec^2) yang memverifikasi isolasi target serta mengukur jarak TRGB/SNe. ALMA melengkapi gas molekuler dingin di pusat galaksi.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas kecerahan permukaan μ_lim; sinergi optik-IR-submm-radio.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tautkan setiap ketidakpastian utama dari Bab 1 (δd, δi, δΥ_star, δV_in) dengan instrumen masa depan yang paling efektif menekannya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pengukuran jarak TRGB oleh JWST dapat menekan galat jarak d pada galaksi spiral lokal dari ~10% menjadi &lt; 3%, langsung menyusutkan galat massa dinamis dan sebaran RAR/BTFR. Latihan: Sebutkan kontribusi spesifik ALMA bagi galaksi yang memiliki lubang H I di wilayah pusat.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain optik teleskop ruang angkasa atau cermin utama.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan arah pembaruan empiris terhadap studi kasus Buku 32 di masa depan.</p>
  <h4>Kesalahan umum</h4><p>Memfokuskan masa depan riset rotasi spiral hanya pada teleskop radio tanpa sinergi fotometri NIR dan jarak presisi.</p>
  <p><strong>Sumber:</strong> Lelli, McGaugh &amp; Schombert (2016), AJ 152, 157; McGaugh, Lelli &amp; Schombert (2016), PRL 117, 201101.</p>
  </details>
  <details>
  <summary><h3>E. Pertanyaan Terbuka Utama dan Jembatan ke Rumpun Kosmologi (Buku 33)</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan pertanyaan ilmiah yang belum terjawab dalam dinamika galaksi spiral serta menjembatani pembaca menuju kosmologi alam semesta awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengartikulasikan tiga pertanyaan terbuka utama yang menghubungkan skala galaksi (kpc) dengan skala kosmik (Gpc).</p>
  <h4>Poin bahasan</h4><p>Tiga pertanyaan terbuka: (1) Asal mula skala percepatan universal a_0 ≈ c H_0 / (2π) dalam RAR — apakah konsekuensi umpan balik barionik ΛCDM atau fisika gravitasi baru?; (2) Resolusi definitif masalah cusp–core di seluruh rentang massa galaksi katai; (3) Sifat sejati partikel materi gelap atau batas validitas relativitas umum pada skala percepatan ultra-rendah.</p>
  <h4>Definisi &amp; notasi</h4><p>Jembatan skala: galaksi (10 kpc) → gugus galaksi (1 Mpc) → horizon kosmik (Gpc).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumuskan bagaimana setiap pertanyaan terbuka di atas diuji pada buku-buku Kosmologi berikutnya (CMB, BAO, lensa lemah, dan struktur skala besar).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Skala percepatan a_0 = 1,2 × 10^-10 m/s^2 secara numerik amat dekat dengan c H_0 / (2π) ≈ 1,04 × 10^-10 m/s^2 (untuk H_0 = 67,4 km/s/Mpc); apakah kesamaan orde magnitudo ini kebetulan atau petunjuk kosmologis mendalam masih menjadi bahan riset aktif. Latihan: Mengapa pengujian materi gelap pada CMB melengkapi, bukan menggantikan, uji kurva rotasi galaksi?</p>
  <h4>Batas Cakupan</h4><p>Tidak mulai memaparkan metrik FLRW atau inflasi kosmik secara mendalam (milik Buku 33 dan seterusnya).</p>
  <h4>Keterkaitan</h4><p>Menutup secara utuh Buku 32 sekaligus rumpun Galaksi dan Medium Antarbintang (Buku 25–32).</p>
  <h4>Kesalahan umum</h4><p>Menutup buku dengan nada seolah-olah seluruh misteri materi gelap telah selesai tanpa sisa pertanyaan terbuka.</p>
  <p><strong>Sumber:</strong> McGaugh, Lelli &amp; Schombert (2016), PRL 117, 201101; Famaey &amp; McGaugh (2012), Living Rev. Relativ. 15, 10; Planck Collaboration (2020), A&amp;A 641, A6.</p>
  </details>
</details>

<details>
<summary><h2>Daftar Pustaka Utama</h2></summary>
<ul>
  <li>Alcock et al. (2000), ApJ 542, 281.</li>
  <li>Aniyan et al. (2016), MNRAS 456, 1484.</li>
  <li>Begeman (1989), A&amp;A 223, 47.</li>
  <li>Bell &amp; de Jong (2001), ApJ 550, 212.</li>
  <li>Bell et al. (2003), ApJS 149, 289.</li>
  <li>Bershady et al. (2010), ApJ 716, 198.</li>
  <li>Binney &amp; Tremaine (2008), Galactic Dynamics, Ed. 2.</li>
  <li>Bosma (1981), AJ 86, 1791.</li>
  <li>Bottinelli et al. (1983), A&amp;A 118, 4.</li>
  <li>Briggs (1990), ApJ 352, 15.</li>
  <li>Broeils &amp; Rhee (1997), A&amp;A 324, 877.</li>
  <li>Bureau &amp; Carignan (2002), AJ 123, 1316.</li>
  <li>Burkert (1995), ApJ 447, L25.</li>
  <li>Cappellari et al. (2011), MNRAS 416, 1680.</li>
  <li>Casertano &amp; van Gorkom (1991), AJ 101, 1231.</li>
  <li>Casertano (1983), MNRAS 203, 735.</li>
  <li>Chabrier (2003), PASP 115, 763.</li>
  <li>Chung et al. (2009), AJ 138, 1741.</li>
  <li>Courteau (1997), AJ 114, 2402.</li>
  <li>Di Cintio et al. (2014), MNRAS 437, 415.</li>
  <li>Di Teodoro &amp; Fraternali (2015), MNRAS 451, 3021.</li>
  <li>Dutton &amp; Macciò (2014), MNRAS 441, 3359.</li>
  <li>Efstathiou, Lake &amp; Negroponte (1982), MNRAS 199, 1069.</li>
  <li>Eilers et al. (2019), ApJ 871, 120.</li>
  <li>Famaey &amp; McGaugh (2012), Living Rev. Relativ. 15, 10.</li>
  <li>Foreman-Mackey et al. (2013), PASP 125, 306.</li>
  <li>Freedman et al. (2001), ApJ 553, 47.</li>
  <li>Freeman (1970), ApJ 160, 811.</li>
  <li>Gentile et al. (2013), A&amp;A 554, A125.</li>
  <li>Genzel et al. (2017), Nature 543, 397.</li>
  <li>Graham &amp; Driver (2005), PASA 22, 118.</li>
  <li>Haynes &amp; Giovanelli (1984), AJ 89, 758.</li>
  <li>Hernquist (1990), ApJ 356, 359.</li>
  <li>Jedrzejewski (1987), MNRAS 226, 747.</li>
  <li>Józsa et al. (2007), A&amp;A 468, 731.</li>
  <li>Koribalski et al. (2020), Ap&amp;SS 365, 118.</li>
  <li>Kroupa (2001), MNRAS 322, 231.</li>
  <li>Lelli et al. (2017), ApJ 836, 152.</li>
  <li>Lelli et al. (2019), MNRAS 484, 3267.</li>
  <li>Lelli, McGaugh &amp; Schombert (2016), AJ 152, 157.</li>
  <li>Li et al. (2018), A&amp;A 615, A3.</li>
  <li>Li et al. (2020), ApJS 247, 31.</li>
  <li>Liddle (2007), MNRAS 377, L74.</li>
  <li>Martinsson et al. (2013), A&amp;A 557, A130.</li>
  <li>McGaugh &amp; Schombert (2014), AJ 148, 77.</li>
  <li>McGaugh (2004), ApJ 609, 652.</li>
  <li>McGaugh (2012), AJ 143, 40.</li>
  <li>McGaugh (2014), Galaxies 2, 601.</li>
  <li>McGaugh et al. (2000), ApJ 533, L99.</li>
  <li>McGaugh et al. (2010), ApJ 708, L14.</li>
  <li>McGaugh, Lelli &amp; Schombert (2016), PRL 117, 201101.</li>
  <li>Meidt et al. (2014), ApJ 788, 144.</li>
  <li>Milgrom (1983), ApJ 270, 365.</li>
  <li>Moster, Naab &amp; White (2013), MNRAS 428, 3121.</li>
  <li>Navarro et al. (2004), MNRAS 349, 1039.</li>
  <li>Navarro et al. (2017), MNRAS 471, 1841.</li>
  <li>Navarro, Frenk &amp; White (1997), ApJ 490, 493.</li>
  <li>Noordermeer et al. (2007), MNRAS 376, 1513.</li>
  <li>Oh et al. (2011), AJ 141, 193.</li>
  <li>Ostriker &amp; Peebles (1973), ApJ 186, 467.</li>
  <li>Peng et al. (2010), AJ 139, 2097.</li>
  <li>Persic, Salucci &amp; Stel (1996), MNRAS 281, 27.</li>
  <li>Planck Collaboration (2020), A&amp;A 641, A6.</li>
  <li>Pohlen &amp; Trujillo (2006), A&amp;A 454, 759.</li>
  <li>Portinari &amp; Salucci (2010), A&amp;A 521, A82.</li>
  <li>Press et al. (2007), Numerical Recipes, Ed. 3.</li>
  <li>Reid et al. (2019), ApJ 885, 131.</li>
  <li>Roberts &amp; Haynes (1994), ARA&amp;A 32, 115.</li>
  <li>Rohlfs &amp; Wilson (2004), Tools of Radio Astronomy.</li>
  <li>Rubin, Ford &amp; Thonnard (1980), ApJ 238, 471.</li>
  <li>Sackett (1997), ApJ 483, 103.</li>
  <li>Salpeter (1955), ApJ 121, 161.</li>
  <li>Salucci et al. (2007), MNRAS 378, 41.</li>
  <li>Sancisi (2004), IAU Symp. 220, 233.</li>
  <li>Schoenmakers, Franx &amp; de Zeeuw (1997), MNRAS 292, 349.</li>
  <li>Schombert &amp; McGaugh (2014), PASA 31, e011.</li>
  <li>Schombert, McGaugh &amp; Lelli (2020), AJ 160, 71.</li>
  <li>Serra et al. (2015), MNRAS 448, 1922.</li>
  <li>Starkman, Lelli, McGaugh &amp; Schombert (2018), MNRAS 480, 2292.</li>
  <li>Swaters et al. (2000), ApJ 531, L107.</li>
  <li>Swaters et al. (2009), A&amp;A 493, 871.</li>
  <li>Tully &amp; Fisher (1977), A&amp;A 54, 661.</li>
  <li>Tully et al. (2013), AJ 146, 86.</li>
  <li>Walter et al. (2008), AJ 136, 2563.</li>
  <li>Zwaan et al. (1995), MNRAS 273, L35.</li>
  <li>de Blok &amp; McGaugh (1997), MNRAS 290, 533.</li>
  <li>de Blok et al. (2008), AJ 136, 2648.</li>
  <li>van Albada &amp; Sancisi (1986), Phil. Trans. R. Soc. A 320, 447.</li>
  <li>van Albada et al. (1985), ApJ 295, 305.</li>
</ul>
</details>
