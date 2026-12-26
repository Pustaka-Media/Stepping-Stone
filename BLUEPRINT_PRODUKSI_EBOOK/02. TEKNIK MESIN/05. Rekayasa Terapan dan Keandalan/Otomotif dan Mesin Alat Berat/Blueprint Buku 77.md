<h1>Dari Kopling ke Gardan: Transmisi dan Drivetrain</h1>

<h2>Daftar Bab Buku 77</h2>

<p><strong>Batas Cakupan:</strong> Buku ini membahas mekanika pemindah tenaga (drivetrain): alur torsi dan efisiensi, kopling gesek kering dan torque converter, transmisi manual (roda gigi helical dan sinkromesh), transmisi otomatis planetari, CVT, DCT, AMT, poros kopel (driveshaft, U-joint, CV joint), final drive dan diferensial (terbuka, LSD, locker), sistem 4WD/AWD, transmisi truk/alat berat (powershift, multi-range, hidrostatis), diagnosis gejala (slip, flare, shudder, bunyi, getaran), pelumasan, dan perawatan preventif. Detail kontrol elektronik berada di Bidang 04 Kelistrikan; powertrain hibrida/EV lanjutan dirujuk ke Buku 24.</p>

<details>
<summary><h2>Bab 1: Alur Torsi dan Arsitektur Drivetrain Kendaraan</h2></summary>
<p><strong>Catatan:</strong> Memetakan perjalanan tenaga dari poros engkol mesin melalui kopling, transmisi, driveshaft, dan gardan hingga menjadi gaya dorong di roda.</p>
  <details>
  <summary><h3>A. Enam blok utama pemindah tenaga</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi fungsi berurutan mesin, kopling/torque converter, transmisi, driveshaft, final drive/diferensial, dan setengah poros (half-shaft).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi fungsi berurutan mesin, kopling/torque converter, transmisi, driveshaft, final drive/diferensial, dan setengah poros (half-shaft).</p>
  <h4>Poin bahasan</h4><p>Drivetrain menyesuaikan torsi dan putaran mesin agar kendaraan sanggup menanjak kuat sekaligus melaju efisien di jalan datar. (Gillespie, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>T_roda = T_mesin × i_trans × i_gardan × eta.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung rasio total dengan mengalikan rasio gigi aktif dan final drive. 2. Kalikan efisiensi mekanis eta untuk mendapat torsi aktual roda.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: mesin bertorsi 150 N·m pada gigi 1 (i_trans = 3,5) dan gardan (i_gardan = 4,0) dengan eta = 0,90 menghasilkan T_roda = 150 × 3,5 × 4,0 × 0,90 = 1.890 N·m. Hitung T_roda pada gigi 5 (i_trans = 0,8).</p>
  <h4>Batas Cakupan</h4><p>Konsep pemindah tenaga dasar.</p>
  <h4>Keterkaitan</h4><p>Pembuka utama seluruh Buku 77.</p>
  <h4>Kesalahan umum</h4><p>Mengira transmisi dapat menciptakan tenaga (daya) lebih besar daripada keluaran mesin.</p>
  </details>
  <details>
  <summary><h3>B. Konfigurasi FWD, RWD, AWD, dan 4WD</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan efisiensi ruang, distribusi bobot, serta keunggulan traksi keempat tata letak penggerak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan dan memverifikasi pokok bahasan berikut: membandingkan efisiensi ruang, distribusi bobot, serta keunggulan traksi keempat tata letak penggerak.</p>
  <h4>Poin bahasan</h4><p>FWD unggul pada efisiensi ruang dan traksi salju/hujan ringan, RWD unggul pada keseimbangan distribusi bobot dan beban tarik, sedangkan AWD/4WD memaksimalkan traksi empat roda. (Halderman, 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>FF (FWD), FR (RWD), AWD (full-time), 4WD (part-time + transfer case).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi posisi mesin (transversal vs longitudinal). 2. Periksa ada tidaknya poros kopel panjang dan transfer case.</p>
  <h4>Contoh &amp; latihan</h4><p>Mobil kota kompak memakai mesin melintang FWD dengan transaxle agar lantai kabin lega tanpa terowongan gardan tinggi. Mengapa truk barang berat hampir selalu memakai penggerak RWD atau 4WD?</p>
  <h4>Batas Cakupan</h4><p>Klasifikasi arsitektur kendaraan.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan konteks Bab 6-8.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan sistem AWD harian otomatis dengan 4WD berpengunci penuh untuk lumpur ekstrem.</p>
  </details>
  <details>
  <summary><h3>C. Efisiensi mekanis dan rugi parasitik drivetrain</h3></summary>
  <p><strong>Catatan:</strong> Memahami porsi kehilangan daya akibat gesekan roda gigi, pengadukan oli, bantalan, dan sambungan universal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan dan memverifikasi pokok bahasan berikut: memahami porsi kehilangan daya akibat gesekan roda gigi, pengadukan oli, bantalan, dan sambungan universal.</p>
  <h4>Poin bahasan</h4><p>Semakin banyak pasangan gigi dan belokan sudut (misal gardan hipoid dan transfer case), semakin besar rugi daya drivetrain. (Gillespie, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>eta_FWD ≈ 0,90-0,93; eta_RWD ≈ 0,85-0,90; eta_AWD ≈ 0,80-0,86.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung daya di roda = daya mesin × eta. 2. Pahami perbedaan angka tenaga mesin (flywheel HP) vs tenaga roda (wheel HP di dyno).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: mesin berdaya 100 kW pada mobil RWD (eta = 0,86) menyalurkan daya sekitar 86 kW ke ban; sisa 14 kW berubah menjadi panas di oli transmisi dan gardan. Hitung daya roda pada mobil AWD (eta = 0,82).</p>
  <h4>Batas Cakupan</h4><p>Estimasi efisiensi mekanis rata-rata.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan kebutuhan pendingin oli transmisi.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan angka flywheel HP brosur langsung dengan hasil uji dynamometer roda.</p>
  </details>
  <details>
  <summary><h3>D. Kebutuhan rasio gigi: tanjakan curam vs jalan tol</h3></summary>
  <p><strong>Catatan:</strong> Menghitung rentang rasio (ratio spread) agar mesin tetap bekerja pada putaran torsi puncak dan hemat bahan bakar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan dan memverifikasi pokok bahasan berikut: menghitung rentang rasio (ratio spread) agar mesin tetap bekerja pada putaran torsi puncak dan hemat bahan bakar.</p>
  <h4>Poin bahasan</h4><p>Gigi rendah melipatgandakan torsi untuk start awal dan menanjak; gigi overdrive (rasio di bawah 1,0) menurunkan rpm mesin saat melaju kencang. (Gillespie, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>Ratio spread = i_gigi1 / i_gigi_tertinggi; Overdrive = i kurang dari 1,0.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung kecepatan kendaraan dari rpm mesin, rasio total, dan keliling ban. 2. Evaluasi rpm cruising 100 km/jam.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: pada rasio total 3,2 dan keliling ban 2,0 m, putaran mesin 2.000 rpm (33,3 rps) memberi laju 33,3/3,2 × 2,0 = 20,8 m/s (~75 km/jam). Hitung laju kendaraan bila rasio total 2,4.</p>
  <h4>Batas Cakupan</h4><p>Menghubungkan Buku 76 (radius ban) ke transmisi.</p>
  <h4>Keterkaitan</h4><p>Landasan untuk memahami transmisi Bab 3-5.</p>
  <h4>Kesalahan umum</h4><p>Menganggap jumlah gigi lebih banyak selalu mempercepat akselerasi puncak jika rasio total sama.</p>
  </details>
  <details>
  <summary><h3>E. Batas cakupan terhadap Buku 75, Buku 76, dan bidang Kelistrikan</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan batas bahasan Buku 77 pada mekanika penyalur torsi dari kopling hingga gardan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan dan memverifikasi pokok bahasan berikut: menegaskan batas bahasan Buku 77 pada mekanika penyalur torsi dari kopling hingga gardan.</p>
  <h4>Poin bahasan</h4><p>Detail kemudi/suspensi berada di Buku 75, ban/roda di Buku 76, kontrol elektronik kompleks transmisi otomatis di Bidang 04 Kelistrikan, dan detail powertrain EV/hibrida lanjutan di Buku 24. (Halderman, 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>Buku 77 = mekanika kopling, transmisi, driveshaft, diferensial, dan diagnosis.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Fokuskan kajian pada cara kerja mekanis, perawatan oli, dan diagnosis gejala slip/bising/getar. 2. Rujuk Bidang 04 untuk rangkaian solenoid TCU rinci.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat menganalisis getaran lantai, gunakan Buku 76 untuk cek roda dan Buku 77 untuk cek poros kopel serta CV joint. Sebutkan satu topik EV yang dirujuk ke Buku 24.</p>
  <h4>Batas Cakupan</h4><p>Menjaga bebas tumpang tindih lintas buku.</p>
  <h4>Keterkaitan</h4><p>Menyambung seri Buku 75 → 76 → 77.</p>
  <h4>Kesalahan umum</h4><p>Mencari skema pemrograman ECU elektronik penuh di dalam buku mekanika drivetrain.</p>
  </details>
  <details>
  <summary><h3>F. Standar keselamatan servis drivetrain</h3></summary>
  <p><strong>Catatan:</strong> Menekankan pengamanan jack stand, ganjal roda, suhu oli panas, dan risiko bagian berputar saat servis kolong.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan dan memverifikasi pokok bahasan berikut: menekankan pengamanan jack stand, ganjal roda, suhu oli panas, dan risiko bagian berputar saat servis kolong.</p>
  <h4>Poin bahasan</h4><p>Pekerjaan melepas transmisi atau gardan melibatkan beban logam ratusan kilogram yang wajib ditopang dongkrak transmisi khusus. (Halderman, 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>Transmission jack; wheel chock; pelindung mata terhadap tetesan oli panas.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ganjal roda dan pastikan posisi transmisi aman sebelum melepas baut kopel. 2. Biarkan oli transmisi sedikit mendingin sebelum dikuras.</p>
  <h4>Contoh &amp; latihan</h4><p>Melepas baut poros kopel saat roda tidak diganjal pada tanah sedikit miring dapat membuat mobil langsung menggelinding menimpa teknisi. Sebutkan satu bahaya melepas transmisi berat hanya memakai dongkrak lantai biasa.</p>
  <h4>Batas Cakupan</h4><p>Prosedur K3 bengkel otomotif dasar.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 1 dan membuka sistem kopling Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Masuk ke kolong mobil untuk melepas driveshaft tanpa mengganjal keempat roda.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Kopling Gesek dan Kopling Fluida (Torque Converter)</h2></summary>
<p><strong>Catatan:</strong> Membandingkan penghubung daya mekanis pedal (kopling kering) dengan penghubung hidrodinamik (torque converter).</p>
  <details>
  <summary><h3>A. Konstruksi dan fungsi kopling gesek tunggal kering</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan flywheel, pelat kopling (clutch disc), pressure plate, diafragma pegas, dan release bearing.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan flywheel, pelat kopling (clutch disc), pressure plate, diafragma pegas, dan release bearing.</p>
  <h4>Poin bahasan</h4><p>Kopling gesek menyambung dan memutus torsi mesin secara halus saat start awal serta perpindahan gigi transmisi manual. (Halderman, 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>Flywheel; friction lining; diaphragm spring; release/throw-out bearing.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa tebal kampas dan kondisi pegas peredam torsi (torsional damper springs). 2. Periksa permukaan flywheel terhadap bekas panas (hot spots).</p>
  <h4>Contoh &amp; latihan</h4><p>Pegas kecil melingkar di tengah pelat kopling berfungsi meredam getaran denyut pembakaran mesin agar tidak diteruskan keras ke gigi transmisi. Mengapa menahan pedal kopling setengah tertekan terus-menerus cepat membakar kampas?</p>
  <h4>Batas Cakupan</h4><p>Kopling standar mobil manual.</p>
  <h4>Keterkaitan</h4><p>Pembuka Bab 2 (Kopling).</p>
  <h4>Kesalahan umum</h4><p>Menjadikan pedal kopling sebagai tempat sandaran kaki kiri saat melaju di jalan tol.</p>
  </details>
  <details>
  <summary><h3>B. Perhitungan kapasitas torsi kopling gesek</h3></summary>
  <p><strong>Catatan:</strong> Menghitung torsi maksimum yang mampu disalurkan pelat kopling sebelum mengalami selip.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan dan memverifikasi pokok bahasan berikut: menghitung torsi maksimum yang mampu disalurkan pelat kopling sebelum mengalami selip.</p>
  <h4>Poin bahasan</h4><p>Kapasitas torsi bergantung pada koefisien gesek kampas, gaya tekan pegas diafragma, jumlah bidang gesek, dan jari-jari efektif pelat. (Gillespie, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>T_c = mu × F_clamp × n_bidang × r_efektif.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan satuan gaya N dan jari-jari m. 2. Kalikan faktor n = 2 untuk dua sisi kampas pelat tunggal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: pelat kopling tunggal (n=2) dengan mu = 0,35, gaya tekan F = 4.500 N, dan r_efektif = 0,10 m mampu menahan torsi T_c = 0,35 × 4500 × 2 × 0,10 = 315 N·m. Hitung kapasitas torsi bila mu turun ke 0,22 akibat terkena rembesan oli mesin.</p>
  <h4>Batas Cakupan</h4><p>Model tekanan seragam sederhana.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ukuran kampas ke gejala kopling selip Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan tenaga mesin turbo besar tanpa meningkatkan gaya tekan atau mutu pelat kopling.</p>
  </details>
  <details>
  <summary><h3>C. Aktuator kopling: kabel mekanis versus hidrolik</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan perawatan dan rasa pedal kopling kabel terhadap master-slave cylinder hidrolik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan dan memverifikasi pokok bahasan berikut: membandingkan perawatan dan rasa pedal kopling kabel terhadap master-slave cylinder hidrolik.</p>
  <h4>Poin bahasan</h4><p>Sistem hidrolik lebih ringan diinjak dan menyetel otomatis keausan kampas namun membutuhkan pemeriksaan kebocoran cairan dan bleeding udara. (Halderman, 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>Master cylinder; slave cylinder; DOT 3/4 brake fluid.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Cek ketinggian reservoir cairan kopling dan rembesan di bawah pedal/transmisi. 2. Buang udara bila pedal terasa empuk dan gigi sulit masuk.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sistem hidrolik terpakai bersama reservoir rem, kebocoran slave cylinder kopling dapat ikut menurunkan level minyak rem secara bertahap. Sebutkan satu tanda awal kabel kopling sudah serabut dan hampir putus.</p>
  <h4>Batas Cakupan</h4><p>Melengkapi sistem aktuasi Bab 2A.</p>
  <h4>Keterkaitan</h4><p>Membantu diagnosis gigi keras Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan bunyi mencicit atau pedal yang semakin berat hingga kabel putus di tanjakan.</p>
  </details>
  <details>
  <summary><h3>D. Kopling fluida dan torque converter pada transmisi otomatis</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara impeller, turbine, dan stator menyalurkan serta melipatgandakan torsi lewat aliran fluida ATF.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan dan memverifikasi pokok bahasan berikut: menjelaskan cara impeller, turbine, dan stator menyalurkan serta melipatgandakan torsi lewat aliran fluida ATF.</p>
  <h4>Poin bahasan</h4><p>Stator mengarahkan balik aliran oli dari turbine menuju impeller sehingga menghasilkan pelipatgandaan torsi (stall torque ratio ~1,8-2,5×) saat mobil mulai bergerak. (Halderman, 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>Impeller (pump); Turbine; Stator (one-way clutch); ATF.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pahami bahwa perbedaan putaran impeller dan turbine menghasilkan geseran fluida halus bebas hentakan. 2. Jaga suhu ATF agar tidak mendidih saat macet menanjak.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat lampu merah dan rem diinjak dalam posisi D, impeller berputar bersama mesin sementara turbine diam sehingga seluruh energi geser berubah menjadi panas di dalam ATF. Mengapa transmisi otomatis dapat berjalan pelan (creep) saat rem dilepas?</p>
  <h4>Batas Cakupan</h4><p>Penghubung hidrodinamik standar transmisi otomatis.</p>
  <h4>Keterkaitan</h4><p>Prasyarat langsung bagi transmisi otomatis Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Melakukan stall test terlalu lama (lebih dari 5 detik) yang dapat menghanguskan ATF.</p>
  </details>
  <details>
  <summary><h3>E. Lock-up clutch pada torque converter modern</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan penguncian mekanis langsung antara mesin dan poros input transmisi pada kecepatan jelajah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan dan memverifikasi pokok bahasan berikut: menjelaskan penguncian mekanis langsung antara mesin dan poros input transmisi pada kecepatan jelajah.</p>
  <h4>Poin bahasan</h4><p>Lock-up clutch menghilangkan rugi selip fluida di jalan tol sehingga memangkas konsumsi bahan bakar secara nyata dan menurunkan suhu ATF. (Halderman, 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>TCC = Torque Converter Clutch; direct mechanical lock.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Amati penurunan rpm tipis (~200-400 rpm) saat TCC mengunci di sekitar 60-80 km/jam. 2. Periksa gejala bergetar (shudder) jika oli ATF tua.</p>
  <h4>Contoh &amp; latihan</h4><p>Tanpa lock-up clutch, selip permanen sekitar 5% di jalan tol akan terus membuang bahan bakar dan memanaskan transmisi tanpa guna. Sebutkan satu gejala khas ketika permukaan kopling lock-up mulai selip atau bergetar.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 2 dan membuka transmisi manual Bab 3.</p>
  <h4>Keterkaitan</h4><p>Jembatan ke efisiensi transmisi Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan ATF hitam pekat melampaui jadwal ganti hingga TCC selip dan bergetar (shudder).</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Transmisi Manual: Roda Gigi dan Sinkromesh</h2></summary>
<p><strong>Catatan:</strong> Menguraikan susunan poros input-counter-output, gigi miring (helical), dan cara kerja cincin sinkromesh.</p>
  <details>
  <summary><h3>A. Susunan poros input, countershaft, dan output</h3></summary>
  <p><strong>Catatan:</strong> Memetakan aliran torsi pada tiap tingkat gigi termasuk posisi netral, gigi langsung (1:1), dan gigi mundur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan aliran torsi pada tiap tingkat gigi termasuk posisi netral, gigi langsung (1:1), dan gigi mundur.</p>
  <h4>Poin bahasan</h4><p>Sebagian besar gigi maju memakai pasangan helical yang selalu berhubungan (constant mesh), sementara pengunci dog clutch memilih gigi mana yang menyambung ke poros output. (Halderman, 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>Input shaft; countershaft (layshaft); output shaft; idler gear (mundur).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Lacak jalur dua pasangan roda gigi (kecuali gigi 1:1 langsung) untuk menghitung rasio. 2. Perhatikan gigi tambahan idler yang membalik arah putar mundur.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada transmisi RWD klasik, gigi 4 umumnya mengunci langsung poros input ke output (rasio 1,00:1) sehingga efisiensi mencapai puncak karena beban memintas countershaft. Mengapa gigi mundur sering mengeluarkan bunyi mendengung khas?</p>
  <h4>Batas Cakupan</h4><p>Mekanisme dasar gearbox manual.</p>
  <h4>Keterkaitan</h4><p>Pembuka Bab 3 (Transmisi Manual).</p>
  <h4>Kesalahan umum</h4><p>Memaksa memasukkan gigi mundur ketika kendaraan masih sedikit menggelinding maju.</p>
  </details>
  <details>
  <summary><h3>B. Cara kerja cincin sinkromesh (synchronizer)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana gesekan kerucut kuningan menyamakan kecepatan poros dan gigi sebelum selongsong pengunci bergeser.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan dan memverifikasi pokok bahasan berikut: menjelaskan bagaimana gesekan kerucut kuningan menyamakan kecepatan poros dan gigi sebelum selongsong pengunci bergeser.</p>
  <h4>Poin bahasan</h4><p>Tanpa sinkromesh, pengemudi harus melakukan teknik double-clutching untuk menyamakan putaran gigi agar tidak beradu keras (krek). (Halderman, 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>Synchronizer hub; sleeve; blocker ring (kuningan/karbon); dog teeth.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gunakan oli transmisi manual dengan spesifikasi API GL-4 yang ramah logam kuningan bila diminta pabrikan. 2. Injak penuh kopling saat berpindah gigi.</p>
  <h4>Contoh &amp; latihan</h4><p>Penggunaan oli gardan EP ekstrem (GL-5) tertentu pada transmisi manual bersinkromesh kuningan dapat mengikis permukaan cincin sinkromesh secara kimiawi. Sebutkan gejala utama saat blocker ring gigi 2 mulai aus.</p>
  <h4>Batas Cakupan</h4><p>Komponen kenyamanan pindah gigi.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 3A ke pemilihan oli Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengisi sembarang oli gardan GL-5 ke semua transmisi manual tanpa memeriksa manual servis.</p>
  </details>
  <details>
  <summary><h3>C. Roda gigi lurus (spur) versus gigi miring (helical)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan tingkat kebisingan, kapasitas torsi, serta timbulnya gaya dorong aksial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan dan memverifikasi pokok bahasan berikut: membandingkan tingkat kebisingan, kapasitas torsi, serta timbulnya gaya dorong aksial.</p>
  <h4>Poin bahasan</h4><p>Gigi miring memiliki kontak bertahap sehingga jauh lebih senyap untuk gigi maju, namun menimbulkan gaya aksial yang menuntut bantalan tirus/bola penahan. (Gillespie, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>Helix angle; axial thrust load.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa kondisi bantalan ujung poros bila terdengar suara mendengung meningkat di gigi tertentu. 2. Pahami alasan gigi mundur memakai gigi lurus yang lebih murah.</p>
  <h4>Contoh &amp; latihan</h4><p>Truk atau mobil balap kadang memakai gigi lurus (straight-cut) karena bebas gaya aksial dan efisiensi sedikit lebih tinggi walau bersuara melolong keras. Sebutkan satu alasan mobil harian memilih gigi helical di semua gigi maju.</p>
  <h4>Batas Cakupan</h4><p>Pemilihan geometri gigi transmisi.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 3A.</p>
  <h4>Kesalahan umum</h4><p>Menganggap suara dengungan halus di semua gigi maju hanya karena karakter normal mobil baru.</p>
  </details>
  <details>
  <summary><h3>D. Shift linkage, kabel pemindah, dan detent mechanism</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan fungsi mekanisme bola pegas penahan agar gigi tidak mudah terlepas (pop-out) ke netral.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan dan memverifikasi pokok bahasan berikut: menjelaskan fungsi mekanisme bola pegas penahan agar gigi tidak mudah terlepas (pop-out) ke netral.</p>
  <h4>Poin bahasan</h4><p>Kelonggaran bushing tuas atau kabel pemindah membuat rasa tuas lembek dan gigi sulit tepat pada jalurnya. (Halderman, 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>Shift fork; detent ball/spring; interlock pin (pencegah dua gigi masuk bersamaan).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa keausan bushing karet tuas persneling bila posisi gigi terasa longgar. 2. Periksa bantalan ujung poros bila gigi melompat sendiri ke netral saat lepas gas.</p>
  <h4>Contoh &amp; latihan</h4><p>Pin interlock mekanis di dalam kotak transmisi memastikan tidak mungkin dua gigi aktif bersamaan yang dapat langsung mengunci roda belakang di jalan tol. Sebutkan satu penyebab umum gigi 3 terasa berat masuk tetapi lancar bila tuas agak digeser.</p>
  <h4>Batas Cakupan</h4><p>Sistem kontrol mekanis pemindah gigi.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ke diagnosis Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menyandarkan tangan kanan terus-menerus di atas tuas persneling (mempercepat aus shift fork).</p>
  </details>
  <details>
  <summary><h3>E. Rasio gigi mundur dan perhitungan kecepatan kendaraan</h3></summary>
  <p><strong>Catatan:</strong> Menghitung putaran roda dan kecepatan maksimum teoretis pada setiap tingkat gigi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan dan memverifikasi pokok bahasan berikut: menghitung putaran roda dan kecepatan maksimum teoretis pada setiap tingkat gigi.</p>
  <h4>Poin bahasan</h4><p>Gigi 1 memiliki rasio terbesar untuk menanjak dan berakselerasi; gigi tertinggi memiliki rasio terkecil agar mesin berputar tenang di kecepatan tol. (Gillespie, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>v (km/jam) = (RPM × 60 × Keliling_ban_m) / (i_trans × i_gardan × 1000).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Masukkan RPM mesin, keliling ban dalam meter, dan rasio total. 2. Bandingkan lompatan RPM antar-gigi saat berpindah naik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: pada 3.000 rpm, keliling ban 2,0 m, i_gardan = 4,0, dan gigi 1 (i_trans = 3,5): v = (3000 × 60 × 2,0) / (3,5 × 4,0 × 1000) = 25,7 km/jam. Hitung kecepatan pada gigi 5 (i_trans = 0,8) di rpm yang sama.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 3 dan membuka transmisi otomatis Bab 4.</p>
  <h4>Keterkaitan</h4><p>Penerapan kuantitatif langsung Bab 1D.</p>
  <h4>Kesalahan umum</h4><p>Mencabut kopling atau mengoper turun dari gigi 5 langsung ke gigi 1 di kecepatan tinggi (over-revving).</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Transmisi Otomatis Konvensional (Planetary Gear)</h2></summary>
<p><strong>Catatan:</strong> Memahami cara kerja set roda gigi planetari, pita rem/kopling basah, serta pentingnya suhu dan mutu ATF.</p>
  <details>
  <summary><h3>A. Arsitektur dasar set roda gigi planetari (Ravigneaux/Simpson)</h3></summary>
  <p><strong>Catatan:</strong> Mengenal tiga komponen inti: sun gear, planet carrier, dan ring gear beserta mode tahan-putar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenal tiga komponen inti: sun gear, planet carrier, dan ring gear beserta mode tahan-putar.</p>
  <h4>Poin bahasan</h4><p>Transmisi otomatis tidak menggeser roda gigi secara aksial, melainkan menahan atau mengunci salah satu elemen planetari memakai kopling basah dan pita rem. (Halderman, 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>Sun gear (dalam); Planet gears + Carrier; Ring gear (luar).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pahami aturan kombinasi: menahan ring + memutar sun = reduksi besar; mengunci dua elemen = rasio 1:1; menahan carrier = putar balik mundur.</p>
  <h4>Contoh &amp; latihan</h4><p>Perpindahan gigi pada planetari berlangsung tanpa memutus total aliran daya ke roda sehingga terasa sangat mulus dibanding transmisi manual. Sebutkan satu keuntungan kemasan utama susunan gigi planetari koaksial.</p>
  <h4>Batas Cakupan</h4><p>Pengantar mekanisme planetari.</p>
  <h4>Keterkaitan</h4><p>Pembuka Bab 4 (Transmisi Otomatis).</p>
  <h4>Kesalahan umum</h4><p>Mengira transmisi otomatis memiliki poros input-countershaft terpisah seperti transmisi manual.</p>
  </details>
  <details>
  <summary><h3>B. Kopling basah (multi-plate clutch) dan rem pita (band)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana tekanan oli hidrolik mengunci cakram gesek majemuk terendam ATF untuk mengaktifkan tiap gigi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan dan memverifikasi pokok bahasan berikut: menjelaskan bagaimana tekanan oli hidrolik mengunci cakram gesek majemuk terendam ATF untuk mengaktifkan tiap gigi.</p>
  <h4>Poin bahasan</h4><p>Serangkaian pelat baja dan kampas tipis terendam oli menyalurkan torsi besar dalam ruang sempit dengan disipasi panas lebih baik dari kopling kering. (Halderman, 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>Multi-plate wet clutch; brake band; servo piston.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Jaga kebersihan filter ATF agar katup kontrol tidak tersumbat partikel gesek. 2. Hindari menahan mobil di tanjakan memakai gas (slip).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika tekanan hidrolik turun akibat filter tersumbat atau sil piston mengeras, kopling basah akan selip dan cepat gosong menghitamkan warna ATF. Mengapa bau hangus manis pada dipstick ATF adalah tanda peringatan serius?</p>
  <h4>Batas Cakupan</h4><p>Komponen pengunci torsi internal.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ke perawatan oli Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan perpindahan gigi yang mulai menyentak (flare/bang) sampai kampas habis.</p>
  </details>
  <details>
  <summary><h3>C. Peran valve body, solenoid, dan sinyal kontrol (ringkas)</h3></summary>
  <p><strong>Catatan:</strong> Memahami bagaimana otak hidrolik-elektronik mengarahkan aliran ATF sesuai posisi gas dan kecepatan kendaraan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan dan memverifikasi pokok bahasan berikut: memahami bagaimana otak hidrolik-elektronik mengarahkan aliran ATF sesuai posisi gas dan kecepatan kendaraan.</p>
  <h4>Poin bahasan</h4><p>Transmisi otomatis modern menggunakan katup solenoid elektronik untuk mengatur kehalusan perpindahan gigi secara adaptif. (Halderman, 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>Valve body; shift solenoid; line pressure; TCM/TCU.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa kelayakan oli dan konektor kabel eksternal sebelum menyimpulkan kerusakan mekanis. 2. Rujuk Bidang 04 Kelistrikan untuk detail rangkaian elektronik TCU.</p>
  <h4>Contoh &amp; latihan</h4><p>Kotoran serbuk halus logam yang menumpuk di dalam saluran sempit valve body dapat membuat satu katup macet sehingga satu tingkat gigi terasa lambat masuk atau menyentak. Sebutkan batas bahasan elektronik transmisi yang dirujuk ke Bidang 04.</p>
  <h4>Batas Cakupan</h4><p>Batas cakupan mekanis vs elektronik.</p>
  <h4>Keterkaitan</h4><p>Menjaga bebas duplikasi dengan Bidang 04.</p>
  <h4>Kesalahan umum</h4><p>Langsung melakukan overhaul total padahal kerusakan hanya berasal dari satu solenoid luar.</p>
  </details>
  <details>
  <summary><h3>D. Pendinginan ATF dan bahaya panas berlebih (overheating)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa panas adalah pembunuh nomor satu umur transmisi otomatis terutama saat macet atau menarik beban.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan dan memverifikasi pokok bahasan berikut: menjelaskan mengapa panas adalah pembunuh nomor satu umur transmisi otomatis terutama saat macet atau menarik beban.</p>
  <h4>Poin bahasan</h4><p>Kenaikan suhu ATF melampaui batas optimal (~90-100 °C) mempercepat oksidasi oli dan pengerasan sil karet dalam hitungan bulan. (Halderman, 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>ATF cooler (di dalam radiator atau eksternal); batas panas tipikal ~110-120 °C.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pasang cooler ATF tambahan bila kendaraan sering menarik trailer atau melewati jalur pegunungan berat. 2. Pastikan kisi radiator bebas kotoran.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada mobil berpendingin oli transmisi menyatu radiator, kebocoran sekat internal dapat mencampur air pendingin (coolant) ke dalam ATF membentuk cairan merah muda susu yang cepat merusak lem kampas. Mengapa kebocoran silang radiator-ATF bersifat darurat?</p>
  <h4>Batas Cakupan</h4><p>Manajemen termal transmisi otomatis.</p>
  <h4>Keterkaitan</h4><p>Menerapkan kewaspadaan panas Bab 2D.</p>
  <h4>Kesalahan umum</h4><p>Menyiksa transmisi otomatis towing beban berat di tanjakan panjang menggunakan gigi D tanpa pindah ke mode rendah.</p>
  </details>
  <details>
  <summary><h3>E. Park pawl dan keselamatan parkir di tanjakan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan fungsi pasak kecil mekanis yang mengunci poros output saat tuas berada di posisi 'P'.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan dan memverifikasi pokok bahasan berikut: menjelaskan fungsi pasak kecil mekanis yang mengunci poros output saat tuas berada di posisi 'P'.</p>
  <h4>Poin bahasan</h4><p>Park pawl tidak dirancang menahan bobot mobil penuh sendirian di tanjakan curam tanpa bantuan rem parkir tangan/kaki. (Halderman, 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>Parking pawl; parking gear; parking brake.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Di tanjakan: berhenti → tarik rem parkir kuat → lepas pedal rem sebentar agar beban pindah ke rem parkir → baru geser ke P. 2. Lakukan sebaliknya saat berangkat.</p>
  <h4>Contoh &amp; latihan</h4><p>Bunyi 'jedug' keras saat menarik tuas keluar dari posisi P di tanjakan menandakan seluruh beban mobil menumpu pada satu pasak logam kecil di dalam transmisi. Mengapa mengandalkan P saja di tanjakan berbahaya?</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 4 dan membuka CVT &amp; DCT Bab 5.</p>
  <h4>Keterkaitan</h4><p>Kebiasaan perawatan harian pengemudi.</p>
  <h4>Kesalahan umum</h4><p>Memindahkan tuas ke posisi P sebelum roda mobil benar-benar berhenti total.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Transmisi CVT, DCT, dan AMT: Pilihan Modern</h2></summary>
<p><strong>Catatan:</strong> Membandingkan prinsip kerja, keunggulan efisiensi, kelemahan rasa berkendara, dan perawatan CVT, DCT, serta AMT.</p>
  <details>
  <summary><h3>A. Transmisi CVT (Continuously Variable Transmission)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan sabuk baja dorong atau rantai di antara dua puli kerucut yang mengubah rasio secara halus tanpa hentakan gigi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan sabuk baja dorong atau rantai di antara dua puli kerucut yang mengubah rasio secara halus tanpa hentakan gigi.</p>
  <h4>Poin bahasan</h4><p>CVT menjaga mesin tetap beroperasi pada putaran paling efisien sehingga menghemat bahan bakar di lalu lintas kota padat. (Halderman, 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>Primary/secondary pulley; steel push-belt / chain; rasio kontinu.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Wajib menggunakan cairan khusus CVT (CVTF) sesuai rekomendasi pabrikan, bukan ATF biasa. 2. Hindari akselerasi hentak berulang atau beban tarik berat berlebihan.</p>
  <h4>Contoh &amp; latihan</h4><p>Berbeda dari transmisi bertingkat yang mengunci gigi baja, CVT menyalurkan torsi melalui gesekan langsung antara sabuk baja dan permukaan puli sehingga mutu fluida gesek sangat menentukan umur komponen. Sebutkan satu alasan mengapa pengemudi kadang merasakan efek 'rubber-band' pada CVT.</p>
  <h4>Batas Cakupan</h4><p>Tipe transmisi populer mobil kota modern.</p>
  <h4>Keterkaitan</h4><p>Pembuka Bab 5 (Transmisi Modern).</p>
  <h4>Kesalahan umum</h4><p>Mengisi ATF merah biasa ke transmisi CVT yang memicu sabuk selip dan hancur.</p>
  </details>
  <details>
  <summary><h3>B. Dual-Clutch Transmission (DCT) basah vs kering</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan dua poros input terpisah (gigi ganjil dan genap) yang memungkinkan perpindahan gigi super cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan dan memverifikasi pokok bahasan berikut: menguraikan dua poros input terpisah (gigi ganjil dan genap) yang memungkinkan perpindahan gigi super cepat.</p>
  <h4>Poin bahasan</h4><p>Saat mobil berjalan di gigi 2, gigi 3 sudah terpasang siap di kopling sebelah sehingga perpindahan berlangsung dalam hitungan milidetik. (Halderman, 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>Dry DCT (mobil kecil, efisien) vs Wet DCT (torsi besar, lebih tahan macet panas).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hindari kebiasaan menahan mobil merayap pelan (creeping) terlalu lama pada DCT kering. 2. Ganti oli DCT basah sesuai interval ketat.</p>
  <h4>Contoh &amp; latihan</h4><p>DCT kering memiliki efisiensi sangat tinggi dan ringan namun lebih cepat panas di kemacetan ekstrem menanjak dibanding DCT basah yang terendam oli. Mengapa mobil performa tinggi lebih memilih Wet DCT dibanding CVT?</p>
  <h4>Batas Cakupan</h4><p>Transmisi cepat dan efisien modern.</p>
  <h4>Keterkaitan</h4><p>Membandingkan Bab 5A dan Bab 2A.</p>
  <h4>Kesalahan umum</h4><p>Menahan mobil DCT kering di tanjakan memakai pedal gas tanpa menginjak rem atau rem tangan.</p>
  </details>
  <details>
  <summary><h3>C. Automated Manual Transmission (AMT / AGS)</h3></summary>
  <p><strong>Catatan:</strong> Memahami konstruksi transmisi manual standar yang pengoperasian kopling dan pemindah giginya digerakkan aktuator listrik/hidrolik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan dan memverifikasi pokok bahasan berikut: memahami konstruksi transmisi manual standar yang pengoperasian kopling dan pemindah giginya digerakkan aktuator listrik/hidrolik.</p>
  <h4>Poin bahasan</h4><p>AMT menawarkan biaya pembuatan rendah dan efisiensi mirip manual namun memiliki jeda hentakan halus saat perpindahan gigi dibanding otomatis penuh. (Halderman, 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>Aktuator kopling; aktuator shift; kontrol elektronik.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Beradaptasi dengan sedikit mengangkat pedal gas halus saat berpindah gigi agar perpindahan makin mulus. 2. Kalibrasi titik temu kopling saat servis besar.</p>
  <h4>Contoh &amp; latihan</h4><p>Kendaraan niaga kecil dan city car hemat biaya banyak memakai AMT karena konsumsi bahan bakarnya nyaris identik transmisi manual tanpa repot menginjak pedal kopling. Sebutkan satu perbedaan mendasar antara AMT dan DCT.</p>
  <h4>Batas Cakupan</h4><p>Opsi ekonomis kendaraan ringan/niaga.</p>
  <h4>Keterkaitan</h4><p>Melengkapi peta pilihan transmisi Bab 3-5.</p>
  <h4>Kesalahan umum</h4><p>Mengira hentakan jeda perpindahan AMT adalah kerusakan parah padahal karakteristik normal sistem.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan efisiensi, torsi maks, dan biaya servis</h3></summary>
  <p><strong>Catatan:</strong> Menyandingkan manual, AT konvensional, CVT, DCT, dan AMT dalam satu tabel keputusan pemilihan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan dan memverifikasi pokok bahasan berikut: menyandingkan manual, AT konvensional, CVT, DCT, dan AMT dalam satu tabel keputusan pemilihan.</p>
  <h4>Poin bahasan</h4><p>Tidak ada satu transmisi terbaik untuk semua kebutuhan: AT tangguh untuk beban berat, CVT efisien kota halus, DCT cepat sporty, dan manual murah tahan banting. (Gillespie, 2021; Halderman, 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria: Efisiensi, Halus, Torsi Maks, Biaya Servis, Kemacetan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Cocokkan jenis transmisi terhadap karakter rute utama (macet, tol, tanjakan, beban berat). 2. Pertimbangkan disiplin perawatan oli sesuai jenisnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk truk angkut berat atau SUV off-road yang sering menarik beban di medan ekstrem, transmisi otomatis planetari bertorsi besar atau manual tetap lebih terpercaya daripada CVT. Jenis transmisi apa yang paling hemat biaya perawatan jangka panjang untuk rute pedesaan menanjak?</p>
  <h4>Batas Cakupan</h4><p>Alat keputusan konsumen dan insinyur.</p>
  <h4>Keterkaitan</h4><p>Sintesis komparatif Bab 3-5.</p>
  <h4>Kesalahan umum</h4><p>Memilih mobil ber-CVT untuk menarik trailer berat di pegunungan setiap minggu.</p>
  </details>
  <details>
  <summary><h3>E. Mengapa EV menghilangkan transmisi multi-gigi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana kurva torsi datar motor listrik memungkinkan penggunaan satu rasio reduksi tetap (single-speed).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan dan memverifikasi pokok bahasan berikut: menjelaskan bagaimana kurva torsi datar motor listrik memungkinkan penggunaan satu rasio reduksi tetap (single-speed).</p>
  <h4>Poin bahasan</h4><p>Motor listrik menghasilkan torsi puncak sejak 0 rpm dan berputar hingga 15.000+ rpm sehingga tidak membutuhkan kopling maupun 6-8 tingkat gigi maju. (Gillespie, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>Single-speed reduction gear (rasio tipikal ~8:1 hingga 10:1).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pahami bahwa arah mundur EV dicapai cukup dengan membalik putaran motor secara elektronik. 2. Rujuk Buku 24 untuk detail arsitektur powertrain EV/hibrida.</p>
  <h4>Contoh &amp; latihan</h4><p>Penghapusan ratusan komponen roda gigi, kopling, dan katup hidrolik memangkas drastis kebutuhan servis oli pada mobil listrik (hanya reduksi oli sederhana). Sebutkan satu alasan mengapa sebagian kecil EV performa sangat tinggi tetap memakai transmisi 2-percepatan.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 5 dan membuka poros kopel/driveshaft Bab 6.</p>
  <h4>Keterkaitan</h4><p>Jembatan ke perbandingan EV/hibrida Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengira mobil listrik tetap memakai kopling gesek kering untuk berhenti di lampu merah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Poros Kopel (Driveshaft), U-Joint, dan CV Joint</h2></summary>
<p><strong>Catatan:</strong> Membahas penyaluran torsi melintasi sudut suspensi dan variasi panjang poros saat roda naik-turun.</p>
  <details>
  <summary><h3>A. Universal joint (U-joint) dan variasi kecepatan sudut</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa satu U-joint pada sudut miring menghasilkan fluktuasi putaran yang wajib dinetralkan U-joint kedua berfase.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa satu U-joint pada sudut miring menghasilkan fluktuasi putaran yang wajib dinetralkan U-joint kedua berfase.</p>
  <h4>Poin bahasan</h4><p>Dua U-joint pada kedua ujung driveshaft harus sejajar (in-phase) dan memiliki sudut kerja hampir sama agar getaran torsi saling meniadakan. (Gillespie, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>U-joint (cross &amp; trunnion); phasing; sudut kerja ideal 1° hingga 3°.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Beri tanda cat lurus sebelum melepas poros kopel agar tidak terbalik fase saat dipasang ulang. 2. Periksa kelonggaran bearing jarum dan celah kering gemuk.</p>
  <h4>Contoh &amp; latihan</h4><p>Memasang sambungan slip yoke kopel meleset satu gigi saja memicu dengungan getaran hebat di lantai mobil saat melaju di atas 60 km/jam. Mengapa poros kopel tidak pernah dipasang lurus mutlak 0° (karena butuh sedikit sudut gerak agar jarum bearing berputar merata)?</p>
  <h4>Batas Cakupan</h4><p>Mekanisme penyalur torsi RWD/4WD.</p>
  <h4>Keterkaitan</h4><p>Pembuka Bab 6 (Poros &amp; Sambungan).</p>
  <h4>Kesalahan umum</h4><p>Membongkar driveshaft tanpa menandai posisi sambungan spline sebelumnya.</p>
  </details>
  <details>
  <summary><h3>B. Constant Velocity (CV) joint pada mobil FWD dan suspensi independen</h3></summary>
  <p><strong>Catatan:</strong> Membedakan outer CV joint (Rzeppa, sudut belok tajam) dari inner CV joint (tripod, mampu memanjang-memendek).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan dan memverifikasi pokok bahasan berikut: membedakan outer CV joint (Rzeppa, sudut belok tajam) dari inner CV joint (tripod, mampu memanjang-memendek).</p>
  <h4>Poin bahasan</h4><p>CV joint menjaga kecepatan putar roda tetap konstan tanpa denyut bahkan ketika roda depan berbelok 40° sambil suspensi mengayun. (Halderman, 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>Rzeppa joint (outer); Tripod/plunge joint (inner); CV boot.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa kondisi karet boot CV setiap rotasi ban. 2. Segera ganti boot yang sobek sebelum pasir masuk merusak bola baja dan gemuk.</p>
  <h4>Contoh &amp; latihan</h4><p>Bunyi 'klik-klik-klik' tajam saat setir diputar penuh dan mobil digas pelan adalah tanda klasik outer CV joint sudah aus parah akibat boot robek lama. Apa gejala berbeda bila yang aus adalah inner CV joint?</p>
  <h4>Batas Cakupan</h4><p>Komponen kunci penggerak depan dan independen.</p>
  <h4>Keterkaitan</h4><p>Menyambung singkat ke diagnosis getaran Buku 76 Bab 18D.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan boot CV robek memuncratkan gemuk hingga seluruh poros as roda macet.</p>
  </details>
  <details>
  <summary><h3>C. Kecepatan kritis poros kopel dan balancing driveshaft</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bahaya lendutan resonansi (whirling) pada poros panjang berdiameter tipis yang berputar sangat cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan dan memverifikasi pokok bahasan berikut: menjelaskan bahaya lendutan resonansi (whirling) pada poros panjang berdiameter tipis yang berputar sangat cepat.</p>
  <h4>Poin bahasan</h4><p>Makin panjang poros L dan makin kecil diameternya, makin rendah kecepatan kritis resonansi putar poros tersebut. (Gillespie, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>N_kritis sebanding dengan d / L^2; center support bearing (kopel 2 bagian).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gunakan poros kopel dua bagian dengan center bearing pada truk/SUV panjang. 2. Lindungi poros dari benturan batu yang dapat membuatnya penyok dan tak seimbang.</p>
  <h4>Contoh &amp; latihan</h4><p>Truk berjarak sumbu panjang memakai driveshaft terbagi dua agar tiap segmen cukup pendek sehingga tidak mengalami resonansi whirling di kecepatan jalan tol. Mengapa penyok kecil pada pipa hollow driveshaft langsung merusak keseimbangannya?</p>
  <h4>Batas Cakupan</h4><p>Dinamika putar kecepatan tinggi.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 6A ke diagnosis getaran Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menurunkan kecepatan kritis secara tak sengaja dengan mengganti pipa tipis saat modifikasi.</p>
  </details>
  <details>
  <summary><h3>D. Flex disc (guibo) dan peredam getaran torsional</h3></summary>
  <p><strong>Catatan:</strong> Mengenal cakram karet-serat penghubung transmisi dan kopel yang meredam kejutan torsi dan kebisingan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan dan memverifikasi pokok bahasan berikut: mengenal cakram karet-serat penghubung transmisi dan kopel yang meredam kejutan torsi dan kebisingan.</p>
  <h4>Poin bahasan</h4><p>Flex disc menghilangkan suara dentingan logam saat perpindahan gigi dan mengurangi kelelahan pada poros transmisi. (Halderman, 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>Guibo / flex coupling; retak rambut karet.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa retakan karet dan kelonggaran lubang baut tiap servis besar. 2. Kencangkan baut dari sisi mur agar badan karet tidak terpuntir.</p>
  <h4>Contoh &amp; latihan</h4><p>Cakram karet guibo yang sudah retak robek bisa membiarkan ujung depan driveshaft terlepas membentur lantai kabin di kecepatan tinggi. Sebutkan satu alasan mengapa flex disc tidak tahan terhadap kontaminasi oli bocor.</p>
  <h4>Batas Cakupan</h4><p>Pelengkap peredam NVH drivetrain.</p>
  <h4>Keterkaitan</h4><p>Melengkapi desain RWD modern.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan rembesan oli belakang transmisi yang melunakkan karet flex disc.</p>
  </details>
  <details>
  <summary><h3>E. Sudut driveline pasca-modifikasi tinggi suspensi</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi akibat sudut kerja U-joint terlalu tajam pasca pemasangan lift kit truk atau SUV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan dan memverifikasi pokok bahasan berikut: mengevaluasi akibat sudut kerja U-joint terlalu tajam pasca pemasangan lift kit truk atau SUV.</p>
  <h4>Poin bahasan</h4><p>Sudut kerja U-joint berlebih mempercepat keausan bearing jarum, memicu getaran berat saat berakselerasi, dan menurunkan efisiensi. (Halderman, 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>Double-cardan (CV) driveshaft; pinion angle shim.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ukur sudut keluaran transmisi dan sudut pinion gardan. 2. Gunakan poros double-cardan atau baji koreksi bila sudut melebihi batas aman pabrikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Meninggikan suspensi pikap 4 inci tanpa mengoreksi sudut pinion gardan sering langsung menimbulkan dengungan keras saat melaju 40 hingga 70 km/jam. Sebutkan dua cara mengoreksi sudut driveline ekstrem.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 6 dan membuka final drive/diferensial Bab 7.</p>
  <h4>Keterkaitan</h4><p>Sinergi modifikasi Buku 75 Bab 14C.</p>
  <h4>Kesalahan umum</h4><p>Meninggikan mobil ekstrem tanpa mengukur ulang sudut kerja poros kopel.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Final Drive, Gardan, dan Diferensial</h2></summary>
<p><strong>Catatan:</strong> Menguraikan peran reduksi akhir, gigi hipoid, cara kerja diferensial terbuka, LSD, dan differential lock.</p>
  <details>
  <summary><h3>A. Fungsi final drive dan pasangan ring-and-pinion hipoid</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pelipatgandaan torsi akhir serta pengalihan arah putar 90° pada kendaraan RWD/AWD.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan pelipatgandaan torsi akhir serta pengalihan arah putar 90° pada kendaraan RWD/AWD.</p>
  <h4>Poin bahasan</h4><p>Gigi hipoid menggeser sumbu pinion sedikit di bawah garis tengah ring gear sehingga lantai kabin lebih rendah dan bidang kontak gigi lebih lebar. (Gillespie, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>Final drive ratio (FDR, tipikal 3,3 hingga 4,5); gigi hipoid.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Wajib memakai oli gardan khusus Hypoid API GL-5 yang tahan tekanan ekstrem (EP) akibat geser luncur tinggi. 2. Periksa pola kontak gigi (mesh pattern) saat overhaul.</p>
  <h4>Contoh &amp; latihan</h4><p>Karena gigi hipoid mengalami gesekan luncur sekaligus gelinding yang tinggi, memakai oli mesin biasa atau GL-4 rendah aditif akan cepat mengikis permukaan gigi hingga meraung. Mengapa rasio gardan lebih besar (misal 4,3) membuat mobil lebih cepat menanjak dibanding rasio 3,5?</p>
  <h4>Batas Cakupan</h4><p>Komponen inti reduksi akhir.</p>
  <h4>Keterkaitan</h4><p>Pembuka Bab 7 (Final Drive &amp; Diferensial).</p>
  <h4>Kesalahan umum</h4><p>Mengisi oli GL-4 ringan ke gardan hipoid beban berat.</p>
  </details>
  <details>
  <summary><h3>B. Cara kerja diferensial terbuka (open differential)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa roda luar harus berputar lebih cepat di tikungan namun justru selip habis di lumpur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan dan memverifikasi pokok bahasan berikut: menjelaskan mengapa roda luar harus berputar lebih cepat di tikungan namun justru selip habis di lumpur.</p>
  <h4>Poin bahasan</h4><p>Diferensial terbuka membagi torsi hampir selalu sama besar (50:50) ke kedua roda, sehingga roda yang licin langsung menyerap semua putaran sementara roda bertraksi diam. (Gillespie, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>Side gear; spider/pinion gear; hukum pembagi torsi 50:50.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pahami bahwa pada jalan kering lurus kedua roda berputar sama cepat sehingga gigi spider diam. 2. Di tikungan, gigi spider berputar untuk mengizinkan beda kecepatan kiri-kanan.</p>
  <h4>Contoh &amp; latihan</h4><p>Apabila satu roda belakang truk masuk lumpur licin (torsi tahan hanya 50 N·m), diferensial terbuka membatasi roda sebelahnya yang berdiri di aspal kering juga hanya menerima 50 N·m sehingga truk terjebak. Mengapa diferensial tetap wajib ada di mobil jalan raya?</p>
  <h4>Batas Cakupan</h4><p>Prinsip dasar pembagian putaran tikungan.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan konteks LSD dan diff lock Bab 7C.</p>
  <h4>Kesalahan umum</h4><p>Mengira diferensial terbuka mengirim 100% torsi ke roda yang memiliki cengkeraman paling kuat.</p>
  </details>
  <details>
  <summary><h3>C. Limited-Slip Differential (LSD) dan Differential Lock</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan mekanisme kopling gesek, Torsen (gigi heliks), dan pengunci penuh 100% untuk medan berat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan dan memverifikasi pokok bahasan berikut: membandingkan mekanisme kopling gesek, Torsen (gigi heliks), dan pengunci penuh 100% untuk medan berat.</p>
  <h4>Poin bahasan</h4><p>LSD membatasi selisih putaran agar torsi tetap mengalir ke roda bertraksi di tikungan atau jalan licin, sedangkan locker mengunci keras kedua poros jadi satu. (Halderman, 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>Clutch-type LSD (wajib aditif friction modifier); Torsen; E-locker/Air-locker.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gunakan diff lock hanya di medan lurus licin/lumpur dan segera matikan saat kembali ke aspal kering agar as roda tidak patah. 2. Pastikan oli LSD sesuai spesifikasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Mobil off-road yang dilengkapi pengunci diferensial mampu melangkah melewati parit meski satu rodanya terangkat melayang di udara. Mengapa membelok tajam di aspal kering dengan diff lock aktif merusak ban dan gardan?</p>
  <h4>Batas Cakupan</h4><p>Solusi traksi performa dan off-road.</p>
  <h4>Keterkaitan</h4><p>Melengkapi keterbatasan Bab 7B.</p>
  <h4>Kesalahan umum</h4><p>Mengisi oli gardan biasa tanpa friction modifier pada clutch-type LSD (memicu bunyi berdecit keras saat belok).</p>
  </details>
  <details>
  <summary><h3>D. Penyetelan backlash dan preload bearing gardan</h3></summary>
  <p><strong>Catatan:</strong> Memahami alasan suara meraung (whine) pada gardan yang terlalu rapat atau terlalu longgar celah giginya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan dan memverifikasi pokok bahasan berikut: memahami alasan suara meraung (whine) pada gardan yang terlalu rapat atau terlalu longgar celah giginya.</p>
  <h4>Poin bahasan</h4><p>Celah kecil antar-gigi (backlash, tipikal ~0,12 hingga 0,20 mm) menyediakan ruang pemuaian panas dan film oli pelumas. (Halderman, 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>Backlash; pinion bearing preload; contact pattern (Prussian blue).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ukur backlash memakai dial indicator setelah perakitan. 2. Uji pola kontak gigi memakai pasta pewarna (marking compound) pada kedua sisi gigi.</p>
  <h4>Contoh &amp; latihan</h4><p>Suara melolong yang hanya muncul saat pedal gas diinjak (drive side) dan hilang saat dilepas (coast side) biasanya menunjukkan posisi kedalaman pinion atau backlash gardan sudah tidak tepat. Mengapa penyetelan gardan wajib dilakukan secara presisi?</p>
  <h4>Batas Cakupan</h4><p>Presisi perakitan dan diagnosis bunyi.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ke diagnosis suara Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengganti bearing gardan baru tanpa mengukur ulang backlash dan pola kontak gigi.</p>
  </details>
  <details>
  <summary><h3>E. Ventilasi gardan (breather) dan masuknya air banjir</h3></summary>
  <p><strong>Catatan:</strong> Mencegah kerusakan cepat bearing gardan akibat kontaminasi air dan lumpur yang terhisap saat gardan panas masuk genangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan dan memverifikasi pokok bahasan berikut: mencegah kerusakan cepat bearing gardan akibat kontaminasi air dan lumpur yang terhisap saat gardan panas masuk genangan.</p>
  <h4>Poin bahasan</h4><p>Gardan yang panas lalu tiba-tiba terendam banjir mengalami penyusutan udara internal yang menyedot air melalui sil atau selang breather pendek. (Halderman, 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>Axle breather valve; extended breather hose; emulsi oli susu.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Segera periksa warna oli gardan setelah menerobos banjir dalam (bila putih susu, segera kuras ulang). 2. Periksa lubang breather agar tidak tersumbat lumpur kering.</p>
  <h4>Contoh &amp; latihan</h4><p>Air hanya beberapa persen di dalam oli gardan cukup membentuk karat pitting pada gigi dan mempercepat suara dengung permanen. Mengapa penggemar off-road sering memperpanjang selang breather gardan hingga setinggi ruang mesin?</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 7 dan membuka sistem AWD/4WD Bab 8.</p>
  <h4>Keterkaitan</h4><p>Tips keandalan nyata lingkungan banjir tropis.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan oli gardan tercampur air banjir terus berputar ribuan kilometer.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Sistem Penggerak 4WD, Transfer Case, dan AWD</h2></summary>
<p><strong>Catatan:</strong> Membedakan mekanisme penggerak empat roda part-time (tanpa diferensial tengah) dari AWD full-time modern.</p>
  <details>
  <summary><h3>A. Transfer case 4WD: mode 2H, 4H, N, dan 4L</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan peran gigi reduksi rendah (low range ~2:1 hingga 4:1) untuk merayap di tanjakan ekstrem dan medan berat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan peran gigi reduksi rendah (low range ~2:1 hingga 4:1) untuk merayap di tanjakan ekstrem dan medan berat.</p>
  <h4>Poin bahasan</h4><p>Mode 4L melipatgandakan seluruh torsi gigi transmisi sekaligus mengunci poros depan dan belakang untuk kekuatan merayap luar biasa. (Halderman, 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>2H (2WD High), 4H (4WD High), N (Netral), 4L (4WD Low).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gunakan 4L hanya di medan licin/curam/lambat dengan kondisi roda berhenti atau sesuai aturan manual. 2. Jangan memakai 4H part-time di aspal kering menikung.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: saat 4L aktif (rasio 2,72:1), gigi 1 (3,5:1), dan gardan (4,1:1), rasio reduksi total (crawl ratio) mencapai 2,72 × 3,5 × 4,1 = 39,0:1! Hitung crawl ratio jika transfer case diubah ke 4,0:1.</p>
  <h4>Batas Cakupan</h4><p>Kemampuan kendaraan off-road dan alat niaga.</p>
  <h4>Keterkaitan</h4><p>Pembuka Bab 8 (4WD &amp; AWD).</p>
  <h4>Kesalahan umum</h4><p>Mengaktifkan 4H part-time di jalan tol kering berbelok hingga memicu driveline wind-up.</p>
  </details>
  <details>
  <summary><h3>B. Bahaya driveline wind-up pada 4WD part-time</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan tegangan puntir parah yang menumpuk saat poros depan dan belakang dikunci tanpa diferensial tengah di aspal kering.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan dan memverifikasi pokok bahasan berikut: menjelaskan tegangan puntir parah yang menumpuk saat poros depan dan belakang dikunci tanpa diferensial tengah di aspal kering.</p>
  <h4>Poin bahasan</h4><p>Di tikungan, roda depan menempuh lintasan lebih panjang daripada roda belakang sehingga penguncian keras di aspal kering memaksa roda melompat dan mematahkan komponen. (Gillespie, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>Driveline wind-up / binding; center differential.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hanya gunakan mode 4H/4L part-time di tanah, kerikil, lumpur, atau pasir yang mengizinkan sedikit selip roda. 2. Kembalikan ke 2H segera saat kembali ke aspal kering.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika tuas 4WD terasa sangat keras ditarik kembali ke 2H setelah menikung, biasanya terjadi wind-up; mundur lurus beberapa meter di permukaan rata dapat melepas ketegangan torsinya. Sebutkan komponen tambahan yang memungkinkan AWD dipakai aman di aspal kering.</p>
  <h4>Batas Cakupan</h4><p>Aturan emas operasional 4WD.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pengenalan Bab 1B.</p>
  <h4>Kesalahan umum</h4><p>Mengira tombol 4H berfungsi sama dengan fitur stabilitas jalan tol kering.</p>
  </details>
  <details>
  <summary><h3>C. Sistem AWD full-time dan kopling tengah elektronik</h3></summary>
  <p><strong>Catatan:</strong> Memahami bagaimana mobil modern membagi torsi depan-belakang otomatis memakai kopling multi-pelat atau diferensial tengah Torsen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan dan memverifikasi pokok bahasan berikut: memahami bagaimana mobil modern membagi torsi depan-belakang otomatis memakai kopling multi-pelat atau diferensial tengah Torsen.</p>
  <h4>Poin bahasan</h4><p>Sensor kecepatan keempat roda mendeteksi selip halus lalu langsung mengalirkan torsi ke sumbu belakang dalam hitungan milidetik. (Halderman, 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>Haldex/multi-plate coupling; Torsen center diff; torque vectoring.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Wajib menjaga keseragaman ukuran ban keempat roda sesuai Bab 7D Buku 76. 2. Ganti oli kopling AWD sesuai jadwal pabrikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Banyak SUV perkotaan modern berjalan hampir 100% sebagai penggerak depan di jalan tol kering untuk menghemat bahan bakar, lalu mengaktifkan roda belakang seketika saat hujan atau akselerasi cepat. Sebutkan satu dampak jika satu ban baru berbeda jauh ukurannya dari tiga ban lain pada mobil AWD.</p>
  <h4>Batas Cakupan</h4><p>Teknologi penggerak empat roda modern.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ke toleransi keliling ban Buku 76.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan truk derek angkat dua roda (wheel-lift) untuk mobil AWD penuh (merusak kopling tengah).</p>
  </details>
  <details>
  <summary><h3>D. Torque vectoring untuk kelincahan menikung</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pengiriman torsi lebih besar ke roda luar belakang guna membantu mobil membelok lebih tajam dan mengurangi understeer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan dan memverifikasi pokok bahasan berikut: menjelaskan pengiriman torsi lebih besar ke roda luar belakang guna membantu mobil membelok lebih tajam dan mengurangi understeer.</p>
  <h4>Poin bahasan</h4><p>Torque vectoring dapat dilakukan secara pasif memakai rem selektif (ESC) atau aktif memakai dua kopling independen di gardan belakang. (Gillespie, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>Active rear differential; brake-based torque vectoring.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Kenali perbedaan efisiensi antara sistem berbasis rem vs kopling mekanis aktif. 2. Pastikan oli gardan khusus torque vectoring diganti tepat waktu.</p>
  <h4>Contoh &amp; latihan</h4><p>Mobil sport modern sanggup melahap tikungan tajam terasa jauh lebih lincah dari bobot aslinya berkat dorongan torsi ekstra pada roda luar belakang. Mengapa torque vectoring berbasis rem bisa mempercepat aus kampas rem bila dipakai agresif?</p>
  <h4>Batas Cakupan</h4><p>Integrasi kendali drivetrain dan sasis.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 77 kembali ke Buku 75 Bab 7B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap torque vectoring bekerja tanpa batas cengkeraman ban di jalan licin.</p>
  </details>
  <details>
  <summary><h3>E. Perawatan rantai, pelumas, dan sil pada transfer case</h3></summary>
  <p><strong>Catatan:</strong> Menjaga keawetan komponen 4WD lewat inspeksi rantai kendor, kebocoran sil output, dan penggantian oli rutin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan dan memverifikasi pokok bahasan berikut: menjaga keawetan komponen 4WD lewat inspeksi rantai kendor, kebocoran sil output, dan penggantian oli rutin.</p>
  <h4>Poin bahasan</h4><p>Transfer case yang kering oli atau berantai melar menimbulkan suara gemeretak keras saat akselerasi di mode 4WD. (Halderman, 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>Transfer case fluid; chain stretch; output shaft seal.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa rembesan oli di sambungan poros depan dan belakang. 2. Aktifkan mode 4WD sebentar sebulan sekali di jalur lurus licin/lurus lembut agar oli melumasi seluruh mekanisme.</p>
  <h4>Contoh &amp; latihan</h4><p>Banyak kendaraan 4WD yang jarang turun ke medan berat justru mengalami aktuator macet akibat tidak pernah diaktifkan bertahun-tahun. Mengapa spesifikasi oli transfer case tidak selalu sama dengan oli gardan GL-5?</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 8 dan membuka drivetrain kendaraan berat Bab 9.</p>
  <h4>Keterkaitan</h4><p>Kesinambungan perawatan pelumas Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Tidak pernah menyalakan mode 4WD selama bertahun-tahun hingga aktuator listrik berkarat macet.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Drivetrain Alat Berat, Truk, dan Pengantar Hibrida</h2></summary>
<p><strong>Catatan:</strong> Mengulas power shift, final drive planetary hub, serta perkenalan singkat alur tenaga hibrida/listrik (detail di Buku 24).</p>
  <details>
  <summary><h3>A. Transmisi powershift dan planetary hub pada alat berat</h3></summary>
  <p><strong>Catatan:</strong> Memahami alasan alat berat seperti wheel loader dan bulldozer menggunakan transmisi powershift bebas hentakan dan reduksi hub di roda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami alasan alat berat seperti wheel loader dan bulldozer menggunakan transmisi powershift bebas hentakan dan reduksi hub di roda.</p>
  <h4>Poin bahasan</h4><p>Final drive planetari di dalam hub roda memperbesar torsi tepat di titik akhir sehingga poros as roda dalam tidak perlu terlalu besar dan berat. (Esposito, 2009; Wong, 2024)</p>
  <h4>Definisi &amp; notasi</h4><p>Powershift transmission; planetary hub reduction; bevel gear.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa level oli terpisah di masing-masing hub roda final drive. 2. Pantau serpihan logam magnetik pada baut pembuangan oli.</p>
  <h4>Contoh &amp; latihan</h4><p>Dump truck dan excavator berat meletakkan rasio reduksi sangat besar langsung di dalam hub roda agar beban torsi ekstrem hanya diterima oleh beberapa gigi pendek di luar. Mengapa baut sumbat magnetik sangat berguna saat kuras oli final drive?</p>
  <h4>Batas Cakupan</h4><p>Teknologi pemindah tenaga alat berat.</p>
  <h4>Keterkaitan</h4><p>Pembuka Bab 9 (Berat &amp; Hibrida).</p>
  <h4>Kesalahan umum</h4><p>Lupa memeriksa oli hub reduksi roda karena mengira menyatu dengan oli gardan tengah.</p>
  </details>
  <details>
  <summary><h3>B. Transmisi multi-range (splitter dan range-box) pada truk</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana truk berat menggabungkan kotak gigi utama dengan splitter dan range sehingga memiliki 12 hingga 18 percepatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan dan memverifikasi pokok bahasan berikut: menjelaskan bagaimana truk berat menggabungkan kotak gigi utama dengan splitter dan range sehingga memiliki 12 hingga 18 percepatan.</p>
  <h4>Poin bahasan</h4><p>Banyaknya rasio rapat menjaga mesin diesel truk tetap berada di pita torsi puncak sempit saat membawa muatan 40 ton menanjak. (Gillespie, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>Range selector (Low/High); Splitter (Half-step); PTO.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Operasikan sakelar range/splitter sesuai urutan panduan pabrikan saat kopling ditekan penuh. 2. Hindari pindah range pada kecepatan berlebih.</p>
  <h4>Contoh &amp; latihan</h4><p>Kombinasi kotak utama 4-gigi × range 2 × splitter 2 menghasilkan 16 percepatan maju untuk menjaga efisiensi bahan bakar dan kendali tanjakan. Sebutkan fungsi utama PTO (Power Take-Off) pada truk dump atau mixer semen.</p>
  <h4>Batas Cakupan</h4><p>Ciri khas drivetrain kendaraan niaga berat.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pembahasan rasio Bab 1D.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan peringatan batas kecepatan saat menurunkan sakelar range ke posisi rendah.</p>
  </details>
  <details>
  <summary><h3>C. Final drive hidrostatis pada excavator dan skid steer</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan penyaluran daya dari pompa oli bertekanan tinggi ke motor hidrolik roda/track tanpa poros mekanik panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan dan memverifikasi pokok bahasan berikut: menjelaskan penyaluran daya dari pompa oli bertekanan tinggi ke motor hidrolik roda/track tanpa poros mekanik panjang.</p>
  <h4>Poin bahasan</h4><p>Penggerak hidrostatis memungkinkan kontrol kecepatan sangat halus maju-mundur serta kemampuan berputar di tempat (zero-turn) pada skid steer. (Esposito, 2009; Wong, 2024)</p>
  <h4>Definisi &amp; notasi</h4><p>Hydraulic pump; travel motor; travel reduction gearbox.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Jaga kebersihan filter oli hidrolik pada tingkat mikron tinggi. 2. Periksa tekanan operasi dan suhu kerja hidrolik secara rutin.</p>
  <h4>Contoh &amp; latihan</h4><p>Kontaminasi pasir kecil saja di dalam sistem hidrostatis bertekanan ratusan bar dapat menggores komponen pompa dan langsung melumpuhkan tenaga dorong alat berat. Mengapa excavator berantai baja (track) hampir seluruhnya memakai motor hidrostatis?</p>
  <h4>Batas Cakupan</h4><p>Perbandingan penggerak mekanis vs fluida berat.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ke kemudi hidrostatis Buku 75 Bab 12A.</p>
  <h4>Kesalahan umum</h4><p>Menganggap oli hidrolik hitam kotor masih layak dipakai selama levelnya penuh.</p>
  </details>
  <details>
  <summary><h3>D. Pengantar drivetrain kendaraan hibrida (HEV/PHEV)</h3></summary>
  <p><strong>Catatan:</strong> Mengenal cara kerja penggabungan mesin bensin dan motor listrik pada konfigurasi paralel, seri, dan power-split (ringkas).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan dan memverifikasi pokok bahasan berikut: mengenal cara kerja penggabungan mesin bensin dan motor listrik pada konfigurasi paralel, seri, dan power-split (ringkas).</p>
  <h4>Poin bahasan</h4><p>Motor listrik membantu torsi awal efisiensi rendah mesin bensin sekaligus memulihkan energi pengereman menjadi listrik baterai. (Esposito, 2009; Wong, 2024)</p>
  <h4>Definisi &amp; notasi</h4><p>HEV; PHEV; E-CVT power-split (detail lengkap dirujuk ke Buku 24).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi apakah kendaraan memakai kopling pemisah mesin atau planetari power-split. 2. Patuhi prosedur K3 tegangan tinggi saat servis drivetrain hibrida.</p>
  <h4>Contoh &amp; latihan</h4><p>Sistem E-CVT pada mobil hibrida memakai satu set roda gigi planetari tanpa sabuk baja sehingga sangat awet dan bebas masalah selip sabuk CVT biasa. Sebutkan alasan mengapa pembaca diarahkan merujuk Buku 24 untuk detail termodinamika dan kontrol hibrida.</p>
  <h4>Batas Cakupan</h4><p>Batas cakupan ringkas menuju Buku 24.</p>
  <h4>Keterkaitan</h4><p>Menjaga bebas duplikasi dengan Buku 24.</p>
  <h4>Kesalahan umum</h4><p>Mengira E-CVT hibrida memakai sabuk karet/baja yang sama persis dengan CVT konvensional.</p>
  </details>
  <details>
  <summary><h3>E. Beban regeneratif dan pelumasan pada drivetrain EV</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bahwa transmisi 1-percepatan EV tetap memiliki oli reduksi yang butuh perawatan serta menerima beban torsi dua arah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan dan memverifikasi pokok bahasan berikut: menjelaskan bahwa transmisi 1-percepatan EV tetap memiliki oli reduksi yang butuh perawatan serta menerima beban torsi dua arah.</p>
  <h4>Poin bahasan</h4><p>Saat pengereman regeneratif aktif, torsi motor listrik berbalik arah untuk mengisi baterai sehingga membalik sisi beban kontak gigi. (Gillespie, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>Reduction gearbox EV; bi-directional torque; oil shear stability.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa jadwal ganti oli gearbox reduksi EV sesuai manual (umumnya 60.000-120.000 km). 2. Gunakan pelumas khusus EV berkonduktivitas listrik aman bila motor terintegrasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Torsi instan penuh EV sejak diam memberi beban kejut lebih besar pada dudukan motor dan poros CV joint dibanding mobil bensin seukuran. Mengapa klaim 'EV sama sekali tidak punya oli' adalah kurang tepat?</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 9 dan membuka diagnosis gangguan Bab 10.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pembahasan EV Buku 75-76.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan jadwal penggantian oli unit reduksi akhir pada kendaraan listrik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Diagnosis Gejala: Selip, Sentakan, dan Gigi Sulit Masuk</h2></summary>
<p><strong>Catatan:</strong> Membedakan sumber kerusakan kopling kering, solenoid/ATF transmisi otomatis, dan sinkromesh manual.</p>
  <details>
  <summary><h3>A. Diagnosis kopling manual selip (slippage)</h3></summary>
  <p><strong>Catatan:</strong> Mengenali gejala putaran mesin naik cepat tetapi kecepatan mobil tertahan lambat disertai bau kampas hangus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali gejala putaran mesin naik cepat tetapi kecepatan mobil tertahan lambat disertai bau kampas hangus.</p>
  <h4>Poin bahasan</h4><p>Kopling selip terjadi ketika gaya jepit berkurang, kampas menipis habis, atau permukaan terkena rembesan oli sil belakang mesin (rear main seal). (Halderman, 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>Uji cepat jalan menanjak/gigi tinggi; free play pedal.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa apakah pedal memiliki gerak bebas (free play) cukup. 2. Pastikan tidak ada rembesan oli di celah bell housing. 3. Rencanakan penggantian satu set (disc, cover, bearing).</p>
  <h4>Contoh &amp; latihan</h4><p>Apabila hanya mengganti pelat kopling tanpa memeriksa kerataan flywheel dan mengganti release bearing, masalah getar dan bunyi sering kembali muncul dalam beberapa ribu kilometer. Mengapa kopling yang mulai selip terasa paling parah di gigi 4 atau 5 saat menanjak?</p>
  <h4>Batas Cakupan</h4><p>Alur diagnosis kopling manual.</p>
  <h4>Keterkaitan</h4><p>Menerapkan kembali Bab 2A-B.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengganti kampas kopling tipis tanpa memperbaiki kebocoran sil oli mesin.</p>
  </details>
  <details>
  <summary><h3>B. Gigi manual keras masuk atau melompat keluar (pop-out)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan masalah kopling kurang lepas (drag), kabel pemindah kendor, dari sinkromesh dan detent aus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan dan memverifikasi pokok bahasan berikut: membedakan masalah kopling kurang lepas (drag), kabel pemindah kendor, dari sinkromesh dan detent aus.</p>
  <h4>Poin bahasan</h4><p>Bila semua gigi keras terutama gigi 1 dan mundur, curigai kopling tidak memutus penuh; bila hanya satu gigi tertentu (misal gigi 2), curigai sinkromesh gigi tersebut. (Halderman, 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>Clutch drag; blocker ring wear; shift fork bent.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Uji kondisi mesin mati vs menyala. 2. Jika lancar saat mesin mati namun keras saat menyala, fokuskan pemeriksaan ke sistem pelepas kopling/hidrolik.</p>
  <h4>Contoh &amp; latihan</h4><p>Gejala gigi mundur berbunyi 'krek' keras saat pedal kopling sudah ditekan mentok sering menandakan master atau slave cylinder hidrolik bocor dalam atau ada udara terperangkap. Sebutkan satu alasan mengapa bantalan input shaft aus bisa memicu gigi melompat ke netral.</p>
  <h4>Batas Cakupan</h4><p>Pembeda cepat gejala manual.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 3B dan Bab 3D.</p>
  <h4>Kesalahan umum</h4><p>Langsung membongkar seluruh transmisi sebelum membuang udara hidrolik kopling.</p>
  </details>
  <details>
  <summary><h3>C. Diagnosis transmisi otomatis: selip, delay, dan flare</h3></summary>
  <p><strong>Catatan:</strong> Mengenali gejala jeda lama saat pindah dari N ke D/R serta lonjakan rpm sesaat di antara pergantian gigi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan dan memverifikasi pokok bahasan berikut: mengenali gejala jeda lama saat pindah dari N ke D/R serta lonjakan rpm sesaat di antara pergantian gigi.</p>
  <h4>Poin bahasan</h4><p>Jeda panjang masuk gigi dan lonjakan rpm (flare) umumnya dipicu level ATF rendah, filter tersumbat, sil piston mengeras, atau tekanan pompa lemah. (Halderman, 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>Engagement delay; shift flare; harsh shift; limp mode.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa level dan bau ATF sesuai prosedur suhu kerja pabrikan. 2. Pindai kode DTC modul TCM sebelum menyimpulkan kerusakan mekanis dalam.</p>
  <h4>Contoh &amp; latihan</h4><p>Mobil yang tiba-tiba terkunci hanya di gigi 3 (limp-home mode) menandakan komputer TCU mendeteksi gangguan sensor atau solenoid dan melindungi transmisi dari kerusakan lebih parah. Mengapa mengabaikan jeda 3 detik saat masuk posisi D mempercepat habisnya kampas basah?</p>
  <h4>Batas Cakupan</h4><p>Alur diagnosis transmisi otomatis.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 4B-D.</p>
  <h4>Kesalahan umum</h4><p>Mengukur level ATF pada kondisi mesin mati sehingga pembacaan tampak terlalu tinggi atau keliru.</p>
  </details>
  <details>
  <summary><h3>D. Diagnosis getaran shudder pada CVT dan TCC otomatis</h3></summary>
  <p><strong>Catatan:</strong> Membedakan getaran halus di kecepatan 40 hingga 80 km/jam akibat fluida tua dari ketidakseimbangan roda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan dan memverifikasi pokok bahasan berikut: membedakan getaran halus di kecepatan 40 hingga 80 km/jam akibat fluida tua dari ketidakseimbangan roda.</p>
  <h4>Poin bahasan</h4><p>Getaran seperti melindas pita kejut jalan (rumble strip) saat akselerasi lembut sering disebabkan oli CVT/ATF yang kehilangan sifat aditif geseknya. (Halderman, 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>TCC shudder; CVT belt judder.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Amati apakah getaran berubah saat kecepatan tetap namun gigi diturunkan manual. 2. Lakukan penggantian fluida sesuai spesifikasi terlebih dahulu sebelum overhaul.</p>
  <h4>Contoh &amp; latihan</h4><p>Banyak kasus TCC shudder pada transmisi otomatis berusia 80.000 km sembuh tuntas hanya dengan penggantian oli ATF segar berkualitas dan pembersihan filter. Sebutkan satu perbedaan utama getaran TCC shudder dari roda tidak balance.</p>
  <h4>Batas Cakupan</h4><p>Diagnosis getaran spesifik transmisi.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 2E dan Bab 5A.</p>
  <h4>Kesalahan umum</h4><p>Langsung memvonis transmisi harus turun mesin sebelum mengecek mutu oli ATF/CVTF.</p>
  </details>
  <details>
  <summary><h3>E. Menghindari overhaul mahal karena salah diagnosis sensor</h3></summary>
  <p><strong>Catatan:</strong> Menekankan pemeriksaan sensor kecepatan (VSS), posisi throttle (TPS), dan kabel massa sebelum membongkar transmisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan dan memverifikasi pokok bahasan berikut: menekankan pemeriksaan sensor kecepatan (VSS), posisi throttle (TPS), dan kabel massa sebelum membongkar transmisi.</p>
  <h4>Poin bahasan</h4><p>Satu sensor kecepatan output rusak dapat mengirim sinyal salah sehingga transmisi berpindah gigi kacau meski seluruh roda gigi bajanya masih baru. (Halderman, 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>VSS = Vehicle Speed Sensor; TPS; uji data langsung (live data OBD-II).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Baca kode DTC dan pantau live data kecepatan roda/transmisi saat uji jalan. 2. Periksa konektor terhadap air atau korosi pin.</p>
  <h4>Contoh &amp; latihan</h4><p>Konektor transmisi yang terendam banjir dan berkarat sering menimbulkan gejala serupa kerusakan katup solenoid mahal. Mengapa pemindaian kode kesalahan elektronik wajib mendahului pembongkaran mekanis?</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 10 dan membuka diagnosis bunyi/getaran Bab 11.</p>
  <h4>Keterkaitan</h4><p>Prinsip diagnosis hemat biaya bengkel.</p>
  <h4>Kesalahan umum</h4><p>Mengganti transmisi utuh hanya karena satu kabel sensor putus digigit tikus.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Diagnosis Bunyi, Dengung, dan Getaran Drivetrain</h2></summary>
<p><strong>Catatan:</strong> Melacak asal bunyi klik, dengung, denting logam, dan getaran bawah lantai berdasarkan frekuensi serta kondisi beban.</p>
  <details>
  <summary><h3>A. Bunyi klik saat belok (outer CV joint) vs getar gas (inner CV)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan kerusakan sendi luar dari sendi dalam berdasarkan saat munculnya gejala.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan kerusakan sendi luar dari sendi dalam berdasarkan saat munculnya gejala.</p>
  <h4>Poin bahasan</h4><p>Outer CV joint berbunyi klik tajam saat berbelok sambil digas; inner CV joint menggetarkan bodi atau setir hanya saat menginjak gas di jalan lurus. (Halderman, 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>Clicking on turn (outer); acceleration shudder (inner).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Uji putar balik pelan di tempat lapang terbuka dengan kaca dibuka. 2. Cek apakah getaran akselerasi segera hilang ketika pedal gas dilepas.</p>
  <h4>Contoh &amp; latihan</h4><p>Getaran yang langsung berhenti begitu kaki diangkat dari pedal gas hampir pasti berasal dari sisi penyalur torsi (inner CV joint atau engine mount), bukan roda tidak balance. Mengapa pemeriksaan boot karet tetap menjadi deteksi paling awal?</p>
  <h4>Batas Cakupan</h4><p>Diagnosis praktis penggerak depan.</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung Bab 6B.</p>
  <h4>Kesalahan umum</h4><p>Mengira getaran saat akselerasi selalu disebabkan balancing ban yang kurang tepat.</p>
  </details>
  <details>
  <summary><h3>B. Bunyi denting 'clunk' saat pindah dari D ke R atau lepas gas</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi kelonggaran gabungan pada U-joint, backlash gardan, atau engine/transmission mount sobek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan dan memverifikasi pokok bahasan berikut: mengidentifikasi kelonggaran gabungan pada U-joint, backlash gardan, atau engine/transmission mount sobek.</p>
  <h4>Poin bahasan</h4><p>Hentakan bunyi logam sekali saat torsi berbalik arah menandakan ada celah bebas (slack) berlebihan di sepanjang jalur pemindah tenaga. (Halderman, 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>U-joint play; axle backlash; torque mount tear.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Saat mobil diam dan rem ditahan, minta rekan mengamati pergerakan mesin ketika pindah D-R secara perlahan. 2. Goyangkan poros kopel saat di atas lift untuk mengecek celah U-joint.</p>
  <h4>Contoh &amp; latihan</h4><p>Engine mount atau transmission mount yang robek membuat seluruh blok mesin melompat beberapa sentimeter setiap kali perpindahan torsi dan menimbulkan bunyi jedug keras. Sebutkan dua lokasi lain yang wajib dicek bila bunyi clunk muncul dari bawah bagian belakang.</p>
  <h4>Batas Cakupan</h4><p>Pembedaan sumber denting torsi.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 6A dan Bab 7D.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan bunyi denting kecil hingga salah satu U-joint patah melepaskan poros kopel.</p>
  </details>
  <details>
  <summary><h3>C. Bunyi raungan gardan: drive side vs coast side</h3></summary>
  <p><strong>Catatan:</strong> Membedakan bunyi dengung saat menginjak gas, melepas gas, atau terus-menerus dari bearing dan gigi hipoid.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan dan memverifikasi pokok bahasan berikut: membedakan bunyi dengung saat menginjak gas, melepas gas, atau terus-menerus dari bearing dan gigi hipoid.</p>
  <h4>Poin bahasan</h4><p>Raungan hanya saat gas ditekan mengarah pada keausan/penyetelan pinion sisi tarik; dengung konstan yang ikut kecepatan mobil sering berasal dari wheel atau carrier bearing. (Halderman, 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>Drive whine; coast whine; bearing hum.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Catat rentang kecepatan tepat munculnya dengung (misal 60-80 km/jam). 2. Bedakan perubahan suara saat pedal gas ditekan vs dilepas meluncur.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika suara dengung hilang total saat mobil meluncur netral di kecepatan sama, fokuskan investigasi pada pasangan gigi ring-pinion gardan, bukan bantalan roda. Mengapa oli gardan yang rendah cepat memicu raungan permanen?</p>
  <h4>Batas Cakupan</h4><p>Diagnosis akustik gardan RWD/4WD.</p>
  <h4>Keterkaitan</h4><p>Menerapkan kembali Bab 7A dan Bab 7D.</p>
  <h4>Kesalahan umum</h4><p>Mengganti oli gardan sangat kental (misal SAE 140) hanya untuk meredam bunyi gigi yang sudah rusak.</p>
  </details>
  <details>
  <summary><h3>D. Bunyi gemericik saat pedal kopling ditekan vs dilepas</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan kerusakan release bearing dari bantalan poros input transmisi manual.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan dan memverifikasi pokok bahasan berikut: memisahkan kerusakan release bearing dari bantalan poros input transmisi manual.</p>
  <h4>Poin bahasan</h4><p>Bunyi mendesis/berdecit saat pedal ditekan mengarah ke release bearing (aktif bekerja); bunyi gemeretak saat pedal dilepas di posisi netral mengarah ke bearing input transmisi. (Halderman, 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>Throw-out/release bearing; pilot bearing; input shaft bearing.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Dengarkan perubahan suara di posisi netral dengan mesin idle. 2. Injak pedal kopling penuh dan catat apakah bunyi muncul atau justru menghilang.</p>
  <h4>Contoh &amp; latihan</h4><p>Bantalan input shaft yang aus menghasilkan bunyi gemeretak halus saat kopling terhubung di netral dan langsung senyap begitu pedal kopling diinjak penuh karena poros berhenti berputar. Sebutkan kebiasaan pengemudi yang paling mempercepat rusaknya release bearing.</p>
  <h4>Batas Cakupan</h4><p>Pembeda diagnostik cepat manual.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 2A dan Bab 3A.</p>
  <h4>Kesalahan umum</h4><p>Membongkar isi gearbox padahal bunyi berdecit berasal hanya dari release bearing kering.</p>
  </details>
  <details>
  <summary><h3>E. Pengaruh frekuensi getaran untuk memisahkan roda vs kopel</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan rasio final drive untuk menghitung apakah getaran berasal dari putaran roda (1×) atau kopel (3-4×).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan dan memverifikasi pokok bahasan berikut: menggunakan rasio final drive untuk menghitung apakah getaran berasal dari putaran roda (1×) atau kopel (3-4×).</p>
  <h4>Poin bahasan</h4><p>Pada kecepatan 100 km/jam, roda berputar sekitar 14 Hz sedangkan poros kopel dengan rasio gardan 4,0 berputar sekitar 56 Hz (terasa seperti dengungan cepat di lantai!). (Gillespie, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>f_kopel = FDR × f_roda (Hz).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan apakah getaran terasa lambat di setir (roda depan) atau cepat mendengung di kursi/lantai (kopel). 2. Periksa timah kopel yang lepas atau sudut U-joint.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: jika ban berdiameter 0,63 m (keliling ~1,98 m) melaju 90 km/jam (25 m/s), frekuensi roda = 25/1,98 = 12,6 Hz; dengan rasio gardan 3,9, frekuensi kopel = 12,6 × 3,9 = 49,2 Hz. Hitung frekuensi kopel bila rasio gardan 4,3.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 11 dan membuka perawatan pelumas Bab 12.</p>
  <h4>Keterkaitan</h4><p>Integrasi diagnostik lintas Buku 76 dan 77.</p>
  <h4>Kesalahan umum</h4><p>Melakukan balancing roda berulang kali untuk getaran berfrekuensi 50 Hz dari poros kopel.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Pelumas, Pendinginan, dan Perawatan Preventif Drivetrain</h2></summary>
<p><strong>Catatan:</strong> Menjelaskan fungsi oli transmisi, perbedaan GL-4 vs GL-5, metode drain-and-fill vs flush, serta kontrol kebocoran.</p>
  <details>
  <summary><h3>A. Memilih oli tepat: ATF, CVTF, DCTF, MTF, GL-4, dan GL-5</h3></summary>
  <p><strong>Catatan:</strong> Menghindari kesalahan fatal mengisi jenis oli yang tidak cocok terhadap material kuningan sinkromesh, sabuk CVT, atau kampas basah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari kesalahan fatal mengisi jenis oli yang tidak cocok terhadap material kuningan sinkromesh, sabuk CVT, atau kampas basah.</p>
  <h4>Poin bahasan</h4><p>Setiap jenis transmisi menuntut koefisien gesek dan aditif tekanan ekstrem (EP) yang sangat spesifik; satu kali salah isi dapat merusak komponen mahal. (Halderman, 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>API GL-4 (manual sinkromesh) vs GL-5 (gardan hipoid EP); ATF/CVTF/DCTF spesifik pabrikan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Baca buku manual pemilik kendaraan sebelum membeli oli. 2. Jangan percaya label 'universal multi-vehicle' untuk transmisi CVT atau DCT sensitif.</p>
  <h4>Contoh &amp; latihan</h4><p>Memakai oli gardan GL-5 berkadar aditif belerang-fosfor tinggi pada transmisi manual lama bersinkromesh kuningan dapat mengikis logam lunak tersebut seiring waktu. Mengapa cairan CVT justru dirancang agar mampu 'mencengkeram' baja di bawah tekanan sangat tinggi?</p>
  <h4>Batas Cakupan</h4><p>Aturan emas perawatan pelumas.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 3B, Bab 5A, dan Bab 7A.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan satu drum oli yang sama untuk mesin, transmisi otomatis, CVT, dan gardan.</p>
  </details>
  <details>
  <summary><h3>B. Drain-and-fill versus mesin flush transmisi otomatis</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan keamanan penggantian oli bertahap (gravitasi) dari penyedotan paksa (power flush) pada transmisi tua.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan dan memverifikasi pokok bahasan berikut: membandingkan keamanan penggantian oli bertahap (gravitasi) dari penyedotan paksa (power flush) pada transmisi tua.</p>
  <h4>Poin bahasan</h4><p>Metode drain-and-fill mengganti sekitar 40% hingga 60% oli dengan aman tanpa melontarkan kotoran terendap ke saluran sempit valve body. (Halderman, 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>Drain-and-fill (aman berkala); cooler line flush (terkontrol); pan drop &amp; ganti filter.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pada transmisi berjarak tempuh tinggi yang jarang diganti oli, prioritaskan drain-and-fill bertahap + ganti filter. 2. Bersihkan magnet penangkap serbuk besi di bak oli (oil pan).</p>
  <h4>Contoh &amp; latihan</h4><p>Mitos bahwa mengganti oli transmisi otomatis akan langsung merusaknya muncul karena kasus transmisi yang sudah sekarat baru diganti dengan mesin flush bertekanan tinggi. Mengapa membuka oil pan untuk membersihkan magnet sangat informatif tentang kondisi internal?</p>
  <h4>Batas Cakupan</h4><p>Strategi perawatan preventif aman.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 4B dan Bab 4D.</p>
  <h4>Kesalahan umum</h4><p>Mempercayai klaim oli 'lifetime fill' tanpa pernah mengecek warna dan bau oli di atas 80.000 km.</p>
  </details>
  <details>
  <summary><h3>C. Membaca warna, bau, dan serpihan oli sebagai indikator kesehatan</h3></summary>
  <p><strong>Catatan:</strong> Mengenali oli sehat, oli teroksidasi gosong, emulsi air susu, serta serpihan logam mengilap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan dan memverifikasi pokok bahasan berikut: mengenali oli sehat, oli teroksidasi gosong, emulsi air susu, serta serpihan logam mengilap.</p>
  <h4>Poin bahasan</h4><p>Oli adalah 'darah' transmisi dan gardan; perubahan warna dan bau memberi peringatan dini sebelum kerusakan berubah menjadi pecah gigi. (Halderman, 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>Merah/bening (sehat), coklat tua/gosong (panas), merah muda susu (bocor coolant), serbuk berkilau (aus logam).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Teteskan sedikit oli di tisu putih bersih untuk melihat endapan karbon atau logam. 2. Jika terlihat warna susu keruh, segera periksa pendingin radiator atau air banjir.</p>
  <h4>Contoh &amp; latihan</h4><p>Serpihan halus seperti lumpur abu-abu gelap di magnet bak oli adalah wajar dari keausan normal, namun potongan serpihan logam kasar menandakan kerusakan gigi atau bearing yang sedang berlangsung. Sebutkan satu bahaya jika air radiator bocor masuk ke bak transmisi otomatis.</p>
  <h4>Batas Cakupan</h4><p>Diagnosis cepat berbasis kondisi oli.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ke manajemen banjir Bab 7E.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengecek level oli dari tongkat ukur tanpa memperhatikan warna dan baunya.</p>
  </details>
  <details>
  <summary><h3>D. Mengatasi kebocoran sil poros (oil seal) dan paking</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi titik rawan rembesan seperti rear main seal, input/output shaft seal, dan pinion seal gardan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan dan memverifikasi pokok bahasan berikut: mengidentifikasi titik rawan rembesan seperti rear main seal, input/output shaft seal, dan pinion seal gardan.</p>
  <h4>Poin bahasan</h4><p>Rembesan oli kecil yang dibiarkan terus-menerus dapat mengosongkan isi oli gardan hingga kering atau merusak pelat kopling kering. (Halderman, 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>Output shaft seal; axle seal; pinion seal; breather tersumbat.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Bersihkan area oli kotor lalu pantau asal tetesan baru. 2. Periksa juga selang breather karena penyumbatan memicu kenaikan tekanan yang menjebol sil.</p>
  <h4>Contoh &amp; latihan</h4><p>Banyak kebocoran sil gardan berulang terjadi bukan karena sil baru buruk, melainkan karena katup breather di atas gardan tersumbat tanah sehingga tekanan panas mendorong oli keluar lewat sil. Mengapa penggantian sil selalu disertai pengecekan permukaan selongsong poros (yoke)?</p>
  <h4>Batas Cakupan</h4><p>Pemeliharaan kerapatan drivetrain.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 2A dan Bab 7E.</p>
  <h4>Kesalahan umum</h4><p>Mengganti sil oli baru berulang kali tanpa membersihkan saluran breather yang tersumbat.</p>
  </details>
  <details>
  <summary><h3>E. Interval perawatan preventif dan catatan servis armada</h3></summary>
  <p><strong>Catatan:</strong> Menyusun jadwal praktis penggantian oli transmisi, CVT, gardan, transfer case, dan inspeksi karet boot CV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan dan memverifikasi pokok bahasan berikut: menyusun jadwal praktis penggantian oli transmisi, CVT, gardan, transfer case, dan inspeksi karet boot CV.</p>
  <h4>Poin bahasan</h4><p>Mengganti oli jauh lebih murah dibanding mengganti satu unit transmisi utuh; kondisi macet parah dan panas tropis memerlukan jadwal lebih pendek (severe service). (Halderman, 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>Normal vs Severe Service (macet, tanjakan, towing, banjir).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Terapkan interval severe service untuk kota besar macet (misal ATF/CVTF tiap 40.000 km, oli gardan tiap 40.000 km). 2. Catat jenis dan merek oli yang dipakai.</p>
  <h4>Contoh &amp; latihan</h4><p>Penggunaan kondisi normal 100.000 km pada buku manual negara beriklim dingin kurang aman untuk lalu lintas stop-and-go Jakarta yang panas. Sebutkan tiga pemeriksaan visual drivetrain paling murah namun berdampak besar tiap servis 10.000 km.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 12 dan membuka keamanan berkendara Bab 13.</p>
  <h4>Keterkaitan</h4><p>Keterpaduan perawatan preventif seluruh Buku 77.</p>
  <h4>Kesalahan umum</h4><p>Menunggu transmisi selip atau gardan meraung baru pernah mengganti oli pertamanya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Teknik Mengemudi untuk Memperpanjang Umur Drivetrain</h2></summary>
<p><strong>Catatan:</strong> Menghubungkan kebiasaan pengemudi harian terhadap beban kejut, panas kopling, dan keawetan transmisi.</p>
  <details>
  <summary><h3>A. Mengemudi transmisi manual bebas membakar kopling</h3></summary>
  <p><strong>Catatan:</strong> Menghindari kebiasaan menahan mobil di tanjakan dengan setengah kopling dan melepas kopling kasar (dumping).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari kebiasaan menahan mobil di tanjakan dengan setengah kopling dan melepas kopling kasar (dumping).</p>
  <h4>Poin bahasan</h4><p>Di tanjakan macet, gunakan rem tangan untuk menahan mobil hingga siap maju daripada mengandalkan gesekan kampas kopling yang cepat panas. (Halderman, 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>Half-clutch slip; rev-matching; coasting.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gunakan rem parkir di tanjakan macet. 2. Pindahkan kaki kiri ke footrest segera setelah gigi masuk penuh. 3. Lepas kopling bertahap halus.</p>
  <h4>Contoh &amp; latihan</h4><p>Menahan mobil di tanjakan curam memakai setengah kopling selama 30 detik dapat menaikkan suhu permukaan pelat hingga ratusan derajat dan menghabiskan umur kampas bertahun-tahun dalam satu perjalanan. Mengapa teknik rev-matching saat turun gigi membantu meringankan kerja sinkromesh?</p>
  <h4>Batas Cakupan</h4><p>Kebiasaan baik pengemudi manual.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori panas Bab 2A-B ke praktik.</p>
  <h4>Kesalahan umum</h4><p>Mengistirahatkan kaki kiri terus-menerus di atas pedal kopling sepanjang perjalanan.</p>
  </details>
  <details>
  <summary><h3>B. Mengemudi transmisi otomatis dan CVT di tanjakan panjang</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kapan harus memindahkan tuas ke mode L/2/S/M atau engine brake agar rem dan oli tidak panas berlebih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan dan memverifikasi pokok bahasan berikut: menjelaskan kapan harus memindahkan tuas ke mode L/2/S/M atau engine brake agar rem dan oli tidak panas berlebih.</p>
  <h4>Poin bahasan</h4><p>Pada turunan curam panjang, mengandalkan rem kaki terus-menerus memicu rem blong (brake fade); menggunakan gigi rendah membiarkan mesin menahan laju kendaraan secara aman. (Gillespie, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>Engine braking; mode manual/S/L; penguncian gigi rendah.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pindah ke gigi lebih rendah (2 atau L) sebelum memasuki turunan curam panjang. 2. Di tanjakan macet, gunakan rem kaki saat berhenti penuh daripada menahan dengan gas.</p>
  <h4>Contoh &amp; latihan</h4><p>Di jalan pegunungan, mengoper transmisi otomatis ke posisi L mencegah transmisi terus berpindah bolak-balik (gear hunting) yang cepat memanaskan ATF. Mengapa menahan mobil memakai pedal gas di tanjakan curam sangat merusak kopling CVT maupun otomatis?</p>
  <h4>Batas Cakupan</h4><p>Teknik mengemudi aman pegunungan.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 4D dan Bab 5A.</p>
  <h4>Kesalahan umum</h4><p>Terus membiarkan transmisi di D sambil menginjak rem panjang di turunan curam.</p>
  </details>
  <details>
  <summary><h3>C. Bahaya memindahkan D ke R atau P saat mobil masih bergerak</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan beban kejut ekstrem pada kopling basah, poros, dan pasak park pawl jika perpindahan arah dilakukan sebelum berhenti total.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan dan memverifikasi pokok bahasan berikut: menegaskan beban kejut ekstrem pada kopling basah, poros, dan pasak park pawl jika perpindahan arah dilakukan sebelum berhenti total.</p>
  <h4>Poin bahasan</h4><p>Menghentikan putaran mesin dan bodi seberat 1,5 ton secara tiba-tiba melalui roda gigi menimbulkan tegangan puntir berlipat ganda. (Halderman, 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>Zero vehicle speed shift; shock load.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan roda berhenti 100% penuh sebelum berpindah maju-mundur (D↔R) atau masuk P. 2. Tunggu setengah detik hingga gigi terasa tersambung sebelum menekan gas.</p>
  <h4>Contoh &amp; latihan</h4><p>Kebiasaan parkir cepat sambil menggeser D ke R saat mobil masih menggelinding maju perlahan perlahan merobek mount transmisi dan merusak kopling mundur. Mengapa menunda gas sepersekian detik saat D masuk memperpanjang umur kampas basah?</p>
  <h4>Batas Cakupan</h4><p>Pencegahan kerusakan kejut mekanis.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 4E.</p>
  <h4>Kesalahan umum</h4><p>Menganggap bunyi 'jedug' pindah D-R sambil jalan adalah hal wajar pada mobil otomatis.</p>
  </details>
  <details>
  <summary><h3>D. Praktik aman menarik beban (towing) dan melewati banjir</h3></summary>
  <p><strong>Catatan:</strong> Memahami dampak tambahan massa trailer pada suhu transmisi serta risiko air masuk ke gardan dan transmisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan dan memverifikasi pokok bahasan berikut: memahami dampak tambahan massa trailer pada suhu transmisi serta risiko air masuk ke gardan dan transmisi.</p>
  <h4>Poin bahasan</h4><p>Saat menarik beban berat, gunakan gigi satu tingkat di bawah overdrive tertinggi agar torque converter mengunci penuh dan oli tidak mendidih. (Halderman, 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>Tow/haul mode; ATF cooler; water crossing breather check.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Matikan mode overdrive saat menanjak atau menarik beban berat. 2. Pasca melewati banjir tinggi, periksa kondisi oli gardan dan transmisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Melewati genangan air setinggi setengah roda secara kencang menyemprotkan air ke konektor sensor transmisi dan menghisap air masuk melalui katup breather gardan yang panas. Sebutkan satu alasan mengapa menjaga putaran mesin tetap konstan membantu saat melewati banjir pelan.</p>
  <h4>Batas Cakupan</h4><p>Operasi kondisi khusus.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 4D dan Bab 7E.</p>
  <h4>Kesalahan umum</h4><p>Memaksa towing beban 2 ton dengan kecepatan tinggi di gigi overdrive penuh.</p>
  </details>
  <details>
  <summary><h3>E. Kebiasaan berhenti di lampu merah: D vs N pada mobil otomatis</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan trade-off antara pengurangan beban panas geser ringan di N dan penambahan siklus kerja aktuator kopling.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan dan memverifikasi pokok bahasan berikut: menjelaskan trade-off antara pengurangan beban panas geser ringan di N dan penambahan siklus kerja aktuator kopling.</p>
  <h4>Poin bahasan</h4><p>Untuk berhenti singkat di bawah 20-30 detik tetap di D sambil menginjak rem adalah praktis; untuk berhenti lama beberapa menit di kemacetan panas, geser ke N dan tarik rem parkir. (Halderman, 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>Berhenti singkat vs berhenti lama; heat soak ATF.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gunakan N + rem tangan saat berhenti lama di lampu merah panjang. 2. Jangan memindahkan D ke N saat mobil masih meluncur cepat di jalan raya.</p>
  <h4>Contoh &amp; latihan</h4><p>Kebiasaan menggeser ke N setiap kali meluncur cepat di jalan menurun menghilangkan kemampuan pengereman mesin dan justru menurunkan keamanan. Mengapa tidak perlu memindahkan ke N saat berhenti hanya 5 detik di persimpangan?</p>
  <h4>Batas Cakupan</h4><p>Pelurusan mitos harian pengemudi.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 13 dan membuka perbandingan studi kasus Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menggeser transmisi otomatis ke posisi N saat meluncur di turunan panjang demi 'irit BBM'.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Studi Kasus Perhitungan Rasio dan Performa Drivetrain</h2></summary>
<p><strong>Catatan:</strong> Melatih perhitungan praktis akselerasi, kecepatan puncak, tanjakan maksimum, dan modifikasi rasio gardan.</p>
  <details>
  <summary><h3>A. Kasus 1: Dampak ganti rasio gardan (re-gearing) saat ban membesar</h3></summary>
  <p><strong>Catatan:</strong> Menghitung koreksi rasio final drive agar akselerasi dan akurasi speedometer kembali normal setelah memasang ban off-road besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung koreksi rasio final drive agar akselerasi dan akurasi speedometer kembali normal setelah memasang ban off-road besar.</p>
  <h4>Poin bahasan</h4><p>Jika ban diperbesar dari 29 inci menjadi 33 inci (+13,8%), rasio gardan harus diperbesar sekitar 13,8% (misal dari 3,73 ke 4,24 (dibulatkan ke rasio pasar 4,30)) agar torsi roda pulih. (Gillespie, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>FDR_baru = FDR_lama × (D_ban_baru / D_ban_lama).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung rasio perubahan diameter ban. 2. Kalikan FDR lama dengan rasio tersebut. 3. Pilih rasio pasar terdekat (misal 4,10, 4,30, 4,56).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: naik ban dari 30 inci ke 35 inci dengan FDR awal 3,73 membutuhkan FDR_baru = 3,73 × (35/30) = 4,35 (pilih terdekat 4,30 atau 4,56). Hitung FDR_baru jika ban naik dari 28 inci ke 32 inci pada FDR awal 3,90.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan wajib modifikasi off-road.</p>
  <h4>Keterkaitan</h4><p>Integrasi Buku 76 Bab 3D dan Buku 77 Bab 7A.</p>
  <h4>Kesalahan umum</h4><p>Memasang ban besar 35 inci pada gardan standar sehingga transmisi cepat panas dan mobil loyo di tanjakan.</p>
  </details>
  <details>
  <summary><h3>B. Kasus 2: Menghitung kemampuan tanjakan maksimum (gradeability)</h3></summary>
  <p><strong>Catatan:</strong> Menilai apakah gaya dorong roda di gigi 1 cukup untuk mendorong kendaraan bermuatan penuh di tanjakan curam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan dan memverifikasi pokok bahasan berikut: menilai apakah gaya dorong roda di gigi 1 cukup untuk mendorong kendaraan bermuatan penuh di tanjakan curam.</p>
  <h4>Poin bahasan</h4><p>Kendaraan mampu menanjak jika gaya traksi F_x di roda melampaui gaya gravitasi sejajar tanjakan (m × g × sin theta) ditambah hambatan gulir. (Gillespie, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>Grade (%) = tan(theta) × 100%; F_tanjak = m × g × sin(theta).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung F_x maksimum roda pada gigi 1. 2. Kurangi hambatan gulir. 3. Bandingkan terhadap gaya berat sejajar tanjakan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: mobil 1.500 kg (~14.715 N) di tanjakan 20% (sin theta ≈ 0,196) membutuhkan gaya dorong sekitar 2.885 N ditambah hambatan gulir (~150 N) = ~3.035 N. Bila torsi roda gigi 1 adalah 1.800 N·m dengan R = 0,30 m (F_x = 6.000 N), mobil sangat kuat menanjak. Hitung kebutuhan gaya bila massa naik menjadi 2.000 kg.</p>
  <h4>Batas Cakupan</h4><p>Evaluasi performa tanjakan dasar.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 1A dan Buku 76 Bab 1C.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengecek rasio gigi tanpa memperhitungkan batas gesekan ban di tanjakan basah.</p>
  </details>
  <details>
  <summary><h3>C. Kasus 3: Evaluasi efisiensi cruising rpm di jalan tol</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan putaran mesin pada 100 km/jam antara transmisi 4-percepatan tua dan 6/8-percepatan modern.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan dan memverifikasi pokok bahasan berikut: membandingkan putaran mesin pada 100 km/jam antara transmisi 4-percepatan tua dan 6/8-percepatan modern.</p>
  <h4>Poin bahasan</h4><p>Transmisi modern dengan rasio gigi atas lebih panjang menurunkan putaran mesin di tol dari ~3.000 rpm ke ~1.800 rpm sehingga suara kabin lebih senyap dan lebih irit. (Gillespie, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>RPM = (v_kmh × i_trans × i_gardan × 1000) / (60 × Keliling_ban_m).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Masukkan v = 100 km/jam dan keliling ban 2,0 m. 2. Bandingkan RPM antara rasio total 3,6 dan rasio total 2,2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: pada 100 km/jam dan keliling ban 2,0 m, rasio total 3,6 menghasilkan (100×3,6×1000)/(60×2,0) = 3.000 rpm; rasio total 2,2 menurunkannya ke 1.833 rpm. Hitung RPM jika keliling ban membesar ke 2,2 m pada rasio total 2,2.</p>
  <h4>Batas Cakupan</h4><p>Analisis efisiensi jelajah.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 1D dan Bab 3E.</p>
  <h4>Kesalahan umum</h4><p>Menganggap rpm cruising terendah selalu paling hemat meski mesin sampai mengelitik kehilangan torsi di tanjakan halus.</p>
  </details>
  <details>
  <summary><h3>D. Kasus 4: Diagnosis selisih daya mesin (flywheel) vs dyno roda</h3></summary>
  <p><strong>Catatan:</strong> Membantu pembaca menafsirkan grafik dynamometer yang selalu terbaca lebih rendah dari brosur pabrikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan dan memverifikasi pokok bahasan berikut: membantu pembaca menafsirkan grafik dynamometer yang selalu terbaca lebih rendah dari brosur pabrikan.</p>
  <h4>Poin bahasan</h4><p>Pengurangan daya sebesar 10% hingga 18% adalah normal karena rugi gesekan transmisi, kopel, gardan, dan ban pada drum dyno. (Gillespie, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>Drivetrain loss (%) = [(HP_mesin - HP_roda) / HP_mesin] × 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi jenis penggerak (FWD paling kecil rugi, AWD paling besar). 2. Bandingkan angka dyno terhadap rentang normal kelasnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Apabila mobil FWD berdaya brosur 150 HP menghasilkan 132 HP di wheel dyno, rugi drivetrain-nya sebesar (150-132)/150 = 12% (sangat wajar). Hitung % rugi bila mobil AWD 200 HP terbaca 164 HP di dyno.</p>
  <h4>Batas Cakupan</h4><p>Interpretasi data pengujian performa.</p>
  <h4>Keterkaitan</h4><p>Menerapkan kembali Bab 1C.</p>
  <h4>Kesalahan umum</h4><p>Mengira mesin rusak hanya karena hasil dyno roda 15% di bawah angka brosur.</p>
  </details>
  <details>
  <summary><h3>E. Kasus 5: Menentukan penyebab kerusakan kopling berulang</h3></summary>
  <p><strong>Catatan:</strong> Menyusun investigasi teknis bila pelat kopling baru selalu kembali aus atau bau dalam waktu kurang dari 20.000 km.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan dan memverifikasi pokok bahasan berikut: menyusun investigasi teknis bila pelat kopling baru selalu kembali aus atau bau dalam waktu kurang dari 20.000 km.</p>
  <h4>Poin bahasan</h4><p>Akar masalah hampir selalu kombinasi kebiasaan pengendara (setengah kopling), kabel/aktuator tidak bebas (no free play), kebocoran oli, atau modifikasi torsi berlebih. (Halderman, 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>RCA kopling berulang: Mekanik + Fluida + Operasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa kondisi permukaan aus (licin gosong vs berminyak vs pegas patah). 2. Wawancarai kondisi rute dan kebiasaan pengemudi. 3. Perbaiki akar masalah sebelum pasang baru.</p>
  <h4>Contoh &amp; latihan</h4><p>Pelat kopling yang tampak berminyak di sisi dalam jelas menunjuk ke kebocoran sil mesin atau transmisi, bukan salah pengemudi. Sebutkan satu alasan mengapa menyetel free play terlalu sempit membuat kopling selip terus-menerus.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 14 dan membuka standar perawatan armada Bab 15.</p>
  <h4>Keterkaitan</h4><p>Integrasi prinsip RCA Buku 20 ke kasus otomotif.</p>
  <h4>Kesalahan umum</h4><p>Terus mengganti merek kampas kopling berbeda tanpa memperbaiki penyebab selip aslinya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Standar Inspeksi, Keandalan, dan Manajemen Armada</h2></summary>
<p><strong>Catatan:</strong> Menerapkan pencatatan riwayat, analisis oli berkala (SOE/UOA), dan pemeliharaan prediktif untuk armada niaga.</p>
  <details>
  <summary><h3>A. Analisis sampel oli bekas (UOA) untuk transmisi &amp; gardan berat</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan uji lab kadar logam aus (Fe, Cu, Al, Cr) untuk mendeteksi kerusakan gigi/bearing sebelum macet di jalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memanfaatkan uji lab kadar logam aus (Fe, Cu, Al, Cr) untuk mendeteksi kerusakan gigi/bearing sebelum macet di jalan.</p>
  <h4>Poin bahasan</h4><p>Lonjakan mendadak partikel tembaga (Cu) pada oli transmisi manual mengindikasikan keausan cincin sinkromesh, sedangkan besi (Fe) mengarah ke gigi atau bearing. (Halderman, 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>UOA = Used Oil Analysis; ppm logam aus; viskositas &amp; kadar air.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ambil sampel oli hangat representatif saat jadwal servis rutin. 2. Bandingkan tren kenaikan ppm terhadap sampel sebelumnya (bukan satu angka terpisah).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada armada dump truck tambang bernilai miliaran rupiah, uji UOA berbiaya ringan mampu menyelamatkan gardan utama dengan menjadwalkan penggantian bearing sebelum gigi hipoid rontok. Mengapa nilai rujukan analisis oli wajib berasal dari laboratorium terpercaya (rujuk Buku 48)?</p>
  <h4>Batas Cakupan</h4><p>Integrasi perawatan prediktif Cabang 05.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 77 ke Buku 48 (akreditasi lab).</p>
  <h4>Kesalahan umum</h4><p>Menunggu suara meraung keras di lapangan baru memeriksa kondisi oli gardan.</p>
  </details>
  <details>
  <summary><h3>B. Memeriksa suhu operasi dengan termometer inframerah</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan pemindaian suhu cepat pada casing transmisi, gardan, dan rumah bearing pasca-perjalanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan dan memverifikasi pokok bahasan berikut: menggunakan pemindaian suhu cepat pada casing transmisi, gardan, dan rumah bearing pasca-perjalanan.</p>
  <h4>Poin bahasan</h4><p>Suhu permukaan casing gardan yang jauh lebih panas dibanding unit kembar sejenis menandakan masalah level oli rendah, bearing macet, atau preload terlalu rapat. (Halderman, 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>IR thermal check; perbandingan antar-poros.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ukur suhu casing segera setelah unit berhenti kerja (tetap jaga jarak aman dari bagian berputar/knalpot). 2. Catat dan bandingkan terhadap garis dasar normal.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada truk tronton ber-sumbu ganda (tandem), apabila gardan belakang pertama bersuhu 110 °C sedangkan kedua hanya 65 °C, segera periksa level oli dan keausan bearing pada gardan pertama. Sebutkan satu keuntungan pemindaian suhu dibanding hanya inspeksi visual kebocoran.</p>
  <h4>Batas Cakupan</h4><p>Alat diagnostik non-kontak sederhana.</p>
  <h4>Keterkaitan</h4><p>Selaras dengan prinsip perawatan prediktif.</p>
  <h4>Kesalahan umum</h4><p>Menyentuh langsung casing gardan panas dengan tangan kosong untuk mengecek suhunya.</p>
  </details>
  <details>
  <summary><h3>C. Pengelolaan suku cadang dan mutu oli armada</h3></summary>
  <p><strong>Catatan:</strong> Mencegah salah isi oli atau pemasangan sil tiruan dengan kode warna tutup drum dan checklist verifikasi barang masuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan dan memverifikasi pokok bahasan berikut: mencegah salah isi oli atau pemasangan sil tiruan dengan kode warna tutup drum dan checklist verifikasi barang masuk.</p>
  <h4>Poin bahasan</h4><p>Banyak kerusakan transmisi armada berawal dari kesalahan mekanik baru mengambil oli dari jerigen tak berlabel. (Halderman, 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>Color-coded fluid labels; FIFO stok oli; suku cadang OEM/terpercaya.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Beri label besar jelas (misal ATF, CVTF, GL-4, GL-5) pada setiap pompa dan drum. 2. Simpan oli di tempat tertutup bebas masuknya air hujan.</p>
  <h4>Contoh &amp; latihan</h4><p>Mewajibkan pemindaian barcode oli sebelum diisi ke mobil pelanggan atau truk armada memangkas drastis risiko salah isi pelumas mahal. Sebutkan satu akibat jika drum oli gardan disimpan terbuka di area lembap.</p>
  <h4>Batas Cakupan</h4><p>Manajemen mutu bengkel armada.</p>
  <h4>Keterkaitan</h4><p>Menerapkan prinsip kontrol risiko operasional Buku 63.</p>
  <h4>Kesalahan umum</h4><p>Menuang oli sisa dari botol bekas tanpa label yang tidak jelas isinya.</p>
  </details>
  <details>
  <summary><h3>D. Pencatatan riwayat kerusakan dan MTBF komponen</h3></summary>
  <p><strong>Catatan:</strong> Mengukur ketahanan rata-rata antar-kegagalan (MTBF) untuk mengevaluasi mutu perbaikan dan merek suku cadang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan dan memverifikasi pokok bahasan berikut: mengukur ketahanan rata-rata antar-kegagalan (MTBF) untuk mengevaluasi mutu perbaikan dan merek suku cadang.</p>
  <h4>Poin bahasan</h4><p>Dengan melacak jarak tempuh setiap penggantian kopling, U-joint, atau CVT, manajer armada dapat menemukan merek/rute paling bermasalah. (Halderman, 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>MTBF = Mean Time/Distance Between Failures; data Work Order.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Catat odometer, kode komponen, penyebab ganti, dan merek pada sistem CMMS. 2. Tinjau komponen yang paling sering gagal setiap kuartal.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika U-joint pada truk rute pegunungan rata-rata bertahan 180.000 km namun satu unit baru rusak di 30.000 km, evaluasi segera sudut kopel atau proses pelumasan unit tersebut. Mengapa data sederhana ini penting bagi keandalan armada (rujuk Buku 20)?</p>
  <h4>Batas Cakupan</h4><p>Menghubungkan Buku 77 ke Buku 20 (CMMS/Keandalan).</p>
  <h4>Keterkaitan</h4><p>Menunjukkan kesatuan cabang Rekayasa Terapan dan Keandalan.</p>
  <h4>Kesalahan umum</h4><p>Tidak menyimpan riwayat perbaikan sehingga komponen yang sama terus gagal berulang.</p>
  </details>
  <details>
  <summary><h3>E. Daftar periksa inspeksi pra-pembelian mobil bekas (drivetrain)</h3></summary>
  <p><strong>Catatan:</strong> Memberikan panduan ringkas bagi pembaca awam untuk memeriksa kesehatan transmisi dan gardan sebelum membeli kendaraan bekas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan dan memverifikasi pokok bahasan berikut: memberikan panduan ringkas bagi pembaca awam untuk memeriksa kesehatan transmisi dan gardan sebelum membeli kendaraan bekas.</p>
  <h4>Poin bahasan</h4><p>Uji jalan dingin (saat mesin baru dinyalakan) sering paling jujur mengungkap gejala selip, jeda masuk D/R, atau bunyi gardan sebelum oli mengembang panas. (Halderman, 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>Cold shift test; cek dipstick oli; cek boot CV; cek bunyi belok penuh.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa kondisi warna/bau oli transmisi. 2. Uji pindah P-R-N-D saat dingin. 3. Uji belok penuh di ruang aman untuk mendeteksi bunyi klik CV joint.</p>
  <h4>Contoh &amp; latihan</h4><p>Menemukan oli transmisi berwarna hitam gosong atau rembesan tebal di sambungan transmisi-mesin saat membeli mobil bekas menjadi alasan kuat untuk menawar biaya perbaikan besar atau mundur. Sebutkan dua tanda peringatan utama CVT bekas yang sudah mulai bermasalah.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 15 dan membuka masa depan drivetrain Bab 16.</p>
  <h4>Keterkaitan</h4><p>Nilai praktis langsung bagi pembaca.</p>
  <h4>Kesalahan umum</h4><p>Hanya menguji mobil bekas saat mesin sudah dipanaskan penuh oleh penjual sebelumnya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Masa Depan Transmisi dan Drivetrain</h2></summary>
<p><strong>Catatan:</strong> Meninjau integrasi e-axle, transmisi hibrida canggih, pelumas khusus EV, serta diagnostik prediktif berbasis AI.</p>
  <details>
  <summary><h3>A. Arsitektur e-Axle terintegrasi pada kendaraan listrik</h3></summary>
  <p><strong>Catatan:</strong> Mengenal penggabungan motor listrik, inverter, dan gearbox reduksi satu kecepatan dalam satu rumah kompak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenal penggabungan motor listrik, inverter, dan gearbox reduksi satu kecepatan dalam satu rumah kompak.</p>
  <h4>Poin bahasan</h4><p>E-Axle memangkas jumlah sambungan kabel, menurunkan massa, serta mempermudah penempatan motor ganda depan-belakang untuk AWD listrik. (Gillespie, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>e-Axle (3-in-1); dual-motor e-AWD tanpa poros kopel tengah.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pahami bahwa mobil listrik AWD tidak memerlukan transfer case maupun driveshaft panjang di bawah kabin. 2. Rujuk Buku 24 untuk detail efisiensi motor listrik.</p>
  <h4>Contoh &amp; latihan</h4><p>Menghapus poros kopel mekanik tengah memungkinkan lantai belakang EV datar sempurna dan pengaturan rasio torsi depan-belakang seinstan perintah komputer. Sebutkan dua keunggulan pengemasan e-Axle dibanding sistem AWD mesin pembakaran dalam.</p>
  <h4>Batas Cakupan</h4><p>Arah utama drivetrain otomotif modern.</p>
  <h4>Keterkaitan</h4><p>Perluasan dari Bab 5E dan Bab 9E.</p>
  <h4>Kesalahan umum</h4><p>Menganggap mobil EV AWD tetap memiliki transfer case berantai dan poros kopel mekanis.</p>
  </details>
  <details>
  <summary><h3>B. Pelumas e-Fluid khusus untuk motor dan gearbox EV</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan tuntutan baru oli reduksi EV terhadap kompatibilitas isolasi tembaga, pendinginan motor, dan viskositas sangat rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan dan memverifikasi pokok bahasan berikut: menjelaskan tuntutan baru oli reduksi EV terhadap kompatibilitas isolasi tembaga, pendinginan motor, dan viskositas sangat rendah.</p>
  <h4>Poin bahasan</h4><p>Pada beberapa desain e-Axle, oli mengalir langsung menyentuh lilitan tembaga motor sehingga harus menjaga kestabilan dielektrik sekaligus melumasi gigi kecepatan tinggi. (Halderman, 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>e-Fluid; dielectric compatibility; low-viscosity high-speed gear oil.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Wajib gunakan e-Fluid resmi sesuai spesifikasi kelistrikan pabrikan. 2. Jangan mengisi oli gardan GL-5 biasa ke unit motor-gearbox terintegrasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Aditif belerang tinggi pada oli gardan konvensional dapat merusak lapisan isolasi lilitan tembaga motor listrik apabila digunakan pada e-Axle pendinginan oli langsung. Mengapa viskositas rendah penting pada gigi berputar di atas 15.000 rpm?</p>
  <h4>Batas Cakupan</h4><p>Tantangan tribologi kendaraan listrik.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pembahasan oli Bab 12A.</p>
  <h4>Kesalahan umum</h4><p>Menganggap oli reduksi EV boleh diisi sembarang oli transmisi manual atau gardan.</p>
  </details>
  <details>
  <summary><h3>C. Transmisi otomatis 8 hingga 10 percepatan dan efisiensi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan alasan pabrikan mobil konvensional dan hibrida terus menambah tingkat gigi sebelum beralih penuh ke listrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan dan memverifikasi pokok bahasan berikut: menjelaskan alasan pabrikan mobil konvensional dan hibrida terus menambah tingkat gigi sebelum beralih penuh ke listrik.</p>
  <h4>Poin bahasan</h4><p>Langkah gigi yang rapat menjaga mesin selalu bekerja di zona efisiensi puncak sekaligus menghadirkan akselerasi awal sangat responsif dan rpm tol super rendah. (Gillespie, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>8AT/9AT/10AT; wide ratio spread (~7 hingga 10×).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Evaluasi manfaat efisiensi bahan bakar dan kelancaran perpindahan dibanding kerumitan komponen dan biaya perbaikan. 2. Perhatikan disiplin perawatan oli bersih.</p>
  <h4>Contoh &amp; latihan</h4><p>Meski jumlah giginya bertambah hingga 10 tingkat, susunan planetari bertumpuk menjaga panjang total kotak transmisi tetap kompak masuk ke ruang mesin mobil modern. Sebutkan satu tantangan terbesar dalam merawat transmisi 8-10 percepatan.</p>
  <h4>Batas Cakupan</h4><p>Puncak evolusi transmisi konvensional.</p>
  <h4>Keterkaitan</h4><p>Perbandingan akhir terhadap Bab 4 dan Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menganggap jumlah gigi banyak otomatis membuat transmisi bebas kebutuhan ganti oli.</p>
  </details>
  <details>
  <summary><h3>D. Teknologi penggerak independen 4-motor (in-wheel / quad-motor)</h3></summary>
  <p><strong>Catatan:</strong> Mengenal kendali torsi penuh di setiap sudut roda secara terpisah untuk traksi luar biasa dan gerak berputar di tempat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan dan memverifikasi pokok bahasan berikut: mengenal kendali torsi penuh di setiap sudut roda secara terpisah untuk traksi luar biasa dan gerak berputar di tempat.</p>
  <h4>Poin bahasan</h4><p>Dengan satu motor di setiap roda, torque vectoring bekerja seinstan kilat tanpa satu pun diferensial mekanis, poros kopel, atau kopling gesek. (Gillespie, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>Quad-motor; in-wheel motor (tantangan unsprung mass!).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Evaluasi kelebihan kendali traksi mutlak terhadap kenaikan bobot unsprung bila motor dipasang di dalam roda (rujuk Buku 75 Bab 1B).</p>
  <h4>Contoh &amp; latihan</h4><p>Penempatan empat motor listrik di dalam rangka (bukan langsung di hub pelek) menjaga massa tak tersuspensi tetap ringan sekaligus meraih keunggulan kendali torsi independen. Mengapa motor in-wheel menimbulkan tantangan kenyamanan bagi suspensi?</p>
  <h4>Batas Cakupan</h4><p>Visi rekayasa drivetrain masa depan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kembali ke Buku 75 Bab 1B.</p>
  <h4>Kesalahan umum</h4><p>Mengira seluruh mobil listrik di jalan saat ini memakai motor tepat di dalam hub roda.</p>
  </details>
  <details>
  <summary><h3>E. Diagnostik prediktif drivetrain berbasis sensor dan AI</h3></summary>
  <p><strong>Catatan:</strong> Melihat bagaimana analisis pola arus motor, tekanan hidrolik, dan getaran ECU mampu meramal keausan sebelum gagal total.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan dan memverifikasi pokok bahasan berikut: melihat bagaimana analisis pola arus motor, tekanan hidrolik, dan getaran ECU mampu meramal keausan sebelum gagal total.</p>
  <h4>Poin bahasan</h4><p>Peringatan dini saat profil tekanan perpindahan gigi mulai berubah beberapa persen memungkinkan perawatan terencana jauh sebelum kampas habis. (Halderman, 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>Connected powertrain telemetry; adaptive shift learning.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Manfaatkan data peringatan dini untuk memeriksa kondisi oli dan filter lebih cepat. 2. Tetap gabungkan data elektronik dengan pemeriksaan fisik nyata.</p>
  <h4>Contoh &amp; latihan</h4><p>Sistem telematika armada truk modern memantau suhu oli transmisi dan waktu perpindahan gigi setiap perjalanan untuk menyarankan jadwal servis berbasis kondisi nyata. Sebutkan satu manfaat utama pendekatan berbasis kondisi dibanding jadwal kalender kaku.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 16 dan mengantar ke ringkasan akhir Bab 17.</p>
  <h4>Keterkaitan</h4><p>Sinergi keandalan dengan cabang Rekayasa Terapan.</p>
  <h4>Kesalahan umum</h4><p>Menunggu lampu peringatan merah menyala atau truk mogok di jalan untuk servis.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Ringkasan Konsep Kunci Transmisi dan Drivetrain</h2></summary>
<p><strong>Catatan:</strong> Menyintesis seluruh rumus, jenis transmisi, aturan pelumas, dan peta diagnosis cepat dalam satu bab referensi.</p>
  <details>
  <summary><h3>A. Peta perbandingan lengkap 6 jenis transmisi</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan karakteristik Manual, AT Planetari, CVT, DCT, AMT, dan reduksi tunggal EV dalam satu ringkasan tegas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyatukan karakteristik Manual, AT Planetari, CVT, DCT, AMT, dan reduksi tunggal EV dalam satu ringkasan tegas.</p>
  <h4>Poin bahasan</h4><p>Pemahaman karakter mekanis masing-masing mencegah salah pilih kendaraan, salah cara mengemudi, maupun salah mengisi oli. (Halderman, 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>Ringkasan 6 arsitektur transmisi.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Sebutkan satu keunggulan utama, satu kelemahan, dan satu jenis oli/perawatan wajib untuk tiap jenis transmisi.</p>
  <h4>Contoh &amp; latihan</h4><p>CVT unggul pada kehalusan kota namun butuh CVTF ketat; AT tangguh beban berat; DCT cepat sporty; manual murah tahan banting; EV super ringkas 1 rasio. Mengapa membedakan jenis transmisi sebelum memilih oli wajib dilakukan?</p>
  <h4>Batas Cakupan</h4><p>Referensi perbandingan cepat.</p>
  <h4>Keterkaitan</h4><p>Merangkum Bab 3, Bab 4, Bab 5, dan Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua transmisi tanpa pedal kopling memiliki konstruksi dalam yang sama.</p>
  </details>
  <details>
  <summary><h3>B. Ringkasan rumus kunci transmisi dan drivetrain</h3></summary>
  <p><strong>Catatan:</strong> Menghimpun kembali rumus torsi roda, daya roda, kecepatan kendaraan, kapasitas kopling, crawl ratio, gradeability, frekuensi kopel, dan re-gearing.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan dan memverifikasi pokok bahasan berikut: menghimpun kembali rumus torsi roda, daya roda, kecepatan kendaraan, kapasitas kopling, crawl ratio, gradeability, frekuensi kopel, dan re-gearing.</p>
  <h4>Poin bahasan</h4><p>Kumpulan persamaan dasar ini memungkinkan analisis kuantitatif cepat untuk berbagai skenario modifikasi dan performa kendaraan. (Gillespie, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>T_roda; P_roda; v; T_c; crawl ratio; FDR_baru; f_kopel.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan seluruh satuan selaras sebelum menghitung. 2. Selalu periksa faktor efisiensi mekanis dan radius efektif ban dari Buku 76.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: apabila rasio gigi 1 adalah 3,6, gardan 4,1, dan 4L adalah 2,7, maka crawl ratio = 3,6 × 4,1 × 2,7 = 39,9:1. Hitung ulang kecepatan pada 2.500 rpm bila rasio total 3,0 dan keliling ban 2,1 m.</p>
  <h4>Batas Cakupan</h4><p>Lembar rumus terpadu.</p>
  <h4>Keterkaitan</h4><p>Merangkum perhitungan Bab 1, Bab 2, Bab 3, Bab 8, Bab 11, dan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Melupakan pembagian 1000 atau faktor 60 saat mengonversi rpm ke km/jam.</p>
  </details>
  <details>
  <summary><h3>C. Peta diagnosis cepat gejala drivetrain</h3></summary>
  <p><strong>Catatan:</strong> Menyandingkan keluhan utama (selip, flare/delay, shudder, klik belok, getar gas, whine gardan, clunk D-R) dengan komponen tersangka pertama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan dan memverifikasi pokok bahasan berikut: menyandingkan keluhan utama (selip, flare/delay, shudder, klik belok, getar gas, whine gardan, clunk D-R) dengan komponen tersangka pertama.</p>
  <h4>Poin bahasan</h4><p>Pemeriksaan berurutan dari oli/boot/mount sederhana mencegah pembongkaran transmisi mahal yang tidak perlu. (Halderman, 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>Peta gejala → cek pertama paling murah.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Mulai dari cek level/warna/bau oli, boot CV, mount, dan DTC. 2. Baru lanjut ke pembongkaran fisik bila penyebab luar tersingkir.</p>
  <h4>Contoh &amp; latihan</h4><p>Klik saat belok penuh menunjuk outer CV joint; getar saat gas lurus menunjuk inner CV joint; dengung frekuensi tinggi ikut rpm menunjuk bearing/gigi; bau hangus saat tanjakan menunjuk kopling selip. Tentukan pemeriksaan pertama untuk keluhan bunyi denting saat pindah D ke R.</p>
  <h4>Batas Cakupan</h4><p>Panduan diagnostik bengkel.</p>
  <h4>Keterkaitan</h4><p>Merangkum Bab 10 dan Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Langsung mengganti komponen termahal sebelum memeriksa sumber gangguan sederhana.</p>
  </details>
  <details>
  <summary><h3>D. Lima kebiasaan emas memperpanjang umur drivetrain</h3></summary>
  <p><strong>Catatan:</strong> Merangkum praktik sederhana harian bagi pemilik kendaraan: oli tepat waktu, rem parkir di tanjakan, berhenti penuh sebelum P/R, cek boot CV, dan hindari 4H di aspal kering.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan dan memverifikasi pokok bahasan berikut: merangkum praktik sederhana harian bagi pemilik kendaraan: oli tepat waktu, rem parkir di tanjakan, berhenti penuh sebelum P/R, cek boot CV, dan hindari 4H di aspal kering.</p>
  <h4>Poin bahasan</h4><p>Lima kebiasaan berbiaya nol hingga rendah ini sanggup menyelamatkan biaya perbaikan transmisi puluhan juta rupiah. (Halderman, 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>5 golden drivetrain care habits.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Terapkan kelima kebiasaan ini dan bagikan ke pengemudi armada maupun keluarga.</p>
  <h4>Contoh &amp; latihan</h4><p>Menjaga warna oli tetap sehat serta tidak menyiksa kopling dengan menahan gas di tanjakan adalah cara paling terbukti mencapai umur transmisi ratusan ribu kilometer. Sebutkan satu kebiasaan khusus wajib bagi pemilik kendaraan 4WD part-time.</p>
  <h4>Batas Cakupan</h4><p>Panduan praktis akhir.</p>
  <h4>Keterkaitan</h4><p>Merangkum Bab 8, Bab 12, dan Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menunggu komponen benar-benar macet sebelum menyadari manfaat perawatan preventif.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi integratif akhir Buku 77</h3></summary>
  <p><strong>Catatan:</strong> Menguji penguasaan pembaca dengan kasus diagnosis dan perhitungan terpadu dari kopling hingga ban penggerak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan dan memverifikasi pokok bahasan berikut: menguji penguasaan pembaca dengan kasus diagnosis dan perhitungan terpadu dari kopling hingga ban penggerak.</p>
  <h4>Poin bahasan</h4><p>Pembaca diharapkan mampu menelusuri aliran torsi, menghitung efek perubahan rasio/ban, dan memilih strategi diagnosis yang logis. (Gillespie, 2021; Halderman, 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>Latihan sintesis akhir.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung kebutuhan re-gearing saat ban diperbesar. 2. Bedakan penyebab getaran roda vs poros kopel. 3. Pilih langkah perawatan tepat untuk transmisi otomatis yang mulai bergetar halus.</p>
  <h4>Contoh &amp; latihan</h4><p>Skenario: truk pikap 4WD menanjak berbatu setelah menaikkan ukuran ban dari 29 ke 33 inci mengeluh tenaga lemah dan transmisi cepat panas. Berikan dua rekomendasi teknis paling tepat berdasarkan Buku 76 dan Buku 77.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 17 menuju integrasi seri Bab 18.</p>
  <h4>Keterkaitan</h4><p>Sintesis kompetensi menyeluruh Buku 77.</p>
  <h4>Kesalahan umum</h4><p>Memisahkan analisis transmisi dari ukuran ban dan beban kendaraan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Integrasi Seri Otomotif: Kemudi, Ban, dan Drivetrain</h2></summary>
<p><strong>Catatan:</strong> Menyatukan keseluruhan seri Buku 75, Buku 76, dan Buku 77 sebagai satu sistem gerak kendaraan yang utuh.</p>
  <details>
  <summary><h3>A. Sinergi segitiga sasis: Buku 75, Buku 76, dan Buku 77</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa kenyamanan, keamanan belok, pengereman, dan efisiensi energi lahir dari kerja bersama ketiga sistem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bahwa kenyamanan, keamanan belok, pengereman, dan efisiensi energi lahir dari kerja bersama ketiga sistem.</p>
  <h4>Poin bahasan</h4><p>Torsi mesin dari Buku 77 tidak berguna tanpa traksi ban Buku 76 dan kontrol geometri suspensi Buku 75. (Gillespie, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>Segitiga sistem: Drivetrain (77) ↔ Ban/Roda (76) ↔ Kemudi/Suspensi (75).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Saat mendiagnosis keluhan kompleks (misal getar, tarik, boros BBM), periksa keterkaitan lintas ketiga sistem tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Keluhan konsumsi bahan bakar boros dapat berakar dari tekanan ban kurang (76), kesalahan sudut toe (75), atau selip torque converter/gigi macet (77). Berikan satu contoh lain keluhan yang wajib dicek lintas ketiga buku ini.</p>
  <h4>Batas Cakupan</h4><p>Sintesis utuh seri sasis-drivetrain.</p>
  <h4>Keterkaitan</h4><p>Menutup seri Buku 75-77 dalam rumpun Otomotif.</p>
  <h4>Kesalahan umum</h4><p>Menganalisis setiap gangguan mobil secara terkotak-kotak tanpa melihat gambaran keseluruhan.</p>
  </details>
  <details>
  <summary><h3>B. Daftar periksa pemeliharaan terpadu 10.000 km hingga 40.000 km</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan seluruh jadwal inspeksi kaki-kaki, rotasi/tekanan ban, boot CV, serta oli transmisi dan gardan dalam satu jadwal ringkas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan dan memverifikasi pokok bahasan berikut: menggabungkan seluruh jadwal inspeksi kaki-kaki, rotasi/tekanan ban, boot CV, serta oli transmisi dan gardan dalam satu jadwal ringkas.</p>
  <h4>Poin bahasan</h4><p>Satu jadwal perawatan preventif terpadu memudahkan pemilik kendaraan pribadi maupun manajer armada menjaga keselamatan dan efisiensi. (Halderman, 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>Jadwal berkala 1k/10k/20k/40k km (severe service).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Catat seluruh hasil inspeksi dan angka ukur pada satu buku servis terpadu. 2. Tangani temuan kecil sebelum merusak komponen pasangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pemeriksaan rutin satu kali tiap 10.000 km yang mencakup tekanan/alur/rotasi ban, boot CV, ball joint, dan level fluida hanya butuh waktu singkat namun mencegah hampir semua kerusakan mendadak di jalan raya. Sebutkan dua item yang wajib diganti pada interval 40.000 km kondisi macet parah.</p>
  <h4>Batas Cakupan</h4><p>Alat bantu pemeliharaan praktis.</p>
  <h4>Keterkaitan</h4><p>Integrasi Buku 75 Bab 16E, Buku 76 Bab 8C, dan Buku 77 Bab 12E.</p>
  <h4>Kesalahan umum</h4><p>Menganggap jadwal ganti oli mesin saja sudah cukup mewakili perawatan seluruh kendaraan.</p>
  </details>
  <details>
  <summary><h3>C. Rujukan lanjutan menuju powertrain hibrida dan listrik (Buku 24)</h3></summary>
  <p><strong>Catatan:</strong> Mengarahkan pembaca yang ingin mendalami konversi energi mesin, motor listrik, dan manajemen baterai ke buku terkait.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan dan memverifikasi pokok bahasan berikut: mengarahkan pembaca yang ingin mendalami konversi energi mesin, motor listrik, dan manajemen baterai ke buku terkait.</p>
  <h4>Poin bahasan</h4><p>Fokus Buku 77 berhenti pada mekanika penyaluran torsi; aspek termodinamika mesin, baterai, dan elektronika daya dibahas lebih dalam pada cabang Konversi Energi dan Bidang 04 Kelistrikan. (Halderman, 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>Rujukan lintas cabang: Buku 24 dan Bidang 04.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gunakan pemahaman reduksi gigi dan efisiensi drivetrain Buku 77 sebagai fondasi saat menghitung kebutuhan daya motor EV di buku lanjutan.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan menguasai efisiensi mekanis serta kebutuhan gaya dorong roda, perancang lebih mudah menghitung ukuran motor listrik dan kapasitas baterai yang sesuai. Sebutkan satu perubahan terbesar pada struktur drivetrain ketika beralih dari mesin bensin ke EV murni.</p>
  <h4>Batas Cakupan</h4><p>Penjembatan lintas cabang/bidang.</p>
  <h4>Keterkaitan</h4><p>Menutup batas cakupan yang ditetapkan di Bab 1E.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan kajian desain baterai kimia ke dalam buku mekanika transmisi.</p>
  </details>
  <details>
  <summary><h3>D. Etika teknis, keselamatan jalan, dan tanggung jawab bengkel</h3></summary>
  <p><strong>Catatan:</strong> Menekankan bahwa setiap baut roda, sambungan kopel, dan spesifikasi oli menyangkut langsung keselamatan penumpang dan pengguna jalan lain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan dan memverifikasi pokok bahasan berikut: menekankan bahwa setiap baut roda, sambungan kopel, dan spesifikasi oli menyangkut langsung keselamatan penumpang dan pengguna jalan lain.</p>
  <h4>Poin bahasan</h4><p>Kejujuran diagnosis, kepatuhan pada kunci torsi, dan penolakan jalan pintas berbahaya merupakan inti profesionalisme insinyur dan teknisi otomotif. (Halderman, 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>Standar profesi otomotif; dokumentasi kerja.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Biasakan uji jalan verifikasi aman pasca-servis besar. 2. Edukasi pemilik kendaraan secara transparan mengenai risiko menunda perbaikan komponen kritis.</p>
  <h4>Contoh &amp; latihan</h4><p>Transparansi teknisi yang menunjukkan langsung foto boot CV robek atau print-out spooring membangun kepercayaan jangka panjang pelanggan jauh lebih kuat dibanding penggantian komponen tanpa penjelasan. Sebutkan dua kebiasaan keselamatan akhir paling penting sebelum menyerahkan mobil kembali ke pemilik.</p>
  <h4>Batas Cakupan</h4><p>Nilai etika profesi teknik.</p>
  <h4>Keterkaitan</h4><p>Menyambung semangat K3 di seluruh seri.</p>
  <h4>Kesalahan umum</h4><p>Menutup mata terhadap komponen keselamatan aus demi menekan biaya servis jangka pendek.</p>
  </details>
  <details>
  <summary><h3>E. Penutup dan rangkuman daftar pustaka seri</h3></summary>
  <p><strong>Catatan:</strong> Mengakhiri Buku 77 dengan rekomendasi referensi teknis otomotif klasik dan mutakhir untuk pendalaman lebih lanjut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan dan memverifikasi pokok bahasan berikut: mengakhiri Buku 77 dengan rekomendasi referensi teknis otomotif klasik dan mutakhir untuk pendalaman lebih lanjut.</p>
  <h4>Poin bahasan</h4><p>Empat buku rujukan utama (Gillespie, Pacejka, Halderman, Reimpell et al.) menjadi pijakan kokoh bagi kajian dinamika kendaraan, ban, sasis, dan transmisi secara akademis maupun praktis. (Gillespie, 2021; Halderman, 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>Daftar pustaka inti seri Buku 75-77.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pilih satu proyek inspeksi nyata pada kendaraan pribadi atau bengkel terdekat untuk mempraktikkan pemahaman ketiga buku secara langsung.</p>
  <h4>Contoh &amp; latihan</h4><p>Penguasaan menyeluruh mulai dari cara kerja kopling hingga jejak kontak ban di aspal memberi perspektif insinyur yang lengkap dan membumi dalam dunia otomotif. Sebutkan satu buku acuan terbaik dari daftar pustaka untuk memperdalam perhitungan dinamika kendaraan dan rasio gigi.</p>
  <h4>Batas Cakupan</h4><p>Penutup keseluruhan Buku 77.</p>
  <h4>Keterkaitan</h4><p>Menutup seluruh rangkaian Buku 75, 76, dan 77.</p>
  <h4>Kesalahan umum</h4><p>Berhenti pada hafalan istilah tanpa menerapkan disiplin pengukuran dan inspeksi nyata.</p>
  </details>
</details>

<h2>Daftar Pustaka</h2>
<ul>
<li>Halderman, J. D. (2020). Automotive Technology: Principles, Diagnosis, and Service (6th ed.). Pearson. ISBN 978-0-13-525727-2.</li>
<li>Gillespie, T. D. (2021). Fundamentals of Vehicle Dynamics (Revised Edition). SAE International. ISBN 978-1-4686-0176-3.</li>
<li>Wong, J. Y. (2024). Terramechanics and Off-Road Vehicle Engineering: Terrain Behaviour and Off-Road Mobility (3rd ed.). Butterworth-Heinemann. ISBN 978-0-443-15614-4.</li>
<li>Esposito, A. (2009). Fluid Power with Applications (7th ed.). Pearson. ISBN 978-0-13-513690-4.</li>
</ul>