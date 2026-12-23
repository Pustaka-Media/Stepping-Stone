<h1>Posisi dan Perpindahan: LVDT, Encoder, dan Sensor Hall</h1>

<p><strong>Identitas Buku:</strong> Bidang 02. Teknik Mesin | Cabang 02. Kontrol Mekatronika dan Robotika | Kelompok Sensor dan Aktuator | Blueprint Buku 41 | Cakupan 19 bab, 97 subbab | Bahasa Indonesia baku | Sistem satuan SI.</p>

<p><strong>Batas Cakupan:</strong> Pengukuran posisi dan displacement: linear — potensiometer, LVDT/RVDT, proximity displacement (induktif, kapasitif, eddy current), magnetostrictive, string potentiometer; rotary — encoder inkremental (A/B/Z, PPR) dan absolut (SSI/parallel), resolver (pengantar), tachometer dan RPM; sensor efek Hall untuk posisi dan kecepatan; akurasi, resolusi, dan repeatability; antarmuka output (analog, pulse, serial); pemasangan terhadap getaran dan kontaminasi. Pemakaian encoder/LVDT dalam persepsi dan navigasi robot ada di Buku 32 (Kontrol Mekatronika dan Robotika); di sini prinsip dan pemilihannya. TIDAK membahas elektronik antarmuka encoder detail (milik cabang Elektronika, Semikonduktor, dan Mikroelektronika di bidang 04 KELISTRIKAN), tidak membahas metrologi dimensi tingkat laboratorium (milik rumpun Metrologi dan Inspeksi Teknik di Teknik Produksi dan Manufaktur), dan tidak membahas pengukuran sudut presisi tinggi (di luar cakupan seri ini).</p>

<h2>Daftar Pustaka Utama</h2>
<ul>
<li>Fraden, J. (2016). <em>Handbook of Modern Sensors: Physics, Designs, and Applications</em> (Ed. 5). Cham: Springer.</li>
<li>Doebelin, E. O. (2003). <em>Measurement Systems: Application and Design</em> (Ed. 5). New York: McGraw-Hill.</li>
<li>Bentley, J. P. (2005). <em>Principles of Measurement Systems</em> (Ed. 4). Harlow: Pearson Prentice Hall.</li>
<li>Alciatore, D. G., &amp; Histand, M. B. (2018). <em>Introduction to Mechatronics and Measurement Systems</em> (Ed. 5). New York: McGraw-Hill.</li>
</ul>

<h2>Daftar Bab Buku 41</h2>

<details>
<summary><h2>Bab 1: Konsep Dasar Pengukuran Posisi dan Perpindahan</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan klasifikasi sensor linier dan rotasi serta perbedaan akurasi, resolusi, dan keterulangan pada pengukuran perpindahan.</p>
  <details>
  <summary><h3>A. Posisi Absolut vs Perpindahan Relatif (Inkremental)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membedakan sensor yang langsung mengetahui posisi unik setelah listrik padam dari sensor yang menghitung perubahan langkah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan sensor yang langsung mengetahui posisi unik setelah listrik padam dari sensor yang menghitung perubahan langkah.</p>
  <h4>Poin bahasan</h4><p>Sensor posisi absolut (LVDT, potensiometer, encoder absolut) langsung membaca koordinat aktual begitu catu daya menyala. Sensor inkremental hanya melaporkan pulsa perubahan gerak sehingga membutuhkan prosedur <em>homing</em> menuju titik referensi setiap kali listrik kembali hidup.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemilihan antara sensor absolut dan inkremental menentukan waktu pemulihan mesin pasca-pemadaman listrik (Fraden, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Absolut: koordinat langsung valid saat power ON; Inkremental: butuh homing (limit switch / Z-index).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sumbu utama mesin CNC atau lengan robot, encoder absolut menghemat waktu start-up karena operator tidak perlu mengembalikan semua sumbu ke sakelar batas tiap pagi. Latihan: sebutkan satu kerugian sensor inkremental pada sistem angkat vertikal bila terjadi mati lampu singkat.</p>
  <h4>Batas Cakupan</h4><p>Prinsip dasar penginderaan posisi; aplikasi navigasi robot dibahas di Buku 32.</p>
  <h4>Keterkaitan</h4><p>Dasar pemilihan LVDT (Bab 3) dan Encoder (Bab 8–9).</p>
  <h4>Kesalahan umum</h4><p>Memakai encoder inkremental tanpa rutinitas homing lalu berharap posisi nol otomatis benar saat restart.</p>
  </details>
  <details>
  <summary><h3>B. Akurasi, Resolusi, dan Repeatability Sensor Posisi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membedakan ketajaman langkah terkecil (resolusi), kedekatan ke nilai benar (akurasi), dan konsistensi pengulangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan ketajaman langkah terkecil (resolusi), kedekatan ke nilai benar (akurasi), dan konsistensi pengulangan.</p>
  <h4>Poin bahasan</h4><p>Resolusi adalah perubahan jarak atau sudut terkecil yang dapat dideteksi sensor (misalnya 0,001 mm atau 0,1°). Repeatability mengukur sebaran saat kembali ke titik sama berulang kali, sedangkan akurasi mengukur selisih terhadap standar panjang acuan.</p>
  <h4>Definisi &amp; notasi</h4><p>Menurut prinsip metrologi sensor, resolusi tinggi tidak otomatis menjamin akurasi tinggi apabila terdapat error linearitas atau drift suhu (Doebelin, 2003).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hubungan ideal: Resolusi ≤ 1/4 hingga 1/10 dari toleransi posisi target proses.</p>
  <h4>Contoh &amp; latihan</h4><p>Sensor dengan resolusi 1 µm namun linearitas ±50 µm dapat membagi langkah sangat halus tetapi tetap meleset hingga 0,05 mm dari ukuran sebenarnya. Latihan: untuk mesin pick-and-place yang selalu mengulang titik tetap, parameter mana yang paling menentukan?</p>
  <h4>Batas Cakupan</h4><p>Parameter kinerja metrologi dasar; kalibrasi laboratorium dimensi milik rumpun Metrologi.</p>
  <h4>Keterkaitan</h4><p>Dipakai pada seluruh spesifikasi Bab 2 hingga Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Membeli sensor mahal hanya berpatokan pada angka resolusi terbesar di brosur tanpa memeriksa linearitas.</p>
  </details>
  <details>
  <summary><h3>C. Linearitas, Histeresis, dan Backlash Mekanis</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menganalisis sumber penyimpangan posisi akibat ketidaklurusan kurva sinyal dan celah gerak balik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis sumber penyimpangan posisi akibat ketidaklurusan kurva sinyal dan celah gerak balik.</p>
  <h4>Poin bahasan</h4><p>Linearitas menyatakan seberapa dekat kurva keluaran sensor terhadap garis lurus ideal (% Full Scale). Histeresis muncul ketika pembacaan saat bergerak maju sedikit berbeda dari pembacaan saat bergerak mundur akibat gesekan atau efek magnet sisa.</p>
  <h4>Definisi &amp; notasi</h4><p>Kesalahan non-linearitas lazim dinyatakan sebagai % FS maksimum terhadap garis <em>best-fit straight line</em> (BFSL) (Bentley, 2005).</p>
  <h4>Rumus &amp; prosedur</h4><p>Histeresis (%) = (|y_maju − y_mundur|_max / FS) × 100%.</p>
  <h4>Contoh &amp; latihan</h4><p>Sensor linier 0–100 mm yang membaca 50,12 mm saat maju dan 50,06 mm saat mundur memiliki histeresis 0,06 mm (0,06% FS). Latihan: mengapa sensor non-kontak seperti LVDT hampir bebas histeresis mekanis?</p>
  <h4>Batas Cakupan</h4><p>Evaluasi karakteristik statis sensor posisi.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke perlindungan pemasangan Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan backlash ulir leadscrew ketika memasang encoder hanya di ujung poros motor.</p>
  </details>
  <details>
  <summary><h3>D. Sensor Kontak vs Non-Kontak</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membandingkan keausan gesekan pada sensor kontak (potensiometer) terhadap umur pakai panjang sensor non-kontak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan keausan gesekan pada sensor kontak (potensiometer) terhadap umur pakai panjang sensor non-kontak.</p>
  <h4>Poin bahasan</h4><p>Sensor kontak (potensiometer karbon/plastik, string pot) murah dan sederhana tetapi mengalami aus gesekan seiring jutaan siklus. Sensor non-kontak (LVDT, induktif, kapasitif, eddy current, magnetostrictive, Hall, optik) bebas aus gesekan sehingga cocok untuk mesin berkecepatan tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>Ketiadaan gesekan mekanis pada elemen transduser memperpanjang umur operasional hingga lebih dari 10⁸ siklus (Fraden, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kontak: murah, lambat, rentan aus; Non-kontak: awet, cepat, tahan getaran bila terpasang benar.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengganti potensiometer geser di mesin press berkecepatan 60 langkah/min dengan sensor magnetostrictive menghilangkan penggantian sensor aus setiap 4 bulan. Latihan: sebutkan satu keunggulan potensiometer kabel tarik (<em>string pot</em>) dibanding sensor batang kaku.</p>
  <h4>Batas Cakupan</h4><p>Klasifikasi mekanis tingkat atas.</p>
  <h4>Keterkaitan</h4><p>Menjadi peta jalan Bab 2 hingga Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Memasang potensiometer murah pada poros kipas berputar cepat terus-menerus.</p>
  </details>
  <details>
  <summary><h3>E. Pemilihan Antarmuka Output: Analog, Pulsa, dan Serial</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyesuaikan jenis keluaran sinyal sensor posisi (0–10 V, 4–20 mA, quadrature A/B, SSI) terhadap kontroler.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyesuaikan jenis keluaran sinyal sensor posisi (0–10 V, 4–20 mA, quadrature A/B, SSI) terhadap kontroler.</p>
  <h4>Poin bahasan</h4><p>Sensor linier jarak pendek sering memakai keluaran analog (0–10 V atau 4–20 mA). Encoder inkremental mengirim pulsa persegi digital (A/B/Z), sedangkan encoder absolut memakai antarmuka serial sinkron seperti SSI, BiSS, atau fieldbus industri.</p>
  <h4>Definisi &amp; notasi</h4><p>Transmisi arus 4–20 mA dan sinyal diferensial RS-422 sangat kebal terhadap jatuh tegangan serta derau EMI kabel panjang (Alciatore &amp; Histand, 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jarak jauh/bising → 4–20 mA, RS-422 diferensial, atau SSI/fieldbus; Jarak pendek panel → 0–10 V atau open-collector.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada jalur kabel 25 m menuju CNC, sinyal encoder TTL biasa mudah korup oleh noise inverter sehingga dipilih tipe diferensial Line Driver RS-422. Latihan: sebutkan fungsi sinyal referensi Z pada encoder inkremental.</p>
  <h4>Batas Cakupan</h4><p>Gambaran tingkat sistem sinyal output; rangkaian elektronika detail ada di Bidang 04 Kelistrikan.</p>
  <h4>Keterkaitan</h4><p>Diperdalam pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Memakai kabel sinyal single-ended panjang tanpa pelindung untuk encoder berfrekuensi tinggi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Potensiometer Linier, Rotary, dan String Potentiometer</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas prinsip pembagi tegangan pada sensor posisi paling ekonomis beserta batasan keausan dan kebisingan wiper.</p>
  <details>
  <summary><h3>A. Prinsip Pembagi Tegangan pada Potensiometer</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghitung tegangan keluaran proporsional terhadap perpindahan sumbu wiper sepanjang elemen resistif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung tegangan keluaran proporsional terhadap perpindahan sumbu wiper sepanjang elemen resistif.</p>
  <h4>Poin bahasan</h4><p>Potensiometer linier atau putar bekerja seperti pembagi tegangan variabel. Tegangan eksitasi DC (mis. 5 V atau 10 V) dipasang di kedua ujung jalur resistif, dan kontak geser (wiper) mengambil tegangan sebanding dengan posisi mekanisnya.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk resistansi total R_T dan posisi fraksional x/L, tegangan keluaran ideal V_out = V_ex · (x / L_max), dengan V_ex tegangan eksitasi (V), x perpindahan (mm), dan L_max langkah penuh (mm) pada beban berimpedansi tinggi (Doebelin, 2003).</p>
  <h4>Rumus &amp; prosedur</h4><p>V_out = V_ex · (x / L_max) (tanpa efek pembebanan).</p>
  <h4>Contoh &amp; latihan</h4><p>Potensiometer linier langkah 200 mm disuplai 10 VDC menghasilkan 3,5 V tepat pada posisi x = 70 mm. Latihan: hitung posisi x bila V_out terbaca 8,25 V.</p>
  <h4>Batas Cakupan</h4><p>Sensor resistif dasar; efek pembebanan detail tingkat rangkaian dibahas di Bidang 04 Kelistrikan.</p>
  <h4>Keterkaitan</h4><p>Bandingkan dengan LVDT non-kontak pada Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan beban resistansi rendah ke wiper yang melengkungkan kurva linearitas.</p>
  </details>
  <details>
  <summary><h3>B. Material Elemen Resistif: Wirewound vs Conductive Plastic</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memilih antara ketahanan suhu potensiometer lilitan kawat dan kehalusan resolusi kontinu plastik konduktif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih antara ketahanan suhu potensiometer lilitan kawat dan kehalusan resolusi kontinu plastik konduktif.</p>
  <h4>Poin bahasan</h4><p>Potensiometer <em>wirewound</em> melilitkan kawat tipis sehingga tahan daya dan stabil suhu, namun resolusinya bertahap (melompat antar lilitan kawat). Tipe <em>conductive plastic</em> memiliki permukaan halus hampir tanpa batas resolusi dan umur siklus jauh lebih panjang.</p>
  <h4>Definisi &amp; notasi</h4><p>Ketidakmulusan resolusi potensiometer lilitan kawat ditentukan oleh jumlah lilitan per milimeter panjang langkah (Fraden, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Wirewound: resolusi terbatas lilitan, murah; Conductive plastic: resolusi kontinu, umur 10⁷–10⁸ gerakan.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk pengendalian posisi katup proporsional halus, potensiometer plastik konduktif mencegah lonjakan sinyal mikro yang membuat katup bergetar. Latihan: mengapa debu dan kelembapan mempercepat noise loncat pada kontak wiper?</p>
  <h4>Batas Cakupan</h4><p>Seleksi material elemen kontak.</p>
  <h4>Keterkaitan</h4><p>Relevan untuk perawatan keausan Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Memakai potensiometer audio karbon biasa untuk umpan balik posisi mesin industri.</p>
  </details>
  <details>
  <summary><h3>C. String Potentiometer (Draw-Wire Sensor) untuk Langkah Panjang</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengukur perpindahan linier hingga beberapa meter di ruang sempit memakai kabel baja berpegas gulung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur perpindahan linier hingga beberapa meter di ruang sempit memakai kabel baja berpegas gulung.</p>
  <h4>Poin bahasan</h4><p>String potentiometer menggabungkan gulungan kabel baja lentur berpegas dengan potensiometer putar atau encoder internal. Ketika kabel ditarik keluar mengikuti gerakan benda, drum berputar dan diubah menjadi sinyal jarak yang presisi.</p>
  <h4>Definisi &amp; notasi</h4><p>Sensor draw-wire menawarkan rasio langkah ukur terhadap ukuran bodi yang sangat ringkas (100 mm hingga 10+ m) (Bentley, 2005).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kecepatan tarik dan sudut miring maksimum kabel harus dibatasi sesuai katalog agar pegas tidak melompat keluar jalur.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk mengukur tinggi angkat forklift hingga 4 m, sensor draw-wire kompak di tiang mast jauh lebih praktis daripada memasang batang LVDT sepanjang 4 m. Latihan: sebutkan bahaya melepaskan ujung kabel tarik secara mendadak (<em>snap-back</em>).</p>
  <h4>Batas Cakupan</h4><p>Varian sensor langkah panjang ekonomis.</p>
  <h4>Keterkaitan</h4><p>Alternatif bagi sensor magnetostrictive Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan kabel baja ditarik menyamping tajam sehingga bergesekan mengikis bibir keluar bodi sensor.</p>
  </details>
  <details>
  <summary><h3>D. Efek Loading Error pada Pengukuran Tegangan Wiper</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menjelaskan penurunan linearitas bila impedansi masuk alat ukur (PLC/ADC) tidak jauh lebih besar dari resistansi potensiometer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan penurunan linearitas bila impedansi masuk alat ukur (PLC/ADC) tidak jauh lebih besar dari resistansi potensiometer.</p>
  <h4>Poin bahasan</h4><p>Ketika sinyal wiper masuk ke input analog berimpedansi terlalu kecil, sebagian arus bocor melewati beban sehingga membelokkan garis lurus keluaran ke bawah. Gunakan rasio impedansi masuk minimal 100 kali resistansi potensiometer.</p>
  <h4>Definisi &amp; notasi</h4><p>Loading error maksimum terjadi di sekitar x/L ≈ 0,67 dengan besar proporsional terhadap rasio R_pot / R_load (Doebelin, 2003).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan praktis: R_input_PLC ≥ 100 · R_pot (mis. R_pot = 5 kΩ → R_in ≥ 500 kΩ).</p>
  <h4>Contoh &amp; latihan</h4><p>Potensiometer 10 kΩ yang disambung ke input multimeter/PLC berimpedansi hanya 50 kΩ mengalami deviasi melengkung sebesar ≈ 2,4% FS di tengah langkah (R_bawah_eff = 5 kΩ || 50 kΩ ≈ 4,545 kΩ; V_out/V_ex ≈ 0,476 alih-alih 0,500), sedangkan dengan R_in = 1 MΩ deviasi turun ke ≈ 0,13% (kurang dari 0,2%). Latihan: sebutkan solusi cepat untuk menghilangkan loading error tanpa mengganti potensiometer.</p>
  <h4>Batas Cakupan</h4><p>Pencegahan kesalahan antarmuka dasar.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengira tegangan keluaran 0–10 V dari potensiometer tetap linear bila langsung disambung ke beban arus rendah.</p>
  </details>
  <details>
  <summary><h3>E. Keausan, Dead Band, dan Penggantian ke Teknologi Non-Kontak</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengenali gejala lonjakan sinyal (<em>wiper bounce/dropout</em>) sebagai tanda akhir umur potensiometer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali gejala lonjakan sinyal (<em>wiper bounce/dropout</em>) sebagai tanda akhir umur potensiometer.</p>
  <h4>Poin bahasan</h4><p>Setelah jutaan siklus bolak-balik di satu rentang kecil yang sama, jalur resistif plastik atau kawat aus sehingga tegangan tiba-tiba melompat ke nol atau penuh saat melewati titik tersebut. Gejala ini berbahaya bagi loop kontrol servo tertutup.</p>
  <h4>Definisi &amp; notasi</h4><p>Degradasi permukaan geser menaikkan resistansi kontak dan derau sinyal di area kerja paling sering dilalui (Fraden, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tanda wajib ganti: muncul jarum grafik &#x27;spike&#x27; tajam atau hysteresis membesar di zona kerja normal.</p>
  <h4>Contoh &amp; latihan</h4><p>Mesin injeksi plastik tua sering beralih dari potensiometer linier ke transduser magnetostrictive atau LVDT agar bebas noise sinyal selama bertahun-tahun. Latihan: mengapa area aus potensiometer biasanya hanya terkumpul di satu segmen pendek langkah?</p>
  <h4>Batas Cakupan</h4><p>Diagnostik keausan dan strategi upgrade.</p>
  <h4>Keterkaitan</h4><p>Jembatan ke teknologi non-kontak Bab 3 hingga Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menambah filter damping besar di PLC untuk menyembunyikan lonjakan noise potensiometer yang sudah aus.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: LVDT dan RVDT: Transduser Induktif Presisi Tinggi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas transformator linier (LVDT) dan putar (RVDT) non-kontak yang sangat awet, beresolusi tak terhingga, dan tahan suhu ekstrem.</p>
  <details>
  <summary><h3>A. Konstruksi dan Prinsip Kerja Transformator LVDT</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menjelaskan kopling magnetik diferensial antara satu kumparan primer dan dua kumparan sekunder simetris saat inti bergerak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan kopling magnetik diferensial antara satu kumparan primer dan dua kumparan sekunder simetris saat inti bergerak.</p>
  <h4>Poin bahasan</h4><p>LVDT (<em>Linear Variable Differential Transformer</em>) memiliki satu kumparan primer di tengah, dua kumparan sekunder (S1 dan S2) identik di kiri-kanan, serta inti besi lunak (<em>core</em>) yang bergerak bebas tanpa menyentuh dinding bodi. Saat inti tepat di tengah (<em>null position</em>), tegangan induksi S1 dan S2 sama besar sehingga selisihnya nol.</p>
  <h4>Definisi &amp; notasi</h4><p>Pergeseran inti dari pusat menciptakan tegangan keluaran diferensial V_out = V_S1 − V_S2 yang linear terhadap perpindahan x (Doebelin, 2003).</p>
  <h4>Rumus &amp; prosedur</h4><p>Fasa sinyal AC berubah 180° saat inti melintasi titik nol guna membedakan arah gerak (+) dan (−).</p>
  <h4>Contoh &amp; latihan</h4><p>LVDT langkah ±25 mm menghasilkan 0 V tepat di tengah, +5 V di +25 mm, dan −5 V di −25 mm setelah melewati demodulator peka fasa. Latihan: mengapa LVDT disebut memiliki resolusi teoritis tak terhingga?</p>
  <h4>Batas Cakupan</h4><p>Prinsip fisika transduser LVDT; perancangan sirkuit demodulator elektronik ada di Bidang 04 Kelistrikan.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke RVDT pada subbab berikut.</p>
  <h4>Kesalahan umum</h4><p>Menyambung kumparan primer LVDT murni langsung ke sumber tegangan searah DC alih-alih eksitasi AC.</p>
  </details>
  <details>
  <summary><h3>B. Kebutuhan Eksitasi AC dan Demodulasi Peka Fasa</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memahami peran pembawa sinyal AC (umumnya 1–10 kHz) dan konversi DC-LVDT terintegrasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami peran pembawa sinyal AC (umumnya 1–10 kHz) dan konversi DC-LVDT terintegrasi.</p>
  <h4>Poin bahasan</h4><p>LVDT tradisional memerlukan eksitasi gelombang sinus AC berfrekuensi 1–10 kHz dan rangkaian demodulator peka fasa agar menghasilkan sinyal DC ±10 V atau 4–20 mA yang mudah dibaca PLC. Varian <em>DC-LVDT</em> modern menyatukan elektronik tersebut di dalam bodi silinder.</p>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi eksitasi dipilih jauh lebih tinggi (minimal 10×) daripada frekuensi gerak mekanis maksimum yang diukur (Bentley, 2005).</p>
  <h4>Rumus &amp; prosedur</h4><p>AC-LVDT: tahan suhu sangat ekstrem (−200 hingga +200 °C+); DC-LVDT: mudah dipasang langsung ke 24 VDC PLC.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada uji turbin panas bersuhu 180 °C, dipilih AC-LVDT murni dengan elektronik demodulator dipasang jauh di kabinet ber-AC ruang kontrol. Latihan: mengapa tegangan eksitasi LVDT tidak memakai listrik jala 50 Hz biasa untuk getaran cepat?</p>
  <h4>Batas Cakupan</h4><p>Pilihan AC vs DC-LVDT praktis.</p>
  <h4>Keterkaitan</h4><p>Terhubung dengan antarmuka sinyal Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Memasang DC-LVDT ber-elektronik internal di dalam oven bersuhu 150 °C hingga papan sirkuitnya rusak.</p>
  </details>
  <details>
  <summary><h3>C. Sensitivitas, Rentang Linear, dan Tegangan Sisa Nol (Null Voltage)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghitung pergeseran dari nilai sensitivitas (mV/V/mm) dan memahami tegangan sisa kecil di posisi nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung pergeseran dari nilai sensitivitas (mV/V/mm) dan memahami tegangan sisa kecil di posisi nol.</p>
  <h4>Poin bahasan</h4><p>Spesifikasi LVDT menyatakan sensitivitas dalam mV keluaran per volt eksitasi per mm langkah. Di titik nol mekanis, ketidaksimetrisan kecil lilitan tetap meninggalkan tegangan sisa (<em>null voltage</em>) sangat kecil (umumnya kurang dari 0,5%–1% FS).</p>
  <h4>Definisi &amp; notasi</h4><p>Tegangan keluaran AC efektif V_out = S · V_ex · x dengan S sensitivitas katalog (Fraden, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Contoh: S = 40 mV/(V·mm), V_ex = 5 Vrms, x = 10 mm → V_out = 2,0 Vrms.</p>
  <h4>Contoh &amp; latihan</h4><p>LVDT ber-sensitivitas 20 mV/(V·mm) dengan eksitasi 3 Vrms menghasilkan keluaran 0,6 Vrms pada pergeseran 10 mm dari nol. Latihan: hitung V_out jika inti bergerak 25 mm pada sensitivitas dan eksitasi yang sama.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan dasar keluaran LVDT.</p>
  <h4>Keterkaitan</h4><p>Menunjang kalibrasi lapangan Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan batas panjang stroke linear dan memaksa membaca jauh di luar rentang kalibrasi linear.</p>
  </details>
  <details>
  <summary><h3>D. RVDT untuk Pengukuran Sudut Rotasi Terbatas</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengenali prinsip LVDT versi putar dengan inti berbentuk cam eksentrik untuk sudut ±30° hingga ±60°.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali prinsip LVDT versi putar dengan inti berbentuk cam eksentrik untuk sudut ±30° hingga ±60°.</p>
  <h4>Poin bahasan</h4><p>RVDT (<em>Rotary Variable Differential Transformer</em>) memakai stator ber-kumparan primer/sekunder dan rotor feromagnetik khusus tanpa sikat. Sangat andal untuk membaca bukaan katup kupu-kupu, pedal pesawat, atau sudut ayun kecil di lingkungan bergetar ekstrem.</p>
  <h4>Definisi &amp; notasi</h4><p>Rentang linear terbaik RVDT umumnya berada di sekitar ±40° dari posisi nol (Doebelin, 2003).</p>
  <h4>Rumus &amp; prosedur</h4><p>Sudut kecil (±40°), tanpa aus, tahan ekstrem → RVDT; Rotasi penuh 360°/multi-turn → Encoder/Resolver.</p>
  <h4>Contoh &amp; latihan</h4><p>Aktuator kendali sayap pesawat memakai RVDT ganda (redundan) guna memastikan ketahanan terhadap getaran dan suhu tinggi tanpa sikat aus. Latihan: mengapa RVDT tidak cocok untuk mengukur kecepatan putar poros motor 1.500 rpm?</p>
  <h4>Batas Cakupan</h4><p>Pengenalan varian rotasi RVDT.</p>
  <h4>Keterkaitan</h4><p>Dibandingkan dengan resolver Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Memakai RVDT untuk mengukur putaran poros penuh 360 derajat.</p>
  </details>
  <details>
  <summary><h3>E. Keunggulan Mekanis dan Aturan Pemasangan Inti LVDT</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menerapkan penyelarasan bebas gesek dan pelindung magnetik untuk menghindari noise dan keausan samping.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan penyelarasan bebas gesek dan pelindung magnetik untuk menghindari noise dan keausan samping.</p>
  <h4>Poin bahasan</h4><p>Inti logam LVDT terpasang melalui batang non-magnetik (seperti baja tahan karat austenitik atau kuningan) agar medan magnet tidak terganggu. Benda kerja bergerak wajib sejajar sumbu tabung sehingga inti melayang tanpa menggesek lubang dalam.</p>
  <h4>Definisi &amp; notasi</h4><p>Jauhkan LVDT dari kabel motor daya besar atau gunakan casing selubung mu-metal agar bebas interferensi medan magnet luar (Bentley, 2005).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan pasang: batang ekstensi non-magnetik + dudukan bebas momen samping + opsi spring-return (probe) untuk ukur ketebalan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pengukuran ketebalan lembaran kaca di pabrik, LVDT tipe probe berpegas (<em>gauging LVDT</em>) menyentuh lembut permukaan bergerak dengan keterulangan di bawah 1 µm. Latihan: mengapa memakai batang ekstensi baja karbon biasa justru mengacaukan kurva linearitas LVDT?</p>
  <h4>Batas Cakupan</h4><p>Praktik pemasangan mekanis LVDT.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Memakai batang ulir besi feromagnetik untuk memanjangkan inti LVDT.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Sensor Proximity Displacement: Induktif dan Eddy Current</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas pengukuran jarak pendek presisi tanpa kontak terhadap target logam memakai induksi medan magnet.</p>
  <details>
  <summary><h3>A. Prinsip Arus Eddy pada Sensor Jarak Presisi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menjelaskan bagaimana medan magnet frekuensi tinggi (MHz) membangkitkan arus pusar di permukaan logam target.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana medan magnet frekuensi tinggi (MHz) membangkitkan arus pusar di permukaan logam target.</p>
  <h4>Poin bahasan</h4><p>Berbeda dari proximity switch biner ON/OFF (yang hanya mendeteksi ada/tidak), sensor eddy current analog mengeluarkan tegangan kontinu proporsional terhadap jarak sangat kecil (umumnya 0,5 mm hingga 15 mm) dari permukaan logam penghantar.</p>
  <h4>Definisi &amp; notasi</h4><p>Arus eddy pada logam mengurangi amplitudo dan menggeser fasa osilasi kumparan probe sebanding jarak celah (Fraden, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Resolusi tipikal dapat mencapai sub-mikrometer (0,1–1 µm) dengan bandwidth dinamis tinggi (kHz).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pemantauan getaran poros turbin besar, probe eddy current dipasang tetap berjarak 1 mm dari poros guna membaca oleng radial dalam satuan mikrometer. Latihan: mengapa sensor eddy current tidak bisa membaca jarak ke pelat plastik atau kaca?</p>
  <h4>Batas Cakupan</h4><p>Pengenalan sensor perpindahan eddy current; analisis spektrum getaran mesin ada di rumpun Getaran/Perawatan.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke sensor induktif jarak pendek dan kapasitif Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan jarak target terlalu dekat hingga ujung probe tergesek poros berputar.</p>
  </details>
  <details>
  <summary><h3>B. Pengaruh Material Target dan Tebal Minimum Logam</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memahami perlunya kalibrasi spesifik apabila target diganti dari baja lunak ke aluminium, tembaga, atau baja tahan karat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami perlunya kalibrasi spesifik apabila target diganti dari baja lunak ke aluminium, tembaga, atau baja tahan karat.</p>
  <h4>Poin bahasan</h4><p>Konduktivitas listrik (σ) dan permeabilitas magnetik (µ) tiap logam sangat berbeda. Sensor yang dikalibrasi pada baja 4140 akan menunjukkan kemiringan skala berbeda drastis jika diarahkan ke aluminium atau kuningan.</p>
  <h4>Definisi &amp; notasi</h4><p>Kedalaman penetrasi kulit (<em>skin depth</em>) δ = √(2 / (ω·µ·σ)) menentukan tebal minimum target logam agar tidak tembus (Doebelin, 2003).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan praktis: tebal target logam minimal ≥ 3 × skin depth agar sinyal stabil penuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Target foil aluminium sangat tipis (0,02 mm) dapat membuat bacaan sensor meleset apabila frekuensi osilator rendah membiarkan medan tembus ke belakang foil. Latihan: sebutkan manfaat mengalibrasi sensor langsung pada sampel logam yang sama dengan mesin produksi.</p>
  <h4>Batas Cakupan</h4><p>Efek sifat elektromagnetik target.</p>
  <h4>Keterkaitan</h4><p>Selaras dengan prinsip koreksi material Buku 11.</p>
  <h4>Kesalahan umum</h4><p>Mengganti target baja menjadi aluminium setelah kalibrasi tanpa menyesuaikan kurva skala.</p>
  </details>
  <details>
  <summary><h3>C. Sensor Induktif Analog untuk Jarak Menengah</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menggunakan sensor induktif analog ekonomis (0–10 V / 4–20 mA) untuk deteksi perpindahan 2–40 mm di mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan sensor induktif analog ekonomis (0–10 V / 4–20 mA) untuk deteksi perpindahan 2–40 mm di mesin.</p>
  <h4>Poin bahasan</h4><p>Sensor proximity induktif analog berbentuk silinder ulir M12–M30 yang kokoh dan tahan debu oli bengkel. Walaupun ketelitiannya di bawah eddy current atau LVDT, harganya murah dan sangat praktis memantau celah atau posisi cam.</p>
  <h4>Definisi &amp; notasi</h4><p>Sensor induktif analog memiliki kurva karakteristik yang sedikit non-linear sehingga sering dioptimalkan di rentang tengahnya (Bentley, 2005).</p>
  <h4>Rumus &amp; prosedur</h4><p>Linearitas tipikal ±1%–3% FS; ideal untuk deteksi ketebalan pelat, posisi tensioner, atau gerak tuas pendek.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada mesin pembuat kardus, sensor induktif analog M18 membaca pergeseran rol penegang kertas berjarak 2–8 mm untuk mengatur rem gulungan. Latihan: bandingkan keunggulan harga dan ketahanan sensor induktif analog dibanding eddy current presisi.</p>
  <h4>Batas Cakupan</h4><p>Penerapan sensor induktif kontinu praktis.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pembahasan sensor biner Buku 11.</p>
  <h4>Kesalahan umum</h4><p>Mengharapkan akurasi sub-mikrometer dari sensor induktif analog M18 standar.</p>
  </details>
  <details>
  <summary><h3>D. Linearisasi dan Pemasangan Flush vs Non-Flush</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghindari gangguan dudukan logam sekitar dan memanfaatkan ruang linear efektif kurva sensor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari gangguan dudukan logam sekitar dan memanfaatkan ruang linear efektif kurva sensor.</p>
  <h4>Poin bahasan</h4><p>Sama seperti versi sakelar, sensor jarak induktif non-flush harus bebas logam di sekeliling mukanya agar pembacaan jarak tidak tergeser oleh dudukan braket. Gunakan permukaan target datar lebih lebar daripada diameter probe (minimal 2–3×).</p>
  <h4>Definisi &amp; notasi</h4><p>Efek tepi (<em>edge effect</em>) memicu kesalahan baca bila ukuran target terlalu kecil dibanding diameter koil probe (Fraden, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukuran target minimum ≥ 2,5 × diameter kepala probe induktif/eddy current.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika target berupa batang kecil selebar 6 mm dibaca probe berdiameter 12 mm, sebagian medan lolos di sisi batang sehingga bacaan jarak tampak lebih jauh. Latihan: sebutkan dampak memasang dua sensor eddy current berdekatan tanpa jarak pemisah atau sinkronisasi frekuensi.</p>
  <h4>Batas Cakupan</h4><p>Praktik pemasangan mekanis presisi.</p>
  <h4>Keterkaitan</h4><p>Menunjang troubleshooting Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan dua probe frekuensi sama saling berhadapan rapat sehingga terjadi <em>crosstalk</em> interferensi.</p>
  </details>
  <details>
  <summary><h3>E. Aplikasi Pemantauan Run-Out Poros dan Ekspansi Termal</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memanfaatkan kemampuan non-kontak eddy current untuk mengukur perubahan dimensi celah pada mesin berputar cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memanfaatkan kemampuan non-kontak eddy current untuk mengukur perubahan dimensi celah pada mesin berputar cepat.</p>
  <h4>Poin bahasan</h4><p>Karena responsnya mencapai puluhan kHz tanpa gesekan, probe eddy current ideal memantau gerak aksial rotor turbin, defleksi bantalan luncur, dan ketebalan film oli secara waktu-nyata.</p>
  <h4>Definisi &amp; notasi</h4><p>Kemampuan bekerja terendam kabut oli dan tahan suhu sedang menjadikan eddy current standar industri rotasi berat (Doebelin, 2003).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aplikasi khas: <em>shaft vibration</em>, <em>axial thrust position</em>, <em>tachometer keyphasor</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Probe aksial berjarak nominal 1,5 mm pada turbin uap memicu alarm jika poros bergeser lebih dari ±0,4 mm akibat keausan thrust bearing. Latihan: sebutkan alasan minyak oli tipis di celah probe tidak mengganggu bacaan eddy current.</p>
  <h4>Batas Cakupan</h4><p>Pengenalan aplikasi industri berkecepatan tinggi.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ke bahasan sensor Hall Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan run-out mekanis atau sisa magnetisme poros (<em>electrical runout</em>) yang menimbulkan bacaan getaran palsu.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Sensor Perpindahan Kapasitif Presisi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas teknologi pengukuran jarak non-kontak sub-mikrometer pada target logam maupun isolator di lingkungan bersih.</p>
  <details>
  <summary><h3>A. Prinsip Kapasitansi Pelat Sejajar untuk Jarak Mikro</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghubungkan perubahan celah jarak d antara ujung elektrode probe dan permukaan benda terhadap perubahan kapasitansi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan perubahan celah jarak d antara ujung elektrode probe dan permukaan benda terhadap perubahan kapasitansi.</p>
  <h4>Poin bahasan</h4><p>Sensor perpindahan kapasitif membentuk sebuah kapasitor dengan ujung probe dan target. Kapasitansi C = ε₀·εᵣ·A / d berbanding terbalik terhadap jarak d; pengondisi sinyal modern mengubah 1/C menjadi tegangan linear terhadap jarak.</p>
  <h4>Definisi &amp; notasi</h4><p>Resolusi sensor kapasitif laboratorium mampu mencapai nanometer hingga sub-nanometer pada rentang ukur mikrometer sampai beberapa milimeter (Fraden, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>C = (ε₀ · εᵣ · A) / d → d ∝ 1 / C.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan menjaga luas elektrode A dan konstanta dielektrik udara εᵣ tetap, pergeseran jarak dari 100 µm ke 105 µm terdeteksi instan sebagai penurunan kapasitansi 4,8%. Latihan: mengapa lingkungan lembap atau uap minyak mengganggu pembacaan sensor kapasitif udara?</p>
  <h4>Batas Cakupan</h4><p>Prinsip dasar; rangkaian jembatan pengukur kapasitansi dibahas di Bidang 04 Kelistrikan.</p>
  <h4>Keterkaitan</h4><p>Kontras terhadap eddy current Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Memakai sensor kapasitif udara terbuka di bengkel bubut penuh kabut oli pendingin.</p>
  </details>
  <details>
  <summary><h3>B. Keunggulan Deteksi Target Non-Logam dan Wafer</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memanfaatkan sifat kapasitif untuk membaca jarak atau ketebalan kaca, keramik, plastik, dan semikonduktor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memanfaatkan sifat kapasitif untuk membaca jarak atau ketebalan kaca, keramik, plastik, dan semikonduktor.</p>
  <h4>Poin bahasan</h4><p>Tidak seperti eddy current yang hanya merespons logam, sensor kapasitif mampu mendeteksi material isolator berdasarkan perubahan konstanta dielektriknya (εᵣ). Untuk target logam (grounded), pembacaan bahkan kebal terhadap jenis logam target.</p>
  <h4>Definisi &amp; notasi</h4><p>Independensi terhadap konduktivitas logam menjadikan kapasitif unggul mengukur target paduan eksotis atau wafer silikon (Bentley, 2005).</p>
  <h4>Rumus &amp; prosedur</h4><p>Logam: tidak peka jenis logam (asal target ter-ground); Non-logam: sensitif terhadap εᵣ dan ketebalan target.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada manufaktur optik dan semikonduktor, sensor kapasitif memantau kerataan lensa kaca dan tinggi panggung piezo tanpa menyentuh permukaan. Latihan: sebutkan syarat listrik penting pada target logam agar bacaan kapasitif stabil.</p>
  <h4>Batas Cakupan</h4><p>Perbedaan aplikasi utama terhadap eddy current.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke pengaruh lingkungan pada subbab berikut.</p>
  <h4>Kesalahan umum</h4><p>Memakai sensor kapasitif pada target logam mengambang (tidak ter-ground) tanpa desain probe khusus.</p>
  </details>
  <details>
  <summary><h3>C. Kepekaan Terhadap Kelembapan, Debu, dan Temperatur</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengenali batasan lingkungan bersih akibat perubahan konstanta dielektrik medium di celah ukur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali batasan lingkungan bersih akibat perubahan konstanta dielektrik medium di celah ukur.</p>
  <h4>Poin bahasan</h4><p>Konstanta dielektrik udara berubah tipis saat kelembapan naik, sementara tetesan air atau oli di celah langsung melipatgandakan kapasitansi secara ekstrem (εᵣ air ≈ 80 vs udara ≈ 1). Oleh sebab itu, kapasitif paling ideal di ruang bersih kering.</p>
  <h4>Definisi &amp; notasi</h4><p>Stabilitas lingkungan udara kering dan bersih adalah prasyarat utama tercapainya resolusi nanometer kapasitif (Doebelin, 2003).</p>
  <h4>Rumus &amp; prosedur</h4><p>Lingkungan ideal: ruang bersih, lab metrologi, mesin kering; Hindari: cipratan air, oli, debu berat.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada ruang uji bersih ber-AC dengan kelembapan konstan 45% RH, sensor kapasitif menjaga stabilitas puluhan nanometer sepanjang hari. Latihan: jika harus mengukur jarak poros di ruang penuh kabut oli, pilih kapasitif atau eddy current?</p>
  <h4>Batas Cakupan</h4><p>Batasan operasional lingkungan.</p>
  <h4>Keterkaitan</h4><p>Membantu seleksi tabel Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan sensor kapasitif selalu lebih baik daripada eddy current tanpa mengecek kebersihan lingkungan.</p>
  </details>
  <details>
  <summary><h3>D. Peran Guard Ring dalam Mengurangi Medan Tepi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memahami cara cincin pelindung listrik (<em>guard ring</em>) meluruskan garis medan agar keluaran tetap linear.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami cara cincin pelindung listrik (<em>guard ring</em>) meluruskan garis medan agar keluaran tetap linear.</p>
  <h4>Poin bahasan</h4><p>Pada tepi elektrode datar, garis medan listrik melengkung keluar (<em>fringing field</em>) dan menyebabkan ketidaklinearan. Penambahan <em>guard ring</em> berpotensial sama di sekeliling elektrode inti memaksa medan listrik di tengah tetap sejajar dan lurus.</p>
  <h4>Definisi &amp; notasi</h4><p>Desain elektrode berpelindung menjamin ketergantungan C murni terhadap jarak vertikal d (Fraden, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hasil: rentang linear lebih lebar dan kebal terhadap keberadaan objek liar di samping probe.</p>
  <h4>Contoh &amp; latihan</h4><p>Probe kapasitif presisi tiga-terminal selalu menyertakan selubung pelindung aktif hingga ke kabel koaksial agar kapasitansi kabel panjang tidak menenggelamkan sinyal mikro. Latihan: mengapa kabel sensor kapasitif presisi tidak boleh dipotong atau disambung sembarangan?</p>
  <h4>Batas Cakupan</h4><p>Konsep desain dasar probe kapasitif.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pembahasan instalasi Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menyambung kabel sensor kapasitif presisi memakai terminal blok sekrup biasa.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan Cepat: Kapasitif vs Eddy Current vs LVDT</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyusun panduan memilih sensor jarak sangat pendek berdasarkan lingkungan, jenis target, dan jangkauan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun panduan memilih sensor jarak sangat pendek berdasarkan lingkungan, jenis target, dan jangkauan.</p>
  <h4>Poin bahasan</h4><p>Pilih kapasitif untuk resolusi tertinggi pada ruang bersih (logam maupun non-logam). Pilih eddy current untuk target logam di lingkungan berminyak/cepat. Pilih LVDT untuk langkah sedang (mm–cm) yang menuntut kontak bebas aus dan tahan suhu sangat tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>Seleksi sensor jarak presisi memadukan kecocokan target, media celah, dan rentang ukur yang diminta (Bentley, 2005).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ruang bersih/nm → Kapasitif; Logam/oli/kHz → Eddy Current; Langkah 1–200 mm/tangguh → LVDT.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada mesin uji material logam yang sedikit berminyak dengan langkah 10 mm, LVDT menjadi pemenang praktis; pada kontrol jarak lensa 50 µm ruang bersih, kapasitif unggul mutlak. Latihan: sebutkan dua keunggulan LVDT dibanding kapasitif di lingkungan pabrik berat.</p>
  <h4>Batas Cakupan</h4><p>Ringkasan tiga teknologi presisi tinggi.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke sensor magnetostrictive langkah panjang Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Memakai sensor kapasitif nanometer di atas rel besi berdebu untuk mengukur jarak 20 mm.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Sensor Posisi Magnetostrictive (Langkah Panjang Non-Kontak)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas transduser linier langkah panjang bebas aus yang sangat populer pada silinder hidrolik berat dan mesin injeksi.</p>
  <details>
  <summary><h3>A. Prinsip Gelombang Torsi Wiedemann pada Pandu Gelombang</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menjelaskan interaksi pulsa listrik dengan magnet posisi luar yang menghasilkan pulsa mekanis balik ke sensor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan interaksi pulsa listrik dengan magnet posisi luar yang menghasilkan pulsa mekanis balik ke sensor.</p>
  <h4>Poin bahasan</h4><p>Di dalam batang baja tahan karat terdapat kawat <em>waveguide</em>. Pulsa arus pendek dikirim sepanjang kawat membentuk medan magnet melingkar; saat bertemu medan magnet permanen cincin luar (<em>position magnet</em>), timbul puntiran mekanis sesaat (efek Wiedemann) yang merambat kembali dengan kecepatan ultrasonik (~2.800 m/s).</p>
  <h4>Definisi &amp; notasi</h4><p>Jarak posisi x = v_s · Δt (karena pulsa eksitasi listrik merambat jauh lebih cepat dibanding gelombang torsi balik) diukur langsung dari waktu tempuh pulsa torsi menuju kepala sensor (Fraden, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Output absolut sejati: tidak butuh homing saat listrik mati, tanpa gesekan kontak, tahan lama.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan kecepatan gelombang pandu 2.850 m/s, waktu tunda 50 µs setara jarak posisi 0,1425 m (142,5 mm) yang diukur dengan resolusi hingga 1–5 µm. Latihan: mengapa sensor magnetostrictive tetap tahan lama di dalam silinder hidrolik 250 bar?</p>
  <h4>Batas Cakupan</h4><p>Prinsip fisika transduser magnetostrictive.</p>
  <h4>Keterkaitan</h4><p>Penerus non-kontak dari potensiometer langkah panjang Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Memasang kawat/magnet tambahan kuat di sebelah batang sensor yang memicu pulsa posisi palsu.</p>
  </details>
  <details>
  <summary><h3>B. Varian Rod-Style (Dalam Silinder) vs Profile-Style (Eksternal)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memilih antara pemasangan terbenam di dalam batang piston berlubang atau dipasang paralel di luar silinder.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih antara pemasangan terbenam di dalam batang piston berlubang atau dipasang paralel di luar silinder.</p>
  <h4>Poin bahasan</h4><p>Tipe <em>rod-style</em> disisipkan langsung ke lubang tengah batang silinder hidrolik sehingga terlindungi penuh dari benturan luar, debu, dan air. Tipe <em>profile-style</em> berbentuk rel datar aluminium yang mudah dipasang di samping silinder tua atau meja mesin injeksi.</p>
  <h4>Definisi &amp; notasi</h4><p>Konstruksi rod-style mampu menahan tekanan fluida hidrolik hingga 350 bar kontinu tanpa merusak elektronik (Bentley, 2005).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rod-style: terlindung di dalam silinder baru; Profile-style: mudah untuk retrofit luar mesin.</p>
  <h4>Contoh &amp; latihan</h4><p>Hampir seluruh mesin cetak injeksi plastik modern memakai magnetostrictive profile-style untuk mengukur posisi bukaan cetakan secara akurat puluhan juta siklus. Latihan: sebutkan satu keunggulan mekanis tipe profile-style ketika perawatan penggantian dilakukan.</p>
  <h4>Batas Cakupan</h4><p>Pemilihan paket mekanis industri.</p>
  <h4>Keterkaitan</h4><p>Terkait dengan silinder hidrolik kelompok Daya Fluida.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan panjang zona mati (<em>dead zone</em>) di kedua ujung batang sensor saat memesan panjang langkah.</p>
  </details>
  <details>
  <summary><h3>C. Kemampuan Deteksi Multi-Magnet Sekaligus</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memanfaatkan satu batang sensor panjang untuk membaca posisi dua atau lebih kereta (<em>carriage</em>) secara bersamaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memanfaatkan satu batang sensor panjang untuk membaca posisi dua atau lebih kereta (<em>carriage</em>) secara bersamaan.</p>
  <h4>Poin bahasan</h4><p>Karena pulsa arus melintasi seluruh panjang kawat sekali saja, setiap cincin magnet yang terpasang sepanjang batang akan memantulkan pulsa waktunya masing-masing. Satu sensor dapat melacak posisi 2 hingga 20+ titik berbeda sekaligus.</p>
  <h4>Definisi &amp; notasi</h4><p>Deteksi multi-magnet menghemat biaya perangkat keras dan kabel pada mesin dengan beberapa aktuator segaris (Doebelin, 2003).</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat jarak minimum antar magnet agar pulsa pantul tidak saling tumpang tindih (umum ~50–75 mm).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada tangki bahan bakar, satu probe magnetostrictive vertikal dengan dua pelampung magnetik membaca sekaligus tinggi permukaan bensin di atas dan tinggi lapisan air endapan di dasar tangki. Latihan: sebutkan manfaat fitur ini pada pemantauan dua piston berhadapan.</p>
  <h4>Batas Cakupan</h4><p>Fitur khusus efisiensi sistem.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke perbandingan laser/optik di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan dua cincin magnet terlalu rapat sehingga elektronik hanya menangkap satu pulsa gabungan.</p>
  </details>
  <details>
  <summary><h3>D. Zona Mati (Dead Zone) dan Kompensasi Temperatur</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghitung panjang fisik total batang terhadap panjang langkah ukur aktif serta stabilitas kecepatan suara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung panjang fisik total batang terhadap panjang langkah ukur aktif serta stabilitas kecepatan suara.</p>
  <h4>Poin bahasan</h4><p>Pada ujung kepala elektronik (<em>null zone</em>) dan ujung ujung batang (<em>dead zone</em>), gelombang pantul tidak dapat dibaca akurat. Pastikan total panjang batang memadai dan cek kompensasi perubahan kecil kecepatan suara akibat temperatur.</p>
  <h4>Definisi &amp; notasi</h4><p>Kecepatan rambat gelombang torsi di paduan nikel-besi dirancang memiliki koefisien suhu sangat rendah (Fraden, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>L_total = Null_Zone + Stroke_Aktif + Dead_Zone_Ujung.</p>
  <h4>Contoh &amp; latihan</h4><p>Sensor berlangkah aktif 500 mm dengan null zone 50 mm dan dead zone ujung 60 mm memiliki panjang batang total 610 mm. Latihan: tentukan panjang ruang pemasangan minimum untuk langkah aktif 800 mm dengan dead zone sama.</p>
  <h4>Batas Cakupan</h4><p>Pertimbangan desain dimensi mekanis.</p>
  <h4>Keterkaitan</h4><p>Mencegah kesalahan order katalog.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan dimensi panjang langkah aktif sebagai panjang keseluruhan rumah sensor saat menggambar braket.</p>
  </details>
  <details>
  <summary><h3>E. Keunggulan Dibanding Potensiometer dan LVDT pada Langkah Besar</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membandingkan biaya, ukuran, keawetan, dan akurasi pada rentang 200 mm hingga 3.000 mm.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan biaya, ukuran, keawetan, dan akurasi pada rentang 200 mm hingga 3.000 mm.</p>
  <h4>Poin bahasan</h4><p>Di bawah 50 mm, LVDT sering lebih ringkas dan murah. Di atas 300 mm, LVDT menjadi terlalu panjang dan mahal, sementara potensiometer cepat aus. Di rentang 200 mm hingga 3 m, magnetostrictive adalah standar emas industri berat.</p>
  <h4>Definisi &amp; notasi</h4><p>Sinyal absolut, bebas aus, dan linearitas tinggi (~±0,01%–0,05% FS) menjadikan magnetostrictive sangat unggul di langkah menengah-panjang (Bentley, 2005).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1–50 mm → LVDT; Langkah 200–3.000 mm berat → Magnetostrictive; Murah/ringan → String Pot.</p>
  <h4>Contoh &amp; latihan</h4><p>Pabrik baja mengganti potensiometer geser 1.200 mm di silinder rol penggulung dengan magnetostrictive yang langsung bertahan lebih dari 7 tahun tanpa drift. Latihan: sebutkan dua keuntungan magnetostrictive dibanding string pot di area berlumpur.</p>
  <h4>Batas Cakupan</h4><p>Panduan seleksi rentang langkah.</p>
  <h4>Keterkaitan</h4><p>Melengkapi matriks seleksi Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Memilih sensor LVDT langkah 1.500 mm yang sangat mahal dan rapuh daripada magnetostrictive.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Sensor Efek Hall untuk Posisi dan Kecepatan</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas prinsip semikonduktor efek Hall dalam mendeteksi medan magnet untuk posisi sudut, batas langkah, dan kecepatan putar.</p>
  <details>
  <summary><h3>A. Prinsip Fisika Efek Hall pada Semikonduktor</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menjelaskan timbulnya tegangan melintang V_H ketika arus listrik mengalir melewati medan magnet tegak lurus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan timbulnya tegangan melintang V_H ketika arus listrik mengalir melewati medan magnet tegak lurus.</p>
  <h4>Poin bahasan</h4><p>Ketika arus I mengalir melintasi kepingan semikonduktor tipis dan medan magnet B menembusnya tegak lurus, gaya Lorentz membelokkan pembawa muatan ke salah satu sisi. Hal ini memunculkan tegangan Hall (V_H) yang sebanding dengan kuat medan magnet B.</p>
  <h4>Definisi &amp; notasi</h4><p>Tegangan Hall V_H = (I · B) / (n · q · t) = K_H · I · B / t (Fraden, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>V_H berubah polaritas bila kutub magnet (Utara/Selatan) dibalik; sensitivitas tinggi pada bahan semikonduktor.</p>
  <h4>Contoh &amp; latihan</h4><p>Karena tidak ada bagian bergerak maupun kontak geser, sensor Hall tahan miliaran siklus, kedap debu oli, dan sangat murah diproduksi dalam bentuk IC kecil. Latihan: mengapa sensor Hall sangat cocok untuk sensor posisi pedal gas dan gigi otomotif?</p>
  <h4>Batas Cakupan</h4><p>Prinsip dasar semikonduktor magnet; desain internal IC dibahas di Bidang 04 Kelistrikan.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke tipe digital vs ratiometric analog di subbab berikut.</p>
  <h4>Kesalahan umum</h4><p>Mengira sensor Hall dapat bekerja tanpa adanya perubahan medan magnet dari magnet permanen atau roda gigi feromagnetik.</p>
  </details>
  <details>
  <summary><h3>B. Hall Digital (Switch/Latch) vs Hall Analog (Linear)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membedakan keluaran biner ON/OFF untuk penghitungan putaran dari keluaran tegangan linear untuk pengukuran jarak/sudut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan keluaran biner ON/OFF untuk penghitungan putaran dari keluaran tegangan linear untuk pengukuran jarak/sudut.</p>
  <h4>Poin bahasan</h4><p>Tipe digital (<em>unipolar switch</em> atau <em>bipolar latch</em>) berubah status tajam saat kerapatan fluks B melewati ambang B_OP dan reset di B_RP (histeresis). Tipe linear (<em>ratiometric</em>) mengeluarkan tegangan kontinu sebanding kekuatan medan untuk membaca sudut kecil atau celah.</p>
  <h4>Definisi &amp; notasi</h4><p>Histeresis magnetik internal mencegah keluaran digital bergetar (<em>chatter</em>) saat magnet berhenti tepat di ambang deteksi (Doebelin, 2003).</p>
  <h4>Rumus &amp; prosedur</h4><p>Unipolar: aktif oleh satu kutub saja; Latch: nyala oleh Utara, mati baru saat bertemu Selatan (ideal untuk motor BLDC).</p>
  <h4>Contoh &amp; latihan</h4><p>Motor tanpa sikat (BLDC) memakai tiga sensor Hall latch berjarak 120° listrik untuk melacak posisi kutub rotor secara murah dan andal. Latihan: sebutkan perbedaan unipolar switch dan bipolar latch saat magnet dijauhkan dari sensor.</p>
  <h4>Batas Cakupan</h4><p>Pemilihan mode keluaran IC Hall.</p>
  <h4>Keterkaitan</h4><p>Terkait dengan deteksi magnet silinder Buku 10–11.</p>
  <h4>Kesalahan umum</h4><p>Memakai Hall bipolar latch pada aplikasi pintu yang hanya memakai satu magnet tunggal tanpa kutub lawan.</p>
  </details>
  <details>
  <summary><h3>C. Deteksi Kecepatan Putar (RPM) dengan Roda Gigi (Back-Bias)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menggunakan sensor Hall bermagnet belakang untuk membaca lewatnya gigi baja tanpa perlu menempelkan magnet di poros.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan sensor Hall bermagnet belakang untuk membaca lewatnya gigi baja tanpa perlu menempelkan magnet di poros.</p>
  <h4>Poin bahasan</h4><p>Sensor Hall <em>gear-tooth</em> menyematkan magnet permanen kecil di belakang chip Hall. Ketika gigi roda baja lewat di depan probe, garis medan magnet tertarik lebih rapat; saat celah lewat, medan melemah — menghasilkan deretan pulsa kecepatan putar.</p>
  <h4>Definisi &amp; notasi</h4><p>Berbeda dari pickup induktif pasif, sensor Hall aktif mampu mendeteksi kecepatan sangat rendah hingga mendekati nol RPM (Bentley, 2005).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kecepatan (RPM) = (f_pulsa × 60) / N_gigi.</p>
  <h4>Contoh &amp; latihan</h4><p>Roda gigi 60 gigi yang menghasilkan frekuensi pulsa 1.500 Hz berputar pada kecepatan (1.500 × 60) / 60 = 1.500 RPM. Latihan: hitung RPM apabila roda memiliki 36 gigi dan frekuensi terbaca 720 Hz.</p>
  <h4>Batas Cakupan</h4><p>Aplikasi sensor kecepatan putar non-kontak.</p>
  <h4>Keterkaitan</h4><p>Dibandingkan dengan tachometer dan encoder Bab 8–10.</p>
  <h4>Kesalahan umum</h4><p>Menganggap sensor magnetik pasif (<em>variable reluctance</em>) tetap menghasilkan sinyal kuat pada putaran 1 RPM.</p>
  </details>
  <details>
  <summary><h3>D. Sensor Posisi Sudut Hall Berbasis Arah Medan (360°)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengenal sensor sudut Hall modern yang membaca arah sudut vektor medan magnet di ujung poros tanpa aus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenal sensor sudut Hall modern yang membaca arah sudut vektor medan magnet di ujung poros tanpa aus.</p>
  <h4>Poin bahasan</h4><p>Alat ukur sudut Hall modern menggunakan sepasang sensor ortogonal untuk membaca komponen X dan Y dari medan magnet pipih di ujung poros (<em>end-of-shaft</em>). Perhitungan <code>atan2(B_y, B_x)</code> menghasilkan sudut 0–360° mutlak yang kebal terhadap penurunan kekuatan magnet akibat usia.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio komponen arah vektor sudut meniadakan ketergantungan pada amplitudo absolut fluks magnet B (Fraden, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Sudut θ = atan2(B_y, B_x); resolusi komersial umum 10–14 bit (1.024–16.384 langkah/putaran).</p>
  <h4>Contoh &amp; latihan</h4><p>Sensor sudut Hall 14-bit berbiaya murah banyak menggantikan potensiometer putar di engsel robot edukasi dan kontrol kemudi elektrik kendaraan. Latihan: sebutkan dua keuntungan metode <em>angle-sensing</em> dibanding hanya membaca kekuatan fluks satu sumbu.</p>
  <h4>Batas Cakupan</h4><p>Pengenalan magnetic rotary position sensor.</p>
  <h4>Keterkaitan</h4><p>Jembatan praktis menuju encoder Bab 8–9.</p>
  <h4>Kesalahan umum</h4><p>Memasang magnet aksial di tengah poros miring/eksentrik yang menimbulkan error sudut siklik besar.</p>
  </details>
  <details>
  <summary><h3>E. Pengaruh Celah Udara (Air Gap) dan Interferensi Magnet Luar</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menjaga jarak celah konsisten agar amplitudo sinyal tidak turun serta menjauhkan sensor dari solenoid besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjaga jarak celah konsisten agar amplitudo sinyal tidak turun serta menjauhkan sensor dari solenoid besar.</p>
  <h4>Poin bahasan</h4><p>Kekuatan medan magnet turun sangat tajam seiring jarak (kira-kira berbanding terbalik pangkat tiga untuk dipol). Selain itu, kabel motor berarus besar atau pelat besi yang tidak disengaja di dekat sensor dapat menggeser titik aktivasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Penggunaan bahan braket non-feromagnetik (aluminium/kuningan) mencegah penyedotan fluks magnet di sekitar sensor Hall (Doebelin, 2003).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek instalasi: jaga air gap konsisten (±toleransi mekanis), gunakan braket aluminium, beri jarak dari rem/solenoid DC.</p>
  <h4>Contoh &amp; latihan</h4><p>Penggantian baut dudukan aluminium menjadi baut besi baja karbon di samping sensor Hall membuat sensor gagal mendeteksi magnet target. Latihan: sebutkan gejala sinyal sensor gear-tooth jika poros mengalami getaran aksial yang mengubah celah udara.</p>
  <h4>Batas Cakupan</h4><p>Praktik pemasangan mekanis sensor Hall.</p>
  <h4>Keterkaitan</h4><p>Menunjang troubleshooting Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengencangkan braket sensor terlalu dekat sehingga kepala sensor tergerus gigi roda yang sedikit oleng.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Pengukuran Posisi Rotary: Encoder Inkremental (A/B/Z)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas arsitektur piringan optik/magnetik, sinyal kuadratur A/B penentu arah, perhitungan resolusi PPR/CPR, dan pulsa indeks Z.</p>
  <details>
  <summary><h3>A. Konstruksi Piringan Optik vs Magnetik pada Encoder Inkremental</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membandingkan ketelitian tinggi piringan kaca/logam optik terhadap ketangguhan lingkungan encoder magnetik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan ketelitian tinggi piringan kaca/logam optik terhadap ketangguhan lingkungan encoder magnetik.</p>
  <h4>Poin bahasan</h4><p>Encoder optik memancarkan cahaya LED menembus piringan bergaris celah menuju fotodetektor; sangat akurat namun peka debu, oli, dan benturan. Encoder magnetik membaca kutub magnet berputar memakai sensor Hall/MR sehingga kebal kelembapan, debu, dan getaran berat.</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip pencacahan celah menghasilkan sinyal gelombang persegi digital proporsional terhadap perubahan sudut putar (Fraden, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ruang bersih/presisi tinggi → Optik; Pabrik berdebu/minyak/getar → Magnetik.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada motor servo di mesin potong kayu berdebu tebal, encoder magnetik tersegel IP67 jauh lebih jarang mengalami gangguan dibandingkan optik terbuka. Latihan: sebutkan satu keunggulan utama encoder optik kaca untuk instrumen presisi laboratorium.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan fisik dua teknologi utama; pemakaian pada navigasi robot dibahas di Buku 32.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke sinyal kuadratur pada subbab berikut.</p>
  <h4>Kesalahan umum</h4><p>Membongkar rumah encoder optik di bengkel kotor untuk meniup debu dengan angin kompresor berminyak.</p>
  </details>
  <details>
  <summary><h3>B. Sinyal Kuadratur A dan B untuk Penentuan Arah Putar</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memahami beda fasa 90° listrik antara kanal A dan kanal B untuk membedakan putaran searah dan berlawanan jarum jam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami beda fasa 90° listrik antara kanal A dan kanal B untuk membedakan putaran searah dan berlawanan jarum jam.</p>
  <h4>Poin bahasan</h4><p>Jika hanya memakai satu kanal (A), kontroler tahu kecepatan putar tetapi tidak tahu apakah poros maju atau mundur. Dengan menambahkan kanal B yang digeser fasa 90° (kuadratur), urutan tepi naik: A mendahului B menandakan maju (CW), sedangkan B mendahului A menandakan mundur (CCW).</p>
  <h4>Definisi &amp; notasi</h4><p>Deteksi kuadratur memanfaatkan mesin keadaan (<em>state machine</em>) pada kedua kanal A dan B yang saling berbeda fasa seperempat siklus (Bentley, 2005).</p>
  <h4>Rumus &amp; prosedur</h4><p>CW: A naik saat B = 0; CCW: B naik saat A = 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat lengan mesin berhenti dan bergetar kecil bolak-balik di satu celah, sinyal kuadratur menambah dan mengurangi hitungan secara benar tanpa menumpuk error arah palsu. Latihan: mengapa satu kanal tunggal tidak bisa membedakan getaran diam dari gerak maju lambat?</p>
  <h4>Batas Cakupan</h4><p>Prinsip logika pembacaan arah.</p>
  <h4>Keterkaitan</h4><p>Dasar decoding 1x/2x/4x di subbab berikut.</p>
  <h4>Kesalahan umum</h4><p>Menukar kabel kanal A dan B tanpa membalik tanda arah di PLC sehingga servo langsung lari tak terkendali.</p>
  </details>
  <details>
  <summary><h3>C. Resolusi PPR, Decoding 4x (CPR), dan Perhitungan Sudut/Jarak</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghitung resolusi sudut dan jarak gerak linier per pulsa memakai pengali decoding kuadratur 1×, 2×, dan 4×.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung resolusi sudut dan jarak gerak linier per pulsa memakai pengali decoding kuadratur 1×, 2×, dan 4×.</p>
  <h4>Poin bahasan</h4><p>PPR (<em>Pulses Per Revolution</em>) menyatakan jumlah siklus penuh kanal A per putaran. Karena setiap siklus memiliki empat transisi unik (A naik, B naik, A turun, B turun), decoding 4× menghasilkan resolusi empat kali lipat (CPR = 4 × PPR).</p>
  <h4>Definisi &amp; notasi</h4><p>Resolusi sudut per hitungan Δθ = 360° / (4 · PPR) pada mode decoding 4× (Alciatore &amp; Histand, 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika dipasang pada leadscrew pitch p (mm/putaran): Δx = p / (4 · PPR).</p>
  <h4>Contoh &amp; latihan</h4><p>Encoder 1.000 PPR dengan decoding 4× menghasilkan 4.000 hitungan/putaran (0,09°/count). Jika memutar leadscrew pitch 5 mm, resolusi liniernya 5 / 4.000 = 0,00125 mm (1,25 µm). Latihan: hitung resolusi linier (mm/count) untuk encoder 500 PPR (4×) pada leadscrew pitch 10 mm.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan resolusi sistem gerak dasar.</p>
  <h4>Keterkaitan</h4><p>Penting untuk batas frekuensi PLC Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan istilah PPR dan CPR di katalog vendor yang berbeda konvensi.</p>
  </details>
  <details>
  <summary><h3>D. Peran Kanal Indeks Z (Marker Pulse) dan Prosedur Homing</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menggunakan satu pulsa tunggal per putaran (Z) sebagai penanda referensi presisi saat inisialisasi posisi nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan satu pulsa tunggal per putaran (Z) sebagai penanda referensi presisi saat inisialisasi posisi nol.</p>
  <h4>Poin bahasan</h4><p>Sakelar batas (<em>limit switch</em>) mekanis biasanya hanya memiliki keterulangan sekitar ±0,1 mm. Untuk mendapatkan titik nol sangat akurat, mesin bergerak mencari limit switch terlebih dulu, lalu merayap pelan sampai menangkap pulsa Z tunggal encoder.</p>
  <h4>Definisi &amp; notasi</h4><p>Kombinasi limit switch + Z-index menghasilkan referensi homing berulang hingga tingkat mikrometer (Doebelin, 2003).</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan homing presisi: Cari Limit Switch → Pelankan → Tangkap tepi Z pertama → Set posisi = 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sumbu mesin frais CNC, penguncian titik nol memakai pulsa indeks Z memastikan lokasi alat setelah listrik padam tetap konsisten di dalam ±0,005 mm. Latihan: sebutkan dampak jika poros encoder berputar dua kali tanpa reset posisi saat memakai homing Z.</p>
  <h4>Batas Cakupan</h4><p>Prosedur penentuan referensi awal.</p>
  <h4>Keterkaitan</h4><p>Membedakan kelemahan inkremental terhadap absolut Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan limit switch murah saja untuk titik nol mesin yang menuntut ketelitian 0,01 mm.</p>
  </details>
  <details>
  <summary><h3>E. Menghitung Frekuensi Pulsa Maksimum dan Batas Input PLC</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memastikan laju pulsa puncak pada RPM maksimum tidak melampaui kemampuan tangkap kartu High-Speed Counter.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan laju pulsa puncak pada RPM maksimum tidak melampaui kemampuan tangkap kartu High-Speed Counter.</p>
  <h4>Poin bahasan</h4><p>Ketika encoder beresolusi tinggi berputar cepat, frekuensi keluaran pulsa bisa melonjak ke puluhan atau ratusan kHz. Kartu input digital PLC biasa (hanya ~100 Hz) akan melewatkan ribuan pulsa sehingga hitungan posisi hilang.</p>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi keluaran f_max = (PPR · RPM_max) / 60 dalam Hz per kanal (Alciatore &amp; Histand, 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat aman: f_input_HSC ≥ 1,25 · f_max (atau ≥ 4× bila menghitung mode 4×).</p>
  <h4>Contoh &amp; latihan</h4><p>Encoder 2.500 PPR berputar 3.000 RPM menghasilkan f_max = (2.500 × 3.000)/60 = 125 kHz (500 kHz pada decoding 4×) — wajib memakai kartu HSC/servo drive khusus. Latihan: hitung f_max untuk encoder 1.000 PPR pada 1.800 RPM.</p>
  <h4>Batas Cakupan</h4><p>Pemeriksaan kecocokan kecepatan antarmuka.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke output Line Driver RS-422 Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Memasang encoder 2.000 PPR pada motor 1.500 RPM langsung ke input DI standar PLC.</p>
  </details>
  <details>
  <summary><h3>F. Koreksi Kesalahan Index dan Pengaruh Ketidakbulatan Piringan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengenali sumber error periodik kecil pada encoder akibat eksentrisitas pemasangan piringan terhadap sumbu poros.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali sumber error periodik kecil pada encoder akibat eksentrisitas pemasangan piringan terhadap sumbu poros.</p>
  <h4>Poin bahasan</h4><p>Bila pusat piringan encoder sedikit bergeser dari pusat putar poros sejati, jarak celah tampak lebih rapat di satu sisi dan lebih renggang di sisi seberang. Hal ini menghasilkan kesalahan sudut siklik berbentuk gelombang sinus sekali per putaran.</p>
  <h4>Definisi &amp; notasi</h4><p>Eksentrisitas pemasangan e pada jari-jari lintasan piringan r menimbulkan error sudut maksimum Δθ ≈ e / r radian (Doebelin, 2003).</p>
  <h4>Rumus &amp; prosedur</h4><p>Contoh: e = 0,02 mm pada r = 20 mm menghasilkan error siklik 0,001 rad (~0,057°).</p>
  <h4>Contoh &amp; latihan</h4><p>Encoder dengan piringan berdiameter lebih besar memiliki sensitivitas lebih kecil terhadap kesalahan eksentrisitas yang sama. Latihan: sebutkan dampak error eksentrisitas pada kendali kecepatan halus motor servo.</p>
  <h4>Batas Cakupan</h4><p>Evaluasi ketidaksempurnaan mekanis rotari.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pembahasan kopling Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menganggap error siklik konstan berasal dari kesalahan perangkat lunak pembaca pulsa.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Encoder Absolut: Single-Turn, Multi-Turn, dan Kode Gray</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas encoder yang memberikan kode posisi digital unik tanpa kehilangan ingatan saat listrik terputus.</p>
  <details>
  <summary><h3>A. Keunggulan Kode Gray Dibanding Biner Murni</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mencegah lonjakan pembacaan posisi palsu saat piringan encoder tepat melintasi batas pergantian bit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah lonjakan pembacaan posisi palsu saat piringan encoder tepat melintasi batas pergantian bit.</p>
  <h4>Poin bahasan</h4><p>Pada kode biner murni, perpindahan dari 7 (<code>0111</code>) ke 8 (<code>1000</code>) mengubah 4 bit sekaligus; bila salah satu sensor optik sedikit terlambat, nilai sempat terbaca kacau (<code>1111</code> = 15 atau <code>0000</code> = 0). Kode Gray dirancang agar hanya tepat <strong>1 bit</strong> berubah di setiap langkah transisi.</p>
  <h4>Definisi &amp; notasi</h4><p>Kode Gray menjamin kesalahan pembacaan batas transisi paling besar hanya 1 langkah resolusi (LSB) (Fraden, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Contoh 3-bit Gray: 000, 001, 011, 010, 110, 111, 101, 100.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika lintasan biner mengalami selisih 0,1° antar track, lompatan angka acak merusak kendali PID servo; dengan kode Gray, posisi selalu aman pada langkah tetangga terdekat. Latihan: sebutkan mengapa konversi kode Gray ke biner wajib dilakukan di dalam kontroler sebelum perhitungan matematis.</p>
  <h4>Batas Cakupan</h4><p>Konsep pengkodean posisi digital.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan antarmuka serial Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengolah bit mentah kode Gray langsung sebagai bilangan bulat biner biasa di PLC.</p>
  </details>
  <details>
  <summary><h3>B. Encoder Absolut Single-Turn (1 Putaran Unik)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghitung resolusi sudut dari jumlah bit (mis. 12-bit = 4.096 posisi) untuk poros yang tidak berputar penuh berulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung resolusi sudut dari jumlah bit (mis. 12-bit = 4.096 posisi) untuk poros yang tidak berputar penuh berulang.</p>
  <h4>Poin bahasan</h4><p>Single-turn encoder memberikan alamat posisi unik hanya di dalam satu putaran penuh (0°–360°). Setelah melewati 360°, angkanya kembali ke 0. Ideal untuk meja putar indeks (<em>index table</em>), kemudi, atau sudut bukaan katup.</p>
  <h4>Definisi &amp; notasi</h4><p>Resolusi sudut single-turn Δθ = 360° / 2ⁿ dengan n jumlah bit resolusi (Doebelin, 2003).</p>
  <h4>Rumus &amp; prosedur</h4><p>10-bit = 1.024; 12-bit = 4.096 (0,088°); 13-bit = 8.192 (0,044°).</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah encoder absolut single-turn 12-bit pada meja putar membagi lingkaran penuh menjadi 4.096 posisi unik tanpa perlu prosedur homing saat listrik dinyalakan kembali. Latihan: hitung resolusi sudut (derajat) untuk encoder single-turn 14-bit.</p>
  <h4>Batas Cakupan</h4><p>Klasifikasi encoder absolut satu putaran.</p>
  <h4>Keterkaitan</h4><p>Bandingkan dengan multi-turn di subbab berikut.</p>
  <h4>Kesalahan umum</h4><p>Memakai encoder single-turn untuk mengangkat kerekan derek 10 putaran yang butuh posisi tinggi total.</p>
  </details>
  <details>
  <summary><h3>C. Encoder Absolut Multi-Turn (Roda Gigi, Baterai, dan Wiegand)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengenal tiga cara mengingat jumlah putaran penuh poros meski daya utama pabrik padam berhari-hari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenal tiga cara mengingat jumlah putaran penuh poros meski daya utama pabrik padam berhari-hari.</p>
  <h4>Poin bahasan</h4><p>Multi-turn encoder mencatat posisi di dalam 1 putaran sekaligus menghitung jumlah putaran penuh (mis. 12-bit = 4.096 putaran). Ada tiga teknologi: rangkaian roda gigi mekanis (tanpa baterai), penghitung berbaterai cadangan, dan pemanen energi magnetik <em>Wiegand wire</em> (tanpa baterai &amp; tanpa gigi).</p>
  <h4>Definisi &amp; notasi</h4><p>Mekanisme Wiegand memanfaatkan pulsa energi magnet mikro setiap satu putaran untuk memperbarui memori non-volatil tanpa baterai (Bentley, 2005).</p>
  <h4>Rumus &amp; prosedur</h4><p>Roda gigi: bebas baterai, ukuran lebih panjang; Baterai: kompak, butuh ganti baterai tiap 1–2 tahun; Wiegand: kompak &amp; bebas baterai.</p>
  <h4>Contoh &amp; latihan</h4><p>Encoder multi-turn 13-bit single-turn + 12-bit multi-turn menyediakan total 25-bit informasi posisi unik (8.192 posisi × 4.096 putaran). Latihan: sebutkan satu risiko bila memakai multi-turn tipe baterai tanpa program ganti baterai berkala.</p>
  <h4>Batas Cakupan</h4><p>Teknologi penyimpanan hitungan putaran.</p>
  <h4>Keterkaitan</h4><p>Terhubung dengan perawatan baterai encoder Buku 25.</p>
  <h4>Kesalahan umum</h4><p>Memilih tipe baterai untuk instalasi terpencil yang sulit dijangkau selama 10 tahun.</p>
  </details>
  <details>
  <summary><h3>D. Antarmuka Parallel vs Serial (SSI, BiSS-C, dan Fieldbus)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memilih metode pengiriman data bit yang ringkas kabel dan tahan gangguan dibanding paralel banyak kawat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih metode pengiriman data bit yang ringkas kabel dan tahan gangguan dibanding paralel banyak kawat.</p>
  <h4>Poin bahasan</h4><p>Encoder absolut paralel lama membutuhkan 12 hingga 25 kabel terpisah untuk membawa satu nilai posisi. Versi modern menggunakan antarmuka serial sinkron seperti <strong>SSI</strong> (<em>Synchronous Serial Interface</em>), <strong>BiSS-C</strong> (dua arah), atau fieldbus industri (PROFINET/EtherCAT) yang hanya butuh beberapa kabel.</p>
  <h4>Definisi &amp; notasi</h4><p>SSI memanfaatkan pasangan sinyal diferensial <em>Clock</em> dan <em>Data</em> (RS-422) agar tahan noise kabel hingga puluhan meter (Alciatore &amp; Histand, 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Parallel: 15+ kabel (hindari pada desain baru); SSI/BiSS: 4–6 kabel diferensial; Fieldbus: 1 kabel jaringan.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengganti encoder paralel 16-kawat dengan versi SSI 6-kawat memangkas ukuran drag chain dan risiko satu kabel putus melumpuhkan nilai posisi. Latihan: sebutkan satu keunggulan antarmuka BiSS-C dibanding SSI standar satu arah.</p>
  <h4>Batas Cakupan</h4><p>Ringkasan antarmuka digital absolut; rancangan logika elektronik dibahas di Bidang 04 Kelistrikan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pembahasan sinyal Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan batas panjang kabel terhadap kecepatan clock SSI (frekuensi terlalu tinggi memicu error bit).</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan Ekonomis: Inkremental + Homing vs Absolut</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menentukan kapan biaya ekstra encoder absolut sepadan dengan penghematan waktu henti dan keamanan mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan kapan biaya ekstra encoder absolut sepadan dengan penghematan waktu henti dan keamanan mesin.</p>
  <h4>Poin bahasan</h4><p>Encoder inkremental lebih murah dan cocok untuk sumbu bebas homing cepat atau pengukur kecepatan putar (RPM). Encoder absolut sangat sepadan pada robot 6-sumbu, derek pengangkat, dan sumbu vertikal berbahaya di mana posisi tidak boleh hilang saat listrik padam.</p>
  <h4>Definisi &amp; notasi</h4><p>Analisis biaya total menimbang harga beli sensor terhadap risiko tabrakan saat homing dan durasi pemulihan pasca-mati listrik (Doebelin, 2003).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cepat/murah/RPM → Inkremental; Aman/tanpa homing/multi-sumbu kritis → Absolut Multi-Turn.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada lini pengemasan otomatis 12 sumbu, pemakaian encoder absolut memangkas waktu pemulihan pasca-listrik berkedip dari 10 menit menjadi kurang dari 10 detik. Latihan: sebutkan dua aplikasi di mana encoder inkremental tetap menjadi pilihan paling cerdas.</p>
  <h4>Batas Cakupan</h4><p>Panduan seleksi dua keluarga encoder.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembahasan resolver dan tachometer Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Memakai encoder absolut mahal hanya untuk menghitung kecepatan putar sabuk konveyor biasa.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Resolver (Pengantar) dan Tachometer Pengukur RPM</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan resolver yang sangat tangguh terhadap suhu/getaran ekstrem serta metode pengukuran kecepatan putar poros.</p>
  <details>
  <summary><h3>A. Prinsip Kerja Resolver sebagai Transformator Putar</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memahami sinyal sinus-kosinus keluaran resolver untuk menentukan sudut absolut tanpa komponen elektronik di poros.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami sinyal sinus-kosinus keluaran resolver untuk menentukan sudut absolut tanpa komponen elektronik di poros.</p>
  <h4>Poin bahasan</h4><p>Resolver menyerupai motor kecil tanpa sikat dengan satu kumparan rotor ber-eksitasi AC dan dua kumparan stator terpasang tegak lurus 90° (Sin dan Cos). Rasio tegangan induksi keduanya langsung menghasilkan sudut poros lewat <code>atan2(V_sin, V_cos)</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Ketiadaan IC elektronik atau piringan kaca di dalam bodi menjadikan resolver jauh lebih tahan suhu ekstrem (−55 hingga +155 °C), radiasi, dan benturan dibanding encoder optik (Fraden, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>V_sin = k · V_ex · sin(θ); V_cos = k · V_ex · cos(θ) → θ = atan2(V_sin, V_cos).</p>
  <h4>Contoh &amp; latihan</h4><p>Karena ketangguhannya, resolver tetap menjadi standar utama pada motor traksi mobil listrik (EV), sistem penerbangan, dan mesin cetak baja berat. Latihan: mengapa sinyal analog resolver memerlukan rangkaian RDC (<em>Resolver-to-Digital Converter</em>) di sisi drive?</p>
  <h4>Batas Cakupan</h4><p>Pengantar prinsip resolver; desain rangkaian RDC elektronik dibahas di Bidang 04 Kelistrikan.</p>
  <h4>Keterkaitan</h4><p>Bandingkan ketahanannya dengan encoder optik Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menyambung keluaran Sin/Cos resolver langsung ke input pulsa digital PLC biasa.</p>
  </details>
  <details>
  <summary><h3>B. Tachometer DC/AC vs Tachometer Optik/Magnetik Digital</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membedakan generator kecepatan analog klasik dari penghitung pulsa digital bebas perawatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan generator kecepatan analog klasik dari penghitung pulsa digital bebas perawatan.</p>
  <h4>Poin bahasan</h4><p>Tachometer DC analog (<em>tachogenerator</em>) adalah dinamo kecil yang menghasilkan tegangan DC sebanding RPM. Saat ini, mayoritas aplikasi beralih ke tachometer digital (optik reflektif, Hall gear-tooth, atau encoder) karena bebas keausan sikat karbon dan kebal derau drift.</p>
  <h4>Definisi &amp; notasi</h4><p>Tegangan tachogenerator E_t = K_e · ω linear terhadap kecepatan sudut namun rentan riak komutator (<em>ripple</em>) pada sikat aus (Doebelin, 2003).</p>
  <h4>Rumus &amp; prosedur</h4><p>Legacy/penggantian mesin lama → Tachogenerator analog; Desain baru → Pulsa digital / Hall / Encoder.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengukur RPM motor menggunakan tachometer optik portabel membutuhkan sepotong pita reflektif kecil ditempelkan di poros lalu menyorotkan laser tanpa kontak. Latihan: sebutkan dua keuntungan utama tachometer digital dibanding DC tachogenerator bersikat.</p>
  <h4>Batas Cakupan</h4><p>Ringkasan pengukuran kecepatan rotasi.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan bahasan Hall Bab 7 dan Encoder Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Memakai tachometer optik reflektif di ruang terbuka kena sinar matahari langsung tanpa pelindung.</p>
  </details>
  <details>
  <summary><h3>C. Metode Hitung Frekuensi (M-Method) vs Hitung Periode (T-Method)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memilih teknik pengolahan pulsa terbaik untuk mengukur kecepatan sangat tinggi maupun sangat rendah secara akurat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih teknik pengolahan pulsa terbaik untuk mengukur kecepatan sangat tinggi maupun sangat rendah secara akurat.</p>
  <h4>Poin bahasan</h4><p>Metode M menghitung jumlah pulsa selama jendela waktu tetap (mis. 0,1 s) — sangat akurat di RPM tinggi namun kasar di RPM rendah. Metode T mengukur waktu tepat di antara dua pulsa berurutan memakai clock MHz — sangat tajam di RPM sangat rendah.</p>
  <h4>Definisi &amp; notasi</h4><p>Kombinasi M/T-method (<em>reciprocal counting</em>) menjaga resolusi tinggi di seluruh rentang kecepatan motor dari merayap hingga puncak (Bentley, 2005).</p>
  <h4>Rumus &amp; prosedur</h4><p>RPM tinggi → M-method (hitung pulsa/waktu); RPM rendah → T-method (ukur waktu antar pulsa).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kecepatan 10 RPM memakai encoder 60 PPR (10 pulsa/detik), metode M jendela 0,1 s hanya menangkap 1±1 pulsa (error 100%), sedangkan metode T tetap akurat di bawah 0,1%. Latihan: mengapa kontrol servo kecepatan rendah membutuhkan metode T atau M/T?</p>
  <h4>Batas Cakupan</h4><p>Konsep pengukuran kecepatan berbasis pulsa.</p>
  <h4>Keterkaitan</h4><p>Melengkapi perhitungan frekuensi Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menilai kecepatan merayap konveyor memakai penghitung pulsa jendela waktu terlalu pendek.</p>
  </details>
  <details>
  <summary><h3>D. Konversi Kecepatan Linier dari Roda Ukur (Measuring Wheel)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengukur panjang gulungan kain, kabel, atau kecepatan konveyor menggunakan encoder yang diputar roda friksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur panjang gulungan kain, kabel, atau kecepatan konveyor menggunakan encoder yang diputar roda friksi.</p>
  <h4>Poin bahasan</h4><p>Encoder rotari dapat dipasang pada roda ukur berlingkar tepat (mis. keliling 200 mm atau 500 mm) yang menekan lembut permukaan lembaran bergerak. Setiap putaran roda langsung mewakili jarak tempuh linier tetap.</p>
  <h4>Definisi &amp; notasi</h4><p>Jarak tempuh L = (Jumlah_count / CPR) · π · D_roda (Alciatore &amp; Histand, 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Contoh: roda keliling 500 mm dengan encoder 500 PPR = 1 mm per pulsa kanal A (0,25 mm pada decoding 4×).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada mesin pemotong kertas rol, penurunan diameter roda ukur sebesar 1 mm akibat keausan karet (dari D ≈ 159,2 mm pada keliling 500 mm) menurunkan keliling sekitar 0,63% sehingga menimbulkan selisih panjang ≈ 6,3 mm tiap 1 meter potongan. Latihan: sebutkan penyebab error terbesar pada sistem roda ukur selain keausan karet.</p>
  <h4>Batas Cakupan</h4><p>Aplikasi praktis encoder rotari untuk gerak linier.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 8 dengan aplikasi industri Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan permukaan roda baja licin yang mudah tergelincir (<em>slip</em>) di atas film plastik.</p>
  </details>
  <details>
  <summary><h3>E. Pemilihan Kopling Poros Fleksibel untuk Encoder</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Melindungi bantalan halus encoder dari ketidaksejajaran sudut, aksial, dan radial poros motor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melindungi bantalan halus encoder dari ketidaksejajaran sudut, aksial, dan radial poros motor.</p>
  <h4>Poin bahasan</h4><p>Menyambung poros encoder secara kaku langsung ke poros motor akan mematahkan poros atau menghancurkan bantalan encoder dalam hitungan minggu akibat <em>misalignment</em>. Selalu gunakan kopling fleksibel khusus (tipe bellow atau elastomer tipis) atau pilih tipe <em>hollow-shaft</em> ber-tether.</p>
  <h4>Definisi &amp; notasi</h4><p>Kopling fleksibel zero-backlash menyerap salah sejajar kecil tanpa menambahkan celah putar mati (Doebelin, 2003).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan pasang: dilarang memukul poros encoder dengan palu; kencangkan baut set-screw rata pada bidang D-flat poros.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah encoder 2.000 PPR yang dipasang memakai selang karet biasa sebagai kopling darurat meleset sudut karena karet terpelintir elastis saat percepatan cepat. Latihan: sebutkan fungsi lengan penahan torsi (<em>torque arm</em>) pada encoder tipe hollow-shaft.</p>
  <h4>Batas Cakupan</h4><p>Praktik pemasangan mekanis rotari.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke perlindungan lingkungan Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Memakai kopling plastik kendur atau selang karet untuk encoder kontrol posisi presisi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Pengukuran Posisi Optik/Laser dan Linear Scale (Pengantar)</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan penggaris linier (<em>linear scale</em>) untuk mesin CNC dan sensor jarak laser triangulasi/ToF.</p>
  <details>
  <summary><h3>A. Linear Encoder (Glass Scale dan Magnetic Tape)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membedakan pengukuran posisi langsung di meja mesin (<em>direct feedback</em>) dari pengukuran tak langsung di ujung poros motor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan pengukuran posisi langsung di meja mesin (<em>direct feedback</em>) dari pengukuran tak langsung di ujung poros motor.</p>
  <h4>Poin bahasan</h4><p>Jika encoder hanya dipasang di motor, pemuaian panas dan kelonggaran ulir leadscrew tidak terdeteksi. Linear scale memasang pita magnetik atau penggaris kaca tepat di samping meja gerak untuk membaca posisi aktual sesungguhnya (closed-loop penuh).</p>
  <h4>Definisi &amp; notasi</h4><p>Pengukuran langsung memangkas error <em>pitch</em>, <em>backlash</em>, dan ekspansi termal sistem transmisi (Bentley, 2005).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ruang bersih/CNC presisi → Glass scale optik; Bengkel kotor/panjang → Magnetic tape scale.</p>
  <h4>Contoh &amp; latihan</h4><p>Mesin frais presisi memakai linear glass scale beresolusi 0,1 µm untuk menjaga akurasi ukuran benda kerja meski suhu ruangan naik 3 °C. Latihan: sebutkan satu risiko bila udara bertekanan kotor masuk ke celah segel karet linear scale optik.</p>
  <h4>Batas Cakupan</h4><p>Pengenalan skala linier langsung; metrologi dimensi laboratorium dibahas di rumpun Metrologi.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pembahasan encoder rotari Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Memasang penggaris kaca optik di area pemotongan kasar penuh cipratan oli tanpa pelindung udara tekan (<em>air purge</em>).</p>
  </details>
  <details>
  <summary><h3>B. Sensor Jarak Laser Triangulasi (Jarak Pendek Presisi)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memahami prinsip sudut pantul bintik laser pada detektor CMOS/PSD untuk mengukur perpindahan kecil tanpa menyentuh benda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami prinsip sudut pantul bintik laser pada detektor CMOS/PSD untuk mengukur perpindahan kecil tanpa menyentuh benda.</p>
  <h4>Poin bahasan</h4><p>Sensor laser triangulasi menembakkan berkas titik ke permukaan target; perubahan jarak memindahkan posisi titik pantul di sepanjang larik fotodetektor CMOS. Sangat efektif untuk jarak 20 mm hingga 1.000 mm dengan resolusi hingga beberapa mikrometer.</p>
  <h4>Definisi &amp; notasi</h4><p>Hubungan geometri sudut pantul memberikan sensitivitas sangat tinggi pada jarak dekat namun berkurang pada jarak jauh (Fraden, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ideal: cek ketebalan lembaran, tinggi komponen PCB, kerataan permukaan; Rentang umum: 2–1.000 mm.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada inspeksi baterai sel ponsel, sensor triangulasi laser mengukur kerataan las tutup kaleng pada kecepatan ratusan titik per detik tanpa menyentuh permukaan. Latihan: sebutkan jenis permukaan target yang menyulitkan sensor laser triangulasi biasa.</p>
  <h4>Batas Cakupan</h4><p>Pengenalan sensor jarak optik.</p>
  <h4>Keterkaitan</h4><p>Pembanding non-kontak terhadap LVDT Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan pantulan cermin mengkilap (<em>specular reflection</em>) yang membutakan detektor CMOS.</p>
  </details>
  <details>
  <summary><h3>C. Sensor Jarak Laser Time-of-Flight (Jarak Menengah–Jauh)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menggunakan waktu tempuh cahaya untuk memantau posisi derek, keranjang gudang, atau level jarak 1–100+ m.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan waktu tempuh cahaya untuk memantau posisi derek, keranjang gudang, atau level jarak 1–100+ m.</p>
  <h4>Poin bahasan</h4><p>Laser Time-of-Flight (ToF) menghitung jarak dari selisih waktu atau fasa antara pancaran sinar dan pantulannya. Akurasinya umumnya di kisaran ±1–5 mm, sangat cukup untuk memosisikan crane jembatan atau ketinggian tumpukan barang.</p>
  <h4>Definisi &amp; notasi</h4><p>Jarak d = (c · Δt) / 2 dengan c kecepatan cahaya ~3 × 10⁸ m/s (Fraden, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jarak dekat/µm → Triangulasi; Jarak jauh (1–100 m)/mm → Time-of-Flight.</p>
  <h4>Contoh &amp; latihan</h4><p>Derek overhead gudang baja memakai sensor laser ToF di rel atas untuk mengetahui koordinat gerbong crane sepanjang 80 m secara cepat tanpa kabel tarik panjang. Latihan: mengapa debu tebal atau kabut uap mengurangi keandalan sensor laser ToF?</p>
  <h4>Batas Cakupan</h4><p>Pengenalan jarak optik jauh.</p>
  <h4>Keterkaitan</h4><p>Melengkapi opsi langkah panjang Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Memakai sensor ToF jarak jauh untuk tugas yang menuntut ketelitian 0,01 mm.</p>
  </details>
  <details>
  <summary><h3>D. Linear Scale vs Encoder Rotari pada Leadscrew</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengevaluasi kapan biaya tambahan <em>direct linear feedback</em> benar-benar dibutuhkan pada mesin otomatis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi kapan biaya tambahan <em>direct linear feedback</em> benar-benar dibutuhkan pada mesin otomatis.</p>
  <h4>Poin bahasan</h4><p>Mayoritas sumbu mesin umum cukup memakai encoder rotari di belakang motor servo karena murah, mudah dirakit, dan kebal kotoran. Linear scale dipilih khusus bila beban panas panjang, kelenturan rangka, atau kebutuhan toleransi di bawah ±0,02 mm mendesak.</p>
  <h4>Definisi &amp; notasi</h4><p>Kontrol loop ganda (<em>dual-loop</em>) memadukan encoder motor (untuk kestabilan kecepatan) dan linear scale (untuk akurasi posisi akhir) (Doebelin, 2003).</p>
  <h4>Rumus &amp; prosedur</h4><p>Toleransi ±0,1 mm → Encoder motor saja; Toleransi ≤ ±0,01 mm atau langkah panjang panas → Dual-loop + Linear scale.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada mesin pemotong laser bermeja 3 meter, linear scale magnetik mencegah error akumulasi akibat pemuaian rak gigi baja sepanjang hari. Latihan: sebutkan dampak backlash besar bila sistem hanya memakai linear scale tanpa encoder di motor.</p>
  <h4>Batas Cakupan</h4><p>Pertimbangan desain kendali posisi tingkat sistem.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengganti encoder motor dengan linear scale pada sistem ber-backlash parah tanpa tuning loop ganda.</p>
  </details>
  <details>
  <summary><h3>E. Pengaruh Warna, Kemiringan, dan Kecerahan Target pada Sensor Optik</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memitigasi kesalahan baca sensor laser akibat permukaan hitam pekat, transparan, atau berganti sudut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memitigasi kesalahan baca sensor laser akibat permukaan hitam pekat, transparan, atau berganti sudut.</p>
  <h4>Poin bahasan</h4><p>Target berwarna hitam pekat menyerap sebagian besar sinar laser sehingga sinyal pantul melemah; target bening membiarkan sinar tembus; permukaan miring memantulkan berkas menjauh dari lensa penerima. Gunakan mode kompensasi daya otomatis atau reflektor khusus pada target jarak jauh.</p>
  <h4>Definisi &amp; notasi</h4><p>Perubahan reflektansi permukaan adalah sumber ketidakpastian terbesar pada penginderaan optik non-kooperatif (Fraden, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek uji nyata: uji sensor langsung dengan sampel warna paling gelap dan paling mengkilap di produksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada derek pabrik, memasang pelat reflektor retro-reflektif putih di ujung target menjamin pantulan kuat hingga 100 m meski lingkungan sedikit berdebu. Latihan: sebutkan alasan warna hitam matte jauh lebih sulit dideteksi laser daripada warna putih matte.</p>
  <h4>Batas Cakupan</h4><p>Praktik lapangan sensor optik.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke proteksi lingkungan Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menguji sensor laser hanya menggunakan kertas putih bersih saat uji meja padahal produk aslinya karet hitam.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Antarmuka Output Sinyal: Analog, Pulsa, dan Serial</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas penyambungan elektrikal yang tahan derau untuk seluruh jenis keluaran sensor posisi industri.</p>
  <details>
  <summary><h3>A. Output Analog 0–10 V vs 4–20 mA untuk Sensor Posisi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memilih format transmisi analog paling andal sesuai jarak kabel dan lingkungan interferensi motor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih format transmisi analog paling andal sesuai jarak kabel dan lingkungan interferensi motor.</p>
  <h4>Poin bahasan</h4><p>Tegangan 0–10 V (atau ±10 V untuk LVDT) sederhana tetapi rentan jatuh tegangan dan derau pada kabel panjang di atas 5 m. Arus 4–20 mA kebal terhadap jatuh tegangan kabel panjang dan kabel putus langsung terbaca sebagai 0 mA (<em>live zero</em>).</p>
  <h4>Definisi &amp; notasi</h4><p>Rentang 4–20 mA menjadi standar transmisi analog industri untuk jarak kabel panjang (Alciatore &amp; Histand, 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Skala posisi 0–L dari 4–20 mA: x = ((I_mA − 4) / 16) · L_max.</p>
  <h4>Contoh &amp; latihan</h4><p>Sensor magnetostrictive 0–500 mm yang mengirim arus 12,0 mA menunjukkan posisi tepat 250 mm (tengah langkah). Latihan: hitung posisi x bila arus terbaca 8,8 mA.</p>
  <h4>Batas Cakupan</h4><p>Antarmuka analog tingkat sistem; detail rangkaian konverter ADC dibahas di Bidang 04 Kelistrikan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 2, Bab 3, dan Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengirim sinyal 0–10 V sepanjang 30 m berdampingan dengan kabel inverter motor AC.</p>
  </details>
  <details>
  <summary><h3>B. Keluaran Digital Encoder: Push-Pull (HTL), TTL, dan RS-422 (Line Driver)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memastikan kesesuaian level tegangan dan ketahanan derau antara encoder dan kartu input PLC/drive.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan kesesuaian level tegangan dan ketahanan derau antara encoder dan kartu input PLC/drive.</p>
  <h4>Poin bahasan</h4><p>Output <strong>HTL (Push-Pull 10–30 V)</strong> cocok untuk PLC 24 VDC standar jarak sedang. Output <strong>TTL (5 V)</strong> dan <strong>RS-422 Diferensial (A/Ā, B/B̄, Z/Z̄)</strong> wajib dipakai untuk kecepatan tinggi (di atas 100 kHz) dan kabel panjang karena sinyal komplementer saling menghapus derau elektromagnetik.</p>
  <h4>Definisi &amp; notasi</h4><p>Transmisi diferensial RS-422 menolak interferensi <em>common-mode</em> di sepanjang kabel <em>twisted-pair</em> (Alciatore &amp; Histand, 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>PLC standar 24 V jarak pendek → HTL; Drive servo/CNC kecepatan tinggi/panjang → RS-422 diferensial.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengganti encoder HTL dengan RS-422 pada mesin gulung sepanjang 20 m menghapus kehilangan hitungan pulsa acak tiap kali motor besar menyala. Latihan: mengapa sinyal diferensial menggunakan dua kawat terpilin (A dan Ā) per kanal?</p>
  <h4>Batas Cakupan</h4><p>Kesesuaian level listrik encoder.</p>
  <h4>Keterkaitan</h4><p>Mencegah kegagalan sinyal pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan encoder keluaran 24 V HTL langsung ke input servo drive 5 V TTL sehingga kartu terbakar.</p>
  </details>
  <details>
  <summary><h3>C. Keluaran Open-Collector (NPN/PNP) dan Resistor Pull-Up</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengenali batasan kecepatan dan kebutuhan resistor penarik pada sensor/encoder tipe open-collector.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali batasan kecepatan dan kebutuhan resistor penarik pada sensor/encoder tipe open-collector.</p>
  <h4>Poin bahasan</h4><p>Keluaran open-collector murah dan kompatibel fleksibel dengan beragam tegangan, namun hanya aktif menarik satu sisi (0 V pada NPN). Karena pemulihan sisi lain mengandalkan resistor pull-up, kabel panjang berkapasitansi tinggi membatasi frekuensi maksimumnya.</p>
  <h4>Definisi &amp; notasi</h4><p>Konstanta waktu R_pullup · C_kabel membulatkan tepi pulsa pada frekuensi tinggi (Fraden, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk frekuensi rendah (kurang dari 20 kHz) &amp; kabel pendek → Open-Collector; Frekuensi tinggi → Push-Pull / RS-422.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada encoder open-collector 5 m, sinyal yang tampak kotak di 1 kHz berubah melengkung seperti gigi gergaji di 50 kHz hingga tidak terbaca PLC. Latihan: sebutkan dampak memasang nilai resistor pull-up terlalu besar (mis. 100 kΩ).</p>
  <h4>Batas Cakupan</h4><p>Pemahaman praktis output transistor.</p>
  <h4>Keterkaitan</h4><p>Selaras dengan pembahasan PNP/NPN Buku 11.</p>
  <h4>Kesalahan umum</h4><p>Memakai sensor open-collector NPN pada kartu PLC yang mengharapkan sinyal PNP tanpa penyesuaian common.</p>
  </details>
  <details>
  <summary><h3>D. Antarmuka Digital Modern: IO-Link, SSI, dan Ethernet Industri</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengenali keunggulan komunikasi serial digital dalam membawa nilai posisi, status diagnostik, dan parameterisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali keunggulan komunikasi serial digital dalam membawa nilai posisi, status diagnostik, dan parameterisasi.</p>
  <h4>Poin bahasan</h4><p>Antarmuka digital mengirim angka posisi langsung tanpa error konversi digital-ke-analog-ke-digital. Protokol seperti IO-Link untuk sensor linier jarak pendek dan EtherCAT/PROFINET untuk encoder servo multi-sumbu memungkinkan diagnostik dini langsung ke PLC.</p>
  <h4>Definisi &amp; notasi</h4><p>Transmisi digital menghilangkan kesalahan penskalaan dan menambahkan pesan peringatan suhu/baterai rendah (Bentley, 2005).</p>
  <h4>Rumus &amp; prosedur</h4><p>IO-Link: sensor pintar jarak dekat; SSI/BiSS: absolut presisi; PROFINET/EtherCAT: jaringan servo cepat.</p>
  <h4>Contoh &amp; latihan</h4><p>Sensor magnetostrictive ber-IO-Link langsung mengirimkan posisi 0,01 mm sekaligus memberi tahu PLC ketika temperatur elektronik mendekati batas maksimum. Latihan: sebutkan satu keuntungan IO-Link dibanding 4–20 mA saat mengganti sensor rusak di lapangan.</p>
  <h4>Batas Cakupan</h4><p>Gambaran tren antarmuka modern.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke integrasi jaringan Buku 24.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan batas panjang kabel standar maksimum masing-masing protokol serial.</p>
  </details>
  <details>
  <summary><h3>E. Pemilihan Kabel Twisted-Shielded dan Aturan Grounding</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menjaga kemurnian sinyal sensor posisi dari induksi kabel daya inverter (VFD) dan kontaktor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjaga kemurnian sinyal sensor posisi dari induksi kabel daya inverter (VFD) dan kontaktor.</p>
  <h4>Poin bahasan</h4><p>Selalu gunakan kabel berpilin berpelindung (<em>twisted shielded pair</em>) untuk sinyal encoder maupun analog. Hubungkan pelindung (<em>shield</em>) ke ground bersih hanya di <strong>satu sisi</strong> (umumnya di dalam panel kontrol) agar tidak timbul arus <em>ground loop</em>.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemisahan jalur kabel sensor dari kabel motor minimal 20 cm menekan kopling induktif dan kapasitif secara drastis (Doebelin, 2003).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hindari kabel daya paralel; bila terpaksa berpotongan, silangkan tegak lurus 90°.</p>
  <h4>Contoh &amp; latihan</h4><p>Mencabut satu sisi shield di ujung encoder segera meredam dengung 50 Hz yang sebelumnya menyebabkan nilai LVDT bergetar ±0,2 mm. Latihan: sebutkan jenis kabel khusus yang wajib dipakai bila sensor dipasang pada kereta (<em>drag chain</em>) bergerak.</p>
  <h4>Batas Cakupan</h4><p>Praktik pengawatan tahan gangguan.</p>
  <h4>Keterkaitan</h4><p>Menunjang troubleshooting Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengikat kabel encoder 5 V rapat-rapat dalam satu bundel bersama kabel 3 fasa VFD motor.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Aplikasi Industri Pengukuran Posisi dan Perpindahan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menunjukkan contoh nyata penerapan LVDT, magnetostrictive, encoder, dan sensor Hall pada berbagai mesin manufaktur.</p>
  <details>
  <summary><h3>A. Mesin Injeksi Plastik dan Press Hidrolik</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengontrol posisi bukaan cetakan, langkah injeksi, dan titik pengereman tekan memakai magnetostrictive dan LVDT.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengontrol posisi bukaan cetakan, langkah injeksi, dan titik pengereman tekan memakai magnetostrictive dan LVDT.</p>
  <h4>Poin bahasan</h4><p>Presisi pengisian plastik sangat bergantung pada pengawasan posisi sekrup injeksi dan bukaan cetakan. Sensor magnetostrictive profile-style atau rod-style tahan getaran berat, tahan oli, dan memberi bacaan absolut instan tanpa homing.</p>
  <h4>Definisi &amp; notasi</h4><p>Umpan balik posisi absolut memungkinkan profil kecepatan cepat-lambat cetakan tanpa benturan keras (Bentley, 2005).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 300–1.500 mm → Magnetostrictive; Deteksi ketebalan tutup/cetakan kurang dari 25 mm → LVDT.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada mesin press logam 200 ton, dua sensor magnetostrictive paralel di kiri-kanan ram memantau kemiringan meja agar cetakan tetap sejajar di bawah 0,1 mm. Latihan: mengapa potensiometer karbon tidak tahan lama pada mesin injeksi berkecepatan tinggi?</p>
  <h4>Batas Cakupan</h4><p>Aplikasi industri manufaktur berat.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 3 dan Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan pemeriksaan batas suhu kerja maksimum sensor di dekat silinder cetak panas.</p>
  </details>
  <details>
  <summary><h3>B. Mesin CNC, Penggerak Servo, dan Meja Indeks</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memadukan encoder absolut multi-turn, linear scale, dan sensor Z-index untuk menjaga akurasi pemesinan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memadukan encoder absolut multi-turn, linear scale, dan sensor Z-index untuk menjaga akurasi pemesinan.</p>
  <h4>Poin bahasan</h4><p>Setiap sumbu mesin CNC memiliki encoder beresolusi tinggi (17–23 bit) di belakang motor servo untuk mengatur kecepatan dan posisi sangat halus. Mesin presisi ekstra menambahkan linear glass scale langsung pada meja geser.</p>
  <h4>Definisi &amp; notasi</h4><p>Presisi posisi sumbu bergantung pada kombinasi resolusi encoder, kekakuan mekanis, dan kompensasi pitch screw (Doebelin, 2003).</p>
  <h4>Rumus &amp; prosedur</h4><p>Sumbu rotasi → Encoder absolut/resolver; Meja linier ultra-presisi → Linear scale.</p>
  <h4>Contoh &amp; latihan</h4><p>Meja indeks putar 8-stasiun memakai encoder absolut single-turn untuk memastikan berhenti tepat di tiap stasiun 45° tanpa akumulasi kesalahan putar. Latihan: sebutkan dampak adanya kelonggaran baut kopling encoder pada kualitas potongan lingkaran CNC.</p>
  <h4>Batas Cakupan</h4><p>Aplikasi otomasi pemesinan presisi.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 8, Bab 9, dan Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan encoder motor saja mampu mendeteksi peregangan termal meja panjang 2 meter.</p>
  </details>
  <details>
  <summary><h3>C. Pengendalian Katup Proses dan Posisi Damper</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memantau bukaan sudut 0–90° katup kontrol fluida menggunakan RVDT, sensor Hall sudut, atau potensiometer putar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memantau bukaan sudut 0–90° katup kontrol fluida menggunakan RVDT, sensor Hall sudut, atau potensiometer putar.</p>
  <h4>Poin bahasan</h4><p>Pada sistem proses industri, katup kontrol besar memakai sensor posisi sudut (positioner) untuk melaporkan persentase bukaan aktual (0%–100%) ke ruang kontrol. Sensor Hall non-kontak dan RVDT tahan getaran fluida jangka panjang.</p>
  <h4>Definisi &amp; notasi</h4><p>Umpan balik posisi katup mengungkap masalah katup macet (<em>stiction</em>) jauh lebih cepat dibanding hanya menunggu perubahan suhu proses (Fraden, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rentang sudut kecil (±40°–90°) → Hall Angle / RVDT / Potensiometer; Multi-putaran (gate valve) → Multi-turn encoder.</p>
  <h4>Contoh &amp; latihan</h4><p>Positioner katup uap modern memakai sensor efek Hall 360° non-kontak yang terhubung lewat 4–20 mA HART guna memantau penyimpangan bukaan hingga 0,2%. Latihan: sebutkan manfaat adanya konfirmasi bukaan katup aktual bagi operator SCADA.</p>
  <h4>Batas Cakupan</h4><p>Aplikasi instrumentasi proses.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 3 dan Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengira sinyal perintah 50% ke katup pasti berarti fisik daun katup sudah terbuka tepat 50%.</p>
  </details>
  <details>
  <summary><h3>D. Konveyor, Pemotong Terbang (Flying Shear), dan Mesin Kemas</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyinkronkan kecepatan pisau pemotong terhadap pergerakan lembaran plastik atau baja memakai encoder roda ukur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyinkronkan kecepatan pisau pemotong terhadap pergerakan lembaran plastik atau baja memakai encoder roda ukur.</p>
  <h4>Poin bahasan</h4><p>Agar panjang potongan tetap seragam walau kecepatan konveyor berubah, kontroler membaca pulsa encoder roda ukur (<em>line speed master</em>) lalu mengunci gerak motor pisau secara elektronik (<em>electronic gearing/cam</em>).</p>
  <h4>Definisi &amp; notasi</h4><p>Sinkronisasi pulsa langsung menghilangkan kesalahan panjang yang muncul pada pemotongan berbasis timer tetap (Alciatore &amp; Histand, 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rangkaian: Encoder master (roda ukur) → PLC Motion / Drive → Motor servo pisau.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kecepatan 100 m/min, pemotongan memakai encoder menjaga variasi panjang karton di dalam ±0,5 mm meskipun kecepatan garis naik-turun. Latihan: sebutkan penyebab error panjang bertahap pada roda ukur berlapis karet.</p>
  <h4>Batas Cakupan</h4><p>Aplikasi otomasi pengemasan cepat.</p>
  <h4>Keterkaitan</h4><p>Menerapkan bahasan roda ukur Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Memakai timer tunda sederhana untuk memotong produk di konveyor yang kecepatannya tidak konstan.</p>
  </details>
  <details>
  <summary><h3>E. Pemantauan Retakan Bangunan, Jembatan, dan Uji Material</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menggunakan LVDT dan string potentiometer untuk mengukur defleksi struktur serta perpanjangan spesimen uji.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan LVDT dan string potentiometer untuk mengukur defleksi struktur serta perpanjangan spesimen uji.</p>
  <h4>Poin bahasan</h4><p>Dalam mesin uji tarik material (<em>Universal Testing Machine</em>), LVDT atau ekstensometer mengukur regangan mikro benda uji dengan presisi tinggi. Pada pemantauan struktur jembatan, string pot atau sensor laser memantau pergeseran sambungan ekspansi.</p>
  <h4>Definisi &amp; notasi</h4><p>Kemampuan pengukuran statis stabil dan linearitas tinggi menjadikan LVDT sangat dipercaya di laboratorium pengujian bahan (Doebelin, 2003).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji laboratorium kecil (mm) → LVDT/Laser; Pergeseran jembatan besar (cm–m) → String pot/Laser ToF.</p>
  <h4>Contoh &amp; latihan</h4><p>Rig uji kekuatan balok beton menempatkan tiga LVDT berjarak berbeda di bawah balok untuk memetakan kurva lendutan secara simultan selama pembebanan bertahap. Latihan: mengapa sensor berbasis getaran akselerometer tidak cocok untuk mengukur pergeseran sangat lambat pada retakan dinding?</p>
  <h4>Batas Cakupan</h4><p>Aplikasi uji teknik sipil dan material.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 2, Bab 3, dan Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan pemuaian termal rangka penyangga sensor saat mengukur defleksi di luar ruang terbuka.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Matriks Seleksi Sensor Posisi dan Perpindahan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyatukan seluruh teknologi linier dan rotasi dalam panduan perbandingan cepat berdasarkan jarak, akurasi, dan lingkungan.</p>
  <details>
  <summary><h3>A. Matriks Perbandingan Sensor Linier Utama</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membandingkan potensiometer, string pot, LVDT, eddy current, kapasitif, magnetostrictive, dan laser pada rentang serta akurasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan potensiometer, string pot, LVDT, eddy current, kapasitif, magnetostrictive, dan laser pada rentang serta akurasi.</p>
  <h4>Poin bahasan</h4><p>Tidak ada sensor linier tunggal terbaik untuk semua rentang. Kapasitif dan eddy current unggul di jarak sub-mm hingga beberapa mm; LVDT di 1–200 mm; magnetostrictive di 200–3.000 mm; string pot dan laser ToF di atas beberapa meter.</p>
  <h4>Definisi &amp; notasi</h4><p>Penyaringan rentang ukur, resolusi, jenis target, dan ketahanan lingkungan langsung mengerucutkan pilihan ke 1–2 teknologi optimal (Fraden, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Sub-mm: Kapasitif/Eddy | 1–200 mm: LVDT | 0,2–3 m: Magnetostrictive | &gt;3 m: String Pot/Laser ToF.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk posisi piston hidrolik 750 mm bertekanan 210 bar, hanya magnetostrictive rod-style yang langsung memenuhi syarat ukuran, tekanan, dan umur pakai. Latihan: pilih dua kandidat terbaik untuk mengukur ketebalan papan kayu 5–20 mm secara non-kontak.</p>
  <h4>Batas Cakupan</h4><p>Panduan seleksi ringkas linier.</p>
  <h4>Keterkaitan</h4><p>Mengikat Bab 2 hingga Bab 7 dan Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Memilih sensor jarak terlalu lebar yang mengorbankan resolusi di area kerja sempit.</p>
  </details>
  <details>
  <summary><h3>B. Matriks Perbandingan Sensor Rotasi Utama</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membandingkan potensiometer putar, RVDT, sensor Hall sudut, encoder inkremental, encoder absolut, dan resolver.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan potensiometer putar, RVDT, sensor Hall sudut, encoder inkremental, encoder absolut, dan resolver.</p>
  <h4>Poin bahasan</h4><p>Untuk sudut terbatas di bawah 90°, pilih RVDT (ekstrem) atau Hall sudut (murah). Untuk 360° dan RPM kontinu, pilih encoder inkremental (ekonomis), encoder absolut (tanpa homing), atau resolver (suhu/getaran sangat berat).</p>
  <h4>Definisi &amp; notasi</h4><p>Pemilihan sensor rotasi menyeimbangkan akurasi sudut, kebutuhan memori saat daya padam, dan kondisi suhu operasi (Bentley, 2005).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ekstrem/EV → Resolver; Servo presisi/robot → Absolut Multi-Turn; RPM/murah → Hall / Inkremental.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor penggerak mobil listrik memakai resolver tahan panas 150 °C di dalam casing stator, bukan encoder optik kaca yang rawan pecah dan kabut oli. Latihan: sebutkan dua alasan memilih encoder magnetik absolut pada lengan derek pelabuhan.</p>
  <h4>Batas Cakupan</h4><p>Panduan seleksi ringkas rotasi.</p>
  <h4>Keterkaitan</h4><p>Mengikat Bab 3, Bab 7, Bab 8, Bab 9, dan Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Memakai encoder optik terbuka di area pencucian bertekanan tinggi.</p>
  </details>
  <details>
  <summary><h3>C. Evaluasi Faktor Biaya Total dan Kemudahan Penggantian</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menimbang biaya sensor, kabel, elektronik pengondisi (RDC/demodulator), serta waktu henti penggantian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menimbang biaya sensor, kabel, elektronik pengondisi (RDC/demodulator), serta waktu henti penggantian.</p>
  <h4>Poin bahasan</h4><p>Sebuah sensor murah (seperti potensiometer) bisa berujung sangat mahal bila harus diganti tiap 3 bulan dengan waktu henti produksi 2 jam sekali ganti. Hitung biaya sepanjang siklus hidup mesin dan kemudahan penyelarasan pemasangan.</p>
  <h4>Definisi &amp; notasi</h4><p>Total biaya kepemilikan sensor mencakup biaya pembelian, kabel/antarmuka, perawatan, dan downtime (Doebelin, 2003).</p>
  <h4>Rumus &amp; prosedur</h4><p>Contoh tersembunyi: AC-LVDT butuh demodulator; Resolver butuh RDC; Encoder absolut mahal tetapi hapus waktu homing.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengganti string pot aus tiga kali setahun pada mesin pengangkat berat dengan satu unit magnetostrictive balik modal dalam waktu kurang dari satu tahun. Latihan: sebutkan satu keunggulan tipe profile-style dibanding rod-style ditinjau dari waktu henti penggantian.</p>
  <h4>Batas Cakupan</h4><p>Pertimbangan ekonomi rekayasa.</p>
  <h4>Keterkaitan</h4><p>Selaras dengan pendekatan TCO Buku 40.</p>
  <h4>Kesalahan umum</h4><p>Hanya melihat harga unit sensor tanpa menghitung biaya modul konverter atau kartu input PLC khusus.</p>
  </details>
  <details>
  <summary><h3>D. Kesesuaian Terhadap Lingkungan Ekstrem (IP, Suhu, EMI)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menetapkan rating perlindungan debu/air (IP65–IP69K), rentang suhu, dan perisai magnetik sesuai lokasi kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan rating perlindungan debu/air (IP65–IP69K), rentang suhu, dan perisai magnetik sesuai lokasi kerja.</p>
  <h4>Poin bahasan</h4><p>Di bengkel las, percikan logam dan medan magnet arus tinggi menuntut bodi logam terlindung serta kabel tahan percik. Di pabrik makanan, rating IP67/IP69K tahan semprotan air panas menjadi syarat wajib.</p>
  <h4>Definisi &amp; notasi</h4><p>Penyesuaian kelas proteksi lingkungan mencegah kegagalan elektronik dini akibat korosi, kondensasi, atau kejutan suhu (Alciatore &amp; Histand, 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Umum kering: IP54; Debu/oli bengkel: IP65–IP67; Cuci bertekanan pangan: IP68/IP69K.</p>
  <h4>Contoh &amp; latihan</h4><p>Memasang encoder bergasket biasa IP54 di mesin pengolah ikan menyebabkan air garam masuk merusak bantalan dan PCB dalam satu bulan. Latihan: sebutkan dampak memasang sensor induktif biasa tepat di sebelah trafo las titik 10 kA.</p>
  <h4>Batas Cakupan</h4><p>Checklist ketahanan lingkungan dasar.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan kode IP65 tahan terhadap perendaman air terus-menerus.</p>
  </details>
  <details>
  <summary><h3>E. Menyusun Spesifikasi Datasheet Pengadaan Sensor Posisi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Merinci parameter wajib dalam lembar permintaan penawaran agar vendor menawarkan model yang tepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merinci parameter wajib dalam lembar permintaan penawaran agar vendor menawarkan model yang tepat.</p>
  <h4>Poin bahasan</h4><p>Data wajib: tipe gerak (linier/rotasi), rentang ukur aktif, akurasi/resolusi/repeatability, kecepatan/RPM maks, suplai daya, jenis output (4–20 mA/HTL/RS-422/SSI), rating IP, rentang suhu, dan jenis konektor/panjang kabel.</p>
  <h4>Definisi &amp; notasi</h4><p>Spesifikasi lengkap mencegah salah pesan tegangan output (mis. 5 V TTL vs 24 V HTL) atau ukuran poros kopling (Bentley, 2005).</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi silang: Cocokkan diameter poros, ukuran flensa, dan tipe output dengan modul kontroler yang tersedia.</p>
  <h4>Contoh &amp; latihan</h4><p>Mencantumkan &#x27;encoder 1.000 PPR, 24 VDC, Push-Pull HTL, hollow shaft 12 mm, IP65, konektor M12&#x27; memastikan produk tiba langsung siap dipasang. Latihan: data apa yang wajib ditambahkan jika sensor digunakan pada mesin pengangkat yang tidak boleh di-homing saat listrik kembali?</p>
  <h4>Batas Cakupan</h4><p>Standar administrasi teknis pengadaan.</p>
  <h4>Keterkaitan</h4><p>Menunjang studi kasus Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengirimkan permintaan penawaran hanya menulis &#x27;butuh sensor posisi 100 mm&#x27;.</p>
  </details>
  <details>
  <summary><h3>F. Daftar Periksa Cepat Verifikasi Kecocokan Sensor–Kontroler</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyediakan uji silang enam poin sebelum menyambung kabel sensor posisi baru ke kartu PLC atau servo drive.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyediakan uji silang enam poin sebelum menyambung kabel sensor posisi baru ke kartu PLC atau servo drive.</p>
  <h4>Poin bahasan</h4><p>Sebelum menyalakan daya, pastikan enam hal cocok: tegangan suplai (5 V vs 24 V), tipe keluaran (HTL/TTL/RS-422/4–20 mA), batas frekuensi input, common PNP/NPN, pin-out konektor, dan batas rentang ukur mekanis.</p>
  <h4>Definisi &amp; notasi</h4><p>Verifikasi silang elektrikal mencegah kerusakan permanen kartu input mahal pada saat uji pertama (Alciatore &amp; Histand, 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>6 cek wajib: V_sup | Output Type | Freq Max | Polaritas Common | Pin-out | Stroke/RPM Max.</p>
  <h4>Contoh &amp; latihan</h4><p>Satu pengecekan pin-out 30 detik menyelamatkan modul encoder RS-422 5 V dari risiko tersambung ke rel suplai 24 VDC. Latihan: sebutkan parameter mana yang paling kritis diperiksa saat mengganti encoder 1.000 PPR menjadi 4.000 PPR.</p>
  <h4>Batas Cakupan</h4><p>Daftar cek praktis integrasi panel.</p>
  <h4>Keterkaitan</h4><p>Menutup panduan seleksi Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan seluruh konektor bundar M12 8-pin memiliki urutan warna kabel identik lintas pabrikan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Pemasangan Tahan Getaran, Kontaminasi, dan Penyelarasan</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas praktik terbaik mekanis agar sensor posisi presisi bertahan bertahun-tahun di lantai produksi berat.</p>
  <details>
  <summary><h3>A. Pencegahan Misalignment dan Beban Samping pada Poros/Batang</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menerapkan teknik penyelarasan kopling, dudukan berengsel, dan feeler gauge agar poros bebas momen lentur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan teknik penyelarasan kopling, dudukan berengsel, dan feeler gauge agar poros bebas momen lentur.</p>
  <h4>Poin bahasan</h4><p>Beban samping radial pada batang LVDT atau poros encoder menghancurkan bantalan dan menciptakan gesekan tak merata. Gunakan <em>spherical rod eye</em> pada sensor linier yang berayun serta kopling bellow fleksibel pada encoder rotari.</p>
  <h4>Definisi &amp; notasi</h4><p>Penyelarasan mekanis presisi menghilangkan error siklik satu-kali-putaran (<em>eccentricity error</em>) pada sensor sudut (Doebelin, 2003).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek mekanis: putar poros perlahan dengan tangan sebelum dipasang ke motor — harus mulus bebas seret.</p>
  <h4>Contoh &amp; latihan</h4><p>Penggunaan dudukan kaku pada silinder ayun mematahkan ujung batang potensiometer linier dalam dua hari; menggantinya dengan sambungan ball-joint menyelesaikan masalah selamanya. Latihan: mengapa encoder hollow-shaft tetap membutuhkan <em>torque arm</em> lentur?</p>
  <h4>Batas Cakupan</h4><p>Praktik instalasi mekanis inti.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 3 dan Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengetuk poros encoder paksa dengan palu saat memasukkan ke lubang kopling.</p>
  </details>
  <details>
  <summary><h3>B. Mitigasi Getaran Mekanis dan Resonansi Braket</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Merancang braket sensor pendek, kaku, dan tebal agar frekuensi alaminya tidak beresonansi dengan mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang braket sensor pendek, kaku, dan tebal agar frekuensi alaminya tidak beresonansi dengan mesin.</p>
  <h4>Poin bahasan</h4><p>Braket pelat tipis panjang yang menopang sensor laser atau encoder mudah bergetar sendiri (<em>cantilever vibration</em>), menciptakan pembacaan kabur walau objek aslinya diam. Buat gusset segitiga penguat dan gunakan baut pengunci ulir (<em>threadlocker</em>).</p>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi resonansi dudukan sensor harus dirancang jauh di atas frekuensi getaran utama mesin (Bentley, 2005).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan braket: pendek, berusuk pengaku, baut ring pegas/Loctite, hindari perpanjangan pelat tipis.</p>
  <h4>Contoh &amp; latihan</h4><p>Menambahkan satu rusuk segitiga pada braket sensor triangulasi laser menurunkan noise getaran dari ±0,15 mm menjadi ±0,01 mm. Latihan: sebutkan manfaat memakai baut <em>threadlocker</em> sedang pada dudukan sensor di mesin press.</p>
  <h4>Batas Cakupan</h4><p>Desain mekanis dudukan sensor.</p>
  <h4>Keterkaitan</h4><p>Terkait keandalan lingkungan berat Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Memasang sensor mikrometer laser pada pelat aluminium tipis 2 mm yang menjulur 30 cm.</p>
  </details>
  <details>
  <summary><h3>C. Perlindungan Terhadap Debu, Oli, Serbuk Logam, dan Percikan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menggunakan bellows karet, wiper seal, drip loop kabel, dan <em>air purge</em> untuk menjaga komponen optik dan kontak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan bellows karet, wiper seal, drip loop kabel, dan <em>air purge</em> untuk menjaga komponen optik dan kontak.</p>
  <h4>Poin bahasan</h4><p>Serbuk besi hasil gerinda akan menempel kuat pada magnet sensor Hall dan magnetostrictive sehingga mengganggu bacaan. Gunakan penutup logam non-magnetik atau pelindung debu (<em>bellows</em>) serta arahkan bukaan konektor kabel ke bawah.</p>
  <h4>Definisi &amp; notasi</h4><p>Perlindungan fisik proaktif memperpanjang interval pemeliharaan sensor di lingkungan keras secara drastis (Fraden, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek instalasi: drip loop di kabel bawah, penutup debu M12 kosong, gasket utuh, jauh dari aliran langsung serbuk geram.</p>
  <h4>Contoh &amp; latihan</h4><p>Memasang pelindung tipis aluminium di atas tape magnetik linear scale melindungi pita dari tumpahan geram baja panas sekaligus mencegah korosi. Latihan: mengapa debu besi sangat bermasalah bagi sensor posisi berbasis magnet?</p>
  <h4>Batas Cakupan</h4><p>Praktik ketahanan kontaminasi bengkel.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pembahasan rating IP Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Memasang konektor sensor menghadap lurus ke atas di area pencucian cairan pendingin.</p>
  </details>
  <details>
  <summary><h3>D. Kompensasi Termal dan Ekspansi Struktur Mesin</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengenali pergeseran nol akibat pemuaian baja ketika mesin memanas sepanjang shift produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali pergeseran nol akibat pemuaian baja ketika mesin memanas sepanjang shift produksi.</p>
  <h4>Poin bahasan</h4><p>Baja memuai sekitar 11–12 µm per meter per derajat Celcius. Pada rangka mesin sepanjang 2 m yang naik suhunya 20 °C, rangka memanjang hampir 0,48 mm — cukup besar bagi sensor presisi! Pasang sensor pada material referensi stabil atau lakukan kompensasi suhu.</p>
  <h4>Definisi &amp; notasi</h4><p>Ekspansi termal ΔL = α · L · ΔT merupakan sumber drift lambat yang sering disalahartikan sebagai kerusakan sensor (Doebelin, 2003).</p>
  <h4>Rumus &amp; prosedur</h4><p>Contoh baja: α ≈ 12 × 10⁻⁶ /°C; pada L = 2 m, ΔT = 20 °C → ΔL = 0,48 mm.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pengukur ketebalan lembaran baja, memasang sensor referensi di bingkai berpendingin air stabil menjaga akurasi di bawah 0,02 mm sepanjang hari. Latihan: hitung pemuaian batang aluminium (α ≈ 23 × 10⁻⁶ /°C) sepanjang 1 m saat suhu naik 30 °C.</p>
  <h4>Batas Cakupan</h4><p>Kesadaran pengaruh termal mekanis.</p>
  <h4>Keterkaitan</h4><p>Menunjang akurasi Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Menyalahkan kalibrasi LVDT saat pembacaan siang hari selalu bergeser stabil mengikuti kenaikan suhu ruang.</p>
  </details>
  <details>
  <summary><h3>E. Penggunaan Konektor Cepat dan Labelisasi Jalur Kabel</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memudahkan tukar-cepat sensor rusak dengan konektor M8/M12 berkode dan label di kedua ujung kabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memudahkan tukar-cepat sensor rusak dengan konektor M8/M12 berkode dan label di kedua ujung kabel.</p>
  <h4>Poin bahasan</h4><p>Menyambung kabel sensor langsung ke terminal blok jauh tanpa konektor membuat penggantian memakan waktu lama saat mesin berhenti. Konektor standar M12 tahan air lengkap dengan label kode memudahkan teknisi menukar unit baru dalam 5 menit.</p>
  <h4>Definisi &amp; notasi</h4><p>Standarisasi konektor menurunkan MTTR (waktu perbaikan) sekaligus mencegah salah sambung pin polaritas (Alciatore &amp; Histand, 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Label wajib: ID Sensor (mis. 1B1), Tipe Sinyal (HTL/4-20 mA), dan Referensi Halaman Skema.</p>
  <h4>Contoh &amp; latihan</h4><p>Ketika sensor linear rusak di shift malam, teknisi cukup melepas mur M12, menukar sensor, dan mesin segera beroperasi kembali tanpa menyentuh obeng panel. Latihan: sebutkan satu risiko bila kabel panjang tidak dilengkapi penahan regangan (<em>strain relief</em>).</p>
  <h4>Batas Cakupan</h4><p>Praktik maintainability pabrik.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke troubleshooting Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Memotong konektor bawaan pabrik dan menyambung kabel memakai isolasi listrik hitam di area berminyak.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Diagnostik, Troubleshooting, dan Verifikasi Sensor Posisi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas pelacakan cepat masalah pulsa hilang, sinyal melompat, drift posisi, dan prosedur uji fungsi di lapangan.</p>
  <details>
  <summary><h3>A. Diagnosis Encoder: Pulsa Hilang, Salah Arah, dan Error Hitungan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membedakan penyebab kesalahan posisi akumulatif akibat slip kopling, noise kabel, atau frekuensi input terlampaui.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan penyebab kesalahan posisi akumulatif akibat slip kopling, noise kabel, atau frekuensi input terlampaui.</p>
  <h4>Poin bahasan</h4><p>Jika posisi sumbu selalu melenceng ke arah yang sama setelah bergerak bolak-balik, curigai noise listrik (menambah pulsa palsu) atau slip mekanis kopling/sabuk. Bila arah gerak terbalik dari perintah, tukar kabel kanal A dan B.</p>
  <h4>Definisi &amp; notasi</h4><p>Uji cepat <em>return-to-zero</em>: tandai posisi fisik dengan spidol, jalankan bolak-balik 10 kali, lalu kembali ke koordinat 0; cek pergeseran tanda (Bentley, 2005).</p>
  <h4>Rumus &amp; prosedur</h4><p>Arah terbalik → tukar A &amp; B; Drift bertahap → cek slip kopling/noise/HSC limit; Hitungan 0 → cek suplai &amp; pull-up.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada mesin potong yang bergeser +2 mm setiap 100 kali jalan, pemeriksaan tanda spidol menemukan baut set-screw kopling sedikit kendur pada poros datar motor. Latihan: apa kesimpulan jika nilai hitungan selalu salah hanya saat motor melaju di kecepatan tertinggi?</p>
  <h4>Batas Cakupan</h4><p>Troubleshooting praktis encoder inkremental.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan pemahaman Bab 8 dan Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Langsung mengganti kartu PLC mahal sebelum memeriksa kekencangan baut kopling encoder.</p>
  </details>
  <details>
  <summary><h3>B. Diagnosis LVDT, Potensiometer, dan Magnetostrictive Analog</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menggunakan multimeter untuk memeriksa tegangan eksitasi, kontinuitas lilitan, serta linieritas titik nol dan penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan multimeter untuk memeriksa tegangan eksitasi, kontinuitas lilitan, serta linieritas titik nol dan penuh.</p>
  <h4>Poin bahasan</h4><p>Pada potensiometer aus, grafik tegangan melonjak saat digeser pelan. Pada LVDT, ukur resistansi kumparan primer dan kedua sekunder; keduanya harus seimbang simetris. Pada magnetostrictive, pastikan magnet posisi berada di dalam zona aktif (bukan di zona mati).</p>
  <h4>Definisi &amp; notasi</h4><p>Pengujian tiga titik (0%, 50%, 100% langkah) terhadap penggaris atau kaliper acuan langsung mengungkap error offset maupun gain (Doebelin, 2003).</p>
  <h4>Rumus &amp; prosedur</h4><p>Error konstan di semua titik → Offset (geser titik nol); Error membesar proporsional di ujung → Gain/Skala salah.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat memeriksa potensiometer 200 mm, tegangan terbaca stabil 0–5 V hingga posisi 100 mm lalu melompat ke 0 V di 102 mm — bukti pasti jalur resistif putus aus. Latihan: apa indikasi jika dua kumparan sekunder LVDT memiliki selisih resistansi besar?</p>
  <h4>Batas Cakupan</h4><p>Diagnostik sensor posisi analog.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 2, Bab 3, dan Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengecek titik nol tanpa memeriksa apakah nilai 100% skala penuh masih akurat.</p>
  </details>
  <details>
  <summary><h3>C. Diagnosis Sensor Hall dan Gear-Tooth</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memeriksa suplai daya, celah udara (air gap), orientasi kutub magnet, dan keberadaan geram besi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa suplai daya, celah udara (air gap), orientasi kutub magnet, dan keberadaan geram besi.</p>
  <h4>Poin bahasan</h4><p>Sensor Hall yang diam tanpa sinyal biasanya dipicu air gap terlalu jauh, magnet terpasang terbalik kutubnya (untuk unipolar), atau daya suplai hilang. Pada sensor gear-tooth, serpihan besi yang menempel di muka sensor membuat medan magnet rata sehingga pulsa mati.</p>
  <h4>Definisi &amp; notasi</h4><p>Uji fungsi sensor Hall digital dilakukan dengan memantau perubahan tegangan output saat magnet uji didekatkan langsung (Fraden, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek urut: 1. Suplai Vcc-GND; 2. Kebersihan muka dari geram besi; 3. Jarak air gap; 4. Orientasi kutub magnet.</p>
  <h4>Contoh &amp; latihan</h4><p>Setelah penggantian bantalan roda, sensor ABS Hall gagal membaca karena celah udara tidak sengaja melebar dari 1,0 mm menjadi 3,5 mm. Latihan: sebutkan dampak menempelnya serbuk besi halus di ujung sensor gear-tooth.</p>
  <h4>Batas Cakupan</h4><p>Diagnostik cepat sensor magnetik.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mencoba menguji sensor Hall memakai obeng logam non-magnetik tanpa magnet penguji.</p>
  </details>
  <details>
  <summary><h3>D. Penggunaan Osiloskop Ringkas untuk Cek Kualitas Sinyal Pulsa</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengenali gelombang persegi bersih vs gelombang terdistorsi derau atau tepi melengkung pada kabel panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali gelombang persegi bersih vs gelombang terdistorsi derau atau tepi melengkung pada kabel panjang.</p>
  <h4>Poin bahasan</h4><p>Multimeter hanya membaca rata-rata tegangan sehingga sering melewatkan derau <em>spike</em> atau tepi pulsa tumpul. Osiloskop portabel langsung memperlihatkan apakah kanal A dan B berbeda fasa tepat 90° serta bebas pantulan (<em>ringing</em>).</p>
  <h4>Definisi &amp; notasi</h4><p>Verifikasi bentuk gelombang langsung di terminal input PLC memastikan keutuhan sinyal melewati seluruh panjang kabel (Alciatore &amp; Histand, 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gelombang sehat: kotak tegas, amplitudo penuh, beda fasa A–B 90° ±20°, tanpa lonjakan spike tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Tampilan osiloskop mengungkap adanya lonjakan noise 8 V setiap kali relai rem bekerja yang memicu hitungan ganda pada input TTL encoder. Latihan: sebutkan satu tindakan kabel untuk meredam lonjakan tersebut.</p>
  <h4>Batas Cakupan</h4><p>Teknik pemeriksaan lanjutan lapangan.</p>
  <h4>Keterkaitan</h4><p>Menunjang pemecahan masalah EMI Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan multimeter mode DC biasa untuk menilai apakah pulsa 100 kHz encoder sehat.</p>
  </details>
  <details>
  <summary><h3>E. Verifikasi Berkala dan Pencatatan Logbook Akurasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyusun jadwal inspeksi sederhana (baterai multi-turn, kekencangan kopling, kebersihan optik) agar mesin tetap akurat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun jadwal inspeksi sederhana (baterai multi-turn, kekencangan kopling, kebersihan optik) agar mesin tetap akurat.</p>
  <h4>Poin bahasan</h4><p>Lakukan pemeriksaan tahunan menggunakan alat bantu acuan (kaliper, gauge block, atau micrometer) untuk memverifikasi repeatability dan linearitas sensor posisi kritis. Catat penggantian baterai encoder multi-turn serta pembersihan serbuk logam.</p>
  <h4>Definisi &amp; notasi</h4><p>Verifikasi berkala mencegah produksi massal barang cacat akibat drift posisi yang tidak disadari (Doebelin, 2003).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jadwal minimal: Cek visual/geram (bulanan); Uji return-to-zero &amp; ganti baterai (tahunan/sesuai peringatan).</p>
  <h4>Contoh &amp; latihan</h4><p>Catatan logbook mengingatkan teknisi mengganti baterai encoder absolut di tiga sumbu utama setiap 18 bulan saat jeda libur produksi. Latihan: sebutkan dua gejala awal yang menuntut kalibrasi ulang sensor posisi sebelum waktunya.</p>
  <h4>Batas Cakupan</h4><p>Pemeliharaan preventif dasar.</p>
  <h4>Keterkaitan</h4><p>Menutup siklus operasional sebelum studi kasus Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan peringatan baterai encoder lemah hingga seluruh posisi nol mesin hilang saat libur panjang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Studi Kasus Terpadu: Pemilihan Sensor Posisi Mesin Nyata</h2></summary>
<p><strong>Catatan:</strong> Bab ini mempraktikkan pemilihan lengkap sensor posisi linier dan rotasi pada tiga skenario mesin industri.</p>
  <details>
  <summary><h3>A. Kasus A: Umpan Balik Silinder Hidrolik Press 600 mm</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memilih sensor absolut tahan tekanan tinggi dan getaran berat untuk mengendalikan gerak turun-naik ram press.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih sensor absolut tahan tekanan tinggi dan getaran berat untuk mengendalikan gerak turun-naik ram press.</p>
  <h4>Poin bahasan</h4><p>Kebutuhan: langkah 600 mm, akurasi ≤ ±0,1 mm, tekanan hidrolik 210 bar, tanpa homing saat listrik mati, tahan oli. Pilihan ideal: <strong>magnetostrictive rod-style</strong> tertanam di dalam batang silinder (atau profile-style di sisi luar jika silinder lama tanpa lubang bor).</p>
  <h4>Definisi &amp; notasi</h4><p>Output dipilih 4–20 mA atau SSI/IO-Link tergantung kebutuhan kontrol presisi kecepatan ram (Bentley, 2005).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kandidat gugur: Potensiometer (cepat aus &amp; rentan oli), Kapasitif (rentang terlalu pendek), LVDT (terlalu panjang &amp; mahal).</p>
  <h4>Contoh &amp; latihan</h4><p>Sensor magnetostrictive 600 mm dengan linearitas ±0,02% FS menghasilkan kesalahan maksimum hanya ±0,12 mm dan aman bekerja bertahun-tahun di lingkungan oli panas. Latihan: komponen apa yang wajib diperiksa saat memesan ruang pemasangan panjang total tipe rod-style?</p>
  <h4>Batas Cakupan</h4><p>Studi kasus langkah menengah-panjang berat.</p>
  <h4>Keterkaitan</h4><p>Mempraktikkan Bab 6, Bab 12, dan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Memasang tipe profile-style di posisi lintasan forklift tanpa pelindung mekanis.</p>
  </details>
  <details>
  <summary><h3>B. Kasus B: Umpan Balik Poros Motor Servo Konveyor Presisi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memilih encoder untuk sinkronisasi kecepatan dan posisi meja konveyor sepanjang 10 m pada 2.400 RPM.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih encoder untuk sinkronisasi kecepatan dan posisi meja konveyor sepanjang 10 m pada 2.400 RPM.</p>
  <h4>Poin bahasan</h4><p>Kebutuhan: motor 2.400 RPM, kontrol servo presisi tanpa kehilangan posisi, lingkungan berdebu kayu sedang, kabel menuju kabinet 15 m. Pilihan tepat: <strong>encoder magnetik RS-422 diferensial</strong> (atau absolut multi-turn jika dilarang homing pasca-mati listrik) ber-rating IP65.</p>
  <h4>Definisi &amp; notasi</h4><p>Sinyal diferensial RS-422 membatalkan derau mode bersama pada jarak kabel menengah-panjang dengan laju pulsa tinggi (Alciatore &amp; Histand, 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek: kopling fleksibel bellow, kabel drag chain twisted-shielded, ground satu sisi di kabinet.</p>
  <h4>Contoh &amp; latihan</h4><p>Pemilihan encoder magnetik tersegel menghindari gangguan debu kayu halus yang sebelumnya sering menutupi piringan optik kaca. Latihan: hitung frekuensi pulsa puncak (Hz) jika resolusi dipilih 2.000 PPR pada 2.400 RPM.</p>
  <h4>Batas Cakupan</h4><p>Studi kasus sumbu rotasi motor.</p>
  <h4>Keterkaitan</h4><p>Mempraktikkan Bab 8, Bab 9, dan Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Memakai encoder keluaran open-collector biasa untuk jarak kabel 15 m di dekat inverter VFD.</p>
  </details>
  <details>
  <summary><h3>C. Kasus C: Pengukuran Tebal Pelat Logam Berjalan Cepat</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menentukan sensor non-kontak beresolusi mikrometer pada jalur penggulungan lembaran aluminium berkecepatan tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan sensor non-kontak beresolusi mikrometer pada jalur penggulungan lembaran aluminium berkecepatan tinggi.</p>
  <h4>Poin bahasan</h4><p>Kebutuhan: non-kontak, resolusi ≤ 5 µm, target aluminium bergerak 3 m/s, terdapat sedikit kabut pelumas dingin, jarak celah ~2 mm. Pilihan paling andal: <strong>sepasang sensor eddy current</strong> berseberangan (atas dan bawah) yang dikalibrasi khusus untuk aluminium.</p>
  <h4>Definisi &amp; notasi</h4><p>Pengukuran selisih jarak dari dua sensor berseberangan meniadakan pengaruh getaran naik-turun lembaran (<em>pass-line variation</em>) (Fraden, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tebal aktual t = D_tetap − (d_atas + d_bawah).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika jarak tetap antar probe adalah 10,00 mm, pembacaan probe atas 3,20 mm dan bawah 3,30 mm menghasilkan tebal lembaran 3,50 mm walau pelat bergetar sedikit naik-turun. Latihan: mengapa sensor kapasitif kurang disarankan pada jalur yang penuh kabut pelumas dingin ini?</p>
  <h4>Batas Cakupan</h4><p>Studi kasus pengukuran jarak mikro non-kontak.</p>
  <h4>Keterkaitan</h4><p>Mempraktikkan Bab 4 dan Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Hanya memakai satu sensor di atas lembaran tanpa memeriksa kerataan meja tumpuan bawah.</p>
  </details>
  <details>
  <summary><h3>D. Analisis Integrasi Sinyal dan Proteksi di Kabinet Panel</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyusun aturan penataan terminal blok, sekering daya sensor, dan perutean kabel sebelum commissioning.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun aturan penataan terminal blok, sekering daya sensor, dan perutean kabel sebelum commissioning.</p>
  <h4>Poin bahasan</h4><p>Seluruh catu daya sensor 24 VDC dipisahkan jalurnya dari beban induktif solenoid. Kabel analog dan RS-422 melewati kanal (<em>duct</em>) terpisah dari kabel motor 380 VAC, serta diberi label ferrule identik dengan gambar skematik.</p>
  <h4>Definisi &amp; notasi</h4><p>Disiplin pengawatan panel menurunkan risiko noise misterius yang memakan waktu berhari-hari saat start-up (Doebelin, 2003).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek panel: PSU 24 VDC stabil, proteksi sekering cabang sensor, shield ground satu sisi, label lengkap.</p>
  <h4>Contoh &amp; latihan</h4><p>Pemisahan fisik duct sinyal dan daya membuat nilai pembacaan 4–20 mA magnetostrictive stabil dalam ±0,02 mm tanpa fluktuasi ketika motor pompa utama hidup-mati. Latihan: sebutkan dampak menyambung kabel shield ke rangka logam mesin ber-inverter VFD.</p>
  <h4>Batas Cakupan</h4><p>Integrasi akhir tingkat panel.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 11 dengan Buku 41.</p>
  <h4>Kesalahan umum</h4><p>Menumpuk kabel sensor mikro mV/LVDT bersama kabel daya motor di satu lubang gland panel.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi Kinerja Pasca-Instalasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memverifikasi ketepatan, repeatability, dan stabilitas suhu selama 2 minggu operasi produksi awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi ketepatan, repeatability, dan stabilitas suhu selama 2 minggu operasi produksi awal.</p>
  <h4>Poin bahasan</h4><p>Setelah start-up, catat nilai <em>return-to-zero</em>, nilai noise saat diam (standar deviasi pembacaan), dan kestabilan saat mesin mencapai temperatur operasi penuh (siang hari). Arsipkan hasil tersebut sebagai data acuan (<em>baseline</em>) perawatan.</p>
  <h4>Definisi &amp; notasi</h4><p>Evaluasi pasca-instalasi membuktikan secara kuantitatif bahwa sensor memenuhi spesifikasi desain awal (Bentley, 2005).</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist lulus: 1. Linearitas 3 titik sesuai; 2. Repeatability kurang dari toleransi/4; 3. Bebas drift panas; 4. Bebas trip EMI.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji 20 kali pengulangan pada Kasus A membuktikan sebaran posisi ram hanya ±0,03 mm — melampaui target ±0,1 mm dengan margin lebar. Latihan: sebutkan dua tanda awal bila ada masalah penyelarasan mekanis saat uji produksi awal.</p>
  <h4>Batas Cakupan</h4><p>Penutup studi kasus terpadu.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan pembahasan Buku 41.</p>
  <h4>Kesalahan umum</h4><p>Menutup proyek tanpa melakukan uji kestabilan setelah mesin panas penuh.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Teknologi Pendukung dan Tren Sensor Posisi Modern</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas perkembangan singkat sensor pintar terintegrasi, diagnosa mandiri, dan perannya dalam otomasi cerdas.</p>
  <details>
  <summary><h3>A. Sensor Pintar (Smart Sensor) dan Diagnostik Mandiri</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengenali fitur pemantauan suhu internal, kekuatan sinyal, dan jam kerja pada sensor posisi generasi baru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali fitur pemantauan suhu internal, kekuatan sinyal, dan jam kerja pada sensor posisi generasi baru.</p>
  <h4>Poin bahasan</h4><p>Sensor modern dilengkapi mikrokontroler kecil di dalam bodi yang mampu memantau kesehatan dirinya sendiri — seperti memberi peringatan awal bila kekuatan sinyal optik melemah akibat debu, suhu internal naik, atau konektor mulai longgar.</p>
  <h4>Definisi &amp; notasi</h4><p>Diagnostik mandiri mengubah perawatan sensor dari reaktif (tunggu mati) menjadi prediktif sebelum merusak produksi (Fraden, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Output tambahan via IO-Link/fieldbus: suhu chip, indikator kotor, status batas langkah, log jam kerja.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah encoder pintar mengirim peringatan dini &#x27;kualitas sinyal turun 20%&#x27; sehingga teknisi membersihkannya saat jadwal libur sebelum mesin sempat berhenti mendadak. Latihan: sebutkan satu keuntungan operasional dari sensor yang menyimpan parameter konfigurasi di PLC master.</p>
  <h4>Batas Cakupan</h4><p>Pengenalan tren sensor cerdas.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ke Buku 24 (IIoT).</p>
  <h4>Kesalahan umum</h4><p>Membeli sensor IO-Link modern tetapi hanya memakainya sebagai output biner ON/OFF biasa tanpa membaca data diagnostiknya.</p>
  </details>
  <details>
  <summary><h3>B. Sensor Sudut TMR/GMR (Magnetoresistif) Alternatif Hall</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memahami peningkatan sensitivitas dan akurasi sensor magnetoresistif dibanding IC Hall tradisional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami peningkatan sensitivitas dan akurasi sensor magnetoresistif dibanding IC Hall tradisional.</p>
  <h4>Poin bahasan</h4><p>Sensor <em>Giant Magnetoresistance</em> (GMR) dan <em>Tunneling Magnetoresistance</em> (TMR) mengubah resistansinya jauh lebih tajam terhadap arah medan magnet dibanding efek Hall. Hal ini memberikan resolusi sudut sangat tinggi dengan konsumsi daya sangat kecil.</p>
  <h4>Definisi &amp; notasi</h4><p>Teknologi TMR/GMR banyak menggantikan potensiometer dan encoder optik pada perangkat bertenaga baterai serta robot kompak (Bentley, 2005).</p>
  <h4>Rumus &amp; prosedur</h4><p>Keunggulan: resolusi tinggi, tahan kotoran, konsumsi daya rendah; Cocok: encoder magnetik presisi &amp; robot portabel.</p>
  <h4>Contoh &amp; latihan</h4><p>Encoder magnetik modern berbasis TMR kini mampu mendekati resolusi encoder optik menengah sambil tetap tahan getaran berat dan kabut oli. Latihan: mengapa konsumsi daya rendah penting bagi sensor posisi pada robot otonom berbaterai?</p>
  <h4>Batas Cakupan</h4><p>Wawasan singkat teknologi masa depan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pembahasan Hall Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengira semua sensor magnetik pasti berjenis IC efek Hall sederhana.</p>
  </details>
  <details>
  <summary><h3>C. Pembandingan Posisi Multi-Sumbu dengan Sensor Redundan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengenal konsep dua sensor paralel (dual-channel) untuk memastikan keandalan fungsi keselamatan gerak mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenal konsep dua sensor paralel (dual-channel) untuk memastikan keandalan fungsi keselamatan gerak mesin.</p>
  <h4>Poin bahasan</h4><p>Pada sumbu mesin berbahaya (seperti mesin press berat, lift, atau kemudi kendaraan), satu sensor tunggal yang rusak bisa membahayakan nyawa. Penggunaan dua sensor independen (mis. dua Hall atau dua encoder) memungkinkan kontroler mendeteksi selisih bacaan seketika.</p>
  <h4>Definisi &amp; notasi</h4><p>Redundansi heterogen (dua teknologi berbeda) menurunkan risiko kegagalan sebab bersama (<em>common cause failure</em>) (Doebelin, 2003).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek silang: bila |x_1 − x_2| lebih dari ambang batas → hentikan sistem ke mode aman dan picu alarm.</p>
  <h4>Contoh &amp; latihan</h4><p>Pedal gas elektronik mobil memakai sepasang sensor Hall dengan kurva naik dan turun berlawanan sehingga kabel putus atau hubung singkat langsung terdeteksi oleh komputer mesin. Latihan: sebutkan mengapa dua sensor berbeda teknologi lebih aman daripada dua sensor identik.</p>
  <h4>Batas Cakupan</h4><p>Pengantar konsep keandalan posisi; standar keselamatan fungsional penuh ada di Buku 22 &amp; 34.</p>
  <h4>Keterkaitan</h4><p>Melengkapi batas keselamatan seri.</p>
  <h4>Kesalahan umum</h4><p>Menyambung kedua saluran sensor redundan ke satu konektor kabel tunggal yang rentan terputus bersamaan.</p>
  </details>
  <details>
  <summary><h3>D. Miniaturisasi dan Integrasi pada Aktuator Cerdas</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Melihat arah penggabungan sensor posisi langsung ke dalam badan motor, silinder, dan sendi robot.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melihat arah penggabungan sensor posisi langsung ke dalam badan motor, silinder, dan sendi robot.</p>
  <h4>Poin bahasan</h4><p>Batas antara aktuator dan sensor makin menipis: motor stepper/servo modern sudah menyatu dengan encoder di belakangnya, dan silinder pneumatik/elektrik hadir dengan strip pengukur posisi terintegrasi langsung di alur barelnya.</p>
  <h4>Definisi &amp; notasi</h4><p>Integrasi sensor-aktuator (<em>smart actuator</em>) merampingkan ukuran mesin, menghemat kabel, dan mempercepat waktu perakitan OEM (Alciatore &amp; Histand, 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dampak: lebih sedikit braket luar, lebih tahan misalignment, siap pakai (<em>plug-and-play</em>).</p>
  <h4>Contoh &amp; latihan</h4><p>Sendi robot kolaboratif modern menyatukan motor, gearbox, dual encoder, dan sensor torsi ke dalam satu silinder logam tertutup. Latihan: sebutkan satu tantangan perawatan jika seluruh sensor sudah menyatu tertutup di dalam unit aktuator.</p>
  <h4>Batas Cakupan</h4><p>Gambaran arah desain mekatronika.</p>
  <h4>Keterkaitan</h4><p>Jembatan ke Buku 25 dan sistem mekatronika lanjutan.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kemudahan ketersediaan suku cadang saat memilih unit terintegrasi penuh eksklusif.</p>
  </details>
  <details>
  <summary><h3>E. Peran Data Posisi dalam Pemantauan Getaran dan Kualitas</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memahami nilai tambahan data perpindahan dalam mendeteksi keausan mekanis dan variasi dimensi produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami nilai tambahan data perpindahan dalam mendeteksi keausan mekanis dan variasi dimensi produk.</p>
  <h4>Poin bahasan</h4><p>Grafik posisi aktual terhadap waktu (selisih antara posisi target dan posisi nyata / <em>following error</em>) mengungkap peningkatan gesekan rel, kelonggaran kopling, atau keausan ulir jauh sebelum produk gagal uji mutu.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemantauan <em>following error</em> pada servo drive menjadi indikator kesehatan mekanis gratis tanpa memasang sensor tambahan (Bentley, 2005).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kenaikan tren following error → curigai gesekan rel kering, beban berat, atau backlash membesar.</p>
  <h4>Contoh &amp; latihan</h4><p>Tim perawatan melihat following error sumbu Z naik 30% selama dua bulan lalu menemukan pelumasan mur bola (<em>ballscrew</em>) kering sebelum sempat macet total. Latihan: sebutkan dua parameter lain dari encoder yang membantu pemeliharaan prediktif.</p>
  <h4>Batas Cakupan</h4><p>Integrasi nilai tambah data sensor posisi.</p>
  <h4>Keterkaitan</h4><p>Terhubung dengan Buku 24 (Monitoring Kondisi).</p>
  <h4>Kesalahan umum</h4><p>Membuang data error posisi internal servo drive tanpa pernah memantau trennya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Sintesis Pengukuran Posisi dan Batas Cakupan Seri</h2></summary>
<p><strong>Catatan:</strong> Bab penutup merangkum kerangka pemilihan sensor posisi/perpindahan dan memetakan batas rujukan ke buku serta bidang terkait.</p>
  <details>
  <summary><h3>A. Sepuluh Aturan Praktis Pemilihan Sensor Posisi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyusun checklist keputusan ringkas sebelum memilih antara kontak, induktif, magnetostrictive, Hall, encoder, atau optik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun checklist keputusan ringkas sebelum memilih antara kontak, induktif, magnetostrictive, Hall, encoder, atau optik.</p>
  <h4>Poin bahasan</h4><p>Pilih non-kontak untuk siklus jutaan kali, cek kebutuhan absolut vs inkremental, sesuaikan resolusi terhadap toleransi (maks 1/4–1/10), lindungi dari misalignment/EMI, pisahkan jalur kabel daya, dan siapkan akses ganti cepat M12.</p>
  <h4>Definisi &amp; notasi</h4><p>Kesesuaian lingkungan mekanis dan elektrikal menentukan keawetan nyata sensor posisi di pabrik (Fraden, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pola cepat: Jarak, Target, Akurasi, Lingkungan, Memori (absolut/inkremental), Antarmuka.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengecek enam faktor tersebut pada lembar catatan satu halaman langsung mencegah kesalahan klasik seperti membeli encoder optik terbuka untuk lingkungan basah. Latihan: sebutkan faktor mana yang paling sering terlupakan pada pemilihan sensor kecepatan putar.</p>
  <h4>Batas Cakupan</h4><p>Sintesis seluruh Buku 41.</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan teknis Bab 1 hingga Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Memilih sensor hanya berdasarkan kebiasaan lama tanpa mengecek alternatif non-kontak yang lebih awet.</p>
  </details>
  <details>
  <summary><h3>B. Keterkaitan dengan Navigasi Robot (Buku 32)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menegaskan pemisahan antara prinsip dan pemilihan sensor (Buku 41) dengan penerapannya pada persepsi/navigasi robot.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menegaskan pemisahan antara prinsip dan pemilihan sensor (Buku 41) dengan penerapannya pada persepsi/navigasi robot.</p>
  <h4>Poin bahasan</h4><p>Buku 41 membahas fisika kerja, resolusi, antarmuka, dan aturan pemasangan LVDT, encoder, dan sensor Hall. Penggunaan encoder roda untuk odometri, estimasi pose, dan navigasi otonom robot mobile dibahas khusus pada Buku 32 (Kontrol Mekatronika dan Robotika).</p>
  <h4>Definisi &amp; notasi</h4><p>Pemisahan cakupan mencegah tumpang tindih antara instrumentasi sensor umum dan algoritma lokalisasi robot (Doebelin, 2003).</p>
  <h4>Rumus &amp; prosedur</h4><p>Peta rujukan: Buku 41 (Prinsip &amp; seleksi sensor) → Buku 32 (Persepsi &amp; navigasi robot).</p>
  <h4>Contoh &amp; latihan</h4><p>Setelah memahami cara menghitung resolusi PPR/4× di Buku 41, pembaca dapat langsung menerapkannya pada persamaan odometri roda di Buku 32. Latihan: sebutkan alasan mengapa odometri encoder saja belum cukup akurat untuk navigasi jarak jauh robot mobile.</p>
  <h4>Batas Cakupan</h4><p>Batas cakupan lintas buku dalam cabang.</p>
  <h4>Keterkaitan</h4><p>Selaras penuh dengan Batas Cakupan awal buku.</p>
  <h4>Kesalahan umum</h4><p>Mencari algoritma SLAM atau filter Kalman odometri di dalam buku pengantar prinsip sensor.</p>
  </details>
  <details>
  <summary><h3>C. Batas terhadap Elektronika Antarmuka Detail (Bidang 04)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memahami pemisahan antara pemahaman antarmuka tingkat sistem dan perancangan rangkaian elektronik internal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami pemisahan antara pemahaman antarmuka tingkat sistem dan perancangan rangkaian elektronik internal.</p>
  <h4>Poin bahasan</h4><p>Buku ini membahas pemilihan level sinyal (0–10 V, 4–20 mA, HTL, RS-422, SSI) dari sudut pandang integrasi mesin. Perancangan sirkuit op-amp demodulator LVDT, rangkaian Schmitt trigger, penguat sinyal Hall, atau PCB penghitung encoder dibahas di Bidang 04 Kelistrikan.</p>
  <h4>Definisi &amp; notasi</h4><p>Fokus rekayasa aplikasi menjaga pembahasan tetap praktis bagi insinyur mesin dan mekatronika (Alciatore &amp; Histand, 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Buku 41 = Pemilihan &amp; integrasi sistem; Bidang 04 = Rancangan sirkuit elektronik komponen.</p>
  <h4>Contoh &amp; latihan</h4><p>Insinyur mesin cukup memastikan kesesuaian sinyal RS-422 5 V antara encoder dan drive tanpa harus merancang ulang chip penerima diferensialnya. Latihan: sebutkan dua spesifikasi kelistrikan antarmuka yang wajib cocok saat memasang encoder ke PLC.</p>
  <h4>Batas Cakupan</h4><p>Batas cakupan lintas bidang.</p>
  <h4>Keterkaitan</h4><p>Selaras dengan Batas Cakupan awal buku.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan perancangan PCB ADC dengan pemilihan mekanis sensor.</p>
  </details>
  <details>
  <summary><h3>D. Batas terhadap Metrologi Dimensi Laboratorium</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membedakan sensor posisi kontrol mesin industri dari instrumen ukur dimensi presisi nanometer laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan sensor posisi kontrol mesin industri dari instrumen ukur dimensi presisi nanometer laboratorium.</p>
  <h4>Poin bahasan</h4><p>Pengukuran dimensi kelas laboratorium (interferometer laser, mesin CMM, kalibrasi blok ukur primer) beserta perhitungan ketidakpastian penuh berada pada rumpun Metrologi dan Inspeksi Teknik di Teknik Produksi dan Manufaktur.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap kelas ketelitian menuntut prosedur kendali lingkungan (suhu 20 ± 0,5 °C, isolasi getaran) yang berbeda (Bentley, 2005).</p>
  <h4>Rumus &amp; prosedur</h4><p>Buku 41 = Sensor otomasi &amp; kontrol mesin; Metrologi Industri = Inspeksi dimensi laboratorium &amp; kalibrasi primer.</p>
  <h4>Contoh &amp; latihan</h4><p>Mesin frais menggunakan linear scale untuk mengontrol gerak pahat, sedangkan produk jadi diperiksa ketepatan akhirnya dengan CMM di ruang suhu terkontrol. Latihan: mengapa sensor induktif biasa tidak cocok dipakai sebagai standar kalibrasi blok ukur?</p>
  <h4>Batas Cakupan</h4><p>Penjelasan batas cakupan disiplin.</p>
  <h4>Keterkaitan</h4><p>Jembatan ke Buku 42 (Gaya, Torsi, dan Beban).</p>
  <h4>Kesalahan umum</h4><p>Mengira semua sensor beresolusi mikrometer otomatis berstatus alat ukur kalibrasi laboratorium.</p>
  </details>
  <details>
  <summary><h3>E. Jembatan ke Buku 42 dan Evaluasi Akhir Mandiri</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menutup modul posisi dan menyiapkan pembaca melangkah ke pengukuran gaya, torsi, dan beban (load cell).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menutup modul posisi dan menyiapkan pembaca melangkah ke pengukuran gaya, torsi, dan beban (load cell).</p>
  <h4>Poin bahasan</h4><p>Setelah aliran (Buku 40) dan posisi/perpindahan (Buku 41), langkah berikutnya dalam kelompok Sensor dan Aktuator adalah gaya, torsi, dan beban berbasis <em>strain gauge</em> dan jembatan Wheatstone (Buku 42). Lakukan satu latihan akhir membedah pilihan sensor posisi untuk mesin di lingkungan Anda.</p>
  <h4>Definisi &amp; notasi</h4><p>Evaluasi mandiri berbasis kasus nyata mengukuhkan kemampuan integrasi spesifikasi lintas bab (Fraden, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tugas akhir: pilih 1 sumbu mesin (linier/rotasi) → tentukan jenis sensor, resolusi, antarmuka, rating IP, dan uji return-to-zero.</p>
  <h4>Contoh &amp; latihan</h4><p>Menyelesaikan latihan satu halaman ini mempersiapkan Anda merancang umpan balik posisi lengkap sekaligus melangkah mantap ke Buku 42. Latihan: sebutkan satu perbedaan utama antara besaran posisi (Buku 41) dan besaran gaya/beban (Buku 42) dalam kontrol mesin.</p>
  <h4>Batas Cakupan</h4><p>Penutup evaluasi mandiri Buku 41.</p>
  <h4>Keterkaitan</h4><p>Jembatan langsung ke Buku 42.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan uji fungsi return-to-zero saat memverifikasi instalasi sumbu baru.</p>
  </details>
</details>
