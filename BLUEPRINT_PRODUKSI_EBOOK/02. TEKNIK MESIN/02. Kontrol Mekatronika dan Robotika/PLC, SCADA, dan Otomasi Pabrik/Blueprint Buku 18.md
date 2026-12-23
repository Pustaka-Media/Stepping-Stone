<h1>POU dan Function Block: Organisasi Program PLC yang Modular</h1>

<p><strong>Bidang:</strong> 02. TEKNIK MESIN<br>
<strong>Cabang:</strong> 02. Kontrol Mekatronika dan Robotika<br>
<strong>Rumpun:</strong> PLC, SCADA, dan Otomasi Pabrik<br>
<strong>Buku:</strong> 18</p>

<h2>Daftar Bab Buku 18</h2>

<p><strong>Batas Cakupan:</strong> Program organization unit (POU): program, function block (FB), function; instansiasi FB dan pemakaian ulang kode; standar penamaan variabel dan komentar; task dan prioritas; struktur data (UDT/DUT); dokumentasi kode (komentar, cross-reference); prinsip modularitas dan keterujian; kontrol versi dan backup proyek tingkat pengantar. <strong>TIDAK</strong> membahas manajemen proyek perangkat lunak skala besar atau manajemen perubahan dokumen desain (rumpun Metodologi Perancangan Produk).</p>

<p><strong>Rujukan Standar dan Buku Teks Utama:</strong><br>
1. IEC 61131-3:2025 (ed. ke-4.0), <em>Programmable controllers - Part 3: Programming languages</em> (menggantikan ed. ke-3.0 2013).<br>
2. PLCopen Coding Guidelines v1.0 &amp; PLCopen Logic / TC6 XML.<br>
3. John, K.-H., &amp; Tiegelkamp, M. (2010). <em>IEC 61131-3: Programming Industrial Automation Systems</em> (ed. ke-2). Springer.<br>
4. Petruzella, F. D. (2023). <em>Programmable Logic Controllers</em> (ed. ke-6). McGraw-Hill LLC.<br>
5. Bolton, W. (2015). <em>Programmable Logic Controllers</em> (ed. ke-6). Newnes / Elsevier.</p>

<details>
<summary><h2>Bab 1: Arsitektur Software Model IEC 61131-3</h2></summary>
<p><strong>Catatan:</strong> Memahami hierarki Configuration, Resource, Task, dan Program Organization Unit (POU) sebagai peta besar organisasi proyek PLC modern.</p>
  <details>
  <summary><h3>A. Hierarki Configuration, Resource, dan Task</h3></summary>
  <p><strong>Catatan:</strong> Struktur tingkat atas pembungkus perangkat keras dan jadwal eksekusi CPU PLC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan arsitektur proyek PLC multi-task sesuai model perangkat lunak IEC 61131-3.</p>
  <h4>Poin bahasan</h4><p>Configuration (seluruh sistem kontrol); Resource (satu CPU); Task (jadwal pemicu eksekusi).</p>
  <h4>Definisi &amp; notasi</h4><p>Satu Configuration memuat satu atau lebih Resource, masing-masing mengelola banyak Task.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi jumlah CPU fisik (Resource), lalu bagi logika ke beberapa Task berdasarkan kebutuhan waktu respons.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 1 mesin pengemasan memiliki 1 Configuration, 1 Resource CPU, dan 2 Task (cepat 5 ms untuk servo/sensor, lambat 50 ms untuk alarm/HMI). Latihan: elemen mana yang mewakili satu CPU fisik? (kunci: Resource).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas arsitektur multi-rack jaringan SCADA penuh.</p>
  <h4>Keterkaitan</h4><p>Membuka kerangka besar Buku 18. Sumber: IEC 61131-3:2025 &amp; John &amp; Tiegelkamp (2010), ed. ke-2, Bab 3.</p>
  </details>
  <details>
  <summary><h3>B. Tiga Jenis POU: PROGRAM, FUNCTION_BLOCK, dan FUNCTION</h3></summary>
  <p><strong>Catatan:</strong> Gambaran menyeluruh tiga blok penyusun kode PLC menurut standar internasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih jenis POU tepat untuk tugas tanpa memori, ber-memori, dan orkestrasi utama.</p>
  <h4>Poin bahasan</h4><p>FUNCTION (FC, tanpa memori internal); FUNCTION_BLOCK (FB, ber-memori/instance); PROGRAM (PRG, puncak hierarki).</p>
  <h4>Definisi &amp; notasi</h4><p>POU = Program Organization Unit, satuan kode terkecil yang dapat dikompilasi dan diuji terpisah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pakai FC untuk rumus murni, FB untuk kontrol perangkat berstatus (motor/katup), dan PRG untuk merangkai panggilan blok-blok tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: scaling 4-20 mA cukup memakai FC; kontrol motor ber-interlock wajib memakai FB. Latihan: jenis POU mana yang menyimpan nilai timer antar siklus scan? (kunci: FUNCTION_BLOCK atau PROGRAM).</p>
  <h4>Batas Cakupan</h4><p>Detail masing-masing dibahas terpisah di Bab 2-4.</p>
  <h4>Keterkaitan</h4><p>Peta konsep inti Bab 2-4. Sumber: IEC 61131-3:2025.</p>
  </details>
  <details>
  <summary><h3>C. Mengapa Program Monolitik Satu File Sulit Dirawat</h3></summary>
  <p><strong>Catatan:</strong> Perbandingan langsung program ratusan rung tunggal melawan arsitektur modular.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali gejala kerapuhan kode (spaghetti ladder) pada proyek otomasi industri.</p>
  <h4>Poin bahasan</h4><p>Indikator bahaya: duplikasi copy-paste, variabel global tak terkendali, dan efek samping tersembunyi.</p>
  <h4>Definisi &amp; notasi</h4><p>Modularitas = memecah sistem besar menjadi blok kecil dengan antarmuka jelas dan satu tanggung jawab.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung berapa kali logika motor identik diulang; bila muncul 3 kali atau lebih, ubah menjadi satu FB teruji.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pabrik dengan 16 pompa identik jika di-copy-paste butuh 16 perbaikan manual saat ada bug; dengan 1 FB cukup ubah 1 kali. Latihan: berapa kali logika perlu diubah pada arsitektur FB? (kunci: tepat 1 kali di definisi FB).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas manajemen proyek Agile skala perusahaan.</p>
  <h4>Keterkaitan</h4><p>Alasan utama modularitas Buku 18. Sumber: PLCopen Coding Guidelines v1.0.</p>
  </details>
  <details>
  <summary><h3>D. Menghubungkan POU ke Task Periodic dan Cyclic</h3></summary>
  <p><strong>Catatan:</strong> Prinsip penjadwalan eksekusi program utama agar beban CPU tetap seimbang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung margin waktu eksekusi CPU terhadap interval task periodik.</p>
  <h4>Poin bahasan</h4><p>Utilisasi task U = (T_exec / T_interval) * 100%; batas aman umumnya di bawah 70%.</p>
  <h4>Definisi &amp; notasi</h4><p>Task cyclic berjalan kontinu; task periodic berjalan tepat tiap selang waktu tetap.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur waktu eksekusi terburuk setiap task lalu pastikan U tidak melampaui 70%.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: task 20 ms yang memakan waktu 6 ms memiliki utilisasi 30% (sehat). Latihan: apakah task 10 ms dengan eksekusi 9,5 ms aman? (kunci: tidak, margin hanya 5% rawan watchdog overrun).</p>
  <h4>Batas Cakupan</h4><p>Detail prioritas dan preemption dibahas khusus pada Bab 7.</p>
  <h4>Keterkaitan</h4><p>Prasyarat manajemen waktu eksekusi Bab 7. Sumber: John &amp; Tiegelkamp (2010), ed. ke-2, Bab 3.</p>
  </details>
  <details>
  <summary><h3>E. Pemisahan Antara Logika Kontrol dan Bahasa Pemrograman</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bahwa arsitektur POU bekerja seragam lintas LD, FBD, dan ST.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun blok modular yang dapat dipanggil lintas bahasa tanpa mengubah antarmuka.</p>
  <h4>Poin bahasan</h4><p>Kontrak antarmuka POU tidak bergantung pada bahasa isi di dalamnya.</p>
  <h4>Definisi &amp; notasi</h4><p>Seluruh bahasa IEC 61131-3 dapat saling memanggil POU satu sama lain dalam satu proyek.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rancang antarmuka parameter yang bersih sebelum menentukan bahasa implementasi internal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: FB_Motor yang ditulis dalam ST dapat dipanggil sebagai kotak grafis di LD. Latihan: apa yang tetap tidak berubah jika isi internal FC diganti dari LD ke ST? (kunci: daftar parameter VAR_INPUT dan VAR_OUTPUT).</p>
  <h4>Batas Cakupan</h4><p>Tidak mengajarkan sintaks ST/FBD/SFC (materi Buku 16).</p>
  <h4>Keterkaitan</h4><p>Jembatan lintas Buku 15-16. Sumber: IEC 61131-3:2025.</p>
  </details>
</details>
<details>
<summary><h2>Bab 2: FUNCTION (FC): Blok Logika Murni Tanpa Memori</h2></summary>
<p><strong>Catatan:</strong> Merancang dan memanggil fungsi deterministik murni untuk perhitungan, konversi satuan, dan pengecekan batas.</p>
  <details>
  <summary><h3>A. Sifat Stateless pada FUNCTION: Input Sama Selalu Output Sama</h3></summary>
  <p><strong>Catatan:</strong> Definisi ketat fungsi murni menurut IEC 61131-3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan tidak ada variabel statis atau akses variabel global tersembunyi di dalam FC.</p>
  <h4>Poin bahasan</h4><p>FUNCTION tidak memiliki memori instans; variabel lokal VAR hilang setelah eksekusi selesai.</p>
  <h4>Definisi &amp; notasi</h4><p>Deterministik = panggilan dengan argumen identik selalu mengembalikan nilai identik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan FC setiap kali tugas selesai dalam satu scan tanpa mengingat status scan lalu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: FC_DegToRad(90) selalu mengembalikan 1,5708. Latihan: bolehkah meletakkan TON di dalam FUNCTION murni? (kunci: tidak, TON butuh memori antar scan).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas fungsi rekursif (dilarang di IEC 61131-3).</p>
  <h4>Keterkaitan</h4><p>Dasar pembeda tegas dari FB Bab 3. Sumber: IEC 61131-3:2025.</p>
  </details>
  <details>
  <summary><h3>B. Deklarasi Parameter VAR_INPUT, VAR_OUTPUT, dan Return Value</h3></summary>
  <p><strong>Catatan:</strong> Aturan penulisan kepala fungsi agar aman dipakai ulang di berbagai proyek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendeklarasikan tipe data input dan nilai kembali secara tepat.</p>
  <h4>Poin bahasan</h4><p>Satu return value utama sesuai tipe fungsi, ditambah VAR_OUTPUT opsional.</p>
  <h4>Definisi &amp; notasi</h4><p>EN (Enable) dan ENO (Enable Output) opsional pada pemanggilan grafis LD/FBD.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis tipe data eksplisit (INT, DINT, REAL, BOOL) pada setiap parameter untuk mencegah konversi diam.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: FC_Clamp(120,0; 0,0; 100,0) mengembalikan 100,0. Latihan: berapa hasil FC_Clamp(-5,0; 0,0; 100,0)? (kunci: 0,0).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pointer memori rendah.</p>
  <h4>Keterkaitan</h4><p>Prasyarat pembuatan pustaka perusahaan Bab 13. Sumber: John &amp; Tiegelkamp (2010), ed. ke-2, Bab 4.</p>
  </details>
  <details>
  <summary><h3>C. Validasi Batas Masukan dan Pencegahan Pembagian Nol</h3></summary>
  <p><strong>Catatan:</strong> Menambahkan penjaga keamanan di dalam FC sebelum mengeksekusi rumus aritmatika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melindungi CPU PLC dari error runtime atau nilai NaN akibat input tidak wajar.</p>
  <h4>Poin bahasan</h4><p>Uji penyebut (InMax - InMin) != 0 sebelum membagi pada rumus scaling.</p>
  <h4>Definisi &amp; notasi</h4><p>bError : BOOL = bendera status kesalahan bila parameter di luar rentang sah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan nilai fallback aman apabila kondisi pembagian nol terdeteksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila RawMax = RawMin, fungsi scaling mengembalikan 0,0 dan bError = TRUE. Latihan: syarat wajib sebelum menghitung efisiensi = Out / In * 100%? (kunci: In != 0).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penanganan exception perangkat keras.</p>
  <h4>Keterkaitan</h4><p>Praktik pemrograman defensif untuk FC. Sumber: PLCopen Coding Guidelines v1.0.</p>
  </details>
  <details>
  <summary><h3>D. Menghindari Variabel Global di Dalam FUNCTION</h3></summary>
  <p><strong>Catatan:</strong> Menjaga fungsi benar-benar independen agar dapat disalin ke mesin lain tanpa error.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghilangkan efek samping akibat pembacaan tag global diam-diam.</p>
  <h4>Poin bahasan</h4><p>Pure function hanya membaca argumen parameter dan hanya menulis keluaran resminya.</p>
  <h4>Definisi &amp; notasi</h4><p>Efek samping (side effect) = perubahan status di luar parameter resmi POU.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika butuh nilai global, lewati lewat parameter VAR_INPUT dari pemanggil.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: alih-alih membaca %IW64 langsung, pakai parameter RawInput : INT agar 1 FC melayani 20 sensor. Latihan: dampak buruk akses global di dalam FC? (kunci: merusak portabilitas dan menyulitkan uji terisolasi).</p>
  <h4>Batas Cakupan</h4><p>Berlaku sama ketatnya pada FB.</p>
  <h4>Keterkaitan</h4><p>Menjadi aturan emas modularitas Bab 10. Sumber: PLCopen Coding Guidelines v1.0.</p>
  </details>
  <details>
  <summary><h3>E. Contoh Katalog FUNCTION Berguna untuk Lini Pabrik</h3></summary>
  <p><strong>Catatan:</strong> Memetakan lima kandidat FC praktis yang layak menjadi pustaka standar tim.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang daftar fungsi bantu tanpa duplikasi di setiap mesin baru.</p>
  <h4>Poin bahasan</h4><p>FC_ScaleAnalog, FC_DegToRad, FC_Clamp, FC_IsWithinBand, FC_CalcRejectRate.</p>
  <h4>Definisi &amp; notasi</h4><p>Toleransi pita (band) = |Val - Target| dibandingkan batas Tol.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jaga setiap FC tetap ringkas (kurang dari 30 baris) dan memiliki satu tujuan tunggal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: FC_IsWithinBand(49,2; 50,0; 1,0) mengembalikan TRUE (selisih 0,8). Latihan: hasil FC_IsWithinBand(52,5; 50,0; 1,0)? (kunci: FALSE).</p>
  <h4>Batas Cakupan</h4><p>Menutup seluruh Bab 2.</p>
  <h4>Keterkaitan</h4><p>Transisi menuju blok ber-memori FB Bab 3. Sumber: John &amp; Tiegelkamp (2010), ed. ke-2, Bab 4.</p>
  </details>
</details>
<details>
<summary><h2>Bab 3: FUNCTION_BLOCK (FB): Blok Ber-Memori dan Instansiasi</h2></summary>
<p><strong>Catatan:</strong> Menguasai inti pemrograman PLC modular: mendefinisikan FB satu kali lalu membuat banyak instance independen.</p>
  <details>
  <summary><h3>A. Definisi Tipe FB vs Instance FB (Cetakan vs Kue)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan kode definisi kelas blok dari alokasi memori tiap perangkat fisik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa dua pompa memakai satu definisi FB dengan dua instance terpisah.</p>
  <h4>Poin bahasan</h4><p>FB Type = cetak biru logika; FB Instance = salinan memori status lokal untuk 1 perangkat nyata.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap instance menyimpan timer, counter, edge detector, dan bit latch sendiri.</p>
  <h4>Rumus &amp; prosedur</h4><p>Deklarasikan instance unik di bagian VAR pemanggil (fbPump1 : FB_Pump; fbPump2 : FB_Pump;).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat fbPump1 trip overload, fbPump2 tetap berjalan normal. Latihan: berapa memori berbenturan antar 10 instance terpisah? (kunci: nol, terisolasi penuh).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pewarisan OOP penuh (Bab 14).</p>
  <h4>Keterkaitan</h4><p>Konsep terpenting di Buku 18. Sumber: IEC 61131-3:2025 &amp; John &amp; Tiegelkamp (2010), ed. ke-2, Bab 5.</p>
  </details>
  <details>
  <summary><h3>B. Parameter Antarmuka FB: VAR_INPUT, VAR_OUTPUT, VAR_IN_OUT, dan VAR</h3></summary>
  <p><strong>Catatan:</strong> Memetakan ruang lingkup baca-tulis keempat bagian deklarasi variabel FB.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih jenis parameter yang benar agar data tidak terkorupsi dari luar.</p>
  <h4>Poin bahasan</h4><p>VAR_INPUT (baca); VAR_OUTPUT (tulis luar); VAR_IN_OUT (referensi dua arah); VAR (privat).</p>
  <h4>Definisi &amp; notasi</h4><p>Gunakan VAR_IN_OUT untuk struct besar agar CPU tidak menyalin ratusan byte tiap scan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan pernah menulis balik nilai ke parameter VAR_INPUT dari dalam tubuh FB.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: stRecipe 256 byte diteruskan sebagai VAR_IN_OUT agar cepat tanpa penyalinan ganda. Latihan: bagian mana menyimpan timer TON internal FB? (kunci: VAR).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pointer referensi dinamis.</p>
  <h4>Keterkaitan</h4><p>Standar antarmuka di seluruh Bab 4-18. Sumber: IEC 61131-3:2025.</p>
  </details>
  <details>
  <summary><h3>C. Multi-Instance FB (FB di Dalam FB)</h3></summary>
  <p><strong>Catatan:</strong> Menanamkan instance FB kecil di dalam ruang VAR FB induk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghilangkan ledakan ratusan instance data block terpisah di pohon proyek.</p>
  <h4>Poin bahasan</h4><p>Komposisi = FB_Station memuat fbConveyor, fbStopper, dan fbSensor di bagian VAR-nya.</p>
  <h4>Definisi &amp; notasi</h4><p>Multi-instance menyatukan alokasi seluruh sub-memori dalam satu struktur induk.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan multi-instance untuk setiap sub-sistem mesin yang berulang identik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lini 4 stasiun identik cukup 4 instance fbStation1..4, bukan 24 blok terpisah. Latihan: keuntungan utama multi-instance dibanding DB terpisah? (kunci: portabilitas penuh dan pohon proyek rapi).</p>
  <h4>Batas Cakupan</h4><p>Pola standar proyek industri skala menengah-besar.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan desain sistem di Bab 15. Sumber: John &amp; Tiegelkamp (2010), ed. ke-2, Bab 5.</p>
  </details>
  <details>
  <summary><h3>D. Bahaya Memanggil Instance FB yang Sama Dua Kali dalam Satu Scan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kerusakan state ketika satu instance dipanggil di dua rung berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah timer berdetak dua kali lebih cepat atau edge trigger hilang.</p>
  <h4>Poin bahasan</h4><p>Satu instance FB = tepat satu panggilan eksekusi per siklus scan.</p>
  <h4>Definisi &amp; notasi</h4><p>Double call = invokasi ulang satu instance memori pada dua titik eksekusi berbeda.</p>
  <h4>Rumus &amp; prosedur</h4><p>Baca properti output instance (fbMotor.bRunning) di rung lain tanpa memanggil ulang FB-nya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memanggil fbTimer1 di rung 2 dan 15 menggandakan pembaruan ET. Latihan: cara benar memakai status FB di banyak rung? (kunci: baca variabel output instance-nya saja).</p>
  <h4>Batas Cakupan</h4><p>Larangan arsitektur kritis.</p>
  <h4>Keterkaitan</h4><p>Sering menjadi sumber bug misterius. Sumber: PLCopen Coding Guidelines v1.0.</p>
  <h4>Kesalahan umum</h4><p>Memanggil instance FB_Motor yang sama dua kali untuk kondisi Auto dan Manual.</p>
  </details>
  <details>
  <summary><h3>E. Merancang FB_Motor Standar dengan Interlock, Feedback, dan Alarm</h3></summary>
  <p><strong>Catatan:</strong> Cetak biru nyata satu blok kontrol motor industri siap pakai ulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggabungkan Start/Stop, interlock, umpan balik kontaktor, dan timer alarm dalam 1 FB.</p>
  <h4>Poin bahasan</h4><p>Input: bStart, bStopOK, bInterlockOK, bRunFB, tFbDelay. Output: bCmdRun, bRunning, bFault.</p>
  <h4>Definisi &amp; notasi</h4><p>Internal VAR: tonFailStart (TON), bLatchFault (BOOL).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji transisi reset fault eksplisit agar motor tidak hidup sendiri setelah gangguan hilang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila bCmdRun aktif tetapi bRunFB = 0 selama tFbDelay = T#2s, bFault menjadi TRUE. Latihan: mengapa tFbDelay sebaiknya VAR_INPUT bukan konstanta keras? (kunci: agar tiap motor dapat diatur berbeda).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kendali kecepatan analog VFD.</p>
  <h4>Keterkaitan</h4><p>Studi kasus mikro untuk Bab 15. Sumber: Petruzella (2023), ed. ke-6, Bab 6.</p>
  </details>
  <details>
  <summary><h3>F. Inisialisasi Aman Saat Cold Restart dan Warm Restart</h3></summary>
  <p><strong>Catatan:</strong> Memastikan seluruh status internal FB berada dalam kondisi aman saat CPU baru menyala.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari motor atau katup aktif mendadak tepat setelah pemadaman listrik.</p>
  <h4>Poin bahasan</h4><p>Cold restart mengembalikan non-retentif ke nilai awal; warm restart menjaga nilai retentif.</p>
  <h4>Definisi &amp; notasi</h4><p>Tetapkan nilai default eksplisit: bCmdRun : BOOL := FALSE;.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan bendera sistem FirstScan hanya untuk reset satu kali setelah boot.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jam operasi disimpan retentif sementara bCmdRun selalu di-reset FALSE. Latihan: apakah nilai default FALSE wajib ditulis eksplisit? (kunci: ya, sesuai pedoman kejelasan PLCopen).</p>
  <h4>Batas Cakupan</h4><p>Menutup seluruh Bab 3.</p>
  <h4>Keterkaitan</h4><p>Transisi menuju Bab 4 (PROGRAM). Sumber: IEC 61131-3:2025.</p>
  </details>
</details>
<details>
<summary><h2>Bab 4: PROGRAM (PRG) dan Orkestrasi Siklus Utama</h2></summary>
<p><strong>Catatan:</strong> Menggunakan POU tingkat puncak PROGRAM untuk menghubungkan peta I/O fisik, memanggil FB/FC, dan mengatur alur kerja mesin.</p>
  <details>
  <summary><h3>A. Peran PROGRAM sebagai Pemilik Instance dan Pengikat Task</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan perbedaan praktis PROGRAM yang terikat Task dari FB yang dipanggil di dalamnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan tanggung jawab arsitektur di antara PRG, FB, dan FC.</p>
  <h4>Poin bahasan</h4><p>Hanya PROGRAM (atau task-bound POU) yang dapat ditugaskan langsung ke Task.</p>
  <h4>Definisi &amp; notasi</h4><p>PRG memegang instance FB untuk seluruh area atau sub-sistem mesin.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tugaskan setiap PRG utama ke satu Task sesuai kebutuhan waktu respons.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: PRG_ConveyorArea menginstansiasi fbCV1, fbCV2, fbCV3 lalu memanggilnya berurutan. Latihan: apakah PRG cocok dibuat banyak instance identik? (kunci: tidak, gunakan FB).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas konfigurasi keamanan SIL.</p>
  <h4>Keterkaitan</h4><p>Melengkapi segitiga POU Bab 1-4. Sumber: IEC 61131-3:2025.</p>
  </details>
  <details>
  <summary><h3>B. Pola Lima Langkah Eksekusi di Dalam PROGRAM</h3></summary>
  <p><strong>Catatan:</strong> Urutan baku pemrosesan satu siklus scan agar data konsisten tanpa lag satu scan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun urutan panggilan di dalam PRG yang mudah dipahami semua insinyur.</p>
  <h4>Poin bahasan</h4><p>1. Input Map -&gt; 2. Mode &amp; Permisif -&gt; 3. Logika/Sekuens -&gt; 4. FB Perangkat -&gt; 5. Output Map.</p>
  <h4>Definisi &amp; notasi</h4><p>Lag satu scan terjadi bila Output Map dijalankan sebelum logika diperbarui.</p>
  <h4>Rumus &amp; prosedur</h4><p>Panggil blok alarm di bagian akhir setelah seluruh status perangkat terbaru terhitung.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Output Map di langkah 5 mengirim fbPump1.bCmdRun ke %QX0.0 pada scan yang sama. Latihan: akibat menaruh Output Map di baris paling atas PRG? (kunci: keluaran selalu tertinggal 1 scan).</p>
  <h4>Batas Cakupan</h4><p>Pola emas pemrograman PLC profesional.</p>
  <h4>Keterkaitan</h4><p>Diterapkan pada contoh lengkap Bab 15. Sumber: PLCopen Coding Guidelines v1.0.</p>
  </details>
  <details>
  <summary><h3>C. Pemetaan I/O Fisik (I/O Buffering) untuk Kemudahan Ganti Modul</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan alamat terminal perangkat keras (%IX/%QX) dari logika kontrol inti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mempercepat perbaikan ketika kanal modul I/O lapangan rusak.</p>
  <h4>Poin bahasan</h4><p>PRG_IO_Mapping menyalin %IX ke struct stDI dan struct stDO ke %QX.</p>
  <h4>Definisi &amp; notasi</h4><p>I/O buffering = lapisan abstraksi antara terminal listrik dan tag logika.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hanya PRG_IO_Mapping yang diizinkan menyentuh alamat perangkat keras mentah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika kanal %IX0.2 rusak, cukup ganti satu baris di PRG_IO_Mapping ke %IX0.5. Latihan: manfaat lain I/O buffering saat simulasi offline? (kunci: mudah menyuntikkan nilai uji ke stDI).</p>
  <h4>Batas Cakupan</h4><p>Praktik standar otomasi pabrik.</p>
  <h4>Keterkaitan</h4><p>Memudahkan pengujian unit Bab 11. Sumber: Petruzella (2023), ed. ke-6, Bab 13.</p>
  </details>
  <details>
  <summary><h3>D. Pembagian Multi-PROGRAM per Area Mesin Fisik</h3></summary>
  <p><strong>Catatan:</strong> Menentukan kapan memisahkan satu proyek ke beberapa PRG zona mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjaga setiap PROGRAM tetap ramping dan dapat dikerjakan paralel oleh tim.</p>
  <h4>Poin bahasan</h4><p>Satu PRG mewakili satu zona mesin independen dengan antarmuka jelas.</p>
  <h4>Definisi &amp; notasi</h4><p>Handshake struct = struktur serah terima sinyal antar-zona mesin.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan sinyal permintaan dan konfirmasi eksplisit antar-PRG.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: PRG_Infeed mengirim stHandover.bBoxReady dan menerima bAccepted dari PRG_Filler. Latihan: bahaya PRG_Filler menulis langsung ke variabel internal PRG_Infeed? (kunci: merusak enkapsulasi dan memicu race condition).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas komunikasi antar-PLC Profinet/EtherNet-IP.</p>
  <h4>Keterkaitan</h4><p>Dasar organisasi proyek besar Bab 15. Sumber: John &amp; Tiegelkamp (2010), ed. ke-2, Bab 3.</p>
  </details>
  <details>
  <summary><h3>E. Menjaga PROGRAM Tetap Tipis (Thin Orchestrator)</h3></summary>
  <p><strong>Catatan:</strong> Menghindari penumpukan ratusan baris rumus atau interlock rinci di dalam PRG.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan PRG hanya berisi alur tingkat tinggi yang terbaca dalam satu layar.</p>
  <h4>Poin bahasan</h4><p>Batas praktis: pecah PRG bila melampaui 200 rung atau 300 baris teks.</p>
  <h4>Definisi &amp; notasi</h4><p>Thin orchestrator = PRG ramping yang hanya memanggil sub-modul FB/FC.</p>
  <h4>Rumus &amp; prosedur</h4><p>Refaktor bagian logika rinci menjadi FB terpisah setiap kali PRG mulai membesar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: PRG_Main hanya memanggil 6 blok FB area sehingga seluruh alur terlihat dalam 1 halaman. Latihan: tindakan tepat saat PRG tumbuh hingga 500 rung? (kunci: refaktor sub-logika ke dalam FB terpisah).</p>
  <h4>Batas Cakupan</h4><p>Menutup seluruh Bab 4.</p>
  <h4>Keterkaitan</h4><p>Transisi menuju Bab 5 (UDT/DUT). Sumber: PLCopen Coding Guidelines v1.0.</p>
  </details>
</details>
<details>
<summary><h2>Bab 5: Data User-Defined Types (UDT / DUT / STRUCT)</h2></summary>
<p><strong>Catatan:</strong> Mengelompokkan sinyal-sinyal terkait menjadi satu tipe data terstruktur agar kabel parameter antar-POU jauh lebih ringkas.</p>
  <details>
  <summary><h3>A. Pengertian DUT dan STRUCT Menurut IEC 61131-3</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan banyak variabel berbeda tipe dalam satu nama objek logis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang struktur data terpadu untuk satu motor, katup, atau resep.</p>
  <h4>Poin bahasan</h4><p>DUT = Data Unit Type (STRUCT, ENUM, Alias); STRUCT = kumpulan field bernama.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi titik (dot notation): stMotor1.bRunning, stMotor1.rSpeed.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kelompokkan semua sinyal milik satu perangkat fisik dalam satu tipe STRUCT.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 12 sinyal motor digabung dalam ST_Motor sehingga cukup 1 parameter di panggilan FB. Latihan: cara mengakses tekanan pada struct stTankA? (kunci: stTankA.rPressure).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas skema database SCADA.</p>
  <h4>Keterkaitan</h4><p>Alat peramping antarmuka FB. Sumber: IEC 61131-3:2025.</p>
  </details>
  <details>
  <summary><h3>B. Menggunakan Enumeration (ENUM) untuk Status Mesin yang Jelas</h3></summary>
  <p><strong>Catatan:</strong> Mengganti angka magis (0, 1, 2, 3) pada state machine dengan nama bermakna.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Meningkatkan keterbacaan program dan mencegah nilai status ilegal.</p>
  <h4>Poin bahasan</h4><p>Contoh: TYPE E_State : (IDLE := 0, FILL := 10, MIX := 20, DRAIN := 30, FAULT := 99) END_TYPE.</p>
  <h4>Definisi &amp; notasi</h4><p>ENUM = daftar konstanta integer bernama yang terbatas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Beri jarak kelipatan 10 agar mudah menyisipkan langkah baru di masa depan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: IF eState = E_State.MIX jauh lebih jelas daripada IF iState = 2. Latihan: manfaat jarak 10, 20, 30 pada nilai enum langkah? (kunci: mudah menyisipkan langkah tambahan seperti 15).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas tipe bitfield tingkat register.</p>
  <h4>Keterkaitan</h4><p>Sangat berguna untuk kontrol sekuensial. Sumber: IEC 61131-3:2025.</p>
  </details>
  <details>
  <summary><h3>C. Array dari STRUCT untuk Banyak Perangkat Identik</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan array dengan UDT untuk mengelola puluhan perangkat sekaligus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghilangkan deklarasi variabel tunggal yang berulang-ulang.</p>
  <h4>Poin bahasan</h4><p>aPump : ARRAY[1..12] OF ST_Pump;</p>
  <h4>Definisi &amp; notasi</h4><p>Akses pompa ke-k memakai indeks aPump[k].bRunning.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sesuaikan batas array dengan penomoran fisik perangkat di pabrik dan validasi batas indeks.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 12 pompa identik dipantau alarmnya dengan satu blok perulangan singkat. Latihan: syarat keamanan indeks untuk ARRAY[1..12]? (kunci: indeks wajib di antara 1 dan 12).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada array satu dimensi dasar.</p>
  <h4>Keterkaitan</h4><p>Dasar efisiensi kode skala pabrik. Sumber: John &amp; Tiegelkamp (2010), ed. ke-2, Bab 4.</p>
  </details>
  <details>
  <summary><h3>D. Menghindari Over-Nesting Struktur Data</h3></summary>
  <p><strong>Catatan:</strong> Menjaga kedalaman struktur data tetap dangkal agar mudah dipantau online.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan batas kedalaman bersarang maksimum 3 tingkat.</p>
  <h4>Poin bahasan</h4><p>Baik: Line.Pump[1].rCurrent (2-3 tingkat). Buruk: Factory.Bldg.Floor.Zone.Cell.Pump.Sensor.Val.</p>
  <h4>Definisi &amp; notasi</h4><p>Pisahkan konfigurasi statis (ST_Motor_Cfg) dari status runtime (ST_Motor_Sts).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tinjau kemudahan penelusuran tag pada layar HMI sebelum menambah lapisan struct baru.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memisahkan ST_Motor_Cfg dan ST_Motor_Sts memudahkan backup resep. Latihan: batas kedalaman nesting yang disarankan? (kunci: maksimal 2 hingga 3 tingkat).</p>
  <h4>Batas Cakupan</h4><p>Prinsip kesederhanaan desain data.</p>
  <h4>Keterkaitan</h4><p>Menjaga kemudahan koneksi ke HMI. Sumber: PLCopen Coding Guidelines v1.0.</p>
  </details>
  <details>
  <summary><h3>E. Dampak Perubahan Struktur UDT pada Download Online</h3></summary>
  <p><strong>Catatan:</strong> Memahami risiko kehilangan nilai runtime saat field UDT diubah ketika mesin berjalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merencanakan perubahan struktur data secara aman pada jendela perawatan.</p>
  <h4>Poin bahasan</h4><p>Mengubah byte layout UDT memaksa rekompilasi pemakai dan berisiko butuh stop/download.</p>
  <h4>Definisi &amp; notasi</h4><p>Tambahkan 2-4 field cadangan (Spare1, Spare2) di akhir struct kritis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Letakkan field baru di bagian paling akhir struktur agar tidak menggeser offset memori lama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menambah field BOOL di tengah ST_Recipe menggeser offset field di bawahnya. Latihan: posisi paling aman saat menambah field baru pada UDT? (kunci: di bagian akhir atau memakai cadangan).</p>
  <h4>Batas Cakupan</h4><p>Peringatan kritis operasi pabrik 24/7.</p>
  <h4>Keterkaitan</h4><p>Relevan untuk pemeliharaan jangka panjang. Sumber: Petruzella (2023), ed. ke-6, Bab 13.</p>
  </details>
  <details>
  <summary><h3>F. Aturan Penamaan Tipe Data UDT, ENUM, dan Instance</h3></summary>
  <p><strong>Catatan:</strong> Membedakan dengan jelas nama cetakan tipe data dari nama variabel instance.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan prefiks ST_ untuk STRUCT dan E_ untuk ENUM.</p>
  <h4>Poin bahasan</h4><p>Tipe: ST_Valve, E_Mode. Variabel: stFeedValve, eLineMode.</p>
  <h4>Definisi &amp; notasi</h4><p>Jangan menamai variabel persis sama dengan nama tipe datanya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek konsistensi prefiks di seluruh daftar tipe data proyek.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: deklarasi stInletValve : ST_Valve memisahkan objek kerja dari definisi tipenya. Latihan: prefiks baku untuk tipe ENUM? (kunci: E_).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 5.</p>
  <h4>Keterkaitan</h4><p>Terhubung langsung ke standar penamaan Bab 6. Sumber: PLCopen Coding Guidelines v1.0.</p>
  </details>
</details>
<details>
<summary><h2>Bab 6: Standar Penamaan Variabel dan Komentar Profesional</h2></summary>
<p><strong>Catatan:</strong> Menerapkan konvensi penamaan PLCopen yang konsisten agar kode mudah dibaca teknisi lintas shift.</p>
  <details>
  <summary><h3>A. Konvensi Prefiks Tipe Data (Hungarian Notation Ringan)</h3></summary>
  <p><strong>Catatan:</strong> Menambahkan awalan huruf kecil penanda tipe pada setiap nama variabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali tipe data boolean, integer, real, dan waktu tanpa membuka tabel deklarasi.</p>
  <h4>Poin bahasan</h4><p>b = BOOL, i = INT, di = DINT, r = REAL, t = TIME, s = STRING, st = STRUCT, e = ENUM, fb = FB instance.</p>
  <h4>Definisi &amp; notasi</h4><p>Contoh: bPumpRunning, rTankTemp, tMixDelay, fbMotorMain.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hindari prefiks berlebihan yang membuat nama melebihi 30 karakter.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bDoorClosed := TRUE langsung jelas boolean, rSpeed := 45,5 jelas pecahan REAL. Latihan: nama variabel tepat untuk waktu tunda start bertipe TIME? (kunci: tStartDelay).</p>
  <h4>Batas Cakupan</h4><p>Standar industri paling populer.</p>
  <h4>Keterkaitan</h4><p>Sesuai langsung dengan PLCopen. Sumber: PLCopen Coding Guidelines v1.0.</p>
  </details>
  <details>
  <summary><h3>B. Penamaan Scope Variabel: Global, Lokal, Input, Output</h3></summary>
  <p><strong>Catatan:</strong> Membedakan variabel global lintas POU dari variabel privat lokal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah konflik penamaan variabel (shadowing) antar modul.</p>
  <h4>Poin bahasan</h4><p>g_ atau GVL_ untuk Global Variable List; variabel lokal tanpa prefiks global.</p>
  <h4>Definisi &amp; notasi</h4><p>Shadowing = variabel lokal menyembunyikan variabel global bernama sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hindari nama generik seperti Temp, Data, Flag, atau Value1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tag g_bEmergencyOK menandakan sinyal berasal dari daftar global. Latihan: mengapa nama 'Flag1' dilarang? (kunci: tidak menjelaskan arti fisis atau fungsinya).</p>
  <h4>Batas Cakupan</h4><p>Melengkapi Subbab 6A.</p>
  <h4>Keterkaitan</h4><p>Mencegah bug salah alamat. Sumber: PLCopen Coding Guidelines v1.0.</p>
  </details>
  <details>
  <summary><h3>C. Konsistensi Bahasa dan Penamaan Positif (Hindari Negasi Ganda)</h3></summary>
  <p><strong>Catatan:</strong> Menjaga seluruh nama tag satu bahasa dan bermakna positif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari logika membingungkan seperti NOT bNotReady.</p>
  <h4>Poin bahasan</h4><p>Gunakan bReady alih-alih bNotReady; gunakan bFaulted alih-alih bNoFault.</p>
  <h4>Definisi &amp; notasi</h4><p>Negasi ganda meningkatkan risiko kesalahan baca kontak NC saat darurat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ganti setiap nama variabel yang memuat kata 'Not' atau 'No' menjadi bentuk positif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: IF bReady jauh lebih aman daripada IF NOT bNotReady. Latihan: bentuk positif bersih dari 'bDisableOutput'? (kunci: bEnableOutput).</p>
  <h4>Batas Cakupan</h4><p>Prinsip ergonomi kognitif kode.</p>
  <h4>Keterkaitan</h4><p>Menurunkan kesalahan debugging. Sumber: PLCopen Coding Guidelines v1.0.</p>
  </details>
  <details>
  <summary><h3>D. Struktur Header Komentar POU yang Informatif</h3></summary>
  <p><strong>Catatan:</strong> Mencantumkan metadata wajib di bagian teratas setiap FC, FB, dan PRG.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mempermudah audit kode, kepemilikan modul, dan pelacakan perubahan.</p>
  <h4>Poin bahasan</h4><p>Isi header: Nama POU, Tujuan Singkat, Penulis, Tanggal Dibuat, Versi, Riwayat Revisi.</p>
  <h4>Definisi &amp; notasi</h4><p>Riwayat revisi dicatat kronologis dengan alasan teknis perubahan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis perubahan baru secara konsisten tiap kali mengunggah revisi ke pabrik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: header FB_Pump v1.3 mencatat '2026-12-23: tambah dead-time restart 5 s'. Latihan: mengapa alasan perubahan wajib dicatat? (kunci: mencegah insinyur berikutnya menghapus fitur pengaman tanpa sengaja).</p>
  <h4>Batas Cakupan</h4><p>Menjaga keberlanjutan proyek jangka panjang.</p>
  <h4>Keterkaitan</h4><p>Diterapkan di seluruh pustaka Bab 13. Sumber: John &amp; Tiegelkamp (2010), ed. ke-2, Bab 3.</p>
  </details>
  <details>
  <summary><h3>E. Komentar Ringkas pada Blok Logika Penting (Jelaskan Mengapa)</h3></summary>
  <p><strong>Catatan:</strong> Menulis komentar yang menjelaskan alasan fisika/keselamatan, bukan sekadar sintaks.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuat alasan batas angka dan waktu tunda tetap jelas bertahun-tahun kemudian.</p>
  <h4>Poin bahasan</h4><p>Fokus komentar: alasan angka konstanta, syarat interlock khusus, dan workaround.</p>
  <h4>Definisi &amp; notasi</h4><p>Komentar baik menjawab pertanyaan 'mengapa', bukan mengulang 'apa'.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hindari menulis komentar yang hanya menerjemahkan perintah baris kode.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 'PT=80ms sesuai waktu padam busur kontaktor 15kW' jauh lebih berguna daripada 'Tunggu 80ms'. Latihan: komentar mana lebih baik untuk katup bilas 3 s? (kunci: yang menjelaskan tujuan proses pembilasan).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 6.</p>
  <h4>Keterkaitan</h4><p>Transisi menuju Bab 7 (Task &amp; Prioritas). Sumber: PLCopen Coding Guidelines v1.0.</p>
  </details>
</details>
<details>
<summary><h2>Bab 7: Task, Prioritas, dan Eksekusi Deterministik</h2></summary>
<p><strong>Catatan:</strong> Mengatur beberapa task dengan interval dan prioritas berbeda agar kendali cepat tidak terganggu pelaporan lambat.</p>
  <details>
  <summary><h3>A. Pengertian Task Prioritas dan Preemption pada CPU PLC</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana task prioritas tinggi menyela sementara task prioritas rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan sinyal kritis selalu diproses tepat waktu.</p>
  <h4>Poin bahasan</h4><p>Prioritas angka kecil umumnya lebih tinggi (cek aturan vendor!).</p>
  <h4>Definisi &amp; notasi</h4><p>Preemption = CPU menunda task lambat demi task cepat lalu kembali melanjutkannya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pisahkan task gerak cepat dari task alarm/HMI lambat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Task Gerak (Prio 1, 2 ms) menyela Task HMI (Prio 10, 100 ms). Latihan: mana diselesaikan dulu jika dua task aktif serentak? (kunci: task berprioritas lebih tinggi).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penjadwalan RTOS tingkat kernel.</p>
  <h4>Keterkaitan</h4><p>Lanjutan langsung Bab 1D. Sumber: IEC 61131-3:2025 &amp; John &amp; Tiegelkamp (2010), ed. ke-2, Bab 3.</p>
  </details>
  <details>
  <summary><h3>B. Memilih Interval Task Sesuai Dinamika Fisik Proses</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan kecepatan eksekusi proporsional terhadap kecepatan perubahan proses.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari pemborosan CPU dengan tidak menjalankan proses lambat di task 1 ms.</p>
  <h4>Poin bahasan</h4><p>Suhu/tangki: 100-500 ms; interlock/motor: 10-20 ms; gerak/sensor cepat: 1-5 ms.</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan sampling: interval task 5-10 kali lebih cepat dari respons tercepat proses.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sesuaikan interval tiap task setelah mengukur waktu respons perangkat lapangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: suhu tangki 2.000 liter cukup dipantau tiap 100 ms. Latihan: interval task wajar untuk PID suhu tungku lambat? (kunci: 100 hingga 500 ms).</p>
  <h4>Batas Cakupan</h4><p>Mencegah beban CPU berlebihan.</p>
  <h4>Keterkaitan</h4><p>Menjaga stabilitas seluruh mesin. Sumber: John &amp; Tiegelkamp (2010), ed. ke-2, Bab 3.</p>
  </details>
  <details>
  <summary><h3>C. Watchdog Timer dan Deteksi Task Overrun</h3></summary>
  <p><strong>Catatan:</strong> Mekanisme pengaman CPU yang mendeteksi program macet atau loop tak berujung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan batas waktu watchdog aman untuk mencegah shutdown tak terduga.</p>
  <h4>Poin bahasan</h4><p>Batas watchdog umumnya 2x hingga 3x T_interval.</p>
  <h4>Definisi &amp; notasi</h4><p>Task overrun = waktu eksekusi aktual melampaui batas waktu yang dijadwalkan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika watchdog terlampaui, CPU memicu fault dan mengembalikan output ke kondisi aman.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: loop WHILE tanpa kondisi keluar diputus watchdog dalam 100 ms. Latihan: tujuan utama watchdog timer? (kunci: mencegah CPU macet permanen dengan mengembalikan output ke aman).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas external hardware watchdog.</p>
  <h4>Keterkaitan</h4><p>Melindungi keamanan mesin. Sumber: IEC 61131-3:2025.</p>
  </details>
  <details>
  <summary><h3>D. Risiko Data Konsistensi (Race Condition) Antar-Task</h3></summary>
  <p><strong>Catatan:</strong> Masalah saat task cepat membaca struct yang sedang setengah ditulis task lambat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah pembacaan nilai terpotong (torn read) lintas task.</p>
  <h4>Poin bahasan</h4><p>Pertukaran data antar-task memakai salinan atomik atau buffer tunggal.</p>
  <h4>Definisi &amp; notasi</h4><p>Single-writer principle: satu variabel hanya ditulis oleh tepat satu task.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan pemilik tunggal bagi setiap variabel pertukaran antar-task.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: task 2 ms menyela task 100 ms di tengah penulisan resep sehingga terbaca campuran lama dan baru. Latihan: prinsip yang mencegah dua task saling menimpa variabel? (kunci: single-writer principle).</p>
  <h4>Batas Cakupan</h4><p>Konsep kunci pemrograman multi-task.</p>
  <h4>Keterkaitan</h4><p>Relevan untuk sistem besar. Sumber: John &amp; Tiegelkamp (2010), ed. ke-2, Bab 3.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Audit Konfigurasi Task Sebelum Produksi</h3></summary>
  <p><strong>Catatan:</strong> Memastikan seluruh POU terikat task yang benar, utilisasi sehat, dan bebas overrun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi kesehatan waktu nyata (real-time) CPU di lapangan.</p>
  <h4>Poin bahasan</h4><p>Cek max execution time, cek counter overrun = 0, cek single-writer, cek prioritas.</p>
  <h4>Definisi &amp; notasi</h4><p>Statistik jitter dan max cycle time dipantau setelah 10 menit beban penuh.</p>
  <h4>Rumus &amp; prosedur</h4><p>Optimalkan kode atau naikkan interval bila utilisasi mendekati 70%.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: task 10 ms dengan max time 9,8 ms wajib dinaikkan ke 20 ms atau dioptimalkan. Latihan: nilai counter overrun yang diizinkan saat normal? (kunci: tepat 0).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 7.</p>
  <h4>Keterkaitan</h4><p>Transisi menuju Bab 8 (Modularitas). Sumber: PLCopen Coding Guidelines v1.0.</p>
  </details>
</details>
<details>
<summary><h2>Bab 8: Prinsip Modularitas, Enkapsulasi, dan Single Responsibility</h2></summary>
<p><strong>Catatan:</strong> Menerapkan prinsip rekayasa perangkat lunak modern pada program PLC agar perubahan kecil tidak merusak mesin.</p>
  <details>
  <summary><h3>A. Single Responsibility Principle (SRP) pada Blok Kontrol</h3></summary>
  <p><strong>Catatan:</strong> Membatasi setiap FB dan FC agar hanya mengerjakan tepat satu fungsi jelas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memecah god block yang mengurus terlalu banyak tugas sekaligus.</p>
  <h4>Poin bahasan</h4><p>Satu FB = satu peran (motor, katup, atau kalkulasi alarm).</p>
  <h4>Definisi &amp; notasi</h4><p>Jangan mencampur lampu panel, CSV, dan interlock dalam satu FB.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pecah modul bila deskripsi tugasnya mengandung kata 'dan' lebih dari dua kali.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: FB_Valve hanya mengurus buka/tutup/feedback/fault katup. Latihan: ciri FB melanggar SRP? (kunci: puluhan parameter tak terkait dan sering berubah karena alasan berbeda).</p>
  <h4>Batas Cakupan</h4><p>Adaptasi prinsip software ke PLC.</p>
  <h4>Keterkaitan</h4><p>Meningkatkan keterujian Bab 11. Sumber: PLCopen Coding Guidelines v1.0.</p>
  </details>
  <details>
  <summary><h3>B. Enkapsulasi: Menyembunyikan Detail Internal di Dalam VAR</h3></summary>
  <p><strong>Catatan:</strong> Melindungi variabel status internal agar tidak dimodifikasi sembarangan dari luar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjaga konsistensi state machine dan timer internal di setiap siklus.</p>
  <h4>Poin bahasan</h4><p>Variabel bagian VAR bersifat privat secara desain.</p>
  <h4>Definisi &amp; notasi</h4><p>Akses luar hanya lewat pintu resmi VAR_INPUT dan VAR_OUTPUT.</p>
  <h4>Rumus &amp; prosedur</h4><p>Audit kode untuk memastikan tidak ada penulisan langsung ke member internal instance.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menulis nilai ET timer internal dari luar merusak penundaan waktu. Latihan: mengapa dilarang mengakses langsung variabel internal FB? (kunci: melanggar kontrak modul dan memicu bug sulit dilacak).</p>
  <h4>Batas Cakupan</h4><p>Inti arsitektur modular.</p>
  <h4>Keterkaitan</h4><p>Diterapkan pada desain Bab 15. Sumber: John &amp; Tiegelkamp (2010), ed. ke-2, Bab 5.</p>
  </details>
  <details>
  <summary><h3>C. Kohesi Tinggi dan Kopling Rendah (High Cohesion, Low Coupling)</h3></summary>
  <p><strong>Catatan:</strong> Mengukur mutu desain dari kuatnya keterkaitan internal dan minimnya dependensi luar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang modul yang mudah dilepas-pasang atau diganti tanpa efek domino.</p>
  <h4>Poin bahasan</h4><p>Kopling rendah = sedikit variabel bersama; kohesi tinggi = satu tugas utuh.</p>
  <h4>Definisi &amp; notasi</h4><p>Minimalkan parameter yang hanya menjadi perantara antar dua blok.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan lapisan buffering agar pergantian perangkat keras tidak merembet ke logika inti.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengganti tipe sensor cukup ubah 1 baris di IO Map. Latihan: tanda kopling terlalu tinggi? (kunci: mengubah 1 baris di Modul A langsung merusak Modul B dan C).</p>
  <h4>Batas Cakupan</h4><p>Kriteria penilaian kualitas arsitektur.</p>
  <h4>Keterkaitan</h4><p>Tolok ukur audit Bab 10. Sumber: PLCopen Coding Guidelines v1.0.</p>
  </details>
  <details>
  <summary><h3>D. Menghindari Duplikasi Logika (Prinsip DRY)</h3></summary>
  <p><strong>Catatan:</strong> Mengubah pola copy-paste menjadi pemanggilan instance FB atau FC bersama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghilangkan inkonsistensi bug akibat lupa memperbarui salinan kode.</p>
  <h4>Poin bahasan</h4><p>DRY = Don't Repeat Yourself; aturan tiga kali (Rule of Three).</p>
  <h4>Definisi &amp; notasi</h4><p>Begitu logika disalin 3 kali, ekstrak menjadi FC atau FB tunggal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan perbaikan bug cukup di satu definisi pustaka.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 15 konveyor lebih rapi memakai 1 FB_Conveyor daripada 15 salinan rung. Latihan: risiko terbesar copy-paste 10 kali? (kunci: perbaikan bug hanya diterapkan ke sebagian unit).</p>
  <h4>Batas Cakupan</h4><p>Jangan memaksakan abstraksi untuk logika yang berbeda hakikat.</p>
  <h4>Keterkaitan</h4><p>Dasar pustaka Bab 13. Sumber: PLCopen Coding Guidelines v1.0.</p>
  </details>
  <details>
  <summary><h3>E. Desain Siap Diperluas Melalui Parameter Konfigurasi</h3></summary>
  <p><strong>Catatan:</strong> Menangani variasi mesin lewat parameter preset, mode, dan opsi boolean.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari percabangan salinan file proyek per model mesin.</p>
  <h4>Poin bahasan</h4><p>Opsi boolean seperti bHasSecondSensor atau parameter tTimeout.</p>
  <h4>Definisi &amp; notasi</h4><p>Parameterisasi memungkinkan satu pustaka melayani banyak lini pabrik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tambahkan parameter opsi hanya untuk variasi kebutuhan yang benar-benar berulang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: parameter bEnableInterlock membuat FB_Valve cocok untuk katup utama dan bantu. Latihan: manfaat parameterisasi dibanding salinan file proyek? (kunci: cukup memelihara satu basis kode standar).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 8.</p>
  <h4>Keterkaitan</h4><p>Transisi ke Bab 9 (Dokumentasi). Sumber: John &amp; Tiegelkamp (2010), ed. ke-2, Bab 5.</p>
  </details>
</details>
<details>
<summary><h2>Bab 9: Dokumentasi Kode, Cross-Reference, dan Keterlacakan</h2></summary>
<p><strong>Catatan:</strong> Memanfaatkan cross-reference, call tree, dan komentar terstruktur agar audit kode berlangsung cepat.</p>
  <details>
  <summary><h3>A. Membaca Pohon Panggilan (Call Tree / Hierarchy)</h3></summary>
  <p><strong>Catatan:</strong> Memetakan hubungan pemanggilan dari Task -&gt; PRG -&gt; FB -&gt; FC secara visual.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menemukan POU mati (tidak pernah dipanggil) atau siklus panggilan melingkar.</p>
  <h4>Poin bahasan</h4><p>Call tree menunjukkan siapa memanggil siapa dalam satu hirarki.</p>
  <h4>Definisi &amp; notasi</h4><p>Pastikan setiap POU produksi terhubung ke minimal satu Task aktif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa call tree setiap selesai menambah modul baru.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: FB_Alarm tidak bereaksi karena lupa dipanggil di PRG_Main; langsung terlihat di call tree. Latihan: tanda blok tak pernah dieksekusi? (kunci: tidak muncul di bawah cabang Task aktif).</p>
  <h4>Batas Cakupan</h4><p>Alat audit struktur tercepat.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pengecekan Bab 4. Sumber: John &amp; Tiegelkamp (2010), ed. ke-2, Bab 3.</p>
  </details>
  <details>
  <summary><h3>B. Audit Cross-Reference untuk Mendeteksi Variabel Yatim dan Konflik</h3></summary>
  <p><strong>Catatan:</strong> Mencari seluruh titik Baca (Read) dan Tulis (Write) setiap variabel penting.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menemukan double write, tag tak terpakai, serta dependensi tersembunyi.</p>
  <h4>Poin bahasan</h4><p>Akses Read (kontak/input) dibedakan tegas dari akses Write (koil/output/assign).</p>
  <h4>Definisi &amp; notasi</h4><p>Pastikan setiap output fisik hanya memiliki tepat 1 lokasi Write.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan audit Cross-Reference sebelum komisioning dan setiap revisi besar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bPump1_Run punya 1 Write di FB_Pump dan 6 Read di lampu/HMI. Latihan: jumlah lokasi Write sehat untuk %QX0.1? (kunci: tepat 1 lokasi).</p>
  <h4>Batas Cakupan</h4><p>Keterampilan audit harian di IDE PLC.</p>
  <h4>Keterkaitan</h4><p>Menghindari bug klasik Buku 15. Sumber: Petruzella (2023), ed. ke-6, Bab 13.</p>
  </details>
  <details>
  <summary><h3>C. Peta Daftar Variabel Antarmuka (HMI/SCADA Tag Map)</h3></summary>
  <p><strong>Catatan:</strong> Mendokumentasikan variabel yang diekspos ke layar operator atau histori.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah penghapusan atau penggantian nama tag yang masih dibaca HMI.</p>
  <h4>Poin bahasan</h4><p>Tandai dengan komentar eksplisit [HMI_R], [HMI_RW], atau [ALARM].</p>
  <h4>Definisi &amp; notasi</h4><p>Tag mapping menjadi kontrak resmi tim PLC dan tim SCADA.</p>
  <h4>Rumus &amp; prosedur</h4><p>Koordinasikan setiap perubahan nama tag HMI sebelum mengunduh ke CPU.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: stPump1.rCurrent bertanda [HMI_R] (hanya baca). Latihan: akibat mengganti nama tag HMI tanpa koordinasi? (kunci: tampilan layar rusak/nilai ####).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas protokol OPC UA penuh.</p>
  <h4>Keterkaitan</h4><p>Menjaga integritas antarmuka sistem. Sumber: PLCopen Coding Guidelines v1.0.</p>
  </details>
  <details>
  <summary><h3>D. Menghasilkan Laporan Kode Cetak / PDF untuk Arsip Pabrik</h3></summary>
  <p><strong>Catatan:</strong> Mengekspor dokumentasi resmi proyek saat FAT/SAT untuk tim pemeliharaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan pabrik memiliki salinan terbaca tanpa lisensi IDE.</p>
  <h4>Poin bahasan</h4><p>Isi arsip: Call Tree, I/O List, Kode tiap POU, Daftar Alarm.</p>
  <h4>Definisi &amp; notasi</h4><p>Perbarui arsip cetak/PDF setiap kali ada revisi besar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Simpan salinan PDF di panel listrik dan server arsip teknik pabrik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tim shift malam melacak permisif pompa dari PDF terstruktur. Latihan: waktu terbaik membuat arsip PDF final? (kunci: tepat setelah FAT-SAT tuntas).</p>
  <h4>Batas Cakupan</h4><p>Praktik manajemen dokumentasi proyek.</p>
  <h4>Keterkaitan</h4><p>Mendukung kepatuhan ISO 9001. Sumber: Petruzella (2023), ed. ke-6, Bab 13.</p>
  </details>
  <details>
  <summary><h3>E. Checklist Pembersihan Kode Sebelum Rilis Produksi</h3></summary>
  <p><strong>Catatan:</strong> Menghapus tag cadangan sampah, komentar sementara, dan rung percobaan nonaktif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjamin kode produksi bersih dan profesional.</p>
  <h4>Poin bahasan</h4><p>0 unused warning; 0 penanda tugas belum selesai tertinggal; 0 kode mati di-comment-out panjang.</p>
  <h4>Definisi &amp; notasi</h4><p>Simpan eksperimen lama di riwayat kontrol versi, bukan dikomentari di kode aktif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hapus seluruh variabel percobaan yang tidak terpakai sebelum finalisasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: membersihkan 12 tag percobaan menurunkan warning dari 12 ke 0. Latihan: bahaya meninggalkan kode lama nonaktif di dalam PRG produksi? (kunci: membingungkan teknisi dan berisiko aktif tak sengaja).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 9.</p>
  <h4>Keterkaitan</h4><p>Transisi menuju Bab 10 (Code Review). Sumber: PLCopen Coding Guidelines v1.0.</p>
  </details>
</details>
<details>
<summary><h2>Bab 10: Tinjauan Kode (Code Review) dan Standar Mutu Tim</h2></summary>
<p><strong>Catatan:</strong> Membangun kebiasaan peer review sebelum program diuji pada mesin bertegangan tinggi.</p>
  <details>
  <summary><h3>A. Daftar Periksa Tinjauan Kode 10 Poin untuk POU</h3></summary>
  <p><strong>Catatan:</strong> Instrumen review objektif untuk setiap FC dan FB baru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menangkap cacat desain di meja kerja sebelum komisioning mahal.</p>
  <h4>Poin bahasan</h4><p>Cek: penamaan, header, SRP, enkapsulasi, validasi input, zero global, single write, nilai awal, timer unik, komentar alasan.</p>
  <h4>Definisi &amp; notasi</h4><p>Review sejawat dilakukan sebelum uji beban penuh di pabrik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tandai temuan berdasarkan tingkat keparahan (kritis, mayor, minor).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: review 15 menit pada FB_Valve menangkap ketiadaan timeout feedback. Latihan: mengapa peer review lebih efektif dari cek sendiri? (kunci: rekan mudah melihat asumsi tersembunyi pembuat kode).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sistem manajemen mutu korporat penuh.</p>
  <h4>Keterkaitan</h4><p>Menyatukan kaidah Bab 1-9. Sumber: PLCopen Coding Guidelines v1.0.</p>
  </details>
  <details>
  <summary><h3>B. Menafsirkan Peringatan Kompilator Secara Serius</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan kebijakan Zero-Error dan Zero-Unexplained-Warning.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari bug laten dari konversi tipe data diam-diam.</p>
  <h4>Poin bahasan</h4><p>Warning umum: implicit conversion REAL ke INT, unused variable, divide by zero.</p>
  <h4>Definisi &amp; notasi</h4><p>Lakukan konversi tipe secara eksplisit (misal REAL_TO_INT atau ROUND).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan mengabaikan warning kuning kompilator tanpa alasan tertulis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: konversi diam REAL 3,9 ke INT memotong menjadi 3 bukan 4. Latihan: fungsi aman membulatkan REAL 3,9 ke INT? (kunci: ROUND atau REAL_TO_INT sesuai kebutuhan).</p>
  <h4>Batas Cakupan</h4><p>Disiplin kompilasi bersih.</p>
  <h4>Keterkaitan</h4><p>Mencegah kejutan runtime. Sumber: IEC 61131-3:2025.</p>
  </details>
  <details>
  <summary><h3>C. Mengukur Kompleksitas Rung dan Ukuran POU</h3></summary>
  <p><strong>Catatan:</strong> Batas praktis untuk menandai blok kode yang perlu dipecah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjaga setiap blok terbaca dalam satu layar monitor.</p>
  <h4>Poin bahasan</h4><p>Indikator: &gt; 15-20 parameter I/O, &gt; 10 cabang bersarang, atau &gt; 250 baris kode.</p>
  <h4>Definisi &amp; notasi</h4><p>Gunakan STRUCT untuk merampingkan jumlah parameter I/O.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pecah blok besar menjadi sub-FB kohesif sesuai tanggung jawab.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 28 parameter input diringkas menjadi 3 struct (Cfg, Cmd, Sensor). Latihan: tanda visual blok terlalu kompleks? (kunci: sulit dipahami tanpa menggulir berkali-kali).</p>
  <h4>Batas Cakupan</h4><p>Heuristik praktis pemeliharaan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi SRP Bab 8. Sumber: PLCopen Coding Guidelines v1.0.</p>
  </details>
  <details>
  <summary><h3>D. Menyusun Aturan Proyek Bersama untuk Tim Multi-Insinyur</h3></summary>
  <p><strong>Catatan:</strong> Menyamakan gaya pengkodean agar program 3 insinyur tampak seragam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menekan waktu adaptasi saat serah terima antar insinyur.</p>
  <h4>Poin bahasan</h4><p>Dokumen Coding Standard 2 halaman berisi prefiks, bahasa, UDT, dan header.</p>
  <h4>Definisi &amp; notasi</h4><p>Sertakan 1 FB rujukan sebagai patokan gaya bagi anggota baru.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan penyelarasan aturan di awal proyek sebelum menulis baris pertama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kesepakatan input fail-safe berakhiran _OK mencegah salah tafsir. Latihan: manfaat memiliki 1 FB contoh rujukan? (kunci: menghilangkan perdebatan gaya dan mempercepat keseragaman).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada tim pabrik kecil-menengah.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan Bab 11 (Pengujian Modular). Sumber: PLCopen Coding Guidelines v1.0.</p>
  </details>
  <details>
  <summary><h3>E. Transisi dari Tinjauan Statis ke Pengujian Dinamis</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan hasil code review dengan daftar kasus uji simulator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan setiap jalur logika kritis benar-benar diuji runtime.</p>
  <h4>Poin bahasan</h4><p>Review memeriksa desain; pengujian membuktikan perilaku nyata.</p>
  <h4>Definisi &amp; notasi</h4><p>Tandai batas min/max, timeout, dan fault sebagai kasus uji wajib.</p>
  <h4>Rumus &amp; prosedur</h4><p>Buat daftar test case langsung dari catatan kritis code review.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kondisi Start dan Stop aktif serentak diuji di simulator Bab 11. Latihan: apakah lulus code review menjamin bebas bug runtime? (kunci: tidak, tetap wajib uji dinamis).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 10.</p>
  <h4>Keterkaitan</h4><p>Transisi menuju Bab 11 (Keterujian &amp; Unit Test). Sumber: John &amp; Tiegelkamp (2010), ed. ke-2, Bab 3.</p>
  </details>
</details>
<details>
<summary><h2>Bab 11: Keterujian dan Unit Test Modul PLC</h2></summary>
<p><strong>Catatan:</strong> Pemeliharaan &amp; Kualitas</p>
  <details>
  <summary><h3>A. Prinsip Desain untuk Keterujian (Design for Testability)</h3></summary>
  <p><strong>Catatan:</strong> Dasar</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang POU agar dapat diuji secara terisolasi tanpa ketergantungan perangkat keras fisik.</p>
  <h4>Poin bahasan</h4><p>Injeksi ketergantungan melalui port input/output; penghindaran variabel global tersembunyi; determinisme keluaran berdasarkan status internal dan input.</p>
  <h4>Definisi &amp; notasi</h4><p>Testability: kemudahan verifikasi logika POU secara terisolasi. Seam: titik injeksi sinyal tiruan. Deterministic: input dan state identik selalu menghasilkan output identik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kriteria keterujian: seluruh sinyal eksternal masuk lewat VAR_INPUT/VAR_IN_OUT dan keluar lewat VAR_OUTPUT. Hindari pembacaan langsung alamat fisik %IX/%QX di dalam FB logika.</p>
  <h4>Contoh &amp; latihan</h4><p>FB_MotorControl menerima i_bFeedbackRun sebagai VAR_INPUT, bukan membaca %IX0.3 langsung. Latihan: identifikasi tiga ketergantungan global pada FB pompa lama lalu refactor menjadi port input.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pengujian keandalan mekanik aktuator fisik.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan praktik review kode di Bab 10 menuju otomasi uji. Sumber: John &amp; Tiegelkamp (2010), ed. ke-2, Bab 3; PLCopen Coding Guidelines v1.0.</p>
  <h4>Kesalahan umum</h4><p>Membaca alamat I/O fisik langsung di dalam FB sehingga tidak bisa diuji di simulator tanpa wiring.</p>
  </details>
  <details>
  <summary><h3>B. Simulasi dan Mocking Sinyal I/O</h3></summary>
  <p><strong>Catatan:</strong> Praktik</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuat lapisan stub dan mock untuk meniru perilaku sensor serta aktuator saat uji laboratorium.</p>
  <h4>Poin bahasan</h4><p>Perbedaan stub (respons statis) dan mock (respons dinamis berbasis model fisik); injeksi gangguan (sensor putus, delay respons); isolasi tabel I/O virtual.</p>
  <h4>Definisi &amp; notasi</h4><p>Mock I/O: FB tiruan yang memodelkan respons lapangan, misalnya feedback kontaktor aktif 150 ms setelah perintah start. Stub: nilai konstan untuk satu kasus uji.</p>
  <h4>Rumus &amp; prosedur</h4><p>Model delay sederhana: t_fb = t_cmd + t_delay; jika i_bFaultInject = TRUE maka o_bFeedback = FALSE. Uji respons timeout dalam rentang 1x hingga 2x t_delay.</p>
  <h4>Contoh &amp; latihan</h4><p>FB_MockValve mengubah o_bClosed = FALSE dan o_bOpen = TRUE setelah 2 detik perintah buka. Latihan: rancang mock tangki dengan laju isi 5 L/s dan sensor level atas.</p>
  <h4>Batas Cakupan</h4><p>Bukan simulasi CFD atau digital twin fisika penuh.</p>
  <h4>Keterkaitan</h4><p>Digunakan langsung oleh test harness di subbab 11C. Sumber: Petruzella (2023), ed. ke-6, Bab 13; John &amp; Tiegelkamp (2010), ed. ke-2, Bab 7.</p>
  </details>
  <details>
  <summary><h3>C. Membangun Test Harness untuk Function Block</h3></summary>
  <p><strong>Catatan:</strong> Praktik</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun program penguji (test runner) siklik berbasis state machine untuk memverifikasi FB.</p>
  <h4>Poin bahasan</h4><p>Pola Arrange-Act-Assert pada siklus scan PLC; urutan langkah uji (STEP 0..N); perekaman status lulus/gagal (bPass, bFail, sMessage); timeout per kasus uji.</p>
  <h4>Definisi &amp; notasi</h4><p>Test Harness: PRG atau FB khusus yang memanggil Unit Under Test (UUT) dengan rangkaian vektor input berurutan dan membandingkan output dengan nilai harapan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa kondisi assert setelah sejumlah siklus k: jika q_out = q_expected maka iPassed := iPassed + 1; else iFailed := iFailed + 1 dan catat indeks step gagal.</p>
  <h4>Contoh &amp; latihan</h4><p>PRG_Test_FB_Conveyor mengeksekusi 6 skenario (start normal, stop normal, jam sensor, E-Stop, reset, restart cepat) dalam 120 siklus scan. Latihan: tulis assert untuk deteksi timeout start motor.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan FAT/SAT penuh di lapangan.</p>
  <h4>Keterkaitan</h4><p>Mengandalkan struktur task siklik dari Bab 7 dan prinsip FSM. Sumber: IEC 61131-3:2025, Klausa 6.6; John &amp; Tiegelkamp (2010), ed. ke-2, Bab 7.</p>
  </details>
  <details>
  <summary><h3>D. Boundary Value Testing dan Kasus Tepi</h3></summary>
  <p><strong>Catatan:</strong> Kualitas</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan vektor uji pada batas ekstrem tipe data, rentang analog, dan transisi timer.</p>
  <h4>Poin bahasan</h4><p>Nilai minimum/maksimum tipe INT/REAL; zero-division guard; transisi rising/falling edge satu siklus; overflow accumulator dan wrap-around counter.</p>
  <h4>Definisi &amp; notasi</h4><p>Boundary Value Analysis (BVA): teknik pengujian yang memfokuskan input pada batas bawah, tepat di batas, tepat di atas batas, dan nilai nol.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk rentang analog [L, H], uji minimal: L - epsilon, L, (L+H)/2, H, H + epsilon. Pastikan skala keluaran di-clamp pada [0, 100]% tanpa NaN/INF.</p>
  <h4>Contoh &amp; latihan</h4><p>FB_ScaleAnalog diuji dengan raw = -100, 0, 13824, 27648, 32767 (standar 0..27648). Latihan: uji fungsi rata-rata bergerak saat jumlah sampel n = 0 dan n = kapasitas maksimum.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas uji fuzzing protokol keamanan siber.</p>
  <h4>Keterkaitan</h4><p>Melengkapi test harness 11C dengan kasus uji paling rawan bug. Sumber: Petruzella (2023), ed. ke-6, Bab 9; PLCopen Coding Guidelines v1.0.</p>
  <h4>Kesalahan umum</h4><p>Hanya menguji nilai normal di tengah rentang sehingga pembagian nol atau overflow terlewat saat komisioning.</p>
  </details>
  <details>
  <summary><h3>E. Matriks Keterlacakan dan Laporan Hasil Uji</h3></summary>
  <p><strong>Catatan:</strong> Tata Kelola</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan setiap kasus uji ke spesifikasi fungsional dan menghasilkan rekam jejak teraudit.</p>
  <h4>Poin bahasan</h4><p>Format ID kasus uji (TC-POU-001); pemetaan ke Functional Design Specification (FDS); kriteria lulus/gagal rilis; arsip log uji sebelum commit.</p>
  <h4>Definisi &amp; notasi</h4><p>Traceability Matrix: tabel pemetaan dua arah antara ID kebutuhan FDS, nama POU, ID test case, dan hasil eksekusi aktual.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cakupan kebutuhan (%) = (jumlah kebutuhan dengan minimal 1 test PASS / total kebutuhan fungsional) x 100%. Target rilis produksi minimal 100% kebutuhan kritis.</p>
  <h4>Contoh &amp; latihan</h4><p>Persyaratan FDS-012 (motor berhenti jika feedback hilang &gt; 1,5 s) dipetakan ke TC-MTR-004 (PASS pada simulasi v1.2). Latihan: buat matriks untuk 5 kebutuhan stasiun pengisian.</p>
  <h4>Batas Cakupan</h4><p>Bukan sistem manajemen siklus hidup aplikasi (ALM) perusahaan penuh.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 11 sebelum integrasi kontrol versi di Bab 12. Sumber: IEC 61131-3:2025; John &amp; Tiegelkamp (2010), ed. ke-2, Bab 7.</p>
  </details>
</details>
<details>
<summary><h2>Bab 12: Kontrol Versi, Git/Export Teks, dan Backup Proyek</h2></summary>
<p><strong>Catatan:</strong> Tata Kelola Kode</p>
  <details>
  <summary><h3>A. Tantangan File Proyek Biner PLC dalam Kontrol Versi</h3></summary>
  <p><strong>Catatan:</strong> Dasar</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami alasan proyek IDE PLC biner sulit di-diff/merge dibanding kode teks biasa.</p>
  <h4>Poin bahasan</h4><p>Struktur proyek biner tertutup; konflik merge pada perubahan paralel; ketergantungan versi IDE dan pustaka; risiko kehilangan riwayat perubahan.</p>
  <h4>Definisi &amp; notasi</h4><p>Diff biner: perbandingan byte-per-byte yang tidak menampilkan perubahan logika yang dapat dibaca manusia. Export teks: representasi POU ke XML (PLCopen XML) atau file ST/EXP.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan aturan alur kerja: 1 file POU = 1 file teks hasil export terstruktur; pisahkan file sumber logika dari file cache kompilasi/build lokal.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengekspor FB_Motor.xml (PLCopen TC6 XML) memungkinkan git diff menampilkan perubahan batas timer dari T#2S menjadi T#3S. Latihan: identifikasi tiga ekstensi file cache IDE yang wajib masuk .gitignore.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas konfigurasi server Git enterprise atau CI/CD runner khusus vendor.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar penggunaan ekspor teks di subbab 12B. Sumber: PLCopen Logic / TC6 XML; John &amp; Tiegelkamp (2010), ed. ke-2, Bab 8.</p>
  </details>
  <details>
  <summary><h3>B. Ekspor Teks, Diff, dan Strategi Branching Sederhana</h3></summary>
  <p><strong>Catatan:</strong> Praktik</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan Git untuk melacak perubahan POU teks, membandingkan revisi, dan berkolaborasi aman.</p>
  <h4>Poin bahasan</h4><p>Konvensi pesan commit yang bermakna; branch main stabil vs branch fitur sementara; tag rilis (v1.0.0, v1.1.0); pemeriksaan diff sebelum merge.</p>
  <h4>Definisi &amp; notasi</h4><p>Semantic Versioning (SemVer) untuk proyek PLC: MAJOR.MINOR.PATCH (MAJOR untuk perubahan antarmuka/mesin tidak kompatibel, MINOR fitur baru kompatibel, PATCH perbaikan bug).</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur commit bersih: (1) ekspor POU berubah ke teks, (2) jalankan git diff untuk pastikan tidak ada perubahan tak sengaja, (3) commit dengan format [POU] ringkasan alasan perubahan.</p>
  <h4>Contoh &amp; latihan</h4><p>Commit `[FB_Valve] perbaiki timeout tutup dari 2s ke 3s sesuai komisioning jalur B` disertai tag `v1.2.1`. Latihan: susun strategi penamaan tag untuk 2 lini mesin identik dengan variasi opsi sensor.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas manajemen proyek perangkat lunak skala besar.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan disiplin penamaan Bab 6 ke riwayat perubahan. Sumber: PLCopen Coding Guidelines v1.0; John &amp; Tiegelkamp (2010), ed. ke-2, Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menyimpan banyak salinan folder seperti Proyek_Final_Rev2_Fix_Terbaru tanpa catatan perubahan.</p>
  </details>
  <details>
  <summary><h3>C. Prosedur Backup Otomatis dan Pemulihan Bencana (3-2-1)</h3></summary>
  <p><strong>Catatan:</strong> Operasional</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun prosedur cadangan proyek PLC dan parameter runtime agar pemulihan pabrik cepat.</p>
  <h4>Poin bahasan</h4><p>Prinsip backup 3-2-1; pencadangan sumber kode + nilai parameter retentive/resep; verifikasi checksum SHA-256; jadwal uji restore berkala.</p>
  <h4>Definisi &amp; notasi</h4><p>Backup 3-2-1: 3 salinan data, pada 2 media berbeda, dengan 1 salinan disimpan di luar lokasi (off-site). Retentive snapshot: arsip nilai kalibrasi dan setpoint lapangan terkini.</p>
  <h4>Rumus &amp; prosedur</h4><p>RPO (Recovery Point Objective) = selisih waktu maksimal data hilang yang dapat diterima; pastikan interval backup kurang dari atau sama dengan RPO mesin.</p>
  <h4>Contoh &amp; latihan</h4><p>Backup harian arsip proyek .zip dan ekspor CSV parameter retentive ke NAS lokal dan penyimpanan cloud terenkripsi, lalu uji buka di laptop cadangan tiap kuartal. Latihan: tulis checklist pemulihan PLC pasca penggantian CPU.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pemulihan infrastruktur TI/jaringan pabrik menyeluruh.</p>
  <h4>Keterkaitan</h4><p>Melengkapi kontrol versi sumber kode pada 12B dengan parameter lapangan. Sumber: Petruzella (2023), ed. ke-6, Bab 13.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan Program Offline vs Online di CPU</h3></summary>
  <p><strong>Catatan:</strong> Praktik</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi kesesuaian antara kode di repositori dan program yang benar-benar berjalan di PLC.</p>
  <h4>Poin bahasan</h4><p>Checksum/CRC program; audit perubahan darurat shift malam (online edit); prosedur rekonsiliasi perubahan lapangan kembali ke repositori utama.</p>
  <h4>Definisi &amp; notasi</h4><p>Drift konfigurasi: kondisi saat program aktif di CPU berbeda dengan versi terbaru yang terdokumentasi di repositori kontrol versi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika checksum_CPU != checksum_Repo maka status = DRIFT; lakukan upload pembanding ke branch audit, tinjau perbedaan, lalu merge atau rollback ke versi sah.</p>
  <h4>Contoh &amp; latihan</h4><p>Setelah teknisi menaikkan setpoint timeout di lantai produksi, prosedur rekonsiliasi menangkap diff tersebut dan mencatatnya sebagai rilis v1.2.2. Latihan: susun langkah verifikasi sebelum serah terima shift.</p>
  <h4>Batas Cakupan</h4><p>Bukan sistem audit keamanan siber OT berbasis agen.</p>
  <h4>Keterkaitan</h4><p>Beririsan dengan pemeriksaan lintas referensi di Bab 9. Sumber: Petruzella (2023), ed. ke-6, Bab 13; John &amp; Tiegelkamp (2010), ed. ke-2, Bab 8.</p>
  </details>
  <details>
  <summary><h3>E. Rilis Paket Dokumentasi dan Arsip Serah Terima</h3></summary>
  <p><strong>Catatan:</strong> Tata Kelola</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membundel kode sumber, hasil uji, dan daftar perubahan dalam satu paket rilis terstruktur.</p>
  <h4>Poin bahasan</h4><p>Isi paket rilis (source, archive IDE, release notes, hasil FAT/SAT, daftar parameter); penamaan arsip seragam; tanda tangan persetujuan teknik.</p>
  <h4>Definisi &amp; notasi</h4><p>Release Notes: ringkasan tertulis perubahan fitur, perbaikan bug, dampak antarmuka, dan instruksi migrasi parameter dari versi sebelumnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Format nama arsip rilis: &lt;KodeMesin&gt;_&lt;Versi&gt;_&lt;YYYYMMDD&gt;.zip disertai berkas manifest SHA256SUMS.txt.</p>
  <h4>Contoh &amp; latihan</h4><p>Paket `FILL01_v2.0.0_20261223.zip` memuat arsip proyek, ekspor PLCopen XML, matriks uji TC-FILL, dan catatan rilis migrasi UDT. Latihan: buat kerangka release notes untuk upgrade pustaka motor.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas manajemen perubahan dokumen desain (rumpun Metodologi Perancangan Produk).</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan menuju tata kelola pustaka standar di Bab 13. Sumber: IEC 61131-3:2025; PLCopen Coding Guidelines v1.0.</p>
  </details>
</details>
<details>
<summary><h2>Bab 13: Membangun dan Memelihara Pustaka Standar Perusahaan</h2></summary>
<p><strong>Catatan:</strong> Skalabilitas</p>
  <details>
  <summary><h3>A. Kriteria Kelayakan POU Masuk Pustaka Standar</h3></summary>
  <p><strong>Catatan:</strong> Arsitektur</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan kapan sebuah FC/FB/UDT layak dipromosikan dari proyek lokal ke pustaka perusahaan.</p>
  <h4>Poin bahasan</h4><p>Prinsip Rule of Three (dipakai ulang di 3+ proyek); bebas asumsi perangkat keras spesifik; antarmuka stabil dan terdokumentasi; lulus uji unit penuh.</p>
  <h4>Definisi &amp; notasi</h4><p>Standard Library: kumpulan POU, UDT, dan konstanta terverifikasi yang dapat diimpor ulang lintas proyek tanpa menyalin-tempel kode sumber.</p>
  <h4>Rumus &amp; prosedur</h4><p>Skor kesiapan pustaka: seluruh syarat wajib (generalitas, dokumentasi header, unit test PASS, penamaan standar) bernilai TRUE sebelum rilis v1.0.0.</p>
  <h4>Contoh &amp; latihan</h4><p>FB_MotorDOL yang telah dipakai di 4 lini konveyor dengan interface i_bCmdStart/o_bRun dipromosikan ke Lib_Actuators v1.0.0. Latihan: evaluasi apakah FB khusus mesin pengemas X layak masuk pustaka umum.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas manajemen lisensi perangkat lunak komersial vendor.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan prinsip modularitas Bab 8 dan kontrol versi Bab 12. Sumber: John &amp; Tiegelkamp (2010), ed. ke-2, Bab 3 &amp; 8; PLCopen Coding Guidelines v1.0.</p>
  </details>
  <details>
  <summary><h3>B. Penamaan Namespace dan Pencegahan Benturan Simbol</h3></summary>
  <p><strong>Catatan:</strong> Standar</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengorganisasi POU pustaka ke dalam namespace agar tidak berbenturan dengan kode proyek lokal.</p>
  <h4>Poin bahasan</h4><p>Prefiks pustaka/namespace (mis. LibAct.FB_Valve); pemisahan konstanta publik vs internal; pengaturan visibilitas akses (PUBLIC/INTERNAL/PRIVATE bila didukung).</p>
  <h4>Definisi &amp; notasi</h4><p>Namespace: ruang nama logis yang mengelompokkan tipe data dan POU untuk mencegah tabrakan nama saat beberapa pustaka diimpor sekaligus.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pola referensi eksplisit: &lt;NamaPustaka&gt;.&lt;NamaPOU&gt;; hindari nama generik tanpa prefiks seperti `Scale` atau `Timer` di cakupan global.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengimpor `LibUtil.FC_Scale` dan `VendorX.FC_Scale` dalam satu proyek tetap aman bila dipanggil dengan prefiks namespace eksplisit. Latihan: rancang struktur namespace untuk pustaka aktuator, sensor, dan alarm.</p>
  <h4>Batas Cakupan</h4><p>Detail sintaks namespace berbeda tipis antar IDE (CODESYS/TIA/Studio 5000).</p>
  <h4>Keterkaitan</h4><p>Memperluas konvensi penamaan variabel di Bab 6 ke tingkat pustaka. Sumber: IEC 61131-3:2025, Klausa 6.6; PLCopen Coding Guidelines v1.0.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nama generik di pustaka sehingga bentrok saat proyek mengimpor dua pustaka berbeda.</p>
  </details>
  <details>
  <summary><h3>C. Manajemen Versi dan Kompatibilitas Mundur (Backward Compatibility)</h3></summary>
  <p><strong>Catatan:</strong> Tata Kelola</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperbarui pustaka standar tanpa merusak proyek mesin yang sudah beroperasi di lapangan.</p>
  <h4>Poin bahasan</h4><p>Perbedaan breaking change vs non-breaking change; strategi deprecation bertahap; peminjaman versi (version pinning) per proyek mesin.</p>
  <h4>Definisi &amp; notasi</h4><p>Breaking Change: perubahan yang memaksa pemanggil mengubah kode, misalnya menghapus/mengubah tipe port VAR_INPUT atau mengubah makna bit status.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika perubahan menambah input opsional dengan nilai default aman maka naikkan versi MINOR; jika mengubah/menghapus port atau mengubah perilaku inti maka naikkan versi MAJOR.</p>
  <h4>Contoh &amp; latihan</h4><p>Menambah `i_tDebounce : TIME := T#50MS` pada FB_Sensor menaikkan versi dari v1.2.0 ke v1.3.0 (kompatibel mundur). Latihan: klasifikasikan 5 usulan perubahan pustaka ke MAJOR, MINOR, atau PATCH.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup orkestrasi pembaruan firmware PLC jarak jauh.</p>
  <h4>Keterkaitan</h4><p>Menerapkan SemVer dari subbab 12B pada artefak pustaka. Sumber: John &amp; Tiegelkamp (2010), ed. ke-2, Bab 8; PLCopen Coding Guidelines v1.0.</p>
  </details>
  <details>
  <summary><h3>D. Dokumentasi API dan Panduan Penggunaan Pustaka</h3></summary>
  <p><strong>Catatan:</strong> Dokumentasi</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyediakan lembar referensi singkat untuk setiap POU pustaka agar insinyur baru cepat memakai.</p>
  <h4>Poin bahasan</h4><p>Deskripsi fungsi, diagram blok port I/O, tabel parameter beserta rentang dan nilai default, contoh pemanggilan ST/LD, serta catatan keterbatasan.</p>
  <h4>Definisi &amp; notasi</h4><p>API Reference POU: dokumen teknis terstandar yang menjelaskan kontrak input, output, state internal penting, dan kode kesalahan (error ID) dari suatu FB/FC.</p>
  <h4>Rumus &amp; prosedur</h4><p>Setiap baris tabel parameter wajib memuat: Nama, Arah (IN/OUT/IN_OUT), Tipe Data, Default, Satuan, dan Keterangan Singkat.</p>
  <h4>Contoh &amp; latihan</h4><p>Dokumentasi `FB_PIDCompact` menyertakan rentang `i_rKp` (&gt;= 0.0), kode error `16#0001` (waktu siklus nol), dan cuplikan pemanggilan di ST. Latihan: tulis kartu API lengkap untuk `FB_Valve2Way`.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan manual hardware kartu I/O vendor.</p>
  <h4>Keterkaitan</h4><p>Menstandarkan dokumentasi kode dari Bab 9 untuk konsumen pustaka. Sumber: PLCopen Coding Guidelines v1.0; Bolton (2015), ed. ke-6, Bab 5.</p>
  </details>
  <details>
  <summary><h3>E. Alur Kerja Pembaruan dan Pengujian Regresi Pustaka</h3></summary>
  <p><strong>Catatan:</strong> Kualitas</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan setiap revisi pustaka tetap lolos seluruh uji kasus proyek sebelumnya.</p>
  <h4>Poin bahasan</h4><p>Menjalankan ulang seluruh suite unit test Bab 11; catatan migrasi untuk proyek lama; peninjauan silang (peer review) sebelum publikasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Regression Testing: pengujian ulang seluruh kasus uji lama setelah perubahan kode untuk memastikan perbaikan baru tidak merusak fungsi yang sudah bekerja.</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat publikasi pustaka: 100% unit test lama dan baru berstatus PASS + 0 ERROR/WARN saat kompilasi pada profil CPU target.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebelum merilis Lib_Actuators v2.0.0, suite uji 24 skenario dijalankan otomatis pada dua target CPU dan menghasilkan laporan 24/24 PASS. Latihan: buat checklist rilis pustaka 7 butir.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengujian performa beban jaringan SCADA pabrik.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan pengujian Bab 11 dan rilis Bab 12 ke tata kelola pustaka. Sumber: John &amp; Tiegelkamp (2010), ed. ke-2, Bab 7 &amp; 8.</p>
  </details>
</details>
<details>
<summary><h2>Bab 14: Pengantar Fitur Berorientasi Objek IEC 61131-3</h2></summary>
<p><strong>Catatan:</strong> Tingkat Lanjut</p>
  <details>
  <summary><h3>A. Gambaran Umum Ekstensi OOP pada IEC 61131-3</h3></summary>
  <p><strong>Catatan:</strong> Konsep</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami motivasi dan dukungan OOP (edisi ke-3/ke-4) sebagai pelengkap FB klasik.</p>
  <h4>Poin bahasan</h4><p>Perbandingan FB klasik vs FB berfitur OOP; kapan OOP membantu dan kapan FB sederhana lebih tepat; catatan portabilitas antar vendor IDE.</p>
  <h4>Definisi &amp; notasi</h4><p>OOP IEC 61131-3: perluasan sintaks Function Block dengan pewarisan (EXTENDS), antarmuka (INTERFACE/IMPLEMENTS), METHOD, dan PROPERTY.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan praktis: gunakan FB klasik untuk logika sederhana lintas vendor; terapkan OOP bila keluarga aktuator/sensor memiliki variasi perilaku berulang yang signifikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sistem dengan 3 jenis katup (on/off, analog, tiga posisi), OOP menyatukan kontrak `Open()`/`Close()` melalui interface bersama. Latihan: bandingkan portabilitas fitur OOP pada 2 vendor PLC populer.</p>
  <h4>Batas Cakupan</h4><p>Tingkat pengantar; bukan panduan arsitektur perangkat lunak berorientasi objek penuh.</p>
  <h4>Keterkaitan</h4><p>Membangun di atas fondasi FB dari Bab 3 dan edisi terbaru standar. Sumber: IEC 61131-3:2025, Klausa 6.6; PLCopen Logic.</p>
  </details>
  <details>
  <summary><h3>B. METHOD dan PROPERTY di dalam Function Block</h3></summary>
  <p><strong>Catatan:</strong> Sintaks</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenkapsulasi aksi dan akses data internal FB menggunakan Method dan Property.</p>
  <h4>Poin bahasan</h4><p>Perbedaan pemanggilan FB() siklik vs pemanggilan FB.Method(); akses terkendali Get/Set pada Property; validasi nilai input di dalam Set.</p>
  <h4>Definisi &amp; notasi</h4><p>METHOD: fungsi/prosedur anggota FB yang memiliki akses ke variabel internal FB dan dapat dipanggil sesuai kebutuhan. PROPERTY: pasangan getter/setter yang tampak seperti variabel.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada setter Property `Speed := rVal`, terapkan clamp: jika rVal &lt; 0.0 maka _rSpeed := 0.0; elsif rVal &gt; 100.0 maka _rSpeed := 100.0; else _rSpeed := rVal.</p>
  <h4>Contoh &amp; latihan</h4><p>FB_Drive menyediakan Property `TargetSpeed` dengan validasi batas 0..50 Hz dan Method `ResetFault()` yang hanya aktif saat drive berhenti. Latihan: tulis getter/setter Property `Setpoint` dengan proteksi rentang.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas overload operator atau generics kompleks.</p>
  <h4>Keterkaitan</h4><p>Memperluas konsep enkapsulasi Bab 3 dan validasi batas Bab 11. Sumber: IEC 61131-3:2025, Klausa 6.6.4; John &amp; Tiegelkamp (2010), ed. ke-2, Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan banyak Method berat yang mengabaikan panggilan siklik utama FB sehingga status timer berhenti ter-update.</p>
  </details>
  <details>
  <summary><h3>C. INTERFACE dan IMPLEMENTS (Kontrak Perilaku)</h3></summary>
  <p><strong>Catatan:</strong> Arsitektur</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memisahkan kontrak perilaku dari implementasi konkret perangkat menggunakan INTERFACE.</p>
  <h4>Poin bahasan</h4><p>Mendefinisikan I_Actuator (Method Start, Stop, GetState); implementasi berbeda pada FB_MotorDOL dan FB_MotorVFD; manfaat untuk pengujian dengan mock.</p>
  <h4>Definisi &amp; notasi</h4><p>INTERFACE: kontrak abstrak yang hanya mendeklarasikan tanda tangan Method/Property tanpa isi kode maupun penyimpanan data internal.</p>
  <h4>Rumus &amp; prosedur</h4><p>FB pengoordinasi cukup memegang referensi `itfDrive : I_Actuator`; pemanggilan `itfDrive.Start()` bekerja untuk semua FB yang mengimplementasikan `I_Actuator`.</p>
  <h4>Contoh &amp; latihan</h4><p>Stasiun konveyor dapat menerima `FB_MotorDOL`, `FB_MotorVFD`, atau `FB_MockActuator` tanpa mengubah logika stasiun. Latihan: rancang interface `I_SensorDigital` dengan 2 method inti.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pola desain Gang of Four tingkat lanjut secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Mendukung teknik mocking dan DI yang dibahas pada subbab 11A-11B. Sumber: IEC 61131-3:2025, Klausa 6.6.5; PLCopen Coding Guidelines v1.0.</p>
  </details>
  <details>
  <summary><h3>D. Pewarisan dengan EXTENDS dan Pemakaian SUPER</h3></summary>
  <p><strong>Catatan:</strong> Sintaks</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memakai ulang perilaku dasar FB induk dan menambahkan spesialisasi pada FB turunan.</p>
  <h4>Poin bahasan</h4><p>Hierarki dangkal (maksimal 2-3 tingkat); pemanggilan SUPER^() untuk menjalankan logika induk; override method dengan hati-hati.</p>
  <h4>Definisi &amp; notasi</h4><p>EXTENDS: kata kunci pewarisan agar FB turunan otomatis memiliki variabel dan method FB induk. SUPER^: penunjuk ke implementasi induk dari dalam FB turunan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hindari rantai pewarisan lebih dari 3 lapis; utamakan komposisi (FB di dalam FB) apabila hubungan antar komponen adalah 'memiliki' bukan 'adalah jenis dari'.</p>
  <h4>Contoh &amp; latihan</h4><p>FB_MotorWithBrake menggunakan `EXTENDS FB_MotorBase`, memanggil `SUPER^()` untuk kontrol kontaktor lalu menambahkan jeda pelepasan rem 200 ms. Latihan: gambar diagram kelas sederhana untuk keluarga FB pompa.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas multiple inheritance karena IEC 61131-3 membatasi satu induk langsung.</p>
  <h4>Keterkaitan</h4><p>Menjaga prinsip SRP dan keterbacaan kode dari Bab 8. Sumber: IEC 61131-3:2025, Klausa 6.6.4; John &amp; Tiegelkamp (2010), ed. ke-2, Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Membuat hierarki pewarisan terlalu dalam sehingga alur eksekusi sulit dilacak teknisi pemeliharaan.</p>
  </details>
  <details>
  <summary><h3>E. Pertimbangan Praktis Pemeliharaan OOP di Lantai Produksi</h3></summary>
  <p><strong>Catatan:</strong> Operasional</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyeimbangkan manfaat abstraksi OOP dengan kemudahan debugging oleh teknisi lapangan.</p>
  <h4>Poin bahasan</h4><p>Pemantauan nilai online saat debug; larangan pemanggilan pointer/dynamic memory tak terkontrol; dokumentasi diagram kelas ringkas; kesiapan tim.</p>
  <h4>Definisi &amp; notasi</h4><p>Readability trade-off: peningkatan abstraksi mengurangi duplikasi kode tetapi dapat menyulitkan pelacakan nilai aktual bila debugger tidak menampilkan jalur instansi secara jelas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan emas: setiap pemakaian OOP wajib lulus uji keterbacaan tim pemeliharaan dan melarang alokasi memori dinamis (__NEW/__DELETE, ekstensi vendor seperti CODESYS) dalam loop kontrol siklik.</p>
  <h4>Contoh &amp; latihan</h4><p>Proyek lini pengisian memakai FB klasik untuk interlock keselamatan dan OOP ringan (`INTERFACE` + 1 lapis `EXTENDS`) hanya pada modul manajemen perangkat. Latihan: buat matriks keputusan FB klasik vs OOP untuk tim Anda.</p>
  <h4>Batas Cakupan</h4><p>Bukan standar wajib untuk seluruh aplikasi PLC industri.</p>
  <h4>Keterkaitan</h4><p>Menutup fondasi teori sebelum studi kasus terpadu di Bab 15. Sumber: PLCopen Coding Guidelines v1.0; IEC 61131-3:2025.</p>
  </details>
</details>
<details>
<summary><h2>Bab 15: Studi Kasus Terpadu: Arsitektur Modular Stasiun Pengisian Otomatis</h2></summary>
<p><strong>Catatan:</strong> Studi Kasus</p>
  <details>
  <summary><h3>A. Spesifikasi Proses dan Dekomposisi Modul Fungsional</h3></summary>
  <p><strong>Catatan:</strong> Analisis</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan kebutuhan mesin pengisian botol otomatis menjadi pohon POU dan UDT terstruktur.</p>
  <h4>Poin bahasan</h4><p>Alur proses (konveyor masuk, deteksi botol, katup isi, tutup, konveyor keluar); identifikasi batas keselamatan dan interlock; daftar modul FC/FB/PRG.</p>
  <h4>Definisi &amp; notasi</h4><p>Dekomposisi fungsional: pemecahan sistem fisik menjadi modul perangkat lunak yang selaras dengan sub-perakitan mekanis (station-based architecture).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kapasitas target: 60 botol/menit -&gt; waktu siklus rata-rata t_cyc = 60 / 60 = 1,0 s/botol. Total waktu aksi stasiun harus kurang dari 0,85 s dengan margin 15%.</p>
  <h4>Contoh &amp; latihan</h4><p>Stasiun dipecah menjadi 4 modul utama: `FB_Conveyor`, `FB_FillNozzle`, `FB_Capper`, dan `PRG_LineCoordinator` ditambah `UDT_BottleData`. Latihan: tambahkan modul `FB_Rejector` untuk botol gagal.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup perhitungan mekanika fluida nosel atau perancangan pneumatik detail.</p>
  <h4>Keterkaitan</h4><p>Menerapkan prinsip dekomposisi Bab 8 dan UDT Bab 5. Sumber: Petruzella (2023), ed. ke-6, Bab 5 &amp; 9; John &amp; Tiegelkamp (2010), ed. ke-2, Bab 3.</p>
  </details>
  <details>
  <summary><h3>B. Perancangan UDT dan Kontrak Antarmuka Antar Modul</h3></summary>
  <p><strong>Catatan:</strong> Desain</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang struktur data UDT terstandar untuk komunikasi bersih antara koordinator dan FB perangkat.</p>
  <h4>Poin bahasan</h4><p>UDT_DeviceCmd (Start, Stop, Reset, AutoMode), UDT_DeviceSts (Ready, Running, Fault, FaultID), UDT_Recipe (TargetVolume, FillTimeout, SpeedPct).</p>
  <h4>Definisi &amp; notasi</h4><p>Interface Contract: kesepakatan struktur data masuk dan keluar antar modul sehingga setiap tim dapat mengembangkan FB secara paralel tanpa konflik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pisahkan perintah dan status menjadi dua UDT berbeda (`inCmd : UDT_DeviceCmd`, `outSts : UDT_DeviceSts`) agar arah aliran data tegas dan mudah dipantau.</p>
  <h4>Contoh &amp; latihan</h4><p>`FB_FillNozzle` menerima `stCmd : UDT_ValveCmd` dan `stRecipe : UDT_FillRecipe`, lalu mengembalikan `stSts : UDT_ValveSts` termasuk `rActualVolume`. Latihan: lengkapi struktur `UDT_LineSummary` untuk HMI.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan layar grafis SCADA/HMI.</p>
  <h4>Keterkaitan</h4><p>Menggunakan teknik pengelompokan data UDT dari Bab 5. Sumber: IEC 61131-3:2025, Klausa 6.4; PLCopen Coding Guidelines v1.0.</p>
  </details>
  <details>
  <summary><h3>C. Konfigurasi Task dan Prioritas Eksekusi Stasiun</h3></summary>
  <p><strong>Catatan:</strong> Integrasi</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan masing-masing POU stasiun ke task dengan periode scan sesuai dinamika fisiknya.</p>
  <h4>Poin bahasan</h4><p>Task cepat (10 ms) untuk penghitung aliran pulsa dan katup isi presisi; task utama (50 ms) untuk koordinasi urutan; task lambat (200 ms) untuk statistik dan HMI.</p>
  <h4>Definisi &amp; notasi</h4><p>Multi-tasking deterministik: penempatan logika berkecepatan tinggi terpisah dari tugas pelaporan lambat agar jitter waktu respons katup tetap minimal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat utilisasi CPU: sum(WCET_i / T_i) kurang dari atau sama dengan 0,70. Contoh: (1,5/10) + (8/50) + (12/200) = 0,15 + 0,16 + 0,06 = 0,37 (aman).</p>
  <h4>Contoh &amp; latihan</h4><p>Pemanggilan `FB_FillNozzle` berada pada `Tsk_Fast_10ms`, `PRG_LineCoordinator` pada `Tsk_Main_50ms`, dan agregasi produksi pada `Tsk_Slow_200ms`. Latihan: hitung ulang utilisasi bila Tsk_Fast diturunkan ke 5 ms.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sinkronisasi distributed clock jaringan EtherCAT.</p>
  <h4>Keterkaitan</h4><p>Menerapkan penjadwalan task dan prioritas Bab 7. Sumber: IEC 61131-3:2025, Klausa 6.7; John &amp; Tiegelkamp (2010), ed. ke-2, Bab 4.</p>
  </details>
  <details>
  <summary><h3>D. Implementasi Instansiasi FB dan Pemakaian Ulang Jalur Ganda</h3></summary>
  <p><strong>Catatan:</strong> Implementasi</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menginstansiasi FB stasiun yang sama untuk dua jalur pengisian paralel tanpa duplikasi kode.</p>
  <h4>Poin bahasan</h4><p>Array of FB instances (`arrFillStation : ARRAY[1..2] OF FB_FillNozzle`); pemetaan I/O terpisah di PRG_IO_Mapping; parameter resep independen.</p>
  <h4>Definisi &amp; notasi</h4><p>Instansiasi ganda: satu definisi `FB_FillNozzle` menciptakan dua blok memori independen sehingga timer, volume terhitung, dan status error jalur 1 tidak mengganggu jalur 2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Loop terstruktur: FOR i := 1 TO 2 DO arrFillStation[i](stCmd := stCmd[i], stRecipe := stRec[i]); END_FOR; menjaga kode ringkas dan simetris.</p>
  <h4>Contoh &amp; latihan</h4><p>Penambahan jalur ke-3 hanya membutuhkan perubahan batas konstanta `cMaxLanes := 3` dan pemetaan tabel I/O baru. Latihan: identifikasi variabel mana yang tidak boleh diletakkan sebagai VAR_GLOBAL pada kasus multi-jalur.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penjadwalan produksi MES lintas pabrik.</p>
  <h4>Keterkaitan</h4><p>Membuktikan efisiensi reuse FB Bab 3 dan penamaan Bab 6. Sumber: John &amp; Tiegelkamp (2010), ed. ke-2, Bab 3; Bolton (2015), ed. ke-6, Bab 5.</p>
  </details>
  <details>
  <summary><h3>E. Verifikasi Simulasi Terpadu dan Pengujian Skenario Gangguan</h3></summary>
  <p><strong>Catatan:</strong> Pengujian</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji keseluruhan stasiun menggunakan mock I/O sebelum uji fisik (FAT).</p>
  <h4>Poin bahasan</h4><p>Skenario normal 100 botol berturut-turut; skenario gangguan (botol miring, katup macet terbuka, E-Stop ditekan tengah pengisian, listrik pulih).</p>
  <h4>Definisi &amp; notasi</h4><p>Integration Test: pengujian interaksi lintas modul (koordinator + aktuator + mock I/O) untuk menangkap bug sinkronisasi waktu atau race condition.</p>
  <h4>Rumus &amp; prosedur</h4><p>Indikator lulus FAT virtual: 0 error kompilasi, 100% skenario gangguan menghasilkan safe-state dalam kurang dari 1 siklus scan koordinator, dan tidak ada latch alarm nyangkut pasca reset.</p>
  <h4>Contoh &amp; latihan</h4><p>Simulasi katup macet terbuka memicu `FaultID := 16#0201` dalam 500 ms dan menutup katup pengaman utama secara otomatis. Latihan: susun tabel hasil uji untuk 6 skenario gangguan.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan uji keselamatan fungsional (SIL/PL) fisik.</p>
  <h4>Keterkaitan</h4><p>Menyatukan teknik unit test Bab 11 pada level sistem. Sumber: Petruzella (2023), ed. ke-6, Bab 13; John &amp; Tiegelkamp (2010), ed. ke-2, Bab 7.</p>
  </details>
</details>
<details>
<summary><h2>Bab 16: Diagnostik, Fault Handling, dan Penanganan Alarm Terpusat</h2></summary>
<p><strong>Catatan:</strong> Keandalan</p>
  <details>
  <summary><h3>A. Arsitektur Penanganan Kesalahan Berlapis pada POU</h3></summary>
  <p><strong>Catatan:</strong> Arsitektur</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun struktur deteksi, klasifikasi, dan pelaporan error yang seragam di seluruh FB.</p>
  <h4>Poin bahasan</h4><p>Tiga tingkat keparahan (Warning, Controlled Stop, Emergency Stop); kode ErrorID heksadesimal terstruktur; pembedaan fault aktif vs fault latched.</p>
  <h4>Definisi &amp; notasi</h4><p>Error Latching: mekanisme menahan sinyal kesalahan meskipun kondisi pemicu sesaat sudah hilang, hingga operator melakukan perintah Reset yang sah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Skema ErrorID 16-bit: byte atas = ID modul (mis. 0x01 Motor, 0x02 Katup), byte bawah = kode gangguan (0x01 Feedback timeout, 0x02 Overload).</p>
  <h4>Contoh &amp; latihan</h4><p>Motor 1 kehilangan feedback menampilkan `16#0101` dan mengunci status `bFault := TRUE` sampai operator menekan Reset saat `bRunCmd = FALSE`. Latihan: rancang peta ErrorID untuk 4 jenis perangkat.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas protokol keselamatan keras (Safety PLC / PROFIsafe).</p>
  <h4>Keterkaitan</h4><p>Melanjutkan studi kasus Bab 15 pada aspek keandalan. Sumber: PLCopen Coding Guidelines v1.0; Petruzella (2023), ed. ke-6, Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengosongkan status error otomatis saat sensor berkedip pulih sehingga akar masalah tidak pernah terbaca operator.</p>
  </details>
  <details>
  <summary><h3>B. Deteksi Anomali Waktu (Watchdog dan Timeout Feedback)</h3></summary>
  <p><strong>Catatan:</strong> Implementasi</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan timer pengawas di dalam FB untuk mendeteksi aktuator macet atau sensor putus.</p>
  <h4>Poin bahasan</h4><p>Perhitungan timeout perintah vs feedback; toleransi jitter mekanik; debouncing sinyal sensor berisik sebelum memicu alarm.</p>
  <h4>Definisi &amp; notasi</h4><p>Feedback Watchdog: timer TON yang mulai menghitung saat perintah aktif dan status aktual belum cocok dengan perintah.</p>
  <h4>Rumus &amp; prosedur</h4><p>bFaultTimeout := TON(IN := (bCmd AND NOT bFbk), PT := tTimeout).Q; tetapkan tTimeout minimal 1,5x waktu gerak mekanis terburuk.</p>
  <h4>Contoh &amp; latihan</h4><p>Silinder pneumatik dengan waktu langkah normal 0,8 s diberi `tTimeout := T#1500MS` untuk mencegah false alarm saat tekanan udara turun tipis. Latihan: tambahkan debounce 50 ms pada sensor batas.</p>
  <h4>Batas Cakupan</h4><p>Bukan pemeliharaan prediktif berbasis machine learning.</p>
  <h4>Keterkaitan</h4><p>Menerapkan penggunaan instansi TON lokal dari Bab 3. Sumber: Bolton (2015), ed. ke-6, Bab 7; Petruzella (2023), ed. ke-6, Bab 7.</p>
  </details>
  <details>
  <summary><h3>C. Modul Manajer Alarm Terpusat (FB_AlarmManager)</h3></summary>
  <p><strong>Catatan:</strong> Arsitektur</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengumpulkan status fault dari seluruh stasiun ke satu modul manajer alarm dengan stempel waktu.</p>
  <h4>Poin bahasan</h4><p>Buffer array alarm terurut (FIFO/ring buffer); status aktif, acknowledged, cleared; penekanan alarm kaskade (first-out detection).</p>
  <h4>Definisi &amp; notasi</h4><p>First-Out Alarm: fitur yang menandai gangguan pertama yang muncul agar teknisi tidak bingung oleh puluhan alarm turunan akibat mesin berhenti mendadak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat `bAnyFault` transisi FALSE-&gt;TRUE, simpan `uiFirstFaultID := uiCurrentFaultID` dan kunci hingga `bAckReset` aktif.</p>
  <h4>Contoh &amp; latihan</h4><p>Ketika tekanan udara jatuh, `FB_AlarmManager` menandai `Low Air Pressure` sebagai first-out alih-alih 6 alarm silinder timeout yang muncul menyusul. Latihan: rancang UDT_AlarmEntry berisi ID, severity, dan timestamp.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup konfigurasi server historis alarm SCADA.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan UDT Bab 5 dan koordinasi Bab 15. Sumber: John &amp; Tiegelkamp (2010), ed. ke-2, Bab 3; Petruzella (2023), ed. ke-6, Bab 13.</p>
  </details>
  <details>
  <summary><h3>D. Diagnostik Waktu Eksekusi Task dan Deteksi Overrun</h3></summary>
  <p><strong>Catatan:</strong> Pemantauan</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memantau beban CPU dan waktu eksekusi POU secara berkala guna mencegah overrun siklik.</p>
  <h4>Poin bahasan</h4><p>Pembacaan durasi scan aktual, minimum, dan maksimum; penghitung task overrun; flag peringatan saat utilisasi melewati ambang 80%.</p>
  <h4>Definisi &amp; notasi</h4><p>Diagnostik runtime task (merujuk definisi Task Overrun di Bab 7C): pembacaan blok/API sistem di dalam program untuk memantau durasi eksekusi aktual terhadap batas periode.</p>
  <h4>Rumus &amp; prosedur</h4><p>Margin waktu (%) = ((T_period - t_exec_max) / T_period) x 100%. Batas desain statis aman utilisasi &lt;= 70% (margin &gt;= 30%, lihat Bab 7E dan 15C), sedangkan peringatan operasional runtime aktif saat margin &lt; 20% (utilisasi &gt; 80%).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika `Tsk_Fast_10ms` mencatat `t_exec_max = 8,4 ms`, margin tinggal 16% sehingga sistem memicu warning optimasi kode. Latihan: identifikasi loop mana yang paling mungkin memperpanjang scan maksimum.</p>
  <h4>Batas Cakupan</h4><p>API pembacaan diagnostik task berbeda nama antar vendor PLC.</p>
  <h4>Keterkaitan</h4><p>Melengkapi perhitungan utilisasi statis Bab 7 dan Bab 15C dengan pemantauan runtime. Sumber: IEC 61131-3:2025, Klausa 6.7; John &amp; Tiegelkamp (2010), ed. ke-2, Bab 4.</p>
  </details>
  <details>
  <summary><h3>E. Prosedur Reset Aman dan Pemulihan Operasi (Recovery)</h3></summary>
  <p><strong>Catatan:</strong> Operasional</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan pemulihan pasca gangguan tidak menyebabkan gerakan tak terduga atau produk rusak.</p>
  <h4>Poin bahasan</h4><p>Syarat reset (E-Stop pulih, kondisi bahaya bersih, perintah manual dilepas); transisi state ke Safe Idle sebelum Auto; pencatatan jejak reset.</p>
  <h4>Definisi &amp; notasi</h4><p>Safe Recovery: proses mengembalikan mesin dari status Fault ke Ready tanpa langsung mengaktifkan aktuator fisik tanpa izin ulang operator.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kondisi izin reset: bCanReset := bResetPulse AND bSafetyOK AND NOT bActiveCause AND (eState = FAULT).</p>
  <h4>Contoh &amp; latihan</h4><p>Setelah kemacetan botol dibersihkan dan tombol Reset ditekan, stasiun masuk ke `IDLE`, bukan langsung memutar konveyor sebelum tombol Start ditekan kembali. Latihan: gambar diagram transisi Fault-Idle-Auto.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan analisis risiko keselamatan mesin ISO 12100.</p>
  <h4>Keterkaitan</h4><p>Menutup aspek keandalan sebelum strategi refaktor Bab 17. Sumber: Petruzella (2023), ed. ke-6, Bab 13; PLCopen Coding Guidelines v1.0.</p>
  </details>
</details>
<details>
<summary><h2>Bab 17: Strategi Refaktor Program Monolitik Lama ke Modular</h2></summary>
<p><strong>Catatan:</strong> Transformasi</p>
  <details>
  <summary><h3>A. Audit Awal dan Identifikasi Bau Kode (Code Smells) PLC</h3></summary>
  <p><strong>Catatan:</strong> Analisis</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali gejala program lama yang membutuhkan refaktor agar mudah dipelihara.</p>
  <h4>Poin bahasan</h4><p>POU tunggal lebih dari 500 rung/baris; copy-paste blok motor identik; variabel global tanpa prefix; timer global dipakai lintas bagian; ketiadaan komentar.</p>
  <h4>Definisi &amp; notasi</h4><p>Code Smell PLC: indikator struktural pada kode yang masih berjalan benar namun meningkatkan risiko bug dan memperlambat modifikasi di masa depan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prioritas refaktor = Dampak Frekuensi Perubahan x Tingkat Risiko Bug. Fokus pada blok yang paling sering diubah atau paling sering mengalami downtime.</p>
  <h4>Contoh &amp; latihan</h4><p>Ditemukan `PRG_Main` berisi 1.200 rung dengan 8 salinan logika konveyor yang berbeda tipis akibat tambalan lapangan. Latihan: audit satu program contoh dan daftarkan 5 bau kode teratas.</p>
  <h4>Batas Cakupan</h4><p>Tidak mewajibkan penulisan ulang mesin yang stabil dan tidak pernah diubah.</p>
  <h4>Keterkaitan</h4><p>Menerapkan kriteria review kode Bab 10 untuk evaluasi program warisan. Sumber: John &amp; Tiegelkamp (2010), ed. ke-2, Bab 3 &amp; 8; PLCopen Coding Guidelines v1.0.</p>
  </details>
  <details>
  <summary><h3>B. Pola Strangler Fig untuk Refaktor Bertahap Tanpa Downtime Besar</h3></summary>
  <p><strong>Catatan:</strong> Strategi</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengganti bagian demi bagian program monolitik secara aman sambil menjaga perilaku produksi tetap identik.</p>
  <h4>Poin bahasan</h4><p>Isolasi satu sub-proses; bungkus perilaku lama dalam uji karakterisasi; ganti dengan FB modular baru; verifikasi keluaran paralel sebelum memutus kode lama.</p>
  <h4>Definisi &amp; notasi</h4><p>Characterization Test: uji yang merekam perilaku aktual kode lama (termasuk kasus tepi) sebagai acuan bahwa kode hasil refaktor bertindak identik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tahapan bertahap: (1) backup penuh, (2) uji karakterisasi, (3) ekstrak 1 FB/UDT, (4) jalankan uji banding, (5) commit per langkah kecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Program pengemas lama direfaktor per stasiun selama 3 jendela pemeliharaan akhir pekan, mulai dari modul konveyor masuk hingga unit pelabelan. Latihan: susun urutan prioritas ekstraksi 4 modul.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pergantian perangkat keras CPU/rack I/O.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan pengujian Bab 11 dan kontrol versi Bab 12 untuk manajemen risiko. Sumber: John &amp; Tiegelkamp (2010), ed. ke-2, Bab 8.</p>
  </details>
  <details>
  <summary><h3>C. Ekstraksi Logika Berulang menjadi FC dan FB Parameterisasi</h3></summary>
  <p><strong>Catatan:</strong> Praktik</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah potongan logika salin-tempel menjadi satu FC atau FB yang dapat dipanggil ulang.</p>
  <h4>Poin bahasan</h4><p>Identifikasi bagian yang konstan vs bervariasi (alamat I/O, timer, batas); angkat bagian bervariasi menjadi VAR_INPUT/VAR_OUTPUT; hapus kode duplikat.</p>
  <h4>Definisi &amp; notasi</h4><p>Parameterisasi: proses memisahkan algoritma inti (tetap) dari konfigurasi spesifik instansi (variabel input).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pengurangan ukuran kode (%) = ((baris_sebelum - baris_sesudah) / baris_sebelum) x 100%; idealnya mempertahankan kejelasan logika 100%.</p>
  <h4>Contoh &amp; latihan</h4><p>8 blok pengendali motor (total 320 rung) diringkas menjadi 1 `FB_Motor` (45 rung) + 8 panggilan instansi berlabel jelas. Latihan: identifikasi parameter yang perlu diekstrak dari 3 blok pemanas.</p>
  <h4>Batas Cakupan</h4><p>Hindari abstraksi berlebihan untuk blok yang hanya dipakai sekali dengan logika sangat unik.</p>
  <h4>Keterkaitan</h4><p>Menerapkan prinsip DRY dari Bab 8 dan pembangunan FB Bab 3. Sumber: PLCopen Coding Guidelines v1.0; Bolton (2015), ed. ke-6, Bab 5.</p>
  </details>
  <details>
  <summary><h3>D. Migrasi Variabel Global Lepas menjadi UDT dan Pemetaan I/O Terpusat</h3></summary>
  <p><strong>Catatan:</strong> Praktik</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merapikan ratusan tag global tak terstruktur menjadi struktur data UDT dan satu lapisan I/O mapping.</p>
  <h4>Poin bahasan</h4><p>Pembuatan `PRG_IO_Mapping` khusus untuk memisahkan alamat `%IX/%QX` dari logika; pengelompokan tag terkait ke `UDT`; pembaruan referensi lintas proyek.</p>
  <h4>Definisi &amp; notasi</h4><p>I/O Abstraction Layer: POU tunggal yang menerjemahkan sinyal fisik mentah menjadi sinyal logis bermakna (mis. `stConv.bPartPresent`).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan pasca migrasi: 0 alamat fisik mentah (`%IX`/`%QX`/`%IW`/`%QW`) boleh muncul di luar `PRG_IO_Mapping`.</p>
  <h4>Contoh &amp; latihan</h4><p>Pergantian tipe sensor NPN ke PNP cukup mengubah satu baris negasi di `PRG_IO_Mapping` tanpa menyentuh `FB_Conveyor`. Latihan: petakan 6 alamat fisik ke struktur `UDT_ConveyorIO`.</p>
  <h4>Batas Cakupan</h4><p>Tag yang terikat ke alamat absolut HMI/SCADA lama perlu dicatat di tabel alias selama masa transisi.</p>
  <h4>Keterkaitan</h4><p>Memperluas praktik UDT Bab 5 dan keterujian Bab 11A. Sumber: Petruzella (2023), ed. ke-6, Bab 4; IEC 61131-3:2025.</p>
  </details>
  <details>
  <summary><h3>E. Validasi Pasca Refaktor dan Uji Regresi Lapangan</h3></summary>
  <p><strong>Catatan:</strong> Kualitas</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan kode hasil refaktor lulus pengujian fungsional, waktu siklus, dan persetujuan operator.</p>
  <h4>Poin bahasan</h4><p>Perbandingan waktu siklus scan sebelum vs sesudah; uji kering (dry run); uji produksi awal terkawal; penyimpanan snapshot rilis baru di Git.</p>
  <h4>Definisi &amp; notasi</h4><p>Golden Run: pengujian produksi singkat terpantau menggunakan produk uji standar untuk memastikan performa mesin tidak menurun pasca refaktor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kriteria selesai refaktor: waktu scan maksimal &lt;= 1,05x baseline lama (atau lebih cepat), 0 regression bug pada suite uji, dan arsip rilis tersimpan aman.</p>
  <h4>Contoh &amp; latihan</h4><p>Setelah refaktor, waktu scan rata-rata turun dari 24 ms ke 18 ms dan teknisi menemukan gangguan sensor 3x lebih cepat berkat struktur alarm seragam. Latihan: susun lembar checklist persetujuan dry run.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pelatihan manajemen mutu ISO 9001.</p>
  <h4>Keterkaitan</h4><p>Menutup siklus transformasi sebelum penutup Buku 18 di Bab 18. Sumber: John &amp; Tiegelkamp (2010), ed. ke-2, Bab 7 &amp; 8.</p>
  </details>
</details>
<details>
<summary><h2>Bab 18: Penutup, Checklist Kesiapan Produksi, dan Transisi ke Buku 19</h2></summary>
<p><strong>Catatan:</strong> Penutup</p>
  <details>
  <summary><h3>A. Sintesis Arsitektur Modular PLC End-to-End</h3></summary>
  <p><strong>Catatan:</strong> Ringkasan</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyatukan seluruh konsep POU, UDT, penamaan, task, pengujian, dan kontrol versi dalam satu peta utuh.</p>
  <h4>Poin bahasan</h4><p>Hubungan hierarkis Configuration -&gt; Resource -&gt; Task -&gt; PRG -&gt; FB/FC -&gt; UDT; peran pustaka standar; siklus pengembangan aman dari desain hingga arsip.</p>
  <h4>Definisi &amp; notasi</h4><p>Arsitektur Modular PLC: pendekatan desain sistem otomasi yang terbagi menjadi unit independen, terstandar, teruji, dan mudah dilacak versinya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Formula kematangan kode PLC: Keterbacaan (Bab 6, 9) + Modularitas (Bab 2-5, 8) + Determinisme (Bab 7) + Keterujian &amp; Versi (Bab 11-12).</p>
  <h4>Contoh &amp; latihan</h4><p>Diagram arsitektur satu halaman stasiun pengisian menjadi template baku proyek pabrik baru. Latihan: buat peta arsitektur satu halaman untuk mesin paling dikenal di tempat kerja Anda.</p>
  <h4>Batas Cakupan</h4><p>Rangkuman konseptual tanpa menambah sintaks bahasa baru.</p>
  <h4>Keterkaitan</h4><p>Merangkum Bab 1 hingga Bab 17 sebagai acuan cepat. Sumber: IEC 61131-3:2025; John &amp; Tiegelkamp (2010), ed. ke-2, Bab 1-8.</p>
  </details>
  <details>
  <summary><h3>B. Checklist Kesiapan Produksi (Production Readiness) Program PLC</h3></summary>
  <p><strong>Catatan:</strong> Tata Kelola</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyediakan daftar periksa final sebelum program PLC diunduh dan dijalankan untuk produksi penuh.</p>
  <h4>Poin bahasan</h4><p>Pengecekan struktur POU, penamaan variabel, ketiadaan dead code, konfigurasi task/watchdog, hasil unit test, backup 3-2-1, dan catatan rilis.</p>
  <h4>Definisi &amp; notasi</h4><p>Quality Gate: titik pemeriksaan wajib dengan kriteria biner LULUS/GAGAL sebelum rilis kode masuk ke tahap komisioning atau produksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Seluruh butir kritis (keselamatan, I/O mapping, error latching, unit test, backup, Git tag) wajib bernilai 100% LULUS sebelum serah terima.</p>
  <h4>Contoh &amp; latihan</h4><p>Proyek `FILL01 v2.0.0` melampirkan checklist 15 butir yang ditandatangani insinyur otomasi dan supervisor pemeliharaan sebelum uji coba massal. Latihan: sesuaikan checklist dengan standar internal pabrik Anda.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan sertifikasi keselamatan fungsional pihak ketiga.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan seluruh standar mutu Bab 6-17. Sumber: PLCopen Coding Guidelines v1.0; Petruzella (2023), ed. ke-6, Bab 13.</p>
  </details>
  <details>
  <summary><h3>C. Panduan Singkat Onboarding Teknisi dan Pemeliharaan</h3></summary>
  <p><strong>Catatan:</strong> Operasional</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memudahkan teknisi baru memahami struktur program PLC modular dalam waktu singkat.</p>
  <h4>Poin bahasan</h4><p>Struktur folder proyek standar; lokasi I/O mapping, FB perangkat, dan manajer alarm; cara membaca ErrorID dan cross-reference saat troubleshooting.</p>
  <h4>Definisi &amp; notasi</h4><p>Playbook Pemeliharaan: panduan ringkas 2-4 halaman yang menjelaskan arsitektur kode, alat bantu diagnosis, dan prosedur pemulihan aman.</p>
  <h4>Rumus &amp; prosedur</h4><p>Target KPI onboarding: teknisi baru dapat menemukan asal satu sinyal output fisik hingga logika pemicunya dalam waktu kurang dari 5 menit.</p>
  <h4>Contoh &amp; latihan</h4><p>Lembar quick-start menunjukkan alur `Alarm HMI -&gt; ErrorID -&gt; FB_AlarmManager -&gt; FB_Device -&gt; PRG_IO_Mapping`. Latihan: uji waktu pencarian sinyal oleh rekan tim yang belum melihat proyek.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup panduan pelatihan mekanik/kelistrikan panel.</p>
  <h4>Keterkaitan</h4><p>Memaksimalkan manfaat dokumentasi Bab 9 dan diagnostik Bab 16. Sumber: John &amp; Tiegelkamp (2010), ed. ke-2, Bab 3 &amp; 8.</p>
  </details>
  <details>
  <summary><h3>D. Daftar Periksa Audit Mandiri Kualitas Kode Tahunan</h3></summary>
  <p><strong>Catatan:</strong> Tata Kelola</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjaga kualitas repositori dan pustaka PLC tetap bersih seiring penambahan fitur di pabrik.</p>
  <h4>Poin bahasan</h4><p>Peninjauan drift offline vs online CPU; pembersihan POU usang; pembaruan dokumentasi API pustaka; uji pemulihan backup tahunan.</p>
  <h4>Definisi &amp; notasi</h4><p>Technical Debt Review: evaluasi berkala atas kompromi sementara (hotfix lapangan) agar segera dirapikan kembali menjadi kode standar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jadwalkan minimal 1 audit rekonsiliasi per kuartal untuk lini kritis dan 1 uji restore backup penuh per tahun.</p>
  <h4>Contoh &amp; latihan</h4><p>Audit kuartalan menemukan 2 parameter timeout yang diubah di lapangan, lalu disinkronkan ke repositori Git sebagai v2.0.1. Latihan: jadwalkan kalender pemeliharaan repositori 12 bulan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas audit kepatuhan TI/ISO 27001 menyeluruh.</p>
  <h4>Keterkaitan</h4><p>Menjaga keberlanjutan prinsip Bab 12 dan Bab 13. Sumber: PLCopen Coding Guidelines v1.0; Petruzella (2023), ed. ke-6, Bab 13.</p>
  </details>
  <details>
  <summary><h3>E. Peta Transisi Menuju Buku 19 dan Rumpun Otomasi Lanjutan</h3></summary>
  <p><strong>Catatan:</strong> Transisi</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan kemampuan organisasi program PLC di Buku 18 menuju topik komunikasi, HMI/SCADA, atau kontrol lanjutan di buku berikutnya.</p>
  <h4>Poin bahasan</h4><p>Kesiapan struktur UDT dan tag untuk integrasi HMI/SCADA; manfaat pemisahan task untuk jaringan industri; daftar bacaan lanjutan resmi.</p>
  <h4>Definisi &amp; notasi</h4><p>Integration Readiness: kesiapan antarmuka data POU (status, perintah, alarm, parameter) untuk diekspos ke layar operator dan sistem pengumpul data.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan setiap stasiun memiliki minimal satu UDT ringkasan status terstruktur agar pemetaan tag komunikasi ke lapisan di atasnya berjalan mulus.</p>
  <h4>Contoh &amp; latihan</h4><p>Struktur `UDT_LineSummary` dari Bab 15 siap dibaca langsung oleh HMI/SCADA atau gateway industri tanpa merombak logika kontrol inti. Latihan: siapkan daftar 10 tag utama untuk dashboard operator.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas detail protokol komunikasi lapangan (dibahas pada buku selanjutnya dalam rumpun PLC, SCADA, dan Otomasi Pabrik).</p>
  <h4>Keterkaitan</h4><p>Menutup Buku 18 dan menjembatani ke Buku 19 pada rumpun PLC, SCADA, dan Otomasi Pabrik. Sumber: IEC 61131-3:2025; Petruzella (2023), ed. ke-6.</p>
  </details>
</details>

<h2>Daftar Pustaka</h2>
<ul>
<li>Bolton, W. (2015). <em>Programmable Logic Controllers</em> (ed. ke-6). Newnes / Elsevier.</li>
<li>IEC 61131-3:2025. <em>Programmable controllers - Part 3: Programming languages</em> (ed. ke-4.0). International Electrotechnical Commission. https://webstore.iec.ch/en/publication/68533</li>
<li>John, K.-H., &amp; Tiegelkamp, M. (2010). <em>IEC 61131-3: Programming Industrial Automation Systems</em> (ed. ke-2). Springer.</li>
<li>Petruzella, F. D. (2023). <em>Programmable Logic Controllers</em> (ed. ke-6). McGraw-Hill LLC.</li>
<li>PLCopen. <em>PLCopen Logic / IEC 61131-3 &amp; Coding Guidelines v1.0</em>. https://www.plcopen.org/standards/logic/</li>
</ul>
