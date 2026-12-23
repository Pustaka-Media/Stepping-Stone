<h1>Timer, Counter, dan Register PLC: Instruksi Data dan Aritmatika</h1>

<h2>Daftar Bab Buku 17</h2>

<p><strong>Batas Cakupan:</strong> Instruksi tingkat lanjut: move, arithmetic (ADD/SUB/MUL/DIV), compare (&gt;, &lt;, =, &lt;&gt;), konversi tipe data, logika bit pada kata (AND/OR/XOR/SHIFT/ROTATE), register dan array; sequencer dan shift-register untuk proses batch sederhana; instruksi pengendalian program (JMP, SBR, MCR); penggunaan data terstruktur dan UDT tingkat pengantar; diagnosis register online. TIDAK membahas bahasa FBD/ST secara penuh (milik Buku 16 (Kontrol Mekatronika dan Robotika)), tidak membahas komunikasi data antar PLC (milik Buku 20 (Kontrol Mekatronika dan Robotika)), dan tidak membahas pemrosesan sinyal digitalisasi mendalam (milik rumpun Sensor dan Aktuator dan rumpun Teori Sistem Kendali).</p>

<h2>Daftar Pustaka Utama</h2>
<ul>
  <li>IEC 61131-3:2025. <em>Programmable controllers — Part 3: Programming languages</em> (Edition 4.0, diterbitkan 22 Mei 2025, ISBN 978-2-8327-0436-3). International Electrotechnical Commission. <a href="https://webstore.iec.ch/en/publication/68533">https://webstore.iec.ch/en/publication/68533</a></li>
  <li>Bolton, W. (2015). <em>Programmable Logic Controllers</em> (6th ed., ISBN 978-0-12-802929-9). Newnes / Elsevier. <a href="https://shop.elsevier.com/books/programmable-logic-controllers/bolton/978-0-12-802929-9">https://shop.elsevier.com/books/programmable-logic-controllers/bolton/978-0-12-802929-9</a></li>
  <li>Petruzella, F. D. (2023). <em>Programmable Logic Controllers</em> (6th ed., ISBN 978-1-265-15049-5). McGraw Hill Education. <a href="https://www.mheducation.com/highered/product/programmable-logic-controllers-petruzella.html">https://www.mheducation.com/highered/product/programmable-logic-controllers-petruzella.html</a></li>
</ul>

<details>
<summary><h2>Bab 1: Peta Arsitektur Memori, Register, dan Tipe Data Dasar PLC</h2></summary>

<p><strong>Catatan:</strong> Bab ini memetakan bagaimana PLC modern menyimpan nilai biner di dalam bit, byte, word, dan double word serta memperkenalkan jangkauan tipe data dasar IEC 61131-3 sebagai fondasi seluruh instruksi data dan aritmatika.</p>

  <details>
  <summary><h3>A. Hierarki Bit, Byte, Word, dan Double Word pada Memori PLC</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengelompokkan satuan penyimpanan memori PLC dari bit tunggal hingga double word dan menghitung kapasitas nilai kombinasinya.</p>

  <h4>Poin bahasan</h4>
  <p>Definisi bit (1 biner), nibble (4 bit), byte (8 bit), word (16 bit), dan double word (32 bit); hubungan alamat memori berbasis tag (IEC 61131-3) dan alamat klasik (mis. N7:0, MW10); dampak lebar kata terhadap resolusi angka.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>1 byte = 8 bit; 1 word = 16 bit; 1 dword = 32 bit; jumlah kombinasi keadaan = 2^n untuk n bit.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung jumlah keadaan tak bertanda: K = 2^n. Langkah: (1) identifikasi lebar register n dalam bit, (2) evaluasi 2^n, (3) tentukan nilai maksimum unsigned = 2^n − 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Register 16-bit menyimpan 2^16 = 65.536 kombinasi (0 hingga 65.535 bila unsigned). Register 8-bit hanya menyimpan 2^8 = 256 kombinasi (0 hingga 255). Latihan: hitung jumlah kombinasi dan nilai maksimum tak bertanda untuk register 12-bit.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas arsitektur bus perangkat keras mikroprosesor atau perancangan PCB CPU.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat wajib bagi Subbab 1B (bilangan bertanda) dan seluruh bab aritmatika (Bab 5–6). Sumber: Bolton (2015).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan satu register word 16-bit dengan satu nilai desimal 16 digit atau mengira MW10 dan MW11 tidak saling tumpang tindih pada PLC berbasis alamat byte (pada sistem byte-addressed, MW10 menempati byte 10 dan 11).</p>

  </details>

  <details>
  <summary><h3>B. Representasi Bilangan Tak Bertanda dan Bertanda (Two's Complement)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan rentang nilai bilangan bulat signed dan unsigned serta membaca bit tanda (MSB) dengan metode komplemen dua.</p>

  <h4>Poin bahasan</h4>
  <p>Konvensi Most Significant Bit (MSB) sebagai tanda (0 = positif/nol, 1 = negatif); perhitungan komplemen dua (balik semua bit lalu tambah 1); mengapa INT 16-bit memiliki batas negatif −32.768 tetapi positif hanya +32.767.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>INT (16-bit signed): −32.768 s.d. +32.767; UINT (16-bit unsigned): 0 s.d. 65.535; DINT (32-bit signed): −2.147.483.648 s.d. +2.147.483.647.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rentang signed n-bit: [−2^(n−1), +2^(n−1) − 1]. Konversi negatif: (1) tulis biner nilai positif, (2) komplemen satu (inversi 0↔1), (3) tambah 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Nilai −5 dalam byte 8-bit: +5 = 0000_0101₂ → inversi = 1111_1010₂ → tambah 1 = 1111_1011₂ (FB₁₆). Uji balik: MSB = 1, inversi+1 = 0000_0101₂ = 5. Latihan: tulis representasi 8-bit two's complement untuk −12.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas aritmatika biner titik tetap kustom pada FPGA.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi Subbab 1A dan mencegah salah tafsir hasil pengurangan negatif pada Bab 5 serta pembandingan signed/unsigned pada Bab 7. Sumber: IEC 61131-3 (2025).</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis bit tanda 1 di MSB tanpa melakukan komplemen dua sehingga nilai −5 terbaca keliru sebagai 1000_0101₂.</p>

  </details>

  <details>
  <summary><h3>C. Tipe Data Pecahan (REAL/LREAL) dan Format IEEE 754 Tingkat Pengantar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan secara ringkas struktur bit floating-point 32-bit (REAL), presisi digit signifikan, dan batasan ketepatannya pada penjumlahan kumulatif.</p>

  <h4>Poin bahasan</h4>
  <p>Komponen IEEE 754 single-precision (1 bit tanda, 8 bit eksponen, 23 bit mantisa); presisi sekitar 6–7 digit desimal signifikan; perbedaan REAL (32-bit) dan LREAL (64-bit, ~15–16 digit signifikan); alasan angka seperti 0,1 tidak selalu eksak dalam biner.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>REAL (32-bit float); LREAL (64-bit double); galat pembulatan relatif (machine epsilon ≈ 1,19 × 10⁻⁷ untuk REAL).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan pemilihan tipe: gunakan DINT untuk penghitung diskrit (total produk/pulsa encoder) dan REAL untuk besaran fisika kontinu (suhu, tekanan, laju alir); hindari menjumlahkan nilai sangat kecil (mis. 0,01) jutaan kali ke akumulator REAL besar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bila akumulator produksi berformat REAL sudah mencapai 16.777.216 (2²⁴), penambahan +1,0 tidak lagi mengubah nilainya karena jarak antar-bilangan representable sudah ≥ 2,0! Untuk totalizer jutaan unit, gunakan DINT atau LREAL. Latihan: sebutkan tipe data paling tepat untuk menghitung 50 juta botol per tahun.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas pembuktian bit denormalisasi atau NaN/Infinity perangkat keras secara mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar penting untuk pemilihan tipe data pada pembagian Bab 5D, scaling Bab 6B, dan konversi Bab 8. Sumber: IEC 61131-3 (2025).</p>

  <h4>Kesalahan umum</h4>
  <p>Menguji kesamaan dua bilangan REAL memakai instruksi EQU (=) secara eksak tanpa pita toleransi (deadband).</p>

  </details>

  <details>
  <summary><h3>D. Notasi Biner, Heksadesimal, dan BCD pada Tampilan Register Online</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengonversi cepat nilai register antar-basis biner, heksadesimal (Hex), desimal, dan Binary Coded Decimal (BCD) saat memantau PLC.</p>

  <h4>Poin bahasan</h4>
  <p>Pengelompokan 4 bit (nibble) ke satu digit heksadesimal (0–F); sifat BCD di mana tiap 4 bit hanya mewakili digit 0–9 (kode A–F tidak sah); kapan layar HMI/thumbwheel lama masih memakai BCD.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Awalan IEC 61131-3: 2# (biner), 16# (heksadesimal), 10# (desimal); BCD 16-bit (rentang 0000–9999).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Konversi biner→hex: kelompokkan dari LSB tiap 4 bit lalu petakan ke tabel 0–F. Contoh: 1011_0100₂ = B4₁₆ = 11×16 + 4 = 180₁₀.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Register status menampilkan 16#01A3. Konversi ke biner: 0000_0001_1010_0011₂ (bit aktif: bit 0, 1, 5, 7, dan 8). Dalam desimal tak bertanda: 256 + 128 + 32 + 2 + 1 = 419. Latihan: konversikan 16#00F5 ke biner 16-bit dan desimal.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup interpretasi angka pada monitor register lokal; penyandian karakter string UTF-8 tingkat lanjut berada di luar fokus buku.</p>

  <h4>Keterkaitan</h4>
  <p>Dibutuhkan langsung pada masking logika bit Bab 9 dan diagnosis online Bab 18. Sumber: Petruzella (2023).</p>

  <h4>Kesalahan umum</h4>
  <p>Membaca angka 16#0012 sebagai 12 desimal padahal nilainya adalah 18 desimal, atau mengira BCD 16-bit mampu menyimpan 65.535.</p>

  </details>

  <details>
  <summary><h3>E. Siklus Scan PLC dan Dampaknya terhadap Pembaruan Nilai Register</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan urutan eksekusi scan (Baca Input → Eksekusi Program → Tulis Output) dan efek pembacaan register lintas rung.</p>

  <h4>Poin bahasan</h4>
  <p>Konsep image table input/output; sifat sinkron (akhir scan) vs asinkron pada beberapa PLC modern; alasan satu instruksi MOVE atau ADD di rung atas langsung mengubah nilai yang dibaca rung di bawahnya pada siklus scan yang sama.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>T_scan waktu siklus scan [ms]; urutan evaluasi kiri-ke-kanan, atas-ke-bawah pada Ladder Diagram.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah analisis rung: telusuri nilai sebuah register berurutan dari rung pertama ke rung terakhir dalam satu scan; tandai setiap instruksi penulisan (destructive write) yang menimpa nilai lama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada T_scan = 5 ms, bila rung 1 mengisi Register_A = 100 lalu rung 4 menghitung Register_B = Register_A × 2, maka pada scan yang sama Register_B bernilai 200. Bila rung 4 berada sebelum rung 1, Register_B baru berubah pada scan berikutnya (+5 ms). Latihan: sebutkan satu risiko jika dua rung berbeda sama-sama menulis ke register perintah yang sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penjadwalan tugas multi-task real-time kompleks atau komunikasi fieldbus (milik Buku 20).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi kunci memahami timer (Bab 2), counter (Bab 3), urutan subrutin (Bab 15), dan jebakan scan di Bab 20. Sumber: Bolton (2015).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira seluruh rung pada Ladder Diagram tereksekusi serentak paralel seperti gerbang logika listrik keras.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Timer PLC: TON, TOF, TP, dan Timer Retentif (RTO)</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan struktur register internal timer IEC 61131-3 (PT, ET, IN, Q), perhitungan presisi waktu tunda berbasis waktu scan, serta perbedaan operasional antara TON, TOF, TP, dan timer retentif.</p>

  <details>
  <summary><h3>A. Anatomi Blok Timer IEC: Preset (PT), Elapsed (ET), Input (IN), dan Output (Q)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan hubungan keempat parameter wajib timer serta perbedaan representasi basis waktu klasik (ms/s/mnt) dan tipe TIME modern.</p>

  <h4>Poin bahasan</h4>
  <p>Makna PT (Preset Time / target durasi), ET (Elapsed Time / waktu berjalan), IN (pemicu enable), dan Q (status selesai/aktif); perbedaan penamaan vendor (DN/TT/EN pada Rockwell vs Q/ET pada IEC/Siemens).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>PT [ms atau s]; ET [ms atau s]; IN [BOOL]; Q [BOOL]; tipe waktu T#5s atau T#500ms.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan pembaruan: pada setiap scan saat timer aktif, ET bertambah sebesar Δt = T_now − T_prev hingga mencapai PT, lalu dibatasi ET = PT. Pastikan PT > 0 untuk mencegah aktivasi seketika.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Timer dengan PT = T#4s dijalankan pada scan 10 ms. Setelah 250 scan (2,50 s), ET = 2.500 ms dan Q masih FALSE. Setelah 400 scan (4,00 s), ET = 4.000 ms dan Q menjadi TRUE. Latihan: tuliskan padanan bit EN, TT, dan DN pada logika IEC memakai IN, Q, dan ET.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup konfigurasi interupsi timer perangkat keras sub-mikrodetik.</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan konsep siklus scan dari Subbab 1E dan menjadi dasar operasi TON, TOF, TP, serta RTO di Subbab 2B–2E. Sumber: IEC 61131-3 (2025).</p>

  <h4>Kesalahan umum</h4>
  <p>Menaruh instruksi timer di dalam cabang kondisional yang jarang dipanggil (atau subrutin yang tidak aktif) lalu mengharapkan nilai ET tetap berjalan normal.</p>

  </details>

  <details>
  <summary><h3>B. Timer On-Delay (TON): Diagram Waktu dan Aplikasi Tunda Start</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis diagram waktu TON dan merancang logika tunda nyala untuk start motor berurutan maupun debounce sensor mekanis.</p>

  <h4>Poin bahasan</h4>
  <p>Perilaku TON saat IN berubah FALSE→TRUE (ET mulai menghitung ke PT, Q tetap FALSE sampai ET = PT); reset seketika (ET = 0, Q = FALSE) bila IN kembali FALSE sebelum maupun sesudah selesai; aplikasi pembersih getaran tombol (debounce).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>TON; syarat Q = TRUE ialah IN = TRUE dan ET ≥ PT.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah perancangan TON: (1) tentukan sinyal pemicu IN, (2) tetapkan durasi PT sesuai kebutuhan proses/debounce, (3) hubungkan Q ke koil beban atau syarat langkah selanjutnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sensor fotolistrik di konveyor menerima gangguan lewat kilat benda kecil selama 80 ms, sedangkan kaleng asli memblokir sensor minimal 350 ms. Memasang TON dengan PT = T#200ms menyaring gangguan 80 ms dan hanya mengaktifkan Q saat kaleng asli hadir. Latihan: gambarkan status ET dan Q bila IN aktif 150 ms, mati 50 ms, lalu aktif 250 ms pada PT = T#200ms.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya untuk penundaan perangkat lunak; sirkuit penghentian darurat (E-Stop) wajib memakai relay keselamatan bersertifikat.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pola timer paling umum dan dipakai ulang sebagai penjeda langkah batch di Bab 13. Sumber: Petruzella (2023).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengharapkan Q tetap menyala meskipun sinyal IN sudah terputus sekejap; untuk menahan sinyal setelah IN mati gunakan Latch atau TOF.</p>

  </details>

  <details>
  <summary><h3>C. Timer Off-Delay (TOF): Tunda Mati untuk Kipas Pendingin dan Konveyor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan perilaku unik TOF di mana output Q langsung menyala saat IN aktif dan baru mulai menghitung mundur ketika IN berubah TRUE→FALSE.</p>

  <h4>Poin bahasan</h4>
  <p>Transisi Q = TRUE seketika saat IN = TRUE; mulai perhitungan ET saat IN turun ke FALSE; Q kembali FALSE setelah ET = PT; reset hitungan ET jika IN aktif kembali sebelum waktu habis.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>TOF; pemicu waktu pada tepi turun (falling edge) sinyal IN.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pemakaian TOF: (1) verifikasi kondisi awal PLC saat pertama kali masuk mode RUN (IN = FALSE, Q = FALSE), (2) hubungkan sinyal selesai kerja ke IN, (3) set PT sebesar durasi pendinginan atau pengosongan jalur.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Setelah mesin pemanas dimatikan (IN turun dari TRUE ke FALSE), kipas pendingin tetap berputar selama 60 detik memakai TOF dengan PT = T#60s. Pada detik ke-20 bila operator menyalakan kembali mesin, ET ter-reset ke 0 dan kipas terus berputar. Latihan: sebutkan mengapa TOF lebih rawan kebingungan saat proses debugging dibanding TON.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pemodelan pendinginan termal konveksi motor secara fisik.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi TON (Subbab 2B) dan kontras dengan pulsa durasi tetap TP (Subbab 2D). Sumber: Bolton (2015).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai kontak Normally Closed untuk memicu TON tanpa menyadari bahwa logika awal saat PLC baru menyala dapat langsung memicu waktu tunda palsu.</p>

  </details>

  <details>
  <summary><h3>D. Timer Pulsa (TP) dan Pembuatan Sinyal Kedip (Blink/Oscillator)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan timer TP untuk menghasilkan pulsa berdurasi pasti terlepas dari panjang input pemicu, serta merangkai dua timer menjadi osilator lampu alarm.</p>

  <h4>Poin bahasan</h4>
  <p>Perbedaan TP terhadap TON/TOF: setelah dipicu tepi naik IN, Q aktif selama tepat PT walau IN berubah-ubah (non-retriggerable); rangkaian dua TON saling reset untuk menghasilkan sinyal kedip duty cycle fleksibel (T_ON dan T_OFF).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>TP; periode osilator T = T_ON + T_OFF; duty cycle = T_ON / (T_ON + T_OFF) × 100%.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rangkaian kedip dua TON: TON_1 (PT = T_OFF, dipicu oleh NOT TON_2.Q) memicu TON_2 (PT = T_ON). Output lampu diambil dari TON_1.Q sehingga berkedip stabil.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk alarm lampu 1 Hz dengan duty cycle 40%, tetapkan T_ON = 400 ms dan T_OFF = 600 ms. Periode total T = 400 + 600 = 1.000 ms (1 Hz). Latihan: hitung T_ON dan T_OFF untuk kedip 2 Hz dengan duty cycle 50%.</p>

  <h4>Batas Cakupan</h4>
  <p>Akurasi kedip bergantung pada waktu siklus scan PLC; untuk sinyal frekuensi tinggi gunakan output PWM perangkat keras.</p>

  <h4>Keterkaitan</h4>
  <p>Sinyal kedip sering digabungkan dengan pembanding Bab 7 dan simulasi diagnosis alarm Bab 18. Sumber: IEC 61131-3 (2025).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira mengaktifkan ulang input IN di tengah pulsa TP akan memperpanjang durasi output Q; pada standar IEC, TP tidak memperpanjang waktu saat Q sedang TRUE.</p>

  </details>

  <details>
  <summary><h3>E. Timer Retentif (RTO) dan Kalkulasi Error Akibat Waktu Scan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan timer retentif yang mempertahankan nilai akumulasi ET saat input enable terputus, serta menghitung batas galat waktu maksimum akibat siklus scan.</p>

  <h4>Poin bahasan</h4>
  <p>Kebutuhan pelacakan total jam kerja kumulatif pompa/pemanas atau proses pencampuran yang dapat dijeda; kewajiban instruksi RESET eksplisit pada RTO; batas atas galat pencacahan waktu = hingga 1–2 × T_scan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>RTO (Retentive Timer On); input R (Reset); batas ketidakpastian Δt_err ≈ T_scan [ms].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi persentase galat: %Err = (T_scan / PT) × 100%. Langkah: pastikan nilai PT jauh lebih besar daripada T_scan (minimal ≥ 20× T_scan) agar ketelitian waktu ≥ 95%.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pompa dijalankan dalam tiga sesi: 120 s, 180 s, lalu di-pause, kemudian 300 s lagi. RTO dengan PT = T#600s menjumlahkan ET = 120 + 180 + 300 = 600 s lalu mengaktifkan Q. Bila T_scan = 20 ms dan PT = 100 ms, galat relatif mencapai 20% — terlalu kasar! Latihan: hitung galat maksimum bila T_scan = 8 ms dan PT = 2,0 s.</p>

  <h4>Batas Cakupan</h4>
  <p>Baterai/memori retentif fisik PLC tidak dibahas detail pada level rangkaian elektronika.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan prinsip retensi data sebelum pembahasan counter akumulasi (Bab 3) dan pencatat jam kerja berbasis DINT (Bab 5). Sumber: Petruzella (2023).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memasang kondisi RESET untuk RTO sehingga setelah selesai satu kali, output Q terus menyala permanen pada siklus produksi berikutnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Counter PLC: CTU, CTD, CTUD, dan Cascade Penghitung</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas instruksi pencacah peristiwa diskrit (CTU, CTD, CTUD), syarat deteksi tepi naik (edge trigger), penggunaan kombinasi timer–counter untuk durasi sangat panjang, serta pencegahan overrun nilai preset.</p>

  <details>
  <summary><h3>A. Counter Naik (CTU): Deteksi Tepi Naik dan Struktur Register PV/CV</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mekanisme penambahan CV tepat satu kali per transisi FALSE→TRUE pada input CU serta reset melalui input R.</p>

  <h4>Poin bahasan</h4>
  <p>Definisi PV (Preset Value), CV (Current Value), CU (Count Up), R (Reset), dan Q (output tercapai saat CV ≥ PV); mengapa sensor yang menempel lama selama 50 scan hanya dihitung satu kali berkat deteksi tepi internal.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>CTU; syarat Q = TRUE ialah CV ≥ PV; tipe standar PV/CV adalah INT (maks +32.767) atau DINT.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pemakaian: (1) pastikan sensor input bebas bouncing (pakai filter atau TON debounce bila perlu), (2) set PV sesuai target kemasan/batch, (3) aktifkan R untuk mengembalikan CV ke 0 dan Q ke FALSE.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sensor botol mendeteksi 12 botol menuju satu kardus (CTU, PV = 12). Botol ke-12 membuat CV = 12 dan Q = TRUE untuk memicu pendorong kardus; setelah kardus keluar, sensor konfirmasi memicu R sehingga CV kembali 0. Latihan: apa yang terjadi pada CTU bila botol ke-13 lewat sebelum R sempat diaktifkan?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup High-Speed Counter (HSC) perangkat keras untuk encoder di atas batas frekuensi scan.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi dasar timer di Bab 2 dan digunakan kembali dalam pemrosesan batch pada Bab 13 dan Bab 19. Sumber: IEC 61131-3 (2025).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghubungkan input CTU langsung ke tombol/limit switch bergetar tanpa debounce sehingga satu tekanan terbaca menjadi 3–5 hitungan.</p>

  </details>

  <details>
  <summary><h3>B. Counter Turun (CTD): Pelacakan Sisa Stok dan Slot Gudang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang logika hitung mundur menggunakan CTD dengan instruksi muat nilai awal (LD / Load) untuk memantau sisa item atau kapasitas buffer.</p>

  <h4>Poin bahasan</h4>
  <p>Parameter CD (Count Down), LD (Load PV ke CV), PV, CV, dan Q (aktif saat CV ≤ 0); aplikasi kontrol kapasitas area parkir/konveyor penampung serta deteksi stok kosong.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>CTD; syarat Q = TRUE ialah CV ≤ 0; nilai awal diinisialisasi saat LD = TRUE.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja CTD: (1) isi PV dengan kapasitas penuh awal (mis. 50 palet), (2) aktifkan pulsa LD saat pengisian ulang untuk menyalin PV→CV, (3) setiap item keluar memicu CD sehingga CV turun 1 hingga mencapai 0 (Q = TRUE = habis).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Silinder pengumpan memiliki 24 pegas (PV = 24, LD diaktifkan sehingga CV = 24). Setelah 24 pulsa CD, CV = 0 dan Q menyalakan lampu 'Isi Ulang'. Bila operator menambah pulsa CD tanpa mengisi ulang, CV menjadi −1 (bila signed). Latihan: rancang syarat agar mesin berhenti sebelum CV bernilai negatif.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya untuk pencacahan unit diskrit berkecepatan lebih rendah dari setengah frekuensi scan (≤ 1 / (2·T_scan)).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pasangan alami bagi CTU dan bergabung dalam blok CTUD pada Subbab 3C. Sumber: Bolton (2015).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengaktifkan input LD di awal operasi sehingga CV mulai dari 0 dan output Q langsung menyala.</p>

  </details>

  <details>
  <summary><h3>C. Counter Naik–Turun (CTUD) untuk Pemantauan Jumlah Barang Aktif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan CTUD guna menghitung jumlah produk yang sedang berada di dalam zona proses (masuk minus keluar) secara real-time.</p>

  <h4>Poin bahasan</h4>
  <p>Interaksi simultan CU, CD, R (reset ke 0), LD (muat ke PV), serta dua output QU (CV ≥ PV) dan QD (CV ≤ 0); pentingnya menangani kejadian datang bersamaan (CU dan CD sama-sama tepi naik pada satu scan).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>CTUD; jumlah isi aktif = CV; batas kapasitas penuh = PV; QU (penuh), QD (kosong).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan desain CTUD: (1) pastikan sensor masuk dan sensor keluar tidak salah baca ganda, (2) periksa prioritas vendor ketika CU dan CD aktif bersamaan (banyak PLC mengeksekusi net delta = 0 atau R mengalahkan LD), (3) gunakan QU untuk menahan konveyor hulu bila zona penuh.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Oven pengering menampung maksimum 20 nampan (PV = 20). Jika 14 nampan masuk lalu 6 keluar, CV = 14 − 6 = 8. Saat 12 nampan lagi masuk (CV = 20), QU menjadi TRUE dan pintu masuk ditutup sementara. Latihan: bila pada 1 jam terjadi 120 masuk dan 103 keluar dari kondisi awal CV = 0, tentukan nilai CV dan status QU/QD.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pemodelan antrean stokastik atau simulasi aliran produksi.</p>

  <h4>Keterkaitan</h4>
  <p>Berhubungan langsung dengan pembandingan batas (Bab 7) dan buffer array (Bab 11). Sumber: IEC 61131-3 (2025).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan dua counter terpisah (satu CTU dan satu CTD) lalu mengurangkan nilainya tanpa reset sinkron sehingga nilai lama meluap melampaui 32.767.</p>

  </details>

  <details>
  <summary><h3>D. Cascading Counter dan Kombinasi Timer–Counter untuk Durasi Sangat Panjang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkai dua counter atau satu timer dengan satu counter untuk melampaui batas maksimum 16-bit (32.767) atau mengukur durasi berhari-hari.</p>

  <h4>Poin bahasan</h4>
  <p>Keterbatasan tipe INT 16-bit pada PLC lama; teknik cascade (Q dari Counter 1 menjadi CU bagi Counter 2 lalu mereset Counter 1); kombinasi TON 1 menit + CTU 1.440 hitungan untuk menghitung 24 jam.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Total hitungan = (CV_2 × PV_1) + CV_1; untuk jam kerja: 1 jam = 60 menit = 3.600 detik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah cascade: (1) pilih faktor kelipatan rapi di Counter 1 (mis. PV_1 = 1.000), (2) hubungkan Counter_1.Q ke Counter_2.CU sekaligus reset Counter_1, (3) pastikan durasi pulsa reset cukup jelas sehingga Counter_2 mendeteksi tepi naik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk menghitung 125.430 kaleng memakai counter INT 16-bit: gunakan PV_1 = 1.000. Setelah 125 putaran penuh dan 430 tambahan, CV_2 = 125 dan CV_1 = 430 → total = (125 × 1.000) + 430 = 125.430. Latihan: tentukan PV_1 dan PV_2 bila Anda ingin membuat alarm perawatan tiap 180 hari menggunakan TON ber-PT = T#1h.</p>

  <h4>Batas Cakupan</h4>
  <p>Pada PLC 32-bit modern, penggunaan satu register DINT tunggal umumnya lebih sederhana untuk hitungan di bawah 2 miliar.</p>

  <h4>Keterkaitan</h4>
  <p>Meneruskan materi RTO Subbab 2E dan membandingkannya dengan aritmatika DINT pada Bab 5. Sumber: Petruzella (2023).</p>

  <h4>Kesalahan umum</h4>
  <p>Mereset Counter 1 di rung sebelum Counter 2 membaca Counter_1.Q sehingga pulsa carry hilang dan Counter 2 selalu bernilai 0.</p>

  </details>

  <details>
  <summary><h3>E. Batas Frekuensi Pencacahan terhadap Waktu Siklus Scan PLC</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung frekuensi pulsa maksimum yang dapat dicacah andal oleh instruksi counter standar perangkat lunak agar tidak ada pulsa yang hilang.</p>

  <h4>Poin bahasan</h4>
  <p>Prinsip pencuplikan diskrit siklus scan: satu pulsa harus cukup lama pada status ON dan OFF agar terdeteksi (minimal > T_scan untuk tiap fase, sehingga periode minimum T_pulsa ≥ 2 × T_scan dengan duty cycle 50%); kapan wajib berpindah ke modul HSC perangkat keras.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>f_max ≈ 1 / (2 × T_scan) untuk duty cycle 50% [Hz]; T_ON_min > T_scan; T_OFF_min > T_scan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah verifikasi: (1) ukur waktu scan maksimum (worst-case T_scan), (2) hitung lebar pulsa ON dan OFF sensor pada kecepatan mesin puncak, (3) pastikan keduanya > 1,5–2 × T_scan untuk margin aman.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>PLC memiliki T_scan terburuk 10 ms. Untuk sensor dengan duty cycle 50%, frekuensi maksimum teoretis f_max = 1 / (2 × 0,010) = 50 Hz (dengan margin aman praktis ~25–30 Hz). Encoder 1.000 pulsa/putaran pada 600 rpm menghasilkan 10.000 Hz sehingga wajib memakai modul High-Speed Counter (HSC). Latihan: hitung f_max teoretis jika T_scan = 4 ms.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengolahan sinyal encoder kuadratur tingkat perangkat keras dan penyaringan digital Nyquist mendalam dibahas di rumpun Sensor dan Aktuator.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan efek scan Subbab 1E ke keandalan pencacahan industri serta diagnosis pulsa hilang di Bab 18. Sumber: Bolton (2015).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung f_max hanya menggunakan T_scan rata-rata (average) alih-alih T_scan maksimum (worst-case) sehingga pulsa hilang saat ada beban komunikasi atau HMI.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Instruksi Pemindahan Data (MOVE, COP, FILL, dan Buffer)</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan instruksi pemindahan blok dan elemen data tunggal (MOVE, COP, FILL, dan SWAP) untuk menyalin setpoint, mengganti resep batch, serta menginisialisasi memori secara bersih dan terukur.</p>

  <details>
  <summary><h3>A. Instruksi MOVE: Penyalinan Nilai Tunggal dan Manajemen Setpoint</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan operasi salin-tanpa-hapus instruksi MOVE beserta syarat kesamaan tipe data sumber dan tujuan.</p>

  <h4>Poin bahasan</h4>
  <p>Perilaku non-destructive read (nilai sumber tetap utuh) dan destructive write (nilai tujuan tertimpa); penggunaan MOVE pada pemilihan mode Manual/Auto untuk mengirim setpoint kecepatan atau waktu timer; perbedaan eksekusi terus-menerus vs satu kali (one-shot).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>MOVE (EN, IN → OUT, ENO); syarat kompatibilitas ukuran bit sumber dan tujuan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pemakaian: (1) pastikan tipe data IN dan OUT sama (mis. INT→INT atau REAL→REAL), (2) gunakan pulsa tepi naik (R_TRIG/OSR) bila pemindahan hanya diinginkan satu kali saat tombol ditekan, (3) cegah dua instruksi MOVE berbeda menimpa OUT yang sama secara paralel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat tombol resep 'Produk A' ditekan, MOVE menyalin 1.250 ke Setpoint_RPM dan T#8s ke Timer_Mix.PT. Nilai asli di tabel resep tetap tersimpan utuh. Latihan: jelaskan mengapa menaruh MOVE pada kondisi aktif terus-menerus akan mencegah operator mengubah nilai manual lewat HMI.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penyalinan parameter jaringan antar-PLC (milik Buku 20).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi instrumen utama pengaturan nilai awal bagi arithmetic (Bab 5), sequencer (Bab 13), dan inisialisasi resep (Bab 19). Sumber: IEC 61131-3 (2025).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira instruksi MOVE mengosongkan (menolkan) register sumber seperti perintah cut-paste di pengolah kata.</p>

  </details>

  <details>
  <summary><h3>B. Penyalinan Blok Data (COP / BLKMOV) dan Risiko Tumpang Tindih Memori</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan instruksi salin blok untuk memindahkan banyak register berurutan sekaligus serta memahami batas panjang elemen dan risiko area memori saling bertindih.</p>

  <h4>Poin bahasan</h4>
  <p>Perbedaan penyalinan berbasis jumlah elemen vs jumlah byte; contoh pemindahan resep 10 parameter dalam satu instruksi COP; efek menyalin blok ke area yang masih beririsan dengan dirinya sendiri (overlap).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>COP(Source, Dest, Length); jumlah byte total = Length × sizeof(tipe_data).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah aman: (1) hitung total byte sumber dan tujuan agar tidak melampaui batas array (buffer overflow), (2) pastikan rentang alamat sumber dan tujuan tidak saling bertindih bila menggunakan fungsi salin maju.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Array Resep[0..9] bertipe REAL (4 byte/elemen) disalin ke Kerja[0..9] dengan Length = 10 → total data yang disalin adalah 10 × 4 = 40 byte. Bila Length salah ditulis 12, dua REAL di memori sesudahnya ikut tertimpa data acak! Latihan: hitung total byte yang disalin jika menyalin 16 elemen INT (2 byte/elemen).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup alokasi memori dinamis (malloc) karena PLC industri umumnya menggunakan memori statis deterministik.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan teknik pemindahan array (Bab 11) dan struktur resep UDT (Bab 17). Sumber: Petruzella (2023).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyalin blok dari Array[0..9] ke Array[1..10] untuk membuat efek geser; pada banyak PLC salinan maju justru mengisi seluruh array dengan nilai Array[0].</p>

  </details>

  <details>
  <summary><h3>C. Instruksi FILL/FLL untuk Inisialisasi dan Pembersihan Buffer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan instruksi pengisian massal (Fill File / FLL) guna menolkan seluruh elemen buffer data saat pergantian batch atau reset sistem.</p>

  <h4>Poin bahasan</h4>
  <p>Perbedaan mengisi satu array dengan nilai konstanta nol (reset) vs nilai default operasi; kapan pembersihan buffer wajib dijalankan (saat startup pertama PLC / first scan atau akhir shift produksi).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>FLL(Source_Const, Dest_Array, Length); bit sistem First Scan (S:FS / FirstScan).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah inisialisasi: (1) pasangkan kontak First Scan atau perintah Reset Batch, (2) jalankan FLL dengan sumber 0 ke seluruh array penampung statistik, (3) verifikasi indeks awal dan panjang tepat sesuai ukuran array.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di awal shift baru, perintah Reset memicu FLL(0, Hitung_Reject[0], 24) sehingga seluruh 24 slot jam produksi kembali bernilai 0 tanpa perlu menulis 24 rung MOVE terpisah. Latihan: tuliskan satu keuntungan pemakaian FLL dibanding loop manual pada Ladder Diagram.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk blok memori berurutan yang bertipe seragam.</p>

  <h4>Keterkaitan</h4>
  <p>Mengurangi kerumitan inisialisasi array (Bab 11) dan shift register (Bab 12). Sumber: Petruzella (2023).</p>

  <h4>Kesalahan umum</h4>
  <p>Salah mengetik Length lebih besar dari ukuran array sehingga menghapus parameter penting yang terletak tepat di alamat berikutnya.</p>

  </details>

  <details>
  <summary><h3>D. Urutan Byte (Endianness) dan Instruksi SWAP pada Data Mentah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan perbedaan Big-Endian dan Little-Endian serta penggunaan instruksi SWAP saat menyusun ulang dua byte/word dari perangkat instrumen lokal.</p>

  <h4>Poin bahasan</h4>
  <p>Mengapa urutan byte ABCD dapat terbaca terbalik menjadi BADC atau CDAB saat menggabungkan dua register 16-bit menjadi satu 32-bit; fungsi SWAP untuk membalik posisi byte tinggi dan rendah di dalam word atau word tinggi/rendah dalam dword.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>High Byte (MSB byte) dan Low Byte (LSB byte); 16#1234 ↔ 16#3412 (byte swap).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah koreksi: (1) uji baca satu nilai referensi yang sudah diketahui (mis. 16#1234 atau angka REAL 100,0), (2) amati apakah urutannya terbalik byte atau terbalik word, (3) terapkan SWAP sesuai pola sebelum data dipakai aritmatika.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah register 16-bit mentah terbaca 16#3412 padahal nilai sebenarnya adalah 16#1234. Menjalankan instruksi SWAP membalik kedua byte menjadi 16#1234 (4.660 desimal). Latihan: tentukan hasil SWAP word pada dword 16#AABB_CCDD.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya menjelaskan manipulasi susunan data internal register; protokol komunikasi lapangan Modbus/Profinet dibahas penuh pada Buku 20.</p>

  <h4>Keterkaitan</h4>
  <p>Berkaitan dengan penyatuan tipe data pada Bab 8 dan troubleshooting nilai aneh pada Bab 18. Sumber: Bolton (2015).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap hasil pembacaan angka raksasa atau acak dari sensor berarti sensor rusak tanpa mengecek apakah urutan byte/word tertukar.</p>

  </details>

  <details>
  <summary><h3>E. Pola Double-Buffering Sederhana untuk Mencegah Data Tercampur</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan pasangan buffer aktif dan buffer sementara (shadow register) agar perubahan resep multi-parameter berlaku serentak pada satu transisi aman.</p>

  <h4>Poin bahasan</h4>
  <p>Masalah pembaruan resep setengah jalan ketika HMI menulis satu per satu parameter saat mesin berjalan; cara kerja staging buffer (ubah seluruh parameter di buffer draf → validasi → salin serentak COP ke buffer aktif).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Buffer_Draf (editable) → validasi rentang → COP(Buffer_Draf, Buffer_Aktif, N).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan: (1) operator mengedit angka hanya di Buffer_Draf, (2) tekan tombol 'Terapkan Resep' saat syarat aman terpenuhi, (3) logika memvalidasi batas min/maks lalu mengeksekusi COP sekali pakai.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebuah batch mengubah target berat dari 100 kg menjadi 50 kg dan waktu aduk dari 30 s menjadi 60 s, menyalin lewat satu perintah COP saat tombol ditekan memastikan mesin tidak pernah menjalankan kombinasi aneh 'berat 50 kg + waktu 30 s' di tengah jalan. Latihan: sebutkan dua syarat validasi sebelum COP diizinkan jalan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup mekanisme mutex/semaphore sistem operasi multi-thread komputer.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan praktik aman pengelolaan struktur UDT pada Bab 17 dan studi kasus Bab 19. Sumber: IEC 61131-3 (2025).</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan HMI menulis langsung ke variabel yang sedang dievaluasi proses pencampuran aktif tanpa validasi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Instruksi Aritmatika Dasar (ADD, SUB, MUL, DIV, dan MOD)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas lima operasi aritmatika inti pada PLC beserta implikasi tipe data, penanganan sisa pembagian (MOD), serta pencegahan galat fatal seperti pembagian dengan nol (divide by zero).</p>

  <details>
  <summary><h3>A. Penjumlahan (ADD) dan Akumulasi Total Produksi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan instruksi ADD untuk menghitung total gabungan beberapa jalur produksi dan merancang akumulator sekali-tambah berbasis tepi naik.</p>

  <h4>Poin bahasan</h4>
  <p>Sintaks ADD(IN1, IN2 → OUT); bahaya mengeksekusi ADD secara kontinu setiap scan (nilai melonjak ribuan kali per detik); syarat one-shot (OSR/R_TRIG) ketika menambahkan jumlah produk baru ke totalizer.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>ADD: OUT = IN1 + IN2; syarat tipe data seragam atau konversi eksplisit.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah aman: (1) untuk penjumlahan dua nilai statis (mis. Jalur_A + Jalur_B), ADD boleh dieksekusi tiap scan, (2) untuk akumulasi rekursif (Total = Total + 1), wajib pasang pemicu tepi naik satu scan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua jalur pengepakan masing-masing melaporkan Jalur_A = 340 kotak dan Jalur_B = 285 kotak. ADD menghasilkan Total = 340 + 285 = 625 kotak. Jika T_scan = 10 ms dan ADD(Total, 1, Total) ditaruh tanpa one-shot pada sensor aktif 1 detik, Total bertambah 100 alih-alih 1! Latihan: hitung galat penjumlahan bila sensor aktif 0,5 s pada T_scan = 5 ms tanpa one-shot.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penjumlahan matriks aljabar linier.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi counter Bab 3D dan menjadi dasar statistik produksi di Bab 19. Sumber: Petruzella (2023).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyisipkan logika rekursif Total = Total + Increment tanpa pulsa tepi naik sehingga nilai melambung cepat dan langsung overflow.</p>

  </details>

  <details>
  <summary><h3>B. Pengurangan (SUB): Selisih Target, Error, dan Risiko Underflow</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan instruksi SUB untuk menghitung sisa produksi, simpangan error terhadap setpoint, dan mendeteksi underflow pada tipe data unsigned.</p>

  <h4>Poin bahasan</h4>
  <p>Sintaks SUB(IN1, IN2 → OUT) di mana OUT = IN1 − IN2; perbedaan hasil saat IN2 > IN1 pada tipe signed (menghasilkan nilai negatif sah) dibanding unsigned (wrap-around menjadi angka sangat besar).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>SUB: OUT = IN1 − IN2; Error = Setpoint − Nilai_Aktual.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah verifikasi: (1) pastikan tipe OUT adalah signed (INT/DINT/REAL) bila selisih mungkin bernilai negatif, (2) atau periksa kondisi IN1 ≥ IN2 dengan pembanding sebelum mengeksekusi SUB pada unsigned.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Target batch = 500 unit dan produksi aktual = 435 unit → Sisa = 500 − 435 = 65 unit. Apabila aktual melampaui target menjadi 502 unit, pada INT hasil adalah −2, tetapi pada UINT 16-bit hasil melingkar (wrap-around) menjadi 65.534! Latihan: hitung hasil pengurangan 10 − 25 pada tipe INT dan UINT 16-bit.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup penurunan algoritma kendali PID kontinu penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan representasi two's complement Subbab 1B dengan logika alarm selisih pada Bab 7. Sumber: Bolton (2015).</p>

  <h4>Kesalahan umum</h4>
  <p>Tertukar urutan operand SUB(A, B) vs SUB(B, A) sehingga tanda error kendali berbalik arah.</p>

  </details>

  <details>
  <summary><h3>C. Perkalian (MUL) dan Lonjakan Lebar Bit Hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan instruksi MUL untuk konversi unit serta memprediksi kapan hasil perkalian dua INT melampaui batas 32.767 sehingga butuh DINT atau REAL.</p>

  <h4>Poin bahasan</h4>
  <p>Aturan lebar bit: hasil perkalian dua bilangan n-bit dapat membutuhkan hingga 2n-bit; misalnya INT × INT (16-bit × 16-bit) dapat meluap jauh melewati 32.767 jika tidak disimpan di DINT 32-bit.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>MUL: OUT = IN1 × IN2; batas INT = 32.767; batas DINT = 2.147.483.647.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pengamanan: hitung nilai maksimum skenario terburuk (IN1_max × IN2_max) sebelum memilih tipe register OUT; bila hasil > 32.767, konversi operand ke DINT atau REAL sebelum perkalian.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Panjang benda 250 mm × jumlah 180 unit = 45.000 mm. Meskipun kedua operand muat dalam INT 16-bit, hasil 45.000 melebihi +32.767 sehingga memicu overflow (atau menjadi −20.536 pada wrap-around INT). Memakai DINT menyimpan 45.000 secara tepat. Latihan: cek apakah perkalian 300 × 120 aman di register INT 16-bit.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku pada aritmatika integer/real standar CPU PLC.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan perhatian overflow sebelum pembahasan skala linier pada Bab 6. Sumber: IEC 61131-3 (2025).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpan hasil perkalian dua variabel INT ke dalam variabel INT tanpa menguji kemungkinan nilai puncak.</p>

  </details>

  <details>
  <summary><h3>D. Pembagian (DIV): Integer vs REAL dan Pencegahan Divide by Zero</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan perilaku pemotongan pecahan pada pembagian bilangan bulat dibandingkan pembagian REAL serta memasang pelindung wajib terhadap pembagi nol.</p>

  <h4>Poin bahasan</h4>
  <p>Hasil DIV pada INT membuang sisa pecahan (truncation toward zero); bahaya crash/fault CPU PLC pada sebagian arsitektur apabila pembagi = 0; syarat penjaga NEQ(Pembagi, 0) sebelum instruksi DIV.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>DIV: OUT = IN1 / IN2 (dengan syarat IN2 ≠ 0).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah wajib: (1) tempatkan pembanding `IN2 <> 0` di depan rung DIV, (2) bila IN2 = 0, tetapkan output aman (mis. 0,0) dan nyalakan bendera peringatan, (3) pilih REAL bila hasil pecahan diperlukan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Membagi 7 unit ke 2 kotak: pada INT hasilnya 3 (pecahan 0,5 hilang), sedangkan pada REAL hasilnya 3,5. Jika Sensor_Aliran = 0 lalu DIV menghitung Waktu = Volume / Aliran tanpa penjaga, CPU dapat mengaktifkan minor/major fault. Latihan: hitung hasil 17 / 5 pada tipe INT dan REAL.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembagian vektor atau optimasi pembagian biner level assembly.</p>

  <h4>Keterkaitan</h4>
  <p>Berpasangan erat dengan instruksi modulo (Subbab 5E) dan pembagian pecahan pada Bab 8. Sumber: Petruzella (2023).</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya melindungi pembagi bernilai tepat 0 pada tipe REAL padahal pembagi sangat kecil (mis. 10⁻⁹) juga dapat meledakkan hasil menjadi angka raksasa tak masuk akal.</p>

  </details>

  <details>
  <summary><h3>E. Instruksi Modulo (MOD): Sisa Pembagian untuk Pengindeksan Siklik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan operasi modulo untuk menghitung sisa pembagian bulat guna keperluan penomoran siklus, rotasi meja putar, dan pemecahan waktu jam–menit–detik.</p>

  <h4>Poin bahasan</h4>
  <p>Hubungan DIV bulat dan MOD: N = (DIV × P) + MOD; aplikasi memecah total detik menjadi format HH:MM:SS serta membungkus indeks array ring buffer (0 hingga L−1).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>MOD(IN1, IN2 → OUT); untuk pembagi positif P, hasil berada pada 0 ≤ OUT ≤ P − 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah konversi detik ke MM:SS: (1) Menit = total_detik DIV 60, (2) Detik_Sisa = total_detik MOD 60. Pastikan pembagi ≠ 0 sebelum memanggil MOD.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Durasi siklus tercatat 385 detik. Maka Menit = 385 DIV 60 = 6 menit, dan Detik = 385 MOD 60 = 25 detik (tampilan 06:25). Untuk indeks ring buffer berisi 8 slot, setelah indeks 7 → (7 + 1) MOD 8 = 0. Latihan: ubah 1.545 detik menjadi format MM:SS memakai DIV dan MOD.</p>

  <h4>Batas Cakupan</h4>
  <p>Pada bilangan negatif, konvensi tanda hasil MOD dapat berbeda antar-vendor PLC; gunakan hanya operand non-negatif untuk pengindeksan.</p>

  <h4>Keterkaitan</h4>
  <p>Mempersiapkan penulisan logika ring buffer di Bab 11 dan tampilan waktu batch di Bab 19. Sumber: IEC 61131-3 (2025).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap MOD mengembalikan persentase atau angka pecahan hasil bagi alih-alih sisa bulat.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Aritmatika Lanjutan, Scaling Linier, dan Pengendalian Overflow</h2></summary>

<p><strong>Catatan:</strong> Bab ini memfokuskan aritmatika praktis tingkat lanjut untuk mengubah data mentah analog (mis. 4–20 mA) menjadi satuan teknik nyata, menghitung rata-rata bergerak sederhana, dan mengelola status overflow CPU.</p>

  <details>
  <summary><h3>A. Persamaan Scaling Linier dari Sinyal Mentah ke Satuan Teknik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan dan menghitung persamaan interpolasi garis lurus untuk mengubah angka hitungan ADC (raw counts) menjadi satuan fisika seperti bar, °C, atau rpm.</p>

  <h4>Poin bahasan</h4>
  <p>Parameter wajib scaling: Raw_Min, Raw_Max, Eng_Min, dan Eng_Max; contoh umum kartu analog (0–27.648 pada Siemens S7 atau 4.000–20.000 pada modul 4–20 mA); normalisasi ke rentang 0,0–1,0 sebelum dikalikan bentang teknik.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Y = ((X − X_min) / (X_max − X_min)) × (Y_max − Y_min) + Y_min.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah perhitungan (gunakan REAL agar tidak terpotong nol): (1) hitung rasio normalisasi r = (X − X_min) / (X_max − X_min), (2) kalikan r dengan bentang (Y_max − Y_min), (3) tambahkan offset Y_min.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Transmitter tekanan 0–10 bar mengirim 4–20 mA yang terbaca sebagai raw count 4.000–20.000. Bila raw terbaca X = 10.400: r = (10.400 − 4.000) / (20.000 − 4.000) = 6.400 / 16.000 = 0,40; maka tekanan Y = 0,40 × (10 − 0) + 0 = 4,0 bar. Latihan: hitung tekanan jika X = 16.800 pada modul yang sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk sensor berkarakteristik linier; pemrosesan sinyal digitalisasi, filter Nyquist, dan kalibrasi analog kompleks berada di rumpun Sensor dan Aktuator.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan operasi SUB, DIV, MUL, ADD dari Bab 5 dan membutuhkan tipe REAL (Subbab 1C) agar rasio r tidak terpotong menjadi 0. Sumber: Petruzella (2023).</p>

  <h4>Kesalahan umum</h4>
  <p>Menjalankan pembagian `(X - X_min) / (X_max - X_min)` dalam tipe INT sehingga semua nilai di bawah skala penuh langsung terpotong menjadi 0.</p>

  </details>

  <details>
  <summary><h3>B. Penjepit Batas (Clamping) dan Deteksi Putus Kabel 4–20 mA</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menangani sinyal mentah di luar rentang normal (under-range/over-range) menggunakan pembatasan clamp serta logika deteksi kabel putus (wire break).</p>

  <h4>Poin bahasan</h4>
  <p>Mengapa arus < 3,6 mA atau > 21,0 mA menandakan gangguan sensor/kabel putus alih-alih nilai fisika sah; pemakaian clamping agar nilai terukur tidak menjadi tekanan negatif palsu pada tampilan operator.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Batas arus standar NAMUR NE43 (pengenalan singkat): < 3,6 mA (fault bawah), > 21,0 mA (fault atas).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pengamanan: (1) uji sinyal mentah terhadap batas fault bawah dan atas, (2) bila fault aktif, nyalakan alarm 'Sensor Fault' dan alihkan mode kontrol ke aman, (3) bila sah tetapi sedikit lewat tepi (mis. 3,9 mA), jepit (clamp) hasil scaling ke [Eng_Min, Eng_Max].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada skala 4.000–20.000 untuk 0–100 °C, nilai raw 3.920 (3,92 mA) memberi hasil scaling −0,5 °C yang wajar dijepit menjadi 0,0 °C. Sebaliknya, nilai raw 0 (0 mA) jelas menandakan kabel putus sehingga alarm wajib aktif. Latihan: tentukan nilai raw untuk batas fault bawah 3,6 mA pada skala 0–20.000.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup rangkaian pengondisi sinyal isolasi galvanik perangkat keras.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi scaling Subbab 6A dengan pembanding rentang Bab 7. Sumber: Bolton (2015).</p>

  <h4>Kesalahan umum</h4>
  <p>Menjepit sinyal 0 mA menjadi 0,0 bar tanpa membunyikan alarm kabel putus sehingga sistem mengira tangki benar-benar kosong.</p>

  </details>

  <details>
  <summary><h3>C. Rata-Rata Sederhana dan Running Sum pada Buffer Produksi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung nilai rata-rata dari sekumpulan pengukuran yang tersimpan dalam register atau array tanpa mengalami overflow akumulator.</p>

  <h4>Poin bahasan</h4>
  <p>Perhitungan rata-rata N sampel X̄ = (Σ X_i) / N; teknik menghindari penjumlahan ulang seluruh array dengan mengurangkan sampel tertua dan menambahkan sampel terbaru (running sum) untuk jendela tetap.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>X̄ = S_N / N; pembaruan: S_baru = S_lama − X_tertua + X_baru.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah verifikasi: (1) gunakan akumulator REAL atau DINT untuk S_N, (2) pastikan N ≥ 1 sebelum pembagian, (3) reset atau inisialisasi ulang S_N secara berkala bila memakai REAL agar galat pembulatan tidak menumpuk.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Lima botol berturut-turut memiliki berat 500, 502, 499, 501, dan 498 g. Jumlah S₅ = 2.500 g, rata-rata X̄ = 2.500 / 5 = 500,0 g. Saat botol ke-6 (505 g) masuk menggantikan 500 g, jumlah baru S₅ = 2.500 − 500 + 505 = 2.505 g → X̄ = 501,0 g. Latihan: hitung rata-rata setelah botol ke-7 (495 g) menggantikan 502 g.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya berupa rata-rata aritmatika sederhana; desain filter FIR/IIR digital mendalam berada di rumpun Teori Sistem Kendali.</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan struktur array dari Bab 11 dan melindungi pembagian dari Bab 5D. Sumber: IEC 61131-3 (2025).</p>

  <h4>Kesalahan umum</h4>
  <p>Membagi jumlah selalu dengan N tetap (mis. 10) saat baru 3 sampel terkumpul sehingga rata-rata awal melenceng jauh terlalu rendah.</p>

  </details>

  <details>
  <summary><h3>D. Bit Status Overflow, Carry, Zero, dan Sign pada ALU PLC</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami bendera status hasil aritmatika CPU (Overflow, Carry, Zero, Negative) dan cara mereset atau menangkapnya untuk diagnosis bug.</p>

  <h4>Poin bahasan</h4>
  <p>Perbedaan overflow aritmatika bertanda (hasil keluar dari rentang −32.768..+32.767) dan carry tak bertanda; perilaku berbeda antar-PLC (beberapa melakukan saturasi, beberapa melakukan wrap-around, beberapa memicu minor fault).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Status flag: OV (Overflow), C (Carry), Z (Zero), N (Negative); ENO (Enable Output IEC 61131-3).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pemeriksaan: (1) pada blok IEC 61131-3, pantau pin ENO yang turun menjadi FALSE bila operasi aritmatika mengalami overflow atau pembagian nol, (2) pasangkan alarm diagnostik ringan bila ENO = FALSE agar galat tidak tersembunyi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada penjumlahan INT: 30.000 + 5.000 = 35.000 melebihi batas +32.767. Akibatnya pin ENO menjadi FALSE (atau bit OV = 1) dan nilai register tujuan dapat berputar menjadi negatif −30.536 pada PLC wrap-around. Latihan: hitung nilai wrap-around INT 16-bit untuk 32.767 + 1.</p>

  <h4>Batas Cakupan</h4>
  <p>Pemetaan alamat register status internal berbeda antar-merek PLC (mis. S:V pada SLC-500 vs ENO pada IEC).</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan batas tipe data Bab 1B ke penanganan kesalahan runtime pada Bab 18. Sumber: Petruzella (2023).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan flag OV/ENO pada blok aritmatika lalu terkejut ketika nilai berat total tiba-tiba menjadi negatif besar.</p>

  </details>

  <details>
  <summary><h3>E. Ekspresi Matematika Gabungan (CPT/CALCULATE) dan Urutan Operasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyederhanakan rumus multi-operasi memakai blok kalkulasi tunggal dengan kurung eksplisit guna mencegah salah urutan prioritas operator.</p>

  <h4>Poin bahasan</h4>
  <p>Prioritas operator standar (tanda kurung → pangkat/fungsi → kali/bagi/MOD → tambah/kurang); alasan menuliskan tanda kurung eksplisit demi keterbacaan tim pemeliharaan; pengecekan tipe data perantara pada blok kalkulasi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Ekspresi contoh: P = (I × V × √3 × cos φ) / 1.000 [kW].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penyusunan: (1) tulis rumus lengkap beserta satuan tiap variabel, (2) bungkus setiap sub-operasi dengan tanda kurung eksplisit, (3) pecah kembali ke beberapa baris sementara bila ada bagian yang butuh pengecekan pembagi nol.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Menghitung kapasitas volume tangki silinder tegak: V = 3,14159 × (r × r) × h. Jika r = 0,5 m dan h = 2,0 m, maka V = 3,14159 × 0,25 × 2,0 = 1,5708 m³ (1.570,8 L). Latihan: evaluasi nilai `10 + 6 / 2` dibanding `(10 + 6) / 2`.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemrograman fungsi matematika kompleks menggunakan Structured Text secara penuh (milik Buku 16).</p>

  <h4>Keterkaitan</h4>
  <p>Merangkum Bab 5–6 sebelum memasuki logika perbandingan keputusan di Bab 7. Sumber: IEC 61131-3 (2025).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira semua operator dieksekusi lurus dari kiri ke kanan tanpa memperhatikan prioritas perkalian/pembagian di atas penjumlahan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Instruksi Pembanding (EQU, NEQ, GRT, LES, GEQ, LEQ, dan LIM)</h2></summary>

<p><strong>Catatan:</strong> Bab ini memaparkan bagaimana PLC mengubah nilai numerik dari timer, counter, maupun sensor analog menjadi keputusan logika Boolean (TRUE/FALSE) memakai enam pembanding dasar dan instruksi batas rentang (LIM).</p>

  <details>
  <summary><h3>A. Pembanding Sama dan Tidak Sama (EQU / NEQ) serta Batasnya pada REAL</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan EQU (=) dan NEQ (<>) untuk memeriksa langkah state machine diskrit dan memahami bahaya pemakaian EQU pada bilangan floating-point.</p>

  <h4>Poin bahasan</h4>
  <p>Pemakaian ideal EQU pada INT/DINT (mis. Step_No = 3); alasan mengapa dua REAL seperti `0,1 + 0,2` mungkin bernilai `0,300000012` sehingga EQU gagal bernilai TRUE; penggantian dengan pengujian selisih absolut |A − B| ≤ ε.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>EQU (A = B); NEQ (A ≠ B); uji toleransi REAL: ABS(A − B) ≤ ε.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah aman: (1) gunakan EQU/NEQ bebas untuk INT/DINT/ENUM langkah proses, (2) untuk REAL, gunakan |A − B| ≤ toleransi (ε) agar tidak macet akibat galat pembulatan biner.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Langkah sequencer Step_No = 4 mengaktifkan katup buang melalui `EQU(Step_No, 4)`. Sebaliknya, pada kontrol suhu REAL, alih-alih menulis `EQU(Suhu, 100.0)`, gunakan `ABS(Suhu − 100.0) <= 0.5`. Latihan: sebutkan mengapa pemakaian NEQ sebagai syarat keselamatan kurang aman dibanding membatasi rentang eksplisit.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perbandingan string karakter UTF-8.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan sifat IEEE 754 dari Subbab 1C dan mendukung mesin langkah pada Bab 13. Sumber: IEC 61131-3 (2025).</p>

  <h4>Kesalahan umum</h4>
  <p>Menunggu `EQU(Level_REAL, 50.0)` untuk mematikan pompa pengisi; bila level melompat dari 49,9 ke 50,1 dalam satu scan, pompa tidak akan pernah berhenti.</p>

  </details>

  <details>
  <summary><h3>B. Pembanding Lebih/Kurang (GRT, LES, GEQ, LEQ) untuk Alarm dan Batas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan instruksi pertidaksamaan untuk mendeteksi kondisi batas tinggi, batas rendah, serta syarat start yang aman.</p>

  <h4>Poin bahasan</h4>
  <p>Perbedaan tegas batas terbuka (`>` / `<`) vs batas tertutup (`>=` / `<=`); dampak pemilihan operator pada titik batas tepat (mis. apakah `CV = 10` sudah dianggap penuh atau belum); penataan alarm High-High, High, Low, Low-Low.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>GRT (>); LES (<); GEQ (>=); LEQ (<=).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah desain: (1) tentukan apakah nilai tepat batas termasuk zona normal atau alarm, (2) susun urutan evaluasi konsisten (mis. HH > H > Normal > L > LL) sehingga tidak ada celah mati.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tangki berkapasitas 1.000 L mengatur peringatan Tinggi pada `GEQ(Level, 850)` dan berhenti darurat pada `GEQ(Level, 950)`. Pada Level = 850 L, alarm Tinggi sudah aktif namun pompa belum dimatikan paksa sampai menyentuh 950 L. Latihan: tentukan status keempat alarm jika Level = 849 L dan 950 L.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perancangan manajemen prioritas alarm SCADA penuh (ISA-18.2).</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan langsung dalam pengamanan divide-by-zero (Bab 5D) dan batas pengisian batch (Bab 19). Sumber: Bolton (2015).</p>

  <h4>Kesalahan umum</h4>
  <p>Menciptakan celah logika di mana satu rung memakai `LES(X, 100)` dan rung lain memakai `GRT(X, 100)` sehingga tepat saat X = 100 tidak ada kondisi yang aktif.</p>

  </details>

  <details>
  <summary><h3>C. Instruksi Rentang Batas (LIM) dan Rentang Terbalik (Wrap-Around)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan instruksi LIMIT / LIM untuk menguji apakah sebuah nilai berada di dalam maupun di luar jendela batas bawah–atas.</p>

  <h4>Poin bahasan</h4>
  <p>Mode normal (Low ≤ High): TRUE bila Low ≤ Test ≤ High. Mode terbalik pada beberapa PLC (Low > High): TRUE bila Test ≤ High ATAU Test ≥ Low (berguna untuk menandai zona terlarang atau sudut putar 350°–10°).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>LIM(Low_Limit, Test, High_Limit).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penggunaan: bila PLC tidak menyediakan blok LIM bawaan (seperti IEC murni), bangun menggunakan kombinasi paralel/seri `GEQ(Test, Low) AND LEQ(Test, High)`.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk memeriksa apakah suhu ruang berada dalam rentang nyaman 20–25 °C: `LIM(20, Suhu, 25)` bernilai TRUE pada 20,0 s.d. 25,0 °C, dan FALSE pada 19,9 atau 25,1 °C. Untuk sudut poros meja putar melewati titik 0°, `LIM(350, Sudut, 10)` bernilai TRUE pada 350–360° dan 0–10°. Latihan: tulis padanan logika GEQ/LEQ untuk zona terlarang di luar [40, 80].</p>

  <h4>Batas Cakupan</h4>
  <p>Periksa dokumentasi vendor karena beberapa PLC mendefinisikan batas terbalik secara berbeda.</p>

  <h4>Keterkaitan</h4>
  <p>Memudahkan validasi setpoint ganda sebelum blok COP pada Subbab 4E. Sumber: Petruzella (2023).</p>

  <h4>Kesalahan umum</h4>
  <p>Tidak sengaja menukar posisi Low dan High di blok LIM sehingga keluaran justru menjadi kebalikan yang diharapkan.</p>

  </details>

  <details>
  <summary><h3>D. Menghilangkan Chattering Output dengan Histeresis (Deadband)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang logika dua ambang terpisah (ON pada batas atas, OFF pada batas bawah) guna mencegah relay atau katup bergetar cepat di sekitar setpoint.</p>

  <h4>Poin bahasan</h4>
  <p>Masalah fluktuasi derau sensor di tepat satu angka pembanding (chattering); rumus ambang aktif dan nonaktif dengan pita deadband ΔH; penerapan bersama rangkaian Latch (Set/Reset atau Seal-in).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Histeresis ΔH = T_ON − T_OFF; contoh: nyalakan pendingin saat T ≥ T_SP + ΔH/2, matikan saat T ≤ T_SP − ΔH/2.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah implementasi: (1) tetapkan T_SP dan lebar pita ΔH lebih besar dari derau puncak sensor, (2) gunakan `GEQ(T, T_ON)` untuk SET/Latch output, (3) gunakan `LEQ(T, T_OFF)` untuk RESET/Unlatch output.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kompresor pendingin menjaga suhu tangki di 40 °C dengan deadband ΔH = 4 °C. Pendingin menyala pada `GEQ(T, 42)` dan baru mati pada `LEQ(T, 38)`. Bila suhu berosilasi halus di 39,8–40,2 °C, kontaktor tetap stabil tanpa hidup-mati berulang. Latihan: tentukan ambang nyala dan mati jika T_SP = 6,0 bar dan ΔH = 0,8 bar.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya berupa kontrol dua posisi (ON/OFF dengan histeresis), bukan pengendali modulasi PID.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pembanding Bab 7B dengan pengamanan umur kontak aktuator mekanis. Sumber: Bolton (2015).</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang nilai T_ON dan T_OFF terlalu rapat (lebih kecil daripada derau sensor) atau terbalik sehingga output terus menempel aktif.</p>

  </details>

  <details>
  <summary><h3>E. Penggunaan Timer Penunda Bersama Pembanding (Debouncing Alarm Analog)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengombinasikan pembanding batas dengan timer TON agar lonjakan sesaat (spike) pada sinyal analog tidak memicu alarm palsu atau penghentian produksi.</p>

  <h4>Poin bahasan</h4>
  <p>Perbedaan filtering amplitudo (histeresis) dengan filtering durasi (TON delay); contoh alarm tekanan tinggi yang hanya aktif setelah bertahan > 2 detik; pengelompokan waktu tunda untuk alarm peringatan vs darurat.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Kondisi alarm sah: `GRT(PV, Limit) → TON(PT = T_delay) → Alarm_Active`.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah konfigurasi: (1) pilih ambang batas proses, (2) tentukan durasi spike maksimum yang masih dianggap gangguan transien wajar, (3) set PT sedikit di atas durasi spike tersebut tanpa mengorbankan waktu respons keselamatan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tekanan pipa hidrolik sesaat melonjak melewati 180 bar selama 150 ms ketika katup menutup cepat. Dengan memadukan `GRT(P, 180)` ke TON ber-PT = T#1s, lonjakan 150 ms diabaikan sementara kelebihan tekanan sejati selama > 1 detik langsung menyalakan alarm. Latihan: mengapa alarm suhu umumnya boleh memakai tunda lebih lama (5–10 s) daripada alarm tekanan berlebih?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan katup pelepas tekanan mekanis (relief valve) untuk pengamanan bertekanan lebih.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan TON (Bab 2B) dengan pembanding (Bab 7B) untuk keandalan sistem diagnosis (Bab 18). Sumber: Petruzella (2023).</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang waktu tunda alarm terlalu panjang pada parameter kritis sehingga kerusakan mekanis sudah terjadi sebelum alarm menyala.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Konversi Tipe Data (INT, DINT, REAL, BCD, dan Truncation/Rounding)</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas aturan konversi eksplisit antar-tipe data pada PLC IEC 61131-3, perbedaan pembulatan (ROUND) dan pemotongan (TRUNC), serta risiko kehilangan presisi atau overflow saat berpindah dari tipe lebar ke sempit.</p>

  <details>
  <summary><h3>A. Konversi Melebar (Widening) yang Aman: INT → DINT → REAL</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan konversi dari tipe berkapasitas kecil ke besar tanpa kehilangan informasi bulat serta mengenali batas eksak INT/DINT di dalam REAL.</p>

  <h4>Poin bahasan</h4>
  <p>Mengapa INT→DINT selalu eksak 100%; mengapa INT→REAL juga eksak (mantisa IEEE 754 memiliki 24 bit presisi, lebih lebar dari 16 bit INT); mengapa DINT > 16.777.216 mulai kehilangan ketelitian satuan saat diubah ke REAL.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>INT_TO_DINT; INT_TO_REAL; DINT_TO_REAL; batas eksak integer dalam REAL = ±2²⁴ (±16.777.216).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah konversi: lakukan widening sebelum melakukan perkalian atau pembagian sensitif agar nilai antara tidak meluap atau kehilangan pecahan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebelum membagi dua variabel INT (A = 5, B = 2), konversi dulu menjadi REAL: `INT_TO_REAL(5) / INT_TO_REAL(2) = 2.5`. Bila dikonversi sesudah dibagi, hasilnya adalah `INT_TO_REAL(5 / 2) = 2.0` (pecahan sudah hilang!). Latihan: cek apakah angka DINT 20.000.001 tetap eksak setelah diubah menjadi REAL.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk tipe data numerik skalar standar.</p>

  <h4>Keterkaitan</h4>
  <p>Menyempurnakan penggunaan REAL pada Bab 1C dan scaling pada Bab 6A. Sumber: IEC 61131-3 (2025).</p>

  <h4>Kesalahan umum</h4>
  <p>Menempatkan fungsi INT_TO_REAL sesudah instruksi DIV bilangan bulat sehingga tetap kehilangan angka di belakang koma.</p>

  </details>

  <details>
  <summary><h3>B. Konversi Menyempit (Narrowing): DINT → INT dan Risiko Saturasi/Wrap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi bahaya pemotongan bit atas saat mengonversi tipe lebar ke sempit dan menambahkan penjaga batas (clamp) sebelumnya.</p>

  <h4>Poin bahasan</h4>
  <p>Pemangkasan bit atas ketika DINT > 32.767 atau < −32.768 dipaksa masuk INT; perbedaan perilaku overflow di antara CPU (clamp ke ±32.767 vs ambil 16 bit terbawah); pentingnya uji LIM sebelum konversi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>DINT_TO_INT; syarat aman: −32.768 ≤ nilai ≤ +32.767.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah aman: (1) uji `LIM(-32768, X_DINT, 32767)` sebelum memanggil DINT_TO_INT, (2) bila di luar batas, jepit (clamp) ke batas maksimum/minimum atau nyalakan bendera kesalahan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Register DINT berisi 40.000. Bila langsung diubah dengan DINT_TO_INT pada CPU pemotong 16-bit bawah, hasilnya menjadi 40.000 − 65.536 = −25.536! Dengan clamp, nilai tertahan di +32.767 disertai peringatan. Latihan: tentukan hasil 16-bit bawah bila DINT bernilai 70.000.</p>

  <h4>Batas Cakupan</h4>
  <p>Periksa petunjuk pabrikan PLC karena perilaku tepat overflow konversi bisa berbeda antar-platform.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan analisis two's complement Bab 1B dan status overflow Bab 6D. Sumber: Bolton (2015).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengirim nilai totalizer DINT ke output analog atau register INT HMI lama tanpa memeriksa apakah angkanya sudah melewati 32.767.</p>

  </details>

  <details>
  <summary><h3>C. Perbedaan Pembulatan (ROUND) vs Pemotongan (TRUNC) pada REAL → INT/DINT</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih antara fungsi pembulatan terdekat (ROUND) dan pembuangan pecahan menuju nol (TRUNC) saat mengubah hasil hitung REAL ke bilangan bulat.</p>

  <h4>Poin bahasan</h4>
  <p>Perilaku ROUND (mis. 4,6 → 5; 4,4 → 4; konvensi 'round half to even' / banker's rounding pada IEC 61131-3 di mana 2,5 → 2 dan 3,5 → 4); perilaku TRUNC (membuang seluruh desimal: 4,9 → 4 dan −4,9 → −4).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>REAL_TO_INT / ROUND (pembulatan); TRUNC (pemotongan desimal menuju nol).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan pemilihan: gunakan ROUND untuk menampilkan nilai ukur/target fisik atau output DAC analog; gunakan TRUNC ketika menghitung jumlah kemasan penuh yang benar-benar sudah selesai.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari 148,8 L cairan yang dituangkan ke botol 1 L, berapa botol penuh yang terisi? `TRUNC(148.8) = 148` botol penuh (bukan 149!). Sebaliknya, nilai suhu 74,7 °C untuk layar angka bulat lebih tepat memakai `ROUND(74.7) = 75 °C`. Latihan: bandingkan hasil ROUND dan TRUNC untuk nilai −3,8 dan 6,5 (banker's rounding).</p>

  <h4>Batas Cakupan</h4>
  <p>Beberapa PLC lawas memakai 'round half away from zero' (2,5 → 3) bukan banker's rounding; selalu uji pada simulator.</p>

  <h4>Keterkaitan</h4>
  <p>Menyempurnakan ketepatan tampilan bilangan pada Bab 5D dan Bab 19. Sumber: IEC 61131-3 (2025).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan ROUND untuk menghitung sisa item kemasan sehingga hasil 4,6 kotak dilaporkan sebagai 5 kotak penuh.</p>

  </details>

  <details>
  <summary><h3>D. Konversi BCD ↔ Biner/Integer (TOD dan FRD) pada Peralatan Lama</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengonversi data dari sakelar thumbwheel atau layar 7-segmen berbasis BCD ke integer biner untuk diproses aritmatika PLC, dan sebaliknya.</p>

  <h4>Poin bahasan</h4>
  <p>Mengapa BCD tidak boleh langsung dihitung dengan ADD/MUL biner biasa; pemakaian instruksi FRD (From BCD / BCD_TO_INT) saat membaca input dan TOD (To BCD / INT_TO_BCD) saat mengirim ke tampilan angka lama.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Rentang sah BCD 16-bit: 0000 s.d. 9999 (setiap nibble wajib 0000₂ s.d. 1001₂).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah konversi: (1) pastikan input thumbwheel bebas digit ilegal (A–F), (2) jalankan FRD sebelum aritmatika/timer, (3) jalankan TOD hanya tepat sebelum menulis ke modul display BCD.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sakelar thumbwheel diset ke angka '25'. Dalam BCD, register menyimpan 0010_0101₂ (16#0025 = 37 dalam desimal murni!). Setelah instruksi FRD dijalankan, register integer baru bernilai 25 desimal yang sah. Latihan: tentukan kode biner BCD 16-bit untuk angka 1.948.</p>

  <h4>Batas Cakupan</h4>
  <p>Mayoritas HMI modern langsung memakai INT/DINT/REAL; BCD kini utamanya dijumpai pada perangkat legacy atau perawatan mesin tua.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi dasar notasi BCD dari Subbab 1D. Sumber: Petruzella (2023).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyalurkan langsung nilai mentah modul thumbwheel BCD ke Preset Timer atau instruksi ADD sehingga waktu '25' berjalan selama 37 detik.</p>

  </details>

  <details>
  <summary><h3>E. Konversi Format Waktu (TIME ↔ DINT) untuk Tampilan HMI</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengubah nilai tipe TIME (berbasis milidetik internal) menjadi angka detik atau menit integer/REAL agar mudah dibaca dan diedit operator di layar HMI.</p>

  <h4>Poin bahasan</h4>
  <p>Mengapa banyak HMI memasukkan angka durasi dalam detik (mis. 15 s) sementara timer IEC butuh tipe TIME (T#15000ms); perkalian faktor 1.000 saat menulis PT dan pembagian 1.000 saat membaca sisa waktu ET.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>PT_ms = TIME_Set_Detik × 1.000; ET_detik = DINT_TO_REAL(TIME_TO_DINT(ET)) / 1.000.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah integrasi HMI–PLC: (1) terima input detik dari HMI dengan batas aman (mis. 1–3.600 s), (2) kalikan 1.000 dalam DINT lalu ubah ke TIME menuju PT timer, (3) hitung waktu tersisa = PT − ET untuk ditampilkan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Operator mengetik target waktu aduk 45 detik di HMI. PLC menghitung 45 × 1.000 = 45.000 ms → `DINT_TO_TIME(45000)` = T#45s. Saat timer sudah berjalan 12.500 ms, HMI menampilkan sisa waktu (45.000 − 12.500)/1.000 = 32,5 detik. Latihan: hitung nilai ms internal untuk durasi 2,5 menit.</p>

  <h4>Batas Cakupan</h4>
  <p>Perhatikan batas maksimum DINT (2.147.483.647 ms ≈ 24,85 hari) agar perkalian tidak meluap.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan tipe TIME timer Bab 2 dengan konversi tipe Bab 8 serta tampilan diagnosis Bab 18. Sumber: IEC 61131-3 (2025).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengirim angka integer '10' dari HMI langsung sebagai tipe TIME tanpa mengalikan 1.000 sehingga proses hanya berjalan 10 milidetik alih-alih 10 detik.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Logika Bit pada Kata (AND, OR, XOR, NOT, dan Masking Register)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah operasi bitwise pada level register word/dword untuk memisahkan, mengaktifkan, mematikan, membandingkan perubahan, dan membalik beberapa bit status secara serentak dalam satu instruksi.</p>

  <details>
  <summary><h3>A. Operasi Bitwise AND dan Teknik Masking untuk Membaca Bit Terpilih</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan operasi AND antara register data dan pola mask biner/heksadesimal guna mengekstrak bit status tertentu sambil menolkan bit lainnya.</p>

  <h4>Poin bahasan</h4>
  <p>Tabel kebenaran bitwise AND (1 AND 1 = 1; lainnya 0); konsep 'lubang jendela' mask (bit 1 meloloskan data asli, bit 0 memaksa nol); contoh memisahkan 4 bit rendah (nibble bawah) atau membaca kelompok sensor.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>OUT = IN AND MASK (dinyatakan dalam 2# atau 16#).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah membuat mask: (1) tulis posisi bit yang ingin dipertahankan sebagai 1 dan sisanya 0, (2) ubah ke heksadesimal per 4 bit, (3) eksekusi AND lalu uji hasil dengan pembanding.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Register Input = 16#A75C. Untuk mengambil hanya 4 bit paling rendah (bit 0–3), gunakan MASK = 16#000F. Hasil `16#A75C AND 16#000F = 16#000C` (12 desimal). Latihan: tentukan nilai MASK heksadesimal untuk membaca hanya bit 4 s.d. bit 7 pada word 16-bit.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pemrosesan sinyal gambar atau kriptografi bitwise.</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan notasi hex Subbab 1D dan dipakai langsung pada Sequencer Compare (SQC) Bab 13. Sumber: Bolton (2015).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira operator Boolean AND pada Ladder Diagram bekerja per-bit terhadap word 16-bit; gunakan instruksi word logic AND/BAND khusus.</p>

  </details>

  <details>
  <summary><h3>B. Operasi Bitwise OR untuk Mengaktifkan (Set) Sekelompok Bit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan instruksi OR dengan pola mask guna menyalakan satu atau beberapa bit tertentu tanpa mengubah keadaan bit lain di dalam register.</p>

  <h4>Poin bahasan</h4>
  <p>Tabel kebenaran OR (bit mask 1 memaksa output menjadi 1; bit mask 0 membiarkan bit asli utuh); aplikasi menyalakan sekelompok lampu indikator atau bendera izin dalam satu perintah kata.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>OUT = IN OR MASK.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah set banyak bit: (1) isi posisi bit yang ingin dipaksa TRUE dengan angka 1 pada MASK, (2) posisi lain isi 0, (3) tulis hasil OR kembali ke register tujuan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Register Status = 16#0011 (bit 0 dan bit 4 aktif). Operator memicu pengaktifan bit 1 dan bit 2 (MASK = 16#0006). Hasil `16#0011 OR 16#0006 = 16#0017` (bit 0, 1, 2, dan 4 aktif; bit 0 dan 4 tidak terganggu). Latihan: tentukan hasil `16#00A0 OR 16#000B`.</p>

  <h4>Batas Cakupan</h4>
  <p>Perhatikan keamanan agar tidak menyalakan bit output fisik yang tidak semestinya akibat salah ketik posisi bit pada mask.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pasangan operasi clear bit (`AND NOT MASK`) dan mendukung kendali grup pada Bab 13. Sumber: IEC 61131-3 (2025).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan perintah MOVE(MASK, Status) ketika ingin menyalakan bit 1–2, yang malah mematikan bit 0 dan bit 4 yang sedang aktif.</p>

  </details>

  <details>
  <summary><h3>C. Operasi Bitwise XOR untuk Deteksi Perubahan dan Toggle Bit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan XOR (Exclusive OR) guna menemukan bit mana saja yang berubah di antara dua siklus scan serta membalik keadaan bit tertentu.</p>

  <h4>Poin bahasan</h4>
  <p>Tabel kebenaran XOR (berbeda → 1, sama → 0); rumus deteksi tepi massal pada 16 input sekaligus (`Diff = Now XOR Prev`, `Rising = Diff AND Now`); penggunaan XOR mask untuk toggle lampu tanpa merusak bit lain.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Diff = Word_Now XOR Word_Prev; Rising_Edge_Word = (Word_Now XOR Word_Prev) AND Word_Now.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah deteksi perubahan alarm 16-bit: (1) hitung `Diff = Alarm_Now XOR Alarm_Prev`, (2) bila `Diff <> 0`, berarti minimal ada 1 alarm yang baru menyala atau baru padam, (3) salin `Alarm_Now → Alarm_Prev` di akhir evaluasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Alarm_Prev = 16#0005 dan Alarm_Now = 16#000C. Maka `Diff = 16#0005 XOR 16#000C = 16#0009` (bit 0 padam dan bit 3 baru menyala). Uji `Diff AND Alarm_Now = 16#0008` langsung menunjukkan hanya bit 3 yang merupakan alarm baru! Latihan: hitung `16#1234 XOR 16#1234` dan jelaskan maknanya.</p>

  <h4>Batas Cakupan</h4>
  <p>Pola deteksi ini peka urutan scan; pastikan `Prev` baru diperbarui setelah seluruh evaluasi selesai.</p>

  <h4>Keterkaitan</h4>
  <p>Meningkatkan efisiensi pemeriksaan alarm massal dibanding menulis 16 rung kontak terpisah (Bab 18). Sumber: Petruzella (2023).</p>

  <h4>Kesalahan umum</h4>
  <p>Memperbarui Word_Prev di rung sebelum perhitungan XOR sehingga hasil Diff selalu bernilai 0.</p>

  </details>

  <details>
  <summary><h3>D. Operasi Bitwise NOT dan Pola Clear Bit (AND dengan Mask Terbalik)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan instruksi NOT untuk membalik seluruh bit pada word dan menggabungkannya dengan AND guna mematikan bit terpilih secara aman.</p>

  <h4>Poin bahasan</h4>
  <p>Perbedaan bitwise NOT (membalik 0↔1 semua bit) vs negasi aritmatika (`−X`); konstruksi universal clear bit: `Status = Status AND (NOT ClearMask)`.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>OUT = NOT IN (komplemen satu); Clear: `OUT = IN AND (NOT MASK)`.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah mematikan bit tertentu: (1) bangun ClearMask dengan angka 1 di bit yang ingin dimatikan, (2) balik menjadi `InvMask = NOT ClearMask`, (3) lakukan AND terhadap register target.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada word 8-bit, Register = 1101_0110₂ (16#D6). Ingin mematikan bit 1 dan bit 4 → ClearMask = 0001_0010₂ (16#12) → InvMask = 1110_1101₂ (16#ED) → hasil AND = 1100_0100₂ (16#C4). Latihan: sebutkan perbedaan nilai NOT(16#0005) pada 16-bit dengan nilai desimal −5.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup logika negasi Boolean tunggal di mana TRUE menjadi FALSE.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi tiga operasi utama Bab 9A–9C untuk manipulasi bit status lengkap. Sumber: Bolton (2015).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira instruksi NOT pada integer bernilai positif akan menghasilkan angka negatif tepat −X (itu komplemen dua, selisih 1 dari komplemen satu).</p>

  </details>

  <details>
  <summary><h3>E. Packing dan Unpacking Status Mesin ke dalam Satu Word Alarm</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengemas hingga 16 sinyal Boolean diskrit ke dalam satu register INT/WORD untuk menyederhanakan pelaporan status, penyimpanan arsip, dan pembandingan cepat.</p>

  <h4>Poin bahasan</h4>
  <p>Keuntungan packing (satu perintah `NEQ(Alarm_Word, 0)` cukup mendeteksi ada/tidaknya salah satu dari 16 alarm aktif); pemetaan bit ke daftar kode alarm; akses bit langsung pada tag (mis. `Alarm_Word.3`).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Alarm_Word (16-bit) = bit 0 s.d. bit 15; tidak ada alarm bila Alarm_Word = 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah dokumentasi: (1) buat tabel pemetaan tetap untuk setiap bit 0–15, (2) hindari mengubah makna bit yang sudah terpakai agar tidak mengacaukan layar HMI, (3) gunakan `NEQ(Alarm_Word, 0)` untuk menyalakan sirene umum.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu motor pompa memaketkan 4 status: bit 0 (Run), bit 1 (Overload), bit 2 (Overtemp), bit 3 (Low Flow). Jika Motor_Status = 16#000A (biner 1010₂), artinya bit 1 dan bit 3 aktif (Overload + Low Flow!). Latihan: tentukan nilai hex Motor_Status bila hanya bit 0 dan bit 2 yang aktif.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengiriman word status melalui jaringan Modbus/Profinet ke SCADA dibahas terpisah pada Buku 20.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan langsung ke pemantauan register online pada Bab 18 dan proyek terpadu Bab 19. Sumber: Petruzella (2023).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyisipkan bit baru di tengah urutan tabel yang sudah digunakan HMI sehingga seluruh pesan alarm bergeser satu tingkat.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Instruksi Pergeseran dan Rotasi Bit (SHL, SHR, ROL, dan ROR)</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan operasi geser bit linier (SHL/SHR) dan putar melingkar (ROL/ROR) beserta dampaknya terhadap perkalian/pembagian kelipatan dua, bit buangan (carry), dan persiapan pelacakan produk.</p>

  <details>
  <summary><h3>A. Shift Left (SHL): Pergeseran Bit ke Kiri dan Efek Perkalian 2^k</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjalankan pergeseran bit ke arah MSB (kiri) sebanyak N posisi dengan pengisian nol di LSB serta menafsirkan kesetaraannya dengan perkalian kelipatan dua.</p>

  <h4>Poin bahasan</h4>
  <p>Mekanisme bit tergeser ke kiri, N bit teratas hilang (atau masuk carry), dan N bit terendah terisi nol; kesetaraan matematis `X << N = X × 2^N` selama tidak ada bit bernilai 1 yang terpotong keluar di MSB.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>SHL(IN, N → OUT); untuk N posisi tanpa overflow: OUT = IN × 2^N.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah verifikasi: (1) pastikan N berada di antara 0 hingga lebar register − 1, (2) periksa apakah ada bit 1 pada N posisi teratas yang akan hilang jika digunakan untuk aritmatika.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Register 8-bit berisi 0000_1011₂ (11 desimal). Setelah SHL dengan N = 2: menjadi 0010_1100₂ (44 desimal = 11 × 2²). Bila N = 5, bit 1 teratas ikut terbuang sehingga tidak lagi tepat 11 × 32. Latihan: hitung hasil biner dan desimal dari SHL(0001_0010₂, 2).</p>

  <h4>Batas Cakupan</h4>
  <p>Penggunaan SHL untuk perkalian jarang menggantikan MUL pada CPU modern, kecuali demi kejelasan manipulasi pola bit.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar teknis bagi pelacakan arah maju shift register konveyor pada Bab 12. Sumber: IEC 61131-3 (2025).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggeser nilai negatif signed ke kiri tanpa menyadari bahwa perubahan bit MSB langsung membalik tanda angka tersebut.</p>

  </details>

  <details>
  <summary><h3>B. Shift Right (SHR): Pergeseran Logis vs Aritmatika</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan pergeseran kanan logis (mengisi nol di MSB) dengan pergeseran kanan aritmatika (mempertahankan bit tanda MSB) serta efek pembagian 2^k.</p>

  <h4>Poin bahasan</h4>
  <p>SHR logis selalu mengisi bit kiri yang kosong dengan 0 (sesuai untuk WORD tak bertanda); SHR aritmatika mempertahankan bit tanda agar bilangan negatif tetap negatif; N bit terendah yang tergeser keluar hilang.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>SHR(IN, N → OUT); untuk bilangan unsigned: OUT = IN DIV 2^N.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pemakaian: gunakan SHR logis untuk mengekstrak byte/nibble atas (mis. menggeser byte atas 8 posisi ke kanan) dan hindari memakai SHR logis untuk membagi bilangan bulat bertanda negatif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Register 16-bit berisi 16#A400. Untuk mengambil byte atas 16#A4 ke posisi rendah, jalankan SHR dengan N = 8 → hasil 16#00A4. Pada 8-bit unsigned 0011_0100₂ (52), SHR N = 2 memberi 0000_1101₂ (13 = 52 / 4). Latihan: tentukan hasil SHR(16#00F0, 4).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak semua merek PLC membedakan fungsi SHR logis dan aritmatika dalam Ladder Diagram; periksa tipe WORD vs INT.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi SHL (Subbab 10A) dan masking byte pada Bab 9A. Sumber: IEC 61131-3 (2025).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan SHR logis pada integer bertanda negatif sehingga MSB berubah dari 1 menjadi 0 dan nilai negatif melonjak menjadi positif besar.</p>

  </details>

  <details>
  <summary><h3>C. Rotate Left (ROL) dan Rotate Right (ROR) Tanpa Kehilangan Bit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan rotasi melingkar di mana bit yang keluar dari satu ujung otomatis dimasukkan kembali ke ujung berlawanan untuk pola aktif bergilir.</p>

  <h4>Poin bahasan</h4>
  <p>Perbedaan utama rotasi vs shift: jumlah bit bernilai 1 selalu kekal (tidak ada bit yang dibuang ke nol); aplikasi pola lampu berjalan (running light), giliran aktifasi pompa/kompresor (lead-lag rotation) sederhana.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>ROL(IN, N → OUT); ROR(IN, N → OUT).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah rotasi giliran 4 pompa: inisialisasi byte ke 0000_0001₂; setiap kali pergantian jadwal, lakukan putar kiri terbatas 4 bit (atau reset kembali ke 0001₂ setelah bit 3 tercapai) agar selalu tepat satu pompa memimpin.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Register 8-bit berisi 1000_0010₂. Bila dijalankan ROL dengan N = 1, bit 7 ('1') berpindah ke bit 0 sehingga menjadi 0000_0101₂. Bila dijalankan ROR N = 1 pada nilai awal sama, hasil menjadi 0100_0001₂. Latihan: tentukan hasil ROL(0000_1001₂, 2) pada register 8-bit.</p>

  <h4>Batas Cakupan</h4>
  <p>Hati-hati bila ingin merotasi kurang dari lebar register penuh (mis. hanya 6 bit dari word 16-bit); gunakan logika mask/reset tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Membangun dasar mekanisme pemilihan langkah bergilir sebelum pembahasan Sequencer pada Bab 13. Sumber: Bolton (2015).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai instruksi ROL 16-bit langsung untuk 4 pompa tanpa membatasi wrap-around sehingga selama 12 siklus berikutnya tidak ada satupun pompa (bit 0–3) yang aktif.</p>

  </details>

  <details>
  <summary><h3>D. Mengekstrak dan Mengemas Dua Byte dalam Satu Word dengan SHL/SHR</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengombinasikan SHL/SHR dengan operasi OR/AND untuk menyatukan dua data 8-bit menjadi satu word 16-bit dan memisahkannya kembali.</p>

  <h4>Poin bahasan</h4>
  <p>Pola packing: `Word = (HighByte SHL 8) OR LowByte`; pola unpacking: `LowByte = Word AND 16#00FF`, `HighByte = (Word SHR 8) AND 16#00FF`; kegunaan pada efisiensi penyimpanan tabel data.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>HighByte = 0..255; LowByte = 0..255; Word = 0..65.535.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pengemasan: (1) bersihkan kedua input dengan `AND 16#00FF` agar tidak mencemari byte tetangga, (2) geser HighByte ke kiri 8 bit, (3) gabungkan dengan LowByte menggunakan OR.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kode stasiun = 12 (16#0C) dan kode kesalahan = 35 (16#23). Pengemasan: `(16#0C SHL 8) OR 16#23 = 16#0C00 OR 16#0023 = 16#0C23`. Unpacking balik menghasilkan HighByte = 16#0C (12) dan LowByte = 16#23 (35). Latihan: kemas angka 5 (stasiun) dan 120 (error) ke dalam satu word hex.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup enkripsi atau kompresi aliran data.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan SHL/SHR (Bab 10A–10B) dengan byte swapping (Bab 4D) dan bitwise mask (Bab 9). Sumber: Petruzella (2023).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan masking `AND 16#00FF` sebelum menggabungkan LowByte yang bertipe signed negatif sehingga bit tanda 1 mencemari byte atas.</p>

  </details>

  <details>
  <summary><h3>E. Memilih Shift, Rotate, atau Masking Berdasarkan Kebutuhan Sistem</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan ketiga kelompok operasi manipulasi bit agar teknisi memilih instruksi paling sederhana, jelas, dan aman untuk dibaca tim pemeliharaan.</p>

  <h4>Poin bahasan</h4>
  <p>Kapan memakai SHL/SHR (pelacakan biner cepat atau ekstraksi posisi byte), kapan memakai ROL/ROR (urutan berputar siklik tetap), kapan memakai AND/OR/XOR (baca/tulis/deteksi perubahan bit acak).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Matriks keputusan: Geser + hilang = Shift; Putar + kekal = Rotate; Akses acak = Masking.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah evaluasi: (1) apakah bit harus tetap tersimpan atau bergeser keluar? (2) apakah posisi bit berubah setiap pulsa atau tetap? (3) beri komentar jelas dalam heksadesimal dan biner pada setiap rung manipulasi bit.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Melacak botol cacat sepanjang 10 stasiun pada konveyor lebih tepat memakai Shift Register (Bab 12), bukan Rotate, sebab botol yang sudah dibuang di ujung tidak boleh muncul kembali di awal jalur! Sebaliknya, menggilir 8 katup semprot pembersih tiap jam cocok memakai pola Rotate terbatas. Latihan: pilih instruksi paling cocok untuk memeriksa apakah hanya bit 6 yang berubah di antara dua scan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas fungsi bit-field lanjutan spesifik pabrikan non-IEC.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup separuh pertama buku dan membuka transisi menuju Array (Bab 11) serta Shift Register konveyor (Bab 12). Sumber: IEC 61131-3 (2025).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan terlalu banyak bit shifting bertingkat tanpa komentar sehingga teknisi shift malam kesulitan melacak asal status bit.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Pengalamatan Array, Indeks, dan Tabel Data pada PLC</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan cara menyimpan sekumpulan data sejenis secara terstruktur di dalam array satu maupun dua dimensi, pengalamatan tak langsung memakai indeks integer, serta pencegahan wajib kesalahan batas array (out-of-bounds fault).</p>

  <details>
  <summary><h3>A. Deklarasi Array 1D dan Perhitungan Alamat Memori</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendeklarasikan array satu dimensi bertipe seragam (INT, DINT, REAL, atau BOOL) dan menghitung kebutuhan memori totalnya dalam byte.</p>

  <h4>Poin bahasan</h4>
  <p>Konvensi indeks mulai dari 0 (`ARRAY[0..N-1]`) dibanding 1 (`ARRAY[1..N]`) pada IEC 61131-3; perhitungan kapasitas byte total; manfaat pengelompokan data sejenis dibanding membuat puluhan tag terpisah.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Data_Array : ARRAY[0..N-1] OF INT; Total_Byte = N × sizeof(tipe_elemen).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah perhitungan ukuran: (1) tentukan jumlah elemen N = Batas_Atas − Batas_Bawah + 1, (2) kalikan dengan ukuran byte tipe data (BOOL/BYTE=1, INT/WORD=2, DINT/REAL=4, LREAL=8).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Array `Suhu_Zona : ARRAY[0..15] OF REAL` memuat 15 − 0 + 1 = 16 elemen. Setiap REAL memakan 4 byte sehingga total memori = 16 × 4 = 64 byte. Latihan: hitung jumlah elemen dan total byte untuk `Log_Berat : ARRAY[1..50] OF INT`.</p>

  <h4>Batas Cakupan</h4>
  <p>Alokasi memori PLC bersifat statis saat kompilasi; tidak membahas dynamic list seperti Python/JavaScript.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar teknis untuk tabel resep Bab 4B, running average Bab 6C, dan UDT array Bab 17. Sumber: IEC 61131-3 (2025).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira `ARRAY[0..10]` memiliki tepat 10 elemen padahal berisi 11 elemen (indeks 0 sampai 10 inklusif).</p>

  </details>

  <details>
  <summary><h3>B. Pengalamatan Tak Langsung (Indirect Indexing) Memakai Variabel Indeks</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan variabel integer sebagai indeks dinamis (`Array[Idx]`) untuk membaca atau menulis elemen tertentu saat runtime.</p>

  <h4>Poin bahasan</h4>
  <p>Perbedaan pengalamatan langsung statis (`Resep[3]`) vs tak langsung dinamis (`Resep[Idx_Aktif]`); contoh pemilihan resep otomatis dari nomor barcode atau langkah sequencer; keterbacaan program.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Nilai_Aktif := Tabel_Resep[Idx_Aktif]; dengan Idx_Aktif bertipe INT/DINT.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penggunaan: (1) tetapkan rentang sah indeks `[Min_Idx, Max_Idx]`, (2) validasi Idx_Aktif sebelum akses baca/tulis, (3) simpan hasil ke tag kerja sementara agar mudah dipantau secara online.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tabel kecepatan konveyor `Speed[0..4]` berisi `[20, 35, 50, 65, 80]` Hz. Saat operator memilih nomor produk `Idx = 2`, instruksi `MOVE(Speed[Idx], Setpoint_Hz)` langsung mengirim 50 Hz tanpa perlu lima rung pembanding terpisah. Latihan: berapa nilai Setpoint_Hz bila Idx berubah menjadi 4?</p>

  <h4>Batas Cakupan</h4>
  <p>Hindari menumpuk indeks ganda terlalu rumit pada Ladder Diagram karena menyulitkan penelusuran teknisi lapangan.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan indeks dinamis dengan instruksi modulo (Bab 5E) dan tabel langkah sequencer (Bab 13). Sumber: Petruzella (2023).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengakses `Speed[Idx]` saat Idx tiba-tiba bernilai −1 atau 5 akibat input operator tanpa validasi sehingga memicu major fault CPU.</p>

  </details>

  <details>
  <summary><h3>C. Penjagaan Batas Indeks (Bounds Checking) untuk Mencegah Fault CPU</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memasang pelindung batas indeks wajib (`LIM` atau clamp) di depan setiap operasi array berindeks guna mencegah crash runtime PLC.</p>

  <h4>Poin bahasan</h4>
  <p>Konsekuensi mengakses indeks di luar rentang deklarasi (major fault yang menghentikan seluruh mesin atau menimpa variabel memori tetangga); penggunaan instruksi LIM sebelum membaca/menulis elemen array.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Syarat sah: `Batas_Bawah <= Idx AND Idx <= Batas_Atas`.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah wajib: (1) letakkan `LIM(0, Idx, Max)` seri di depan rung akses array, (2) bila `Idx` di luar batas, tolak akses dan aktifkan bit alarm `Index_Out_Of_Range`.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah array berukuran 10 (`[0..9]`) menerima indeks dari layar HMI. Jika operator salah mengetik angka 12, penjaga `LIM(0, Idx, 9)` bernilai FALSE sehingga instruksi penulisan ke `Array[12]` diblokir dan CPU tetap berjalan aman. Latihan: tulis dua opsi penanganan saat `Idx > 9` (menjepit ke 9 vs menolak + alarm).</p>

  <h4>Batas Cakupan</h4>
  <p>Beberapa PLC modern melakukan pemeriksaan batas otomatis dan memicu fault; menjaga di logika program tetap jauh lebih aman.</p>

  <h4>Keterkaitan</h4>
  <p>Meneruskan pemakaian instruksi LIM dari Subbab 7C sebagai standar keamanan perangkat lunak di Bab 20. Sumber: IEC 61131-3 (2025).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyisipkan bounds checking hanya pada operasi tulis tetapi melupakannya pada operasi baca array.</p>

  </details>

  <details>
  <summary><h3>D. Struktur Antrean Melingkar (Ring Buffer) Berbasis Indeks Modulo</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membangun penyimpan data riwayat bergilir (N sampel terbaru) menggunakan penunjuk `Head_Idx` yang berputar otomatis dengan operator MOD.</p>

  <h4>Poin bahasan</h4>
  <p>Mengapa ring buffer jauh lebih hemat waktu CPU dibanding menggeser seluruh isi array 100 elemen setiap ada data baru; peran pointer `Write_Idx = (Write_Idx + 1) MOD N`; pelacakan riwayat kesalahan terbaru.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Write_Idx_Baru = (Write_Idx + 1) MOD N; kapasitas tetap = N slot.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penyimpanan data baru (dengan tepi naik / one-shot): (1) pastikan `0 <= Write_Idx < N`, (2) tulis `Buffer[Write_Idx] := Data_Baru`, (3) perbarui `Write_Idx := (Write_Idx + 1) MOD N`.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Buffer menyimpan 5 kode alarm terakhir (`Log[0..4]`). Setelah mencatat indeks 0, 1, 2, 3, dan 4, penunjuk berada di 4. Ketika alarm ke-6 datang, ia ditulis di indeks `(4 + 1) MOD 5 = 0` sehingga menimpa catatan paling lama secara rapi. Latihan: bila ukuran buffer N = 12 dan alarm sudah tercatat 29 kali sejak awal (mulai indeks 0), indeks mana yang terakhir terisi?</p>

  <h4>Batas Cakupan</h4>
  <p>Untuk antrean FIFO yang harus mengambil elemen tertua sebelum ditimpa, diperlukan dua penunjuk terpisah (`Read_Idx` dan `Write_Idx`).</p>

  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan operasi MOD (Bab 5E) untuk pencatatan statistik produksi pada Bab 19. Sumber: Bolton (2015).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memakai one-shot pada pemicu tulis ring buffer sehingga satu alarm yang menempel lama langsung menimpa seluruh isi buffer dengan kode yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Tabel Pencarian (Lookup Table) dan Interpolasi Linier Berbasis Array</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan pasangan dua array (`X_Table` dan `Y_Table`) untuk memetakan hubungan non-linier sederhana seperti volume tangki horizontal terhadap tinggi cairan.</p>

  <h4>Poin bahasan</h4>
  <p>Masalah sensor level tangki silinder tidur atau kerucut yang volumenya tidak proporsional linier terhadap tinggi; penyimpanan titik kalibrasi (mis. 0%, 25%, 50%, 75%, 100%); interpolasi garis lurus di antara dua titik terdekat.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Y = Y[i] + ((X − X[i]) / (X[i+1] − X[i])) × (Y[i+1] − Y[i]), dengan X[i] ≤ X ≤ X[i+1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah interpolasi: (1) pastikan titik `X_Table` terurut naik ketat, (2) temukan interval `[i, i+1]` yang mengapit nilai ukur `X`, (3) jalankan persamaan garis lurus pada interval tersebut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tabel kalibrasi tangki mencatat X = 40 cm → Y = 250 L, dan X = 60 cm → Y = 450 L. Jika sensor membaca X = 50 cm: Y = 250 + ((50 − 40)/(60 − 40)) × (450 − 250) = 250 + 0,5 × 200 = 350 L. Latihan: hitung volume hasil interpolasi bila X = 45 cm.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya berupa interpolasi linier sepotong-sepotong (piecewise linear); pemodelan regresi polinomial tinggi berada di luar cakupan.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas rumus scaling linier Bab 6A ke kurva geometri tangki industri nyata. Sumber: Petruzella (2023).</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan nilai X berada di luar rentang tabel (`X < X[0]` atau `X > X[max]`) tanpa clamping sehingga terjadi ekstrapolasi negatif tak masuk akal.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Shift Register (BSL/BSR dan Word Shift) untuk Pelacakan Konveyor</h2></summary>

<p><strong>Catatan:</strong> Bab ini memandu perancangan sistem pelacakan benda bergerak di sepanjang jalur konveyor menggunakan Bit Shift Left/Right (BSL/BSR) maupun pergeseran kata/array untuk membawa informasi lebih kaya seperti kode produk atau berat.</p>

  <details>
  <summary><h3>A. Konsep Bit Shift Left (BSL) untuk Pelacakan Status Cacat Konveyor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan instruksi BSL agar setiap pulsa indeks konveyor menggeser peta biner 'baik/cacat' tepat selaras dengan perpindahan fisik produk.</p>

  <h4>Poin bahasan</h4>
  <p>Parameter wajib BSL: register array/word tujuan, bit kendali (pemicu tepi naik), sumber bit masuk (sensor kamera/uji kualitas: 0 = baik, 1 = cacat), dan panjang tracking; posisi bit ejektor (mis. bit 6 = stasiun tendang).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>BSL(File, Control, Bit_Address, Length); bit keluar masuk ke status unload (UL).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah perancangan: (1) bagi panjang konveyor menjadi zona fisik tetap antara sensor pemicu dan ejektor, (2) tetapkan satu sumber pulsa sinkron (encoder/limit switch gerigi), (3) pasang input sensor kualitas di bit 0, (4) hubungkan output tendang ejektor ke posisi bit N.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah botol cacat terdeteksi di stasiun kamera (bit 0 = 1). Stasiun penendang (rejector) berada tepat 5 langkah pulsa di hilir. Setelah 5 pulsa konveyor berikutnya, bit '1' tersebut bergeser dari bit 0 → 1 → 2 → 3 → 4 → 5 dan langsung memicu silinder penolak. Latihan: bila kemudian jarak penolak diubah menjadi 7 langkah, bit nomor berapa yang harus dibaca?</p>

  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan produk tidak selip di atas sabuk konveyor; bila sabuk licin gunakan sensor konfirmasi di dekat penolak.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan pergeseran bit dari Bab 10A ke studi kasus otomasi nyata konveyor. Sumber: Petruzella (2023).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai timer tunda tetap sebagai pengganti pulsa indeks konveyor saat kecepatan sabuk berubah-ubah; perubahan kecepatan akan membuat penolak meleset.</p>

  </details>

  <details>
  <summary><h3>B. Bit Shift Right (BSR) dan Pelacakan Dua Arah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan kapan pergeseran arah kanan (BSR) digunakan serta cara menjaga konsistensi pemetaan posisi bit bila konveyor mundur sesaat.</p>

  <h4>Poin bahasan</h4>
  <p>Perbedaan arah masuk data pada BSL (masuk LSB, keluar MSB) vs BSR (masuk MSB, keluar LSB); penanganan gerakan maju–mundur singkat (jogging) dengan memilih BSL saat maju dan BSR saat mundur menggunakan bit arah motor.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>BSR(File, Control, Bit_Address, Length).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pengendalian: hubungkan arah putar konveyor ke pemilihan BSL (maju) atau BSR (mundur) dengan sumber pulsa tepi naik bersama agar posisi logis tetap mengikuti posisi fisik barang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebuah register 8-bit berisi 0010_0000₂ (produk cacat di posisi bit 5) dan konveyor bergerak maju 1 langkah (BSL) lalu harus mundur 1 langkah (BSR) karena penyetelan, posisi bit cacat kembali ke bit 5 alih-alih melenceng. Latihan: gambarkan posisi bit 5 setelah 2 pulsa BSL diikuti 1 pulsa BSR.</p>

  <h4>Batas Cakupan</h4>
  <p>Untuk pelacakan presisi tinggi jarak jauh, pencatatan posisi encoder 32-bit lebih tangguh dibanding BSL/BSR sederhana.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi BSL (Subbab 12A) dan berkaitan dengan pergeseran kanan Bab 10B. Sumber: Bolton (2015).</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan BSL tetap berjalan saat konveyor berjalan mundur sehingga peta produk menjadi terbalik dari kenyataan.</p>

  </details>

  <details>
  <summary><h3>C. Word Shift dan Array Shift untuk Membawa Data Multi-Atribut</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan pergeseran berbasis word/INT/REAL (bukan sekadar 1 bit) agar tiap posisi konveyor membawa informasi seperti nomor SKU, warna, atau berat aktual.</p>

  <h4>Poin bahasan</h4>
  <p>Keterbatasan pelacakan 1 bit (hanya mampu mencatat Ya/Tidak); solusi menyimpan nilai kode (0 = kosong, 1 = kecil, 2 = sedang, 3 = besar, 9 = cacat) di dalam array; arah penyalinan mundur (`i := max DOWNTO 1`) agar data tidak saling menimpa.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Loop geser aman (dari belakang ke depan): `Slot[i] := Slot[i-1]`, lalu `Slot[0] := Data_Baru`.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah wajib: (1) pastikan selalu menyalin dari indeks tertinggi turun ke indeks 1, (2) masukkan item baru di indeks 0 setelah geser selesai, (3) kosongkan slot dengan 0 setelah item dibaca/dikeluarkan di stasiun akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Konveyor pemilah memiliki 4 zona (`Slot[0..3]`): awalnya `[2, 0, 1, 3]`. Saat 1 pulsa maju masuk dengan item baru `1`, geser dari belakang menghasilkan: `Slot[3]:=Slot[2]` (1), `Slot[2]:=Slot[1]` (0), `Slot[1]:=Slot[0]` (2), `Slot[0]:=1` → hasil `[1, 2, 0, 1]`. Latihan: mengapa menyalin dari depan (`Slot[1]:=Slot[0]`, lalu `Slot[2]:=Slot[1]`) menghasilkan array `[1, 2, 2, 2]` yang salah?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup integrasi kamera visi pintar (machine vision) atau pembaca barcode serial (milik komunikasi/sensor).</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan materi salin blok (Bab 4B) dan array (Bab 11A) ke aplikasi pemilahan cerdas. Sumber: IEC 61131-3 (2025).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan perintah salin maju COP/BLKMOV untuk menggeser array ke indeks lebih tinggi tanpa memverifikasi perilaku overlap pada CPU PLC.</p>

  </details>

  <details>
  <summary><h3>D. Sinkronisasi Pulsa Shift Register dan Penanganan Reset/Power-Loss</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang perlindungan terhadap pulsa palsu akibat getaran serta pemulihan data pelacakan ketika daya listrik padam atau jalur dikosongkan.</p>

  <h4>Poin bahasan</h4>
  <p>Mengapa posisi bit shift register wajib berstatus retentif bila listrik padam saat konveyor penuh; prosedur tombol 'Purge / Kosongkan Jalur' yang membersihkan register bersamaan dengan pemindahan fisik produk.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Status memori retentif (Retain); bit `Purge_Done` saat jalur diverifikasi kosong.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah mitigasi: (1) tandai array pelacakan sebagai Retain agar tidak lenyap saat reboot singkat, (2) pasang debounce atau filter encoder untuk mencegah geser ganda, (3) sediakan prosedur manual reset saat operator mengambil produk secara manual di tengah konveyor.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ketika listrik pabrik berkedip lalu menyala lagi sementara ada 6 kaleng tertahan di sabuk, register retentif mempertahankan bit cacat pada posisi 2 dan 4. Jika operator menyingkirkan semua kaleng saat inspeksi, ia menekan 'Reset Tracking' agar sistem menjalankan FLL(0, Track, Length). Latihan: sebutkan dampak jika tombol E-Stop memutus listrik tetapi tidak mengosongkan produk sementara tracking non-retentif.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas catu daya tak terputus (UPS) panel listrik.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan perilaku retensi memori (Bab 2E) dan pengosongan FLL (Bab 4C). Sumber: Petruzella (2023).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan mekanisme reset manual pelacakan sehingga operator harus mematikan dan menyalakan ulang PLC setiap ada produk terjatuh di jalur.</p>

  </details>

  <details>
  <summary><h3>E. Studi Mini: Menggabungkan BSL dengan Dua Stasiun Pemilahan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun logika terpadu pelacakan cacat menggunakan dua jalur pemeriksaan (kamera bentuk dan timbangan berat) yang menendang produk di satu stasiun rejector.</p>

  <h4>Poin bahasan</h4>
  <p>Cara meng-OR-kan hasil buruk dari stasiun 1 (bit 0) dan stasiun 2 (bit 3) ke dalam satu bit tracking utama; perhitungan waktu pulsa solenoida rejector memakai timer TP agar hanya menendang satu produk.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Track_Reject[3] := Track_Reject[3] OR Timbangan_Gagal; output rejector = `Track_Reject[6] AND Pulse_Window`.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penggabungan: (1) gambar peta fisik tiap stasiun dalam satuan langkah pulsa, (2) suntikkan sinyal gagal dari tiap stasiun ke indeks bit yang sesuai, (3) batasi durasi tendang silinder agar tidak mengenai produk berikutnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kamera di titik 0 memberi tanda gagal di bit 0. Timbangan berada 3 langkah di hilir; jika botol melewati timbangan dan beratnya kurang, logika menyalakan bit 3 (`OR`). Saat keduanya tiba di bit 6, penendang aktif 150 ms (timer TP) untuk mendorong botol cacat ke keranjang buang. Latihan: bila kecepatan konveyor naik 2× lipat, apakah durasi TP penendang harus dicek ulang?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pemodelan pneumatik gaya dorong silinder penolak.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan timer TP (Bab 2D), bitwise OR (Bab 9B), dan BSL (Bab 12A) menjelang sequencer batch di Bab 13. Sumber: Bolton (2015).</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis ulang seluruh word dengan MOVE saat timbangan gagal sehingga informasi botol cacat dari kamera pada bit lain terhapus.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Sequencer (SQO/SQC dan Step-Table) untuk Proses Batch Sederhana</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah metode kendali berurutan berbasis tabel langkah (Sequencer Output SQO, Sequencer Compare SQC, serta pola integer step state-machine) untuk mengotomasi siklus batch pencucian, pengisian, dan pencampuran.</p>

  <details>
  <summary><h3>A. Konsep Sequencer Output (SQO) dan Struktur Tabel Langkah Hex</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan cara kerja tabel pola bit output per langkah dengan mask untuk mengendalikan banyak katup dan pompa secara teratur.</p>

  <h4>Poin bahasan</h4>
  <p>Komponen SQO: file tabel pola output (`Array[0..M]`), Mask (bit yang diizinkan dikontrol sequencer), Dest (word output/status), serta Control (Position &amp; Length); posisi 0 sebagai kondisi idle/aman.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>SQO(File, Mask, Dest, Control, Length, Position); rumus: `Dest := (File[Pos] AND Mask) OR (Dest AND NOT Mask)`.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah membuat tabel SQO: (1) petakan setiap katup/pompa ke bit 0–15, (2) susun tabel matriks Langkah × Bit (0/1), (3) ubah tiap baris biner menjadi nilai heksadesimal untuk dimasukkan ke array tabel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Empat aktuator dipetakan: bit 0 (Katup Masuk), bit 1 (Pemanas), bit 2 (Pengaduk), bit 3 (Katup Buang). Langkah 1 (Isi): 0001₂ = 16#0001. Langkah 2 (Aduk+Panas): 0110₂ = 16#0006. Langkah 3 (Kuras): 1000₂ = 16#0008. Dengan MASK = 16#000F, bit 4–15 pada Dest tidak tersentuh. Latihan: tentukan nilai hex bila langkah 4 menyalakan Pengaduk dan Katup Buang bersamaan.</p>

  <h4>Batas Cakupan</h4>
  <p>Penggunaan bahasa SFC (Sequential Function Chart) penuh tidak dibahas mendalam karena berada di cakupan pemrograman IEC lanjutan.</p>

  <h4>Keterkaitan</h4>
  <p>Memanfaatkan masking AND/OR dari Bab 9A–9B untuk menyederhanakan banyak rung output batch. Sumber: Petruzella (2023).</p>

  <h4>Kesalahan umum</h4>
  <p>Menempatkan langkah produksi aktif pada indeks 0 padahal indeks 0 idealnya dicadangkan sebagai posisi aman/reset (semua aktuator mati).</p>

  </details>

  <details>
  <summary><h3>B. Sequencer Compare (SQC) untuk Memverifikasi Umpan Balik Sensor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan SQC guna mencocokkan status sensor lapangan yang dimasking terhadap pola target tiap langkah sebelum diizinkan melangkah maju.</p>

  <h4>Poin bahasan</h4>
  <p>Cara kerja SQC membandingkan `(Source AND Mask)` terhadap `(File[Pos] AND Mask)`; bit `FD` (Found) bernilai TRUE saat seluruh bit terpantau cocok persis; pencegahan langkah maju sebelum konfirmasi fisik tercapai.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>SQC: FD = TRUE jika `(Input_Word AND Mask) = (Ref_Table[Pos] AND Mask)`.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah verifikasi: (1) tentukan hanya sensor yang relevan untuk langkah tersebut menggunakan Mask (abaikan sensor tak relevan), (2) gunakan bit FD bersama timer keamanan untuk mengizinkan SQO berpindah ke langkah berikutnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada langkah Kuras, hanya sensor 'Katup Buang Terbuka' (bit 3) dan 'Tangki Kosong' (bit 7) yang wajib dicek → MASK = 16#0088. Meski bit lain berubah, selama `Input AND 16#0088 = 16#0088`, maka `FD = TRUE` dan siklus boleh selesai. Latihan: apa yang terjadi bila satu sensor limit switch pada Mask rusak putus kabel?</p>

  <h4>Batas Cakupan</h4>
  <p>Untuk logika kondisional bercabang kompleks, pola state machine integer (Subbab 13C) sering lebih mudah dibaca.</p>

  <h4>Keterkaitan</h4>
  <p>Berpasangan erat dengan SQO (Subbab 13A) dan masking bit (Bab 9A). Sumber: Petruzella (2023).</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang MASK = 16#FFFF sehingga bit sensor tak relevan ikut menghalangi bit FD menjadi TRUE dan mesin macet selamanya.</p>

  </details>

  <details>
  <summary><h3>C. Pola State Machine Berbasis Integer (`Step_No`) pada Ladder Diagram</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang pengendali urutan batch sederhana menggunakan satu register `Step_No` (kelipatan 10: 0, 10, 20, 30) yang jauh lebih mudah dimodifikasi dibanding SQO klasik.</p>

  <h4>Poin bahasan</h4>
  <p>Mengapa penomoran kelipatan 10 memudahkan penyisipan langkah baru (mis. langkah 15 di antara 10 dan 20) tanpa menggeser seluruh tabel; pemisahan blok 'Transisi Langkah' dan blok 'Perintah Output' agar bebas koil ganda.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Langkah standar: `IF (Step_No = 10) AND Syarat_Selesai THEN MOVE(20, Step_No)`.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah desain 3 blok: (1) Inisialisasi (`Step_No = 0` saat idle/reset), (2) Logika transisi (hanya boleh menulis nilai `Step_No` berikutnya memakai one-shot atau syarat saling eksklusif), (3) Logika output (menggunakan `EQU(Step_No, ...)`).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Siklus tangki: `0 (Idle)` → tombol Start → `10 (Isi hingga Level=High)` → `20 (Aduk selama TON 30s)` → `30 (Kuras hingga Level=Low)` → kembali `0`. Bila kemudian pabrik meminta tambahan fase pemanasan sebelum mengaduk, cukup sisipkan `Step_No = 15`. Latihan: sebutkan dua keunggulan pola `Step_No` kelipatan 10 dibanding SQO biner.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas diagram SFC grafis penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan pembanding EQU (Bab 7A) dan MOVE (Bab 4A) dalam pola industri paling populer. Sumber: Bolton (2015).</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis perintah transisi dari `10 → 20` dan `20 → 30` tanpa menjaga agar hanya satu transisi dieksekusi per siklus scan (skip langkah tak sengaja).</p>

  </details>

  <details>
  <summary><h3>D. Integrasi Timer Langkah, Watchdog Timeout, dan Pause/Resume</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menambahkan timer durasi proses dan pengawas batas waktu maksimum (watchdog) pada setiap langkah batch agar mesin tidak menggantung tanpa alarm.</p>

  <h4>Poin bahasan</h4>
  <p>Perbedaan timer langkah (durasi normal proses seperti mengaduk 60 s) dengan timer watchdog (batas atas menunggu umpan balik sensor, mis. menunggu tangki penuh maks 120 s); strategi membekukan langkah (pause) tanpa kehilangan posisi `Step_No`.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Timeout_Alarm = `(Step_No = N) AND NOT Syarat_Lanjut → TON(PT = T_max)`.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pengamanan: (1) pasang watchdog di setiap langkah yang menunggu sensor fisik, (2) bila timeout aktif, hentikan aktuator berisiko (aman) dan tampilkan nomor langkah yang macet pada HMI, (3) sediakan tombol Abort/Reset kembali ke langkah 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada langkah 10 (Pengisian Tangki), waktu isi normal adalah 45 s. Watchdog disetel ke PT = T#90s. Bila selang air bocor atau katup macet sehingga Level=High tidak tercapai setelah 90 detik, watchdog memicu alarm 'Timeout Pengisian (Step 10)' dan menutup katup masuk. Latihan: sebutkan mengapa durasi watchdog harus selalu lebih besar dari waktu siklus normal terburuk.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pemulihan resep otomatis kelas ISA-88 Batch Control skala pabrik penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Memanfaatkan RTO/TON (Bab 2) untuk meningkatkan keandalan state machine (Subbab 13C). Sumber: IEC 61131-3 (2025).</p>

  <h4>Kesalahan umum</h4>
  <p>Mereset `Step_No` ke 0 secara otomatis setiap kali tombol Pause ditekan sehingga operator tidak dapat melanjutkan batch yang sedang setengah jalan.</p>

  </details>

  <details>
  <summary><h3>E. Penanganan Percabangan dan Siklus Ulang (Batch Repeat Counter)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggabungkan counter CTU dengan sequencer untuk mengulang sub-siklus pencucian atau pengisian sejumlah N kali sesuai nilai resep.</p>

  <h4>Poin bahasan</h4>
  <p>Mekanisme transisi bersyarat: kembali ke langkah awal sub-siklus bila `CTU.CV < Target_Siklus`, dan maju ke langkah akhir bila `CTU.CV >= Target_Siklus`; kewajiban reset counter sebelum batch baru dimulai.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Cabang: `IF Step_No = 40 AND CTU.Q = FALSE THEN Step_No := 20` ELSE `Step_No := 50`.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penyusunan: (1) masukkan jumlah pengulangan N ke `CTU.PV` lewat MOVE di langkah 0, (2) naikkan hitungan tepat satu kali di akhir tiap putaran, (3) reset counter saat memasuki langkah 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Proses pembilasan botol berulang 3 kali (`PV = 3`). Setiap kali langkah 30 (Semprot) selesai, counter naik 1. Pada akhir putaran 1 dan 2, `Step_No` lompat balik ke 20 (Isi Air Bilas). Pada akhir putaran 3 (`CTU.Q = TRUE`), `Step_No` lanjut ke 50 (Pengeringan). Latihan: rancang dua syarat berbeda di langkah 30 agar putaran berhenti dini bila sensor kualitas air sudah jernih.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup percabangan paralel kompleks yang membutuhkan koordinasi banyak unit terpisah.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan counter (Bab 3A) dan pembanding (Bab 7) dalam satu struktur batch lengkap menjelang Bab 14–16. Sumber: Bolton (2015).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mereset counter pengulangan ketika batch dihentikan paksa (Abort), sehingga batch berikutnya langsung melompati putaran bilas.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Instruksi Pengendalian Aliran Program: JMP dan LBL</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas cara kerja lompatan program menggunakan Jump (JMP) dan Label (LBL), pengaruhnya terhadap koil output dan timer yang terlompati, serta pencegahan wajib jebakan infinite loop yang dapat memicu watchdog fault CPU.</p>

  <details>
  <summary><h3>A. Mekanisme Jump Forward (JMP → LBL) untuk Melewati Blok Rung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana JMP maju melompati sekumpulan rung saat kondisi tertentu terpenuhi guna menghemat waktu scan atau memisahkan mode operasi.</p>

  <h4>Poin bahasan</h4>
  <p>Pasangan unik JMP dengan tujuan LBL; aturan penamaan label unik dalam satu program/POU; perilaku CPU ketika melompati blok rung (instruksi di dalamnya TIDAK dievaluasi ulang).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>JMP(Label_Name); LBL(Label_Name).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah aman: (1) letakkan LBL selalu di bawah (forward jump) untuk menghindari risiko loop tak terbatas, (2) periksa seluruh output, timer, dan counter yang berada di dalam zona terlompati.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada mode Maintenance, rung 10 memuat `JMP(Akhir_Auto)` sehingga rung 11–30 (logika produksi otomatis) dilewati dan PLC menghemat 2 ms waktu scan. Namun seluruh koil yang sempat menyala di rung 15 akan tetap menyala membeku jika tidak dimatikan sebelum melompat! Latihan: sebutkan dampak yang terjadi bila tombol Stop berada di dalam zona yang sedang dilompati JMP.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya dipakai secara selektif; pada PLC modern, penataan modular dengan subrutin atau state machine umumnya jauh lebih aman dan rapi.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan eksekusi siklus scan (Subbab 1E) dengan dampak pembekuan register di Subbab 14B. Sumber: Petruzella (2023).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira melompati sebuah rung dengan instruksi JMP otomatis mematikan (FALSE) seluruh koil output di dalam rung tersebut.</p>

  </details>

  <details>
  <summary><h3>B. Efek Pembekuan Output, Timer, dan Latch di dalam Zona yang Dilompati</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis kondisi berbahaya ketika status output fisik, timer TON, atau alarm membeku pada keadaan terakhirnya saat rung dilewati JMP.</p>

  <h4>Poin bahasan</h4>
  <p>Mengapa koil OTE biasa mempertahankan status terakhirnya (beku ON atau OFF) ketika tidak dieksekusi sama sekali; timer yang berhenti menghitung ET meskipun waktu dunia nyata terus berjalan; risiko motor tetap berputar tanpa perlindungan interlock.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Prinsip: 'tidak dieksekusi ≠ di-reset ke FALSE'.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pencegahan: (1) hindari menaruh interlock keselamatan atau timer kritis di dalam zona JMP, (2) bila terpaksa melompati blok kendali, lakukan reset aman semua output terkait sebelum instruksi JMP aktif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika koil `Pompa_A` bernilai TRUE pada scan ke-100 lalu pada scan ke-101 kondisi `JMP` menjadi TRUE dan melompati rung `Pompa_A`, maka `Pompa_A` tetap bernilai TRUE meski syarat pengamannya berubah FALSE di rung luar! Latihan: jelaskan perbedaan perilaku koil `Pompa_A` jika kita memakai kontak pemilih mode di tiap rung dibanding memakai JMP.</p>

  <h4>Batas Cakupan</h4>
  <p>Aturan ini berlaku umum pada hampir seluruh arsitektur PLC IEC maupun klasik.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi alasan utama mengapa pemrograman terstruktur (Subbab 15) lebih diutamakan daripada JMP sembarangan. Sumber: Bolton (2015).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menaruh rung pematian output di luar zona JMP sehingga aktuator menggantung menyala setelah mode diganti.</p>

  </details>

  <details>
  <summary><h3>C. Jump Backward (Loop Terbatas) dan Risiko Watchdog Timeout CPU</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami cara kerja lompatan mundur untuk membuat iterasi array sederhana sekaligus menghitung batas jumlah iterasi agar tidak memicu CPU Watchdog Fault.</p>

  <h4>Poin bahasan</h4>
  <p>Konsep siklus iterasi (`Idx := Idx + 1; IF Idx < N THEN JMP(Loop_Start)`); batas waktu watchdog perangkat keras PLC (umumnya 100–500 ms); alasan mengapa lompatan mundur tanpa syarat berhenti pasti membekukan seluruh mesin.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>T_loop = N_iterasi × T_per_iterasi; syarat wajib: `T_scan_lain + T_loop < T_watchdog`.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pengamanan loop: (1) inisialisasi penghitung loop ke 0 sebelum label, (2) pastikan penghitung selalu bertambah di setiap putaran, (3) batasi nilai N maksimum secara ketat dan uji skenario terburuk.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah loop menjumlahkan 20 elemen array (tiap putaran memakan ~0,01 ms → total 0,2 ms, sangat aman di bawah watchdog 200 ms). Namun jika salah menulis syarat berhenti menjadi `LES(Idx, 0)` atau lupa menambah `Idx := Idx + 1`, CPU berputar selamanya hingga watchdog fault mematikan seluruh pabrik! Latihan: sebutkan mengapa satu iterasi per scan kadang lebih aman dibanding loop mundur dalam satu scan.</p>

  <h4>Batas Cakupan</h4>
  <p>Penggunaan sintaks loop `FOR..DO` atau `WHILE..DO` dalam bahasa Structured Text dibahas lebih lanjut pada Buku 16.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan batas waktu scan (Subbab 1E) dengan indeks array (Bab 11). Sumber: IEC 61131-3 (2025).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengubah nilai variabel pencacah loop ke 0 di dalam badan loop sehingga syarat keluar tidak pernah tercapai.</p>

  </details>

  <details>
  <summary><h3>D. Menghindari Spaghetti Logic akibat Penggunaan JMP Berlebihan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali ciri-ciri kode sulit dilacak (spaghetti logic) akibat lompatan bersilang antar-bagian program dan cara merestrukturisasinya dengan lebih bersih.</p>

  <h4>Poin bahasan</h4>
  <p>Masalah pemeliharaan ketika teknisi lapangan mencoba membaca alur kerja online tetapi nilai rung tidak berubah warna; aturan sederhana: maksimum satu JMP maju terlokalisasi bila memang tak terhindarkan, tidak boleh bersilang-silang.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Anti-pola: JMP maju → JMP mundur → label bertumpuk dalam satu file utama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah refaktor: (1) ganti lompatan pemilihan mode dengan pemisahan subrutin yang jelas atau kontak kondisional eksplisit, (2) ganti lompatan multi-langkah dengan `Step_No` (Bab 13C), (3) dokumentasikan alasan jelas bila JMP tetap dipakai.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Program lama memiliki 6 perintah JMP ke 4 label berbeda di dalam 120 rung untuk mengatur tiga resep produk. Ketika satu resep berubah, teknisi sering tersesat. Merombaknya menjadi 3 subrutin terpisah (Bab 15) atau 1 blok `Step_No` memangkas waktu troubleshooting secara drastis. Latihan: tuliskan dua gejala saat memantau program online yang menandakan kode berada dalam zona lompatan JMP.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya berfokus pada keterbacaan program Ladder Diagram lokal.</p>

  <h4>Keterkaitan</h4>
  <p>Mengarahkan langsung pembaca dari penggunaan JMP (Bab 14) menuju struktur modular subrutin (Bab 15). Sumber: Bolton (2015).</p>

  <h4>Kesalahan umum</h4>
  <p>Membuat dua instruksi LBL bernama sama di dalam satu rutin yang langsung memicu error kompilasi.</p>

  </details>

  <details>
  <summary><h3>E. Alternatif Aman Pengganti JMP pada PLC Modern</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan situasi spesifik di mana JMP masih relevan dibanding alternatif lebih aman seperti enable pin, subrutin, atau state machine.</p>

  <h4>Poin bahasan</h4>
  <p>Tabel perbandingan: JMP maju (sangat jarang perlu di CPU cepat), Subrutin/Function Block (baik untuk modularitas dan penggunaan ulang), State Machine `Step_No` (terbaik untuk proses berurutan), Enable flag pada tiap rung (paling transparan bagi tim perawatan).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pilihan utama: State Machine > Subrutin > Enable Flag > JMP.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah keputusan: sebelum menaruh JMP, tanyakan apakah logika yang sama bisa ditulis dengan satu baris pembanding `EQU(Mode, ...)` tanpa mengorbankan kinerja scan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>PLC modern memproses ratusan rung hanya dalam 1–2 ms, sehingga alasan historis 'memakai JMP demi menghemat memori/scan' sebagian besar sudah tidak relevan untuk kontrol pabrik kecil–menengah. Transparansi diagnosis jauh lebih berharga. Latihan: pilih alternatif terbaik pengganti JMP untuk memisahkan mode 'Manual' dan 'Auto'.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas arsitektur objek-berorientasi tingkat lanjut IEC 61131-3.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 14 sekaligus membuka pembahasan Subrutin pada Bab 15. Sumber: IEC 61131-3 (2025).</p>

  <h4>Kesalahan umum</h4>
  <p>Menempatkan JMP untuk 'menghemat 0,1 ms waktu scan' sambil menanggung risiko bug koil output membeku.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Subrutin (JSR/SBR/RET), Modularitas, dan Passing Parameter</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan teknik memecah program besar menjadi modul subrutin yang rapi dan dapat digunakan ulang, lengkap dengan konsep pemanggilan kondisional vs tak bersyarat, passing parameter masuk/keluar, serta pencegahan koil beku.</p>

  <details>
  <summary><h3>A. Arsitektur Program Utama dan Subrutin (JSR, SBR, RET)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan alur eksekusi saat program utama memanggil subrutin (JSR), menjalankan blok SBR, lalu kembali tepat ke instruksi sesudah JSR melalui RET.</p>

  <h4>Poin bahasan</h4>
  <p>Perbedaan antara Main Routine (selalu dipanggil tiap scan) dan Subrutin (hanya berjalan bila dipanggil JSR); cara mengorganisasi subrutin berdasarkan fungsi fisik (mis. `SR_Konveyor`, `SR_Pemanas`, `SR_Alarm`, `SR_Scaling`).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>JSR(Sub_Name); SBR (header penerima parameter); RET (kembali lebih awal ke pemanggil).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pemecahan modul: (1) bagi mesin besar ke 4–8 blok fungsional yang jelas, (2) panggil masing-masing satu kali dari program utama secara berurutan, (3) beri nama awalan konsisten agar mudah dicari.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Program utama berisi 5 rung saja: Rung 1 `JSR(SR_Input_Scaling)`, Rung 2 `JSR(SR_Mode_Logic)`, Rung 3 `JSR(SR_Batch_Seq)`, Rung 4 `JSR(SR_Outputs)`, Rung 5 `JSR(SR_Alarms)`. Alur pembacaan menjadi sangat jelas bagi teknisi baru. Latihan: sebutkan kerugian bila seluruh 400 rung ditaruh rata dalam satu Main Routine tunggal.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pemrograman Function Block (FB) berorientasi objek multi-instance penuh dalam Structured Text (milik Buku 16).</p>

  <h4>Keterkaitan</h4>
  <p>Menyediakan solusi rapi bagi masalah spaghetti logic Bab 14D. Sumber: Petruzella (2023).</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis subrutin yang bagus tetapi lupa menambahkan instruksi JSR di Main Routine sehingga subrutin tidak pernah tereksekusi sekali pun.</p>

  </details>

  <details>
  <summary><h3>B. Passing Parameter Masuk (IN) dan Keluar (OUT) pada Subrutin</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan mekanisme kirim parameter input dan terima nilai hasil agar satu subrutin logika dapat dipakai ulang oleh beberapa motor atau pompa serupa.</p>

  <h4>Poin bahasan</h4>
  <p>Konsep pemetaan argumen pada `JSR` → `SBR` → `RET`; pemisahan antara variabel lokal subrutin (sementara) dan variabel global yang diteruskan; keuntungan satu perbaikan logika otomatis berlaku bagi semua pemanggil.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Panggilan contoh: `JSR(SR_Scaling, Raw_1, 4000, 20000, 0.0, 10.0 → Tekanan_1)`.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah aman: (1) cocokkan urutan dan tipe data parameter antara JSR dan SBR secara presisi, (2) pastikan subrutin yang dipakai ulang tidak memakai timer/counter global bersama (wajib pass instance atau alamat terpisah).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu subrutin `SR_Hitung_Volume` menerima `(Jari2, Tinggi)` dan mengembalikan `Volume`. Program utama memanggilnya dua kali: pertama untuk Tangki A (`r=0,5; h=2,0 → 1,57 m³`) dan kedua untuk Tangki B (`r=0,8; h=3,0 → 6,03 m³`). Latihan: sebutkan kesalahan fatal jika subrutin yang dipanggil dua kali memakai satu register `Hasil_Temp` statis yang dibaca dari luar.</p>

  <h4>Batas Cakupan</h4>
  <p>Pada IEC 61131-3 modern, blok Function (FC) dan Function Block (FB) lebih dianjurkan karena pemeriksaan tipe parameter dilakukan otomatis saat kompilasi.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan scaling (Bab 6A) ke bentuk modul dapat-pakai-ulang (reusable). Sumber: IEC 61131-3 (2025).</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar urutan dua argumen bertipe sama (mis. `Raw_Min` dan `Raw_Max`) sehingga hasil perhitungan berbalik negatif.</p>

  </details>

  <details>
  <summary><h3>C. Subrutin Kondisional vs Tak Bersyarat dan Efek Pembekuan Status</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis bahaya memanggil subrutin secara kondisional (berdasarkan syarat tombol/mode) dibandingkan memanggilnya terus-menerus tiap scan.</p>

  <h4>Poin bahasan</h4>
  <p>Kesamaan efek antara subrutin yang tidak dipanggil dan zona yang dilompati JMP (koil, timer, dan register tidak terbarui dan membeku pada nilai terakhir); kapan pemanggilan kondisional boleh dipakai (mis. inisialisasi First Scan saja).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pola aman: panggil JSR tanpa syarat (`Always TRUE`), lalu kelola kondisi aktifnya di dalam subrutin.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah evaluasi: (1) tanyakan apakah subrutin berisi output fisik, timer, atau alarm? (2) bila ya, wajib panggil tiap scan dan gunakan bit enable di dalamnya agar status selalu terbarui ke kondisi aman saat mode berubah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Subrutin `SR_Inisialisasi` dipanggil kondisional hanya saat `First_Scan = TRUE` untuk mengisi default resep — ini aman dan rapi. Sebaliknya, memanggil `SR_Motor_Control` hanya saat `Auto_Mode = TRUE` membuat motor tetap menyala beku ketika operator memindah sakelar ke Manual! Latihan: jelaskan mengapa penggunaan `First_Scan` untuk memanggil `SR_Init` sangat bermanfaat.</p>

  <h4>Batas Cakupan</h4>
  <p>Sangat selaras dengan aturan eksekusi JMP Bab 14B.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah jebakan umum debugging di lapangan (Bab 18) dan mendisiplinkan struktur Bab 20. Sumber: Bolton (2015).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghubungkan syarat `Auto_Mode` di depan `JSR(SR_Output)` sambil mengharapkan semua output otomatis mati ketika `Auto_Mode` dimatikan.</p>

  </details>

  <details>
  <summary><h3>D. Batas Kedalaman Subrutin Bersarang (Nested Calls) dan Larangan Rekursi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan konsep stack pemanggilan ketika subrutin memanggil subrutin lain serta alasan tegas mengapa rekursi tidak diperbolehkan pada PLC.</p>

  <h4>Poin bahasan</h4>
  <p>Bagaimana CPU menyimpan alamat kembali di call stack; batas kedalaman nesting pabrikan (umumnya 4–16 tingkat); risiko stack overflow atau siklus scan meledak akibat pemanggilan melingkar (A memanggil B, B memanggil A).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Kedalaman aman praktis: ≤ 3 tingkat (`Main → Sub_Unit → Helper`).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pencegahan: (1) gambar peta pohon pemanggilan subrutin sebelum mengkode, (2) pastikan tidak ada panah melingkar kembali ke induknya, (3) batasi kedalaman agar mudah ditelusuri.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Main memanggil `SR_Stasiun1`, yang memanggil `SR_Konveyor` (kedalaman 2 tingkat — sangat sehat). Bila `SR_Konveyor` keliru memanggil balik `SR_Stasiun1`, CPU mengalami rekursi tak terbatas dan berhenti seketika karena stack overflow. Latihan: sebutkan mengapa PLC industri menghindari rekursi walau bahasa komputer umum mengizinkannya.</p>

  <h4>Batas Cakupan</h4>
  <p>Periksa batas maksimum nesting stack di manual spesifik CPU PLC yang digunakan.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi aturan aliran program deterministik dari Bab 14C. Sumber: IEC 61131-3 (2025).</p>

  <h4>Kesalahan umum</h4>
  <p>Membuat struktur pemanggilan terlalu dalam (6–8 lapis) sehingga teknisi kesulitan menemukan lokasi rung yang benar-benar mengendalikan sebuah output.</p>

  </details>

  <details>
  <summary><h3>E. Retur Dini (Conditional RET) dan Penutupan Status Aman</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan instruksi RET bersyarat secara terukur untuk menghentikan evaluasi sisa subrutin bila data input belum valid.</p>

  <h4>Poin bahasan</h4>
  <p>Contoh pemakaian RET untuk menolak perhitungan berat jika `Sensor_Fault = TRUE` atau `Length = 0`; kewajiban menetapkan nilai keluaran aman sebelum mengeksekusi RET agar output lama tidak menggantung.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pola: `IF Fault THEN (Output := 0; RET)`.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah aman: (1) tulis nilai default/aman pada semua parameter output di bagian atas atau tepat sebelum `RET`, (2) dokumentasikan kondisi yang memicu penghentian dini pada komentar awal subrutin.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada awal subrutin `SR_Hitung_Laju`, jika `Pembagi_Waktu <= 0`, subrutin mengatur `Laju := 0.0`, menyalakan bit `Warn_DivZero`, lalu memanggil `RET` sehingga sisa 20 rung perhitungan tidak dieksekusi dengan angka tidak sah. Latihan: sebutkan risiko jika hanya memanggil `RET` tanpa mengisi `Laju := 0.0` lebih dulu.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mengembalikan kendali ke satu tingkat pemanggil di atasnya (bukan melompat langsung keluar ke Main Routine dari nested call).</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan penjagaan pembagi nol (Bab 5D) dengan desain subrutin bersih. Sumber: Petruzella (2023).</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang terlalu banyak instruksi RET tersebar di tengah subrutin sehingga sulit dipastikan jalur mana yang dieksekusi saat debugging.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Master Control Relay (MCR), Zone Control, dan Keselamatan Interlock</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan cara kerja zona Master Control Relay (MCR) di dalam perangkat lunak PLC, perbedaannya dengan JMP, serta batas tegas mengapa MCR perangkat lunak TIDAK PERNAH menggantikan relay keselamatan fisik (hardwired E-Stop).</p>

  <details>
  <summary><h3>A. Cara Kerja Pasangan Zona MCR (Pembuka dan Penutup)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan perilaku unik zona MCR di mana saat kondisi MCR FALSE, semua rung di dalamnya tetap dievaluasi dengan hasil logika FALSE (non-retentif).</p>

  <h4>Poin bahasan</h4>
  <p>Perbedaan mendasar MCR vs JMP: JMP melompati rung (output membeku), sedangkan MCR tetap memindai rung dengan daya logika kiri dimatikan (memaksa koil OTE biasa menjadi FALSE dan timer TON ter-reset); sintaks pasangan `MCR(enable)` ... `MCR(unconditional end)`.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>MCR_Start (berkondisi) ... [Zona Rung] ... MCR_End (penutup zona).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan: (1) selalu pasangkan pembuka dan penutup MCR secara tepat, (2) letakkan hanya koil non-retentif yang memang harus mati saat zona dinonaktifkan, (3) jangan menyisipkan logika pengamanan atau alarm umum di dalam zona.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ketika sakelar 'Auto Enable' di atas MCR dibuka (FALSE), seluruh koil konveyor dan pemanas biasa di antara MCR_Start dan MCR_End langsung mati (FALSE) dan seluruh TON di dalamnya ter-reset ke ET = 0 — berbeda tajam dari JMP yang membiarkannya menyala! Latihan: sebutkan satu keunggulan MCR dibanding JMP saat mematikan sekumpulan koil OTE.</p>

  <h4>Batas Cakupan</h4>
  <p>Pada sistem IEC modern, penggunaan variabel Boolean `Zone_Enable` yang dipasang eksplisit sering lebih disukai daripada MCR karena lebih transparan.</p>

  <h4>Keterkaitan</h4>
  <p>Membedakan perilaku zona secara tegas terhadap JMP (Bab 14B) dan subrutin kondisional (Bab 15C). Sumber: Bolton (2015).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memasang rung penutup `MCR_End` sehingga seluruh sisa program di bawahnya ikut mati tanpa sengaja.</p>

  </details>

  <details>
  <summary><h3>B. Perilaku Instruksi Retentif (Latch/OTL, RTO, MOVE) di dalam Zona MCR</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis mengapa instruksi retentif seperti Set/Reset (OTL/OTU), timer retentif (RTO), dan counter tidak otomatis ter-reset ketika zona MCR dimatikan.</p>

  <h4>Poin bahasan</h4>
  <p>Saat daya rung kiri FALSE pada MCR nonaktif: OTE menjadi FALSE, namun instruksi kondisional tepi/retentif (OTL, CTU, RTO, MOVE, ADD) hanya berhenti aktif dan tetap mempertahankan nilai memori terakhirnya.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Matriks perilaku saat MCR = FALSE: OTE → FALSE; TON → Reset; OTL/SET → Tetap; RTO → Tahan ET; MOVE → Tahan OUT.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pemeriksaan: audit seluruh rung di dalam zona MCR; untuk setiap instruksi OTL/SET atau RTO yang harus mati saat zona nonaktif, tambahkan instruksi reset eksplisit di luar zona MCR.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di dalam zona MCR terdapat dua koil: `Koil_A (OTE)` dan `Koil_B (OTL/Latch)`. Saat kondisi MCR jatuh menjadi FALSE, `Koil_A` langsung padam, tetapi `Koil_B` tetap menyala (TRUE) hingga ada perintah `OTU/Reset` khusus. Latihan: sebutkan status `CTU.CV` bila berada di dalam zona MCR yang tiba-tiba dimatikan.</p>

  <h4>Batas Cakupan</h4>
  <p>Periksa perilaku vendor spesifik karena detail reset timer pada mode MCR bisa sedikit berbeda pada PLC generasi sangat lama.</p>

  <h4>Keterkaitan</h4>
  <p>Menyambungkan sifat retensi RTO (Bab 2E) dan OTE/OTL ke tata kelola zona yang aman. Sumber: Petruzella (2023).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira mematikan zona MCR pasti menolkan seluruh register data dan mematikan semua bit Latch di dalamnya.</p>

  </details>

  <details>
  <summary><h3>C. Mengapa MCR Perangkat Lunak Bukan Pengganti E-Stop Fisik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menegaskan batas keselamatan mesin (functional safety): sirkuit Emergency Stop dan interlock pintu berbahaya wajib diputus secara perangkat keras di luar PLC standar.</p>

  <h4>Poin bahasan</h4>
  <p>Alasan kegagalan tunggal perangkat lunak (CPU crash, bug kode, output transistor hubung singkat/welded relay contact) dapat membuat MCR gagal memutus beban; peran safety relay / safety PLC bersertifikat (ISO 13849 / IEC 62061); penggunaan input E-Stop ke PLC hanya sebagai sinyal informasi/monitoring.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Prinsip keselamatan: Hardware Safety Circuit memutus daya aktuator utama; PLC MCR hanya untuk manajemen logika proses.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah audit keselamatan: (1) pastikan tombol E-Stop memutus koil kontaktor utama atau input STO (Safe Torque Off) melalui relay keselamatan independen, (2) sambungkan kontak bantu (auxiliary contact) E-Stop ke PLC agar program ikut mereset langkah proses ke kondisi aman.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebuah kontaktor motor lengket atau modul output PLC gagal tertutup (short-circuit), menonaktifkan zona MCR di dalam program tidak akan mampu menghentikan motor. Karena itu, E-Stop fisik wajib memutus suplai daya utama secara independen dan terpisah. Latihan: jelaskan mengapa dua fungsi berbeda ini (safety hardwired vs status PLC) harus dipasang paralel pada tombol E-Stop.</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan kategori keselamatan PL/SIL (ISO 13849) secara penuh berada di luar cakupan buku instruksi data PLC ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga standar keselamatan bidang Teknik Mesin/Mekatronika pada seluruh contoh kendali Bab 13–19. Sumber: Bolton (2015).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghubungkan tombol E-Stop hanya ke satu input PLC biasa dan mengandalkan rung MCR untuk menghentikan mesin berbahaya.</p>

  </details>

  <details>
  <summary><h3>D. Menghindari MCR Bersarang dan Kesalahan Pemetaan Output Ganda</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencegah kerumitan debugging akibat zona MCR bertumpuk (nested MCR) atau koil ganda yang ditulis di dalam dan di luar zona MCR.</p>

  <h4>Poin bahasan</h4>
  <p>Mengapa MCR bersarang sering membingungkan tim perawatan (saat MCR luar aktif tapi dalam mati atau sebaliknya); larangan 'double coil syndrome' ketika satu output fisik dikendalikan oleh satu OTE di dalam MCR dan satu OTE lain di luar MCR.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Aturan emas: satu alamat output fisik (mis. `Q0.0`) hanya boleh memiliki tepat satu koil OTE di seluruh proyek.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah koreksi: bila sebuah output perlu dikendalikan dari dua zona (Auto vs Manual), tulis ke bit internal terpisah (`Auto_Cmd` dan `Manual_Cmd`), lalu gabungkan keduanya secara OR pada satu rung output tunggal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Program menaruh `OTE(Katup_1)` di rung 20 (dalam MCR Auto) dan `OTE(Katup_1)` lagi di rung 50 (di luar MCR untuk Manual). Saat mode Auto aktif, rung 50 menimpa hasil rung 20 di akhir scan sehingga katup tampak tidak merespons! Latihan: gambarkan cara memperbaiki double coil tersebut memakai dua bit perantara.</p>

  <h4>Batas Cakupan</h4>
  <p>Koreksi pola ini berlaku juga pada blok instruksi pemindahan nilai (double destructive write MOVE).</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat disiplin siklus scan (Subbab 1E) sebelum praktik terbaik Bab 20. Sumber: Petruzella (2023).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira ketika zona MCR sedang mati, rung `OTE` di dalamnya tidak memengaruhi koil ganda yang berada di bagian lain program.</p>

  </details>

  <details>
  <summary><h3>E. Pola Pengganti MCR Modern: Flag `Zone_Enable` Eksplisit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan kontak syarat `Zone_Enable` di awal tiap rung atau blok logika sebagai alternatif modern yang jauh lebih jernih daripada instruksi MCR.</p>

  <h4>Poin bahasan</h4>
  <p>Perbandingan keterbacaan: saat memantau layar online 30 rung ke bawah dari `MCR_Start`, teknisi tidak langsung terlihat bahwa daya rung sedang diputus dari atas; dengan kontak `Zone_Enable` di awal tiap rung, status aktif/mati langsung terlihat hijau/abu-abu di setiap baris.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pola: `[Zone_Enable] AND [Syarat_Rung] → (Output)`.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah migrasi: (1) definisikan satu koil master `Auto_Zone_OK` berisi semua izin non-safety, (2) pasang kontak `Auto_Zone_OK` secara konsisten di depan setiap perintah gerakan otomatis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ketika teknisi membuka layar rung 45 untuk mencari tahu mengapa `Conveyor_3` tidak berjalan, kontak `Auto_Zone_OK` yang berwarna mati tepat di sebelah kiri rung langsung menunjukkan penyebabnya dalam 1 detik tanpa perlu menggulir naik 30 rung mencari `MCR_Start`. Latihan: sebutkan satu kondisi saat `MCR` warisan masih harus dipahami oleh teknisi perawatan.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada perancangan kode PLC yang mudah dirawat sepanjang umur mesin.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup pembahasan pengendalian aliran program (Bab 14–16) dan membuka topik data terstruktur (Bab 17). Sumber: IEC 61131-3 (2025).</p>

  <h4>Kesalahan umum</h4>
  <p>Menempatkan puluhan syarat seri panjang di setiap rung tanpa merangkumnya ke satu tag izin gabungan `Zone_Enable`.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Struktur Data Pengguna (UDT/STRUCT) Tingkat Pengantar</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan User-Defined Data Type (UDT / STRUCT) sebagai cara menyatukan berbagai tipe data berbeda (BOOL, INT, REAL, TIME) milik satu peralatan atau resep ke dalam satu cetakan terstruktur yang rapi.</p>

  <details>
  <summary><h3>A. Konsep Dasar UDT/STRUCT: Menyatukan Tipe Data Berbeda</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan keunggulan UDT dibandingkan array biasa (array menuntut tipe seragam, sedangkan UDT boleh menggabungkan BOOL, INT, REAL, dan TIME dalam satu paket).</p>

  <h4>Poin bahasan</h4>
  <p>Analogi kartu identitas peralatan/resep; sintaks akses anggota memakai notasi titik (dot notation), mis. `Motor_1.Speed_SP` atau `Motor_1.Run_Cmd`; perbedaan deklarasi tipe cetakan (type) dan instansiasi tag (instance).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Contoh: `TYPE Motor_UDT : STRUCT Run_Cmd : BOOL; Fault : BOOL; Speed_SP : REAL; Total_Jam : DINT; END_STRUCT; END_TYPE`.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah merancang UDT: (1) daftar semua atribut yang selalu dimiliki satu jenis objek (mis. Pompa atau Resep), (2) pilih tipe data tepat untuk tiap atribut, (3) beri nama field singkat, jelas, dan menyertakan satuan bila numerik (mis. `Temp_SP_C`).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Alih-alih membuat 16 tag lepas untuk 4 pompa (`P1_Run`, `P2_Run`, `P1_Speed`, ...), buat 1 cetakan `Pompa_UDT` lalu instansiasikan `Pompa_1`, `Pompa_2`, `Pompa_3`, dan `Pompa_4`. Penambahan satu field baru (mis. `Amps_A : REAL`) pada UDT otomatis muncul di keempat pompa sekaligus! Latihan: rancang 4 field untuk `Resep_Batch_UDT` beserta tipe datanya.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pewarisan kelas (inheritance/OOP penuh) yang berada di luar tingkat pengantar buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan tipe data dasar (Bab 1) ke organisasi program modular (Bab 15). Sumber: IEC 61131-3 (2025).</p>

  <h4>Kesalahan umum</h4>
  <p>Membuat satu UDT raksasa berisi seluruh variabel satu pabrik sehingga sulit dipahami dan boros memori saat diinstansiasi berulang.</p>

  </details>

  <details>
  <summary><h3>B. Membuat Array of UDT untuk Mengelola Banyak Mesin atau Resep</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggabungkan array (Bab 11) dan UDT (Subbab 17A) menjadi `ARRAY[1..N] OF Resep_UDT` untuk menyimpan tabel resep multi-parameter yang terorganisasi rapi.</p>

  <h4>Poin bahasan</h4>
  <p>Kemudahan memilih seluruh parameter resep hanya dengan satu perintah salin: `Resep_Aktif := Daftar_Resep[Idx]` (satu instruksi alih-alih 10 MOVE terpisah); dukungan pengindeksan aman dengan batas LIM.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Daftar_Resep : ARRAY[0..19] OF Resep_UDT; total byte = 20 × sizeof(Resep_UDT).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pemakaian: (1) pastikan `Idx` tervalidasi dengan `LIM(0, Idx, 19)`, (2) gunakan satu perintah MOVE/COP struktur untuk menyalin seluruh paket resep sekaligus, (3) hindari menyalin sebagian field bila tidak disengaja.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah mesin pencampur memiliki 20 resep; masing-masing memuat `Nama_ID (INT)`, `Target_Kg (REAL)`, `Waktu_Aduk (TIME)`, dan `Suhu_SP (REAL)`. Dengan `Daftar_Resep[0..19]`, memilih resep ke-7 cukup satu baris `Resep_Aktif := Daftar_Resep[7]`. Latihan: perkirakan ukuran memori satu elemen `Resep_UDT` (INT+REAL+TIME+REAL) tanpa padding, lalu kalikan 20.</p>

  <h4>Batas Cakupan</h4>
  <p>Padding/alignment byte internal antar-field berbeda tiap arsitektur CPU (umumnya kelipatan 2 atau 4 byte).</p>

  <h4>Keterkaitan</h4>
  <p>Menyempurnakan double-buffering Bab 4E dan array Bab 11A menjadi pola standar industri modern. Sumber: IEC 61131-3 (2025).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengubah isi struct `Daftar_Resep[Idx]` langsung selama proses batch berjalan tanpa menyalinnya dulu ke `Resep_Aktif`.</p>

  </details>

  <details>
  <summary><h3>C. UDT Bersarang (Nested UDT) untuk Hierarki Lini Produksi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun struktur data bertingkat dengan menyisipkan satu UDT kecil di dalam UDT lebih besar (mis. `Valve_UDT` dan `Motor_UDT` di dalam `Tank_UDT`).</p>

  <h4>Poin bahasan</h4>
  <p>Contoh akses hierarkis: `Tank_1.Inlet_Valve.Open_Cmd` dan `Tank_1.Agitator.Speed_SP`; manfaat konsistensi nama pada pabrik dengan banyak tangki atau stasiun kerja kembar.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Kedalaman nesting ideal: 2–3 lapis agar nama tag tidak terlalu panjang saat tampil di layar HMI.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah desain: (1) bangun UDT komponen dasar (`Valve_UDT`, `Analog_UDT`), (2) rakit ke dalam UDT unit (`Tank_UDT`), (3) instansiasikan sesuai jumlah unit fisik di pabrik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua tangki identik `Tank_A` dan `Tank_B` memakai cetakan `Tank_UDT` yang masing-masing mengandung `Level_Sensor : Analog_UDT` dan `Drain_Valve : Valve_UDT`. Operator maupun teknisi yang sudah paham `Tank_A.Drain_Valve.Fault` langsung mengenali `Tank_B.Drain_Valve.Fault`. Latihan: tuliskan jalur akses untuk setpoint suhu pada tangki ke-2 dalam hierarki tersebut.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pemetaan OPC-UA Information Model penuh (milik komunikasi tingkat lanjut).</p>

  <h4>Keterkaitan</h4>
  <p>Selaras dengan prinsip modularitas hierarkis subrutin pada Bab 15D. Sumber: IEC 61131-3 (2025).</p>

  <h4>Kesalahan umum</h4>
  <p>Menumpuk 5–6 lapis struktur bersarang sehingga penulisan nama tag menjadi terlalu panjang dan lambat diketik saat debugging online.</p>

  </details>

  <details>
  <summary><h3>D. Integrasi UDT sebagai Parameter Subrutin dan Komunikasi HMI</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Meneruskan satu tag UDT tunggal ke dalam subrutin atau layar faceplate HMI guna memangkas jumlah sambungan parameter secara drastis.</p>

  <h4>Poin bahasan</h4>
  <p>Perbandingan memetakan 12 parameter lepas ke layar popup pompa vs memetakan 1 objek `Pompa_UDT`; konsistensi tampilan faceplate untuk seluruh unit kembar.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Panggilan bersih: `JSR(SR_Pompa, Pompa_1)` atau `FB_Pompa(Data := Pompa_1)`.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja sama PLC–HMI: (1) kunci nama dan urutan field UDT sebelum membuat layar popup HMI, (2) beritahu tim HMI jika ada penambahan/penghapusan field agar alamat tidak bergeser.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu layar popup motor di HMI dipakai ulang oleh 10 motor berbeda hanya dengan mengarahkan pointer faceplate ke `Motor[1]`, `Motor[2]`, ..., `Motor[10]`. Mengubah warna tombol 'Stop' satu kali otomatis memperbarui kesepuluh popup. Latihan: sebutkan risiko mengubah urutan field di tengah struktur UDT yang sudah terhubung ke HMI aktif.</p>

  <h4>Batas Cakupan</h4>
  <p>Konfigurasi protokol jaringan HMI–PLC (Ethernet/IP, Profinet) berada di lingkup Buku 20.</p>

  <h4>Keterkaitan</h4>
  <p>Memaksimalkan manfaat passing parameter Bab 15B pada proyek berskala menengah. Sumber: Petruzella (2023).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengedit nama field UDT secara sepihak di PLC lalu langsung men-download saat pabrik sedang berjalan tanpa menyinkronkan ulang tag HMI.</p>

  </details>

  <details>
  <summary><h3>E. Dampak Perubahan Struktur UDT saat Online dan Re-Inisialisasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami mengapa mengedit definisi UDT sering memaksa PLC melakukan kompilasi ulang dan berpotensi mereset nilai aktual (re-init) seluruh instansinya.</p>

  <h4>Poin bahasan</h4>
  <p>Perbedaan mengubah nilai isi tag (aman online) vs mengubah struktur/jumlah byte UDT (rawan reset nilai retentif seluruh array resep); strategi menyisipkan beberapa field cadangan (`Spare_INT`, `Spare_REAL`) sejak desain awal.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Strategi cadangan: sisakan 1–2 slot `Spare_Bool`, `Spare_DINT`, `Spare_REAL` di ujung UDT untuk pengembangan masa depan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pengamanan sebelum mengedit UDT: (1) cadangkan (backup) seluruh nilai aktual resep dan parameter mesin ke berkas CSV/snapshot offline, (2) lakukan download saat mesin berhenti aman, (3) pulihkan kembali nilai resep yang sudah dicadangkan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Menambahkan satu field `BOOL` baru ke `Resep_UDT` pada mesin yang menyimpan 50 resep dapat memicu PLC menolkan seluruh 50 resep saat download. Menyisakan `Spare_1 : REAL` dan `Spare_Word : WORD` sejak awal memungkinkan penambahan fitur baru tanpa merusak struktur memori. Latihan: sebutkan dua tindakan wajib sebelum meng-update definisi UDT pada mesin produksi aktif.</p>

  <h4>Batas Cakupan</h4>
  <p>Perilaku tepat online edit bergantung pada versi firmware masing-masing pabrikan PLC.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan disiplin manajemen memori (Bab 1A) dengan praktik pemeliharaan aman (Bab 20). Sumber: IEC 61131-3 (2025).</p>

  <h4>Kesalahan umum</h4>
  <p>Menambah field baru langsung di tengah-tengah UDT saat jadwal produksi padat tanpa mem-backup nilai aktual.</p>

  </details>

  <details>
  <summary><h3>F. Kapan Menggunakan UDT vs Tag Datar Sederhana</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan aturan praktis kapan pembuatan UDT memberi nilai tambah tinggi dibandingkan cukup menggunakan tag skalar biasa.</p>

  <h4>Poin bahasan</h4>
  <p>Proyek kecil (1 konveyor, 2 sensor, 1 motor) lebih cepat dan jelas memakai tag datar biasa; proyek berulang (≥ 3 unit kembar, tabel resep multi-parameter, sistem batch) sangat diuntungkan oleh UDT.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Ambang praktis: ≥ 3 objek identik atau ≥ 4 parameter per objek resep → pertimbangkan UDT.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penilaian: jika sebuah objek hanya muncul satu kali dan tidak memiliki atribut terstruktur yang sering disalin bersama, tag datar sudah cukup bersih.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah mesin pemotong sederhana dengan 1 silinder, 1 tombol start, dan 2 limit switch tidak memerlukan `Silinder_UDT`. Sebaliknya, jalur pengisian 12 nosel dengan kalibrasi waktu dan batas berat masing-masing wajib memakai `ARRAY[1..12] OF Nosel_UDT`. Latihan: putuskan apakah 8 zona pemanas identik lebih baik memakai UDT atau tag datar, disertai alasan singkat.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya berfokus pada keseimbangan kecepatan desain dan kemudahan perawatan.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 17 sebelum memasuki diagnosis register online pada Bab 18. Sumber: Bolton (2015).</p>

  <h4>Kesalahan umum</h4>
  <p>Memaksakan UDT rumit untuk proyek latihan 5 rung sehingga pemula tersesat oleh notasi titik sebelum memahami logika dasar.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Diagnosis Register Online, Watch Table, dan Force/Trap Bit</h2></summary>

<p><strong>Catatan:</strong> Bab ini membekali pembaca dengan teknik pemantauan dan pencarian bug langsung saat PLC terhubung online: menggunakan Watch Table, menampilkan format basis yang tepat, menangkap pulsa satu-scan dengan Trap Bit, serta aturan ketat pemakaian Force.</p>

  <details>
  <summary><h3>A. Menggunakan Watch Table dan Memilih Format Tampilan Register</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengumpulkan tag-tag kunci dari berbagai subrutin ke dalam satu Watch Table terfokus dan memilih format tampilan (DEC, HEX, BIN, FLOAT) yang sesuai konteks.</p>

  <h4>Poin bahasan</h4>
  <p>Mengapa melompat bolak-balik di antara 10 layar subrutin saat troubleshooting membuat kehilangan konteks waktu; kelebihan Watch Table menampilkan `Step_No` (DEC), `Alarm_Word` (BIN/HEX), `Tekanan` (REAL), dan `Timer.ET` (TIME) berdampingan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Format tampilan: BIN untuk bit status/masking; HEX untuk word kode; DEC untuk counter/step; REAL untuk besaran analog.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penyiapan: (1) buat Watch Table khusus untuk satu masalah (mis. 'Debug_Batch_Isi'), (2) masukkan input sensor, setpoint, register antara, dan output aktuator secara berurutan, (3) simpan Watch Table di proyek untuk perawatan masa depan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat `Alarm_Word` tampil `-32765` dalam format desimal bertanda (INT), teknisi bingung. Begitu format tampilan di Watch Table diubah ke heksadesimal/biner, langsung tampak `16#8003` (`1000_0000_0000_0011₂`), artinya hanya bit 0, bit 1, dan bit 15 yang aktif! Latihan: ubah `16#8003` ke INT signed untuk memverifikasi angka `-32.765`.</p>

  <h4>Batas Cakupan</h4>
  <p>Menjaga beban refresh layar agar pemantauan tidak mengganggu komunikasi HMI yang padat.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan konversi basis angka (Bab 1D) dan word alarm (Bab 9E) ke praktik lapangan. Sumber: Petruzella (2023).</p>

  <h4>Kesalahan umum</h4>
  <p>Membaca register masking/status dalam format desimal bertanda sehingga membuang waktu menebak bit mana yang sedang aktif.</p>

  </details>

  <details>
  <summary><h3>B. Menangkap Pulsa Satu-Scan dan Nilai Puncak Memakai Trap Bit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang logika jebakan sementara (trap latch / max-hold) guna menangkap kejadian super cepat (1 siklus scan) yang tak terlihat mata manusia di layar monitor online.</p>

  <h4>Poin bahasan</h4>
  <p>Mengapa pembaruan layar komputer online (sekitar 50–200 ms) hampir selalu melewatkan pulsa 5 ms; pola Trap Bit menggunakan instruksi SET/Latch ketika kondisi error muncul; pola Max-Hold untuk menyimpan nilai puncak tekanan/suhu.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Trap: `IF Error_Cond THEN SET(Trap_Bit)`; Max-Hold: `IF X > X_Max THEN X_Max := X`.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah diagnosis: (1) pasang rung trap sementara pada kondisi yang dicurigai berkedip singkat, (2) biarkan mesin berjalan normal hingga trap tertangkap TRUE, (3) catat juga nilai register pendukung (`Step_No`, `Raw_Value`) saat tepat terjadi dengan one-shot MOVE.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sensor aliran diduga sesaat turun ke nol selama 10 ms dan memicu kesalahan `DIV`. Dengan menambahkan rung `IF Aliran <= 0.0 THEN SET(Trap_Aliran_Nol); MOVE(Step_No, Step_Saat_Error)`, keesokan harinya langsung terbukti bug terjadi tepat di `Step_No = 20`. Latihan: tulis logika sederhana untuk merekam nilai suhu terendah (Min-Hold) selama satu shift.</p>

  <h4>Batas Cakupan</h4>
  <p>Hapus atau nonaktifkan rung trap sementara setelah akar masalah selesai diperbaiki dan didokumentasikan.</p>

  <h4>Keterkaitan</h4>
  <p>Menyelesaikan keterbatasan visualisasi siklus scan cepat (Subbab 1E) dan error aritmatika (Bab 6D). Sumber: Bolton (2015).</p>

  <h4>Kesalahan umum</h4>
  <p>Menatap layar monitor online selama 10 menit sambil berharap mata bisa menangkap glitch pulsa berdurasi 4 ms.</p>

  </details>

  <details>
  <summary><h3>C. Menggunakan Cross-Reference untuk Melacak Penulis Destruktif (Write)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan fitur Cross-Reference (Daftar Rujukan Silang) guna menemukan semua lokasi program yang membaca (R) maupun menulis/menimpa (W) satu register bermasalah.</p>

  <h4>Poin bahasan</h4>
  <p>Cara membedakan akses Read vs Write/Destructive Write; menemukan double coil, double MOVE, atau penulisan tersembunyi oleh blok COP/FLL/HMI; alasan mengapa nilai tag tampak 'berubah sendiri'.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Kolom Cross-Reference: Read (R), Write (W), Read/Write (R/W).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pelacakan: (1) klik kanan tag yang nilainya aneh → buka Cross-Reference, (2) saring hanya akses `W` (Write), (3) periksa urutan scan dari baris penulis pertama hingga terakhir untuk mengetahui nilai akhir pemenang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tag `Setpoint_RPM` selalu kembali menjadi 0 setiap kali tombol Reset ditekan. Cross-Reference menunjukkan 3 titik tulis: HMI (R/W), `SR_Resep` Rung 4 (W), dan ternyata satu perintah `FLL(0, Data[0], 10)` di `SR_Reset` Rung 8 ikut menimpa alamat `Setpoint_RPM`! Latihan: mengapa `FLL` atau `COP` terkadang tidak langsung terlihat saat mencari hanya nama tag elemen tunggal?</p>

  <h4>Batas Cakupan</h4>
  <p>Variabel yang dimodifikasi via indirect indexing (`Array[Idx]`) atau komunikasi eksternal juga perlu diperiksa manual.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi senjata utama mendeteksi overlap COP (Bab 4B) dan double coil (Bab 16D). Sumber: Petruzella (2023).</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya membaca satu rung yang tampak tidak bekerja tanpa memeriksa apakah ada rung lain di bawahnya yang menimpa hasil rung tersebut.</p>

  </details>

  <details>
  <summary><h3>D. Bahaya dan Aturan Ketat Penggunaan Force I/O &amp; Write Value</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami perbedaan antara Write Value sementara dan Force permanen, serta menetapkan aturan keselamatan ketat agar Force tidak tertinggal di mesin.</p>

  <h4>Poin bahasan</h4>
  <p>Sifat Write Value (hanya mengganti nilai satu kali sampai program menimpanya lagi) vs Force (memaksa status input/output mengabaikan kondisi kabel fisik atau logika program); risiko kecelakaan berat bila `Force` ditinggalkan aktif di mesin produksi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Indikator LED 'FORCE' kuning/oranye menyala pada modul CPU PLC.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur keselamatan wajib: (1) gunakan simulasi/test di bangku uji sebelum melakukan force di mesin nyata, (2) bila terpaksa mem-force saat uji terbatas, pasang tanda pengawas dan verifikasi fisik area aman, (3) wajib jalankan 'Remove All Forces' dan pastikan LED FORCE padam sebelum menyerahkan mesin kembali ke operator.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Teknisi mem-force output `Q0.4 (Katup Pengisi)` ke ON untuk menguji kebocoran pipa lalu lupa melepas force saat pulang. Ketika shift berikutnya menekan tombol E-Stop lunak atau selesai batch, katup tetap terbuka dan tangki meluap. Latihan: sebutkan perbedaan hasil saat menggunakan 'Modify/Write Value' dibanding 'Force' pada sebuah input fisik `I0.0`.</p>

  <h4>Batas Cakupan</h4>
  <p>Sangat dilarang mem-force sinyal keselamatan atau interlock darurat dalam kondisi produksi aktif.</p>

  <h4>Keterkaitan</h4>
  <p>Selaras dengan prinsip keselamatan fungsional pada Bab 16C. Sumber: Bolton (2015).</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan LED `FORCE` menyala di panel produksi hanya untuk 'mengakali' sensor lapangan yang sedang rusak tanpa menggantinya.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa Status CPU, Waktu Scan Maksimum, dan Log Diagnostik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membaca diagnostic buffer/status CPU guna melacak penyebab fault perangkat lunak (divide by zero, array out-of-bounds, watchdog timeout) secara cepat.</p>

  <h4>Poin bahasan</h4>
  <p>Informasi kunci pada diagnostic buffer: stempel waktu kejadian, kode event/fault, nomor blok/rung pemicu, serta nilai `Current / Min / Max Scan Time`; perbandingan scan time normal vs lonjakan saat loop dijalankan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Indikator kunci: `T_scan_avg`, `T_scan_max`, dan kode error memori/aritmatika.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah triage saat CPU berhenti (STOP mode): (1) jangan langsung tekan tombol Reset/RUN berulang kali tanpa membaca diagnostic buffer, (2) catat pesan error paling awal (bukan efek sampingnya), (3) telusuri ke blok/indeks yang disebutkan log.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mesin tiba-tiba berhenti dan lampu `ERR/SF` merah menyala. Alih-alih langsung mereset PLC, teknisi membuka diagnostic buffer dan menemukan pesan: *'Area length error reading Array[15] in SR_Resep Rung 12'*. Masalah terselesaikan tepat sasaran dalam 5 menit. Latihan: sebutkan dua informasi yang hilang bila teknisi menekan reset daya listrik PLC sebelum membaca diagnostic buffer.</p>

  <h4>Batas Cakupan</h4>
  <p>Penjelasan mendalam kode error spesifik tiap pabrikan mengacu pada manual resmi vendor terkait.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan seluruh penyebab fault perangkat lunak dari Bab 5D, Bab 6D, Bab 11C, dan Bab 14C. Sumber: IEC 61131-3 (2025).</p>

  <h4>Kesalahan umum</h4>
  <p>Mematikan dan menyalakan ulang daya panel (power cycle) berulang kali tanpa memeriksa kode kesalahan pertama di log CPU.</p>

  </details>

  <details>
  <summary><h3>F. Merekam Snapshot dan Tren Nilai Register untuk Masalah Intermiten</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan perekaman data periodik sederhana (trending internal PLC atau trace software) guna membedah gangguan yang muncul acak sekali setiap beberapa jam.</p>

  <h4>Poin bahasan</h4>
  <p>Kapan Watch Table langsung tidak cukup (misalnya lonjakan tekanan sesaat atau fluktuasi scaling 4–20 mA); penggunaan fitur Trace/Data Logger bawaan perangkat pemrograman untuk memplot nilai register terhadap waktu pada resolusi 1–10 ms.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Sampling interval trace `T_samp`; kapasitas buffer rekaman `N_samp`; total durasi rekaman = `N_samp × T_samp`.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah perekaman: (1) pilih 2–4 register paling dicurigai, (2) atur trigger perekaman pada saat alarm atau nilai melampaui batas (pre-trigger 50% agar kondisi sebelum kejadian ikut terekam), (3) analisis kurva transisi untuk menemukan mana variabel yang berubah pertama kali.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan kapasitas trace 1.000 sampel dan interval 10 ms, durasi jendela rekaman adalah 10 detik. Dengan pre-trigger 50%, sistem menyimpan 5 detik sebelum gangguan dan 5 detik sesudah gangguan sehingga terlihat jelas bahwa sinyal 4–20 mA jatuh ke 0 mA selama 200 ms tepat sebelum pompa berhenti. Latihan: hitung total durasi rekaman bila 2.000 sampel direkam setiap 20 ms.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup integrasi historian SCADA jangka panjang berbulan-bulan (cakupan SCADA/Buku 20+).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup rangkaian alat diagnosis Bab 18 dan siap dipakai dalam studi kasus terpadu Bab 19. Sumber: Petruzella (2023).</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih interval sampling terlalu lambat (mis. 500 ms) saat mencari lonjakan glitch yang berdurasi hanya 20 ms.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Studi Kasus Terpadu: Pengolahan Data Batch dan Stasiun Pengemasan</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengintegrasikan hampir seluruh instruksi Buku 17—timer, counter, scaling, konversi, pembanding, array, UDT, shift register, sequencer, dan diagnosis—dalam satu arsitektur proyek mini lini pengisian dan pengemasan botol.</p>

  <details>
  <summary><h3>A. Arsitektur Data, UDT Resep, dan Peta Register Proyek Terpadu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang struktur data bersih untuk lini mini pencampuran–pengisian–pengemasan botol menggunakan UDT resep dan pemetaan alarm word.</p>

  <h4>Poin bahasan</h4>
  <p>Spesifikasi proyek: 3 tangki bahan baku (scaling level 0–1.000 L), 1 tangki campur (suhu, pengaduk, waktu), 1 konveyor pengemasan dengan deteksi botol cacat (BSL 6 langkah), dan penghitung kardus (12 botol/kardus).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Struktur utama: `Resep_UDT` (Target_A, Target_B, Waktu_Aduk_s, Suhu_SP_C), `Status_Alarm_Word` (16 bit), `Track_Reject` (WORD BSL).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah perancangan awal: (1) definisikan daftar I/O dan satuan teknik, (2) bangun `Resep_UDT` dan array `Daftar_Resep[0..4]`, (3) pisahkan subrutin menjadi Input Scaling, Resep/Validasi, Batch Sequencer, Packaging BSL, dan Alarm/Diagnostik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Resep Produk 1 menyimpan `Target_A = 400 L`, `Target_B = 200 L`, `Waktu_Aduk_s = 60 s`, `Suhu_SP_C = 55,0 °C`. Total volume batch teoretis = 400 + 200 = 600 L. Bila kapasitas maksimum tangki 800 L, validasi resep lulus karena `600 <= 800`. Latihan: tambahkan validasi keamanan jika operator memasukkan `Target_A = 500 L` dan `Target_B = 450 L`.</p>

  <h4>Batas Cakupan</h4>
  <p>Merupakan cetak biru arsitektur data PLC lokal, tanpa desain kelistrikan panel atau jaringan SCADA pabrik.</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 1, Bab 4E, Bab 9E, Bab 15A, dan Bab 17A–17B. Sumber: IEC 61131-3 (2025).</p>

  <h4>Kesalahan umum</h4>
  <p>Memulai menulis rung logika tanpa terlebih dulu menetapkan peta tipe data, satuan teknik, dan batas maksimum kapasitas tangki.</p>

  </details>

  <details>
  <summary><h3>B. Blok Scaling Sensor Level/Suhu dan Deteksi Sensor Fault</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan scaling linier (REAL) untuk sensor 4–20 mA level dan suhu sekaligus alarm kabel putus serta debouncing sinyal.</p>

  <h4>Poin bahasan</h4>
  <p>Pengubahan raw count `4.000–20.000` menjadi `0,0–1.000,0 L` untuk level dan `0,0–120,0 °C` untuk suhu; batas fault `< 3.600` (wire break) atau `> 21.000`; penundaan alarm 1 s dengan TON.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Level_L := ((Raw_Level − 4000) / 16000.0) × 1000.0; Suhu_C := ((Raw_Temp − 4000) / 16000.0) × 120.0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah verifikasi: (1) uji sinyal mentah dengan LIM(3600, Raw, 21000), (2) jika gagal selama > 1 s, set bit `Alarm_Word.0` (Level Fault) atau `Alarm_Word.1` (Temp Fault) dan kunci proses pengisian, (3) jepit hasil normal ke rentang fisik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat pengisian mencapai setengah jalan, transmitter level terbaca `Raw = 10.400`. Perhitungan: `((10.400 − 4.000) / 16.000,0) × 1.000,0 = 0,40 × 1.000,0 = 400,0 L`. Latihan: hitung nilai suhu jika `Raw_Temp = 12.000`.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup PID pemanas modulasi penuh (di luar ruang lingkup buku instruksi data).</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 6A–6B, Bab 7E, dan Bab 8A secara nyata. Sumber: Petruzella (2023).</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan tanda titik desimal (`.0`) pada konstanta pembagi sehingga pada sebagian kompiler terhitung sebagai pembagian integer.</p>

  </details>

  <details>
  <summary><h3>C. Logika Batch Sequencer (`Step_No` 0–50) dengan Timer dan Watchdog</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun mesin langkah pencampuran dari pengisian bahan A, bahan B, pemanasan &amp; pengadukan, pengurasan, hingga reset kembali ke idle.</p>

  <h4>Poin bahasan</h4>
  <p>Langkah proses: `0 (Idle/Validasi Resep)` → `10 (Isi A sampai Level ≥ Target_A)` → `20 (Isi B sampai Level ≥ Target_A+B)` → `30 (Aduk &amp; Pemanas hingga TON selesai &amp; Suhu ≥ SP)` → `40 (Kuras sampai Level ≤ 20 L)` → `50 (Totalisasi Batch)` → `0`.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Batas waktu watchdog per langkah: Step 10 = 90 s, Step 20 = 60 s, Step 30 = 180 s, Step 40 = 90 s.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah verifikasi: (1) gunakan konversi `Waktu_Aduk_s × 1000` untuk PT timer Langkah 30, (2) pasang watchdog TON di tiap langkah, (3) gunakan histeresis ΔH = 2 °C pada kontrol pemanas Langkah 30.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk resep `Target_A = 400 L`, `Target_B = 200 L`, `Suhu_SP = 55 °C`, pemanas menyala saat `Suhu ≤ 54 °C` dan mati saat `Suhu ≥ 56 °C` (ΔH = 2 °C). Langkah 20 selesai begitu `GEQ(Level_L, 600.0)` tercapai. Latihan: tentukan kondisi alarm mana yang aktif jika pada Langkah 10 pipa suplai bahan A tersumbat selama 100 detik.</p>

  <h4>Batas Cakupan</h4>
  <p>Menggunakan kontrol pemanas ON/OFF berhisteresis sesuai cakupan pembanding Bab 7D.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan Timer (Bab 2), Pembanding &amp; Histeresis (Bab 7), Konversi TIME (Bab 8E), dan Sequencer (Bab 13C–13D). Sumber: Bolton (2015).</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis syarat selesai Langkah 20 sebagai `EQU(Level_L, 600.0)` yang berisiko terlewat karena sifat floating-point REAL.</p>

  </details>

  <details>
  <summary><h3>D. Pelacakan Botol Cacat (BSL) dan Penghitungan Kardus (CTU + Cascade)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengintegrasikan shift register konveyor untuk menolak botol cacat sekaligus menghitung botol baik per kardus dan total harian DINT.</p>

  <h4>Poin bahasan</h4>
  <p>Kamera inspeksi di posisi 0 mendeteksi tutup miring → `BSL` digeser tiap pulsa konveyor → penolak di posisi 5 menendang botol cacat (`TP 120 ms`) → botol baik menuju `CTU` (PV = 12 botol/kardus) → setiap kardus penuh menambah `Total_Kardus (DINT)` dengan one-shot ADD.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Total_Botol_Baik := (Total_Kardus × 12) + CTU_Botol.CV.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah sinkronisasi: (1) gunakan sensor gerigi konveyor ter-debounce sebagai pulsa BSL tunggal, (2) hitung hanya botol yang lolos melewati stasiun rejector agar botol cacat tidak masuk hitungan kardus.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam satu shift terisi 84 kardus penuh dan masih ada 7 botol baik di kardus ke-85. Maka `Total_Botol_Baik = (84 × 12) + 7 = 1.015` botol. Bila ada 14 botol ditolak di posisi 5, `Total_Reject = 14` → rasio cacat = `14 / (1.015 + 14) × 100% ≈ 1,36%`. Latihan: hitung rasio cacat bila `Total_Kardus = 150`, `CV = 0`, dan `Total_Reject = 30`.</p>

  <h4>Batas Cakupan</h4>
  <p>Frekuensi botol tetap diasumsikan di bawah batas pencacahan software scan (`< 1 / (2·T_scan)`).</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan TP (Bab 2D), CTU (Bab 3A), ADD one-shot (Bab 5A), dan BSL (Bab 12A). Sumber: Petruzella (2023).</p>

  <h4>Kesalahan umum</h4>
  <p>Menempatkan sensor penghitung kardus di hulu sebelum stasiun rejector sehingga botol cacat ikut terhitung sebagai produk baik.</p>

  </details>

  <details>
  <summary><h3>E. Ring Buffer Statistik 10 Batch Terakhir dan Rata-Rata Berjalan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merekam durasi dan volume aktual 10 batch terakhir ke dalam ring buffer array agar efisiensi operator dan konsistensi pengisian mudah dievaluasi.</p>

  <h4>Poin bahasan</h4>
  <p>Penyimpanan otomatis di Langkah 50 (`Step_No = 50` one-shot) ke `Log_Volume[Write_Idx]`; pembaruan `Write_Idx := (Write_Idx + 1) MOD 10`; perhitungan rata-rata menggunakan `DIV` berpenjaga `N >= 1`.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Rata_Volume := Sum_Volume / INT_TO_REAL(Jumlah_Sampel_Valid).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pencatatan: (1) pada reset shift, panggil `FLL(0.0, Log_Volume, 10)` dan nolkan `Write_Idx` serta `Jumlah_Sampel_Valid`, (2) saat batch selesai, tulis nilai, tambah `Jumlah_Sampel_Valid` (dibatasi maks 10), dan putar `Write_Idx`.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Setelah 4 batch pertama menghasilkan volume `[600.2, 599.5, 601.1, 599.2]` L, `Jumlah_Sampel_Valid = 4` (bukan 10!) sehingga rata-rata tepat `2.400,0 / 4 = 600,0 L`. Latihan: hitung rata-rata jika batch ke-5 menghasilkan `602,5 L`.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ekspor database SQL atau pelaporan SCADA jangka panjang.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan FLL (Bab 4C), DIV aman (Bab 5D), Running Sum (Bab 6C), dan Ring Buffer MOD (Bab 11D). Sumber: IEC 61131-3 (2025).</p>

  <h4>Kesalahan umum</h4>
  <p>Membagi jumlah 4 batch awal langsung dengan angka tetap 10 sehingga rata-rata tampil 240 L (salah 60%).</p>

  </details>

  <details>
  <summary><h3>F. Uji Simulasi dan Daftar Periksa Validasi Watch Table Akhir</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun skenario uji kering (dry-run simulation) dan Watch Table lengkap untuk memverifikasi seluruh logika sebelum mesin dihubungkan ke cairan atau aktuator fisik.</p>

  <h4>Poin bahasan</h4>
  <p>Empat skenario uji wajib: (1) siklus normal resep valid, (2) input resep melewati kapasitas tangki (ditolak), (3) simulasi kabel putus sensor 4–20 mA (0 raw → alarm &amp; stop aman), (4) uji timeout watchdog pada Langkah 10.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Matriks uji: Skenario × Input Stimulasi × Nilai Register Diharapkan × Status Lulus/Gagal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah commissioning awal: (1) siapkan Watch Table berisi semua tag utama, (2) pastikan LED Force padam setelah simulasi selesai, (3) verifikasi tiap skenario lulus tanpa fault di diagnostic buffer.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada skenario uji ke-3, teknisi mensimulasikan `Raw_Level = 0`. Output yang wajib muncul dalam 1–2 detik: `Alarm_Word.0 = TRUE`, `Katup_A = FALSE`, `Katup_B = FALSE`, `Step_No` tertahan aman, dan diagnostic buffer bebas error CPU. Latihan: tuliskan satu skenario uji tambahan khusus untuk bagian BSL konveyor.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengujian beban penuh fisik (FAT/SAT mekanis &amp; keselamatan listrik) mengikuti prosedur pabrikan terpisah.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Watch Table &amp; diagnosis Bab 18 ke verifikasi akhir proyek terpadu. Sumber: Bolton (2015).</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menjalankan uji dengan cairan nyata dan tekanan penuh tanpa melewati uji logika batas, sensor fault, dan watchdog terlebih dahulu.</p>

  </details>

</details>

<details>
<summary><h2>Bab 20: Praktik Terbaik Dokumentasi, Anti-Bug Register, dan Batas Cakupan Sistem</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini merangkum disiplin rekayasa perangkat lunak PLC agar seluruh instruksi timer, counter, register, dan aritmatika bebas bug tersembunyi, mudah dirawat oleh tim berbeda, serta jelas batas cakupannya menuju Buku 16 dan Buku 20.</p>

  <details>
  <summary><h3>A. Konvensi Penamaan Tag, Satuan Teknik, dan Komentar Rung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan standar penamaan variabel yang konsisten (menyertakan peran, nomor unit, dan satuan) sehingga program dapat dibaca cepat saat darurat.</p>

  <h4>Poin bahasan</h4>
  <p>Pola nama jelas: `[Area]_[Alat]_[Fungsi]_[Satuan]`, mis. `T1_Mix_Temp_C`, `CV1_Bottle_Count`, `P2_Speed_SP_Hz`; perbedaan komentar 'apa' vs komentar 'mengapa' pada rung logika.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Hindari nama samar seperti `Tag1`, `Temp`, `Data_X`, `Flag_OK` tanpa konteks alat dan satuan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah standardisasi: (1) susun kamus awalan tipe/fungsi di halaman catatan proyek, (2) cantumkan satuan pada semua tag REAL/INT besaran fisika, (3) tulis komentar singkat di atas setiap blok logika kompleks.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Melihat tag `T2_Level_SP_L` langsung menjelaskan: Tangki 2, Setpoint Level, satuan Liter — jauh lebih aman daripada `SP_2` yang tidak jelas apakah satuannya persen, cm, atau liter! Latihan: ubah nama variabel samar `M_1`, `X_Val`, dan `Tm_3` menjadi nama tag yang informatif.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup standar konvensi penamaan database SCADA korporasi skala pabrik.</p>

  <h4>Keterkaitan</h4>
  <p>Meningkatkan keterbacaan semua bab teknis sebelumnya (Bab 1–19). Sumber: IEC 61131-3 (2025).</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan puluhan tag tanpa deskripsi dan tanpa satuan sehingga teknisi pengganti salah mengira input tekanan dalam psi sebagai bar.</p>

  </details>

  <details>
  <summary><h3>B. Daftar Periksa Anti-Bug Register: Overflow, Div/0, dan Indeks</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjalankan audit statis cepat terhadap empat sumber bug numerik tersering pada program PLC sebelum di-download ke mesin produksi.</p>

  <h4>Poin bahasan</h4>
  <p>Checklist 4 titik kritis: (1) setiap `DIV/MOD` punya penjaga pembagi ≠ 0, (2) setiap `MUL/ADD` diperiksa potensi overflow `INT` (naikkan ke `DINT`/`REAL` bila perlu), (3) setiap akses array berindeks punya bounds check `LIM`, (4) tidak ada `EQU` eksak pada `REAL`.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Skor audit kode sederhana: Jumlah Titik Berisiko yang Sudah Dilindungi / Total Titik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah audit pra-download: gunakan fitur Find/Search untuk mencari seluruh instruksi `DIV`, `MOD`, `MUL`, `EQU`, dan tanda kurung siku `[` pada proyek lalu periksa satu per satu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat mengaudit program pengisian, pencarian kata `DIV` menemukan 3 lokasi: 2 sudah dilindungi `NEQ(Aliran, 0)` dan 1 belum dilindungi. Menutup celah 1 titik ini saja menghilangkan potensi crash CPU di tengah produksi malam. Latihan: tambahkan 2 item audit lain dari bab TIMER/COUNTER ke daftar periksa tersebut.</p>

  <h4>Batas Cakupan</h4>
  <p>Bukan menggantikan pengujian fungsional dinamis (FAT/SAT).</p>

  <h4>Keterkaitan</h4>
  <p>Merangkum seluruh pengaman teknis Bab 5D, Bab 6D, Bab 7A, dan Bab 11C. Sumber: Petruzella (2023).</p>

  <h4>Kesalahan umum</h4>
  <p>Melewatkan pencarian instruksi tersembunyi di dalam blok CPT/CALCULATE saat melakukan audit pembagi nol.</p>

  </details>

  <details>
  <summary><h3>C. Mengelola Perubahan Program, Versi, dan Backup Snapshot Nilai Aktual</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan disiplin dasar pengendalian versi berkas proyek PLC serta pencadangan berkala nilai aktual resep dan parameter retentif.</p>

  <h4>Poin bahasan</h4>
  <p>Mengapa menyimpan hanya satu berkas bernama `Final_PLC.proj` tanpa tanggal/versi sangat berisiko; skema nama `Mesin_v1.2_20261223_PerbaikanScaling`; pentingnya menyimpan snapshot nilai aktual HMI/resep (bukan hanya logika kode).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Format arsip: [NamaMesin]_[vMajor.Minor]_[YYYYMMDD]_[RingkasanPerubahan].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah setiap selesai revisi: (1) catat apa yang diubah, siapa pengubah, dan tanggal pada komentar log revisi proyek, (2) ekspor snapshot tabel parameter retentif, (3) simpan arsip di minimal dua lokasi aman.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ketika kartu memori PLC rusak dan diganti baru, tim perawatan dapat segera memulihkan program `Pengisian_v2.3_20261223` beserta snapshot resep terakhir dalam 15 menit alih-alih menebak kembali seluruh setpoint suhu dan waktu aduk dari nol. Latihan: sebutkan perbedaan antara mencadangkan logika program saja vs mencadangkan logika + nilai aktual.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup sistem Git/CI-CD perusahaan tingkat lanjut untuk otomasi industri.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi praktik pengamanan edit UDT dari Subbab 17E. Sumber: Bolton (2015).</p>

  <h4>Kesalahan umum</h4>
  <p>Menimpa berkas proyek lama yang terbukti berjalan stabil sebelum perubahan baru selesai diuji penuh di lapangan.</p>

  </details>

  <details>
  <summary><h3>D. Menjaga Determinisme Scan dan Menghindari Destructive Double-Write</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencegah bug samar akibat satu tag output atau register dikendalikan oleh dua rung berbeda, serta mengontrol urutan pemanggilan subrutin yang logis.</p>

  <h4>Poin bahasan</h4>
  <p>Checklist urutan: (1) Baca &amp; Scaling Input → (2) Logika Mode/Validasi → (3) Sequencer/Logika Proses → (4) Penulis Tunggal Output → (5) Alarm &amp; Diagnostik; verifikasi tidak ada penulisan ganda lewat Cross-Reference.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pola IPO klasik: Input → Process → Output (satu arah per scan).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pemeriksaan: gunakan Cross-Reference pada seluruh tag output fisik dan variabel perintah utama; pastikan masing-masing hanya memiliki satu penulis utama di tahap Output.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bila tahap Alarm berada di akhir scan setelah tahap Output, alarm baru yang muncul di akhir scan tidak sempat mematikan katup sampai scan berikutnya (+T_scan). Memindahkan evaluasi interlock kritis sebelum penulisan Output membuat perlindungan berlaku seketika di scan yang sama. Latihan: urutkan kembali 4 subrutin berikut agar sesuai pola IPO: Outputs, Scaling, Interlock, Mode_Logic.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada arsitektur task siklik tunggal standar.</p>

  <h4>Keterkaitan</h4>
  <p>Menyempurnakan disiplin siklus scan (Bab 1E), double coil (Bab 16D), dan Cross-Reference (Bab 18C). Sumber: IEC 61131-3 (2025).</p>

  <h4>Kesalahan umum</h4>
  <p>Menaruh instruksi RESET atau MOVE inisialisasi secara acak di bagian akhir program sehingga menimpa hasil perhitungan proses sebelumnya.</p>

  </details>

  <details>
  <summary><h3>E. Peta Batas Cakupan: Keterkaitan Buku 17 dengan Buku 16 dan Buku 20</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menegaskan batas tegas ruang lingkup Buku 17 agar pembaca tahu kapan harus beralih ke buku tetangga dalam rumpun PLC, SCADA, dan Otomasi Pabrik.</p>

  <h4>Poin bahasan</h4>
  <p>Buku 17 (fokus saat ini): timer, counter, register, tipe data, move/aritmatika/compare/konversi, bitwise/shift/rotate, array, BSL/BSR, sequencer, JMP/SBR/MCR, UDT pengantar, dan diagnosis register lokal. Buku 16: pemrograman bahasa FBD dan Structured Text (ST) secara penuh. Buku 20: komunikasi data antar-PLC dan jaringan fieldbus/industri. Rumpun Sensor &amp; Aktuator / Teori Sistem Kendali: pemrosesan sinyal digital mendalam dan teori kendali kontinu.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Peta navigasi lintas buku rumpun PLC, SCADA, dan Otomasi Pabrik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pengembangan kompetensi: kuasai penguasaan register dan instruksi Ladder di Buku 17, lanjutkan efisiensi algoritma teks dan blok fungsi di Buku 16, lalu perluas ke integrasi jaringan multi-PLC di Buku 20.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika Anda perlu menulis rumus rata-rata statistik atau matriks kalibrasi dengan perulangan kompleks yang jauh lebih ringkas dalam teks terstruktur, rujuklah Buku 16 (ST/FBD). Jika Anda perlu mengirim nilai `Resep_Aktif` dan `Alarm_Word` dari PLC Stasiun 1 ke PLC Stasiun 2 melalui Ethernet/IP atau Modbus TCP, rujuklah Buku 20. Latihan: tentukan buku rujukan mana yang paling tepat untuk mempelajari pengkabelan RS-485 Modbus RTU.</p>

  <h4>Batas Cakupan</h4>
  <p>Menjaga kejelasan fokus buku agar tidak terjadi tumpang tindih dengan buku tetangga.</p>

  <h4>Keterkaitan</h4>
  <p>Selaras penuh dengan Batas Cakupan resmi di bagian awal berkas. Sumber: IEC 61131-3 (2025).</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba mengimplementasikan protokol jaringan komunikasi mentah bit-demi-bit di Ladder biasa padahal seharusnya memakai driver standar di Buku 20.</p>

  </details>

  <details>
  <summary><h3>F. Rangkuman Akhir: Kerangka Pikir Instruksi Data PLC</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyintesiskan seluruh alur penguasaan Buku 17 menjadi satu pola kerja praktis dari data mentah hingga pengendalian mesin yang aman dan terdiagnosis.</p>

  <h4>Poin bahasan</h4>
  <p>Empat pilar terpadu: (1) pahami ukuran bit, tipe data, dan waktu scan (Bab 1–3), (2) olah angka secara akurat tanpa overflow/div-zero/galat REAL (Bab 4–8), (3) kelola status, urutan, dan struktur mesin dengan bersih (Bab 9–17), (4) verifikasi dan dokumentasikan dengan disiplin online debugging (Bab 18–20).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Siklus kerja: Desain Tipe Data/UDT → Implementasi Aman (Anti-Bug) → Simulasi Watch Table → Dokumentasi &amp; Arsip.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan empat pilar ini sebagai panduan penutup setiap kali merancang modul pengolahan data baru pada proyek PLC industri.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah tim teknik yang menerapkan alur lengkap Buku 17 mampu merancang stasiun batch yang akurat (scaling REAL + histeresis + watchdog), terstruktur (UDT + array + subrutin IPO), dan mudah dipelihara (nama tag bersatuan + Watch Table + Cross-Reference bersih). Latihan: evaluasi satu proyek atau latihan PLC lama Anda dan pilih dua perbaikan prioritas berdasarkan daftar periksa Bab 20.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengembangan lebih jauh mencakup bahasa pemrograman lanjutan (Buku 16) dan komunikasi industri (Buku 20).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup keseluruhan struktur 20 bab / 104 subbab Blueprint Buku 17 secara utuh dan konsisten. Sumber: Petruzella (2023).</p>

  <h4>Kesalahan umum</h4>
  <p>Berfokus hanya pada membuat program 'bisa jalan sekali di meja uji' tanpa merancang pengaman data, struktur UDT, dan kemudahan diagnosis bagi teknisi lapangan.</p>

  </details>

</details>
