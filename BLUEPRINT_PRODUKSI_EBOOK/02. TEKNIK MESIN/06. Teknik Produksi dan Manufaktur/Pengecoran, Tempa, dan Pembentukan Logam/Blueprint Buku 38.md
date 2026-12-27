<h1>Memotong Tanpa Menghilangkan: Shearing, Blanking, dan Punching</h1>

<h2>Daftar Bab Buku 38</h2>

<p><strong>Identitas Buku:</strong> Buku 38 dalam seri Blueprint Produksi Ebook, Bidang 02. TEKNIK MESIN, Cabang 06. Teknik Produksi dan Manufaktur, Rumpun Pengecoran, Tempa, dan Pembentukan Logam. Level pembaca: mahasiswa teknik mesin/manufaktur, insinyur proses stamping, perancang perkakas pemula–menengah, dan praktisi pengendalian mutu lantai produksi.</p>
<p><strong>Batas Cakupan:</strong> Buku ini membahas pemotongan geser dingin pada lembaran logam: shearing (guillotine), blanking, piercing/punching, fineblanking, gaya potong dan energi tekan, clearance punch-die, kualitas tepi potong menurut VDI 2906 dan DIN 6930-2, tata letak strip (nesting) dan efisiensi bahan, progressive die beserta sensor proteksi in-die, baja perkakas dan pelapisan PVD/CVD, perawatan/regrinding die, keselamatan press dan LOTO pada tingkat operasional lini potong, otomasi umpan koil, serta studi kasus braket dan washer otomotif. Buku ini TIDAK membahas penarikan dalam dan hydroforming (cakupan Buku 37), tidak membahas analisis springback dan tryout pembentukan 3D penuh (cakupan Buku 39), tidak membahas metalurgi pengecoran/tempa komponen otomotif terpadu (cakupan Buku 40), serta tidak menggantikan audit K3 mesin industri penuh pada rumpun K3 dan Ergonomi Industri.</p>

<details>
<summary><h2>Bab 1: Fondasi Pemotongan Lembaran Logam dan Batas Cakupan</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan posisi proses shearing, blanking, dan punching dalam ekosistem pembentukan logam lembaran serta membataskannya dari penarikan dalam (deep drawing) dan permesinan konvensional.</p>
  <details>
  <summary><h3>A. Klasifikasi Shearing, Blanking, dan Piercing/Punching</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada membedakan ketiga operasi pemotongan geser berdasarkan bagian material mana yang menjadi produk akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan ketiga operasi pemotongan geser berdasarkan bagian material mana yang menjadi produk akhir.</p>
  <h4>Poin bahasan</h4><p>Definisi shearing (pemotongan garis lurus/guillotine), blanking (potongan luar menjadi produk jadi), dan piercing/punching (lubang sisa yang dibuang, lembaran luar menjadi produk).</p>
  <h4>Definisi &amp; notasi</h4><p>Blank (produk jadi); slug (sisa potongan lubang); open cut vs closed contour.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi tujuan akhir setiap kontur potong pada gambar kerja: bila ukuran kontur luar kritis, gunakan aturan clearance blanking; bila ukuran lubang kritis, gunakan aturan clearance piercing.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada pembuatan ring baja (washer), pemotongan diameter luar adalah operasi blanking sedangkan pelubangan diameter dalam adalah operasi piercing. [S-1] [S-2] <strong>Latihan:</strong> Klasifikasikan lima operasi lembaran (memotong strip koil, melubangi baut bracket, memotong tepi mangkuk, membentuk pelat dasar motor, memotong sudut 45°) ke shearing, blanking, piercing, trimming, atau notching. [S-1]</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pemotongan mekanis geser dingin; pemotongan termal (laser/plasma) berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pemilihan aturan clearance punch-die pada Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Tertukar menaruh celah clearance pada sisi punch saat operasi blanking sehingga dimensi luar produk jadi melenceng dari ukuran nominal.</p>
  </details>
  <details>
  <summary><h3>B. Perbedaan Pemotongan Geser dengan Permesinan Konvensional</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada menjelaskan mengapa shearing tidak menghasilkan beram serbuk (chips) dan jauh lebih cepat untuk volume produksi tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa shearing tidak menghasilkan beram serbuk (chips) dan jauh lebih cepat untuk volume produksi tinggi.</p>
  <h4>Poin bahasan</h4><p>Pemisahan logam akibat deformasi plastis dan patah geser terlokalisasi tanpa kehilangan volume menjadi serbuk potong; perbandingan waktu siklus dan investasi perkakas.</p>
  <h4>Definisi &amp; notasi</h4><p>Chip-free cutting; deformation zone; stroke rate (SPM, strokes per minute).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan biaya per unit menggunakan titik impas (break-even volume): pemotongan die ekonomis ketika volume melebihi ribuan hingga jutaan pcs.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Satu die blanking berkecepatan 120 SPM memproduksi 7.200 bracket/jam tanpa serbuk geram, jauh melampaui waktu siklus CNC laser/milling untuk kontur sederhana. [S-1] [S-6] <strong>Latihan:</strong> Tentukan apakah pesanan 50 pcs atau 500.000 pcs pelat baja tipis lebih tepat menggunakan laser cutting atau blanking die keras beserta alasannya. [S-1]</p>
  <h4>Batas Cakupan</h4><p>Perbandingan ekonomi dasar; estimasi biaya lengkap merujuk ke Buku 08.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan judul buku 'Memotong Tanpa Menghilangkan'.</p>
  <h4>Kesalahan umum</h4><p>Membangun hard tooling blanking mahal untuk produksi prototipe puluhan pcs.</p>
  </details>
  <details>
  <summary><h3>C. Anatomi Zona Potong Standar Menurut VDI 2906</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada mengenali empat zona karakteristik permukaan tepi hasil potong geser untuk menilai kesehatan die dan kualitas produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali empat zona karakteristik permukaan tepi hasil potong geser untuk menilai kesehatan die dan kualitas produk.</p>
  <h4>Poin bahasan</h4><p>Urutan fisik dari sisi atas ke bawah: die roll (rollover/penarikan tepi), burnish (bidang kilap geser), fracture (bidang patah kasar bersudut), dan burr (duri/sisa logam).</p>
  <h4>Definisi &amp; notasi</h4><p>Rollover (h_E); burnish zone (h_S); fracture zone (h_B); burr height (h_G); VDI 2906 Blatt 2 [S-3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur tiap zona sebagai persentase ketebalan pelat t: pada blanking baja lunak standar dengan celah optimal, burnish umumnya 30–50% t dan fracture 40–60% t.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Sesuai pedoman VDI 2906, pengukuran persentase burnish dilakukan tegak lurus arah potong di tengah bentang tepi guna memantau penurunan ketajaman punch. [S-3] <strong>Latihan:</strong> Gambarkan sketsa penampang tepi potong pelat 2 mm yang menunjukkan letak keempat zona VDI 2906 dan jelaskan sisi mana yang harus dirujuk saat inspeksi diameter lubang. [S-3] [S-4]</p>
  <h4>Batas Cakupan</h4><p>Karakterisasi geometri tepi; pengujian metalografi mikroskopis dibahas pada rumpun Material.</p>
  <h4>Keterkaitan</h4><p>Menjadi indikator utama pada pengendalian kualitas tepi Bab 7 dan cacat burr Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengukur diameter lubang hasil piercing dari sisi fracture atau rollover alih-alih zona burnish.</p>
  </details>
  <details>
  <summary><h3>D. Posisi Buku 38 dalam Rumpun Pembentukan Logam</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada menegaskan antarmuka dengan Deep Drawing (Buku 37), Springback/Tryout (Buku 39), dan Studi Kasus Otomotif (Buku 40).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menegaskan antarmuka dengan Deep Drawing (Buku 37), Springback/Tryout (Buku 39), dan Studi Kasus Otomotif (Buku 40).</p>
  <h4>Poin bahasan</h4><p>Alur kerja stamping berurutan: shearing koil → blanking/piercing (Buku 38) → forming/drawing (Buku 37) → kompensasi springback/tryout (Buku 39) → integrasi komponen (Buku 40).</p>
  <h4>Definisi &amp; notasi</h4><p>Blank preparation; trimming after draw; progressive die sequencing.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan buku ini untuk setiap tahap pemisahan material sebelum, selama, maupun sesudah operasi pembentukan plastis.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada pembuatan pintu mobil, koil dipotong menjadi blank (Buku 38), ditarik membentuk kontur (Buku 37), lalu dipangkas tepinya (trimming, Buku 38) sebelum diukur springback-nya (Buku 39). [S-1] [S-2] <strong>Latihan:</strong> Susun urutan 4 langkah proses pembuatan dudukan jok mobil dari lembaran koil hingga siap dikirim ke lini las. [S-2]</p>
  <h4>Batas Cakupan</h4><p>Pemisahan cakupan lintas buku agar tidak terjadi tumpang tindih bahasan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan seluruh buku 37–40 dalam rumpun yang sama.</p>
  <h4>Kesalahan umum</h4><p>Membahas analisis wrinkling mangkuk deep drawing secara panjang lebar di dalam bab pemotongan geser.</p>
  </details>
  <details>
  <summary><h3>E. Variabel Kritis Proses: Material, Ketebalan, Celah, dan Ketajaman</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada memetakan empat tuas utama yang paling menentukan gaya potong, kualitas tepi, dan umur perkakas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan empat tuas utama yang paling menentukan gaya potong, kualitas tepi, dan umur perkakas.</p>
  <h4>Poin bahasan</h4><p>Hubungan antara kekuatan geser material (S), ketebalan lembaran (t), celah sisi (c), radius aus mata potong (r_e), dan kecepatan tekan press.</p>
  <h4>Definisi &amp; notasi</h4><p>Shear strength (S, MPa); sheet thickness (t, mm); clearance per side (c, mm); edge radius (r_e).</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat keempat parameter inti dalam setiap lembar set-up press agar perubahan cacat burr dapat langsung ditelusuri.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Kenaikan ketebalan pelat dari 1,0 mm menjadi 2,0 mm pada kekuatan geser sama menggandakan gaya potong F = S·t·L dan menuntut penyesuaian celah absolut c secara proporsional. [S-1] <strong>Latihan:</strong> Sebutkan bagaimana perubahan dari baja lunak (S=250 MPa) ke baja tahan karat (S=500 MPa) memengaruhi gaya potong dan risiko keausan punch. [S-1] [S-6]</p>
  <h4>Batas Cakupan</h4><p>Ikhtisar parameter dasar; analisis mendalam dilakukan di Bab 2–5.</p>
  <h4>Keterkaitan</h4><p>Menjadi peta navigasi seluruh perhitungan teknis buku.</p>
  <h4>Kesalahan umum</h4><p>Mempertahankan celah die lama yang sempit saat berpindah dari baja lunak ke baja kekuatan tinggi (AHSS).</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Mekanika Deformasi Geser dan Patah Lembaran Logam</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah fisika terjadinya pemisahan material selama langkah turun punch mulai dari deformasi elastis hingga patah akhir.</p>
  <details>
  <summary><h3>A. Empat Tahap Aksi Geser selama Langkah Punch</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada memahami evolusi tegangan dan perpindahan punch dari sentuhan pertama sampai slug terlepas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami evolusi tegangan dan perpindahan punch dari sentuhan pertama sampai slug terlepas.</p>
  <h4>Poin bahasan</h4><p>Tahap 1: deformasi elastis dan rollover; Tahap 2: penetrasi plastis dan pembentukan zona burnish; Tahap 3: inisiasi retak di ujung punch dan die; Tahap 4: propagasi retak dan pelepasan slug.</p>
  <h4>Definisi &amp; notasi</h4><p>Penetration depth (p, % t); crack initiation angle; fracture propagation.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pemisahan terjadi sempurna ketika retak yang berasal dari sudut punch dan sudut die bertemu dalam satu garis lurus miring.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada baja lunak ulet, penetrasi plastis (burnish) berlangsung sekitar 30–40% ketebalan sebelum retak geser merambat cepat memisahkan blank. [S-1] [S-2] <strong>Latihan:</strong> Urutkan empat tahap pemotongan geser dan hubungkan masing-masing dengan zona tepi hasil potong yang dihasilkannya. [S-1] [S-3]</p>
  <h4>Batas Cakupan</h4><p>Mekanika kontinu kualitatif; simulasi elemen hingga (FEM) lanjutan dibahas di Buku 39/40.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan asal-usul cacat secondary shear di Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Mengira punch harus menembus 100% ketebalan pelat sebelum material terputus.</p>
  </details>
  <details>
  <summary><h3>B. Pengaruh Keuletan dan Kekuatan Tarik Material terhadap Penetrasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada memprediksi bentuk profil tepi berdasarkan sifat mekanis lembaran logam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memprediksi bentuk profil tepi berdasarkan sifat mekanis lembaran logam.</p>
  <h4>Poin bahasan</h4><p>Perbandingan aluminium/tembaga lunak (burnish panjang, rollover besar) versus baja keras/AHSS (burnish pendek, patah getas cepat, gaya balik tinggi).</p>
  <h4>Definisi &amp; notasi</h4><p>Ductility (% elongation); shear-to-tensile ratio (S/TS ≈ 0,6–0,8); work hardening.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan perkiraan konservatif S ≈ 0,7 × TS (untuk baja lunak hingga menengah) jika data kekuatan geser murni tidak tersedia pada lembar sertifikat material.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Lembaran baja SPCC (TS = 340 MPa) memiliki perkiraan S ≈ 240 MPa dengan burnish sedang, sedangkan tembaga anil lunak dapat membentuk rollover dan burnish hingga lebih dari 55% t. [S-1] [S-6] <strong>Latihan:</strong> Hitung perkiraan kekuatan geser S untuk pelat baja berkekuatan tarik 590 MPa dan bandingkan karakteristik penetrasi plastisnya dengan baja 340 MPa. [S-1]</p>
  <h4>Batas Cakupan</h4><p>Estimasi teknik praktis; uji geser standar diperlukan untuk material eksotis.</p>
  <h4>Keterkaitan</h4><p>Digunakan pada rumus gaya potong di Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Memakai rasio geser baja lunak pada material getas atau baja AHSS tanpa memverifikasi sertifikat uji tarik (mill test certificate).</p>
  </details>
  <details>
  <summary><h3>C. Arah Serat Canai (Rolling Direction) dan Anisotropi Lembaran</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada mempertimbangkan orientasi arah gulungan koil terhadap garis potong dan retak tepi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mempertimbangkan orientasi arah gulungan koil terhadap garis potong dan retak tepi.</p>
  <h4>Poin bahasan</h4><p>Sifat mekanis berbeda sepanjang arah canai (0°), melintang (90°), dan diagonal (45°); dampaknya pada ukuran burr, ketangguhan tepi saat ditekuk lanjutan (edge stretching/flanging).</p>
  <h4>Definisi &amp; notasi</h4><p>Rolling direction (RD); transverse direction (TD); anisotropy; edge crack sensitivity.</p>
  <h4>Rumus &amp; prosedur</h4><p>Arahkan fitur yang akan ditekuk tajam atau dibentangkan (flange) tegak lurus arah canai guna mengurangi risiko retak tepi pasca-blanking.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Kualitas tepi hasil potong tegak lurus arah canai umumnya menunjukkan penyimpangan burr dan keuletan lokal berbeda dari arah sejajar canai sesuai pengamatan VDI 2906-2. [S-3] <strong>Latihan:</strong> Jelaskan bagaimana orientasi garis potong terhadap arah canai koil memengaruhi kemungkinan retak saat lubang hasil piercing mengalami burring/flanging. [S-2] [S-3]</p>
  <h4>Batas Cakupan</h4><p>Pengaruh anisotropi pada tepi potong; analisis mendalam tekstur kristal berada di bidang Material.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar pemotongan strip koil Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan tanda panah arah serat koil pada gambar kerja komponen struktural yang mengalami beban tekuk setelah dipotong.</p>
  </details>
  <details>
  <summary><h3>D. Tegangan Sisa (Residual Stress) dan Distorsi Pelat Pasca-Potong</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada menjelaskan mengapa pelat panjang dan tipis sering melengkung (bowing/camber) setelah dipotong geser.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa pelat panjang dan tipis sering melengkung (bowing/camber) setelah dipotong geser.</p>
  <h4>Poin bahasan</h4><p>Pelepasan tegangan sisa penggulungan koil serta zona deformasi plastis tidak simetris di sepanjang tepi potong; mekanisme terjadinya twist dan camber pada strip tipis.</p>
  <h4>Definisi &amp; notasi</h4><p>Camber; bow; twist; residual stress release; leveling/straightening.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk menjaga kerataan blank presisi, terapkan pra-perataan koil (coil leveling) dan gunakan penahan blank (blank holder/pressure pad) saat pemotongan.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pemotongan strip tipis lebar 50 mm dari tepi koil yang tegangannya tidak seimbang dapat melengkung ke samping (camber) melebihi toleransi straightness DIN 6930-2. [S-4] <strong>Latihan:</strong> Sebutkan dua penyebab utama melengkungnya blank hasil shearing dan cara pencegahan di lini press. [S-1] [S-4]</p>
  <h4>Batas Cakupan</h4><p>Distorsi lokal akibat pemotongan; springback tekuk penuh dibahas pada Buku 39.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kualitas pelat masuk ke akurasi blank Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menyalahkan operator atau kelurusan meja press ketika penyebab sebenarnya adalah tegangan sisa koil yang belum diratakan.</p>
  </details>
  <details>
  <summary><h3>E. Kecepatan Potong, Panas Lokal, dan Pelumasan Tepi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada mengevaluasi pengaruh laju regangan dan gesekan pada permukaan potong dan umur punch.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi pengaruh laju regangan dan gesekan pada permukaan potong dan umur punch.</p>
  <h4>Poin bahasan</h4><p>Panas gesekan pada lubang berkecepatan tinggi, risiko penempelan material (galling/cold welding) pada aluminium dan baja tahan karat, serta fungsi oli stamping.</p>
  <h4>Definisi &amp; notasi</h4><p>Strain rate; galling; stamping lubricant; thermal softening.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aplikasikan pelumas tipis berviskositas sesuai material (misal oli evaporatif ringan untuk aluminium atau pelumas EP untuk baja tahan karat tebal) untuk menekan gesekan dinding lubang.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada piercing baja tahan karat austenitik berkecepatan tinggi tanpa pelumasan EP, material mudah menempel (galling) pada sisi punch sehingga gaya stripping melonjak tajam. [S-2] [S-6] <strong>Latihan:</strong> Tentukan jenis pendekatan pelumasan yang tepat untuk operasi piercing cepat aluminium tipis vs blanking baja tahan karat 3 mm. [S-2]</p>
  <h4>Batas Cakupan</h4><p>Pengaruh termal-tribologi dasar; kimia formulasi pelumas dibahas terpisah.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan pemeliharaan punch pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Melakukan blanking pelat kering sama sekali pada material lengket seperti aluminium seri 5000 atau baja tahan karat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Celah Punch-Die (Die Clearance) dan Aturan Penempatan Ukuran</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas perhitungan celah potong optimal per sisi, efek celah terlalu sempit/lebar, serta aturan wajib menentukan dimensi punch dan die.</p>
  <details>
  <summary><h3>A. Rumus Penentuan Celah Optimal Berdasarkan Material dan Ketebalan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada menghitung nilai celah sisi (c) yang tepat guna menghasilkan pertemuan retak bersih dan gaya potong minimum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung nilai celah sisi (c) yang tepat guna menghasilkan pertemuan retak bersih dan gaya potong minimum.</p>
  <h4>Poin bahasan</h4><p>Formula empiris Groover [S-1]: c = a_c × t, dengan koefisien a_c bergantung pada jenis logam (misal 0,045 untuk aluminium 1100, 0,060 untuk baja rendah karbon, 0,075 untuk baja karbon tinggi/stainless).</p>
  <h4>Definisi &amp; notasi</h4><p>Clearance per side (c, mm); total clearance (2c, mm); allowance factor (a_c).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu nyatakan dengan tegas apakah nilai celah pada gambar die adalah celah per sisi (c) atau celah total diametral (2c) agar bengkel pembuat die tidak salah dua kali lipat.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk blanking baja karbon rendah (a_c = 0,060) setebal t = 2,0 mm, celah per sisi c = 0,060 × 2,0 = 0,12 mm (celah total diametral 2c = 0,24 mm). [S-1] <strong>Latihan:</strong> Hitung celah per sisi (c) dan celah total diametral (2c) untuk pelat aluminium lunak (a_c = 0,045) setebal 1,5 mm dan baja tahan karat (a_c = 0,075) setebal 3,0 mm. [S-1]</p>
  <h4>Batas Cakupan</h4><p>Nilai awal konvensional; fineblanking memakai celah jauh lebih kecil (~0,5% t) seperti dibahas pada Bab 12.</p>
  <h4>Keterkaitan</h4><p>Menentukan geometri inti perkakas pada Bab 3.B–3.D.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan angka celah per sisi dengan celah diametral total saat melakukan pemrograman wire-EDM die.</p>
  </details>
  <details>
  <summary><h3>B. Aturan Penempatan Celah pada Blanking versus Piercing</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada memastikan ukuran produk akhir tepat sesuai gambar dengan menempatkan celah di komponen perkakas yang benar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan ukuran produk akhir tepat sesuai gambar dengan menempatkan celah di komponen perkakas yang benar.</p>
  <h4>Poin bahasan</h4><p>Aturan baku: pada BLANKING ukuran blank ditentukan oleh ukuran lubang DIE (Die = D_b; Punch = D_b − 2c); pada PIERCING ukuran lubang ditentukan oleh ukuran PUNCH (Punch = D_h; Die = D_h + 2c).</p>
  <h4>Definisi &amp; notasi</h4><p>Blank diameter (D_b); hole diameter (D_h); die opening; punch size.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu terapkan kompensasi elastis minor bila presisi tinggi (diameter lubang sedikit mengecil atau blank membesar sesudah punch ditarik).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk blanking cakram Ø50,0 mm (t=2 mm, c=0,12 mm): lubang die = 50,00 mm dan punch = 49,76 mm. Untuk piercing lubang Ø50,0 mm: punch = 50,00 mm dan lubang die = 50,24 mm. [S-1] [S-2] <strong>Latihan:</strong> Tentukan diameter punch dan bukaan die untuk membuat ring baja dengan diameter luar 80,0 mm dan lubang dalam 32,0 mm dari baja lunak tebal 2,5 mm (a_c = 0,060). [S-1]</p>
  <h4>Batas Cakupan</h4><p>Aturan geometri standar untuk kontur lingkaran dan profil simetris.</p>
  <h4>Keterkaitan</h4><p>Menjamin kesesuaian terhadap toleransi DIN 6930-2 (Bab 7).</p>
  <h4>Kesalahan umum</h4><p>Menempatkan pengurangan 2c pada bukaan die saat blanking sehingga seluruh produk menjadi terlalu kecil.</p>
  </details>
  <details>
  <summary><h3>C. Akibat Celah Terlalu Sempit: Secondary Shear dan Beban Die Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada mengenali gejala fisik dan kerugian umur perkakas akibat clearance yang dibuat terlalu rapat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali gejala fisik dan kerugian umur perkakas akibat clearance yang dibuat terlalu rapat.</p>
  <h4>Poin bahasan</h4><p>Retak dari punch dan die tidak bertemu → terjadi geseran sekunder (secondary shear) → tepi bergaris dua bidang burnish, gaya potong dan stripping melonjak, punch cepat aus/patah.</p>
  <h4>Definisi &amp; notasi</h4><p>Secondary shear; double burnish; premature tool wear.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa mikroskopis penampang tepi potong: bila muncul dua pita kilap terpisah pita kasar tipis dan gaya press meningkat lebih dari 15% di atas normal, periksa apakah celah terlalu kecil atau terjadi misalignment.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Menurunkan celah baja karbon 3 mm dari 6% menjadi 1,5% dapat memangkas umur tajam punch hingga lebih dari separuh karena gaya gesek dan tegangan tekan meningkat tajam. [S-2] [S-6] <strong>Latihan:</strong> Identifikasi 3 tanda visual pada produk dan 1 tanda pada mesin press yang menunjukkan celah die terlalu sempit. [S-2]</p>
  <h4>Batas Cakupan</h4><p>Diagnosis cacat akibat kesalahan celah; tidak mencakup cacat akibat kesalahan bahan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi tabel troubleshooting pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menganggap 'semakin rapat celah selalu semakin bagus' tanpa menimbang batas fineblanking dan kekuatan baja perkakas.</p>
  </details>
  <details>
  <summary><h3>D. Akibat Celah Terlalu Lebar: Rollover Dalam dan Burr Tebal</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada mengenali konsekuensi celah berlebihan terhadap penampilan tepi, kekuatan dimensi, dan keselamatan penanganan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali konsekuensi celah berlebihan terhadap penampilan tepi, kekuatan dimensi, dan keselamatan penanganan.</p>
  <h4>Poin bahasan</h4><p>Material tertarik masuk ke ruang kosong sebelum terpotong → rollover membesar, zona fracture sangat miring/tirus, dan muncul burr tebal yang tajam.</p>
  <h4>Definisi &amp; notasi</h4><p>Excessive die roll; tapered cut edge; heavy burr.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan tinggi burr aktual terhadap batas izin gambar (umumnya kurang dari 10% t pada stamping umum); jika naik cepat dengan sisi miring lebar, periksa keausan tepi atau celah berlebih.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada baja tahan karat 1 mm, celah lebih dari 20% t menghasilkan rollover dalam dan burr memanjang seperti kawat yang membahayakan tangan operator perakitan. [S-2] [S-3] <strong>Latihan:</strong> Buat tabel perbandingan visual (rollover, burnish, sudut patah, burr, gaya potong) antara celah terlalu sempit, optimal, dan terlalu lebar. [S-1] [S-3]</p>
  <h4>Batas Cakupan</h4><p>Diagnostik celah berlebih pada stamping standar.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan geometri celah ke cacat keselamatan burr Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Terus menaikkan celah demi memperingan bunyi press meskipun tinggi burr sudah melampaui batas toleransi pelanggan.</p>
  </details>
  <details>
  <summary><h3>E. Celah Sudut (Angular Clearance) pada Dinding Lubang Die</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada mencegah penumpukan dan kemacetan slug (slug packing) di dalam saluran buang die.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah penumpukan dan kemacetan slug (slug packing) di dalam saluran buang die.</p>
  <h4>Poin bahasan</h4><p>Pembuatan profil tirus keluar (relief angle 0,5°–2° per sisi) di bawah bidang potong lurus (land height 2–6 mm) pada die block agar slug jatuh bebas ke bawah.</p>
  <h4>Definisi &amp; notasi</h4><p>Die land (h_land); angular clearance (α_d); slug stacking/packing.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jaga tinggi land lurus agar cukup untuk beberapa kali penggerindaan ulang (regrinding), kemudian langsung beri sudut tirus terbuka ke saluran buang.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Bila saluran buang tidak tirus atau tersumbat, tiga slug bertumpuk di dalam lubang die mampu melampaui kekuatan luluh baja perkakas dan memecahkan blok die seketika. [S-2] [S-6] <strong>Latihan:</strong> Jelaskan fungsi bagian 'land lurus' dan 'relief tirus' pada penampang lubang die piercing, serta risiko bila land dibuat terlalu dalam. [S-2]</p>
  <h4>Batas Cakupan</h4><p>Geometri internal die block; perancangan bolstering dibahas pada Bab 6.</p>
  <h4>Keterkaitan</h4><p>Mencegah kerusakan fatal pada punch dan die (Bab 14).</p>
  <h4>Kesalahan umum</h4><p>Membuat lubang buang die lurus sepanjang ketebalan blok tanpa relief tirus sehingga slug terjepit akibat pemuaian elastis.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Perhitungan Gaya Potong, Gaya Stripping, dan Pemilihan Press</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan rumus praktis penentuan tonase press, teknik pemangkasan gaya puncak (shear angle dan stepping), serta kebutuhan energi per langkah.</p>
  <details>
  <summary><h3>A. Rumus Dasar Gaya Potong (Blanking/Piercing Force)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada menghitung gaya maksimum yang dibutuhkan agar kapasitas mesin press mencukupi dengan faktor aman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung gaya maksimum yang dibutuhkan agar kapasitas mesin press mencukupi dengan faktor aman.</p>
  <h4>Poin bahasan</h4><p>Formula Groover [S-1]: F = S × t × L (dengan L keliling potong total, t ketebalan, S kekuatan geser); atau F = 0,7 × TS × t × L.</p>
  <h4>Definisi &amp; notasi</h4><p>F (gaya potong, N atau kN); L (keliling potong, mm); t (mm); S (MPa).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu tambahkan faktor keamanan 20–30% (safety factor 1,2–1,3) untuk mengantisipasi tumpulnya punch dan variasi ketebalan/kekerasan koil aktual.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Blanking persegi panjang 100 × 50 mm (L = 300 mm) dari baja lunak t = 2 mm (S = 250 MPa) memerlukan F = 250 × 2 × 300 = 150.000 N = 150 kN (dengan SF 1,25 → 187,5 kN atau ~19 tonf). [S-1] <strong>Latihan:</strong> Hitung gaya potong dasar dan tonase aman (SF 1,3) untuk melubangi 4 lubang Ø12 mm sekaligus pada pelat baja tahan karat 3 mm (S = 450 MPa). [S-1]</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk permukaan potong datar serempak; pengurangan gaya via sudut geser dibahas pada Bab 4.C.</p>
  <h4>Keterkaitan</h4><p>Menjadi syarat pemilihan mesin press Bab 4.E dan kekuatan punch Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Memilih mesin press tepat sama dengan gaya hitung teoritis tanpa faktor keamanan sehingga press macet (stall) saat punch mulai tumpul.</p>
  </details>
  <details>
  <summary><h3>B. Gaya Stripping dan Gaya Ejeksi (Knockout Force)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada memperkirakan beban tambahan yang diperlukan untuk melepas strip yang menjepit punch saat gerak balik ke atas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperkirakan beban tambahan yang diperlukan untuk melepas strip yang menjepit punch saat gerak balik ke atas.</p>
  <h4>Poin bahasan</h4><p>Akibat pemulihan elastis material, lembaran menggenggam erat sisi punch; gaya stripping umumnya 5–15% dari gaya potong F (lebih tinggi bila pelumasan buruk atau jarak antar-lubang rapat).</p>
  <h4>Definisi &amp; notasi</h4><p>Stripping force (F_s); ejection force (F_e); stripper plate spring load.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan F_s = k_s × F dengan k_s ≈ 0,08–0,10 untuk baja lunak standar berpelumas dan hingga 0,15 untuk material keras/pelumasan minimal.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk gaya potong 200 kN dengan k_s = 0,10, pegas stripper harus dirancang mampu memberikan gaya total minimal 20 kN agar lembaran tidak ikut terangkat. [S-1] [S-2] <strong>Latihan:</strong> Hitung gaya pegas stripper minimum untuk die piercing berdaya potong total 320 kN pada baja kekuatan tinggi (k_s = 0,12). [S-2]</p>
  <h4>Batas Cakupan</h4><p>Estimasi gaya lepas; rancangan elemen pegas gas/uretana merujuk katalog standar.</p>
  <h4>Keterkaitan</h4><p>Memastikan pemilihan stripper plate tepat pada Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Meremehkan gaya stripping sehingga lembaran tersangkut pada punch yang naik dan menyebabkan tabrakan ganda (double hit).</p>
  </details>
  <details>
  <summary><h3>C. Pengurangan Gaya Puncak: Shear Angle dan Punch Stepping</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada menurunkan beban tonase mesin press yang dibutuhkan tanpa mengurangi kualitas lubang atau blank.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan beban tonase mesin press yang dibutuhkan tanpa mengurangi kualitas lubang atau blank.</p>
  <h4>Poin bahasan</h4><p>Penerapan sudut miring (shear angle) pada mata potong punch/die agar pemotongan berlangsung progresif seperti gunting, serta perbedaan tinggi ujung punch (stepped punches) pada multi-piercing.</p>
  <h4>Definisi &amp; notasi</h4><p>Shear angle; stepped punch; peak load reduction (30–60%).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada blanking letakkan shear angle pada DIE agar blank tetap datar; pada piercing letakkan pada PUNCH agar lembaran luar tetap datar.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Dengan memberi perbedaan tinggi 1,5–2,0 mm (stepping) antar-kelompok punch yang sama banyak, dua kelompok punch tidak memotong bersamaan sehingga gaya puncak press turun hingga hampir 50%. [S-1] [S-6] <strong>Latihan:</strong> Jelaskan mengapa sudut geser miring pada operasi blanking harus digerinda pada blok die, bukan pada muka punch. [S-1]</p>
  <h4>Batas Cakupan</h4><p>Strategi reduksi tonase; meningkatkan panjang langkah efektif press.</p>
  <h4>Keterkaitan</h4><p>Memungkinkan pemakaian mesin press berkapasitas lebih kecil secara ekonomis.</p>
  <h4>Kesalahan umum</h4><p>Memberi sudut geser miring besar pada blank tipis sehingga produk terpelintir atau melengkung parah.</p>
  </details>
  <details>
  <summary><h3>D. Energi Pemotongan dan Kerja Total per Langkah (Work Done)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada memastikan roda gila (flywheel) mesin press mekanis sanggup menyuplai energi kerja, bukan hanya lolos syarat gaya puncak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan roda gila (flywheel) mesin press mekanis sanggup menyuplai energi kerja, bukan hanya lolos syarat gaya puncak.</p>
  <h4>Poin bahasan</h4><p>Hubungan gaya terhadap langkah penetrasi: E = F × (p × t) dengan faktor pengali efisiensi diagram gaya-perpindahan k_E ≈ 0,5–0,7.</p>
  <h4>Definisi &amp; notasi</h4><p>Work done (E, Joule); flywheel energy; penetration factor (p).</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi dua syarat press mekanis sekaligus: (1) Tonase aman (kN) di posisi penetrasi, dan (2) Energi langkah (kJ) tersedia dari flywheel.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Jika F = 200 kN, t = 4 mm, p = 0,5, dan k_E = 0,6, maka energi potong sekitar 200.000 × 0,004 × 0,5 × 0,6 = 240 J per langkah (sebelum menghitung energi kompresi pegas stripper). [S-1] <strong>Latihan:</strong> Hitung energi potong perkiraan (dalam Joule) untuk blanking pelat 5 mm dengan F = 350 kN, p = 0,45, dan faktor bentuk kurva k_E = 0,65. [S-1]</p>
  <h4>Batas Cakupan</h4><p>Sangat penting terutama pada pemotongan pelat tebal dan pemakaian shear angle (gaya turun tetapi langkah energi melebar).</p>
  <h4>Keterkaitan</h4><p>Melengkapi spesifikasi teknis pemilihan mesin press Bab 4.E.</p>
  <h4>Kesalahan umum</h4><p>Membeli press hidrolik/mekanis hanya berdasar tonase nominal tanpa mengecek kapasitas energi flywheel untuk pelat tebal.</p>
  </details>
  <details>
  <summary><h3>E. Pemilihan Mesin Press: Mekanis, Hidrolik, dan Servo</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada memilih jenis penggerak press yang selaras dengan ketebalan material, kecepatan produksi, dan kebutuhan presisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih jenis penggerak press yang selaras dengan ketebalan material, kecepatan produksi, dan kebutuhan presisi.</p>
  <h4>Poin bahasan</h4><p>Karakteristik press mekanis (SPM tinggi, stroke tetap, cocok blanking cepat), hidrolik (gaya penuh sepanjang langkah, cocok pelat tebal), dan servo-press (profil kecepatan terprogram).</p>
  <h4>Definisi &amp; notasi</h4><p>C-frame vs straight-side frame; deflection; shut height; bolster size.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih straight-side frame untuk die progresif presisi guna menekan bukaan defleksi rangka (jaw opening) yang dapat memicu ketidaksejajaran punch-die.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Operasi stamping progressive berkecepatan 100 SPM dengan toleransi rapat sebaiknya memakai straight-side press untuk mencegah kelonggaran sudut akibat defleksi C-frame. [S-2] [S-6] <strong>Latihan:</strong> Bandingkan kelebihan dan keterbatasan press mekanis dibanding hidrolik untuk dua skenario: washer tipis 2 juta pcs/bulan vs braket tebal 8 mm 5.000 pcs/bulan. [S-2]</p>
  <h4>Batas Cakupan</h4><p>Kriteria pemilihan mesin operasi; desain struktur baja press di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan perhitungan gaya Bab 4 ke keselamatan operasi Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Memasang die progresif panjang dan beban asimetris di tepi meja C-frame press sehingga menimbulkan beban miring.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Operasi Pemotongan Turunan: Notching, Trimming, Parting, dan Shaving</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas ragam variasi pemotongan geser khusus yang memperluas kemampuan pembuatan bentuk lembaran presisi.</p>
  <details>
  <summary><h3>A. Shearing Guillotine untuk Persiapan Lembaran dan Strip</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada mengelola pemotongan garis lurus berkapasitas besar untuk menyiapkan lembaran bahan baku dari pelat atau koil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengelola pemotongan garis lurus berkapasitas besar untuk menyiapkan lembaran bahan baku dari pelat atau koil.</p>
  <h4>Poin bahasan</h4><p>Pengaturan sudut bilah atas (rake angle 0,5°–3°), jarak celah bilah terhadap ketebalan, penjepit hidrolik (hold-down pads), dan back-gauge.</p>
  <h4>Definisi &amp; notasi</h4><p>Rake angle; back-gauge accuracy; hold-down pressure; squareness.</p>
  <h4>Rumus &amp; prosedur</h4><p>Turunkan rake angle untuk memotong strip sempit dan tebal guna meminimalkan puntiran (twist) dan lengkungan (bow).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Memotong strip baja lebar 30 mm tebal 3 mm dengan rake angle guillotine 3° cenderung melintir strip parah dibanding memakai rake angle 1° atau slitting rotary. [S-1] [S-6] <strong>Latihan:</strong> Sebutkan 3 pemeriksaan rutin sebelum memotong pelat baja menggunakan mesin guillotine shear agar hasil potongan tetap siku dan aman. [S-1]</p>
  <h4>Batas Cakupan</h4><p>Persiapan awal lembaran; optimasi pemotongan koil kontinu dibahas pada Bab 5.B.</p>
  <h4>Keterkaitan</h4><p>Menyediakan bahan baku akurat bagi die blanking dan progressive.</p>
  <h4>Kesalahan umum</h4><p>Memotong bahan melebihi batas ketebalan nominal baja lunak saat memproses baja tahan karat di mesin guillotine.</p>
  </details>
  <details>
  <summary><h3>B. Slitting Koil dan Pemotongan Rotary</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada memahami pembagian koil lebar menjadi beberapa strip sempit berkecepatan tinggi dengan pisau cakram berputar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami pembagian koil lebar menjadi beberapa strip sempit berkecepatan tinggi dengan pisau cakram berputar.</p>
  <h4>Poin bahasan</h4><p>Geometri pisau atas-bawah (overlap vertikal dan celah horizontal), pengendalian ketegangan gulung ulang (recoiling tension), dan pencegahan tepi bergelombang.</p>
  <h4>Definisi &amp; notasi</h4><p>Rotary slitter; blade overlap; burr orientation; camber control.</p>
  <h4>Rumus &amp; prosedur</h4><p>Atur celah horizontal berkisar 5–10% ketebalan tergantung jenis logam, dan pastikan semua mata pisau memiliki diameter sejajar.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada lini slitting koil untuk die progresif, variasi lebar strip lebih dari ±0,1 mm dapat menyebabkan kemacetan pada pemandu (stock guide) sepanjang saluran die. [S-2] <strong>Latihan:</strong> Jelaskan bagaimana ketidaksejajaran tegangan gulung ulang memengaruhi munculnya cacat camber pada strip hasil slitting. [S-2]</p>
  <h4>Batas Cakupan</h4><p>Pemrosesan strip koil; perancangan mesin recoiler tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Menentukan mutu lebar strip masuk pada tata letak strip Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan pisau slitter tumpul bekerja tanpa jadwal regrinding sehingga burr tepi strip melukai roll feeder.</p>
  </details>
  <details>
  <summary><h3>C. Notching, Semi-Notching, Lancing, dan Parting</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada memanfaatkan operasi pemotongan kontur terbuka dan sebagian untuk memudahkan proses tekuk atau pemisahan bagian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memanfaatkan operasi pemotongan kontur terbuka dan sebagian untuk memudahkan proses tekuk atau pemisahan bagian.</p>
  <h4>Poin bahasan</h4><p>Definisi notching (potongan tepi luar), lancing (potong dan tekuk sekaligus tanpa scrap lepas), dan parting (memisahkan dua bagian dengan membuang pita kecil di tengah).</p>
  <h4>Definisi &amp; notasi</h4><p>Side thrust force; heel punch; parting scrap; lancing tab.</p>
  <h4>Rumus &amp; prosedur</h4><p>Karena notching memotong hanya pada satu sisi, gaya dorong lateral (side thrust) harus ditahan memakai heel pada punch agar punch tidak melengkung.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pembuatan celah pembebas tekuk (bend relief notch) mencegah sobeknya sudut lembaran saat dilakukan proses bending berikutnya. [S-1] [S-2] <strong>Latihan:</strong> Tentukan fungsi 'heel' pada punch notching dan jelaskan apa yang terjadi bila punch memotong satu sisi tanpa pemandu penahan samping. [S-2]</p>
  <h4>Batas Cakupan</h4><p>Variasi geometri potong dasar; aplikasi tekuk penuh dibahas pada Buku 39.</p>
  <h4>Keterkaitan</h4><p>Sering digabung dalam stasiun awal progressive die (Bab 11).</p>
  <h4>Kesalahan umum</h4><p>Merancang punch notching panjang tanpa penopang heel sehingga cepat bergeser dan menabrak sisi die.</p>
  </details>
  <details>
  <summary><h3>D. Trimming dan Nibbling untuk Kontur Kompleks</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada menyelesaikan batas tepi komponen hasil deep drawing maupun pemotongan volume rendah dengan pukulan berulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan batas tepi komponen hasil deep drawing maupun pemotongan volume rendah dengan pukulan berulang.</p>
  <h4>Poin bahasan</h4><p>Trimming tepi mangkuk/panel hasil tarik agar presisi sesuai dimensi akhir; nibbling (pukulan tumpang tindih dengan punch standar) untuk prototipe tanpa die khusus.</p>
  <h4>Definisi &amp; notasi</h4><p>Trimming line; pinch trimming; CNC turret nibbling; scallop height.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada turret nibbling, atur jarak langkah antar-pukulan (pitch) sekecil mungkin agar tinggi gerigi (scallop) memenuhi batas kehalusan gambar.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Setelah mangkuk silinder ditarik dalam (Buku 37), flange tidak rata akibat anisotropi (earing) wajib dipangkas melalui operasi trimming agar tinggi akhir seragam. [S-1] [S-2] <strong>Latihan:</strong> Hitung tinggi scallop kasar saat melakukan nibbling kontur lengkung menggunakan punch bundar jika langkah antar-pukulan terlalu besar. [S-1]</p>
  <h4>Batas Cakupan</h4><p>Teknik potong kontur sekunder; perbandingan dengan laser cutting untuk volume kecil.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan keluaran Buku 37 menuju penyelesaian tepi Buku 38.</p>
  <h4>Kesalahan umum</h4><p>Memakai nibbling untuk volume jutaan unit yang seharusnya sudah memakai blanking die khusus.</p>
  </details>
  <details>
  <summary><h3>E. Shaving untuk Perbaikan Kualitas Tepi Pasca-Blanking</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada meningkatkan ketegaklurusan dan kehalusan dinding potong biasa menjadi hampir setara fineblanking melalui pemotongan tipis kedua.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Meningkatkan ketegaklurusan dan kehalusan dinding potong biasa menjadi hampir setara fineblanking melalui pemotongan tipis kedua.</p>
  <h4>Poin bahasan</h4><p>Pengupasan lapisan tepi tipis (0,05–0,2 mm tergantung ketebalan) dengan celah sangat rapat untuk menghapus zona fracture kasar dan burr.</p>
  <h4>Definisi &amp; notasi</h4><p>Shaving allowance; single vs double shave; secondary finishing.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sediakan kelebihan dimensi (shaving allowance) saat blanking awal sebesar sekitar 5–10% t per sisi tergantung kekasaran tepi target.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Lubang pin presisi pada tuas otomotif dipiercing sedikit lebih kecil lalu di-shave untuk mencapai dinding silindris lurus dan bebas retak mikro. [S-1] [S-2] <strong>Latihan:</strong> Bandingkan biaya dan akurasi antara memakai blanking + shaving (dua operasi) dibandingkan satu operasi fineblanking (Bab 12). [S-2] [S-5]</p>
  <h4>Batas Cakupan</h4><p>Operasi penyempurnaan tepi sekunder; berbeda dari reaming permesinan.</p>
  <h4>Keterkaitan</h4><p>Alternatif ekonomis sebelum berinvestasi pada mesin fineblanking khusus.</p>
  <h4>Kesalahan umum</h4><p>Mencoba mengupas lapisan terlalu tebal pada operasi shaving sehingga tetap menghasilkan retak sobek (fracture).</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Konstruksi Die Dasar, Punch, Stripper, dan Pemandu</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah komponen mekanis inti di dalam set die pemotong guna memastikan kekakuan, ketepatan posisi, dan keselamatan operasional.</p>
  <details>
  <summary><h3>A. Komponen Inti Die Set: Sepatu Die, Guide Post, dan Bushing</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada menjaga keselarasan sumbu punch dan die sepanjang jutaan langkah penekanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjaga keselarasan sumbu punch dan die sepanjang jutaan langkah penekanan.</p>
  <h4>Poin bahasan</h4><p>Perbedaan dua tiang (rear/diagonal) dan empat tiang pemandu (4-post die set); penggunaan plain bushing vs ball-cage guide bushing untuk kecepatan tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>Die set; guide post/pillar; ball-cage bushing; shut height.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih 4-post ball-cage die set untuk operasi stamping cepat atau baja kekuatan tinggi guna meminimalkan kemiringan dan keausan celah.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Celah guide post yang aus lebih dari 0,03 mm cukup untuk menghabiskan seluruh celah potong sisi (clearance) pada pelat tipis 0,5 mm dan memicu benturan punch-die. [S-2] [S-6] <strong>Latihan:</strong> Sebutkan 3 keuntungan menggunakan 4-post die set dengan ball-cage dibanding 2-post plain bushing pada press kecepatan tinggi. [S-2]</p>
  <h4>Batas Cakupan</h4><p>Arsitektur mekanis die set; detail baut dan klem meja standar merujuk katalog pemasok.</p>
  <h4>Keterkaitan</h4><p>Menjadi rumah bagi seluruh elemen potong di Bab 6.B–6.F.</p>
  <h4>Kesalahan umum</h4><p>Menghemat biaya dengan memakai 2-post die set ringan untuk die progresif panjang bermuatan tidak simetris.</p>
  </details>
  <details>
  <summary><h3>B. Desain Punch Piercing: Kekuatan Tekuk (Buckling) dan Rasio d/t</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada mencegah patahnya punch langsing saat menembus pelat logam yang keras atau tebal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah patahnya punch langsing saat menembus pelat logam yang keras atau tebal.</p>
  <h4>Poin bahasan</h4><p>Batas rasio diameter lubang terhadap ketebalan (umumnya d/t ≥ 1,0 untuk baja lunak konvensional), evaluasi Euler buckling, serta penggunaan punch berundak/bushing penopang (quill).</p>
  <h4>Definisi &amp; notasi</h4><p>Aspect ratio (d/t); Euler buckling; punch body; quill/guide bushing.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi tegangan tekan punch: σ_p = F_p / A_p harus di bawah tegangan tekan izin baja perkakas, dan cek kelangsingan L_punch/d.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Melubangi diameter 3 mm pada baja lunak tebal 4 mm (d/t = 0,75) berisiko tinggi mematahkan punch standar sehingga memerlukan panduan quill penuh atau alternatif pengeboran. [S-1] [S-2] <strong>Latihan:</strong> Hitung rasio d/t dan nilai risiko patah punch untuk melubangi Ø4 mm pada pelat baja tahan karat 3 mm. [S-1]</p>
  <h4>Batas Cakupan</h4><p>Pemeriksaan mekanika kekuatan punch; pemilihan baja perkakas dibahas pada Bab 13.</p>
  <h4>Keterkaitan</h4><p>Menentukan apakah desain komponen layak dipiercing atau harus dibor.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan punch panjang tanpa penopang langsung memotong baja tebal tanpa mengecek batas rasio d/t.</p>
  </details>
  <details>
  <summary><h3>C. Pelat Stripper: Fixed Stripper versus Spring-Loaded Stripper</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada memilih sistem pelepas lembaran yang tepat sesuai ketebalan bahan dan tingkat kerataan produk yang diminta.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih sistem pelepas lembaran yang tepat sesuai ketebalan bahan dan tingkat kerataan produk yang diminta.</p>
  <h4>Poin bahasan</h4><p>Fixed (channel) stripper (sederhana, kaku, cocok pelat sedang-tebal) vs spring-loaded pressure pad stripper (menekan rata lembaran tipis selama pemotongan sehingga rollover berkurang dan kerataan terjaga).</p>
  <h4>Definisi &amp; notasi</h4><p>Fixed stripper; spring-loaded stripper; hold-down force; urethane/gas spring.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan stripper pegas memberikan tekanan pra-jepit merata sebelum mata potong punch menyentuh permukaan lembaran.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada pemotongan blank tipis presisi, spring-loaded stripper menahan pelat rata sekaligus berperan sebagai panduan dekat ujung punch sehingga mencegah defleksi. [S-2] [S-6] <strong>Latihan:</strong> Pilih jenis stripper terbaik untuk: (a) blanking baja lunak tebal 4 mm toleransi lebar, dan (b) piercing presisi lembaran tembaga tipis 0,3 mm. [S-2]</p>
  <h4>Batas Cakupan</h4><p>Konstruksi pelat pelepas; perhitungan gaya lepas merujuk Bab 4.B.</p>
  <h4>Keterkaitan</h4><p>Mendukung kualitas kerataan produk pada Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Memakai fixed stripper berjarak bebas longgar pada lembaran tipis sehingga strip melengkung dan bergeser saat punch turun.</p>
  </details>
  <details>
  <summary><h3>D. Sistem Pilot Pin dan Stopper Pengatur Pitch</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada menjamin posisi lubang dan kontur tetap sejajar akurat dari satu langkah ke langkah berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjamin posisi lubang dan kontur tetap sejajar akurat dari satu langkah ke langkah berikutnya.</p>
  <h4>Poin bahasan</h4><p>Penggunaan stopper awal (finger stop) untuk strip manual, trigger stop, dan pilot pin berbentuk peluru (bullet nose) untuk menyempurnakan posisi sebelum punch memotong.</p>
  <h4>Definisi &amp; notasi</h4><p>Pilot pin; pitch accuracy; progression; indirect vs direct pilot.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rancang diameter pilot sedikit lebih kecil (0,02–0,05 mm) dari lubang acuan agar masuk mulus tanpa menggores tepi lubang atau mengunci strip.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada die progresif, pitch feeder memiliki toleransi mekanis sehingga pilot pin mengoreksi posisi akhir hingga ketepatan ±0,02 mm sebelum operasi berikutnya memotong. [S-2] <strong>Latihan:</strong> Jelaskan mengapa dua buah pilot pin (awal dan akhir) selalu lebih baik daripada satu pilot tunggal dalam menjaga sudut orientasi strip. [S-2]</p>
  <h4>Batas Cakupan</h4><p>Sistem pengarah posisi; integrasi sensor miss-feed dibahas pada Bab 11.</p>
  <h4>Keterkaitan</h4><p>Menentukan toleransi jarak antar-lubang lintas stasiun (Bab 7).</p>
  <h4>Kesalahan umum</h4><p>Membuat panjang ujung pilot sama panjang dengan punch potong sehingga strip belum lurus sempurna saat pisau mulai memotong.</p>
  </details>
  <details>
  <summary><h3>E. Die Block, Insert Modular, dan Backing Plate</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada mempermudah perawatan cepat dan menekan biaya penggantian ketika salah satu tepi potong rusak atau retak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mempermudah perawatan cepat dan menekan biaya penggantian ketika salah satu tepi potong rusak atau retak.</p>
  <h4>Poin bahasan</h4><p>Perbedaan blok die tunggal (solid block) vs insert modular yang dapat dilepas; fungsi pelat pendukung keras (backing plate) untuk mencegah kepala punch menenggelamkan sepatu die lunak.</p>
  <h4>Definisi &amp; notasi</h4><p>Modular insert; backing plate; button die; dowel pin.</p>
  <h4>Rumus &amp; prosedur</h4><p>Letakkan backing plate keras di belakang dasar kepala punch berdiameter kecil agar tekanan tumpu tinggi tidak merusak sepatu die berbahan baja karbon lunak.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pemakaian button die standar katalog pada lubang piercing memungkinkan penggantian dalam hitungan menit tanpa perlu membongkar dan menggerinda ulang seluruh blok die besar. [S-2] [S-6] <strong>Latihan:</strong> Sebutkan dua alasan teknis mengapa button die modular lebih ekonomis untuk lini stamping volume tinggi dibanding lubang potong langsung di blok solid. [S-2]</p>
  <h4>Batas Cakupan</h4><p>Desain mekanis modularitas die; rincian toleransi dowel pin merujuk standar pabrik.</p>
  <h4>Keterkaitan</h4><p>Menekan waktu henti perawatan perkakas pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Memasang kepala punch kecil langsung menekan pelat sepatu die lunak sehingga lama-kelamaan muncul cekungan dan posisi ketinggian punch turun.</p>
  </details>
  <details>
  <summary><h3>F. Perhitungan Pusat Tekanan (Center of Pressure) Die</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada menghindari momen lentur dan kemiringan ram press saat kontur pemotongan tidak simetris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari momen lentur dan kemiringan ram press saat kontur pemotongan tidak simetris.</p>
  <h4>Poin bahasan</h4><p>Metode momen statika untuk mencari titik berat seluruh garis keliling potong L_i terhadap sumbu X dan Y guna mensejajarkan tangkai/pusat die dengan sumbu ram press.</p>
  <h4>Definisi &amp; notasi</h4><p>Center of Pressure (CoP); x_c = Σ(L_i·x_i) / ΣL_i; y_c = Σ(L_i·y_i) / ΣL_i.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika seluruh operasi memiliki ketebalan dan material sama, pembobotan gaya cukup menggunakan panjang garis potong L_i masing-masing fitur.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Jika satu lubang besar di kiri memiliki keliling 200 mm dan dua lubang kecil di kanan total 100 mm, CoP bergeser dua kali lebih dekat ke sisi kiri dan wajib ditempatkan tepat di tengah ram. (misal L1 = 100 mm di x = 0 mm dan L2 = 300 mm di x = 40 mm menghasilkan x_c = 30 mm) [S-1] [S-2] <strong>Latihan:</strong> Tentukan koordinat x_c pusat tekanan untuk tiga lubang pada satu baris: x=0 (L=100 mm), x=50 mm (L=150 mm), dan x=120 mm (L=50 mm). [S-1]</p>
  <h4>Batas Cakupan</h4><p>Perhitungan statika bidang 2D sederhana.</p>
  <h4>Keterkaitan</h4><p>Melindungi guide post die dan ram mesin press dari beban eksentris.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan sumbu geometric die di tengah pelat sepatu tanpa memeriksa apakah distribusi keliling potongnya simetris atau timpang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Toleransi Geometri, Akurasi Dimensi, dan Standar DIN 6930-2</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerjemahkan standar toleransi stamping umum DIN 6930-2 [S-4] dan prinsip VDI 2906 [S-3] ke dalam inspeksi produksi yang dapat disepakati bersama pelanggan.</p>
  <details>
  <summary><h3>A. Empat Kelas Ketelitian DIN 6930-2: f, m, g, dan sg</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada memilih kelas toleransi umum yang realistis terhadap proses stamping dan ketebalan pelat baja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih kelas toleransi umum yang realistis terhadap proses stamping dan ketebalan pelat baja.</p>
  <h4>Poin bahasan</h4><p>Pengenalan grade f (fine), m (medium), g (coarse), dan sg (very coarse) pada DIN 6930-2 [S-4], serta perbedaannya dengan ISO 2768 yang tidak membedakan ketebalan pelat.</p>
  <h4>Definisi &amp; notasi</h4><p>DIN 6930-2 [S-4]; accuracy grades f/m/g/sg; general tolerance.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan dokumen gambar kerja menyebutkan secara eksplisit standar toleransi umum (misal 'DIN 6930-2 m') dan apakah dimensi diukur sebelum atau sesudah pelapisan cat/coating.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Berbeda dari ISO 2768-1 m yang menetapkan rentang tetap tanpa peduli ketebalan, DIN 6930-2 m menyesuaikan kelonggaran toleransi berdasarkan apakah pelat tebal 0,5 mm atau 6,0 mm. [S-4] <strong>Latihan:</strong> Jelaskan mengapa menyalin toleransi ketat permesinan CNC (±0,02 mm) ke seluruh fitur bracket stamping standar akan menaikkan biaya perkakas secara tidak perlu. [S-4]</p>
  <h4>Batas Cakupan</h4><p>Fokus pada toleransi pemotongan datar dan stamping baja; fineblanking merujuk standar VDI 3345/2906-5 [S-3] [S-4].</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar penerimaan produk QC pada Bab 7.B–7.E.</p>
  <h4>Kesalahan umum</h4><p>Menentukan batas ±0,05 mm untuk komponen yang kemudian dilapisi powder coating 80 µm tanpa mencantumkan 'ukuran sebelum cat'.</p>
  </details>
  <details>
  <summary><h3>B. Pengukuran Diameter Lubang dan Profil Blank di Zona Burnish</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada menyeragamkan metode inspeksi agar pemasok dan pelanggan tidak berselisih akibat bentuk miring zona fracture.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyeragamkan metode inspeksi agar pemasok dan pelanggan tidak berselisih akibat bentuk miring zona fracture.</p>
  <h4>Poin bahasan</h4><p>Sesuai aturan DIN 6930-2 dan praktik stamping, dimensi fitur potong berlaku pada zona burnish (cut band), bukan pada sisi rollover maupun tepi tajam burr.</p>
  <h4>Definisi &amp; notasi</h4><p>Cut band / burnish zone; gauge pin; optical comparator; CMM.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan kaliper dengan rahang sejajar penuh di area burnish atau pin go/no-go terkalibrasi dari sisi punch masuk untuk inspeksi cepat lini produksi.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Jika lubang Ø6,00 mm diukur dari sisi keluar punch (sisi fracture miring), alat ukur dapat membaca Ø6,20 mm padahal zona burnish efektif tepat Ø6,02 mm. [S-3] [S-4] <strong>Latihan:</strong> Susun instruksi kerja inspeksi singkat 4 langkah bagi operator QC untuk memeriksa diameter lubang hasil piercing dan tinggi burr secara konsisten. [S-3] [S-4]</p>
  <h4>Batas Cakupan</h4><p>Metode ukur praktis; analisis ketidakpastian kalibrasi dibahas pada rumpun Metrologi.</p>
  <h4>Keterkaitan</h4><p>Melengkapi teori zona potong VDI 2906 pada Bab 1.C.</p>
  <h4>Kesalahan umum</h4><p>Menolak lot produk yang baik akibat mengukur dengan ujung rahang kaliper pada area burr atau kemiringan fracture.</p>
  </details>
  <details>
  <summary><h3>C. Akurasi Jarak Antar-Lubang (Same Station vs Cross Station)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada memahami mengapa jarak antar-lubang yang dibuat satu stasiun jauh lebih akurat daripada lintas stasiun progresif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami mengapa jarak antar-lubang yang dibuat satu stasiun jauh lebih akurat daripada lintas stasiun progresif.</p>
  <h4>Poin bahasan</h4><p>Posisi lubang satu stasiun terkunci oleh akurasi blok baja hasil wire-EDM (±0,025–0,05 mm), sedangkan lintas stasiun dipengaruhi pergeseran feeder, celah pilot, dan kelenturan strip.</p>
  <h4>Definisi &amp; notasi</h4><p>Same-station feature; cross-station progression; datum alignment.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu letakkan lubang-lubang referensi yang saling menuntut posisi ketat (misalnya koaksialitas atau pasangan dowel) di dalam satu stasiun potong yang sama.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Lubang baut yang dibuat bersamaan dalam satu pukulan mampu mempertahankan toleransi jarak ±0,05 mm sepanjang ratusan ribu langkah tanpa terpengaruh selip feeder. [S-2] [S-4] <strong>Latihan:</strong> Berikan satu contoh revisi urutan stasiun progressive die untuk meningkatkan akurasi jarak dua lubang kritis dari ±0,20 mm menjadi ±0,05 mm. [S-2]</p>
  <h4>Batas Cakupan</h4><p>Toleransi posisi fitur datar; dimensi melewati garis tekuk dibahas di Buku 39.</p>
  <h4>Keterkaitan</h4><p>Memengaruhi keputusan pemilihan compound die (Bab 9) dibanding progressive die (Bab 11).</p>
  <h4>Kesalahan umum</h4><p>Memisahkan lubang acuan dan lubang pasangan ke dua stasiun terpisah yang terpaut 6 langkah feeder.</p>
  </details>
  <details>
  <summary><h3>D. Koaksialitas, Simetri, dan Kerataan (Flatness) Blank</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada mengontrol bentuk geometri pelat potong untuk mencegah gangguan saat perakitan atau pengelasan otomatis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengontrol bentuk geometri pelat potong untuk mencegah gangguan saat perakitan atau pengelasan otomatis.</p>
  <h4>Poin bahasan</h4><p>Pengertian koaksialitas lubang dalam-luar ring/flange, simetri takik, serta tipikal kerataan stamping standar (~0,005 mm/mm) yang dapat diperketat lewat stasiun planishing/leveling.</p>
  <h4>Definisi &amp; notasi</h4><p>Coaxiality; symmetry; flatness (mm/mm); planishing.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa kerataan di atas meja granit dengan feeler gauge setelah memastikan sisa burr di sisi bawah tidak mengangkat pelat.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pelat bracket panjang 200 mm hasil blanking biasa umumnya memiliki kelonggaran kerataan sekitar 200 × 0,005 = 1,0 mm, atau 0,4–0,6 mm bila melewati stasiun perataan (planishing). [S-4] <strong>Latihan:</strong> Jelaskan mengapa compound die menghasilkan koaksialitas diameter luar-dalam jauh lebih baik dibanding proses blanking lalu piercing terpisah. [S-1] [S-4]</p>
  <h4>Batas Cakupan</h4><p>Geometri toleransi umum stamping [S-4].</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar evaluasi cacat pelintiran Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Memeriksa flatness di atas pelat baja yang masih memiliki burr tinggi di tepi sehingga pembacaan feeler gauge membesar semu.</p>
  </details>
  <details>
  <summary><h3>E. Dokumentasi Gambar Kerja dan Notasi Kualitas Tepi VDI 2906</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada menuliskan syarat mutu tepi secara kuantitatif di gambar teknik agar tidak muncul tafsir subjektif 'bebas burr'.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menuliskan syarat mutu tepi secara kuantitatif di gambar teknik agar tidak muncul tafsir subjektif 'bebas burr'.</p>
  <h4>Poin bahasan</h4><p>Notasi baku pada gambar: persentase minimum burnish, tinggi maksimum burr (misal h_G ≤ 0,08 mm), arah burr (burr-side up/down) yang diizinkan untuk keselamatan perakitan.</p>
  <h4>Definisi &amp; notasi</h4><p>Drawing callout; max burr height; burr orientation; VDI 2906 notation [S-3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Ganti kalimat kabur 'deburr semua sisi' dengan nilai terukur seperti 'tinggi burr maks 0,05 mm pada seluruh tepi kontak pengguna'.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada produksi fineblanking menurut VDI 2906-5, notasi '100/90' berarti seluruh ketebalan ditargetkan licin namun chipping/burr cekung diizinkan hingga mengurangi zona efektif ke minimum 90%. [S-3] <strong>Latihan:</strong> Tulis ulang instruksi gambar 'tepi harus halus dan tanpa duri' menjadi 3 spesifikasi kuantitatif yang dapat diinspeksi QC secara objektif. [S-3] [S-4]</p>
  <h4>Batas Cakupan</h4><p>Standar komunikasi gambar teknik; detail GD&amp;T penuh berada di rumpun Metrologi.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan harapan pelanggan dengan kontrol perawatan die (Bab 14).</p>
  <h4>Kesalahan umum</h4><p>Menuntut nol mikron burr di seluruh sisi tanpa menyadari hal tersebut memaksa proses deburring tambahan yang menggandakan harga komponen.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Cacat Pemotongan Geser, Analisis Akar Masalah, dan Solusi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan panduan diagnostik lapangan terhadap cacat paling umum pada operasi blanking, piercing, dan shearing beserta tindakan perbaikannya.</p>
  <details>
  <summary><h3>A. Burr Berlebihan dan Pertumbuhannya Seiring Umur Die</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada mengidentifikasi dan mengendalikan penyebab utama cacat burr tinggi baik akibat keausan tepi maupun salah celah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi dan mengendalikan penyebab utama cacat burr tinggi baik akibat keausan tepi maupun salah celah.</p>
  <h4>Poin bahasan</h4><p>Dua penyebab dominan: (1) tepi potong punch/die tumpul (radius aus membesar), (2) celah punch-die terlalu lebar atau tidak merata (misalignment) sehingga satu sisi ber-burr tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>Edge burr; uneven burr (offset); tool dulling; regrinding interval.</p>
  <h4>Rumus &amp; prosedur</h4><p>Amati keliling lubang: bila burr tinggi merata 360°, periksa ketajaman mata potong atau celah global; bila burr hanya tinggi pada satu sisi saja, segera periksa keselarasan (alignment) atau defleksi guide post.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Saat punch telah mencapai 80.000 pukulan pada baja karbon, burr merata naik dari 0,03 mm ke 0,12 mm; penggerindaan ulang tipis 0,15 mm mengembalikan burr kembali ke 0,03 mm. [S-2] [S-3] <strong>Latihan:</strong> Diagnosa penyebab dari temuan berikut: sebuah lubang bundar Ø20 mm memiliki burr 0,15 mm di sisi jam 3 dan hampir 0 mm di sisi jam 9. [S-2] [S-3]</p>
  <h4>Batas Cakupan</h4><p>Analisis akar masalah cacat tepi; jadwal regrinding dibahas pada Bab 14.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan pengetahuan celah (Bab 3) dan standar VDI 2906 (Bab 7).</p>
  <h4>Kesalahan umum</h4><p>Langsung menggerinda ulang punch ketika masalah sebenarnya adalah ketidaksejajaran pasangan die block di meja press.</p>
  </details>
  <details>
  <summary><h3>B. Slug Pulling dan Bahaya Double Hit</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada mencegah sisa potongan lubang tertarik kembali ke atas bersama punch dan tertindas pada pukulan berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah sisa potongan lubang tertarik kembali ke atas bersama punch dan tertindas pada pukulan berikutnya.</p>
  <h4>Poin bahasan</h4><p>Mekanisme terjadinya slug pulling: vakum di bawah muka datar punch, lengketan oli berlebih, sisa magnetisasi punch, atau celah potong yang terlalu lebar.</p>
  <h4>Definisi &amp; notasi</h4><p>Slug pulling; double hit; ejector pin; demagnetization; shear ground punch.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan satu atau kombinasi solusi terbukti: pasang pin pendorong (spring-loaded ejector pin) di tengah punch, beri sudut kemiringan ringan pada muka punch, atau demagnetisasi punch secara berkala.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Satu slug tipis yang tertarik naik dan terjatuh miring di atas pelat baru dapat menyebabkan penyok produk sekaligus mematahkan punch berdiameter kecil dalam sekejap. [S-2] [S-6] <strong>Latihan:</strong> Sebutkan 4 penyebab fisik slug pulling dan masing-masing 1 tindakan pencegahan mekanisnya. [S-2]</p>
  <h4>Batas Cakupan</h4><p>Cacat kritis keselamatan perkakas pada operasi piercing.</p>
  <h4>Keterkaitan</h4><p>Menunjang keandalan produksi tanpa henti di progressive die Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengolesi minyak pelumas terlalu kental di bawah punch saat memotong lembaran tipis yang justru memperkuat daya isap vakum slug.</p>
  </details>
  <details>
  <summary><h3>C. Sobek Tepi, Retak Mikro, dan Secondary Shear</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada menangani cacat permukaan dinding potong yang menurunkan kekuatan lelah komponen otomotif maupun struktural.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menangani cacat permukaan dinding potong yang menurunkan kekuatan lelah komponen otomotif maupun struktural.</p>
  <h4>Poin bahasan</h4><p>Terjadinya retak mikro akibat celah tidak pas pada baja kekuatan tinggi (AHSS), sudut potong tumpul, atau patah getas sekunder saat tekanan tepi terlalu besar.</p>
  <h4>Definisi &amp; notasi</h4><p>Edge cracking; secondary shear; fatigue crack initiation; sheared-edge ductility.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi apakah celah berada dalam jendela optimal untuk grade material AHSS (sering kali lebih lebar, 10–15% t, dibandingkan baja lunak 5–7% t) dan periksa kehalusan permukaan dinding punch.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Tepi potong dengan retak mikro akibat celah salah akan mudah sobek ketika lubang kemudian dibentangkan (hole expansion/flanging) pada komponen sasis. [S-2] [S-3] <strong>Latihan:</strong> Jelaskan mengapa celah die untuk baja kekuatan tinggi (AHSS) umumnya perlu diatur lebih lebar dibanding baja lunak biasa. [S-2]</p>
  <h4>Batas Cakupan</h4><p>Fokus pada cacat mekanis tepi; metalurgi mikrostruktur baja AHSS dibahas di cabang Material.</p>
  <h4>Keterkaitan</h4><p>Menjadi masukan penting sebelum proses pembentukan lanjutan di Buku 37 &amp; 39.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan ulang resep celah 5% t milik baja lunak pada baja 780 MPa yang memicu keretakan dan keausan die cepat.</p>
  </details>
  <details>
  <summary><h3>D. Deformasi Blank (Dishing/Bowing) dan Goresan Permukaan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada menghilangkan cacat bentuk dan kosmetik pada komponen penutup atau elektronik yang tampak dari luar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghilangkan cacat bentuk dan kosmetik pada komponen penutup atau elektronik yang tampak dari luar.</p>
  <h4>Poin bahasan</h4><p>Dishing (cekung di tengah blank) akibat kurangnya gaya tekan counter-pad/pressure pad atau shear angle berlebihan; goresan akibat serpihan logam kecil di permukaan die/feeder.</p>
  <h4>Definisi &amp; notasi</h4><p>Dishing; bowing; surface scratching; pressure pad; blow-off nozzle.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan pembersihan tiupan udara (air blast) terjadwal dan inspeksi kebersihan rel strip setiap pergantian koil guna menghindari penempelan serpihan tipis.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Penambahan counter-pad yang menekan blank rata dari bawah selama proses blanking mampu memangkas cacat dishing pada pelat tipis dari 0,5 mm menjadi di bawah 0,08 mm. [S-2] [S-6] <strong>Latihan:</strong> Sebutkan 3 tindakan operasional cepat untuk menghilangkan goresan kosmetik pada blanking lembaran aluminium mengilap. [S-2]</p>
  <h4>Batas Cakupan</h4><p>Pengendalian mutu kosmetik dan bentuk datar.</p>
  <h4>Keterkaitan</h4><p>Menopang kelancaran proses perakitan otomatis berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan tekanan balik gravitasi saja saat memotong blank berdiameter lebar dan tipis.</p>
  </details>
  <details>
  <summary><h3>E. Proses Deburring Pasca-Potong Bila Diperlukan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada memilih metode penghilangan burr yang paling ekonomis jika standar produk melebihi kemampuan blanking biasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih metode penghilangan burr yang paling ekonomis jika standar produk melebihi kemampuan blanking biasa.</p>
  <h4>Poin bahasan</h4><p>Perbandingan vibratory tumbling, brushing/wide-belt sanding, thermal/chemical deburring, dan manual file untuk batch kecil; biaya tambahan dan dampaknya terhadap dimensi.</p>
  <h4>Definisi &amp; notasi</h4><p>Vibratory tumbling; abrasive brushing; edge radiusing; deburring cost.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan deburring massal hanya sebagai pelengkap bila optimasi celah dan jadwal asah die belum cukup memenuhi syarat tepi tumpul aman.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pemasukan bracket baja hasil blanking ke mesin tumbling keramik selama 45 menit mampu menumpulkan seluruh tepi tajam sekaligus menghapus burr tipis secara merata. [S-1] [S-6] <strong>Latihan:</strong> Pilih metode deburring terbaik untuk: (a) 10.000 pcs ring kecil/jam, (b) pelat datar besar berlapis galvanis, dan (c) 20 pcs komponen kustom tebal. [S-6]</p>
  <h4>Batas Cakupan</h4><p>Pengenalan proses sekunder deburring; tidak membahas desain kimia media abrasif.</p>
  <h4>Keterkaitan</h4><p>Menjadi penyeimbang keputusan biaya terhadap fineblanking (Bab 12).</p>
  <h4>Kesalahan umum</h4><p>Membiarkan deburring manual menjadi rutinitas permanen tanpa pernah memperbaiki celah atau ketajaman die yang sudah rusak.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Single-Stage Die, Compound Die, dan Transfer Die</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan arsitektur perkakas pemotong non-progresif agar pemilihan jenis die tepat guna terhadap volume, akurasi, dan fleksibilitas produksi.</p>
  <details>
  <summary><h3>A. Single-Stage (Line) Die untuk Volume Rendah-Menengah</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada memahami keunggulan kesederhanaan, biaya awal murah, dan kemudahan perbaikan dari die satu tahap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami keunggulan kesederhanaan, biaya awal murah, dan kemudahan perbaikan dari die satu tahap.</p>
  <h4>Poin bahasan</h4><p>Satu die hanya melakukan satu operasi (blanking ATAU piercing); pemindahan komponen antar-press dilakukan manual atau robot ringan; waktu siklus lebih lambat.</p>
  <h4>Definisi &amp; notasi</h4><p>Single-stage die; line die; lower tooling cost; WIP between presses.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih single-stage die ketika volume tahunan rendah, ukuran bagian sangat besar, atau anggaran perkakas awal terbatas.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pembuatan pelat tebal 6 mm dalam jumlah 3.000 pcs/tahun lebih masuk akal memakai single-stage piercing dan blanking terpisah dibanding membangun die progresif mahal. [S-1] [S-2] <strong>Latihan:</strong> Sebutkan 2 kelebihan dan 2 kelemahan penggunaan jalur beberapa single-stage die dibanding satu progressive die. [S-1]</p>
  <h4>Batas Cakupan</h4><p>Arsitektur dasar perkakas; progressive die dibahas khusus di Bab 11.</p>
  <h4>Keterkaitan</h4><p>Melengkapi keputusan pemilihan jenis die di Bab 9.B–9.D.</p>
  <h4>Kesalahan umum</h4><p>Menumpuk persediaan WIP terlalu banyak di antara press line die tanpa pengendalian jadwal.</p>
  </details>
  <details>
  <summary><h3>B. Compound Die: Blanking dan Piercing dalam Satu Langkah</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada memanfaatkan keunggulan akurasi koaksialitas dan kerataan tinggi ketika kontur luar dan lubang dalam dipotong bersamaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memanfaatkan keunggulan akurasi koaksialitas dan kerataan tinggi ketika kontur luar dan lubang dalam dipotong bersamaan.</p>
  <h4>Poin bahasan</h4><p>Posisi terbalik (inverted die): punch blanking sekaligus bertindak sebagai lubang die piercing di bagian dalam; seluruh fitur selesai dalam satu hentakan.</p>
  <h4>Definisi &amp; notasi</h4><p>Compound die; inverted construction; concentricity; ejector pad.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan compound die apabila komponen berbentuk datar dan menuntut kesepusatan luar-dalam sangat ketat (seperti ring presisi, pelat rotor/stator, atau gasket logam).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada produksi washer atau pelat kopling berpresisi tinggi, compound die menjamin sumbu lubang tepat di tengah lingkaran luar karena tidak ada pergeseran strip di antara dua operasi. [S-1] [S-2] <strong>Latihan:</strong> Jelaskan mengapa compound die umumnya menghasilkan blank lebih rata dibanding pemotongan berurutan pada dua stasiun berbeda. [S-2]</p>
  <h4>Batas Cakupan</h4><p>Umumnya terbatas untuk operasi pemotongan datar tanpa pembentukan dalam.</p>
  <h4>Keterkaitan</h4><p>Menjawab kebutuhan toleransi koaksialitas ketat DIN 6930-2 (Bab 7.D).</p>
  <h4>Kesalahan umum</h4><p>Membuat dinding antara lubang luar-dalam pada punch gabungan terlalu tipis sehingga cepat retak akibat perlakuan panas.</p>
  </details>
  <details>
  <summary><h3>C. Transfer Die untuk Komponen Besar dan Multi-Tahap</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada memahami pemindahan blank terpisah antar-stasiun memakai jari mekanis/robot tanpa terikat sabuk strip.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami pemindahan blank terpisah antar-stasiun memakai jari mekanis/robot tanpa terikat sabuk strip.</p>
  <h4>Poin bahasan</h4><p>Keunggulan efisiensi bahan (tidak butuh carrier web), cocok untuk komponen besar atau bentuk kompleks yang telah dipotong blank-nya terlebih dahulu.</p>
  <h4>Definisi &amp; notasi</h4><p>Transfer system; finger gripper; blank-fed line; material savings.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pertimbangkan transfer die ketika komponen berdimensi besar dan tebal di mana mengangkut seluruh strip koil di dalam die progresif menjadi tidak efisien.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada panel struktural otomotif besar, blank dipotong di stasiun awal lalu dipindahkan jari transfer melewati pemangkasan (trimming), pelubangan miring (cam piercing), dan pembentukan. [S-2] <strong>Latihan:</strong> Bandingkan kebutuhan carrier scrap antara progressive die dan transfer die untuk komponen pelat berukuran besar. [S-2]</p>
  <h4>Batas Cakupan</h4><p>Konsep dasar transfer; mekanisme robotik servo dibahas pada cabang Mekatronika.</p>
  <h4>Keterkaitan</h4><p>Terhubung dengan studi kasus komponen otomotif di Buku 40.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kerumitan dan biaya pemeliharaan jari transfer mekanis serta sensor benturan.</p>
  </details>
  <details>
  <summary><h3>D. Cam Die untuk Pelubangan Samping (Side Piercing)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada melakukan pemotongan lubang atau pemangkasan pada dinding vertikal atau bersudut setelah lembaran dibentuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melakukan pemotongan lubang atau pemangkasan pada dinding vertikal atau bersudut setelah lembaran dibentuk.</p>
  <h4>Poin bahasan</h4><p>Konversi gerakan vertikal ram press menjadi gerakan horizontal/miring memakai pasangan wedge driver dan slider cam; pemulihan dengan pegas/gas spring.</p>
  <h4>Definisi &amp; notasi</h4><p>Cam unit / aerial cam; wedge driver; return spring; side piercing.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan sudut wedge cam dirancang aman (umumnya 30°–45°) agar gaya tekan tidak mengunci (self-locking) dan permukaan geser terlumasi baik.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pembuatan lubang baut pemasangan di sisi dinding vertikal dudukan lampu mobil dilakukan menggunakan cam die miring sehingga tidak perlu memindah komponen ke mesin bor terpisah. [S-2] [S-6] <strong>Latihan:</strong> Jelaskan fungsi return spring atau gas spring pada cam unit serta risiko bila pegas tersebut lemah atau patah di tengah produksi. [S-2]</p>
  <h4>Batas Cakupan</h4><p>Aplikasi samping pada die trimming/piercing sekunder.</p>
  <h4>Keterkaitan</h4><p>Banyak dipakai setelah proses bending/deep drawing (Buku 37).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan sudut driver cam terlalu curam sehingga keausan slider dan risiko macet meningkat tajam.</p>
  </details>
  <details>
  <summary><h3>E. Matriks Pemilihan Jenis Die (Volume vs Kompleksitas vs Akurasi)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada menyediakan alat keputusan cepat guna memilih jenis perkakas pemotong paling ekonomis sejak tahap penawaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyediakan alat keputusan cepat guna memilih jenis perkakas pemotong paling ekonomis sejak tahap penawaran.</p>
  <h4>Poin bahasan</h4><p>Perbandingan 4 parameter (biaya die, pemanfaatan bahan, akurasi posisi, kecepatan SPM) di antara single-stage, compound, progressive, dan transfer die.</p>
  <h4>Definisi &amp; notasi</h4><p>Tooling selection matrix; ROI tooling; SPM target.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dari target volume tahunan dan toleransi posisi paling ketat pada gambar kerja untuk menyaring jenis die yang layak.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Komponen datar berdiameter 40 mm dengan 1 lubang tengah presisi bervolume 200.000 pcs/tahun paling tepat memakai compound die; komponen braket kecil multi-tekuk bervolume 1 juta pcs/tahun unggul di progressive die. [S-1] [S-2] <strong>Latihan:</strong> Pilih jenis die paling rasional untuk 3 produk berbeda (volume 2.000 pcs, 150.000 pcs datar konsentris, dan 2 juta pcs braket kecil multi-lubang). [S-2]</p>
  <h4>Batas Cakupan</h4><p>Kerangka pemilihan arsitektur perkakas.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan menuju tata letak strip (Bab 10) dan progressive die (Bab 11).</p>
  <h4>Kesalahan umum</h4><p>Memilih progressive die otomatis hanya karena tampak canggih padahal volume tahunan belum cukup menutup investasi perkakas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Tata Letak Strip (Strip Layout) dan Pemanfaatan Bahan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas strategi penyusunan kontur blank pada pita koil (strip) untuk memaksimalkan rendemen material, menjaga kekuatan jembatan sisa (web/scrap bridge), serta menyelaraskan arah serat gulungan.</p>
  <details>
  <summary><h3>A. Prinsip Dasar Strip Layout: Satu Baris, Ganda, dan Tersarang (Nesting)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada memilih susunan geometris blank di atas strip sesuai bentuk kontur luar dan kapasitas lebar mesin press.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih susunan geometris blank di atas strip sesuai bentuk kontur luar dan kapasitas lebar mesin press.</p>
  <h4>Poin bahasan</h4><p>Susunan single-row lurus, single-row miring (rotated), double-row berlawanan arah (opposed/staggered), serta cut-off tanpa scrap samping (scrapless layout).</p>
  <h4>Definisi &amp; notasi</h4><p>Pitch atau feed advance (F_p atau A); lebar strip (W); jembatan tepi (edge scrap, B); jembatan antar-blank (bridge, C).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung rendemen material dengan rumus eta_m = (n * A_blank) / (W * A) * 100%, dengan n adalah jumlah blank per langkah (stroke) dan A_blank luas satu blank. Periksa juga lebar strip minimum W = L_proj + 2B.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk blank lingkaran diameter 40 mm pada tebal 1,5 mm, susunan dua baris staggered dengan B = 2,5 mm dan C = 2,0 mm menaikkan efisiensi material dari 66,5% (pi*20^2 / (45*42)) menjadi sekitar 73,5% pada susunan double-row staggered 60 derajat dibanding single-row lurus. [S-1] [S-2] <strong>Latihan:</strong> Hitung lebar strip W, pitch A, dan efisiensi material eta_m untuk washer diameter luar 50 mm, diameter dalam 25 mm, tebal 2,0 mm pada susunan single-row lurus dan double-row 60 derajat. [S-1]</p>
  <h4>Batas Cakupan</h4><p>Fokus pada geometri 2D datar sebelum penambahan stasiun tekuk 3D pada progressive die.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan pemilihan arsitektur die di Bab 9 menuju perhitungan biaya material dan pilot di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Merapatkan jarak bridge C di bawah tebal lembaran sehingga pita scrap putus dan menarik blank ke dalam rongga die.</p>
  </details>
  <details>
  <summary><h3>B. Aturan Empiris Jembatan Scrap (Bridge) dan Tepi (Edge Margin)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada menetapkan lebar minimum jembatan antar-potongan agar pita sisa tetap kaku saat ditarik melalui stasiun pemotongan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan lebar minimum jembatan antar-potongan agar pita sisa tetap kaku saat ditarik melalui stasiun pemotongan.</p>
  <h4>Poin bahasan</h4><p>Pengaruh tebal lembaran t, panjang tepi sejajar, jenis material (baja lunak vs aluminium vs baja tahan karat), serta beban hentak penarikan pita oleh feeder.</p>
  <h4>Definisi &amp; notasi</h4><p>Minimum bridge C_min sebagai fungsi t; edge margin B_min terhadap tepi koil yang tidak selalu rata (camber/burr tepi koil).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan acuan praktis: untuk t ≤ 0,8 mm ambil C_min sekitar 0,8–1,0 mm; untuk t antara 0,8–3,0 mm ambil C_min ≈ 1,0 t hingga 1,25 t; untuk t di atas 3,0 mm ambil 1,0 t ditambah 0,5 mm. Ambil B_min sedikit lebih besar daripada C_min (sekitar 1,25–1,5 t) bila tepi koil berfluktuasi.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada koil baja SPCC tebal 1,6 mm untuk braket sakelar, penggunaan C = 2,0 mm dan B = 2,4 mm mencegah sobeknya strip saat kecepatan press dinaikkan ke 120 spm. [S-1] [S-2] <strong>Latihan:</strong> Tentukan C_min dan B_min untuk strip aluminium 5052 tebal 2,0 mm dengan lebar kontur sejajar 35 mm, serta jelaskan mengapa sudut runcing butuh margin ekstra. [S-2]</p>
  <h4>Batas Cakupan</h4><p>Aturan ini berlaku untuk pemotongan konvensional; fineblanking memerlukan bridge jauh lebih lebar karena gaya v-ring dan counterforce tinggi.</p>
  <h4>Keterkaitan</h4><p>Mendasari stabilitas pita pada stasiun pemotongan bertahap di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan toleransi lebar koil (mill edge tolerance) sehingga satu sisi blank terpotong meleset keluar pita.</p>
  </details>
  <details>
  <summary><h3>C. Orientasi Serat Gulungan (Grain Direction) dan Efek Anisotropi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada menyelaraskan sudut rotasi blank pada strip terhadap arah penggulungan koil bila komponen kelak mengalami penekukan atau pembebanan lelah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelaraskan sudut rotasi blank pada strip terhadap arah penggulungan koil bila komponen kelak mengalami penekukan atau pembebanan lelah.</p>
  <h4>Poin bahasan</h4><p>Kompromi ekonomi antara kenaikan pemakaian bahan akibat rotasi blank terhadap penurunan tingkat retak tekuk (scrap rate) dan stabilitas arah gulungan.</p>
  <h4>Definisi &amp; notasi</h4><p>Arah rolling direction (RD, 0 derajat), transverse direction (TD, 90 derajat), sudut orientasi optimum 45 derajat untuk komponen tekuk dua sumbu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Atur sudut sumbu tekuk kritis tegak lurus (90 derajat) atau minimal 45 derajat terhadap RD; uji apakah kenaikan pemakaian material akibat rotasi masih menguntungkan dibanding penurunan tingkat retak (scrap rate).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Braket L dari baja berkekuatan tinggi (HSS) yang ditekuk sejajar arah serat retak pada radius 1,5 t, tetapi lolos tanpa retak ketika blank diputar 45 derajat pada strip layout. [S-2] [S-6] <strong>Latihan:</strong> Analisis dua skenario layout (0 derajat efisiensi 76%, scrap tekuk 8% vs 45 derajat efisiensi 69%, scrap tekuk 0,5%) untuk menentukan biaya bersih per buah. [S-6]</p>
  <h4>Batas Cakupan</h4><p>Fokus pada optimasi sudut rotasi nesting dan biaya scrap; fisika anisotropi lembaran dirujuk ke Bab 2.C dan analisis springback dibahas di Buku 39.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sifat mekanik lembaran (Bab 2) dengan urutan stasiun progressive die (Bab 11).</p>
  <h4>Kesalahan umum</h4><p>Menyusun layout semata-mata mengejar efisiensi 80% tanpa memeriksa apakah garis tekuk utama menjadi sejajar serat.</p>
  </details>
  <details>
  <summary><h3>D. Analisis Rendemen Material dan Sensitivitas Harga Koil</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada mengkuantifikasi kontribusi biaya bahan baku per buah dan nilai sisa scrap dalam kalkulasi harga pokok produksi komponen stamping.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengkuantifikasi kontribusi biaya bahan baku per buah dan nilai sisa scrap dalam kalkulasi harga pokok produksi komponen stamping.</p>
  <h4>Poin bahasan</h4><p>Perhitungan berat kotor (gross weight), berat bersih (net weight), berat scrap, nilai jual kembali scrap, serta perbandingan biaya koil dengan biaya perkakas.</p>
  <h4>Definisi &amp; notasi</h4><p>Massa blank m_b = rho * A_blank * t; massa alokasi strip m_s = rho * (W * A / n) * t; biaya neto bahan = m_s * P_koil - (m_s - m_b) * P_scrap.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung titik impas (break-even volume) antara single-row murah dan double-row/nesting yang menuntut die lebih kompleks dan lebih lebar menggunakan selisih biaya die dibagi penghematan neto per buah.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk produksi 500.000 pcs/tahun baja SPHC tebal 2,5 mm, peningkatan efisiensi strip dari 62% ke 71% menghemat ratusan kilogram baja per bulan dan menutup selisih investasi die dalam 7 bulan. [S-1] [S-6] <strong>Latihan:</strong> Hitung biaya material neto per buah dan waktu balik modal jika layout nesting menambah investasi die sebesar 12.000 USD tetapi menghemat 18 gram baja per buah. [S-1]</p>
  <h4>Batas Cakupan</h4><p>Menggunakan pendekatan biaya material langsung sebelum overhead mesin press dan depresiasi energi.</p>
  <h4>Keterkaitan</h4><p>Mendukung pengambilan keputusan komersial pada studi kasus Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menghitung efisiensi hanya dari perbandingan berat blank terhadap berat total gulungan tanpa mengurangi end-piece/leader koil.</p>
  </details>
  <details>
  <summary><h3>E. Pemasangan Keratan Awal (French Cut / Notch) dan Pengendalian Posisi Pitch</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada merancang notch pemotong batas langkah (side cutter / pitch punch) serta lubang pilot pada strip sebelum stasiun blanking utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang notch pemotong batas langkah (side cutter / pitch punch) serta lubang pilot pada strip sebelum stasiun blanking utama.</p>
  <h4>Poin bahasan</h4><p>Fungsi side cutter untuk membatasi dorongan strip pada press manual/semi-otomatis, prinsip lubang pilot berbentuk bulat dan oblong (diamond/bullet nose), serta urutan pemotongan bertahap.</p>
  <h4>Definisi &amp; notasi</h4><p>Pitch stop (french cut/side cutter); carrier strip (single-side, dual-side, center carrier); lokasi lubang pilot.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tempatkan lubang pilot di area scrap atau lubang fungsional stabil pada stasiun 1 dan hindari gaya potong asimetris di dekat stasiun pilot; rujuk dimensi dan clearance mekanis pin pilot ke Bab 6.D.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada pemotongan braket multi-lubang dengan toleransi antar-lubang ±0,05 mm, penggunaan dua pilot pin bertahap pada carrier strip ganda menjaga akurasi posisi tetap stabil pada 150 spm. [S-1] [S-2] <strong>Latihan:</strong> Rancang urutan 4 stasiun awal untuk strip washer bertahap: tentukan lokasi lubang pilot, french cut, piercing, dan blanking akhir beserta alasan teknisnya. [S-2]</p>
  <h4>Batas Cakupan</h4><p>Fokus pada tata letak keratan langkah dan penempatan lubang pilot pada strip; konstruksi mekanis pin pilot dibahas di Bab 6.D dan sensor in-die di Bab 11.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat langsung untuk desain progressive die pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Membuat ujung pilot terlalu tajam atau clearance terlalu sempit sehingga pilot menjepit strip dan meninggalkan goresan tarik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Progressive Die dan Sensor In-Die untuk Pemotongan Presisi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan integrasi banyak stasiun potong dalam satu die progresif, manajemen keseimbangan gaya geser, sistem lifter/stripper, serta sensor proteksi in-die untuk operasi berkecepatan tinggi.</p>
  <details>
  <summary><h3>A. Urutan Stasiun dan Keseimbangan Pusat Gaya (Center of Pressure)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada mengatur urutan stasiun pemotongan dan menghitung titik pusat gaya geser agar ram press tidak mengalami beban miring (off-center loading).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengatur urutan stasiun pemotongan dan menghitung titik pusat gaya geser agar ram press tidak mengalami beban miring (off-center loading).</p>
  <h4>Poin bahasan</h4><p>Urutan logis: piercing lubang pilot dan lubang kecil lebih dulu, diikuti trimming/notching, kemudian blanking atau cut-off akhir; penyeimbangan gaya antar-sisi die.</p>
  <h4>Definisi &amp; notasi</h4><p>Penyeimbangan gaya antar-stasiun (station force balancing); pembobotan beban potong vs forming/coining; deviasi CoP terhadap sumbu ram.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rujuk penurunan rumus dasar titik berat keliling ke Bab 6.F; pada progressive die, bobot tiap stasiun memakai gaya puncak F_i aktual (termasuk bila ada stepped punch atau stasiun forming) untuk menyeimbangkan urutan stasiun di sekitar sumbu ram.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk 3 stasiun pada x = 0, 80, dan 160 mm dengan gaya berturut-turut F1 = 40 kN, F2 = 60 kN, dan F3 = 100 kN, titik pusat gaya berada di X_cp = (40*0 + 60*80 + 100*160) / 200 = 104 mm; menggeser shank/pusat ram ke x = 104 mm atau menambah shear angle pada stasiun 3 menekan momen miring guide post. [S-1] [S-2] <strong>Latihan:</strong> Hitung koordinat (X_cp, Y_cp) untuk 3 stasiun potong berurutan dengan panjang kontur 40 mm, 75 mm, dan 180 mm pada jarak pitch 80 mm. [S-1]</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk penataan gaya potong 2D dalam satu stroke; gaya tekuk dan forming dihitung terpisah bila ada.</p>
  <h4>Keterkaitan</h4><p>Menggunakan nilai gaya potong dari Bab 4 dan tata letak strip dari Bab 10, serta melanjutkan konsep titik berat keliling dari Bab 6.F.</p>
  <h4>Kesalahan umum</h4><p>Meletakkan seluruh kontur potong berat pada satu sisi die sehingga ram miring dan clearance efektif berubah selama langkah tekan.</p>
  </details>
  <details>
  <summary><h3>B. Desain Lifter, Guide Rail, dan Stripper Berpegas</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada menjamin pita koil terangkat mulus di atas permukaan die setelah pemotongan dan rata kembali sebelum punch menyentuh material.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjamin pita koil terangkat mulus di atas permukaan die setelah pemotongan dan rata kembali sebelum punch menyentuh material.</p>
  <h4>Poin bahasan</h4><p>Tipe lifter (bullet lifter, bar lifter, spool lifter), strip guide rail, perhitungan gaya stripper pegas atau urethane/gas spring, serta clearance strip di dalam kanal pemandu.</p>
  <h4>Definisi &amp; notasi</h4><p>Tinggi angkat lifter (lift height); tipe bullet/bar/spool lifter; lebar kanal strip guide rail; kapasitas cadangan pegas ≥ 120% F_st.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rujuk rumus dasar gaya stripping F_st ke Bab 4.B; fokuskan desain pada tinggi angkat lifter yang melebihi proyeksi fitur keluar strip ditambah ruang aman 1–2 mm serta keseimbangan jarak guide rail agar pita tidak miring.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Penambahan bar lifter kontinu sepanjang stasiun blanking pada strip 0,8 mm mencegah pita melengkung dan tersangkut di ujung punch saat kecepatan dinaikkan dari 80 ke 160 spm. [S-2] [S-6] <strong>Latihan:</strong> Tentukan gaya stripper minimum dan jumlah pegas die berkekuatan 2.500 N per buah jika gaya potong total sebesar 280 kN dengan faktor stripping 8%. [S-1]</p>
  <h4>Batas Cakupan</h4><p>Fokus pada penanganan pita lembaran; mekanisme eject slug ke bawah dibahas pada subbab pembuangan scrap.</p>
  <h4>Keterkaitan</h4><p>Mendukung keandalan sistem pengumpanan otomatis pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan stripper terlalu lemah sehingga strip ikut terangkat menempel pada punch (sticking) dan memicu tabrakan ganda (double hit).</p>
  </details>
  <details>
  <summary><h3>C. Pembuangan Slug dan Pencegahan Slug Pulling</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada menghilangkan risiko slug terhisap kembali ke permukaan die yang menyebabkan penyok pada produk maupun patahnya punch.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghilangkan risiko slug terhisap kembali ke permukaan die yang menyebabkan penyok pada produk maupun patahnya punch.</p>
  <h4>Poin bahasan</h4><p>Sinkronisasi pembuangan slug kecepatan tinggi (di atas 150 spm), koordinasi saluran buang multi-stasiun terhadap lubang pelat bolster, penggunaan hembusan udara (air blow) tersinkron, dan anti-penumpukan di bawah die.</p>
  <h4>Definisi &amp; notasi</h4><p>Multi-station drop-through synchronization; air-blow purge window; clearance lubang bolster; slug jamming kecepatan tinggi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rujuk geometri dasar die land dan angular clearance ke Bab 3.E serta mekanisme fisik slug pulling dan ejector pin ke Bab 8.B; di stasiun progressive die cepat, pastikan tiap lubang jatuh memiliki profil tanpa tonjolan baut serta waktu tiup udara sinkron sebelum strip maju.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada pelubangan baja tahan karat tebal 1,0 mm berpelumas viskositas tinggi, pemakaian ejector pin dan pengurangan kekentalan oli menurunkan insiden slug mark dari 4% menjadi di bawah 0,1%. [S-2] [S-6] <strong>Latihan:</strong> Analisis akar masalah bila slug selalu terangkat pada jam kedua produksi setelah pelumas diganti ke viskositas lebih tinggi, lalu susun tiga tindakan korektif berurutan. [S-2]</p>
  <h4>Batas Cakupan</h4><p>Fokus pada mekanisme pembuangan ke bawah bolster; desain scrap chute dan konveyor dibahas di Bab 16.</p>
  <h4>Keterkaitan</h4><p>Menjaga integritas permukaan potong (Bab 1.C dan Bab 7) serta mencegah kerusakan perkakas dini (Bab 8.B dan Bab 14).</p>
  <h4>Kesalahan umum</h4><p>Membuat sudut taper die terlalu besar sejak permukaan atas sehingga ukuran lubang cepat membesar setiap kali dilakukan penggerindaan ulang (regrinding).</p>
  </details>
  <details>
  <summary><h3>D. Sensor Proteksi In-Die (Die Protection) untuk Deteksi Misfeed dan Double-Blank</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada menerapkan sensor elektronik di dalam progressive die untuk menghentikan press dalam hitungan milidetik sebelum terjadi kerusakan fatal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan sensor elektronik di dalam progressive die untuk menghentikan press dalam hitungan milidetik sebelum terjadi kerusakan fatal.</p>
  <h4>Poin bahasan</h4><p>Jenis sensor: sensor induktif, fiber optik/laser, sensor kontak (whisker/probe di dalam pilot), sensor ejector/part-out di chute, serta sensor tinggi stripper (buckle/double-hit detection).</p>
  <h4>Definisi &amp; notasi</h4><p>Timing window (jendela sudut engkol press, misal 240–300 derajat untuk verifikasi feed selesai); latching signal vs cyclic check.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pasang sensor pilot misfeed untuk memeriksa strip benar-benar masuk posisi; sinkronkan sinyal dengan cam/encoder sudut engkol press agar sinyal menghentikan kopling/rem pada titik aman sebelum TDC turun.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pemasangan dua sensor induktif pada pilot pin dan satu sensor laser pada chute keluar menyelamatkan progressive die 12 stasiun ketika sambungan koil tersangkut pada kecepatan 180 spm. [S-2] [S-5] <strong>Latihan:</strong> Rancang peta 4 titik sensor (feed end, pilot, slug/part-out, buckle) beserta sudut engkol pemeriksaan yang aman untuk press mekanik 100 spm. [S-2]</p>
  <h4>Batas Cakupan</h4><p>Membahas arsitektur deteksi dalam die; protokol keselamatan operator press dan LOTO dibahas khusus di Bab 15.</p>
  <h4>Keterkaitan</h4><p>Menjadi komponen utama integrasi industri 4.0 dan monitoring beban press di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Memasang sensor tanpa kalibrasi timing window sehingga sistem sering memicu false alarm lalu sengaja dimatikan oleh operator.</p>
  </details>
  <details>
  <summary><h3>E. Verifikasi Akurasi Step dan Pengendalian Distorsi Strip</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada mendiagnosis dan mengoreksi pertumbuhan pitch (strip growth) akibat akumulasi tegangan tekan dari banyak stasiun piercing dan blanking.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendiagnosis dan mengoreksi pertumbuhan pitch (strip growth) akibat akumulasi tegangan tekan dari banyak stasiun piercing dan blanking.</p>
  <h4>Poin bahasan</h4><p>Fenomena strip elongation pada lembaran tipis atau lunak saat mengalami banyak operasi potong berurutan, perbedaan antara pitch nominal dan pitch aktual, serta penggunaan relief slit.</p>
  <h4>Definisi &amp; notasi</h4><p>Camber strip (kelengkungan menyamping); pitch accumulation error (Delta P).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur jarak lubang pilot pertama hingga terakhir pada strip sepanjang 1 meter yang telah melewati seluruh stasiun; jika Delta P melebihi separuh toleransi pilot, tambahkan slot pelepas tegangan atau kalibrasi pitch die secara iteratif.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada pemotongan stator laminasi tipis 0,5 mm dengan 8 stasiun berturut-turut, akumulasi elongasi strip 0,18 mm diatasi dengan pemisahan stasiun potong simetris dan pembatasan beban stripper. [S-2] [S-3] <strong>Latihan:</strong> Susun lembar inspeksi 5 titik pengukuran pada strip percobaan (first-off strip) untuk memverifikasi kelurusan camber dan stabilitas pitch. [S-3]</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada strip tanpa pemanasan lokal atau pengelasan in-die.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kualitas geometris progressive die dengan toleransi DIN 6930-2 (Bab 7) dan kontrol kualitas otomotif (Bab 17).</p>
  <h4>Kesalahan umum</h4><p>Hanya mengecek panjang pitch antar dua stasiun berdekatan tanpa mengukur akumulasi total dari stasiun pertama sampai akhir.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Fineblanking dan Pemotongan Presisi Tinggi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah mekanisme pemotongan fineblanking dengan triple-action press yang menghasilkan permukaan potong 100% halus (shear zone penuh), tegak lurus, dan toleransi mendekati proses permesinan.</p>
  <details>
  <summary><h3>A. Prinsip Triple-Action Press: Main Ram, V-Ring, dan Counterforce</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada menjelaskan peran tiga gaya independen dalam menahan tegangan hidrostatik tekan agar retak tarik dini dapat ditekan selama pemotongan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan peran tiga gaya independen dalam menahan tegangan hidrostatik tekan agar retak tarik dini dapat ditekan selama pemotongan.</p>
  <h4>Poin bahasan</h4><p>Interaksi gaya potong utama (shearing force), gaya jepit stinger/V-ring (ring indenter force), dan gaya tekan balik (counterpressure/ejector force) selama langkah potong.</p>
  <h4>Definisi &amp; notasi</h4><p>F_shear (gaya potong); F_vring (gaya penahan V-ring di luar kontur); F_cp (gaya counterforce pada blank di dalam kontur); tekanan hidrostatik tekan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan total kapasitas press minimal memenuhi F_total = F_shear + F_vring + F_cp; umumnya F_vring berkisar 20%–40% dari F_shear dan F_cp sekitar 10%–25% dari F_shear tergantung geometri dan kekuatan material.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Panduan teknis Feintool menunjukkan bahwa jepitan V-ring sebelum punch menyentuh material mencegah aliran logam keluar dan menjaga zona deformasi tetap berada dalam rezim geser murni hingga akhir langkah. [S-5] <strong>Latihan:</strong> Hitung estimasi F_shear, F_vring, F_cp, dan total tonase press fineblanking untuk roda gigi datar tebal 4,0 mm, keliling potong 220 mm, kuat geser 420 MPa. [S-5]</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada fineblanking mekanik/hidraulik/servo khusus; bukan untuk blanking konvensional berpegas tunggal.</p>
  <h4>Keterkaitan</h4><p>Melampaui batas kualitas potongan konvensional di Bab 5 dengan modifikasi tegangan tekan.</p>
  <h4>Kesalahan umum</h4><p>Menyetel F_vring terlalu kecil sehingga tetap muncul fraktur sobek (fracture zone) di sepertiga bawah tepi potong.</p>
  </details>
  <details>
  <summary><h3>B. Geometri Stinger/V-Ring dan Clearance Ultra-Sempit</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada menentukan bentuk penampang V-ring, jarak dari tepi potong, serta clearance punch-die ultra-sempit khusus fineblanking.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan bentuk penampang V-ring, jarak dari tepi potong, serta clearance punch-die ultra-sempit khusus fineblanking.</p>
  <h4>Poin bahasan</h4><p>Profil V-ring (sudut ~90 derajat, tinggi sekitar 15%–20% t), aturan penempatan V-ring pada strip/punch plate, serta radius sudut ujung die (edge rounding).</p>
  <h4>Definisi &amp; notasi</h4><p>Clearance fineblanking c ≈ 0,5% t (jauh lebih sempit dari 5%–10% t pada blanking konvensional); rasio die roll 0%–5% t.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih clearance nominal sekitar 0,005 * t per sisi untuk baja karbon rendah; tempatkan puncak V-ring pada jarak sekitar 0,5–0,8 kali tinggi atau sesuai tebal lembaran di luar garis potong tanpa memotong area kontur kritis.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada komponen mekanisme kursi otomotif tebal 5,0 mm, pemakaian clearance ~0,5% t (0,025 mm) menghasilkan bidang geser mulus dan kerataan (flatness) sekitar 0,001 in/in (≈0,025 mm per 25 mm). [S-5] <strong>Latihan:</strong> Bandingkan nilai clearance, die roll, dan kebutuhan kekakuan die set antara blanking konvensional (c = 8% t) dan fineblanking (c = 0,5% t) untuk baja 3,0 mm. [S-2] [S-5]</p>
  <h4>Batas Cakupan</h4><p>Fokus pada parameter geometris perkakas fineblanking; pemilihan baja perkakas PM (powder metallurgy) dibahas pada Bab 13.</p>
  <h4>Keterkaitan</h4><p>Menggunakan dasar karakteristik zona potong dari Bab 1.C dan Bab 7.E sesuai VDI 2906 Blatt 2 [S-3].</p>
  <h4>Kesalahan umum</h4><p>Memakai radius tepi die terlalu tajam (tanpa micro-rounding) yang mempercepat chipping tepi die pada clearance ultra-sempit.</p>
  </details>
  <details>
  <summary><h3>C. Persyaratan Material Fineblanking dan Struktur Mikro</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada memilih kondisi material lembaran (spheroidized annealed, distribusi karbida halus, batas kuat tarik) yang layak dipotong tanpa sobek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih kondisi material lembaran (spheroidized annealed, distribusi karbida halus, batas kuat tarik) yang layak dipotong tanpa sobek.</p>
  <h4>Poin bahasan</h4><p>Pengaruh fraksi perlit lamelar terhadap retak geser, pentingnya perlakuan panas spheroidizing pada baja karbon menengah/tinggi, serta persyaratan keuletan seragam.</p>
  <h4>Definisi &amp; notasi</h4><p>Spheroidization degree (persentase karbida bulat); formability index; batas kekerasan HRB/HV untuk baja fineblanking.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi sertifikat material (mill test certificate) memastikan elongasi tinggi (umumnya ≥ 20%–25% untuk baja karbon rendah) dan struktur mikro karbida sferoidal seragam sebelum masuk jalur fineblanking.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Komponen pelat kopling atau recliner gigi otomotif dari baja 16MnCr5 atau C45 hanya mencapai permukaan potong 100% halus setelah melewati proses spheroidized annealing. [S-2] [S-5] <strong>Latihan:</strong> Evaluasi dua lot baja karbon sedang: lot A dengan struktur perlit kasar (elongasi 14%) vs lot B spheroidized (elongasi 26%) dan prediksi kualitas tepi potongnya. [S-5]</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup proses pengerasan akhir komponen (seperti case hardening) sesudah fineblanking selesai.</p>
  <h4>Keterkaitan</h4><p>Memperdalam pemilihan material khusus di luar baja lembaran umum pada Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Memaksa baja cold-rolled keras (full-hard) masuk die fineblanking sehingga punch cepat aus dan timbul robekan mikro pada sisi potong.</p>
  </details>
  <details>
  <summary><h3>D. Kualitas Permukaan, Toleransi, dan Perbandingan dengan Permesinan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada menilai parameter geometris hasil fineblanking berdasarkan VDI 2906 Blatt 5 serta membandingkan keekonomian terhadap CNC milling atau broaching.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai parameter geometris hasil fineblanking berdasarkan VDI 2906 Blatt 5 serta membandingkan keekonomian terhadap CNC milling atau broaching.</p>
  <h4>Poin bahasan</h4><p>Profil potong penuh (clean cut ≥ 90%–100%), die roll kecil terkontrol, tegak lurus tepi terhadap permukaan datar, toleransi ukuran kelas IT7–IT8, dan pengurangan operasi sekunder.</p>
  <h4>Definisi &amp; notasi</h4><p>VDI 2906 Blatt 5 (kualitas permukaan potong halus); kekasaran permukaan Ra (umumnya 0,4–1,6 mikrometer pada zona burnish halus); flatness tolerance.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan pemetaan profil 2D pada area kritis seperti profil gigi; bila ketebalan tinggi atau geometri sangat sempit (misal lebar web kurang dari 0,6 t), evaluasi apakah perlu operasi deburring atau coining sekunder.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Komponen gigi pengatur kursi kendaraan yang diproduksi lewat fineblanking mengeliminasi 3 langkah broaching/grinding sehingga memangkas waktu siklus per unit hingga lebih dari 60%. [S-5] [S-3] <strong>Latihan:</strong> Susun tabel perbandingan teknis-ekonomis (volume impas, toleransi, waktu siklus, kebutuhan deburring) antara fineblanking, stamping konvensional + shaving, dan CNC milling. [S-2] [S-5]</p>
  <h4>Batas Cakupan</h4><p>Perbandingan terbatas pada komponen datar atau tekuk dangkal dengan ketebalan umumnya 1–12 mm.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan standar VDI 2906 [S-3] dan DIN 6930-2 [S-4] dengan studi kasus otomotif Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan fineblanking otomatis bebas burr 100%; pada praktik nyata tetap diperlukan operasi belt/brush deburring untuk tepi aman.</p>
  </details>
  <details>
  <summary><h3>E. Pelumasan Tekanan Ekstrem dan Sistem Pembuangan Panas</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada menangani gesekan ekstrem pada sisi punch dan die fineblanking menggunakan pelumas EP/chlorinated atau pengganti ramah lingkungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menangani gesekan ekstrem pada sisi punch dan die fineblanking menggunakan pelumas EP/chlorinated atau pengganti ramah lingkungan.</p>
  <h4>Poin bahasan</h4><p>Risiko galling/cold welding pada kecepatan geser rendah-menengah dan tekanan kontak tinggi, kontrol viskositas oli, serta filtrasi partikel mikro sebelum oli dipakai ulang.</p>
  <h4>Definisi &amp; notasi</h4><p>Pelumas EP (Extreme Pressure); aditif sulfur/fosfor; suhu kerja maksimum film pelumas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan aplikasi oli merata pada kedua sisi strip dengan roll coater; pantau temperatur die dan viskositas pelumas secara berkala untuk menghindari pecahnya film batas (boundary lubrication failure).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada pemotongan baja tebal 6 mm dengan fineblanking, peralihan ke pelumas EP beraditif polimer sintetik bebas klorin menjaga umur punch sekaligus memenuhi regulasi lingkungan pabrik modern. [S-5] [S-6] <strong>Latihan:</strong> Rancang prosedur pengecekan pelumasan harian (viskositas, cakupan film, suhu die, tingkat kontaminasi) untuk lini fineblanking satu shift. [S-5]</p>
  <h4>Batas Cakupan</h4><p>Fokus pada aplikasi oli pemotongan fineblanking; pengolahan limbah oli industri dibahas secara garis besar di Bab 15.</p>
  <h4>Keterkaitan</h4><p>Mendukung ketahanan lapisan coating dan umur pakai baja perkakas di Bab 13 dan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengurangi jumlah pelumas untuk menghemat biaya sehingga timbul pick-up logam pada sisi punch dan menurunkan mutu permukaan potong.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Baja Perkakas, Perlakuan Panas, dan Pelapisan Permukaan (Coating)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pemilihan material punch dan die berdasarkan beban impak versus ketahanan aus, prinsip perlakuan panas yang tepat, serta rekayasa permukaan PVD/CVD untuk memperpanjang umur perkakas.</p>
  <details>
  <summary><h3>A. Pemilihan Baja Perkakas Kerja Dingin (Cold-Work Tool Steel)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada memilih grade baja perkakas yang seimbang antara ketahanan aus abrasif, ketahanan aus adhesif (galling), dan ketangguhan impak (chipping resistance).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih grade baja perkakas yang seimbang antara ketahanan aus abrasif, ketahanan aus adhesif (galling), dan ketangguhan impak (chipping resistance).</p>
  <h4>Poin bahasan</h4><p>Karakteristik seri baja D2/SKD11 (karbon-krom tinggi), A2/SKD12 (ketangguhan lebih baik), M2/SKH51 (HSS), baja metalurgi serbuk (PM seperti Vanadis/CPM), dan tungsten carbide untuk volume sangat tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>Kekerasan kerja (HRC); ketangguhan impak (Charpy unnotched); persentase karbida primer dan ukuran partikel karbida.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan D2/SKD11 (58–61 HRC) sebagai standar awal untuk baja lunak volume menengah; beralih ke A2 atau PM steel ketika terjadi chipping akibat impak berat/baja HSS; pilih karbida untuk jutaan pukulan kontur sederhana.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada pemotongan baja tahan karat dan AHSS tebal 2,0 mm, penggantian punch dari D2 konvensional ke baja PM 62–64 HRC menaikkan ketahanan terhadap micro-chipping dan menggandakan interval asah ulang. [S-2] [S-6] <strong>Latihan:</strong> Pilih material punch dan die untuk 3 kasus: (a) koil SPCC 1,0 mm volume 50.000/thn; (b) baja AHSS 980 MPa volume 400.000/thn; (c) laminasi baja silikon 0,5 mm volume 5 juta/thn. [S-2]</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada baja kerja dingin untuk pemotongan suhu ruang; hot stamping/forging memakai baja kerja panas di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti beban kontak dan clearance ketat dari Bab 4 dan Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Memilih baja berkarbida kasar paling keras untuk punch tipis panjang sehingga patah getas dalam beberapa ribu pukulan pertama.</p>
  </details>
  <details>
  <summary><h3>B. Perlakuan Panas (Heat Treatment), Tempering, dan Perlakuan Kriogenik</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada memastikan struktur mikro perkakas stabil tanpa tegangan sisa berlebih maupun austenit sisa yang memicu perubahan dimensi saat operasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan struktur mikro perkakas stabil tanpa tegangan sisa berlebih maupun austenit sisa yang memicu perubahan dimensi saat operasi.</p>
  <h4>Poin bahasan</h4><p>Tahapan pemanasan awal (preheating), austenitisasi, quenching (vakum/gas/oli), tempering ganda atau rangkap tiga (double/triple tempering), serta perlakuan dingin dalam (cryogenic treatment) opsional.</p>
  <h4>Definisi &amp; notasi</h4><p>Retained austenite (austenit sisa); hardness profile (HRC); secondary hardening peak; stabilitas dimensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan prosedur tempering ganda pada suhu kerja optimal untuk D2/HSS agar austenit sisa berubah menjadi martensit ter-temper; hindari rentang temper embrittlement dan cek kekerasan di minimal 3 titik pasca-heat treatment.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Penerapan triple tempering ditambah cryogenic treatment (-196 derajat C) sebelum tempering akhir pada die D2 meningkatkan kestabilan dimensi dan mengurangi risiko retak mikro pasca-EDM. [S-2] [S-6] <strong>Latihan:</strong> Tulis spesifikasi singkat heat treatment untuk pemesanan punch D2 (target HRC, jumlah tempering, pemeriksaan kekerasan, dan batas distorsi). [S-2] [S-6]</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan rekayasa tungku perlakuan panas secara detail; fokus pada spesifikasi kendali mutu untuk insinyur perkakas.</p>
  <h4>Keterkaitan</h4><p>Mencegah cacat awal sebelum proses pelapisan permukaan dan pemeliharaan di Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Melakukan grinding kasar atau pemanasan lokal pasca-hardening yang menyebabkan temper burn (penurunan kekerasan lokal di tepi potong).</p>
  </details>
  <details>
  <summary><h3>C. Pengaruh Wire-EDM terhadap Lapisan Putih (Recast Layer) dan Finishing</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada mengenali bahaya recast layer getas pasca-pemotongan kawat EDM serta metode penghilangannya sebelum perkakas masuk lini produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali bahaya recast layer getas pasca-pemotongan kawat EDM serta metode penghilangannya sebelum perkakas masuk lini produksi.</p>
  <h4>Poin bahasan</h4><p>Pembentukan white/recast layer dan zona terpengaruh panas (HAZ) akibat lelehan lokal di Wire-EDM, timbulnya retak mikro, dan teknik skim cut multi-pass atau lapping.</p>
  <h4>Definisi &amp; notasi</h4><p>Recast layer thickness (mikrometer); skim pass; pelepasan tegangan (stress relieving) pasca-EDM.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan minimal 2–3 skim cut pada pemotongan profil die/punch kritis agar tebal recast layer turun di bawah 5 mikrometer, lalu lakukan polishing/lapping halus atau stress-relief temper ringan sebelum coating.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pengecekan metalografi pada insert die yang sering mengalami chipping di awal pemakaian kerap menemukan recast layer lebih dari 15 mikrometer akibat hanya menggunakan satu pass pemotongan cepat. [S-2] [S-6] <strong>Latihan:</strong> Susun daftar periksa penerimaan komponen insert hasil Wire-EDM (jumlah pass, kekasaran Ra, penghilangan recast layer, verifikasi sudut radius). [S-2] [S-6]</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada proses pemesinan listrik perkakas; bukan pemesinan produk akhir.</p>
  <h4>Keterkaitan</h4><p>Mendasari kesiapan permukaan sebelum proses pelapisan PVD/CVD.</p>
  <h4>Kesalahan umum</h4><p>Melapisi permukaan hasil EDM langsung dengan PVD tanpa membuang recast layer sehingga lapisan ikut terkelupas bersama logam rapuh di bawahnya.</p>
  </details>
  <details>
  <summary><h3>D. Pelapisan Permukaan PVD, CVD, dan Nitridasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada meningkatkan kekerasan permukaan tepi potong dan menurunkan koefisien gesek terhadap lembaran guna memperlambat aus adhesif dan abrasif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Meningkatkan kekerasan permukaan tepi potong dan menurunkan koefisien gesek terhadap lembaran guna memperlambat aus adhesif dan abrasif.</p>
  <h4>Poin bahasan</h4><p>Perbandingan PVD (TiN, TiCN, AlCrN, DLC) bersuhu rendah (kurang dari 500 derajat C) dengan CVD bersuhu tinggi (~1000 derajat C) serta plasma nitriding sebagai penguat sub-permukaan.</p>
  <h4>Definisi &amp; notasi</h4><p>Hardness HV (2.000–3.500 HV untuk lapisan keramik); koefisien gesek mu terhadap baja/aluminium; adhesion test (Rockwell indentation).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih PVD bila distorsi dimensi tidak dapat ditoleransi (misal punch fineblanking/presisi); gunakan lapisan TiCN atau AlCrN untuk baja karbon/AHSS dan DLC/CrN rendah gesek untuk lembaran aluminium lengket.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pelapisan TiCN pada punch piercing baja HSS tebal 1,5 mm mengurangi penempelan logam (pick-up) di sisi punch dan memperpanjang siklus produksi antar-perawatan dari 30.000 menjadi 90.000 pukulan. [S-2] [S-6] <strong>Latihan:</strong> Buat matriks keputusan pemilihan coating untuk 4 material lembaran (SPCC, SS304, Al-5052, dan DP780) beserta alasan teknis suhu deposisi. [S-2] [S-6]</p>
  <h4>Batas Cakupan</h4><p>Membutuhkan permukaan awal bebas oksida dan kekasaran halus (umumnya Ra di bawah 0,2 mikrometer).</p>
  <h4>Keterkaitan</h4><p>Berkaitan langsung dengan pelumasan fineblanking (Bab 12) dan siklus regrinding (Bab 14).</p>
  <h4>Kesalahan umum</h4><p>Mengaplikasikan CVD pada insert sudah keras tanpa merencanakan heat treatment ulang dan koreksi distorsi dimensi.</p>
  </details>
  <details>
  <summary><h3>E. Integritas Tepi Potong (Micro-Edge Preparation) dan Radius Awal</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada menerapkan penumpulan mikro (micro-honing/edge rounding) secara terkontrol untuk mencegah chipping awal tanpa menaikkan burr berlebihan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan penumpulan mikro (micro-honing/edge rounding) secara terkontrol untuk mencegah chipping awal tanpa menaikkan burr berlebihan.</p>
  <h4>Poin bahasan</h4><p>Perbedaan antara tepi sangat tajam (berisiko micro-chipping) dan tepi diberi radius sangat kecil 5–20 mikrometer untuk mendistribusikan tegangan tekan lokal pada baja berkekuatan tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>Edge rounding radius (r_e); K-factor tepi potong; micro-chipping resistance.</p>
  <h4>Rumus &amp; prosedur</h4><p>Setelah penggerindaan akhir, hilangkan sisa burr grinding menggunakan sikat berlian/honing halus bertekanan ringan; verifikasi radius tepi dengan mikroskop optik/profilometer sebelum pelapisan.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada pemotongan baja struktural 2–3 mm dengan punch berlapis AlCrN, persiapan micro-edge sekitar 10–15 mikrometer menjaga daya lekat coating dan mencegah pengelupasan pada 10.000 pukulan pertama. [S-5] [S-6] <strong>Latihan:</strong> Uji secara konseptual dampak radius tepi 0,005 mm vs 0,05 mm terhadap burr produk dan risiko patahnya ujung punch pada lembaran 0,8 mm vs 4,0 mm. [S-6]</p>
  <h4>Batas Cakupan</h4><p>Radius mikro hanya efektif bila masih jauh lebih kecil daripada clearance pemotongan.</p>
  <h4>Keterkaitan</h4><p>Menjadi standar akhir fabrikasi punch/die sebelum serah terima ke pemeliharaan (Bab 14).</p>
  <h4>Kesalahan umum</h4><p>Melakukan honing berlebihan dengan tangan sehingga tepi potong menjadi tumpul tidak merata dan langsung memicu tinggi burr di atas standar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Perawatan Die, Penggerindaan Ulang (Regrinding), dan Umur Perkakas</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengatur strategi pemeliharaan preventif, prosedur regrinding yang mempertahankan profil clearance dan tinggi die, serta pencatatan indikator keausan hingga perkakas mencapai akhir umur pakainya.</p>
  <details>
  <summary><h3>A. Identifikasi Pola Keausan Tepi Potong dan Batas Asah Ulang</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada mengenali jenis keausan normal versus kerusakan abnormal untuk menentukan kapan die harus diturunkan dari press sebelum burr merusak produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali jenis keausan normal versus kerusakan abnormal untuk menentukan kapan die harus diturunkan dari press sebelum burr merusak produk.</p>
  <h4>Poin bahasan</h4><p>Aus abrasif (rounding pada sisi depan), aus adhesif (galling/material transfer pada dinding sisi), micro-chipping akibat impak, dan retak lelah (fatigue cracking).</p>
  <h4>Definisi &amp; notasi</h4><p>Wear land width (VB atau w_a); burr height trigger limit; stroke count interval (PM interval).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan dua pemicu perawatan: pemicu berbasis jumlah pukulan (preventive) dan pemicu berbasis tinggi burr atau kualitas tepi potong (condition-based) sesuai toleransi DIN 6930-2.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Menjalankan die melampaui batas asah ulang hanya menambah tinggi burr dan melipatgandakan kedalaman material yang harus digerinda saat perbaikan sehingga memotong total umur die hingga 30%. [S-2] [S-6] <strong>Latihan:</strong> Susun jadwal inspeksi visual tepi potong dan ambang penghentian (stop-and-pull rule) untuk lini blanking 200.000 pukulan per bulan. [S-2] [S-4]</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada keausan tepi potong; perbaikan komponen press utama dibahas terpisah di buku mesin press.</p>
  <h4>Keterkaitan</h4><p>Memakai standar batas tinggi burr dari Bab 7.E dan analisis cacat dari Bab 8.A.</p>
  <h4>Kesalahan umum</h4><p>Terus memproduksi sampai burr terlihat jelas oleh mata telanjang sebelum menjadwalkan penggerindaan ulang.</p>
  </details>
  <details>
  <summary><h3>B. Prosedur Regrinding Aman dan Pengendalian Temper Burn</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada melakukan penggerindaan ulang permukaan punch dan die dengan parameter pendinginan dan kedalaman potong yang mencegah retak termal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melakukan penggerindaan ulang permukaan punch dan die dengan parameter pendinginan dan kedalaman potong yang mencegah retak termal.</p>
  <h4>Poin bahasan</h4><p>Pemilihan batu gerinda (aluminum oxide/CBN/diamond untuk karbida), aliran coolant kontinu, kedalaman potong tipis per pass, pembuangan lapisan aus secara penuh, dan demagnetisasi pasca-grinding.</p>
  <h4>Definisi &amp; notasi</h4><p>Depth of cut per pass (umumnya 0,005–0,015 mm); temper burn; magnetic residual (gauss limit).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gerinda secara bertahap dengan aliran pendingin bertekanan cukup hingga seluruh tanda keausan/chipping hilang (umumnya 0,1–0,3 mm); lakukan demagnetisasi setelah selesai agar slug baja tidak menempel di permukaan die.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Kegagalan melakukan demagnetisasi pada die D2 pasca-surface grinding adalah penyebab umum slug pulling mendadak tepat setelah perkakas selesai diservis. [S-2] [S-6] <strong>Latihan:</strong> Tulis instruksi kerja singkat 6 langkah untuk surface grinding permukaan die baja SKD11 setelah 80.000 pukulan beserta titik periksa demagnetisasi. [S-2]</p>
  <h4>Batas Cakupan</h4><p>Fokus pada penggerindaan datar permukaan potong; perbaikan insert retak dengan las/TIG memerlukan prosedur preheat khusus.</p>
  <h4>Keterkaitan</h4><p>Mencegah pengulangan cacat slug pulling (Bab 8.B dan Bab 11.C) serta mempertahankan geometri land (Bab 3.E).</p>
  <h4>Kesalahan umum</h4><p>Mengambil kedalaman potong terlalu besar agar cepat selesai sehingga memicu pembakaran termal dan retak rambut (grinding cracks).</p>
  </details>
  <details>
  <summary><h3>C. Pengganjalan (Shimming), Tinggi Die (Shut Height), dan Kompensasi Regrinding</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada menjaga tinggi kerja punch dan die tetap konstan setelah material permukaan dikurangi oleh regrinding berulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjaga tinggi kerja punch dan die tetap konstan setelah material permukaan dikurangi oleh regrinding berulang.</p>
  <h4>Poin bahasan</h4><p>Penggunaan shim presisi di bawah pelat die atau di belakang punch holder, pemeliharaan keselarasan tinggi stripper/lifter, serta pencatatan tebal total pembuangan.</p>
  <h4>Definisi &amp; notasi</h4><p>Die shut height (jarak ram BDC ke bolster); shim thickness; total grind allowance (sisa land maksimum).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tambahkan shim presisi setebal persis dengan jumlah pengurangan tinggi hasil regrinding (H_shim = delta H_grind) sehingga kedalaman masuk punch ke die (penetration) dan preload stripper tetap konsisten.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada progressive die multi-stasiun, kegagalan menambahkan shim pada satu insert piercing yang digerinda 0,5 mm lebih pendek menyebabkan keterlambatan urutan potong dan tekanan tidak merata pada stripper. [S-1] [S-2] <strong>Latihan:</strong> Hitung tebal shim baru dan sisa umur grind allowance bila tebal land awal 4,0 mm, batas land minimum 1,0 mm, dan rata-rata regrinding 0,20 mm setiap 100.000 pukulan. [S-2]</p>
  <h4>Batas Cakupan</h4><p>Pastikan penggunaan shim tidak menutupi lubang pembuangan slug di pelat die maupun bolster.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan stabilitas die dengan pengaturan shut height press pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menumpuk banyak lembar shim tipis tidak rata yang mengurangi kekakuan dasar die dan mempercepat retak insert.</p>
  </details>
  <details>
  <summary><h3>D. Analisis Akar Masalah Kerusakan Mendadak (Punch Breakage &amp; Chipping)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada mendiagnosis penyebab kegagalan katastropik perkakas seperti patah batang punch atau pecah dinding die menggunakan bukti fisik patahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendiagnosis penyebab kegagalan katastropik perkakas seperti patah batang punch atau pecah dinding die menggunakan bukti fisik patahan.</p>
  <h4>Poin bahasan</h4><p>Identifikasi pola patahan (lelah vs beban lebih mendadak), pemeriksaan bekas benturan double hit, penyelarasan guide post/bushing, serta pemeriksaan kesesuaian clearance keliling.</p>
  <h4>Definisi &amp; notasi</h4><p>Shear alignment check; impression paper/clay test; buckling load margin (Euler).</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat punch patah, hentikan produksi dan periksa berurutan: (1) bukti double hit/slug tertinggal, (2) konsentrisitas dan kelonggaran guide post, (3) ketegaklurusan die terhadap bolster, (4) nilai kekerasan material lembaran aktual.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Bila patah terjadi pada arah lateral tertentu secara berulang, akar masalah umumnya bukan kekerasan baja melainkan kelonggaran guide post atau beban miring akibat CoP tidak seimbang. [S-2] [S-6] <strong>Latihan:</strong> Buat pohon keputusan singkat (fault tree) untuk menyelidiki kasus patahnya punch diameter 6 mm saat melubangi pelat 3,0 mm. [S-1] [S-2]</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada investigasi kegagalan di lantai produksi; pengujian metalografi lanjut dilakukan di laboratorium material.</p>
  <h4>Keterkaitan</h4><p>Menyambungkan pemeriksaan CoP (Bab 11) dan kekerasan perlakuan panas (Bab 13).</p>
  <h4>Kesalahan umum</h4><p>Langsung mengganti punch yang patah dengan suku cadang baru tanpa mencari penyebab misalignment atau slug macet.</p>
  </details>
  <details>
  <summary><h3>E. Dokumentasi Kartu Riwayat Die dan Pengelolaan Suku Cadang Kritis</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada membangun sistem rekam jejak berbasis jumlah pukulan, catatan perbaikan, dan stok suku cadang cepat aus (wear parts) untuk meminimalkan waktu henti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membangun sistem rekam jejak berbasis jumlah pukulan, catatan perbaikan, dan stok suku cadang cepat aus (wear parts) untuk meminimalkan waktu henti.</p>
  <h4>Poin bahasan</h4><p>Isi kartu riwayat die (die logbook): counter stroke, catatan tinggi burr, kedalaman regrinding kumulatif, penggantian pegas/lifter, serta daftar inventaris punch dan die insert cadangan.</p>
  <h4>Definisi &amp; notasi</h4><p>MTBF (Mean Time Between Failures); MTTR (Mean Time To Repair); total life expectancy (total strokes); minimum-maximum stock level.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kelompokkan komponen die menjadi kritis (waktu tunggu pengadaan lama/geometri khusus) dan standar (pegas, pilot, dowel pin); hitung stok pengaman berdasarkan laju pemakaian dan lead time pemasok.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pabrik stamping otomotif yang mencatat riwayat penggerindaan tiap die dapat memesan ulang insert baru tepat ketika sisa grind allowance tinggal 25%, menghindari penghentian lini darurat. [S-2] [S-6] <strong>Latihan:</strong> Rancang templat logbook 1 halaman berisi 8 kolom wajib untuk melacak riwayat pemeliharaan satu progressive die. [S-2]</p>
  <h4>Batas Cakupan</h4><p>Fokus pada manajemen perkakas; strategi pemeliharaan mesin press mengikuti pedoman pabrikan press.</p>
  <h4>Keterkaitan</h4><p>Mendukung keandalan suplai produksi massal pada studi kasus Bab 17 dan tata kelola Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengandalkan ingatan teknisi senior tanpa mencatat berapa kali dan berapa milimeter sebuah die sudah digerinda.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Keselamatan Press, Lockout/Tagout (LOTO), dan Ergonomi Kerja</h2></summary>
<p><strong>Catatan:</strong> Bab ini menekankan pengendalian risiko mekanik, bising, tepi tajam, serta standar keselamatan mesin press dan ergonominya untuk melindungi operator dan teknisi perawatan dari cedera berat.</p>
  <details>
  <summary><h3>A. Identifikasi Bahaya Mesin Press dan Pengamanan Titik Operasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada memetakan zona bahaya titik jepit (point of operation), ejeksi serpihan logam, serta pemilihan pengaman fisik atau elektronik sesuai jenis press.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan zona bahaya titik jepit (point of operation), ejeksi serpihan logam, serta pemilihan pengaman fisik atau elektronik sesuai jenis press.</p>
  <h4>Poin bahasan</h4><p>Pengaman tetap (fixed barrier guard), pengaman saling mengunci (interlocked guard), tirai cahaya (light curtain), kendali dua tangan (two-hand control), serta pemisahan risiko antara press mekanik full-revolution vs part-revolution.</p>
  <h4>Definisi &amp; notasi</h4><p>Point of operation; stopping time / stopping performance monitor; safety distance (D_s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung jarak aman minimum pemasangan tirai cahaya memakai prinsip kecepatan pendekatan tangan (umumnya 1,6 m/s) dikalikan waktu henti total sistem press ditambah faktor penetrasi.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Penggunaan two-hand control atau tirai cahaya hanya sah secara teknis pada press kopling-rem part-revolution yang mampu berhenti segera di tengah langkah; press full-revolution wajib memakai pengaman fisik terkunci. [S-2] [S-6] <strong>Latihan:</strong> Evaluasi risiko titik operasi pada press manual 60 ton part-revolution dan tentukan minimal dua lapis pengaman teknis yang sesuai. [S-2]</p>
  <h4>Batas Cakupan</h4><p>Prinsip mengacu pada standar keselamatan umum mesin press (seperti OSHA 1910.217 / ISO 16092); pastikan kepatuhan pada regulasi K3 nasional yang berlaku.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat wajib sebelum mengoperasikan lini otomasi Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Memasang tirai cahaya terlalu dekat ke die sehingga tangan operator masih sempat mencapai zona potong sebelum ram benar-benar berhenti.</p>
  </details>
  <details>
  <summary><h3>B. Prosedur Lockout/Tagout (LOTO) dan Penyangga Blok Pengaman (Die Blocks)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada menerapkan isolasi seluruh sumber energi berbahaya sebelum teknisi memasukkan tangan atau tubuh ke dalam ruang kerja die saat penyetelan atau servis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan isolasi seluruh sumber energi berbahaya sebelum teknisi memasukkan tangan atau tubuh ke dalam ruang kerja die saat penyetelan atau servis.</p>
  <h4>Poin bahasan</h4><p>Isolasi energi listrik, pneumatik, hidraulik, dan energi potensial gravitasi ram; pemasangan safety die block berpengunci (interlocked die block) untuk menahan berat ram.</p>
  <h4>Definisi &amp; notasi</h4><p>Zero energy state; interlock die block; LOTO tag &amp; personal padlock.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan 6 langkah LOTO standar: (1) hentikan dan beri tahu operator, (2) isolasi daya listrik dan udara, (3) pasang gembok dan tag pribadi, (4) buang energi tersisa, (5) pasang safety die block fisik di antara bolster dan ram, (6) verifikasi tombol start tidak menggerakkan mesin.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Ketika teknisi membersihkan slug macet di dalam progressive die, safety die block yang dihubungkan dengan kabel interlock listrik ke kontrol press mencegah ram turun secara tidak sengaja akibat kegagalan katup rem. [S-2] [S-6] <strong>Latihan:</strong> Susun daftar periksa LOTO 8 butir khusus untuk penggantian punch di dalam mesin press berkopling pneumatik 160 ton. [S-2] [S-6]</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk aktivitas penyetelan, pembersihan macet, dan perawatan; operasi normal menggunakan guard/sensor.</p>
  <h4>Keterkaitan</h4><p>Mengamankan prosedur regrinding dan bongkar-pasang die pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Hanya menekan tombol Emergency Stop tanpa mematikan isolasi energi utama dan tanpa memasang die block saat berada di zona bahaya.</p>
  </details>
  <details>
  <summary><h3>C. Pengendalian Kebisingan Impulsif dan Getaran Lantai Kerja</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada menekan tingkat bising hentakan pemotongan (impact noise) dan getaran struktur yang merusak pendengaran operator serta mengganggu presisi peralatan sekitar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menekan tingkat bising hentakan pemotongan (impact noise) dan getaran struktur yang merusak pendengaran operator serta mengganggu presisi peralatan sekitar.</p>
  <h4>Poin bahasan</h4><p>Sumber bising: tumbukan punch dengan lembaran, fraktur mendadak baja keras, pelepasan udara exhaust pneumatik, serta benturan slug/scrap pada chute.</p>
  <h4>Definisi &amp; notasi</h4><p>Sound pressure level (dB(A) dan peak dB(C)); batas pajanan kebisingan harian; shear angle peredam bising; muffler pneumatik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan langkah pengendalian berhierarki: modifikasi die (penambahan shear angle/staggered punch untuk memecah puncak energi), peredam suara (enclosure/muffler), isolasi dudukan anti-getaran pada kaki press, lalu APD pelindung telinga.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Penerapan sudut geser (shear angle) 2 derajat pada operasi blanking pelat tebal 3 mm tidak hanya memangkas gaya puncak tetapi juga menurunkan puncak kebisingan hentakan hingga sekitar 6–10 dB. [S-6] [S-2] <strong>Latihan:</strong> Usulkan 3 perbaikan rekayasa (non-APD) untuk lini press 120 spm yang saat ini terukur 96 dB(A) pada posisi operator. [S-6]</p>
  <h4>Batas Cakupan</h4><p>Memfokuskan pada kontrol sumber bising di area stamping; ambang batas pajanan merujuk pada regulasi K3 ketenagakerjaan setempat.</p>
  <h4>Keterkaitan</h4><p>Berkaitan langsung dengan penggunaan shear angle di Bab 4.C dan enclosure otomasi di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan earplug sebagai satu-satunya solusi tanpa memperbaiki suara knalpot udara atau benturan keras tanpa sudut geser.</p>
  </details>
  <details>
  <summary><h3>D. Bahaya Tepi Tajam, Burr, dan Manajemen Limbah Logam/Pelumas</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada mengurangi risiko sayatan kulit dari tepi koil/burr dan menangani residu pelumas serta kain majun terkontaminasi secara aman dan ramah lingkungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengurangi risiko sayatan kulit dari tepi koil/burr dan menangani residu pelumas serta kain majun terkontaminasi secara aman dan ramah lingkungan.</p>
  <h4>Poin bahasan</h4><p>Pemilihan sarung tangan tahan sayat (cut-resistant Level A3–A5 sesuai risiko), alat bantu pengumpan manual (tong/vacuum cup), tempat scrap tertutup, dan penampungan ceceran oli (spill tray/secondary containment).</p>
  <h4>Definisi &amp; notasi</h4><p>Cut resistance level (ANSI/ISEA 105 atau EN 388); secondary containment; B3/limbah terkontaminasi oli.</p>
  <h4>Rumus &amp; prosedur</h4><p>Larang operator meraih blank di dalam die dengan tangan kosong; sediakan alat pengait/penjepit bermaterial lunak (aluminium/kuningan) bila diperlukan, dan lakukan pemilahan scrap logam bersih dari limbah majun berminyak.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Penggunaan alat bantu magnet/penjepit dan sarung tangan tahan sayat saat menangani koil baja galvanis berburr tajam menurunkan insiden luka gores di area loading secara drastis. [S-2] [S-6] <strong>Latihan:</strong> Rancang standar APD dan penanganan material aman untuk tiga posisi: operator koil, inspektur burr, dan petugas pembuangan scrap. [S-2] [S-6]</p>
  <h4>Batas Cakupan</h4><p>Prinsip penanganan oli dan limbah disesuaikan dengan sistem manajemen lingkungan ISO 14001 serta regulasi lokal.</p>
  <h4>Keterkaitan</h4><p>Menjaga konsistensi pengumpulan limbah scrap dari layout strip Bab 10 dan pelumasan Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Memakai sarung tangan kain tipis biasa saat mengangkat pita scrap tipis yang justru mudah tersayat dan tersangkut.</p>
  </details>
  <details>
  <summary><h3>E. Ergonomi Penanganan Die Berat dan Stasiun Kerja Manual</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada merancang prosedur pengangkatan, pengangkutan, serta postur kerja operator untuk meminimalkan risiko cedera muskuloskeletal dan terjepitnya anggota tubuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang prosedur pengangkatan, pengangkutan, serta postur kerja operator untuk meminimalkan risiko cedera muskuloskeletal dan terjepitnya anggota tubuh.</p>
  <h4>Poin bahasan</h4><p>Berat mati die set, penggunaan overhead crane/die cart dengan roller table dan Quick Die Change (QDC), tinggi meja kerja ergonomis, serta pencegahan gerakan menjangkau berulang.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas angkat manual; die clamping/T-bolt; QDC roller bolster; lift table.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan setiap die memiliki lubang baut mata (eye bolt) atau alur garpu forklift yang diberi label berat total yang jelas; posisikan ketinggian loading/unloading antara pinggang dan siku operator.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Penggunaan die cart hidraulik sejajar ketinggian bolster memangkas waktu penggantian die sekaligus menghilangkan gerakan mendorong manual berisiko tinggi saat menyetel die 1,2 ton. [S-2] [S-6] <strong>Latihan:</strong> Identifikasi 3 risiko ergonomi pada stasiun blanking manual 40 ton dan usulkan perbaikan alat bantu yang berbiaya wajar. [S-2] [S-6]</p>
  <h4>Batas Cakupan</h4><p>Fokus pada interaksi operator dengan perkakas dan benda kerja di sekitar press.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan lingkungan kerja siap otomasi dan SMED/QDC pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengangkat die menggunakan rantai miring tajam di atas sudut 45 derajat tanpa menghitung penurunan kapasitas angkat sling.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Otomasi Pengumpanan Koil, Scrap Chute, dan Monitoring Beban Press</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas integrasi lini stamping otomatis mulai dari decoiler–straightener–servo feeder, perancangan scrap chute anti-macet, hingga sistem tonnage monitor untuk menjaga konsistensi produksi massal.</p>
  <details>
  <summary><h3>A. Rangkaian Decoiler, Straightener, dan Servo Roll Feeder</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada menghubungkan unit pengumpan koil otomatis untuk menjaga kerataan lembaran dan akurasi panjang pitch pada kecepatan tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan unit pengumpan koil otomatis untuk menjaga kerataan lembaran dan akurasi panjang pitch pada kecepatan tinggi.</p>
  <h4>Poin bahasan</h4><p>Fungsi decoiler (pelepas gulungan), straightener/leveler (penghilang coil set dan camber), loop pit (penyangga kendur untuk decoupling inersia), serta servo roll feeder yang disinkronkan sudut engkol.</p>
  <h4>Definisi &amp; notasi</h4><p>Coil set; passline height; feed angle window (misal 180–200 derajat); pitch accuracy (±0,05 mm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan ketinggian passline die persis sejajar dengan ketinggian rol keluar feeder; sediakan panjang loop yang cukup (umumnya minimal 10 kali pitch atau sesuai ketebalan) agar motor servo tidak menarik beban gulungan langsung.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Lini stamping otomotif untuk braket 2,0 mm menggunakan sensor ultrasonik/lengan penari di loop pit guna menjaga kestabilan pasokan strip menuju servo feeder pada 100 spm. [S-2] [S-6] <strong>Latihan:</strong> Hitung estimasi kebutuhan panjang waktu feeding (dalam milidetik) untuk press 120 spm bila jendela sudut umpan yang tersedia adalah 180 derajat. [S-2]</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk pengumpanan lembaran dari gulungan (coil); sistem transfer robot untuk blank tunggal di luar lingkup bab ini.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan kebutuhan akurasi pitch progressive die (Bab 11) dan strip layout (Bab 10).</p>
  <h4>Kesalahan umum</h4><p>Menyetel rol straightener terlalu kencang sehingga permukaan lembaran melengkung ke arah berlawanan (reverse bow) dan meninggalkan bekas penyok.</p>
  </details>
  <details>
  <summary><h3>B. Perancangan Scrap Chute, Shaker Conveyor, dan Pemisahan Produk</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada menjamin slug dan potongan scrap selalu mengalir turun keluar die tanpa menumpuk di bawah bolster maupun tercampur dengan produk jadi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjamin slug dan potongan scrap selalu mengalir turun keluar die tanpa menumpuk di bawah bolster maupun tercampur dengan produk jadi.</p>
  <h4>Poin bahasan</h4><p>Sudut kemiringan minimum chute (umumnya lebih dari 25–30 derajat untuk baja berminyak), permukaan rendah gesekan, penggunaan shaker/oscillating conveyor, serta diverter magnet atau pintu pemisah otomatis.</p>
  <h4>Definisi &amp; notasi</h4><p>Minimum chute angle; clearance drop-through bolster; stuck-scrap sensor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rancang bukaan lubang buang di sepatu die dan bolster selalu lebih besar minimal 1–2 mm di setiap sisi dibanding bukaan akhir land die; hindari sudut tajam atau kepala baut menonjol di dalam jalur jatuh scrap.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada pemotongan lubang baut berdiameter kecil dengan pelumas kental, penambahan saluran udara tiup (air blow) tersinkron atau shaker conveyor bawah bolster mencegah penumpukan slug yang kerap mematahkan punch. [S-2] [S-6] <strong>Latihan:</strong> Evaluasi desain bolster plate yang memiliki 4 lubang drop-through untuk mengetahui potensi hambatan jatuh slug berbentuk L sepanjang 35 mm. [S-2] [S-6]</p>
  <h4>Batas Cakupan</h4><p>Fokus pada jalur aliran scrap dari permukaan bawah die sampai bak penampung luar.</p>
  <h4>Keterkaitan</h4><p>Melengkapi strategi pencegahan slug pulling di dalam die pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan sudut chute terlalu landai (di bawah 20 derajat) sehingga slug tipis berminyak menempel dan menumpuk naik kembali ke dalam die.</p>
  </details>
  <details>
  <summary><h3>C. Monitoring Beban Press (Tonnage Monitor) dan Analisis Kurva Gaya</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada memanfaatkan sensor regangan (strain gauge) pada frame press untuk membaca profil gaya potong secara real-time dan mendeteksi penyimpangan proses.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memanfaatkan sensor regangan (strain gauge) pada frame press untuk membaca profil gaya potong secara real-time dan mendeteksi penyimpangan proses.</p>
  <h4>Poin bahasan</h4><p>Pembacaan kurva gaya-waktu (tonnage signature), ambang batas tinggi (high limit untuk deteksi double-blank/tumpul/material keras), ambang rendah (low limit untuk deteksi feed kosong/punch patah).</p>
  <h4>Definisi &amp; notasi</h4><p>Peak tonnage; reverse/snap-through tonnage (beban balik kejut saat fraktur); high/low alarm window.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan kalibrasi kurva baseline menggunakan material sesuai spesifikasi dan die baru tajam; tetapkan batas alarm atas sekitar +10%–15% di atas baseline normal dan batas bawah sekitar -10% untuk penghentian otomatis.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Analisis kurva tonnage monitor mendeteksi kenaikan beban potong bertahap 12% selama 60.000 pukulan akibat penumpulan tepi punch jauh sebelum tinggi burr melewati batas toleransi visual. [S-2] [S-6] <strong>Latihan:</strong> Interpretasikan tiga pola anomali kurva tonnage: (a) lonjakan tajam 180% satu kali; (b) puncak turun 20% secara mendadak; (c) kenaikan perlahan 10% selama dua minggu. [S-2]</p>
  <h4>Batas Cakupan</h4><p>Tonnage monitor mendeteksi perubahan beban global press; untuk deteksi punch sangat kecil yang kontribusinya di bawah 2% total beban, tetap dibutuhkan sensor in-die (Bab 11).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan perhitungan gaya geser teoretis (Bab 4.A) dengan pemeliharaan prediktif (Bab 14).</p>
  <h4>Kesalahan umum</h4><p>Menonaktifkan atau melebarkan batas alarm tonnage ke +40% agar mesin tidak sering berhenti sehingga fungsi proteksi hilang.</p>
  </details>
  <details>
  <summary><h3>D. Quick Die Change (QDC) dan Optimasi Waktu Setup</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada memangkas waktu henti penggantian die menggunakan prinsip SMED (Single-Minute Exchange of Die) dan standardisasi dimensi perkakas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memangkas waktu henti penggantian die menggunakan prinsip SMED (Single-Minute Exchange of Die) dan standardisasi dimensi perkakas.</p>
  <h4>Poin bahasan</h4><p>Standardisasi tinggi die tertutup (common shut height), klem hidraulik otomatis, pelat dasar sub-plate dengan alur pengarah (locating pin/key), serta pemisahan aktivitas internal vs eksternal setup.</p>
  <h4>Definisi &amp; notasi</h4><p>Common shut height; hydraulic die clamp; external setup vs internal setup.</p>
  <h4>Rumus &amp; prosedur</h4><p>Siapkan koil baru, kartu instruksi, dan die berikut beserta pembersihan di luar mesin saat produksi berjalan (external setup); gunakan mekanisme klem otomatis dan quick-connect untuk sensor/udara agar waktu henti internal minimal.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Standardisasi tinggi shut height dan konektor sensor cepat pada tiga progressive die serumpun memangkas waktu ganti die dari 45 menit menjadi di bawah 12 menit per pergantian. [S-2] [S-6] <strong>Latihan:</strong> Susun daftar aktivitas internal vs eksternal pada pergantian dua progressive die dan hitung estimasi penghematan waktu jika klem manual diganti klem hidraulik. [S-2] [S-6]</p>
  <h4>Batas Cakupan</h4><p>Fokus pada integrasi mekanis die-to-press; tidak membahas optimasi jadwal ERP pabrik secara luas.</p>
  <h4>Keterkaitan</h4><p>Meningkatkan pemanfaatan aset press otomatis dan mendukung ergonomi Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mengubah urutan setting shut height secara manual tanpa penandaan kode warna/datum sehingga berisiko menekan die terlalu dalam saat setup buru-buru.</p>
  </details>
  <details>
  <summary><h3>E. Pelacakan Data Produksi, OEE, dan Deteksi Dini Penyimpangan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada mengubah sinyal sensor press, jumlah stroke, dan waktu henti menjadi indikator kinerja lini (OEE) untuk perbaikan berkelanjutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah sinyal sensor press, jumlah stroke, dan waktu henti menjadi indikator kinerja lini (OEE) untuk perbaikan berkelanjutan.</p>
  <h4>Poin bahasan</h4><p>Tiga pilar OEE: Availability (waktu jalan aktual), Performance (kecepatan spm aktual vs desain), dan Quality (jumlah produk bebas cacat burr/dimensi); pengkodean alasan downtime.</p>
  <h4>Definisi &amp; notasi</h4><p>OEE = Availability * Performance * Quality; micro-stoppage; good-part yield.</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat secara otomatis stroke total, hitungan alarm sensor in-die, dan penyebab stop terlama setiap shift; fokuskan perbaikan pada 20% penyebab downtime terbesar (diagram Pareto).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Data pencatatan micro-stoppage mengungkap 38% waktu henti bulanan dipicu sensor pilot kotor; pada shift 480 menit (terencana 30 menit, gangguan 45 menit, kecepatan 90 dari 100 spm, scrap 1,5%), Availability = 405/450 = 90%, Performance = 90%, Quality = 98,5%, sehingga OEE = 0,90 * 0,90 * 0,985 ≈ 79,8%. [S-1] [S-2] <strong>Latihan:</strong> Hitung OEE satu shift (480 menit) bila waktu henti terencana 30 menit, gangguan sensor/feed 45 menit, kecepatan aktual 90 spm (desain 100 spm), dan scrap burr 1,5%. [S-1]</p>
  <h4>Batas Cakupan</h4><p>Memfokuskan pada parameter teknis lantai stamping; kalkulasi profitabilitas tingkat korporat berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menjadi indikator operasional bagi tata kelola produksi di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengejar angka Performance (kecepatan spm tinggi) tanpa menghitung penurunan Quality akibat burr dan getaran berlebih.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Studi Kasus Terpadu: Perancangan Pemotongan Braket dan Washer Otomotif</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengintegrasikan seluruh konsep mulai dari pemilihan material, gaya potong, clearance, tata letak strip, arsitektur die, standar toleransi, hingga verifikasi kualitas untuk dua komponen otomotif nyata.</p>
  <details>
  <summary><h3>A. Spesifikasi Produk, Material, dan Persyaratan Toleransi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada menerjemahkan gambar teknik pelanggan menjadi daftar persyaratan proses pemotongan yang terukur dan bebas ambiguitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerjemahkan gambar teknik pelanggan menjadi daftar persyaratan proses pemotongan yang terukur dan bebas ambiguitas.</p>
  <h4>Poin bahasan</h4><p>Analisis gambar kerja Braket Dudukan Sensor (SPHC tebal 2,5 mm, lubang baut 2x Ø8,5 mm, volume 600.000 pcs/tahun) dan Precision Washer (baja karbon sedang C45 spheroidized tebal 4,0 mm, volume 1.000.000 pcs/tahun).</p>
  <h4>Definisi &amp; notasi</h4><p>Toleransi DIN 6930-2 kelas m (braket) dan toleransi presisi VDI 2906 Blatt 5 (washer fineblanking); syarat arah serat dan batas burr maksimum.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi fitur kritis (CTQ: Critical to Quality), periksa rasio diameter lubang terkecil terhadap tebal (d/t), dan tentukan proses awal (progressive die konvensional vs fineblanking).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada Braket SPHC tebal 2,5 mm, rasio d/t lubang Ø8,5 mm adalah 3,4 (aman di atas batas minimum 1,0–1,2 untuk baja lunak), sedangkan Precision Washer tebal 4,0 mm mensyaratkan bidang geser penuh sehingga diarahkan ke fineblanking. [S-2] [S-4] [S-5] <strong>Latihan:</strong> Identifikasi tiga fitur CTQ dari sebuah gambar braket datar fiktif (tebal 2,0 mm, 3 lubang baut, 1 slot panjang) dan tentukan standar toleransi DIN 6930-2 yang sesuai. [S-4]</p>
  <h4>Batas Cakupan</h4><p>Membahas komponen datar atau pra-tekuk; proses pengelasan/pengecatan lanjutan tidak dihitung.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan seluruh standar kualitas dari Bab 7 dan material dari Bab 2 serta Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menerima gambar kerja dengan toleransi sudut dan ukuran umum kelas f (fine) pada stamping konvensional tanpa mengevaluasi biaya proses tambahan.</p>
  </details>
  <details>
  <summary><h3>B. Perhitungan Gaya Potong, Clearance, dan Pilihan Tonase Press</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada menghitung seluruh beban pemotongan, stripping, V-ring/counterforce, serta menentukan ukuran press dengan margin keamanan memadai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung seluruh beban pemotongan, stripping, V-ring/counterforce, serta menentukan ukuran press dengan margin keamanan memadai.</p>
  <h4>Poin bahasan</h4><p>Rekapitulasi keliling potong L tiap stasiun, perhitungan gaya potong F = S * t * L, gaya stripping, penentuan clearance nominal c = a_c * t, serta evaluasi snap-through shock.</p>
  <h4>Definisi &amp; notasi</h4><p>S (kuat geser SPHC ≈ 310–350 MPa; C45 spheroidized ≈ 420–450 MPa); margin keamanan press (umumnya +25%–30% di atas beban kerja).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung gaya per stasiun terlebih dahulu, periksa potensi pengurangan beban puncak memakai shear angle atau pemotongan bertahap (stepped punches), lalu cocokkan dengan kapasitas press yang tersedia.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk Braket SPHC 2,5 mm dengan keliling potong total 340 mm, gaya potong total ≈ 297,5 kN (30,3 ton); ditambah stripping 8% menjadi ~321 kN (32,7 ton) sehingga press 60 ton memberikan margin aman dan kekakuan ram baik. [S-1] [S-2] <strong>Latihan:</strong> Lakukan perhitungan lengkap gaya potong, gaya V-ring (30%), gaya counterforce (15%), dan margin kapasitas press untuk Precision Washer Ø48/Ø24 mm tebal 4,0 mm. [S-5]</p>
  <h4>Batas Cakupan</h4><p>Menggunakan kuat geser nominal material suhu ruang; fluktuasi kekerasan antar-lot wajib diperiksa saat tryout.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan rumus utama gaya potong Bab 4, clearance Bab 3, dan triple-action Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Memilih press yang tonase nominalnya pas 100% dengan gaya potong tanpa margin untuk variasi kekerasan koil dan penumpulan punch.</p>
  </details>
  <details>
  <summary><h3>C. Perancangan Tata Letak Strip dan Pemilihan Material Perkakas</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada menyusun konfigurasi strip final yang hemat bahan sekaligus memilih kombinasi baja perkakas dan coating optimal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun konfigurasi strip final yang hemat bahan sekaligus memilih kombinasi baja perkakas dan coating optimal.</p>
  <h4>Poin bahasan</h4><p>Penentuan lebar koil W, pitch A, bridge C, edge margin B, efisiensi material eta_m, serta keputusan baja D2/SKD11 + TiCN untuk braket vs baja PM + AlCrN untuk fineblanking washer.</p>
  <h4>Definisi &amp; notasi</h4><p>Efisiensi strip (%); estimasi konsumsi tonase baja per tahun; interval regrinding target (strokes).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan dua kandidat layout (lurus vs miring/ganda) secara biaya neto; tentukan kekerasan target punch/die dan ketebalan minimum land untuk mencapai umur pakai target minimal 5 tahun.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Susunan staggered pada washer Ø48 mm menaikkan efisiensi material hampir 8% dibanding single-row, yang pada volume 1 juta buah/tahun menghemat puluhan ton baja karbon setiap tahunnya. [S-1] [S-5] <strong>Latihan:</strong> Bandingkan estimasi biaya tahunan antara memakai punch D2 tanpa coating (regrinding tiap 40.000 stroke) dan D2 berlapis TiCN (regrinding tiap 120.000 stroke) untuk braket 600.000 pcs/tahun. [S-2]</p>
  <h4>Batas Cakupan</h4><p>Angka biaya perkakas bersifat komparatif untuk demonstrasi teknik keputusan; harga aktual bergantung wilayah dan volume.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 10 (strip layout) dan Bab 13 (baja perkakas &amp; coating).</p>
  <h4>Kesalahan umum</h4><p>Menyamaratakan material punch untuk kedua produk tanpa memperhitungkan beban hidrostatik tinggi pada operasi fineblanking.</p>
  </details>
  <details>
  <summary><h3>D. Rencana Validasi Tryout, Uji Mutu, dan Pemantauan Kapabilitas</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada menyusun protokol serah terima die (First Article Inspection / FAI) dan rencana pengendalian statistik (SPC) selama produksi massal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun protokol serah terima die (First Article Inspection / FAI) dan rencana pengendalian statistik (SPC) selama produksi massal.</p>
  <h4>Poin bahasan</h4><p>Pengukuran dimensi lubang/kontur, tinggi burr, fraksi burnish zone (VDI 2906), uji kerataan, serta perhitungan indeks kapabilitas proses Cp dan Cpk pada batch awal.</p>
  <h4>Definisi &amp; notasi</h4><p>Cp, Cpk (target umum otomotif ≥ 1,33 atau 1,67 untuk CTQ); sampling plan; control chart.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan uji coba bertahap (misal 300 buah awal pada kecepatan kerja normal), ukur minimal 30 sampel acak untuk fitur CTQ, pastikan tidak ada slug pulling atau misfeed, lalu tetapkan frekuensi cek operator per shift.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada fitur diameter lubang Ø8,5 mm dengan toleransi ±0,10 mm, pemantauan nilai rata-rata dan standar deviasi membantu memicu jadwal regrinding ketika ukuran lubang mendekati batas bawah sebelum produk ditolak. [S-3] [S-4] <strong>Latihan:</strong> Susun tabel rencana inspeksi (control plan) berisi 5 baris parameter: dimensi kritis, tinggi burr, burnish zone, pitch strip, dan beban tonnage monitor beserta alat ukur dan frekuensinya. [S-4]</p>
  <h4>Batas Cakupan</h4><p>Mencakup verifikasi geometris pasca-pemotongan; uji lelah atau korosi komponen rakitan berada di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan mutu potong (Bab 7), sensor (Bab 11), dan manajemen riwayat die (Bab 14).</p>
  <h4>Kesalahan umum</h4><p>Menyetujui produksi massal hanya dari 3 buah sampel potong pada kecepatan manual (inching mode) tanpa uji lari kontinu pada kecepatan penuh.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi Risiko Kegagalan (Process FMEA) Ringkas</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada menerapkan pemetaan mode kegagalan proses stamping beserta mitigasi teknis sebelum lini dilepas ke produksi rutin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan pemetaan mode kegagalan proses stamping beserta mitigasi teknis sebelum lini dilepas ke produksi rutin.</p>
  <h4>Poin bahasan</h4><p>Identifikasi risiko utama: burr melebihi batas, dimensi lubang bergeser (pilot/pitch error), double hit merusak die, slug mark, dan retak tepi akibat variasi material.</p>
  <h4>Definisi &amp; notasi</h4><p>Severity (S), Occurrence (O), Detection (D), dan Action Priority / RPN (S * O * D).</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutkan potensi kegagalan berdasarkan keparahan dan kemudahan deteksi; prioritaskan tindakan pencegahan mekanis (poka-yoke, sensor in-die, clearance presisi) dibanding inspeksi manual semata.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Penggunaan sensor pilot in-die dan tonnage monitor secara signifikan menurunkan nilai Detection (D) dan Occurrence (O) untuk kegagalan double hit yang sebelumnya mengancam keselamatan dan aset die mahal. [S-2] [S-6] <strong>Latihan:</strong> Buat tabel PFMEA 4 baris untuk operasi blanking-piercing braket otomotif mencakup mode gagal, dampak, penyebab, kontrol pencegahan/deteksi, dan tindakan perbaikan. [S-2]</p>
  <h4>Batas Cakupan</h4><p>Ringkasan PFMEA ini berfungsi sebagai contoh praktis lintas disiplin; implementasi standar IATF 16949 penuh dirujuk ke pedoman mutu otomotif resmi.</p>
  <h4>Keterkaitan</h4><p>Menyatukan kendali teknis Bab 11–16 menuju tata kelola final di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengisi skor PFMEA secara seragam dan optimis untuk semua item sehingga risiko kritis seperti slug pulling tidak mendapat prioritas pencegahan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Sintesis Tata Kelola, Standar Kesiapan Produksi, dan Transisi Lanjutan</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum alur kerja rekayasa pemotongan lembaran dari konsep hingga produksi berkelanjutan serta menyusun jembatan ke topik springback/tryout (Buku 39) dan studi kasus terintegrasi otomotif (Buku 40).</p>
  <details>
  <summary><h3>A. Peta Keputusan Terpadu: Shearing vs Blanking vs Fineblanking</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada menyediakan kerangka pengambilan keputusan cepat untuk memilih metode pemotongan terbaik berdasarkan ketebalan, geometri, kualitas tepi, dan volume tahunan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyediakan kerangka pengambilan keputusan cepat untuk memilih metode pemotongan terbaik berdasarkan ketebalan, geometri, kualitas tepi, dan volume tahunan.</p>
  <h4>Poin bahasan</h4><p>Konsolidasi kriteria pemilihan: kebutuhan zona burnish penuh, rasio d/t lubang, toleransi DIN 6930-2 vs VDI 2906 Blatt 5, biaya perkakas, serta laju produksi spm.</p>
  <h4>Definisi &amp; notasi</h4><p>Decision tree multi-kriteria; rentang tebal ekonomis; target kualitas tepi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dari evaluasi fungsi tepi potong (kritis kontak/geser atau struktural biasa), lanjutkan pengecekan volume tahunan untuk memilih die sederhana/compound/progressive/fineblanking, lalu verifikasi kesiapan press.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Sebuah pelat sproket dengan kebutuhan bidang geser penuh lebih dari 90% dan volume 300.000 pcs/tahun langsung diarahkan ke fineblanking, sedangkan pelat penutup lubang umum volume 150.000 pcs cukup dengan blanking konvensional. [S-2] [S-4] [S-5] <strong>Latihan:</strong> Tentukan rute proses terbaik (single/compound/progressive/fineblanking/laser) untuk 4 contoh produk baru dengan variasi volume dan syarat toleransi berbeda. [S-2]</p>
  <h4>Batas Cakupan</h4><p>Menjadi ringkasan akhir cakupan pemotongan dingin; pemotongan termal (laser/plasma) hanya disebut sebagai pembanding volume rendah.</p>
  <h4>Keterkaitan</h4><p>Merangkum keseluruhan keputusan teknis dari Bab 1 hingga Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Memilih satu teknologi tunggal untuk semua komponen di pabrik tanpa menguji titik impas volume maupun syarat fungsional tepi potong.</p>
  </details>
  <details>
  <summary><h3>B. Daftar Periksa Kesiapan Produksi (Production Readiness Checklist)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada memastikan seluruh aspek desain die, keselamatan, sensor, perawatan, dan dokumen mutu telah terpenuhi sebelum tombol produksi massal dinyalakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan seluruh aspek desain die, keselamatan, sensor, perawatan, dan dokumen mutu telah terpenuhi sebelum tombol produksi massal dinyalakan.</p>
  <h4>Poin bahasan</h4><p>Verifikasi silang dokumen: gambar die final, sertifikat material lembaran &amp; perkakas, hasil uji heat treatment/coating, kalibrasi sensor in-die &amp; tonnage monitor, prosedur LOTO, dan rencana inspeksi operator.</p>
  <h4>Definisi &amp; notasi</h4><p>Gate review checklist; sign-off lintas fungsi (engineering, produksi, QA, K3, maintenance).</p>
  <h4>Rumus &amp; prosedur</h4><p>Laksanakan rapat tinjauan gerbang produksi (gate review); tidak boleh ada item merah pada aspek keselamatan (guard/LOTO) maupun proteksi kerusakan die (pilot sensor/die block) saat peluncuran.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Kegagalan kecil seperti tidak tersedianya punch cadangan atau belum berfungsinya timer jendela sensor sering menjadi penyebab utama keterlambatan peluncuran (ramp-up delay) minggu pertama. [S-2] <strong>Latihan:</strong> Susun checklist 10 butir (masing-masing 2 butir dari area desain die, QA, K3, otomasi/sensor, dan perawatan) beserta kriteria lulus biner (ya/tidak). [S-2]</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk serah terima lini stamping baru maupun modifikasi besar pada die eksisting.</p>
  <h4>Keterkaitan</h4><p>Menutup siklus operasional dari studi kasus Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Meloloskan pelepasan produksi dengan syarat 'disusul kemudian' untuk komponen pengaman titik operasi atau sensor proteksi misfeed.</p>
  </details>
  <details>
  <summary><h3>C. Metrik Kinerja Operasional dan Pengelolaan Pengetahuan Bengkel Die</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada menetapkan KPI teknis-operasional dan sistem dokumentasi pembelajaran agar keahlian pemecahan masalah tersimpan di organisasi, bukan hanya di individu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan KPI teknis-operasional dan sistem dokumentasi pembelajaran agar keahlian pemecahan masalah tersimpan di organisasi, bukan hanya di individu.</p>
  <h4>Poin bahasan</h4><p>KPI utama: yield material (%), scrap rate akibat burr/dimensi (%), MTBF/MTTR die, konsumsi biaya perkakas per 1.000 pcs, serta catatan keselamatan (insiden/near-miss).</p>
  <h4>Definisi &amp; notasi</h4><p>Cost per thousand strokes; die cost per part; lessons learned database.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan tinjauan bulanan terhadap grafik tren KPI dan kompilasi setiap kasus perbaikan menarik (seperti solusi slug pulling atau modifikasi clearance lokal) ke dalam panduan desain internal perusahaan.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Dokumentasi standar clearance dan geometri slug relief berbasis pengalaman historis pabrik mempercepat waktu pengembangan die baru hingga puluhan persen sekaligus mengurangi iterasi tryout. [S-2] [S-6] <strong>Latihan:</strong> Rancang dasbor ringkas berisi 5 KPI utama lini shearing/blanking beserta rumus, sumber data, dan ambang eskalasi perbaikan. [S-2] [S-6]</p>
  <h4>Batas Cakupan</h4><p>Fokus pada KPI teknis lantai produksi; indikator finansial makro dikelola manajemen atas.</p>
  <h4>Keterkaitan</h4><p>Memperkuat keberlanjutan sistem pemeliharaan (Bab 14) dan OEE (Bab 16).</p>
  <h4>Kesalahan umum</h4><p>Mengumpulkan puluhan laporan PDF riwayat kerusakan tanpa pernah mengekstraknya kembali ke aturan desain perkakas baru.</p>
  </details>
  <details>
  <summary><h3>D. Integrasi dengan Standar Industri dan Kepatuhan Regulasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada merangkum standar teknis internasional dan dokumen acuan yang menjadi bahasa bersama antara perancang, pembuat die, pemasok material, dan pelanggan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum standar teknis internasional dan dokumen acuan yang menjadi bahasa bersama antara perancang, pembuat die, pemasok material, dan pelanggan.</p>
  <h4>Poin bahasan</h4><p>Peran DIN 6930-2 (toleransi stamping baja), VDI 2906 Blatt 2 &amp; 5 (evaluasi zona potong konvensional dan halus), standar bahan JIS/DIN/ASTM, serta prinsip keselamatan kerja mesin press.</p>
  <h4>Definisi &amp; notasi</h4><p>Normative reference; sertifikat mutu 3.1 (EN 10204); audit kesesuaian berkala.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lampirkan referensi standar lengkap (kode, judul, dan kelas toleransi) pada setiap dokumen pemesanan (PO/RFQ) material dan perkakas agar tidak muncul sengketa interpretasi saat inspeksi penerimaan.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Menuliskan 'potong rapi bebas burr' pada RFQ selalu memicu konflik komersial; menuliskan kelas toleransi DIN 6930-2 dan batas tinggi burr terukur dalam milimeter memberikan dasar inspeksi objektif. [S-3] [S-4] <strong>Latihan:</strong> Perbaiki 3 kalimat spesifikasi pemesanan yang ambigu menjadi klausul teknis terukur merujuk pada VDI 2906 dan DIN 6930-2. [S-3] [S-4]</p>
  <h4>Batas Cakupan</h4><p>Standar dirujuk sesuai lingkup teknis pemotongan; selalu pastikan edisi terbaru sebelum dipakai dalam kontrak resmi.</p>
  <h4>Keterkaitan</h4><p>Mengikat konsistensi seluruh sumber primer [S-1] hingga [S-6] dalam buku ini.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan referensi standar kedaluwarsa tanpa memeriksa apakah kelas toleransi atau simbol inspeksinya telah direvisi.</p>
  </details>
  <details>
  <summary><h3>E. Jembatan Transisi Menuju Buku 39 dan Buku 40</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada menutup bahasan pemotongan lembaran datar dan mengarahkan pembaca menuju tahap lanjutan pembentukan bentuk akhir, tryout springback, dan integrasi komponen otomotif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menutup bahasan pemotongan lembaran datar dan mengarahkan pembaca menuju tahap lanjutan pembentukan bentuk akhir, tryout springback, dan integrasi komponen otomotif.</p>
  <h4>Poin bahasan</h4><p>Keterbatasan operasi pemotongan semata: begitu lembaran ditekuk atau ditarik setelah blanking, muncul masalah pembalikan elastis (springback), kompensasi permukaan die, dan iterasi tryout.</p>
  <h4>Definisi &amp; notasi</h4><p>Blank preparation untuk forming/drawing; residual edge stress; transisi proses.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan hasil blank datar yang bebas burr dan memiliki orientasi serat benar dari buku ini sebagai input bersih bagi analisis tekuk, penarikan dalam, serta simulasi springback di tahap berikutnya.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Kualitas tepi hasil blanking dan arah serat sangat menentukan apakah flensa komponen otomotif akan retak (edge cracking) saat ditarik atau memicu variasi springback pada Buku 39 serta studi kasus terintegrasi Buku 40. [S-2] [S-6] <strong>Latihan:</strong> Rangkum 3 hal dari Buku 38 yang wajib diverifikasi sebelum sebuah blank datar diserahkan ke lini bending/forming untuk uji tryout springback.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas metode kompensasi springback atau metalurgi tempa/pengecoran yang menjadi materi inti dua buku berikutnya.</p>
  <h4>Keterkaitan</h4><p>Menjadi penutup resmi Buku 38 sekaligus pengantar logis menuju Buku 39 (Springback dan Tryout) dan Buku 40 (Studi Kasus Otomotif).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan retak mikro tepi blank (edge damage) lalu menyalahkan perhitungan springback saat terjadi kegagalan pada proses tekuk lanjutan.</p>
  </details>
</details>

<h2>Daftar Pustaka dan Sumber Primer</h2>
<ul>
<li><strong>[S-1]</strong> Groover, M. P. (2020). <em>Fundamentals of Modern Manufacturing: Materials, Processes, and Systems</em>, 7th Edition. Hoboken, NJ: John Wiley &amp; Sons. (Acuan dasar gaya potong geser <em>F = S·t·L</em>, <em>die clearance</em> <em>c = a<sub>c</sub>·t</em>, gaya <em>stripping</em>, dan tata letak strip.)</li>
<li><strong>[S-2]</strong> ASM International (2006). <em>ASM Handbook, Volume 14B: Metalworking — Sheet Forming</em>. Materials Park, OH: ASM International. Tersedia di: <a href="https://dl.asminternational.org/technical-books/book/chapter-pdf/407662/t53500001.pdf">https://dl.asminternational.org/technical-books/book/chapter-pdf/407662/t53500001.pdf</a>. (Acuan blanking, piercing, fineblanking, baja perkakas, cacat tepi, dan praktik <em>progressive die</em>.)</li>
<li><strong>[S-3]</strong> Verein Deutscher Ingenieure (VDI). <em>VDI 2906 Blatt 2 &amp; Blatt 5: Quality of cut faces of (sheet) metal parts after cutting, blanking, trimming or piercing</em>. Tersedia di: <a href="https://www.vdi.de/en/home/vdi-standards/details/vdi-2906-blatt-2-quality-of-cut-faces-of-sheet-metal-parts-after-cutting-blanking-trimming-or-piercing-shearing-form-of-sheared-edge-und-characteristic-values">https://www.vdi.de/en/home/vdi-standards/details/vdi-2906-blatt-2-quality-of-cut-faces-of-sheet-metal-parts-after-cutting-blanking-trimming-or-piercing-shearing-form-of-sheared-edge-und-characteristic-values</a>. (Standar zona potong: <em>rollover</em>, <em>burnish</em>, <em>fracture</em>, dan <em>burr</em>.)</li>
<li><strong>[S-4]</strong> Deutsches Institut für Normung (DIN). <em>DIN 6930-2: Stamping parts of steel — General tolerances</em>. Berlin: Beuth Verlag. (Standar toleransi umum komponen stamping baja kelas <em>f</em>, <em>m</em>, <em>g</em>, dan <em>sg</em> serta evaluasi bidang potong.)</li>
<li><strong>[S-5]</strong> Feintool AG (2025). <em>Fineblanking Technical Guide</em>. Lyss: Feintool International Holding AG. Tersedia di: <a href="https://www.feintool.com/wp-content/uploads/2025/10/feintool-fineblanking-seating-components-ebook.pdf">https://www.feintool.com/wp-content/uploads/2025/10/feintool-fineblanking-seating-components-ebook.pdf</a>. (Acuan <em>triple-action press</em>, V-ring, <em>clearance</em> ~0,5% <em>t</em>, <em>die roll</em> 0–5% <em>t</em>, dan toleransi kerataan.)</li>
<li><strong>[S-6]</strong> Kalpakjian, S., &amp; Schmid, S. R. (2020). <em>Manufacturing Engineering and Technology</em>, 8th Edition. Pearson. (Acuan <em>shear angle</em>, <em>angular clearance</em>, metalurgi baja perkakas kerja dingin, pelumasan EP, serta pengendalian kebisingan press.)</li>
</ul>
