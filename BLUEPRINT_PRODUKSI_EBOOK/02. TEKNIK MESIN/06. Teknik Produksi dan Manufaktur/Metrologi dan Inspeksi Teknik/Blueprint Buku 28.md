<h1>CMM: Probe, Software, dan Dimensi 3D</h1>

<h2>Daftar Bab Buku 28</h2>

<p><strong>Batas Cakupan:</strong> Coordinate Measuring Machine (CMM) berdasarkan seri ISO 10360-2:2009: jenis-jenis CMM (bridge, gantry, horizontal arm, shop-floor/portable arm); sistem probing (touch-trigger, active scanning, stylus, articulating head, optik/laser); kalibrasi dan kualifikasi probe; alignment 3D (MCS vs PCS, 3-2-1, iterative, best-fit); ekstraksi fitur dan algoritma fitting (Gaussian, Minimum Zone, MI/MC); verifikasi GD&amp;T di software CMM; strategi pemrograman aman dan efisien; sumber error dan guard banding; aplikasi industri (mold, otomotif, FAI, reverse engineering, AM); serta uji penerimaan dan reverifikasi ISO 10360-2:2009. TIDAK membahas pemrograman CMM otomatis penuh/robotika industri, tidak membahas perhitungan ketidakpastian matematis GUM lengkap (milik Buku 23), tidak membahas teori dasar ukuran linear/suaian (milik Buku 26), dan tidak membahas detail perancangan GD&amp;T dari nol (milik Buku 27).</p>

<details>
<summary><h2>Bab 1: Fondasi Coordinate Measuring Machine (CMM)</h2></summary>
<p><em>Catatan:</em> Memahami prinsip pengukuran koordinat 3D dan kedudukan CMM dalam verifikasi modern.</p>
  <details>
  <summary><h3>A. Prinsip Dasar Pengukuran Koordinat 3D</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara titik sentuh (X, Y, Z) direkonstruksi menjadi elemen geometri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung jarak Euclidean antara dua titik 3D hasil pengukuran probe.</p>
  <h4>Poin bahasan</h4><p>CMM merekam koordinat permukaan diskrit lalu menyusunnya menjadi bidang, lingkaran, atau silinder melalui algoritma fitting.</p>
  <h4>Definisi &amp; notasi</h4><p>d = akar((X2 - X1)^2 + (Y2 - Y1)^2 + (Z2 - Z1)^2) dalam mm.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Ambil koordinat pusat fitur 1 dan fitur 2. (2) Hitung selisih pada sumbu X, Y, dan Z. (3) Tarik akar jumlah kuadrat selisih tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua pusat lubang terukur pada (10,00; 20,00; 0,00) dan (40,00; 60,00; 0,00) mm; jarak pusat = akar(30^2 + 40^2 + 0^2) = 50,00 mm. Latihan: hitung jarak 3D antara (0, 0, 0) dan (3, 4, 12) mm (kunci: 13 mm).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan ketidakpastian GUM penuh (Buku 23).</p>
  <h4>Keterkaitan</h4><p>Dasar seluruh evaluasi software CMM. Sumber: ISO 10360-2:2009 Klausul 3.</p>
  </details>
  <details>
  <summary><h3>B. Anatomi Utama CMM: Granit, Guideway, dan Skala</h3></summary>
  <p><strong>Catatan:</strong> Mengenali fungsi meja granit, air bearing, drive system, dan skala linier optik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan kekakuan struktur mesin terhadap kestabilan pengukuran mikrometer.</p>
  <h4>Poin bahasan</h4><p>Granit hitam dipilih karena stabil secara termal dan meredam getaran lantai pabrik.</p>
  <h4>Definisi &amp; notasi</h4><p>Resolusi skala optik CMM modern umumnya 0,1 um hingga 0,5 um.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Periksa tekanan udara bersih bagi air bearing (umumnya 4-6 bar). (2) Pastikan permukaan meja granit bebas debu dan goresan. (3) Periksa status home reference skala X, Y, Z.</p>
  <h4>Contoh &amp; latihan</h4><p>Meja granit dengan resolusi skala 0,5 um mampu mendeteksi pergeseran kecil 2 um secara berulang (4x resolusi). Latihan: jika toleransi benda adalah 25 um dan resolusi skala 0,5 um, berapa rasio resolusi terhadap toleransi? (kunci: 0,5 / 25 = 0,02 atau 1:50).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain manufaktur struktur granit.</p>
  <h4>Keterkaitan</h4><p>Penting untuk perawatan harian ruang CMM. Sumber: ZEISS (2010), hal. 3.</p>
  </details>
  <details>
  <summary><h3>C. Mengapa CMM Menggantikan Alat Konvensional</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan efisiensi waktu inspeksi dan kelengkapan data CMM vs alat manual.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung penghematan jam inspeksi saat memeriksa komponen berpola lubang dan profil 3D.</p>
  <h4>Poin bahasan</h4><p>CMM menghasilkan laporan digital otomatis yang dapat diimpor ke analisis statistik SPC.</p>
  <h4>Definisi &amp; notasi</h4><p>Penghematan (%) = (waktu_manual - waktu_CMM) / waktu_manual x 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Ukur waktu inspeksi 1 komponen kompleks secara manual. (2) Bandingkan dengan waktu eksekusi program CMM. (3) Hitung titik impas investasi untuk volume tahunan.</p>
  <h4>Contoh &amp; latihan</h4><p>Rumah gearbox dengan 40 fitur membutuhkan 90 menit dengan dial/bore gauge manual tetapi hanya 18 menit di CMM (-80% waktu inspeksi). Latihan: bila 100 komponen/bulan menghemat 1,2 jam per komponen, berapa jam kerja QC yang dihemat setiap bulan? (kunci: 120 jam/bulan).</p>
  <h4>Batas Cakupan</h4><p>Untuk 1 diameter sederhana berjumlah banyak, Go/No-Go gauge (Buku 26) tetap lebih cepat.</p>
  <h4>Keterkaitan</h4><p>Memandu keputusan pemilihan alat ukur di lantai produksi. Sumber: ISO 10360-2:2009.</p>
  </details>
  <details>
  <summary><h3>D. Suhu Standar 20 Derajat Celsius dan Ruang Terkendali</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan dampak fluktuasi suhu terhadap ekspansi benda kerja dan struktur CMM.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung deviasi pengukuran panjang saat suhu ruang bergeser dari 20 derajat C.</p>
  <h4>Poin bahasan</h4><p>Perbedaan suhu 1 derajat C pada baja 1.000 mm memicu kesalahan 11,5 um yang dapat melebihi batas MPE mesin.</p>
  <h4>Definisi &amp; notasi</h4><p>Delta L = alpha x L x (T - 20).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Pantau suhu ruang CMM menggunakan pencatat digital (target 20 +/-1 derajat C atau +/-2 derajat C). (2) Diamkan benda kerja (soak time) hingga suhunya seimbang. (3) Aktifkan sensor kompensasi termal.</p>
  <h4>Contoh &amp; latihan</h4><p>Komponen aluminium sepanjang 500 mm (alpha = 23e-6 /derajat C) yang diukur pada 24 derajat C (Delta T = +4 derajat C) memuai sebesar 23e-6 x 500 x 4 = 0,046 mm (46 um). Latihan: hitung pemuaian baja (alpha = 11,5e-6) panjang 400 mm pada suhu 23 derajat C (kunci: 0,0138 mm atau 13,8 um).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain HVAC ruang bersih.</p>
  <h4>Keterkaitan</h4><p>Syarat mutlak sebelum menjalankan tes ISO 10360. Sumber: ISO 10360-2:2009 Klausul 5.1.</p>
  </details>
  <details>
  <summary><h3>E. Rantai Buku 26, Buku 27, dan Buku 28</h3></summary>
  <p><strong>Catatan:</strong> Menyintesis peran CMM sebagai eksekutor akhir dari spesifikasi linear dan GD&amp;T.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan bagaimana simbol ISO 286 dan ISO 1101 berubah menjadi hasil ukur Lulus/Gagal.</p>
  <h4>Poin bahasan</h4><p>Desain menentukan ukuran (Buku 26) dan geometri (Buku 27); CMM memverifikasi keduanya dalam satu koordinat 3D (Buku 28).</p>
  <h4>Definisi &amp; notasi</h4><p>Integrasi: Ukuran (ISO 286) + Geometri (ISO 1101) -> Verifikasi (ISO 10360).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Baca ukuran linear dari Buku 26. (2) Baca DRF dan FCF dari Buku 27. (3) Buat program probe dan alignment CMM (Buku 28).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 1 laporan FAI komponen berisi 30 fitur: 12 adalah ukuran linear (40%), 18 adalah kontrol GD&amp;T (60%), dan seluruh 30 fitur (100%) terukur dalam satu kali setup CMM. Latihan: bila 24 dari 30 fitur otomatis terukur di CMM dan 6 fitur diukur manual, berapa persen cakupan CMM? (kunci: 80%).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemrograman CMM lanjutan berbasis robot.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 1 dengan konteks seri metrologi lengkap. Sumber: ISO 10360-2:2009; ISO 1101:2017.</p>
  </details>
  <details>
  <summary><h3>F. Mengenal Spesifikasi Akurasi CMM (MPE_E0)</h3></summary>
  <p><strong>Catatan:</strong> Membaca rumus akurasi pabrikan CMM berbentuk A + L / K.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung Maximum Permissible Error untuk panjang ukur L tertentu.</p>
  <h4>Poin bahasan</h4><p>Angka A adalah kesalahan konstan (um); L adalah panjang ukur (mm); K adalah faktor kemiringan.</p>
  <h4>Definisi &amp; notasi</h4><p>E0,MPE = A + L / K (dalam mikrometer).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Ambil nilai A dan K dari lembar data CMM (mis. 1,8 + L/350 um). (2) Masukkan panjang benda L dalam mm. (3) Bandingkan E0,MPE terhadap toleransi benda (aturan 1:5 hingga 1:10).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk CMM berakurasi 1,8 + L/350 um, saat mengukur jarak 350 mm maka E0,MPE = 1,8 + 350/350 = 2,8 um (layak untuk toleransi &gt;= 28 um sesuai aturan 1:10). Latihan: hitung E0,MPE pada panjang 700 mm untuk CMM 2,0 + L/350 um (kunci: 4,0 um).</p>
  <h4>Batas Cakupan</h4><p>Rincian uji penerimaan penuh dibahas pada Bab 12.</p>
  <h4>Keterkaitan</h4><p>Metrik utama saat membeli atau menyewa jasa CMM. Sumber: ISO 10360-2:2009 Klausul 5.3; ZEISS (2010).</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Arsitektur dan Jenis-Jenis CMM</h2></summary>
<p><em>Catatan:</em> Membandingkan konfigurasi mekanis utama CMM berdasarkan ukuran benda, kecepatan, dan akurasi.</p>
  <details>
  <summary><h3>A. Moving Bridge CMM (Tipe Jembatan Bergerak)</h3></summary>
  <p><strong>Catatan:</strong> Memahami jenis CMM paling populer untuk laboratorium QC skala kecil hingga menengah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai keseimbangan antara harga, akurasi tinggi, dan kemudahan akses tiga sisi.</p>
  <h4>Poin bahasan</h4><p>Jembatan bergerak di atas meja granit; cocok untuk komponen otomotif, cetakan kecil, dan part CNC presisi.</p>
  <h4>Definisi &amp; notasi</h4><p>Volume ukur tipikal: 500 x 500 x 400 mm hingga 1.200 x 2.000 x 1.000 mm.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Ukur dimensi terbesar komponen yang akan diperiksa. (2) Tambahkan ruang bebas minimal 150 mm per sisi untuk gerak probe. (3) Pilih ukuran bridge CMM yang mencukupi.</p>
  <h4>Contoh &amp; latihan</h4><p>Komponen blok mesin ukuran 600 x 400 x 300 mm membutuhkan ruang gerak probe +150 mm di X/Y dan +200 mm di Z, sehingga minimal memerlukan bridge CMM 900 x 700 x 500 mm. Latihan: jika part berukuran 400 x 300 x 200 mm dengan margin sama, hitung volume ukur minimum CMM (kunci: 700 x 600 x 400 mm).</p>
  <h4>Batas Cakupan</h4><p>Tidak ideal untuk bodi mobil utuh sepanjang &gt; 4 meter.</p>
  <h4>Keterkaitan</h4><p>Pilihan utama 70% laboratorium industri. Sumber: ZEISS (2010), hal. 4.</p>
  </details>
  <details>
  <summary><h3>B. Fixed Bridge CMM untuk Akurasi Ultra-Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Mengenali arsitektur di mana jembatan diam dan meja yang bergerak untuk kekakuan maksimal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan aplikasi kalibrasi gauge dan dirgantara dari pemakaian bengkel umum.</p>
  <h4>Poin bahasan</h4><p>Karena jembatan tidak bergerak, lendutan dinamis hampir nol sehingga MPE bisa turun di bawah 1 um.</p>
  <h4>Definisi &amp; notasi</h4><p>MPE tipikal: 0,5 + L/600 um hingga 1,0 + L/500 um.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Evaluasi apakah toleransi benda &lt; 0,010 mm (IT4-IT5). (2) Pastikan kapasitas beban meja tidak terlampaui. (3) Siapkan ruang AC ketat 20 +/-0,5 derajat C.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pengukuran panjang 300 mm, Fixed Bridge (0,6 + L/600 um) memberi MPE = 1,1 um dibanding Moving Bridge (2,0 + L/300 um) sebesar 3,0 um (-63,3% batas error). Latihan: hitung MPE kedua mesin tersebut pada panjang 600 mm (kunci: 1,6 um vs 4,0 um).</p>
  <h4>Batas Cakupan</h4><p>Harga beli dan syarat pondasi jauh lebih tinggi dari moving bridge.</p>
  <h4>Keterkaitan</h4><p>Standar ruang kalibrasi dan komponen optik presisi. Sumber: ISO 10360-2:2009.</p>
  </details>
  <details>
  <summary><h3>C. Gantry CMM untuk Komponen Raksasa</h3></summary>
  <p><strong>Catatan:</strong> Memilih CMM berangka atas untuk casing turbin, bodi pesawat, dan cetakan bumper.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai kebutuhan lantai khusus dan efek beban benda kerja berat.</p>
  <h4>Poin bahasan</h4><p>Gantry CMM berjalan di atas dua rel tinggi sehingga benda raksasa bisa masuk langsung dengan crane.</p>
  <h4>Definisi &amp; notasi</h4><p>Bentang tipikal: panjang 3-10 m, lebar 2-4 m; MPE ~3,5 + L/250 um.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung dimensi dan berat maksimal benda (bisa &gt; 5 ton). (2) Rencanakan akses overhead crane. (3) Kompensasi gradien suhu vertikal di ruangan tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Cetakan bumper mobil sepanjang 2.000 mm pada Gantry CMM (3,5 + L/250 um) menghasilkan MPE = 3,5 + 8,0 = 11,5 um, sangat memadai bagi toleransi profil +/-0,25 mm (250 um). Latihan: hitung rasio MPE terhadap toleransi total 500 um (kunci: 11,5 / 500 = 2,3%, jauh lebih baik dari 1:10).</p>
  <h4>Batas Cakupan</h4><p>Tidak ekonomis untuk komponen kecil di bawah 500 mm.</p>
  <h4>Keterkaitan</h4><p>Solusi industri otomotif berat dan kedirgantaraan. Sumber: ZEISS (2010), hal. 4.</p>
  </details>
  <details>
  <summary><h3>D. Horizontal Arm CMM untuk Bodi dan Sheet Metal</h3></summary>
  <p><strong>Catatan:</strong> Mengenali lengan mendatar terbuka untuk inspeksi panel bodi mobil dan rangka las.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami keunggulan akses samping yang sangat luas bagi benda tipis.</p>
  <h4>Poin bahasan</h4><p>Sering dipasang berpasangan (dual-arm) untuk mengukur sisi kiri dan kanan mobil sekaligus.</p>
  <h4>Definisi &amp; notasi</h4><p>Akurasi tipikal lebih rendah dari bridge (~5-15 um) namun sangat fleksibel.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Pilih horizontal arm bila akses sisi samping krusial. (2) Pertimbangkan dual-arm untuk memangkas waktu inspeksi bodi 50%. (3) Pastikan meja besi cor rata dan terisolasi getaran.</p>
  <h4>Contoh &amp; latihan</h4><p>Memakai dual-arm horizontal CMM memangkas waktu ukur 200 titik pada rangka kendaraan dari 40 menit (1 lengan) menjadi 22 menit (-45%). Latihan: jika produksi memeriksa 10 rangka per shift, berapa jam dihemat per shift? (kunci: 3,0 jam/shift).</p>
  <h4>Batas Cakupan</h4><p>Kurang cocok untuk lubang silinder mikro berpresisi &lt; 0,01 mm.</p>
  <h4>Keterkaitan</h4><p>Andalan pabrik body-in-white otomotif. Sumber: ISO 10360-2:2009.</p>
  </details>
  <details>
  <summary><h3>E. Shop-Floor CMM dan Portable Arm</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan alat ukur koordinat langsung di dekat mesin CNC untuk umpan balik cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan trade-off portabilitas, suhu bengkel, dan akurasi terhadap CMM lab.</p>
  <h4>Poin bahasan</h4><p>Shop-floor CMM dirancang tahan debu, getaran lantai, dan memiliki kompensasi suhu aktif 15-35 derajat C.</p>
  <h4>Definisi &amp; notasi</h4><p>Portable articulating arm akurasi tipikal +/-25 hingga +/-50 um.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Identifikasi apakah biaya angkut benda besar ke lab terlalu mahal. (2) Cek toleransi minimum part terhadap akurasi portable arm. (3) Lakukan verifikasi artefak bola sebelum setiap shift.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengukur rangka las besar di tempat dengan portable arm memangkas waktu henti crane dan transportasi dari 2 jam menjadi 25 menit (-79,2%). Latihan: jika portable arm berakurasi 30 um dipakai pada toleransi +/-0,50 mm (total 1,0 mm), berapa persen rasio akurasinya? (kunci: 3%).</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan Fixed Bridge CMM untuk komponen aerospace mikrometer.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 2 dengan peta pemilihan jenis mesin. Sumber: ISO 10360-2:2009.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Sistem Probing (Touch-Trigger vs Scanning)</h2></summary>
<p><em>Catatan:</em> Membedakan cara akuisisi titik diskrit dan pemindaian kontinu serta cara memilih stylus.</p>
  <details>
  <summary><h3>A. Prinsip Touch-Trigger Probe (Diskrit)</h3></summary>
  <p><strong>Catatan:</strong> Memahami mekanisme pemicu elektrik saat bola ruby menyentuh permukaan benda kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung waktu siklus untuk pengukuran jumlah titik rendah hingga sedang.</p>
  <h4>Poin bahasan</h4><p>Touch-trigger (seperti seri kinematik) mengambil 1 titik setiap kali menyentuh lalu mundur (retract).</p>
  <h4>Definisi &amp; notasi</h4><p>Kecepatan tipikal: 15-30 titik per menit; akurasi ulang ~0,5-1,0 um.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Atur kecepatan sentuh (probing speed) konsisten antara kalibrasi dan pengukuran. (2) Pastikan pendekatan tegak lurus permukaan. (3) Hindari pre-travel berlebihan pada stylus panjang.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk mengukur 10 lubang masing-masing 4 titik (40 titik total) pada kecepatan 20 titik/menit, waktu probing murni = 2,0 menit. Latihan: berapa menit waktu probing murni untuk 60 titik pada kecepatan 24 titik/menit? (kunci: 2,5 menit).</p>
  <h4>Batas Cakupan</h4><p>Kurang efisien untuk memeriksa kebulatan atau profil 3D berkerapatan tinggi.</p>
  <h4>Keterkaitan</h4><p>Standar ekonomis bagi sebagian besar bridge CMM. Sumber: ZEISS (2010), hal. 6.</p>
  </details>
  <details>
  <summary><h3>B. Prinsip Active Scanning Probe (Kontinu)</h3></summary>
  <p><strong>Catatan:</strong> Mengakuisisi ratusan hingga ribuan titik per detik saat stylus meluncur menyusuri kontur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih scanning probe saat menginspeksi kebulatan, silindrisitas, dan profil permukaan.</p>
  <h4>Poin bahasan</h4><p>Scanning probe menjaga gaya kontak konstan sambil membaca simpangan sensor X, Y, Z kontinu.</p>
  <h4>Definisi &amp; notasi</h4><p>Kerapatan data: 100-1.000 titik/detik.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Aktifkan gaya kontak sesuai kekerasan material (rendah untuk aluminium/plastik). (2) Gunakan kecepatan scan seimbang agar tidak melompat di tikungan tajam. (3) Terapkan filter Gauss sesuai panjang gelombang.</p>
  <h4>Contoh &amp; latihan</h4><p>Memindai satu lingkaran berdiameter 50 mm (keliling 157 mm) pada kecepatan 10 mm/detik dengan laju 100 titik/detik merekam 1.570 titik hanya dalam 15,7 detik (jauh lebih detail dibanding 8 titik touch-trigger). Latihan: berapa titik terkumpul saat memindai garis lurus 80 mm pada kecepatan 20 mm/detik dan laju 50 titik/detik? (kunci: 200 titik).</p>
  <h4>Batas Cakupan</h4><p>Biaya probe dan pemeliharaan lebih tinggi dari touch-trigger.</p>
  <h4>Keterkaitan</h4><p>Wajib untuk profil turbin, roda gigi, dan silindrisitas ketat. Sumber: ISO 10360-4.</p>
  </details>
  <details>
  <summary><h3>C. Pemilihan Stylus: Bahan Bola, Batang, dan Panjang</h3></summary>
  <p><strong>Catatan:</strong> Mencegah defleksi lentur dan kesalahan lobing akibat stylus terlalu panjang atau terlalu tipis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih kombinasi bola ruby/silikon nitrida dan batang tungsten karbida/serat karbon.</p>
  <h4>Poin bahasan</h4><p>Bola ruby keras dan murah; batang serat karbon ringan dan kaku untuk ekstensi panjang.</p>
  <h4>Definisi &amp; notasi</h4><p>Defleksi ujung stylus meningkat pangkat tiga terhadap panjang (delta ~ L^3).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Gunakan stylus terpendek dan terkaku yang masih mampu menjangkau fitur dalam. (2) Pilih diameter bola terbesar yang masih masuk lubang kecil (d_bola &lt; 0,7 x d_lubang). (3) Hindari mengganti bahan bola secara acak pada permukaan aluminium (pakai Si3N4).</p>
  <h4>Contoh &amp; latihan</h4><p>Memperpanjang batang stylus dari 20 mm menjadi 40 mm (2x lipat) menaikkan defleksi lentur sebesar 2^3 = 8x lipat pada gaya tekan sama. Latihan: jika lubang memiliki diameter 4 mm dan rasio maksimum bola adalah 0,7, berapa diameter bola maksimum yang aman dipakai? (kunci: 2,8 mm, pilih stylus 2,0 atau 2,5 mm).</p>
  <h4>Batas Cakupan</h4><p>Efek gaya kontak tidak dibahas dalam bentuk analisis elemen hingga.</p>
  <h4>Keterkaitan</h4><p>Kunci akurasi fisik sebelum data masuk software. Sumber: ZEISS (2010), hal. 8.</p>
  </details>
  <details>
  <summary><h3>D. Articulating Probe Head (Kepala Berputar A/B)</h3></summary>
  <p><strong>Catatan:</strong> Mengakses sisi samping, miring, dan bawah komponen tanpa memindahkan benda kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung penambahan jangkauan sudut dan penghematan waktu setup.</p>
  <h4>Poin bahasan</h4><p>Kepala berputar A (kemiringan) dan B (rotasi) dengan indeks 7,5 derajat atau kontinu.</p>
  <h4>Definisi &amp; notasi</h4><p>Total posisi diskrit pada indeks 7,5 derajat = 720 kombinasi sudut.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Petakan seluruh vektor akses fitur pada benda 3D. (2) Pilih sudut A dan B yang tegak lurus sumbu lubang. (3) Lakukan kalibrasi tiap sudut aktif terhadap sphere referensi.</p>
  <h4>Contoh &amp; latihan</h4><p>Satu komponen manifold hidrolik dengan 6 sisi lubang cukup diukur dalam 1 kali setup menggunakan articulating head (15 menit) dibanding 4 kali bongkar-pasang manual (50 menit, hemat 70%). Latihan: jika tiap sudut kalibrasi memakan 1 menit dan program butuh 8 sudut unik, berapa menit tambahan waktu kalibrasi awal? (kunci: 8 menit).</p>
  <h4>Batas Cakupan</h4><p>Kepala kontinu 5-sumbu khusus memiliki biaya kalibrasi terpisah.</p>
  <h4>Keterkaitan</h4><p>Meningkatkan fleksibilitas bridge CMM secara drastis. Sumber: ZEISS (2010), hal. 6.</p>
  </details>
  <details>
  <summary><h3>E. Non-Contact Probe: Kamera Optik dan Laser Line</h3></summary>
  <p><strong>Catatan:</strong> Mengenali kapan sensor optik menggantikan sentuhan fisik pada benda lunak atau mikro.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih antara probe sentuh, kamera 2D vision, dan pemindai laser 3D.</p>
  <h4>Poin bahasan</h4><p>Benda elastomer, PCB, atau lembaran sangat tipis melengkung bila disentuh probe mekanik.</p>
  <h4>Definisi &amp; notasi</h4><p>Kecepatan laser scanner: puluhan ribu titik/detik; akurasi umumnya 10-30 um.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Uji apakah gaya sentuh probe merusak atau menekuk benda. (2) Perhatikan pantulan cahaya permukaan mengilap (mungkin perlu semprot matte tipis). (3) Verifikasi ketelitian laser sesuai ISO 10360-7/8.</p>
  <h4>Contoh &amp; latihan</h4><p>Pemindaian 100 fitur PCB fleksibel memakai kamera optik selesai dalam 45 detik (vs 15 menit probe sentuh = -95% waktu) dengan nol risiko goresan jalur tembaga. Latihan: bila laser line merekam 50.000 titik/detik selama 4 detik, berapa total titik point cloud yang didapat? (kunci: 200.000 titik).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas fotogrametri kamera genggam di luar CMM.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman ekosistem sensor 3D modern. Sumber: ISO 10360-2:2009.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Kalibrasi dan Kualifikasi Probe (Stylus Qualification)</h2></summary>
<p><em>Catatan:</em> Memastikan ukuran efektif bola ruby dan posisi relatif antar-sudut diketahui presisi oleh software.</p>
  <details>
  <summary><h3>A. Mengapa Bola Stylus Wajib Dikalibrasi Sebelum Ukur</h3></summary>
  <p><strong>Catatan:</strong> Menentukan diameter efektif stylus (D_eff) yang selalu lebih kecil dari diameter fisik akibat defleksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kompensasi radius bola saat probe menyentuh dinding lubang atau poros.</p>
  <h4>Poin bahasan</h4><p>CMM membaca posisi pusat bola ruby, lalu menggesernya sebesar R_eff ke arah kontak permukaan.</p>
  <h4>Definisi &amp; notasi</h4><p>D_eff = D_fisik - 2 x pre_travel (umumnya selisih 5-30 um).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Pasang bola keramik referensi (reference sphere) kaku pada meja granit. (2) Masukkan diameter terkalibrasi sphere dari sertifikat. (3) Jalankan siklus kualifikasi pada minimal 5-25 titik sebar merata.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah stylus berdiameter fisik 4,000 mm menghasilkan D_eff = 3,982 mm setelah dikalibrasi (kompensasi pre-travel 18 um); tanpa kalibrasi, setiap lubang akan terukur lebih kecil 18 um. Latihan: jika stylus memiliki D_eff = 2,988 mm dan bola fisik 3,000 mm, berapa total kompensasi pre-travel diametral? (kunci: 12 um).</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan kalibrasi tahunan struktur mesin CMM (Bab 12).</p>
  <h4>Keterkaitan</h4><p>Wajib dilakukan setiap kali mengganti stylus atau mengalami tabrakan. Sumber: ZEISS (2010), hal. 8.</p>
  </details>
  <details>
  <summary><h3>B. Membaca Hasil Kualifikasi: Standard Deviation (S)</h3></summary>
  <p><strong>Catatan:</strong> Menilai apakah stylus terpasang kencang atau kendor dari nilai simpangan baku kualifikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan batas lulus kualifikasi stylus sebelum diizinkan mengukur komponen produksi.</p>
  <h4>Poin bahasan</h4><p>Stylus kendor, bola kotor, atau baut referensi goyang langsung menaikkan nilai simpangan baku S.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas praktis sehat: S &lt;= 0,0015 mm (1,5 um) untuk bridge CMM presisi.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Lihat angka form error / S pada layar hasil kualifikasi. (2) Jika S &gt; 2 um, bersihkan bola dengan alkohol lalu kencangkan sambungan stylus. (3) Ulangi kualifikasi hingga masuk batas.</p>
  <h4>Contoh &amp; latihan</h4><p>Stylus yang awalnya menunjukkan S = 4,2 um (gagal, baut kendor) turun menjadi S = 0,8 um setelah dibersihkan dan dikencangkan (penurunan error 81%). Latihan: jika batas lulus S adalah 1,5 um dan hasil menunjukkan 1,2 um, berapa persen kapasitas toleransi kualifikasi terpakai? (kunci: 80%).</p>
  <h4>Batas Cakupan</h4><p>Batas spesifik dapat berbeda untuk horizontal arm atau stylus sangat panjang.</p>
  <h4>Keterkaitan</h4><p>Cegah data sampah sebelum satu pun benda diukur. Sumber: ISO 10360-5.</p>
  </details>
  <details>
  <summary><h3>C. Kualifikasi Multi-Stylus (Star Stylus) dan Sudut Putar</h3></summary>
  <p><strong>Catatan:</strong> Menyelaraskan seluruh ujung bola pada sistem koordinat mesin tunggal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan error transisi antar-tip tidak melebihi batas ISO 10360-5 (P_FTU / MPE_P).</p>
  <h4>Poin bahasan</h4><p>Lima stylus bintang atau lima orientasi sudut wajib mengarah ke titik pusat bola referensi yang sama.</p>
  <h4>Definisi &amp; notasi</h4><p>Jumlah titik standar uji ISO 10360-5 = 5 orientasi x 25 titik = 125 titik.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tetapkan Tip #1 sebagai master tip di sudut (0, 0). (2) Kualifikasi Tip #2 hingga #5 relatif terhadap posisi sphere master tip. (3) Cek nilai range offset antar-tip.</p>
  <h4>Contoh &amp; latihan</h4><p>Hasil uji 5 stylus bintang menunjukkan deviasi pusat maksimum 1,9 um (lulus bila batas MPE 3,0 um, margin 1,1 um). Latihan: berapa total titik pengukuran pada uji resmi 5 orientasi masing-masing 25 titik? (kunci: 125 titik).</p>
  <h4>Batas Cakupan</h4><p>Prosedur sertifikasi penuh ISO 10360-5 dikerjakan teknisi resmi pabrikan.</p>
  <h4>Keterkaitan</h4><p>Krusial saat mengukur dinding dalam dan luar dalam satu program. Sumber: ZEISS (2010), hal. 8.</p>
  </details>
  <details>
  <summary><h3>D. Pentingnya Pengujian Ulang Setelah Tabrakan (Crash)</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan prosedur keamanan saat stylus tidak sengaja menabrak benda kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi kerusakan bola ruby, batang bengkok, atau pergeseran indeks probe.</p>
  <h4>Poin bahasan</h4><p>Walaupun terlihat utuh, benturan ringan dapat meretakkan bola atau menggeser posisi kalibrasi 10-50 um.</p>
  <h4>Definisi &amp; notasi</h4><p>Kepatuhan prosedur pasca-crash = 100% wajib re-qualify sebelum lanjut produksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hentikan program dan keluarkan probe ke area aman. (2) Periksa fisik bola ruby dengan kaca pembesar dan cek batang stylus. (3) Lakukan kualifikasi ulang penuh pada reference sphere.</p>
  <h4>Contoh &amp; latihan</h4><p>Satu benturan kecepatan 50 mm/s menggeser pusat tip sejauh 28 um; re-qualify selama 3 menit langsung memulihkan error ke &lt; 1 um dan mencegah reject 1 lot 40 komponen senilai Rp 12 jt. Latihan: jika waktu henti re-qualify 5 menit dan biaya mesin Rp 240 rb/jam, berapa biaya cek ulang pasca-crash? (kunci: Rp 20 rb).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perbaikan elektronik probe head internal.</p>
  <h4>Keterkaitan</h4><p>SOP keselamatan data paling penting di ruang CMM. Sumber: ISO 10360-2:2009.</p>
  </details>
  <details>
  <summary><h3>E. Merawat Bola Referensi dan Kebersihan Stylus</h3></summary>
  <p><strong>Catatan:</strong> Menjaga permukaan bola keramik/ruby tetap bebas minyak jari dan debu logam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung pengaruh lapisan kotoran tipis terhadap error diameter ukur.</p>
  <h4>Poin bahasan</h4><p>Lapisan minyak atau serpihan logam 3-5 um langsung terbaca sebagai bagian dari bentuk sphere.</p>
  <h4>Definisi &amp; notasi</h4><p>Error ketebalan kotoran 5 um = 100% dari batas kebulatan IT4.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Bersihkan bola referensi dan ujung stylus dengan tisu bebas serat + isopropil alkohol setiap pagi. (2) Pasang tutup pelindung sphere saat tidak digunakan. (3) Catat tanggal kalibrasi sphere tahunan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pembersihan rutin setiap awal shift (1 menit) menjaga variasi harian S tetap di rentang 0,6-0,9 um dibanding 2,5-3,5 um saat bola jarang dibersihkan (-70% error acak). Latihan: bila kotoran 4 um menempel di satu sisi bola, berapa minimal kesalahan diameter yang muncul? (kunci: 4 um pada sisi tersebut).</p>
  <h4>Batas Cakupan</h4><p>Kalibrasi ulang sphere dilakukan oleh lab terakreditasi ISO/IEC 17025.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 4 sebelum masuk ke proses alignment 3D. Sumber: ZEISS (2010), hal. 8.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Alignment Benda Kerja 3D (DRF di Software CMM)</h2></summary>
<p><em>Catatan:</em> Menyatukan sistem koordinat benda kerja (PCS) dengan sistem koordinat mesin (MCS).</p>
  <details>
  <summary><h3>A. Perbedaan MCS (Mesin) dan PCS (Benda Kerja)</h3></summary>
  <p><strong>Catatan:</strong> Memahami mengapa benda kerja tidak wajib diletakkan lurus sempurna di meja granit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan koordinat absolut rel mesin dari koordinat lokal sesuai gambar teknik.</p>
  <h4>Poin bahasan</h4><p>Software CMM secara matematis memutar dan menggeser sumbu MCS agar berimpit tepat dengan datum gambar (PCS).</p>
  <h4>Definisi &amp; notasi</h4><p>PCS = Part Coordinate System; MCS = Machine Coordinate System.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Ukur fitur datum secara manual untuk memberi tahu CMM di mana benda diletakkan. (2) Bangun alignment awal. (3) Ulangi pengukuran datum otomatis dalam mode DCC untuk akurasi tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Benda diletakkan miring 3,2 derajat di meja granit; setelah alignment 3-2-1 otomatis, seluruh sudut sumbu kembali 0,000 derajat sehingga koordinat lubang terbaca akurat sesuai gambar. Latihan: jika tanpa alignment, kemiringan 2 derajat pada jarak X = 100 mm menggeser bacaan Y sebesar 100 x tan(2 derajat), berapa mm kesalahannya? (kunci: ~3,49 mm).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas aljabar matriks rotasi Euler secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Konsep fundamental pengoperasian setiap software CMM. Sumber: ISO 1101:2017; Cogorno (2011), Bab 5.</p>
  </details>
  <details>
  <summary><h3>B. Alignment 3-2-1 (Level, Rotate, Origin)</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan aturan datum A-B-C Buku 27 ke dalam urutan klik software CMM.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengunci 6 DOF benda kaku secara sistematis tanpa terbalik.</p>
  <h4>Poin bahasan</h4><p>Level = ratakan sumbu Z ke bidang Datum A (3 titik); Rotate = putar sumbu X/Y ke garis Datum B (2 titik); Origin = nol-kan posisi ke Datum C (1 titik).</p>
  <h4>Definisi &amp; notasi</h4><p>Level (kunci 3 DOF) -> Rotate (kunci 2 DOF) -> Origin (kunci 1 DOF).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Ukur Datum A (minimal 3+ titik) lalu lakukan Level. (2) Ukur garis/sumbu Datum B lalu lakukan Rotate. (3) Ukur Datum C lalu set Origin (X=0, Y=0, Z=0).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk blok persegi, Level ke bidang atas (A) mengunci Rx, Ry, dan Z; Rotate ke sisi depan (B) mengunci Rz dan Y; Origin ke sisi kiri (C) mengunci X sehingga 6/6 DOF terkunci 100%. Latihan: jika langkah Rotate dilewatkan, berapa derajat kebebasan (DOF) yang belum terkunci? (kunci: 1 rotasi dan 1 translasi = 2 DOF).</p>
  <h4>Batas Cakupan</h4><p>Benda melengkung tanpa bidang datar menggunakan Iterative/Best-Fit Alignment.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori DRF Buku 27 langsung ke software. Sumber: Cogorno (2011), Bab 5.</p>
  </details>
  <details>
  <summary><h3>C. Manual Alignment vs DCC (Direct Computer Control)</h3></summary>
  <p><strong>Catatan:</strong> Memahami alasan alignment selalu dilakukan dua tahap: kasar manual lalu halus otomatis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghilangkan pengaruh variasi tangan operator terhadap gaya sentuh awal.</p>
  <h4>Poin bahasan</h4><p>Pada tahap manual, operator menggerakkan joystick; pada tahap DCC, komputer mengambil alih dengan kecepatan dan gaya konstan.</p>
  <h4>Definisi &amp; notasi</h4><p>Variasi repeatability manual ~5-15 um vs DCC ~1-2 um.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Lakukan pengukuran manual singkat untuk memberi posisi perkiraan benda. (2) Aktifkan mode DCC untuk mengukur ulang datum A, B, C dengan titik lebih banyak. (3) Gunakan hasil DCC sebagai referensi akhir semua fitur.</p>
  <h4>Contoh &amp; latihan</h4><p>Menggunakan alignment DCC dua-tahap memangkas variasi pengulangan antar-operator dari 12 um (manual) menjadi 1,5 um (-87,5%). Latihan: jika 1 siklus manual butuh 2 menit dan DCC halus butuh 1 menit, berapa persen waktu ekstra yang sangat sepadan untuk menurunkan error 8x? (kunci: 50% tambahan waktu alignment awal saja).</p>
  <h4>Batas Cakupan</h4><p>Fixture permanen berpresisi memungkinkan lewati tahap manual untuk lot massal.</p>
  <h4>Keterkaitan</h4><p>Praktik baku di seluruh laboratorium CMM profesional. Sumber: ISO 10360-2:2009.</p>
  </details>
  <details>
  <summary><h3>D. Iterative Alignment untuk Permukaan Kontur Bebas</h3></summary>
  <p><strong>Catatan:</strong> Menyelaraskan komponen tanpa bidang datar seperti bodi mobil, sudu turbin, atau cetakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan minimal 6 titik target datum tersebar di permukaan CAD 3D.</p>
  <h4>Poin bahasan</h4><p>Software mengulang proses pencocokan titik ke CAD hingga selisih residu mengecil di bawah ambang toleransi.</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria konvergensi residu tipikal: &lt;= 0,005 mm.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Impor model CAD nominal. (2) Tentukan 6 titik target sesuai datum target gambar. (3) Jalankan iterasi berulang hingga residu maksimum di bawah 5 um.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada casing aluminium lengkung, iterasi pertama menyisakan residu 0,12 mm, iterasi kedua 0,018 mm, dan iterasi ketiga 0,003 mm (lulus kriteria &lt;= 0,005 mm). Latihan: bila residu awal 0,10 mm dan tiap iterasi memangkas error 80%, berapa residu setelah 2 iterasi? (kunci: 0,004 mm).</p>
  <h4>Batas Cakupan</h4><p>Algoritma optimasi non-linear internal software tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Penting untuk industri otomotif dan komponen cetak 3D. Sumber: ISO 1101:2017.</p>
  </details>
  <details>
  <summary><h3>E. Best-Fit Alignment untuk Evaluasi Profil</h3></summary>
  <p><strong>Catatan:</strong> Menggeser dan memutar awan titik untuk mencari posisi optimal di dalam pita profil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan best-fit bebas (tanpa datum) dari alignment terkunci datum A-B-C.</p>
  <h4>Poin bahasan</h4><p>Hanya diizinkan bila FCF profil tidak mengunci datum yang dilarang bergeser.</p>
  <h4>Definisi &amp; notasi</h4><p>Best-fit meminimalkan jumlah kuadrat jarak residu (Least Squares).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Pastikan gambar tidak melarang pergeseran datum. (2) Pilih semua titik profil permukaan yang diukur. (3) Jalankan Best-Fit 2D atau 3D lalu laporkan penyimpangan max/min.</p>
  <h4>Contoh &amp; latihan</h4><p>Satu kontur turbine blade tampak gagal +0,35 mm / -0,05 mm akibat sedikit offset fixture; setelah Best-Fit diizinkan (profil tanpa datum), deviasi menjadi +0,15 mm / -0,15 mm (lulus batas +/-0,20 mm). Latihan: hitung total lebar pita deviasi pada kedua kasus tersebut (kunci: tetap 0,40 mm, namun posisinya terpusat).</p>
  <h4>Batas Cakupan</h4><p>Jangan memakai Best-Fit pada FCF posisi yang mengacu penuh [A | B | C].</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 5 dengan peringatan etika metrologi. Sumber: ASME Y14.5-2018.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Ekstraksi Fitur Geometri dan Fitting Algoritma</h2></summary>
<p><em>Catatan:</em> Memahami bagaimana software CMM mengubah sekumpulan titik X, Y, Z menjadi ukuran dan bentuk resmi.</p>
  <details>
  <summary><h3>A. Jumlah Titik Minimum vs Rekomendasi Praktik Baik</h3></summary>
  <p><strong>Catatan:</strong> Menghindari pengukuran buta yang hanya memakai jumlah titik matematis minimum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan jumlah titik ideal untuk bidang, lingkaran, silinder, dan kerucut.</p>
  <h4>Poin bahasan</h4><p>Mengukur lingkaran dengan 3 titik selalu menghasilkan kebulatan nol palsu sehingga cacat oval tidak terdeteksi.</p>
  <h4>Definisi &amp; notasi</h4><p>Minimum matematis: bidang 3, lingkaran 3, silinder 6, bola 4. Rekomendasi: 2-4x lipat.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tentukan fitur target. (2) Sebar titik merata di seluruh keliling atau panjang (jangan menumpuk di satu sisi). (3) Tambahkan titik bila permukaan diketahui rentan oval/taper.</p>
  <h4>Contoh &amp; latihan</h4><p>Lubang oval dengan beda diameter 0,04 mm terlewat saat diukur 3 titik (error kebulatan 0,000 mm); saat dinaikkan menjadi 12 titik merata, software langsung mendeteksi deviasi 0,020 mm. Latihan: jika minimum matematis silinder 6 titik dan praktik baik meminta 3x lipat (sebar di 3 irisan), berapa titik per irisan? (kunci: 6 titik x 3 irisan = 18 titik).</p>
  <h4>Batas Cakupan</h4><p>Untuk scanning kontinu berlaku pengaturan kerapatan titik/mm (Bab 3B).</p>
  <h4>Keterkaitan</h4><p>Menjamin fitur yang dihitung benar-benar mewakili benda nyata. Sumber: ISO 10360-6.</p>
  </details>
  <details>
  <summary><h3>B. Least Squares (Gaussian) vs Minimum Zone (Chebyshev)</h3></summary>
  <p><strong>Catatan:</strong> Memilih algoritma matematika fitting sesuai tujuan inspeksi (rata-rata vs GD&amp;T).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan lingkaran Gaussian (stabil untuk lokasi) dari Minimum Zone (resmi untuk bentuk).</p>
  <h4>Poin bahasan</h4><p>Least Squares meminimalkan jumlah kuadrat jarak; Minimum Zone mencari jarak tersempit dua batas sejajar/sepusat.</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai deviasi Minimum Zone selalu &lt;= nilai Least Squares.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Gunakan Least Squares untuk mencari pusat lubang yang stabil. (2) Gunakan Minimum Zone / Chebyshev saat mengevaluasi Flatness, Straightness, atau Circularity resmi ISO. (3) Catat algoritma pada laporan QC.</p>
  <h4>Contoh &amp; latihan</h4><p>Data 20 titik kebulatan menghasilkan 14 um saat dievaluasi Gaussian (Least Squares) tetapi 11 um saat dievaluasi Minimum Zone Chebyshev (-21,4%, sesuai definisi ISO 1101). Latihan: bila batas kebulatan adalah 12 um, algoritma mana yang meloloskan benda tersebut? (kunci: Minimum Zone, 11 um &lt;= 12 um).</p>
  <h4>Batas Cakupan</h4><p>Teori optimasi Chebyshev dibahas dalam literatur matematika numerik.</p>
  <h4>Keterkaitan</h4><p>Mencegah sengketa angka berbeda antar-merek software CMM. Sumber: ISO 10360-2:2009; ISO 1101:2017.</p>
  </details>
  <details>
  <summary><h3>C. Maximum Inscribed (MI) dan Minimum Circumscribed (MC)</h3></summary>
  <p><strong>Catatan:</strong> Meniru langsung cara kerja komponen kawin (poros masuk lubang, ring masuk poros).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung diameter efektif perakitan untuk lubang (MI) dan poros (MC).</p>
  <h4>Poin bahasan</h4><p>MI adalah lingkaran terbesar yang muat di dalam lubang; MC adalah lingkaran terkecil yang membungkus poros.</p>
  <h4>Definisi &amp; notasi</h4><p>Lubang kawin = MI; Poros kawin = MC.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Untuk memeriksa apakah poros muat masuk lubang, pilih MI pada fitur lubang. (2) Pilih MC pada fitur poros. (3) Bandingkan MI/MC dengan batas MMC.</p>
  <h4>Contoh &amp; latihan</h4><p>Lubang 40 H7 yang sedikit oval memiliki diameter Gaussian 40,012 mm tetapi Maximum Inscribed (MI) hanya 39,996 mm (selisih 16 um sehingga gagal muat terhadap poros 40,000 mm!). Latihan: bila poros memiliki Gaussian 39,990 mm namun MC 40,004 mm, berapa mikrometer pembesaran efektif akibat ovalitas? (kunci: 14 um).</p>
  <h4>Batas Cakupan</h4><p>Konsep envelope (E) dibahas secara desain pada Buku 27.</p>
  <h4>Keterkaitan</h4><p>Alat penting mengevaluasi risiko macet di perakitan. Sumber: ASME Y14.5-2018.</p>
  </details>
  <details>
  <summary><h3>D. Pengaruh Cakupan Busur Pendek (Partial Arc) pada Fitting</h3></summary>
  <p><strong>Catatan:</strong> Menyadari lonjakan error besar saat mencoba menghitung lingkaran dari busur kurang dari 90 derajat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari penaksiran pusat fillet atau radius pendek menggunakan algoritma biasa.</p>
  <h4>Poin bahasan</h4><p>Saat sudut busur di bawah 60 derajat, sedikit noise 2 um dapat menggeser pusat lingkaran sejauh 50-100 um.</p>
  <h4>Definisi &amp; notasi</h4><p>Rekomendasi busur stabil: minimal &gt;= 90-180 derajat.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Cek sudut busur fitur yang akan diukur. (2) Jika &lt; 60 derajat, kunci nilai radius nominal dari CAD atau perbanyak titik scanning. (3) Hindari memakai pusat radius pendek sebagai datum.</p>
  <h4>Contoh &amp; latihan</h4><p>Radius R10 mm yang hanya diukur pada busur 30 derajat memperbesar error titik 2 um menjadi kesalahan pusat &gt; 40 um (amplifikasi 20x). Latihan: bila busur diukur 180 derajat penuh, apakah kesalahan pusat lebih kecil atau lebih besar dibanding busur 30 derajat? (kunci: jauh lebih kecil dan stabil).</p>
  <h4>Batas Cakupan</h4><p>Analisis ketidakpastian kovarians busur dibahas di Buku 23.</p>
  <h4>Keterkaitan</h4><p>Jebakan klasik pemrogram CMM pemula. Sumber: ZEISS (2010), hal. 10.</p>
  </details>
  <details>
  <summary><h3>E. Filtering dan Penghapusan Outlier (Burr/Debu)</h3></summary>
  <p><strong>Catatan:</strong> Membersihkan titik liar akibat debu atau goresan agar tidak merusak hasil perhitungan bentuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan filter outlier 2-3 sigma secara hati-hati tanpa menyembunyikan cacat nyata.</p>
  <h4>Poin bahasan</h4><p>Satu serpihan logam 50 um pada permukaan akan merusak nilai Flatness hingga 10x lipat jika tidak dibersihkan atau difilter.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas outlier statistik umum: |residual| &gt; 3 x sigma.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Bersihkan benda kerja sebelum mengukur. (2) Tinjau grafik titik ekstrem untuk membedakan debu dari penyok permanen. (3) Catat setiap penggunaan filter outlier di laporan akhir.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari 100 titik kerataan, 99 titik berada di rentang +/-0,010 mm dan 1 titik melonjak ke +0,065 mm akibat debu halus; menghapus 1 titik liar setelah verifikasi fisik mengembalikan nilai flatness dari 0,075 mm menjadi 0,020 mm. Latihan: berapa persen titik yang dihapus jika 2 outlier disaring dari 200 titik scan? (kunci: 1%).</p>
  <h4>Batas Cakupan</h4><p>Pengaturan cut-off UPR kebulatan dibahas pada standar filter ISO 16610.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 6 dengan integritas pengolahan data. Sumber: ISO 1101:2017.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Verifikasi GD&amp;T di Software CMM</h2></summary>
<p><em>Catatan:</em> Menerapkan simbol-simbol Buku 27 secara langsung ke dalam laporan otomatis mesin CMM.</p>
  <details>
  <summary><h3>A. Evaluasi Flatness, Circularity, dan Cylindricity</h3></summary>
  <p><strong>Catatan:</strong> Menghitung dan membaca peta deviasi warna (color map) untuk kontrol bentuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan error bentuk aktual dari posisi/ukuran fitur.</p>
  <h4>Poin bahasan</h4><p>Software CMM mengabaikan datum saat menghitung ketiga kontrol bentuk ini.</p>
  <h4>Definisi &amp; notasi</h4><p>Deviasi = titik tertinggi - titik terendah dari bidang/lingkaran ideal.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Pilih fitur hasil ukur (plane/circle/cylinder). (2) Pilih karakteristik form sesuai FCF. (3) Aktifkan tampilan color map untuk melihat lokasi penyok atau taper.</p>
  <h4>Contoh &amp; latihan</h4><p>Peta warna silinder menunjukkan deviasi +0,012 mm di ujung atas dan -0,008 mm di ujung bawah (silindrisitas 0,020 mm, lulus batas 0,025 mm dengan margin 0,005 mm). Latihan: jika skala warna merah mulai di +0,010 mm dan biru di -0,010 mm, berapa total rentang batas warna tersebut? (kunci: 0,020 mm).</p>
  <h4>Batas Cakupan</h4><p>Definisi simbol telah dibahas tuntas di Buku 27.</p>
  <h4>Keterkaitan</h4><p>Penerapan langsung Bab 2 Buku 27 di CMM. Sumber: ISO 1101:2017.</p>
  </details>
  <details>
  <summary><h3>B. Evaluasi True Position dan Bonus MMC Otomatis</h3></summary>
  <p><strong>Catatan:</strong> Memastikan software CMM mengonfigurasi datum dan modifier (M) persis seperti FCF gambar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi hasil hitung otomatis software dengan perhitungan manual tangan.</p>
  <h4>Poin bahasan</h4><p>Satu kali salah mencentang kotak MMC/RFS di software mengubah status seluruh lot produksi.</p>
  <h4>Definisi &amp; notasi</h4><p>T_izin = T_FCF + Bonus; Bonus = |Aktual - MMC|.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Masukkan ukuran nominal, batas +/-, dan FCF posisi. (2) Aktifkan centang MMC/LMC hanya jika tertera (M)/(L) di gambar. (3) Hitung ulang 1 lubang dengan kalkulator tangan untuk validasi program.</p>
  <h4>Contoh &amp; latihan</h4><p>Lubang 10,0 +/-0,2 mm (MMC = 9,8 mm) terukur 10,1 mm dengan dX=0,12, dY=0,16 (posisi aktual 0,40 mm). Tanpa centang MMC (batas 0,25 mm) software menyatakan GAGAL; setelah MMC aktif (bonus 0,30 -> izin 0,55 mm), status menjadi LULUS. Latihan: hitung sisa margin setelah bonus MMC aktif (kunci: 0,55 - 0,40 = 0,15 mm).</p>
  <h4>Batas Cakupan</h4><p>Jangan mengaktifkan MMC tanpa perintah eksplisit gambar.</p>
  <h4>Keterkaitan</h4><p>Validasi wajib program CMM sebelum produksi massal. Sumber: ASME Y14.5-2018.</p>
  </details>
  <details>
  <summary><h3>C. Evaluasi Profile of a Surface vs Model CAD</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan ratusan titik scan langsung terhadap permukaan nominal CAD 3D.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca nilai max positive (+), max negative (-), dan total profile value.</p>
  <h4>Poin bahasan</h4><p>Untuk profil bilateral simetris T, nilai evaluasi CMM standar ISO/ASME = 2 x max(|+dev|, |-dev|).</p>
  <h4>Definisi &amp; notasi</h4><p>Profil bilateral = 2 x maks(|deviasi ekstrem|).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Impor file CAD nominal (STEP/IGES). (2) Pindai permukaan benda dalam sistem alignment datum A-B-C. (3) Bandingkan nilai profil 2x ekstrem terhadap nilai FCF.</p>
  <h4>Contoh &amp; latihan</h4><p>Pemindaian menghasilkan deviasi maksimum +0,08 mm dan minimum -0,12 mm; menurut rumus bilateral ISO/ASME, nilai profil = 2 x 0,12 = 0,24 mm (lulus bila batas FCF 0,30 mm). Latihan: bila deviasi adalah +0,18 mm dan -0,05 mm, berapa nilai profil bilateral terhitung? (kunci: 2 x 0,18 = 0,36 mm).</p>
  <h4>Batas Cakupan</h4><p>Untuk profil asimetris (U/UZ) batas dalam/luar dihitung terpisah.</p>
  <h4>Keterkaitan</h4><p>Keunggulan terbesar CMM dibanding alat manual. Sumber: ISO 1101:2017.</p>
  </details>
  <details>
  <summary><h3>D. Evaluasi Runout dan Total Runout Tanpa V-Block</h3></summary>
  <p><strong>Catatan:</strong> Mensimulasikan putaran datum sumbu A-B di software CMM.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan hasil Circular Runout CMM dengan hasil dial gauge bengkel.</p>
  <h4>Poin bahasan</h4><p>CMM mengambil titik sepanjang permukaan silinder lalu menghitung variasi radial terhadap sumbu datum.</p>
  <h4>Definisi &amp; notasi</h4><p>Runout = 2 x (r_max - r_min) atau selisih jarak radial (tergantung tipe TIR).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Ukur kedua dudukan bantalan untuk membentuk sumbu datum 3D (A-B). (2) Ukur penampang target dengan scanning kecepatan stabil. (3) Baca nilai Circular atau Total Runout di laporan.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah poros menghasilkan Total Runout CMM 0,032 mm dibanding dial gauge meja 0,035 mm (selisih hanya 3 um akibat perbedaan jumlah titik). Latihan: bila batas Total Runout 0,050 mm dan hasil CMM 0,032 mm, berapa persen toleransi terpakai? (kunci: 64%).</p>
  <h4>Batas Cakupan</h4><p>Jika jumlah titik CMM sedikit, hasil bisa lebih kecil dari dial gauge kontinu.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan laporan QC modern dengan pengecekan bengkel. Sumber: ISO 1101:2017.</p>
  </details>
  <details>
  <summary><h3>E. Membaca dan Memverifikasi Laporan CMM (Report Audit)</h3></summary>
  <p><strong>Catatan:</strong> Memastikan setiap laporan CMM menyertakan tanggal, suhu, operator, nomor program, dan status.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendeteksi kesalahan umum pelaporan seperti satuan inci/mm atau tanda minus terbalik.</p>
  <h4>Poin bahasan</h4><p>Laporan tanpa metadata suhu dan ID mesin tidak sah untuk audit mutu ISO 9001.</p>
  <h4>Definisi &amp; notasi</h4><p>Kelengkapan metadata (%) = (field terisi / field wajib) x 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Cek unit satuan (mm vs inci) dan standar acuan (ISO/ASME). (2) Periksa baris deviasi berwarna kuning/merah yang mendekati batas (&gt;= 90%). (3) Pastikan tanda tangan/timestamp digital tersedia.</p>
  <h4>Contoh &amp; latihan</h4><p>Audit 25 laporan inspeksi menemukan 23 laporan lengkap (92%) dan 2 laporan belum mencatat suhu ruang ukur (8%). Latihan: jika 10 dari 50 fitur di satu laporan berwarna merah, berapa persen tingkat kelulusan fitur (First Time Yield fitur)? (kunci: 80%).</p>
  <h4>Batas Cakupan</h4><p>Integrasi ERP/MES otomatis berada di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 7 sebelum masuk ke aplikasi industri. Sumber: ISO 10360-2:2009.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Strategi Pemrograman dan Pengukuran Efisien</h2></summary>
<p><em>Catatan:</em> Merancang jalur probe aman, cepat, dan bebas tabrakan agar kapasitas mesin CMM optimal.</p>
  <details>
  <summary><h3>A. Perencanaan Clearance Plane dan Retract Distance</h3></summary>
  <p><strong>Catatan:</strong> Menentukan jarak aman di atas benda kerja agar probe bergerak cepat tanpa menabrak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung penghematan waktu siklus dengan mengoptimalkan jarak mundur (retract).</p>
  <h4>Poin bahasan</h4><p>Clearance plane yang terlalu tinggi membuang waktu gerak vertikal Z; terlalu rendah berisiko menabrak klem.</p>
  <h4>Definisi &amp; notasi</h4><p>Retract tipikal: 2-5 mm; Clearance plane: 20-50 mm di atas titik/klem tertinggi.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Ukur tinggi maksimum benda ditambah klem fixture. (2) Tetapkan clearance plane +30 mm di atasnya. (3) Gunakan retract pendek 2 mm di dalam lubang sempit.</p>
  <h4>Contoh &amp; latihan</h4><p>Menurunkan clearance plane dari 150 mm ke 50 mm pada program dengan 60 fitur memangkas waktu tempuh vertikal hingga 45 detik per part; untuk 200 part/minggu hemat 2,5 jam. Latihan: bila 1 part dihemat 30 detik dan diproduksi 120 part/hari, berapa menit waktu mesin CMM dihemat per hari? (kunci: 60 menit = 1 jam).</p>
  <h4>Batas Cakupan</h4><p>Simulasi tabrakan 3D software bergantung pada versi lisensi masing-masing.</p>
  <h4>Keterkaitan</h4><p>Kunci produktivitas laboratorium CMM harian. Sumber: ZEISS (2010).</p>
  </details>
  <details>
  <summary><h3>B. Offline Programming dari Model CAD 3D</h3></summary>
  <p><strong>Catatan:</strong> Membuat dan menguji program CMM di komputer kantor sementara mesin tetap aktif mengukur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung peningkatan utilisasi mesin CMM ketika pemrograman dipindah offline.</p>
  <h4>Poin bahasan</h4><p>Pemrograman online menghentikan mesin mahal selama berjam-jam hanya untuk mengajar titik probe.</p>
  <h4>Definisi &amp; notasi</h4><p>Utilisasi CMM = (jam_ukur_aktif / total_jam_shift) x 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Impor file CAD 3D ke workstation offline. (2) Buat alignment, fitur, dan jalur probe dengan simulasi virtual. (3) Uji coba pertama di mesin dengan kecepatan 25%.</p>
  <h4>Contoh &amp; latihan</h4><p>Memindahkan pembuatan program (4 jam/part) ke mode offline menaikkan utilisasi aktif CMM dari 55% menjadi 88% (+33 poin persen). Latihan: pada mesin seharga Rp 2 M yang beroperasi 8 jam/hari, berapa jam ekstra tersedia per minggu (5 hari) jika utilisasi naik 25%? (kunci: 10 jam/minggu).</p>
  <h4>Batas Cakupan</h4><p>Rincian bahasa pemrograman DMIS berada di luar cakupan pengantar ini.</p>
  <h4>Keterkaitan</h4><p>Mendorong pengembalian investasi (ROI) pembelian CMM. Sumber: ISO 10360-2:2009.</p>
  </details>
  <details>
  <summary><h3>C. Desain Fixture Sederhana Tanpa Menghalangi Probe</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan klem di luar area kontak agar seluruh fitur dapat dijangkau dalam 1 setup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari gaya klem berlebihan yang membuat komponen tipis melengkung.</p>
  <h4>Poin bahasan</h4><p>Gaya klem berlebihan menghasilkan data ukuran palsu yang kembali normal setelah benda dilepas.</p>
  <h4>Definisi &amp; notasi</h4><p>Target: 1 setup tunggal mencakup &gt;= 80-90% fitur kritis.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Gunakan sistem pelat berlubang (modular fixture) dengan standoff pin di bawah datum A. (2) Hindari klem tepat di sisi pengukuran profil. (3) Lakukan kencang ringan jari (hand-tight) untuk benda tipis.</p>
  <h4>Contoh &amp; latihan</h4><p>Memindahkan 2 klem dari sisi luar ke dalam lubang tidak terukur memungkinkan inspeksi seluruh profil dalam 1 setup (10 menit) dibanding 2 setup (25 menit, hemat 60%). Latihan: jika 1 lot 40 part menghemat 15 menit/part, berapa jam dihemat? (kunci: 10 jam).</p>
  <h4>Batas Cakupan</h4><p>Desain jig/fixture produksi massal dibahas pada rumpun Pemesinan.</p>
  <h4>Keterkaitan</h4><p>Menurunkan risiko kerusakan benda saat pengukuran. Sumber: ZEISS (2010).</p>
  </details>
  <details>
  <summary><h3>D. Pengukuran Multi-Part (Palletizing) untuk Shift Malam</h3></summary>
  <p><strong>Catatan:</strong> Menyusun beberapa benda identik dalam satu pelat untuk berjalan otomatis tanpa operator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung penambahan kapasitas uji pada mode lights-out inspection.</p>
  <h4>Poin bahasan</h4><p>Palletizing memanfaatkan offset koordinat sederhana (looping X/Y) pada 1 program dasar.</p>
  <h4>Definisi &amp; notasi</h4><p>Output shift = (jam_tersedia x 60) / waktu_siklus_per_part.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Susun 4-8 part identik di grid jarak tepat (mis. 150 mm). (2) Tambahkan fungsi loop array di program CMM. (3) Uji coba pada 1 baris pertama sebelum ditinggal otomatis.</p>
  <h4>Contoh &amp; latihan</h4><p>Satu palet berisi 6 casing (waktu siklus 15 menit/unit = 90 menit total) dapat berjalan otomatis di akhir shift tanpa lembur operator (hemat 1,5 jam biaya lembur/hari). Latihan: bila 1 siklus part butuh 12 menit dan tersedia 4 jam otomatis setelah shift berakhir, berapa maksimum unit selesai? (kunci: 20 unit).</p>
  <h4>Batas Cakupan</h4><p>Otomasi lengan robot pemuat palet berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Memaksimalkan ROI mesin CMM 24/7. Sumber: ISO 10360-2:2009.</p>
  </details>
  <details>
  <summary><h3>E. Validasi Program Baru Sebelum Dipakai Produksi</h3></summary>
  <p><strong>Catatan:</strong> Menjalankan uji korelasi 3 artikel dan tes pengulangan sebelum program CMM dikunci.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi angka program baru bebas dari salah ketik nominal atau arah vektor.</p>
  <h4>Poin bahasan</h4><p>Program yang salah satu digit angka nominalnya dapat menolak ratusan produk baik atau meloloskan barang cacat.</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria lulus pengulangan: range 5x ulang &lt;= 10% toleransi.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Jalankan program pada 1 part sebanyak 5 kali beruntun tanpa melepas benda. (2) Cek selisih max-min tiap fitur kunci. (3) Kunci revisi program (read-only) setelah disetujui supervisor QC.</p>
  <h4>Contoh &amp; latihan</h4><p>Validasi 5 pengulangan pada lubang ber-toleransi 30 um menghasilkan range 2,1 um (7% toleransi, lulus kriteria &lt;= 10%). Latihan: jika toleransi 40 um dan range 5 pengulangan adalah 6 um, berapa persen rasio range terhadap toleransi dan apakah lulus? (kunci: 15%, gagal/perlu cek setup).</p>
  <h4>Batas Cakupan</h4><p>Studi Gage R&amp;R penuh antar-operator dibahas di Buku 23.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 8 dengan kendali kualitas program. Sumber: ISO 10360-2:2009.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Ketidakpastian dan Sumber Error pada CMM</h2></summary>
<p><em>Catatan:</em> Mengenali lima kontributor utama kesalahan pengukuran 3D dan cara mengendalikannya.</p>
  <details>
  <summary><h3>A. Lima Sumber Utama Error CMM (Model Vektor)</h3></summary>
  <p><strong>Catatan:</strong> Memetakan mesin, probe, lingkungan, benda kerja, dan operator sebagai sumber variasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan diagram sederhana untuk mengurutkan penyebab saat hasil ukur tiba-tiba melompat.</p>
  <h4>Poin bahasan</h4><p>Sebanyak 21 parameter kesalahan geometrik (6 error x 3 sumbu + 3 ketegaklurusan sumbu) dikoreksi dalam error map pabrik.</p>
  <h4>Definisi &amp; notasi</h4><p>Error total = gabungan (geometrik, probe, termal, permukaan, operator).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Cek suhu dan getaran lingkungan terlebih dahulu. (2) Periksa kebersihan/kualifikasi stylus. (3) Audit strategi alignment dan kebersihan benda kerja.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat hasil ukur diameter bergeser +8 um dari biasanya, pengecekan berurutan menemukan suhu benda masih +5 derajat C di atas 20 derajat C (menyumbang 5,8 um atau 72% error). Latihan: bila total error 10 um terdiri dari termal 6 um, probe 2 um, dan lainnya 2 um, berapa persen kontribusi error termal? (kunci: 60%).</p>
  <h4>Batas Cakupan</h4><p>Penurunan matematis error map kinematik berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Kerangka diagnostik harian ruang CMM. Sumber: ZEISS (2010), hal. 12.</p>
  </details>
  <details>
  <summary><h3>B. Efek Gradien Suhu Vertikal dan Aliran AC Langsung</h3></summary>
  <p><strong>Catatan:</strong> Mengapa hembusan AC langsung ke jembatan CMM menyebabkan deformasi melengkung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menempatkan sensor suhu ruangan secara tepat pada ketinggian meja kerja.</p>
  <h4>Poin bahasan</h4><p>Beda suhu 1 derajat C antara sisi kiri dan kanan jembatan aluminium dapat membengkokkan sumbu Z beberapa mikrometer.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas gradien suhu ruang lab standar: &lt;= 1 derajat C per jam dan &lt;= 1 derajat C per meter.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hindari menaruh diffuser AC tepat di atas jembatan CMM. (2) Jauhkan mesin dari pintu keluar/masuk dan sinar matahari langsung. (3) Pantau grafik suhu 24 jam.</p>
  <h4>Contoh &amp; latihan</h4><p>Memasang penyekat aliran udara (baffle) menurunkan fluktuasi suhu puncak dari 3,2 derajat C/jam menjadi 0,6 derajat C/jam (-81,3%, memenuhi syarat lab). Latihan: bila suhu pagi 19,5 derajat C dan siang 22,5 derajat C dalam 3 jam, berapa laju perubahan suhu rata-rata per jam? (kunci: 1,0 derajat C/jam).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan desain BTU ruang metrologi tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Penyebab tersering hasil CMM berubah antara pagi dan siang. Sumber: ISO 10360-2:2009 Klausul 5.1.</p>
  </details>
  <details>
  <summary><h3>C. Getaran Lantai dan Isolasi Pondasi</h3></summary>
  <p><strong>Catatan:</strong> Melindungi air bearing dari getaran mesin press, forklift, atau jalan raya di dekat lab.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai kapan dibutuhkan peredam pasif/aktif (air mount) di bawah kaki granit CMM.</p>
  <h4>Poin bahasan</h4><p>Getaran mikrometer menimbulkan kebisingan sinyal saat scanning permukaan halus.</p>
  <h4>Definisi &amp; notasi</h4><p>Getaran berlebih menaikkan nilai R0 (repeatability range) di luar batas ISO 10360.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Lakukan survei getaran lantai sebelum pemasangan CMM baru. (2) Pisahkan pelat beton lantai CMM dari lantai produksi (expansion joint). (3) Pasang bantalan isolator udara.</p>
  <h4>Contoh &amp; latihan</h4><p>Setelah memasang bantalan isolator aktif pada CMM dekat area stamping, lonjakan noise pengukuran kebulatan turun dari 4,5 um menjadi 0,9 um (-80%). Latihan: jika batas kebulatan 8 um, berapa persen noise memakan batas sebelum vs sesudah isolasi? (kunci: dari 56,3% turun ke 11,3%).</p>
  <h4>Batas Cakupan</h4><p>Pengukuran frekuensi getaran spektrum dibahas pada rumpun Perawatan Prediktif.</p>
  <h4>Keterkaitan</h4><p>Penting bagi pemasangan shop-floor CMM. Sumber: ISO 10360-2:2009.</p>
  </details>
  <details>
  <summary><h3>D. Kesalahan Kosinus (Cosine Error) pada Pengukuran Sudut</h3></summary>
  <p><strong>Catatan:</strong> Memahami error geometris kecil ketika arah gerak probe tidak tegak lurus permukaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung besar selisih bacaan akibat sudut pendekatan probe meleset theta.</p>
  <h4>Poin bahasan</h4><p>Selisih panjang terbaca berbanding terbalik dengan cos(theta).</p>
  <h4>Definisi &amp; notasi</h4><p>Error relatif = (1/cos(theta) - 1) x 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Pastikan vektor pendekatan probe tegak lurus bidang CAD. (2) Gunakan sudut probe A/B yang paling mendekati normal permukaan. (3) Periksa hasil titik saat sudut &gt; 15 derajat.</p>
  <h4>Contoh &amp; latihan</h4><p>Kesalahan sudut pendekatan 10 derajat pada panjang 100 mm memberi selisih panjang 100 x (1/cos(10 derajat) - 1) = 1,54 mm (jauh lebih besar dari toleransi!). Latihan: berapa error kosinus pada panjang 50 mm jika sudut miring 5 derajat? (kunci: 50 x (1/0,99619 - 1) = 0,191 mm).</p>
  <h4>Batas Cakupan</h4><p>Kompensasi vektor bola 3D otomatis aktif pada software CMM modern.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan pentingnya memilih sudut A/B probe yang tepat. Sumber: ZEISS (2010).</p>
  </details>
  <details>
  <summary><h3>E. Prinsip Guard Banding dari Ketidakpastian CMM</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan pita aman terima/tolak saat hasil ukur berada tepat di pinggir batas toleransi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung zona terima pasti, zona abu-abu, dan zona tolak pasti.</p>
  <h4>Poin bahasan</h4><p>Keputusan terima tanpa guard banding pada batas kritis menaikkan risiko keluhan pelanggan.</p>
  <h4>Definisi &amp; notasi</h4><p>Terima pasti: LSL + U &lt;= x &lt;= USL - U.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Ambil estimasi ketidakpastian tugas spesifik U. (2) Geser batas spesifikasi masuk ke dalam sebesar U. (3) Investigasi ulang setiap sampel di zona abu-abu.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk lubang 50,000-50,025 mm dengan U_CMM = 0,003 mm, zona terima pasti adalah 50,003-50,022 mm; hasil 50,024 mm jatuh di zona abu-abu sehingga diukur ulang dengan alat lebih teliti. Latihan: jika toleransi +/-0,020 mm dan U = 0,002 mm, berapa lebar zona terima pasti yang tersisa? (kunci: 0,036 mm atau 90% pita).</p>
  <h4>Batas Cakupan</h4><p>Kalkulasi lengkap anggaran ketidakpastian GUM mengacu pada Buku 23.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 9 dengan disiplin keputusan QC. Sumber: ISO 10360-2:2009.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Aplikasi CMM: Cetakan, Otomotif, dan Produksi Massal</h2></summary>
<p><em>Catatan:</em> Menerapkan alur inspeksi 3D pada lima skenario industri nyata.</p>
  <details>
  <summary><h3>A. Inspeksi Cetakan Injeksi Plastik (Mold &amp; Die)</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa rongga 3D, garis pemisah, dan pin inti sebelum cetakan dikirim ke mesin injeksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan perbandingan CAD berwarna untuk menemukan area kekurangan/kelebihan baja.</p>
  <h4>Poin bahasan</h4><p>Satu kesalahan 0,1 mm di cetakan akan menggandakan cacat ke jutaan produk plastik.</p>
  <h4>Definisi &amp; notasi</h4><p>Tingkat kesesuaian = (titik dalam toleransi / total titik) x 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Alignment pada 4 datum sudut pelat cetakan. (2) Pindai permukaan rongga dengan scanning probe. (3) Kirim peta deviasi ke tim EDM/CNC untuk polishing ulang area merah.</p>
  <h4>Contoh &amp; latihan</h4><p>Pemindaian 2.000 titik rongga cetakan mengungkap 40 titik kelebihan baja (+0,08 mm) di sudut rusuk; perbaikan selektif 2 jam menyelamatkan 1 minggu uji coba cetak (hemat Rp 25 jt). Latihan: bila 1.960 dari 2.000 titik berada dalam +/-0,03 mm, berapa persen tingkat kesesuaian rongga? (kunci: 98%).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas parameter injeksi plastik.</p>
  <h4>Keterkaitan</h4><p>Aplikasi bernilai tambah tertinggi bagi industri mold making. Sumber: ISO 10360-2:2009.</p>
  </details>
  <details>
  <summary><h3>B. Inspeksi First Article (FAI) Produksi Massal</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi 100% dimensi dan GD&amp;T pada sampel pertama pasca-setup mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengurangi risiko scrap massal dengan menangkap kesalahan offset di awal lot.</p>
  <h4>Poin bahasan</h4><p>Setelah FAI 100% lulus, produksi lanjutan dapat memakai sampling berkala pada fitur CTQ.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio pengurangan waktu sampling = (waktu_FAI - waktu_sampling) / waktu_FAI.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Ukur 100% fitur dari gambar balon (Buku 27) pada sampel pertama. (2) Koreksi offset CNC bila ada deviasi &gt; 50% toleransi. (3) Lanjut ke inspeksi sampling 10-20 fitur kritis tiap 2 jam.</p>
  <h4>Contoh &amp; latihan</h4><p>FAI penuh 60 fitur memakan 35 menit, sedangkan inspeksi monitoring 12 fitur CTQ hanya 7 menit (-80% waktu per sampel selama produksi). Latihan: dalam 1 shift terdapat 1 FAI dan 4 monitoring, hitung total waktu CMM terpakai (kunci: 35 + 28 = 63 menit).</p>
  <h4>Batas Cakupan</h4><p>Format dokumen AS9102 aerospace berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Standar kendali mutu peluncuran produk baru. Sumber: Cogorno (2011), Bab 9.</p>
  </details>
  <details>
  <summary><h3>C. Inspeksi Blok Mesin dan Rumah Gearbox Otomotif</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa ketegaklurusan silinder, posisi lubang dowel, dan kerataan muka gasket.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan program cepat dengan star stylus untuk mengukur lubang sisi dalam.</p>
  <h4>Poin bahasan</h4><p>Industri otomotif membutuhkan siklus &lt; 10 menit agar CMM tidak menjadi bottleneck lini.</p>
  <h4>Definisi &amp; notasi</h4><p>Target Cpk proses kritis umumnya &gt;= 1,33 atau &gt;= 1,67.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Kunci Datum A (muka blok) dan B-C (dua lubang dowel). (2) Ukur seluruh diameter silinder pada 2 ketinggian. (3) Ekspor data ke grafik tren SPC untuk memantau keausan pahat boring.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengukur 4 silinder pada 2 ketinggian mendeteksi keausan pahat +0,004 mm per 50 blok sehingga pahat diganti tepat di blok ke-150 sebelum melewati batas atas +0,015 mm. Latihan: jika keausan +0,003 mm per 50 blok, setelah berapa blok total pergeseran mencapai +0,012 mm? (kunci: 200 blok).</p>
  <h4>Batas Cakupan</h4><p>Analisis SPC lanjutan dibahas di rumpun Pengendalian Mutu.</p>
  <h4>Keterkaitan</h4><p>Jantung kendali mutu industri powertrain. Sumber: ISO 10360-2:2009.</p>
  </details>
  <details>
  <summary><h3>D. Reverse Engineering Dasar Menggunakan CMM</h3></summary>
  <p><strong>Catatan:</strong> Mengambil titik permukaan komponen warisan yang tidak memiliki gambar CAD.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonversi data awan titik (IGES/STEP/CSV) menjadi model permukaan baru.</p>
  <h4>Poin bahasan</h4><p>Berguna saat pabrik harus membuat ulang suku cadang tua yang dokumen aslinya hilang.</p>
  <h4>Definisi &amp; notasi</h4><p>Akurasi rekonstruksi bergantung pada kerapatan grid titik (mis. spasi 2-5 mm).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tetapkan datum lokal sementara pada bidang terbersih. (2) Pindai garis kontur utama tiap jarak 5 mm. (3) Ekspor ke CAD untuk pembentukan kurva spline dan pembuatan gambar kerja baru.</p>
  <h4>Contoh &amp; latihan</h4><p>Memindai impeller pompa kuno diameter 150 mm dalam 40 menit menghasilkan 1.200 titik profil yang akurat hingga +/-0,02 mm untuk diproduksi ulang dengan CNC. Latihan: jika luas grid adalah 100 x 100 mm dengan spasi titik 5 mm di kedua arah, berapa jumlah titik grid yang diambil (21 x 21)? (kunci: 441 titik).</p>
  <h4>Batas Cakupan</h4><p>Pemodelan CAD permukaan kelas-A kompleks tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Solusi praktis bagi pemeliharaan mesin tua. Sumber: ZEISS (2010).</p>
  </details>
  <details>
  <summary><h3>E. Inspeksi Komponen Cetak 3D (Additive Manufacturing)</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi akurasi dimensi fitur dalam dan distorsi termal pasca-pelepasan build plate.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai kapan CMM sentuh memadai dan kapan perlu CT scan industri.</p>
  <h4>Poin bahasan</h4><p>CMM sangat akurat untuk permukaan luar dan lubang tembus, namun tidak dapat menjangkau saluran pendingin internal tertutup.</p>
  <h4>Definisi &amp; notasi</h4><p>Cakupan CMM = (fitur terjangkau probe / total fitur) x 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Periksa fitur luar dan bidang datum pasca-machining dengan CMM. (2) Tandai saluran internal tersembunyi yang tak terjangkau probe. (3) Kirim hanya bagian internal ke CT scan bila kritis.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari 25 fitur kritis braket cetak 3D logam, 21 fitur (84%) dapat diukur langsung di CMM internal dan 4 saluran dalam (16%) dijadwalkan ke layanan CT scan eksternal. Latihan: bila 18 dari 24 fitur terjangkau stylus CMM, berapa persen fitur yang tidak perlu CT scan? (kunci: 75%).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prinsip fisika sinar-X CT scan.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 10 dengan tren inspeksi mutakhir. Sumber: ISO 10360-2:2009.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Otomatisasi Ringkas dan Pengelolaan Data</h2></summary>
<p><em>Catatan:</em> Memperkenalkan alur kerja otomatis dasar, penyimpanan arsip, dan pemanfaatan tren SPC.</p>
  <details>
  <summary><h3>A. Alur Program Otomatis Tingkat Pengantar</h3></summary>
  <p><strong>Catatan:</strong> Memahami urutan langkah eksekusi 1-tombol dari home position hingga cetak laporan PDF.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyiapkan tombol cepat (operator mode) agar operator non-programmer dapat menjalankan ukur.</p>
  <h4>Poin bahasan</h4><p>Memisahkan mode Programmer dari mode Operator melindungi program dari perubahan tidak sengaja.</p>
  <h4>Definisi &amp; notasi</h4><p>Mode Operator hanya butuh 3 klik: Pilih Part -> Scan Barcode -> Mulai.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Kunci file program dengan hak akses read-only. (2) Buat tampilan instruksi foto cara pasang benda di layar. (3) Simpan output PDF otomatis ke folder bernomor batch.</p>
  <h4>Contoh &amp; latihan</h4><p>Menyederhanakan antarmuka Operator memangkas waktu pelatihan operator baru dari 5 hari menjadi 4 jam (-90%) dan menghilangkan error ubah program hingga 0%. Latihan: bila 1 shift menghemat 2 menit pencarian file per part untuk 30 part/shift, berapa jam dihemat dalam sebulan (22 hari)? (kunci: 22 jam).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemrograman CMM otomatis penuh/integrasi robot (di luar cakupan seri ini).</p>
  <h4>Keterkaitan</h4><p>Membuat CMM mudah dioperasikan tim produksi. Sumber: ZEISS (2010).</p>
  </details>
  <details>
  <summary><h3>B. Penamaan File, Arsip Digital, dan Ketelusuran</h3></summary>
  <p><strong>Catatan:</strong> Menyusun standar penamaan laporan hasil ukur agar mudah dicari saat audit pelanggan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjamin setiap file laporan tertaut ke nomor lot, serial number, dan revisi gambar.</p>
  <h4>Poin bahasan</h4><p>Standar format: [PartNo]_[Rev]_[LotNo]_[Tanggal]_[Status].pdf.</p>
  <h4>Definisi &amp; notasi</h4><p>Kepatuhan arsip (%) = (laporan sesuai format / total laporan) x 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Terapkan aturan penamaan otomatis di software CMM. (2) Cadangkan folder hasil ukur ke server jaringan setiap malam. (3) Simpan arsip minimal sesuai masa retensi pelanggan (mis. 5-10 tahun).</p>
  <h4>Contoh &amp; latihan</h4><p>Penamaan seragam memangkas waktu pencarian laporan audit ISO 9001 dari 20 menit per lot menjadi &lt; 30 detik (-97,5%). Latihan: bila 19 dari 20 file laporan minggu ini sudah sesuai format baku, berapa persen kepatuhan arsip? (kunci: 95%).</p>
  <h4>Batas Cakupan</h4><p>Pengelolaan infrastruktur backup server IT di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Wajib bagi pemasok otomotif, medis, dan migas. Sumber: ISO 10360-2:2009.</p>
  </details>
  <details>
  <summary><h3>C. Mengekspor Data CSV ke Grafik Tren SPC</h3></summary>
  <p><strong>Catatan:</strong> Mengubah tumpukan PDF mati menjadi data numerik hidup untuk pencegahan cacat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengekspor kolom deviasi aktual ke spreadsheet atau software SPC.</p>
  <h4>Poin bahasan</h4><p>Melihat tren pergeseran 5 titik beruntun jauh lebih berguna daripada sekadar membaca status Lulus/Gagal.</p>
  <h4>Definisi &amp; notasi</h4><p>Peringatan awal: bila 3 titik beruntun bergerak searah mendekati batas &gt;= 75% toleransi.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Aktifkan ekspor otomatis CSV di akhir setiap pengukuran. (2) Tarik kolom ukuran kritis ke grafik tren. (3) Beri tahu operator CNC sebelum ukuran keluar batas.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan memantau grafik tren CSV dari CMM, pergeseran keausan pahat terdeteksi pada +0,011 mm (batas +0,015 mm) sehingga pahat diganti lebih awal dan scrap lot 100 unit (Rp 15 jt) dicegah. Latihan: jika batas atas +0,020 mm dan ambang peringatan 75%, pada nilai berapa operator wajib mengganti pahat? (kunci: +0,015 mm).</p>
  <h4>Batas Cakupan</h4><p>Rumus lengkap Cpk dan peta kendali dibahas di rumpun Pengendalian Mutu.</p>
  <h4>Keterkaitan</h4><p>Menjadikan CMM alat pencegahan, bukan sekadar penyortir. Sumber: ISO 10360-2:2009.</p>
  </details>
  <details>
  <summary><h3>D. Integrasi Kode QR/Barcode untuk Pilihan Program</h3></summary>
  <p><strong>Catatan:</strong> Menghapus kesalahan operator memilih revisi program CMM yang salah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan pemindai barcode pada surat perintah kerja (WO) langsung ke ID program CMM.</p>
  <h4>Poin bahasan</h4><p>Salah memilih program Revisi A saat benda adalah Revisi B memicu salah ukur massal.</p>
  <h4>Definisi &amp; notasi</h4><p>Tingkat salah pilih program turun dari ~2% menjadi &lt; 0,1%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Cetak barcode nomor part + revisi pada lembar WO. (2) Konfigurasi pemindai USB ke menu panggil program CMM. (3) Kunci verifikasi kecocokan revisi sebelum tombol Start aktif.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sebelumnya terjadi 4 kesalahan pilih program per 200 lot (masing-masing membuang 30 menit ulang ukur = 2 jam), barcode memangkasnya menjadi 0 kejadian. Latihan: bila biaya mesin CMM Rp 300 rb/jam, berapa penghematan langsung per 1.000 lot? (kunci: 10 jam x Rp 300 rb = Rp 3 jt).</p>
  <h4>Batas Cakupan</h4><p>Integrasi API ERP langsung berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Langkah cepat pencegahan kesalahan manusia (poka-yoke). Sumber: ZEISS (2010).</p>
  </details>
  <details>
  <summary><h3>E. Membangun Budaya Kerja Tim QC dan Produksi</h3></summary>
  <p><strong>Catatan:</strong> Mengubah citra ruang CMM dari 'polisi pencari salah' menjadi mitra pendukung mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyampaikan angka koreksi offset X/Y/Z yang langsung bisa dipakai operator bubut/frais.</p>
  <h4>Poin bahasan</h4><p>Laporan yang menyebutkan 'geser sumbu X -0,05 mm' jauh lebih bernilai daripada sekadar stempel Merah GAGAL.</p>
  <h4>Definisi &amp; notasi</h4><p>Waktu umpan balik (TAT) target: &lt;= 15 menit untuk sampel setup CNC.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Sediakan layar tampilan ringkas deviasi sumbu utama. (2) Prioritaskan sampel setup mesin yang sedang berhenti menunggu persetujuan. (3) Lakukan review mingguan fitur paling sering meleset.</p>
  <h4>Contoh &amp; latihan</h4><p>Memangkas waktu tunggu hasil FAI dari 45 menit menjadi 15 menit per setup pada 4 mesin CNC (2 setup/hari) memulihkan 4 jam kapasitas produksi mesin CNC setiap hari. Latihan: bila tarif mesin CNC Rp 250 rb/jam, berapa nilai kapasitas tambahan per hari? (kunci: Rp 1 jt/hari).</p>
  <h4>Batas Cakupan</h4><p>Manajemen sumber daya manusia dibahas pada rumpun Manajemen Operasi.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 11 dengan nilai bisnis operasional nyata. Sumber: ISO 10360-2:2009.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Uji Penerimaan dan Reverifikasi ISO 10360-2:2009</h2></summary>
<p><em>Catatan:</em> Memahami standar resmi dunia untuk membuktikan kinerja CMM saat pembelian dan kalibrasi tahunan.</p>
  <details>
  <summary><h3>A. Apa Itu Uji Penerimaan vs Reverifikasi Berkala</h3></summary>
  <p><strong>Catatan:</strong> Membedakan pengujian awal dari pabrik (acceptance) dengan cek tahunan pengguna (reverification).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun jadwal kalibrasi tahunan yang sah untuk audit mutu.</p>
  <h4>Poin bahasan</h4><p>Acceptance dilakukan saat mesin baru tiba; reverification dilakukan berkala (umumnya 12 bulan sekali) untuk memastikan akurasi tetap terjaga.</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter utama ISO 10360-2:2009: E0,MPE, E150,MPE, dan R0,MPL.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Siapkan lingkungan suhu sesuai spesifikasi pabrikan. (2) Panggil teknisi terakreditasi ISO/IEC 17025 dengan artefak tertelusur. (3) Simpan sertifikat hasil uji E0, E150, dan R0.</p>
  <h4>Contoh &amp; latihan</h4><p>Hasil uji reverifikasi tahunan pada CMM ber-MPE 2,0 + L/350 um mencatat E0 maksimum 1,9 um pada L = 400 mm (batas 3,14 um) sehingga lulus penuh (60,5% batas terpakai). Latihan: hitung batas E0,MPE pada panjang L = 700 mm untuk mesin yang sama (kunci: 2,0 + 2,0 = 4,0 um).</p>
  <h4>Batas Cakupan</h4><p>Pengujian kamera optik diatur bagian terpisah (ISO 10360-7).</p>
  <h4>Keterkaitan</h4><p>Inti keabsahan teknis seluruh data CMM. Sumber: ISO 10360-2:2009 Klausul 6; ZEISS (2010).</p>
  </details>
  <details>
  <summary><h3>B. Lima Panjang Artefak di Tujuh Orientasi (105 Pengukuran)</h3></summary>
  <p><strong>Catatan:</strong> Memahami pola pengujian resmi ISO 10360-2 menggunakan gauge block atau step gauge.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung total pembacaan yang wajib lulus pada uji E0.</p>
  <h4>Poin bahasan</h4><p>Lima panjang kalibrasi (terpanjang &gt;= 66% diagonal ruang ukur) diukur masing-masing 3 kali di 7 orientasi (4 diagonal ruang + 3 sumbu X/Y/Z).</p>
  <h4>Definisi &amp; notasi</h4><p>Total bacaan = 5 panjang x 3 ulangan x 7 orientasi = 105 pengukuran.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Pilih 5 panjang uji terkalibrasi (maks &gt;= 66% diagonal). (2) Posisikan pada 7 arah ruang ukur. (3) Plot seluruh 105 selisih terhadap kurva batas +/- E0,MPE.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika CMM memiliki diagonal ruang ukur 1.200 mm, panjang artefak terpanjang wajib &gt;= 0,66 x 1.200 = 792 mm (mis. step gauge 800 mm). Latihan: bila diagonal ruang ukur 1.500 mm, berapa panjang minimum artefak terpanjang? (kunci: 990 mm).</p>
  <h4>Batas Cakupan</h4><p>Prosedur penyesuaian matematis artefak CTE rendah mengacu pada Lampiran D standar.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan mengapa kalibrasi resmi CMM memakan waktu 1 hari penuh. Sumber: ISO 10360-2:2009 Klausul 6.2.</p>
  </details>
  <details>
  <summary><h3>C. Memahami Parameter E150 dan Repeatability R0</h3></summary>
  <p><strong>Catatan:</strong> Mengenali uji tambahan dengan offset stylus 150 mm serta rentang pengulangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa E150 penting untuk mendeteksi kesalahan sudut rotasi (roll/pitch/yaw) ram.</p>
  <h4>Poin bahasan</h4><p>Offset 150 mm memperbesar efek kemiringan kecil ram sehingga pengujian jauh lebih ketat.</p>
  <h4>Definisi &amp; notasi</h4><p>R0 = rentang maksimum 3 pengulangan pada setiap panjang dan posisi (harus &lt;= R0,MPL).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Jalankan uji E0 tanpa offset stylus tambahan. (2) Tambahkan ekstensi horizontal 150 mm untuk uji E150. (3) Hitung selisih bacaan max-min dari tiap 3 pengulangan sebagai nilai R0.</p>
  <h4>Contoh &amp; latihan</h4><p>Tiga pengulangan panjang 200 mm menghasilkan error +1,2; +1,6; dan +1,0 um sehingga R0 = 1,6 - 1,0 = 0,6 um (lulus jika batas R0,MPL = 2,0 um, margin 1,4 um). Latihan: hitung nilai R0 bila 3 bacaan menunjukkan -0,8; +0,5; dan -0,2 um (kunci: 1,3 um).</p>
  <h4>Batas Cakupan</h4><p>Nilai E150 tidak selalu diwajibkan bila CMM hanya memakai stylus lurus pendek.</p>
  <h4>Keterkaitan</h4><p>Fitur pembeda utama edisi ISO 10360-2:2009. Sumber: ISO 10360-2:2009 Klausul 5.4; ZEISS (2010).</p>
  </details>
  <details>
  <summary><h3>D. Interim Check (Pengecekan Mingguan/Bulanan Internal)</h3></summary>
  <p><strong>Catatan:</strong> Menjalankan tes cepat mandiri menggunakan bola atau artefak panjang sederhana di antara kalibrasi tahunan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendeteksi pergeseran mesin lebih awal tanpa menunggu jadwal kalibrasi 12 bulan.</p>
  <h4>Poin bahasan</h4><p>Interim check jauh lebih murah dan cepat (15 menit) untuk menjaga kepercayaan terhadap data.</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria lulus: nilai error tetap di dalam batas peringatan (~75-80% MPE).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Simpan 1 artefak panjang/ring gauge internal khusus di dalam ruang CMM. (2) Ukur setiap Senin pagi pada posisi tetap. (3) Catat pada grafik kontrol mingguan.</p>
  <h4>Contoh &amp; latihan</h4><p>Interim check rutin bulanan mengungkap lonjakan error 4,2 um di bulan ke-7 (batas 3,5 um) sehingga mesin segera diservis sebelum meloloskan 1 bulan produksi cacat. Latihan: jika batas peringatan 80% dari MPE 3,0 um, pada nilai berapa investigasi internal wajib dimulai? (kunci: 2,4 um).</p>
  <h4>Batas Cakupan</h4><p>Interim check tidak menggantikan sertifikat kalibrasi eksternal resmi.</p>
  <h4>Keterkaitan</h4><p>Menjaga ketelusuran sepanjang tahun kalender. Sumber: ISO 10360-2:2009 Lampiran A.</p>
  </details>
  <details>
  <summary><h3>E. Membaca Sertifikat Kalibrasi CMM dan Aturan Penolakan</h3></summary>
  <p><strong>Catatan:</strong> Memahami aturan data rejection serta tindak lanjut bila 1 dari 105 titik melewati garis MPE.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai status lulus bersyarat vs penyesuaian ulang (adjustment) pada laporan kalibrasi.</p>
  <h4>Poin bahasan</h4><p>ISO 10360-2 mengizinkan pengulangan terbatas bila terbukti ada gangguan lingkungan atau kesalahan sementara.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas terima = seluruh 105 titik di dalam amplop +/- E0,MPE.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Periksa apakah kondisi sebelum penyesuaian (as-found) lulus atau gagal. (2) Bila gagal, lakukan evaluasi dampak terhadap produk yang sudah diukur sejak kalibrasi lalu. (3) Verifikasi ulang status as-left lulus 100%.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika 104 titik lulus dan 1 titik melebihi batas 0,3 um karena getaran sesaat, ulangi 3 kali pengukuran titik tersebut sesuai aturan ISO; bila tetap gagal, lakukan kalibrasi error map ulang. Latihan: bila 105 dari 105 titik berada di dalam +/-3,0 um, berapa persen tingkat kepatuhan as-left? (kunci: 100%).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur akreditasi laboratorium pihak ketiga.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 12 dengan kepastian legal mutu. Sumber: ISO 10360-2:2009 Klausul 6.5.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Perawatan Harian dan Keselamatan Operasional CMM</h2></summary>
<p><em>Catatan:</em> Menjaga umur panjang air bearing, skala optik, dan mencegah kecelakaan benturan probe.</p>
  <details>
  <summary><h3>A. Kualitas Udara Bertekanan untuk Air Bearing</h3></summary>
  <p><strong>Catatan:</strong> Memastikan udara bebas oli, air, dan debu agar bantalan udara tidak tergores.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa tekanan suplai, pengering udara (air dryer), dan filter mikro tiap pagi.</p>
  <h4>Poin bahasan</h4><p>Bantalan udara melayang hanya setebal beberapa mikrometer; uap oli dan air akan menyumbat pori bearing dan merusak meja granit.</p>
  <h4>Definisi &amp; notasi</h4><p>Tekanan tipikal: 4,5-6,0 bar; filter udara &lt;= 0,1-1,0 um.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Cek jarum pengukur tekanan udara sebelum menyalakan servo CMM. (2) Kuras kondensat filter secara berkala. (3) Ganti elemen filter tiap 6-12 bulan sesuai jam operasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Penambahan air dryer + filter koalesen senilai Rp 8 jt mencegah kerusakan 2 unit air bearing senilai Rp 35 jt (rasio manfaat-biaya 4,4x). Latihan: bila tekanan turun ke 3,2 bar di bawah batas minimal 4,5 bar, berapa bar defisit tekanan yang harus dipulihkan? (kunci: 1,3 bar).</p>
  <h4>Batas Cakupan</h4><p>Perawatan kompresor sentral dibahas di rumpun Manajemen Perawatan.</p>
  <h4>Keterkaitan</h4><p>Penyebab kerusakan hardware CMM paling mahal namun mudah dicegah. Sumber: ZEISS (2010).</p>
  </details>
  <details>
  <summary><h3>B. Pembersihan Meja Granit dan Guideway</h3></summary>
  <p><strong>Catatan:</strong> Menghapus debu dan minyak tanpa menggores permukaan presisi granit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih cairan pembersih khusus granit dan menghindari bahan kimia abrasif.</p>
  <h4>Poin bahasan</h4><p>Kotoran mikroskopis di jalur luncur memicu lompatan bacaan dan mengauskan air bearing.</p>
  <h4>Definisi &amp; notasi</h4><p>Waktu bersih harian: 3-5 menit di akhir shift.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tiup debu lepas memakai kuas halus (jangan udara bertekanan tinggi ke arah skala optik). (2) Lap meja granit dengan cairan pembersih netral atau alkohol encer. (3) Jangan pernah menaruh minuman atau alat logam berat sembarangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Investasi 5 menit pembersihan per hari (total ~1,8 jam/bulan) mencegah goresan pelapisan ulang granit senilai puluhan juta rupiah. Latihan: jika ada 22 hari kerja/bulan, berapa total menit pembersihan harian per tahun? (kunci: 5 x 22 x 12 = 1.320 menit = 22 jam).</p>
  <h4>Batas Cakupan</h4><p>Pengukuran kerataan ulang meja granit menggunakan level elektronik dikerjakan vendor.</p>
  <h4>Keterkaitan</h4><p>Kebiasaan dasar operator CMM disiplin. Sumber: ISO 10360-2:2009.</p>
  </details>
  <details>
  <summary><h3>C. Menghindari Tabrakan Kecepatan Tinggi (Safe Start)</h3></summary>
  <p><strong>Catatan:</strong> Menjalankan protokol wajib kecepatan rendah 20% setiap kali menguji program baru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengecek posisi lubang, klem, dan jari operator sebelum menekan tombol Auto.</p>
  <h4>Poin bahasan</h4><p>Tabrakan pada kecepatan penuh dapat merusak sensor probe head seharga puluhan hingga ratusan juta rupiah.</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan aman: dry run 20% speed -> cek jarak bebas -> naik ke 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Letakkan benda dan pastikan fixture terkunci mantap. (2) Turunkan speed override ke 15-25% untuk siklus pertama. (3) Pegang tombol Emergency Stop (E-Stop) siap tekan bila lintasan tampak miring.</p>
  <h4>Contoh &amp; latihan</h4><p>Satu kali tabrakan probe scanning dapat menelan biaya perbaikan Rp 60 jt dan downtime 10 hari; uji coba lambat hanya menambah 2 menit sekali saja di awal batch. Latihan: jika 1 program dipakai mengukur 100 part, berapa persen tambahan waktu total akibat 2 menit dry run di awal (asumsi siklus normal 10 menit/part)? (kunci: 2 / 1.000 = 0,2%).</p>
  <h4>Batas Cakupan</h4><p>Pelatihan K3 umum pabrik berada di rumpun K3.</p>
  <h4>Keterkaitan</h4><p>Proteksi finansial utama ruang metrologi. Sumber: ZEISS (2010).</p>
  </details>
  <details>
  <summary><h3>D. Manajemen Daya Listrik dan UPS</h3></summary>
  <p><strong>Catatan:</strong> Melindungi komputer kontrol, kartu servo, dan data hasil ukur dari mati listrik mendadak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyediakan waktu backup UPS cukup untuk menghentikan probe dan menyimpan data dengan aman.</p>
  <h4>Poin bahasan</h4><p>Listrik mati mendadak saat sumbu Z turun dapat menjatuhkan probe ke atas benda kerja.</p>
  <h4>Definisi &amp; notasi</h4><p>Kapasitas backup UPS minimum: 15-30 menit.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Sambungkan pengontrol dan PC CMM ke UPS online stabil. (2) Lakukan uji baterai UPS tiap 6 bulan. (3) Prosedur mati darurat: parkir sumbu ke atas (home) sebelum mematikan daya utama.</p>
  <h4>Contoh &amp; latihan</h4><p>UPS online Rp 12 jt melindungi unit CMM senilai Rp 1,5 M dari lonjakan tegangan dan kehilangan data batch 20 unit (potensi rugi Rp 10 jt ulang ukur). Latihan: jika beban CMM total 1.200 W dan efisiensi UPS 0,8, berapa minimum kapasitas daya semu UPS dalam VA (margin 25%)? (kunci: 1.200 / 0,8 x 1,25 = 1.875 VA, pilih 2.000-3.000 VA).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan instalasi listrik gedung berada di bidang 04 KELISTRIKAN.</p>
  <h4>Keterkaitan</h4><p>Menjaga keandalan operasional lab CMM. Sumber: ISO 10360-2:2009.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Mingguan Operator CMM</h3></summary>
  <p><strong>Catatan:</strong> Merangkum 5 titik pengecekan rutin agar kondisi mesin selalu prima.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memantau tekanan udara, kebersihan meja, suhu ruang, nilai S kalibrasi, dan status E-Stop.</p>
  <h4>Poin bahasan</h4><p>Pencatatan rutin menyediakan riwayat pemeliharaan bagi teknisi saat terjadi gangguan.</p>
  <h4>Definisi &amp; notasi</h4><p>Kepatuhan checklist = (minggu lengkap / total minggu) x 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Isi formulir 5 poin setiap Senin pagi sebelum mulai ukur. (2) Laporkan segera bila suhu keluar 20 +/-2 derajat C atau S &gt; 1,5 um. (3) Arsipkan bersama sertifikat kalibrasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam 1 tahun (52 minggu), laboratorium yang mengisi 50 checklist (kepatuhan 96,2%) berhasil memangkas downtime tak terduga CMM hingga 60%. Latihan: bila dari 12 minggu kuartal ini 11 checklist lengkap, berapa persen kepatuhan tim? (kunci: 91,7%).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 13.</p>
  <h4>Keterkaitan</h4><p>Panduan perawatan preventif ringkas. Sumber: ISO 10360-2:2009.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Kesalahan Umum Operator dan Programmer CMM</h2></summary>
<p><em>Catatan:</em> Mengenali 5 kekeliruan teknis yang sering melahirkan laporan palsu di ruang ukur.</p>
  <details>
  <summary><h3>A. Memakai Jumlah Titik Minimum Tanpa Deteksi Bentuk</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kembali bahaya mengukur lingkaran dengan 3 titik dan bidang dengan 3 titik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan secara praktis perbedaan hasil 3 titik vs 12 titik pada benda oval.</p>
  <h4>Poin bahasan</h4><p>Kesalahan ini sangat berbahaya karena laporan selalu menampilkan 0,000 mm sempurna.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio titik minimum sehat: &gt;= 3x minimum matematis.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Audit program CMM lama untuk mencari fitur dengan 3 titik. (2) Naikkan menjadi minimal 8-12 titik tersebar merata. (3) Verifikasi ulang 1 sampel referensi.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebanyak 15 dari 50 fitur pada program lama (30%) ternyata hanya memakai 3 titik; menaikkan ke 9 titik berhasil mengungkap 2 lubang oval yang melampaui toleransi 10 um. Latihan: bila waktu tambah per titik adalah 2 detik, berapa detik tambahan siklus untuk menaikkan 15 fitur dari 3 menjadi 9 titik (+90 titik)? (kunci: 180 detik = 3 menit).</p>
  <h4>Batas Cakupan</h4><p>Kajian algoritma Gaussian dibahas di Bab 6.</p>
  <h4>Keterkaitan</h4><p>Kesalahan paling umum pemrogram baru. Sumber: ZEISS (2010).</p>
  </details>
  <details>
  <summary><h3>B. Salah Urutan Datum pada FCF di Software</h3></summary>
  <p><strong>Catatan:</strong> Menukar posisi Datum B dan C sehingga nilai posisi meleset.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi urutan kotak datum software selalu sama persis dengan cetak biru.</p>
  <h4>Poin bahasan</h4><p>Urutan [A | B | C] menghasilkan sumbu koordinat berbeda dari [A | C | B].</p>
  <h4>Definisi &amp; notasi</h4><p>Cek silang: 100% urutan datum di laporan = urutan di gambar.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Bandingkan laporan CMM berdampingan dengan gambar balon (Buku 27). (2) Tandai setiap perbedaan huruf atau urutan datum. (3) Perbaiki dan jalankan ulang program.</p>
  <h4>Contoh &amp; latihan</h4><p>Satu kesalahan menukar Datum B dan C menggeser hasil posisi 4 lubang dari 0,08 mm (lulus) menjadi 0,34 mm (gagal palsu) pada toleransi 0,20 mm. Latihan: jika dari 20 FCF pada 1 program terdapat 2 FCF salah urutan datum, berapa persen tingkat akurasi konfigurasi program? (kunci: 90%).</p>
  <h4>Batas Cakupan</h4><p>Penjelasan teoritis DRF dibahas pada Buku 27.</p>
  <h4>Keterkaitan</h4><p>Mencegah reject palsu akibat salah setting software. Sumber: ISO 1101:2017.</p>
  </details>
  <details>
  <summary><h3>C. Mengukur Benda Kerja Masih Panas atau Kotor</h3></summary>
  <p><strong>Catatan:</strong> Menghindari pengukuran langsung benda yang baru keluar dari mesin CNC tanpa pendinginan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan waktu rendam suhu (soak time) yang realistis sebelum pengukuran dimulai.</p>
  <h4>Poin bahasan</h4><p>Benda aluminium yang baru keluar dari mesin basah pendingin masih memiliki beda suhu 5-10 derajat C.</p>
  <h4>Definisi &amp; notasi</h4><p>Soak time praktis: minimal 30-60 menit di meja granit untuk benda sedang.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Bersihkan sisa coolant dan serpihan tatal logam. (2) Letakkan benda di ruang CMM selama soak time. (3) Cek suhu permukaan dengan termometer IR/kontak sebelum start.</p>
  <h4>Contoh &amp; latihan</h4><p>Cincin baja diameter 200 mm yang diukur masih hangat (+6 derajat C) terbaca lebih besar 200 x 11,5e-6 x 6 = 0,0138 mm (13,8 um, hampir separuh toleransi IT7!). Latihan: bila diameter 300 mm dan beda suhu +4 derajat C (alpha baja 11,5e-6), berapa mikrometer kesalahan ukur termal? (kunci: 13,8 um).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain ruangan air shower industri.</p>
  <h4>Keterkaitan</h4><p>Disiplin dasar sebelum menekan tombol Start. Sumber: ISO 10360-2:2009 Klausul 5.1.</p>
  </details>
  <details>
  <summary><h3>D. Lupa Mengaktifkan Modifier (M) atau Salah Menaruh (M)</h3></summary>
  <p><strong>Catatan:</strong> Menyebabkan bonus tolerance terlewat atau justru ditambahkan secara ilegal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa kesesuaian status MMC/RFS antara gambar dan dialog software.</p>
  <h4>Poin bahasan</h4><p>Menambahkan (M) secara ilegal pada fitur RFS berisiko meloloskan barang gagal fungsi ke pelanggan.</p>
  <h4>Definisi &amp; notasi</h4><p>Audit modifier: (FCF cocok / total FCF) x 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Cek kolom modifier di seluruh baris laporan posisi. (2) Pastikan nilai bonus hanya muncul saat ada simbol (M) atau (L) pada gambar. (3) Lakukan hitung manual sampel uji.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengaudit 100 laporan bulanan menemukan 1 fitur salah aktif (M) pada lubang RFS sehingga 3 unit cacat hampir terkirim ke pelanggan. Latihan: bila dari 40 fitur FCF terdapat 38 konfigurasi modifier benar, berapa persen akurasi audit? (kunci: 95%).</p>
  <h4>Batas Cakupan</h4><p>Rumus lengkap bonus MMC berada di Buku 27 Bab 7.</p>
  <h4>Keterkaitan</h4><p>Menjaga integritas keputusan mutu. Sumber: ASME Y14.5-2018.</p>
  </details>
  <details>
  <summary><h3>E. Tidak Memeriksa Hasil Visual Arah Deviasi</h3></summary>
  <p><strong>Catatan:</strong> Mengandalkan angka tanpa membaca tanda (+/-) dan arah sumbu koordinat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah operator CNC menggeser offset ke arah yang salah (memperparah cacat 2x lipat).</p>
  <h4>Poin bahasan</h4><p>Jika laporan menyebut dX = +0,10 mm dan operator keliru menggeser +0,10 mm lagi, deviasi berubah jadi +0,20 mm.</p>
  <h4>Definisi &amp; notasi</h4><p>Koreksi offset tepat = -1 x deviasi rata-rata.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Pastikan arah sumbu +X, +Y, +Z pada gambar sama dengan PCS CMM. (2) Sajikan tanda panah koreksi sederhana bagi operator mesin. (3) Ukur ulang 1 buah setelah penyesuaian.</p>
  <h4>Contoh &amp; latihan</h4><p>Menggeser arah offset terbalik membuat lubang dari dX = +0,08 mm melompat ke +0,16 mm (toleransi 0,10 mm gagal total 2x lebih jauh). Latihan: jika nilai rata-rata adalah dX = -0,06 mm dan dY = +0,04 mm, berapa nilai koreksi offset CNC yang benar? (kunci: dX +0,06 mm dan dY -0,04 mm).</p>
  <h4>Batas Cakupan</h4><p>Parameter G54/G55 CNC dibahas di rumpun Teknologi Pemesinan.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 14 dengan umpan balik proses akurat. Sumber: ISO 10360-2:2009.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Perbandingan CMM vs Alat Ukur 3D Lainnya</h2></summary>
<p><em>Catatan:</em> Memilih teknologi verifikasi paling rasional berdasarkan akurasi, kecepatan, dan harga.</p>
  <details>
  <summary><h3>A. CMM Bridge vs Portable Articulating Arm</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan akurasi mikrometer mesin tetap terhadap fleksibilitas lengan portabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan kapan portable arm cukup ekonomis dan kapan bridge CMM wajib dipakai.</p>
  <h4>Poin bahasan</h4><p>Bridge CMM menang jauh dalam akurasi (1-3 um) dan otomatisasi; portable arm menang dalam mobilitas lapangan (25-50 um).</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio akurasi tipikal: bridge 10x lebih akurat dari portable arm.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Periksa berat dan portabilitas benda kerja. (2) Cek toleransi terketat gambar terhadap aturan 1:5 hingga 1:10. (3) Pilih alat paling murah yang memenuhi rasio tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk benda besar 2 ton bertoleransi +/-0,5 mm, portable arm (30 um = 3% pita) memangkas biaya sewa truk/crane Rp 10 jt per inspeksi; untuk blok mesin bertoleransi 0,02 mm, bridge CMM wajib dipakai. Latihan: bila toleransi total 0,05 mm (50 um), layak atau tidakkah memakai portable arm 30 um? (kunci: tidak layak, rasio 60%).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perbandingan merek dagang tertentu.</p>
  <h4>Keterkaitan</h4><p>Panduan belanja modal peralatan QC. Sumber: ISO 10360-2:2009.</p>
  </details>
  <details>
  <summary><h3>B. CMM Sentuh vs Structured Light 3D Scanner</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan akurasi titik lokal terhadap kecepatan menangkap jutaan titik permukaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengombinasikan kedua alat untuk komponen plastik, casting, dan turbin.</p>
  <h4>Poin bahasan</h4><p>Scanner optik menangkap bentuk bebas seluruh bodi dalam hitungan detik namun lebih lemah di dalam lubang dalam yang gelap.</p>
  <h4>Definisi &amp; notasi</h4><p>Scanner: 1-5 juta titik/scan (akurasi 20-50 um). CMM: titik terpilih (akurasi 1-3 um).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Gunakan scanner optik untuk evaluasi profil luar cepat. (2) Gunakan CMM sentuh untuk diameter bantalan dan datum presisi. (3) Gabungkan keduanya bila butuh kecepatan dan presisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Inspeksi rumah gearbox aluminium memakai scanner untuk profil luar (3 menit) dan CMM untuk 4 lubang bantalan (5 menit) selesai dalam 8 menit dibanding 28 menit jika seluruhnya CMM (-71,4%). Latihan: jika produksi 20 unit/hari, berapa jam kerja dihemat per hari? (kunci: 6,67 jam/hari).</p>
  <h4>Batas Cakupan</h4><p>Detail kamera stereo 3D tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Strategi inspeksi hibrida pabrik modern. Sumber: ISO 10360-2:2009.</p>
  </details>
  <details>
  <summary><h3>C. CMM Sentuh vs Laser Tracker Jarak Jauh</h3></summary>
  <p><strong>Catatan:</strong> Memilih alat untuk benda raksasa di atas 5-10 meter seperti rangka kapal atau turbin angin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung jangkauan dan akurasi volumetrik laser tracker.</p>
  <h4>Poin bahasan</h4><p>Laser tracker mengukur sudut dan jarak ke bola reflektor (SMR) hingga radius 40-80 meter.</p>
  <h4>Definisi &amp; notasi</h4><p>Akurasi laser tracker tipikal: 15 um + 6 um/meter.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tentukan jarak maksimum antar-fitur. (2) Hitung estimasi error laser tracker pada jarak tersebut. (3) Pastikan cukup untuk toleransi perakitan rangka besar.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada bentang struktur 5 meter, laser tracker (15 + 6x5 = 45 um) sangat memadai bagi toleransi perakitan +/-1,0 mm (total 2.000 um; rasio 2,25%). Latihan: hitung estimasi error laser tracker pada jarak 10 meter dengan rumus 15 + 6L um (kunci: 75 um).</p>
  <h4>Batas Cakupan</h4><p>Aplikasi survei geodetik berada di luar cakupan teknik mesin.</p>
  <h4>Keterkaitan</h4><p>Melengkapi peta metrologi skala besar. Sumber: ISO 10360-2:2009.</p>
  </details>
  <details>
  <summary><h3>D. CMM Sentuh vs X-Ray Computed Tomography (CT)</h3></summary>
  <p><strong>Catatan:</strong> Melihat fitur tersembunyi internal tanpa memotong/merusak benda kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengetahui kapan biaya tinggi CT scan sepadan untuk komponen cetak 3D atau injeksi kritis.</p>
  <h4>Poin bahasan</h4><p>CT scan mampu mengukur rongga dalam, ketebalan dinding internal, dan porositas sekaligus.</p>
  <h4>Definisi &amp; notasi</h4><p>Biaya layanan CT scan umumnya 5-10x lebih mahal per jam dibanding CMM.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Pastikan tidak ada cara mengakses fitur menggunakan stylus CMM. (2) Batasi penggunaan CT untuk validasi FAI atau audit acak. (3) Gunakan CMM untuk monitoring produksi harian.</p>
  <h4>Contoh &amp; latihan</h4><p>Memeriksa 50 buah komponen injeksi medis menggunakan CT hanya pada 5 sampel FAI (hemat Rp 45 jt) sementara 45 sampel rutin dicek fitur luarnya dengan CMM. Latihan: jika biaya CT Rp 2 jt/unit dan CMM Rp 250 rb/unit, berapa selisih biaya untuk 10 sampel? (kunci: Rp 17,5 jt).</p>
  <h4>Batas Cakupan</h4><p>Fisika rekonstruksi tomografi berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Menghindari belanja inspeksi tak perlu pada industri presisi. Sumber: ISO 10360-2:2009.</p>
  </details>
  <details>
  <summary><h3>E. Matriks ROI Pembelian CMM vs Jasa Lab Eksternal</h3></summary>
  <p><strong>Catatan:</strong> Menghitung titik impas kapan pabrik wajib membeli CMM sendiri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan biaya tahunan jasa lab pihak ketiga terhadap penyusutan dan perawatan CMM internal.</p>
  <h4>Poin bahasan</h4><p>Selain biaya jasa, hitung juga waktu tunggu antrean pengiriman barang ke lab luar.</p>
  <h4>Definisi &amp; notasi</h4><p>Titik impas (tahun) = Investasi_CMM / (Biaya_lab_tahunan - Biaya_op_internal).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Rekap total tagihan jasa lab CMM selama 12 bulan terakhir. (2) Tambahkan estimasi kerugian tunggu mesin CNC. (3) Bandingkan dengan biaya investasi dan kalibrasi tahunan internal.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika biaya jasa lab + tunggu mesin = Rp 450 jt/tahun, biaya operasi internal (operator + listrik + kalibrasi) = Rp 150 jt/tahun (hemat bersih Rp 300 jt/th), maka CMM seharga Rp 1,2 M balik modal dalam 4,0 tahun. Latihan: jika penghematan bersih tahunan naik menjadi Rp 400 jt/th, hitung waktu balik modal baru (kunci: 3,0 tahun).</p>
  <h4>Batas Cakupan</h4><p>Aspek pajak depresiasi aset berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 15 dengan analisis bisnis investasi. Sumber: ISO 10360-2:2009.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Template Praktis Pengoperasian CMM</h2></summary>
<p><em>Catatan:</em> Menyediakan lima dokumen siap pakai bagi tim laboratorium metrologi.</p>
  <details>
  <summary><h3>A. Template 1: Rencana Setup dan Strategi Probing</h3></summary>
  <p><strong>Catatan:</strong> Mendokumentasikan posisi klem, pemilihan stylus, datum alignment, dan jumlah titik tiap fitur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuat catatan ulangan agar operator berbeda selalu memasang benda sama persis.</p>
  <h4>Poin bahasan</h4><p>Foto setup nyata memangkas waktu persiapan lot ulangan hingga 50%.</p>
  <h4>Definisi &amp; notasi</h4><p>Kelengkapan = (item terisi / total item) x 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Ambil foto orientasi benda dan letak pin fixture. (2) Catat panjang stylus dan sudut A/B aktif. (3) Tulis urutan datum A-B-C.</p>
  <h4>Contoh &amp; latihan</h4><p>Satu lembar setup plan berisi 10 kolom wajib diisi penuh dalam 10 menit dan memangkas salah pasang klem dari 2 kejadian/bulan menjadi 0. Latihan: bila 8 dari 10 kolom sudah terisi pada revisi awal, berapa persen kelengkapan dokumen? (kunci: 80%).</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan program digital CMM.</p>
  <h4>Keterkaitan</h4><p>Dasar standarisasi operasional lab QC. Sumber: ZEISS (2010).</p>
  </details>
  <details>
  <summary><h3>B. Template 2: Form Checklist Harian dan Interim Check</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan cek tekanan udara, kebersihan granit, suhu ruang, dan uji sphere harian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan mesin dinyatakan 'Hijau/Siap Pakai' sebelum menerima sampel produksi.</p>
  <h4>Poin bahasan</h4><p>Checklist 5 menit setiap pagi melindungi seluruh laporan QC satu hari kerja penuh.</p>
  <h4>Definisi &amp; notasi</h4><p>Skor kesiapan = (poin lulus / total poin) x 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Periksa suhu 20 +/-2 derajat C dan tekanan udara 4,5-6 bar. (2) Bersihkan sphere referensi dan cek hasil kualifikasi S &lt;= 1,5 um. (3) Tandatangani log harian.</p>
  <h4>Contoh &amp; latihan</h4><p>Pencatatan selama 20 hari kerja menunjukkan 19 hari lulus penuh (95%) dan 1 hari suhu ruang naik ke 23 derajat C sehingga inspeksi presisi tinggi ditunda 2 jam. Latihan: bila 18 dari 20 hari memenuhi batas suhu, berapa persen kestabilan lab bulan tersebut? (kunci: 90%).</p>
  <h4>Batas Cakupan</h4><p>Sertifikasi tahunan tetap memakai ISO 10360-2 eksternal.</p>
  <h4>Keterkaitan</h4><p>Kunci keandalan harian ruang CMM. Sumber: ISO 10360-2:2009 Lampiran A.</p>
  </details>
  <details>
  <summary><h3>C. Template 3: Ringkasan Laporan FAI Berwarna</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan hasil ukur kritis dalam 1 halaman ringkas lengkap dengan status Lulus/Gagal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyorot fitur yang mendekati batas (&gt;= 85% toleransi) sebagai peringatan dini.</p>
  <h4>Poin bahasan</h4><p>Manajemen produksi mudah membaca 1 halaman ringkas dibanding 20 halaman tabel angka mentah.</p>
  <h4>Definisi &amp; notasi</h4><p>Persen pemakaian toleransi = (|deviasi| / (T/2)) x 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tampilkan tabel metadata part, revisi, lot, dan suhu. (2) Urutkan fitur terburuk (% toleransi tertinggi) di bagian atas. (3) Beri tanda warna Hijau (&lt;80%), Kuning (80-100%), Merah (&gt;100%).</p>
  <h4>Contoh &amp; latihan</h4><p>Menyorot 3 fitur Kuning (90% toleransi terpakai) di halaman 1 membuat operator CNC langsung menyetel offset sebelum memproduksi 500 buah berikutnya. Latihan: jika toleransi +/-0,10 mm dan deviasi aktual +0,085 mm, berapa persen toleransi terpakai dan warnanya? (kunci: 85%, Kuning).</p>
  <h4>Batas Cakupan</h4><p>File data mentah CSV tetap disimpan untuk arsip penuh.</p>
  <h4>Keterkaitan</h4><p>Meningkatkan kecepatan komunikasi lintas departemen. Sumber: ISO 10360-2:2009.</p>
  </details>
  <details>
  <summary><h3>D. Template 4: Log Pemeliharaan Stylus dan Tabrakan</h3></summary>
  <p><strong>Catatan:</strong> Melacak riwayat pemakaian, perbaikan, dan insiden crash setiap modul probe.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung biaya kerusakan tahunan untuk mengevaluasi kebutuhan pelatihan operator.</p>
  <h4>Poin bahasan</h4><p>Mencatat insiden secara terbuka tanpa menyalahkan mendorong pelaporan cepat pasca-crash.</p>
  <h4>Definisi &amp; notasi</h4><p>Total biaya crash = jumlah insiden x biaya rata-rata stylus.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Catat ID stylus, tanggal pasang, dan tanggal insiden bila ada. (2) Catat penyebab akar (kecepatan berlebih, klem salah pasang). (3) Verifikasi tanggal re-qualify sebelum dipakai lagi.</p>
  <h4>Contoh &amp; latihan</h4><p>Menganalisis log selama 6 bulan menemukan 3 dari 4 insiden patah stylus terjadi saat uji coba program baru; mewajibkan dry run 20% memangkas insiden menjadi 0 di semester berikutnya (hemat Rp 15 jt). Latihan: bila harga 1 stylus Rp 3,5 jt dan terjadi 2 kerusakan per kuartal, berapa biaya kerusakan tahunan? (kunci: Rp 28 jt/tahun).</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan kartu kalibrasi aset utama.</p>
  <h4>Keterkaitan</h4><p>Menekan biaya operasional tersembunyi lab CMM. Sumber: ZEISS (2010).</p>
  </details>
  <details>
  <summary><h3>E. Template 5: Daftar Periksa Audit Program CMM (8 Poin)</h3></summary>
  <p><strong>Catatan:</strong> Memastikan setiap program baru lulus verifikasi sebelum dikunci menjadi mode operator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencakup standar ISO/ASME, DRF 3-2-1, jumlah titik, algoritma fitting, dan modifier (M).</p>
  <h4>Poin bahasan</h4><p>Audit 8 poin mencegah kesalahan sistematis merusak ratusan laporan inspeksi.</p>
  <h4>Definisi &amp; notasi</h4><p>Skor kesiapan rilis = (poin lulus / 8) x 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Cek kesesuaian urutan datum dan satuan mm. (2) Pastikan seluruh fitur utama punya minimal &gt;= 8-12 titik (bukan 3 titik). (3) Uji 5 pengulangan dengan range &lt;= 10% toleransi.</p>
  <h4>Contoh &amp; latihan</h4><p>Program yang lulus 8/8 (100%) langsung dikunci ke mode Operator; skor 6/8 (75%) wajib direvisi dahulu sebelum diizinkan memeriksa produksi. Latihan: bila 7 dari 8 poin sudah lulus, berapa persen skor dan berapa item sisa? (kunci: 87,5%, sisa 1 item).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 16.</p>
  <h4>Keterkaitan</h4><p>Menjaga mutu jangka panjang aset digital CMM. Sumber: ISO 10360-2:2009; ISO 1101:2017.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Persiapan Pembelian dan Instalasi CMM Baru</h2></summary>
<p><em>Catatan:</em> Panduan praktis bagi manajer teknik untuk menyusun spesifikasi, memilih ruang, dan serah terima.</p>
  <details>
  <summary><h3>A. Menentukan Volume Ukur dan Akurasi yang Dibutuhkan</h3></summary>
  <p><strong>Catatan:</strong> Mencegah pembelian mesin terlalu besar atau terlalu mahal melampaui kebutuhan nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung volume ukur dan MPE target dari 20 gambar produk paling kritis.</p>
  <h4>Poin bahasan</h4><p>Menambah volume ukur 2x lipat menaikkan harga mesin secara eksponensial tanpa selalu menambah nilai.</p>
  <h4>Definisi &amp; notasi</h4><p>Target MPE_E0 &lt;= toleransi_terketat / 5 (ideal /10).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Inventaris dimensi dan toleransi terketat 20 komponen utama. (2) Tambah ruang bebas probe 150-200 mm tiap sisi. (3) Tetapkan nilai MPE_E0 maksimum sebagai syarat tender.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika 90% komponen berukuran &lt;= 500 mm dan toleransi terketat 30 um, membeli CMM 700x1000x600 mm (MPE 2,0 + L/350 um) menghemat Rp 600 jt dibanding membeli mesin 1500x2000 mm yang jarang terpakai. Latihan: bila toleransi terketat adalah 20 um dan dipakai aturan 1:5, berapa batas maksimum MPE_E0 yang disyaratkan? (kunci: 4,0 um).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas proses lelang finansial perusahaan.</p>
  <h4>Keterkaitan</h4><p>Langkah awal investasi tepat sasaran. Sumber: ISO 10360-2:2009.</p>
  </details>
  <details>
  <summary><h3>B. Menilai Kemudahan Software dan Ekosistem Lokal</h3></summary>
  <p><strong>Catatan:</strong> Mengutamakan dukungan teknisi lokal, suku cadang, dan waktu respons kalibrasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan total biaya kepemilikan (TCO) selama 5-10 tahun, bukan sekadar harga awal.</p>
  <h4>Poin bahasan</h4><p>Software mudah dipelajari memangkas biaya pelatihan berulang saat terjadi pergantian staf QC.</p>
  <h4>Definisi &amp; notasi</h4><p>TCO 5 tahun = Harga_awal + (Kalibrasi + Servis + Listrik + Operator) x 5.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Minta demo uji ukur komponen asli Anda kepada 2-3 vendor. (2) Cek ketersediaan suku cadang stylus dan teknisi ISO/IEC 17025 di dalam negeri. (3) Hitung TCO 5 tahun.</p>
  <h4>Contoh &amp; latihan</h4><p>Mesin A (harga Rp 1,1 M, servis Rp 80 jt/th) memiliki TCO 5 tahun Rp 1,50 M; Mesin B (harga Rp 1,25 M, servis Rp 40 jt/th) memiliki TCO 5 tahun Rp 1,45 M (lebih hemat Rp 50 jt dalam 5 tahun). Latihan: hitung TCO 5 tahun jika harga awal Rp 1,0 M dan biaya tahunan Rp 120 jt/th (kunci: Rp 1,6 M).</p>
  <h4>Batas Cakupan</h4><p>Evaluasi legal kontrak pembelian berada di departemen pengadaan.</p>
  <h4>Keterkaitan</h4><p>Melindungi keberlanjutan operasi pasca-garansi. Sumber: ZEISS (2010).</p>
  </details>
  <details>
  <summary><h3>C. Persyaratan Ruang Lab: Suhu, Getaran, dan Lantai</h3></summary>
  <p><strong>Catatan:</strong> Menyiapkan prasyarat lokasi agar pabrikan mau mengesahkan sertifikat ISO 10360.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan kekuatan beban lantai beton, sumber daya UPS, dan jalur udara kering.</p>
  <h4>Poin bahasan</h4><p>Jika ruang tidak memenuhi syarat suhu, hasil uji serah terima ISO 10360 tidak berlaku.</p>
  <h4>Definisi &amp; notasi</h4><p>Beban lantai tipikal bridge CMM sedang: 1,5-3,5 ton di atas tapak kecil.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Cek kapasitas beban lantai dengan insinyur sipil. (2) Pasang AC presisi dengan kontrol kelembapan 40-60% RH. (3) Siapkan pipa udara kering bebas oli dan titik listrik UPS.</p>
  <h4>Contoh &amp; latihan</h4><p>Menyiapkan ruang terkendali suhu 20 +/-1 derajat C berbiaya Rp 150 jt memastikan sertifikasi MPE 1,8 + L/350 um tercapai 100% saat komisioning. Latihan: bila berat mesin 2.400 kg ditopang oleh 4 kaki dengan luas alas total 0,8 m^2, berapa tekanan rata-rata lantai dalam kg/m^2? (kunci: 3.000 kg/m^2).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan struktural pelat beton bertulang dibahas di Teknik Sipil.</p>
  <h4>Keterkaitan</h4><p>Mencegah keterlambatan instalasi akibat ruangan belum siap. Sumber: ISO 10360-2:2009 Klausul 5.1.</p>
  </details>
  <details>
  <summary><h3>D. Pelaksanaan Site Acceptance Test (SAT)</h3></summary>
  <p><strong>Catatan:</strong> Mengawal teknisi pabrikan saat menjalankan uji E0, E150, R0, dan probing error P.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menandatangani berita acara serah terima hanya setelah seluruh parameter lulus 100%.</p>
  <h4>Poin bahasan</h4><p>Uji SAT adalah kesempatan terbaik memastikan mesin bekerja sesuai brosur sebelum pembayaran lunas.</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat lulus SAT: 100% titik uji &lt;= MPE kontrak.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Minta jadwal uji ISO 10360-2 dan 10360-5 tertulis sebelum kedatangan teknisi. (2) Saksikan pengukuran 105 titik pada artefak terkalibrasi. (3) Arsipkan sertifikat resmi bertanda tangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada SAT sebuah bridge CMM, hasil uji menunjukkan E0 max = 2,1 um (batas 2,8 um) dan R0 max = 0,8 um (batas 1,5 um), sehingga lulus penuh dan pembayaran termin akhir 100% dicairkan. Latihan: bila R0 terukur 1,8 um sedangkan batas kontrak 1,5 um, berapa um kelebihan error yang wajib diperbaiki sebelum tanda tangan? (kunci: 0,3 um).</p>
  <h4>Batas Cakupan</h4><p>Klausul penalti keterlambatan kontrak dibahas oleh tim hukum.</p>
  <h4>Keterkaitan</h4><p>Menjamin nilai investasi diterima secara utuh. Sumber: ISO 10360-2:2009 Klausul 6.</p>
  </details>
  <details>
  <summary><h3>E. Rencana Pelatihan 90 Hari Pertama Tim QC</h3></summary>
  <p><strong>Catatan:</strong> Menyusun kurikulum bertahap agar staf baru mahir mengoperasikan CMM secara mandiri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membagi pelatihan menjadi bulan 1 (dasar &amp; keselamatan), bulan 2 (alignment &amp; GD&amp;T), dan bulan 3 (offline programming).</p>
  <h4>Poin bahasan</h4><p>Tanpa rencana pelatihan terstruktur, mesin canggih hanya akan dipakai 30% potensinya.</p>
  <h4>Definisi &amp; notasi</h4><p>Kemajuan pelatihan = (modul selesai / total modul) x 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Wajibkan 2 operator mengikuti kursus resmi pabrikan (1 minggu). (2) Tetapkan 10 komponen internal pertama sebagai proyek latihan terarah. (3) Evaluasi hasil ulangan terhadap sampel referensi.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam 90 hari, 2 operator menyelesaikan 12 modul kompetensi dan menghasilkan 10 program tervalidasi (produktivitas naik dari 0 ke 80% kapasitas shift). Latihan: bila target 15 program tervalidasi dalam kuartal pertama dan baru 12 selesai, berapa persen capaian target? (kunci: 80%).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sertifikasi profesi AUKOM lengkap.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 17 dengan kesiapan SDM. Sumber: ZEISS (2010).</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Sintesis Trilogi Metrologi: Buku 26, 27, dan 28</h2></summary>
<p><em>Catatan:</em> Menyatukan seluruh pengetahuan ukuran linear, GD&amp;T, dan pengukuran 3D CMM dalam satu alur kerja.</p>
  <details>
  <summary><h3>A. Alur Terpadu dari Desain ke Verifikasi</h3></summary>
  <p><strong>Catatan:</strong> Melihat bagaimana Buku 26, 27, dan 28 bekerja bersama pada setiap produk baru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan 4 langkah berurutan dari ISO 286 ke ISO 1101 lalu ISO 10360.</p>
  <h4>Poin bahasan</h4><p>Rantai utuh memangkas revisi gambar, scrap, dan sengketa supplier secara drastis.</p>
  <h4>Definisi &amp; notasi</h4><p>Skor kematangan metrologi = (tahap berjalan / 3) x 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Kunci ukuran linear dan fit (Buku 26). (2) Definisikan DRF, posisi, profil, dan bonus MMC (Buku 27). (3) Verifikasi seluruh fitur secara digital di CMM (Buku 28).</p>
  <h4>Contoh &amp; latihan</h4><p>Pabrik yang baru menguasai Buku 26 (skor 1/3 = 33,3%) sering kewalahan dengan masalah bentuk; menuntaskan integrasi Buku 27 dan 28 mengangkat kematangan ke 3/3 (100%) dan menekan keluhan perakitan hingga 70%. Latihan: jika nilai kesiapan masing-masing buku adalah 90, 80, dan 70, hitung rata-rata skor trilogi (kunci: 80%).</p>
  <h4>Batas Cakupan</h4><p>Ketidakpastian matematis lanjutan merujuk ke Buku 23.</p>
  <h4>Keterkaitan</h4><p>Rangkuman besar seluruh cabang Metrologi Industri. Sumber: ISO 286-1:2010; ISO 1101:2017; ISO 10360-2:2009.</p>
  </details>
  <details>
  <summary><h3>B. Menyelesaikan Kasus Lengkap: Flensa Pompa 3D</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan fit bantalan H7/k6, posisi baut MMC, dan strategi probing CMM.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan parameter lengkap dari gambar hingga laporan akhir QC.</p>
  <h4>Poin bahasan</h4><p>Satu kasus nyata mengunci hubungan teori dan praktik di seluruh trilogi.</p>
  <h4>Definisi &amp; notasi</h4><p>RF = IT7 + IT6; T_pos_izin = T_FCF + Bonus; E0,MPE = A + L/K.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung batas 40 H7/k6 (Buku 26). (2) Hitung VC dan bonus lubang baut (Buku 27). (3) Tetapkan CMM ber-MPE cukup dan jumlah titik probing memadai (Buku 28).</p>
  <h4>Contoh &amp; latihan</h4><p>Lubang 40 H7 (25 um) dan poros k6 (16 um) memiliki RF = 41 um; CMM 2,0 + L/350 pada 40 mm memberi MPE 2,1 um (8,4% dari IT7 25 um, lolos aturan 1:10!). Latihan: jika jarak antar-lubang baut 100 mm dengan toleransi posisi 0,20 mm, berapa rasio MPE CMM (2,0 + 100/350 = 2,29 um) terhadap toleransi 200 um? (kunci: 1,14%, sangat aman).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas uji kinerja hidrolik pompa.</p>
  <h4>Keterkaitan</h4><p>Uji integrasi nyata ketiga buku. Sumber: ISO 286-2:2010; ISO 1101:2017; ISO 10360-2:2009.</p>
  </details>
  <details>
  <summary><h3>C. Transisi Menuju Otomasi Inspeksi Industri 4.0</h3></summary>
  <p><strong>Catatan:</strong> Melihat arah masa depan metrologi inline dan digital twin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami peran data CMM dalam memicu koreksi otomatis mesin CNC (closed-loop manufacturing).</p>
  <h4>Poin bahasan</h4><p>Data CSV dari CMM modern sudah mulai dikirim langsung ke pengendali CNC untuk menggeser offset tanpa campur tangan manusia.</p>
  <h4>Definisi &amp; notasi</h4><p>Pengurangan jeda koreksi = dari jam menjadi detik/menit.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Standarkan data output CMM dalam format terbuka (QIF/CSV). (2) Integrasikan dengan grafik SPC real-time. (3) Evaluasi kesiapan closed-loop di 1 lini percontohan.</p>
  <h4>Contoh &amp; latihan</h4><p>Menghubungkan 1 CMM shop-floor ke 2 mesin CNC memangkas tingkat scrap dari 3,5% menjadi 0,8% (-77,1% pemborosan material). Latihan: pada produksi bernilai Rp 2 M/bulan, berapa nilai scrap yang dihemat jika turun dari 3,5% ke 0,8%? (kunci: 2,7% x Rp 2 M = Rp 54 jt/bulan).</p>
  <h4>Batas Cakupan</h4><p>Arsitektur perangkat lunak IIoT dan cloud pabrik tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Menutup trilogi dengan pandangan masa depan manufaktur. Sumber: ZEISS (2010).</p>
  </details>
  <details>
  <summary><h3>D. Rujukan Lanjutan ke Buku 21-25 dan Seri Pemesinan</h3></summary>
  <p><strong>Catatan:</strong> Memetakan langkah belajar berikutnya sesuai kebutuhan karier pembaca.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengarahkan pembaca ke kalibrasi lab (Buku 21), ketidakpastian GUM (Buku 23), dan kekasaran permukaan (Buku 24).</p>
  <h4>Poin bahasan</h4><p>Metrologi adalah ekosistem terhubung di mana setiap buku saling memperkuat.</p>
  <h4>Definisi &amp; notasi</h4><p>Cakupan kurikulum = (buku dikuasai / 8 buku rumpun) x 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Pilih Buku 23 jika fokus Anda menjadi insinyur kalibrasi/ISO 17025. (2) Pilih Buku 24 untuk spesialis kekasaran permukaan. (3) Lanjutkan ke rumpun Pengendalian Mutu untuk Six Sigma dan SPC.</p>
  <h4>Contoh &amp; latihan</h4><p>Menuntaskan trilogi Buku 26-28 berarti menyelesaikan 3 dari 8 buku rumpun Metrologi (37,5%) dan menguasai 100% kompetensi inti inspeksi dimensi pabrik. Latihan: bila Anda menambahkan Buku 21 dan Buku 23, berapa persen penguasaan rumpun Anda? (kunci: 5/8 = 62,5%).</p>
  <h4>Batas Cakupan</h4><p>Daftar judul resmi mengikuti pohon repositori.</p>
  <h4>Keterkaitan</h4><p>Menuntun pembaca pasca-Buku 28. Sumber: ISO 10360-2:2009.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Kesiapan Akhir Pembaca Buku 28</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi 5 kompetensi inti CMM 3D sudah dikuasai dengan utuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji kesiapan pembaca memilih jenis CMM, mengkalibrasi probe, menyusun alignment 3-2-1, mengevaluasi GD&amp;T, dan membaca sertifikat ISO 10360.</p>
  <h4>Poin bahasan</h4><p>Kelima kompetensi ini menjadikan pembaca siap bekerja atau memimpin tim laboratorium CMM industri.</p>
  <h4>Definisi &amp; notasi</h4><p>Kesiapan = (kompetensi terpenuhi / 5) x 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Uji hitung MPE_E0 = A + L/K untuk satu ukuran benda. (2) Uji susun urutan datum Level-Rotate-Origin. (3) Periksa kepatuhan kualifikasi S &lt;= 1,5 um dan aturan guard banding.</p>
  <h4>Contoh &amp; latihan</h4><p>Pembaca yang lulus 5/5 (100%) siap memimpin inspeksi 3D CMM penuh; jika baru 3/5 (60%), ulangi Bab 4, Bab 5, dan Bab 12. Latihan: bila 4 dari 5 kompetensi telah tuntas, berapa persen kesiapan akhir Anda? (kunci: 80%).</p>
  <h4>Batas Cakupan</h4><p>Menutup seluruh rangkaian Blueprint Buku 28.</p>
  <h4>Keterkaitan</h4><p>Penutup resmi trilogi Metrologi Buku 26-28. Sumber: ISO 10360-2:2009; ISO 1101:2017.</p>
  </details>
</details>

<h2>Daftar Pustaka Utama</h2>
<ol>
  <li><strong>International Organization for Standardization. (2009).</strong> <em>ISO 10360-2:2009: Geometrical product specifications (GPS) - Acceptance and reverification tests for coordinate measuring machines (CMM) - Part 2: CMMs used for measuring linear dimensions</em>. Geneva: ISO. <a href="https://cdn.standards.iteh.ai/samples/40954/baad7453cc18425894e6d3ae50aed66d/ISO-10360-2-2009.pdf">https://cdn.standards.iteh.ai/samples/40954/baad7453cc18425894e6d3ae50aed66d/ISO-10360-2-2009.pdf</a></li>
  <li><strong>ZEISS Industrial Metrology. (2010).</strong> <em>ISO 10360: The New Acceptance and Reverification Tests for Coordinate Measuring Machines</em>. Oberkochen: Carl Zeiss. <a href="https://qualityforum.zeiss.com/migration/images/120_2230526f9bdb0832c207ec0e65c8986e.pdf">https://qualityforum.zeiss.com/migration/images/120_2230526f9bdb0832c207ec0e65c8986e.pdf</a></li>
  <li><strong>International Organization for Standardization. (2017).</strong> <em>ISO 1101:2017: Geometrical product specifications (GPS) - Geometrical tolerancing - Tolerances of form, orientation, location and run-out</em>. Geneva: ISO. <a href="https://cdn.standards.iteh.ai/samples/66777/accb9f85e8b64f108b5b205a0471539c/ISO-1101-2017.pdf">https://cdn.standards.iteh.ai/samples/66777/accb9f85e8b64f108b5b205a0471539c/ISO-1101-2017.pdf</a></li>
  <li><strong>American Society of Mechanical Engineers. (2018).</strong> <em>ASME Y14.5-2018: Dimensioning and Tolerancing</em> (ringkasan teknis Mitutoyo). <a href="https://www.mitutoyo.com/webfoo/wp-content/uploads/ASME_Y14.5-2018_Salsbury.pdf">https://www.mitutoyo.com/webfoo/wp-content/uploads/ASME_Y14.5-2018_Salsbury.pdf</a></li>
  <li><strong>Cogorno, G. R. (2011).</strong> <em>Geometric Dimensioning and Tolerancing for Mechanical Design</em> (2nd ed.). New York, NY: McGraw-Hill. ISBN <code>978-0-07-177212-9</code>. <a href="https://library.polinema.ac.id/book/lumajang/354/geometric-dimensioning-and-tolerancing-for-mechanical-design-2nd-edition">https://library.polinema.ac.id/book/lumajang/354/geometric-dimensioning-and-tolerancing-for-mechanical-design-2nd-edition</a></li>
  <li><strong>International Organization for Standardization. (2010).</strong> <em>ISO 286-1:2010: Geometrical product specifications (GPS) - ISO code system for tolerances on linear sizes - Part 1</em>. Geneva: ISO. <a href="https://www.scribd.com/document/445000532/BS-EN-ISO-286-1-2010-ISO-pdf">https://www.scribd.com/document/445000532/BS-EN-ISO-286-1-2010-ISO-pdf</a></li>
</ol>