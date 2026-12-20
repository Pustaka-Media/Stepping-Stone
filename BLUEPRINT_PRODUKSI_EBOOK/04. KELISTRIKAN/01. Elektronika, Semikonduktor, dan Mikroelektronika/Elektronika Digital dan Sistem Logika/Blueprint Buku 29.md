<h1>Counter dan Shift Register: Ripple hingga Sinkron</h1>

<h2>Daftar Bab Buku 29</h2>

<p><strong>Batas Cakupan:</strong> Ripple counter (asynchronous); synchronous counter; up/down counter; BCD counter; shift register (SISO, SIPO, PISO, PIPO). TIDAK membahas counter modulus-N custom (belum dialokasikan — kandidat buku baru).</p>

<p><strong>Sumber Rujukan Primer Buku:</strong></p>
<ul>
  <li>Mano, M. Morris &amp; Ciletti, Michael D. (2018). <em>Digital Design: With an Introduction to the Verilog HDL, VHDL, and SystemVerilog</em> (6th ed.). Pearson Education. ISBN 978-0-13-454989-7.</li>
  <li>Harris, David Money &amp; Harris, Sarah L. (2007). <em>Digital Design and Computer Architecture</em>. Morgan Kaufmann / Elsevier (bab Sequential Logic Design).</li>
  <li>Texas Instruments (2003). <em>SN54HC161, SN74HC161 4-Bit Synchronous Binary Counters</em>, Rev. D (SCLS297D, September 2003).</li>
  <li>Texas Instruments (2021). <em>SNx4HC595 8-Bit Shift Registers With 3-State Output Registers</em>, Rev. J (SCLS041J, October 2021).</li>
  <li>Texas Instruments (2015). <em>SN54HC165, SN74HC165 8-Bit Parallel-Load Shift Registers</em>, Rev. H (SCLS116H, December 2015).</li>
  <li>Texas Instruments (1988). <em>SN54/7490A, SN54/7492A, SN54/7493A, SN54/74LS90, SN54/74LS92, SN54/74LS93 Decade, Divide-by-Twelve and Binary Counters</em> (SDLS072, Rev. A).</li>
  <li>IEEE Std 91/91a-1984 (dan IEC 60617). <em>Graphic Symbols for Logic Functions</em>.</li>
  <li>Texas Instruments (2003). <em>SN54HC191, SN74HC191 4-Bit Synchronous Up/Down Binary Counters</em>, Rev. D (SCLS121D, October 2003).</li>
  <li>Texas Instruments (2022). <em>SN54HC574, SN74HC574 Octal Edge-Triggered D-Type Flip-Flops With 3-State Outputs</em>, Rev. H (SCLS148H, May 2022).</li>
  <li>Texas Instruments (1989). <em>SN54HC194, SN74HC194 4-Bit Bidirectional Universal Shift Registers</em> (D2684, December 1982 – Revised June 1989).</li>
  <li>Texas Instruments (2025). <em>SN54HC14, SN74HC14 Hex Inverters with Schmitt-Trigger Inputs</em>, Rev. L (SCLS085L, December 1982 – Revised February 2025).</li>
</ul>

<details>
<summary><h2>Bab 1: Peta Arsitektur Counter dan Shift Register dalam Sistem Sekuensial</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka yang memetakan klasifikasi pencacah asinkron hingga sinkron serta empat topologi register geser dalam sistem digital modern.</p>
  <details>
  <summary><h3>A. Kedudukan Counter dan Shift Register di Atas Flip-Flop</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan fungsi counter dan shift register sebagai larik n flip-flop serta mengklasifikasikan minimal empat kebutuhan sistem digital ke salah satu blok MSI tersebut.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan register dan counter dengan elemen penyimpan satu bit</li>
    <li>Pembedaan fungsi pencacahan versus pergeseran data</li>
    <li>Posisi modul pada hierarki MSI</li>
    <li>Peta alur data serial dan paralel</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Register n-bit adalah larik n flip-flop dengan satu clock bersama yang mampu menyimpan 2^n kombinasi keadaan. Counter mengubah keadaan menurut urutan numerik biner, sedangkan shift register memindahkan bit antar-tahap secara berurutan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Satu flip-flop menyimpan 1 bit keadaan Q(t). Rangkaian n flip-flop yang berbagi jalur clock membentuk register n-bit dengan 2^n kemungkinan keadaan. Jika transisi antar-keadaan mengikuti urutan numerik biner, rangkaian berfungsi sebagai counter; jika data berpindah antar-tahap berurutan pada setiap tepi clock, rangkaian berfungsi sebagai shift register. Rujukan: (Mano &amp; Ciletti, 2018; IEEE Std 91/91a-1984).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah sistem pewaktuan membutuhkan pencacah 0–255; karena setiap flip-flop D menyimpan 1 bit, jumlah tahap minimum adalah n = 8 (2^8 = 256 keadaan) dengan total 8 flip-flop D. Latihan: Klasifikasikan empat kebutuhan sistem nyata (pembagi frekuensi jam tangan, buffer UART, penghitung pulsa sensor, penggerak LED 8-bit dengan 3 pin mikrokontroler) menjadi counter atau shift register serta jelaskan alasan jumlah jalur data.</p>
  <h4>Batas Cakupan</h4>
  <p>Membatasi pembahasan pada klasifikasi fungsional tingkat blok dan tidak membahas perancangan internal latch atau flip-flop SR/JK/D.</p>
  <h4>Keterkaitan</h4>
  <p>Berpijak pada buku Flip-Flop: SR, JK, dan D serta menjadi fondasi Bab 2 hingga Bab 20 buku ini.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan register penyimpan statis dengan shift register atau mengira setiap pencacah otomatis memiliki jalur geser data.</p>
  </details>
  <details>
  <summary><h3>B. Taksonomi Counter: Ripple (Asinkron) versus Sinkron</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan dan memetakan distribusi sinyal clock pada pencacah asinkron dan sinkron, serta akumulasi tunda propagasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Distribusi sinyal clock pada pencacah asinkron dan sinkron</li>
    <li>Akumulasi tunda propagasi</li>
    <li>Konsumsi daya dan kesederhanaan pengawatan</li>
    <li>Kriteria pemilihan arsitektur</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ripple counter (asinkron) memicu clock tahap berikutnya dari keluaran Q tahap sebelumnya sehingga tunda kumulatif sebesar n × t_pd,ff (ns). Synchronous counter menyuplai satu clock bersama ke semua flip-flop secara paralel.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada ripple counter n-bit, keluaran Q tahap sebelumnya menggerakkan clock tahap berikutnya sehingga tunda kumulatif mencapai n × tpd,ff. Pada synchronous counter, seluruh flip-flop menerima clock bersama secara serentak sehingga perubahan keluaran seragam dengan satu kali tpd,ff ditambah tunda gerbang logika kombinasi pencacah. Rujukan: (Mano &amp; Ciletti, 2018; IEEE Std 91/91a-1984).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika 4 flip-flop masing-masing memiliki t_pd = 15 ns, tunda keluaran bit MSB pada ripple counter adalah 4 × 15 ns = 60 ns (f_max ≈ 16,7 MHz), sedangkan pada synchronous counter ideal hanya 15 ns (f_max ≈ 66,7 MHz, atau 4× lebih cepat). Latihan: Hitung perbedaan tunda keluaran bit paling signifikan (MSB) untuk pencacah biner 4-bit ketika tpd,ff = 15 ns pada arsitektur ripple (60 ns) dibandingkan arsitektur sinkron (15 ns plus satu gerbang AND).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup analisis timing metastability pada sinyal asinkron lintas domain clock.</p>
  <h4>Keterkaitan</h4>
  <p>Mendahului analisis mendalam ripple counter (Bab 3–4) dan synchronous counter (Bab 5–7).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap kedua arsitektur memberikan frekuensi kerja maksimum yang sama karena sama-sama memakai flip-flop sejenis.</p>
  </details>
  <details>
  <summary><h3>C. Taksonomi Empat Topologi Shift Register</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan arsitektur, kebutuhan pin I/O, dan jumlah siklus clock keempat topologi shift register (SISO, SIPO, PISO, dan PIPO).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arsitektur SISO (Serial-In Serial-Out)</li>
    <li>SIPO (Serial-In Parallel-Out)</li>
    <li>PISO (Parallel-In Serial-Out)</li>
    <li>PIPO (Parallel-In Parallel-Out)</li>
    <li>Arah geser kiri, kanan, dan dua arah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>SISO (Serial-In Serial-Out) menggeser bit masuk dan keluar secara seri. SIPO mengubah seri ke paralel n-bit, PISO mengubah paralel n-bit ke seri, dan PIPO memuat serta membaca n-bit serentak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Keempat topologi dibedakan oleh cara masukan dimuat dan keluaran dibaca: SISO menerima dan mengeluarkan 1 bit per tepi clock (tunda n siklus); SIPO mengubah data serial menjadi n-bit paralel; PISO memuat n-bit serentak lalu menggesernya keluar satu per satu; PIPO memuat dan membaca n-bit serentak dalam satu siklus clock. Rujukan: (Mano &amp; Ciletti, 2018; IEEE Std 91/91a-1984).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk memindahkan 8 bit data, SISO memerlukan 8 siklus muat + 7 siklus geser keluar (1 pin masuk, 1 pin keluar); SIPO memerlukan 8 siklus muat (1 pin masuk, 8 pin keluar); PISO memerlukan 1 siklus muat + 7 siklus geser (8 pin masuk, 1 pin keluar); PIPO memerlukan 1 siklus muat/baca (8 pin masuk, 8 pin keluar). Latihan: Susun tabel perbandingan jumlah pin data masukan, pin data keluaran, dan jumlah siklus clock minimum yang dibutuhkan untuk memindahkan 8 bit data pada masing-masing topologi SISO, SIPO, PISO, dan PIPO.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan terbatas pada definisi arsitektur dan perbandingan pin I/O, belum masuk ke IC komersial.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan dasar teori bagi Bab 11–16 yang mengulas setiap topologi secara rinci beserta contoh IC seperti SN74HC595 dan SN74HC165.</p>
  <h4>Kesalahan umum</h4>
  <p>Tertukar antara SIPO dan PISO saat menentukan kebutuhan pin penggerak keluaran LED versus pembacaan sakelar paralel.</p>
  </details>
  <details>
  <summary><h3>D. Standar Simbol Grafis dan Notasi IC Logika</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan secara teknis dan menerapkan notasi IEEE Std 91/91a dan IEC 60617, serta penanda aktif-rendah (garis atas atau prefiks garis miring).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Notasi IEEE Std 91/91a dan IEC 60617</li>
    <li>Penanda aktif-rendah (garis atas atau prefiks garis miring)</li>
    <li>Penanda tepi clock (segitiga dinamis)</li>
    <li>Konvensi nama pin datasheet</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Standar IEEE Std 91/91a dan IEC 60617 menandai pemicu tepi dinamis dengan segitiga pada pin CLK dan polaritas aktif-rendah dengan lingkaran gelembung atau prefiks garis miring (/CLR, /LOAD, /OE).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada simbol blok standar IEEE Std 91/91a, simbol segitiga pada pin CLK menandakan pemicu tepi positif, sedangkan lingkaran gelembung bersama segitiga menandakan pemicu tepi negatif. Pin kendali aktif-rendah seperti CLR, LOAD, dan OE ditulis dengan garis atas (atau notasi garis miring /CLR) dan hanya aktif pada level logika LOW (0). Rujukan: (Mano &amp; Ciletti, 2018; IEEE Std 91/91a-1984).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada blok IEEE Std 91/91a, simbol SRG8 dengan notasi C1/→ dan 1D menandakan register geser 8-bit: clock C1 memicu pergeseran ke kanan (→) dan masukan data bergantung pada kontrol 1. Latihan: Terjemahkan label pin datasheet SN74HC161 (CLK, /CLR, /LOAD, ENP, ENT, RCO) dan SN74HC595 (SER, SRCLK, RCLK, /SRCLR, /OE) menjadi fungsi aktif-tinggi atau aktif-rendah.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas tata letak fisik jejak PCB atau simbol skematik daya catu terpisah.</p>
  <h4>Keterkaitan</h4>
  <p>Menjamin keseragaman pembacaan diagram blok dan tabel kebenaran di seluruh bab berikutnya.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan lingkaran inversi pada pin aktif-rendah sehingga /CLR dibiarkan mengambang atau diberi logika LOW saat operasi normal.</p>
  </details>
  <details>
  <summary><h3>E. Peta Sumber Primer, Datasheet, dan Batas Cakupan Buku</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi dan merujuk secara tepat posisi buku teks Mano &amp; Ciletti (2018) dan Harris &amp; Harris (2007), serta datasheet TI seri 74HC dan 74LS.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Posisi buku teks Mano &amp; Ciletti (2018) dan Harris &amp; Harris (2007)</li>
    <li>Datasheet TI seri 74HC dan 74LS</li>
    <li>Batas cakupan tanpa counter modulus-N custom</li>
    <li>Prasyarat pembaca</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Spesifikasi uji datasheet mengacu pada tegangan catu nominal VCC (V), suhu sekitar TA (°C), dan batas waktu propagasi t_pd (ns). Perancangan counter modulus-N custom secara eksplisit di luar cakupan buku ini.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap spesifikasi arus, tegangan, dan tunda propagasi mengacu pada datasheet resmi pabrikan pada kondisi uji terukur (biasanya VCC = 4,5 V atau 5,0 V, TA = 25 °C). Perancangan counter modulus-N custom (misalnya pencacah sekuens tak beraturan di luar biner dan BCD) secara eksplisit berada di luar cakupan buku ini. Rujukan: (Mano &amp; Ciletti, 2018; IEEE Std 91/91a-1984).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk spesifikasi VCC = 3,3 V dan batas arus diam SN74HC161, rujukan yang tepat adalah tabel Recommended Operating Conditions dan DC Electrical Characteristics pada datasheet TI SCLS297D (2003), bukan aturan umum TTL 5 V. Latihan: Periksa daftar kebutuhan desain sebuah papan kontrol dan pisahkan fitur yang masuk dalam cakupan buku (biner 4-bit, BCD, shift register 8-bit) dari fitur yang memerlukan referensi counter modulus-N custom.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak merancang mesin keadaan berhingga (FSM) umum atau pencacah modulus-N bebas.</p>
  <h4>Keterkaitan</h4>
  <p>Menetapkan kontrak cakupan agar pembaca tidak keliru mencari algoritma eksitasi pencacah urutan sembarang.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur nilai tipikal (typ) dengan nilai maksimum (max) pada datasheet saat menetapkan batas frekuensi kerja.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Pembagi Frekuensi dan Mekanisme Toggle pada Pencacah</h2></summary>
<p><strong>Catatan:</strong> Menguraikan bagaimana flip-flop D dan JK dirangkai menjadi pembagi frekuensi dua, penyambungan berjenjang, dan diagram pewaktuan.</p>
  <details>
  <summary><h3>A. Flip-Flop D sebagai Pembagi Frekuensi Dua</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan secara teknis dan menerapkan umpan balik keluaran komplemen Q' ke masukan D, serta persamaan keadaan Q(t+1) = Q'(t).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Umpan balik keluaran komplemen Q' ke masukan D</li>
    <li>Persamaan keadaan Q(t+1) = Q'(t)</li>
    <li>Pembagian frekuensi f_out = f_clk / 2</li>
    <li>Siklus kerja (duty cycle) 50%</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pembagi frekuensi dua menggunakan flip-flop D dengan umpan balik Q' ke D sehingga Q(t+1) = Q'(t). Frekuensi keluaran menjadi f_out = f_clk / 2 (Hz) dengan siklus kerja (duty cycle) mendekati 50%.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dengan menghubungkan Q' kembali ke masukan D pada flip-flop D berpemicu tepi, setiap tepi aktif clock membalik keadaan keluaran. Jika clock masukan memiliki frekuensi f_clk, maka frekuensi keluaran menjadi f_out = f_clk / 2 dengan siklus kerja mendekati 50% tanpa bergantung pada siklus kerja sinyal clock masukan. Rujukan: (Mano &amp; Ciletti, 2018; Harris &amp; Harris, 2007).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sinyal clock 1 MHz masuk ke flip-flop D dengan Q' terhubung ke D; pada keluaran Q dihasilkan gelombang persegi berfrekuensi f_out = 1.000.000 / 2 = 500 kHz dengan siklus kerja tepat 50%. Latihan: Gambar diagram pewaktuan untuk 6 siklus clock masukan bersiklus kerja 30% dan tunjukkan bahwa keluaran Q tetap memiliki siklus kerja 50% dengan periode tepat dua kali periode clock.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada operasi pembagian frekuensi tunggal; penyambungan banyak tahap dibahas pada subbab berikutnya.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi blok bangunan utama seluruh ripple counter pada Bab 3 dan Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira siklus kerja sinyal clock masukan yang timpang (misalnya 20%) otomatis menghasilkan siklus kerja 20% pada keluaran pembagi dua.</p>
  </details>
  <details>
  <summary><h3>B. Flip-Flop JK dan T dalam Mode Toggle</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan secara teknis dan menerapkan kondisi J = K = 1 pada flip-flop JK, serta ekuivalensi dengan T = 1 pada flip-flop T.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kondisi J = K = 1 pada flip-flop JK</li>
    <li>Ekuivalensi dengan T = 1 pada flip-flop T</li>
    <li>Pengaruh tunda propagasi terhadap lebar pulsa</li>
    <li>Stabilitas saat transisi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Mode toggle flip-flop JK tercapai saat J = K = 1, ekuivalen dengan flip-flop T pada T = 1. Persamaan karakteristik Q(t+1) = JQ' + K'Q tereduksi menjadi Q'(t) pada setiap tepi aktif clock.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Saat kedua masukan J dan K dipertahankan pada logika 1 (HIGH), persamaan karakteristik Q(t+1) = JQ' + K'Q tereduksi menjadi Q(t+1) = Q'(t). Operasi toggle ini identik dengan flip-flop T dengan T = 1 dan bebas dari keadaan terlarang, sehingga banyak digunakan pada IC pencacah klasik seri 74LS93. Rujukan: (Mano &amp; Ciletti, 2018; Harris &amp; Harris, 2007).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada flip-flop JK dengan J = K = 1 dan keadaan awal Q = 0, setelah 3 tepi aktif clock berturut-turut keluaran berubah 0 → 1 → 0 → 1 sehingga nilai akhir Q = 1. Latihan: Bandingkan jumlah pengawatan antara flip-flop D (membutuhkan jalur umpan balik Q' → D) dan flip-flop JK (J dan K ditarik ke VCC) untuk membangun tahap pembagi frekuensi dua.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas race-around condition pada latch JK berpemicu level karena buku ini memakai flip-flop berpemicu tepi.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori flip-flop sebelumnya dengan struktur internal IC pencacah asinkron seperti SN74LS93A.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan masukan J atau K mengambang pada rangkaian CMOS dengan asumsi otomatis bernilai HIGH.</p>
  </details>
  <details>
  <summary><h3>C. Kaskade Pembagi Frekuensi dan Hubungan f_out = f_clk / 2^n</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung jumlah tahap flip-flop n dan frekuensi keluaran tiap tahap f_k pada kaskade pembagi frekuensi biner 2^n untuk menurunkan sinyal clock sistem.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyambungan berjenjang n tahap toggle</li>
    <li>Rumus frekuensi tahap ke-n</li>
    <li>Hubungan periode T_n = 2^n × T_clk</li>
    <li>Penamaan bit LSB ke MSB</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada kaskade pembagi frekuensi berjumlah total n tahap (flip-flop), indeks tahap dinyatakan oleh k dalam {0, 1, ..., n-1} dengan keluaran tahap ke-k memenuhi f_k = f_clk / 2^(k+1) (Hz) dan periode total T_n = 2^n · T_clk (s).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada rantai n flip-flop berturut-turut, keluaran akhir tahap ke-n memenuhi f_out = f_clk / 2^n, sedangkan keluaran tahap berindeks k (mulai 0 hingga n-1) memenuhi f_k = f_clk / 2^(k+1) sehingga frekuensi terbagi dua pada tiap tahap. (Rujukan: Mano &amp; Ciletti, 2018; Harris &amp; Harris, 2007).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Untuk menurunkan osilator kristal f_clk = 32.768 Hz menjadi 1 Hz, diperlukan n = log2(32.768) = 15 tahap karena 2^15 = 32.768. Pada tahap indeks k = 7 (keluaran ke-8 jika dihitung dari 1), frekuensinya f_7 = 32.768 / 2^8 = 128 Hz (sedangkan indeks k = 8 menghasilkan 64 Hz). Latihan: hitung jumlah tahap n dan frekuensi tahap terakhir bila f_clk = 1 MHz diturunkan hingga di bawah 1 kHz.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas pembagian pangkat dua (2^n); pembagian dekade (10) dibahas pada Bab 9–10.</p>
  <h4>Keterkaitan</h4>
  <p>Mendasari konsep modulo 2^n pada pencacah biner di Bab 3 hingga Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah mengindeks tahap pertama sebagai pembagi 2^0 sehingga jumlah tahap yang dipasang kurang satu.</p>
  </details>
  <details>
  <summary><h3>D. Polaritas Tepi Clock dan Arah Cacahan Biner</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan secara teknis dan menerapkan kaitan tepi aktif (negatif vs positif) terhadap urutan naik/turun, serta efek menggerakkan clock tahap berikutnya dari Q versus Q'.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kaitan tepi aktif (negatif vs positif) terhadap urutan naik/turun</li>
    <li>Efek menggerakkan clock tahap berikutnya dari Q versus Q'</li>
    <li>Pembuktian dengan diagram pewaktuan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Polaritas tepi aktif (negatif 1→0 atau positif 0→1) bersama pemilihan sumber clock (Q atau Q') menentukan arah cacahan biner naik (increment) atau turun (decrement) pada pencacah asinkron.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada flip-flop berpemicu tepi negatif, menghubungkan keluaran Q ke clock tahap berikutnya menghasilkan pencacah naik (up counter) karena tahap berikutnya hanya berubah saat Q turun dari 1 ke 0. Sebaliknya, menghubungkan Q' ke clock tahap berikutnya—atau memakai flip-flop tepi positif dengan umpan dari Q—menghasilkan pencacah turun (down counter). Rujukan: (Mano &amp; Ciletti, 2018; Harris &amp; Harris, 2007).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Rangkaian 2-bit dengan flip-flop tepi negatif (Q0 → CLK1) mencacah naik 00 → 01 → 10 → 11 → 00; bila sambungan diubah ke Q0' → CLK1, urutannya berubah menjadi pencacah turun 11 → 10 → 01 → 00 → 11. Latihan: Buktikan lewat tabel transisi 4 langkah bahwa 3 flip-flop berpemicu tepi negatif yang diumpan dari Q menghasilkan urutan 000 → 001 → 010 → 011 → 100.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup rangkaian pemilih arah up/down dinamis (dibahas di Bab 7 dan Bab 8).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi kunci pemahaman saat merancang pencacah naik atau turun asinkron di Bab 3 dan Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan flip-flop tepi positif dengan umpan langsung dari Q lalu heran ketika rangkaian mencacah mundur (7 → 6 → 5).</p>
  </details>
  <details>
  <summary><h3>E. Diagram Pewaktuan dan Verifikasi Keadaan Transisi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan secara teknis dan menerapkan urutan pembacaan gelombang clock dan keluaran Q0, Q1, Q2, Q3, serta identifikasi nilai desimal di setiap slot waktu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Urutan pembacaan gelombang clock dan keluaran Q0, Q1, Q2, Q3</li>
    <li>Identifikasi nilai desimal di setiap slot waktu</li>
    <li>Konvensi penandaan tepi transisi vertikal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Diagram pewaktuan memplot tegangan logika terhadap waktu t (ns) dari CLK di baris teratas hingga MSB di terbawah. Nilai desimal atau heksadesimal dibaca vertikal pada kondisi mantap pasca-tunda t_pd.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Diagram pewaktuan yang akurat harus menandai tepi pemicu clock dengan panah vertikal dan menyusun sinyal Q0 (LSB) di bawah clock diikuti Q1 hingga MSB. Setiap perubahan bit biner dibaca secara vertikal pada kondisi mantap setelah tunda propagasi selesai. Rujukan: (Mano &amp; Ciletti, 2018; Harris &amp; Harris, 2007).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada pencacah naik 3-bit berawal 000, setelah tepi aktif clock ke-5 isi register adalah biner 101 (desimal 5), dengan Q2 = 1, Q1 = 0, dan Q0 = 1. Latihan: Susun diagram pewaktuan 16 pulsa clock untuk pencacah biner 4-bit lengkap dengan baris nilai heksadesimal (0 hingga F) di bawah gelombang Q3.</p>
  <h4>Batas Cakupan</h4>
  <p>Belum menyertakan glitch decoding yang dibahas mendalam pada Bab 4.</p>
  <h4>Keterkaitan</h4>
  <p>Melatih keterampilan verifikasi yang akan dipakai kembali pada Bab 5, 7, 10, dan 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Membaca kombinasi bit biner tepat di garis vertikal tepi clock sebelum tunda propagasi Q selesai sehingga tampak seperti keadaan salah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Ripple Counter (Asinkron) Biner 2-Bit hingga 4-Bit</h2></summary>
<p><strong>Catatan:</strong> Membahas konstruksi, urutan keadaan, serta pembagian frekuensi pada pencacah asinkron biner dari 2-bit sampai 4-bit beserta contoh SN74LS93A.</p>
  <details>
  <summary><h3>A. Konstruksi Ripple Counter Naik 2-Bit dan 3-Bit</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang dan menguji skematik 2-bit dan 3-bit dengan flip-flop JK atau D, serta tabel urutan keadaan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Skematik 2-bit dan 3-bit dengan flip-flop JK atau D</li>
    <li>Tabel urutan keadaan</li>
    <li>Jumlah keadaan unik 2^n</li>
    <li>Efek pengguliran (rollover)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ripple counter biner 2-bit memiliki 4 keadaan (00–11, modulus 4) dan 3-bit memiliki 8 keadaan (000–111, modulus 8). Rollover adalah kembalinya cacahan dari nilai maksimum ke 000.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ripple counter naik 2-bit memiliki 4 keadaan (00, 01, 10, 11) dan kembali ke 00 pada pulsa ke-4 (rollover). Versi 3-bit memiliki 8 keadaan (000 hingga 111) dengan satu jalur umpan Q1 → CLK2 tambahan; hanya flip-flop Q0 yang menerima clock eksternal secara langsung. Rujukan: (Texas Instruments, 1988; Mano &amp; Ciletti, 2018).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tuliskan tabel transisi lengkap 8 baris untuk ripple counter 3-bit yang diawali dari 000 dan tentukan pada pulsa clock keberapa terjadi transisi semua bit sekaligus (111 → 000).</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada arsitektur biner naik tanpa kontrol reset eksternal.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan langsung ke analisis ripple counter 4-bit pada subbab B dan reset asinkron pada subbab D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghubungkan jalur clock eksternal ke ketiga flip-flop sekaligus sambil berharap perilaku ripple.</p>
  </details>
  <details>
  <summary><h3>B. Ripple Counter Naik 4-Bit dan Representasi Heksadesimal</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan secara teknis dan menerapkan rentang cacahan 0000 sampai 1111 (0–15), serta frekuensi pada Q0, Q1, Q2, Q3.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rentang cacahan 0000 sampai 1111 (0–15)</li>
    <li>Frekuensi pada Q0, Q1, Q2, Q3</li>
    <li>Penggunaan indikator 4-LED</li>
    <li>Transisi kritis 0111 ke 1000 dan 1111 ke 0000</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pencacah biner 4-bit (modulus 16) menjangkau kode 0000 sampai 1111 (heksadesimal 0–F). Transisi kritis 0111→1000 dan 1111→0000 melibatkan pembalikan serentak seluruh 4 bit keluaran.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada pencacah biner 4-bit (modulus 16), transisi terberat terjadi saat 0111 berubah menjadi 1000 dan saat 1111 kembali ke 0000, karena seluruh 4 flip-flop harus berubah keadaan secara berantai. Setiap perubahan satu tahap memicu tahap berikutnya setelah tunda tpd. Rujukan: (Texas Instruments, 1988; Mano &amp; Ciletti, 2018).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung urutan keadaan sementara (transient) saat transisi 0111 → 1000 berlangsung pada pencacah ripple 4-bit jika setiap flip-flop memiliki tpd = 12 ns (0111 (t = 0 ns) → 0110 (t = 12 ns) → 0100 (t = 24 ns) → 0000 (t = 36 ns) → 1000 (t = 48 ns, stabil setelah 4 × 12 ns)).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup rangkaian sinkronisasi keluaran terhadap clock sistem.</p>
  <h4>Keterkaitan</h4>
  <p>Memberikan data nyata bagi pembahasan glitch decoding pada Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira keluaran biner langsung melompat dari 0111 ke 1000 tanpa melewati keadaan palsu sementara.</p>
  </details>
  <details>
  <summary><h3>C. Ripple Counter Turun (Down Counter) Asinkron</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan secara teknis dan menerapkan koneksi Q' ke CLK tahap berikutnya pada flip-flop tepi negatif, serta urutan mundur 1111 → 1110 → ... → 0000.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Koneksi Q' ke CLK tahap berikutnya pada flip-flop tepi negatif</li>
    <li>Urutan mundur 1111 → 1110 → ... → 0000</li>
    <li>Kesetaraan fungsi dengan komplemen biner</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Down counter asinkron mengurangi nilai biner sebesar 1 per pulsa clock (1111 → 1110 → ... → 0000), diperoleh lewat umpan Q'→CLK pada flip-flop tepi negatif atau Q→CLK pada tepi positif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bila keluaran Q' (komplemen) setiap flip-flop tepi negatif diumpankan ke clock tahap berikutnya, nilai desimal keluaran Q berkurang 1 setiap pulsa clock. Alternatifnya, memakai flip-flop tepi positif dengan umpan dari Q juga menghasilkan urutan mundur yang identik. Rujukan: (Texas Instruments, 1988; Mano &amp; Ciletti, 2018).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Buat tabel urutan 8 keadaan pertama untuk ripple down counter 4-bit mulai dari keadaan awal 0000 (0000 → 1111 → 1110 → 1101).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mengulas pencacah turun asinkron tetap; pencacah up/down dibahas pada Bab 7 dan Bab 8.</p>
  <h4>Keterkaitan</h4>
  <p>Membandingkan trade-off arah cacahan asinkron terhadap pencacah turun sinkron.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur keluaran Q dan Q' secara tidak konsisten antar-tahap sehingga menghasilkan urutan acak bukan mundur.</p>
  </details>
  <details>
  <summary><h3>D. Reset Asinkron dan Pemetaan Pin SN74LS93A</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan secara teknis dan menerapkan struktur internal SN74LS93A (1 bagian divide-by-2 dan 1 bagian divide-by-8), serta pin input R0(1) dan R0(2).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur internal SN74LS93A (1 bagian divide-by-2 dan 1 bagian divide-by-8)</li>
    <li>Pin input R0(1) dan R0(2)</li>
    <li>Cara menghubungkan QA ke B untuk mode 4-bit</li>
    <li>Batas kelistrikan seri LS</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>IC SN74LS93A memuat satu tahap bagi-2 (A→QA) dan satu tahap bagi-8 (B→QB,QC,QD). Pin R0(1) dan R0(2) merupakan reset asinkron aktif-tinggi melalui gerbang NAND internal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>IC SN74LS93A adalah pencacah biner ripple 4-bit yang terbagi menjadi satu flip-flop (clock A → QA) dan satu pencacah 3-bit (clock B → QB, QC, QD). Untuk beroperasi sebagai pencacah 4-bit penuh, QA wajib dihubungkan secara eksternal ke input B. Gerbang NAND internal pada R0(1) dan R0(2) mereset seluruh keluaran ke 0000 secara asinkron ketika keduanya bernilai HIGH. Rujukan: (Texas Instruments, 1988; Mano &amp; Ciletti, 2018).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Gambarkan koneksi pengawatan SN74LS93A untuk membentuk pencacah biner 4-bit penuh yang selalu memulai dari 0000 saat tombol reset aktif-tinggi ditekan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggunakan R0(1)/R0(2) untuk merancang pencacah modulus-N custom di luar cakupan buku.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi contoh implementasi nyata pencacah asinkron biner sebelum beralih ke dekade pada Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menghubungkan pin QA ke input B sehingga hanya bit QA yang berubah sementara QB, QC, QD diam.</p>
  </details>
  <details>
  <summary><h3>E. Kaskade Multi-IC Ripple Counter untuk Lebar Bit Lebih Besar</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang dan menguji penggabungan dua pencacah 4-bit menjadi pencacah 8-bit (modulus 256), serta sinyal QD ke clock IC kedua.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggabungan dua pencacah 4-bit menjadi pencacah 8-bit (modulus 256)</li>
    <li>Sinyal QD ke clock IC kedua</li>
    <li>Penghitungan tunda kumulatif 8 tahap</li>
    <li>Konsekuensi arus fan-out</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kaskade dua pencacah 4-bit membentuk pencacah 8-bit (modulus 256) dengan menghubungkan MSB IC pertama (QD) ke clock IC kedua. Tunda total mencapai 8 × t_pd,ff (ns).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dua IC ripple counter 4-bit dapat dikaskade menjadi pencacah 8-bit dengan menghubungkan keluaran MSB (QD) IC pertama ke masukan clock (A) IC kedua. Tunda propagasi total ke bit Q7 menjadi 8 × tpd,ff, dan jalur reset kedua IC harus diikat bersama agar reset berlangsung seragam. Rujukan: (Texas Instruments, 1988; Mano &amp; Ciletti, 2018).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Pada kaskade ripple counter 8-bit dari dua IC 4-bit dengan t_pd = 15 ns per flip-flop, tunda propagasi kumulatif terburuk adalah 8 × 15 ns = 120 ns sehingga batas frekuensi kerja f_max ≤ 1 / 120 ns = 8,33 MHz. Latihan: hitung ulang batas f_max bila diperluas menjadi 12-bit (3 IC 4-bit) dengan t_pd = 15 ns.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kaskade sinkron berbasis carry look-ahead (dibahas pada Bab 6).</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan alasan praktis mengapa desainer beralih ke arsitektur sinkron untuk lebar bit tinggi.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan lonjakan tunda kumulatif saat memperluas pencacah ripple menjadi 12-bit atau 16-bit.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Tunda Propagasi Kumulatif, Glitch, dan Batas Kecepatan Ripple</h2></summary>
<p><strong>Catatan:</strong> Menganalisis efek fisika tunda propagasi berantai pada ripple counter, terbentuknya pulsa palsu (glitch) saat dekoding, dan batas frekuensi maksimum.</p>
  <details>
  <summary><h3>A. Model Akumulasi Tunda Propagasi Berantai</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan secara teknis dan menerapkan persamaan t_total = n × tpd,ff, serta perbedaan tPLH dan tPHL pada flip-flop.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan t_total = n × tpd,ff</li>
    <li>Perbedaan tPLH dan tPHL pada flip-flop</li>
    <li>Skenario kasus terburuk (0111→1000 dan 1111→0000)</li>
    <li>Kurva pertumbuhan tunda terhadap n</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tunda propagasi kasus terburuk ripple counter n-bit adalah t_total = n × max(t_PLH, t_PHL) dalam satuan ns, tumbuh secara linear terhadap lebar bit n.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap tahap pada ripple counter menunggu keluaran tahap sebelumnya selesai berubah sebelum menerima tepi clock. Oleh karena itu, tunda total dari tepi clock masukan menuju perubahan MSB pada kasus terburuk adalah t_total = n × max(tPLH, tPHL), yang tumbuh secara linear terhadap jumlah bit n. Rujukan: (Mano &amp; Ciletti, 2018; Harris &amp; Harris, 2007).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan tunda kasus terburuk untuk pencacah ripple 4-bit, 8-bit, dan 16-bit jika tiap flip-flop mempunyai tpd maksimum 18 ns (72 ns, 144 ns, dan 288 ns).</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada analisis tunda digital ideal; efek kapasitansi beban parasitik dibahas terpisah pada Bab 17.</p>
  <h4>Keterkaitan</h4>
  <p>Mengkuantifikasi kelemahan yang disebut secara kualitatif pada Bab 1 dan Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung tunda ripple counter hanya memakai nilai satu flip-flop tanpa mengalikannya dengan jumlah tahap n.</p>
  </details>
  <details>
  <summary><h3>B. Batas Frekuensi Kerja Maksimum Ripple Counter</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung dan memvalidasi rumus T_clk,min ≥ n × tpd,ff + t_comb + t_setup, serta perhitungan f_max = 1 / T_clk,min.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus T_clk,min ≥ n × tpd,ff + t_comb + t_setup</li>
    <li>Perhitungan f_max = 1 / T_clk,min</li>
    <li>Margin suhu dan tegangan</li>
    <li>Perbandingan ripple 4-bit versus 8-bit</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas frekuensi kerja maksimum ditentukan oleh T_clk,min ≥ n × t_pd,ff + t_comb + t_setup (ns), sehingga f_max = 1 / T_clk,min (Hz).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Agar seluruh bit keluaran mencapai keadaan mantap sebelum tepi clock berikutnya tiba dan dibaca oleh rangkaian hilir (seperti decoder atau register), periode clock minimum wajib memenuhi T_clk,min ≥ n × tpd,ff + t_comb + t_setup. Dengan demikian, frekuensi maksimum f_max = 1 / T_clk,min turun tajam saat n meningkat. Rujukan: (Mano &amp; Ciletti, 2018; Harris &amp; Harris, 2007).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung f_max pencacah ripple 4-bit yang terhubung ke register penangkap dengan tpd,ff = 15 ns, t_comb = 10 ns, dan t_setup = 8 ns (T_min = 78 ns; f_max ≈ 12,82 MHz).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup jitter sumber osilator atau variasi proses fabrikasi chip.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi tolok ukur kuantitatif saat membandingkan f_max terhadap pencacah sinkron di Bab 5 dan Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi 1 dengan tpd satu tahap saja sehingga mengestimasi f_max 4 kali lebih tinggi dari kemampuan nyata.</p>
  </details>
  <details>
  <summary><h3>C. Mekanisme Terbentuknya Glitch pada Rangkaian Decoder</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendiagnosis dan menangani munculnya keadaan antara (transient state) selama transisi multi-bit, serta pulsa sempit palsu (spike/glitch) pada keluaran gerbang decoder.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Munculnya keadaan antara (transient state) selama transisi multi-bit</li>
    <li>Pulsa sempit palsu (spike/glitch) pada keluaran gerbang decoder</li>
    <li>Durasi glitch sebanding tpd,ff</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Glitch adalah pulsa transien sempit palsu (durasi seorde t_pd,ff) yang muncul pada keluaran decoder kombinasional akibat keadaan antara sementara selama transisi multi-bit ripple counter.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ketika decoder kombinasional membaca keluaran ripple counter selama transisi 0111 → 1000, bit Q0–Q2 berubah ke 0 satu per satu sebelum Q3 menjadi 1. Akibatnya, decoder sementara mendeteksi keadaan 0110, 0100, dan 0000 dan mengeluarkan pulsa glitch selebar tpd,ff yang dapat memicu rangkaian hilir secara keliru. Rujukan: (Mano &amp; Ciletti, 2018; Harris &amp; Harris, 2007).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Identifikasi semua nilai desimal sementara yang terdeteksi oleh decoder 4-ke-16 selama transisi 0011 → 0100 pada ripple counter dengan tpd = 10 ns per tahap.</p>
  <h4>Batas Cakupan</h4>
  <p>Membatasi analisis pada glitch akibat tunda ripple; hazard statis murni pada gerbang kombinasi hanya disinggung seperlunya.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan masalah utama yang memotivasi penggunaan pencacah sinkron pada Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghubungkan keluaran decoder ripple counter langsung ke pin clock atau interrupt mikrokontroler tanpa penyaringan.</p>
  </details>
  <details>
  <summary><h3>D. Teknik Strobing dan Penyaringan Glitch Sederhana</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendiagnosis dan menangani penggunaan sinyal enable/strobe aktif setelah t_total, serta pengikatan sinyal clock terbalik ke gerbang decoder.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggunaan sinyal enable/strobe aktif setelah t_total</li>
    <li>Pengikatan sinyal clock terbalik ke gerbang decoder</li>
    <li>Penangkapan keluaran memakai register sinkron</li>
    <li>Kompromi siklus kerja</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Strobing adalah teknik menggandeng keluaran decoder dengan sinyal enable/strobe yang baru aktif setelah t_total = n × t_pd,ff berlalu sehingga pulsa transien tidak diteruskan ke blok hilir.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk menekan glitch tanpa mengganti arsitektur pencacah, sebuah sinyal strobe ditambahkan pada gerbang decoder agar keluaran hanya diaktifkan setelah t_total = n × tpd,ff berlalu sejak tepi aktif clock. Metode ini memastikan decoder hanya aktif selama fase stabil sinyal keluaran. Rujukan: (Mano &amp; Ciletti, 2018; Harris &amp; Harris, 2007).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tentukan lebar waktu penundaan strobe minimum yang aman untuk ripple counter 4-bit dengan tpd,ff = 15 ns dan decoder tpd = 12 ns saat f_clk = 4 MHz (T = 250 ns).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup sirkuit DLL atau PLL kompleks untuk penyesuaian fase clock.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi solusi jembatan ketika ripple counter tetap harus dipakai karena keterbatasan biaya atau daya.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengaktifkan sinyal strobe tepat di tepi clock yang sama saat bit pencacah sedang berubah.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi Kapan Ripple Counter Tetap Layak Dipakai</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan dan memetakan aplikasi berkecepatan rendah dan indikator visual, serta pembagi frekuensi baterai daya sangat rendah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aplikasi berkecepatan rendah dan indikator visual</li>
    <li>Pembagi frekuensi baterai daya sangat rendah</li>
    <li>Penghitung pulsa tanpa decoder paralel</li>
    <li>Matriks keputusan ripple versus sinkron</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Prescaler adalah blok pembagi frekuensi awal (sering memakai ripple counter daya rendah) yang hanya mengekstrak satu keluaran periodik tanpa mendekode kombinasi paralel seluruh bit.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ripple counter tetap optimal pada sistem yang hanya mengambil satu keluaran pembagi frekuensi (seperti prescaler), indikator visual LED berkecepatan rendah, atau aplikasi daya sangat rendah di mana transisi bertahap menurunkan puncak arus lonjakan (switching spike) catu daya sekaligus. Rujukan: (Mano &amp; Ciletti, 2018; Harris &amp; Harris, 2007).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Buat keputusan desain untuk tiga kasus: (1) pembagi 32.768 Hz ke 1 Hz pada jam dinding baterai, (2) pencacah alamat SRAM 20 MHz, (3) penghitung tombol tekan manual.</p>
  <h4>Batas Cakupan</h4>
  <p>Evaluasi dibatasi pada aspek fungsional, kecepatan, dan daya tanpa analisis harga pasar komponen.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup pembahasan asinkron sebelum memasuki perancangan synchronous counter pada Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menolak ripple counter secara dogmatis pada aplikasi daya rendah yang sebenarnya tidak pernah melakukan dekoding paralel.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Prinsip Dasar Synchronous Counter dan Logika Look-Ahead</h2></summary>
<p><strong>Catatan:</strong> Memperkenalkan arsitektur pencacah sinkron dengan clock bersama, syarat toggle setiap bit, serta peningkatan frekuensi kerja.</p>
  <details>
  <summary><h3>A. Distribusi Clock Bersama dan Eliminasi Tunda Berantai</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan secara teknis dan menerapkan semua pin CLK terhubung ke sumber clock tunggal, serta perubahan serentak seluruh keluaran Q.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Semua pin CLK terhubung ke sumber clock tunggal</li>
    <li>Perubahan serentak seluruh keluaran Q</li>
    <li>Penyamaan fase keluaran</li>
    <li>Peran jaringan logika kombinasi input</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Synchronous counter menyatukan seluruh pin CLK ke satu jalur clock tunggal. Jalur kritis (critical path) diukur dari satu tepi aktif clock menuju masukan D/J/K/T flip-flop tujuan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada synchronous counter, setiap flip-flop menerima sinyal clock yang sama secara paralel. Karena semua flip-flop dipicu oleh tepi clock yang sama, tidak ada akumulasi tunda antar-tahap; setiap keluaran Q berubah hampir bersamaan pada tpd,ff setelah tepi clock tiba. Rujukan: (Mano &amp; Ciletti, 2018; Harris &amp; Harris, 2007).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Gambarkan perbandingan lintasan sinyal clock antara pencacah 4-bit ripple dan 4-bit sinkron lalu beri tanda jalur kritis (critical path) pada kedua diagram.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada konsep dasar; penurunan persamaan gerbang spesifik dibahas pada subbab B dan C.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan arsitektur untuk Bab 6 (SN74HC161), Bab 7 (Up/Down), dan Bab 10 (BCD sinkron).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa clock bersama otomatis menghilangkan kebutuhan gerbang logika tambahan di depan pin D/J/K/T.</p>
  </details>
  <details>
  <summary><h3>B. Syarat Logika Toggle untuk Bit Q0 hingga Q3</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan secara teknis dan menerapkan pola transisi biner naik, serta aturan bahwa bit Qk hanya toggle ketika seluruh bit yang lebih rendah bernilai 1.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pola transisi biner naik</li>
    <li>Aturan bahwa bit Qk hanya toggle ketika seluruh bit yang lebih rendah bernilai 1</li>
    <li>Persamaan T0 = 1, T1 = Q0, T2 = Q0·Q1, T3 = Q0·Q1·Q2</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada pencacah biner naik sinkron, persamaan toggle setiap bit ke-k mengikuti T_k = Q0 · Q1 · ... · Q_(k-1), dengan bit LSB selalu aktif T0 = 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dalam urutan cacahan biner naik, bit ke-k berbalik nilai tepat ketika semua bit yang kurang signifikan (Q0 sampai Q_(k-1)) bernilai HIGH. Oleh sebab itu, dengan flip-flop T (atau JK dalam mode toggle), masukan kendali mengikuti pola berjenjang: T0 = 1, T1 = Q0, T2 = Q0·Q1, dan T3 = Q0·Q1·Q2. Rujukan: (Mano &amp; Ciletti, 2018; Harris &amp; Harris, 2007).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Verifikasi tabel transisi dari 0110 hingga 1001 menggunakan persamaan T0–T3 untuk membuktikan bahwa seluruh bit berpindah ke nilai berikutnya secara tepat.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada pencacah biner naik; logika pencacah turun dibahas di Bab 7.</p>
  <h4>Keterkaitan</h4>
  <p>Langsung diterapkan pada topologi serial-carry dan parallel-carry di subbab C.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menyertakan kondisi enable global sehingga bit Q0 tetap toggle saat pencacah seharusnya berhenti.</p>
  </details>
  <details>
  <summary><h3>C. Perbandingan Serial-Carry (Ripple-Enable) dan Parallel-Carry (Look-Ahead)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan dan memetakan topologi serial-carry (gerbang AND 2-input berantai) versus parallel-carry (gerbang AND multi-input paralel), serta perbedaan tunda gerbang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Topologi serial-carry (gerbang AND 2-input berantai) versus parallel-carry (gerbang AND multi-input paralel)</li>
    <li>Perbedaan tunda gerbang</li>
    <li>Beban fan-out pada bit LSB</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Serial-carry merantai gerbang AND 2-masukan sehingga tunda kombinasi sebesar (n-2) × t_pd,AND; parallel-carry (look-ahead) memakai gerbang AND multi-input paralel dengan tunda konstan 1 × t_pd,AND.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada topologi serial-carry, sinyal enable dirantai melalui gerbang AND 2-masukan sehingga tunda kombinasi bertambah seiring jumlah bit: (n-2) × tpd,AND. Sebaliknya, pada topologi parallel-carry (look-ahead), setiap gerbang AND menerima langsung seluruh bit lebih rendah sehingga tunda kombinasi konstan sebesar satu kali tpd,AND dengan konsekuensi fan-out Q0 meningkat. Rujukan: (Mano &amp; Ciletti, 2018; Harris &amp; Harris, 2007).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Untuk pencacah sinkron 4-bit dengan t_pd,ff = 12 ns, t_pd,AND = 8 ns, dan t_setup = 6 ns, jalur kritis serial-carry adalah 12 + 2×8 + 6 = 34 ns (f_max = 29,4 MHz), sedangkan parallel-carry look-ahead hanya 12 + 8 + 6 = 26 ns (f_max = 38,5 MHz). Latihan: hitung penghematan persentase waktu tunda saat beralih dari serial-carry ke parallel-carry.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup arsitektur CLA penjumlah aritmetika penuh yang berada pada buku ALU/Adder.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan mekanisme pin ENP, ENT, dan RCO pada IC SN74HC161 di Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan batas fan-out keluaran Q0 saat merancang pencacah paralel lebar 8-bit atau lebih tanpa buffer.</p>
  </details>
  <details>
  <summary><h3>D. Persamaan Keadaan Berikutnya pada Flip-Flop D</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan secara teknis dan menerapkan penurunan persamaan Dk = Qk XOR (Q0·Q1·...·Q_(k-1)), serta perbandingan efisiensi gerbang XOR versus flip-flop JK.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penurunan persamaan Dk = Qk XOR (Q0·Q1·...·Q_(k-1))</li>
    <li>Perbandingan efisiensi gerbang XOR versus flip-flop JK</li>
    <li>Kesesuaian untuk implementasi logika modern dan FPGA</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Implementasi pencacah sinkron berbasis flip-flop D menggunakan gerbang XOR: D_k = Q_k XOR (Q0 · Q1 · ... · Q_(k-1)) untuk membentuk aksi toggle bersyarat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Karena flip-flop D menyimpan apa pun nilai masukannya pada tepi clock, fungsi toggle Qk dapat ditulis memakai gerbang XOR: D0 = Q0', D1 = Q1 ⊕ Q0, D2 = Q2 ⊕ (Q0·Q1), dan D3 = Q3 ⊕ (Q0·Q1·Q2). Bentuk ini sangat populer pada sel logika modern yang umumnya hanya menyediakan flip-flop D. Rujukan: (Mano &amp; Ciletti, 2018; Harris &amp; Harris, 2007).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Buktikan menggunakan tabel kebenaran bahwa ekspresi D1 = Q1 ⊕ Q0 identik dengan perilaku toggle bersyarat Q1 ketika Q0 = 1 dan tahan (hold) ketika Q0 = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menulis sintesis HDL penuh (Verilog/VHDL dibahas di rumpun VLSI dan FPGA).</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani teori buku teks klasik berbasis JK dengan praktik desain digital modern berbasis D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan gerbang OR alih-alih XOR untuk membentuk fungsi flip bersyarat sehingga bit tidak pernah bisa kembali ke 0.</p>
  </details>
  <details>
  <summary><h3>E. Perhitungan Frekuensi Kerja Maksimum Pencacah Sinkron</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung dan memvalidasi rumus T_clk,min ≥ tpd,ff + tpd,logic + t_setup + t_skew, serta pengaruh clock skew terhadap margin waktu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus T_clk,min ≥ tpd,ff + tpd,logic + t_setup + t_skew</li>
    <li>Pengaruh clock skew terhadap margin waktu</li>
    <li>Perbandingan langsung terhadap ripple counter 4-bit dan 8-bit</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Periode clock minimum pencacah sinkron memenuhi T_clk,min ≥ t_pd,ff + t_pd,logic + t_setup + t_skew (ns), dengan t_skew menyatakan selisih waktu tiba clock antar-flip-flop.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Frekuensi kerja maksimum synchronous counter ditentukan oleh T_clk,min ≥ tpd,ff + tpd,logic + t_setup + t_skew. Karena tpd,ff tidak lagi dikalikan dengan n, pencacah sinkron mampu bekerja jauh lebih cepat daripada ripple counter pada lebar bit yang sama, selama clock skew terjaga kecil. Rujukan: (Mano &amp; Ciletti, 2018; Harris &amp; Harris, 2007).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Pada sistem 8-bit (t_pd,ff = 12 ns, t_pd,AND = 8 ns, t_setup = 6 ns, t_skew = 2 ns), ripple counter hanya mencapai T_min = 8 × 12 = 96 ns (f_max = 10,4 MHz), sedangkan pencacah sinkron look-ahead mencapai T_min = 12 + 8 + 6 + 2 = 28 ns (f_max = 35,7 MHz — 3,4 kali lebih cepat). Latihan: tentukan f_max kedua arsitektur bila t_skew meningkat menjadi 5 ns.</p>
  <h4>Batas Cakupan</h4>
  <p>Belum menyertakan ketidakstabilan catu daya atau derau lintas jalur (crosstalk) pada frekuensi sangat tinggi.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi parameter verifikasi penting saat merancang kaskade multi-IC pada Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan kontribusi t_skew pada pencacah berkecepatan tinggi yang tersebar di beberapa IC terpisah.</p>
  </details>
  <details>
  <summary><h3>F. Analisis Glitch Minimal pada Keluaran Sinkron</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendiagnosis dan menangani mengapa keluaran sinkron berubah hampir serentak, serta sisa skew kecil antar-bit.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa keluaran sinkron berubah hampir serentak</li>
    <li>Sisa skew kecil antar-bit</li>
    <li>Kebutuhan register keluaran saat menghadapi perbedaan tPLH vs tPHL</li>
    <li>Verifikasi dengan penganalisis logika</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jendela ketidakpastian (skew window) antar-bit keluaran sinkron bernilai sekitar |t_PLH - t_PHL| + t_skew dalam orde beberapa nanodetik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Walaupun pencacah sinkron meniadakan kesalahan urutan bertahap akibat tunda ripple, perbedaan kecil antara tPLH dan tPHL serta variasi tunda jalur kabel masih dapat menimbulkan skew beberapa nanodetik antar-keluaran. Namun, durasi skew tersebut jauh lebih sempit daripada tpd,ff ripple dan mudah dikelola. Rujukan: (Mano &amp; Ciletti, 2018; Harris &amp; Harris, 2007).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Perkirakan lebar jendela ketidakpastian maksimum pada transisi 0111 → 1000 sebuah pencacah sinkron jika selisih tPLH dan tPHL flip-flop adalah 2 ns dan clock skew 1 ns.</p>
  <h4>Batas Cakupan</h4>
  <p>Membatasi pembahasan pada pencacah MSI tunggal dan kaskade lokal.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 5 sekaligus menyiapkan studi IC komersial SN74HC161 di Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan zero-skew ideal pada papan prototipe sehingga menyambungkan keluaran langsung ke jalur reset asinkron sensitif.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Synchronous Binary Counter 4-Bit dan Kaskade (SN74HC161)</h2></summary>
<p><strong>Catatan:</strong> Membahas secara mendalam datasheet dan pemanfaatan IC SN74HC161 sebagai standar pencacah biner sinkron 4-bit beserta teknik kaskade.</p>
  <details>
  <summary><h3>A. Arsitektur Internal dan Fungsi Pin SN74HC161</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan secara teknis dan menerapkan rentang tegangan operasi 2–6 V, serta arus quiescent ICC maks 80 µA.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rentang tegangan operasi 2–6 V</li>
    <li>Arus quiescent ICC maks 80 µA</li>
    <li>Tpd tipikal 14 ns</li>
    <li>Pin QA–QD, A–D, CLK, /CLR, /LOAD, ENP, ENT, dan RCO</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>SN74HC161 (TI SCLS297D) adalah pencacah biner sinkron 4-bit: VCC 2–6 V, I_CC maks 80 µA, arus keluaran rated ±4 mA pada 5 V (hingga 10 beban LSTTL), dan t_pd tipikal 14 ns.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Menurut datasheet TI SN74HC161 (SCLS297D), IC ini merupakan pencacah biner sinkron 4-bit yang beroperasi pada tegangan 2 V hingga 6 V dengan konsumsi arus diam maksimum 80 µA dan kemampuan penggerak keluaran ±4 mA pada 5 V (hingga 10 beban LSTTL). Tepi positif CLK memicu seluruh perpindahan data sinkron. Rujukan: (Texas Instruments, 2003; Mano &amp; Ciletti, 2018).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada SN74HC161 (TI SCLS297D) dengan VCC = 4,5 V, jika ENP = ENT = 1, /CLR = /LOAD = 1, dan nilai awal Q = 1001, satu tepi naik CLK memajukan keluaran menjadi Q = 1010 (desimal 10). Latihan: Susun tabel prioritas fungsi SN74HC161 untuk 5 kombinasi kendali (/CLR, /LOAD, ENP, ENT): reset asinkron, muat paralel sinkron, tahan (hold) via ENP, tahan via ENT dengan RCO mati, dan cacah naik.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada varian SN74HC161 (reset asinkron); varian sinkron-reset SN74HC163 hanya disebut sebagai pembanding singkat.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi rujukan implementasi utama sebelum melakukan kaskade 8-bit dan 12-bit pada subbab D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur perilaku reset asinkron SN74HC161 dengan reset sinkron SN74HC163 saat merancang rangkaian kendali.</p>
  </details>
  <details>
  <summary><h3>B. Reset Asinkron (/CLR) versus Muat Paralel Sinkron (/LOAD)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan secara teknis dan menerapkan prioritas absolut /CLR yang langsung mengosongkan QA–QD tanpa menunggu clock, serta mekanisme /LOAD sinkron yang menunggu tepi naik CLK.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Prioritas absolut /CLR yang langsung mengosongkan QA–QD tanpa menunggu clock</li>
    <li>Mekanisme /LOAD sinkron yang menunggu tepi naik CLK</li>
    <li>Waktu setup dan hold data A–D</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pin /CLR (aktif-rendah asinkron) langsung mereset QA–QD = 0000 tanpa clock, sedangkan /LOAD (aktif-rendah sinkron) memuat data A–D pada tepi naik CLK berikutnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sinyal /CLR pada SN74HC161 bersifat asinkron aktif-rendah sehingga segera memaksa QA–QD = 0000 begitu /CLR turun ke LOW. Sebaliknya, /LOAD bersifat sinkron aktif-rendah: nilai pada pin masukan paralel A–D baru dimuat ke QA–QD pada tepi naik CLK berikutnya selama waktu setup terpenuhi. Rujukan: (Texas Instruments, 2003; Mano &amp; Ciletti, 2018).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan /CLR = 0 (aktif-rendah asinkron), keluaran QA–QD langsung menjadi 0000 tanpa menunggu tepi CLK; sebaliknya, jika /LOAD = 0 dan D3–D0 = 0101, keluaran baru berubah menjadi 0101 tepat pada tepi naik CLK berikutnya. Latihan: Tentukan nilai keluaran QA–QD setelah dua tepi naik CLK bila /LOAD = LOW, data A–D = 1010, lalu pada tengah siklus kedua /CLR diturunkan sesaat ke LOW.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggunakan /LOAD atau /CLR untuk membuat urutan counter modulus-N bebas di luar standar biner.</p>
  <h4>Keterkaitan</h4>
  <p>Memahami perbedaan ini krusial untuk inisialisasi nilai awal (preset) pada pencacah turun atau timer.</p>
  <h4>Kesalahan umum</h4>
  <p>Menurunkan /LOAD sesaat di antara dua tepi clock sambil berharap data A–D langsung muncul tanpa adanya tepi naik CLK.</p>
  </details>
  <details>
  <summary><h3>C. Perbedaan Kritis Pin Enable ENP dan ENT serta Sinyal RCO</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan secara teknis dan menerapkan persamaan RCO = QA · QB · QC · QD · ENT, serta mengapa kedua ENP dan ENT harus HIGH untuk mencacah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan RCO = QA · QB · QC · QD · ENT</li>
    <li>Mengapa kedua ENP dan ENT harus HIGH untuk mencacah</li>
    <li>Fungsi ENT untuk mematikan RCO saat tahan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>ENP dan ENT adalah dua pin enable aktif-tinggi yang keduanya wajib HIGH untuk mencacah. Keluaran Ripple Carry Output memenuhi persamaan RCO = QA · QB · QC · QD · ENT.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pencacah hanya melakukan increment apabila ENP = 1 dan ENT = 1 secara bersamaan. Perbedaan vitalnya terletak pada keluaran Ripple Carry Output (RCO): RCO bernilai HIGH hanya ketika hitungan mencapai 1111 (15) DAN pin ENT bernilai HIGH. Pin ENP tidak mematikan RCO secara langsung. Rujukan: (Texas Instruments, 2003; Mano &amp; Ciletti, 2018).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada keadaan QA–QD = 1111 (15), jika ENP = 0 dan ENT = 1, maka RCO = QD·QC·QB·QA·ENT = 1 sehingga RCO tetap HIGH walaupun pencacah berhenti mencacah. Latihan: Buktikan lewat tabel kebenaran bahwa saat hitungan berada di 1111, menurunkan ENP ke 0 menghentikan cacahan tetapi tetap mempertahankan RCO = 1, sedangkan menurunkan ENT ke 0 langsung memaksa RCO = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Membatasi pada logika kendali standar SN74HC161.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi syarat mutlak agar kaskade multi-IC pada subbab D berjalan bebas kesalahan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar sambungan ENP dan ENT saat merangkai kaskade multi-IC sehingga IC tingkat ketiga ikut maju sebelum waktunya.</p>
  </details>
  <details>
  <summary><h3>D. Kaskade 8-Bit dan 12-Bit dengan Look-Ahead Carry</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang dan menguji koneksi RCO tahap 1 ke ENT tahap 2, serta penyambungan ENP bersama secara paralel.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Koneksi RCO tahap 1 ke ENT tahap 2</li>
    <li>Penyambungan ENP bersama secara paralel</li>
    <li>Kaskade 3 IC menjadi 12-bit (modulus 4.096)</li>
    <li>Perbandingan skema ripple-carry vs look-ahead</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kaskade multi-IC sinkron membagi jalur CLK global ke semua SN74HC161, menghubungkan RCO tahap rendah ke ENT tahap berikutnya, dan menggabungkan ENP ke enable global.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk memperluas pencacah menjadi 8-bit, RCO IC pertama dihubungkan ke ENT (dan ENP) IC kedua. Pada kaskade 12-bit atau lebih yang membutuhkan kecepatan tinggi, semua pin ENP dihubungkan ke sinyal enable global, RCO tahap 1 menggerakkan ENT tahap 2, dan gerbang AND tambahan mengumpan carry ke tahap 3 agar tunda antar-IC tetap minimal. Rujukan: (Texas Instruments, 2003; Mano &amp; Ciletti, 2018).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada kaskade 3 IC SN74HC161 (12-bit, kapasitas 0–4095), pulsa ke-4096 memicu rollover dari 1111 1111 1111 (0xFFF) kembali ke 0000 0000 0000 (0x000). Latihan: Gambarkan pengawatan pin-ke-pin dua buah SN74HC161 untuk membentuk pencacah biner sinkron 8-bit lengkap dengan jalur CLK bersama dan /CLR bersama.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada kaskade lebar bit biner; pencacah dekade bertingkat dibahas pada Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan prinsip look-ahead dari Bab 5 langsung ke tingkat IC fisik.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang keluaran RCO IC pertama ke pin CLK IC kedua, yang secara tidak sengaja mengubah pencacah sinkron kembali menjadi asinkron.</p>
  </details>
  <details>
  <summary><h3>E. Verifikasi Timing dan Fan-Out pada Kaskade SN74HC161</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang dan menguji perhitungan f_max kaskade 2-IC, serta penjumlahan tpd(CLK→RCO) + t_setup(ENT) + margin skew.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perhitungan f_max kaskade 2-IC</li>
    <li>Penjumlahan tpd(CLK→RCO) + t_setup(ENT) + margin skew</li>
    <li>Batas beban keluaran RCO</li>
    <li>Penggunaan dekoupling 100 nF</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jalur kritis kaskade SN74HC161 adalah t_pd(CLK→RCO) + t_setup(ENT) + t_skew (ns). Kapasitor decoupling keramik 100 nF dipasang dekat pin VCC–GND setiap paket IC.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada kaskade sinkron SN74HC161, jalur kritis penentu frekuensi maksimum adalah tpd(CLK ke RCO) dari IC pertama ditambah waktu setup masukan ENT pada IC kedua (serta tunda gerbang AND bila memakai kaskade look-ahead 3+ IC). Setiap IC wajib dilengkapi kapasitor decoupling 100 nF di antara pin VCC dan GND sedekat mungkin. Rujukan: (Texas Instruments, 2003; Mano &amp; Ciletti, 2018).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung periode clock minimum untuk kaskade dua SN74HC161 dengan asumsi tpd(CLK→RCO) = 25 ns, t_setup(ENT) = 15 ns, dan clock skew = 2 ns (T_min = 42 ns; f_max ≈ 23,8 MHz).</p>
  <h4>Batas Cakupan</h4>
  <p>Angka timing ilustrasi mengacu pada kondisi operasi standar 4,5–5 V; verifikasi akhir wajib merujuk tabel Switching Characteristics datasheet untuk suhu desain.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan dasar verifikasi bagi proyek rancangan pencacah lengkap pada Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan lonjakan arus transien saat seluruh 8 bit keluaran berpindah dari FF ke 00 secara serentak tanpa kapasitor bypass.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Synchronous Up/Down Binary Counter</h2></summary>
<p><strong>Catatan:</strong> Menguraikan perancangan pencacah biner sinkron yang dapat mencacah naik maupun turun secara dinamis melalui satu sinyal kendali arah.</p>
  <details>
  <summary><h3>A. Persamaan Toggle untuk Arah Naik dan Arah Turun</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan secara teknis dan menerapkan syarat toggle turun (semua bit lebih rendah bernilai 0), serta persamaan naik menggunakan Q sedangkan turun menggunakan Q'.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat toggle turun (semua bit lebih rendah bernilai 0)</li>
    <li>Persamaan naik menggunakan Q sedangkan turun menggunakan Q'</li>
    <li>Penggabungan melalui sinyal arah U/D</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sinyal kendali arah M memilih kondisi toggle naik (M = 1, suku Q) atau toggle turun (M = 0, suku Q') untuk setiap bit Q_k pada pencacah up/down sinkron.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada pencacah biner turun sinkron, bit Qk berubah keadaan tepat ketika semua bit yang lebih rendah (Q0 sampai Q_(k-1)) bernilai 0 (LOW), atau ekivalen dengan produk komplemen Q0'·Q1'·...·Q_(k-1)'. Oleh karena itu, sinyal kendali tunggal M (M = 1 naik, M = 0 turun) memilih antara suku Q dan suku Q'. Rujukan: (Mano &amp; Ciletti, 2018; Harris &amp; Harris, 2007).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tuliskan persamaan T0, T1, T2, dan T3 untuk pencacah up/down sinkron 4-bit lengkap dengan sinyal kendali arah M.</p>
  <h4>Batas Cakupan</h4>
  <p>Membatasi pembahasan pada arah naik dan turun biner sinkron 4-bit.</p>
  <h4>Keterkaitan</h4>
  <p>Memadukan konsep arah cacahan (Bab 3) dengan logika sinkron bersama (Bab 5).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan suku Q·M' alih-alih Q'·M' saat mode turun sehingga pencacah berhenti di keadaan 0000.</p>
  </details>
  <details>
  <summary><h3>B. Arsitektur Pengarah Arah dengan Multiplexer dan Gerbang AND-OR</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan secara teknis dan menerapkan struktur sel AND-OR untuk memilih jalur carry naik atau borrow turun, serta pengurangan gerbang menggunakan XOR.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur sel AND-OR untuk memilih jalur carry naik atau borrow turun</li>
    <li>Pengurangan gerbang menggunakan XOR</li>
    <li>Pemetaan logika ke IC MSI standar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Blok AND-OR berfungsi sebagai multiplexer 2:1 sederhana untuk memilih jalur carry naik atau borrow turun sebelum memasuki masukan T atau XOR flip-flop berikutnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jalur pemilih carry dapat diimplementasikan dengan dua gerbang AND dan satu gerbang OR per tingkat (sebagai MUX 2:1) yang memilih Q saat M = 1 atau Q' saat M = 0. Alternatif yang lebih ringkas adalah memanfaatkan sifat gerbang XNOR/XOR terhadap bit Q dan sinyal M untuk menghasilkan satu sinyal pemungkin tunggal. Rujukan: (Mano &amp; Ciletti, 2018; Harris &amp; Harris, 2007).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan jumlah gerbang logika diskrit yang dibutuhkan antara metode AND-OR terpisah dan metode XOR untuk membangun pencacah up/down 3-bit.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada perancangan tingkat gerbang dan pemilihan topologi tanpa merinci tata letak transistor.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan kembali logika MUX yang juga menjadi bahasan mendalam pada buku Multiplexer dan Demultiplexer.</p>
  <h4>Kesalahan umum</h4>
  <p>Membalik nilai logika sinyal M hanya pada sebagian tahap sehingga bit bawah mencacah naik sementara bit atas mencacah turun.</p>
  </details>
  <details>
  <summary><h3>C. Mencegah Glitch saat Pergantian Sinyal Arah Up/Down</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendiagnosis dan menangani aturan perubahan sinyal M hanya pada fase aman sebelum t_setup, serta bahaya mengubah arah tepat di sekitar tepi aktif clock.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan perubahan sinyal M hanya pada fase aman sebelum t_setup</li>
    <li>Bahaya mengubah arah tepat di sekitar tepi aktif clock</li>
    <li>Sinkronisasi masukan tombol arah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jendela terlarang perubahan sinyal arah M mencakup rentang waktu t_comb + t_su sebelum tepi aktif CLK hingga t_h setelah tepi aktif CLK (satuan ns).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Mengubah sinyal arah M secara asinkron tepat saat tepi aktif clock tiba dapat menyebabkan sebagian flip-flop membaca arah lama sementara sisanya membaca arah baru, merusak konsistensi cacahan. Solusi bakunya adalah memastikan M berubah hanya saat di luar jendela setup-hold atau menyinkronkannya melalui flip-flop D. Rujukan: (Mano &amp; Ciletti, 2018; Harris &amp; Harris, 2007).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tentukan jendela waktu terlarang perubahan sinyal M terhadap tepi naik CLK bila jalur pemilih arah memiliki tunda 10 ns dan flip-flop memiliki t_setup = 8 ns serta t_hold = 5 ns.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas synchronizer dua tahap terhadap metastability (tercakup di rumpun VLSI/FPGA).</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat disiplin pewaktuan sinkron yang dipelajari pada Bab 4 hingga Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyambungkan sakelar mekanis pengubah arah langsung ke logika pencacah tanpa debounce dan tanpa menghormati t_setup.</p>
  </details>
  <details>
  <summary><h3>D. Pengenalan IC Up/Down Sinkron Standar (SN74HC191 / SN74HC193)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan secara teknis dan menerapkan perbedaan arsitektur clock tunggal + pin U/D (SN74HC191) versus dual clock UP/DOWN terpisah (SN74HC193), serta fungsi pin /LOAD, MAX/MIN, /BO, dan /CO.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan arsitektur clock tunggal + pin U/D (SN74HC191) versus dual clock UP/DOWN terpisah (SN74HC193)</li>
    <li>Fungsi pin /LOAD, MAX/MIN, /BO, dan /CO</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>SN74HC191 memakai satu pin CLK dengan pin arah D/U' dan keluaran MAX/MIN, sedangkan SN74HC193 memakai dua pin clock terpisah (UP dan DOWN) dengan keluaran /CO dan /BO.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Di dunia industri terdapat dua konvensi utama IC up/down 4-bit: tipe satu-clock dengan pin arah (seperti SN74HC191, memakai CLK bersama, G' enable, dan D/U') serta tipe dua-clock (seperti SN74HC193, memakai pin UP dan DOWN terpisah dengan keluaran /CO dan /BO untuk kaskade). Rujukan: (Mano &amp; Ciletti, 2018; Harris &amp; Harris, 2007). (Rujukan tambahan: TI SCLS121D, 2003).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Buat matriks perbandingan 4 parameter antara SN74HC191 dan SN74HC193 (jumlah pin clock, cara kaskade, mekanisme reset/clear, dan kemudahan antarmuka mikrokontroler).</p>
  <h4>Batas Cakupan</h4>
  <p>Merupakan pengantar arsitektural; detail aplikasi antarmuka sensor dibahas di Bab 8 dan Bab 19.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas referensi IC dari satu-arah (SN74HC161) menjadi dua-arah pada seri 74HC.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghubungkan kedua pin UP dan DOWN pada SN74HC193 ke LOW bersamaan saat memberi pulsa (keduanya harus HIGH saat tidak aktif).</p>
  </details>
  <details>
  <summary><h3>E. Verifikasi Transisi Batas: Rollover dan Underflow</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan secara teknis dan menerapkan uji transisi kritis naik 1111 → 0000 (overflow/rollover), serta uji transisi kritis turun 0000 → 1111 (underflow/borrow).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji transisi kritis naik 1111 → 0000 (overflow/rollover)</li>
    <li>Uji transisi kritis turun 0000 → 1111 (underflow/borrow)</li>
    <li>Fungsi bendera carry/borrow untuk kendali sistem</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Overflow/rollover terjadi pada transisi naik 1111→0000 (carry aktif), sedangkan underflow/borrow terjadi pada transisi turun 0000→1111 (borrow aktif).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pengujian pencacah up/down wajib memfokuskan perhatian pada dua titik batas: peralihan naik 15 → 0 yang membangkitkan sinyal carry/overflow dan peralihan turun 0 → 15 yang membangkitkan sinyal borrow/underflow. Kedua bendera inilah yang memicu penambahan atau pengurangan pada digit yang lebih tinggi. Rujukan: (Mano &amp; Ciletti, 2018; Harris &amp; Harris, 2007).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Susun urutan uji 6 langkah clock yang dimulai dari 1110 (naik 3 langkah hingga 0001, lalu ubah arah menjadi turun 3 langkah hingga 1110) dan catat keluaran carry/borrow di tiap langkah.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup saturasi aritmetika (clamping di 0 atau 15) kecuali melalui logika eksternal tambahan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pengujian fungsional pencacah dua arah sebelum dipakai pada aplikasi nyata di Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menguji cacahan tengah (misalnya 4 → 5 → 6) tanpa memverifikasi transisi batas 15 ↔ 0.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Aplikasi Up/Down Counter: Encoder, Antrean, dan Timer Mundur</h2></summary>
<p><strong>Catatan:</strong> Menunjukkan penerapan praktis pencacah dua arah pada posisi mekanis, penghitung kapasitas ruang, serta penghitung mundur alarm.</p>
  <details>
  <summary><h3>A. Penghitung Posisi Kuadratur (Rotary Encoder Sederhana)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan secara teknis dan menerapkan sinyal dua kanal A dan B berbeda fase 90°, serta penentuan arah putar dari level B saat tepi naik A.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sinyal dua kanal A dan B berbeda fase 90°</li>
    <li>Penentuan arah putar dari level B saat tepi naik A</li>
    <li>Pengumpanan arah ke pin U/D dan pulsa ke CLK</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Encoder kuadratur mengeluarkan dua gelombang kotak kanal A dan B berbeda fase 90°. Level logika B pada saat tepi naik A menentukan arah putar searah atau berlawanan jarum jam.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Encoder kuadratur menghasilkan dua gelombang persegi A dan B dengan selisih fase 90 derajat. Ketika berputar searah jarum jam, B bernilai LOW saat tepi naik A; saat berputar berlawanan arah, B bernilai HIGH. Sinyal A dapat memicu pulsa pencacah sementara sinyal B secara langsung menentukan arah pada pin U/D. Rujukan: (Harris &amp; Harris, 2007; Texas Instruments, 2003).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Gambarkan gelombang kanal A dan B selama 4 siklus maju diikuti 4 siklus mundur dan tentukan nilai biner pencacah 4-bit setelah langkah ke-8 (dimulai dari 0000).</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada antarmuka encoder 1× dasar; penyaringan debounce digital lanjutan hanya dibahas ringkas.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan pencacah up/down Bab 7 ke sensor gerak mekanis nyata.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghubungkan sinyal encoder mentah yang memantul (bounce) langsung ke clock pencacah sehingga hitungan melonjak tidak akurat.</p>
  </details>
  <details>
  <summary><h3>B. Penghitung Jumlah Objek Masuk-Keluar (Bi-Directional Tracker)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan secara teknis dan menerapkan dua sensor gerbang (masuk dan keluar), serta logika pencegah penghitungan serentak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua sensor gerbang (masuk dan keluar)</li>
    <li>Logika pencegah penghitungan serentak</li>
    <li>Deteksi kondisi penuh (MAX) dan kosong (MIN)</li>
    <li>Antarmuka tampilan desimal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bi-directional tracker adalah pencacah dua arah yang terhubung ke sensor masuk (increment) dan keluar (decrement) dengan indikator batas penuh (MAX) dan kosong (MIN).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sistem pemantau kapasitas ruang atau antrean menambah nilai pencacah saat sensor pintu masuk aktif dan menguranginya saat sensor pintu keluar aktif. Pada penggunaan IC dua-clock seperti SN74HC193, masing-masing sensor terhubung ke jalur UP atau DOWN melalui gerbang pengondisi pulsa. Rujukan: (Harris &amp; Harris, 2007; Texas Instruments, 2003).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Rancang logika pendeteksi penuh dan kosong untuk area parkir berkapasitas 15 kendaraan memakai pencacah up/down 4-bit lengkap dengan dua indikator LED (HIJAU=tersedia, MERAH=penuh).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kasus dua kendaraan melintas tepat dalam 1 nanodetik tanpa arbitrase mikrokontroler.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani teori carry/borrow Bab 7 dengan kebutuhan otomasi industri dan gedung.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan pencacah mengalami underflow saat tombol keluar ditekan ketika ruangan sudah kosong (0 melompat ke 15).</p>
  </details>
  <details>
  <summary><h3>C. Timer Hitung Mundur Berbasis Preset dan Zero-Detect</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang dan menguji pemuatan awal nilai detik/menit melalui /LOAD dan pin A–D, serta penghitungan turun 1 Hz.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemuatan awal nilai detik/menit melalui /LOAD dan pin A–D</li>
    <li>Penghitungan turun 1 Hz</li>
    <li>Deteksi nol memakai gerbang NOR semua bit</li>
    <li>Penghentian otomatis di 0000</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Timer hitung mundur memuat nilai awal biner N melalui /LOAD lalu mendekremen tiap pulsa referensi (misalnya 1 Hz). Deteksi nol memakai gerbang NOR atas seluruh bit QA–QD.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sebuah timer mundur memanfaatkan pin preset (/LOAD) untuk mengisi nilai awal N ke pencacah, lalu menghitung turun setiap pulsa 1 Hz. Ketika seluruh keluaran QA–QD mencapai 0000, gerbang NOR 4-masukan mengeluarkan logika HIGH yang mematikan enable pencacah sekaligus membunyikan alarm. Rujukan: (Harris &amp; Harris, 2007; Texas Instruments, 2003).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung nilai preset biner 8-bit untuk timer mundur 120 detik (0x78 = 0111 1000) dan tunjukkan sambungan gerbang penutup enable agar hitungan berhenti tepat di 0000.</p>
  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan basis waktu 1 Hz telah tersedia dari prescaler pembagi frekuensi (Bab 2).</p>
  <h4>Keterkaitan</h4>
  <p>Memperlihatkan kombinasi preset sinkron (Bab 6) dengan operasi turun (Bab 7).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai sinyal rollover/borrow tanpa mengunci enable sehingga timer terus melompat kembali ke 15/255 dan membunyikan alarm berulang.</p>
  </details>
  <details>
  <summary><h3>D. Pengaturan Kecerahan dan Volume Digital Tanpa Mikrokontroler</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan secara teknis dan menerapkan penggunaan pencacah up/down dengan dua tombol tekan (NAIK/TURUN), serta keluaran biner ke DAC R-2R atau pembanding PWM.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggunaan pencacah up/down dengan dua tombol tekan (NAIK/TURUN)</li>
    <li>Keluaran biner ke DAC R-2R atau pembanding PWM</li>
    <li>Pembatasan di ujung atas dan bawah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tangga resistor R-2R atau pembanding PWM mengubah kode biner 4-bit (16 tingkat, 0–15) menjadi tegangan atau lebar pulsa analog untuk mengatur kecerahan atau volume.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pasangan tombol NAIK/TURUN dapat menggerakkan pencacah up/down 4-bit untuk menyediakan 16 tingkat kecerahan LED atau volume audio. Untuk mencegah lonjakan mendadak dari volume maksimum ke nol (atau sebaliknya), sinyal carry/borrow dipakai memblokir pulsa lanjutan pada nilai 0 dan 15. Rujukan: (Harris &amp; Harris, 2007; Texas Instruments, 2003).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Susun rangkaian gerbang sederhana yang mencegah pencacah naik melampaui 1111 dan mencegah pencacah turun melampaui 0000.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada pembangkitan kode digital 4-bit; perancangan penguat audio dan jaringan DAC R-2R dibahas pada rumpun Elektronika Analog.</p>
  <h4>Keterkaitan</h4>
  <p>Menampilkan aplikasi antarmuka pengguna klasik yang andal tanpa memerlukan firmware.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan rangkaian debounce tombol tekan sehingga satu kali tekan menghasilkan kenaikan 5 hingga 10 langkah sekaligus.</p>
  </details>
  <details>
  <summary><h3>E. Pengujian Batas dan Penanganan Pulsa Asinkron dari Tombol</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendiagnosis dan menangani rangkaian RC + Schmitt trigger (misalnya 74HC14) untuk debounce, serta pencegahan double-trigger.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rangkaian RC + Schmitt trigger (misalnya 74HC14) untuk debounce</li>
    <li>Pencegahan double-trigger</li>
    <li>Verifikasi kestabilan logika menggunakan osiloskop</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Contact bounce mekanis berlangsung 1–20 ms. Tapis RC (konstanta waktu τ = R × C dalam ms) diikuti Schmitt trigger berhisteresis (74HC14) menghasilkan satu tepi clock bersih.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tombol mekanis mengalami pantulan kontak (contact bounce) selama 1 ms hingga 20 ms yang terlihat sebagai puluhan pulsa clock palsu oleh pencacah berkecepatan MHz. Pemasangan tapis RC diikuti gerbang Schmitt trigger berhisteresis membersihkan pantulan tersebut menjadi satu tepi bersih. Rujukan: (Harris &amp; Harris, 2007; Texas Instruments, 2003). (Rujukan tambahan: TI SCLS085L, 2025).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Untuk konstanta waktu debounce tau = R · C ≈ 10 ms, dipilih R = 10 kΩ dan C = 1 µF sehingga tau = 10.000 × 10^-6 = 10 ms, lalu dilewatkan ke gerbang Schmitt trigger 74HC14 agar tepi naik/turun menjadi bersih. Latihan: tentukan nilai resistor alternatif jika kapasitor yang tersedia hanya C = 100 nF.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup metode debounce berbasis perangkat lunak (polling/interrupt mikrokontroler).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup aplikasi up/down sebelum memasuki sistem pencacah desimal BCD pada Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengumpan sinyal RC lambat langsung ke pin clock CMOS standar tanpa Schmitt trigger sehingga memicu osilasi dan konsumsi arus berlebih.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: BCD Counter (Dekade) Asinkron dan Aplikasi Pembagi-10</h2></summary>
<p><strong>Catatan:</strong> Mengulas konsep Binary Coded Decimal (BCD 8421), modifikasi pencacah 4-bit menjadi modulus-10, serta studi IC SN74LS90A.</p>
  <details>
  <summary><h3>A. Representasi BCD 8421 dan Rentang Keadaan Sah</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan secara teknis dan menerapkan kode 4-bit untuk digit desimal 0 (0000) hingga 9 (1001), serta enam keadaan tak terpakai (1010–1111).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kode 4-bit untuk digit desimal 0 (0000) hingga 9 (1001)</li>
    <li>Enam keadaan tak terpakai (1010–1111)</li>
    <li>Alasan manusiawi BCD pada tampilan 7-segmen</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>BCD 8421 (Binary Coded Decimal) mengodekan tiap digit desimal 0–9 ke dalam 4 bit berbobot 8, 4, 2, dan 1. Enam kombinasi 1010–1111 tidak terpakai dalam cacahan dekade.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Binary Coded Decimal (BCD 8421) mewakili setiap digit desimal 0 sampai 9 dengan empat bit biner berbobot 8, 4, 2, dan 1. Enam kombinasi teratas (1010 hingga 1111) tidak dipakai dalam cacahan normal, sehingga pencacah BCD disebut juga pencacah dekade (modulus-10). Rujukan: (Texas Instruments, 1988; Mano &amp; Ciletti, 2018).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Konversikan angka desimal 59 dan 248 ke format BCD 8421 dan bandingkan jumlah bit yang dibutuhkan terhadap representasi biner murni.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas BCD 8421 standar; kode Excess-3 atau Aiken berada di luar cakupan bab.</p>
  <h4>Keterkaitan</h4>
  <p>Mempersiapkan dasar untuk tampilan jam digital dan pencacah desimal bertingkat.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira angka 10 dalam BCD adalah 1010 bukan 0001 0000 (dua digit terpisah).</p>
  </details>
  <details>
  <summary><h3>B. Mekanisme Pemotongan Siklus 1010 pada Ripple Counter</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan secara teknis dan menerapkan deteksi kombinasi 1010 (QD = 1 dan QB = 1), serta pengumpanan gerbang NAND ke pin reset asinkron.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Deteksi kombinasi 1010 (QD = 1 dan QB = 1)</li>
    <li>Pengumpanan gerbang NAND ke pin reset asinkron</li>
    <li>Kembalinya keluaran ke 0000 secara seketika</li>
    <li>Sifat pulsa sempit 1010</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemotongan siklus dekade asinkron memakai gerbang NAND pada bit QD dan QB (mendeteksi kemunculan pertama angka 10 = 1010) untuk memicu jalur reset asinkron ke 0000.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk membentuk pencacah dekade dari pencacah biner 4-bit asinkron, sebuah gerbang NAND mendeteksi kemunculan pertama angka 10 (1010, di mana QD = 1 dan QB = 1) lalu langsung mengaktifkan jalur reset asinkron. Keadaan 1010 hanya bertahan beberapa puluh nanodetik (cukup untuk mereset flip-flop) sebelum melompat ke 0000. Rujukan: (Texas Instruments, 1988; Mano &amp; Ciletti, 2018).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tunjukkan mengapa cukup memeriksa dua bit (QD dan QB) tanpa menyertakan QC dan QA untuk mendeteksi keadaan 1010 pada urutan naik 0000 sampai 1010.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus khusus pada modulus-10 standar BCD; tidak membahas perancangan counter modulus-N bebas.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan prinsip kerja internal di balik chip klasik SN74LS90A pada subbab C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mendeteksi angka 9 (1001) alih-alih angka 10 (1010) sebagai pemicu reset sehingga rangkaian malah menjadi pencacah modulus-9 (0–8).</p>
  </details>
  <details>
  <summary><h3>C. Arsitektur Internal dan Mode Kerja IC SN74LS90A</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan secara teknis dan menerapkan pembagian bagian divide-by-2 (CLKA → QA) dan divide-by-5 (CLKB → QB, QC, QD), serta koneksi QA ke B untuk mode BCD.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembagian bagian divide-by-2 (CLKA → QA) dan divide-by-5 (CLKB → QB, QC, QD)</li>
    <li>Koneksi QA ke B untuk mode BCD</li>
    <li>Koneksi QD ke A untuk keluaran simetris 50% (bi-quinary)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>SN74LS90A (TI SDLS072 Rev. A) memuat blok bagi-2 (CLKA→QA) dan bagi-5 (CLKB→QB,QC,QD). Mode BCD menyambung QA→B (siklus kerja QD 20%); mode bi-quinary menyambung QD→A (50%).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>IC SN74LS90A berisi dua bagian independen: satu pembagi-2 dan satu pembagi-5. Menghubungkan QA ke B menghasilkan pencacah BCD 8421 (0–9) dengan siklus kerja QD tidak simetris (20%). Sebaliknya, menghubungkan QD ke A menghasilkan mode bi-quinary yang memberikan keluaran pembagi-10 bersiklus kerja tepat 50% pada QA. Rujukan: (Texas Instruments, 1988; Mano &amp; Ciletti, 2018).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan diagram pewaktuan keluaran MSB selama 10 siklus clock untuk konfigurasi BCD 8421 versus konfigurasi bi-quinary pada SN74LS90A.</p>
  <h4>Batas Cakupan</h4>
  <p>Merujuk keluarga SN7490A/LS90 pada datasheet TI SDLS072 Rev. A.</p>
  <h4>Keterkaitan</h4>
  <p>Memberikan contoh nyata penggunaan satu IC yang sama untuk dua tujuan berbeda: tampilan desimal vs pembagi clock simetris.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menarik pin reset set-to-9 (R9(1), R9(2)) ke GND saat mengoperasikan SN74LS90A dalam mode cacah normal.</p>
  </details>
  <details>
  <summary><h3>D. Kaskade Multi-Digit Desimal (Satuan, Puluhan, Ratusan)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang dan menguji penyambungan QD (MSB) digit satuan ke clock digit puluhan, serta penggunaan transisi 9 → 0 (1001 → 0000) yang turun dari 1 ke 0.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyambungan QD (MSB) digit satuan ke clock digit puluhan</li>
    <li>Penggunaan transisi 9 → 0 (1001 → 0000) yang turun dari 1 ke 0</li>
    <li>Perluasan ke 3 atau 4 digit</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kaskade BCD asinkron mengikat keluaran MSB (QD) digit satuan ke masukan CLKA digit puluhan karena transisi 9→0 (1001→0000) menyediakan tepi turun aktif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada transisi BCD dari 9 (1001) ke 0 (0000), bit MSB QD turun dari HIGH ke LOW. Karena flip-flop pertama pencacah asinkron umumnya berpemicu tepi negatif, menghubungkan QD digit satuan langsung ke masukan CLKA digit puluhan otomatis menambah digit puluhan tepat saat satuan kembali ke 0. Rujukan: (Texas Instruments, 1988; Mano &amp; Ciletti, 2018).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Gambarkan diagram blok 3 digit pencacah desimal (000 sampai 999) memakai tiga buah SN74LS90A lengkap dengan jalur reset bersama untuk tombol CLEAR.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada kaskade asinkron; kaskade dekade sinkron dibahas pada Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan arsitektur pembagi desimal untuk instrumen pengukur frekuensi dan jam digital.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghubungkan keluaran QA digit satuan ke clock digit puluhan sehingga digit puluhan berputar terlalu cepat.</p>
  </details>
  <details>
  <summary><h3>E. Pengaruh Glitch Reset pada Pencacah Dekade Asinkron</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendiagnosis dan menangani kemunculan spike 1010 yang sangat singkat, serta keterbatasan kecepatan pencacah BCD ripple.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kemunculan spike 1010 yang sangat singkat</li>
    <li>Keterbatasan kecepatan pencacah BCD ripple</li>
    <li>Bahaya membaca keluaran menggunakan logic analyzer atau mikrokontroler saat transisi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Spike reset 1010 adalah pulsa sangat sempit (puluhan ns) pada jalur reset dan keluaran MSB/QB yang timbul sesaat sebelum pencacah dekade ripple kembali ke 0000.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Karena reset dipicu oleh kemunculan sesaat keadaan 1010, pulsa glitch muncul pada jalur reset dan keluaran QB/QD setiap sepuluh pulsa clock. Jika nilai BCD dikirim ke pengemudi tampilan 7-segmen, mata manusia tidak menangkap kilatan puluhan nanodetik tersebut, tetapi rangkaian digital berkecepatan tinggi dapat salah membacanya. Rujukan: (Texas Instruments, 1988; Mano &amp; Ciletti, 2018).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Uraikan mengapa pencacah BCD sinkron (seperti SN74HC160/162) menggantikan pencacah BCD ripple pada instrumen frekuensi tinggi modern.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup sirkuit latch tambahan untuk pembekuan tampilan (dibahas singkat di Bab 19).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi alasan logis perpindahan dari Bab 9 (BCD Asinkron) ke Bab 10 (BCD Sinkron).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan sinyal reset 1010 pada SN74LS90A untuk langsung memicu interrupt prosesor tanpa pengondisian.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: BCD Counter Sinkron dan Pembentukan Digit Jam/Penghitung</h2></summary>
<p><strong>Catatan:</strong> Membahas desain pencacah dekade sinkron, IC SN74HC160/162, serta perakitan sistem penghitung multi-digit bebas glitch.</p>
  <details>
  <summary><h3>A. Tabel Keadaan dan Persamaan Eksitasi BCD Sinkron</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan dan memetakan transisi wajib 0000 sampai 1001 lalu kembali ke 0000, serta kondisi don't-care untuk 1010–1111.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Transisi wajib 0000 sampai 1001 lalu kembali ke 0000</li>
    <li>Kondisi don't-care untuk 1010–1111</li>
    <li>Persamaan toggle T0 = 1, T1 = Q0·Q3', T2 = Q0·Q1, T3 = Q0·Q1·Q2 + Q0·Q3</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan toggle BCD sinkron hasil peta Karnaugh adalah T0 = 1, T1 = Q0·Q3', T2 = Q0·Q1, dan T3 = Q0·Q1·Q2 + Q0·Q3, memaksa transisi langsung 1001→0000.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada pencacah BCD sinkron, transisi 1001 (9) → 0000 (0) dijadwalkan langsung pada tepi clock ke-10 tanpa melewati keadaan palsu 1010. Persamaan toggle flip-flop yang diperoleh dari peta Karnaugh adalah T0 = 1, T1 = Q0·Q3', T2 = Q0·Q1, dan T3 = Q0·Q1·Q2 + Q0·Q3. Rujukan: (Mano &amp; Ciletti, 2018; Texas Instruments, 2003).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Buktikan dengan substitusi nilai bahwa pada keadaan 1001 (Q3=1, Q2=0, Q1=0, Q0=1), persamaan di atas menghasilkan T0=1, T1=0, T2=0, T3=1 sehingga keadaan berikutnya tepat 0000.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada arsitektur sinkron modulus-10 (BCD 8421).</p>
  <h4>Keterkaitan</h4>
  <p>Menghapus masalah glitch reset 1010 yang sebelumnya diulas pada Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan suku Q3' pada persamaan T1 sehingga setelah angka 9 (1001) rangkaian malah melompat ke 1010.</p>
  </details>
  <details>
  <summary><h3>B. Arsitektur dan Pemakaian IC SN74HC160 / SN74HC162</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan secara teknis dan menerapkan kesamaan pinout dengan SN74HC161, serta perbedaan reset asinkron (160) vs reset sinkron (162).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesamaan pinout dengan SN74HC161</li>
    <li>Perbedaan reset asinkron (160) vs reset sinkron (162)</li>
    <li>Pembangkitan RCO tepat pada angka 9 (1001) saat ENT = 1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>SN74HC160 (reset asinkron) dan SN74HC162 (reset sinkron) memiliki pinout identik dengan SN74HC161, tetapi membangkitkan RCO = HIGH tepat pada hitungan 9 (1001) saat ENT = 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Keluarga SN74HC160 (reset asinkron) dan SN74HC162 (reset sinkron) adalah versi dekade (BCD) dari SN74HC161 dengan susunan pin yang identik. Pada kedua IC ini, keluaran RCO berubah menjadi HIGH tepat ketika cacahan mencapai 1001 (9) dan ENT bernilai HIGH, sehingga siap meneruskan carry ke digit berikutnya. Rujukan: (Mano &amp; Ciletti, 2018; Texas Instruments, 2003).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: SN74HC160 (reset asinkron) langsung kembali ke 0000 begitu /CLR ditarik LOW; SN74HC162 (reset sinkron) tetap di keadaan lama sampai tepi naik CLK berikutnya, sehingga bebas glitch reset di antara tepi clock. Latihan: Bandingkan nilai RCO saat hitungan = 1001 versus 1111 antara SN74HC160 dan SN74HC161 dalam satu tabel ringkas.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pencacah BCD dua arah (seperti SN74HC190/192) selain sebagai catatan kaki.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan secara langsung keterampilan pengawatan SN74HC161 (Bab 6) ke sistem angka desimal.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan SN74HC161 (biner) sebagai pengganti langsung SN74HC160 (BCD) sehingga tampilan 7-segmen memunculkan simbol aneh setelah angka 9.</p>
  </details>
  <details>
  <summary><h3>C. Kaskade Multi-Digit BCD Sinkron dengan RCO</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang pengawatan kaskade multi-digit BCD sinkron dengan jalur CLK global bersama serta sambungan RCO ke ENT antar-digit.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Semua digit berbagi satu jalur CLK global</li>
    <li>RCO digit satuan ke ENT digit puluhan</li>
    <li>RCO digit puluhan ke ENT digit ratusan</li>
    <li>Kaskade 4 digit (0000–9999)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kaskade multi-digit BCD sinkron membagi satu clock global ke semua digit dan meneruskan carry melalui pasangan pin RCO→ENT serta sinyal enable global ENP.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dalam kaskade dekade sinkron, seluruh IC menerima clock secara paralel. Digit puluhan hanya bertambah ketika RCO satuan bernilai HIGH (yakni saat satuan = 9 dan enable aktif), sedangkan digit ratusan bertambah ketika RCO satuan dan puluhan bersama-sama aktif melalui sambungan look-ahead ENP/ENT. Rujukan: (Mano &amp; Ciletti, 2018; Texas Instruments, 2003).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada kaskade 3-digit BCD sinkron (000–999) berawal 099, pada tepi CLK berikutnya RCO satuan = 1 dan RCO puluhan = 0 sehingga satuan menjadi 0, puluhan menjadi 0, dan ratusan bertambah menjadi 1 (nilai akhir 100). Latihan: Verifikasi apa yang terjadi pada transisi 0099 → 0100 pada kaskade 4-digit SN74HC160: pastikan hanya satu tepi clock yang menaikkan digit ratusan tanpa loncatan.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada rangkaian penghitung desimal standar 0–9999.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jantung dari pengukur frekuensi digital, stopwatch, dan counter produksi pabrik.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menggabungkan sinyal enable global (ENP) sehingga digit ketiga ikut berdetak setiap kali digit kedua bernilai 9 terlepas dari digit pertama.</p>
  </details>
  <details>
  <summary><h3>D. Penggabungan dengan Pembagi Prescaler dan Jam Digital</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang dan menguji pembagian sinyal 1 kHz atau 100 Hz menuju 1 Hz memakai beberapa SN74HC160, serta arsitektur pemrosesan pulsa detik menuju tampilan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembagian sinyal 1 kHz atau 100 Hz menuju 1 Hz memakai beberapa SN74HC160</li>
    <li>Arsitektur pemrosesan pulsa detik menuju tampilan</li>
    <li>Stabilitas osilator kuarsa</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Prescaler dekade membagi frekuensi oleh pangkat 10 (10^m), misalnya tiga buah SN74HC160 menurunkan osilator 1 kHz menjadi pulsa presisi 1 Hz.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tiga buah SN74HC160 yang dikaskade membagi frekuensi secara tepat sebesar 10 × 10 × 10 = 1.000, mengubah clock referensi kristal 1 kHz menjadi pulsa presisi 1 Hz untuk sistem pencacah detik atau stopwatch digital berketelitian tinggi. Rujukan: (Mano &amp; Ciletti, 2018; Texas Instruments, 2003).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk menurunkan clock kristal 32.768 Hz menjadi 1 Hz bagi jam digital, gunakan prescaler biner 15-tahap (2^15 = 32.768); keluaran 1 Hz tersebut lalu menggerakkan 2 digit BCD detik (mod 60). Latihan: Hitung jumlah IC BCD sinkron yang diperlukan untuk menurunkan clock osilator 1 MHz menjadi pulsa tepat 1 Hz dan tentukan arus diam total (ICC maks = 80 µA per IC).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak merancang rangkaian pemotong 60 detik/menit berbasis counter modulus-N custom di luar cakupan buku.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bagian pertama buku (Counter, Bab 1–10) sebelum beralih ke bagian kedua (Shift Register, Bab 11–16).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan clock RC tidak stabil sebagai referensi waktu jam digital sehingga akurasi meleset beberapa menit per hari.</p>
  </details>
  <details>
  <summary><h3>E. Penanganan Keadaan Tak Terpakai (Lock-Up Prevention)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendiagnosis dan menangani apa yang terjadi jika derau/power-on mendorong BCD sinkron ke 1010–1111, serta verifikasi jalur pemulihan otomatis (self-correcting) dari persamaan Bab 10A.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Apa yang terjadi jika derau/power-on mendorong BCD sinkron ke 1010–1111</li>
    <li>Verifikasi jalur pemulihan otomatis (self-correcting) dari persamaan Bab 10A</li>
    <li>Pentingnya Power-On Reset</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Self-correcting counter menjamin setiap keadaan tak terpakai (1010–1111 pada BCD) selalu kembali masuk ke siklus sah 0–9 tanpa terjebak dalam lock-up.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Salah satu keunggulan desain pencacah sinkron adalah kemampuannya keluar dari keadaan tak sah (1010–1111) bila derau listrik sempat menyusup. Memeriksa persamaan eksitasi terhadap semua 6 keadaan don't-care memastikan pencacah selalu kembali ke lintasan sah 0–9 dalam beberapa siklus clock dan tidak terjebak dalam siklus mati (lock-up). Rujukan: (Mano &amp; Ciletti, 2018; Texas Instruments, 2003).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika derau listrik memaksa BCD sinkron SN74HC160 masuk ke keadaan tak sah 1011 (11), satu hingga beberapa tepi CLK berikutnya memulihkan urutan ke rentang sah 0000–1001 tanpa terkunci (lock-up). Latihan: Telusuri lintasan pemulihan keadaan 1010, 1011, 1100, 1101, 1110, dan 1111 menggunakan persamaan Bab 10A untuk membuktikan seluruhnya kembali masuk ke rentang 0–9.</p>
  <h4>Batas Cakupan</h4>
  <p>Membatasi analisis pada verifikasi keadaan tak terpakai BCD 8421.</p>
  <h4>Keterkaitan</h4>
  <p>Menambah keandalan sistem di lingkungan industri berderau tinggi.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan kondisi don't-care peta Karnaugh disederhanakan tanpa pernah memeriksa apakah terbentuk siklus tertutup palsu.</p>
  </details>
  <details>
  <summary><h3>F. Ringkasan Komparatif Arsitektur Counter (Bab 1–10)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan dan memetakan perbandingan ripple biner, sinkron biner, up/down sinkron, BCD ripple, dan BCD sinkron, serta kriteria pemilihan cepat berdasarkan kecepatan, pin, dan konsumsi daya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan ripple biner, sinkron biner, up/down sinkron, BCD ripple, dan BCD sinkron</li>
    <li>Kriteria pemilihan cepat berdasarkan kecepatan, pin, dan konsumsi daya</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Matriks seleksi arsitektur counter menimbang tiga sumbu: kecepatan &amp; bebas glitch (sinkron), efisiensi daya prescaler (ripple), dan tampilan manusia langsung (BCD).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Memilih pencacah yang tepat berarti menyeimbangkan tiga sumbu utama: kecepatan/bebas-glitch (sinkron menang), kesederhanaan/daya rendah (ripple memadai untuk prescaler), dan antarmuka manusia (BCD langsung mendukung tampilan desimal 7-segmen). Rujukan: (Mano &amp; Ciletti, 2018; Texas Instruments, 2003).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk prescaler frekuensi radio 20 MHz menjadi 1,25 MHz (÷16), ripple counter 4-bit cukup dan paling hemat daya; untuk penghitung alamat bus 40 MHz yang didekode kombinasional, wajib gunakan synchronous counter agar bebas glitch. Latihan: Pilih satu arsitektur pencacah paling tepat dan jelaskan alasannya untuk masing-masing: (1) stopwatch 0,01 detik, (2) pembagi frekuensi kristal RF, (3) pemantau antrean dua pintu.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya merangkum arsitektur yang berada di dalam cakupan buku.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan penutup bagian Counter menuju bagian Shift Register yang dimulai pada Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih arsitektur tanpa terlebih dahulu mengecek apakah keluaran akan didekode secara paralel atau hanya diambil sebagai frekuensi tunggal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Shift Register SISO (Serial-In Serial-Out)</h2></summary>
<p><strong>Catatan:</strong> Membahas konsep pergeseran data bit demi bit pada rantai flip-flop D serta fungsi tunda waktu digital dan buffer serial.</p>
  <details>
  <summary><h3>A. Struktur Rantai Flip-Flop D pada SISO</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan secara teknis dan menerapkan koneksi seri Q0 → D1, Q1 → D2, Q2 → D3, serta distribusi clock bersama.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Koneksi seri Q0 → D1, Q1 → D2, Q2 → D3</li>
    <li>Distribusi clock bersama</li>
    <li>Arah geser kanan (LSB ke MSB atau sebaliknya)</li>
    <li>Kebutuhan pin minimal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rantai SISO n-bit menyambungkan Q tahap k ke D tahap k+1 dengan clock bersama. Setiap tepi aktif clock menggeser seluruh bit satu posisi tanpa merusak urutan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Shift register SISO n-bit tersusun dari n buah flip-flop D yang berbagi satu sinyal clock. Keluaran Q tahap ke-k disambungkan langsung ke masukan D tahap ke-(k+1). Pada setiap tepi aktif clock, seluruh bit berpindah serentak satu posisi ke kanan tanpa mengganggu tatanan bit lainnya. Rujukan: (Mano &amp; Ciletti, 2018; Harris &amp; Harris, 2007).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Telusuri isi register 4-bit (awalnya 0000) selama 8 pulsa clock ketika urutan bit serial 1, 0, 1, 1 dimasukkan mulai dari tepi pertama hingga keluar sepenuhnya di Q3.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada topologi geser satu arah (unidirectional); geser dua arah dibahas di Bab 16.</p>
  <h4>Keterkaitan</h4>
  <p>Membuka rangkaian bahasan empat topologi shift register (Bab 11–15).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira keluaran Q3 sudah menampilkan bit pertama tepat pada tepi clock pertama padahal baru muncul setelah tepi ke-4.</p>
  </details>
  <details>
  <summary><h3>B. Fungsi Tunda Waktu Digital (Time Delay Line)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan secara teknis dan menerapkan persamaan t_delay = n × T_clk, serta presisi tunda berbasis kristal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan t_delay = n × T_clk</li>
    <li>Presisi tunda berbasis kristal</li>
    <li>Keunggulan dibandingkan rangkaian tunda RC analog</li>
    <li>Penskalaan jumlah tahap</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Waktu tunda digital diskrit pada SISO memenuhi t_delay = n × T_clk (s atau µs), ditentukan eksak oleh jumlah tahap flip-flop n dan periode clock T_clk.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Karena sebuah bit yang masuk pada tahap pertama baru muncul di keluaran tahap terakhir setelah n tepi clock, register SISO berfungsi sebagai jalur tunda waktu diskrit yang sangat presisi sebesar t_delay = n × T_clk. Nilai tunda ini dapat diubah secara instan cukup dengan mengatur frekuensi clock. Rujukan: (Mano &amp; Ciletti, 2018; Harris &amp; Harris, 2007).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung jumlah tahap register SISO yang dibutuhkan untuk menunda aliran data serial sebesar 16 µs ketika clock sistem bekerja pada frekuensi 500 kHz (T = 2 µs; n = 8 tahap).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup sirkuit delay line analog berbasis LC atau elemen tunda gerbang DLL.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan pemanfaatan SISO yang paling umum dalam pemrosesan sinyal digital dan penyelarasan data.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menghitung bahwa 1 tahap pertama ikut memberi 1 periode clock tunda sehingga perhitungan n meleset satu bit.</p>
  </details>
  <details>
  <summary><h3>C. Perbedaan Arah Geser: Shift-Right versus Shift-Left</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan secara teknis dan menerapkan konvensi posisi MSB/LSB, serta efek pergeseran kanan (bagi 2 pada bilangan tak bertanda).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konvensi posisi MSB/LSB</li>
    <li>Efek pergeseran kanan (bagi 2 pada bilangan tak bertanda)</li>
    <li>Efek pergeseran kiri (kali 2 pada bilangan tak bertanda)</li>
    <li>Pengisian bit kosong (zero-fill)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Logical shift right membagi bilangan biner tak bertanda oleh 2 (menggeser MSB menuju LSB), sedangkan logical shift left mengalikannya oleh 2 selama tidak terjadi overflow.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dalam aritmetika biner tak bertanda, menggeser pola bit satu posisi ke kanan (dari MSB ke LSB) setara dengan pembagian bilangan bulat oleh 2, sedangkan menggeser ke kiri setara dengan perkalian oleh 2 (selama tidak terjadi overflow). Bit kosong yang ditinggalkan diisi sesuai masukan serial. Rujukan: (Mano &amp; Ciletti, 2018; Harris &amp; Harris, 2007).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Buktikan pergeseran kiri dan kanan pada pola 8-bit 00001100 (desimal 12): hasil geser kanan adalah 00000110 (6) dan hasil geser kiri adalah 00011000 (24).</p>
  <h4>Batas Cakupan</h4>
  <p>Membatasi pada pergeseran logika (logical shift); pergeseran aritmetika bertanda (sign extension) tidak dibahas rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani struktur perangkat keras SISO dengan operasi manipulasi bit pada prosesor.</p>
  <h4>Kesalahan umum</h4>
  <p>Tertukar antara arah geser fisik pada skematik (kiri ke kanan) dengan arti matematis MSB menuju LSB.</p>
  </details>
  <details>
  <summary><h3>D. Pelanggaran Timing Hold pada Rantai Flip-Flop Berkecepatan Tinggi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung dan memvalidasi syarat tpd,ff + t_wire ≥ t_hold + t_skew, serta bahaya race-through (tembus dua tahap dalam satu clock).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat tpd,ff + t_wire ≥ t_hold + t_skew</li>
    <li>Bahaya race-through (tembus dua tahap dalam satu clock)</li>
    <li>Mitigasi clock skew di papan PCB</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Syarat bebas hold-time violation pada rantai shift register adalah t_pd,ff(min) + t_wire ≥ t_hold + t_skew (ns). Pelanggaran memicu race-through dua tahap dalam satu siklus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Karena keluaran Q suatu flip-flop langsung tersambung ke pin D tahap berikutnya tanpa gerbang kombinasi di antara keduanya, jalur SISO sangat peka terhadap pelanggaran waktu hold (hold-time violation). Jika t_skew melampaui tpd,ff - t_hold, satu bit data dapat melompat dua tahap sekaligus pada satu tepi clock. Rujukan: (Mano &amp; Ciletti, 2018; Harris &amp; Harris, 2007).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Evaluasi keamanan hold-time rantai SISO jika tpd,min flip-flop = 6 ns, t_hold = 4 ns, dan clock skew maksimum = 3 ns (margin = 6 - 4 - 3 = -1 ns; rawan race-through).</p>
  <h4>Batas Cakupan</h4>
  <p>Membatasi pada analisis batas hold-time digital; routing impedansi PCB dibahas pada rumpun Elektronika Frekuensi Tinggi.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan prinsip setup/hold dari buku Flip-Flop dengan kerentanan spesifik shift register.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya memeriksa frekuensi maksimum (setup-time) dan menganggap jalur geser lambat pasti bebas dari kesalahan hold-time.</p>
  </details>
  <details>
  <summary><h3>E. Penggunaan Register SISO sebagai Buffer Komunikasi Serial Sederhana</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan secara teknis dan menerapkan penyelarasan frame data serial, serta perbandingan SISO dengan memori FIFO.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyelarasan frame data serial</li>
    <li>Perbandingan SISO dengan memori FIFO</li>
    <li>Pengosongan bit melalui pin reset /CLR</li>
    <li>Contoh penggunaan pada pengujian loop-back</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Buffer serial SISO menahan jumlah bit tetap n secara berurutan tanpa logika alamat baca/tulis, berbeda dari memori FIFO sejati yang memiliki pointer independen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dalam pengujian jalur komunikasi serial atau sinkronisasi antarmuka bit-stream, SISO bekerja sebagai buffer berurutan sederhana berukuran tetap tanpa mekanisme alamat baca/tulis. Berbeda dari FIFO sejati, semua bit pada SISO selalu bergerak serentak setiap kali clock aktif. Rujukan: (Mano &amp; Ciletti, 2018; Harris &amp; Harris, 2007).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Rancang prosedur pengujian loop-back 8-bit menggunakan dua shift register SISO untuk memastikan tidak ada bit yang terlewat pada laju 100 kbps.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas arsitektur UART lengkap atau memori FIFO berbasis SRAM dual-port.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan konteks sebelum memasuki konversi serial-ke-paralel (SIPO) pada Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan SISO untuk menampung data asinkron berkecepatan acak tanpa sinyal kendali clock bersama.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Shift Register SIPO (Serial-In Parallel-Out) dan SN74HC595</h2></summary>
<p><strong>Catatan:</strong> Membahas konversi data serial menjadi paralel menggunakan arsitektur SIPO beserta panduan praktis IC SN74HC595.</p>
  <details>
  <summary><h3>A. Prinsip Kerja Konversi Serial ke Paralel</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan secara teknis dan menerapkan masukan serial tunggal menuju keluaran n-bit simultan, serta kebutuhan n pulsa clock untuk memuat 1 byte.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Masukan serial tunggal menuju keluaran n-bit simultan</li>
    <li>Kebutuhan n pulsa clock untuk memuat 1 byte</li>
    <li>Isu tampilan berkedip (flicker) saat tidak ada latch keluaran</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Register SIPO memuat n bit data satu per satu secara serial lalu menampilkan seluruh bit secara paralel di pin keluaran Q0–Q_(n-1) setelah n tepi clock.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Shift register SIPO mengambil satu bit data serial setiap tepi aktif clock dan menampilkan seluruh isi tahap Q0–Q_(n-1) secara paralel melalui pin keluaran. Apabila keluaran paralel langsung terhubung ke beban (misalnya LED atau relai) tanpa latch penyangga, beban akan melihat bit bergeser melintas selama proses pemuatan berlangsung. Rujukan: (Texas Instruments, 2021; Mano &amp; Ciletti, 2018).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Data serial 8-bit 10110010 (MSB pertama) dimasukkan ke SIPO; setelah tepat 8 tepi naik SRCLK, isi register paralel adalah QH–QA = 10110010. Latihan: Jelaskan perubahan status 8 LED yang terhubung ke SIPO tanpa latch selama pengiriman byte 10100101 secara serial bit demi bit.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada konsep dasar SIPO sebelum menambahkan register penyimpanan terpisah pada subbab B.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan mengapa industri lebih menyukai SN74HC595 (ber-latch) dibandingkan 74HC164 (tanpa latch) untuk penggerak keluaran.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira keluaran paralel pada SIPO murni otomatis menunggu hingga 8 bit selesai dikirim sebelum berubah.</p>
  </details>
  <details>
  <summary><h3>B. Arsitektur Dual-Register pada IC SN74HC595</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memisahkan fungsi register geser (SRCLK) dan register penyimpan (RCLK) pada SN74HC595 serta menyusun urutan pulsa pembaruan keluaran 8-bit tanpa kedipan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Datasheet TI SN74HC595 (SCLS041J, Rev. J)</li>
    <li>Tegangan 2–6 V</li>
    <li>ICC maks 80 µA</li>
    <li>Pemisahan 8-bit shift register (SRCLK) dan 8-bit storage/latch register (RCLK)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>SN74HC595 (TI SCLS041J) memisahkan 8-bit shift register (clock SRCLK) dan 8-bit storage/latch register (clock RCLK), VCC 2–6 V, I_CC maks 80 µA, f_max 25 MHz @ 4,5 V.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Menurut datasheet TI SN74HC595 (SCLS041J), IC ini mengintegrasikan dua register 8-bit terpisah: shift register yang digerakkan oleh tepi naik SRCLK dan storage (latch) register yang digerakkan oleh tepi naik RCLK. Pemisahan ini memungkinkan data serial baru digeser di latar belakang sementara keluaran QA–QH tetap stabil bebas kedipan. Rujukan: (Texas Instruments, 2021; Mano &amp; Ciletti, 2018).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat byte baru 11001100 digeser masuk ke shift register SN74HC595 dengan 8 tepi SRCLK tanpa memicu RCLK, keluaran fisik QA–QH tetap menampilkan byte lama (tidak berkedip) hingga 1 pulsa naik RCLK diberikan. Latihan: Susun urutan sinyal pada pin SER, SRCLK, dan RCLK untuk menampilkan byte 0xA5 (10100101) pada keluaran QA–QH tanpa mengganggu tampilan sebelumnya selama 8 pulsa SRCLK.</p>
  <h4>Batas Cakupan</h4>
  <p>Angka spesifikasi mengacu pada VCC = 4,5–5 V (arus keluaran ±6 mA pada 4,5 V, frekuensi geser 25 MHz tipikal).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi inti implementasi penghemat pin I/O mikrokontroler pada Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghubungkan pin SRCLK dan RCLK menjadi satu kabel clock yang sama sehingga menghilangkan keuntungan latch penyangga.</p>
  </details>
  <details>
  <summary><h3>C. Kendali Reset (/SRCLR) dan Keluaran Tri-State (/OE)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan secara teknis dan menerapkan pin /SRCLR aktif-rendah yang hanya mengosongkan shift register (bukan storage register), serta pin /OE aktif-rendah untuk mode high-impedance (Hi-Z).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pin /SRCLR aktif-rendah yang hanya mengosongkan shift register (bukan storage register)</li>
    <li>Pin /OE aktif-rendah untuk mode high-impedance (Hi-Z)</li>
    <li>Aplikasi peredupan PWM</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pin /SRCLR (aktif-rendah) hanya mengosongkan shift register internal, sedangkan /OE (aktif-rendah) mengubah keluaran QA–QH ke impedansi tinggi (Hi-Z) tanpa menghapus memori.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pin /SRCLR pada SN74HC595 hanya mereset shift register internal, sehingga keluaran QA–QH baru ikut menjadi nol setelah tepi naik RCLK diberikan. Sementara itu, pin /OE (Output Enable aktif-rendah) mengubah seluruh keluaran QA–QH menjadi impedansi tinggi (Hi-Z) tanpa menghapus isi memori internal. Rujukan: (Texas Instruments, 2021; Mano &amp; Ciletti, 2018).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menarik /OE = HIGH pada SN74HC595 menempatkan seluruh pin QA–QH ke kondisi impedansi tinggi (Hi-Z) tanpa menghapus isi latch; saat /OE kembali LOW, data lama langsung muncul kembali. Latihan: Buat tabel efek untuk keempat kombinasi (/SRCLR, /OE) terhadap isi shift register, isi storage register, dan keadaan fisik pin QA–QH.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pemakaian driver arus besar seperti ULN2803 selain sebagai catatan ekspansi beban.</p>
  <h4>Keterkaitan</h4>
  <p>Memastikan desain daya aman saat sistem baru menyala (Power-On) agar keluaran tidak mengaktifkan beban secara tidak sengaja.</p>
  <h4>Kesalahan umum</h4>
  <p>Menarik pin /SRCLR ke LOW lalu heran karena nilai lama di keluaran QA–QH masih tetap menyala.</p>
  </details>
  <details>
  <summary><h3>D. Kaskade Multi-IC SN74HC595 Menggunakan Pin QH'</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang dan menguji fungsi keluaran serial QH' (bukan QH yang melewati tri-state), serta penyambungan QH' IC1 ke SER IC2.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi keluaran serial QH' (bukan QH yang melewati tri-state)</li>
    <li>Penyambungan QH' IC1 ke SER IC2</li>
    <li>Pembagian jalur SRCLK, RCLK, dan /OE bersama</li>
    <li>Ekspansi 16, 24, hingga 32 bit</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pin QH' adalah keluaran serial langsung dari tahap ke-8 shift register (sebelum latch dan tri-state), dipakai untuk kaskade ke pin SER SN74HC595 berikutnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pin QH' pada SN74HC595 mengeluarkan data langsung dari tahap ke-8 shift register (sebelum storage register dan sebelum gerbang tri-state /OE). Saat dikaskade, QH' IC pertama dihubungkan ke pin SER IC kedua, sedangkan SRCLK, RCLK, dan /OE diikat paralel. Data dikirim dari byte terjauh terlebih dahulu (MSB-first atau sesuai urutan papan). Rujukan: (Texas Instruments, 2021; Mano &amp; Ciletti, 2018).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada kaskade 2 IC SN74HC595 (16-bit), pengiriman kata 0xA53C memerlukan 16 pulsa SRCLK (byte tinggi 0xA5 masuk terlebih dahulu sehingga terdorong ke IC ke-2 lewat QH') diikuti tepat 1 pulsa RCLK bersama. Latihan: Tentukan urutan pengiriman 24 bit (3 byte: B1, B2, B3) untuk 3 buah SN74HC595 yang dikaskade agar B1 tampil di IC1, B2 di IC2, dan B3 di IC3 setelah satu pulsa RCLK.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas arus fan-out SRCLK/RCLK menjadi perhatian bila kaskade melebihi 8–10 IC tanpa buffer clock.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas kontrol hanya dengan 3 pin mikrokontroler menjadi puluhan keluaran digital.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghubungkan pin keluaran paralel QH (yang melalui latch) ke SER IC berikutnya sehingga data terlambat 1 siklus latch.</p>
  </details>
  <details>
  <summary><h3>E. Perhitungan Anggaran Arus Total pada Penggerak LED SN74HC595</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung dan memvalidasi batas arus per pin (±6 mA rekomendasi pada 4,5 V, ±35 mA maks absolut), serta batas total arus pin VCC/GND (±70 mA absolut pada SN74HC595).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas arus per pin (±6 mA rekomendasi pada 4,5 V, ±35 mA maks absolut)</li>
    <li>Batas total arus pin VCC/GND (±70 mA absolut pada SN74HC595)</li>
    <li>Pemilihan resistor seri LED</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Menurut TI SCLS041J, arus keluaran rated SN74HC595 adalah ±6 mA pada 4,5 V, arus kontinu absolut per pin ±35 mA, dan batas arus total pin VCC/GND ±70 mA.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Walaupun datasheet mencantumkan arus kontinu absolut per pin sebesar ±35 mA, batas arus total yang mengalir melalui pin VCC atau GND SN74HC595 dibatasi maksimum ±70 mA. Oleh karena itu, ketika menggerakkan 8 LED menyala bersamaan, arus per LED harus dijaga di kisaran 4 mA hingga 6 mA (total 32–48 mA) agar tetap aman. Rujukan: (Texas Instruments, 2021; Mano &amp; Ciletti, 2018).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung nilai resistor seri minimum untuk 8 LED merah (Vf = 2,0 V) yang ditenagai SN74HC595 pada VCC = 5,0 V dengan target arus total 40 mA (5 mA per LED → R = (5,0 - 2,0) / 0,005 = 600 Ω, gunakan 620 Ω standar).</p>
  <h4>Batas Cakupan</h4>
  <p>Merujuk nilai Absolute Maximum Ratings dan Recommended Operating Conditions TI SCLS041J.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah kerusakan permanen IC saat seluruh 8 keluaran aktif secara bersamaan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung resistor LED untuk 20 mA per kanal (total 160 mA) yang melampaui batas absolut pin VCC/GND 70 mA.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Shift Register PISO (Parallel-In Serial-Out) dan SN74HC165</h2></summary>
<p><strong>Catatan:</strong> Menguraikan konversi data paralel menjadi aliran serial menggunakan PISO beserta studi datasheet IC SN74HC165.</p>
  <details>
  <summary><h3>A. Prinsip Kerja Pemuatan Paralel dan Pergeseran Serial</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan secara teknis dan menerapkan jalur masukan paralel D0–D7, serta pemilih mode LOAD versus SHIFT.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jalur masukan paralel D0–D7</li>
    <li>Pemilih mode LOAD versus SHIFT</li>
    <li>Perpindahan bit berurutan menuju satu pin keluaran serial</li>
    <li>Efisiensi kabel transmisi jarak jauh</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Register PISO memuat n bit masukan paralel secara serentak ketika mode LOAD aktif, lalu menggeser bit keluar satu demi satu lewat satu pin serial pada mode SHIFT.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Shift register PISO menerima seluruh n bit data secara serentak ke dalam flip-flop internal ketika mode pemuatan (LOAD) aktif, kemudian memindahkannya keluar satu bit demi satu bit pada setiap tepi aktif clock saat mode geser (SHIFT) dipilih. Arsitektur ini memangkas n kabel sensor menjadi hanya 3 jalur kendali. Rujukan: (Texas Instruments, 2015; Mano &amp; Ciletti, 2018).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila masukan paralel 8-bit bernilai 01101001 (H = 0, ..., A = 1), 1 pulsa muat paralel menyimpan seluruh 8 bit; kemudian 7 pulsa clock berikutnya menggeser seluruh bit keluar secara berurutan lewat QH. Latihan: Bandingkan jumlah jalur pengawatan PCB yang dibutuhkan untuk membaca 24 sakelar batas mesin menggunakan kabel paralel langsung versus 3 buah PISO berkaskade.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas antarmuka protokol diferensial jarak jauh seperti RS-485.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pasangan pelengkap SIPO (Bab 12) dalam ekspansi I/O dua arah.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira data paralel dapat langsung digeser keluar tanpa terlebih dahulu memberikan sinyal pemuatan (load).</p>
  </details>
  <details>
  <summary><h3>B. Arsitektur dan Pemetaan Pin IC SN74HC165</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan secara teknis dan menerapkan datasheet TI SN74HC165 (SCLS116H), serta pin paralel A–H.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Datasheet TI SN74HC165 (SCLS116H)</li>
    <li>Pin paralel A–H</li>
    <li>Pin kontrol SH//LD aktif-rendah</li>
    <li>Pin CLK dan CLK INH</li>
    <li>Masukan serial SER</li>
    <li>Keluaran QH dan komplemen /QH</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>SN74HC165 (TI SCLS116H) memakai pin paralel A–H, kontrol SH//LD aktif-rendah (muat asinkron), clock CLK, pemblokir CLK INH, masukan SER, serta keluaran QH dan /QH.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>IC SN74HC165 (TI SCLS116H) adalah shift register PISO 8-bit yang bekerja pada 2 V–6 V. Saat pin SH//LD ditarik ke LOW, data paralel pada A–H langsung dimuat ke dalam register secara asinkron tanpa menunggu tepi clock. Saat SH//LD kembali HIGH, tepi naik CLK (ketika CLK INH = LOW) menggeser bit keluar melalui QH. Rujukan: (Texas Instruments, 2015; Mano &amp; Ciletti, 2018).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada SN74HC165 (TI SCLS116H), begitu pin SH//LD ditarik LOW lalu dinaikkan HIGH, bit paralel H langsung terbaca di keluaran QH sebelum pulsa CLK pertama diberikan. Latihan: Tuliskan tabel fungsi pin kendali (SH//LD, CLK, CLK INH) SN74HC165 untuk kondisi: muat paralel asinkron, tahan (inhibit), dan geser kanan sinkron.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada SN74HC165; perbandingan dengan SN74HC166 (muat sinkron) hanya sebagai catatan singkat.</p>
  <h4>Keterkaitan</h4>
  <p>Menyediakan solusi pembacaan banyak tombol dan sensor digital bagi mikrokontroler ber-pin terbatas.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan perbedaan antara SH//LD asinkron (165) dan /PE sinkron (166) saat menulis urutan pulsa firmware.</p>
  </details>
  <details>
  <summary><h3>C. Peran Pin CLK INH untuk Menghentikan Pergeseran Data</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan secara teknis dan menerapkan gerbang OR internal antara CLK dan CLK INH, serta penggunaan CLK INH untuk pembekuan pembacaan atau berbagi jalur clock SPI.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gerbang OR internal antara CLK dan CLK INH</li>
    <li>Penggunaan CLK INH untuk pembekuan pembacaan atau berbagi jalur clock SPI</li>
    <li>Aturan pencegahan tepi palsu saat transisi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pin CLK INH terhubung lewat gerbang OR internal ke CLK; menaikkan CLK INH ke HIGH membekukan pergeseran data tanpa menjadikan pin QH impedansi tinggi (Hi-Z).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Di dalam SN74HC165, pin CLK dan CLK INH dihubungkan ke sebuah gerbang OR internal sehingga tepi aktif hanya diteruskan bila CLK INH bernilai LOW. Fitur ini memungkinkan banyak perangkat berbagi jalur clock utama sambil memilih hanya satu blok register yang aktif digeser. Rujukan: (Texas Instruments, 2015; Mano &amp; Ciletti, 2018).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika CLK INH ditarik HIGH ketika clock sistem 1 MHz tetap berjalan, gerbang OR internal memblokir seluruh tepi CLK sehingga isi register SN74HC165 tertahan konstan tanpa kehilangan bit. Latihan: Gambarkan diagram pewaktuan saat pin CLK INH dinaikkan ke HIGH di tengah deretan 8 pulsa clock dan tunjukkan bahwa keluaran QH membeku pada bit terakhir.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup antarmuka chip-select SPI dengan keluaran tri-state eksternal (SN74HC165 tidak memiliki pin /OE tri-state).</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan keterbatasan dan keunggulan pengawatan bus bersama pada SN74HC165.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira menaikkan CLK INH akan membuat keluaran QH menjadi impedansi tinggi (Hi-Z) padahal QH tetap aktif mendorong logika.</p>
  </details>
  <details>
  <summary><h3>D. Kaskade Multi-IC SN74HC165 untuk Ekspansi Input</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang dan menguji penyambungan QH IC sebelumnya ke SER IC berikutnya, serta pengikatan paralel SH//LD, CLK, dan CLK INH.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyambungan QH IC sebelumnya ke SER IC berikutnya</li>
    <li>Pengikatan paralel SH//LD, CLK, dan CLK INH</li>
    <li>Urutan bit yang pertama kali dibaca (H terlebih dahulu)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kaskade SN74HC165 menyambungkan keluaran QH IC terjauh ke masukan serial SER IC berikutnya sementara SH//LD, CLK, dan CLK INH dibagi bersama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk membaca 16 atau 24 masukan paralel, pin keluaran QH dari IC yang paling jauh dihubungkan ke pin masukan serial SER pada IC berikutnya, sementara SH//LD, CLK, dan CLK INH digabung bersama. Saat satu pulsa SH//LD = LOW diberikan, semua IC menangkap masukan secara serentak sebelum digeser keluar berurutan. Rujukan: (Texas Instruments, 2015; Mano &amp; Ciletti, 2018).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk membaca 24 tombol dengan 3 IC SN74HC165 terkaskade, hanya diperlukan 3 pin kontrol bersama (SH//LD, CLK, CLK INH) ditambah 1 pin data masuk (QH IC paling dekat) = 4 pin I/O mikrokontroler. Latihan: Rancang diagram pengawatan dua buah SN74HC165 untuk membaca 16 sakelar DIP beserta resistor pull-down 10 kΩ agar tidak ada pin A–H yang mengambang.</p>
  <h4>Batas Cakupan</h4>
  <p>Penekanan pada arsitektur kaskade dan terminasi input CMOS yang aman.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pasangan ekspansi output (SN74HC595) dan input (SN74HC165).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memasang resistor pull-up atau pull-down pada masukan sakelar paralel CMOS sehingga bit yang terbaca berubah-ubah acak.</p>
  </details>
  <details>
  <summary><h3>E. Pengurutan Bit (MSB-First vs LSB-First) dan Timing Bacaan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan secara teknis dan menerapkan kapan pembacaan pin QH dilakukan (sebelum vs sesudah tepi naik CLK), serta mengapa bit H sudah langsung muncul di QH tepat setelah SH//LD turun ke LOW.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kapan pembacaan pin QH dilakukan (sebelum vs sesudah tepi naik CLK)</li>
    <li>Mengapa bit H sudah langsung muncul di QH tepat setelah SH//LD turun ke LOW</li>
    <li>Pencegahan kehilangan bit pertama</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tepat setelah pulsa SH//LD turun ke LOW dan kembali HIGH, bit H sudah muncul di pin QH sebelum tepi naik CLK pertama diberikan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Segera setelah SH//LD diturunkan ke LOW lalu dinaikkan ke HIGH, bit paralel H sudah langsung tersedia di keluaran QH sebelum pulsa clock pertama diberikan. Jika mikrokontroler memicu tepi naik CLK terlebih dahulu baru membaca QH, bit H akan langsung hilang tergeser oleh bit G. Rujukan: (Texas Instruments, 2015; Mano &amp; Ciletti, 2018).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk masukan A–H = 10011010 (MSB = H = 0), urutan pembacaan 8 bit dari QH adalah H→G→F→E→D→C→B→A = 0, 1, 0, 1, 1, 0, 0, 1 (nilai 0x59). Latihan: Tuliskan langkah baca 8-bit (pseudokode 5 baris) yang benar untuk SN74HC165 agar urutan bit H sampai A tertangkap lengkap tanpa bergeser satu posisi.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada urutan pewaktuan logika; implementasi kode SPI spesifik bergantung pada platform.</p>
  <h4>Keterkaitan</h4>
  <p>Memastikan keselarasan antara lembar data perangkat keras dan logika pengambilan sampel.</p>
  <h4>Kesalahan umum</h4>
  <p>Membaca bit pertama setelah memberikan tepi naik CLK pertama sehingga seluruh data yang terbaca tergeser 1 bit.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Shift Register PIPO (Parallel-In Parallel-Out) dan Register Data</h2></summary>
<p><strong>Catatan:</strong> Mengulas arsitektur register pemuat paralel keluaran paralel serta fungsinya sebagai penyimpan kata data dan pipeline digital.</p>
  <details>
  <summary><h3>A. Struktur Dasar PIPO dan Perbandingan dengan Latch Transparan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan dan memetakan n buah flip-flop D dengan clock bersama, serta tanpa jalur geser serial antar-tahap.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>n buah flip-flop D dengan clock bersama</li>
    <li>Tanpa jalur geser serial antar-tahap</li>
    <li>Pemicu tepi versus transparan berbasis level</li>
    <li>Kestabilan selama satu periode clock</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Register PIPO berpemicu tepi (seperti 74HC374/574) hanya memperbarui keluaran paralel pada tepi aktif clock, berbeda dari latch transparan (74HC373) yang mengikuti D selama EN HIGH.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Shift register PIPO pada hakikatnya adalah register data paralel n-bit yang memuat seluruh n bit masukan secara serentak pada tepi aktif clock dan langsung menampilkannya secara paralel pada keluaran Q0–Q_(n-1). Berbeda dari latch transparan (misalnya 74HC373), keluaran PIPO (seperti 74HC374/574) tidak pernah berubah di antara dua tepi aktif clock. Rujukan: (Harris &amp; Harris, 2007; Mano &amp; Ciletti, 2018).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan perilaku keluaran 4-bit register PIPO berpemicu tepi versus latch transparan ketika data masukan berubah tiga kali selama satu pulsa clock bernilai HIGH.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan terbatas pada register penyimpanan paralel sinkron standar.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi spektrum empat topologi shift register (SISO, SIPO, PISO, PIPO).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap register PIPO dan latch transparan dapat dipertukarkan begitu saja dalam jalur umpan balik sinkron.</p>
  </details>
  <details>
  <summary><h3>B. Fungsi Load Enable (Hold) pada Register Paralel</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan secara teknis dan menerapkan penambahan MUX 2:1 di depan setiap flip-flop D, serta pilihan antara data baru D_in (LOAD=1) atau nilai lama Q (LOAD=0).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penambahan MUX 2:1 di depan setiap flip-flop D</li>
    <li>Pilihan antara data baru D_in (LOAD=1) atau nilai lama Q (LOAD=0)</li>
    <li>Keunggulan dibanding mematikan clock (clock gating)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sinyal load enable memakai MUX 2:1 di depan setiap flip-flop D (LOAD=1 memuat D_in, LOAD=0 mengumpan balik Q) untuk menahan nilai tanpa memutus jalur clock.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk menahan nilai lama tanpa harus menghentikan sinyal clock (yang berisiko memicu clock skew dan glitch), setiap flip-flop D dilengkapi multiplexer 2:1 internal. Saat LOAD = 1, data baru D_in masuk ke flip-flop; saat LOAD = 0, keluaran Q diumpan balik kembali ke masukan D untuk menjaga data tetap utuh. Rujukan: (Harris &amp; Harris, 2007; Mano &amp; Ciletti, 2018).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Gambarkan diagram blok 1-bit sel register dengan sinyal LOAD enable dan tunjukkan jalur logika yang aktif ketika LOAD = 0 dan LOAD = 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas teknik low-power integrated clock gating (ICG) pada ASIC modern.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga keutuhan metodologi desain sinkron yang sama seperti pin ENP/ENT pada SN74HC161.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang gerbang AND di jalur clock eksternal untuk menghentikan register sementara tanpa memperhatikan risiko glitch.</p>
  </details>
  <details>
  <summary><h3>C. Peran Keluaran Tri-State pada Bus Data Bersama</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan secara teknis dan menerapkan tiga kondisi keluaran: HIGH, LOW, dan impedansi tinggi (Hi-Z), serta pin /OE untuk arbitrase bus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga kondisi keluaran: HIGH, LOW, dan impedansi tinggi (Hi-Z)</li>
    <li>Pin /OE untuk arbitrase bus</li>
    <li>Pencegahan bus contention (korsleting logika antara dua IC)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Keluaran tri-state menyediakan tiga kondisi: HIGH, LOW, dan Hi-Z (impedansi tinggi). Bus contention terjadi bila dua keluaran berlawanan aktif serentak pada satu jalur bus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ketika beberapa register PIPO dihubungkan ke satu bus data bersama, hanya satu register yang boleh aktif (/OE = LOW) dalam satu waktu, sementara register lainnya wajib berada dalam keadaan Hi-Z (/OE = HIGH). Apabila dua register aktif bersamaan dengan nilai berlawanan (HIGH vs LOW), terjadi bus contention yang memanaskan IC. Rujukan: (Harris &amp; Harris, 2007; Mano &amp; Ciletti, 2018).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung estimasi arus korsleting singkat bila dua keluaran CMOS 5 V berlawanan logika (masing-masing impedansi keluaran sekitar 50 Ω) aktif bersamaan pada satu jalur bus.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas kontrol bus dasar; protokol arbitrase bus multiprosesor tidak dibahas.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pengantar langsung ke arsitektur bus data mikroprosesor dan ALU.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan sinyal /OE dua IC saling tumpang tindih selama beberapa nanodetik saat pergantian sumber bus tanpa jeda waktu mati (dead-time).</p>
  </details>
  <details>
  <summary><h3>D. Penggunaan Register PIPO sebagai Tahap Pipeline Digital</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang pemecahan jalur kombinasional panjang menjadi dua tahap pipeline menggunakan register PIPO untuk meningkatkan frekuensi clock sistem.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Memecah jalur kombinasional panjang menjadi dua tahap</li>
    <li>Peningkatan frekuensi clock sistem</li>
    <li>Kompromi latensi tambahan satu siklus clock terhadap throughput tinggi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pipeline membagi blok logika kombinasi panjang memakai register PIPO di antaranya guna memendekkan jalur kritis, menaikkan frekuensi clock dan throughput dengan tambahan latensi 1 siklus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dalam rangkaian digital berkecepatan tinggi, register PIPO ditempatkan di antara blok logika kombinasi untuk membentuk pipeline. Memecah jalur kritis sepanjang 40 ns menjadi dua tahap masing-masing 20 ns memungkinkan frekuensi clock naik hampir dua kali lipat, meski latensi total dari masukan ke keluaran tetap sama (atau sedikit bertambah). Rujukan: (Harris &amp; Harris, 2007; Mano &amp; Ciletti, 2018).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Untuk periode clock T_clk = 40 ns, t_pd = 6 ns, dan t_setup = 4 ns, anggaran tunda logika kombinasional maksimum adalah t_comb,max = 40 - 6 - 4 = 30 ns (sebelum dikurangi margin t_skew). Jika t_skew = 2 ns, maka t_comb,max = 28 ns. Latihan: hitung ulang f_max sistem bila t_comb aktual sebesar 18 ns.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pipeline instruksi CPU multi-tahap (forwarding/hazard stalling).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan modul register sederhana dengan teknik optimasi performa sistem digital modern.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyangka penambahan register pipeline menurunkan latensi satu paket data tunggal padahal justru meningkatkan throughput aliran data.</p>
  </details>
  <details>
  <summary><h3>E. Pengenalan IC PIPO Populer (SN74HC374 / SN74HC574)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan secara teknis dan menerapkan perbedaan tata letak pin konvensional (374) versus aliran lurus flow-through (574), serta spesifikasi 8-bit edge-triggered dengan 3-state output.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan tata letak pin konvensional (374) versus aliran lurus flow-through (574)</li>
    <li>Spesifikasi 8-bit edge-triggered dengan 3-state output</li>
    <li>Batas arus VCC/GND</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>SN74HC374 dan SN74HC574 sama-sama register D 8-bit tri-state berpemicu tepi; versi 574 memiliki tata letak pin flow-through (masukan di kiri, keluaran di kanan).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Keluarga SN74HC374 dan SN74HC574 secara fungsional identik sebagai register D 8-bit dengan keluaran tri-state (/OE) berpemicu tepi naik. Perbedaan praktis utamanya ada pada tata letak pin: SN74HC574 menyusun seluruh 8 masukan di satu sisi dan 8 keluaran di sisi berlawanan (flow-through) sehingga jauh lebih rapi untuk tata letak jalur PCB. Rujukan: (Harris &amp; Harris, 2007; Mano &amp; Ciletti, 2018). (Rujukan tambahan: TI SCLS148H, 2022).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Buat tabel perbandingan tata letak dan aplikasi untuk SN74HC374, SN74HC574, dan SN74HC595.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada pemilihan perangkat keras MSI praktis.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup pembahasan PIPO sekaligus melengkapi keempat topologi register geser.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira nomor seri berbeda (374 vs 574) memiliki perbedaan tabel kebenaran padahal perbedaannya ada pada urutan kaki pinout.</p>
  </details>
  <details>
  <summary><h3>F. Verifikasi Kestabilan Data dan Inisialisasi Power-On</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan secara teknis dan menerapkan keadaan acak flip-flop saat catu daya baru menyala, serta pentingnya sinyal /CLR atau urutan reset awal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Keadaan acak flip-flop saat catu daya baru menyala</li>
    <li>Pentingnya sinyal /CLR atau urutan reset awal</li>
    <li>Pemeriksaan t_setup dan t_hold pada bus paralel</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Inisialisasi aman power-on mewajibkan pengisian nilai awal aman (0x00) pada register tanpa pin /CLR sebelum pin /OE diturunkan ke LOW untuk menggerakkan beban.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Saat tegangan VCC pertama kali naik, flip-flop internal pada register PIPO dapat berada pada logika 0 atau 1 secara acak. Oleh sebab itu, perangkat yang tidak memiliki pin /CLR (seperti SN74HC574) wajib dimuat nilai awal aman terlebih dahulu sebelum pin /OE diturunkan ke LOW untuk menggerakkan beban eksternal. Rujukan: (Harris &amp; Harris, 2007; Mano &amp; Ciletti, 2018).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Susun daftar periksa 4 langkah inisialisasi aman saat startup untuk papan kendali yang memakai SN74HC574 sebagai penggerak motor/relai.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada praktik desain sistem digital aman.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan dasar keandalan bagi studi kasus integrasi pada Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengaktifkan /OE sebelum menulis nilai awal 0x00 sehingga beban sempat menyala sesaat akibat nilai acak power-on.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Universal Shift Register dan Operasi Dua Arah</h2></summary>
<p><strong>Catatan:</strong> Mengulas register serbaguna yang menggabungkan kemampuan hold, geser kanan, geser kiri, dan muat paralel dalam satu IC seperti SN74HC194.</p>
  <details>
  <summary><h3>A. Arsitektur Multiplexer 4:1 per Bit pada Universal Shift Register</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan secara teknis dan menerapkan dua sinyal pemilih mode S1 dan S0, serta empat mode operasi (00 = Hold, 01 = Shift Right, 10 = Shift Left, 11 = Parallel Load).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua sinyal pemilih mode S1 dan S0</li>
    <li>Empat mode operasi (00 = Hold, 01 = Shift Right, 10 = Shift Left, 11 = Parallel Load)</li>
    <li>Masukan serial SR dan SL terpisah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Universal shift register menempatkan MUX 4:1 per bit yang dikendalikan pasangan pin S1S0: 00 = Hold, 01 = Shift Right (SR), 10 = Shift Left (SL), dan 11 = Parallel Load.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Universal shift register menempatkan sebuah multiplexer 4:1 di depan masukan D setiap flip-flop. Pasangan pin kendali S1 dan S0 memilih sumber data berikutnya untuk seluruh bit serentak: S1S0 = 00 menahan data lama (Q), 01 menggeser ke kanan (menerima Q tahap kiri atau pin SR), 10 menggeser ke kiri (menerima Q tahap kanan atau pin SL), dan 11 memuat data paralel eksternal. Rujukan: (Mano &amp; Ciletti, 2018; Harris &amp; Harris, 2007).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada universal shift register dengan kontrol S1 S0 = 10 (Shift Left) dan masukan serial SL = 1, isi awal Q3–Q0 = 0101 berubah setelah 1 tepi CLK menjadi 1011. Latihan: Tuliskan tabel fungsi lengkap 4 baris untuk mode S1S0 dan telusuri perubahan pola 4-bit 0110 selama 4 pulsa clock berturut-turut: Load(1001), Shift Right(SR=1), Shift Left(SL=0), Hold.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada arsitektur 4-bit standar; ekspansi lebih lebar dibahas pada subbab C.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan seluruh empat mode kerja yang dipelajari terpisah pada Bab 11–14.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira sinyal S1S0 mengubah isi register secara asinkron tanpa menunggu tepi naik clock.</p>
  </details>
  <details>
  <summary><h3>B. Studi Datasheet IC SN74HC194</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan secara teknis dan menerapkan fungsi pin A–D, QA–QD, S0, S1, SR, SL, CLK, dan /CLR, serta mode reset asinkron aktif-rendah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi pin A–D, QA–QD, S0, S1, SR, SL, CLK, dan /CLR</li>
    <li>Mode reset asinkron aktif-rendah</li>
    <li>Kecepatan kerja dan konsumsi daya seri HC</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>SN74HC194 adalah universal bidirectional shift register 4-bit dengan reset asinkron aktif-rendah (/CLR) dan empat mode sinkron terhadap tepi naik CLK.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>IC SN74HC194 merupakan universal bidirectional shift register 4-bit berkecepatan tinggi yang dilengkapi reset asinkron aktif-rendah (/CLR). Seluruh empat mode operasi (Hold, Shift Right, Shift Left, dan Parallel Load) bersifat sinkron terhadap tepi naik CLK, sehingga transisi antar-mode sangat bersih dari glitch. Rujukan: (Mano &amp; Ciletti, 2018; Harris &amp; Harris, 2007). (Rujukan tambahan: TI D2684, 1989).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada SN74HC194 (TI D2684), jika /CLR = 1, S1 = 1, S0 = 1, dan paralel D–A = 1100, satu tepi naik CLK memuat QD–QA = 1100; jika S1 = 0 dan S0 = 0 pada tepi berikutnya, nilai tetap tertahan di 1100. Latihan: Verifikasi kondisi pin minimum agar SN74HC194 melakukan operasi geser kiri terus-menerus yang mengisi seluruh bit dengan angka 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada karakteristik fungsional standar seri 74HC194.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi contoh konkret universal shift register yang mudah dirangkai dan diuji di laboratorium.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghubungkan pin SR dan SL ke sumber yang salah sehingga arah geser terbalik dari orientasi penamaan bit QA–QD.</p>
  </details>
  <details>
  <summary><h3>C. Kaskade Dua IC SN74HC194 Menjadi 8-Bit Dua Arah</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang dan menguji sambungan dua arah antar-IC: QD IC1 → SR IC2 dan QA IC2 → SL IC1, serta pengikatan paralel S0, S1, CLK, dan /CLR.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sambungan dua arah antar-IC: QD IC1 → SR IC2 dan QA IC2 → SL IC1</li>
    <li>Pengikatan paralel S0, S1, CLK, dan /CLR</li>
    <li>Pemetaan bit Q0–Q7</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kaskade dua arah 8-bit memakai dua koneksi serial bersilangan: QD IC1 → SR IC2 untuk geser kanan dan QA IC2 → SL IC1 untuk geser kiri.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk memperluas SN74HC194 menjadi register geser dua arah 8-bit, diperlukan dua sambungan serial bersilangan antar-IC: keluaran paling kanan (QD) IC pertama terhubung ke masukan geser kanan (SR) IC kedua, dan keluaran paling kiri (QA) IC kedua terhubung ke masukan geser kiri (SL) IC pertama. Jalur S0, S1, CLK, dan /CLR dihubungkan paralel. Rujukan: (Mano &amp; Ciletti, 2018; Harris &amp; Harris, 2007).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk mengkaskade 2 IC SN74HC194 menjadi 8-bit dua arah, pin QD (LSB kanan) IC tinggi disambung ke SR IC rendah untuk mode Shift Right, dan QA (MSB kiri) IC rendah disambung ke SL IC tinggi untuk mode Shift Left. Latihan: Gambarkan diagram blok dua IC SN74HC194 yang membentuk register 8-bit dan tunjukkan jalur data saat berpindah dari bit ke-3 (QD IC1) ke bit ke-4 (QA IC2) maupun arah sebaliknya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup sirkuit barrel shifter kombinasional 1-siklus.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan fleksibilitas kaskade dua arah dibandingkan kaskade satu arah pada Bab 12 dan Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menyambungkan jalur QD → SR saja tanpa jalur balik QA → SL sehingga mode geser kiri terputus di tengah byte.</p>
  </details>
  <details>
  <summary><h3>D. Penggunaan Mode Parallel Load + Shift untuk Konversi Ganda</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan secara teknis dan menerapkan operasi PISO (mode 11 diikuti mode 01/10), serta operasi SIPO (mode 01/10 diikuti pembacaan paralel).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Operasi PISO (mode 11 diikuti mode 01/10)</li>
    <li>Operasi SIPO (mode 01/10 diikuti pembacaan paralel)</li>
    <li>Fungsi SISO dan PIPO dalam satu jenis komponen</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Mode konversi ganda memanfaatkan perubahan dinamis S1S0 (misalnya 11 untuk memuat paralel lalu 01 untuk menggeser serial) guna menjalankan PISO, SIPO, SISO, atau PIPO.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Karena seluruh mode dikendalikan secara dinamis oleh S1S0, satu jenis IC universal shift register dapat menggantikan empat IC terpisah dalam stok komponen prototipe: ia bekerja sebagai PIPO lewat mode 11, PISO lewat siklus 11 lalu 01, SIPO lewat siklus 01 lalu pembacaan QA–QD, serta SISO melalui pengamatan pin QD atau QA. Rujukan: (Mano &amp; Ciletti, 2018; Harris &amp; Harris, 2007).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam konversi PISO 4-bit menggunakan SN74HC194, set S1S0 = 11 selama 1 siklus untuk memuat data paralel, lalu ubah ke S1S0 = 01 selama 3 siklus berikutnya untuk menggeser sisa 3 bit keluar secara serial. Latihan: Rancang urutan perubahan pin S1S0 selama 6 siklus clock untuk menerima 4 bit data serial dari pin SR lalu langsung memancarkannya kembali dalam urutan bit terbalik melalui pin QA.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada pemanfaatan fungsional tunggal komponen.</p>
  <h4>Keterkaitan</h4>
  <p>Memperlihatkan efisiensi konsep universal shift register dalam pengujian sistem dan perancangan fleksibel.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengembalikan S1S0 ke mode 00 (Hold) saat ingin mempertahankan hasil konversi paralel sebelum dibaca sistem lain.</p>
  </details>
  <details>
  <summary><h3>E. Penerapan pada Pola Lampu Berjalan Dua Arah dan Rotasi Bit</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan secara teknis dan menerapkan efek Knight Rider/marquee dua arah, serta perbedaan shift biasa (isi 0/1) versus rotate (umpan balik QD ke SL atau QA ke SR).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Efek Knight Rider/marquee dua arah</li>
    <li>Perbedaan shift biasa (isi 0/1) versus rotate (umpan balik QD ke SL atau QA ke SR)</li>
    <li>Logika pembalik arah di ujung LED</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rotasi melingkar (circular shift) mengumpan balik bit ujung keluaran ke masukan serial ujung sebaliknya sehingga pola bit berputar tanpa hilang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Mengumpan balik keluaran ujung register kembali ke masukan serial ujung sebaliknya mengubah pergeseran biasa menjadi rotasi melingkar (circular shift). Dengan mengaitkan deteksi bit di ujung kiri (QA) dan ujung kanan (QD) ke sinyal mode S1S0, nyala satu LED dapat memantul bolak-balik secara otomatis tanpa mikrokontroler. Rujukan: (Mano &amp; Ciletti, 2018; Harris &amp; Harris, 2007).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pola lampu berjalan 1-LED pada 4-bit berawal 1000; setelah 3 tepi Shift Right (SR = 0) posisinya menjadi 0001, lalu dibalik dengan 3 tepi Shift Left (SL = 0) kembali ke 1000. Latihan: Tentukan kondisi logika S1 dan S0 untuk menggeser satu bit HIGH (0001) menuju kiri hingga 1000 lalu otomatis memantulkannya kembali ke kanan hingga 0001.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup PWM peredupan ekor LED (fading tail) yang memerlukan komponen analog.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi contoh aplikasi kreatif yang sering dipakai dalam praktikum sistem digital.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan semua bit terisi 0 pada mode shift tanpa memasukkan bit 1 baru atau mengumpan balik sehingga tampilan mati selamanya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Ring Counter dan Johnson Counter Berbasis Shift Register</h2></summary>
<p><strong>Catatan:</strong> Mengulas dua rangkaian pencacah khusus yang dibentuk dengan mengumpan balik keluaran shift register: Ring Counter dan Johnson (Twisted Ring) Counter.</p>
  <details>
  <summary><h3>A. Arsitektur Ring Counter dan Urutan Satu-Panas (One-Hot)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan secara teknis dan menerapkan umpan balik langsung keluaran terakhir Q_(n-1) ke masukan serial D0, serta jumlah keadaan sah = n.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Umpan balik langsung keluaran terakhir Q_(n-1) ke masukan serial D0</li>
    <li>Jumlah keadaan sah = n</li>
    <li>Kode one-hot (hanya satu bit bernilai 1)</li>
    <li>Bebas decoder tambahan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ring counter n-bit mengumpan balik Q_(n-1) ke D0 sehingga membentuk n keadaan one-hot (tepat satu bit HIGH) yang tidak membutuhkan decoder keluaran.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ring counter n-bit dibentuk dengan menghubungkan keluaran tahap terakhir Q_(n-1) langsung kembali ke masukan serial tahap pertama D0 pada shift register. Jika diinisialisasi dengan satu bit 1 (misalnya 1000), bit 1 tersebut berputar melalui n keadaan sah (1000 → 0100 → 0010 → 0001). Karena tiap keadaan langsung mengaktifkan satu pin unik, keluaran dapat langsung menggerakkan beban tanpa decoder. Rujukan: (Mano &amp; Ciletti, 2018; Harris &amp; Harris, 2007).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ring counter 4-bit satu-panas berawal 1000 berputar melalui 4 keadaan unik (1000 → 0100 → 0010 → 0001 → 1000), sehingga membagi frekuensi clock sebesar N = 4 (f_out = f_clk / 4). Latihan: Bandingkan jumlah flip-flop yang dibutuhkan untuk menghasilkan 8 pulsa kendali berurutan satu-aktif (one-hot) menggunakan Ring Counter versus pencacah biner + decoder 3-ke-8.</p>
  <h4>Batas Cakupan</h4>
  <p>Ring counter dibahas sebagai aplikasi langsung umpan balik shift register, bukan counter modulus-N umum.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas konsep rotasi bit dari Bab 15 ke fungsi pewaktuan sekuensial sistem.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengharapkan Ring Counter langsung bekerja saat daya baru menyala tanpa preset awal (jika awalnya 0000, ia akan diam selamanya di 0000).</p>
  </details>
  <details>
  <summary><h3>B. Mekanisme Inisialisasi dan Koreksi Mandiri pada Ring Counter</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan secara teknis dan menerapkan risiko masuk ke keadaan terlarang (0000 atau 1010), serta metode preset 1000 saat Power-On Reset.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Risiko masuk ke keadaan terlarang (0000 atau 1010)</li>
    <li>Metode preset 1000 saat Power-On Reset</li>
    <li>Teknik umpan balik NOR semua bit sebelumnya (self-correcting ring)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Self-correcting ring counter mengganti umpan balik D0 dengan NOR(Q0, ..., Q_(n-2)) agar angka 1 otomatis disuntikkan jika semua bit sebelumnya sempat nol.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ring counter murni n-bit memiliki 2^n - n keadaan tak terpakai. Bila terjadi gangguan listrik sehingga pola berubah menjadi 0000 atau 1100, rangkaian akan terus mengulang pola salah tersebut. Dengan mengganti umpan balik D0 menjadi NOR(Q0, Q1, ..., Q_(n-2)), angka 1 baru otomatis disuntikkan setiap kali semua tahap sebelumnya kosong, menjadikan pencacah self-correcting. Rujukan: (Mano &amp; Ciletti, 2018; Harris &amp; Harris, 2007).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika ring counter 4-bit biasa tersesat ke 1100, ia terjebak dalam siklus salah 1100 → 0110 → 0011 → 1001; dengan umpan balik NOR(Q0, Q1, Q2) ke D0, pola tak sah otomatis tersapu menjadi 0001 dalam maksimum 3 siklus clock. Latihan: Telusuri lintasan 4-bit self-correcting ring counter yang sempat terjebak di keadaan salah 0000 hingga kembali membentuk pola 1000 → 0100 → 0010 → 0001.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada pencegahan lock-up pada ring counter 4-bit dan 8-bit.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga keandalan rangkaian tanpa harus bergantung pada tombol reset manual.</p>
  <h4>Kesalahan umum</h4>
  <p>Merancang ring counter tanpa tombol preset maupun logika NOR sehingga alat gagal berfungsi setelah gangguan tegangan sesaat.</p>
  </details>
  <details>
  <summary><h3>C. Arsitektur Johnson Counter (Twisted Ring Counter)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan secara teknis dan menerapkan umpan balik komplemen Q'_(n-1) ke masukan serial D0, serta jumlah keadaan unik = 2n (ganda dari ring counter).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Umpan balik komplemen Q'_(n-1) ke masukan serial D0</li>
    <li>Jumlah keadaan unik = 2n (ganda dari ring counter)</li>
    <li>Pola gelombang segiempat simetris berbeda fase</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Johnson counter (twisted ring) mengumpan balik Q'_(n-1) ke D0 sehingga menghasilkan 2n keadaan unik dengan keluaran berfrekuensi f_clk / (2n) dan siklus kerja 50%.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Johnson counter (sering disebut twisted ring atau Mobius counter) menghubungkan keluaran komplemen Q'_(n-1) kembali ke masukan D0. Modifikasi satu inverter ini menggandakan jumlah keadaan menjadi 2n keadaan sah (untuk 4-bit terdapat 8 keadaan: 0000 → 1000 → 1100 → 1110 → 1111 → 0111 → 0011 → 0001). Setiap keluaran berfrekuensi f_clk / (2n) dengan siklus kerja tepat 50%. Rujukan: (Mano &amp; Ciletti, 2018; Harris &amp; Harris, 2007).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Johnson counter 4-bit menghasilkan tepat 2N = 8 keadaan unik (0000, 1000, 1100, 1110, 1111, 0111, 0011, 0001), sehingga frekuensi keluarannya adalah f_clk / 8. Latihan: Tuliskan tabel lengkap 8 keadaan Johnson counter 4-bit dan tentukan perbedaan fase antar-gelombang Q0, Q1, Q2, dan Q3 (masing-masing bergeser 45 derajat).</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada karakteristik gelombang dan efisiensi flip-flop Johnson counter.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan contoh klasik aplikasi Johnson counter pada pembangkit fase dan IC SN74HC4017.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghubungkan keluaran Q3 (bukan Q3') ke D0 sambil mengharapkan 8 keadaan unik.</p>
  </details>
  <details>
  <summary><h3>D. Dekoding Bebas Glitch pada Johnson Counter</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan sifat unit-distance coding pada Johnson counter dan merancang decoder 2-masukan bebas glitch untuk tiap keadaan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa setiap transisi Johnson counter hanya mengubah tepat 1 bit (kode mirip Gray)</li>
    <li>Dekoding tiap keadaan cukup dengan satu gerbang AND 2-masukan</li>
    <li>Ketiadaan glitch</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Transisi Johnson counter hanya mengubah tepat 1 bit (unit-distance coding), sehingga tiap keadaan dapat didekode bebas glitch hanya dengan satu gerbang AND/NOR 2-masukan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Salah satu keunggulan terbesar Johnson counter adalah fakta bahwa pada setiap tepi clock, hanya satu bit yang berubah nilai (unit-distance coding seperti kode Gray). Selain itu, setiap keadaan dari 2n keadaan dapat didekode secara unik dan bebas glitch hanya menggunakan satu gerbang AND atau NOR 2-masukan. Rujukan: (Mano &amp; Ciletti, 2018; Harris &amp; Harris, 2007).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada Johnson counter 4-bit, keadaan ke-2 (1100) hanya berubah 1 bit dari keadaan ke-1 (1000) dan unik dideteksi oleh gerbang 2-masukan AND(Q1, Q2') tanpa risiko glitch transisi. Latihan: Tentukan pasangan dua bit input gerbang AND untuk mendekode keadaan ke-0 (0000 → Q0'·Q3') hingga keadaan ke-7 (0001 → Q0'·Q3) pada Johnson counter 4-bit.</p>
  <h4>Batas Cakupan</h4>
  <p>Merupakan prinsip internal dari IC populer CD4017 / 74HC4017 (dekade 10-keluaran).</p>
  <h4>Keterkaitan</h4>
  <p>Menawarkan solusi pembangkit urutan bebas glitch yang jauh lebih sederhana daripada ripple counter + decoder.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan gerbang AND 4-masukan untuk mendekode Johnson counter padahal gerbang 2-masukan sudah cukup dan lebih cepat.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan Ring, Johnson, dan Biner untuk Sekuenser Sistem</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan dan memetakan matriks perbandingan jumlah flip-flop untuk 8/10 keadaan, kebutuhan gerbang decoder, potensi glitch, dan risiko keadaan terlarang, serta panduan pemilihan desain.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Matriks perbandingan jumlah flip-flop untuk 8/10 keadaan, kebutuhan gerbang decoder, potensi glitch, dan risiko keadaan terlarang</li>
    <li>Panduan pemilihan desain</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Matriks perbandingan sekuenser membandingkan Ring (M flip-flop, 0 gerbang), Johnson (M/2 flip-flop, gerbang 2-input bebas glitch), dan biner (log2(M) flip-flop, decoder lebih besar).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk menghasilkan M keadaan berurutan, Ring counter memakai M flip-flop (0 gerbang decoder), Johnson counter memakai M/2 flip-flop (gerbang 2-input bebas glitch), dan pencacah biner memakai log2(M) flip-flop (decoder multi-input yang rawan glitch bila asinkron). Pemilihan bergantung pada biaya flip-flop versus kesederhanaan dekoding. Rujukan: (Mano &amp; Ciletti, 2018; Harris &amp; Harris, 2007).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk 10 keluaran satu-panas (modulus 10), ring counter membutuhkan 10 flip-flop tanpa decoder, Johnson counter membutuhkan 5 flip-flop + 10 gerbang 2-masukan, sedangkan pencacah biner hanya membutuhkan 4 flip-flop + decoder 4-ke-10. Latihan: Susun rekomendasi arsitektur terbaik untuk: (1) pembangkit 4 fase sinyal penggerak motor stepper, (2) pencacah 10 LED berurutan hemat daya, (3) penghitung 16-bit berkapasitas besar.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup bahasan inti shift register sebelum memasuki pertimbangan integritas sinyal &amp; listrik di Bab 17.</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum keterkaitan antara counter (Bab 1–10) dan shift register (Bab 11–16).</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih Ring counter untuk cacahan sangat besar (misalnya 64 keadaan) yang memboroskan terlalu banyak flip-flop.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Karakteristik Kelistrikan, Daya, dan Integritas Sinyal</h2></summary>
<p><strong>Catatan:</strong> Menganalisis parameter kelistrikan nyata datasheet (VCC, ICC, daya dinamis, kapasitansi beban, decoupling) untuk keluarga 74HC, 74HCT, dan 74LS.</p>
  <details>
  <summary><h3>A. Perbandingan Keluarga Logika 74HC, 74HCT, dan 74LS</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan dan memetakan rentang tegangan suplai (74HC 2–6 V vs 74HCT/74LS 4,5–5,5 V), serta ambang masukan CMOS vs TTL.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rentang tegangan suplai (74HC 2–6 V vs 74HCT/74LS 4,5–5,5 V)</li>
    <li>Ambang masukan CMOS vs TTL</li>
    <li>Arus statis (µA vs mA)</li>
    <li>Kecepatan propagasi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Keluarga 74HC bekerja pada VCC 2–6 V (ambang ≈ VCC/2, I_CC maks 80 µA), 74HCT pada 4,5–5,5 V dengan ambang TTL (VIH ≥ 2,0 V), dan 74LS pada 4,75–5,25 V (arus diam mA).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dalam merancang papan counter dan shift register, pemilihan keluarga logika menentukan efisiensi daya dan kompatibilitas tegangan. Keluarga 74HC bekerja pada 2–6 V dengan arus statis sangat kecil (maks 80 µA per IC pada 5 V) dan ambang masukan sekitar VCC/2. Keluarga 74HCT memakai ambang TTL (VIH ≥ 2,0 V, VIL ≤ 0,8 V) sehingga cocok sebagai jembatan dari mikrokontroler 3,3 V ke logika 5 V. Rujukan: (Texas Instruments, 2003; Texas Instruments, 2021; Texas Instruments, 2015). (Rujukan 74LS: TI SDLS072 Rev. A, 1988).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan konsumsi daya diam total untuk 5 IC counter/register apabila seluruh sistem memakai 74HC (maks 2 mW pada 5 V) versus 74LS (sekitar 200 mW).</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada parameter utama seri 74HC, 74HCT, dan 74LS yang lazim dijumpai.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pedoman pemilihan IC sebelum perakitan dan verifikasi fisik.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghubungkan sinyal keluaran 3,3 V langsung ke pin masukan 74HC bertenaga 5 V (VIH min = 3,5 V) sehingga tidak memenuhi batas logika HIGH.</p>
  </details>
  <details>
  <summary><h3>B. Konsumsi Daya Dinamis CMOS pada Frekuensi Tinggi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung dan memvalidasi rumus P_dyn = (Cpd + CL) × VCC^2 × f, serta pengaruh kapasitansi disipasi daya internal (Cpd) dan kapasitansi beban (CL).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus P_dyn = (Cpd + CL) × VCC^2 × f</li>
    <li>Pengaruh kapasitansi disipasi daya internal (Cpd) dan kapasitansi beban (CL)</li>
    <li>Mengapa daya CMOS naik tajam bersama f_clk</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Daya dinamis CMOS mengikuti P_dyn = (C_pd + C_L) × VCC^2 × f (W), dengan C_pd adalah kapasitansi disipasi internal (F) dan C_L beban eksternal (F).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Meski konsumsi daya statis CMOS hampir nol, daya dinamisnya meningkat sebanding dengan kuadrat tegangan suplai dan linear terhadap frekuensi clock: P_dyn = (Cpd + CL) × VCC^2 × f. Menurunkan tegangan suplai dari 5 V ke 3,3 V memangkas daya dinamis lebih dari 56% karena faktor (3,3/5)^2 ≈ 0,44. Rujukan: (Texas Instruments, 2003; Texas Instruments, 2021; Texas Instruments, 2015).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Pada SN74HC161 (C_pd = 50 pF, C_L = 15 pF, f = 10 MHz), daya dinamis per paket adalah P_dyn = (50 + 15)×10^-12 × 5,0^2 × 10×10^6 = 16,25 mW pada VCC = 5,0 V, dan turun menjadi 65×10^-12 × 3,3^2 × 10×10^6 = 7,08 mW pada VCC = 3,3 V (penghematan 56,4%). Latihan: hitung ulang daya dinamis pada f = 25 MHz dan VCC = 5,0 V.</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus estimasi mengacu pada metode baku pengukuran Cpd pabrikan TI.</p>
  <h4>Keterkaitan</h4>
  <p>Penting bagi desainer sistem portabel bertenaga baterai yang memakai pembagi frekuensi cepat.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap konsumsi daya IC CMOS tetap di bawah 1 mW meskipun didorong oleh sinyal clock 25 MHz.</p>
  </details>
  <details>
  <summary><h3>C. Kapasitor Decoupling dan Penekanan Ground Bounce</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menganalisis penyebab lonjakan arus dI/dt (ground bounce) serta menentukan penempatan kapasitor decoupling keramik 100 nF di tiap IC.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyebab lonjakan arus dI/dt saat banyak bit berpindah bersamaan (1111→0000)</li>
    <li>Kapasitor keramik 100 nF sedekat mungkin ke pin VCC/GND</li>
    <li>Bidang ground yang baik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ground bounce adalah lonjakan tegangan pada jalur ground akibat laju perubahan arus dI/dt melalui induktansi kaki IC saat banyak keluaran berpindah bersamaan; diredam oleh decoupling 100 nF.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ketika 8 bit keluaran SN74HC595 atau dua SN74HC161 berpindah dari HIGH ke LOW serentak, arus pulsa tinggi mengalir cepat melalui induktansi kaki IC dan memicu lonjakan tegangan pada jalur ground (ground bounce). Memasang kapasitor keramik 100 nF jarak dekat antara VCC dan GND setiap IC memasok arus transien secara lokal dan mencegah reset palsu. Rujukan: (Texas Instruments, 2003; Texas Instruments, 2021; Texas Instruments, 2015).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Susun aturan tata letak 3 poin untuk pemasangan kapasitor decoupling dan jalur balik ground pada papan yang memuat 4 IC shift register.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup simulasi SI/PI tingkat lanjut menggunakan SPICE.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga keandalan rangkaian digital praktis terutama pada breadboard dan PCB dua lapis.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya memasang satu kapasitor elektrolitik besar di dekat soket adaptor tanpa kapasitor keramik kecil di tiap IC.</p>
  </details>
  <details>
  <summary><h3>D. Penanganan Pin Masukan Tidak Terpakai dan Perlindungan ESD</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan secara teknis dan menerapkan bahaya pin CMOS mengambang (floating input) yang masuk ke wilayah linear dan menarik arus besar, serta aturan mengikat pin tidak terpakai ke VCC atau GND.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bahaya pin CMOS mengambang (floating input) yang masuk ke wilayah linear dan menarik arus besar</li>
    <li>Aturan mengikat pin tidak terpakai ke VCC atau GND</li>
    <li>Pencegahan ESD</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Floating input adalah pin masukan CMOS tak terhubung yang dapat berada di daerah linear dan menarik arus bocor besar; seluruh pin tak terpakai wajib diikat ke VCC atau GND.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada keluarga CMOS (74HC/74HCT), seluruh pin masukan yang tidak dipakai—seperti pin preset A–D yang tak digunakan, pin /CLR, atau pin SER pada tahap awal—tidak boleh dibiarkan mengambang. Masukan mengambang dapat menangkap derau, berosilasi di tengah tegangan ambang, memicu panas berlebih, dan merusak keandalan logika. Rujukan: (Texas Instruments, 2003; Texas Instruments, 2021; Texas Instruments, 2015).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Identifikasi seluruh pin masukan pada SN74HC161 dan SN74HC595 yang harus diikat ke VCC atau GND apabila hanya dipakai sebagai pencacah naik sederhana atau buffer tunggal.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada praktik dasar perakitan dan keamanan komponen semikonduktor.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup pertimbangan kelistrikan sebelum memasuki debugging dan pengujian pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan pin /CLR atau /OE mengambang saat menguji rangkaian di breadboard lalu menyimpulkan IC rusak karena keluaran tidak stabil.</p>
  </details>
  <details>
  <summary><h3>E. Pengaruh Kapasitansi Beban terhadap Waktu Naik/Turun dan Tunda</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan secara teknis dan menerapkan kurva tunda propagasi terhadap CL (15 pF vs 50 pF vs kabel panjang), serta degradasi tepi clock lambat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kurva tunda propagasi terhadap CL (15 pF vs 50 pF vs kabel panjang)</li>
    <li>Degradasi tepi clock lambat</li>
    <li>Batasan panjang kabel untuk clock dan jalur data serial</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kapasitansi beban C_L (pF) memperlambat waktu naik t_r dan turun t_f. Laju tepi masukan (Δt/Δv) harus tetap lebih cepat dari batas maksimum datasheet (sekitar 500 ns pada 4,5 V).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Menambah kabel panjang atau banyak gerbang hilir meningkatkan kapasitansi beban CL sehingga memperlambat waktu naik (tr) dan turun (tf) sinyal. Tepi clock yang terlalu lambat (melebihi batas Δt/Δv datasheet, misalnya sekitar 500 ns pada 4,5 V untuk 74HC) dapat menyebabkan pemicuan ganda palsu pada flip-flop internal. Rujukan: (Texas Instruments, 2003; Texas Instruments, 2021; Texas Instruments, 2015).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jelaskan mengapa menyambungkan jalur SRCLK melalui kabel pita sepanjang 1 meter membutuhkan resistor terminasi seri kecil (22–47 Ω) dan buffer Schmitt trigger di sisi penerima.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan terbatas pada integritas sinyal frekuensi menengah (≤ 25 MHz).</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan sumber error klasik yang kerap luput dalam simulasi logika ideal.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai sinyal osilator bertepi landai atau kabel jumper kusut sepanjang puluhan sentimeter pada pengujian frekuensi MHz.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Pemecahan Masalah, Pengujian, dan Debugging Rangkaian</h2></summary>
<p><strong>Catatan:</strong> Memberikan panduan sistematis mendiagnosis gangguan umum pada counter dan shift register menggunakan multimeter, logic probe, osiloskop, dan logic analyzer.</p>
  <details>
  <summary><h3>A. Daftar Periksa Kegagalan Paling Umum pada Counter</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendiagnosis dan menangani counter diam di 0000 (/CLR rendah atau ENP/ENT mengambang), serta melompat acak (tombol bounce atau decoupling hilang).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Counter diam di 0000 (/CLR rendah atau ENP/ENT mengambang)</li>
    <li>Melompat acak (tombol bounce atau decoupling hilang)</li>
    <li>Hanya 1 bit bergerak (QA→B terputus pada LS93)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Alur diagnosis pencacah memeriksa berurutan tegangan VCC, level aktif-rendah (/CLR, /LOAD), pin enable (ENP/ENT), jembatan internal (QA→B pada LS93), dan pulsa clock bersih.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Mayoritas kegagalan perakitan pencacah di laboratorium bersumber dari lima hal sederhana: (1) pin kontrol aktif-rendah (/CLR atau /LOAD) tertahan LOW, (2) pin enable (ENP/ENT) lupa diikat HIGH, (3) kabel jembatan internal (seperti QA → B pada SN74LS93A) terlewat, (4) pantulan kontak tombol tanpa debounce, atau (5) catu daya tidak dilengkapi kapasitor decoupling. Rujukan: (Texas Instruments, 2021; Texas Instruments, 2015; Mano &amp; Ciletti, 2018).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika pencacah SN74HC161 tetap diam di 0000 walaupun clock 1 Hz sudah masuk, periksa tegangan pin /CLR, ENP, dan ENT: bila salah satu terbaca 0,1 V (LOW), penyebabnya langsung terisolasi pada jalur kontrol tersebut. Latihan: Buat alur diagnosis cepat 4 langkah (decision tree) ketika sebuah pencacah SN74HC161 tetap menampilkan 0000 meskipun pulsa clock terus diberikan.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada kegagalan fungsional dasar yang sering terjadi saat prototipe.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan seluruh pengetahuan pinout dan timing dari Bab 1–17 menjadi prosedur diagnostik nyata.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung mencurigai dan mengganti IC baru sebelum memeriksa tegangan VCC, pin /CLR, dan sinyal clock di pin fisik IC.</p>
  </details>
  <details>
  <summary><h3>B. Daftar Periksa Kegagalan Paling Umum pada Shift Register</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendiagnosis dan menangani tampilan LED acak saat idle (RCLK belum dipicu atau /OE mengambang), serta data bergeser satu bit (timing baca QH SN74HC165).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tampilan LED acak saat idle (RCLK belum dipicu atau /OE mengambang)</li>
    <li>Data bergeser satu bit (timing baca QH SN74HC165)</li>
    <li>Kaskade berhenti di IC ke-2 (QH vs QH')</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Alur diagnosis shift register memverifikasi sambungan QH' (bukan QH) saat kaskade 595, pulsa latch RCLK, urutan baca bit pertama QH pada 165, serta urutan MSB/LSB-first.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada shift register, kesalahan paling sering meliputi tertukarnya keluaran QH dan QH' saat mengkaskade SN74HC595, lupa memberi pulsa RCLK setelah menggeser 8 bit, serta pembacaan bit pertama sebelum atau sesudah tepi naik CLK yang salah pada SN74HC165. Gejala data yang hilang separuh biasanya menandakan masalah konektivitas atau clock skew. Rujukan: (Texas Instruments, 2021; Texas Instruments, 2015; Mano &amp; Ciletti, 2018).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada rantai 2× SN74HC595, bila LED di IC ke-1 normal tetapi LED di IC ke-2 acak, periksa apakah jalur kaskade berasal dari QH' (pin 9, benar) atau QH (pin 7, salah karena melewati latch). Latihan: Diagnosis kasus berikut: dua SN74HC595 dikaskade, IC pertama menampilkan byte kedua dengan benar, tetapi IC kedua selalu menampilkan data terlambat satu pembaruan.</p>
  <h4>Batas Cakupan</h4>
  <p>Menyertakan contoh gejala spesifik untuk IC 595 dan 165.</p>
  <h4>Keterkaitan</h4>
  <p>Mengurangi waktu troubleshooting pada proyek ekspansi I/O.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengirim data dalam urutan bit terbalik tanpa memeriksa apakah perangkat penerima mengharapkan MSB-first atau LSB-first.</p>
  </details>
  <details>
  <summary><h3>C. Teknik Pengukuran dengan Logic Analyzer dan Osiloskop</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan secara teknis dan menerapkan pemasangan kanal CLK, SER/DATA, RCLK/LOAD, dan QA–QD, serta pengaturan mode pemicu (trigger edge).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemasangan kanal CLK, SER/DATA, RCLK/LOAD, dan QA–QD</li>
    <li>Pengaturan mode pemicu (trigger edge)</li>
    <li>Perbedaan tampilan digital logic analyzer versus analog osiloskop</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Logic analyzer memverifikasi urutan bit digital multi-kanal, sedangkan osiloskop analog diperlukan untuk memeriksa bentuk gelombang fisik, glitch sempit, ringing, dan level tegangan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Logic analyzer ideal untuk memverifikasi urutan bit biner, urutan keadaan pencacah, dan sinkronisasi sinyal kendali multi-kanal secara bersamaan. Namun, osiloskop analog tetap wajib digunakan ketika mencurigai masalah fisik seperti glitch sangat sempit, pantulan sinyal (ringing), tepi clock lambat, atau level tegangan logika yang tanggung. Rujukan: (Texas Instruments, 2021; Texas Instruments, 2015; Mano &amp; Ciletti, 2018).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat mengukur keluaran Q pada ripple counter 4-bit menggunakan logic analyzer 100 MS/s (resolusi 10 ns), tunda transisi 0111 → 1000 sebesar 48 ns terlihat jelas sebagai 4 langkah pergeseran bertingkat. Latihan: Susun pengaturan trigger osiloskop untuk menangkap momen glitch saat ripple counter 4-bit beralih dari 0111 ke 1000.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penggunaan protokol dekoder tingkat lanjut pada logic analyzer USB.</p>
  <h4>Keterkaitan</h4>
  <p>Memberikan metode verifikasi terukur atas seluruh teori glitch dan tunda di Bab 4 dan Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengandalkan logic analyzer saja untuk melacak masalah derau tegangan atau ringing yang tidak tampak sebagai gelombang analog.</p>
  </details>
  <details>
  <summary><h3>D. Metode Isolasi Bertahap (Divide and Conquer)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan metode divide-and-conquer untuk mengisolasi gangguan rangkaian multi-IC dengan memutus beban eksternal dan menguji tiap tahap pada clock 1 Hz.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Memutus beban eksternal (LED/relai) untuk memisahkan masalah arus</li>
    <li>Menguji satu IC terlebih dahulu sebelum kaskade</li>
    <li>Menyuntikkan clock manual lambat 1 Hz</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Strategi divide-and-conquer menguji setiap IC secara terpisah dengan clock langkah-tunggal lambat (1 Hz ter-debounce) tanpa beban besar sebelum disatukan dalam kaskade.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Saat sistem multi-IC gagal, pendekatan paling efektif adalah menyederhanakan rangkaian: turunkan frekuensi clock ke mode langkah-tunggal (single-step 1 Hz ter-debounce), lepaskan beban arus besar, dan uji setiap IC secara terpisah dengan memeriksa kebenaran pin masukan langsung di kaki paket (bukan di ujung kabel). Rujukan: (Texas Instruments, 2021; Texas Instruments, 2015; Mano &amp; Ciletti, 2018).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika panel 16-LED tidak menyala, putus beban LED terlebih dahulu lalu ukur arus VCC: jika arus diam turun dari 180 mA menjadi <1 mA, masalah ada pada hubung singkat di sisi beban, bukan di IC register. Latihan: Tuliskan skenario pengujian langkah-demi-langkah untuk melokalisasi apakah kerusakan berada pada mikrokontroler pengirim, kabel clock, atau IC SN74HC595 kedua.</p>
  <h4>Batas Cakupan</h4>
  <p>Merupakan metodologi praktis pengujian perangkat keras digital.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan disiplin verifikasi sebelum merakit proyek terintegrasi di Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba mendebug kaskade 4 IC sekaligus pada frekuensi 10 MHz tanpa pernah menguji tahap pertama pada kecepatan lambat.</p>
  </details>
  <details>
  <summary><h3>E. Simulasi Logika Digital Sebelum Perakitan Fisik</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan secara teknis dan menerapkan penggunaan simulator skematik gratis (seperti Logisim-evolution atau Falstad), serta keterbatasan simulator ideal (tidak memodelkan ground bounce dan tunda kawat).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggunaan simulator skematik gratis (seperti Logisim-evolution atau Falstad)</li>
    <li>Keterbatasan simulator ideal (tidak memodelkan ground bounce dan tunda kawat)</li>
    <li>Validasi tabel kebenaran</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Simulator logika digital memvalidasi persamaan dan tabel kebenaran secara cepat, tetapi tidak memodelkan tunda parasitik PCB, ground bounce, atau batas arus VCC/GND.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Simulasi logika digital sangat efisien untuk memverifikasi persamaan eksitasi, urutan cacahan, sambungan kaskade, dan dekoding sebelum komponen disolder. Meskipun demikian, perancang harus sadar bahwa sebagian besar simulator tingkat dasar mengabaikan waktu tunda aktual, kapasitansi parasitik, dan arus batas catu daya. Rujukan: (Texas Instruments, 2021; Texas Instruments, 2015; Mano &amp; Ciletti, 2018).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada simulasi logika SN74HC161 dengan clock ideal 50 MHz, rangkaian tampak lulus di simulator; namun perhitungan timing nyata (t_pd = 14 ns + gerbang eksternal) menunjukkan margin setup kritis yang wajib diuji di perangkat keras. Latihan: Daftar tiga jenis bug yang dapat ditemukan secara cepat di simulator logika dan tiga jenis bug fisik yang hanya terlihat di rangkaian perangkat keras nyata.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menyajikan tutorial antarmuka perangkat lunak simulator tertentu secara panjang lebar.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi alur kerja pengembangan: desain teori → simulasi → uji prototipe fisik.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap rangkaian yang lulus simulasi ideal pasti langsung bekerja sempurna pada PCB berkecepatan tinggi tanpa decoupling.</p>
  </details>
  <details>
  <summary><h3>F. Dokumentasi Prototipe dan Pengujian Keberterimaan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendiagnosis dan menangani pencatatan hasil uji transisi batas (0↔9, 0↔15, 0↔255), serta penyimpanan tabel tegangan terukur.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pencatatan hasil uji transisi batas (0↔9, 0↔15, 0↔255)</li>
    <li>Penyimpanan tabel tegangan terukur</li>
    <li>Lembar verifikasi sebelum pindah ke fase PCB akhir</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pengujian keberterimaan (acceptance test) mencakup uji transisi batas penuh (0↔9, 0↔15, 0↔255), arus diam terukur, serta uji tegangan minimum operasi (4,5 V).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dokumentasi pengujian sederhana yang mencakup nilai arus diam terukur, hasil uji seluruh transisi batas, lebar pulsa clock minimum, dan bukti foto gelombang transisi kritis mempercepat audit kualitas dan memudahkan pemeliharaan jangka panjang oleh anggota tim lain. Rujukan: (Texas Instruments, 2021; Texas Instruments, 2015; Mano &amp; Ciletti, 2018).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Format log uji keberterimaan minimum memuat: VCC = 5,02 V, I_CC diam = 42 µA (<80 µA batas TI), lebar pulsa clock min = 20 ns, dan status transisi batas 0111 → 1000 = LULUS. Latihan: Susun format checklist pengujian keberterimaan 6 baris untuk sebuah modul papan ekspansi 16-input (2× SN74HC165) dan 16-output (2× SN74HC595).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sertifikasi kepatuhan EMC/EMI formal industri.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan standar verifikasi untuk studi kasus akhir Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewatkan pengujian transisi batas suhu atau tegangan catu minimum (4,5 V) sehingga sistem gagal saat dipakai dengan baterai lemah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Studi Kasus Integrasi: Sistem Penghitung dan Ekspansi I/O Lengkap</h2></summary>
<p><strong>Catatan:</strong> Mengintegrasikan pencacah sinkron, pencacah BCD, SIPO, dan PISO dalam dua proyek rekayasa utuh dari spesifikasi sampai verifikasi.</p>
  <details>
  <summary><h3>A. Proyek 1: Pencacah Produksi 4-Digit (0000–9999) Berbasis SN74HC160</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang dan menguji arsitektur sensor optik ter-debounce + 4× SN74HC160 sinkron, serta penggerak tampilan 7-segmen via 4× SN74HC595 atau decoder BCD.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arsitektur sensor optik ter-debounce + 4× SN74HC160 sinkron</li>
    <li>Penggerak tampilan 7-segmen via 4× SN74HC595 atau decoder BCD</li>
    <li>Tombol RESET dan HOLD (pause)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Proyek penghitung produksi 4-digit (0000–9999) menggabungkan sensor fotoelektrik, Schmitt trigger 74HC14, 4× SN74HC160 sinkron, dan jalur kendali PAUSE via ENP serta RESET via /CLR.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sistem penghitung produksi ini menggabungkan sensor fotoelektrik di ban berjalan (dikondisikan lewat Schmitt trigger 74HC14) menuju kaskade 4 digit BCD sinkron SN74HC160. Tombol PAUSE mengendalikan jalur enable global ENP tanpa memutus clock, sedangkan tombol RESET menarik jalur /CLR bersama ke LOW. Rujukan: (Texas Instruments, 2003; Texas Instruments, 2021; Texas Instruments, 2015). (Rujukan Schmitt-trigger: TI SCLS085L, 2025).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung jumlah siklus dan nilai sinyal RCO keempat IC tepat ketika jumlah produk bertambah dari 0099 menjadi 0100 dan dari 0999 menjadi 1000.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sirkuit catu daya AC-ke-DC 220 V yang menjadi domain Elektronika Daya.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan Bab 6, 8, 10, dan 12 dalam satu sistem industri mini.</p>
  <h4>Kesalahan umum</h4>
  <p>Memutus sinyal clock menggunakan sakelar mekanis untuk fitur PAUSE yang justru menyuntikkan pulsa palsu ke pencacah.</p>
  </details>
  <details>
  <summary><h3>B. Proyek 2: Panel Kontrol 16-Input dan 16-Output Hanya dengan 4 Pin MCU</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang dan menguji pasangan 2× SN74HC165 (membaca 16 sakelar/sensor) dan 2× SN74HC595 (menggerakkan 16 indikator LED), serta berbagi jalur clock SPI.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pasangan 2× SN74HC165 (membaca 16 sakelar/sensor) dan 2× SN74HC595 (menggerakkan 16 indikator LED)</li>
    <li>Berbagi jalur clock SPI</li>
    <li>Manajemen SH//LD dan RCLK</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Panel ekspansi 16-input/16-output memasangkan 2× SN74HC165 dan 2× SN74HC595 dengan bus clock SPI bersama dan isolasi sinyal SH//LD serta RCLK (anggaran arus 64 mA untuk 16 LED @ 4 mA).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dengan membagi jalur clock (SRCLK/CLK) secara paralel ke kedua rantai kaskade, sebuah mikrokontroler kecil hanya membutuhkan 4 atau 5 pin I/O untuk memantau 16 masukan digital (melalui 2× SN74HC165) sekaligus mengendalikan 16 keluaran LED (melalui 2× SN74HC595) secara serentak tanpa kedipan tampilan. Rujukan: (Texas Instruments, 2003; Texas Instruments, 2021; Texas Instruments, 2015).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung anggaran arus total pada rel 5 V bila seluruh 16 LED menyala serentak pada arus 4 mA per LED (32 mA per IC SN74HC595 (8 × 4 mA, di bawah batas absolut ±70 mA per paket), dengan total beban rel 5 V sebesar 64 mA + arus diam seluruh IC) dan verifikasi keamanan terhadap batas ±70 mA per IC SN74HC595.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada skematik koneksi dan anggaran arus/timing perangkat keras.</p>
  <h4>Keterkaitan</h4>
  <p>Memadukan pengetahuan Bab 12, 13, dan 17 ke dalam desain antarmuka mikrokontroler yang sangat populer.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan isolasi jalur data masukan (QH 165) dan keluaran (SER 595) sehingga terjadi tabrakan logika.</p>
  </details>
  <details>
  <summary><h3>C. Verifikasi Waktu Eksekusi dan Anggaran Margin Timing</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung dan memvalidasi perhitungan frekuensi transfer SPI maksimum untuk rantai 595/165, serta pemeriksaan jalur kritis tpd pada SN74HC160 4-digit.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perhitungan frekuensi transfer SPI maksimum untuk rantai 595/165</li>
    <li>Pemeriksaan jalur kritis tpd pada SN74HC160 4-digit</li>
    <li>Margin suhu operasi 0–70 °C</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Margin timing sistem dihitung ujung ke ujung: pada transfer SPI, T_clk,min ≥ t_pd(CLK→QH) + t_wire + t_setup(MCU) dalam satuan ns.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi sistem utuh mewajibkan perhitungan jalur kritis dari ujung ke ujung: pada proyek 4-digit, tunda antar-digit ditambah setup ENP/ENT menentukan batas laju produk per detik; pada panel I/O, laju clock SPI dibatasi oleh tpd terburuk SN74HC165 dan waktu setup input MCU. Rujukan: (Texas Instruments, 2003; Texas Instruments, 2021; Texas Instruments, 2015).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tentukan frekuensi clock SPI maksimum yang aman bila tpd(CLK→QH) SN74HC165 adalah 35 ns, tunda kabel 5 ns, dan t_setup input MCU adalah 15 ns (T_min = 55 ns → f_max ≤ 18,1 MHz; pilih 4 MHz untuk margin lebar).</p>
  <h4>Batas Cakupan</h4>
  <p>Angka timing ilustrasi memakai margin konservatif di atas nilai tipikal.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan penerapan disiplin timing dari Bab 4, 5, dan 6 pada proyek nyata.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengatur clock SPI ke kecepatan tertinggi mikrokontroler (misalnya 30 MHz) tanpa memeriksa batas tpd IC shift register.</p>
  </details>
  <details>
  <summary><h3>D. Evaluasi Tata Letak PCB dan Proteksi Lingkungan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan dan memetakan penempatan kapasitor decoupling 100 nF di tiap IC, serta pemisahan jalur arus tinggi LED dari jalur clock sensitif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penempatan kapasitor decoupling 100 nF di tiap IC</li>
    <li>Pemisahan jalur arus tinggi LED dari jalur clock sensitif</li>
    <li>Proteksi ESD pada konektor sakelar eksternal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tata letak PCB yang bersih menempatkan kapasitor decoupling 100 nF sedekat mungkin ke setiap IC, memisahkan jalur arus LED dari jalur clock, dan menambah proteksi ESD pada konektor luar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Keberhasilan kedua proyek di lingkungan kerja nyata sangat bergantung pada kebersihan tata letak: kapasitor keramik 100 nF dipasang sedekat mungkin di setiap IC, jalur clock diarahkan pendek dan terhindar dari lilitan atau beban arus switching, serta setiap kabel sakelar luar dilengkapi resistor seri dan dioda penjepit ESD. Rujukan: (Texas Instruments, 2003; Texas Instruments, 2021; Texas Instruments, 2015).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Periksa rancangan penempatan komponen untuk panel 4 IC dan tunjukkan 3 perbaikan tata letak guna meminimalkan ground bounce.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas prinsip tata letak umum tingkat blok tanpa panduan software EDA spesifik.</p>
  <h4>Keterkaitan</h4>
  <p>Mengoperasionalkan rekomendasi Bab 17 pada proyek siap produksi.</p>
  <h4>Kesalahan umum</h4>
  <p>Meletakkan jalur arus besar driver LED tepat bersebelahan sejajar dengan jalur clock SN74HC160 sepanjang belasan sentimeter.</p>
  </details>
  <details>
  <summary><h3>E. Rencana Pengujian Terpadu dari Modul ke Sistem Penuh</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun dan menjalankan rencana pengujian terpadu empat tahap, mulai dari verifikasi rel daya tanpa IC hingga uji integrasi pola penuh 0000–9999 dan 0x0000–0xFFFF.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tahap 1: uji catu daya tanpa IC</li>
    <li>Tahap 2: uji rantai input 165</li>
    <li>Tahap 3: uji rantai output 595</li>
    <li>Tahap 4: uji integrasi loop-back dan transisi batas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rencana uji bertahap memverifikasi (1) rel daya tanpa IC, (2) rantai input 165, (3) rantai output 595, dan (4) uji ketahanan pola penuh 0x0000–0xFFFF serta 0000–9999.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pengujian bertahap mencegah kerusakan komponen dan mempercepat penemuan bug: selalu pastikan tegangan suplai 5,0 V ±5% tanpa beban sebelum memasang IC, uji tiap subsistem secara mandiri, baru kemudian jalankan uji ketahanan penuh (misalnya menyalakan seluruh pola 0x0000 hingga 0xFFFF dan mencacah penuh 0000–9999). Rujukan: (Texas Instruments, 2003; Texas Instruments, 2021; Texas Instruments, 2015).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tuliskan 5 kasus uji terukur (input, keluaran diharapkan, toleransi) untuk memvalidasi Proyek 1 sebelum diserahkan ke pengguna akhir.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada pengujian fungsional prototipe rekayasa.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup penerapan praktis sebelum sintesis akhir dan arah belajar pada Bab 20.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menyalakan seluruh papan terakit penuh tanpa pernah memeriksa hubung singkat rel daya terlebih dahulu.</p>
  </details>
</details>

<details>
<summary><h2>Bab 20: Ringkasan Arsitektur, Glosarium Notasi, dan Peta Belajar Lanjutan</h2></summary>
<p><strong>Catatan:</strong> Merangkum prinsip kunci seluruh buku, glosarium istilah baku, serta peta lanjutan menuju multiplexer dan desain IC digital.</p>
  <details>
  <summary><h3>A. Matriks Keputusan Cepat: Counter dan Shift Register</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan dan memetakan pemetaan masalah nyata ke solusi IC/arsitektur optimal: ripple biner, sinkron biner, up/down, BCD, SISO, SIPO, PISO, PIPO, universal, Ring, dan Johnson.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemetaan masalah nyata ke solusi IC/arsitektur optimal: ripple biner, sinkron biner, up/down, BCD, SISO, SIPO, PISO, PIPO, universal, Ring, dan Johnson</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Matriks keputusan memetakan tiga kriteria (cacah vs geser, sinkron vs ripple, serial vs paralel) langsung ke arsitektur dan nomor seri IC 74HC paling tepat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Satu lembar matriks keputusan meringkas seluruh isi buku sehingga perancang dapat menentukan arsitektur hanya dalam tiga pertanyaan: (1) apakah rangkaian mencacah urutan numerik atau menggeser data; (2) apakah dibutuhkan operasi serentak bebas glitch; dan (3) apakah antarmuka berupa serial, paralel, atau keduanya. Rujukan: (Mano &amp; Ciletti, 2018; Harris &amp; Harris, 2007; IEEE Std 91/91a-1984).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk membaca 24 sakelar paralel dengan pin mikrokontroler minimum, matriks keputusan mengarahkan pemilihan ke 3× SN74HC165 (PISO) yang hanya memakai 4 pin I/O. Latihan: Gunakan matriks keputusan untuk mencocokkan 6 kebutuhan desain baru dengan tipe rangkaian dan nomor seri IC 74HC yang paling sesuai.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya merangkum blok yang dibahas dalam cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi rujukan cepat pasca-baca bagi praktisi dan mahasiswa.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih arsitektur kompleks (seperti universal shift register) ketika kebutuhan sebenarnya cukup diatasi oleh SN74HC595 sederhana.</p>
  </details>
  <details>
  <summary><h3>B. Tabel Perbandingan Spesifikasi Kunci IC Rujukan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan dan memetakan rangkuman komparatif SN74LS93A, SN74LS90A, SN74HC160/161, SN74HC191/193, SN74HC595, SN74HC165, SN74HC574, dan SN74HC194 (tegangan, lebar bit, mode reset, fitur khas).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rangkuman komparatif SN74LS93A, SN74LS90A, SN74HC160/161, SN74HC191/193, SN74HC595, SN74HC165, SN74HC574, dan SN74HC194 (tegangan, lebar bit, mode reset, fitur khas)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tabel spesifikasi rujukan merangkum rentang VCC, lebar bit, mode reset (/CLR asinkron vs sinkron), dan fitur khas dari delapan keluarga IC utama yang dibahas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Menyimpan satu tabel perbandingan terpadu menghindarkan kekeliruan antar-keluarga yang mirip (seperti tertukarnya reset asinkron pada 161 dengan sinkron pada 163, atau perbedaan 74HC dan 74LS pada tegangan kerja dan arus diam). Rujukan: (Mano &amp; Ciletti, 2018; Harris &amp; Harris, 2007; IEEE Std 91/91a-1984).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Perbandingan cepat konsumsi arus statis: SN74HC161/595/165 memiliki I_CC maks 80 µA (CMOS), sedangkan SN74LS90A/93A (TTL Schottky daya rendah) menarik arus diam belasan mA (~100–200× lebih besar). Latihan: Pilih pasangan IC yang paling tepat dari tabel rujukan untuk membangun sistem hemat daya 3,3 V yang memuat 1 pencacah biner 4-bit dan 1 ekspander output 8-bit.</p>
  <h4>Batas Cakupan</h4>
  <p>Catatan: angka rujukan lengkap selalu diverifikasi kembali pada revisi datasheet terbaru dari pabrikan terkait.</p>
  <h4>Keterkaitan</h4>
  <p>Mengikat seluruh studi IC dari Bab 3 hingga Bab 19 dalam satu referensi ringkas.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur seri 74LS (5 V saja) ke dalam sistem 3,3 V hanya karena nomor akhir IC sama.</p>
  </details>
  <details>
  <summary><h3>C. Glosarium Istilah Teknis dan Simbol Baku</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menelusuri definisi dan simbol baku counter serta shift register agar konsisten saat membaca skematik maupun datasheet IC logika.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi ringkas: asynchronous/ripple, synchronous, rollover, underflow, carry/borrow, RCO, ENP/ENT, glitch, strobe, duty cycle, tri-state (Hi-Z), bus contention, decoupling, ground bounce</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Glosarium teknis membakukan istilah kunci seperti rollover, underflow, RCO, glitch, strobe, tri-state (Hi-Z), bus contention, decoupling, dan ground bounce.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Konsistensi terminologi memastikan dokumentasi skematik dan komunikasi lintas insinyur bebas salah tafsir. Istilah aktif-rendah selalu ditandai prefiks / atau garis atas (misalnya /CLR, /LOAD, /OE), dan perbedaan antara shift register dan storage/latch register ditegaskan secara konsisten. Rujukan: (Mano &amp; Ciletti, 2018; Harris &amp; Harris, 2007; IEEE Std 91/91a-1984).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Notasi active-low /LOAD (atau SH//LD) selalu berarti fungsi aktif ketika tegangan berada pada logika LOW (0 V), dan non-aktif saat logika HIGH (VCC). Latihan: Uji pemahaman dengan menjelaskan kembali perbedaan antara rollover vs overflow, serta perbedaan antara pin QH dan QH' tanpa melihat kembali bab sebelumnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Daftar istilah dibatasi pada konsep yang digunakan aktif dalam buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga standar bahasa Indonesia teknis baku di sepanjang seri buku Elektronika Digital.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan istilah latch dan flip-flop secara bergantian tanpa membedakan pemicu level versus pemicu tepi.</p>
  </details>
  <details>
  <summary><h3>D. Peta Batas Cakupan dan Jalur Belajar Berikutnya</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan secara teknis dan menerapkan pengingat bahwa counter modulus-N custom tidak dibahas di sini (kandidat buku baru), serta tautan ke buku Multiplexer dan Demultiplexer (Buku 30).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengingat bahwa counter modulus-N custom tidak dibahas di sini (kandidat buku baru)</li>
    <li>Tautan ke buku Multiplexer dan Demultiplexer (Buku 30)</li>
    <li>Transisi ke HDL/FPGA (rumpun Desain IC Digital)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas cakupan buku ini mengecualikan counter modulus-N custom; materi lanjutan mengarah ke buku Multiplexer dan Demultiplexer serta rumpun Desain IC Digital, VLSI, dan FPGA.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Setelah menguasai counter standar (biner, up/down, BCD) dan empat topologi shift register, langkah alami berikutnya dalam rumpun Elektronika Digital dan Sistem Logika adalah mempelajari perutean data melalui Multiplexer dan Demultiplexer. Untuk perancangan pencacah modulus-N custom atau logika jutaan gerbang, pembaca diarahkan ke literatur desain FSM dan FPGA/Verilog. Rujukan: (Mano &amp; Ciletti, 2018; Harris &amp; Harris, 2007; IEEE Std 91/91a-1984).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk merancang pencacah modulus-N custom (misalnya mod-13 atau mod-7) atau FSM kompleks, lanjutkan ke buku lanjutan perancangan FSM dan VHDL/Verilog di rumpun yang sama. Latihan: Rancang peta belajar 3 tahap dari materi buku ini menuju proyek sistem digital lengkap berbasis FPGA sederhana.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memuat materi pengantar HDL atau perancangan modulus-N bebas.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambungkan estafet keilmuan langsung ke buku berikutnya (Multiplexer dan Demultiplexer: Data Selection).</p>
  <h4>Kesalahan umum</h4>
  <p>Melompat langsung ke perancangan FPGA kompleks sebelum memahami perbedaan waktu tunda ripple versus sinkron di tingkat gerbang.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Sumber Primer Terverifikasi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi dan merujuk secara tepat daftar lengkap buku teks klasik (Mano &amp; Ciletti 2018; Harris &amp; Harris 2007), seluruh 8 datasheet resmi Texas Instruments (SCLS297D, SCLS041J, SCLS116H, SDLS072 Rev. A, SCLS121D, SCLS148H, D2684, dan SCLS085L), serta standar simbol IEEE Std 91/91a-1984.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Buku teks klasik: Mano &amp; Ciletti (2018), Digital Design, ed. 6; Harris &amp; Harris (2007), Digital Design and Computer Architecture</li>
    <li>Datasheet TI pencacah: SN74HC161 (SCLS297D, 2003), SN74LS90A/93A (SDLS072 Rev. A, 1988), SN74HC191 (SCLS121D, 2003)</li>
    <li>Datasheet TI shift register &amp; register: SN74HC595 (SCLS041J, 2021), SN74HC165 (SCLS116H, 2015), SN74HC574 (SCLS148H, 2022), SN74HC194 (D2684, 1989)</li>
    <li>Datasheet TI pengkondisi sinyal: SN74HC14 Hex Schmitt-Trigger Inverter (SCLS085L, 2025)</li>
    <li>Standar simbol grafis dan notasi ketergantungan: IEEE Std 91/91a-1984</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sumber primer terverifikasi mencakup Mano &amp; Ciletti (2018), Harris &amp; Harris (2007), 8 datasheet resmi Texas Instruments (SCLS297D, SCLS041J, SCLS116H, SDLS072 Rev. A, SCLS121D, SCLS148H, D2684, SCLS085L), serta standar IEEE Std 91/91a-1984.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Seluruh prinsip fungsional, persamaan keadaan, konvensi simbol, dan spesifikasi kelistrikan kunci dalam buku ini berakar pada sumber primer pabrikan dan literatur standar akademik. Pembaca dianjurkan mengunduh revisi terbaru datasheet resmi sebelum menyelesaikan perancangan PCB komersial. Rujukan: (Mano &amp; Ciletti, 2018; Harris &amp; Harris, 2007; IEEE Std 91/91a-1984).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk verifikasi batas arus total VCC/GND SN74HC595 (±70 mA), kutip langsung Texas Instruments SCLS041J (Rev. J, October 2021), bagian Absolute Maximum Ratings, halaman 4. Latihan: Cari satu datasheet tambahan (misalnya SN74HC163 atau SN74HC193) dari situs resmi pabrikan dan bandingkan format tabel Function Table serta Switching Characteristics terhadap SN74HC161.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mencantumkan sumber yang relevan dan telah terverifikasi pada isi buku.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Blueprint Buku 29 dengan ketertelusuran sumber primer yang transparan.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengutip blog anonim atau ringkasan pihak ketiga untuk menentukan nilai tegangan absolut maksimum dan waktu setup IC.</p>
  </details>
</details>
