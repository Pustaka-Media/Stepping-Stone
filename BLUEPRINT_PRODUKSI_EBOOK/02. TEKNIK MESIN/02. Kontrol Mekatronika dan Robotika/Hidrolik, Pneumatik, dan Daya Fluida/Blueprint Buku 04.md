<h1>Unit Tenaga Hidrolik: Reservoir, Filter, Pendingin, dan Akumulator</h1>

<h2>Daftar Bab Buku 04</h2>

<p><strong>Batas Cakupan:</strong> Power pack/HPU (hydraulic power unit): reservoir, pengisi minyak, breather, return line; filter tekanan, hisap, dan balik; indikator clogging; heat exchanger (air/oli dan air/air) dan pengendalian temperatur; akumulator (bladder, piston, diaphragm) dan fungsinya — peredam denyutan, penyimpan energi darurat; penata pipa, manifold, selang fleksibel, sambungan dan perlindungan dari ledakan selang. Tidak membahas perancangan internal pompa, katup proporsional/servo, atau aktuator silinder/motor hidrolik secara mendalam karena dicakup pada buku terpisah dalam rumpun Hidrolik, Pneumatik, dan Daya Fluida.</p>

<h2>Sumber Rujukan Primer</h2>
<ul>
  <li>Esposito, A. (2009). <em>Fluid Power with Applications</em> (7th ed.). Pearson. ISBN 978-0-13-513690-4.</li>
  <li>Parr, A. (2011). <em>Hydraulics and Pneumatics: A Technician's and Engineer's Guide</em> (3rd ed.). Butterworth-Heinemann. ISBN 978-0-08-096674-8.</li>
  <li>ISO 4413. <em>Hydraulic fluid power — General rules and safety requirements for systems and their components</em>. International Organization for Standardization.</li>
  <li>ISO 4406. <em>Hydraulic fluid power — Fluids — Method for coding the level of contamination by solid particles</em>. International Organization for Standardization.</li>
  <li>ISO 16889:2022. <em>Hydraulic fluid power — Filters — Multi-pass method for evaluating filtration performance of a filter element</em>. International Organization for Standardization.</li>
  <li>ISO 11171:2022. <em>Hydraulic fluid power — Calibration of automatic particle counters for liquids</em>. International Organization for Standardization.</li>
  <li>ISO 8434-1/-3 &amp; ISO 6164. <em>Metallic tube connections for fluid power and four-screw one-piece square flange connections</em>. International Organization for Standardization.</li>
</ul>

<details>
<summary><h2>Bab 1: Arsitektur dan Fungsi Utama Unit Tenaga Hidrolik (HPU)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan HPU sebagai kesatuan untuk membangkitkan, mengondisikan, dan menyediakan fluida bagi sistem daya hidrolik. Pembahasan mencakup komponen utama, tata letak, hubungan daya dan aliran, serta batas tanggung jawab HPU terhadap komponen lain. Perancangan internal pompa, katup proporsional atau servo, dan aktuator dibatasi pada hubungan antarmuka dan diserahkan kepada buku terkait.</p>
  <details>
  <summary><h3>A. Peran HPU sebagai pusat pembangkitan, pengondisian, dan penyimpanan fluida</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan alur energi dan fluida dari penggerak utama hingga saluran keluar HPU. Fungsi reservoir, pengisian minyak, breather, dan saluran balik dibahas sebagai bagian pengondisian fluida.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat mengidentifikasi fungsi reservoir, pengisi minyak, breather, dan return line pada diagram HPU. Pembaca dapat memperkirakan volume reservoir dari laju alir pompa dengan menggunakan kaidah praktis yang dinyatakan beserta asumsi satuannya.</p>
  <h4>Poin bahasan</h4>
  <p>HPU menerima daya mekanis dari motor atau penggerak lain, lalu pompa mengubahnya menjadi aliran fluida bertekanan untuk melayani rangkaian. Reservoir menampung persediaan minyak, membantu pelepasan udara dan panas, serta memberi ruang perubahan volume selama operasi. Pengisi minyak menyediakan jalur pengisian, breather memungkinkan pertukaran udara sambil membatasi masuknya kontaminan, sedangkan return line mengembalikan fluida ke reservoir. Sebagai perkiraan awal, volume reservoir sering dipilih sekitar 3 sampai 5 kali angka laju alir pompa dalam L/min, dengan hasil ditafsirkan dalam liter dan diverifikasi terhadap siklus kerja serta kebutuhan sistem (Esposito, A. (2009). Fluid Power with Applications (7th ed.). Pearson. ISBN 978-0-13-513690-4.).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>HPU adalah rakitan yang mengubah daya penggerak menjadi pasokan energi hidrolik dan mengondisikan fluida sebelum serta sesudah digunakan. Q_p adalah laju alir pompa dalam L/min atau m³/s; V_r adalah volume reservoir dalam L atau m³. Kaidah V_r = kQ_p menggunakan nilai numerik Q_p dalam L/min, V_r dalam L, dan faktor tak berdimensi k dalam menit, lazimnya 3 sampai 5 menit sebagai pedoman awal, bukan hukum universal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Perkiraan awal: V_r = kQ_p, dengan Q_p dinyatakan dalam L/min dan k = 3 sampai 5 menit sehingga V_r diperoleh dalam L. Prosedur: tentukan laju alir nominal, kalikan dengan nilai k yang dipilih, lalu periksa kembali volume minimum, ruang bebas, deaerasi, temperatur, dan kondisi siklus kerja berdasarkan kebutuhan instalasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Q_p = 40 L/min dan dipilih k = 4 menit. V_r = 4 menit × 40 L/min = 160 L. Jadi, volume reservoir awal yang diperkirakan adalah 160 L, sebelum pemeriksaan kebutuhan instalasi. Latihan: Q_p = 25 L/min dan k = 3,5 menit; hitung perkiraan V_r dalam liter.</p>
  <h4>Batas Cakupan</h4>
  <p>Perkiraan volume reservoir bukan pengganti validasi termal, pemeriksaan ruang bebas, atau analisis siklus kerja. Pemilihan pompa dan perancangan internalnya dibahas dalam bagian atau buku pompa tersendiri.</p>
  <h4>Keterkaitan</h4>
  <p>Pemahaman alur fluida dan fungsi reservoir menjadi prasyarat untuk mengenali komponen pengondisian pada subbab B. Susunan alur yang sama menjadi dasar untuk membandingkan konfigurasi fisik HPU pada subbab C.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum adalah mengalikan angka laju alir dalam L/min dengan faktor tanpa menjelaskan bahwa faktor tersebut berdimensi menit. Nyatakan satuan pada setiap langkah dan perlakukan hasil sebagai perkiraan awal, bukan ukuran final untuk semua kondisi.</p>
  </details>
  <details>
  <summary><h3>B. Komponen inti HPU: motor penggerak, pompa, reservoir, filter, pendingin, akumulator</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menelusuri fungsi dan hubungan antarkomponen utama HPU tanpa membahas desain internal pompa atau akumulator secara mendalam. Perhatian diberikan pada penempatan filter, indikasi penyumbatan, pengendalian temperatur, dan alur fluida.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat memetakan motor, pompa, reservoir, filter, pendingin, dan akumulator pada diagram HPU serta menyatakan fungsi masing-masing. Pembaca dapat menghitung rasio beta filter dan energi panas dari data massa, kalor jenis, serta perubahan temperatur.</p>
  <h4>Poin bahasan</h4>
  <p>Motor menyediakan daya mekanis, pompa menghasilkan aliran, sedangkan reservoir, filter, pendingin, dan akumulator mendukung pengondisian serta ketersediaan energi fluida. Filter hisap, tekanan, dan balik memiliki posisi serta konsekuensi operasi yang berbeda; indikator clogging memberi peringatan penurunan kondisi elemen, tetapi penafsiran harus mengikuti batas tekanan diferensial pabrikan. Efektivitas penangkapan partikel dapat dinyatakan melalui rasio beta, yaitu jumlah partikel di hulu yang berukuran sekurang-kurangnya ukuran acuan dibagi jumlah partikel di hilir pada ukuran acuan yang sama. Beban panas dapat diperkirakan dengan Q_h = m·c·ΔT, sedangkan pemilihan penukar panas air/oli atau air/air bergantung pada media yang dipertukarkan dan kebutuhan pembuangan panas (Parr, A. (2011). Hydraulics and Pneumatics: A Technician's and Engineer's Guide (3rd ed.). Butterworth-Heinemann. ISBN 978-0-08-096674-8.).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio beta filter, β_x, adalah N_hulu/N_hilir untuk partikel berukuran sekurang-kurangnya x μm pada kondisi pengujian tertentu; efisiensi fraksionalnya η_x = (1 − 1/β_x) × 100%. Q_h adalah energi panas dalam J, m adalah massa dalam kg, c adalah kalor jenis dalam J/(kg·K), dan ΔT adalah perubahan temperatur dalam K atau °C untuk selisih temperatur. Penukar panas air/oli memindahkan panas antara minyak dan air; penukar air/air memindahkan panas antara dua aliran air.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rasio beta: β_x = N_hulu/N_hilir; efisiensi: η_x = (1 − 1/β_x) × 100%. Panas sensibel: Q_h = m·c·ΔT. Prosedur: tentukan ukuran acuan x dan jumlah partikel hulu serta hilir pada kondisi pengujian yang sama; hitung β_x, lalu hitung efisiensi bila diperlukan. Untuk panas, samakan satuan m, c, dan ΔT, kemudian kalikan ketiganya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk partikel sekurang-kurangnya 10 μm, N_hulu = 10.000 dan N_hilir = 100. Maka β₁₀ = 10.000/100 = 100 dan η₁₀ = (1 − 1/100) × 100% = 99%. Untuk minyak bermassa 2 kg, c = 2.000 J/(kg·K), dan ΔT = 5 K, Q_h = 2 × 2.000 × 5 = 20.000 J. Latihan: N_hulu = 8.000 dan N_hilir = 200 pada ukuran acuan sama; hitung β_x dan η_x.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan panas sensibel tidak mencakup seluruh analisis perpindahan panas, rugi, atau kapasitas pendingin yang diperlukan untuk pemilihan akhir penukar panas. Pemilihan elemen filter, batas kebersihan, dan penggantian elemen harus mengikuti spesifikasi sistem serta produsen.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menggunakan pemahaman alur fluida dari subbab A dan mengenalkan komponen yang perlu ditempatkan dalam suatu tata letak. Fungsi masing-masing komponen menjadi dasar membandingkan konfigurasi HPU pada subbab C.</p>
  <h4>Kesalahan umum</h4>
  <p>Rasio beta bukan persentase efisiensi; β₁₀ = 100 berarti efisiensi fraksional 99%, bukan 100%. Pada perhitungan panas, jangan mencampur massa dalam kg dengan kalor jenis berbasis gram tanpa konversi satuan.</p>
  </details>
  <details>
  <summary><h3>C. Klasifikasi tata letak HPU: L-shaped, overhead, dan konfigurasi terpisah</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membandingkan tata letak berbentuk L, overhead, dan konfigurasi terpisah dari sisi susunan komponen serta kebutuhan ruang. Pembahasan juga mempertimbangkan akses servis, jalur pipa, ventilasi, dan pemisahan sumber panas atau getaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat mengenali tiga konfigurasi HPU dari skema sederhana dan mengidentifikasi implikasi penempatannya. Pembaca dapat menyusun daftar pemeriksaan tata letak yang mencakup akses perawatan, jalur fluida, dan keselamatan.</p>
  <h4>Poin bahasan</h4>
  <p>Pada konfigurasi L-shaped, komponen disusun pada dua bidang yang membentuk sudut sehingga dapat menyesuaikan ruang instalasi, tetapi ruang servis pada kedua sisi harus dijaga. Tata letak overhead menempatkan sebagian unit atau komponennya di atas mesin atau area kerja; penilaian harus mencakup akses, penyangga, beban, dan risiko kebocoran terhadap area di bawahnya. Konfigurasi terpisah menempatkan komponen HPU pada lokasi berbeda, sehingga jalur pipa atau selang, rugi tekanan, perlindungan mekanis, dan kemudahan isolasi perlu diperiksa. Pemilihan tata letak mempertimbangkan kebutuhan operasi dan pemeliharaan, bukan sekadar luas tapak (Esposito, A. (2009). Fluid Power with Applications (7th ed.). Pearson. ISBN 978-0-13-513690-4.).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tata letak HPU adalah pengaturan posisi relatif penggerak, pompa, reservoir, filter, pendingin, akumulator, dan saluran penghubung. L-shaped berarti susunan membentuk huruf L; overhead berarti penempatan unit atau sebagian komponennya di elevasi atas mesin atau area kerja; konfigurasi terpisah berarti komponen ditempatkan pada lokasi yang tidak menyatu dalam satu rakitan. Keputusan tata letak berlaku dalam batas ruang, beban, akses, dan kondisi lingkungan instalasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tidak ada rumus universal untuk memilih tata letak. Prosedur operasional: petakan batas ruang dan titik servis; tandai jalur hisap, tekanan, dan balik; tentukan lokasi pengisian, breather, filter, pendingin, serta akumulator; periksa penyangga, getaran, suhu, risiko kebocoran, dan akses isolasi; kemudian bandingkan alternatif terhadap kebutuhan operasi dan pemeliharaan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: area mesin berukuran 2,0 m × 1,5 m memiliki ruang servis selebar 0,6 m pada sisi depan. Jika reservoir dan pompa ditempatkan pada dua sisi tegak lurus, konfigurasi L-shaped dapat dicatat sebagai alternatif, dengan syarat akses servis 0,6 m tetap tersedia dan jalur hisap tidak terhalang. Latihan: ruang instalasi berukuran 3,0 m × 2,0 m, area servis yang wajib bebas 0,8 m pada sisi panjang, dan sumber panas berada 1,2 m dari lokasi yang diusulkan; susun tiga pemeriksaan untuk membandingkan konfigurasi overhead dengan konfigurasi terpisah.</p>
  <h4>Batas Cakupan</h4>
  <p>Contoh tata letak hanya menunjukkan proses pemeriksaan awal dan tidak menetapkan dimensi, kapasitas penyangga, atau jarak keselamatan universal. Analisis struktur, penilaian risiko instalasi, dan ketentuan fasilitas harus ditangani sesuai standar serta kondisi lokasi.</p>
  <h4>Keterkaitan</h4>
  <p>Pengenalan komponen pada subbab B diperlukan untuk memetakan kebutuhan ruang dan jalur pada setiap konfigurasi. Pilihan tata letak memengaruhi panjang pipa serta selang, yang berhubungan dengan daya dan rugi sistem pada subbab D.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum adalah memilih tata letak hanya berdasarkan luas tapak tanpa menyediakan akses penggantian elemen filter atau pemeriksaan reservoir. Gunakan daftar pemeriksaan yang mencakup seluruh sisi servis, jalur fluida, ventilasi, penyangga, dan risiko kebocoran.</p>
  </details>
  <details>
  <summary><h3>D. Hubungan daya mekanis, laju alir pompa, tekanan kerja, dan rugi daya total</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menghubungkan daya penggerak dengan laju alir dan tekanan, lalu memperkenalkan rugi pada pipa sebagai bagian dari evaluasi HPU. Perhitungan aliran dalam pipa menggunakan persamaan kontinuitas, bilangan Reynolds, dan Darcy-Weisbach dengan satuan SI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung daya hidrolik ideal dari tekanan dan laju alir serta membedakannya dari daya masuk akibat efisiensi. Pembaca dapat menghitung bilangan Reynolds dan rugi tekanan pipa dari data geometri, kecepatan, densitas, viskositas, serta faktor gesek.</p>
  <h4>Poin bahasan</h4>
  <p>Daya hidrolik ideal merupakan hasil kali tekanan dan laju alir volumetrik, sedangkan daya masuk harus lebih besar ketika terdapat rugi efisiensi pada penggerak dan pompa. Aliran pipa dianalisis dengan kecepatan rata-rata, luas penampang, densitas, dan viskositas; bilangan Reynolds membantu mengklasifikasikan rezim aliran. Rugi tekanan lurus dapat diperkirakan dengan Darcy-Weisbach, tetapi rugi pada sambungan, belokan, filter, dan komponen lain perlu ditambahkan untuk memperoleh evaluasi total. Penetapan tekanan kerja dan karakteristik internal pompa tetap berada di luar perancangan mendalam bab ini (Parr, A. (2011). Hydraulics and Pneumatics: A Technician's and Engineer's Guide (3rd ed.). Butterworth-Heinemann. ISBN 978-0-08-096674-8.).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>P_h adalah daya hidrolik dalam W, p adalah beda tekanan dalam Pa, dan Q_v adalah laju alir volumetrik dalam m³/s. v adalah kecepatan rata-rata dalam m/s, D diameter dalam pipa dalam m, ρ densitas dalam kg/m³, dan μ viskositas dinamis dalam Pa·s. Re = ρvD/μ adalah bilangan Reynolds tak berdimensi; f_D adalah faktor gesek Darcy tak berdimensi, L panjang pipa dalam m, dan Δp_f adalah rugi tekanan dalam Pa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>P_h = pQ_v; daya masuk ideal terkoreksi efisiensi adalah P_m = P_h/η, dengan η berupa bilangan antara 0 dan 1. Untuk pipa bundar, A = πD²/4 dan v = Q_v/A; Re = ρvD/μ; Δp_f = f_D(L/D)(ρv²/2). Prosedur: ubah semua data ke SI, hitung A dan v, hitung Re, pilih f_D sesuai rezim dan kekasaran, lalu hitung rugi tekanan lurus dan tambahkan rugi komponen lain bila datanya tersedia.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: p = 10 MPa dan Q_v = 30 L/min = 0,0005 m³/s. P_h = 10.000.000 Pa × 0,0005 m³/s = 5.000 W atau 5,0 kW. Untuk pipa dengan D = 0,020 m, ρ = 850 kg/m³, μ = 0,040 Pa·s, dan laju alir sama, A = π(0,020)²/4 = 0,0003142 m², v = 0,0005/0,0003142 = 1,59 m/s, dan Re = 850 × 1,59 × 0,020/0,040 = 676. Jika L = 10 m dan f_D = 0,095, Δp_f = 0,095 × (10/0,020) × (850 × 1,59²/2) ≈ 50.900 Pa atau 0,0509 MPa. Latihan: p = 8 MPa, Q_v = 24 L/min, D = 0,015 m, ρ = 900 kg/m³, dan μ = 0,045 Pa·s; hitung P_h, v, dan Re.</p>
  <h4>Batas Cakupan</h4>
  <p>Contoh rugi tekanan hanya mencakup pipa lurus dan menggunakan faktor gesek Darcy yang diberikan, bukan faktor gesek Fanning. Pemilihan diameter, faktor gesek aktual, rugi komponen, dan margin daya harus divalidasi untuk kondisi operasi; desain internal pompa dan katup dibahas pada bagian lain.</p>
  <h4>Keterkaitan</h4>
  <p>Perhitungan ini menggunakan laju alir dan komponen yang diperkenalkan pada subbab A dan B, serta panjang jalur yang dipengaruhi tata letak pada subbab C. Tekanan dan aliran yang tersedia menjadi konteks untuk membahas penyimpanan energi dan batas antarmuka pada subbab E.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan yang sering terjadi adalah memasukkan 30 L/min langsung sebagai m³/s atau memakai faktor gesek Fanning dalam persamaan Darcy-Weisbach. Konversikan 1 L/min = 1/60.000 m³/s dan pastikan faktor gesek yang digunakan adalah faktor Darcy.</p>
  </details>
  <details>
  <summary><h3>E. Batas cakupan HPU terhadap pompa, katup, dan aktuator dalam sistem daya fluida</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menetapkan batas pembahasan HPU dan menjelaskan antarmukanya dengan pompa, katup, serta aktuator. Fungsi akumulator jenis bladder, piston, dan diaphragm sebagai peredam denyutan atau penyimpan energi darurat diperkenalkan tanpa perancangan mendalam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat membedakan fungsi HPU dari fungsi pompa, katup, dan aktuator serta menunjukkan batas antarmukanya pada skema sistem. Pembaca dapat menghitung hubungan tekanan-volume politropik akumulator dari data yang diberikan dan menyebutkan fungsi dasar tiap jenis akumulator.</p>
  <h4>Poin bahasan</h4>
  <p>HPU dalam cakupan buku ini mencakup unit pasokan dan pengondisian fluida beserta antarmuka keluarannya, bukan analisis mendalam mekanisme internal pompa, katup proporsional atau servo, maupun aktuator silinder dan motor hidrolik. Akumulator bladder, piston, dan diaphragm dapat menyimpan energi fluida atau meredam denyutan, dengan karakteristik pemilihan dan pemasangan mengikuti batas tekanan, kompatibilitas, serta petunjuk produsen. Untuk pendekatan politropik, perubahan keadaan gas dinyatakan dengan p₁V₁ⁿ = p₂V₂ⁿ; tekanan yang dipakai harus konsisten sebagai tekanan absolut, dan volume gas harus merujuk pada keadaan yang bersesuaian. Analisis ini memberi dasar pemahaman fungsi akumulator, bukan prosedur desain keselamatan atau pengisian gas secara mandiri (Esposito, A. (2009). Fluid Power with Applications (7th ed.). Pearson. ISBN 978-0-13-513690-4.).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Akumulator adalah bejana yang menyimpan energi melalui pemampatan gas atau pemisahan fluida dan gas oleh elemen pemisah. p₁ dan p₂ adalah tekanan absolut dalam Pa, V₁ dan V₂ adalah volume gas dalam m³ pada keadaan 1 dan 2, dan n adalah eksponen politropik tak berdimensi dengan nilai bergantung pada karakter perpindahan panas proses. Bladder menggunakan kantong elastomer, piston menggunakan pemisah berpiston, dan diaphragm menggunakan diafragma; penyimpan energi darurat berarti menyediakan aliran sementara saat pasokan utama tidak tersedia.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hubungan politropik: p₁V₁ⁿ = p₂V₂ⁿ. Dengan demikian, V₂ = V₁(p₁/p₂)^(1/n). Prosedur: tetapkan tekanan absolut dan volume gas pada keadaan awal, tentukan keadaan akhir serta n yang sesuai, substitusikan nilai dengan satuan konsisten, lalu periksa apakah hasil berada dalam batas operasi produsen. Jangan menyamakan volume gas dengan volume fluida yang dapat digunakan tanpa menghitung kondisi pengisian awal dan batas tekanan sistem.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada keadaan awal, p₁ = 10 MPa absolut, V₁ = 0,010 m³, dan n = 1,4. Jika tekanan akhir p₂ = 20 MPa absolut, maka V₂ = 0,010 × (10/20)^(1/1,4) m³ = 0,00610 m³, atau sekitar 6,10 L. Latihan: p₁ = 8 MPa absolut, V₁ = 0,012 m³, p₂ = 16 MPa absolut, dan n = 1,3; hitung V₂ dalam m³ dan liter.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan akumulator dibatasi pada jenis, fungsi, dan perhitungan hubungan tekanan-volume sederhana; penentuan kapasitas final, pra-pengisian, perlindungan tekanan, serta prosedur servis harus mengikuti standar dan petunjuk produsen. Perancangan internal pompa, katup proporsional atau servo, serta silinder dan motor hidrolik secara mendalam diserahkan kepada buku terkait dalam rumpun Hidrolik, Pneumatik, dan Daya Fluida.</p>
  <h4>Keterkaitan</h4>
  <p>Pemahaman tekanan dan laju alir dari subbab D menjadi prasyarat untuk menafsirkan perubahan keadaan akumulator. Batas antarmuka pada subbab ini merangkum hubungan komponen HPU dengan rangkaian hilir dan menyiapkan pembaca untuk bab atau buku tersendiri tentang pompa, katup, dan aktuator.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan penting adalah memasukkan tekanan ukur langsung ke persamaan gas ketika persamaan mensyaratkan tekanan absolut; tambahkan tekanan atmosfer pada tekanan ukur sebelum menghitung. Kesalahan lain adalah menafsirkan V₂ sebagai volume fluida yang tersedia tanpa mempertimbangkan pra-pengisian, batas tekanan, dan volume yang tidak dapat digunakan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Perancangan Volume dan Geometri Reservoir Hidrolik</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penentuan kapasitas dan bentuk reservoir hidrolik serta pengaruhnya terhadap sirkulasi, pendinginan alami, pelepasan udara, dan pengendapan partikel. Pembahasan mencakup penyekat, perubahan level akibat ekspansi termal, pembuangan fluida, dan akses pembersihan. Fokusnya adalah perancangan reservoir pada tingkat sistem, bukan perancangan internal pompa, katup, atau aktuator.</p>
  <details>
  <summary><h3>A. Aturan kapasitas reservoir 3 sampai 5 kali laju alir pompa per menit</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas aturan praktis kapasitas reservoir sebesar tiga sampai lima kali laju alir pompa per menit. Pemilihan kapasitas mempertimbangkan waktu tinggal fluida dan kondisi operasi sistem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung rentang kapasitas reservoir dari laju alir pompa dalam satuan SI. Pembaca juga dapat memilih kapasitas nominal yang berada dalam rentang tersebut dan menjelaskan dasar pemilihannya.</p>
  <h4>Poin bahasan</h4>
  <p>Kapasitas awal reservoir dapat diperkirakan sebagai tiga sampai lima kali angka laju alir pompa dalam liter per menit, sehingga hasilnya dinyatakan dalam liter. Aturan ini merupakan pedoman praktis, bukan pengganti pemeriksaan kebutuhan pendinginan, waktu tinggal, dan batas ruang pemasangan. Volume efektif perlu dibedakan dari volume geometris karena fluida tidak mengisi seluruh ruang tangki. Faktor kapasitas yang dipilih perlu dicatat bersama asumsi siklus kerja dan karakteristik sistem (Esposito, A. (2009). Fluid Power with Applications (7th ed.). Pearson. ISBN 978-0-13-513690-4).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Qₚ adalah laju alir pompa dalam liter per menit (L/menit), Vᵣ adalah kapasitas rujukan reservoir dalam liter (L), dan k adalah faktor kapasitas tak berdimensi dengan domain 3 ≤ k ≤ 5. Aturan ini merupakan estimasi awal untuk sistem hidrolik, bukan batas universal bagi semua kondisi operasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Vᵣ = k × Qₚ, dengan Qₚ dalam L/menit dan k dalam menit sebagai faktor waktu tinggal numerik yang dipilih pada rentang 3 sampai 5. Langkah: tentukan laju alir pompa, hitung batas bawah dengan k = 3, hitung batas atas dengan k = 5, lalu pilih kapasitas nominal dalam rentang tersebut dan verifikasi terhadap kebutuhan termal serta ruang pemasangan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Qₚ = 20 L/menit. Batas bawah = 3 × 20 = 60 L; batas atas = 5 × 20 = 100 L. Jika dipilih k = 4, kapasitas rujukan = 4 × 20 = 80 L. Latihan: Pompa mengalirkan 12 L/menit. Hitung batas bawah dan batas atas kapasitas reservoir dengan aturan tiga sampai lima kali laju alir.</p>
  <h4>Batas Cakupan</h4>
  <p>Aturan ini hanya memberi perkiraan kapasitas awal dan tidak menentukan dimensi tangki atau kapasitas pendingin. Perhitungan termal rinci dan pemilihan komponen pelepas panas ditangani pada pembahasan sistem pendingin.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya adalah memahami laju alir sebagai volume per satuan waktu dan konsisten menggunakan satuan. Hasil estimasi kapasitas menjadi masukan untuk penentuan dimensi dan ruang bebas udara pada Subbab C.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum adalah mengalikan angka laju alir dalam L/menit dengan faktor tanpa menafsirkan faktor tersebut sebagai waktu tinggal dalam menit. Hindari kekeliruan ini dengan menuliskan satuan pada setiap langkah dan menganggap hasilnya sebagai kapasitas awal, bukan ukuran final tangki.</p>
  </details>
  <details>
  <summary><h3>B. Fungsi reservoir untuk pendinginan alami, deaerasi, dan pengendapan partikel</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan peran reservoir sebagai ruang penampung yang mendukung pelepasan panas, pemisahan udara dari fluida, dan pengendapan partikel. Ketiga fungsi tersebut dipengaruhi oleh volume, aliran internal, serta waktu tinggal fluida.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menguraikan mekanisme dasar pendinginan alami, deaerasi, dan pengendapan di dalam reservoir. Pembaca dapat menghitung energi panas dari massa fluida, kalor jenis, dan perubahan temperatur.</p>
  <h4>Poin bahasan</h4>
  <p>Permukaan tangki dan dinding reservoir melepaskan sebagian panas fluida ke lingkungan melalui konveksi dan radiasi. Kecepatan fluida yang menurun di dalam tangki membantu gelembung udara naik dan partikel yang lebih berat mengendap, tetapi efektivitasnya bergantung pada tata aliran. Perkiraan energi panas untuk perubahan temperatur fluida dapat dihitung dari massa, kalor jenis, dan perubahan temperatur; persamaan ini tidak dengan sendirinya menentukan laju pendinginan. Penataan aliran balik dan hisap perlu menghindari lintasan pintas yang mengurangi waktu tinggal (Parr, A. (2011). Hydraulics and Pneumatics: A Technician's and Engineer's Guide (3rd ed.). Butterworth-Heinemann. ISBN 978-0-08-096674-8).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Qₕ adalah energi panas dalam joule (J), m adalah massa fluida dalam kilogram (kg), c adalah kalor jenis dalam joule per kilogram kelvin (J/(kg·K)), dan ΔT adalah perubahan temperatur dalam kelvin (K). Deaerasi adalah pemisahan udara yang terbawa fluida; pengendapan adalah pemisahan partikel padat akibat gaya gravitasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Qₕ = m·c·ΔT. Untuk memperoleh massa dari volume, gunakan m = ρ·V, dengan ρ dalam kg/m³ dan V dalam m³. Langkah: tentukan massa fluida, ambil nilai kalor jenis sesuai fluida, hitung selisih temperatur, lalu kalikan ketiganya; hasilnya adalah energi, bukan daya pendinginan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: V = 0,08 m³, ρ = 850 kg/m³, c = 2.000 J/(kg·K), dan ΔT = 10 K. Massa m = 850 × 0,08 = 68 kg. Energi panas Qₕ = 68 × 2.000 × 10 = 1.360.000 J atau 1,36 MJ. Latihan: Fluida bermassa 50 kg memiliki kalor jenis 1.900 J/(kg·K) dan mengalami kenaikan temperatur 8 K. Hitung energi panasnya dalam joule.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan energi panas ini tidak mencakup laju perpindahan panas, pemilihan ukuran penukar kalor, ataupun pengendalian temperatur otomatis. Rincian komponen pendingin dibahas pada bagian pendingin dalam buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya adalah memahami hubungan massa, volume, massa jenis, dan satuan energi. Fungsi deaerasi dan pengendapan menjadi pertimbangan dalam perancangan penyekat pada Subbab D.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan konkret adalah menyamakan energi dalam joule dengan daya dalam watt; daya memerlukan pembagian energi dengan waktu. Gunakan ΔT dalam kelvin atau beda temperatur dalam derajat Celsius yang nilainya setara, dan jangan mencampur satuan massa atau volume.</p>
  </details>
  <details>
  <summary><h3>C. Rasio dimensi panjang, lebar, dan tinggi serta ruang bebas udara (headspace)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas hubungan panjang, lebar, dan tinggi reservoir serta ruang bebas udara di atas permukaan fluida. Dimensi dipilih berdasarkan kapasitas yang dibutuhkan, tata letak komponen, dan ruang untuk perubahan level.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung volume geometris reservoir dari dimensi dalam satuan SI. Pembaca dapat menentukan volume fluida dan ruang bebas udara dari fraksi pengisian yang ditetapkan.</p>
  <h4>Poin bahasan</h4>
  <p>Reservoir berbentuk balok dapat diperkirakan melalui hasil kali panjang, lebar, dan tinggi internal, sedangkan dimensi eksternal perlu memperhitungkan ketebalan dinding. Rasio panjang terhadap lebar dan tinggi membantu menata aliran, tetapi tidak menggantikan pemeriksaan tata letak dan kebutuhan waktu tinggal. Ruang bebas udara atau headspace menampung perubahan level, mengurangi risiko luapan, dan menyediakan ruang di atas fluida. Volume kerja perlu dibedakan dari volume geometris total (Esposito, A. (2009). Fluid Power with Applications (7th ed.). Pearson. ISBN 978-0-13-513690-4).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>L adalah panjang internal, W adalah lebar internal, dan H adalah tinggi internal reservoir, masing-masing dalam meter (m). Vg adalah volume geometris dalam meter kubik (m³), Vf adalah volume fluida, dan Vh adalah volume ruang bebas udara; rasio L:W:H tidak berdimensi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Vg = L·W·H; Vf = f·Vg; dan Vh = (1 − f)·Vg, dengan f sebagai fraksi pengisian tak berdimensi antara 0 dan 1. Langkah: tentukan kapasitas geometris, pilih rasio dimensi sesuai tata letak, hitung dimensi yang belum diketahui dari Vg, lalu tetapkan fraksi pengisian dan verifikasi ruang bebas udara.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: rasio L:W:H = 2:1:1, dengan L = 1,0 m, W = 0,5 m, dan H = 0,5 m. Vg = 1,0 × 0,5 × 0,5 = 0,25 m³ atau 250 L. Jika fraksi pengisian f = 0,80, Vf = 0,80 × 250 = 200 L dan Vh = 50 L. Latihan: Reservoir memiliki dimensi internal L = 0,9 m, W = 0,4 m, dan H = 0,5 m dengan fraksi pengisian 0,75. Hitung Vg, Vf, dan Vh dalam m³ serta liter.</p>
  <h4>Batas Cakupan</h4>
  <p>Contoh menggunakan bentuk balok dan dimensi internal, tanpa memperhitungkan volume yang ditempati komponen atau bentuk sudut khusus. Pemeriksaan kekuatan struktur, pengelasan, dan detail pembuatan tangki diserahkan ke perancangan mekanis.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya adalah hasil estimasi kapasitas pada Subbab A dan kemampuan mengonversi m³ ke liter. Dimensi serta level fluida yang ditetapkan menjadi dasar penempatan penyekat pada Subbab D dan drain pada Subbab F.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum adalah memakai dimensi eksternal untuk menghitung kapasitas internal atau menganggap seluruh volume geometris sebagai volume fluida. Gunakan dimensi internal dan nyatakan fraksi pengisian agar ruang bebas udara tidak terabaikan.</p>
  </details>
  <details>
  <summary><h3>D. Desain pelat penyekat (baffle plate) untuk memisahkan aliran balik dan hisap</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas fungsi dan penempatan pelat penyekat agar aliran balik tidak langsung menuju saluran hisap. Penyekat diarahkan untuk mendukung deaerasi, pengendapan, dan kestabilan aliran di reservoir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menjelaskan tujuan pemisahan zona aliran balik dan hisap. Pembaca dapat menentukan jarak celah bawah penyekat dari dimensi tangki berdasarkan proporsi desain yang dinyatakan.</p>
  <h4>Poin bahasan</h4>
  <p>Pelat penyekat memperpanjang lintasan fluida dan mengurangi kemungkinan aliran balik langsung tersedot kembali oleh pompa. Celah pada bagian bawah atau atas dapat dipilih untuk mengarahkan lintasan, asalkan tidak menghalangi sirkulasi yang diperlukan. Penyekat tidak boleh menutup jalur aliran secara penuh atau menciptakan zona yang menyulitkan pembersihan. Ukuran dan susunannya perlu disesuaikan dengan geometri reservoir serta tata letak port (Parr, A. (2011). Hydraulics and Pneumatics: A Technician's and Engineer's Guide (3rd ed.). Butterworth-Heinemann. ISBN 978-0-08-096674-8).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>B adalah lebar internal reservoir dalam meter (m), g adalah tinggi celah bawah penyekat dalam meter (m), dan r = g/B adalah rasio celah tak berdimensi. Nilai r yang dipakai dalam contoh merupakan asumsi desain awal untuk ilustrasi, bukan standar universal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>r = g/B, sehingga g = r·B. Langkah: tentukan lebar internal B, pilih rasio celah r berdasarkan rancangan aliran, hitung g, lalu periksa bahwa celah tidak terhalang dan aliran balik tidak memiliki lintasan langsung ke port hisap.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: B = 0,50 m dan rasio celah rancangan r = 0,10. Maka g = 0,10 × 0,50 = 0,05 m atau 50 mm. Ukuran tersebut adalah hasil penerapan asumsi rancangan pada contoh, bukan nilai wajib untuk semua reservoir. Latihan: Lebar internal tangki 0,60 m dan rasio celah rancangan 0,08. Hitung tinggi celah bawah penyekat dalam meter dan milimeter.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas penyekat di dalam reservoir dan tidak merancang manifold, katup, atau saluran internal pompa. Rasio celah dalam contoh harus diverifikasi terhadap laju alir, tata letak, dan kemudahan pembersihan sistem nyata.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya adalah mengetahui dimensi internal dan lokasi saluran balik serta hisap. Penyekat perlu mempertimbangkan perubahan level fluida yang dijelaskan pada Subbab E.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan konkret adalah menempatkan penyekat tanpa celah aliran atau membiarkan aliran balik mengarah langsung ke hisap. Periksa jalur fluida pada gambar tata letak dan nyatakan asumsi ukuran celah secara eksplisit.</p>
  </details>
  <details>
  <summary><h3>E. Pengaruh ekspansi termal fluida terhadap perubahan level permukaan oli</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan perubahan volume oli akibat perubahan temperatur dan dampaknya terhadap ketinggian permukaan di reservoir. Perhitungan memberikan estimasi kenaikan atau penurunan level untuk membantu penentuan kapasitas dan ruang bebas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung perubahan volume fluida akibat ekspansi termal menggunakan koefisien muai volume. Pembaca dapat memperkirakan perubahan tinggi permukaan pada reservoir berpenampang tetap.</p>
  <h4>Poin bahasan</h4>
  <p>Perubahan temperatur mengubah volume oli sehingga level permukaan dapat naik saat fluida memanas dan turun saat mendingin. Untuk kisaran temperatur yang sesuai dengan pendekatan linear, perubahan volume diperkirakan dari volume awal, koefisien muai volume, dan perubahan temperatur. Pada reservoir berpenampang mendatar tetap, perubahan tinggi level diperoleh dengan membagi perubahan volume dengan luas penampang. Koefisien muai harus diambil dari data fluida yang digunakan (Esposito, A. (2009). Fluid Power with Applications (7th ed.). Pearson. ISBN 978-0-13-513690-4).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>V₀ adalah volume fluida awal dalam m³, ΔV adalah perubahan volume dalam m³, β adalah koefisien muai volume dalam K⁻¹, ΔT adalah perubahan temperatur dalam K, A adalah luas penampang horizontal reservoir dalam m², dan Δh adalah perubahan tinggi level dalam m.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>ΔV = β·V₀·ΔT dan Δh = ΔV/A. Langkah: gunakan β untuk fluida aktual, tentukan volume awal serta perubahan temperatur, hitung ΔV, lalu bagi dengan luas penampang horizontal untuk memperoleh perubahan level; tanda positif menunjukkan pemuaian saat ΔT positif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: V₀ = 0,080 m³, β = 0,0007 K⁻¹, dan ΔT = 40 K. ΔV = 0,0007 × 0,080 × 40 = 0,00224 m³ atau 2,24 L. Jika luas penampang horizontal A = 0,40 m², Δh = 0,00224/0,40 = 0,0056 m atau 5,6 mm. Latihan: Volume awal oli 0,060 m³, β = 0,00065 K⁻¹, ΔT = 30 K, dan A = 0,30 m². Hitung ΔV dalam m³ dan perubahan level dalam milimeter.</p>
  <h4>Batas Cakupan</h4>
  <p>Persamaan ini menggunakan pendekatan muai volume linear dan mengabaikan perubahan bentuk tangki serta variasi koefisien terhadap temperatur. Perhitungan tidak menggantikan penetapan batas level aman atau pemilihan ukuran breather dan pengisi minyak.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya adalah mengetahui volume kerja, geometri reservoir, dan data sifat termal oli. Hasil perubahan level digunakan untuk memeriksa headspace pada Subbab C dan kecukupan akses pengisian.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum adalah menggunakan koefisien muai tanpa satuan K⁻¹ atau membagi perubahan volume dengan volume, bukan luas penampang, saat mencari perubahan tinggi. Pastikan konsistensi m³, m², K, dan m pada setiap langkah.</p>
  </details>
  <details>
  <summary><h3>F. Pelat dasar miring, saluran pembuangan (drain), dan akses inspeksi pembersihan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas fitur dasar reservoir yang membantu pengurasan dan pemeliharaan kebersihan. Kemiringan pelat dasar, posisi drain, dan akses inspeksi ditata agar endapan dapat dikeluarkan tanpa mengabaikan kekuatan dan keselamatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung beda tinggi dari kemiringan pelat dasar dan panjang reservoir. Pembaca dapat menjelaskan penempatan drain pada titik rendah serta kebutuhan akses untuk inspeksi dan pembersihan.</p>
  <h4>Poin bahasan</h4>
  <p>Pelat dasar yang miring mengarahkan oli dan endapan menuju titik pembuangan yang dipilih sebagai titik rendah. Saluran drain perlu dapat diakses untuk pengurasan dan tidak ditempatkan sehingga rentan rusak atau sulit ditutup rapat. Lubang inspeksi perlu menyediakan akses yang cukup untuk pemeriksaan dan pembersihan internal. Kemiringan tidak menggantikan prosedur pembersihan atau pengelolaan fluida bekas (Parr, A. (2011). Hydraulics and Pneumatics: A Technician's and Engineer's Guide (3rd ed.). Butterworth-Heinemann. ISBN 978-0-08-096674-8).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>s adalah kemiringan dasar tak berdimensi yang dinyatakan sebagai perbandingan beda tinggi terhadap panjang horizontal, Δz adalah beda tinggi dalam meter (m), dan Ld adalah panjang horizontal dasar dalam meter (m). Drain adalah saluran pembuangan fluida dari titik rendah reservoir; akses inspeksi adalah bukaan untuk pemeriksaan atau pembersihan internal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>s = Δz/Ld, sehingga Δz = s·Ld. Langkah: tentukan panjang dasar dan kemiringan rancangan, hitung beda tinggi, tentukan titik rendah untuk drain, lalu verifikasi akses inspeksi, ruang untuk alat pembersih, dan kekedapan penutup.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: panjang dasar Ld = 0,80 m dan kemiringan rancangan s = 0,02. Beda tinggi Δz = 0,02 × 0,80 = 0,016 m atau 16 mm. Drain ditempatkan pada titik rendah yang sesuai dengan arah kemiringan. Latihan: Dasar reservoir sepanjang 1,20 m dirancang dengan kemiringan 0,015. Hitung beda tinggi dalam meter dan milimeter.</p>
  <h4>Batas Cakupan</h4>
  <p>Contoh hanya menghitung geometri kemiringan dan tidak menetapkan ukuran drain, kekuatan pelat, metode pengelasan, atau prosedur pembuangan limbah. Detail pembuatan dan keselamatan kerja mengikuti standar serta persyaratan fasilitas setempat.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya adalah dimensi internal reservoir dari Subbab C dan pemahaman mengenai lokasi endapan serta aliran di dalam tangki. Fitur drain dan akses inspeksi melengkapi rancangan reservoir sebelum penentuan komponen pengisi dan breather pada bagian terkait.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan konkret adalah menyatakan kemiringan 0,02 sebagai beda tinggi 0,02 m tanpa mengalikan panjang dasar. Hindari kesalahan dengan membedakan rasio kemiringan dari beda tinggi dan menempatkan drain pada titik rendah yang benar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Aksesori Reservoir: Pengisi Minyak, Breather, dan Indikator Level</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas aksesori reservoir yang menjaga kebersihan fluida, memungkinkan pertukaran udara terkendali, dan memberi informasi level oli yang dapat ditindaklanjuti. Cakupannya meliputi pengisian, breather, indikator level, serta penempatan pipa balik dan pipa hisap. Pembahasan mendukung operasi HPU yang andal, tanpa merancang komponen internal pompa, katup, atau aktuator.</p>
  <details>
  <summary><h3>A. Saringan pengisi (filler strainer) dan prosedur pengisian fluida baru yang bersih</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan fungsi saringan pada lubang pengisian dan praktik mencegah kontaminasi ketika fluida baru dipindahkan ke reservoir. Prosedur mencakup pemeriksaan wadah, kebersihan alat, dan pengisian melalui jalur tersaring.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat mengurutkan prosedur pengisian bersih dan menghitung waktu pengisian dari volume serta laju alir. Pembaca juga dapat membedakan saringan pengisi dari filter sistem bertekanan.</p>
  <h4>Poin bahasan</h4>
  <p>Saringan pengisi menahan partikel kasar yang masuk saat pengisian, tetapi tidak otomatis menggantikan filtrasi halus pada rangkaian. Gunakan fluida dengan jenis dan viskositas yang ditetapkan, wadah tertutup dan bersih, serta pompa pemindah dan selang khusus yang tidak terkontaminasi. Bersihkan area tutup sebelum dibuka, alirkan fluida melalui saringan yang sesuai, dan hindari menuang langsung dari wadah terbuka. Catat jenis fluida, jumlah yang ditambahkan, serta kondisi kebersihan peralatan (Esposito, A. (2009). Fluid Power with Applications (7th ed.). Pearson. ISBN 978-0-13-513690-4).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Saringan pengisi adalah elemen berpori yang dipasang pada atau di jalur lubang pengisian untuk menghambat masuknya kontaminan. Volume fluida yang ditambahkan dinyatakan dengan V dalam liter (L), laju pengisian dengan Q dalam liter per menit (L/min), dan waktu pengisian dengan t dalam menit (min); untuk laju konstan, t = V/Q.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Waktu pengisian: t = V/Q. Langkah operasional: verifikasi spesifikasi fluida; periksa kebersihan wadah, pompa, selang, dan saringan; bersihkan tutup reservoir; sambungkan alat pengisian; alirkan fluida sambil memantau level; hentikan pada level yang ditentukan; tutup reservoir dan catat penambahan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Reservoir memerlukan tambahan 36 L dan pompa pengisian mengalirkan 6 L/min. Waktu pengisian ideal t = 36/6 = 6 min; waktu aktual dapat lebih lama karena penghentian untuk pemeriksaan dan pengendalian aliran. Latihan: Hitung waktu untuk mengisi 42 L pada laju 7 L/min.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan menganggap laju pengisian konstan dan tidak menghitung kehilangan fluida atau jeda operasi. Pemilihan kelas kebersihan dan desain filtrasi sistem dibahas bersama filter pada bagian lain buku.</p>
  <h4>Keterkaitan</h4>
  <p>Pembaca perlu memahami fungsi reservoir dan kontaminasi fluida sebelum menerapkan prosedur pengisian. Setelah pengisian, breather pada subbab B mengendalikan pertukaran udara yang dapat membawa kontaminan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap saringan pengisi sebagai pengganti seluruh filter sistem dapat membiarkan partikel halus tetap bersirkulasi. Hindari pengisian dari wadah terbuka dan pastikan saringan serta peralatan pemindah bersih sebelum digunakan.</p>
  </details>
  <details>
  <summary><h3>B. Katup pernapasan (breather) dan filter udara pengering (desiccant breather)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas fungsi breather saat volume udara di atas oli berubah, serta perbedaan breather biasa dan desiccant breather. Fokusnya adalah pemilihan, pemasangan, dan pemeliharaan berdasarkan kondisi lingkungan serta kebutuhan pertukaran udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menjelaskan arah pertukaran udara selama level oli berubah dan mengidentifikasi kapan diperlukan pengering udara. Pembaca dapat menghitung volume udara pertukaran sederhana dari laju perubahan volume reservoir.</p>
  <h4>Poin bahasan</h4>
  <p>Breather memungkinkan udara masuk atau keluar ketika perubahan level oli mengubah ruang udara di reservoir; elemen saringnya membatasi masuknya partikel. Desiccant breather menambahkan media pengering untuk mengurangi kelembapan udara yang masuk, tetapi kapasitasnya berkurang seiring paparan dan perlu dipantau sesuai petunjuk pabrikan. Pasang breather pada lokasi yang terlindung dari cipratan, debu berlebih, dan genangan, tanpa menghalangi aliran udara yang diperlukan. Periksa kondisi media, indikator kejenuhan bila tersedia, dan sambungan secara berkala (Parr, A. (2011). Hydraulics and Pneumatics: A Technician's and Engineer's Guide (3rd ed.). Butterworth-Heinemann. ISBN 978-0-08-096674-8).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Breather adalah perangkat pertukaran udara antara ruang udara reservoir dan atmosfer yang dapat mencakup elemen penyaring dan, pada tipe desiccant, media penyerap kelembapan. Volume udara yang bertukar dinyatakan sebagai V dalam liter (L), laju pertukaran Q dalam L/min, dan durasi t dalam menit (min), dengan asumsi laju tetap: V = Q × t.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Volume udara pertukaran: V = Q × t. Langkah pemeriksaan: amati kondisi breather dan media pengering; pastikan jalurnya tidak tersumbat; bandingkan kondisi media dengan indikator atau batas servis pabrikan; ganti elemen yang jenuh atau rusak; pastikan pemasangan kembali rapat dan sesuai orientasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika perubahan level oli menyebabkan udara keluar-masuk pada laju rata-rata 8 L/min selama 5 min, volume pertukaran V = 8 × 5 = 40 L. Nilai ini menunjukkan volume udara yang melewati breather pada asumsi laju konstan, bukan kapasitas pengering yang dibutuhkan. Latihan: Hitung volume pertukaran udara pada laju 12 L/min selama 4 min.</p>
  <h4>Batas Cakupan</h4>
  <p>Contoh mengasumsikan laju pertukaran udara konstan dan tidak menentukan umur media pengering. Kapasitas breather dan interval penggantian harus mengikuti data pabrikan serta kondisi debu dan kelembapan lokasi.</p>
  <h4>Keterkaitan</h4>
  <p>Pengetahuan tentang perubahan volume ruang udara reservoir menjadi prasyarat untuk memahami kebutuhan breather. Hasil pemeriksaan breather perlu dipadukan dengan pemantauan level oli pada subbab C.</p>
  <h4>Kesalahan umum</h4>
  <p>Breather yang tersumbat dapat menghambat pertukaran udara, sedangkan media pengering jenuh tidak lagi memberikan pengeringan yang diharapkan. Hindari menetapkan interval penggantian hanya berdasarkan kalender tanpa memeriksa kondisi dan rekomendasi pabrikan.</p>
  </details>
  <details>
  <summary><h3>C. Indikator level visual (sight glass), sensor pelampung, dan sakelar level rendah</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan cara membaca level melalui sight glass dan fungsi sensor pelampung serta sakelar level rendah. Penekanan diberikan pada penempatan, kalibrasi dasar, dan respons operasional ketika level mendekati batas aman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghubungkan perubahan tinggi oli dengan perubahan volume pada reservoir berpenampang tetap. Pembaca dapat menyusun urutan pemeriksaan indikator dan menentukan respons dasar terhadap alarm level rendah.</p>
  <h4>Poin bahasan</h4>
  <p>Sight glass memungkinkan pemeriksaan visual level secara langsung dan harus dipasang agar tanda level dapat dibaca pada posisi operasi yang ditentukan. Sensor pelampung mengubah posisi pelampung mengikuti permukaan oli, sedangkan sakelar level rendah memberikan sinyal ketika pelampung mencapai ambang yang disetel. Verifikasi pembacaan dengan mesin pada kondisi yang ditetapkan, sebab kemiringan, busa, dan gerakan oli dapat membuat level sesaat menyesatkan. Tetapkan respons alarm, misalnya menghentikan operasi sesuai prosedur keselamatan dan mencari sumber kehilangan oli, bukan sekadar menambah oli tanpa pemeriksaan (Esposito, A. (2009). Fluid Power with Applications (7th ed.). Pearson. ISBN 978-0-13-513690-4).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sight glass adalah jendela transparan untuk mengamati permukaan fluida; sensor pelampung mendeteksi posisi level melalui gerak pelampung; sakelar level rendah menghasilkan sinyal pada ambang tertentu. Untuk reservoir berpenampang horizontal tetap, perubahan volume ΔV = A × Δh, dengan A luas penampang dalam m², Δh perubahan tinggi dalam m, dan ΔV perubahan volume dalam m³.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hubungan geometri: ΔV = A × Δh. Langkah pemeriksaan: tempatkan unit pada kondisi yang ditetapkan; baca sight glass; bandingkan dengan rentang level operasi; uji sinyal sensor atau sakelar menurut prosedur pabrikan; catat hasil dan tindak lanjuti alarm level rendah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Reservoir berpenampang 0,40 m² mengalami penurunan level 0,05 m. Perubahan volume ΔV = 0,40 × 0,05 = 0,020 m³; karena 1 m³ = 1.000 L, penurunan setara 20 L. Latihan: Hitung perubahan volume jika A = 0,30 m² dan Δh = 0,04 m.</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus mengasumsikan penampang horizontal tetap dan level telah stabil; bentuk reservoir yang tidak seragam memerlukan hubungan geometri tersendiri. Pengawatan, logika kendali, dan strategi penghentian otomatis dibahas pada dokumentasi sistem atau bagian kendali terkait.</p>
  <h4>Keterkaitan</h4>
  <p>Pemahaman level operasi dan kondisi reservoir mendukung penggunaan indikator secara benar. Pembacaan level juga membantu menilai apakah ujung pipa balik dan pipa hisap tetap berada pada posisi yang ditentukan dalam subbab D dan E.</p>
  <h4>Kesalahan umum</h4>
  <p>Membaca sight glass saat oli berbusa atau bergolak dapat menghasilkan perkiraan level yang keliru. Jangan menyamakan sinyal sakelar level rendah dengan diagnosis penyebab; periksa kebocoran, kondisi operasi, dan keabsahan sensor.</p>
  </details>
  <details>
  <summary><h3>D. Penempatan dan geometri pipa balik (return line) di bawah level minimum oli</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas penempatan ujung pipa balik agar tetap terendam pada level minimum dan pengaruh geometri aliran terhadap aerasi serta gangguan permukaan. Rugi tekanan pipa diperkenalkan sebagai pemeriksaan dasar, bukan sebagai perancangan rinci jaringan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menilai apakah ujung pipa balik berada di bawah level minimum dan menjelaskan akibat keluaran yang menyembur di atas permukaan. Pembaca dapat menghitung perkiraan rugi tekanan lurus dengan asumsi aliran yang dinyatakan.</p>
  <h4>Poin bahasan</h4>
  <p>Ujung pipa balik umumnya ditempatkan di bawah level oli minimum agar aliran tidak jatuh bebas dan memasukkan udara secara berlebihan. Arah keluaran dan jarak dari pipa hisap perlu diatur untuk mengurangi pusaran, aerasi, dan kemungkinan aliran pintas langsung menuju hisap. Hindari menempatkan ujung pipa terlalu dekat dengan dasar sehingga sedimen mudah teraduk atau jalur mudah terhalang. Rugi tekanan dipengaruhi panjang, diameter, kecepatan, densitas, viskositas, dan faktor gesek; pendekatan Darcy-Weisbach memerlukan asumsi kondisi aliran yang jelas (Parr, A. (2011). Hydraulics and Pneumatics: A Technician's and Engineer's Guide (3rd ed.). Butterworth-Heinemann. ISBN 978-0-08-096674-8).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pipa balik menyalurkan fluida dari rangkaian kembali ke reservoir. Rugi tekanan aliran penuh pada pipa lurus dihitung dengan Δp = f(L/D)(ρv²/2), dengan Δp dalam Pa, f faktor gesek Darcy tanpa satuan, L panjang pipa dalam m, D diameter dalam m, ρ densitas dalam kg/m³, dan v kecepatan rata-rata dalam m/s.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk aliran laminar dalam pipa bulat, f = 64/Re; bilangan Reynolds Re = ρvD/μ, dengan μ viskositas dinamis dalam Pa·s. Langkah: ubah Q ke m³/s; hitung luas A = πD²/4 dan v = Q/A; hitung Re; tentukan f sesuai rejim aliran; lalu hitung Δp. Nilai tersebut belum mencakup rugi lokal pada belokan dan sambungan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan Q = 20 L/min = 0,0003333 m³/s, D = 0,020 m, L = 5 m, ρ = 850 kg/m³, dan μ = 0,030 Pa·s, luas A = π(0,020)²/4 = 0,0003142 m² dan v ≈ 1,061 m/s. Re = 850 × 1,061 × 0,020/0,030 ≈ 601, sehingga aliran laminar dan f = 64/601 ≈ 0,1065. Maka Δp ≈ 0,1065 × (5/0,020) × (850 × 1,061²/2) ≈ 12.700 Pa atau 0,127 bar. Latihan: Hitung Re untuk ρ = 900 kg/m³, v = 0,80 m/s, D = 0,015 m, dan μ = 0,036 Pa·s.</p>
  <h4>Batas Cakupan</h4>
  <p>Contoh mengabaikan rugi lokal, perubahan suhu, dan perubahan sifat fluida sepanjang pipa, serta menggunakan data hipotetis untuk ilustrasi. Penentuan diameter akhir dan tata letak seluruh jaringan diserahkan pada perancangan sistem pipa dan standar instalasi yang berlaku.</p>
  <h4>Keterkaitan</h4>
  <p>Pemahaman level minimum dari subbab C diperlukan untuk memastikan ujung pipa balik tetap terendam. Tata letak pipa balik perlu dikoordinasikan dengan posisi pipa hisap yang dibahas pada subbab E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengukur kedalaman ujung pipa hanya terhadap level nominal dapat menyebabkan ujungnya terbuka ketika level turun ke minimum. Dalam perhitungan, jangan mencampur debit L/min dengan satuan SI sebelum menghitung luas, kecepatan, dan rugi tekanan.</p>
  </details>
  <details>
  <summary><h3>E. Pipa hisap (suction line) dan pencegahan kavitasi serta pusaran udara (vortex)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan prinsip penempatan pipa hisap agar aliran menuju pompa tidak mudah terganggu oleh udara, pusaran, atau hambatan berlebih. Pembahasan menyoroti geometri saluran dan pemeriksaan dasar kecepatan serta bilangan Reynolds.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat mengidentifikasi kondisi pemasangan yang meningkatkan risiko masuknya udara dan hambatan pada pipa hisap. Pembaca dapat menghitung kecepatan, bilangan Reynolds, dan perkiraan rugi tekanan pipa lurus dari data yang diberikan.</p>
  <h4>Poin bahasan</h4>
  <p>Pipa hisap harus tersambung rapat dan ditempatkan dengan jarak yang memadai dari dasar serta dinding reservoir agar tidak mengisap sedimen atau membentuk pusaran. Jaga agar ujung hisap terendam pada level minimum dan pertimbangkan perangkat pemecah pusaran bila geometri serta kondisi aliran memerlukannya. Pipa yang terlalu sempit, panjang, atau banyak belokan meningkatkan hambatan dan dapat menurunkan tekanan yang tersedia di sisi masuk pompa. Pemeriksaan Reynolds dan Darcy-Weisbach membantu memperkirakan karakter aliran dan rugi pipa, tetapi tidak menggantikan evaluasi kebutuhan tekanan masuk pompa (Esposito, A. (2009). Fluid Power with Applications (7th ed.). Pearson. ISBN 978-0-13-513690-4).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pipa hisap adalah saluran dari reservoir menuju sisi masuk pompa. Bilangan Reynolds untuk pipa bulat adalah Re = ρvD/μ, dengan ρ dalam kg/m³, v dalam m/s, D diameter dalam m, dan μ dalam Pa·s; Re tidak berdimensi. Secara umum, Re kurang dari sekitar 2.300 menunjukkan aliran laminar dalam pipa lurus, sedangkan nilai yang lebih besar memerlukan penilaian rejim transisi atau turbulen sesuai kondisi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung v = Q/A, A = πD²/4, lalu Re = ρvD/μ. Perkiraan rugi tekanan pipa lurus: Δp = f(L/D)(ρv²/2), dengan f = 64/Re untuk aliran laminar. Langkah operasional: periksa kekedapan sambungan; pastikan ujung pipa terendam pada level minimum; hindari penyempitan dan belokan yang tidak perlu; evaluasi kecepatan, Re, dan rugi tekanan; bandingkan tekanan masuk yang tersedia dengan batas pabrikan pompa.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk Q = 30 L/min = 0,000500 m³/s, D = 0,025 m, ρ = 850 kg/m³, dan μ = 0,040 Pa·s, A = π(0,025)²/4 = 0,0004909 m², sehingga v ≈ 1,019 m/s. Re = 850 × 1,019 × 0,025/0,040 ≈ 541, sehingga aliran laminar dan f = 64/541 ≈ 0,1183. Jika L = 3 m, Δp ≈ 0,1183 × (3/0,025) × (850 × 1,019²/2) ≈ 6.260 Pa atau 0,0626 bar, tanpa rugi lokal. Latihan: Hitung kecepatan aliran untuk Q = 24 L/min dan D = 0,020 m.</p>
  <h4>Batas Cakupan</h4>
  <p>Contoh mengasumsikan aliran tunak, fluida dengan sifat tetap, dan pipa lurus berdiameter seragam; rugi lokal serta tekanan masuk pompa yang tersedia tidak dihitung. Penilaian kavitasi secara lengkap memerlukan data pompa, tekanan, temperatur, dan sifat fluida, sedangkan perancangan internal pompa berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menggunakan konsep level minimum pada subbab C dan pengaturan pipa balik pada subbab D untuk mencegah gangguan sirkulasi dalam reservoir. Hasil pemeriksaan pipa hisap menjadi masukan bagi evaluasi HPU, tanpa menggantikan spesifikasi tekanan masuk dari pembuat pompa.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap pipa hisap yang terendam pasti bebas kavitasi mengabaikan pengaruh hambatan dan tekanan yang tersedia di sisi masuk. Pastikan satuan debit dikonversi ke m³/s dan gunakan diameter dalam, bukan diameter luar, pada perhitungan luas serta Reynolds.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Kontaminasi Fluida Hidrolik dan Kode Kebersihan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas jenis, sumber, pengukuran, pengendalian sasaran, dan pemeriksaan kontaminasi fluida hidrolik melalui pengambilan sampel. Cakupannya mendukung pemilihan dan pemeliharaan reservoir, breather, serta filter pada unit tenaga hidrolik, tetapi tidak membahas perancangan internal pompa, katup proporsional atau servo, maupun aktuator secara mendalam karena topik tersebut disajikan dalam buku lain.</p>
  <details>
  <summary><h3>A. Jenis kontaminan: partikel padat, air bebas dan terlarut, udara, serta lumpur oksidasi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan partikel padat, air bebas dan terlarut, udara, serta lumpur oksidasi sebagai bentuk kontaminasi fluida. Fokusnya ialah mengenali karakteristik dan dampak masing-masing kontaminan terhadap operasi sistem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengelompokkan temuan kontaminasi ke dalam empat jenis utama dan menjelaskan sedikitnya satu dampak operasional tiap jenis. Pembaca juga mampu menghitung konsentrasi massa kontaminan dari data massa dan volume sampel.</p>
  <h4>Poin bahasan</h4>
  <p>Partikel padat dapat berupa debu, pasir, serpihan logam, atau bahan seal; ukurannya lazim dinyatakan dalam mikrometer (μm). Air dapat hadir sebagai air bebas yang terpisah, air terlarut yang tidak tampak, atau emulsi; udara dapat terlarut maupun terperangkap sebagai gelembung. Oksidasi fluida membentuk produk degradasi dan lumpur yang dapat menyumbat elemen filter serta mengganggu aliran. Pemeriksaan visual saja tidak cukup untuk menentukan kadar air atau kebersihan partikel, sehingga analisis laboratorium diperlukan (Esposito, A. (2009). Fluid Power with Applications (7th ed.). Pearson. ISBN 978-0-13-513690-4.).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kontaminan adalah bahan atau fase yang tidak diinginkan dalam fluida dan dapat mengubah kinerja atau umur sistem. Konsentrasi massa c didefinisikan sebagai massa kontaminan m dibagi volume sampel V, yaitu c = m/V; jika m dinyatakan dalam miligram dan V dalam liter, satuan c adalah mg/L. Partikel ≥ ukuran yang ditetapkan dihitung sebagai jumlah partikel per mililiter.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Konsentrasi massa: c = m/V. Operasional: ambil sampel dengan wadah bersih, catat volume dan kondisi fluida, amati adanya air bebas atau lumpur, lalu kirim sampel untuk pengukuran kadar air, jumlah partikel, atau parameter kimia sesuai kebutuhan. Jangan menyimpulkan fluida bebas air hanya dari penampilan jernih.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sampel 0,50 L mengandung 25 mg residu padat yang terukur. c = 25 mg ÷ 0,50 L = 50 mg/L. Latihan: sampel 0,80 L mengandung 12 mg residu; hitung konsentrasinya dalam mg/L.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan menjelaskan identifikasi dan dampak kontaminan, bukan analisis kimia rinci atas degradasi oli. Penentuan kelayakan fluida dan prosedur penggantian mengikuti spesifikasi produsen fluida serta peralatan.</p>
  <h4>Keterkaitan</h4>
  <p>Pemahaman jenis kontaminan menjadi prasyarat untuk menelusuri jalur masuknya pada Subbab B. Hasil pengenalan kontaminan juga menjadi konteks bagi pengukuran kode kebersihan pada Subbab C.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menyamakan fluida yang tampak jernih dengan fluida bersih, padahal partikel halus dan air terlarut dapat tidak terlihat. Gunakan pengujian yang sesuai dan cantumkan satuan agar konsentrasi massa tidak tertukar dengan jumlah partikel.</p>
  </details>
  <details>
  <summary><h3>B. Sumber kontaminasi bawaan, masuk dari lingkungan, dan dihasilkan keausan komponen</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menelusuri kontaminasi bawaan, kontaminasi yang masuk dari lingkungan, dan kontaminasi yang dihasilkan oleh keausan komponen. Penelusuran sumber mengarahkan tindakan pencegahan pada titik yang tepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengklasifikasikan sedikitnya tiga contoh kontaminasi menurut sumbernya. Pembaca mampu menghitung perubahan jumlah partikel antara dua pengukuran dengan satuan dan dasar volume yang sama.</p>
  <h4>Poin bahasan</h4>
  <p>Kontaminasi bawaan dapat berasal dari fluida baru, sisa proses manufaktur, atau kotoran yang tertinggal setelah perakitan dan perawatan. Debu dan kelembapan dapat masuk melalui breather, tutup pengisi, seal yang rusak, atau sambungan yang terbuka saat servis. Keausan pompa, katup, dan komponen lain dapat menghasilkan partikel logam atau bahan permukaan; penyebaran partikel tersebut bergantung pada sirkulasi fluida dan efektivitas filtrasi. Catatan servis dan inspeksi titik masuk membantu membedakan sumber yang berulang dari kejadian sesaat (Parr, A. (2011). Hydraulics and Pneumatics: A Technician's and Engineer's Guide (3rd ed.). Butterworth-Heinemann. ISBN 978-0-08-096674-8.).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sumber kontaminasi adalah asal bahan atau fase yang mencemari fluida. Perubahan jumlah partikel ΔN adalah selisih jumlah akhir N₂ dan jumlah awal N₁ pada volume sampel yang setara, yaitu ΔN = N₂ − N₁; satuannya partikel/mL jika kedua pengukuran dilaporkan per mililiter. Nilai ΔN positif menunjukkan kenaikan terukur, tetapi tidak dengan sendirinya membuktikan lokasi sumber.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Perubahan jumlah partikel: ΔN = N₂ − N₁. Prosedur: tinjau riwayat pengisian dan servis, periksa breather, tutup, seal, serta jalur yang terbuka, kemudian bandingkan hasil sampel sebelum dan sesudah kondisi operasi atau perawatan yang dicurigai. Pastikan metode dan volume sampel sebanding sebelum menarik kesimpulan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pengukuran menunjukkan 4.200 partikel/mL sebelum servis dan 5.000 partikel/mL sesudah servis. ΔN = 5.000 − 4.200 = 800 partikel/mL; hasil ini menunjukkan kenaikan terukur yang perlu ditelusuri, bukan bukti tunggal bahwa servis adalah penyebabnya. Latihan: hasil sebelum operasi 2.600 partikel/mL dan sesudah operasi 3.350 partikel/mL; hitung ΔN.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas jalur dan penelusuran sumber kontaminasi, bukan prosedur pembongkaran atau diagnosis internal pompa dan katup. Pemeriksaan komponen yang aus secara mendalam mengikuti buku khusus komponen terkait dan petunjuk produsen.</p>
  <h4>Keterkaitan</h4>
  <p>Pembaca sebaiknya memahami perbedaan partikel, air, udara, dan produk oksidasi pada Subbab A. Penelusuran sumber membantu menentukan titik pengendalian sebelum menetapkan sasaran kebersihan pada Subbab D.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menganggap peningkatan partikel otomatis berasal dari satu komponen tertentu. Hindari kesimpulan itu dengan membandingkan sampel yang sebanding, meninjau riwayat servis, dan memeriksa beberapa jalur kontaminasi.</p>
  </details>
  <details>
  <summary><h3>C. Kode kebersihan partikel ISO 4406 (format tiga angka) dan cara pembacaannya</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan format tiga angka ISO 4406, ambang ukuran partikel yang dilaporkan, dan cara membaca kode. Pembaca membedakan kode kebersihan dari hasil pengukuran kontaminan selain partikel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan arti tiga angka pada kode ISO 4406 dan menyatakan rentang jumlah partikel yang sesuai bagi setiap ambang ukuran. Pembaca mampu mengonversi hasil jumlah partikel menjadi kode dengan tabel standar yang berlaku.</p>
  <h4>Poin bahasan</h4>
  <p>ISO 4406 menyatakan kebersihan partikel dalam tiga angka kode yang mewakili jumlah partikel kumulatif per mililiter pada ukuran ≥4 μm, ≥6 μm, dan ≥14 μm. Setiap angka kode merujuk pada rentang konsentrasi dalam tabel standar; kenaikan satu angka kode menandakan rentang jumlah partikel yang lebih tinggi, bukan kenaikan jumlah yang tetap. Sebagai contoh, kode 18/16/13 menunjukkan tiga tingkat kebersihan berturut-turut untuk ambang ukuran tersebut, bukan ukuran partikel dalam μm. Kode ini tidak menyatakan kadar air, udara, atau oksidasi fluida (Esposito, A. (2009). Fluid Power with Applications (7th ed.). Pearson. ISBN 978-0-13-513690-4.).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kode kebersihan ISO 4406 adalah triplet bilangan bulat (a₄, a₆, a₁₄) yang mewakili kelas jumlah partikel kumulatif per mililiter pada ukuran ≥4 μm, ≥6 μm, dan ≥14 μm. Jumlah partikel dinyatakan dalam partikel/mL; tiap angka kode dipetakan ke rentang konsentrasi menurut tabel ISO 4406, bukan diperlakukan sebagai jumlah partikel langsung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Notasi pelaporan: a₄/a₆/a₁₄. Prosedur: dapatkan jumlah kumulatif partikel per mililiter pada ketiga ambang ukuran dari alat atau laboratorium, cocokkan setiap hasil dengan rentang pada tabel ISO 4406 yang digunakan, lalu tuliskan tiga angka dalam urutan 4 μm, 6 μm, dan 14 μm. Untuk kelas 18, 16, dan 13, rentang tipikal masing-masing ialah lebih dari 1.300 hingga 2.500, lebih dari 320 hingga 640, dan lebih dari 40 hingga 80 partikel/mL; verifikasi batas pada edisi standar yang berlaku.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hasil laboratorium menunjukkan 1.800 partikel/mL pada ≥4 μm, 500 partikel/mL pada ≥6 μm, dan 60 partikel/mL pada ≥14 μm. Berdasarkan rentang tipikal, ketiganya masuk kelas 18, 16, dan 13, sehingga kode dilaporkan 18/16/13. Latihan: hasil pada ≥4 μm adalah 700 partikel/mL, pada ≥6 μm 250 partikel/mL, dan pada ≥14 μm 30 partikel/mL; gunakan tabel ISO 4406 untuk menentukan triplet kodenya.</p>
  <h4>Batas Cakupan</h4>
  <p>Contoh rentang merupakan ilustrasi pembacaan dan harus dicocokkan dengan tabel dalam edisi ISO 4406 yang berlaku serta metode pengukuran yang dipakai. Kode partikel tidak menggantikan pengujian kadar air, udara, atau kondisi kimia fluida.</p>
  <h4>Keterkaitan</h4>
  <p>Pemahaman jenis partikel pada Subbab A dan sumbernya pada Subbab B merupakan prasyarat untuk menafsirkan hasil kode. Kode yang telah ditetapkan menjadi masukan untuk pemilihan sasaran kebersihan pada Subbab D.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah membaca angka kode sebagai jumlah partikel atau membalik urutan ambang ukuran. Hindari kekeliruan dengan mencatat urutan 4, 6, lalu 14 μm serta menggunakan tabel ISO yang sesuai.</p>
  </details>
  <details>
  <summary><h3>D. Tingkat kebersihan target berdasarkan kepekaan komponen hidrolik</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas penetapan sasaran kebersihan berdasarkan kepekaan komponen dan kondisi operasi. Sasaran diperlakukan sebagai persyaratan sistem yang perlu diverifikasi, bukan angka universal bagi semua unit hidrolik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih sasaran awal yang konsisten dengan persyaratan komponen atau produsen dan menjelaskan alasan pemilihannya. Pembaca mampu membandingkan kode hasil pengukuran dengan sasaran tanpa menganggap perbedaan angka sebagai selisih jumlah partikel yang linear.</p>
  <h4>Poin bahasan</h4>
  <p>Komponen dengan celah kerja kecil atau kendali aliran yang peka umumnya memerlukan fluida lebih bersih dibanding komponen yang toleran terhadap kontaminasi, tetapi kebutuhan aktual harus mengikuti spesifikasi produsen. Penetapan target mempertimbangkan komponen paling peka dalam rangkaian, tekanan, siklus kerja, dan kemampuan filtrasi serta pemantauan. Perbandingan target dengan hasil sampel harus memakai format ISO 4406 yang sama dan metode pengujian yang sebanding. Jika hasil tidak memenuhi target, telusuri penyebab kontaminasi dan evaluasi kondisi filtrasi sebelum menetapkan tindakan korektif (Parr, A. (2011). Hydraulics and Pneumatics: A Technician's and Engineer's Guide (3rd ed.). Butterworth-Heinemann. ISBN 978-0-08-096674-8.).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tingkat kebersihan target adalah triplet kode ISO 4406 yang ditetapkan sebagai batas penerimaan fluida bagi sistem atau komponen tertentu. Triplet hasil dan triplet target dibandingkan per posisi; angka kode yang lebih rendah menunjukkan kelas jumlah partikel yang lebih rendah, sedangkan batas penerimaan final ditentukan oleh spesifikasi teknis yang berlaku.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tuliskan target T = (t₄, t₆, t₁₄) dan hasil sampel H = (h₄, h₆, h₁₄). Bandingkan tiap posisi kode sesuai aturan penerimaan yang ditetapkan produsen; jangan menghitung selisih kode sebagai persentase jumlah partikel. Langkah kerja: identifikasi komponen paling peka, peroleh persyaratan produsennya, tetapkan target sistem, lalu verifikasi hasil sampel terhadap target.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: persyaratan sistem ditetapkan 18/16/13, sedangkan hasil sampel 19/17/14. Hasil berada satu kelas kode lebih tinggi pada tiap posisi sehingga tidak memenuhi target yang ditetapkan; tindakan berikutnya ialah menelusuri sumber dan memeriksa pengendalian kontaminasi, bukan menganggap jumlah partikel naik tepat satu unit. Latihan: target 20/18/15 dan hasil sampel 19/18/16; tentukan posisi yang memenuhi target dan posisi yang perlu dievaluasi berdasarkan aturan penerimaan produsen.</p>
  <h4>Batas Cakupan</h4>
  <p>Contoh sasaran tidak dimaksudkan sebagai rekomendasi universal untuk semua unit atau komponen. Penetapan akhir wajib mengikuti dokumentasi produsen, kondisi operasi, dan persyaratan sistem; desain internal pompa atau katup tidak dibahas di sini.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menggunakan kode ISO 4406 dari Subbab C dan informasi kepekaan komponen dari dokumentasi teknis. Sasaran yang telah ditentukan menjadi acuan pemantauan rutin melalui pengambilan sampel pada Subbab E.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menganggap semua sistem memakai target yang sama atau menafsirkan kenaikan satu angka kode sebagai persentase kenaikan tetap. Gunakan persyaratan komponen paling peka dan tabel ISO untuk menilai hasil.</p>
  </details>
  <details>
  <summary><h3>E. Prinsip pengambilan sampel oli representatif untuk analisis laboratorium</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menetapkan prinsip pengambilan sampel yang mewakili kondisi fluida dalam sistem dan mengurangi risiko kontaminasi saat prosedur. Fokusnya ialah konsistensi lokasi, kondisi operasi, wadah, dan pencatatan sampel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun urutan pengambilan sampel yang mengurangi kontaminasi dari luar dan mencatat informasi penting untuk laboratorium. Pembaca mampu menentukan volume gabungan ketika beberapa sampel dengan volume sama diperlukan.</p>
  <h4>Poin bahasan</h4>
  <p>Sampel representatif diperoleh dari titik yang mencerminkan fluida bersirkulasi, bukan dari dasar reservoir yang dapat menampung endapan, kecuali tujuan pengujian memang memeriksa endapan tersebut. Gunakan titik sampel yang dirancang untuk tujuan itu, bersihkan bagian luar port, buang volume awal sesuai prosedur fasilitas, lalu isi wadah laboratorium yang bersih tanpa menyentuh bagian dalam tutup atau wadah. Ambil sampel pada kondisi operasi yang konsisten dan catat identitas unit, lokasi, waktu, temperatur, kondisi operasi, serta riwayat penggantian filter atau penambahan oli. Prosedur yang konsisten membantu laboratorium menafsirkan hasil kebersihan dan membandingkan tren antarpengambilan (Esposito, A. (2009). Fluid Power with Applications (7th ed.). Pearson. ISBN 978-0-13-513690-4.).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sampel representatif adalah bagian fluida yang diambil dengan cara dan kondisi terdokumentasi sehingga hasil analisisnya relevan untuk menilai fluida pada lokasi dan waktu pengambilan. Volume gabungan Vₜ dari n sampel bervolume sama v dihitung sebagai Vₜ = n × v; volume dinyatakan dalam liter (L) atau mililiter (mL), dengan satuan dijaga konsisten.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Volume gabungan: Vₜ = n × v. Prosedur operasional: pastikan titik sampel sesuai tujuan dan aman diakses, siapkan wadah laboratorium bersih, bersihkan port, lakukan pembilasan awal sesuai prosedur setempat, ambil sampel saat kondisi operasi yang ditentukan, tutup segera, beri label, lalu kirim bersama formulir riwayat sampel. Ikuti petunjuk laboratorium untuk volume minimum dan penanganan sampel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tiga wadah masing-masing diisi 0,10 L untuk tiga analisis yang diminta. Vₜ = 3 × 0,10 L = 0,30 L. Volume ini mencukupi hanya jika persyaratan laboratorium tidak melebihi 0,30 L dan tiap wadah diisi serta diberi label sesuai analisisnya. Latihan: dua analisis memerlukan masing-masing 0,15 L dan satu analisis memerlukan 0,10 L; hitung volume total yang perlu disiapkan.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini menjelaskan prinsip pengambilan dan pencatatan sampel, bukan metode analisis laboratorium atau penanganan bahan berbahaya secara terperinci. Persyaratan volume, wadah, pembilasan port, dan pengiriman mengikuti laboratorium serta prosedur keselamatan fasilitas.</p>
  <h4>Keterkaitan</h4>
  <p>Penetapan target kebersihan pada Subbab D menentukan alasan, waktu, dan parameter pengambilan sampel. Hasil laboratorium kemudian dibandingkan dengan target serta dipakai untuk menilai efektivitas pengendalian kontaminasi pada unit tenaga hidrolik.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah mengambil sampel dari wadah terbuka atau dasar reservoir tanpa mempertimbangkan tujuan pengujian, sehingga hasil tidak mewakili fluida bersirkulasi. Cegah kontaminasi silang dengan wadah bersih, port yang sesuai, prosedur konsisten, dan pencatatan kondisi sampel.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Dasar Filtrasi dan Evaluasi Kinerja Filter Hidrolik</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan mekanisme filtrasi, ukuran kinerja, kapasitas tampung kotoran, penurunan tekanan, dan karakteristik media filter pada unit tenaga hidrolik. Pembahasan membantu pembaca memilih serta mengevaluasi filter tekanan, hisap, atau balik berdasarkan kondisi operasi, tanpa mengulas rancangan internal pompa, katup proporsional atau servo, maupun aktuator yang dibahas dalam buku lain.</p>
  <details>
  <summary><h3>A. Mekanisme penangkapan partikel: penyaringan permukaan dan filtrasi kedalaman</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan penahanan partikel pada permukaan elemen dari penangkapan partikel di dalam struktur media. Fokusnya adalah memahami jalur aliran, ukuran pori efektif, dan kemungkinan pelepasan atau penumpukan kontaminan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca dapat membedakan penyaringan permukaan dan filtrasi kedalaman serta menjelaskan lokasi penangkapan partikel pada masing-masing mekanisme. Pembaca juga dapat menghitung fraksi partikel yang tertangkap dari data jumlah partikel masuk dan keluar.</p>
  <h4>Poin bahasan</h4>
  <p>Pada penyaringan permukaan, partikel tertahan terutama pada sisi hulu media ketika ukurannya menghambat jalur aliran efektif, sedangkan pada filtrasi kedalaman partikel ditangkap di sepanjang struktur berpori melalui kombinasi penyaringan, intersepsi, dan tumbukan. Penumpukan kontaminan di permukaan dapat membentuk lapisan yang menambah hambatan aliran, sementara media kedalaman menyediakan lintasan penangkapan yang lebih panjang. Mekanisme aktual dipengaruhi struktur media, distribusi ukuran partikel, viskositas, dan laju alir (Esposito, 2009).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Penyaringan permukaan adalah pemisahan yang dominan terjadi pada permukaan hulu media; filtrasi kedalaman adalah pemisahan yang berlangsung dalam volume media. Fraksi tertangkap f = (Nₘ − Nₖ) ÷ Nₘ, dengan Nₘ jumlah partikel masuk dan Nₖ jumlah partikel keluar pada rentang ukuran yang sama, keduanya berupa hitungan atau konsentrasi dalam partikel/mL; f tidak berdimensi dan bernilai 0 sampai 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung f dengan langkah berikut: ukur Nₘ dan Nₖ pada volume sampel serta rentang ukuran yang setara; kurangi Nₖ dari Nₘ; bagi selisih dengan Nₘ. Persentase penangkapan = 100f%. Jika Nₘ = 0, fraksi tidak dapat ditentukan dari persamaan ini.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sampel sebelum filter berisi 1.000 partikel/mL dan sampel sesudah filter berisi 250 partikel/mL pada rentang ukuran yang sama. f = (1.000 − 250) ÷ 1.000 = 0,75, sehingga fraksi tertangkap 75%. Latihan: sampel masuk berisi 800 partikel/mL dan sampel keluar berisi 120 partikel/mL; hitung fraksi dan persentase partikel tertangkap.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan menguraikan prinsip penangkapan, bukan memprediksi kinerja media dari ukuran pori nominal saja. Pemilihan filter untuk sirkuit tertentu dan penentuan tingkat kebersihan sistem dibahas dalam konteks aplikasi pada bagian lain.</p>
  <h4>Keterkaitan</h4>
  <p>Pemahaman tentang partikel masuk dan keluar menjadi prasyarat untuk menafsirkan rasio beta pada Subbab B. Mekanisme penangkapan juga membantu menjelaskan perubahan kapasitas dan hambatan media pada Subbab C dan D.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum adalah menganggap ukuran pori nominal sebagai batas mutlak yang menjamin semua partikel lebih besar tertahan. Hindari kesimpulan tersebut dengan membedakan ukuran nominal dari kinerja terukur pada rentang ukuran partikel tertentu.</p>
  </details>
  <details>
  <summary><h3>B. Definisi rasio beta (βₓ) dan hubungan terhadap efisiensi penangkapan partikel</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memperkenalkan rasio beta sebagai ukuran kinerja filter pada ukuran partikel tertentu. Pembaca menafsirkan perbandingan hitungan hulu dan hilir serta hubungannya dengan efisiensi penangkapan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca dapat menghitung βₓ dari data jumlah partikel hulu dan hilir serta mengubahnya menjadi efisiensi penangkapan. Pembaca dapat menyatakan arti indeks x sebagai ukuran partikel dalam mikrometer.</p>
  <h4>Poin bahasan</h4>
  <p>Rasio beta pada ukuran x mikrometer adalah perbandingan jumlah partikel berukuran sekurang-kurangnya x di sisi hulu dengan jumlah partikel pada ukuran yang sama di sisi hilir. Untuk βₓ yang terdefinisi, efisiensi penangkapan pada ukuran tersebut adalah ηₓ = (1 − 1/βₓ) × 100%. Pengukuran harus menggunakan kondisi uji dan rentang ukuran yang sebanding agar perbandingan bermakna (Parr, 2011).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>βₓ = Nᵤ,ₓ ÷ Nₕ,ₓ, dengan βₓ rasio beta tanpa satuan, x ukuran partikel dalam mikrometer (µm), Nᵤ,ₓ jumlah partikel berukuran sekurang-kurangnya x di hulu, dan Nₕ,ₓ jumlah partikel berukuran sekurang-kurangnya x di hilir. Efisiensi ηₓ dinyatakan dalam persen; bila Nₕ,ₓ = 0, rasio tidak dapat dihitung sebagai nilai hingga dari hitungan tersebut.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah operasional: tentukan ukuran x yang dinilai; hitung atau ukur Nᵤ,ₓ dan Nₕ,ₓ pada sampel sebanding; hitung βₓ = Nᵤ,ₓ ÷ Nₕ,ₓ; lalu hitung ηₓ = (1 − 1/βₓ) × 100%. Sebagai pemeriksaan, βₓ = 1 berarti efisiensi 0%, sedangkan βₓ = 100 berarti efisiensi 99%.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada ukuran x = 5 µm, hitungan hulu 10.000 partikel dan hilir 100 partikel. β₅ = 10.000 ÷ 100 = 100; η₅ = (1 − 1/100) × 100% = 99%. Latihan: pada ukuran x = 3 µm, hitungan hulu 6.000 partikel dan hilir 30 partikel; hitung β₃ dan η₃.</p>
  <h4>Batas Cakupan</h4>
  <p>Rasio beta menyatakan kinerja penangkapan pada ukuran partikel dan kondisi pengujian tertentu, bukan jaminan bahwa semua partikel di atas ukuran itu tertahan pada setiap kondisi lapangan. Subbab ini tidak menetapkan standar uji atau tingkat kebersihan yang wajib bagi seluruh sistem.</p>
  <h4>Keterkaitan</h4>
  <p>Pembaca perlu memahami fraksi partikel masuk dan keluar dari Subbab A sebelum menghitung rasio beta. Nilai kinerja filter menjadi salah satu masukan untuk memahami laju penumpukan kontaminan dan umur pakai pada Subbab C.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan konkret adalah menyebut β₅ = 100 sebagai efisiensi 100%; hasil yang benar ialah 99%. Untuk menghindarinya, hitung terlebih dahulu kebocoran fraksi 1/βₓ, lalu kurangi dari satu.</p>
  </details>
  <details>
  <summary><h3>C. Hubungan kapasitas tampung kotoran (dirt-holding capacity) dan umur pakai filter</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menghubungkan jumlah kontaminan yang dapat ditahan elemen dengan laju kontaminan yang masuk dan tertangkap. Pembaca mengenali bahwa estimasi umur pakai merupakan pendekatan yang bergantung pada kondisi operasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca dapat menghitung laju massa kontaminan tertangkap dari konsentrasi, laju alir, dan efisiensi. Pembaca dapat memperkirakan waktu menuju kapasitas tampung berdasarkan data yang diberikan serta mengidentifikasi asumsi estimasinya.</p>
  <h4>Poin bahasan</h4>
  <p>Kapasitas tampung kotoran adalah massa kontaminan yang dapat ditahan elemen hingga batas kinerja atau batas penurunan tekanan yang ditetapkan. Perkiraan umur pakai meningkat jika kapasitas elemen lebih besar dan menurun jika konsentrasi kontaminan, laju alir, atau efisiensi penangkapan meningkat. Perkiraan sederhana mengasumsikan kondisi operasi dan konsentrasi tetap; perubahan beban kontaminan, viskositas, atau keadaan elemen membuat umur aktual berbeda (Esposito, 2009).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kapasitas tampung Mₖ dinyatakan dalam gram (g); konsentrasi kontaminan C dalam g/L; laju alir Q dalam L/min; efisiensi penangkapan η sebagai bilangan tanpa satuan antara 0 dan 1; laju massa tertangkap ṁₖ = C Q η dalam g/min; dan perkiraan waktu t dalam menit (min).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dengan C, Q, dan η konstan, hitung ṁₖ = C × Q × η, kemudian perkirakan t = Mₖ ÷ ṁₖ. Pastikan satuan konsisten sehingga g dibagi g/min menghasilkan menit. Gunakan kapasitas yang dinyatakan untuk batas kinerja yang relevan, bukan kapasitas tanpa kondisi uji.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mₖ = 180 g, C = 0,02 g/L, Q = 30 L/min, dan η = 0,90. Laju tertangkap ṁₖ = 0,02 × 30 × 0,90 = 0,54 g/min; waktu taksiran t = 180 ÷ 0,54 = 333,33 min, atau sekitar 5,56 jam. Latihan: Mₖ = 240 g, C = 0,015 g/L, Q = 40 L/min, dan η = 0,80; hitung laju tertangkap dan waktu taksiran dalam menit.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan ini merupakan estimasi dengan laju alir, konsentrasi, dan efisiensi tetap, bukan jadwal penggantian filter yang berlaku universal. Penentuan interval servis harus mempertimbangkan batas tekanan elemen, indikator clogging, serta rekomendasi produsen.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab B menyediakan konsep efisiensi penangkapan yang digunakan dalam estimasi laju massa pada subbab ini. Penumpukan kotoran yang diperkirakan juga berkaitan dengan kenaikan penurunan tekanan yang dibahas pada Subbab D.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum adalah membagi kapasitas dengan laju kontaminan masuk tanpa memperhitungkan efisiensi, atau mencampur satuan g/L dan L/min tanpa memeriksa hasilnya. Tulis satuan pada setiap faktor dan gunakan η sebagai pecahan, misalnya 90% = 0,90.</p>
  </details>
  <details>
  <summary><h3>D. Penurunan tekanan (Δp) melintasi elemen filter sebagai fungsi viskositas dan laju alir</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas pengaruh viskositas dan laju alir terhadap penurunan tekanan elemen filter serta cara membuat estimasi perbandingan sederhana. Pembaca membedakan kecenderungan teoritis dari karakteristik aktual yang harus diperoleh dari data elemen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca dapat menghitung estimasi perubahan Δp dengan pendekatan proporsional pada kondisi yang sesuai. Pembaca dapat menyebutkan variabel operasi dan kondisi elemen yang menyebabkan hasil aktual menyimpang dari estimasi tersebut.</p>
  <h4>Poin bahasan</h4>
  <p>Penurunan tekanan elemen adalah selisih tekanan antara sisi masuk dan sisi keluar filter, dan umumnya meningkat ketika viskositas atau laju alir meningkat. Pada pendekatan aliran laminar melalui elemen yang tidak berubah, Δp dapat diperkirakan sebanding dengan viskositas dinamis dan laju alir; hubungan ini tidak menggantikan kurva pabrikan. Kontaminan yang tertahan dan perubahan temperatur juga dapat mengubah hambatan elemen serta pembacaan indikator clogging (Parr, 2011).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Δp = pₘ − pₖ, dengan pₘ tekanan masuk dan pₖ tekanan keluar dalam pascal (Pa) atau bar; viskositas dinamis μ dalam Pa·s; dan laju alir Q dalam m³/s atau L/min. Untuk pendekatan perbandingan, jika geometri dan keadaan elemen tetap serta aliran berada pada rezim yang sesuai, Δp₂/Δp₁ ≈ (μ₂/μ₁)(Q₂/Q₁); semua rasio tidak berdimensi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ukur Δp pada tekanan masuk dan keluar dengan satuan yang sama. Untuk estimasi perbandingan pada elemen dan rezim aliran yang tetap, hitung Δp₂ = Δp₁ × (μ₂/μ₁) × (Q₂/Q₁); gunakan jenis viskositas yang konsisten pada kedua kondisi. Bandingkan hasil dengan kurva pabrikan dan batas indikator, sebab pendekatan proporsional tidak berlaku universal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada elemen yang sama, Δp₁ = 0,20 bar pada viskositas kinematis 32 mm²/s dan Q₁ = 20 L/min. Dengan pendekatan proporsional pada fluida dan elemen yang sama, untuk 46 mm²/s dan 30 L/min, Δp₂ = 0,20 × (46 ÷ 32) × (30 ÷ 20) = 0,43125 bar. Latihan: Δp₁ = 0,15 bar pada 40 mm²/s dan 25 L/min; estimasikan Δp₂ pada 48 mm²/s dan 30 L/min menggunakan pendekatan yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus perbandingan merupakan pendekatan, bukan persamaan universal untuk semua media, tingkat kontaminasi, atau rezim aliran. Penentuan batas operasi dan respons indikator clogging harus mengacu pada spesifikasi filter dan sistem.</p>
  <h4>Keterkaitan</h4>
  <p>Konsep viskositas dan laju alir membantu menjelaskan mengapa elemen yang mulai menahan kotoran dapat menunjukkan Δp yang meningkat. Hasil evaluasi ini menjadi pertimbangan saat membandingkan media filter pada Subbab E.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan konkret adalah mengubah viskositas dan laju alir ke kondisi baru tetapi hanya mengalikan salah satu rasionya; contoh ini memerlukan kedua faktor. Hindari penggunaan pendekatan tersebut sebagai nilai pasti ketika kondisi elemen atau rezim aliran berubah.</p>
  </details>
  <details>
  <summary><h3>E. Jenis media filter: selulosa, serat kaca (microglass), dan kawat baja tahan karat</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membandingkan karakter umum media selulosa, serat kaca, dan kawat baja tahan karat tanpa menetapkan satu media sebagai pilihan terbaik untuk semua aplikasi. Fokusnya adalah menilai kesesuaian media berdasarkan data kinerja, kompatibilitas, kondisi operasi, dan kebutuhan pemeliharaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca dapat menguraikan perbedaan umum tiga jenis media dan menyebutkan parameter yang perlu diperiksa sebelum memilih elemen. Pembaca juga dapat menghitung efisiensi dari data uji partikel sebagai salah satu dasar perbandingan.</p>
  <h4>Poin bahasan</h4>
  <p>Media selulosa umumnya dibuat dari serat organik; media serat kaca atau microglass memakai serat halus yang dapat disusun untuk menyediakan jalur filtrasi efektif; kawat baja tahan karat membentuk media berpori yang dapat dipilih untuk kondisi operasi tertentu. Perbandingan harus memeriksa rasio beta pada ukuran partikel sasaran, kapasitas tampung, Δp awal dan batas operasi, kompatibilitas fluida, serta karakter pembersihan jika media dapat digunakan kembali. Sifat dan kinerja aktual berbeda menurut konstruksi elemen dan data pabrikan (Esposito, 2009).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Media filter adalah bahan berpori yang menahan kontaminan sambil melewatkan fluida. Selulosa, serat kaca (microglass), dan kawat baja tahan karat merupakan kelompok bahan media; karakter yang dievaluasi mencakup βₓ tanpa satuan, kapasitas tampung dalam g, serta Δp dalam Pa atau bar pada kondisi uji yang dinyatakan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk membandingkan efisiensi terukur pada ukuran x, gunakan βₓ = Nᵤ,ₓ ÷ Nₕ,ₓ lalu ηₓ = (1 − 1/βₓ) × 100%. Setelah perhitungan, cocokkan nilai tersebut dengan kapasitas tampung, Δp, kompatibilitas fluida, dan batas temperatur dari spesifikasi elemen; jangan menyimpulkan pilihan media dari nama bahan saja.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: data uji sebuah elemen microglass mencatat 10.000 partikel hulu dan 20 partikel hilir pada ukuran x yang sama. βₓ = 10.000 ÷ 20 = 500; ηₓ = (1 − 1/500) × 100% = 99,8%. Angka ini adalah hasil pada kondisi uji tersebut, bukan sifat universal semua media microglass. Latihan: elemen kawat baja tahan karat mencatat 4.800 partikel hulu dan 48 partikel hilir pada ukuran x yang sama; hitung βₓ dan ηₓ.</p>
  <h4>Batas Cakupan</h4>
  <p>Uraian ini hanya membandingkan kategori media dan parameter evaluasinya; pemilihan akhir memerlukan data elemen, kondisi fluida, dan persyaratan sistem. Rancangan internal pompa, katup proporsional atau servo, serta aktuator tidak dibahas dalam subbab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Pembaca menggunakan mekanisme filtrasi dari Subbab A, rasio beta dari Subbab B, dan hubungan kapasitas serta Δp dari Subbab C dan D untuk menilai media. Penilaian tersebut mengantar pada penerapan filter yang sesuai dalam unit tenaga hidrolik.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum adalah menganggap semua media dari bahan yang sama memiliki efisiensi, kapasitas, dan Δp yang identik. Bandingkan data elemen pada ukuran partikel, laju alir, viskositas, serta kondisi uji yang setara.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Filter Hisap, Filter Tekanan, dan Filter Balik</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas fungsi, lokasi, pemilihan, dan pemeriksaan filter hisap, tekanan, balik, serta unit filtrasi lepas jalur pada sistem tenaga hidrolik. Penekanan diberikan pada kebersihan fluida, batas rugi tekanan, kapasitas alir, dan perlindungan komponen. Pembahasan tidak mencakup rancangan internal pompa atau katup peka, yang dijelaskan dalam buku lain.</p>
  <details>
  <summary><h3>A. Penempatan dan batasan filter hisap (suction strainer) terkait risiko kavitasi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan fungsi saringan hisap kasar dan dampak hambatan aliran terhadap tekanan masuk pompa. Penempatan serta pemilihan ukuran dibahas dengan mempertimbangkan viskositas, temperatur, dan kondisi penyumbatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat membedakan saringan hisap dari filter halus dan menjelaskan kaitan rugi tekanan sisi hisap dengan risiko kavitasi. Pembaca juga dapat menghitung kecepatan aliran dalam pipa hisap dari debit dan diameter.</p>
  <h4>Poin bahasan</h4>
  <p>Saringan hisap lazim ditempatkan di dalam reservoir atau pada saluran masuk untuk menahan partikel kasar, tetapi elemen yang terlalu halus atau tersumbat dapat meningkatkan rugi tekanan dan mengurangi tekanan masuk pompa. Diameter pipa dan luas terbuka saringan perlu dipilih agar kecepatan aliran dan hambatan tetap rendah pada debit puncak serta fluida dingin yang lebih kental. Kecepatan rata-rata dihitung dari debit volumetrik dibagi luas penampang, sedangkan pemeriksaan Reynolds membantu mengidentifikasi karakter aliran dalam pipa. Esposito, A. (2009). Fluid Power with Applications (7th ed.). Pearson. ISBN 978-0-13-513690-4.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Saringan hisap adalah elemen berpori pada jalur masuk pompa yang menahan kontaminan kasar. Debit volumetrik Q dinyatakan dalam m³/s, diameter dalam pipa D dalam m, luas penampang A dalam m², kecepatan rata-rata v dalam m/s, massa jenis fluida ρ dalam kg/m³, viskositas dinamik μ dalam Pa·s, dan bilangan Reynolds Re tanpa satuan; untuk pipa bulat, A = πD²/4 dan Re = ρvD/μ.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung luas pipa dengan A = πD²/4, lalu kecepatan dengan v = Q/A. Hitung Re = ρvD/μ menggunakan sifat fluida pada temperatur kerja; periksa pula rugi tekanan pipa lurus dengan Darcy-Weisbach, Δp = f(L/D)(ρv²/2), dengan f faktor gesek tanpa satuan dan L panjang pipa dalam m. Bandingkan hasil perhitungan serta rugi saringan bersih dan kotor dengan batas tekanan masuk yang diizinkan produsen pompa.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Debit hisap 40 L/min = 0,000667 m³/s dan diameter dalam pipa 40 mm = 0,040 m. Luasnya A = π(0,040 m)²/4 = 0,001257 m²; kecepatannya v = 0,000667/0,001257 = 0,531 m/s. Latihan: Untuk Q = 54 L/min dan D = 50 mm, hitung A dan v dalam satuan SI.</p>
  <h4>Batas Cakupan</h4>
  <p>Contoh perhitungan mengasumsikan aliran tunak dan pipa bulat, serta tidak menggantikan pemeriksaan rugi tekanan aktual pada elemen saringan. Rancangan internal pompa dan penetapan batas tekanan masuk diserahkan kepada spesifikasi produsen serta buku pompa terkait.</p>
  <h4>Keterkaitan</h4>
  <p>Pemahaman debit, viskositas, dan rugi tekanan menjadi prasyarat untuk membandingkan lokasi filtrasi. Subbab berikutnya membahas filter tekanan yang dipasang setelah pompa untuk melindungi komponen peka.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah memilih saringan berdasarkan kehalusan saja tanpa memeriksa luas efektif dan rugi tekanan ketika kotor. Hindari kesalahan dengan menghitung kecepatan pada debit puncak, mempertimbangkan temperatur terendah, dan memeriksa batas tekanan masuk pompa.</p>
  </details>
  <details>
  <summary><h3>B. Perancangan filter tekanan tinggi (pressure line filter) untuk melindungi katup peka</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas fungsi filter tekanan setelah pompa, kelas tekanan rumah filter, dan pemilihan elemen untuk mengurangi kontaminasi sebelum fluida mencapai katup peka. Rasio beta digunakan untuk menyatakan kinerja penahanan partikel pada ukuran tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung rasio beta dan efisiensi penahanan dari data jumlah partikel sebelum dan sesudah filter. Pembaca dapat menyusun kriteria pemilihan filter berdasarkan tekanan kerja, debit, kontaminasi sasaran, dan rugi tekanan.</p>
  <h4>Poin bahasan</h4>
  <p>Filter tekanan ditempatkan pada jalur bertekanan untuk menahan partikel sebelum fluida memasuki komponen yang toleransinya peka terhadap kontaminasi. Rumah filter, elemen, segel, dan indikator perlu memiliki tekanan kerja serta tekanan kejut yang sesuai dengan kondisi sistem. Kinerja elemen dinyatakan melalui rasio beta pada ukuran partikel tertentu, bukan hanya melalui label mikron nominal. Parr, A. (2011). Hydraulics and Pneumatics: A Technician's and Engineer's Guide (3rd ed.). Butterworth-Heinemann. ISBN 978-0-08-096674-8.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio beta βₓ adalah perbandingan jumlah partikel berukuran x μm atau lebih besar di sisi hulu terhadap jumlah partikel seukuran itu di sisi hilir. Efisiensi penahanan ηₓ dinyatakan dalam persen; x adalah ukuran partikel dalam μm, Nₕ jumlah partikel hulu, dan Nₜ jumlah partikel hilir untuk volume sampel yang setara.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung βₓ = Nₕ/Nₜ, kemudian ηₓ = (1 − 1/βₓ) × 100%. Pastikan jumlah partikel hulu dan hilir berasal dari ukuran partikel, volume sampel, dan kondisi uji yang sama. Pilih filter dengan tekanan nominal memadai, kapasitas debit sesuai, serta rasio beta yang memenuhi kebutuhan kebersihan komponen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada ukuran 10 μm, pengujian mencatat Nₕ = 12.000 partikel dan Nₜ = 60 partikel. Maka β₁₀ = 12.000/60 = 200 dan η₁₀ = (1 − 1/200) × 100% = 99,5%. Latihan: Pada ukuran 6 μm, Nₕ = 9.000 dan Nₜ = 45; hitung β₆ dan η₆.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemilihan rasio beta tidak dengan sendirinya menetapkan kelas kebersihan sistem karena hasil juga dipengaruhi sumber kontaminasi, prosedur pengambilan sampel, dan kondisi operasi. Detail toleransi internal katup peka dan desain elemen filter tertentu diserahkan kepada buku komponen terkait serta data produsen.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menggunakan konsep tekanan kerja dan kontaminasi yang telah diperkenalkan pada bagian sistem tenaga hidrolik. Setelah filter tekanan, subbab berikutnya membandingkan filter pada jalur balik yang harus mengakomodasi aliran puncak.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan hitung yang sering terjadi ialah membalik pembilang dan penyebut rasio beta atau menyamakan nilai beta dengan persentase efisiensi. Gunakan jumlah partikel hulu sebagai pembilang dan hitung efisiensi dengan rumus terpisah.</p>
  </details>
  <details>
  <summary><h3>C. Perancangan filter jalur balik (return line filter) dan kapasitas alir puncak</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan penempatan filter balik sebelum fluida kembali ke reservoir dan pengaruh debit puncak terhadap ukuran elemen serta rumah filter. Perhatian diberikan pada rugi tekanan, tekanan balik, dan variasi aliran selama operasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menentukan debit desain filter balik dari kondisi aliran maksimum yang relevan. Pembaca dapat menghitung kecepatan dalam pipa balik dan menjelaskan mengapa kapasitas filter perlu diperiksa pada kondisi transien.</p>
  <h4>Poin bahasan</h4>
  <p>Filter balik menangkap kontaminan yang terbawa fluida sebelum fluida masuk kembali ke reservoir, sehingga penempatannya harus mempertimbangkan jalur balik gabungan dan kemungkinan aliran sesaat yang tinggi. Debit desain tidak boleh ditetapkan hanya dari debit rata-rata pompa apabila aliran balik gabungan atau transien dapat menghasilkan puncak yang lebih besar. Kapasitas elemen dan rumah filter perlu diperiksa bersama rugi tekanan, tekanan balik yang diizinkan, viskositas, serta keadaan elemen menjelang penggantian. Esposito, A. (2009). Fluid Power with Applications (7th ed.). Pearson. ISBN 978-0-13-513690-4.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Debit puncak Qₚ adalah laju aliran maksimum yang harus dilayani filter pada kondisi operasi yang ditetapkan, dalam m³/s atau L/min. Kapasitas nominal filter adalah debit rujukan produsen pada kondisi uji tertentu; luas penampang pipa A dinyatakan dalam m² dan kecepatan aliran v dalam m/s.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ubah debit dari L/min ke m³/s dengan Q(m³/s) = Q(L/min)/60.000. Hitung kecepatan pipa menggunakan v = Q/A dan, bila perlu, Re = ρvD/μ. Tetapkan Qₚ dari aliran maksimum yang benar-benar dapat mencapai filter, lalu cocokkan dengan kurva kapasitas dan rugi tekanan produsen pada viskositas serta tingkat kontaminasi yang relevan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Debit puncak jalur balik 90 L/min setara dengan 90/60.000 = 0,0015 m³/s. Untuk pipa berdiameter dalam 50 mm, A = π(0,050 m)²/4 = 0,001963 m², sehingga v = 0,0015/0,001963 = 0,764 m/s. Latihan: Debit puncak 72 L/min melewati pipa berdiameter dalam 40 mm; hitung Q dalam m³/s dan v dalam m/s.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan contoh mengasumsikan aliran tunak pada debit puncak yang sudah diketahui dan tidak menentukan kapasitas filter tanpa kurva produsen. Analisis transien terperinci serta desain katup dan aktuator yang membentuk aliran balik dibahas pada buku terkait dalam rumpun hidrolik.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menerapkan perhitungan debit dan kecepatan dari subbab A serta prinsip kapasitas komponen dari subbab B. Subbab berikutnya membahas filtrasi lepas jalur sebagai cara menjaga kebersihan fluida secara kontinu.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menggunakan debit nominal pompa sebagai satu-satunya dasar ukuran filter balik, padahal aliran gabungan atau puncak dapat lebih besar. Tentukan jalur aliran dan kondisi puncak terlebih dahulu, lalu cocokkan hasil dengan data kapasitas produsen.</p>
  </details>
  <details>
  <summary><h3>D. Filtrasi lepas jalur (offline atau kidney-loop) untuk pemeliharaan kebersihan kontinu</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas unit filtrasi offline atau kidney-loop yang mengalirkan sebagian fluida reservoir melalui filter secara terpisah dari aliran utama. Pokok bahasan mencakup laju pemrosesan, waktu sirkulasi teoretis, dan keterbatasan perkiraan kebersihan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung waktu satu kali sirkulasi teoretis dari volume reservoir dan debit unit offline. Pembaca dapat menjelaskan mengapa waktu tersebut tidak sama dengan waktu pasti untuk mencapai tingkat kebersihan sasaran.</p>
  <h4>Poin bahasan</h4>
  <p>Unit offline mengambil fluida dari reservoir, melewatkannya melalui elemen filter, lalu mengembalikannya ke reservoir secara mandiri dari jalur utama. Konfigurasi ini membantu mengendalikan kontaminasi secara berkelanjutan dan memungkinkan filtrasi saat sistem utama tidak bekerja, bergantung pada susunan instalasi. Waktu satu kali sirkulasi teoretis dihitung dari volume reservoir dibagi debit unit, tetapi pencampuran, masuknya kontaminan baru, dan efisiensi penangkapan memengaruhi hasil nyata. Parr, A. (2011). Hydraulics and Pneumatics: A Technician's and Engineer's Guide (3rd ed.). Butterworth-Heinemann. ISBN 978-0-08-096674-8.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Filtrasi lepas jalur adalah proses penyaringan pada rangkaian tambahan yang bekerja terpisah dari aliran utama sistem. Volume fluida V dinyatakan dalam L atau m³, debit unit offline Qₒ dalam L/min atau m³/s, dan waktu sirkulasi teoretis t dalam min atau s.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Samakan satuan volume dan debit, lalu hitung t = V/Qₒ. Untuk V dalam L dan Qₒ dalam L/min, t diperoleh dalam menit. Gunakan hasil sebagai waktu satu kali sirkulasi teoretis, bukan jaminan pencapaian kelas kebersihan; validasi kondisi fluida melalui pemantauan atau analisis sampel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Reservoir berisi 120 L dan unit offline mengalirkan 15 L/min. Waktu sirkulasi teoretisnya t = 120/15 = 8 min. Hasil ini menunjukkan waktu untuk memproses volume yang setara dengan volume reservoir satu kali, bukan waktu pasti untuk membersihkan seluruh fluida. Latihan: Reservoir 180 L diproses unit berdebit 12 L/min; hitung waktu satu kali sirkulasi teoretis.</p>
  <h4>Batas Cakupan</h4>
  <p>Model waktu sirkulasi mengasumsikan debit konstan dan tidak menghitung pola pencampuran maupun laju kontaminasi baru. Penentuan kebersihan aktual memerlukan pemantauan yang sesuai, sedangkan rancangan detail unit dan prosedur analisis sampel mengikuti panduan produsen atau bagian pemeliharaan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menggabungkan konsep kapasitas filter dan kebersihan fluida dari subbab B dan C. Subbab berikutnya merangkum pemilihan peringkat mikron serta konfigurasi bypass di setiap lokasi filtrasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan konsep ialah menganggap satu kali sirkulasi teoretis menjamin semua fluida telah melewati filter secara efektif. Hindari dengan menyatakan asumsi model secara eksplisit dan memverifikasi kebersihan melalui pemantauan.</p>
  </details>
  <details>
  <summary><h3>E. Pemilihan peringkat mikron dan konfigurasi katup bypass pada masing-masing lokasi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membandingkan pemilihan peringkat mikron pada filter hisap, tekanan, balik, dan offline serta fungsi katup bypass. Keputusan pemilihan dikaitkan dengan sasaran kebersihan, kapasitas alir, rugi tekanan, dan perlindungan komponen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menyusun kriteria pemilihan peringkat mikron berdasarkan lokasi filter dan kebutuhan sistem. Pembaca dapat menjelaskan kondisi pembukaan bypass dan mengidentifikasi risiko yang timbul jika fluida melewati elemen tanpa penyaringan.</p>
  <h4>Poin bahasan</h4>
  <p>Peringkat mikron dipilih dengan mempertimbangkan sasaran kebersihan dan toleransi komponen, sedangkan nilai beta menjelaskan kinerja penahanan pada ukuran partikel tertentu. Saringan hisap umumnya mengutamakan hambatan rendah, sementara filter tekanan dan balik harus memenuhi kebutuhan kebersihan serta debit pada tekanan dan viskositas kerja. Katup bypass dapat menjaga aliran ketika beda tekanan elemen mencapai ambang yang ditetapkan, tetapi pembukaannya memungkinkan fluida melewati elemen tanpa tersaring. Esposito, A. (2009). Fluid Power with Applications (7th ed.). Pearson. ISBN 978-0-13-513690-4.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Peringkat mikron adalah ukuran partikel acuan yang berkaitan dengan kemampuan elemen filter menangkap kontaminan, dan harus dibaca bersama keterangan nominal atau absolut serta data uji produsen. Beda tekanan Δp adalah tekanan hulu dikurangi tekanan hilir, dalam Pa atau bar; ambang bypass Δpᵦ adalah beda tekanan saat katup bypass mulai membuka.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan Δp pada elemen bersih dan kondisi mendekati penggantian dengan Δpᵦ serta batas tekanan komponen. Pilih peringkat mikron dan rasio beta sesuai sasaran kebersihan, lalu verifikasi kapasitas alir dan rugi tekanan pada viskositas operasi. Tetapkan konfigurasi bypass berdasarkan kebutuhan kontinuitas aliran dan konsekuensi kontaminasi; gunakan indikator untuk memberi peringatan sebelum elemen mencapai kondisi yang memicu bypass.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Filter tekanan memiliki Δp bersih 0,20 bar dan ambang bypass Δpᵦ = 2,0 bar. Perbandingannya 0,20 bar/2,0 bar = 0,10, sehingga beda tekanan bersih adalah 10% dari ambang bypass; angka ini tidak membuktikan bahwa filter aman pada kondisi kotor tanpa data kurva produsen. Latihan: Filter balik memiliki Δp bersih 0,30 bar dan ambang bypass 1,5 bar; hitung persentase beda tekanan bersih terhadap ambang.</p>
  <h4>Batas Cakupan</h4>
  <p>Nilai peringkat mikron, ambang bypass, serta batas beda tekanan harus mengikuti data elemen dan rumah filter yang dipilih, bukan angka umum untuk semua sistem. Penetapan sasaran kebersihan komponen peka dan rancangan kendali sistem secara menyeluruh diserahkan kepada spesifikasi sistem dan buku komponen terkait.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum perbedaan lokasi dan fungsi filter dari subbab A sampai D serta mengaitkannya dengan pemantauan kondisi elemen. Pemahaman ini menjadi dasar bagi bab pemeliharaan dan pemeriksaan berkala unit tenaga hidrolik.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menganggap peringkat mikron nominal setara dengan kinerja absolut atau mengabaikan kemungkinan bypass terbuka. Periksa definisi peringkat dan data beta, serta perlakukan indikator bypass sebagai tanda perlunya pemeriksaan atau penggantian elemen.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Indikator Penyumbatan (Clogging Indicator) dan Strategi Penggantian Elemen</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pembacaan indikator penyumbatan, pengaturan ambang peringatan, pengaruh kondisi start-up dingin, dan penggantian elemen filter secara higienis. Cakupan dibatasi pada pemantauan dan pemeliharaan elemen filter dalam unit tenaga hidrolik; pembahasan tidak mencakup perancangan internal pompa, katup proporsional atau servo, maupun aktuator, yang dibahas dalam buku lain pada rumpun Hidrolik, Pneumatik, dan Daya Fluida.</p>
  <details>
  <summary><h3>A. Prinsip kerja indikator clogging visual berbasis tekanan diferensial</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan cara indikator visual mendeteksi kenaikan tekanan diferensial pada elemen filter. Pembahasan mencakup interpretasi tanda indikator dengan mempertimbangkan kondisi operasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung tekanan diferensial dari tekanan sisi masuk dan keluar filter. Pembaca dapat mengidentifikasi keadaan yang memerlukan pemeriksaan berdasarkan indikator visual dan batas operasi yang ditetapkan pabrikan.</p>
  <h4>Poin bahasan</h4>
  <p>Tekanan diferensial filter adalah selisih tekanan sisi masuk dan sisi keluar elemen; kenaikannya pada kondisi aliran dan viskositas yang sebanding dapat menunjukkan peningkatan hambatan akibat kontaminan. Indikator mekanis umumnya menggunakan piston atau diafragma yang bergerak ketika tekanan diferensial mencapai ambang setel, lalu menampilkan tanda visual. Pembacaan harus dibandingkan dengan batas pabrikan dan kondisi aliran, karena tekanan diferensial juga berubah bersama viskositas serta debit (Esposito, A. (2009). Fluid Power with Applications (7th ed.). Pearson. ISBN 978-0-13-513690-4.).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tekanan diferensial, Δp, adalah selisih tekanan hulu dan hilir elemen filter, dengan Δp = p₁ − p₂. p₁ dan p₂ adalah tekanan ukur pada sisi masuk dan keluar filter, dalam pascal (Pa) atau megapascal (MPa); Δp bernilai nonnegatif untuk aliran dari hulu ke hilir dalam kondisi normal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Δp = p₁ − p₂. Langkah pemeriksaan: catat p₁ dan p₂ pada debit serta temperatur oli yang stabil, hitung Δp, lalu bandingkan dengan ambang indikator dan batas pabrikan; jangan menyimpulkan elemen tersumbat hanya dari satu pembacaan saat kondisi operasi berubah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tekanan masuk 1,20 MPa dan tekanan keluar 1,02 MPa. Δp = 1,20 − 1,02 = 0,18 MPa. Jika indikator disetel pada 0,20 MPa, indikator belum mencapai ambang pada kondisi pengukuran tersebut. Latihan: tekanan masuk 0,86 MPa dan tekanan keluar 0,61 MPa; hitung Δp dalam MPa.</p>
  <h4>Batas Cakupan</h4>
  <p>Contoh menganggap kedua tekanan diukur serentak dengan alat yang sesuai dan aliran berlangsung normal. Pemilihan jenis filter dan desain internal indikator berada di luar pembahasan rinci subbab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Pemahaman tentang Δp menjadi prasyarat untuk membaca indikator elektrik pada Subbab B. Prinsip yang sama digunakan untuk menetapkan ambang peringatan terhadap katup bypass pada Subbab C.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menafsirkan tekanan sisi masuk sebagai tekanan diferensial; gunakan selisih tekanan hulu dan hilir. Hindari membandingkan pembacaan pada debit atau temperatur yang sangat berbeda tanpa mencatat kondisi tersebut.</p>
  </details>
  <details>
  <summary><h3>B. Indikator clogging elektrik dan integrasinya dengan sistem pemantauan PLC</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas sakelar atau sensor tekanan diferensial elektrik dan pengiriman statusnya ke PLC. Fokusnya adalah logika pemantauan, alarm, serta pemeriksaan sinyal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menyusun logika PLC sederhana untuk membaca sinyal indikator dan membedakan status normal dari alarm. Pembaca dapat menyebutkan pemeriksaan dasar rangkaian, catu daya, dan kondisi pengukuran sebelum menyimpulkan filter tersumbat.</p>
  <h4>Poin bahasan</h4>
  <p>Indikator elektrik mengubah pencapaian ambang tekanan diferensial menjadi sinyal sakelar atau sinyal terukur untuk sistem pemantauan. Dalam PLC, sinyal dapat digunakan untuk alarm, pencatatan kejadian, atau permintaan pemeriksaan, dengan penundaan dan histeresis yang sesuai agar perubahan sesaat tidak memicu alarm berulang. Verifikasi perlu mencakup jenis kontak, tegangan, kondisi kabel, alamat masukan PLC, dan kesesuaian rentang sensor dengan aplikasi (Parr, A. (2011). Hydraulics and Pneumatics: A Technician's and Engineer's Guide (3rd ed.). Butterworth-Heinemann. ISBN 978-0-08-096674-8.).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sinyal indikator adalah keluaran listrik yang merepresentasikan keadaan ambang tekanan diferensial. Untuk sakelar, x = 0 dapat menyatakan kontak normal dan x = 1 keadaan alarm menurut konfigurasi rangkaian; x merupakan nilai logika tanpa satuan. Konfigurasi kontak normal-terbuka atau normal-tertutup harus ditetapkan dari lembar data.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk logika sakelar: Alarm = 1 apabila x = 1 selama waktu t ≥ tₛ; selain itu Alarm = 0. Prosedur: identifikasi diagram kabel, verifikasi catu daya dan kontinuitas sesuai prosedur keselamatan, periksa status masukan PLC, uji respons indikator secara terkendali, lalu dokumentasikan ambang, waktu tunda, dan keadaan kontak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sakelar memberi status alarm setelah sinyal aktif terus-menerus selama 2,0 s. Sinyal aktif selama 1,2 s lalu kembali normal, sehingga alarm tertunda tidak terbentuk; jika sinyal aktif selama 2,4 s, alarm terbentuk setelah 2,0 s. Latihan: PLC disetel dengan waktu tunda 1,5 s; sinyal aktif selama 1,8 s. Tentukan apakah alarm tertunda terbentuk dan berapa lama sinyal telah melewati waktu tunda.</p>
  <h4>Batas Cakupan</h4>
  <p>Contoh menggunakan sinyal sakelar ideal dan tidak mencakup pemrograman PLC untuk merek tertentu. Rancangan sistem keselamatan mesin dan pemilihan perangkat listrik harus mengikuti standar serta dokumentasi pabrikan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab A menyediakan dasar pengukuran tekanan diferensial yang menjadi masukan indikator elektrik. Nilai ambang dan respons alarm dibahas lebih lanjut pada Subbab C.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menganggap logika 1 selalu berarti filter tersumbat, padahal keadaan logika bergantung pada jenis kontak dan konfigurasi masukan. Pastikan polaritas, keadaan normal, serta fungsi alarm diuji sebelum sistem dioperasikan.</p>
  </details>
  <details>
  <summary><h3>C. Kalibrasi ambang batas peringatan terhadap tekanan bukaan katup bypass</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas penetapan ambang peringatan agar operator memperoleh waktu untuk bertindak sebelum katup bypass membuka. Pengaturan harus merujuk pada data elemen dan katup yang digunakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung ambang peringatan sebagai fraksi dari tekanan bukaan bypass yang diizinkan oleh pabrikan. Pembaca dapat menjelaskan perlunya margin antara alarm dan pembukaan bypass.</p>
  <h4>Poin bahasan</h4>
  <p>Ambang peringatan perlu ditetapkan di bawah tekanan diferensial pembukaan bypass agar pemeriksaan atau penggantian elemen dapat dilakukan sebelum aliran melewati jalur bypass. Nilai setel harus mempertimbangkan toleransi indikator, kondisi aliran, viskositas, serta spesifikasi elemen dan rumah filter. Persentase margin bukan nilai universal; gunakan rekomendasi pabrikan dan validasi pada kondisi operasi yang relevan (Esposito, A. (2009). Fluid Power with Applications (7th ed.). Pearson. ISBN 978-0-13-513690-4.).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>pᵦ adalah tekanan diferensial nominal pembukaan katup bypass, dalam Pa atau MPa; pₐ adalah ambang peringatan, dalam satuan yang sama; k adalah fraksi setelan tanpa satuan, dengan 0 &lt; k &lt; 1. Hubungan pₐ = k × pᵦ berlaku sebagai metode penetapan awal, bukan pengganti data pabrikan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>pₐ = k × pᵦ. Prosedur: peroleh tekanan pembukaan bypass dari lembar data, tetapkan k berdasarkan rekomendasi pabrikan dan margin yang dibutuhkan, hitung pₐ, setel indikator, kemudian verifikasi urutan alarm lebih dahulu daripada pembukaan bypass dalam pengujian terkendali.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tekanan pembukaan bypass nominal 0,25 MPa dan fraksi peringatan yang direkomendasikan 0,80. pₐ = 0,80 × 0,25 = 0,20 MPa. Selisih nominal menuju pembukaan bypass adalah 0,25 − 0,20 = 0,05 MPa. Latihan: tekanan pembukaan bypass 0,32 MPa dan fraksi peringatan 0,75; hitung ambang peringatan dan selisih nominalnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan menganggap nilai pembukaan bypass nominal dan fraksi setelan berasal dari sumber yang sesuai. Penentuan nilai k, toleransi komponen, serta metode uji wajib mengikuti dokumen pabrikan dan prosedur fasilitas.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab A menjelaskan besaran tekanan diferensial yang dipantau, sedangkan Subbab B menjelaskan penyampaian alarm. Subbab D membahas bagaimana viskositas saat start-up dapat memengaruhi pembacaan terhadap ambang ini.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menyetel alarm sama dengan atau di atas tekanan pembukaan bypass sehingga peringatan terlambat. Hitung margin dengan satuan yang sama dan gunakan tekanan diferensial, bukan tekanan sistem absolut atau ukur.</p>
  </details>
  <details>
  <summary><h3>D. Dampak viskositas tinggi saat start-up dingin (cold start) terhadap sinyal palsu</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan kenaikan tekanan diferensial sementara akibat viskositas oli yang tinggi ketika sistem mulai beroperasi pada temperatur rendah. Fokusnya adalah membedakan kondisi transien dari penyumbatan yang menetap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menjelaskan hubungan kualitatif antara viskositas dan tekanan diferensial filter pada kondisi aliran tertentu. Pembaca dapat menyusun pemeriksaan untuk mengonfirmasi alarm setelah oli mencapai kondisi operasi yang sesuai.</p>
  <h4>Poin bahasan</h4>
  <p>Pada start-up dingin, viskositas oli yang meningkat dapat menaikkan hambatan aliran dan tekanan diferensial filter, sehingga indikator sementara menunjukkan alarm meskipun elemen belum mencapai kondisi penyumbatan permanen. Besarnya perubahan bergantung pada oli, temperatur, debit, geometri elemen, dan karakteristik sistem; pendekatan perbandingan sederhana hanya layak sebagai ilustrasi pada kondisi aliran laminar yang sebanding. Ikuti batas temperatur dan prosedur start-up pabrikan sebelum menilai kondisi elemen (Parr, A. (2011). Hydraulics and Pneumatics: A Technician's and Engineer's Guide (3rd ed.). Butterworth-Heinemann. ISBN 978-0-08-096674-8.).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>μ adalah viskositas dinamik oli dalam Pa·s; Δp adalah tekanan diferensial filter dalam Pa; T adalah temperatur dalam °C. Rasio μ₂/μ₁ tanpa satuan dapat digunakan sebagai pendekatan rasio Δp₂/Δp₁ hanya apabila aliran laminar dan geometri serta debit dianggap tetap.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pendekatan ilustratif pada aliran laminar: Δp₂ ≈ Δp₁ × (μ₂/μ₁). Prosedur: catat temperatur dan Δp saat alarm, ikuti prosedur pemanasan atau pengoperasian awal yang ditetapkan, ukur ulang pada kondisi stabil, lalu putuskan tindakan berdasarkan pembacaan stabil dan batas pabrikan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada kondisi hangat, Δp₁ = 0,08 MPa dan μ₁ = 0,04 Pa·s. Saat dingin, μ₂ = 0,16 Pa·s, sehingga rasionya 0,16 ÷ 0,04 = 4 dan pendekatan Δp₂ ≈ 0,08 × 4 = 0,32 MPa. Ini merupakan perkiraan ilustratif, bukan nilai uji; respons aktual harus diukur. Latihan: Δp₁ = 0,06 MPa, μ₁ = 0,05 Pa·s, dan μ₂ = 0,15 Pa·s; hitung perkiraan Δp₂ dengan pendekatan yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pendekatan rasio viskositas tidak berlaku umum untuk aliran turbulen atau kondisi debit dan temperatur yang berubah. Penetapan temperatur operasi, jenis oli, serta prosedur pemanasan diserahkan kepada spesifikasi unit dan pabrikan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menggunakan konsep tekanan diferensial dari Subbab A dan ambang alarm dari Subbab C. Setelah alarm diperiksa dan penyumbatan terkonfirmasi, Subbab E menjelaskan penggantian elemen secara aman.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah langsung mengganti elemen hanya karena alarm sesaat ketika oli dingin. Catat temperatur, tunggu kondisi stabil sesuai prosedur, dan bandingkan hasil pengukuran ulang sebelum menetapkan penyebab.</p>
  </details>
  <details>
  <summary><h3>E. Prosedur penggantian elemen filter aman tanpa memasukkan kontaminan baru</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menyajikan urutan kerja penggantian elemen yang membatasi masuknya debu, serat, air, dan kotoran lain ke sistem. Aspek keselamatan mencakup isolasi energi dan pelepasan tekanan sesuai prosedur fasilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menguraikan urutan persiapan, pembongkaran, penggantian, dan pemeriksaan setelah servis. Pembaca dapat mengidentifikasi sedikitnya tiga tindakan pengendalian kontaminasi selama pekerjaan.</p>
  <h4>Poin bahasan</h4>
  <p>Sebelum membuka rumah filter, isolasi sumber energi, lepaskan tekanan sesuai prosedur, dan pastikan oli serta komponen berada pada kondisi kerja yang aman. Bersihkan bagian luar rumah, siapkan elemen dengan nomor komponen yang benar, gunakan alat dan bahan pembersih yang tidak melepaskan serat, serta tutup port dan elemen dari paparan lingkungan. Setelah pemasangan, periksa segel dan kebocoran, operasikan sistem menurut prosedur, lalu verifikasi indikator serta catat jam kerja dan identitas elemen pengganti (Esposito, A. (2009). Fluid Power with Applications (7th ed.). Pearson. ISBN 978-0-13-513690-4.).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kontaminasi baru adalah partikel, air, serat, atau bahan lain yang masuk ke oli atau komponen selama pekerjaan servis. Elemen pengganti adalah elemen filter yang spesifikasi, ukuran, dan kompatibilitasnya sesuai dengan rumah filter serta dokumentasi unit.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan kerja: 1) identifikasi filter dan siapkan elemen serta alat bersih; 2) isolasi energi dan lepaskan tekanan sesuai prosedur; 3) bersihkan bagian luar dan buka rumah dengan kendali tumpahan; 4) keluarkan elemen lama dan periksa rumah serta segel; 5) pasang elemen dan segel baru sesuai instruksi; 6) tutup rumah, pulihkan sistem secara terkendali, periksa kebocoran dan indikator, lalu dokumentasikan pekerjaan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sebuah unit memiliki 2 filter balik yang masing-masing menggunakan 1 elemen. Elemen yang harus disiapkan adalah 2 buah dengan nomor komponen yang sesuai; operator membersihkan kedua rumah sebelum dibuka, menjaga port tetap tertutup, lalu memeriksa kebocoran setelah sistem dioperasikan sesuai prosedur. Latihan: unit memiliki 3 rumah filter balik dan setiap rumah menggunakan 1 elemen; tentukan jumlah elemen yang harus disiapkan dan sebutkan dua pemeriksaan setelah pemasangan.</p>
  <h4>Batas Cakupan</h4>
  <p>Urutan ini merupakan kerangka umum dan tidak menggantikan instruksi servis, penguncian energi, atau persyaratan keselamatan khusus unit. Pengisian, pembuangan oli, dan penanganan limbah harus mengikuti prosedur fasilitas serta ketentuan yang berlaku.</p>
  <h4>Keterkaitan</h4>
  <p>Penggantian dilakukan setelah kondisi indikator dinilai berdasarkan Subbab A sampai D dan kebutuhan servis dikonfirmasi. Pemeriksaan pascaservis menghubungkan pemeliharaan elemen dengan pemantauan indikator selama operasi berikutnya.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah membuka rumah filter tanpa membersihkan permukaannya atau membiarkan port terbuka, sehingga kontaminan masuk saat servis. Gunakan alat bersih, tutup bukaan segera, dan cocokkan elemen serta segel dengan spesifikasi unit.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Neraca Panas dan Peningkatan Temperatur pada Sistem Hidrolik</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas asal panas, neraca energi, laju kenaikan temperatur, pelepasan panas alami, dan akibat termal pada fluida serta elastomer seal. Pembahasan membantu pembaca menilai kebutuhan pengendalian temperatur pada unit tenaga hidrolik tanpa menguraikan rancangan internal pompa, katup proporsional atau servo, maupun aktuator. Pemilihan batas operasi tetap harus mengacu pada spesifikasi komponen dan fluida.</p>
  <details>
  <summary><h3>A. Sumber pembangkitan panas internal akibat rugi tekanan dan kebocoran dalam</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mengidentifikasi perubahan daya hidrolik menjadi panas akibat penurunan tekanan dan aliran bocor di dalam komponen. Perhatian diberikan pada titik operasi sistem, bukan pada rancangan internal pompa atau katup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung daya yang terdisipasi akibat rugi tekanan dari data tekanan dan debit. Pembaca juga dapat membedakan rugi tekanan pada aliran utama dari panas akibat kebocoran dalam.</p>
  <h4>Poin bahasan</h4>
  <p>Daya yang hilang ketika fluida melewati hambatan atau mengalami penurunan tekanan berubah terutama menjadi panas, dengan hubungan Pₕ = ΔpQ. Kebocoran dalam menambah aliran yang tidak menghasilkan kerja berguna dan meningkatkan disipasi energi, meskipun besar panasnya bergantung pada beda tekanan dan debit bocor. Untuk aliran dalam pipa, rugi tekanan dapat diperkirakan menggunakan Darcy-Weisbach setelah menentukan faktor gesekan dan bilangan Reynolds. (Esposito, A. (2009). Fluid Power with Applications (7th ed.). Pearson. ISBN 978-0-13-513690-4.)</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pₕ adalah laju pembangkitan panas dalam watt (W), Δp adalah beda tekanan dalam pascal (Pa), dan Q adalah debit dalam meter kubik per sekon (m³/s). Untuk aliran pipa, Δp = f(L/D)(ρv²/2), dengan f faktor gesekan Darcy tanpa satuan, L panjang pipa (m), D diameter dalam (m), ρ massa jenis (kg/m³), dan v kecepatan rata-rata (m/s). Re = ρvD/μ adalah bilangan Reynolds tanpa satuan; μ adalah viskositas dinamis (Pa·s).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: ubah debit ke m³/s dan tekanan ke Pa; hitung daya panas Pₕ = ΔpQ; untuk pipa, hitung luas A = πD²/4, kecepatan v = Q/A, lalu Re = ρvD/μ dan Δp = f(L/D)(ρv²/2). Jika aliran turbulen, tentukan f dari korelasi yang sesuai dengan Re dan kekasaran relatif; jangan menyamakan rugi tekanan pipa dengan seluruh rugi sistem.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Δp = 2,0 MPa = 2.000.000 Pa dan Q = 30 L/min = 0,0005 m³/s. Maka Pₕ = ΔpQ = 2.000.000 × 0,0005 = 1.000 W, sehingga sekitar 1,0 kW terdisipasi sebagai panas pada kondisi tersebut. Latihan: hitung daya panas untuk Δp = 1,5 MPa dan Q = 24 L/min; gunakan 1 L = 0,001 m³ dan 1 min = 60 s.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan memperlakukan beda tekanan dan debit sebagai nilai tunak serta tidak merinci sumber rugi pada geometri internal pompa atau katup. Analisis desain internal komponen diserahkan kepada buku terkait dalam rumpun Hidrolik, Pneumatik, dan Daya Fluida.</p>
  <h4>Keterkaitan</h4>
  <p>Pemahaman tentang debit, tekanan, dan konversi satuan menjadi prasyarat untuk menilai panas dari rugi energi. Daya panas yang diperoleh menjadi masukan neraca efisiensi pada Subbab B.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah memasukkan debit dalam L/min langsung ke Pₕ = ΔpQ, sehingga hasil daya meleset dengan faktor konversi. Ubah debit ke m³/s dan pastikan beda tekanan dinyatakan dalam Pa.</p>
  </details>
  <details>
  <summary><h3>B. Hubungan daya panas terbuang terhadap efisiensi volumetrik dan mekanis</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menghubungkan daya masuk, daya keluaran berguna, dan daya yang berubah menjadi panas. Efisiensi volumetrik dan mekanis dibahas sebagai ukuran ringkas rugi aliran dan rugi mekanis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung efisiensi gabungan dari efisiensi volumetrik dan mekanis. Pembaca dapat menentukan daya rugi sebagai selisih daya masuk dengan daya keluaran berguna pada batas sistem yang dinyatakan.</p>
  <h4>Poin bahasan</h4>
  <p>Efisiensi volumetrik menggambarkan perbandingan debit aktual terhadap debit teoritis, sedangkan efisiensi mekanis berkaitan dengan perbandingan torsi atau daya keluaran terhadap masukan mekanis. Jika kedua efisiensi mewakili tahap konversi yang berurutan, efisiensi gabungannya merupakan hasil kali keduanya. Daya rugi total pada batas analisis dapat dihitung sebagai daya masuk dikurangi daya berguna keluar, dan pada keadaan tunak umumnya menjadi beban panas yang harus dibuang. (Parr, A. (2011). Hydraulics and Pneumatics: A Technician's and Engineer's Guide (3rd ed.). Butterworth-Heinemann. ISBN 978-0-08-096674-8.)</p>
  <h4>Definisi &amp; notasi</h4>
  <p>ηᵥ adalah efisiensi volumetrik, ηₘ adalah efisiensi mekanis, dan ηₜ adalah efisiensi total; semuanya merupakan rasio tanpa satuan atau dinyatakan sebagai persen. Pᵢₙ adalah daya masuk (W), Pᵤ adalah daya berguna keluar (W), dan Pᵣ adalah daya rugi (W). Hubungan ηₜ = ηᵥηₘ hanya berlaku bila definisi dan batas tahap efisiensi sesuai dengan susunan konversi yang dianalisis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung ηₜ = ηᵥηₘ, lalu Pᵤ = ηₜPᵢₙ dan Pᵣ = Pᵢₙ − Pᵤ. Nyatakan efisiensi sebagai bilangan desimal sebelum perkalian; verifikasi bahwa daya masuk dan daya keluar merujuk pada batas sistem serta satuan yang sama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: suatu sistem memiliki Pᵢₙ = 10 kW, ηᵥ = 0,90, dan ηₘ = 0,85. Efisiensi total ηₜ = 0,90 × 0,85 = 0,765; daya berguna Pᵤ = 0,765 × 10 = 7,65 kW; daya rugi Pᵣ = 10 − 7,65 = 2,35 kW. Latihan: untuk Pᵢₙ = 8,0 kW, ηᵥ = 0,92, dan ηₘ = 0,88, hitung ηₜ, Pᵤ, dan Pᵣ.</p>
  <h4>Batas Cakupan</h4>
  <p>Efisiensi yang digunakan harus mengikuti definisi pabrikan dan kondisi pengukuran, karena rugi pada komponen berbeda tidak selalu terwakili oleh satu angka efisiensi. Subbab ini tidak merancang pompa, katup proporsional atau servo, maupun aktuator.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab A menjelaskan asal daya rugi yang menjadi panas, sedangkan subbab ini menyatukannya dalam neraca daya. Nilai daya rugi digunakan untuk memperkirakan kenaikan temperatur pada Subbab C.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menjumlahkan efisiensi volumetrik dan mekanis, padahal untuk tahap berurutan efisiensi gabungan diperoleh dengan perkalian. Hindari pula menghitung daya rugi dari satu komponen lalu menganggapnya sebagai rugi seluruh sistem tanpa menetapkan batas analisis.</p>
  </details>
  <details>
  <summary><h3>C. Perhitungan laju kenaikan temperatur fluida tanpa pendinginan aktif</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memperkirakan laju kenaikan temperatur fluida ketika daya panas bersih masuk ke fluida dan tidak ada pendinginan aktif. Pengaruh massa fluida serta kapasitas panas spesifik diperhitungkan dalam neraca energi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung perubahan temperatur dari daya panas, waktu, massa, dan kapasitas panas spesifik. Pembaca dapat menyatakan laju kenaikan temperatur dalam K/s atau °C/min dengan konversi satuan yang benar.</p>
  <h4>Poin bahasan</h4>
  <p>Energi panas yang tersimpan pada fluida mengikuti Qₕ = mcΔT, dengan Qₕ sebagai energi panas, bukan debit volumetrik Q. Dalam pendekatan tanpa pendinginan aktif, laju perubahan temperatur ditentukan oleh daya panas bersih dibagi hasil kali massa fluida dan kapasitas panas spesifik. Asumsi temperatur seragam merupakan pendekatan neraca energi; stratifikasi, massa tangki, dan panas yang terserap komponen dapat mengubah hasil aktual. (Esposito, A. (2009). Fluid Power with Applications (7th ed.). Pearson. ISBN 978-0-13-513690-4.)</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Qₕ adalah energi panas (J), m massa fluida (kg), c kapasitas panas spesifik (J/(kg·K)), ΔT perubahan temperatur (K atau °C untuk selisih), dan Pₕ daya panas bersih (W). Debit volumetrik ditulis Q (m³/s) dan harus dibedakan dari Qₕ. Pada pendekatan ini fluida dianggap tercampur merata dan sifat termofisikanya konstan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan m = ρV, lalu ΔT = Qₕ/(mc) atau ΔT = Pₕt/(mc). Untuk laju temperatur gunakan dT/dt = Pₕ/(mc); ubah detik ke menit bila diperlukan. Jika terdapat pembuangan panas pasif, gunakan daya bersih Pₙₑₜ = Pₕ − Pₒᵤₜ, bukan daya pembangkitan bruto.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: volume oli 50 L = 0,050 m³, massa jenis 850 kg/m³, sehingga m = 42,5 kg. Dengan c = 2.000 J/(kg·K) dan daya panas bersih 1.000 W, laju kenaikan temperatur = 1.000/(42,5 × 2.000) = 0,01176 K/s = 0,706 K/min; dalam 10 menit kenaikannya sekitar 7,06 K. Latihan: hitung kenaikan temperatur selama 8 menit untuk 40 L oli bermassa jenis 860 kg/m³, c = 2.000 J/(kg·K), dan daya panas bersih 750 W.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan mengabaikan perubahan sifat oli terhadap temperatur dan kapasitas panas tangki atau komponen, kecuali bila dimasukkan secara terpisah. Analisis transien rinci dengan distribusi temperatur memerlukan model termal di luar pendekatan subbab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab B menyediakan estimasi daya rugi yang dipakai sebagai sumber panas dalam perhitungan ini. Pembuangan panas alami yang diabaikan pada pendekatan awal dibahas pada Subbab D.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah memakai volume dalam liter sebagai massa atau mencampur energi dalam joule dengan daya dalam watt tanpa memasukkan waktu. Hitung massa dari massa jenis dan volume dalam m³, lalu pastikan semua besaran konsisten.</p>
  </details>
  <details>
  <summary><h3>D. Konstanta pembuangan panas alami melalui dinding tangki dan perpipaan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas pelepasan panas pasif melalui permukaan tangki dan perpipaan ke lingkungan. Model koefisien perpindahan panas keseluruhan digunakan untuk memperkirakan kemampuan pembuangan dan respons temperatur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat memperkirakan laju pembuangan panas alami berdasarkan luas permukaan dan beda temperatur. Pembaca dapat menghitung konstanta waktu termal sederhana dan menjelaskan pengaruhnya terhadap perubahan temperatur.</p>
  <h4>Poin bahasan</h4>
  <p>Pembuangan panas alami dapat diperkirakan dengan Pₒᵤₜ = UAΔT, dengan U sebagai koefisien perpindahan panas keseluruhan dan A sebagai luas permukaan efektif. Untuk model benda tercampur, konstanta waktu termal τ = Cₜ/(UA), dengan Cₜ kapasitas panas total fluida dan bagian sistem yang dimodelkan. Nilai U bergantung pada konveksi, konduksi, orientasi, aliran udara, dan kondisi pemasangan, sehingga estimasi harus dikonfirmasi melalui data atau pengukuran. (Parr, A. (2011). Hydraulics and Pneumatics: A Technician's and Engineer's Guide (3rd ed.). Butterworth-Heinemann. ISBN 978-0-08-096674-8.)</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pₒᵤₜ adalah laju panas keluar (W), U koefisien perpindahan panas keseluruhan (W/(m²·K)), A luas permukaan efektif (m²), dan ΔT beda temperatur permukaan terhadap lingkungan (K). Cₜ adalah kapasitas panas termal total (J/K), sedangkan τ adalah konstanta waktu termal (s). Model menganggap U dan temperatur lingkungan konstan serta temperatur sistem seragam.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung Pₒᵤₜ = UA(Tₛ − Tₐ), dengan Tₛ temperatur sistem dan Tₐ temperatur ambien. Hitung Cₜ = mc bila hanya fluida diperhitungkan, lalu τ = Cₜ/(UA); untuk pemanasan konstan dengan pembuangan pasif, neraca sesaat adalah Cₜ(dT/dt) = Pₕ − UA(T − Tₐ).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tangki memiliki A = 4,0 m², U = 12 W/(m²·K), dan permukaan rata-rata 20 K di atas ambien. Pₒᵤₜ = 12 × 4,0 × 20 = 960 W. Jika kapasitas panas termal sistem 170.000 J/K, τ = 170.000/(12 × 4,0) = 3.541,7 s atau sekitar 59,0 menit. Latihan: untuk U = 10 W/(m²·K), A = 3,5 m², dan ΔT = 18 K, hitung Pₒᵤₜ.</p>
  <h4>Batas Cakupan</h4>
  <p>Model ini merupakan pendekatan kapasitas terkumpul dan tidak menghitung distribusi temperatur lokal atau perubahan U akibat kondisi operasi. Perancangan rinci penukar panas aktif air/oli maupun air/air berada pada pembahasan perangkat pendingin terkait, bukan pada model pembuangan alami ini.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab C memberikan kasus tanpa pembuangan aktif, sementara subbab ini memasukkan kehilangan panas pasif ke lingkungan. Daya bersih dan temperatur hasilnya menjadi dasar penilaian dampak termal pada Subbab E.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah memakai temperatur absolut dalam perkalian UAΔT, padahal yang diperlukan ialah beda temperatur. Gunakan selisih dalam K atau °C, yang bernilai sama untuk beda temperatur, dan jangan menganggap U universal.</p>
  </details>
  <details>
  <summary><h3>E. Dampak panas berlebih terhadap viskositas, oksidasi oli, dan umur elastomer seal</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menelaah konsekuensi temperatur tinggi terhadap sifat fluida dan ketahanan material seal. Hubungan sebab-akibat digunakan untuk menjelaskan mengapa pengendalian termal memengaruhi keandalan unit tenaga hidrolik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menjelaskan arah perubahan viskositas oli saat temperatur naik dan mengidentifikasi risiko oksidasi serta degradasi seal. Pembaca dapat menghubungkan gejala operasi dengan pemeriksaan kondisi fluida dan batas temperatur material.</p>
  <h4>Poin bahasan</h4>
  <p>Pada umumnya, viskositas oli menurun ketika temperatur meningkat, sehingga kebocoran dalam dan risiko pelumasan yang tidak memadai dapat bertambah bila viskositas keluar dari rentang rekomendasi. Temperatur tinggi mempercepat oksidasi oli, yang dapat mendorong pembentukan produk degradasi dan endapan; laju aktual juga dipengaruhi oksigen, kontaminan, dan waktu paparan. Panas berlebih dapat mempercepat pengerasan, pelunakan, pembengkakan, atau kehilangan elastisitas seal, bergantung pada bahan dan kompatibilitas fluida. (Esposito, A. (2009). Fluid Power with Applications (7th ed.). Pearson. ISBN 978-0-13-513690-4.)</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Viskositas dinamis μ menyatakan hambatan internal fluida terhadap geser dan dinyatakan dalam Pa·s; viskositas kinematis ν = μ/ρ dinyatakan dalam m²/s. Oksidasi adalah reaksi kimia oli dengan oksigen yang dapat mengubah sifat dan menghasilkan produk degradasi. Umur seal adalah masa layanan sebelum fungsi penyekatan atau sifat material tidak lagi memenuhi persyaratan operasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan kurva viskositas-temperatur atau data lembar teknis oli untuk menilai perubahan μ atau ν pada temperatur aktual; jangan menganggap hubungan linier tanpa dasar data. Bandingkan temperatur terukur dan rentang viskositas dengan rekomendasi pabrikan, kemudian periksa tren kondisi oli, kebocoran, dan keadaan seal. Tetapkan interval inspeksi berdasarkan temperatur, paparan, kontaminasi, serta rekomendasi pemasok.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: data oli menunjukkan viskositas kinematis 46 mm²/s pada 40 °C dan 10 mm²/s pada 100 °C. Kenaikan temperatur dari 40 °C ke 100 °C menurunkan viskositas menjadi 10/46 = 0,217 kali nilai awal, atau turun sekitar 78,3 persen; penilaian kelayakan tetap harus merujuk pada rentang komponen. Latihan: oli memiliki viskositas 68 mm²/s pada 40 °C dan 14 mm²/s pada 100 °C; hitung persentase penurunannya.</p>
  <h4>Batas Cakupan</h4>
  <p>Contoh perubahan viskositas menggunakan data hipotetis dan tidak mewakili semua formulasi oli. Pemilihan bahan seal, kompatibilitas kimia, serta penetapan umur layanan harus mengikuti spesifikasi pabrikan dan tidak dapat disimpulkan hanya dari satu temperatur.</p>
  <h4>Keterkaitan</h4>
  <p>Temperatur yang dihitung pada Subbab C dan D menjadi masukan untuk mengevaluasi kondisi fluida dan seal. Risiko material tersebut mendasari penetapan batas operasi aman pada Subbab F.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menganggap setiap oli dan elastomer memiliki batas temperatur yang sama. Gunakan lembar data fluida dan seal yang benar, serta bedakan batas sesaat dari temperatur operasi kontinu.</p>
  </details>
  <details>
  <summary><h3>F. Batas temperatur operasi aman dan target jendela termal optimal sistem</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menyusun pendekatan untuk menetapkan jendela temperatur kerja yang aman dan sesuai kinerja sistem. Nilai batas ditentukan berdasarkan komponen, fluida, lingkungan, dan pola beban, bukan melalui satu angka universal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menetapkan target temperatur dengan merujuk batas terendah yang berlaku pada komponen dan fluida. Pembaca dapat menilai apakah kebutuhan pendinginan dan pemantauan temperatur memadai berdasarkan kondisi operasi.</p>
  <h4>Poin bahasan</h4>
  <p>Batas temperatur aman merupakan batas operasional yang ditetapkan dari spesifikasi oli, seal, filter, akumulator, selang, dan komponen lain yang terpapar panas. Jendela termal optimal harus menjaga viskositas sesuai rekomendasi sekaligus membatasi oksidasi dan penuaan material selama pola beban yang diperkirakan. Temperatur perlu diukur pada lokasi yang mewakili kondisi kritis, dan alarm atau penghentian harus mengikuti batas serta prosedur pabrikan. (Parr, A. (2011). Hydraulics and Pneumatics: A Technician's and Engineer's Guide (3rd ed.). Butterworth-Heinemann. ISBN 978-0-08-096674-8.)</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tₒₚ adalah temperatur operasi fluida atau komponen (°C), Tₘₐₓ adalah batas maksimum yang diizinkan menurut spesifikasi terkait (°C), dan jendela termal adalah rentang temperatur yang memenuhi kinerja serta ketahanan sistem. Secara konseptual, batas sistem ditentukan oleh batas paling membatasi di antara komponen dan fluida yang relevan; nilai numeriknya wajib bersumber dari dokumentasi teknis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Inventarisasi batas temperatur kontinu dan sesaat untuk oli, seal, filter, akumulator, serta selang; tetapkan Tₘₐₓ sistem sebagai batas relevan yang paling membatasi. Pilih target operasi dengan margin terhadap Tₘₐₓ sesuai prosedur pabrikan, lalu ukur temperatur pada kondisi beban representatif dan bandingkan dengan target. Bila temperatur melampaui target, telusuri daya rugi, pembuangan panas pasif, aliran pendingin, dan kondisi penukar panas sebelum menetapkan tindakan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: spesifikasi hipotetis menetapkan batas kontinu oli 80 °C, seal 90 °C, dan selang 85 °C. Batas sistem adalah nilai paling membatasi, yaitu 80 °C; bila prosedur proyek menetapkan margin 10 °C, target maksimum operasional menjadi 70 °C. Latihan: batas kontinu oli 75 °C, seal 95 °C, dan filter 82 °C; dengan margin proyek 8 °C, tentukan batas sistem dan target maksimum operasional.</p>
  <h4>Batas Cakupan</h4>
  <p>Angka contoh hanya ilustrasi dan bukan rekomendasi umum untuk unit tenaga hidrolik. Penetapan akhir harus mengikuti batas temperatur kontinu dan sesaat dari pabrikan, serta tidak menggantikan analisis keselamatan atau validasi termal sistem.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab A sampai E menyediakan dasar untuk mengestimasi sumber panas, efisiensi, kenaikan temperatur, pembuangan panas, dan dampak material. Hasil penilaian ini dapat digunakan dalam pembahasan pemilihan serta pemantauan pendingin pada bab perangkat pendingin dalam buku.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah memakai batas temperatur satu komponen sebagai batas seluruh sistem atau memakai batas sesaat untuk operasi kontinu. Periksa semua lembar data yang relevan dan gunakan batas paling membatasi dengan margin yang ditetapkan secara terdokumentasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Alat Penukar Kalor (Heat Exchanger) Udara-ke-Oli dan Air-ke-Oli</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas prinsip, pemilihan, perhitungan dasar, penempatan, proteksi, dan pengendalian temperatur pendingin udara-ke-oli serta air-ke-oli pada unit tenaga hidrolik. Cakupan dibatasi pada pengelolaan panas fluida dan integrasi pendingin; perancangan internal pompa, katup proporsional atau servo, serta aktuator dibahas pada buku lain dalam rumpun Hidrolik, Pneumatik, dan Daya Fluida.</p>
  <details>
  <summary><h3>A. Prinsip kerja dan kriteria pemilihan pendingin udara-ke-oli (air-cooled)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan pelepasan panas dari oli ke udara melalui permukaan penukar kalor dan aliran udara yang dibangkitkan kipas atau konveksi. Pemilihan mempertimbangkan beban panas, suhu lingkungan, kapasitas aliran udara, ruang pemasangan, kebisingan, dan kemudahan pembersihan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan lintasan panas pada pendingin udara-ke-oli dan memilih faktor kapasitas yang relevan untuk suatu kondisi operasi. Pembaca juga mampu menghitung beban panas yang harus dilepas dari aliran oli berdasarkan laju massa dan perubahan temperaturnya.</p>
  <h4>Poin bahasan</h4>
  <p>Oli panas mengalir melalui saluran atau tabung bersirip, sedangkan udara melewati permukaan sirip untuk menerima panas; kipas meningkatkan aliran udara, tetapi menambah kebutuhan daya dan kebisingan. Kapasitas aktual bergantung pada beda temperatur oli dan udara, kebersihan sirip, laju aliran, serta kondisi pemasangan. Pilih unit dengan kapasitas pelepasan panas yang memadai pada suhu lingkungan maksimum yang diperkirakan, bukan hanya berdasarkan nilai nominal katalog. Esposito (2009) dan Parr (2011) membahas fungsi pendinginan dalam sistem tenaga fluida serta pentingnya pengendalian temperatur oli.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pendingin udara-ke-oli adalah penukar kalor yang memindahkan energi termal dari oli ke udara tanpa mencampurkan kedua fluida. Beban panas ṄQ dinyatakan dalam watt (W), laju massa oli ṁ dalam kilogram per detik (kg/s), kalor jenis oli c dalam joule per kilogram kelvin (J/(kg·K)), dan perubahan temperatur ΔT dalam kelvin (K); untuk beda temperatur, nilai numerik dalam °C sama dengan dalam K.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan ṄQ = ṁ·c·ΔT. Prosedur: tentukan ṁ, c, dan temperatur masuk serta keluar oli; hitung ΔT = Tmasuk − Tkeluar; kalikan ṁ, c, dan ΔT untuk memperoleh beban panas dalam W; kemudian cocokkan kapasitas katalog pada kondisi udara dan aliran aktual.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ṁ = 0,20 kg/s, c = 2.000 J/(kg·K), dan oli didinginkan dari 60 °C menjadi 50 °C. ΔT = 60 − 50 = 10 K; ṄQ = 0,20 × 2.000 × 10 = 4.000 W atau 4,00 kW. Latihan: Aliran oli 0,15 kg/s dengan c = 1.900 J/(kg·K) didinginkan dari 58 °C menjadi 46 °C; hitung beban panas dalam kW.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan ini mengasumsikan laju massa dan kalor jenis oli tetap serta mengabaikan kehilangan panas ke lingkungan selain melalui penukar kalor. Perancangan detail kipas, sirip, pompa, dan rangkaian kendali di luar pemilihan pendingin tidak dibahas di sini.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya adalah pemahaman tentang laju aliran dan temperatur oli pada sistem hidrolik. Hasil perhitungan beban panas menjadi masukan untuk membandingkan pendingin udara-ke-oli dengan pendingin air-ke-oli pada subbab B dan C.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum adalah memakai laju volume seolah-olah sama dengan laju massa; konversikan terlebih dahulu menggunakan massa jenis oli bila data yang tersedia berupa m³/s. Jangan memakai beda temperatur udara sebagai ΔT oli dalam neraca panas oli.</p>
  </details>
  <details>
  <summary><h3>B. Prinsip kerja dan kriteria pemilihan pendingin air-ke-oli (shell-and-tube atau plat)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas perpindahan panas antara oli dan air pada penukar kalor shell-and-tube atau plat. Pemilihan memperhatikan beban panas, mutu serta ketersediaan air, batas tekanan dan temperatur, risiko kebocoran silang, kebutuhan perawatan, serta kecocokan bahan dengan fluida.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan karakter umum penukar kalor shell-and-tube dan plat serta mengidentifikasi kondisi yang mendukung pemilihannya. Pembaca mampu menghitung laju air yang diperlukan dari beban panas dan kenaikan temperatur air yang ditetapkan.</p>
  <h4>Poin bahasan</h4>
  <p>Pada tipe shell-and-tube, satu fluida mengalir di dalam tabung dan fluida lain di sisi selubung; tipe plat mengalirkan fluida melalui saluran di antara pelat. Penukar kalor air-ke-oli dapat ringkas dan efektif, tetapi memerlukan sumber air, pengendalian mutu air, serta perhatian terhadap korosi, kerak, dan kebocoran antarsisi. Tentukan susunan aliran, batas tekanan, material, akses pembersihan, dan konsekuensi apabila air masuk ke oli. Parr (2011) menjelaskan penerapan penukar kalor dalam sistem hidraulik, sedangkan Esposito (2009) mengaitkan pengelolaan panas dengan kinerja sistem tenaga fluida.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Penukar kalor air-ke-oli adalah perangkat yang memindahkan panas dari oli ke air melalui dinding pemisah. ṁair adalah laju massa air dalam kg/s, cair adalah kalor jenis air dalam J/(kg·K), dan ΔTair adalah kenaikan temperatur air dalam K; laju panas ṄQ dinyatakan dalam W.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan ṄQ = ṁair·cair·ΔTair dan susun ulang ṁair = ṄQ/(cair·ΔTair). Prosedur: hitung ṄQ dari beban oli; pilih kenaikan temperatur air yang diizinkan; gunakan cair yang sesuai; hitung ṁair; lalu verifikasi kapasitas, tekanan, kompatibilitas material, serta kebutuhan pengolahan air.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: beban panas 12 kW, cair = 4.180 J/(kg·K), dan kenaikan temperatur air 5 K. ṁair = 12.000/(4.180 × 5) = 0,574 kg/s. Dengan massa jenis air 1.000 kg/m³, laju volume ≈ 0,000574 m³/s atau 34,4 L/min. Latihan: Beban panas 9,0 kW harus dipindahkan dengan air yang naik temperaturnya 4 K; gunakan cair = 4.180 J/(kg·K) untuk menghitung laju massa air dalam kg/s.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan laju air mengasumsikan kondisi tunak dan mengabaikan kehilangan panas dari perangkat ke lingkungan. Perancangan detail kanal, pelat, tabung, dan sistem pengolahan air berada di luar cakupan bab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab A menyediakan cara memperoleh beban panas dari sisi oli, sedangkan subbab C memperluas analisis dengan beda temperatur rata-rata logaritmik dan koefisien perpindahan panas menyeluruh. Data laju air dan temperatur menjadi masukan untuk pemilihan kapasitas penukar kalor.</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menganggap kalor jenis air dan oli sama, atau mencampur satuan kW dengan J/s tanpa konversi. Pastikan kenaikan temperatur air dihitung sebagai temperatur keluar dikurangi temperatur masuk.</p>
  </details>
  <details>
  <summary><h3>C. Persamaan dasar perpindahan panas Q = m·c·ΔT dan koefisien U·A·LMTD</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menyajikan neraca energi pada aliran fluida dan pendekatan kapasitas penukar kalor menggunakan koefisien perpindahan panas menyeluruh, luas, serta beda temperatur rata-rata logaritmik. Penekanan diberikan pada konsistensi satuan dan penentuan beda temperatur terminal sesuai susunan aliran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung beban panas dengan persamaan ṄQ = ṁ·c·ΔT dan memperkirakan kapasitas penukar kalor menggunakan ṄQ = U·A·LMTD. Pembaca mampu menentukan LMTD untuk aliran berlawanan arah dan memeriksa kewajaran satuan serta hasil.</p>
  <h4>Poin bahasan</h4>
  <p>Neraca energi sisi fluida menghubungkan beban panas dengan laju massa, kalor jenis, dan perubahan temperatur. Untuk penukar kalor, pendekatan ṄQ = U·A·LMTD menggabungkan pengaruh perpindahan panas menyeluruh, luas permukaan, dan beda temperatur efektif. Untuk aliran berlawanan arah, beda temperatur terminal adalah selisih temperatur masuk fluida panas dengan temperatur keluar fluida dingin, serta selisih temperatur keluar fluida panas dengan temperatur masuk fluida dingin. Esposito (2009) dan Parr (2011) menjadi rujukan dasar penerapan prinsip perpindahan panas pada sistem fluida.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>ṄQ adalah laju perpindahan panas dalam W; ṁ adalah laju massa dalam kg/s; c adalah kalor jenis dalam J/(kg·K); ΔT adalah perubahan temperatur dalam K; U adalah koefisien perpindahan panas menyeluruh dalam W/(m²·K); A adalah luas perpindahan panas dalam m²; LMTD adalah beda temperatur rata-rata logaritmik dalam K. Untuk beda terminal positif ΔT₁ dan ΔT₂, LMTD = (ΔT₁ − ΔT₂)/ln(ΔT₁/ΔT₂); bila keduanya sama, LMTD sama dengan nilai terminal tersebut.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung ṄQ = ṁ·c·ΔT pada salah satu sisi. Untuk aliran berlawanan arah, tentukan ΔT₁ = Th,masuk − Tc,keluar dan ΔT₂ = Th,keluar − Tc,masuk; kemudian hitung LMTD. Kapasitas diperkirakan dengan ṄQ = U·A·LMTD, atau luas yang diperlukan A = ṄQ/(U·LMTD); semua beda temperatur harus positif dan satuan harus konsisten.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ΔT₁ = 30 K, ΔT₂ = 20 K, U = 250 W/(m²·K), dan A = 0,65 m². LMTD = (30 − 20)/ln(30/20) = 10/ln(1,5) = 24,66 K; ṄQ = 250 × 0,65 × 24,66 = 4.007 W ≈ 4,01 kW. Latihan: Jika U = 300 W/(m²·K), A = 0,40 m², ΔT₁ = 25 K, dan ΔT₂ = 15 K, hitung LMTD serta kapasitas panas dalam kW.</p>
  <h4>Batas Cakupan</h4>
  <p>Persamaan U·A·LMTD merupakan pendekatan kondisi tunak; nilai U harus sesuai jenis penukar kalor, fluida, kebersihan permukaan, dan konfigurasi aliran. Koreksi konfigurasi lintas aliran atau aliran majemuk perlu menggunakan faktor koreksi yang sesuai dan tidak dikembangkan mendalam di sini.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab A dan B menyediakan neraca panas dari sisi oli dan air yang digunakan dalam perhitungan ini. Hasil kapasitas dan luas membantu mengevaluasi penempatan pendingin serta proteksi tekanan pada subbab D.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum adalah menghitung LMTD sebagai rata-rata aritmetika tanpa alasan atau memasangkan temperatur terminal yang keliru. Gunakan logaritma natural dan pastikan kedua beda temperatur terminal positif sebelum menghitung.</p>
  </details>
  <details>
  <summary><h3>D. Penempatan pendingin pada jalur balik atau sirkuit offline dan proteksi tekanan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan pertimbangan penempatan pendingin pada jalur balik atau sirkuit offline, termasuk pengaruh aliran, tekanan, dan kondisi transien. Dibahas pula kebutuhan bypass dan perangkat proteksi agar pendingin tidak menerima tekanan atau aliran di luar batas yang diizinkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan penempatan pendingin pada jalur balik dengan sirkuit offline berdasarkan aliran dan tekanan operasi. Pembaca mampu memeriksa kesesuaian tekanan kerja komponen dengan tekanan maksimum yang mungkin terjadi serta menjelaskan fungsi bypass protektif.</p>
  <h4>Poin bahasan</h4>
  <p>Pendingin pada jalur balik menerima aliran oli kembali dari sistem, sehingga kapasitas aliran, rugi tekanan, dan tekanan balik perlu diperiksa. Sirkuit offline mengambil oli melalui jalur tersendiri dan mengembalikannya ke reservoir, sehingga pendinginan dapat berlangsung terpisah dari aliran utama sesuai konfigurasi unit. Bypass yang dirancang dan disetel sesuai spesifikasi dapat melindungi pendingin saat beda tekanan berlebihan atau oli masih sangat kental, tetapi tidak boleh meniadakan kebutuhan proteksi tekanan. Esposito (2009) dan Parr (2011) membahas integrasi komponen pengondisi fluida dalam sistem tenaga hidrolik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jalur balik adalah lintasan yang mengembalikan oli dari rangkaian kerja menuju reservoir. Sirkuit offline adalah cabang sirkulasi terpisah yang mengambil dan mengembalikan oli ke reservoir. Δp adalah beda tekanan dalam pascal (Pa) atau bar; tekanan kerja maksimum komponen harus dibandingkan dengan tekanan maksimum yang mungkin timbul pada titik pemasangannya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk pemeriksaan sederhana, tentukan tekanan maksimum titik pemasangan pmax dan pastikan tekanan kerja terukur komponen sesuai atau melebihi pmax menurut spesifikasi serta standar yang berlaku. Catat rugi tekanan pendingin dan pipa pada aliran rencana; pasang bypass atau proteksi tekanan hanya sesuai batas produsen. Prosedur: petakan aliran, ukur atau hitung kondisi tekanan, cocokkan rating pendingin dan sambungan, lalu verifikasi fungsi bypass dan jalur pelepasannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jalur balik beroperasi pada 4 bar dan tekanan puncak yang diperkirakan 7 bar; pendingin memiliki rating kerja 10 bar. Margin terhadap puncak adalah 10 − 7 = 3 bar, sehingga rating tersebut mencakup tekanan puncak yang dihitung, dengan syarat ketentuan produsen dan proteksi sistem juga dipenuhi. Latihan: Tekanan puncak sirkuit offline diperkirakan 8 bar dan rating kerja pendingin 12 bar; hitung margin tekanan dalam bar.</p>
  <h4>Batas Cakupan</h4>
  <p>Contoh margin bukan pengganti penentuan tekanan desain, faktor keselamatan, standar, atau verifikasi tekanan transien oleh perancang yang kompeten. Perancangan internal pompa, katup, dan keseluruhan rangkaian hidrolik tidak dibahas dalam subbab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Pemahaman tentang beban panas dan kapasitas penukar kalor dari subbab A sampai C diperlukan sebelum menentukan jalur pendinginan. Penempatan yang tepat menjadi dasar penerapan kendali temperatur otomatis pada subbab E.</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan memilih rating pendingin hanya dari tekanan operasi normal; tekanan puncak dan kondisi transien juga harus dinilai. Bypass yang terbuka dapat mengurangi pendinginan, sehingga kondisi dan penyebab pembukaannya perlu diperiksa.</p>
  </details>
  <details>
  <summary><h3>E. Pengendalian temperatur otomatis dengan katup termostatik dan sakelar kipas</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan cara mempertahankan temperatur oli melalui katup termostatik pada jalur oli dan sakelar temperatur untuk mengendalikan kipas pendingin udara-ke-oli. Pembahasan mencakup titik kendali, histeresis, respons sistem, serta pemeriksaan fungsi sensor dan aktuator kendali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan fungsi katup termostatik dan sakelar kipas serta membedakan perilaku kendali keduanya. Pembaca mampu membaca setpoint hidup dan mati kipas, menentukan rentang histeresis, dan menilai urutan kerja terhadap temperatur oli.</p>
  <h4>Poin bahasan</h4>
  <p>Katup termostatik dapat mengarahkan oli melalui pendingin atau jalur bypass sesuai temperatur, sehingga membantu menghindari pendinginan berlebihan ketika oli masih dingin. Sakelar temperatur menghidupkan atau mematikan kipas berdasarkan setpoint; perbedaan setpoint hidup dan mati membentuk histeresis yang mencegah kipas berulang kali beralih dalam rentang sempit. Penempatan sensor harus mewakili temperatur yang hendak dikendalikan, dan setelan harus mengikuti rentang operasi yang ditetapkan untuk sistem serta oli. Parr (2011) dan Esposito (2009) membahas fungsi pengendalian temperatur dalam pemeliharaan kondisi operasi fluida.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Setpoint hidup adalah temperatur ketika kipas diperintah menyala, sedangkan setpoint mati adalah temperatur ketika kipas diperintah berhenti. Histeresis ΔTh = Thidup − Tmati dinyatakan dalam K atau °C untuk selisih temperatur; katup termostatik adalah katup yang mengubah lintasan aliran sebagai respons terhadap temperatur.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung histeresis dengan ΔTh = Thidup − Tmati. Prosedur pemeriksaan: catat setpoint pada perangkat; naikkan temperatur secara terkendali dan amati titik kipas menyala atau perubahan posisi katup; turunkan temperatur dan amati titik kipas mati atau katup kembali; bandingkan hasil dengan setelan dan spesifikasi produsen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kipas menyala pada 45 °C dan mati pada 40 °C. Histeresis = 45 − 40 = 5 °C atau 5 K; pada temperatur 43 °C saat oli sedang memanas, kipas belum mencapai setpoint hidup dan tetap mati. Latihan: Sakelar kipas disetel menyala pada 48 °C dan mati pada 42 °C; hitung histeresis dan tentukan apakah kipas menyala saat oli yang memanas mencapai 46 °C.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas prinsip dan pemeriksaan kendali temperatur, bukan desain rangkaian listrik, pemrograman pengendali, atau penentuan setpoint universal. Setpoint akhir harus mengikuti batas temperatur oli, komponen, proses, dan petunjuk produsen.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab D menjelaskan lokasi pendingin dan proteksi tekanan, yang menjadi konteks pemasangan katup termostatik serta sensor temperatur. Pengendalian ini melengkapi pemilihan dan perhitungan kapasitas pendingin pada subbab sebelumnya.</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menyamakan setpoint kipas menyala dengan setpoint kipas mati; selisih keduanya sengaja membentuk histeresis. Hindari memasang sensor di lokasi yang tidak mewakili temperatur oli yang dikendalikan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Pengendalian Temperatur untuk Start-Up Dingin dan Pemanas Oli</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas risiko temperatur oli yang terlalu rendah atau tinggi pada start-up HPU, pemilihan dan pembatasan pemanas celup, prosedur pemanasan awal, interlock temperatur, serta pemilihan indeks viskositas. Uraian berfokus pada keselamatan dan pengendalian temperatur unit tenaga hidrolik; perancangan internal pompa, katup proporsional atau servo, serta aktuator dibahas dalam buku lain.</p>
  <details>
  <summary><h3>A. Risiko kavitasi dan lonjakan tekanan akibat viskositas berlebih saat start dingin</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan bagaimana temperatur rendah meningkatkan viskositas oli dan memperbesar hambatan aliran pada saluran hisap serta jalur sirkulasi. Dampaknya dapat berupa tekanan masuk pompa yang terlalu rendah, kavitasi, dan lonjakan tekanan ketika sistem mulai bekerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menjelaskan hubungan temperatur, viskositas, dan risiko pada start dingin. Pembaca juga dapat menghitung bilangan Reynolds untuk mengenali karakter aliran pada saluran berdasarkan asumsi yang diberikan.</p>
  <h4>Poin bahasan</h4>
  <p>Oli yang dingin umumnya lebih kental sehingga rugi tekanan saluran meningkat dan pengisian sisi hisap pompa dapat terganggu. Penurunan tekanan lokal dapat mendorong terbentuknya rongga uap atau gas, sedangkan pembebanan mendadak dapat menimbulkan lonjakan tekanan. Bilangan Reynolds membantu mengidentifikasi rezim aliran, tetapi tidak menggantikan pemeriksaan batas tekanan masuk dan persyaratan pabrikan. Evaluasi risiko start dingin dan penerapan pemanasan awal perlu dilakukan sebelum sistem diberi beban (Esposito, A. (2009). Fluid Power with Applications (7th ed.). Pearson. ISBN 978-0-13-513690-4.).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Viskositas dinamis μ adalah ukuran hambatan internal fluida terhadap deformasi geser, dengan satuan Pa·s; viskositas kinematis ν = μ/ρ bersatuan m²/s, dengan ρ sebagai massa jenis dalam kg/m³. Bilangan Reynolds Re = ρvD/μ = vD/ν tidak berdimensi, dengan v dalam m/s dan diameter hidraulik D dalam m; gunakan sifat oli pada temperatur yang sedang dianalisis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung Re = ρvD/μ. Untuk aliran dalam pipa bundar, luas penampang A = πD²/4 dan kecepatan rata-rata v = Q/A, dengan debit Q dalam m³/s. Prosedur: tentukan temperatur oli, ambil μ dan ρ pada temperatur tersebut dari data pemasok, ukur D dan Q, lalu hitung v dan Re; bandingkan hasil dengan kriteria rezim aliran yang sesuai tanpa menganggapnya sebagai batas aman pompa.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: oli memiliki ρ = 850 kg/m³, μ = 0,20 Pa·s, mengalir pada v = 0,50 m/s dalam pipa berdiameter D = 0,020 m. Re = ρvD/μ = (850 × 0,50 × 0,020)/0,20 = 42,5, tanpa satuan. Hasil ini menunjukkan aliran dengan Re rendah; verifikasi tetap harus mempertimbangkan geometri saluran dan ketentuan pabrikan. Latihan: Hitung Re untuk ρ = 860 kg/m³, μ = 0,10 Pa·s, v = 0,40 m/s, dan D = 0,015 m.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis ini menggunakan sifat fluida dan geometri saluran yang diketahui serta tidak menghitung kavitasi secara terperinci. Penetapan batas tekanan masuk, desain internal pompa, dan analisis transien lengkap diserahkan kepada pabrikan atau buku komponen terkait.</p>
  <h4>Keterkaitan</h4>
  <p>Pembaca perlu memahami debit, tekanan, serta sifat dasar fluida dari bab sebelumnya. Risiko yang diidentifikasi menjadi dasar pemilihan pemanas dan prosedur warm-up pada Subbab B dan C.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah memakai viskositas pada temperatur nominal ketika oli masih dingin, sehingga hambatan aliran diremehkan. Gunakan data sifat oli pada temperatur aktual dan jangan menyimpulkan pompa aman hanya dari nilai Re.</p>
  </details>
  <details>
  <summary><h3>B. Perancangan elemen pemanas celup (immersion heater) dan batas kerapatan watt</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas pemilihan daya pemanas celup berdasarkan massa oli, kapasitas panas, dan kenaikan temperatur yang dikehendaki. Kerapatan watt pada permukaan elemen dibahas sebagai batas desain untuk mengurangi risiko pemanasan lokal berlebih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung energi dan waktu pemanasan ideal dari data massa, kapasitas panas, daya, serta kenaikan temperatur. Pembaca dapat menentukan kerapatan watt elemen dari daya dan luas permukaan serta membandingkannya dengan batas pemasok.</p>
  <h4>Poin bahasan</h4>
  <p>Energi pemanasan sensibel dihitung dengan Qₕ = m·c·ΔT, dengan Qₕ dalam joule, massa m dalam kilogram, kapasitas panas spesifik c dalam J/(kg·K), dan perubahan temperatur ΔT dalam kelvin. Daya pemanas menentukan laju masukan energi, sedangkan luas permukaan elemen menentukan kerapatan watt. Kerapatan watt yang terlalu tinggi dapat membentuk titik panas dan mempercepat degradasi oli; batas operasional harus mengikuti spesifikasi elemen serta kondisi pemasangan. Pemilihan pemanas juga perlu mempertimbangkan level oli, proteksi listrik, dan kemungkinan elemen terpapar udara (Parr, A. (2011). Hydraulics and Pneumatics: A Technician's and Engineer's Guide (3rd ed.). Butterworth-Heinemann. ISBN 978-0-08-096674-8.).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kerapatan watt q″ adalah daya pemanas P dibagi luas permukaan aktif Aₕ, yaitu q″ = P/Aₕ, bersatuan W/m². Energi Qₕ bersatuan J, m bersatuan kg, c bersatuan J/(kg·K), dan ΔT = T₂ − T₁ dapat dinyatakan dalam K atau °C untuk selisih temperatur; efisiensi pemanasan η berada pada rentang 0 sampai 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung Qₕ = m·c·ΔT. Untuk pemanas berdaya P dengan efisiensi η, waktu ideal t = Qₕ/(ηP). Hitung kerapatan watt q″ = P/Aₕ dan pastikan nilainya tidak melampaui batas pemasok. Prosedur: tentukan massa oli, temperatur awal dan sasaran, nilai c, luas aktif elemen, daya, serta efisiensi; hitung kebutuhan energi dan waktu, lalu periksa kerapatan watt dan proteksi level.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: massa oli 100 kg, c = 2.000 J/(kg·K), ΔT = 20 K, pemanas P = 5.000 W, dan η = 0,80. Energi Qₕ = 100 × 2.000 × 20 = 4.000.000 J. Waktu ideal t = 4.000.000/(0,80 × 5.000) = 1.000 s atau 16,7 menit. Jika luas aktif elemen 0,25 m², q″ = 5.000/0,25 = 20.000 W/m²; nilai ini wajib dibandingkan dengan batas pemasok. Latihan: Hitung energi dan waktu ideal untuk m = 80 kg, c = 1.900 J/(kg·K), ΔT = 15 K, P = 4.000 W, dan η = 0,75.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan menganggap massa dan kapasitas panas oli seragam serta mengabaikan kehilangan panas ke tangki dan lingkungan, sehingga waktu aktual dapat lebih lama. Pemilihan sertifikasi, konstruksi listrik, dan batas kerapatan watt akhir harus mengikuti dokumen produsen serta standar yang berlaku.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menggunakan konsep temperatur dan energi serta hasil identifikasi risiko pada Subbab A. Daya pemanas yang dipilih menjadi masukan untuk prosedur sirkulasi warm-up pada Subbab C.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan hitung yang umum ialah membagi energi dengan daya tanpa memperhitungkan efisiensi, sehingga waktu diperkirakan terlalu singkat. Hindari pula membandingkan kerapatan watt dengan angka generik; gunakan batas spesifik elemen dan kondisi oli.</p>
  </details>
  <details>
  <summary><h3>C. Prosedur pemanasan awal (warm-up) sirkulasi tanpa beban tekanan tinggi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menyajikan urutan pemanasan oli melalui sirkulasi dengan beban rendah sebelum HPU digunakan pada tekanan kerja. Fokusnya ialah pemantauan temperatur, tekanan, aliran, dan kebocoran selama pemanasan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menyusun urutan warm-up yang aman dan menentukan kriteria penghentian berdasarkan batas operasi pabrikan. Pembaca dapat menghitung energi pemanasan oli serta memperkirakan waktu ideal dengan data yang tersedia.</p>
  <h4>Poin bahasan</h4>
  <p>Sebelum start, periksa level oli, kondisi breather, kebersihan filter, sambungan, serta kesiapan pendingin dan pemanas. Jalankan sirkulasi pada kondisi tanpa beban tekanan tinggi agar oli bergerak melalui jalur yang ditetapkan tanpa menghasilkan pemanasan lokal akibat pelambatan berlebihan. Pantau temperatur tangki dan saluran, tekanan, bunyi abnormal, kebocoran, serta indikator filter secara berkala. Hentikan sistem bila parameter keluar dari batas pabrikan, lalu naikkan beban secara bertahap setelah temperatur dan respons sistem memenuhi kriteria operasi (Parr, A. (2011). Hydraulics and Pneumatics: A Technician's and Engineer's Guide (3rd ed.). Butterworth-Heinemann. ISBN 978-0-08-096674-8.).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Warm-up adalah operasi awal untuk membawa oli dan komponen terkait menuju rentang temperatur operasi dengan sirkulasi terkendali. Energi sensibel Qₕ = m·c·ΔT dalam J; waktu ideal t = Qₕ/(ηP) dalam s, dengan P dalam W dan η sebagai efisiensi total pemanasan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur operasional: 1) verifikasi level, kebocoran, breather, filter, dan fungsi instrumen; 2) pastikan jalur sirkulasi sesuai prosedur HPU; 3) nyalakan pemanas atau sirkulasi pada konfigurasi tanpa beban tekanan tinggi; 4) catat temperatur dan tekanan pada interval yang ditetapkan; 5) hentikan bila ada bunyi kavitasi, kebocoran, alarm, atau nilai di luar batas; 6) setelah kondisi memenuhi ketentuan pabrikan, tingkatkan beban secara bertahap. Estimasi energi dengan Qₕ = m·c·ΔT dan waktu ideal dengan t = Qₕ/(ηP).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 60 kg oli dengan c = 2.000 J/(kg·K) dipanaskan dari 5 °C ke 25 °C menggunakan pemanas 3.000 W dengan η = 0,75. ΔT = 20 K; Qₕ = 60 × 2.000 × 20 = 2.400.000 J. Waktu ideal t = 2.400.000/(0,75 × 3.000) = 1.066,7 s atau sekitar 17,8 menit. Waktu lapangan dapat lebih lama karena kehilangan panas; lakukan pemantauan sepanjang proses. Latihan: Untuk 75 kg oli, c = 1.900 J/(kg·K), ΔT = 18 K, P = 3.500 W, dan η = 0,80, hitung energi serta waktu ideal.</p>
  <h4>Batas Cakupan</h4>
  <p>Urutan ini merupakan kerangka umum dan tidak menggantikan prosedur start-up khusus dari produsen HPU. Konfigurasi jalur sirkulasi, nilai tekanan yang diizinkan, dan kriteria temperatur harus ditetapkan berdasarkan manual sistem.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab A menjelaskan alasan menghindari pembebanan saat oli masih terlalu kental, sedangkan Subbab B menyediakan dasar pemilihan daya pemanas. Hasil pemanasan dipantau melalui interlock dan panel kontrol yang dibahas pada Subbab D.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menaikkan tekanan kerja segera setelah pompa berputar atau menganggap waktu pemanasan ideal sebagai jaminan temperatur seragam. Ikuti batas pabrikan, ukur temperatur di lokasi yang relevan, dan naikkan beban secara bertahap.</p>
  </details>
  <details>
  <summary><h3>D. Interlock suhu rendah dan tinggi pada panel kontrol elektrik HPU</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas fungsi sensor, ambang interlock, alarm, dan tindakan kendali untuk mencegah operasi ketika oli terlalu dingin atau terlalu panas. Penekanan diberikan pada respons aman serta verifikasi fungsi sebelum HPU dioperasikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat membedakan alarm temperatur dari interlock yang menghentikan atau menghambat operasi. Pembaca dapat merancang urutan logika kendali dasar menggunakan ambang suhu rendah dan tinggi yang ditetapkan pabrikan.</p>
  <h4>Poin bahasan</h4>
  <p>Sensor temperatur harus ditempatkan pada lokasi yang mewakili kondisi oli dan dipilih sesuai rentang, akurasi, serta lingkungan panel atau tangki. Interlock suhu rendah dapat menahan izin operasi berbeban sampai syarat temperatur minimum tercapai; interlock suhu tinggi dapat memerintahkan alarm, penghentian, atau pengaktifan pendingin sesuai desain. Logika kendali perlu mempertimbangkan histeresis agar keluaran tidak berulang kali aktif dan mati di sekitar ambang. Setiap interlock harus diuji melalui prosedur aman, termasuk pemeriksaan sensor, kabel, alarm, dan respons aktuator kendali tanpa menonaktifkan proteksi permanen (Esposito, A. (2009). Fluid Power with Applications (7th ed.). Pearson. ISBN 978-0-13-513690-4.).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tₗ adalah ambang temperatur rendah dan Tₕ adalah ambang temperatur tinggi, keduanya dalam °C; T adalah temperatur terukur. Histeresis ΔTᵣ adalah selisih ambang pemulihan dan pemicu dalam K atau °C. Rentang kendali yang diizinkan ditetapkan oleh pabrikan oli dan HPU; logika interlock merupakan fungsi kendali, bukan pengganti perangkat proteksi listrik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Logika dasar: izin operasi berbeban hanya jika T ≥ Tₗ dan T ≤ Tₕ serta tidak ada gangguan lain. Jika T kurang dari Tₗ, tahan izin berbeban dan izinkan pemanasan sesuai rancangan; jika T lebih dari Tₕ, keluarkan alarm dan jalankan tindakan perlindungan yang ditetapkan. Terapkan histeresis dengan ambang pemulihan terpisah, misalnya pemanas menyala saat T ≤ Tₗ dan mati saat T ≥ Tₗ + ΔTᵣ. Verifikasi nilai ambang, arah kerja sensor, alarm, dan respons penghentian melalui uji fungsional terdokumentasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: spesifikasi suatu HPU menetapkan Tₗ = 15 °C, Tₕ = 60 °C, dan histeresis pemanas ΔTᵣ = 3 °C. Pada T = 12 °C, izin operasi berbeban ditahan dan pemanas dapat aktif; pemanas berhenti ketika T mencapai 18 °C. Pada T = 62 °C, logika suhu tinggi mengeluarkan alarm dan menjalankan tindakan proteksi yang ditetapkan desain. Latihan: Untuk Tₗ = 10 °C, Tₕ = 55 °C, dan ΔTᵣ = 4 °C, tentukan status izin berbeban pada 8 °C dan temperatur pemanas berhenti.</p>
  <h4>Batas Cakupan</h4>
  <p>Ambang dalam contoh bersifat ilustratif dan bukan rekomendasi universal; nilai akhir wajib mengikuti batas oli, komponen, dan manual HPU. Rancangan rangkaian keselamatan, pemilihan komponen listrik, dan kepatuhan standar ditangani oleh personel yang berwenang.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab C menjelaskan kondisi warm-up yang menjadi masukan logika izin operasi. Pemilihan rentang temperatur yang sesuai bergantung pada karakteristik oli yang dibahas dalam Subbab E.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah memakai satu sensor tanpa memeriksa lokasi dan arah kegagalannya, atau menganggap alarm sama dengan interlock penghenti. Tetapkan respons tiap keluaran secara eksplisit dan uji seluruh rantai sensor hingga tindakan kendali.</p>
  </details>
  <details>
  <summary><h3>E. Pertimbangan pemilihan indeks viskositas oli terhadap variasi suhu lingkungan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas penggunaan indeks viskositas sebagai salah satu pertimbangan dalam memilih oli untuk lingkungan dengan perubahan temperatur. Pemilihan tetap harus memperhitungkan kelas viskositas, rentang operasi, kompatibilitas, dan rekomendasi produsen komponen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menjelaskan makna indeks viskositas dan mengidentifikasi data yang diperlukan untuk membandingkan oli. Pembaca dapat menyusun keputusan pemilihan berdasarkan rentang temperatur lingkungan dan batas viskositas operasi yang ditetapkan pabrikan.</p>
  <h4>Poin bahasan</h4>
  <p>Indeks viskositas atau VI menunjukkan kecenderungan perubahan viskositas kinematis terhadap temperatur berdasarkan metode standar; VI bukan nilai viskositas dan tidak menggantikan kelas viskositas oli. Oli dengan VI lebih tinggi umumnya menunjukkan perubahan viskositas yang lebih kecil pada rentang temperatur pembanding, tetapi performa aktual tetap bergantung pada formulasi dan kondisi pemakaian. Pemilihan perlu memeriksa viskositas pada temperatur start dan operasi, kemampuan alir saat dingin, stabilitas, kompatibilitas material, serta rekomendasi produsen HPU. Hindari menyimpulkan bahwa VI tertinggi selalu paling tepat tanpa memeriksa seluruh persyaratan sistem (Parr, A. (2011). Hydraulics and Pneumatics: A Technician's and Engineer's Guide (3rd ed.). Butterworth-Heinemann. ISBN 978-0-08-096674-8.).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Indeks viskositas VI adalah bilangan tanpa satuan yang menyatakan karakter perubahan viskositas kinematis terhadap temperatur menurut prosedur standar yang berlaku. Viskositas kinematis ν dinyatakan dalam mm²/s atau m²/s pada temperatur rujukan; temperatur dinyatakan dalam °C. Rentang pemilihan harus memenuhi batas viskositas minimum dan maksimum komponen pada kondisi operasi yang ditentukan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tidak ada satu rumus sederhana VI yang cukup untuk memilih oli tanpa data standar dan tabel sifat produk. Prosedur: tentukan temperatur lingkungan minimum dan maksimum; identifikasi temperatur oli saat start dan operasi; kumpulkan kurva ν terhadap temperatur serta VI dari lembar data; bandingkan ν pada seluruh kondisi dengan batas produsen komponen; verifikasi kelas viskositas, kompatibilitas, dan interval penggantian. Gunakan data pengukuran atau kurva produsen, bukan ekstrapolasi tanpa validasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: HPU bekerja pada lingkungan 0 °C hingga 40 °C. Lembar data Oli A menyatakan VI = 100 dan viskositas kinematis 46 mm²/s pada 40 °C; Oli B menyatakan VI = 150 dan viskositas kinematis 46 mm²/s pada 40 °C. Angka VI menunjukkan Oli B cenderung mengalami perubahan viskositas yang lebih kecil menurut metode standar, tetapi keputusan belum dapat dibuat tanpa membandingkan viskositas pada temperatur start, batas komponen, dan rekomendasi pabrikan. Latihan: HPU beroperasi pada lingkungan −10 °C hingga 35 °C; Oli C memiliki VI = 110 dan Oli D memiliki VI = 145, keduanya 68 mm²/s pada 40 °C. Sebutkan data tambahan yang harus diperiksa sebelum memilih salah satunya.</p>
  <h4>Batas Cakupan</h4>
  <p>Contoh tidak menetapkan produk atau kelas oli tertentu dan tidak menghitung VI dari tabel standar. Kompatibilitas kimia, perubahan sifat akibat penuaan, serta persetujuan akhir pemakaian harus dirujuk kepada produsen oli dan komponen.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab A dan C menjelaskan pengaruh sifat oli terhadap risiko start dingin dan warm-up, sedangkan Subbab D memerlukan rentang temperatur yang dapat diterima untuk menetapkan interlock. Pemilihan oli juga harus selaras dengan sistem filtrasi dan pengendalian temperatur yang dibahas pada bab lain dalam buku ini.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan konsep ialah menyamakan VI dengan viskositas aktual atau menganggap angka VI tinggi menjamin oli sesuai untuk semua suhu dan komponen. Bandingkan kurva viskositas terhadap temperatur dan verifikasi batas pabrikan sebelum menetapkan pilihan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Dasar Termodinamika Akumulator Hidrolik Gas</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas hubungan tekanan, volume, dan temperatur gas nitrogen dalam akumulator, termasuk model politropik, penentuan tekanan pra-isi, serta perubahan tekanan akibat temperatur. Fokusnya adalah prinsip dan perhitungan operasional untuk memahami fungsi akumulator; pemilihan serta pemasangannya dibahas dalam konteks unit tenaga hidrolik, tanpa masuk ke perancangan internal pompa, katup, atau aktuator.</p>
  <details>
  <summary><h3>A. Hukum gas ideal dan proses politropik p₁V₁ⁿ = p₂V₂ⁿ pada akumulator</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan perilaku gas dalam akumulator melalui hukum gas ideal dan pendekatan proses politropik. Perhitungan harus menggunakan tekanan absolut dan volume gas yang bersesuaian dengan kondisi awal maupun akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca dapat menjelaskan makna variabel dalam persamaan politropik dan menghitung volume gas pada kondisi akhir dari tekanan serta kondisi awal yang diketahui.</p>
  <h4>Poin bahasan</h4>
  <p>Hukum gas ideal menyatakan bahwa pV = mRT, dengan tekanan absolut p, volume V, massa gas m, konstanta gas spesifik R, dan temperatur mutlak T. Untuk perubahan keadaan yang dapat didekati sebagai politropik, hubungan keadaan dinyatakan sebagai p₁V₁ⁿ = p₂V₂ⁿ. Pada akumulator, perubahan tekanan minyak mengubah volume gas; nilai indeks n bergantung pada laju perpindahan panas dan kondisi operasi. Gunakan tekanan absolut dalam persamaan keadaan, bukan tekanan ukur, sebagaimana pendekatan analisis daya fluida (Esposito, A. (2009). Fluid Power with Applications (7th ed.). Pearson. ISBN 978-0-13-513690-4.).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Hukum gas ideal adalah model hubungan keadaan gas pV = mRT. Dalam notasi politropik, p₁ dan p₂ adalah tekanan absolut awal dan akhir dalam Pa, V₁ dan V₂ adalah volume gas dalam m³, dan n adalah indeks politropik tanpa satuan; m dalam kg, R dalam J/(kg·K), dan T dalam K. Untuk gas ideal, pV = mRT berlaku pada keadaan termodinamika yang dimodelkan, sedangkan persamaan politropik digunakan untuk lintasan perubahan keadaan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>pV = mRT; p₁V₁ⁿ = p₂V₂ⁿ; V₂ = V₁(p₁/p₂)^(1/n). Prosedur: tetapkan keadaan awal dan akhir, ubah semua tekanan menjadi Pa absolut, masukkan volume awal dalam m³ dan indeks n yang sesuai, lalu hitung volume akhir dalam m³.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: gas dalam akumulator memiliki p₁ = 10.000.000 Pa absolut dan V₁ = 0,010 m³. Tekanan akhir p₂ = 16.000.000 Pa absolut dan proses diasumsikan memiliki n = 1,4. V₂ = 0,010 × (10.000.000/16.000.000)^(1/1,4) = 0,010 × 0,7149 = 0,007149 m³, atau sekitar 0,00715 m³. Latihan: Untuk p₁ = 8.000.000 Pa absolut, V₁ = 0,008 m³, p₂ = 12.000.000 Pa absolut, dan n = 1,2, hitung V₂ dalam m³.</p>
  <h4>Batas Cakupan</h4>
  <p>Model ini mengasumsikan gas ideal dan keadaan gas yang dapat direpresentasikan oleh satu indeks politropik; penyimpangan nyata dapat terjadi karena perpindahan panas dan karakteristik perangkat. Pembahasan tidak mencakup perancangan struktur bejana akumulator atau dinamika internalnya.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya adalah pemahaman tekanan absolut, volume, dan temperatur mutlak. Hasil subbab ini menjadi dasar untuk membandingkan proses isotermal dan adiabatik pada Subbab B.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum adalah memasukkan tekanan ukur langsung ke persamaan gas sehingga rasio tekanan menjadi keliru. Hindari hal tersebut dengan mengonversi tekanan ukur menjadi tekanan absolut sebelum menghitung.</p>
  </details>
  <details>
  <summary><h3>B. Perbedaan indeks politropik: isotermal (n = 1,0) dan adiabatik (n = 1,4)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membandingkan dua pendekatan batas untuk perubahan keadaan gas dalam akumulator: isotermal dan adiabatik. Pembaca mengamati bagaimana pemilihan indeks politropik memengaruhi volume gas hasil perhitungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca dapat mengidentifikasi nilai n untuk proses isotermal dan adiabatik serta menghitung dan membandingkan volume akhir pada kedua asumsi tersebut.</p>
  <h4>Poin bahasan</h4>
  <p>Untuk proses isotermal, temperatur gas tetap dan indeks politropik n = 1,0, sehingga pV konstan. Untuk proses adiabatik gas ideal, tidak ada perpindahan panas selama proses dan indeks untuk nitrogen dapat didekati dengan n = 1,4. Perubahan yang berlangsung lambat dengan pertukaran panas memadai lebih dekat ke isotermal, sedangkan perubahan cepat lebih dekat ke adiabatik; kondisi nyata dapat berada di antara keduanya. Nilai indeks dan penerapannya perlu dipilih sesuai asumsi analisis, bukan dianggap tetap untuk seluruh keadaan operasi (Parr, A. (2011). Hydraulics and Pneumatics: A Technician's and Engineer's Guide (3rd ed.). Butterworth-Heinemann. ISBN 978-0-08-096674-8.).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Proses isotermal adalah perubahan keadaan gas pada temperatur tetap, dengan n = 1,0. Proses adiabatik adalah perubahan keadaan tanpa perpindahan panas, dengan pendekatan n = 1,4 untuk nitrogen ideal pada rentang operasi yang relevan. Simbol p menyatakan tekanan absolut dalam Pa, V volume dalam m³, dan n indeks tanpa satuan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Isotermal: p₁V₁ = p₂V₂. Adiabatik: p₁V₁¹·⁴ = p₂V₂¹·⁴. Langkah: gunakan keadaan awal yang sama, masukkan tekanan absolut, hitung V₂ = V₁(p₁/p₂)^(1/n) untuk masing-masing indeks, lalu bandingkan hasilnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: p₁ = 10.000.000 Pa absolut, V₁ = 0,010 m³, dan p₂ = 16.000.000 Pa absolut. Isotermal: V₂ = 0,010 × (10.000.000/16.000.000) = 0,00625 m³. Adiabatik: V₂ = 0,010 × (10.000.000/16.000.000)^(1/1,4) = 0,007149 m³. Latihan: Dengan p₁ = 12.000.000 Pa absolut, V₁ = 0,006 m³, dan p₂ = 18.000.000 Pa absolut, hitung V₂ untuk n = 1,0 dan n = 1,4.</p>
  <h4>Batas Cakupan</h4>
  <p>Nilai n = 1,0 dan n = 1,4 merupakan model ideal untuk membatasi analisis, bukan jaminan bahwa proses aktual tepat isotermal atau adiabatik. Analisis termal terperinci dan karakterisasi kinerja akumulator berada di luar cakupan subbab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menggunakan persamaan dan notasi dari Subbab A. Pemahaman tentang indeks proses diperlukan saat menilai kondisi tekanan kerja dan pra-isi pada Subbab C.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum adalah menganggap proses cepat sebagai isotermal atau menggunakan n = 1,4 untuk semua kondisi tanpa mempertimbangkan perpindahan panas. Nyatakan asumsi proses sebelum memilih n dan membandingkan hasil.</p>
  </details>
  <details>
  <summary><h3>C. Penentuan tekanan pra-isi gas nitrogen (p₀) terhadap tekanan kerja minimum (p₁)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas hubungan praktis antara tekanan pra-isi nitrogen dan tekanan kerja minimum sistem. Penetapan nilai pra-isi mempertimbangkan fungsi akumulator serta batas yang ditetapkan oleh pabrikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca dapat menghitung tekanan pra-isi berdasarkan rasio acuan terhadap tekanan kerja minimum dan membedakan tekanan ukur dari tekanan absolut dalam perhitungan.</p>
  <h4>Poin bahasan</h4>
  <p>Tekanan pra-isi p₀ adalah tekanan nitrogen ketika sisi hidrolik tidak memberikan tekanan pada gas, sedangkan p₁ dalam aturan praktis berikut adalah tekanan kerja minimum sistem. Untuk akumulator yang digunakan sebagai penyimpan energi atau peredam denyutan, rasio acuan yang lazim digunakan adalah p₀ sekitar 0,9 kali p₁, dengan jenis layanan dan panduan pabrikan tetap menjadi penentu. Rasio tersebut diterapkan pada tekanan ukur yang konsisten; apabila persamaan gas digunakan sesudahnya, semua tekanan harus dikonversi ke tekanan absolut. Periksa batas tekanan dan prosedur pengisian yang ditentukan pabrikan sebelum operasi (Esposito, A. (2009). Fluid Power with Applications (7th ed.). Pearson. ISBN 978-0-13-513690-4.).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tekanan pra-isi p₀ adalah tekanan nitrogen awal pada akumulator tanpa tekanan hidrolik yang bekerja pada sisi fluida. Tekanan kerja minimum p₁ adalah tekanan ukur terendah yang direncanakan ketika akumulator berfungsi. Tekanan dinyatakan dalam Pa; tekanan absolut sama dengan tekanan ukur ditambah tekanan atmosfer setempat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan acuan: p₀ ≈ 0,9p₁, bila p₀ dan p₁ sama-sama dinyatakan sebagai tekanan ukur. Untuk penggunaan hukum gas: p_abs = p_ukur + p_atm. Prosedur: tentukan p₁ minimum, hitung 0,9p₁, cocokkan dengan fungsi dan batas pabrikan, lalu konversikan ke tekanan absolut bila diperlukan untuk perhitungan gas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tekanan kerja minimum adalah 10.000.000 Pa ukur. Tekanan pra-isi acuan p₀ = 0,9 × 10.000.000 = 9.000.000 Pa ukur. Dengan tekanan atmosfer 101.325 Pa, tekanan absolut pra-isi untuk perhitungan gas adalah 9.000.000 + 101.325 = 9.101.325 Pa absolut. Latihan: Jika tekanan kerja minimum 8.000.000 Pa ukur dan tekanan atmosfer 101.325 Pa, hitung tekanan pra-isi acuan dalam Pa ukur dan Pa absolut.</p>
  <h4>Batas Cakupan</h4>
  <p>Rasio 0,9 merupakan acuan praktis, bukan nilai universal untuk semua aplikasi atau jenis akumulator. Penentuan akhir harus mengikuti fungsi akumulator, batas pabrikan, dan prosedur keselamatan; kapasitas serta rancangan mekanis bejana tidak dibahas di sini.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya adalah membedakan tekanan ukur dan absolut serta memahami fungsi akumulator dalam sistem. Nilai pra-isi yang ditetapkan perlu dievaluasi terhadap larangan jenis gas pada Subbab D dan perubahan temperatur pada Subbab E.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum adalah menghitung tekanan pra-isi dengan rasio terhadap tekanan maksimum, bukan tekanan kerja minimum yang dimaksud, atau mencampurkan tekanan ukur dengan tekanan absolut. Tetapkan definisi tekanan sejak awal dan ikuti spesifikasi pabrikan.</p>
  </details>
  <details>
  <summary><h3>D. Larangan keras penggunaan oksigen atau udara bertekanan sebagai gas pengisi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menegaskan bahwa oksigen dan udara bertekanan tidak boleh digunakan untuk mengisi akumulator hidrolik. Pembahasan berfokus pada bahaya keselamatan dan prinsip penggunaan nitrogen yang sesuai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca dapat menyebutkan gas yang dilarang untuk pengisian akumulator dan menjelaskan alasan keselamatan dasar penggunaan nitrogen.</p>
  <h4>Poin bahasan</h4>
  <p>Oksigen atau udara bertekanan dilarang keras sebagai gas pengisi akumulator hidrolik; gunakan nitrogen kering dengan kemurnian dan prosedur yang ditentukan pabrikan. Oksigen dapat memperhebat pembakaran ketika bertemu minyak dan bahan yang mudah terbakar, sedangkan udara membawa oksigen serta uap air yang berpotensi menimbulkan bahaya dan memperburuk kondisi fluida. Pengisian harus memakai perangkat pengisian yang sesuai, sambungan yang tepat, dan prosedur isolasi serta pelepasan tekanan yang aman. Ketentuan keselamatan penggunaan akumulator perlu diikuti sebelum pekerjaan pengisian atau pemeriksaan dilakukan (Parr, A. (2011). Hydraulics and Pneumatics: A Technician's and Engineer's Guide (3rd ed.). Butterworth-Heinemann. ISBN 978-0-08-096674-8.).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Gas pengisi adalah gas yang berada pada sisi gas akumulator untuk menyediakan tekanan dan energi tersimpan. Nitrogen kering yang ditentukan pabrikan merupakan gas pengisi yang digunakan dalam praktik hidrolik; oksigen dan udara bertekanan tidak boleh digunakan sebagai penggantinya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tidak ada persamaan termodinamika yang menggantikan larangan keselamatan ini. Prosedur operasional: identifikasi akumulator dan batas pabrikan, pastikan sumber gas adalah nitrogen yang sesuai, isolasi sistem, gunakan perangkat pengisian yang dirancang untuk akumulator, lalu periksa tekanan dengan alat yang sesuai tanpa melampaui batas yang ditetapkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: teknisi menemukan tekanan pra-isi target 9.000.000 Pa ukur. Ia memilih tabung nitrogen kering dan perangkat pengisian yang sesuai, memeriksa batas pabrikan, lalu mengisi secara terkendali hingga nilai target. Oksigen dan udara bertekanan tidak digunakan. Latihan: Sebuah akumulator memerlukan tekanan pra-isi 7.000.000 Pa ukur; tentukan gas yang harus dipilih dan sebutkan dua pemeriksaan keselamatan sebelum pengisian.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini menyampaikan prinsip keselamatan umum dan tidak menggantikan petunjuk pabrikan, pelatihan kerja, atau prosedur keselamatan fasilitas. Langkah teknis rinci untuk model akumulator tertentu harus merujuk pada dokumentasi produsennya.</p>
  <h4>Keterkaitan</h4>
  <p>Penentuan nilai pra-isi pada Subbab C harus dilaksanakan hanya dengan gas yang diizinkan. Setelah pengisian yang aman, perubahan temperatur dan dampaknya terhadap tekanan dibahas pada Subbab E.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan kritis adalah menganggap udara bertekanan setara dengan nitrogen atau menggunakan oksigen karena tersedia di lokasi kerja. Cegah dengan memverifikasi label gas dan memakai perangkat pengisian khusus sesuai petunjuk pabrikan.</p>
  </details>
  <details>
  <summary><h3>E. Pengaruh temperatur operasi terhadap pergeseran tekanan pra-isi nitrogen</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan perubahan tekanan nitrogen akibat perubahan temperatur, terutama ketika volume gas dianggap tetap. Pembaca menggunakan temperatur mutlak untuk memperkirakan pergeseran tekanan dari kondisi pra-isi ke kondisi operasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca dapat menghitung tekanan nitrogen pada temperatur baru untuk volume tetap dan menafsirkan hasilnya dengan membedakan tekanan absolut dari tekanan ukur.</p>
  <h4>Poin bahasan</h4>
  <p>Untuk massa gas dan volume tetap, hukum gas ideal memberikan hubungan p_abs/T = konstan, sehingga tekanan absolut sebanding dengan temperatur mutlak. Temperatur harus dinyatakan dalam kelvin; selisih atau rasio suhu dalam derajat Celsius tidak dapat langsung digunakan dalam hubungan ini. Tekanan ukur pada temperatur baru diperoleh dengan mengurangi tekanan atmosfer dari tekanan absolut hasil perhitungan. Asumsi volume tetap merupakan pendekatan untuk menilai pergeseran pra-isi dan perlu dibedakan dari perubahan keadaan ketika tekanan hidrolik juga mengubah volume gas (Esposito, A. (2009). Fluid Power with Applications (7th ed.). Pearson. ISBN 978-0-13-513690-4.).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Temperatur mutlak T adalah temperatur yang dinyatakan dalam kelvin, dengan T(K) = T(°C) + 273,15. Untuk massa gas dan volume tetap, p_abs/T bernilai konstan, dengan p_abs dalam Pa absolut; tekanan ukur adalah p_abs dikurangi tekanan atmosfer.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>p₂,abs = p₁,abs(T₂/T₁), dengan T₁ dan T₂ dalam K. Prosedur: ubah kedua temperatur ke K, pastikan volume dan massa gas diasumsikan tetap, hitung tekanan absolut baru, lalu kurangi tekanan atmosfer untuk memperoleh tekanan ukur.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tekanan nitrogen adalah 10.000.000 Pa absolut pada 20 °C, atau T₁ = 293,15 K. Pada 120 °C, T₂ = 393,15 K. p₂,abs = 10.000.000 × (393,15/293,15) = sekitar 13.411.223 Pa absolut. Jika tekanan atmosfer 101.325 Pa, tekanan ukurnya sekitar 13.309.898 Pa. Latihan: Tekanan nitrogen 8.000.000 Pa absolut pada 15 °C. Dengan volume tetap, hitung tekanan absolutnya pada 45 °C; gunakan T₁ = 288,15 K dan T₂ = 318,15 K.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan mengasumsikan gas ideal, massa gas tetap, dan volume gas tetap; asumsi tersebut tidak mencakup pemampatan gas akibat perubahan tekanan hidrolik. Perilaku termal rinci, karakteristik material, dan batas operasi khusus tetap mengikuti data pabrikan.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya adalah konversi suhu Celsius ke kelvin serta pemahaman tekanan absolut dari Subbab A dan C. Hasilnya membantu mengevaluasi tekanan pra-isi yang ditentukan pada Subbab C dalam rentang temperatur operasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum adalah memakai angka suhu Celsius langsung sebagai rasio, misalnya membagi 120 dengan 20, atau melaporkan tekanan absolut sebagai tekanan ukur. Konversikan suhu ke kelvin dan nyatakan jenis tekanan pada setiap hasil.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Jenis Konstruksi Akumulator: Bladder, Piston, dan Diaphragm</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas konstruksi, karakteristik, batas rasio kompresi, dan pemilihan akumulator tipe bladder, piston, serta diaphragm. Pembahasan diarahkan pada fungsi penyimpanan energi dan peredaman denyutan dalam unit tenaga hidrolik, termasuk pengaruh laju alir, siklus kerja, dan orientasi pemasangan. Perancangan internal pompa, katup proporsional atau servo, serta aktuator dibahas dalam buku lain.</p>
  <details>
  <summary><h3>A. Konstruksi, kelebihan, dan keterbatasan akumulator tipe kandung kemih (bladder)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan tabung bertekanan, kandung elastomer, katup gas, dan port minyak pada akumulator bladder. Fokusnya mencakup respons, pemisahan gas dari minyak, serta keterbatasan akibat material dan kondisi operasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu mengidentifikasi komponen utama akumulator bladder dan menjelaskan fungsi tiap komponen. Peserta didik mampu menghitung volume minyak yang dapat diterima dari perubahan volume gas pada kondisi yang ditentukan.</p>
  <h4>Poin bahasan</h4>
  <p>Akumulator bladder terdiri atas bejana, kandung elastomer, katup pengisian gas, dan port hidrolik; kandung memisahkan gas dari minyak. Pemisahan ini mengurangi kontak langsung gas dengan minyak dan mendukung respons cepat terhadap perubahan tekanan (Esposito, A. (2009). Fluid Power with Applications (7th ed.). Pearson. ISBN 978-0-13-513690-4.). Bentuk kandung membatasi penggunaan pada rentang rasio kompresi dan kondisi suhu yang diizinkan pabrikan. Pemeriksaan kondisi elastomer, tekanan pengisian awal, dan orientasi pemasangan diperlukan untuk membantu mencegah kerusakan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Akumulator bladder adalah bejana bertekanan dengan elemen pemisah gas-minyak berupa kandung elastomer. V_g menyatakan volume gas dalam liter, V_o volume minyak yang masuk dalam liter, p tekanan absolut dalam bar, dan n eksponen politropik tanpa satuan; keadaan awal dan akhir dinyatakan dengan subskrip 1 dan 2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk perubahan keadaan gas, gunakan p₁V₁ⁿ = p₂V₂ⁿ dengan tekanan absolut dan n tanpa satuan. Volume minyak yang masuk adalah ΔV_o = V₁ − V₂. Langkah kerja: samakan satuan tekanan, tentukan n sesuai asumsi proses, hitung V₂ = V₁(p₁/p₂)^(1/n), lalu hitung ΔV_o.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: gas berawal pada p₁ = 100 bar absolut dan V₁ = 8,0 L, lalu dikompresi secara isotermal ke p₂ = 200 bar absolut, sehingga n = 1. V₂ = 8,0 × (100/200) = 4,0 L; minyak yang masuk, ΔV_o = 8,0 − 4,0 = 4,0 L. Latihan: bladder berisi gas 6,0 L pada 80 bar absolut dikompresi secara isotermal hingga 160 bar absolut; hitung volume akhir gas dan volume minyak yang masuk.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan mengasumsikan gas mengikuti proses politropik ideal dan tidak memperhitungkan perubahan suhu, kebocoran, atau deformasi bejana. Pemilihan bahan elastomer dan batas tekanan maupun suhu akhir harus mengikuti spesifikasi pabrikan.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya adalah pemahaman tekanan absolut, volume, dan hukum gas politropik. Karakter pemisah fleksibel pada tipe ini menjadi pembanding untuk konstruksi piston pada subbab B dan diaphragm pada subbab C.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum adalah memakai tekanan ukur langsung dalam hukum gas; gunakan tekanan absolut pada kedua keadaan. Jangan menyamakan volume gas akhir dengan volume minyak yang masuk: volume minyak yang diterima adalah selisih volume gas awal dan akhir.</p>
  </details>
  <details>
  <summary><h3>B. Konstruksi, kapasitas volume, dan keandalan akumulator tipe piston</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas tabung, piston bergerak, segel, ruang gas, dan ruang minyak pada akumulator piston. Pembahasan menautkan kapasitas efektif dengan langkah piston serta meninjau faktor keandalan, termasuk gesekan dan kondisi segel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu menjelaskan cara piston memisahkan gas dan minyak serta mengenali pengaruh segel terhadap operasi. Peserta didik mampu menghitung volume kerja geometris dari luas penampang dan langkah piston.</p>
  <h4>Poin bahasan</h4>
  <p>Piston bergerak di dalam tabung untuk memisahkan ruang gas dan ruang minyak, sedangkan segel membatasi kebocoran lintas ruang. Kapasitas efektif dipengaruhi luas penampang dan langkah yang tersedia, bukan hanya volume total bejana (Parr, A. (2011). Hydraulics and Pneumatics: A Technician's and Engineer's Guide (3rd ed.). Butterworth-Heinemann. ISBN 978-0-08-096674-8.). Konstruksi ini dapat menyediakan volume kerja besar, tetapi gesekan segel dan kontaminasi dapat mengganggu gerak piston. Keandalan dijaga dengan pemilihan segel yang sesuai, minyak bersih, serta pemeriksaan kebocoran dan gerak.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Akumulator piston adalah bejana yang memisahkan gas dan minyak dengan piston geser. A adalah luas efektif piston dalam m², L langkah kerja dalam m, dan ΔV volume kerja dalam m³; konversinya adalah 1 m³ = 1 000 L.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Volume kerja geometris dihitung dengan ΔV = A × L. Untuk piston bundar, A = πD²/4, dengan D diameter dalam meter. Langkah kerja: ubah diameter dan langkah ke meter, hitung luas penampang, kalikan dengan langkah, lalu konversi m³ ke liter.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: diameter piston D = 0,10 m dan langkah L = 0,80 m. A = π × (0,10)²/4 = 0,007854 m²; ΔV = 0,007854 × 0,80 = 0,006283 m³ = 6,283 L. Latihan: piston berdiameter 0,12 m memiliki langkah 0,60 m; hitung luas penampang dalam m² dan volume kerja dalam liter.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan kapasitas ini menganggap penampang silindris seragam dan langkah penuh dapat digunakan, sehingga tidak memasukkan volume mati maupun batas langkah operasional. Perancangan detail segel dan mekanisme piston berada di luar pembahasan subbab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya adalah pemahaman luas lingkaran, volume, dan konversi satuan SI. Hasil perhitungan kapasitas dapat dibandingkan dengan kemampuan respons tipe diaphragm pada subbab C.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum adalah memakai diameter sebagai jari-jari dalam rumus luas; gunakan D²/4 atau jari-jari D/2. Periksa pula konversi m³ ke liter agar hasil tidak keliru dengan faktor 1 000.</p>
  </details>
  <details>
  <summary><h3>C. Konstruksi kompak dan respons cepat akumulator tipe diafragma (diaphragm)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan bejana kompak yang membagi ruang gas dan minyak dengan diafragma fleksibel. Fokusnya adalah kesesuaian tipe ini untuk volume relatif kecil, perubahan tekanan cepat, dan tugas peredaman denyutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu membedakan fungsi diafragma dari kandung bladder dan piston. Peserta didik mampu menghitung volume minyak yang diterima dari data volume gas dan rasio kompresi yang diberikan.</p>
  <h4>Poin bahasan</h4>
  <p>Akumulator diaphragm memakai membran fleksibel sebagai pemisah antara gas dan minyak di dalam bejana kompak. Massa pemisah yang kecil mendukung respons cepat terhadap perubahan tekanan, sehingga tipe ini sesuai untuk kebutuhan volume relatif kecil dan peredaman denyutan (Esposito, A. (2009). Fluid Power with Applications (7th ed.). Pearson. ISBN 978-0-13-513690-4.). Gerak diafragma dibatasi bentuk bejana dan karakter material, sehingga kapasitas serta rentang tekanannya harus sesuai spesifikasi pabrikan. Pemeriksaan kompatibilitas material terhadap minyak dan kondisi operasi membantu menjaga umur pakai.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Akumulator diaphragm adalah akumulator yang memisahkan gas dan minyak menggunakan diafragma fleksibel. V₁ dan V₂ adalah volume gas awal dan akhir dalam liter, sedangkan r adalah rasio kompresi tanpa satuan, didefinisikan sebagai V₁/V₂.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dengan rasio kompresi r = V₁/V₂, volume gas akhir adalah V₂ = V₁/r. Volume minyak yang masuk adalah ΔV_o = V₁ − V₂. Langkah kerja: tentukan V₁ dan r, hitung V₂, lalu kurangkan V₂ dari V₁ untuk memperoleh volume minyak yang diterima.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: diafragma memiliki volume gas awal V₁ = 1,2 L dan bekerja pada rasio kompresi r = 3. V₂ = 1,2/3 = 0,4 L; volume minyak yang masuk adalah ΔV_o = 1,2 − 0,4 = 0,8 L. Latihan: akumulator diaphragm memiliki V₁ = 0,9 L dan rasio kompresi r = 2,5; hitung V₂ dan volume minyak yang diterima.</p>
  <h4>Batas Cakupan</h4>
  <p>Rasio pada contoh merupakan data asumsi, bukan batas universal untuk semua produk diaphragm. Kapasitas aktual, tekanan kerja, dan batas deformasi diafragma harus diperiksa pada dokumentasi pabrikan.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya adalah pemahaman volume dan rasio tanpa satuan. Karakter ukuran dan respons tipe ini menjadi masukan untuk perbandingan rasio kompresi pada subbab D.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum adalah menghitung volume minyak sebagai V₁/r; nilai tersebut adalah volume gas akhir. Volume minyak yang masuk diperoleh dengan mengurangkan volume gas akhir dari volume gas awal.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan rasio kompresi maksimum yang diizinkan pada masing-masing tipe</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membandingkan rasio kompresi gas yang diizinkan untuk bladder, piston, dan diaphragm. Peserta didik diarahkan membedakan nilai panduan yang lazim dari batas resmi produk serta menghitung dampak rasio terhadap volume gas dan minyak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu mendefinisikan rasio kompresi dan menggunakannya untuk membandingkan kapasitas minyak pada volume gas awal yang sama. Peserta didik mampu mengidentifikasi bahwa batas akhir harus diverifikasi terhadap spesifikasi pabrikan.</p>
  <h4>Poin bahasan</h4>
  <p>Rasio kompresi gas didefinisikan sebagai volume gas awal dibagi volume gas pada tekanan maksimum yang ditetapkan. Nilai maksimum berbeda menurut desain, material, dan pabrikan, sehingga angka panduan tidak boleh diperlakukan sebagai batas universal (Parr, A. (2011). Hydraulics and Pneumatics: A Technician's and Engineer's Guide (3rd ed.). Butterworth-Heinemann. ISBN 978-0-08-096674-8.). Untuk perbandingan ilustratif saja, dapat digunakan rasio 4:1 untuk bladder, 10:1 untuk piston, dan 4:1 untuk diaphragm. Penentuan rasio operasi wajib mempertimbangkan tekanan awal, tekanan maksimum, suhu, dan batas produk.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio kompresi r adalah perbandingan volume gas awal V₁ terhadap volume gas pada keadaan akhir V₂, yaitu r = V₁/V₂. V₁ dan V₂ dinyatakan dalam satuan volume yang sama; r tidak memiliki satuan dan harus dibedakan dari rasio tekanan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan r = V₁/V₂ sehingga V₂ = V₁/r dan ΔV_o = V₁ − V₂. Langkah kerja: pilih rasio yang diizinkan untuk produk, tentukan volume awal, hitung volume akhir gas, lalu hitung volume minyak yang diterima; verifikasi rasio terhadap data pabrikan sebelum penerapan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh ilustratif: untuk V₁ = 8,0 L, rasio bladder 4:1 menghasilkan V₂ = 8,0/4 = 2,0 L dan ΔV_o = 6,0 L. Pada asumsi volume awal sama, rasio piston 10:1 menghasilkan V₂ = 0,8 L dan ΔV_o = 7,2 L; angka ini bukan pengganti batas produk. Latihan: dengan V₁ = 5,0 L dan rasio 4:1, hitung V₂ serta ΔV_o.</p>
  <h4>Batas Cakupan</h4>
  <p>Rasio 4:1 dan 10:1 dalam contoh hanya untuk ilustrasi perbandingan, bukan rekomendasi desain atau nilai yang berlaku universal. Batas tekanan, rasio, suhu, dan orientasi aktual ditetapkan berdasarkan data pabrikan dan kondisi sistem.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya adalah pemahaman volume gas, rasio, dan tekanan absolut. Hasil perbandingan menjadi dasar pemilihan tipe menurut laju alir, frekuensi siklus, dan orientasi pada subbab E.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum adalah menafsirkan rasio volume sebagai rasio tekanan atau menganggap nilai contoh berlaku untuk semua produk. Definisikan r sebagai V₁/V₂ dan verifikasi batas aktual pada lembar data pabrikan.</p>
  </details>
  <details>
  <summary><h3>E. Pertimbangan pemilihan konstruksi berdasarkan laju alir, siklus, dan orientasi pasang</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menghubungkan tipe akumulator dengan kebutuhan aliran, frekuensi pengisian dan pelepasan, serta orientasi pemasangan yang diizinkan. Pembahasan menekankan pemeriksaan kebutuhan volume, respons, dan petunjuk pabrikan sebelum menentukan konstruksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu memilih tipe akumulator awal berdasarkan laju alir, siklus kerja, dan batas orientasi pemasangan. Peserta didik mampu menghitung volume yang diperlukan untuk laju alir dan durasi pelepasan yang ditetapkan.</p>
  <h4>Poin bahasan</h4>
  <p>Pemilihan tipe mempertimbangkan volume minyak yang harus disuplai, laju alir, frekuensi perubahan tekanan, dan respons yang dibutuhkan. Bladder dan diaphragm dapat dipertimbangkan untuk respons cepat, sedangkan piston dapat dipertimbangkan saat kebutuhan volume kerja besar, dengan tetap memeriksa batas produk (Esposito, A. (2009). Fluid Power with Applications (7th ed.). Pearson. ISBN 978-0-13-513690-4.). Orientasi pemasangan tidak boleh ditentukan hanya dari tipe, karena petunjuk produk dan konfigurasi port dapat menetapkan posisi tertentu. Siklus berulang juga menuntut pemeriksaan kapasitas, panas, kompatibilitas material, serta kondisi pemisah gas-minyak.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Q adalah laju alir dalam L/min, t adalah durasi suplai dalam menit, dan V_d adalah volume minyak yang diperlukan dalam liter. N adalah jumlah siklus dalam periode yang dinyatakan; laju alir dan durasi harus merujuk pada interval operasi yang sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk suplai konstan, hitung kebutuhan volume dengan V_d = Q × t. Jika laju alir dinyatakan dalam L/min dan durasi dalam detik, gunakan V_d = Q × t/60. Langkah kerja: tentukan debit dan durasi pelepasan, hitung volume kebutuhan, pilih konstruksi yang memenuhi kapasitas dan siklus, lalu pastikan orientasi serta batas operasi sesuai dokumentasi pabrikan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sistem memerlukan Q = 24 L/min selama t = 5 s. V_d = 24 × 5/60 = 2 L. Akumulator yang dipilih perlu menyediakan sedikitnya 2 L minyak efektif pada rentang tekanan operasi, dengan cadangan dan batas produk diperiksa terpisah. Latihan: sistem memerlukan Q = 18 L/min selama 8 s; hitung volume minyak yang diperlukan dalam liter.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan menganggap laju alir konstan selama durasi suplai dan tidak memasukkan cadangan, kebocoran, perubahan tekanan, atau efisiensi volumetrik. Penetapan ukuran akhir, orientasi, tekanan pengisian, dan verifikasi siklus harus mengikuti spesifikasi produk serta kebutuhan sistem.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya adalah pemahaman laju alir, waktu, volume, serta karakteristik tiga konstruksi pada subbab A sampai D. Pertimbangan pemilihan ini melengkapi pembahasan komponen unit tenaga hidrolik tanpa masuk ke perancangan internal pompa, katup, atau aktuator.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum adalah mengalikan laju alir dalam L/min langsung dengan waktu dalam detik; bagi hasil perkalian dengan 60 untuk mengonversi detik ke menit. Jangan memilih orientasi hanya berdasarkan kebiasaan: periksa ketentuan pabrikan untuk model yang digunakan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Fungsi dan Penentuan Ukuran Akumulator untuk Penyimpanan Energi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas fungsi akumulator dan penentuan kapasitasnya untuk memasok volume darurat, membantu aliran puncak, mengompensasi kebocoran, menjaga tekanan, serta menerima ekspansi termal. Perhitungan menggunakan model gas politropik dan tekanan absolut, dilanjutkan pemilihan ukuran katalog serta evaluasi energi. Pembahasan terbatas pada akumulator dan interaksinya dengan unit tenaga hidrolik, bukan perancangan internal pompa, katup, atau aktuator.</p>
  <details>
  <summary><h3>A. Perhitungan volume total akumulator V₀ untuk pemasokan volume darurat ΔV</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan hubungan antara volume nominal akumulator, tekanan pramuat gas, dan volume fluida yang dapat dikeluarkan dalam keadaan darurat. Perhitungan membedakan tekanan absolut dari tekanan ukur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung volume nominal akumulator dari kebutuhan volume darurat dan batas tekanan kerja. Pembaca juga dapat memeriksa apakah pramuat gas dan rentang tekanan sesuai dengan asumsi model.</p>
  <h4>Poin bahasan</h4>
  <p>Gas dalam akumulator dimodelkan mengikuti hubungan politropik, dengan eksponen n yang mewakili kondisi pertukaran panas selama proses. Volume fluida yang tersedia diperoleh dari selisih volume gas pada tekanan minimum penyaluran dan tekanan maksimum pengisian, dengan tekanan dinyatakan sebagai tekanan absolut. Tekanan pramuat harus lebih rendah daripada tekanan minimum operasi agar fluida dapat tersimpan dan dikeluarkan sesuai rentang yang dihitung. Pemilihan n dan prosedur pengisian mengikuti kondisi layanan serta petunjuk pabrikan (Esposito, A. (2009). Fluid Power with Applications (7th ed.). Pearson. ISBN 978-0-13-513690-4).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>V₀ adalah volume nominal gas akumulator sebelum pengisian fluida, dalam m³ atau L; ΔV adalah volume fluida yang dapat dipasok, dalam m³ atau L; p₀ adalah tekanan pramuat gas, pmin tekanan minimum penyaluran, dan pmax tekanan maksimum pengisian, semuanya dalam Pa absolut atau MPa absolut; n adalah eksponen politropik tak berdimensi. Domain perhitungan adalah 0 &lt; p₀ &lt; pmin &lt; pmax dan n &gt; 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan p₁V₁ⁿ = p₂V₂ⁿ. Untuk tekanan pmin dan pmax, volume gas masing-masing adalah Vg,min = V₀(p₀/pmin)^(1/n) dan Vg,max = V₀(p₀/pmax)^(1/n). Maka ΔV = V₀[(p₀/pmin)^(1/n) − (p₀/pmax)^(1/n)] dan V₀ = ΔV ÷ [(p₀/pmin)^(1/n) − (p₀/pmax)^(1/n)]. Prosedur: ubah semua tekanan menjadi absolut, tentukan n dan ΔV, hitung faktor dalam kurung, lalu bagi ΔV dengan faktor tersebut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: diperlukan ΔV = 0,002 m³, p₀ = 9 MPa absolut, pmin = 10 MPa absolut, pmax = 20 MPa absolut, dan n = 1,4. Faktor = (9/10)^(1/1,4) − (9/20)^(1/1,4) ≈ 0,927 − 0,565 = 0,362; V₀ = 0,002/0,362 = 0,00552 m³ atau 5,52 L. Latihan: hitung V₀ untuk ΔV = 0,0015 m³, p₀ = 8 MPa absolut, pmin = 10 MPa absolut, pmax = 16 MPa absolut, dan n = 1,4.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan menganggap gas mengikuti model politropik dan tidak memasukkan variasi suhu, kehilangan tekanan pada saluran, maupun toleransi manufaktur. Penentuan kekuatan bejana dan sertifikasi keselamatan diserahkan kepada standar serta dokumentasi pabrikan.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya adalah pemahaman tekanan absolut, volume, dan hubungan politropik gas. Hasil perhitungan menjadi dasar pembahasan bantuan aliran puncak pada subbab B.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum adalah memasukkan tekanan ukur langsung ke persamaan gas; hal itu mengubah rasio tekanan dan menghasilkan ukuran keliru. Konversikan setiap tekanan ke absolut dengan menambahkan tekanan atmosfer sebelum menghitung.</p>
  </details>
  <details>
  <summary><h3>B. Pemanfaatan akumulator sebagai daya bantu puncak (peak-flow supplement)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas penggunaan akumulator untuk menutup selisih antara kebutuhan aliran sesaat dan aliran pompa. Kapasitas ditentukan dari besar selisih aliran, lama kejadian, dan rentang tekanan yang diizinkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung volume fluida tambahan untuk suatu kejadian aliran puncak dan mengubahnya menjadi kebutuhan volume nominal akumulator. Pembaca dapat membedakan aliran puncak sesaat dari kebutuhan aliran rata-rata.</p>
  <h4>Poin bahasan</h4>
  <p>Akumulator dapat memasok kekurangan aliran ketika kebutuhan aktuator sementara melampaui keluaran pompa. Volume tambahan dihitung dengan mengintegralkan selisih aliran kebutuhan dan aliran pompa selama kejadian; untuk selisih konstan, volume sama dengan selisih aliran dikalikan durasi. Tekanan pada awal dan akhir pelepasan menentukan bagian volume nominal yang benar-benar dapat digunakan. Pendekatan ini mendukung analisis sistem tenaga fluida tanpa mengharuskan perubahan rancangan internal pompa (Parr, A. (2011). Hydraulics and Pneumatics: A Technician's and Engineer's Guide (3rd ed.). Butterworth-Heinemann. ISBN 978-0-08-096674-8).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Qk adalah aliran kebutuhan puncak, Qp aliran pompa yang tersedia, dan ΔQ = Qk − Qp adalah kekurangan aliran, dalam m³/s atau L/min; t adalah durasi kejadian, dalam s; ΔV adalah volume tambahan, dalam m³ atau L. Penggunaan sebagai bantuan aliran berlaku ketika Qk &gt; Qp selama interval yang dianalisis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk selisih aliran konstan, ΔV = (Qk − Qp)t. Jika aliran dinyatakan dalam L/min dan waktu dalam s, ΔV dalam L = (ΔQ × t)/60. Masukkan ΔV ke persamaan ukuran V₀ pada subbab A dengan tekanan minimum dan maksimum siklus. Prosedur: tentukan profil aliran, integralkan kekurangan aliran sepanjang durasi, lalu hitung volume nominal dari rentang tekanan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kebutuhan puncak 60 L/min, pompa memasok 36 L/min, dan kejadian berlangsung 5 s. ΔQ = 60 − 36 = 24 L/min; ΔV = 24 × 5/60 = 2 L = 0,002 m³. Dengan p₀ = 9 MPa absolut, pmin = 10 MPa absolut, pmax = 20 MPa absolut, dan n = 1,4, faktor kapasitas ≈ 0,360 sehingga V₀ = 0,002/0,360 ≈ 0,00556 m³ atau 5,52 L. Latihan: kebutuhan 48 L/min, pompa 30 L/min, durasi 8 s; hitung ΔV dalam L dan m³.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan menganggap selisih aliran konstan dan mengabaikan rugi tekanan saluran serta perubahan aliran selama transien. Analisis rinci dinamika pompa, katup, dan aktuator berada di luar cakupan bab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya adalah penghitungan volume tersedia pada subbab A dan pemahaman satuan aliran serta waktu. Metode selisih aliran ini juga digunakan untuk memperkirakan kebutuhan kompensasi kebocoran pada subbab C.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan konkret adalah mengalikan L/min langsung dengan detik tanpa membagi 60, sehingga volume terhitung 60 kali terlalu besar. Samakan satuan waktu dan aliran sebelum mengintegralkan selisih aliran.</p>
  </details>
  <details>
  <summary><h3>C. Penggunaan akumulator untuk kompensasi kebocoran dan menjaga tekanan tahan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan cara akumulator mengganti volume fluida yang hilang akibat kebocoran selama periode tahan dan mempertahankan tekanan dalam batas operasi. Ukuran ditentukan dari laju kebocoran, lama penahanan, dan rentang tekanan yang diperbolehkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat memperkirakan volume pengganti untuk kebocoran selama waktu tahan yang ditentukan. Pembaca dapat menghitung ukuran nominal akumulator berdasarkan volume tersebut serta rentang tekanan yang tersedia.</p>
  <h4>Poin bahasan</h4>
  <p>Pada fase penahanan, akumulator dapat mengganti fluida yang bocor sehingga penurunan tekanan berlangsung lebih lambat. Jika laju kebocoran dianggap tetap, volume pengganti sama dengan laju kebocoran dikalikan waktu tahan. Tekanan awal dan tekanan terendah yang masih dapat diterima menentukan volume fluida yang dapat dilepaskan dari akumulator. Akumulator tidak menghilangkan kebocoran, sehingga sumber kebocoran tetap perlu diperiksa dan diperbaiki (Esposito, A. (2009). Fluid Power with Applications (7th ed.). Pearson. ISBN 978-0-13-513690-4).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Qℓ adalah laju kebocoran, dalam m³/s atau L/min; th adalah waktu tahan, dalam s; ΔVℓ adalah volume fluida pengganti, dalam m³ atau L; pmin adalah tekanan minimum yang masih dapat mempertahankan fungsi, dan pmax tekanan pengisian awal, dalam Pa absolut atau MPa absolut.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk kebocoran konstan, ΔVℓ = Qℓ × th; jika Qℓ dalam L/min dan th dalam s, ΔVℓ dalam L = Qℓ × th/60. Gunakan ΔVℓ sebagai volume pasokan pada persamaan akumulator subbab A, dengan pmin sebagai batas tekanan tahan. Prosedur: ukur atau tetapkan laju kebocoran, tetapkan waktu tahan dan batas tekanan, hitung volume pengganti, lalu tentukan V₀.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Qℓ = 0,12 L/min dan waktu tahan 30 min. ΔVℓ = 0,12 × 30 = 3,6 L = 0,0036 m³. Untuk p₀ = 8 MPa absolut, pmin = 10 MPa absolut, pmax = 16 MPa absolut, dan n = 1,4, faktor = (8/10)^(1/1,4) − (8/16)^(1/1,4) ≈ 0,853 − 0,610 = 0,243; V₀ ≈ 0,0036/0,243 = 0,0148 m³ atau 14,8 L. Latihan: Qℓ = 0,08 L/min selama 45 min; hitung volume pengganti dalam L dan m³.</p>
  <h4>Batas Cakupan</h4>
  <p>Model menganggap laju kebocoran tetap serta tidak memperhitungkan perubahan kebocoran akibat suhu, viskositas, atau tekanan. Diagnosis dan perbaikan komponen bocor berada di luar pembahasan ukuran akumulator.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya adalah konversi aliran dan waktu serta persamaan kapasitas pada subbab A. Subbab D menerapkan gagasan kebutuhan volume pada perubahan volume fluida akibat temperatur, bukan kebocoran.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum adalah menganggap tekanan akan tetap sempurna walaupun terjadi kebocoran dan akumulator berkapasitas terbatas. Tetapkan tekanan minimum yang diizinkan dan hitung volume kebocoran untuk seluruh waktu tahan.</p>
  </details>
  <details>
  <summary><h3>D. Kompensasi ekspansi termal pada sirkuit hidrolik tertutup</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas perubahan volume fluida ketika suhu sirkuit tertutup berubah dan peran akumulator dalam menerima atau memasok volume tersebut. Perkiraan menggunakan koefisien muai volumetrik fluida pada rentang suhu yang relevan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung perkiraan ekspansi volume fluida dari volume awal, koefisien muai volumetrik, dan perubahan suhu. Pembaca dapat menghubungkan volume ekspansi itu dengan kapasitas akumulator yang tersedia.</p>
  <h4>Poin bahasan</h4>
  <p>Pada sirkuit tertutup, kenaikan suhu dapat menaikkan volume fluida dan tekanan apabila tidak tersedia ruang penerima. Perubahan volume fluida diperkirakan dengan ΔV = βVfΔT, dengan β sebagai koefisien muai volumetrik dan Vf sebagai volume fluida awal. Akumulator menyediakan volume penerima untuk ekspansi atau memasok volume ketika fluida menyusut, tetapi kapasitas efektifnya tetap bergantung pada rentang tekanan dan kondisi gas. Perhitungan termal perlu memakai data sifat fluida yang sesuai dengan jenis dan suhu operasi (Parr, A. (2011). Hydraulics and Pneumatics: A Technician's and Engineer's Guide (3rd ed.). Butterworth-Heinemann. ISBN 978-0-08-096674-8).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>ΔV adalah perubahan volume fluida, dalam m³; β adalah koefisien muai volumetrik, dalam K⁻¹; Vf adalah volume fluida awal, dalam m³; ΔT adalah perubahan suhu, dalam K atau °C untuk selisih suhu. Untuk pemuaian, β, Vf, dan ΔT diambil positif ketika suhu naik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan ΔV = β × Vf × ΔT. Prosedur: tentukan volume fluida tertutup, ambil β dari data fluida, hitung perubahan suhu dalam K, lalu hitung ΔV. Bandingkan ΔV dengan volume penerimaan akumulator yang tersedia pada batas tekanan tertinggi; ukuran nominal akumulator ditentukan dengan persamaan gas politropik subbab A.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Vf = 0,080 m³, β = 0,0007 K⁻¹, dan kenaikan suhu ΔT = 30 K. ΔV = 0,0007 × 0,080 × 30 = 0,00168 m³ atau 1,68 L. Akumulator harus memiliki kapasitas penerimaan efektif sekurang-kurangnya sebesar volume ekspansi tersebut pada rentang tekanan yang ditetapkan. Latihan: Vf = 0,050 m³, β = 0,00065 K⁻¹, dan ΔT = 40 K; hitung ΔV dalam m³ dan L.</p>
  <h4>Batas Cakupan</h4>
  <p>Persamaan merupakan pendekatan dengan β konstan dan tidak memodelkan pemuaian pipa, perubahan sifat fluida terhadap suhu, atau pelepasan panas ke lingkungan. Analisis termal terperinci serta penetapan batas tekanan desain dilakukan berdasarkan standar dan data pabrikan.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya adalah pemahaman volume, perubahan suhu, dan koefisien muai volumetrik. Hasil kebutuhan volume termal dapat dipakai dalam pemilihan katalog pada subbab E.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan hitung yang umum adalah memakai β dalam K⁻¹ tetapi memasukkan perubahan suhu dalam skala yang tidak sesuai untuk selisih suhu. Selisih 30 °C sama dengan 30 K, tetapi suhu absolut tidak boleh dipakai sebagai ΔT.</p>
  </details>
  <details>
  <summary><h3>E. Pemilihan ukuran katalog standar di atas nilai perhitungan dengan faktor aman</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas pemilihan ukuran katalog setelah kebutuhan volume nominal hasil perhitungan diperoleh. Faktor aman dan ukuran standar dipertimbangkan bersama batas tekanan, suhu, pramuat, serta ketentuan pabrikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menerapkan faktor aman pada hasil perhitungan kapasitas dan memilih ukuran katalog yang tidak lebih kecil daripada kebutuhan desain. Pembaca dapat memeriksa kembali bahwa volume efektif katalog memenuhi kebutuhan pada rentang tekanan operasi.</p>
  <h4>Poin bahasan</h4>
  <p>Nilai volume nominal hasil perhitungan perlu dibandingkan dengan pilihan ukuran katalog, bukan dibulatkan ke bawah. Faktor aman dapat digunakan untuk mengakomodasi ketidakpastian kebutuhan, toleransi data, dan perubahan kondisi layanan, tetapi nilainya harus memiliki dasar teknik yang jelas. Setelah memilih ukuran standar, kapasitas efektif harus dihitung ulang dengan tekanan pramuat dan batas operasi yang sebenarnya. Verifikasi tekanan maksimum, rentang suhu, jenis fluida, serta metode pemasangan terhadap dokumen pabrikan (Esposito, A. (2009). Fluid Power with Applications (7th ed.). Pearson. ISBN 978-0-13-513690-4).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Vhitung adalah volume nominal hasil perhitungan, Vkebutuhan volume desain setelah faktor aman, dan Vkatalog volume nominal pilihan katalog, semuanya dalam m³ atau L; FS adalah faktor aman tak berdimensi. Untuk pemilihan dasar, FS ≥ 1 dan Vkatalog ≥ Vkebutuhan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung Vkebutuhan = FS × Vhitung. Pilih ukuran standar terkecil yang memenuhi Vkatalog ≥ Vkebutuhan, kemudian verifikasi volume efektif ΔVefektif = Vkatalog[(p₀/pmin)^(1/n) − (p₀/pmax)^(1/n)] ≥ kebutuhan volume. Prosedur: tetapkan FS yang dapat dibenarkan, hitung Vkebutuhan, pilih ukuran katalog berikutnya yang memadai, lalu periksa kembali rentang tekanan dan batas pabrikan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Vhitung = 5,52 L dan FS = 1,25. Vkebutuhan = 1,25 × 5,56 = 6,95 L. Jika katalog menyediakan 6 L dan 10 L, ukuran 6 L tidak memenuhi, sehingga dipilih 10 L; verifikasi berikutnya memastikan kapasitas efektif pada rentang tekanan aktual memenuhi kebutuhan 6,95 L. Latihan: Vhitung = 8,4 L, FS = 1,20, dan katalog menyediakan 8 L, 10 L, serta 12 L; tentukan ukuran minimum yang memenuhi.</p>
  <h4>Batas Cakupan</h4>
  <p>Faktor aman bukan pengganti perhitungan tekanan, pemeriksaan kompatibilitas, atau kepatuhan terhadap ketentuan keselamatan. Spesifikasi bejana, blok pengaman, dan prosedur pemasangan harus mengikuti standar serta katalog pabrikan.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya adalah hasil perhitungan kebutuhan volume dari subbab A sampai D. Pemilihan akhir menjadi masukan untuk evaluasi manfaat daya pada subbab F.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan konkret adalah memilih ukuran katalog 6 L hanya karena mendekati kebutuhan 6,95 L setelah faktor aman. Pilih ukuran yang sama atau lebih besar daripada kebutuhan desain, lalu validasi kapasitas efektifnya.</p>
  </details>
  <details>
  <summary><h3>F. Evaluasi penghematan daya motor pompa melalui bantuan suplai akumulator</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan perbandingan kebutuhan daya pompa dengan dan tanpa bantuan aliran akumulator selama puncak beban. Evaluasi mencakup daya hidrolik, durasi kejadian, dan energi yang dapat dihemat secara teoritis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung daya hidrolik pompa dari tekanan dan aliran serta memperkirakan pengurangan daya saat akumulator memasok sebagian aliran puncak. Pembaca dapat menghitung energi selama durasi kejadian dan menyatakan asumsi efisiensi yang digunakan.</p>
  <h4>Poin bahasan</h4>
  <p>Akumulator dapat mengurangi aliran puncak yang harus disediakan pompa, sehingga daya pompa yang diperlukan pada fase tersebut dapat berkurang. Daya hidrolik dihitung dari hasil kali tekanan dan aliran; daya poros perlu memperhitungkan efisiensi pompa dan penggerak. Penghematan energi selama kejadian diperoleh dari selisih daya masukan dikalikan durasi, sedangkan manfaat sepanjang siklus bergantung pada frekuensi kejadian dan cara akumulator diisi kembali. Perbandingan harus memakai batas sistem dan kondisi operasi yang sama (Parr, A. (2011). Hydraulics and Pneumatics: A Technician's and Engineer's Guide (3rd ed.). Butterworth-Heinemann. ISBN 978-0-08-096674-8).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pₕ adalah daya hidrolik dalam W, p tekanan dalam Pa, Q aliran dalam m³/s, η efisiensi total pompa dan penggerak sebagai bilangan antara 0 dan 1, dan E energi dalam J. ΔP adalah selisih daya masukan sebelum dan sesudah bantuan akumulator.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan Pₕ = pQ dan Pmasuk = Pₕ/η. Energi yang dihemat selama durasi t adalah ΔE = (Pmasuk,tanpa − Pmasuk,dengan)t. Jika akumulator menurunkan aliran pompa dari Qk menjadi Qp pada tekanan sama, ΔPmasuk = p(Qk − Qp)/η. Prosedur: gunakan tekanan dalam Pa dan aliran dalam m³/s, hitung daya pada kedua kondisi, lalu kalikan selisih daya dengan durasi dalam s.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tekanan p = 12 MPa, kebutuhan aliran tanpa bantuan 0,001 m³/s, aliran pompa dengan bantuan 0,0006 m³/s, efisiensi total η = 0,80, dan durasi puncak 10 s. Selisih aliran = 0,0004 m³/s; pengurangan daya masukan = 12.000.000 × 0,0004/0,80 = 6.000 W atau 6 kW. Energi yang dihemat selama kejadian = 6.000 × 10 = 60.000 J atau 60 kJ. Latihan: p = 10 MPa, aliran tanpa bantuan 0,0008 m³/s, aliran pompa dengan bantuan 0,0005 m³/s, η = 0,75, dan durasi 12 s; hitung pengurangan daya masukan dan energi.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan daya adalah perkiraan pada tekanan dan aliran yang dianggap tetap, serta tidak mencakup rugi saluran, efisiensi perubahan sepanjang beban, atau energi untuk mengisi ulang akumulator. Penentuan ukuran motor, strategi kendali, dan rancangan pompa dibahas pada bagian atau buku lain dalam rumpun ini.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya adalah volume bantuan aliran pada subbab B dan ukuran akumulator terpilih pada subbab E. Hasilnya dapat digunakan sebagai dasar perbandingan konsumsi energi unit tenaga hidrolik.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum adalah menyamakan daya hidrolik dengan daya masukan motor tanpa memperhitungkan efisiensi. Gunakan Pmasuk = Pₕ/η dan pastikan tekanan serta aliran dikonversi ke Pa dan m³/s sebelum menghitung.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Akumulator sebagai Peredam Denyutan (Pulsation Dampener) dan Kejut</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penggunaan akumulator untuk meredam denyutan tekanan dan kejut pada sistem hidrolik, mulai dari sumber gangguan, penempatan, rasio pra-isi, evaluasi kinerja, hingga integrasi orifis. Pembahasan berfokus pada prinsip pemilihan dan evaluasi aplikasi, bukan perancangan internal pompa, katup proporsional atau servo, maupun aktuator, yang dibahas dalam buku lain.</p>
  <details>
  <summary><h3>A. Asal denyutan tekanan (pressure ripple) pompa perpindahan positif dan katup</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan bagaimana siklus pemompaan dan perubahan aliran pada katup menghasilkan variasi tekanan periodik maupun transien. Perhatian diberikan pada karakteristik frekuensi dan amplitudo gangguan yang menjadi dasar pemilihan lokasi serta respons akumulator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat membedakan denyutan periodik dari lonjakan tekanan transien dan mengidentifikasi sumbernya pada rangkaian hidrolik. Pembaca juga dapat menghitung frekuensi dasar denyutan dari jumlah kejadian aliran dan kecepatan putar.</p>
  <h4>Poin bahasan</h4>
  <p>Pompa perpindahan positif dapat menghasilkan denyutan karena aliran keluar berubah mengikuti siklus elemen pemindah, jumlah ruang pemompaan, dan kecepatan putar; denyutan tersebut merambat sebagai gelombang tekanan dalam fluida dan pipa. Katup dapat memicu perubahan tekanan ketika bukaan atau arah aliran berubah cepat, terutama saat aliran dibatasi atau dihentikan. Frekuensi kejadian dasar pompa dapat diperkirakan dari jumlah kejadian pemompaan per putaran dikalikan putaran per detik, tetapi harmonik dan resonansi jaringan dapat menghasilkan komponen frekuensi tambahan. Pengukuran tekanan terhadap waktu pada lokasi yang relevan diperlukan untuk membedakan amplitudo denyutan dari tekanan rata-rata dan lonjakan sesaat (Esposito, A. (2009). Fluid Power with Applications (7th ed.). Pearson. ISBN 978-0-13-513690-4).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Denyutan tekanan adalah variasi tekanan berulang terhadap waktu di sekitar tekanan rata-rata, dinyatakan dengan p(t) dalam Pa atau bar. Amplitudo puncak adalah selisih tekanan puncak dan tekanan rata-rata, dalam Pa; frekuensi f dinyatakan dalam Hz, kecepatan putar N dalam putaran per menit, dan jumlah kejadian pemompaan z dalam kejadian per putaran. Tekanan absolut p_abs memenuhi p_abs ≥ 0; tekanan ukur adalah tekanan relatif terhadap atmosfer.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Frekuensi putaran: f_r = N/60. Perkiraan frekuensi dasar kejadian pompa: f_d = zf_r = zN/60. Prosedur: tentukan N dan z dari data mesin, hitung f_d, lalu bandingkan dengan spektrum hasil pengukuran tekanan; catat tekanan rata-rata, puncak, lembah, serta frekuensi dominan secara terpisah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pompa menghasilkan 10 kejadian pemompaan per putaran pada 1.500 putaran/menit. Frekuensi putaran f_r = 1.500/60 = 25 Hz. Frekuensi dasar denyutan f_d = 10 × 25 = 250 Hz. Latihan: Sebuah pompa memiliki 8 kejadian pemompaan per putaran dan berputar pada 1.800 putaran/menit. Hitung frekuensi dasar denyutannya dalam Hz.</p>
  <h4>Batas Cakupan</h4>
  <p>Perkiraan frekuensi dasar tidak menggantikan pengukuran spektrum dan tidak memprediksi amplitudo tekanan tanpa data sistem. Perancangan internal pompa serta karakteristik rinci katup proporsional atau servo berada di luar cakupan bab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya adalah pemahaman tekanan, debit, kecepatan putar, dan pembacaan grafik tekanan terhadap waktu. Identifikasi sumber dan frekuensi gangguan menjadi masukan untuk penempatan akumulator pada Subbab B.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menyamakan frekuensi putaran dengan frekuensi denyutan tanpa memperhitungkan jumlah kejadian pemompaan per putaran. Hindari kekeliruan dengan menghitung f_r terlebih dahulu, lalu mengalikannya dengan z dan memeriksa hasil terhadap data ukur.</p>
  </details>
  <details>
  <summary><h3>B. Posisi pemasangan akumulator agar efektif meredam gelombang kejut palu fluida</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas hubungan lokasi akumulator dengan sumber gangguan, panjang pipa, dan rambatan gelombang tekanan. Penempatan dekat sumber kejut atau titik yang memerlukan perlindungan dievaluasi dengan mempertimbangkan respons dinamis dan keselamatan pemasangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menentukan lokasi awal pemasangan akumulator berdasarkan sumber transien dan jalur rambatan gelombang. Pembaca dapat menghitung waktu rambat bolak-balik pada pipa untuk menilai skala waktu respons yang diperlukan.</p>
  <h4>Poin bahasan</h4>
  <p>Gelombang kejut palu fluida terbentuk ketika kecepatan aliran berubah cepat, misalnya akibat penutupan katup, sehingga perubahan tekanan merambat sepanjang pipa. Akumulator umumnya ditempatkan sedekat mungkin dengan sumber transien atau titik yang hendak dilindungi, dengan sambungan yang tidak menambahkan hambatan berlebihan. Waktu rambat sepanjang pipa bergantung pada panjang jalur dan kecepatan gelombang efektif, yang dipengaruhi sifat fluida serta elastisitas pipa. Penempatan akhir perlu memperhitungkan penyangga, akses pemeliharaan, tekanan kerja, dan petunjuk keselamatan produsen (Parr, A. (2011). Hydraulics and Pneumatics: A Technician's and Engineer's Guide (3rd ed.). Butterworth-Heinemann. ISBN 978-0-08-096674-8).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Gelombang kejut adalah perubahan tekanan transien yang merambat melalui fluida dan dinding saluran. Panjang jalur rambat L dinyatakan dalam m, kecepatan gelombang efektif a dalam m/s, dan waktu rambat satu arah t dalam s. Tekanan p dinyatakan dalam Pa atau bar; jarak pemasangan diukur sepanjang jalur aliran, bukan sebagai jarak lurus antarkomponen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Waktu rambat satu arah: t = L/a. Waktu rambat bolak-balik: t_b = 2L/a. Prosedur: ukur panjang jalur L dari sumber ke titik pantul atau titik perlindungan, tetapkan a dari data fluida dan pipa, hitung t atau t_b, lalu bandingkan skala waktunya dengan waktu penutupan katup dan respons akumulator.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: panjang pipa dari katup ke titik pantul adalah 8 m dan kecepatan gelombang efektif 1.000 m/s. Waktu satu arah t = 8/1.000 = 0,008 s atau 8 ms. Waktu bolak-balik t_b = 2 × 8/1.000 = 0,016 s atau 16 ms. Latihan: Jalur pipa sepanjang 12 m memiliki kecepatan gelombang efektif 800 m/s. Hitung waktu rambat satu arah dan bolak-balik.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan waktu rambat merupakan pendekatan dan tidak menentukan besarnya lonjakan tekanan tanpa data perubahan kecepatan aliran serta sifat sistem. Analisis rinci transien jaringan dan desain mekanis penyangga pipa memerlukan kajian tersendiri.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya adalah pemahaman sumber transien pada Subbab A serta pengukuran panjang dan karakteristik pipa. Lokasi yang ditentukan menjadi dasar pemilihan pra-isi dan kapasitas kerja pada Subbab C.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menempatkan akumulator jauh dari titik gangguan tanpa menilai hambatan dan waktu rambat. Gunakan panjang jalur aktual, bukan jarak lurus, dan verifikasi lokasi terhadap kondisi mekanis serta rekomendasi produsen.</p>
  </details>
  <details>
  <summary><h3>C. Prinsip penentuan rasio tekanan pra-isi khusus aplikasi peredaman denyutan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas hubungan tekanan pra-isi gas dengan tekanan kerja minimum dan respons akumulator untuk peredaman denyutan. Perhitungan membedakan tekanan absolut pada hukum gas dari tekanan ukur yang lazim ditampilkan manometer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung rasio pra-isi terhadap tekanan minimum kerja dan mengonversi tekanan ukur menjadi tekanan absolut sebelum menerapkan hukum politropik. Pembaca dapat menjelaskan mengapa pra-isi perlu diverifikasi terhadap jenis akumulator dan petunjuk produsen.</p>
  <h4>Poin bahasan</h4>
  <p>Pra-isi menentukan kondisi awal gas di dalam akumulator dan memengaruhi kemampuan elemen gas menerima perubahan volume akibat denyutan. Untuk aplikasi peredaman, rasio pra-isi dipilih dengan mempertimbangkan tekanan minimum operasi, amplitudo gangguan, frekuensi, konstruksi akumulator, dan batas produsen; tidak ada satu rasio universal untuk semua sistem. Hukum gas harus memakai tekanan absolut, sehingga tekanan ukur dikonversi dengan menambahkan tekanan atmosfer setempat. Nilai awal sekitar 0,6 sampai 0,8 kali tekanan minimum absolut dapat dipakai sebagai kisaran penyaringan awal, bukan sebagai pengganti validasi aplikasi atau petunjuk produsen (Esposito, A. (2009). Fluid Power with Applications (7th ed.). Pearson. ISBN 978-0-13-513690-4).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tekanan pra-isi p₀ adalah tekanan gas akumulator sebelum fluida hidrolik mengisi unit, dinyatakan sebagai tekanan absolut atau tekanan ukur secara eksplisit. Rasio pra-isi r₀ = p₀,abs/p_min,abs adalah besaran tak berdimensi. Untuk perhitungan gas, p_abs = p_ukur + p_atm; tekanan dinyatakan dalam Pa atau bar dengan basis yang konsisten.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rasio pra-isi: r₀ = p₀,abs/p_min,abs. Konversi: p_abs = p_ukur + p_atm. Untuk perubahan keadaan gas: p₁V₁ⁿ = p₂V₂ⁿ, dengan tekanan absolut p, volume gas V dalam m³, dan eksponen politropik n tak berdimensi. Prosedur: konversikan tekanan ke absolut, tentukan tekanan minimum operasi, pilih rasio awal sesuai produsen dan aplikasi, hitung pra-isi, lalu verifikasi kondisi operasi dan rentang tekanan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tekanan minimum operasi adalah 100 bar ukur dan tekanan atmosfer diasumsikan 1 bar. Maka p_min,abs = 100 + 1 = 101 bar absolut. Dengan rasio awal r₀ = 0,8, tekanan pra-isi absolut p₀,abs = 0,8 × 101 = 80,8 bar absolut, sehingga tekanan pra-isi ukur = 80,8 − 1 = 79,8 bar ukur. Latihan: Tekanan minimum operasi 80 bar ukur, tekanan atmosfer 1 bar, dan rasio awal yang dipilih 0,7. Hitung tekanan pra-isi dalam bar absolut dan bar ukur.</p>
  <h4>Batas Cakupan</h4>
  <p>Kisaran rasio tersebut hanya panduan penyaringan awal; ketentuan produsen, jenis bladder, piston atau diaphragm, temperatur, frekuensi, dan tekanan aktual tetap harus diperiksa. Pembahasan tidak mencakup desain internal akumulator atau prosedur pengisian gas secara rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya adalah pembedaan tekanan ukur dan absolut serta pemahaman fungsi akumulator. Rasio dan tekanan kerja yang ditetapkan menjadi acuan untuk membandingkan amplitudo tekanan sebelum dan sesudah peredaman pada Subbab D.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan hitung konkret ialah mengalikan rasio dengan 100 bar ukur lalu menyebut hasilnya tekanan absolut, padahal basis tekanannya berbeda. Konversikan kedua tekanan ke absolut terlebih dahulu dan nyatakan basis tekanan pada setiap hasil.</p>
  </details>
  <details>
  <summary><h3>D. Evaluasi penurunan amplitudo tekanan puncak sebelum dan sesudah peredaman</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memberikan metode kuantitatif untuk menilai kinerja akumulator menggunakan rekaman tekanan sebelum dan sesudah pemasangan. Evaluasi membedakan perubahan amplitudo denyutan dari perubahan tekanan rata-rata dan menuntut kondisi pengukuran yang sebanding.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung amplitudo puncak sebelum dan sesudah peredaman serta persentase penurunannya. Pembaca dapat menyusun perbandingan yang sah dengan memastikan lokasi sensor, kondisi operasi, dan cara pengambilan data konsisten.</p>
  <h4>Poin bahasan</h4>
  <p>Amplitudo puncak denyutan dapat dihitung sebagai tekanan puncak dikurangi tekanan rata-rata pada jendela pengukuran yang sama. Penurunan amplitudo dinilai dengan membandingkan nilai sebelum dan sesudah pemasangan, bukan hanya membandingkan tekanan puncak jika tekanan rata-rata operasinya berubah. Sensor, rentang ukur, laju pencuplikan, lokasi pengukuran, debit, dan kondisi katup perlu dijaga konsisten agar hasil dapat dibandingkan. Persentase penurunan yang besar menunjukkan redaman amplitudo yang lebih efektif pada kondisi uji tersebut, tetapi tidak dengan sendirinya membuktikan keamanan semua kondisi transien (Parr, A. (2011). Hydraulics and Pneumatics: A Technician's and Engineer's Guide (3rd ed.). Butterworth-Heinemann. ISBN 978-0-08-096674-8).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tekanan rata-rata p̄ adalah nilai rata-rata tekanan pada jendela waktu yang ditetapkan; tekanan puncak p_max adalah nilai maksimum pada jendela itu. Amplitudo puncak A = p_max − p̄ dinyatakan dalam Pa atau bar. Persentase penurunan amplitudo R dinyatakan dalam persen dan dihitung terhadap amplitudo sebelum peredaman.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>A_sebelum = p_max,sebelum − p̄_sebelum. A_sesudah = p_max,sesudah − p̄_sesudah. R = [(A_sebelum − A_sesudah)/A_sebelum] × 100%. Prosedur: rekam tekanan pada kondisi operasi yang sebanding, tentukan p̄ dan p_max masing-masing, hitung kedua amplitudo, lalu hitung R; jika A_sebelum = 0, persentase penurunan tidak terdefinisi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sebelum peredaman, p̄ = 100 bar dan p_max = 180 bar, sehingga A_sebelum = 180 − 100 = 80 bar. Sesudah peredaman, p̄ = 100 bar dan p_max = 130 bar, sehingga A_sesudah = 130 − 100 = 30 bar. R = [(80 − 30)/80] × 100% = 62,5%. Latihan: Sebelum peredaman p̄ = 90 bar dan p_max = 150 bar; sesudahnya p̄ = 92 bar dan p_max = 122 bar. Hitung kedua amplitudo dan persentase penurunannya.</p>
  <h4>Batas Cakupan</h4>
  <p>Hasil evaluasi berlaku untuk kondisi uji yang dicatat dan tidak menggantikan pemeriksaan batas tekanan komponen atau pengujian transien pada semua kondisi operasi. Analisis statistik lanjutan dan validasi instrumen berada di luar cakupan perhitungan dasar ini.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya adalah pemahaman denyutan pada Subbab A serta penempatan dan pra-isi pada Subbab B dan C. Hasil pengukuran dapat digunakan untuk mengevaluasi kebutuhan orifis pembatas pada Subbab E.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah membandingkan tekanan puncak saja saat tekanan rata-rata sebelum dan sesudah uji berbeda. Hitung amplitudo terhadap rata-rata masing-masing dan pastikan kondisi pengukuran sebanding.</p>
  </details>
  <details>
  <summary><h3>E. Integrasi orifis pembatas untuk mengoptimalkan redaman tanpa menghambat respons</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan fungsi orifis dalam mengatur aliran antara saluran utama dan akumulator serta konsekuensi rugi tekanannya. Pemilihan bukaan diperlakukan sebagai kompromi antara redaman gangguan dan kecepatan respons sistem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat memperkirakan penurunan tekanan pada orifis menggunakan persamaan aliran orifis dan data debit, diameter, massa jenis, serta koefisien debit. Pembaca dapat mengidentifikasi bahwa orifis yang terlalu kecil dapat membatasi respons akumulator dan aliran yang dibutuhkan sistem.</p>
  <h4>Poin bahasan</h4>
  <p>Orifis dapat membatasi aliran menuju atau dari akumulator sehingga mengubah respons dinamis cabang peredam, tetapi juga menimbulkan penurunan tekanan. Untuk aliran tunak yang tak termampatkan, rugi tekanan pendekatan dihitung dari debit, luas orifis, massa jenis, dan koefisien debit. Orifis yang terlalu kecil dapat mengisolasi akumulator pada skala waktu gangguan atau menghambat pemenuhan debit, sedangkan orifis terlalu besar mungkin tidak memberikan pembatasan yang diperlukan. Pemilihan akhir perlu diuji dengan pengukuran tekanan dan respons pada kondisi operasi nyata, serta mempertimbangkan kebersihan fluida dan batas komponen (Esposito, A. (2009). Fluid Power with Applications (7th ed.). Pearson. ISBN 978-0-13-513690-4).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Orifis adalah bukaan pembatas aliran dengan luas penampang A_o dalam m². Debit Q dinyatakan dalam m³/s, massa jenis fluida ρ dalam kg/m³, koefisien debit C_d tak berdimensi, dan penurunan tekanan Δp dalam Pa. Persamaan pendekatan mengasumsikan fluida tak termampatkan dan aliran melalui orifis yang dapat direpresentasikan oleh C_d.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Q = C_d A_o √(2Δp/ρ), sehingga Δp = (ρ/2)[Q/(C_d A_o)]². Untuk lubang bundar, A_o = πd²/4, dengan diameter d dalam m. Prosedur: ubah debit ke m³/s dan diameter ke m, hitung luas, masukkan ρ dan C_d, hitung Δp dalam Pa, lalu bagi 100.000 untuk memperoleh bar; verifikasi respons dan rugi tekanan melalui pengujian.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: debit Q = 6 L/menit = 0,0001 m³/s, diameter orifis d = 2 mm = 0,002 m, C_d = 0,65, dan massa jenis fluida ρ = 850 kg/m³. Luas A_o = π(0,002)²/4 = 0,0000031416 m². Maka Δp = (850/2)[0,0001/(0,65 × 0,0000031416)]² ≈ 1.019.000 Pa ≈ 10,19 bar. Latihan: Gunakan Q = 4 L/menit, d = 2,5 mm, C_d = 0,62, dan ρ = 860 kg/m³. Hitung luas orifis dan penurunan tekanan dalam Pa serta bar.</p>
  <h4>Batas Cakupan</h4>
  <p>Persamaan merupakan perkiraan untuk aliran tunak dan tidak menggambarkan seluruh perilaku transien, pengaruh viskositas, atau perubahan koefisien debit pada semua geometri. Desain rinci katup, respons sistem kendali, dan penetapan ukuran komponen keselamatan diserahkan kepada kajian atau buku terkait.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya adalah kemampuan membaca debit, tekanan, dan hasil pengukuran amplitudo pada Subbab D. Hasil perhitungan orifis perlu dinilai bersama lokasi akumulator pada Subbab B dan diverifikasi melalui uji sistem.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah memasukkan debit dalam L/menit langsung ke persamaan SI atau memakai diameter sebagai luas. Konversikan debit ke m³/s, hitung luas dari diameter, dan periksa satuan hasil sebelum mengubah Pa menjadi bar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Keselamatan Akumulator dan Blok Isolasi-Buang (Safety Block)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas bahaya energi tersimpan pada akumulator, fungsi blok isolasi-buang, pengosongan tekanan oli, pemeriksaan pra-isi nitrogen, pencegahan sumbatan, dan persyaratan keselamatan bejana tekan. Cakupan dibatasi pada praktik keselamatan dan pemeliharaan unit; bab ini tidak merancang akumulator secara rinci atau menggantikan prosedur pabrikan, peraturan setempat, dan pekerjaan personel berwenang.</p>
  <details>
  <summary><h3>A. Risiko ledakan energi tersimpan pada bejana tekan akumulator hidrolik</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan energi yang tersimpan dalam oli bertekanan dan gas pramuat, serta kemungkinan pelepasan energi mendadak akibat kerusakan atau pembongkaran yang keliru. Penekanan diberikan pada isolasi sumber, verifikasi tekanan nol, dan pengendalian area kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi sedikitnya tiga bahaya energi tersimpan pada akumulator dan menghitung energi hidrolik ideal dari data tekanan dan volume. Pembaca juga mampu menyebutkan langkah pengamanan sebelum pekerjaan pemeliharaan.</p>
  <h4>Poin bahasan</h4>
  <p>Akumulator menyimpan energi melalui kompresi gas dan tekanan oli; kebocoran, korosi, benturan, atau pelepasan sambungan saat masih bertekanan dapat menimbulkan lontaran komponen dan semburan fluida. Perlakukan akumulator sebagai bejana bertekanan meskipun pompa telah berhenti, karena tekanan dapat tetap tersimpan atau terbentuk kembali dari sumber lain. Sebelum pekerjaan, isolasi sumber energi, pasang penguncian dan penandaan, buang tekanan sesuai prosedur pabrikan, lalu verifikasi keadaan aman dengan alat ukur yang sesuai. Esposito (2009) menjelaskan fungsi akumulator dalam sistem tenaga fluida; praktik kerja wajib mengikuti dokumentasi peralatan dan ketentuan keselamatan yang berlaku.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Energi hidrolik ideal E adalah hasil kali tekanan ukur p dan volume oli V yang bertekanan, dengan E dalam joule (J), p dalam pascal (Pa), dan V dalam meter kubik (m³); hubungan ini merupakan pendekatan untuk estimasi, bukan energi total gas yang terkompresi. Tekanan harus dinyatakan sebagai tekanan ukur atau absolut secara konsisten dan kondisi batasnya dicatat. Untuk besaran terukur, x̄ menyatakan nilai rata-rata, δ dapat menyatakan ketidakpastian, dan satuan SI dipakai secara konsisten; tanda ≤ dan ≥ menyatakan batas inklusif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Estimasi energi hidrolik: E = pV. Langkah aman: hentikan dan isolasi sumber penggerak; kunci dan beri tanda; identifikasi seluruh jalur yang dapat memberi tekanan; buang tekanan oli melalui perangkat yang ditetapkan pabrikan; verifikasi tekanan nol pada titik uji; pastikan tidak ada tekanan yang pulih sebelum membuka komponen. Jangan menganggap pembacaan nol pada satu titik sebagai bukti bahwa seluruh ruang akumulator telah aman.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tekanan oli ukur p = 12 MPa = 12.000.000 Pa dan volume oli bertekanan V = 0,0008 m³. E = pV = 12.000.000 Pa × 0,0008 m³ = 9.600 J. Nilai ini adalah estimasi energi hidrolik ideal; energi gas dan kondisi nyata tidak dihitung. Latihan: Hitung estimasi E untuk p = 8 MPa dan V = 0,0012 m³; tuliskan hasil dalam joule.</p>
  <h4>Batas Cakupan</h4>
  <p>Estimasi E tidak menggantikan analisis risiko bejana tekan atau penilaian kelayakan akumulator. Perancangan internal akumulator serta desain pompa dan aktuator dibahas pada buku lain dalam rumpun Hidrolik, Pneumatik, dan Daya Fluida.</p>
  <h4>Keterkaitan</h4>
  <p>Pembaca perlu memahami tekanan ukur, tekanan absolut, volume, dan isolasi energi sebelum mempelajari komponen blok pengaman pada subbab B. Prinsip verifikasi tekanan nol digunakan kembali dalam prosedur subbab C.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum adalah menganggap pompa yang berhenti berarti akumulator tidak lagi bertekanan; tekanan harus dibuktikan aman melalui prosedur isolasi dan pengukuran. Kesalahan hitung yang sering terjadi ialah memasukkan volume dalam liter tanpa mengubahnya ke meter kubik; gunakan 1 L = 0,001 m³.</p>
  </details>
  <details>
  <summary><h3>B. Komponen blok pengaman: katup isolasi, katup pelepas tekanan, dan katup buang</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan fungsi dan hubungan kerja katup isolasi, katup pelepas tekanan, dan katup buang dalam blok pengaman akumulator. Fokusnya adalah pemilihan fungsi, pemeriksaan posisi, dan pemahaman jalur tekanan sesuai skema pabrikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan fungsi ketiga jenis katup dan menelusuri jalur tekanan pada skema blok pengaman. Pembaca mampu menilai contoh sederhana hubungan tekanan kerja dan setelan pelepas tanpa mengubah setelan peralatan.</p>
  <h4>Poin bahasan</h4>
  <p>Katup isolasi memisahkan akumulator dari rangkaian, katup pelepas membatasi tekanan sesuai rancangan, dan katup buang menyediakan jalur pelepasan tekanan oli yang terkendali. Susunan, arah aliran, serta posisi normal katup harus dikonfirmasi dari simbol dan petunjuk pabrikan, bukan disimpulkan dari bentuk luar saja. Katup pelepas bukan pengganti prosedur penguncian dan verifikasi, sedangkan katup buang tidak boleh diarahkan ke personel atau lingkungan tanpa pengendalian. Parr (2011) membahas komponen dan praktik sistem hidrolik; pengujian dan penyetelan hanya dilakukan oleh personel berwenang sesuai prosedur.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Blok pengaman adalah rakitan katup dan saluran yang mengendalikan isolasi, pembatasan, atau pembuangan tekanan pada akumulator. pₛ adalah tekanan setelan katup pelepas, pₒ adalah tekanan operasi, dan Δp = pₛ − pₒ adalah selisih tekanan; semuanya dinyatakan dalam pascal atau megapascal dengan acuan ukur yang sama. Katup isolasi yang tertutup tidak dengan sendirinya membuktikan bahwa sisi akumulator atau sisi rangkaian telah bebas tekanan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pemeriksaan konseptual: Δp = pₛ − pₒ. Langkah: cocokkan identitas blok dan skemanya; pastikan katup yang digunakan sesuai fungsi; isolasi sumber; kendalikan jalur buang; lakukan pengukuran tekanan pada titik yang ditetapkan; catat hasil dan pulihkan konfigurasi hanya sesuai prosedur. Jangan mengubah setelan katup pelepas untuk mengatasi gangguan tanpa otorisasi dan petunjuk pabrikan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tekanan operasi tercatat pₒ = 14 MPa dan setelan pelepas yang disahkan pₛ = 18 MPa. Δp = 18 MPa − 14 MPa = 4 MPa. Selisih ini hanya pemeriksaan aritmetika; kesesuaian setelan tetap harus dinilai terhadap spesifikasi unit. Latihan: Jika pₒ = 11 MPa dan pₛ = 16 MPa, hitung Δp dalam MPa.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini tidak memberikan rancangan ukuran, kapasitas, atau setelan universal untuk katup blok pengaman. Pemilihan dan penyetelan harus mengacu pada tekanan kerja, sertifikasi, skema, dan instruksi produsen unit tertentu.</p>
  <h4>Keterkaitan</h4>
  <p>Pemahaman bahaya energi tersimpan pada subbab A menjadi prasyarat untuk menafsirkan fungsi katup. Urutan penggunaan komponen ini diterapkan dalam prosedur pengosongan dan pemeriksaan pada subbab C.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan konsep ialah menganggap katup isolasi sebagai alat pelepas tekanan; katup tersebut memisahkan jalur, sedangkan pembuangan dilakukan melalui jalur yang dirancang untuk itu. Hindari membandingkan tekanan ukur dengan tekanan absolut dalam satu pengurangan.</p>
  </details>
  <details>
  <summary><h3>C. Prosedur pengosongan tekanan oli dan pemeriksaan pra-isi gas nitrogen secara aman</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menyajikan urutan pengamanan sebelum akumulator dibuka atau tekanan pramuat diperiksa, termasuk pengosongan sisi oli dan penggunaan peralatan pemeriksaan yang sesuai. Pemeriksaan pramuat dilakukan hanya ketika kondisi sisi oli telah aman dan mengikuti metode pabrikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun urutan isolasi, pembuangan tekanan oli, verifikasi, dan pemeriksaan pramuat nitrogen. Pembaca mampu mengonversi tekanan ukur ke tekanan absolut dengan menyatakan asumsi tekanan atmosfer yang digunakan.</p>
  <h4>Poin bahasan</h4>
  <p>Hentikan unit, isolasi sumber energi, lakukan penguncian dan penandaan, kemudian buang tekanan oli melalui blok pengaman atau titik yang ditetapkan pabrikan. Verifikasi tekanan pada titik ukur yang relevan dan cegah tekanan masuk kembali sebelum menyentuh sambungan; jangan melonggarkan sambungan sebagai cara membuang tekanan. Pemeriksaan pramuat dilakukan dengan perangkat yang disetujui, prosedur produsen, dan gas nitrogen kering; oksigen atau udara bertekanan tidak boleh digunakan sebagai pengganti nitrogen. Esposito (2009) dan Parr (2011) menjadi rujukan umum sistem tenaga fluida, tetapi urutan khusus wajib mengikuti manual akumulator.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tekanan ukur p_g adalah tekanan relatif terhadap atmosfer, sedangkan tekanan absolut p_abs diukur terhadap vakum. Dengan p_atm sebagai tekanan atmosfer, p_abs = p_g + p_atm; semua tekanan pada persamaan harus memakai satuan yang sama. T adalah temperatur termodinamik dalam kelvin (K), tetapi pemeriksaan pramuat tidak boleh menyimpulkan kondisi gas hanya dari tekanan tanpa mempertimbangkan temperatur dan metode ukur.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Konversi tekanan: p_abs = p_g + p_atm. Urutan operasional: identifikasi akumulator dan manual; hentikan serta isolasi unit; kunci dan beri tanda; buang tekanan sisi oli melalui jalur yang ditentukan; ukur dan verifikasi keadaan aman; periksa pramuat dengan alat yang sesuai menurut produsen; catat tekanan, temperatur, identitas alat, dan hasil; pasang kembali pelindung dan pulihkan sistem sesuai prosedur. Hentikan pekerjaan bila identitas, keadaan katup, atau hasil ukur meragukan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tekanan pramuat terukur p_g = 8,00 MPa dan asumsi tekanan atmosfer p_atm = 0,10 MPa. Maka p_abs = 8,00 + 0,10 = 8,10 MPa absolut. Konversi ini tidak menetapkan bahwa pramuat tersebut sesuai untuk unit tertentu. Latihan: Dengan p_g = 6,50 MPa dan p_atm = 0,10 MPa, hitung p_abs dalam MPa.</p>
  <h4>Batas Cakupan</h4>
  <p>Prosedur ini bersifat umum dan tidak menetapkan nilai pramuat, alat sambung, atau waktu tunggu untuk semua model akumulator. Nilai dan langkah khusus harus diambil dari manual produsen serta ketentuan keselamatan lokasi.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab A menjelaskan alasan pengosongan dan verifikasi, sedangkan subbab B mengenalkan katup yang digunakan untuk isolasi serta pembuangan. Pemeriksaan berkala terhadap kemungkinan hambatan saluran dibahas pada subbab D.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan berbahaya adalah membuka sambungan sebelum memverifikasi tekanan oli dan gas sesuai prosedur; pembuangan harus dilakukan melalui jalur yang dirancang. Kesalahan perhitungan ialah menambahkan tekanan atmosfer pada tekanan yang sudah absolut; pastikan jenis tekanan pada alat ukur sebelum konversi.</p>
  </details>
  <details>
  <summary><h3>D. Pencegahan penyumbatan pipa gas dan pemeriksaan berkala katup pengaman</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas pemeriksaan saluran gas dan katup pengaman agar sumbatan, kontaminasi, atau kerusakan tidak menghambat fungsi perlindungan. Pemeriksaan diarahkan pada kondisi fisik, kebersihan, pencatatan, dan tindak lanjut sesuai interval yang ditetapkan produsen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali tanda gangguan saluran gas dan menyusun butir pemeriksaan berkala yang dapat dicatat. Pembaca mampu menghitung bilangan Reynolds dan estimasi rugi tekanan pipa untuk contoh aliran dengan asumsi yang dinyatakan.</p>
  <h4>Poin bahasan</h4>
  <p>Periksa saluran gas, sambungan, dan katup terhadap korosi, kerusakan, kontaminasi, kebocoran, serta tanda penyempitan; jangan membersihkan atau membuka jalur bertekanan tanpa prosedur isolasi. Catat tanggal, identitas komponen, kondisi segel, hasil pemeriksaan, dan tindak lanjut; uji fungsi katup pengaman hanya dengan metode dan interval yang ditetapkan produsen atau peraturan. Untuk pemeriksaan aliran, bilangan Reynolds membantu mengklasifikasikan rezim aliran, sedangkan persamaan Darcy-Weisbach mengestimasi rugi tekanan pipa lurus dengan asumsi aliran dan faktor gesek yang dinyatakan. Parr (2011) membahas dasar aliran dan komponen hidrolik; hasil perhitungan tidak menggantikan inspeksi fisik atau sertifikasi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Bilangan Reynolds Re = ρvD/μ adalah bilangan tak berdimensi, dengan ρ massa jenis (kg/m³), v kecepatan rata-rata (m/s), D diameter dalam (m), dan μ viskositas dinamik (Pa·s). Rugi tekanan Darcy-Weisbach Δp = f(L/D)(ρv²/2), dengan f faktor gesek Darcy tak berdimensi dan L panjang pipa (m); Δp bersatuan Pa. Klasifikasi aliran dalam pipa bundar ideal umumnya laminar bila Re kurang dari sekitar 2.300, transisi pada kisaran sekitar 2.300 sampai 4.000, dan turbulen bila lebih dari sekitar 4.000; kondisi nyata dan geometri dapat memengaruhi batas tersebut.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Re = ρvD/μ. Δp = f(L/D)(ρv²/2). Contoh penggunaan: tentukan satuan dan data, hitung Re, pilih f yang konsisten dengan rezim dan kondisi pipa, lalu hitung Δp; faktor gesek harus berasal dari korelasi atau data yang sesuai dan tidak diasumsikan universal. Pemeriksaan berkala: isolasi bila diperlukan, inspeksi visual dan dokumentasi, tindak lanjuti kerusakan atau penyumbatan oleh personel berwenang, lalu lakukan verifikasi sesuai prosedur.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: nitrogen memiliki ρ = 10 kg/m³, v = 5 m/s, D = 0,006 m, μ = 0,000018 Pa·s, panjang L = 2 m, dan faktor gesek Darcy f = 0,030. Re = (10 × 5 × 0,006)/0,000018 = 16.666,7, sehingga aliran berada pada rezim turbulen menurut klasifikasi umum. Δp = 0,030 × (2/0,006) × (10 × 5²/2) = 1.250 Pa. Latihan: Untuk ρ = 8 kg/m³, v = 4 m/s, D = 0,008 m, dan μ = 0,000016 Pa·s, hitung Re.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan pipa mengabaikan rugi lokal pada sambungan, katup, perubahan diameter, dan penyumbatan, kecuali dihitung terpisah. Perhitungan bukan dasar untuk menetapkan interval inspeksi atau menyatakan katup aman tanpa uji dan otorisasi yang sesuai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab C menjelaskan kondisi aman sebelum pemeriksaan sisi gas; persyaratan dokumentasi dan sertifikasi dibahas pada subbab E. Pemahaman satuan tekanan, sifat fluida, dan aliran menjadi prasyarat untuk memakai persamaan dalam subbab ini.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan hitung umum ialah memakai viskositas dalam satuan yang tidak konsisten atau memakai diameter luar sebagai D; gunakan diameter dalam dan satuan SI. Kesalahan praktik ialah menganggap hasil Δp kecil membuktikan saluran bebas sumbatan; inspeksi dan pemeriksaan sesuai prosedur tetap diperlukan.</p>
  </details>
  <details>
  <summary><h3>E. Standar sertifikasi bejana tekan dan pelabelan peringatan wajib pada unit</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan persyaratan sertifikasi bejana tekan, isi wajib pelat nama, serta pelabelan peringatan gas nitrogen dan isolasi energi tersimpan pada akumulator hidrolik sesuai standar industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat memverifikasi kelengkapan sertifikasi bejana tekan, informasi pelat nama, dan label peringatan wajib pada unit akumulator sebelum komisioning maupun inspeksi berkala.</p>
  <h4>Poin bahasan</h4>
  <p>Penerapan standar keselamatan dan bejana tekan utama untuk akumulator hidrolik, yaitu ISO 4413 (keselamatan sistem daya fluida hidrolik dan isolasi energi tersimpan), PED 2014/68/EU (direktif peralatan bertekanan di Eropa), dan ASME BPVC Section VIII Division 1 (kode perancangan bejana tekan). Rincian informasi wajib pada pelat nama (nameplate): tekanan kerja maksimum yang diizinkan (PS), rentang suhu kerja yang diizinkan (TS), volume total gas-fluida (V₀), nomor seri pabrikan, tahun pembuatan, tanda sertifikasi, serta larangan keras penggunaan gas selain nitrogen kering. Prosedur audit dokumen kesesuaian dan pemasangan label peringatan terlihat di area blok pengaman (Esposito, 2009; Parr, 2011; ISO 4413).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>PS adalah tekanan kerja maksimum yang diizinkan pada bejana tekan dalam satuan bar atau MPa. TS adalah rentang suhu desain minimum dan maksimum dalam °C. V₀ adalah volume nominal ruang dalam akumulator dalam L. CE/ASME merupakan penanda kesesuaian regulasi bejana tekan yang wajib tercantum secara permanen dan terbaca.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk pemeriksaan awal keselamatan tekanan, pastikan hasil kali tekanan-volume PS × V₀ (dalam bar·L) sesuai kategori sertifikasi regulasi yang berlaku (misalnya PED 2014/68/EU untuk fluida/gas Grup 2) dan pastikan tekanan setting katup pelepas blok pengaman p_relief tidak melebihi PS. Prosedur audit: (1) periksa keutuhan fisik dan keterbacaan pelat nama akumulator; (2) cocokkan nilai PS, TS, dan V₀ dengan sertifikat uji tekan hidrostatik pabrikan; (3) verifikasi keberadaan label peringatan "HANYA ISI DENGAN NITROGEN KERING" dan instruksi pelepasan tekanan oli sebelum perawatan; (4) pastikan nomor seri unit tercatat dalam daftar inspeksi berkala pabrik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sebuah akumulator bladder memiliki data pelat nama PS = 330 bar, V₀ = 10 L, TS = −20 °C sampai +80 °C, dan katup pelepas blok pengaman disetel pada p_relief = 315 bar. Produk tekanan-volume adalah PS × V₀ = 330 × 10 = 3.300 bar·L (wajib dilengkapi sertifikat bejana tekan sesuai kategori regulasi), dan karena p_relief = 315 bar lebih rendah dari PS = 330 bar (margin 15 bar atau 4,5%), penyetelan proteksi memenuhi syarat. Latihan: periksa akumulator piston dengan PS = 250 bar, V₀ = 20 L, dan setting katup pelepas 260 bar; hitung nilai PS × V₀ serta tentukan apakah penyetelan katup aman. Hasilnya 5.000 bar·L dan tidak aman karena p_relief melebihi PS sebesar 10 bar (4,0%).</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini membatasi pembahasan pada verifikasi sertifikasi, pelat nama, dan pelabelan keselamatan unit akumulator di lapangan. Perhitungan kekuatan dinding baja, analisis tegangan bejana tekan, serta prosedur pengelasan dan uji tak merusak manufaktur tidak dibahas di sini karena berada pada ranah perancangan bejana tekan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan pembahasan konstruksi blok isolasi-buang (Bab 15B), prosedur pelepasan tekanan aman (Bab 15C), dan pemeriksaan katup pengaman (Bab 15D). Persyaratan dokumen dan pelabelan di sini menjadi prasyarat daftar periksa komisioning pada Bab 19A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyetel katup pelepas blok pengaman di atas nilai PS pada pelat nama, mengoperasikan akumulator bekas tanpa sertifikat uji tekan dan pelat nama terbaca, serta tidak memasang label peringatan larangan penggunaan oksigen atau udara bertekanan di dekat katup pengisi gas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Perancangan Jalur Pipa Kaku (Piping dan Tubing) serta Kehilangan Tekanan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penentuan kecepatan dan diameter jalur pipa kaku, perhitungan rugi tekanan mayor dan minor, serta pemilihan material pipa dan metode tekuk. Pembahasan mendukung penataan jalur dalam power pack/HPU dan sistem hidrolik, tanpa merancang bagian internal pompa, katup proporsional atau servo, maupun aktuator secara mendalam.</p>
  <details>
  <summary><h3>A. Pemilihan kecepatan aliran rekomendasi pada jalur hisap, tekan, dan balik</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas pemilihan kecepatan aliran berdasarkan fungsi jalur dan dampaknya terhadap ukuran pipa, rugi tekanan, serta risiko kavitasi dan pemanasan. Nilai rekomendasi diperlakukan sebagai panduan awal yang harus diperiksa terhadap data sistem dan petunjuk pabrikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu membedakan kebutuhan kecepatan pada jalur hisap, tekan, dan balik. Peserta didik mampu memilih nilai rancangan awal dalam satuan SI dan menjelaskan konsekuensi memilih kecepatan yang terlalu tinggi.</p>
  <h4>Poin bahasan</h4>
  <p>Jalur hisap umumnya menggunakan kecepatan rendah, sekitar 0,5–1,5 m/s, untuk membatasi penurunan tekanan masuk pompa dan risiko kavitasi. Jalur tekan lazimnya dirancang sekitar 2–5 m/s, sedangkan jalur balik sekitar 1,5–3 m/s; rentang ini merupakan panduan awal, bukan pengganti spesifikasi pabrikan. Kecepatan tinggi memperkecil diameter yang diperlukan, tetapi dapat meningkatkan rugi tekanan, kebisingan, dan pemanasan. Kecepatan rendah mengurangi rugi tekanan, tetapi memperbesar kebutuhan ruang dan biaya pipa (Esposito, A. (2009). Fluid Power with Applications (7th ed.). Pearson. ISBN 978-0-13-513690-4.).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kecepatan rata-rata aliran v adalah debit volumetrik Q dibagi luas penampang dalam A, dengan v dalam m/s, Q dalam m³/s, dan A dalam m². Diameter dalam pipa Dᵢ dinyatakan dalam m; ρ adalah massa jenis fluida dalam kg/m³ dan μ adalah viskositas dinamis dalam Pa·s. Nilai rekomendasi berlaku sebagai panduan pemilihan awal untuk aliran fluida hidrolik, bukan batas universal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan v = Q/A dan A = πDᵢ²/4. Langkah operasional: ubah debit ke m³/s, pilih kecepatan awal sesuai jalur, lalu hitung luas penampang A = Q/v dan diameter dalam Dᵢ = √(4Q/(πv)); setelah itu periksa kembali rugi tekanan dan batas yang ditentukan pabrikan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: debit jalur tekan Q = 30 L/min = 0,0005 m³/s. Dengan kecepatan rancangan v = 4 m/s, luas yang diperlukan A = Q/v = 0,0005/4 = 0,000125 m². Diameter dalam minimum hasil hitung Dᵢ = √(4 × 0,0005/(π × 4)) = 0,01262 m, atau 12,62 mm; pilih ukuran pipa dengan diameter dalam aktual yang tidak kurang dari hasil hitung, lalu verifikasi rugi tekanan. Latihan: Untuk jalur balik dengan Q = 45 L/min dan v rancangan 2 m/s, hitung luas penampang dan diameter dalam minimum dalam satuan SI.</p>
  <h4>Batas Cakupan</h4>
  <p>Rentang kecepatan tidak menggantikan pemeriksaan terhadap debit puncak, viskositas saat start dingin, panjang jalur, maupun tekanan masuk minimum pompa. Perancangan internal pompa dan penentuan batas operasi khusus diserahkan kepada buku atau petunjuk teknis yang membahas komponen tersebut.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya adalah konversi satuan debit dan pemahaman luas lingkaran. Hasil pemilihan kecepatan menjadi masukan langsung bagi perhitungan diameter dan bilangan Reynolds pada Subbab B.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum adalah memasukkan debit dalam L/min langsung ke rumus yang mensyaratkan m³/s, sehingga diameter menjadi keliru. Konversikan debit terlebih dahulu dan bedakan diameter dalam dari diameter luar pipa.</p>
  </details>
  <details>
  <summary><h3>B. Perhitungan diameter dalam pipa minimum dan bilangan Reynolds (Re)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan penentuan diameter dalam dari debit dan kecepatan rancangan serta penggunaan bilangan Reynolds untuk mengidentifikasi karakter aliran. Perhitungan memperhatikan sifat fluida pada temperatur operasi yang relevan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu menghitung diameter dalam minimum dari debit dan kecepatan yang ditentukan. Peserta didik mampu menghitung Re secara konsisten dengan satuan SI dan mengklasifikasikan aliran berdasarkan kisaran Re yang sesuai.</p>
  <h4>Poin bahasan</h4>
  <p>Diameter minimum dihitung dari hubungan debit, luas penampang, dan kecepatan rata-rata; ukuran nominal pipa tidak selalu sama dengan diameter dalam aktual. Bilangan Reynolds membandingkan pengaruh inersia terhadap pengaruh viskositas dan memerlukan nilai massa jenis serta viskositas pada kondisi operasi. Untuk aliran dalam pipa bundar, Re kurang dari sekitar 2.300 lazim dikategorikan laminar, Re lebih dari sekitar 4.000 turbulen, dan rentang di antaranya transisi. Nilai ambang tersebut merupakan klasifikasi umum, sedangkan kondisi instalasi dapat memengaruhi perilaku aliran (Parr, A. (2011). Hydraulics and Pneumatics: A Technician's and Engineer's Guide (3rd ed.). Butterworth-Heinemann. ISBN 978-0-08-096674-8.).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Bilangan Reynolds Re adalah besaran tak berdimensi yang dihitung dari ρvDᵢ/μ. Simbol ρ menyatakan massa jenis dalam kg/m³, v kecepatan rata-rata dalam m/s, Dᵢ diameter dalam dalam m, dan μ viskositas dinamis dalam Pa·s. Diameter hasil perhitungan adalah diameter hidraulik minimum ideal bagi pipa bundar, sebelum toleransi, ukuran standar, dan rugi tekanan ditinjau.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung Dᵢ = √(4Q/(πv)), kemudian A = πDᵢ²/4 dan v = Q/A sebagai pemeriksaan. Hitung Re = ρvDᵢ/μ; gunakan satuan SI yang konsisten dan sifat fluida pada temperatur yang ditetapkan. Tafsirkan Re kurang dari sekitar 2.300 sebagai laminar, Re sekitar 2.300–4.000 sebagai transisi, dan Re lebih dari sekitar 4.000 sebagai turbulen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Q = 30 L/min = 0,0005 m³/s dan v = 3 m/s. Dᵢ = √(4 × 0,0005/(π × 3)) = 0,01457 m. Untuk ρ = 850 kg/m³ dan μ = 0,030 Pa·s, Re = (850 × 3 × 0,01457)/0,030 = 1.238, sehingga aliran tergolong laminar menurut klasifikasi umum. Latihan: Hitung Dᵢ dan Re untuk Q = 60 L/min, v = 2,5 m/s, ρ = 870 kg/m³, dan μ = 0,040 Pa·s; tentukan klasifikasi alirannya.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan mengasumsikan pipa bundar lurus dan aliran yang dapat diwakili oleh kecepatan rata-rata. Pemilihan ukuran produk akhir tetap harus mempertimbangkan standar dimensi, kondisi transien, serta persyaratan pabrikan.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya adalah pemilihan kecepatan pada Subbab A dan pemahaman sifat fluida. Re dan diameter yang diperoleh menjadi masukan untuk evaluasi rugi tekanan mayor pada Subbab C.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan konkret yang sering terjadi adalah menggunakan diameter luar dalam perhitungan Re, padahal aliran ditentukan oleh diameter dalam. Pastikan pula μ dinyatakan dalam Pa·s, bukan dalam satuan lain tanpa konversi.</p>
  </details>
  <details>
  <summary><h3>C. Evaluasi rugi tekanan gesekan mayor dengan persamaan Darcy-Weisbach</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas estimasi kehilangan tekanan akibat gesekan sepanjang pipa lurus menggunakan persamaan Darcy-Weisbach. Pemilihan faktor gesekan harus sejalan dengan rezim aliran dan kondisi permukaan pipa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu menghitung rugi tekanan mayor dalam Pa atau kPa dari panjang pipa, diameter, kecepatan, massa jenis, dan faktor gesekan. Peserta didik mampu menyatakan asumsi faktor gesekan serta membedakan rugi mayor dari rugi lokal.</p>
  <h4>Poin bahasan</h4>
  <p>Persamaan Darcy-Weisbach menghubungkan rugi tekanan dengan panjang pipa, diameter dalam, energi kinetik aliran, dan faktor gesekan Darcy. Faktor gesekan ditentukan berdasarkan Re dan kekasaran relatif ε/Dᵢ, dengan ε sebagai kekasaran absolut permukaan dalam pipa. Dalam aliran laminar berkembang penuh, faktor Darcy f = 64/Re; dalam aliran turbulen, f ditentukan dari diagram Moody atau korelasi yang sesuai. Rugi mayor hanya mencakup gesekan sepanjang pipa lurus, sehingga komponen seperti belokan dan tee dihitung terpisah (Esposito, A. (2009). Fluid Power with Applications (7th ed.). Pearson. ISBN 978-0-13-513690-4.).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rugi tekanan mayor Δpₘ adalah penurunan tekanan akibat gesekan pada bagian pipa lurus, dalam Pa. L adalah panjang pipa dalam m, Dᵢ diameter dalam dalam m, f faktor gesekan Darcy tak berdimensi, ρ massa jenis dalam kg/m³, dan v kecepatan rata-rata dalam m/s. ε adalah kekasaran absolut dalam m; ε/Dᵢ adalah kekasaran relatif tak berdimensi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan Δpₘ = f(L/Dᵢ)(ρv²/2). Langkah operasional: hitung v dan Re, tentukan f dari Re serta ε/Dᵢ atau gunakan f yang dinyatakan sebagai asumsi, lalu masukkan L dan Dᵢ dalam m serta ρ dalam kg/m³. Nyatakan hasil dalam Pa dan konversikan ke kPa dengan membagi 1.000.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: L = 30 m, Dᵢ = 0,025 m, Q = 60 L/min = 0,001 m³/s, ρ = 850 kg/m³, dan faktor Darcy f = 0,040 yang diasumsikan untuk contoh. Kecepatan v = Q/(πDᵢ²/4) = 2,037 m/s. Δpₘ = 0,040 × (30/0,025) × (850 × 2,037²/2) ≈ 84.600 Pa = 84,6 kPa. Latihan: Hitung rugi tekanan mayor untuk L = 18 m, Dᵢ = 0,020 m, Q = 30 L/min, ρ = 860 kg/m³, dan f = 0,035; nyatakan hasil dalam Pa dan kPa.</p>
  <h4>Batas Cakupan</h4>
  <p>Contoh menggunakan faktor gesekan yang dinyatakan sebagai asumsi dan tidak mewakili penentuan f untuk semua jenis pipa atau kondisi aliran. Rugi pada sambungan, belokan, tee, dan perubahan diameter tidak dimasukkan dalam Δpₘ dan dibahas pada Subbab D.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya adalah diameter dan Re dari Subbab B serta data panjang jalur dan sifat fluida. Hasil rugi mayor dijumlahkan dengan rugi minor pada Subbab D untuk memperoleh estimasi kehilangan tekanan jalur.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan penting adalah memakai faktor Fanning seolah-olah merupakan faktor Darcy; keduanya berbeda empat kali untuk definisi yang lazim. Periksa definisi faktor yang digunakan dan jangan menjumlahkan rugi minor ke dalam rugi mayor tanpa pemisahan.</p>
  </details>
  <details>
  <summary><h3>D. Rugi tekanan minor akibat belokan, percabangan tee, dan transisi diameter</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas kehilangan tekanan lokal akibat perubahan arah dan luas aliran pada komponen jalur. Koefisien rugi lokal dipilih sesuai bentuk komponen, arah aliran, dan kondisi pemasangannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu menghitung rugi tekanan minor dengan koefisien K dan kecepatan acuan yang tepat. Peserta didik mampu menjumlahkan rugi beberapa komponen tanpa menghitung ganda kerugian yang sama.</p>
  <h4>Poin bahasan</h4>
  <p>Rugi minor terjadi ketika aliran melewati belokan, percabangan tee, atau transisi diameter, dan dinyatakan melalui koefisien rugi lokal K. Nilai K bergantung pada geometri, rasio diameter, serta arah aliran; percabangan tee yang mengalirkan fluida ke cabang tidak selalu memiliki K yang sama dengan aliran lurus. Untuk komponen seri, rugi tiap komponen dihitung pada kecepatan acuan yang sesuai dengan lokasi komponen, lalu dijumlahkan. Koefisien harus diambil dari data komponen atau rujukan yang relevan, bukan dianggap universal (Parr, A. (2011). Hydraulics and Pneumatics: A Technician's and Engineer's Guide (3rd ed.). Butterworth-Heinemann. ISBN 978-0-08-096674-8.).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rugi tekanan minor Δpₘᵢ adalah kehilangan tekanan lokal dalam Pa. K adalah koefisien rugi lokal tak berdimensi, ρ massa jenis fluida dalam kg/m³, dan v kecepatan rata-rata dalam m/s pada penampang acuan komponen. Komponen dalam seri memiliki rugi total yang merupakan jumlah aljabar rugi tekanan tiap komponen sepanjang arah aliran.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk setiap komponen, hitung Δpᵢ = Kᵢ(ρvᵢ²/2), dengan vᵢ sebagai kecepatan pada penampang acuan yang digunakan untuk nilai Kᵢ tersebut. Rugi minor total adalah ΣΔpᵢ. Langkah operasional: identifikasi komponen dan arah aliran, cari K yang sesuai, tentukan kecepatan acuan, hitung setiap rugi, lalu jumlahkan dan tambahkan ke rugi mayor bila menghitung rugi jalur total.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: fluida memiliki ρ = 850 kg/m³ dan kecepatan acuan v = 2 m/s. Jalur memuat satu belokan dengan K = 0,5 dan satu tee pada aliran lurus dengan K = 0,4. Jumlah koefisien K = 0,9, sehingga Δpₘᵢ = 0,9 × (850 × 2²/2) = 1.530 Pa. Latihan: Jalur dengan ρ = 900 kg/m³ dan v = 3 m/s memiliki dua belokan, masing-masing K = 0,6, serta satu transisi dengan K = 0,3; hitung rugi tekanan minor total.</p>
  <h4>Batas Cakupan</h4>
  <p>Contoh menganggap K telah tersedia dan kecepatan acuan sama untuk komponen yang dihitung; kondisi ini tidak berlaku otomatis pada transisi diameter. Penentuan K rinci untuk geometri khusus dan analisis aliran kompleks berada di luar cakupan pengantar ini.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya adalah kecepatan aliran dari Subbab A dan persamaan tekanan dinamis. Hasil rugi minor digabungkan dengan rugi mayor Subbab C untuk mengevaluasi jalur pipa secara keseluruhan.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum adalah memakai kecepatan pipa besar untuk koefisien yang didefinisikan berdasarkan kecepatan pada pipa kecil. Periksa basis kecepatan setiap nilai K dan pastikan rugi komponen tidak dihitung dua kali.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan material pipa baja mulus, baja tahan karat, dan metode tekuk</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membandingkan pipa baja mulus dan baja tahan karat berdasarkan kebutuhan tekanan, kompatibilitas fluida, korosi, fabrikasi, dan pemeliharaan. Pembahasan metode tekuk menekankan mutu jalur serta dampaknya terhadap diameter dalam dan rugi tekanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu menyusun kriteria pemilihan material pipa yang sesuai dengan lingkungan dan persyaratan sistem. Peserta didik mampu menjelaskan pemeriksaan dasar hasil tekuk serta dampaknya terhadap aliran dan keselamatan instalasi.</p>
  <h4>Poin bahasan</h4>
  <p>Pipa baja mulus dapat dipilih untuk layanan hidrolik bertekanan sesuai kelas, dimensi, dan standar yang ditetapkan; istilah mulus tidak dengan sendirinya menjamin kesesuaian tekanan. Baja tahan karat menawarkan ketahanan korosi pada lingkungan tertentu, tetapi biaya, mutu permukaan, kompatibilitas, dan prosedur penyambungannya tetap perlu dinilai. Tekuk pipa mengurangi kebutuhan sambungan, tetapi radius tekuk yang terlalu kecil dapat menyebabkan penipisan dinding, ovalisasi, kerutan, atau penyempitan aliran. Pemilihan material dan praktik instalasi harus mengikuti standar serta petunjuk teknis yang berlaku (Esposito, A. (2009). Fluid Power with Applications (7th ed.). Pearson. ISBN 978-0-13-513690-4.).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pipa baja mulus adalah pipa yang dibuat tanpa sambungan las memanjang pada badan pipa; baja tahan karat adalah kelompok paduan yang memiliki ketahanan korosi berdasarkan komposisi dan kondisi penggunaannya. Radius tekuk R adalah jarak dari pusat lengkungan ke garis sumbu pipa, dinyatakan dalam mm atau m; rasio tekuk R/Dₒ menggunakan diameter luar Dₒ dan tak berdimensi. Ovalisasi adalah perubahan penampang pipa bundar menjadi bentuk oval akibat tekukan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pemeriksaan awal rasio tekuk dilakukan dengan R/Dₒ, menggunakan radius garis sumbu dan diameter luar dalam satuan yang sama; batas minimumnya harus mengikuti spesifikasi pipa dan perkakas tekuk. Langkah operasional: tentukan tekanan kerja dan lingkungan korosi, pilih material serta kelas pipa, tetapkan metode sambungan dan radius tekuk sesuai ketentuan, lalu inspeksi retak, kerutan, ovalisasi, dan penyempitan. Setelah instalasi, verifikasi kebocoran dan kehilangan tekanan jalur.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pipa dengan diameter luar Dₒ = 12 mm ditekuk menggunakan radius garis sumbu R = 48 mm. Rasio tekuk R/Dₒ = 48/12 = 4; hasil ini merupakan pemeriksaan geometri, bukan bukti otomatis bahwa tekukan memenuhi spesifikasi pabrikan. Latihan: Pipa baja tahan karat dengan Dₒ = 16 mm direncanakan memiliki radius garis sumbu 64 mm; hitung R/Dₒ dan sebutkan tiga kondisi fisik yang harus diperiksa setelah tekuk.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menetapkan kelas tekanan, standar material, atau radius tekuk minimum universal karena semuanya bergantung pada spesifikasi produk, fluida, dan kondisi operasi. Perancangan sambungan bertekanan khusus serta analisis tegangan terperinci diserahkan kepada standar dan referensi teknik terkait.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya adalah pemahaman tekanan kerja, diameter dalam, dan rugi tekanan pada Subbab B–D. Pemilihan pipa kaku berhubungan dengan penataan manifold, sambungan, serta penggunaan selang fleksibel dan perlindungan jalur yang dibahas dalam cakupan buku.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan konsep adalah menyamakan pipa baja mulus dengan pipa yang pasti aman pada setiap tekanan, atau menganggap baja tahan karat selalu kompatibel dengan semua fluida. Cocokkan material dan kelas tekanan dengan spesifikasi, lalu inspeksi tekukan secara visual dan dimensional.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Manifold Hidrolik, Klem Penyangga, dan Tata Letak HPU</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas integrasi saluran dalam blok manifold, pemeriksaan geometri pengeboran silang, penyanggaan pipa, tata letak HPU yang mudah dirawat, serta isolasi getaran struktur. Pembahasan berfokus pada pemilihan, penataan, dan pemeriksaan komponen; tidak mencakup perancangan internal pompa, katup proporsional atau servo, maupun analisis mendalam aktuator, yang dibahas dalam buku lain pada rumpun Hidrolik, Pneumatik, dan Daya Fluida.</p>
  <details>
  <summary><h3>A. Keunggulan blok manifold terintegrasi untuk mengurangi sambungan bocor</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan fungsi blok manifold dalam menghubungkan saluran hidrolik dan mengurangi sambungan eksternal. Penekanan diberikan pada mutu permukaan, kompatibilitas sambungan, penandaan port, dan akses untuk pemeriksaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi fungsi port dan jalur pada diagram manifold serta menghitung pengurangan jumlah sambungan eksternal setelah integrasi. Pembaca juga mampu menyusun daftar pemeriksaan dasar sebelum manifold dipasang.</p>
  <h4>Poin bahasan</h4>
  <p>Blok manifold menggabungkan beberapa jalur dan dudukan komponen dalam satu blok sehingga sebagian sambungan pipa atau selang eksternal dapat dihilangkan; setiap sambungan yang dihilangkan mengurangi satu lokasi potensial kebocoran, tetapi tidak menjamin kebocoran hilang sepenuhnya (Esposito, A. (2009). Fluid Power with Applications (7th ed.). Pearson. ISBN 978-0-13-513690-4.). Pemilihan manifold perlu mempertimbangkan tekanan kerja, debit, jenis fluida, material, port, serta kemudahan akses terhadap elemen yang perlu dibersihkan atau diganti. Peta port dan identifikasi jalur harus dicocokkan dengan diagram rangkaian sebelum pemasangan untuk mencegah salah sambung. Permukaan dudukan, ulir, dan segel diperiksa terhadap kerusakan serta kebersihan; pengencangan dilakukan sesuai spesifikasi pabrikan, bukan berdasarkan perkiraan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Manifold adalah blok yang menyediakan jalur internal untuk menghubungkan port atau komponen hidrolik. Jumlah sambungan eksternal, N, adalah cacah sambungan yang berada di luar blok, dinyatakan sebagai bilangan cacah tanpa satuan; pengurangan relatif, r, adalah fraksi sambungan yang dihilangkan, dengan r = (N₀ − N₁) ÷ N₀ dan 0 ≤ r ≤ 1, dengan N₀ jumlah awal dan N₁ jumlah sesudah integrasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pengurangan sambungan: ΔN = N₀ − N₁. Persentase pengurangan: r × 100%. Prosedur: hitung sambungan eksternal pada rancangan awal; hitung kembali pada rancangan dengan manifold; pastikan setiap port dan jalur sesuai diagram; verifikasi spesifikasi tekanan, fluida, segel, dan torsi pemasangan dari pabrikan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Rancangan awal memiliki 12 sambungan eksternal, sedangkan rancangan manifold memiliki 4. Langkah: ΔN = 12 − 4 = 8 sambungan; r = 8 ÷ 12 = 0,667; persentase pengurangan = 0,667 × 100% = 66,7%. Jadi, delapan sambungan atau sekitar 66,7% dari jumlah awal dihilangkan. Latihan: Rancangan awal memiliki 15 sambungan dan rancangan manifold memiliki 6 sambungan. Hitung jumlah sambungan yang dihilangkan dan persentase pengurangannya.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan jumlah sambungan tidak memprediksi laju kebocoran maupun umur segel. Dimensi internal, kekuatan blok, dan desain dudukan komponen harus ditetapkan berdasarkan standar, spesifikasi pabrikan, dan analisis rekayasa yang sesuai.</p>
  <h4>Keterkaitan</h4>
  <p>Pemahaman diagram jalur dan spesifikasi port menjadi prasyarat untuk memeriksa geometri saluran pada Subbab B. Hasil pemetaan port juga membantu penataan dan identifikasi komponen saat perawatan pada Subbab D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap pengurangan sambungan sebagai jaminan sistem bebas kebocoran mengabaikan kebocoran pada port, segel, atau sambungan yang masih tersisa. Hindari salah identifikasi jalur dengan mencocokkan penandaan port dan diagram sebelum pemasangan.</p>
  </details>
  <details>
  <summary><h3>B. Tata letak saluran pengeboran silang (cross-drilling) dan pemeriksaan jarak dinding</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas pemeriksaan jarak antara saluran hasil pengeboran silang, permukaan luar blok, dan fitur lain agar geometri jalur dapat ditinjau sebelum pembuatan. Subbab juga mengenalkan pemeriksaan aliran dan rugi tekanan pada pipa penghubung yang relevan dengan tata letak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung tebal material tersisa dari diameter saluran dan dimensi blok serta menilai hasilnya terhadap batas desain yang ditetapkan. Pembaca mampu menghitung bilangan Reynolds dan rugi tekanan Darcy-Weisbach pada contoh pipa dengan asumsi yang dinyatakan.</p>
  <h4>Poin bahasan</h4>
  <p>Pada saluran pengeboran silang, posisi sumbu, diameter bor, kedalaman, dan titik pertemuan harus dicatat dalam gambar agar jalur terhubung sebagaimana direncanakan. Tebal dinding tersisa perlu diperiksa dari permukaan saluran ke permukaan luar blok serta dari satu saluran ke saluran lain, lalu dibandingkan dengan kriteria kekuatan yang berlaku untuk material dan tekanan desain. Perubahan arah, penyempitan, dan pertemuan saluran dapat menambah rugi tekanan; kajian aliran perlu memakai debit, sifat fluida, diameter, panjang, dan kondisi aliran yang sesuai (Parr, A. (2011). Hydraulics and Pneumatics: A Technician's and Engineer's Guide (3rd ed.). Butterworth-Heinemann. ISBN 978-0-08-096674-8.). Pembersihan geram, pemeriksaan kebersihan, dan verifikasi kesinambungan jalur merupakan bagian dari pemeriksaan setelah pemesinan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tebal dinding tersisa, t, adalah jarak material minimum antara batas saluran dan permukaan bebas atau batas saluran lain, dalam meter atau milimeter. Bilangan Reynolds, Re, adalah rasio tak berdimensi antara pengaruh inersia dan viskositas, dengan Re = ρvD ÷ μ; ρ berdimensi kg/m³, v dalam m/s, D dalam m, dan μ dalam Pa·s. Rugi tekanan Darcy-Weisbach, Δp, dinyatakan dalam Pa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk saluran bundar yang berpusat pada bidang berjarak s dari permukaan: t = s − D ÷ 2. Untuk dua saluran sejajar dengan jarak sumbu c: t = c − (D₁ + D₂) ÷ 2. Luas A = πD² ÷ 4; kecepatan v = Q ÷ A; Re = ρvD ÷ μ; Δp = f(L ÷ D)(ρv² ÷ 2), dengan f faktor gesek Darcy. Prosedur: tetapkan geometri dan kriteria minimum dari desain; hitung jarak material minimum; hitung v dan Re; tentukan f sesuai kondisi aliran dan kekasaran; hitung Δp untuk bagian pipa yang dimodelkan. Rumus pipa lurus tidak dengan sendirinya mencakup rugi lokal di persilangan dan belokan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah saluran berdiameter 12 mm berpusat pada jarak 19 mm dari permukaan blok. Tebal dinding tersisa t = 19 − 12 ÷ 2 = 13 mm. Untuk contoh pipa lurus terpisah, gunakan D = 0,010 m, L = 5,0 m, Q = 0,00012 m³/s, ρ = 850 kg/m³, dan μ = 0,030 Pa·s. A = π(0,010 m)² ÷ 4 = 0,00007854 m²; v = 0,00012 ÷ 0,00007854 = 1,528 m/s; Re = 850 × 1,528 × 0,010 ÷ 0,030 = 433. Dengan asumsi aliran laminar berkembang penuh dalam pipa bundar, f = 64 ÷ 433 = 0,1478; Δp = 0,1478 × (5,0 ÷ 0,010) × (850 × 1,528² ÷ 2) ≈ 73.300 Pa atau 73,3 kPa. Latihan: Saluran berdiameter 10 mm berpusat 16 mm dari permukaan blok. Hitung tebal dinding tersisa; kemudian untuk pipa dengan D = 0,012 m, L = 4,0 m, Q = 0,00010 m³/s, ρ = 860 kg/m³, dan μ = 0,040 Pa·s, hitung v, Re, dan Δp dengan asumsi aliran laminar berkembang penuh.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemeriksaan geometri sederhana tidak membuktikan kekuatan blok; batas minimum dinding harus ditetapkan melalui standar, perhitungan kekuatan, atau persetujuan pihak yang berwenang. Contoh Darcy-Weisbach mengasumsikan pipa bundar lurus dan aliran laminar berkembang penuh, sehingga tidak mewakili seluruh rugi pada saluran manifold dan sambungan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menggunakan identifikasi port dan jalur dari Subbab A. Hasil pemeriksaan geometri dan arah saluran menjadi masukan untuk menentukan lokasi penyangga pipa pada Subbab C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengukur jarak sumbu sebagai tebal dinding akan melebihkan material tersisa karena radius saluran tidak dikurangkan. Kesalahan lain ialah memakai faktor gesek yang tidak konsisten dengan definisi Darcy atau mengabaikan satuan; gunakan semua besaran SI dan nyatakan asumsi aliran.</p>
  </details>
  <details>
  <summary><h3>C. Jarak tumpuan klem pipa untuk meredam getaran dan resonansi mekanis</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan fungsi klem dalam menjaga posisi pipa serta mengendalikan gerak akibat denyutan tekanan dan getaran mesin. Penetapan jarak tumpuan diperlakukan sebagai keputusan desain yang bergantung pada kondisi operasi, material, geometri, dan panduan pabrikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan jumlah interval dan klem dari panjang lintasan serta jarak maksimum yang telah ditetapkan. Pembaca mampu menyusun pemeriksaan lapangan untuk memastikan klem tidak menimbulkan kerusakan, gesekan berlebih, atau pengekangan yang tidak sesuai.</p>
  <h4>Poin bahasan</h4>
  <p>Klem membatasi gerak pipa dan meneruskan beban dinamis ke struktur, tetapi jarak tumpuan tidak dapat dipilih hanya dari panjang pipa tanpa mempertimbangkan diameter, material, massa fluida, tekanan, denyutan, dan konfigurasi bentang. Panduan pemasangan pabrikan serta standar proyek menjadi dasar jarak maksimum dan jenis klem; titik dekat belokan, sambungan, atau sumber getaran dapat memerlukan perhatian khusus (Parr, A. (2011). Hydraulics and Pneumatics: A Technician's and Engineer's Guide (3rd ed.). Butterworth-Heinemann. ISBN 978-0-08-096674-8.). Klem harus sesuai diameter dan material pipa, sementara lapisan pelindungnya perlu kompatibel dengan fluida, temperatur, dan lingkungan. Pemeriksaan setelah sistem dijalankan mencakup pergeseran, bunyi, keausan, kontak dengan struktur, dan kelonggaran pengikat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jarak tumpuan, s, adalah jarak sepanjang lintasan antara dua titik penyangga berurutan, dinyatakan dalam m. Panjang lintasan L dinyatakan dalam m; sₘₐₓ adalah jarak maksimum yang diizinkan oleh kriteria desain atau pabrikan. Jumlah interval n adalah bilangan bulat tanpa satuan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk bentang lurus dengan penyangga pada kedua ujung dan jarak seragam: n = pembulatan ke atas (L ÷ sₘₐₓ); jumlah klem = n + 1; jarak aktual s = L ÷ n. Prosedur: ukur panjang lintasan; tetapkan sₘₐₓ dari panduan yang berlaku; hitung n; tempatkan klem pada ujung dan interval yang dihasilkan; sesuaikan lokasi di sekitar belokan serta sambungan tanpa melampaui jarak yang diizinkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pipa lurus sepanjang 3,0 m memerlukan jarak tumpuan maksimum 0,60 m menurut kriteria proyek. n = pembulatan ke atas (3,0 ÷ 0,60) = 5 interval; jumlah klem = 5 + 1 = 6; jarak aktual = 3,0 ÷ 5 = 0,60 m. Latihan: Pipa lurus sepanjang 4,2 m memiliki jarak tumpuan maksimum yang ditetapkan 0,70 m. Hitung jumlah interval dan jumlah klem jika kedua ujung harus ditumpu.</p>
  <h4>Batas Cakupan</h4>
  <p>Jarak maksimum dalam contoh merupakan nilai yang diasumsikan dari kriteria proyek, bukan rekomendasi universal. Analisis tegangan pipa, umur lelah, tekanan denyut, dan rancangan klem khusus berada di luar perhitungan penataan dasar ini.</p>
  <h4>Keterkaitan</h4>
  <p>Penentuan titik tumpu memerlukan lintasan dan jalur yang telah diperiksa pada Subbab B. Posisi klem juga perlu dikoordinasikan dengan ruang akses perawatan yang dibahas pada Subbab D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan jarak rata-rata yang memenuhi batas tetapi membiarkan satu bentang lokal terlalu panjang dapat mempertahankan risiko getaran. Hitung setiap interval dari tata letak aktual dan periksa kembali lokasi belokan, sambungan, serta titik yang berpotensi bergesekan.</p>
  </details>
  <details>
  <summary><h3>D. Tata letak ergonomis untuk kemudahan inspeksi, penggantian filter, dan perawatan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas penempatan komponen HPU agar pemeriksaan rutin, penggantian filter, pengisian fluida, dan penanganan kebocoran dapat dilakukan dengan aman. Tata letak dinilai berdasarkan jalur akses, ruang kerja, keterbacaan identifikasi, dan kemungkinan pelepasan komponen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun daftar pemeriksaan akses bagi komponen yang memerlukan inspeksi atau penggantian berkala. Pembaca mampu mengidentifikasi konflik tata letak yang menghalangi pelepasan komponen atau menciptakan risiko keselamatan saat perawatan.</p>
  <h4>Poin bahasan</h4>
  <p>Komponen yang sering diperiksa atau diganti perlu ditempatkan agar titik inspeksi, penutup filter, pengukur, dan pengisi minyak dapat dijangkau tanpa membongkar komponen lain yang tidak terkait. Ruang pelepasan elemen filter, wadah penampung fluida, dan alat kerja perlu diperiksa terhadap bentuk komponen serta instruksi pabrikan; jalur evakuasi dan permukaan kerja juga harus dipertahankan (Esposito, A. (2009). Fluid Power with Applications (7th ed.). Pearson. ISBN 978-0-13-513690-4.). Penandaan port, arah aliran, dan identitas komponen harus terbaca dari posisi inspeksi yang aman. Tata letak akhir perlu mempertimbangkan kebocoran potensial, tumpahan, suhu permukaan, bagian bergerak, dan kebutuhan isolasi energi sebelum pekerjaan dilakukan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ruang servis adalah volume bebas yang diperlukan untuk inspeksi, penggunaan alat, atau pelepasan komponen, dinyatakan dalam m³ atau melalui ukuran panjang dalam m. Jarak bebas servis adalah jarak minimum yang ditetapkan dari komponen ke penghalang berdasarkan dimensi komponen, lintasan pelepasan, dan instruksi pabrikan; nilainya tidak bersifat universal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pemeriksaan geometri dasar: ruang tersedia ≥ ruang servis yang disyaratkan. Untuk penarikan lurus elemen, panjang ruang bebas sepanjang sumbu pelepasan harus ≥ panjang penarikan yang ditentukan pabrikan, dengan tambahan ruang kerja bila disyaratkan. Prosedur: daftar komponen servis; catat arah dan dimensi pelepasan; ukur ruang tersedia; periksa akses alat, pengumpulan tumpahan, penandaan, dan isolasi energi; revisi tata letak bila ada konflik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Elemen filter memiliki panjang penarikan 180 mm dan petunjuk pemasangan mensyaratkan tambahan ruang kerja 70 mm. Kebutuhan ruang aksial = 180 + 70 = 250 mm. Jika ruang bebas aktual 300 mm, cadangan = 300 − 250 = 50 mm, sehingga pemeriksaan dimensi aksial memenuhi kebutuhan yang dinyatakan. Latihan: Penutup komponen memerlukan ruang pelepasan 220 mm dan tambahan ruang kerja 60 mm. Ruang bebas aktual 260 mm; hitung kebutuhan total dan cadangan ruang.</p>
  <h4>Batas Cakupan</h4>
  <p>Dimensi ruang servis harus diperoleh dari komponen dan instruksi pabrikan, bukan dianggap sebagai angka ergonomi yang berlaku untuk semua instalasi. Subbab ini tidak menetapkan prosedur rinci penggantian filter atau prosedur penguncian energi; ikuti prosedur keselamatan fasilitas dan pabrikan.</p>
  <h4>Keterkaitan</h4>
  <p>Tata letak servis perlu dikoordinasikan dengan posisi manifold pada Subbab A serta lokasi klem dan pipa pada Subbab C. Penataan yang baik juga menyediakan ruang untuk isolator dan pemeriksaan struktur pada Subbab E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengukur ruang hanya saat komponen terpasang dapat mengabaikan lintasan pelepasan elemen dan ruang bagi alat. Verifikasi ruang berdasarkan urutan kerja perawatan, bukan hanya jarak antara permukaan komponen dan dinding.</p>
  </details>
  <details>
  <summary><h3>E. Pengendalian kebisingan struktur melalui dudukan karet anti-getar (isolator)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan bagaimana isolator pada dudukan HPU membatasi transmisi getaran ke struktur penyangga. Pemilihan dan pemeriksaan isolator dikaitkan dengan massa yang ditopang, kekakuan, frekuensi eksitasi, dan pemasangan yang benar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung frekuensi alami tak teredam dari model massa-pegas sederhana dengan data massa dan kekakuan. Pembaca mampu mengidentifikasi kondisi pemasangan yang dapat mengurangi efektivitas isolator dan menjelaskan perlunya memeriksa rentang operasi terhadap resonansi.</p>
  <h4>Poin bahasan</h4>
  <p>Dudukan karet mengurangi transmisi getaran melalui deformasi elastis, tetapi hasilnya bergantung pada kekakuan, redaman, beban, temperatur, penuaan, dan kondisi pemasangan. Frekuensi alami sistem massa dan isolator perlu dibandingkan dengan frekuensi eksitasi agar wilayah resonansi dapat dikenali; data kekakuan dan beban izin harus diperoleh dari pabrikan (Parr, A. (2011). Hydraulics and Pneumatics: A Technician's and Engineer's Guide (3rd ed.). Butterworth-Heinemann. ISBN 978-0-08-096674-8.). Isolator harus dipasang pada titik tumpu yang dirancang, dibebani sesuai kapasitas, dan tidak dijembatani oleh pipa kaku atau pengikat yang menyalurkan getaran langsung ke struktur. Pemeriksaan lapangan mencakup retak, perubahan bentuk permanen, kelonggaran, kontak logam-ke-logam, dan kondisi saluran fleksibel yang terhubung.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Isolator getaran adalah elemen elastis yang mengurangi transmisi gaya dinamis dari mesin ke struktur. Dalam model massa-pegas sederhana, m adalah massa yang ditopang dalam kg, k adalah kekakuan efektif dalam N/m, dan fₙ adalah frekuensi alami dalam Hz; model ini mengabaikan redaman dan interaksi kompleks dengan struktur.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Frekuensi alami model massa-pegas: fₙ = (1 ÷ 2π)√(k ÷ m). Prosedur: tentukan massa yang benar-benar ditopang; dapatkan kekakuan efektif isolator pada beban kerja dari data pabrikan; hitung fₙ; bandingkan dengan frekuensi eksitasi dan harmoniknya; hindari operasi berkepanjangan dekat resonansi tanpa analisis lebih lanjut. Rumus ini merupakan model awal, bukan prediksi lengkap tingkat kebisingan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah HPU bermassa efektif 80 kg ditopang isolator dengan kekakuan efektif total 200.000 N/m. fₙ = (1 ÷ 2π)√(200.000 ÷ 80) = (1 ÷ 6,283)√2.500 = 50 ÷ 6,283 = 7,96 Hz. Hasil ini adalah perkiraan frekuensi alami model sederhana yang perlu dibandingkan dengan frekuensi eksitasi aktual. Latihan: Massa efektif 100 kg ditopang isolator dengan kekakuan efektif total 160.000 N/m. Hitung frekuensi alami model massa-pegas dalam Hz.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan frekuensi alami sederhana tidak menghitung redaman, resonansi struktur bangunan, spektrum eksitasi, atau tingkat kebisingan. Pemilihan akhir isolator dan evaluasi getaran harus menggunakan data pabrikan serta analisis sesuai kondisi instalasi.</p>
  <h4>Keterkaitan</h4>
  <p>Penempatan isolator harus selaras dengan tata letak komponen servis pada Subbab D dan tidak boleh mengganggu penyanggaan pipa pada Subbab C. Koneksi pipa dan selang perlu ditinjau bersama dudukan agar isolasi tidak dijembatani secara mekanis.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan kekakuan satu isolator sebagai kekakuan total beberapa isolator dapat menghasilkan frekuensi alami yang keliru; gunakan kekakuan efektif gabungan sesuai konfigurasi dan pembagian beban. Mengabaikan pipa kaku yang menjembatani dudukan dapat membuat isolator terpasang tetapi getaran tetap diteruskan ke struktur.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Selang Fleksibel (Hose), Sambungan (Fitting), dan Proteksi Ledakan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pemilihan, pemasangan, penyambungan, perlindungan, dan inspeksi selang fleksibel pada unit tenaga hidrolik. Fokusnya adalah menjaga keselamatan dan keandalan jalur fluida bertekanan tanpa menguraikan perancangan internal pompa, katup proporsional atau servo, maupun aktuator secara mendalam; topik tersebut dibahas dalam buku lain pada rumpun Hidrolik, Pneumatik, dan Daya Fluida.</p>
  <details>
  <summary><h3>A. Konstruksi selang hidrolik, peringkat tekanan kerja, dan faktor keamanan 4:1</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan lapisan utama selang hidrolik dan makna peringkat tekanan kerja. Pembahasan menekankan pemilihan selang berdasarkan kondisi operasi, bukan hanya ukuran nominalnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta dapat mengidentifikasi lapisan selang dan membedakan tekanan kerja dari tekanan pecah. Peserta dapat memeriksa rasio tekanan pecah terhadap tekanan kerja berdasarkan data pabrikan.</p>
  <h4>Poin bahasan</h4>
  <p>Selang hidrolik umumnya tersusun atas tabung dalam yang kompatibel dengan fluida, lapisan penguat berupa serat atau kawat, serta penutup luar yang melindungi dari lingkungan. Faktor keamanan 4:1 berarti tekanan pecah minimum yang ditetapkan untuk selang adalah empat kali tekanan kerja maksimum yang tercantum, sesuai standar dan spesifikasi produk. Pemilihan juga mempertimbangkan kompatibilitas fluida, temperatur, pulsa tekanan, lingkungan, dan jenis sambungan; peringkat komponen terlemah pada rakitan membatasi tekanan sistem. (Parr, A. (2011). Hydraulics and Pneumatics: A Technician's and Engineer's Guide (3rd ed.). Butterworth-Heinemann. ISBN 978-0-08-096674-8.)</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tekanan kerja p₍w₎ adalah tekanan maksimum operasi yang diizinkan pabrikan untuk selang atau rakitan pada kondisi yang ditetapkan, dalam Pa atau MPa. Tekanan pecah p₍b₎ adalah tekanan saat selang gagal dalam pengujian destruktif, dalam Pa atau MPa. Rasio keamanan S = p₍b₎ ÷ p₍w₎ bersifat tak berdimensi; ketentuan 4:1 mensyaratkan p₍b₎ ≥ 4p₍w₎, tetapi tidak menjadikan tekanan pecah sebagai tekanan operasi yang diizinkan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>S = p₍b₎ ÷ p₍w₎. Pemeriksaan: ubah kedua tekanan ke satuan yang sama, hitung S, lalu cocokkan terhadap ketentuan pabrikan dan standar yang berlaku. Contoh konversi: 1 MPa = 10⁶ Pa; jangan menggunakan tekanan pecah sebagai dasar pengoperasian.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: selang bertekanan kerja 20 MPa memiliki tekanan pecah minimum yang disyaratkan 4 × 20 MPa = 80 MPa. Jika data uji menyatakan tekanan pecah 84 MPa, maka S = 84 ÷ 20 = 4,2 dan rasio memenuhi 4:1; tekanan operasi tetap dibatasi 20 MPa. Latihan: selang memiliki p₍w₎ = 16 MPa dan p₍b₎ = 68 MPa. Hitung S dan tentukan apakah rasio 4:1 terpenuhi.</p>
  <h4>Batas Cakupan</h4>
  <p>Rasio 4:1 bukan izin untuk mengoperasikan selang pada tekanan pecah atau melampaui tekanan kerja. Penetapan tekanan operasi dan pemilihan rakitan tetap mengikuti data pabrikan, standar yang berlaku, serta kondisi sistem.</p>
  <h4>Keterkaitan</h4>
  <p>Pembaca perlu memahami tekanan dan satuannya sebelum menilai spesifikasi selang. Setelah pemilihan, subbab B menghubungkan spesifikasi tersebut dengan praktik perutean yang mencegah kerusakan.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum adalah menganggap tekanan pecah sebagai tekanan kerja yang aman atau menerapkan rasio 4:1 tanpa memeriksa rakitan lengkap. Hindari kesalahan dengan membandingkan tekanan kerja maksimum sistem terhadap peringkat rakitan dan ketentuan pabrikan.</p>
  </details>
  <details>
  <summary><h3>B. Kaidah perutean selang: radius tekuk minimum, pencegahan puntir, dan kelonggaran</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas cara merutekan selang agar tekukan, puntiran, tarikan, dan gesekan tidak memperpendek umur pakainya. Pengaruh ukuran saluran dan laju aliran terhadap kecepatan serta rugi tekanan diperkenalkan sebagai pertimbangan perutean.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta dapat menentukan apakah radius tekuk aktual memenuhi nilai minimum pabrikan dan mengenali tanda pemasangan selang yang terpuntir. Peserta dapat menghitung kecepatan aliran dan memperkirakan rugi tekanan lurus dengan persamaan Darcy–Weisbach.</p>
  <h4>Poin bahasan</h4>
  <p>Radius tekuk minimum harus diambil dari data pabrikan dan diukur pada sisi dalam tekukan sesuai metode yang ditetapkan; tekukan terlalu tajam dapat merusak penguat dan membatasi aliran. Rute selang perlu mencegah puntiran, tarikan pada sambungan, gesekan dengan benda bergerak, serta kelonggaran berlebih yang dapat menyebabkan selang terjepit atau berayun. Untuk pemeriksaan awal aliran dalam segmen lurus, gunakan Re = ρvD ÷ μ dan Δp = f(L ÷ D)(ρv² ÷ 2); rugi sambungan dan kondisi transien perlu dinilai terpisah. (Esposito, A. (2009). Fluid Power with Applications (7th ed.). Pearson. ISBN 978-0-13-513690-4.)</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Q adalah debit dalam m³/s; A adalah luas penampang dalam m²; v adalah kecepatan rata-rata dalam m/s; D adalah diameter dalam selang dalam m; ρ adalah massa jenis fluida dalam kg/m³; μ adalah viskositas dinamis dalam Pa·s; Re adalah bilangan Reynolds tak berdimensi; f adalah faktor gesek Darcy tak berdimensi; L adalah panjang segmen lurus dalam m; Δp adalah rugi tekanan dalam Pa. Persamaan ini mengasumsikan aliran tunak dan fluida Newtonian; gunakan f yang sesuai dengan keadaan aliran dan kekasaran.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>A = πD² ÷ 4; v = Q ÷ A; Re = ρvD ÷ μ; Δp = f(L ÷ D)(ρv² ÷ 2). Contoh prosedur: tentukan diameter dalam dari data selang, ubah debit ke m³/s dan panjang ke m, hitung A lalu v, hitung Re, tentukan f sesuai kondisi aliran, kemudian hitung Δp. Periksa radius tekuk aktual terhadap batas minimum pabrikan, pastikan tanda orientasi selang tidak berputar, dan sediakan kelonggaran secukupnya untuk gerak serta perubahan panjang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk Q = 30 L/menit = 0,0005 m³/s, D = 0,012 m, ρ = 850 kg/m³, μ = 0,03 Pa·s, L = 2 m, dan f = 0,04, luas A = π(0,012 m)² ÷ 4 = 0,0001131 m². Kecepatan v = 0,0005 ÷ 0,0001131 = 4,42 m/s; Re = 850 × 4,42 × 0,012 ÷ 0,03 ≈ 1.503; Δp = 0,04 × (2 ÷ 0,012) × (850 × 4,42² ÷ 2) ≈ 55.300 Pa = 0,0553 MPa. Ini hanya rugi segmen lurus dengan f yang diasumsikan. Latihan: untuk Q = 24 L/menit, D = 0,010 m, ρ = 900 kg/m³, μ = 0,036 Pa·s, L = 1,5 m, dan f = 0,035, hitung v, Re, serta Δp dalam Pa.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan segmen lurus tidak menggantikan evaluasi rugi pada tekukan, sambungan, perubahan penampang, denyutan, atau aliran transien. Nilai radius tekuk dan batas kecepatan yang diizinkan harus mengikuti data pabrikan dan persyaratan sistem.</p>
  <h4>Keterkaitan</h4>
  <p>Pemahaman tekanan kerja dari subbab A diperlukan untuk memilih selang yang tepat sebelum dirutekan. Geometri ujung selang dan jenis penyekat yang dibahas pada subbab C menentukan bagaimana rute berakhir di sambungan.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengukur radius pada sisi luar selang atau memutar selang untuk menyelaraskan sambungan dapat menyebabkan tekukan berlebih atau puntiran. Gunakan penandaan orientasi saat perakitan, ukur sesuai petunjuk pabrikan, dan jangan menyimpulkan rugi keseluruhan hanya dari segmen lurus.</p>
  </details>
  <details>
  <summary><h3>C. Jenis sambungan ulir dan penyekat: JIC 37°, ORFS, BSPP, dan flensa SAE</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan sambungan berdasarkan bentuk bidang penyekat dan sistem ulirnya. Penekanan diberikan pada identifikasi, pencocokan, dan pemeriksaan rakitan untuk mencegah kebocoran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta dapat mengenali ciri penyekatan JIC 37°, ORFS, BSPP, dan flensa SAE. Peserta dapat memilih sambungan yang cocok berdasarkan standar, ukuran, tekanan, dan jenis penyekat yang ditetapkan.</p>
  <h4>Poin bahasan</h4>
  <p>JIC menyekat melalui kontak permukaan kerucut 37°, sedangkan ORFS menggunakan cincin O pada permukaan datar. BSPP memiliki ulir paralel dan memerlukan metode penyekatan yang sesuai dengan desain sambungannya, misalnya cincin O atau washer; ulirnya tidak boleh dianggap menyekat sendiri. Flensa SAE memakai bidang penyekat dan elemen elastomer yang sesuai dengan konfigurasi flensa; komponen dari standar berbeda tidak boleh dipaksakan meskipun ulir tampak serupa. (Parr, A. (2011). Hydraulics and Pneumatics: A Technician's and Engineer's Guide (3rd ed.). Butterworth-Heinemann. ISBN 978-0-08-096674-8.)</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sambungan adalah perangkat mekanis yang menghubungkan selang dengan komponen atau jalur fluida. Sudut kerucut JIC dinyatakan 37°; BSPP berarti ulir pipa paralel British Standard Pipe Parallel; ORFS berarti O-ring Face Seal; flensa SAE adalah sambungan flensa yang mengikuti konfigurasi standar SAE. Ukuran ulir, diameter, sudut, jenis cincin O, tekanan kerja, dan torsi pemasangan merupakan parameter spesifik produk.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tidak ada persamaan universal untuk menyamakan sambungan yang berbeda. Prosedur identifikasi: bersihkan dan periksa ujung sambungan; identifikasi bentuk bidang penyekat, ukuran dan jenis ulir, serta elemen penyekat; cocokkan seluruhnya dengan katalog atau standar; periksa kondisi permukaan dan cincin O; pasang dengan alat dan torsi yang ditentukan pabrikan. Jangan menentukan torsi hanya dari diameter ulir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pemeriksaan menunjukkan ujung selang memiliki kerucut 37° dan ukuran yang cocok dengan port JIC 37° menurut katalog. Identifikasi itu mengarahkan pemilihan pasangan JIC dengan geometri dan peringkat tekanan yang sama; penyekatan berlangsung pada permukaan kerucut, bukan dengan menambahkan pita ulir. Latihan: satu port teridentifikasi sebagai ORFS ukuran tertentu dari katalog dan ujung selang yang tersedia adalah JIC 37° dengan ulir nominal serupa. Tentukan apakah keduanya boleh dipasangkan langsung dan jelaskan dasar keputusan.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini tidak memberikan tabel ukuran, nilai torsi universal, atau prosedur pemesinan sambungan; semuanya bergantung pada standar dan katalog pabrikan. Perancangan manifold dan komponen kontrol yang terhubung dibahas pada bagian atau buku lain.</p>
  <h4>Keterkaitan</h4>
  <p>Pemilihan sambungan harus mengikuti tekanan kerja dan jenis selang yang dibahas pada subbab A serta orientasi rute pada subbab B. Sambungan yang benar juga menjadi bagian penting dari pencegahan pelepasan selang pada subbab D.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum adalah menyamakan dua sambungan karena diameter ulir tampak sama atau menggunakan pita ulir pada sambungan yang menyekat di bidang kontak. Hindari kesalahan dengan mengidentifikasi sistem penyekat dan standar secara terpisah sebelum perakitan.</p>
  </details>
  <details>
  <summary><h3>D. Prosedur perlindungan terhadap ledakan selang: selongsong pelindung dan penambat</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan perlindungan personel dan lingkungan sekitar dari kebocoran, semburan, atau pelepasan selang. Selongsong dan penambat dipilih sebagai perlindungan tambahan, bukan sebagai pengganti desain serta pemasangan yang benar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta dapat mengidentifikasi paparan personel terhadap potensi semburan dan menentukan kebutuhan pelindung atau penambat. Peserta dapat menerapkan pemeriksaan dasar sebelum mengembalikan jalur ke layanan.</p>
  <h4>Poin bahasan</h4>
  <p>Penilaian risiko mencakup tekanan, kemungkinan kegagalan, arah semburan, keberadaan personel, suhu fluida, serta kerusakan akibat gesekan atau benturan. Selongsong pelindung yang sesuai dapat menahan atau mengarahkan semburan sesuai spesifikasi produsennya, sedangkan penambat atau sistem pengekang dapat mengurangi pergerakan selang jika terlepas; keduanya harus dipasang tanpa mengganggu radius tekuk dan pemeriksaan. Sebelum pekerjaan, matikan sumber energi, lepaskan tekanan tersimpan dengan prosedur yang disetujui, amankan mesin, lalu verifikasi kondisi tanpa mengandalkan pemeriksaan dengan tangan. (Esposito, A. (2009). Fluid Power with Applications (7th ed.). Pearson. ISBN 978-0-13-513690-4.)</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Selongsong pelindung adalah pelindung tambahan di sekitar selang yang dirancang untuk mengurangi paparan terhadap semburan atau abrasi sesuai spesifikasi produk. Penambat adalah perangkat yang membatasi gerak selang atau rakitan saat terjadi pelepasan. Proteksi adalah lapisan pengendalian risiko; efektivitasnya bergantung pada peringkat, pemasangan, inspeksi, dan kesesuaiannya dengan bahaya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tidak ada rumus tunggal yang menetapkan tingkat proteksi. Prosedur operasional: identifikasi bahaya dan zona paparan; pilih selongsong serta penambat dengan peringkat dan konfigurasi yang sesuai; pasang mengikuti instruksi pabrikan tanpa menutup titik inspeksi penting; amankan dan lepaskan tekanan sebelum pekerjaan; setelah pemasangan, periksa sambungan, pengekang, rute, dan kebocoran menggunakan metode aman yang disetujui.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: selang bertekanan kerja 18 MPa melintas di dekat area kerja personel. Penilaian menemukan potensi semburan ke arah area tersebut; tindakan yang dipilih adalah mengubah rute agar menjauhi personel, menambahkan selongsong berperingkat sesuai sistem, serta memasang penambat yang disetujui pabrikan. Tekanan 18 MPa tidak digunakan untuk menebak kemampuan selongsong; peringkat harus diverifikasi pada dokumen produk. Latihan: sebuah selang bergerak memiliki tekanan kerja 12 MPa dan berada di dekat permukaan panas. Tentukan tiga pemeriksaan atau tindakan proteksi yang perlu dilakukan sebelum mesin dioperasikan.</p>
  <h4>Batas Cakupan</h4>
  <p>Selongsong dan penambat tidak menjamin penahanan seluruh jenis kebocoran atau kegagalan, dan tidak menghilangkan bahaya fluida bertekanan. Pemilihan harus mengikuti penilaian risiko, standar keselamatan, serta petunjuk produsen.</p>
  <h4>Keterkaitan</h4>
  <p>Pemasangan proteksi bergantung pada identifikasi selang dan sambungan dari subbab A sampai C. Risiko sisa berupa injeksi fluida dan respons darurat dibahas pada subbab E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap selongsong sebagai alasan untuk mengabaikan kebocoran atau memakai penambat yang tidak sesuai dapat meningkatkan risiko. Verifikasi peringkat dan pemasangan, serta hentikan penggunaan rakitan yang menunjukkan kerusakan.</p>
  </details>
  <details>
  <summary><h3>E. Bahaya injeksi fluida bertekanan tinggi ke kulit dan tindakan keselamatan darurat</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menerangkan bahwa luka tusuk kecil akibat fluida hidrolik dapat menyembunyikan cedera berat. Materi mengutamakan penghentian paparan, pertolongan medis segera, dan penyampaian informasi yang tepat kepada petugas kesehatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta dapat mengenali dugaan cedera injeksi fluida sebagai keadaan darurat medis. Peserta dapat menyebutkan tindakan awal yang aman dan menjelaskan tindakan yang tidak boleh dilakukan.</p>
  <h4>Poin bahasan</h4>
  <p>Kebocoran halus bertekanan dapat menembus kulit dan memasukkan fluida ke jaringan, meskipun luka tampak kecil atau nyeri awalnya terbatas. Jika dicurigai terjadi injeksi, hentikan pekerjaan dan cari pertolongan medis darurat segera; beri tahu petugas bahwa cedera melibatkan injeksi fluida hidrolik bertekanan dan sediakan informasi jenis fluida jika aman. Jangan menunda pemeriksaan, memencet luka, memotong jaringan, atau mencoba mengeluarkan fluida sendiri; pengendalian sumber energi dan penanganan mesin dilakukan oleh personel berwenang. (Esposito, A. (2009). Fluid Power with Applications (7th ed.). Pearson. ISBN 978-0-13-513690-4.)</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Cedera injeksi fluida adalah penetrasi fluida ke dalam kulit atau jaringan akibat tekanan, termasuk melalui luka yang tampak kecil. Kondisi ini merupakan keadaan darurat medis; tingkat keparahannya tidak dapat dinilai hanya dari ukuran luka atau penampilan awal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tidak ada perhitungan yang menggantikan tindakan medis. Prosedur darurat: jauhkan korban dari sumber bahaya tanpa memaparkan penolong; hentikan dan isolasi sumber energi jika aman serta sesuai kewenangan; hubungi layanan medis darurat; jelaskan dugaan injeksi fluida bertekanan dan jenis fluida; jangan menyentuh kebocoran atau melakukan tindakan invasif; dokumentasikan waktu kejadian dan serahkan informasi keselamatan produk kepada tenaga medis bila tersedia.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: seorang teknisi menemukan luka tusuk kecil pada tangan setelah memeriksa kebocoran saat sistem bertekanan. Ia menghentikan pekerjaan, meminta bantuan medis darurat, memberi tahu petugas bahwa mungkin terjadi injeksi oli hidrolik bertekanan, dan tidak memencet atau mengiris luka. Latihan: seorang pekerja mengalami dugaan injeksi fluida dengan luka yang tampak kecil dan belum terasa nyeri berat. Sebutkan empat tindakan awal yang harus dilakukan.</p>
  <h4>Batas Cakupan</h4>
  <p>Materi ini adalah panduan keselamatan awal, bukan diagnosis, pertolongan medis profesional, atau prosedur perawatan luka. Keputusan klinis dan perawatan hanya dilakukan oleh tenaga kesehatan yang kompeten.</p>
  <h4>Keterkaitan</h4>
  <p>Pengetahuan tentang perlindungan selang pada subbab D membantu mengurangi paparan, tetapi tidak menggantikan respons medis. Subbab F melanjutkan pencegahan melalui inspeksi dan penggantian selang sebelum kegagalan.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan berbahaya adalah menunggu gejala memburuk karena luka tampak kecil atau mencoba mencari kebocoran dengan tangan. Perlakukan setiap dugaan injeksi sebagai keadaan darurat dan gunakan metode aman untuk mendeteksi kebocoran.</p>
  </details>
  <details>
  <summary><h3>F. Kriteria inspeksi keausan, penuaan ozon, dan jadwal penggantian selang berkala</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menyusun pemeriksaan selang berdasarkan kondisi fisik, lingkungan, riwayat penggunaan, dan rekomendasi pabrikan. Jadwal penggantian diperlakukan sebagai bagian dari program pemeliharaan yang terdokumentasi, bukan angka universal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta dapat mencatat tanda kerusakan yang memerlukan evaluasi atau penggantian selang. Peserta dapat menyusun jadwal inspeksi dan penggantian yang mempertimbangkan rekomendasi pabrikan serta tingkat risiko.</p>
  <h4>Poin bahasan</h4>
  <p>Inspeksi mencari retak, abrasi, sayatan, kebocoran, gelembung, perubahan bentuk, korosi atau kerusakan fitting, penguat terbuka, serta tanda pengerasan atau pelunakan yang tidak normal. Penuaan ozon dapat tampak sebagai retak permukaan, terutama pada selang yang terpapar ozon, panas, sinar matahari, atau lingkungan yang mempercepat penuaan; pemeriksaan dilakukan pada kondisi aman dan tanpa melenturkan selang secara berlebihan. Catat tanggal pemasangan, jam operasi jika tersedia, kondisi lingkungan, temuan, dan tindakan; jadwal penggantian mengikuti petunjuk pabrikan, standar, inspeksi, serta kebijakan keselamatan fasilitas. (Parr, A. (2011). Hydraulics and Pneumatics: A Technician's and Engineer's Guide (3rd ed.). Butterworth-Heinemann. ISBN 978-0-08-096674-8.)</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Inspeksi adalah pemeriksaan terencana terhadap kondisi selang, sambungan, rute, dan pelindung. Penuaan ozon adalah kerusakan elastomer akibat paparan ozon yang dapat memicu retak permukaan. Kriteria penggantian adalah kondisi atau batas waktu yang ditetapkan berdasarkan spesifikasi pabrikan, standar, hasil inspeksi, dan penilaian risiko; tidak ada interval universal yang berlaku untuk semua selang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tidak ada rumus umur pakai universal. Prosedur: identifikasi selang dan tanggal pemasangan; amankan sistem dan lepaskan tekanan sesuai prosedur; periksa seluruh panjang selang, ujung, sambungan, dan pelindung; dokumentasikan temuan; keluarkan dari layanan bila ditemukan kondisi yang tidak dapat diterima menurut pabrikan atau aturan fasilitas; tentukan interval inspeksi dan penggantian berdasarkan rekomendasi tertulis serta riwayat kondisi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sebuah selang dipasang pada 1 Januari dan diperiksa setiap bulan sesuai program fasilitas. Pada pemeriksaan 1 April ditemukan retak permukaan dan abrasi hingga lapisan penguat terlihat; selang dikeluarkan dari layanan dan diganti dengan rakitan yang sesuai, bukan ditambal untuk digunakan kembali. Catatan inspeksi memuat tanggal, identitas selang, temuan, dan tindakan. Latihan: selang dipasang pada 15 Februari dan diperiksa setiap 30 hari. Tentukan tanggal tiga inspeksi berikutnya dan sebutkan dua temuan yang mengharuskan evaluasi segera.</p>
  <h4>Batas Cakupan</h4>
  <p>Interval bulanan pada contoh hanya ilustrasi program, bukan ketentuan universal. Umur penggantian, kriteria penerimaan, dan tindakan perbaikan harus mengikuti standar, rekomendasi pabrikan, serta kebijakan keselamatan setempat.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menggunakan pengetahuan tentang konstruksi, perutean, sambungan, dan proteksi dari subbab A sampai D. Hasil inspeksi menjadi masukan bagi pemeliharaan unit tenaga hidrolik dan pengendalian risiko keseluruhan sistem.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum adalah menetapkan satu masa pakai untuk semua selang atau tetap memakai selang yang penguatnya terlihat karena belum mencapai tanggal penggantian. Gunakan kriteria kondisi dan rekomendasi pabrikan, serta dokumentasikan keputusan pengeluaran dari layanan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Komisioning, Pemantauan Kondisi, dan Pemecahan Masalah HPU</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pemeriksaan pra-start-up, pembuangan udara, pengujian bertahap, penetapan data dasar kondisi, diagnosis gangguan, dan pemeliharaan HPU. Cakupannya meliputi reservoir, filter, pendingin, akumulator, pipa, selang, dan sambungan sebagai bagian unit tenaga. Bab ini tidak menguraikan perancangan internal pompa, katup proporsional atau servo, maupun aktuator secara mendalam; topik tersebut dibahas dalam buku lain pada rumpun Hidrolik, Pneumatik, dan Daya Fluida.</p>
  <details>
  <summary><h3>A. Daftar periksa pra-start-up: arah putar pompa, level oli, dan pengisian awal</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan pemeriksaan kondisi HPU sebelum pompa dijalankan, termasuk kecocokan arah putar, kecukupan oli, kebersihan, dan kesiapan jalur isap. Perhatian khusus diberikan pada pengisian awal untuk mengurangi risiko kerusakan akibat kekurangan oli atau udara terperangkap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun dan menjalankan daftar periksa pra-start-up secara berurutan serta menentukan volume reservoir awal dari debit pompa dengan asumsi rasio yang dinyatakan. Pembaca juga mampu menjelaskan alasan verifikasi arah putar dan level oli sebelum pengoperasian.</p>
  <h4>Poin bahasan</h4>
  <p>Pemeriksaan mencakup kekencangan sambungan, kondisi reservoir, level dan jenis oli, kebersihan breather, posisi katup, serta kesiapan return line dan saluran isap; arah putar diverifikasi terhadap penandaan pabrikan sebelum motor dijalankan. Pengisian awal dilakukan dengan oli bersih melalui perangkat filtrasi yang sesuai, lalu pompa dan jalur yang disyaratkan pabrikan dipastikan terisi sebelum start. Sebagai pedoman awal, volume reservoir dapat diperkirakan sebesar 3–5 kali debit pompa per menit, kemudian dikonfirmasi berdasarkan waktu tinggal, pelepasan udara, disipasi panas, dan kebutuhan sistem. Daftar periksa dan praktik keselamatan pengoperasian merupakan bagian penting dari pekerjaan teknisi (Parr, A. (2011). Hydraulics and Pneumatics: A Technician's and Engineer's Guide (3rd ed.). Butterworth-Heinemann. ISBN 978-0-08-096674-8).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Debit pompa Q adalah volume fluida yang dipindahkan per satuan waktu, bersatuan L/min atau m³/s. Volume reservoir Vᵣ adalah volume nominal oli yang ditampung, bersatuan L atau m³; pedoman rasio awal ditulis Vᵣ = kQ, dengan k berdimensi menit dan bernilai 3–5 menit apabila Q dinyatakan dalam L/min. Level oli adalah tinggi permukaan fluida yang dibaca pada indikator dalam kondisi dan posisi yang ditentukan pabrikan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Vᵣ = kQ, dengan Q dalam L/min, k dalam menit, dan Vᵣ dalam L. Prosedur: (1) isolasi sumber energi dan lakukan penguncian keselamatan; (2) cocokkan arah putar motor dengan tanda pada unit; (3) periksa level, jenis, dan kebersihan oli; (4) isi reservoir melalui filtrasi yang sesuai hingga level awal yang ditetapkan; (5) pastikan jalur isap terisi dan tidak ada kebocoran; (6) jalankan singkat sesuai petunjuk pabrikan, hentikan, lalu periksa kembali level dan kebocoran.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk debit pompa Q = 20 L/min dan pilihan k = 4 min, volume reservoir awal Vᵣ = kQ = 4 × 20 = 80 L. Kisaran pedoman untuk k = 3–5 min adalah 60–100 L; pemilihan akhir perlu mempertimbangkan panas, pemisahan udara, dan tata letak HPU. Latihan: debit pompa 15 L/min dan dipilih k = 3,5 min; hitung volume reservoir awal yang disarankan.</p>
  <h4>Batas Cakupan</h4>
  <p>Rasio 3–5 kali debit merupakan pedoman perkiraan, bukan pengganti validasi kapasitas termal, waktu tinggal, atau persyaratan pabrikan. Subbab ini tidak membahas desain internal pompa maupun motor penggerak secara mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Pemahaman debit, level oli, dan kondisi jalur isap menjadi prasyarat untuk prosedur pembuangan udara pada Subbab B. Hasil pemeriksaan awal juga menjadi acuan untuk pencatatan kondisi dasar pada Subbab C.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah mengalikan debit dalam L/min dengan angka rasio tanpa memahami bahwa hasilnya merupakan volume dalam L jika rasio dinyatakan dalam menit. Hindari menganggap arah putar dapat dipastikan dari posisi kabel saja; verifikasi tanda putar dan petunjuk pabrikan sebelum pengoperasian.</p>
  </details>
  <details>
  <summary><h3>B. Prosedur pembuangan udara (bleeding) dan pengujian tekanan bertahap</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas pembuangan udara dari reservoir, jalur, dan titik pembuangan yang disediakan pabrikan, disusul pengujian tekanan secara bertahap. Pengujian dilakukan dengan pemantauan kebocoran, suara, getaran, dan respons tekanan tanpa melampaui batas komponen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun urutan bleeding yang aman dan menjelaskan kapan unit harus dihentikan untuk pemeriksaan. Pembaca mampu menghitung perubahan volume gas akumulator untuk proses politropik dengan tekanan absolut dan indeks politropik yang diberikan.</p>
  <h4>Poin bahasan</h4>
  <p>Udara dikeluarkan melalui titik pembuangan yang dirancang untuk tujuan tersebut, mengikuti petunjuk pabrikan dan prosedur isolasi energi; sambungan tidak boleh dilonggarkan sembarangan ketika sistem bertekanan. Setelah sirkulasi awal, tekanan dinaikkan bertahap sambil memeriksa kebocoran, respons pengukur, kebisingan, dan kestabilan aliran; tahap berikutnya hanya dilakukan jika hasil pemeriksaan aman. Perubahan volume gas akumulator dapat diperkirakan dengan hubungan politropik, dengan tekanan dinyatakan sebagai tekanan absolut dan kondisi termal dipertimbangkan. Prosedur commissioning dan keselamatan sistem tenaga fluida dibahas dalam rujukan teknisi dan insinyur (Esposito, A. (2009). Fluid Power with Applications (7th ed.). Pearson. ISBN 978-0-13-513690-4).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Bleeding adalah proses mengeluarkan udara atau gas yang tidak dikehendaki dari bagian sistem yang ditentukan. Dalam persamaan politropik p₁V₁ⁿ = p₂V₂ⁿ, p adalah tekanan absolut dalam Pa atau bar absolut, V adalah volume gas dalam m³ atau L, dan n adalah indeks politropik tak berdimensi. Untuk perhitungan ini p₁, p₂, V₁, dan V₂ merujuk pada keadaan awal dan akhir gas dalam akumulator.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hubungan politropik: p₁V₁ⁿ = p₂V₂ⁿ, sehingga V₂ = V₁(p₁/p₂)^(1/n). Prosedur: (1) pastikan rangkaian sesuai diagram dan area aman; (2) gunakan titik bleeding yang ditetapkan pabrikan; (3) jalankan unit pada kondisi awal yang diizinkan dan keluarkan udara secara terkendali; (4) hentikan bila muncul kebocoran, bunyi abnormal, atau tekanan tidak stabil; (5) naikkan tekanan dalam tahap yang ditentukan prosedur kerja, catat hasil tiap tahap, dan jangan melampaui rating komponen; (6) lepaskan tekanan dengan cara yang ditentukan sebelum membuka sambungan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Akumulator memiliki volume gas awal V₁ = 10 L pada p₁ = 100 bar absolut. Jika tekanan akhir p₂ = 200 bar absolut dan n = 1,4, maka V₂ = 10 × (100/200)^(1/1,4) = 10 × 0,6095 ≈ 6,10 L. Perhitungan ini mengasumsikan gas mengikuti proses politropik dengan indeks tetap. Latihan: V₁ = 8 L, p₁ = 80 bar absolut, p₂ = 160 bar absolut, dan n = 1,4; hitung V₂.</p>
  <h4>Batas Cakupan</h4>
  <p>Persamaan politropik merupakan model gas dan tidak menggantikan prosedur pengisian, pemeriksaan, atau rating akumulator dari pabrikan. Pembahasan tidak mencakup perancangan internal pompa atau penyetelan katup proporsional dan servo.</p>
  <h4>Keterkaitan</h4>
  <p>Pra-start-up pada Subbab A harus selesai sebelum bleeding dan pengujian tekanan dilakukan. Setelah udara dibuang dan tekanan diuji, parameter suhu, tekanan diferensial, kebisingan, dan kebersihan dicatat sebagai data dasar pada Subbab C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan tekanan ukur langsung dalam persamaan gas tanpa mengubahnya menjadi tekanan absolut dapat menghasilkan volume yang keliru. Hindari pula menaikkan tekanan secara mendadak atau membuka sambungan bertekanan; ikuti prosedur bertahap dan batas tekanan terendah dari komponen terkait.</p>
  </details>
  <details>
  <summary><h3>C. Pengukuran suhu, tekanan diferensial, kebisingan, dan kebersihan dasar (baseline)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan cara menetapkan data dasar kondisi HPU saat sistem beroperasi normal, termasuk suhu oli, tekanan sebelum dan sesudah filter, kebisingan, dan kebersihan fluida. Data harus disertai kondisi operasi agar dapat dibandingkan secara bermakna pada pemantauan berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mencatat parameter kondisi dasar dengan satuan dan lokasi ukur yang konsisten serta menghitung tekanan diferensial filter. Pembaca mampu menghitung energi panas dari massa, kalor jenis, dan perubahan suhu untuk menafsirkan perubahan termal sederhana.</p>
  <h4>Poin bahasan</h4>
  <p>Suhu diukur pada lokasi yang ditetapkan dan dicatat bersama suhu lingkungan, beban, serta lama operasi; tekanan diferensial filter diperoleh dari selisih pembacaan sisi hulu dan hilir. Kebisingan dicatat pada posisi, jarak, dan kondisi operasi yang konsisten, sedangkan kebersihan oli dinilai dengan metode atau kode yang dinyatakan jelas. Untuk perkiraan energi panas, hubungan Q = m·c·ΔT digunakan dengan massa m dalam kg, kalor jenis c dalam J/(kg·K), dan perubahan suhu ΔT dalam K; Q dalam J. Pengukuran dan interpretasi kondisi sistem tenaga fluida perlu mengacu pada prinsip aplikasi yang dijelaskan dalam literatur (Esposito, A. (2009). Fluid Power with Applications (7th ed.). Pearson. ISBN 978-0-13-513690-4).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Data dasar (baseline) adalah himpunan hasil ukur yang diperoleh pada kondisi operasi normal dan terdokumentasi. Tekanan diferensial filter Δp adalah p₁ − p₂, dengan p₁ tekanan hulu dan p₂ tekanan hilir dalam Pa atau bar. Dalam Q = m·c·ΔT, Q adalah energi panas dalam J, m massa dalam kg, c kalor jenis dalam J/(kg·K), dan ΔT perubahan suhu dalam K atau selisih suhu dalam °C.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tekanan diferensial: Δp = p₁ − p₂. Energi panas: Q = m·c·ΔT. Prosedur: (1) tetapkan titik ukur dan alat yang sesuai rentang; (2) jalankan HPU pada kondisi stabil yang dicatat; (3) ukur suhu, tekanan hulu dan hilir filter, kebisingan, serta kebersihan oli; (4) catat waktu, beban, suhu lingkungan, dan satuan; (5) ulangi pengukuran dengan metode yang sama untuk membandingkan perubahan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Massa oli yang dipanaskan m = 25 kg, kalor jenis c = 1,9 kJ/(kg·K), dan kenaikan suhu ΔT = 12 K. Energi panas Q = 25 × 1,9 × 12 = 570 kJ. Jika tekanan hulu filter 5,2 bar dan hilir 4,8 bar, tekanan diferensialnya 5,2 − 4,8 = 0,4 bar. Latihan: m = 18 kg, c = 2,0 kJ/(kg·K), dan ΔT = 15 K; hitung energi panas dalam kJ.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan Q = m·c·ΔT memperkirakan perubahan energi sensibel dan mengabaikan kehilangan panas serta perubahan sifat fluida. Subbab ini tidak menetapkan batas alarm universal; batas operasi dan metode pengukuran mengikuti spesifikasi komponen, alat, dan prosedur lokasi.</p>
  <h4>Keterkaitan</h4>
  <p>Pengukuran tekanan diferensial dan suhu pada subbab ini menyediakan data untuk mengenali penyumbatan filter dan gangguan termal pada Subbab D. Data dasar yang konsisten juga menjadi pembanding utama bagi pemeliharaan berbasis kondisi pada Subbab E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencatat tekanan hulu saja tidak cukup untuk menilai penurunan tekanan filter; ukur kedua sisi pada kondisi operasi yang sama. Jangan mencampur satuan kalor jenis kJ/(kg·K) dengan hasil yang dinyatakan dalam J tanpa konversi.</p>
  </details>
  <details>
  <summary><h3>D. Tabel diagnostik gangguan umum: kavitasi, panas berlebih, denyutan, dan busa</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menyajikan diagnosis awal berdasarkan gejala yang dapat diamati pada HPU dan komponen pendukungnya. Pemeriksaan diarahkan pada penyebab yang mungkin, langkah verifikasi yang aman, dan tindakan korektif tanpa menganggap satu gejala selalu memiliki satu penyebab.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan gejala kavitasi, panas berlebih, denyutan, dan busa dengan menghubungkannya pada pengamatan serta pemeriksaan yang relevan. Pembaca mampu menghitung bilangan Reynolds dan rugi tekanan pipa lurus Darcy-Weisbach pada kondisi aliran yang diberikan.</p>
  <h4>Poin bahasan</h4>
  <p>Kavitasi dapat ditelusuri melalui suara seperti kerikil, gangguan aliran, dan kondisi sisi isap; pemeriksaan mencakup level oli, sumbatan, kebocoran udara, dan hambatan saluran. Panas berlebih ditangani dengan memeriksa beban, aliran pendingin, penukar panas, level oli, dan penurunan tekanan filter; denyutan diperiksa melalui kestabilan aliran, sambungan, serta kondisi akumulator, sedangkan busa dikaitkan dengan masuknya udara, pengembalian oli, dan kondisi oli. Untuk evaluasi aliran pipa, bilangan Reynolds Re = ρvD/μ dan persamaan Darcy-Weisbach Δp = f(L/D)(ρv²/2) membantu menilai rezim aliran serta rugi tekanan pipa lurus. Diagnosis gangguan dan penerapan dasar daya fluida perlu dilakukan secara sistematis (Parr, A. (2011). Hydraulics and Pneumatics: A Technician's and Engineer's Guide (3rd ed.). Butterworth-Heinemann. ISBN 978-0-08-096674-8).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Bilangan Reynolds Re adalah rasio tak berdimensi antara pengaruh inersia dan viskositas, dengan Re = ρvD/μ; ρ adalah massa jenis dalam kg/m³, v kecepatan rata-rata dalam m/s, D diameter dalam pipa dalam m, dan μ viskositas dinamik dalam Pa·s. Dalam Darcy-Weisbach, Δp adalah rugi tekanan dalam Pa, f faktor gesek Darcy tak berdimensi, dan L panjang pipa dalam m. Untuk pipa bundar, aliran laminar umumnya memiliki Re kurang dari sekitar 2.300; rentang transisi dan turbulen perlu ditafsirkan sesuai kondisi aliran dan geometri.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Re = ρvD/μ. Δp = f(L/D)(ρv²/2); untuk aliran laminar berkembang penuh dalam pipa bundar, f = 64/Re. Prosedur diagnosis: (1) amankan dan hentikan unit jika ada gejala berbahaya; (2) catat gejala, kondisi beban, suhu, dan tekanan; (3) periksa level oli, breather, filter, jalur isap, pendingin, return line, serta sambungan; (4) bandingkan dengan data dasar; (5) lakukan koreksi yang diizinkan dan uji ulang secara bertahap. Persamaan rugi tekanan ini tidak mencakup seluruh rugi lokal pada belokan, katup, atau sambungan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Diketahui ρ = 850 kg/m³, v = 2,0 m/s, D = 0,020 m, μ = 0,030 Pa·s, dan L = 10 m. Re = (850 × 2,0 × 0,020)/0,030 = 1.133,3, sehingga pendekatan laminar dapat digunakan; f = 64/1.133,3 = 0,0565. Maka Δp = 0,0565 × (10/0,020) × (850 × 2,0²/2) = 48.025 Pa ≈ 0,480 bar. Latihan: ρ = 900 kg/m³, v = 1,5 m/s, D = 0,015 m, μ = 0,030 Pa·s, L = 8 m; hitung Re dan, dengan asumsi aliran laminar, hitung Δp menggunakan f = 64/Re.</p>
  <h4>Batas Cakupan</h4>
  <p>Persamaan yang dicontohkan menghitung rugi tekanan gesek pada pipa lurus dan tidak mencakup rugi lokal atau perubahan sifat oli akibat suhu. Diagnosis ini merupakan pemeriksaan tingkat HPU; perancangan internal pompa, katup proporsional atau servo, serta aktuator diserahkan kepada buku terkait.</p>
  <h4>Keterkaitan</h4>
  <p>Data dasar suhu dan tekanan diferensial pada Subbab C diperlukan untuk membedakan perubahan normal dari gangguan. Temuan dan tindakan korektif pada subbab ini menjadi masukan bagi jadwal inspeksi dan analisis oli berkala pada Subbab E.</p>
  <h4>Kesalahan umum</h4>
  <p>Faktor gesek Darcy tidak boleh tertukar dengan faktor Fanning, yang nilainya berbeda; pastikan persamaan dan definisi faktor gesek yang digunakan konsisten. Gejala bising saja tidak membuktikan kavitasi, sehingga verifikasi sisi isap, level oli, dan kondisi operasi harus dilakukan.</p>
  </details>
  <details>
  <summary><h3>E. Program pemeliharaan preventif dan analisis oli berkala berbasis kondisi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini merancang pemeliharaan preventif HPU dengan inspeksi terjadwal dan tindak lanjut berdasarkan tren kondisi. Cakupannya mencakup pemeriksaan filter, indikator clogging, breather, pendingin, akumulator, pipa, selang, sambungan, serta analisis oli berkala.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun program pemeliharaan yang menetapkan komponen, interval atau pemicu inspeksi, parameter, dan catatan tindak lanjut. Pembaca mampu menghitung rasio beta filter dan efisiensi penangkapan partikel dari jumlah partikel hulu dan hilir.</p>
  <h4>Poin bahasan</h4>
  <p>Program preventif menetapkan inspeksi visual, verifikasi level dan kebocoran, pemeriksaan indikator clogging, kondisi breather, kebersihan penukar panas, serta pemeriksaan pipa, selang, sambungan, dan perlindungan terhadap bahaya semburan atau ledakan selang. Interval berbasis waktu perlu dilengkapi pemicu berbasis kondisi, seperti perubahan tekanan diferensial, tren suhu, kebisingan, dan hasil analisis oli. Rasio beta filter pada ukuran partikel tertentu adalah jumlah partikel hulu dibagi jumlah partikel hilir; efisiensi penangkapan dihitung dari rasio tersebut dengan jumlah partikel yang sama-sama dihitung pada ukuran yang ditetapkan. Pemeliharaan dan interpretasi data harus mengikuti rekomendasi pabrikan serta praktik sistem tenaga fluida (Esposito, A. (2009). Fluid Power with Applications (7th ed.). Pearson. ISBN 978-0-13-513690-4).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio beta filter βₓ adalah Nᵤ/Nd pada ukuran partikel x μm, dengan Nᵤ jumlah partikel di hulu dan Nd jumlah partikel di hilir dalam volume sampel yang setara. Efisiensi penangkapan η = (1 − 1/βₓ) × 100%. Indikator clogging adalah perangkat yang menunjukkan kondisi penyumbatan berdasarkan parameter yang ditetapkan pabrikan, lazimnya tekanan diferensial; indikasinya perlu dibaca pada kondisi operasi yang ditentukan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>βₓ = Nᵤ/Nd. η = [(Nᵤ − Nd)/Nᵤ] × 100% = (1 − 1/βₓ) × 100%. Prosedur pemeliharaan: (1) tetapkan daftar komponen, metode, interval awal, dan penanggung jawab; (2) inspeksi serta catat level, kebocoran, kondisi selang dan sambungan, indikator filter, suhu, dan tekanan diferensial; (3) ambil sampel oli secara konsisten dan kirim untuk pengujian yang sesuai; (4) bandingkan hasil dengan data dasar, tren, serta batas pabrikan; (5) dokumentasikan tindakan dan verifikasi hasilnya. Ganti elemen filter sesuai indikator dan prosedur pabrikan, bukan semata-mata berdasarkan perkiraan visual.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada ukuran partikel tertentu, jumlah partikel hulu Nᵤ = 20.000 dan hilir Nd = 20. Maka βₓ = 20.000/20 = 1.000 dan η = (1 − 1/1.000) × 100% = 99,9%. Angka ini berlaku untuk ukuran partikel dan kondisi pengujian yang dinyatakan, bukan semua ukuran partikel. Latihan: Nᵤ = 5.000 dan Nd = 25 pada ukuran partikel yang sama; hitung βₓ dan efisiensi penangkapan.</p>
  <h4>Batas Cakupan</h4>
  <p>Rasio beta bergantung pada ukuran partikel dan metode pengujian, sehingga tidak dapat dibandingkan tanpa memastikan dasar pengukuran yang sama. Penetapan ambang kontaminasi, interval penggantian, dan prosedur keselamatan selang harus mengacu pada pabrikan serta standar yang berlaku; bab ini tidak merancang elemen filter atau akumulator secara internal.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menggunakan data dasar pada Subbab C dan hasil diagnosis pada Subbab D untuk menentukan pemicu pemeliharaan berbasis kondisi. Temuan pemeliharaan dapat menjadi masukan bagi komisioning ulang dan penetapan data dasar setelah perbaikan.</p>
  <h4>Kesalahan umum</h4>
  <p>Rasio beta bukan persentase efisiensi; efisiensi harus dihitung dengan η = (1 − 1/βₓ) × 100%. Hindari menyimpulkan filter tersumbat hanya dari indikator tanpa memeriksa kondisi operasi dan membaca tekanan diferensial sesuai petunjuk pabrikan.</p>
  </details>
</details>
