<h1>Antarmuka Periferal: GPIO, Timer, PWM, dan ADC/DAC</h1>
<h2>Daftar Bab Buku 61</h2>
<p><strong>Batas Cakupan:</strong> Buku 61 membahas perancangan dan pemrograman antarmuka periferal tingkat register dan konsep perangkat keras pada mikrokontroler: GPIO (push-pull, open-drain, pull-up/pull-down, debounce, dan interupsi EXTI), timer/counter (prescaler, ARR, overflow, output compare, input capture), modulasi lebar pulsa (PWM untuk LED, servo, dan motor DC/BLDC), konverter analog-ke-digital (ADC: resolusi, Nyquist, waktu akuisisi, mode kontinu, DMA), serta konverter digital-ke-analog (DAC: R-2R, string resistor, dan filter rekonstruksi). Tidak membahas protokol komunikasi serial UART/SPI/I2C (Buku 62), arsitektur CPU dan peta memori inti (Buku 59-60), atau RTOS dan penjadwalan task (Buku 63).</p>
<h3>Daftar Rujukan Utama</h3>
<ol>
  <li>White, E. (2024). *Making Embedded Systems: Design Patterns for Great Software* (ed. ke-2). O'Reilly Media. ISBN `978-1-098-15154-6`. https://www.oreilly.com/library/view/making-embedded-systems/9781098151539/</li>
  <li>Valvano, J. W. (2011). *Embedded Systems: Real-Time Interfacing to ARM Cortex-M Microcontrollers*. CreateSpace. ISBN `978-1-4635-9015-4`. https://users.ece.utexas.edu/~valvano/arm/outline.htm</li>
  <li>STMicroelectronics (2026). *RM0090 Rev 23: Reference Manual STM32F405/415, STM32F407/417, STM32F427/437 and STM32F429/439*. https://www.st.com/resource/en/reference_manual/rm0090-stm32f405415-stm32f407417-stm32f427437-and-stm32f429439-advanced-armbased-32bit-mcus-stmicroelectronics.pdf</li>
</ol>
<details><summary><h2>Bab 1: Peta Antarmuka Periferal dan Arsitektur Pin Mikrokontroler</h2></summary>
<details><summary><h3>A. Kedudukan periferal dalam sistem tertanam mekatronika</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas kedudukan periferal dalam sistem tertanam mekatronika pada cakupan Bab 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan hubungan antara inti prosesor, bus periferal, pin I/O fisik, sensor, dan aktuator pada sistem kendali mesin.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan ranah logika rendah (3,3 V / 5 V) dari beban daya tinggi</li>
    <li>Peran periferal perangkat keras dalam membebaskan beban CPU</li>
    <li>Alur sinyal lengkap dari sensor analog hingga aktuator daya</li>
    <li>Keterkaitan antara peta register dan konfigurasi pin fisik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Periferal mikrokontroler adalah modul perangkat keras khusus (GPIO, Timer, PWM, ADC, DAC) yang terhubung ke bus internal seperti AHB/APB dan mengendalikan sinyal listrik pada pin chip secara deterministik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi jenis sinyal lapangan (digital biner, pulsa frekuensi, atau analog kontinu). 2. Petakan sinyal ke modul periferal sesuai arah arus dan kecepatan. 3. Pastikan level tegangan berada dalam batas VDD chip.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: motor DC 12 V 2 A dengan encoder kuadratur dan sensor arus shunt membutuhkan 1 kanal PWM (lewat driver H-bridge), 2 kanal timer encoder, dan 1 kanal ADC. Latihan: modul periferal apa yang paling tepat untuk membaca tombol tekan? Jawaban: GPIO input dengan resistor pull-up/pull-down.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain PCB multilayer atau kompatibilitas elektromagnetik lanjutan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi peta jalan bagi Bab 2 hingga Bab 18. Rujukan: White (2024), Bab 1 dan Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghubungkan beban induktif atau motor secara langsung ke pin GPIO tanpa transistor/driver eksternal.</p>
</details>
<details><summary><h3>B. Domain clock periferal dan gating daya</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas domain clock periferal dan gating daya pada cakupan Bab 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami cara mengaktifkan dan membagi sinyal clock ke masing-masing blok periferal sebelum mengakses registernya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep bus clock AHB, APB1, dan APB2 yang berbeda frekuensi</li>
    <li>Clock gating untuk menghemat daya pada periferal tidak terpakai</li>
    <li>Dampak kegagalan mengaktifkan clock terhadap pembacaan register</li>
    <li>Hubungan prescaler timer dengan frekuensi clock bus</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Clock gating adalah mekanisme memutus sinyal clock ke modul periferal yang tidak digunakan sehingga transistor internal tidak mengalami perpindahan logika dan konsumsi daya dinamis berkurang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Daya dinamis memenuhi $P_{\text{din}} = C_{\text{eff}} V_{\text{DD}}^2 f$. Langkah kerja: 1. Aktifkan bit clock periferal pada register RCC. 2. Tunggu minimal 1 siklus bus. 3. Baru tulis register konfigurasi periferal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada bus APB1 berkecepatan 42 MHz, menonaktifkan 1 periferal dengan kapasitansi efektif 10 pF pada $V_{\text{DD}} = 3,3$ V menghemat $P_{\text{din}} = 10\times 10^{-12} \times 3,3^2 \times 42\times 10^6 \approx 4,57$ mW. Latihan: mengapa register GPIO tidak berubah saat ditulis sebelum RCC diaktifkan? Jawaban: karena flip-flop register tidak menerima sinyal clock.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perancangan osilator kristal atau PLL secara mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat bagi konfigurasi GPIO (Bab 2), Timer (Bab 6), dan ADC (Bab 11). Rujukan: STMicroelectronics (2026), Bab 6 (RCC).</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menulis register MODER atau CR1 setelah reset tanpa mengaktifkan bit clock periferal terlebih dahulu.</p>
</details>
<details><summary><h3>C. Multiplexing pin dan Alternate Function (AF)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas multiplexing pin dan Alternate Function (AF) pada cakupan Bab 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengatur satu pin fisik mikrokontroler agar dapat menjalankan fungsi khusus seperti keluaran PWM atau masukan analog.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur sakelar internal di balik satu kaki IC</li>
    <li>Pemilihan mode input, output, alternate function, dan analog</li>
    <li>Penyelesaian konflik pemetaan pin pada kemasan kaki terbatas</li>
    <li>Dokumentasi tabel pinout untuk mencegah tabrakan fungsi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Multiplexing pin (pin muxing) adalah teknik berbagi satu pin fisik IC untuk beberapa modul periferal berbeda yang dipilih lewat bit register mode dan Alternate Function (AF0 hingga AF15).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa tabel Alternate Function pada datasheet chip. 2. Atur register mode pin ke Alternate Function (misal bit `10`). 3. Tulis nomor AF tujuan pada register AFR rendah atau tinggi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada STM32F4, pin PA8 dapat berfungsi sebagai GPIO biasa atau keluaran `TIM1_CH1` pada AF1. Latihan: jika satu pin sudah dipakai sebagai keluaran PWM, bolehkah pin yang sama dipakai bersamaan sebagai masukan ADC? Jawaban: tidak, karena satu pin hanya memilih satu jalur mode aktif pada satu waktu.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemetaan ulang antarmuka bus serial seperti I2C dan SPI (Buku 62).</p>
  <h4>Keterkaitan</h4>
  <p>Mendasari pemilihan pin fisik pada studi kasus Bab 16 dan Bab 17. Rujukan: STMicroelectronics (2026), Bab 8 (GPIO).</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih pin secara acak pada skema tanpa memverifikasi apakah kanal timer atau ADC benar-benar tersedia pada pin tersebut.</p>
</details>
<details><summary><h3>D. Level logika TTL/CMOS dan batas arus listrik pin</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas level logika TTL/CMOS dan batas arus listrik pin pada cakupan Bab 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi kompatibilitas tegangan ambang $V_{\text{IH}}, V_{\text{IL}}$ serta batas arus sink/source per pin dan total paket IC.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan tegangan ambang logika 5 V dan 3,3 V</li>
    <li>Pengertian arus source (mengeluarkan) dan sink (menyerap)</li>
    <li>Batas arus total VCC/GND pada satu paket mikrokontroler</li>
    <li>Risiko kerusakan akibat pin 3,3 V menerima sinyal 5 V</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas $V_{\text{IH}}$ adalah tegangan minimum yang dijamin terbaca sebagai logika 1, sedangkan $V_{\text{IL}}$ adalah tegangan maksimum yang dijamin terbaca sebagai logika 0. Toleransi 5 V (FT) berarti pin tahan tegangan 5 V meskipun catu chip 3,3 V.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk LED dengan tegangan maju $V_F$ dari pin $V_{\text{DD}}$: $R = (V_{\text{DD}} - V_F)/I_{\text{LED}}$. Cek $I_{\text{LED}} \le I_{\text{pin,maks}}$ dan $\sum I_{\text{pin}} \le I_{\text{paket,maks}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: LED merah ($V_F = 2,0$ V) pada pin 3,3 V dengan target arus 6,5 mA membutuhkan $R = (3,3 - 2,0)/0,0065 = 200\,\Omega$ (pakai nilai standar $220\,\Omega$, arus aktual $5,9$ mA). Latihan: jika batas arus 1 pin adalah 20 mA, apakah 8 LED masing-masing 15 mA aman jika batas total port 80 mA? Jawaban: tidak, karena total 120 mA melebihi batas port 80 mA.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perancangan catu daya regulator switching.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar hitungan driver beban pada Bab 4. Rujukan: Valvano (2011), Bab 1 dan Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan arus per pin yang aman secara individu tetapi melampaui batas arus total GND/VDD chip.</p>
</details>
<details><summary><h3>E. Resistor seri, clamp diode, dan proteksi dasar pin I/O</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas resistor seri, clamp diode, dan proteksi dasar pin I/O pada cakupan Bab 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melindungi pin mikrokontroler dari lonjakan tegangan, ESD, dan kesalahan penyambungan kabel di lingkungan industri.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Peran dioda proteksi internal (ESD clamp) terhadap VDD dan VSS</li>
    <li>Fungsi resistor seri pembatas arus saat terjadi overvoltage</li>
    <li>Penggunaan TVS diode atau optokopler untuk lingkungan bising</li>
    <li>Pemilihan kapasitor decoupling dekat pin catu mikrokontroler</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dioda clamp internal membuang tegangan di atas $V_{\text{DD}} + V_d$ ke rel catu positif dan di bawah $V_{\text{SS}} - V_d$ ke ground, tetapi hanya mampu menahan arus kecil (umumnya di bawah 5 mA).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Resistor pembatas arus overvoltage: $R_s \ge (V_{\text{in,maks}} - V_{\text{DD}} - V_d)/I_{\text{clamp,maks}}$ dengan $V_d \approx 0,3$ V (Schottky) atau $0,6$ V (silikon).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika sinyal 5 V masuk ke pin non-FT 3,3 V dengan $V_d = 0,6$ V dan batas arus clamp 2 mA, maka $R_s \ge (5,0 - 3,3 - 0,6)/0,002 = 550\,\Omega$ (aman memakai $1\,\text{k}\Omega$, arus clamp $1,1$ mA). Latihan: mengapa sinyal analog presisi sebaiknya tidak mengandalkan dioda clamp untuk pembatasan rutin? Jawaban: karena arus injeksi mendistorsi referensi ADC pada kanal sebelahnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain filter EMI diferensial untuk lini daya AC.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi proteksi sakelar dan sensor pada Bab 3 dan Bab 12. Rujukan: White (2024), Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira resistor pull-up internal otomatis melindungi pin dari lonjakan tegangan 12 V atau 24 V.</p>
</details>
<details><summary><h3>F. Metodologi verifikasi periferal dengan osiloskop dan logic analyzer</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas metodologi verifikasi periferal dengan osiloskop dan logic analyzer pada cakupan Bab 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan waktu penggunaan logic analyzer (sinyal digital multi-kanal) dan osiloskop (bentuk gelombang analog dan transien).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengukuran rise time, overshoot, dan dering pada sinyal cepat</li>
    <li>Pemilihan sampling rate logic analyzer terhadap frekuensi sinyal</li>
    <li>Pemeriksaan toggle pin sebagai penanda waktu eksekusi ISR</li>
    <li>Penggunaan probe 10x untuk meminimalkan pembebanan kapasitif</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Logic analyzer merekam banyak kanal digital sebagai ambang tinggi/rendah untuk verifikasi logika dan waktu, sedangkan osiloskop menampilkan tegangan kontinu terhadap waktu sehingga memperlihatkan noise, overshoot, dan waktu naik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan aturan minimal 4x hingga 10x frekuensi sinyal untuk sampling logic analyzer. 2. Gunakan osiloskop dengan bandwidth minimal 3x hingga 5x frekuensi komponen harmonik utama sinyal. 3. Toggle satu pin GPIO di awal dan akhir rutin untuk mengukur durasi eksekusi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sinyal PWM 25 kHz sebaiknya direkam dengan logic analyzer minimal $250$ kS/s (disarankan $\ge 6,25$ MS/s untuk resolusi duty cycle 0,4%, atau 1 MS/s untuk resolusi 2,5%). Latihan: mengapa ringing pada tepi pulsa tombol tidak terlihat pada logic analyzer? Jawaban: karena logic analyzer hanya mengklasifikasikan tegangan terhadap satu ambang logika tanpa merekam nilai voltase analognya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas dekoder protokol UART/SPI/I2C pada logic analyzer (Buku 62).</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan sepanjang Bab 6 hingga Bab 18 untuk memvalidasi sinyal aktual. Rujukan: White (2024), Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan sinyal digital bersih hanya dari pembacaan logic analyzer padahal tegangan analognya penuh pantulan (overshoot).</p>
</details>
</details>
<details><summary><h2>Bab 2: Arsitektur GPIO: Push-Pull, Open-Drain, dan Pull-Up/Pull-Down</h2></summary>
<details><summary><h3>A. Konfigurasi masukan digital dan bahaya pin mengambang (floating)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas konfigurasi masukan digital dan bahaya pin mengambang (floating) pada cakupan Bab 2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mencegah pembacaan acak pada pin masukan dengan memahami impedansi tinggi (Hi-Z) dan pemasangan resistor bias.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur gerbang CMOS masukan yang berimpedansi sangat tinggi</li>
    <li>Penyebab lonjakan arus tembus (shoot-through) saat tegangan di tengah ambang</li>
    <li>Pemilihan resistor pull-up vs pull-down eksternal</li>
    <li>Nilai tipikal resistor bias internal (30-50 kOhm) vs eksternal (4,7-10 kOhm)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pin mengambang (floating) adalah pin masukan tanpa jalur referensi DC ke VDD maupun GND sehingga tegangan gerbangnya mudah terinduksi medan listrik sekitar dan berpindah logika secara acak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Arus bocor/induksi saat sakelar terbuka diserap oleh resistor pull-up $R_p$. Untuk waktu naik cepat pada kapasitansi kabel $C_L$: $t_r \approx 2,2 R_p C_L$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tombol terhubung ke GND dengan $R_p = 10\,\text{k}\Omega$ dan kapasitansi parasit kabel $C_L = 50$ pF memiliki $t_r \approx 2,2 \times 10^4 \times 50\times 10^{-12} = 1,1\,\mu\text{s}$. Latihan: berapa arus yang mengalir dari catu 3,3 V saat tombol ditekan? Jawaban: $I = 3,3 / 10000 = 0,33$ mA.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas proteksi EMC kabel panjang ratusan meter.</p>
  <h4>Keterkaitan</h4>
  <p>Mendasari antarmuka tombol dan sakelar batas pada Bab 3. Rujukan: Valvano (2011), Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan pin masukan yang tidak terpakai dalam keadaan mengambang pada desain rendah daya.</p>
</details>
<details><summary><h3>B. Keluaran push-pull dan karakteristik driver CMOS</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas keluaran push-pull dan karakteristik driver CMOS pada cakupan Bab 2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami cara kerja pasangan transistor PMOS dan NMOS dalam mendorong arus keluar (source) maupun menarik arus masuk (sink).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Transisi aktif ke tinggi oleh PMOS dan ke rendah oleh NMOS</li>
    <li>Perbedaan impedansi keluaran dan kecepatan slew rate</li>
    <li>Pengaturan register kecepatan keluaran untuk menekan EMI</li>
    <li>Bahaya hubungan singkat (bus contention) bila dua push-pull disatukan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Keluaran push-pull menggunakan dua transistor komplementer: PMOS aktif untuk menghubungkan pin ke VDD (logika 1) dan NMOS aktif untuk menghubungkan pin ke GND (logika 0), menghasilkan tepi naik dan turun yang cepat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Konfigurasi mode pin ke Output. 2. Pilih tipe output Push-Pull (`OTYPER = 0`). 3. Set slew rate terendah yang masih memenuhi timing target guna menekan dering RF.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dua pin push-pull 3,3 V yang terhubung langsung (satu HIGH, satu LOW) dengan $R_{\text{on}} = 25\,\Omega$ per transistor menghasilkan arus hubung singkat $I = 3,3 / 50 = 66$ mA, melebihi batas pin 20 mA. Latihan: mengapa sinyal keluaran cepat sebaiknya tidak memakai slew rate maksimum untuk menyalakan LED? Jawaban: karena tepi terlalu curam meningkatkan emisi elektromagnetik tanpa manfaat bagi LED.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas driver MOSFET daya tinggi untuk motor (Bab 4).</p>
  <h4>Keterkaitan</h4>
  <p>Dibandingkan dengan open-drain pada Bab 2.C. Rujukan: STMicroelectronics (2026), Bab 8.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghubungkan dua keluaran push-pull secara paralel pada satu jalur kabel bersama (wired-OR).</p>
</details>
<details><summary><h3>C. Keluaran open-drain dan logika wired-AND</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas keluaran open-drain dan logika wired-AND pada cakupan Bab 2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memanfaatkan keluaran open-drain untuk berbagi jalur interupsi, menerjemahkan level tegangan, dan mengendalikan sinyal aktif-rendah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Keluaran NMOS tunggal tanpa PMOS aktif ke atas</li>
    <li>Kebutuhan resistor pull-up eksternal ke tegangan rel tujuan</li>
    <li>Implementasi wired-AND oleh beberapa perangkat pada satu kabel</li>
    <li>Konversi level logika sederhana dari 3,3 V ke 5 V memakai pin FT</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Keluaran open-drain hanya mampu menarik pin ke GND (logika 0) atau melepasnya ke kondisi impedansi tinggi (Hi-Z); keadaan logika 1 sepenuhnya ditentukan oleh resistor pull-up eksternal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung batas bawah $R_p \ge (V_{\text{bus}} - V_{\text{OL,maks}}) / I_{\text{sink,maks}}$. 2. Hitung batas atas $R_p \le t_{r,\text{maks}} / (0,8473\,C_{\text{bus}})$ bila kecepatan tepi dibatasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada bus 5 V dengan $V_{\text{OL}} = 0,4$ V dan batas $I_{\text{sink}} = 8$ mA, maka $R_{p,\text{min}} = (5,0 - 0,4)/0,008 = 575\,\Omega$ (memakai $4,7\,\text{k}\Omega$ memberi arus sink $0,98$ mA). Latihan: jika 3 sensor open-drain terhubung ke satu jalur pull-up, kapan jalur bernilai LOW? Jawaban: ketika minimal satu sensor menarik jalur ke GND.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas protokol I2C secara rinci (dijelaskan penuh pada Buku 62).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan perangkat keras menuju bus I2C pada Buku 62. Rujukan: STMicroelectronics (2026), Bab 8.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memasang resistor pull-up pada pin open-drain sehingga tegangan tinggi tidak pernah tercapai.</p>
</details>
<details><summary><h3>D. Akses register atomik menggunakan bit-set/reset (BSRR)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas akses register atomik menggunakan bit-set/reset (BSRR) pada cakupan Bab 2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghindari race condition antara program utama dan interupsi saat mengubah satu pin pada port GPIO yang sama.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Masalah read-modify-write pada register keluaran ODR</li>
    <li>Cara kerja register BSRR yang atomik dalam satu instruksi tulis</li>
    <li>Pengaruh penulisan bit 0 pada BSRR yang tidak mengubah pin lain</li>
    <li>Perbandingan efisiensi kode bit-banding dan BSRR</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Operasi read-modify-write (`ODR |= mask`) terdiri atas tiga langkah (baca, ubah, tulis) sehingga dapat dirusak jika interupsi menyela di tengah dan mengubah pin lain pada port yang sama. Register BSRR bersifat write-only dan atomik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Untuk menyetel pin $k$ ke HIGH, tulis `(1 << k)` ke 16 bit bawah BSRR. 2. Untuk mereset pin $k$ ke LOW, tulis `(1 << (k + 16))` ke 16 bit atas BSRR. 3. Hindari `ODR |=` pada pin yang dibagi dengan ISR.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mereset pin PA5 secara atomik dilakukan dengan menulis `GPIOA->BSRR = (1U << (5 + 16))` yaitu `0x00200000`. Latihan: mengapa operasi `ODR &= ~(1 << 5)` di fungsi `main()` berisiko merusak perubahan PA6 dari ISR? Jawaban: jika ISR mengubah PA6 tepat setelah `main()` membaca ODR, nilai lama PA6 akan tertulis kembali.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penguncian mutex RTOS (Buku 63).</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan pada seluruh rutin pengendali pulsa dan toggle ISR di Bab 5 hingga Bab 8. Rujukan: STMicroelectronics (2026), Bab 8.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah status pin di dalam main loop dan ISR memakai operasi read-modify-write tanpa menonaktifkan interupsi atau memakai BSRR.</p>
</details>
<details><summary><h3>E. Histeresis Schmitt trigger pada pin masukan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas histeresis Schmitt trigger pada pin masukan pada cakupan Bab 2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami peran masukan Schmitt trigger dalam menolak noise kecil di sekitar ambang perpindahan logika.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep dua ambang berbeda: ambang naik ($V_{T+}$) dan turun ($V_{T-}$)</li>
    <li>Lebar pita histeresis ($V_H = V_{T+} - V_{T-}$)</li>
    <li>Dampak positif pada sinyal sensor lambat dan berkabel panjang</li>
    <li>Pengenalan kondisi sinyal analog yang tetap melampaui pita histeresis</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Schmitt trigger memberikan dua tegangan ambang perpindahan berbeda sehingga noise kecil yang amplitudonya lebih rendah daripada lebar histeresis tidak memicu pergantian logika palsu berulang kali.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lebar pita histeresis: $V_H = V_{T+} - V_{T-}$. Agar kebal noise puncak-ke-puncak $V_{n,pp}$, diperlukan $V_H > V_{n,pp}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: masukan CMOS dengan $V_{T+} = 2,1$ V dan $V_{T-} = 1,2$ V memiliki $V_H = 0,9$ V sehingga mampu meredam noise $0,5\,V_{pp}$ di sekitar 1,6 V. Latihan: apakah Schmitt trigger saja cukup untuk meredam pantulan tombol mekanis 10 ms? Jawaban: tidak, pantulan mekanis tetap memukul rel penuh VDD dan GND sehingga memerlukan debounce.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas komparator analog eksternal dengan referensi dapat diprogram.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi teknik debounce pada Bab 3. Rujukan: Valvano (2011), Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap histeresis Schmitt trigger dapat menggantikan debounce pada tombol mekanis.</p>
</details>
</details>
<details><summary><h2>Bab 3: Pengkondisian Sinyal Sakelar dan Teknik Debounce</h2></summary>
<details><summary><h3>A. Fenomena pantulan mekanis (contact bounce) pada sakelar</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas fenomena pantulan mekanis (contact bounce) pada sakelar pada cakupan Bab 3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi sifat fisik pantulan kontak sakelar yang menimbulkan puluhan pulsa palsu dalam satu tekanan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Durasi khas pantulan kontak (1 ms hingga 20 ms)</li>
    <li>Perbedaan antara tombol tekan, sakelar toggle, dan relay industri</li>
    <li>Pengukuran durasi pantulan aktual menggunakan osiloskop</li>
    <li>Dampak pantulan terhadap penghitung produk dan interupsi tepi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Contact bounce adalah getaran elastis pegas logam kontak sakelar saat menutup atau membuka sehingga rangkaian terhubung dan terputus berulang kali selama beberapa milidetik sebelum stabil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Rekam minimal 20 kali penekanan dan pelepasan pada osiloskop mode single-shot. 2. Catat durasi pantulan maksimum $t_{\text{bounce,maks}}$. 3. Tetapkan waktu debounce minimal $1,5\times$ hingga $2\times t_{\text{bounce,maks}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tombol taktil dengan $t_{\text{bounce,maks}} = 6$ ms sebaiknya diberi waktu debounce 12 ms hingga 15 ms. Latihan: jika satu penekanan tombol menimbulkan 8 pantulan dan langsung memicu interupsi penghitung, berapa kenaikan nilai counter? Jawaban: 8 kali lipat dari jumlah penekanan sebenarnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sensor proximity induktif atau optik tanpa kontak mekanis.</p>
  <h4>Keterkaitan</h4>
  <p>Mendasari pemilihan debounce perangkat keras (3.B) dan perangkat lunak (3.C-3.D). Rujukan: White (2024), Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menetapkan waktu debounce terlalu panjang (misal 200 ms) sehingga menekan respons pengguna pada tombol cepat.</p>
</details>
<details><summary><h3>B. Debounce perangkat keras dengan jaringan RC dan Schmitt trigger</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas debounce perangkat keras dengan jaringan RC dan Schmitt trigger pada cakupan Bab 3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merancang filter lolos rendah RC yang dipasangkan dengan gerbang Schmitt trigger untuk membersihkan sinyal sebelum masuk pin MCU.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi resistor pull-up, resistor seri, dan kapasitor ke GND</li>
    <li>Perbedaan konstanta waktu pengisian dan pengosongan</li>
    <li>Peran dioda paralel untuk menyamakan waktu tekan dan lepas</li>
    <li>Keuntungan bebas beban CPU untuk tombol kritis</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Filter debounce RC menunda perubahan tegangan agar lonjakan sesaat selama pantulan tidak melintasi ambang $V_{T+}$ atau $V_{T-}$ dari gerbang Schmitt trigger.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk pengisian dari $0$ ke $V_{T+}$: $t_c = -R C \ln(1 - V_{T+}/V_{\text{DD}})$. Untuk pengosongan dari $V_{\text{DD}}$ ke $V_{T-}$: $t_d = -R_2 C \ln(V_{T-}/V_{\text{DD}})$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dengan $V_{\text{DD}} = 3,3$ V, $V_{T-} = 1,2$ V, $R_2 = 10\,\text{k}\Omega$, dan $C = 1\,\mu\text{F}$, waktu tunda saat tekan adalah $t_d = -10^4 \times 10^{-6} \ln(1,2/3,3) \approx 10,1$ ms. Latihan: mengapa resistor seri kecil tetap dibutuhkan saat tombol langsung mengosongkan kapasitor ke GND? Jawaban: untuk membatasi arus lonjakan yang dapat merusak kontak sakelar.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengkondisian sinyal diferensial tegangan tinggi.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi alternatif perangkat keras bagi teknik perangkat lunak di Bab 3.C. Rujukan: Valvano (2011), Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang kapasitor besar tanpa resistor pembatas sehingga menimbulkan percikan arus pelepasan di kontak sakelar.</p>
</details>
<details><summary><h3>C. Debounce perangkat lunak berbasis sampling periodik dan state machine</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas debounce perangkat lunak berbasis sampling periodik dan state machine pada cakupan Bab 3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menulis logika debounce non-blocking menggunakan pencacah pergeseran (shift register) atau mesin keadaan pada tick timer.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kelemahan penggunaan fungsi `delay_ms()` yang memblokir CPU</li>
    <li>Teknik integrasi pencacah (up/down counter) pada tick 1-5 ms</li>
    <li>Deteksi tepi tekan (rising/falling) setelah keadaan dinyatakan stabil</li>
    <li>Skalabilitas menangani banyak tombol sekaligus dalam satu byte</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Debounce non-blocking melakukan sampling pin secara berkala pada interval tetap (misal setiap 2 ms) dan hanya mengubah status logika stabil apabila pembacaan konsisten selama $N$ sampel berturut-turut.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Waktu debounce: $T_{\text{deb}} = N \cdot T_s$. Contoh prosedur shift register 8-bit: `state = (state << 1) | raw_pin | 0xE0`; tekan stabil terdeteksi saat `state == 0xF0`.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dengan tick timer $T_s = 2$ ms dan syarat $N = 8$ sampel stabil berturut-turut, maka $T_{\text{deb}} = 8 \times 2 = 16$ ms tanpa satu pun instruksi blocking. Latihan: berapa memori RAM yang dibutuhkan untuk state debounce 10 tombol dengan pencacah 1-byte per tombol? Jawaban: 10 byte.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemrosesan event tombol pada antrean RTOS (Buku 63).</p>
  <h4>Keterkaitan</h4>
  <p>Memanfaatkan tick periodik timer yang dibahas pada Bab 6. Rujukan: White (2024), Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai `delay(20)` di dalam ISR interupsi yang justru membekukan seluruh sistem.</p>
</details>
<details><summary><h3>D. Strategi debounce hibrida untuk tombol bangun (wake-up) dan darurat</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas strategi debounce hibrida untuk tombol bangun (wake-up) dan darurat pada cakupan Bab 3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggabungkan interupsi tepi awal dengan penjadwalan verifikasi timer untuk mempertahankan respons cepat sekaligus hemat daya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aktivasi interupsi tepi pertama untuk membangunkan MCU dari mode sleep</li>
    <li>Menonaktifkan sementara interupsi pin tersebut selama jendela blanking</li>
    <li>Penjadwalan one-shot timer untuk membaca ulang kondisi stabil</li>
    <li>Penanganan tombol darurat (E-stop) yang tidak boleh mengandalkan perangkat lunak semata</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Debounce hibrida menerima tepi transisi pertama sebagai sinyal bangun lalu mematikan EXTI sementara waktu agar badai pantulan tidak membebani CPU sebelum pembacaan verifikasi dilakukan satu kali.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Saat EXTI terpicu, matikan mask interupsi pin. 2. Mulai timer one-shot selama $T_{\text{deb}}$. 3. Saat timer selesai, baca status pin aktual lalu aktifkan kembali EXTI.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada sensor daya baterai, tombol ditekan membangunkan MCU dalam $<10\,\mu\text{s}$ dari mode sleep, mematikan EXTI selama 20 ms, dan hanya memakan 1 siklus verifikasi dibandingkan 25 kali interupsi pantulan. Latihan: apakah tombol E-stop mesin industri boleh mengandalkan firmware debounce semata? Jawaban: tidak, E-stop wajib memutus daya aktuator secara perangkat keras.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sertifikasi keselamatan mesin ISO 13849-1.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan EXTI (Bab 5) dan mode one-pulse timer (Bab 7). Rujukan: White (2024), Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengaktifkan kembali EXTI di dalam ISR sebelum jendela blanking berakhir.</p>
</details>
<details><summary><h3>E. Pemindaian matriks keypad dan pencegahan ghosting</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas pemindaian matriks keypad dan pencegahan ghosting pada cakupan Bab 3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membaca banyak tombol dengan sedikit pin menggunakan susunan baris-kolom serta mengenali kebutuhan dioda anti-ghosting.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengurangan jumlah pin dari $M \times N$ menjadi $M + N$</li>
    <li>Siklus aktif-rendah satu baris dengan kolom ber-pull-up</li>
    <li>Penyebab efek ghosting ketika tiga tombol ditekan bersamaan</li>
    <li>Penggunaan dioda seri per tombol untuk multi-key rollover</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Matriks keypad mengatur tombol pada persimpangan baris dan kolom sehingga $M + N$ pin dapat memindai $M \cdot N$ tombol secara bergantian melalui teknik time-division scanning.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Atur seluruh baris ke Hi-Z/HIGH dan kolom ke input pull-up. 2. Tarik 1 baris ke LOW dan tunggu waktu stabilisasi ($\sim 10\,\mu\text{s}$). 3. Baca seluruh kolom. 4. Ulangi untuk semua baris.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: keypad 4x4 (16 tombol) hanya memakai $4 + 4 = 8$ pin GPIO, dan dengan waktu jeda stabilisasi $10\,\mu\text{s}$ per baris, satu pemindaian penuh selesai dalam $40\,\mu\text{s}$. Latihan: berapa banyak tombol maksimal yang dapat dibaca oleh 10 pin GPIO? Jawaban: $5 \times 5 = 25$ tombol.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengontrol keypad kapasitif I2C.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan keluaran open-drain (Bab 2.C) dan debounce array (Bab 3.C). Rujukan: Valvano (2011), Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menarik dua baris sekaligus ke keluaran push-pull berlawanan arah sehingga menimbulkan hubung singkat ketika dua tombol ditekan bersamaan.</p>
</details>
</details>
<details><summary><h2>Bab 4: Antarmuka Keluaran Digital ke Beban Mesin dan Daya</h2></summary>
<details><summary><h3>A. Pengendali LED, indikator, dan beban resistif kecil</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas pengendali LED, indikator, dan beban resistif kecil pada cakupan Bab 4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung resistor pembatas arus dan disipasi daya untuk indikator status maupun rangkaian LED arus menengah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan arus operasi terhadap kecerahan dan umur pakai LED</li>
    <li>Perhitungan daya resistor pembatas ($P = I^2 R$)</li>
    <li>Koneksi aktif-tinggi vs aktif-rendah (current sinking)</li>
    <li>Penggunaan transistor NPN/MOSFET sebagai sakelar beban di atas 15 mA</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rangkaian pengendali aktif-rendah menghubungkan beban dari rel VCC ke pin MCU sehingga arus masuk (sink) ke GND internal ketika pin berlogika 0; umumnya kemampuan arus sink lebih kuat atau setara dengan source.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Arus LED: $I = (V_{\text{DD}} - V_F)/R$. Disipasi resistor: $P_R = I^2 R$. Pilih rating daya resistor minimal $2\times P_R$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 1 LED hijau ($V_F = 3,0$ V) pada catu 5 V dengan arus 10 mA memakai $R = (5,0 - 3,0)/0,01 = 200\,\Omega$ (daya $P_R = 0,01^2 \times 200 = 20$ mW, aman memakai resistor 1/8 W = 125 mW). Latihan: mengapa LED tidak boleh dipasang langsung ke pin tanpa resistor seri? Jawaban: karena karakteristik I-V dioda yang sangat curam menyebabkan arus melonjak melampaui batas pin.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas driver LED arus konstan switching untuk pencahayaan daya tinggi.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi batas arus pin pada Bab 1.D. Rujukan: Valvano (2011), Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan rating daya resistor saat menggerakkan beban resistif arus tinggi dari rel 12 V atau 24 V.</p>
</details>
<details><summary><h3>B. Sakelar MOSFET logic-level untuk beban DC arus tinggi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas sakelar MOSFET logic-level untuk beban DC arus tinggi pada cakupan Bab 4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih dan menghitung resistor gate, resistor pull-down, serta disipasi konduksi pada MOSFET saluran-N.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan MOSFET standar ($V_{GS} = 10$ V) dan logic-level ($V_{GS} = 3,3$ V)</li>
    <li>Fungsi resistor seri gate ($R_g$) dalam membatasi lonjakan arus pengisian kapasitansi</li>
    <li>Peran resistor pull-down gate menjaga beban mati saat pin Hi-Z waktu reset</li>
    <li>Perhitungan rugi daya konduksi $P_{\text{cond}} = I^2 R_{DS(\text{on})}$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>MOSFET logic-level memiliki tegangan ambang $V_{GS(\text{th})}$ rendah sehingga sudah menghantar penuh pada tegangan gate 3,3 V atau 5 V dari pin mikrokontroler tanpa penguat driver tambahan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rugi daya konduksi: $P_{\text{cond}} = I_D^2 R_{DS(\text{on})}$. Arus puncak gate awal: $I_{g,\text{pk}} = V_{\text{DD}}/R_g$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: MOSFET logic-level dengan $R_{DS(\text{on})} = 20\,\text{m}\Omega$ pada beban 5 A mendisipasikan $P_{\text{cond}} = 5^2 \times 0,02 = 0,5$ W. Dengan $V_{\text{DD}} = 3,3$ V dan $R_g = 100\,\Omega$, arus puncak gate dibatasi $33$ mA. Latihan: mengapa resistor pull-down $10\,\text{k}\Omega$ wajib dipasang di antara gate dan source? Jawaban: agar gate tidak mengambang dan menyalakan beban secara tidak sengaja saat MCU sedang reset.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas driver bootstrap sisi tinggi (high-side) untuk jembatan penuh 3 fasa.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pengendali beban PWM pada Bab 9. Rujukan: Valvano (2011), Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai MOSFET standar yang baru menghantar penuh di $V_{GS} = 10$ V dengan sinyal gate 3,3 V sehingga MOSFET panas berlebih.</p>
</details>
<details><summary><h3>C. Pengendali beban induktif: relay, solenoid, dan dioda flyback</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas pengendali beban induktif: relay, solenoid, dan dioda flyback pada cakupan Bab 4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melindungi transistor sakelar dari lonjakan tegangan balik ($V = -L\,di/dt$) ketika beban induktif dimatikan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mekanisme terjadinya tegangan balik induktif saat arus terputus</li>
    <li>Pemasangan dioda flyback (freewheeling) paralel terbalik dengan kumparan</li>
    <li>Pengaruh dioda flyback biasa vs Zener terhadap waktu pelepasan relay</li>
    <li>Kriteria rating arus puncak dan tegangan balik dioda</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dioda flyback menyediakan lintasan tertutup bagi arus kumparan induktif saat sakelar dimatikan sehingga energi magnetik $\frac{1}{2}LI^2$ terdisipasi bertahap tanpa menimbulkan lonjakan ratusan volt pada drain/kolektor.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Saat sakelar terbuka, tegangan drain dibatasi menjadi $V_D = V_{\text{sup}} + V_f$. Waktu peluruhan arus kira-kira $\tau = L/(R_{\text{kumparan}} + R_d)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kumparan solenoid 24 V ($R = 48\,\Omega$, $I = 0,5$ A) memakai dioda flyback 1N4007 ($I_F = 1$ A, $V_R = 1000$ V). Saat dimatikan, tegangan di node MOSFET tertahan di sekitar $24,7$ V. Latihan: apa akibatnya jika dioda flyback terpasang searah (maju) dengan catu? Jawaban: terjadi hubung singkat langsung ke catu daya saat sakelar diaktifkan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas proteksi snubber RC untuk beban AC induktif.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah kerusakan sakelar MOSFET pada Bab 4.B. Rujukan: Valvano (2011), Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang dioda flyback dengan orientasi polaritas terbalik atau melupakannya pada beban solenoid kecil.</p>
</details>
<details><summary><h3>D. Isolasi optokopler dan penguatan ke standar industri 24 V</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas isolasi optokopler dan penguatan ke standar industri 24 V pada cakupan Bab 4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memisahkan ground sinyal mikrokontroler dari lingkungan industri bising menggunakan optokopler.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep isolasi galvanik berbasis pasangan LED-fototransistor</li>
    <li>Perhitungan Current Transfer Ratio (CTR) untuk memastikan saturasi</li>
    <li>Keunggulan isolasi terhadap ground loop dan lonjakan transien</li>
    <li>Perbedaan keluaran sinking (NPN) dan sourcing (PNP) pada PLC 24 V</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Optokopler memindahkan sinyal digital melalui cahaya inframerah di dalam paket terisolasi sehingga tidak ada sambungan listrik langsung antara sirkuit mikrokontroler dan rangkaian lapangan 24 V.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk memastikan transistor sisi keluaran jenuh: $I_F \ge (1,5 \text{ hingga } 2) \times I_C / \text{CTR}_{\text{min}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: optokopler dengan $\text{CTR}_{\text{min}} = 50\%$ (0,5) untuk menggerakkan beban kolektor $I_C = 5$ mA memerlukan $I_F \ge 2 \times 5 / 0,5 = 20$ mA (atau pilih optokopler dengan CTR $\ge 100\%$ agar pin MCU cukup menyuplai 10 mA). Latihan: mengapa ground sisi LED dan sisi fototransistor tidak boleh disatukan jika tujuan utamanya isolasi? Jawaban: karena menyatukan ground menghilangkan isolasi galvanik dan membuka jalur ground loop.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas isolator digital kapasitif kecepatan tinggi di atas 10 MHz.</p>
  <h4>Keterkaitan</h4>
  <p>Bekerja sama dengan input 24 V terisolasi pada sistem PLC. Rujukan: Valvano (2011), Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung CTR memakai nilai tipikal datasheet bukan nilai minimum pada suhu tinggi dan penuaan LED.</p>
</details>
<details><summary><h3>E. Status keluaran aman saat reset dan kegagalan (fail-safe)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas status keluaran aman saat reset dan kegagalan (fail-safe) pada cakupan Bab 4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjamin aktuator mesin tetap dalam kondisi aman ketika mikrokontroler baru menyala, reset, atau mengalami brownout.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Keadaan default pin GPIO (input analog/floating) segera setelah reset</li>
    <li>Pemasangan resistor pull-down/pull-up eksternal untuk menahan kondisi aman</li>
    <li>Pemanfaatan fitur watchdog dan deteksi brownout (BOR)</li>
    <li>Urutan inisialisasi: tulis register data sebelum mengaktifkan arah output</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Keadaan fail-safe adalah konfigurasi perangkat keras pasif yang memaksa seluruh aktuator berbahaya (pemanas, motor, katup) tetap mati meskipun mikrokontroler belum selesai menjalankan satu baris kode pun.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis nilai aman (misal 0) ke register ODR/BSRR terlebih dahulu. 2. Baru ubah mode pin dari Hi-Z menjadi Output. 3. Pastikan resistor pull eksternal juga menahan keadaan aman yang sama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pompa bahan kimia dikendalikan relay aktif-tinggi; memasang resistor pull-down $10\,\text{k}\Omega$ di gate MOSFET memastikan pompa tidak berkedip menyala selama 20 ms boot mikrokontroler. Latihan: mengapa urutan menulis ODR lalu MODER penting? Jawaban: untuk mencegah pulsa sesaat (glitch) berlawanan sebelum nilai keluaran sebenarnya dimuat.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas arsitektur pengaman redundan dua prosesor.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup perancangan GPIO keluaran sebelum masuk ke interupsi eksternal (Bab 5). Rujukan: White (2024), Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah arah pin ke Output lebih dulu baru menulis nilai aman beberapa siklus kemudian.</p>
</details>
</details>
<details><summary><h2>Bab 5: Interupsi Eksternal (EXTI) dan Latensi Perangkat Keras</h2></summary>
<details><summary><h3>A. Polling vs interupsi: kriteria pemilihan arsitektur</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas polling vs interupsi: kriteria pemilihan arsitektur pada cakupan Bab 5.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan kapan sinyal digital cukup dipantau melalui polling dan kapan wajib menggunakan interupsi perangkat keras.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan penggunaan CPU pada polling sibuk vs interupsi</li>
    <li>Evaluasi frekuensi event dan batas maksimum keterlambatan (deadline)</li>
    <li>Keunggulan polling untuk sinyal lambat atau sinkronisasi tick</li>
    <li>Risiko badai interupsi (interrupt storm) pada sinyal berfrekuensi tinggi/bising</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Polling memeriksa flag status secara berkala di dalam loop utama, sedangkan interupsi menghentikan sementara alur program utama untuk segera mengeksekusi Interrupt Service Routine (ISR) saat peristiwa perangkat keras terjadi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan interupsi jika $T_{\text{event}} \gg T_{\text{ISR}}$ dan latensi maksimum yang diizinkan lebih kecil dari periode loop utama. Hindari interupsi jika $f_{\text{event}} \cdot T_{\text{ISR}} > 0,5$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pulsa indeks encoder muncul 100 kali/detik dengan durasi ISR $2\,\mu\text{s}$ hanya memakan beban CPU $100 \times 2\times 10^{-6} = 0,02\%$ (sangat cocok memakai interupsi). Latihan: mengapa sinyal kotak 2 MHz tidak cocok masuk ke interupsi CPU biasa? Jawaban: karena frekuensi terlalu tinggi sehingga CPU habis waktu untuk masuk-keluar ISR.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penjadwalan preemptive RTOS (Buku 63).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi antarmuka input digital pada Bab 2. Rujukan: White (2024), Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan interupsi untuk tombol tekan yang bising tanpa debounce sehingga terjadi interrupt storm.</p>
</details>
<details><summary><h3>B. Konfigurasi line EXTI, deteksi tepi, dan masking</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas konfigurasi line EXTI, deteksi tepi, dan masking pada cakupan Bab 5.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghubungkan pin GPIO ke jalur interupsi eksternal (EXTI) dan memilih pemicu rising, falling, atau keduanya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur multiplexer SYSCFG yang memilih satu port per nomor pin</li>
    <li>Pemilihan register RTSR (rising) dan FTSR (falling)</li>
    <li>Pembersihan flag pending register (EXTI_PR) agar ISR tidak berulang</li>
    <li>Batasan dua pin dengan nomor indeks sama (misal PA0 dan PB0)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada banyak MCU seperti STM32, jalur EXTI dibagi berdasarkan nomor pin (0-15) sehingga PA0 dan PB0 berbagi jalur EXTI0 dan tidak dapat aktif bersamaan sebagai interupsi independen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Aktifkan clock SYSCFG. 2. Hubungkan port tujuan ke baris EXTIx. 3. Set RTSR/FTSR dan buka mask IMR. 4. Aktifkan saluran di NVIC. 5. Di dalam ISR, wajib hapus flag PR dengan menulis `1`.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sensor limit switch aktif-rendah pada PB3 dipicu pada tepi turun (`FTSR` bit 3 = 1). Di dalam `EXTI3_IRQHandler`, menulis `EXTI->PR = (1U << 3)` membersihkan flag pending. Latihan: apa yang terjadi jika lupa membersihkan flag EXTI_PR? Jawaban: CPU langsung masuk kembali ke ISR yang sama tanpa henti begitu ISR selesai.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemetaan vektor interupsi tingkat assembly.</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan bersama debounce hibrida (Bab 3.D). Rujukan: STMicroelectronics (2026), Bab 12 (EXTI).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba mengaktifkan interupsi EXTI pada PA5 dan PC5 sekaligus pada arsitektur yang berbagi satu jalur EXTI5.</p>
</details>
<details><summary><h3>C. Prioritas interupsi, preemption, dan nesting pada NVIC</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas prioritas interupsi, preemption, dan nesting pada NVIC pada cakupan Bab 5.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengatur hierarki prioritas agar sinyal kritis mesin dapat menyela ISR berprioritas lebih rendah secara deterministik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan prioritas preemption dan subprioritas</li>
    <li>Mekanisme nesting ketika ISR tinggi menyela ISR rendah</li>
    <li>Penentuan urutan prioritas berdasarkan batas waktu keras (hard deadline)</li>
    <li>Bahaya membalik urutan prioritas pada layanan berurutan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Preemption priority menentukan apakah satu interupsi boleh menyela interupsi lain yang sedang berjalan, sedangkan subpriority hanya menentukan siapa yang dilayani lebih dulu bila keduanya tertunda bersamaan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada ARM Cortex-M, angka prioritas numerik **lebih kecil** berarti urgensi **lebih tinggi** (misal prioritas 0 mengalahkan prioritas 5).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: interupsi fault arus lebih motor (prioritas 0) langsung menyela interupsi update layar LCD (prioritas 6) ketika keduanya terjadi bersamaan. Latihan: jika dua ISR memiliki preemption priority sama (2), tetapi subpriority 0 dan 1, apakah yang subpriority 0 menyela yang sedang berjalan? Jawaban: tidak, subpriority hanya memutus seri saat keduanya antre.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konfigurasi pengelompokan bit BASEPRI lanjutan untuk FreeRTOS (Buku 63).</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga determinisme timer dan ADC pada Bab 6 dan Bab 12. Rujukan: Valvano (2011), Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira angka prioritas lebih besar berarti lebih tinggi pada mikrokontroler ARM Cortex-M.</p>
</details>
<details><summary><h3>D. Latensi interupsi, jitter, dan aturan penulisan ISR ringkas</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas latensi interupsi, jitter, dan aturan penulisan ISR ringkas pada cakupan Bab 5.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengukur waktu tanggap perangkat keras dari tepi pin hingga instruksi pertama ISR serta menjaga isi ISR tetap ramping.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Komponen latensi: waktu sinkronisasi pin, stacking register, dan fetch vektor</li>
    <li>Pengertian jitter (variasi latensi akibat interupsi lain yang lebih tinggi)</li>
    <li>Penggunaan flag `volatile` untuk komunikasi ISR ke loop utama</li>
    <li>Larangan `printf()`, alokasi heap, dan loop tunggu panjang di ISR</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Latensi interupsi adalah jeda waktu sejak sinyal fisik pada pin berubah hingga instruksi berguna pertama di dalam ISR dieksekusi; pada Cortex-M3/M4 besarnya sekitar 12 siklus clock jika CPU tidak sedang sibuk.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Latensi nominal: $t_L \approx 12 / f_{\text{CPU}}$. Jika seluruh data dibagi dengan `main()`, deklarasikan variabel flag dengan kata kunci `volatile` agar kompiler tidak mengoptimasi pembacaan dari register cache.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada clock CPU 168 MHz, waktu masuk 12 siklus setara $12 / (168\times 10^6) \approx 71,4$ ns (ditambah sinkronisasi pin dan jitter bila ada ISR berprioritas sama/lebih tinggi). Latihan: mengapa kata kunci `volatile` wajib dipakai pada variabel flag yang diubah di ISR? Jawaban: agar kompiler selalu membaca ulang nilainya dari memori RAM, bukan menyimpan salinan lama di register CPU.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas mekanisme tail-chaining dan late-arriving di tingkat bus internal.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pedoman seluruh ISR timer (Bab 6) dan ADC (Bab 12). Rujukan: White (2024), Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Memanggil fungsi lambat seperti `printf()` atau menulis ke memori Flash di dalam ISR.</p>
</details>
<details><summary><h3>E. Pengukuran jitter dan beban CPU interupsi dengan pin debug</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas pengukuran jitter dan beban CPU interupsi dengan pin debug pada cakupan Bab 5.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memvalidasi kinerja sistem waktu-nyata menggunakan osiloskop dengan metode toggle pin di awal dan akhir ISR.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemasangan perintah set pin di baris pertama dan reset di baris terakhir ISR</li>
    <li>Pengukuran lebar pulsa untuk mengetahui durasi eksekusi maksimum (WCET)</li>
    <li>Penggunaan persistence mode osiloskop untuk memvisualisasikan jitter</li>
    <li>Perhitungan rasio utilisasi CPU oleh seluruh interupsi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Metode toggle pin memberi bukti fisik paling jujur tentang durasi eksekusi ISR dan jitter karena hanya menambahkan 1-2 siklus instruksi melalui register BSRR.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Utilisasi CPU total: $U = \sum_{i} (t_{\text{ISR},i} / T_i)$. Pastikan $U \ll 100\%$ (umumnya $\le 60\%$) agar loop utama tetap memiliki ruang bernapas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ISR timer berjalan tiap $100\,\mu\text{s}$ dengan lebar pulsa debug $12\,\mu\text{s}$ dan ISR UART tiap $1000\,\mu\text{s}$ selebar $20\,\mu\text{s}$ menghasilkan utilisasi $U = 12/100 + 20/1000 = 14\%$. Latihan: jika lebar pulsa pada persistence mode berubah antara $10\,\mu\text{s}$ dan $18\,\mu\text{s}$, berapa jitter durasi ISR? Jawaban: $8\,\mu\text{s}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penggunaan hardware trace ETM/ITM.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi metodologi verifikasi pada Bab 1.F. Rujukan: White (2024), Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira durasi ISR stabil hanya berdasarkan rata-rata waktu tanpa memeriksa nilai terburuk (WCET).</p>
</details>
</details>
<details><summary><h2>Bab 6: Arsitektur Timer/Counter: Prescaler, ARR, dan Overflow</h2></summary>
<details><summary><h3>A. Prinsip pencacah perangkat keras dan mode hitung naik/turun</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas prinsip pencacah perangkat keras dan mode hitung naik/turun pada cakupan Bab 6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami blok pembangun utama timer: register clock, prescaler (PSC), pencacah (CNT), dan auto-reload (ARR).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur pencacah 16-bit (0-65535) vs 32-bit</li>
    <li>Perbedaan mode up-counting, down-counting, dan center-aligned</li>
    <li>Pemisahan antara register aktif dan preload (shadow register)</li>
    <li>Kelebihan auto-reload tanpa intervensi perangkat lunak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Timer/counter adalah register pencacah perangkat keras yang nilainya bertambah (atau berkurang) setiap kali menerima pulsa clock setelah dibagi oleh prescaler, dan memicu kejadian saat mencapai nilai batas ARR.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Frekuensi pencacah: $f_{\text{cnt}} = f_{\text{tim}} / (\text{PSC} + 1)$. Periode update/overflow: $T_{\text{upd}} = (\text{ARR} + 1) / f_{\text{cnt}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: timer dengan $f_{\text{tim}} = 84$ MHz, $\text{PSC} = 83$, dan $\text{ARR} = 999$ menghasilkan $f_{\text{cnt}} = 1$ MHz ($1\,\mu\text{s}$/tick) dan periode overflow $T_{\text{upd}} = 1000 \times 1\,\mu\text{s} = 1$ ms (1 kHz). Latihan: berapa nilai maksimum ARR pada timer 16-bit? Jawaban: $2^{16} - 1 = 65535$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas RTC (Real-Time Clock) berbasis kristal 32,768 kHz.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi Bab 7 (Compare/Capture) dan Bab 8-9 (PWM). Rujukan: STMicroelectronics (2026), Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengurangi angka 1 pada nilai PSC dan ARR sehingga frekuensi aktual meleset satu tick.</p>
</details>
<details><summary><h3>B. Perhitungan resolusi waktu dan rentang maksimum timer</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas perhitungan resolusi waktu dan rentang maksimum timer pada cakupan Bab 6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyeimbangkan resolusi tick terhadap panjang periode maksimum yang dapat dijangkau oleh timer 16-bit atau 32-bit.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Trade-off antara resolusi halus (PSC kecil) dan rentang panjang (PSC besar)</li>
    <li>Strategi pemilihan kombinasi PSC dan ARR bilangan bulat tanpa galat</li>
    <li>Penghitungan periode maksimum untuk timer 16-bit</li>
    <li>Kapan menggabungkan prescaler perangkat keras dengan variabel counter perangkat lunak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Resolusi timer adalah durasi satu kenaikan nilai CNT ($\Delta t = 1/f_{\text{cnt}}$). Pada timer 16-bit, rentang maksimum sebelum overflow adalah $65536 \cdot \Delta t$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan $T_{\text{target}}$. 2. Pilih $\text{PSC}$ agar $\text{ARR} = f_{\text{tim}} T_{\text{target}} / (\text{PSC} + 1) - 1 \le 65535$ dan berupa bilangan bulat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $f_{\text{tim}} = 84$ MHz untuk membuat periode 1 detik (1 Hz) dengan timer 16-bit, pilih $\text{PSC} = 8399$ ($f_{\text{cnt}} = 10$ kHz, $\Delta t = 100\,\mu\text{s}$) dan $\text{ARR} = 9999$. Latihan: dapatkah timer 16-bit pada $f_{\text{cnt}} = 1$ MHz langsung menghasilkan periode 1 detik tanpa overflow? Jawaban: tidak, karena batas maksimumnya $65,536$ ms.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas chaining dua timer 16-bit menjadi 32-bit.</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan untuk membuat timebase sistem pada Bab 16. Rujukan: Valvano (2011), Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan nilai ARR hasil hitungan di atas 65535 ke register 16-bit sehingga nilai terpotong (wrap-around).</p>
</details>
<details><summary><h3>C. Interupsi update (overflow) dan pembangkitan timebase sistem</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas interupsi update (overflow) dan pembangkitan timebase sistem pada cakupan Bab 6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuat tick periodik 1 ms yang stabil tanpa terpengaruh variasi panjang kode program utama.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aktivasi flag update interrupt enable (UIE)</li>
    <li>Pembersihan flag UIF di dalam ISR timer</li>
    <li>Pemakaian variabel `millis` 32-bit untuk penjadwalan non-blocking</li>
    <li>Penanganan overflow variabel `uint32_t` dengan pengurangan unsigned</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Timebase sistem menggunakan interupsi overflow periodik (biasanya 1 ms) untuk menaikkan pencacah waktu global sehingga seluruh modul perangkat lunak dapat menjadwalkan tugas tanpa `delay` pemblokir.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pengujian jeda tahan overflow: `if ((uint32_t)(now - start) >= interval)`. Pengurangan bilangan unsigned selalu benar melintasi batas `0xFFFFFFFF`.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: `uint32_t` yang naik setiap 1 ms baru mengalami rollover setelah $2^{32} / (1000 \times 86400) \approx 49,71$ hari. Latihan: mengapa perbandingan `if (now >= start + interval)` gagal saat rollover? Jawaban: karena `start + interval` dapat meluap menjadi angka kecil sebelum `now` ikut meluap.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas SysTick konfigurasi FreeRTOS (Buku 63).</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung debounce non-blocking pada Bab 3.C. Rujukan: White (2024), Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah nilai CNT secara langsung di luar ISR sehingga interval berikutnya menjadi kacau.</p>
</details>
<details><summary><h3>D. Shadow register (preload) dan pembaruan sinkron</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas shadow register (preload) dan pembaruan sinkron pada cakupan Bab 6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mencegah glitch durasi satu siklus ketika nilai ARR atau PSC diubah saat timer sedang berjalan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan penulisan langsung vs buffer bayangan (ARPE)</li>
    <li>Momen pemindahan nilai bayangan ke register aktif pada Update Event</li>
    <li>Dampak tidak mengaktifkan preload saat mengubah ARR lebih kecil dari CNT</li>
    <li>Penggunaan update event generasi perangkat lunak (UG bit)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Shadow register (preload) menampung nilai ARR/CCR baru sampai siklus pencacahan saat ini selesai (Update Event) sehingga tidak pernah terjadi periode terpotong atau terlewat di tengah jalan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Aktifkan bit `ARPE` (Auto-Reload Preload Enable). 2. Tulis nilai baru ke ARR selama timer berjalan. 3. Perubahan berlaku bersih pada awal siklus berikutnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika CNT sudah di 800 dan ARR diubah langsung (tanpa preload) dari 1000 ke 500, CNT tidak akan berhenti di 500 melainkan terus naik hingga 65535 lalu berputar ulang. Latihan: apa efek mengaktifkan ARPE pada kasus yang sama? Jawaban: siklus berjalan selesai di 1000, lalu siklus berikutnya baru menggunakan ARR = 500.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sinkronisasi master-slave antar banyak timer.</p>
  <h4>Keterkaitan</h4>
  <p>Sangat penting pada perubahan frekuensi PWM motor (Bab 9). Rujukan: STMicroelectronics (2026), Bab 18.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah ARR ke nilai lebih rendah dari CNT tanpa mengaktifkan preload (ARPE).</p>
</details>
<details><summary><h3>E. Mode eksternal counter untuk menghitung pulsa bebas</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas mode eksternal counter untuk menghitung pulsa bebas pada cakupan Bab 6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan timer sebagai pencacah pulsa eksternal (misal sensor proximity atau flow meter) tanpa membebani CPU.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan sumber clock eksternal (TIx/ETR) menggantikan clock internal</li>
    <li>Pengaturan filter digital masukan guna menolak pulsa gangguan</li>
    <li>Perbedaan penghitungan pada tepi naik, turun, atau keduanya</li>
    <li>Pembacaan nilai CNT secara berkala oleh loop utama</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada mode counter eksternal, pin masukan eksternal menggerakkan pencacah CNT secara langsung sehingga ribuan pulsa per detik dapat dihitung akurat dengan beban CPU mendekati nol.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Frekuensi pulsa rata-rata: $f_{\text{pulsa}} = \Delta\text{CNT} / \Delta t$, dengan memperhitungkan rollover jika $\text{CNT}_{\text{baru}} < \text{CNT}_{\text{lama}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sensor flow meter berkonstanta 450 pulsa/liter menambah nilai CNT sebesar 90 dalam jendela ukur 2 detik; laju aliran adalah $(90/2) \times 60 / 450 = 6$ L/menit. Latihan: mengapa mode counter eksternal lebih aman daripada EXTI untuk aliran 50 kHz? Jawaban: karena tidak menimbulkan 50.000 interupsi per detik pada CPU.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas antarmuka encoder kuadratur A/B (dibahas khusus di Bab 7.D).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi evaluasi CPU pada Bab 5.A. Rujukan: STMicroelectronics (2026), Bab 18.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan kondisi wrap-around ketika menghitung selisih $\Delta\text{CNT}$ pada pencacah 16-bit.</p>
</details>
</details>
<details><summary><h2>Bab 7: Output Compare, Input Capture, dan Mode Khusus Timer</h2></summary>
<details><summary><h3>A. Output compare untuk pembangkitan pulsa dan sinyal frekuensi tepat</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas output compare untuk pembangkitan pulsa dan sinyal frekuensi tepat pada cakupan Bab 7.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan register pembanding CCR untuk mengubah status pin keluaran tepat saat CNT sama dengan nilai target tanpa jitter ISR.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mekanisme pembandingan CNT == CCR secara perangkat keras</li>
    <li>Mode toggle, set high, set low, dan inactive</li>
    <li>Pembangkitan gelombang kotak 50% tanpa beban CPU</li>
    <li>Pembaruan CCR di dalam ISR untuk pulsa asimetris</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Output compare membandingkan nilai CNT terhadap register CCR di setiap tick clock dan secara langsung mengubah keluaran pin ketika nilainya cocok sehingga akurasi waktu mencapai resolusi 1 tick clock.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada mode toggle 50% duty cycle: $f_{\text{out}} = f_{\text{cnt}} / (2 \cdot (\text{ARR} + 1))$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dengan $f_{\text{cnt}} = 1$ MHz dan mode toggle, mengatur $\text{ARR} = 499$ menghasilkan setengah periode $500\,\mu\text{s}$ atau gelombang kotak tepat $1000$ Hz. Latihan: berapa frekuensi keluaran jika mode toggle dipakai pada $\text{ARR} = 99$ dan $f_{\text{cnt}} = 1$ MHz? Jawaban: $10^6 / (2 \times 100) = 5$ kHz.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas modulasi lebar pulsa PWM (Bab 8).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pendahulu langsung dari cara kerja PWM pada Bab 8. Rujukan: Valvano (2011), Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan toggle pin di dalam ISR timer padahal jitter ISR merusak ketepatan fase pulsa.</p>
</details>
<details><summary><h3>B. Input capture untuk mengukur periode dan frekuensi sinyal</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas input capture untuk mengukur periode dan frekuensi sinyal pada cakupan Bab 7.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menangkap nilai CNT secara instan pada tepi sinyal masukan untuk mengukur periode pulsa dengan presisi tinggi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyimpanan nilai CNT otomatis ke CCR saat tepi masukan terdeteksi</li>
    <li>Perhitungan selisih dua tangkapan berurutan ($\Delta C = C_2 - C_1$)</li>
    <li>Penanganan kasus rollover CNT di antara dua tangkapan</li>
    <li>Penggunaan prescaler masukan (ICxPSC) untuk sinyal sangat cepat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Input capture mengunci nilai register pencacah CNT ke dalam register CCR tepat pada momen transisi sinyal listrik di pin masukan sehingga latensi CPU sama sekali tidak memengaruhi ketepatan stempel waktu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periode sinyal: $T = \Delta C / f_{\text{cnt}}$ dengan $\Delta C = (C_2 - C_1) \bmod (\text{ARR} + 1)$. Frekuensi: $f = 1/T$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $f_{\text{cnt}} = 1$ MHz (16-bit, ARR = 65535), tangkapan berturut-turut $C_1 = 65000$ dan $C_2 = 1464$ menghasilkan $\Delta C = (1464 - 65000) \bmod 65536 = 2000$ tick, sehingga $T = 2$ ms ($f = 500$ Hz). Latihan: bagaimana menghindari kesalahan jika sinyal terlalu lambat dan terjadi lebih dari satu overflow? Jawaban: gunakan timer 32-bit atau hitung jumlah overflow di antara dua tangkapan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengukur jarak ultrasonik multikanal.</p>
  <h4>Keterkaitan</h4>
  <p>Diterapkan pada studi kasus tachometer pada Bab 16. Rujukan: STMicroelectronics (2026), Bab 18.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengurangkan $C_2 - C_1$ memakai tipe data bertanda sehingga hasilnya negatif saat terjadi rollover CNT.</p>
</details>
<details><summary><h3>C. Pengukuran lebar pulsa (pulse width) dan duty cycle masukan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas pengukuran lebar pulsa (pulse width) dan duty cycle masukan pada cakupan Bab 7.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengukur durasi HIGH dan total periode sinyal PWM masuk dengan satu pin melalui konfigurasi dual-channel capture.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pergantian polaritas tepi di dalam ISR (metode 1 kanal)</li>
    <li>Konfigurasi PWM Input Mode (2 kanal CCR berbagi 1 pin fisik)</li>
    <li>Perhitungan duty cycle langsung dari rasio $CCR_2 / CCR_1$</li>
    <li>Keuntungan reset CNT otomatis saat tepi naik terdeteksi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Mode PWM Input merutekan satu pin fisik ke dua kanal input capture internal: kanal pertama menangkap tepi naik (periode total) dan mereset CNT, sedangkan kanal kedua menangkap tepi turun (lebar pulsa aktif).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periode: $T = (\text{CCR}_1 + 1) / f_{\text{cnt}}$. Duty cycle: $D = (\text{CCR}_2 / \text{CCR}_1) \times 100\%$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dengan $f_{\text{cnt}} = 1$ MHz, jika $\text{CCR}_1 = 19999$ dan $\text{CCR}_2 = 1500$, maka periode adalah $20$ ms (50 Hz) dan lebar pulsa aktif $1,5$ ms (duty cycle $7,5\%$, posisi tengah servo). Latihan: mengapa mode PWM Input lebih akurat daripada membalik polaritas tepi di dalam ISR? Jawaban: karena tidak ada risiko kehilangan tepi saat pulsa sangat sempit.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengukuran fasa antar dua sinyal sinusoidal.</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan untuk membaca sinyal receiver RC atau sensor ultrasonik HC-SR04. Rujukan: STMicroelectronics (2026), Bab 18.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan polaritas tepi terdeteksi selalu benar tanpa menangani kondisi sinyal konstan 0% atau 100%.</p>
</details>
<details><summary><h3>D. Mode antarmuka encoder kuadratur (A/B) perangkat keras</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas mode antarmuka encoder kuadratur (A/B) perangkat keras pada cakupan Bab 7.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendekode sinyal kuadratur 2-kanal dari encoder rotari secara otomatis termasuk arah putaran dan perkalian x4.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pergeseran fase $90^\circ$ antara sinyal A dan B sebagai penentu arah</li>
    <li>Mode decoding x1, x2, dan x4 (menghitung seluruh tepi A dan B)</li>
    <li>Perubahan otomatis arah hitung CNT (up/down) oleh hardware</li>
    <li>Pemanfaatan indeks Z (bila tersedia) untuk kalibrasi posisi nol</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Mode encoder kuadratur pada timer memakai transisi sinyal A dan B secara langsung untuk menambah atau mengurangi CNT serta membalik arah pencacahan otomatis tanpa satu pun interupsi tepi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Resolusi total pada mode x4: $N_{\text{eff}} = 4 \times \text{PPR}$ (Pulses Per Revolution). Sudut per hitungan: $\Delta\theta = 360^\circ / N_{\text{eff}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: encoder 500 PPR pada mode x4 menghasilkan $2000$ hitungan/putaran ($0,18^\circ$ per hitungan). Jika dalam 0,1 detik CNT bertambah 250, kecepatan putar adalah $(250 / 2000) / 0,1 \times 60 = 75$ RPM. Latihan: mengapa decoder encoder hardware kebal terhadap getaran maju-mundur pada satu tepi? Jawaban: karena setiap goyangan bolak-balik akan langsung naik 1 lalu turun 1 secara simetris.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kinematika robotika atau kontrol PID posisi motor (Buku 26-28).</p>
  <h4>Keterkaitan</h4>
  <p>Diterapkan bersama kendali motor DC pada Bab 9 dan Bab 17. Rujukan: STMicroelectronics (2026), Bab 18.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memasang filter masukan digital pada encoder sehingga derau listrik menambah hitungan palsu.</p>
</details>
<details><summary><h3>E. Mode one-pulse untuk pulsa tunggal presisi dan debounce hibrida</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas mode one-pulse untuk pulsa tunggal presisi dan debounce hibrida pada cakupan Bab 7.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghasilkan satu pulsa dengan lebar dan jeda pasti lalu mematikan timer secara otomatis setelah selesai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan mode kontinu vs one-pulse mode (OPM)</li>
    <li>Kombinasi delay awal (CCR) dan lebar pulsa aktif (ARR - CCR)</li>
    <li>Penerapan one-pulse untuk pemicu pulsa ultrasonik atau triac</li>
    <li>Integrasi one-pulse dengan EXTI untuk jendela blanking</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>One-Pulse Mode (OPM) mengonfigurasi timer agar berhenti otomatis (bit CEN di-reset perangkat keras) segera setelah mencapai Update Event pertama sehingga tepat menghasilkan satu pulsa presisi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jeda awal: $t_{\text{delay}} = \text{CCR} / f_{\text{cnt}}$. Lebar pulsa: $t_{\text{pulse}} = (\text{ARR} + 1 - \text{CCR}) / f_{\text{cnt}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk memicu sensor ultrasonik dengan satu pulsa $10\,\mu\text{s}$ tepat setelah jeda $5\,\mu\text{s}$ pada $f_{\text{cnt}} = 1$ MHz, atur $\text{CCR} = 5$ dan $\text{ARR} = 14$. Latihan: apa keuntungan OPM dibanding memulai dan mematikan timer manual dari ISR? Jawaban: lebar pulsa tidak pernah melar akibat keterlambatan ISR CPU.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rangkaian phase-angle control tegangan AC listrik.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung debounce hibrida pada Bab 3.D. Rujukan: STMicroelectronics (2026), Bab 18.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis ulang CNT dari nol tanpa menyetel bit UG sehingga nilai preload tidak termuat pada pulsa pertama.</p>
</details>
</details>
<details><summary><h2>Bab 8: Dasar Modulasi Lebar Pulsa (PWM) dan Resolusi</h2></summary>
<details><summary><h3>A. Prinsip PWM, frekuensi pembawa, dan duty cycle</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas prinsip PWM, frekuensi pembawa, dan duty cycle pada cakupan Bab 8.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung parameter ARR dan CCR untuk menghasilkan sinyal PWM dengan frekuensi serta duty cycle yang tepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan antara tegangan rata-rata DC dan duty cycle</li>
    <li>Rumus frekuensi PWM pada mode edge-aligned vs center-aligned</li>
    <li>Kondisi khusus duty cycle 0% dan 100%</li>
    <li>Perbedaan mode PWM1 (aktif saat CNT < CCR) dan PWM2</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>PWM (Pulse Width Modulation) mengendalikan daya rata-rata ke beban dengan mengubah rasio waktu aktif (HIGH) terhadap periode total ($D = T_{\text{on}}/T$) pada frekuensi pembawa tetap.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Edge-aligned: $f_{\text{PWM}} = f_{\text{cnt}} / (\text{ARR} + 1)$ dan $D = \text{CCR} / (\text{ARR} + 1)$. Center-aligned: $f_{\text{PWM}} = f_{\text{cnt}} / (2 \cdot \text{ARR})$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $f_{\text{cnt}} = 16$ MHz untuk PWM 20 kHz (edge-aligned), $\text{ARR} = (16\times 10^6 / 20000) - 1 = 799$. Untuk duty cycle 35%, $\text{CCR} = 0,35 \times 800 = 280$. Latihan: berapa tegangan rata-rata keluaran 12 V pada duty cycle 35%? Jawaban: $0,35 \times 12 = 4,2$ V.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas modulasi vektor ruang (SVPWM) tiga fasa.</p>
  <h4>Keterkaitan</h4>
  <p>Mendasari aplikasi LED, servo, dan motor pada Bab 9. Rujukan: Valvano (2011), Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung $D = \text{CCR}/\text{ARR}$ alih-alih $\text{CCR}/(\text{ARR}+1)$ sehingga tidak pernah tepat mencapai 100%.</p>
</details>
<details><summary><h3>B. Trade-off antara frekuensi PWM dan resolusi bit duty cycle</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas trade-off antara frekuensi PWM dan resolusi bit duty cycle pada cakupan Bab 8.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan batas resolusi kontrol daya berdasarkan kecepatan maksimum clock timer dan frekuensi PWM target.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengertian jumlah langkah kontrol = ARR + 1</li>
    <li>Konversi jumlah langkah menjadi bit resolusi ($N = \log_2(\text{ARR} + 1)$)</li>
    <li>Dampak menaikkan frekuensi PWM terhadap penurunan resolusi bit</li>
    <li>Strategi memilih timer pada bus clock tercepat (APB2)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Resolusi PWM menyatakan berapa tingkat duty cycle berbeda yang tersedia; semakin tinggi frekuensi pembawa PWM pada clock timer tetap, semakin kecil nilai ARR dan semakin kasar resolusinya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Resolusi bit: $N = \log_2(f_{\text{cnt}} / f_{\text{PWM}})$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dengan $f_{\text{tim}} = 84$ MHz dan PWM 25 kHz (PSC = 0), tersedia $84\times 10^6 / 25000 = 3360$ langkah atau resolusi $\log_2(3360) \approx 11,7$ bit. Jika frekuensi dinaikkan ke 200 kHz, resolusi turun menjadi $\log_2(420) \approx 8,7$ bit. Latihan: berapa frekuensi maksimum PWM agar resolusi tetap minimal 10 bit (1024 langkah) pada $f_{\text{tim}} = 16$ MHz? Jawaban: $16\times 10^6 / 1024 = 15,625$ kHz.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik high-resolution PWM berbasis delay line (HRTIM).</p>
  <h4>Keterkaitan</h4>
  <p>Dipertimbangkan saat memilih driver motor pada Bab 9.B. Rujukan: STMicroelectronics (2026), Bab 18.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Meminta frekuensi PWM 100 kHz dan resolusi 16-bit secara bersamaan pada mikrokontroler 72 MHz.</p>
</details>
<details><summary><h3>C. Mode edge-aligned vs center-aligned PWM</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas mode edge-aligned vs center-aligned PWM pada cakupan Bab 8.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih mode pencacahan yang sesuai guna menekan riak arus, EMI, dan memicu sampling ADC tepat di tengah pulsa.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Karakteristik bentuk pulsa edge-aligned (gigi gergaji)</li>
    <li>Karakteristik center-aligned (segitiga simetris naik-turun)</li>
    <li>Keunggulan center-aligned dalam meminimalkan harmonisa motor</li>
    <li>Penyelarasan titik tengah pulsa bebas noise switching untuk ADC</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Center-aligned PWM mencacah naik dari 0 ke ARR lalu turun dari ARR ke 0 sehingga seluruh kanal PWM berpusat pada titik waktu yang sama dan memiliki frekuensi pembawa setengah dari edge-aligned untuk nilai ARR yang sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada mode center-aligned: $f_{\text{PWM}} = f_{\text{tim}} / (2 \cdot (\text{PSC}+1) \cdot \text{ARR})$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $f_{\text{cnt}} = 84$ MHz dan $\text{ARR} = 2100$, mode center-aligned menghasilkan $f_{\text{PWM}} = 84\times 10^6 / (2 \times 2100) = 20$ kHz sekaligus memberi puncak aman untuk pemicu ADC. Latihan: mengapa switching edge-aligned lebih bising pada catu daya multi-motor? Jawaban: karena seluruh motor menyala pada saat bersamaan di awal periode.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kontrol berorientasi medan (FOC) PMSM.</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan bersama pemicu ADC otomatis pada Bab 12.D. Rujukan: STMicroelectronics (2026), Bab 18.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memperhitungkan faktor 2 pada rumus frekuensi ketika berpindah dari edge-aligned ke center-aligned.</p>
</details>
<details><summary><h3>D. PWM sebagai pseudo-DAC menggunakan filter lolos rendah RC</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas PWM sebagai pseudo-DAC menggunakan filter lolos rendah RC pada cakupan Bab 8.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengubah sinyal PWM menjadi tegangan DC analog halus dan menghitung riak keluaran versus waktu tanggap filter.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan komponen DC ($D \cdot V_{\text{DD}}$) dari harmonisa frekuensi PWM</li>
    <li>Pemilihan frekuensi cutoff $f_c \ll f_{\text{PWM}}$</li>
    <li>Estimasi amplitudo riak puncak-ke-puncak setelah filter orde 1</li>
    <li>Kebutuhan penyangga op-amp (buffer) agar beban tidak membebani filter</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Filter lolos rendah RC merata-ratakan gelombang kotak PWM sehingga menghasilkan tegangan analog yang sebanding dengan duty cycle, dengan riak sisa yang makin kecil apabila $f_{\text{PWM}}/f_c$ makin besar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Frekuensi cutoff: $f_c = 1/(2\pi R C)$. Pendekatan riak orde-1 pada $D = 50\%$: $V_{\text{ripple,pp}} \approx V_{\text{DD}} / (4 R C f_{\text{PWM}})$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: PWM 20 kHz ($V_{\text{DD}} = 3,3$ V) difilter oleh $R = 10\,\text{k}\Omega, C = 100$ nF ($f_c \approx 159$ Hz) menghasilkan riak maksimum $V_{\text{ripple,pp}} \approx 3,3 / (4 \times 10^4 \times 10^{-7} \times 20000) \approx 41$ mV. Latihan: berapa kali lipat riak berkurang jika $f_{\text{PWM}}$ dinaikkan menjadi 80 kHz? Jawaban: berkurang 4 kali lipat (menjadi sekitar 10 mV).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perancangan filter aktif Sallen-Key orde tinggi.</p>
  <h4>Keterkaitan</h4>
  <p>Dibandingkan dengan DAC sejati pada Bab 13 dan Bab 14. Rujukan: Valvano (2011), Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghubungkan beban berimpedansi rendah (misal $1\,\text{k}\Omega$) langsung ke keluaran RC $10\,\text{k}\Omega$ tanpa buffer.</p>
</details>
<details><summary><h3>E. Sinkronisasi multi-kanal PWM dan pembaruan CCR bebas glitch</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas sinkronisasi multi-kanal PWM dan pembaruan CCR bebas glitch pada cakupan Bab 8.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengubah nilai duty cycle dari beberapa kanal secara serentak tanpa menimbulkan ketimpangan fasa sesaat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aktivasi bit preload `OCxPE` pada setiap kanal compare</li>
    <li>Penggunaan beberapa kanal CCR yang berbagi satu pencacah ARR</li>
    <li>Keunggulan pembaruan serentak bagi jembatan H atau LED RGB</li>
    <li>Verifikasi simetri perubahan duty cycle pada logic analyzer</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Satu timer lanjutan dapat memiliki hingga 4 kanal independen (CCR1-CCR4) yang selalu sinkron fasa karena seluruhnya dibandingkan terhadap pencacah CNT yang sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Aktifkan `OCxPE` pada setiap kanal. 2. Pastikan mode `ARPE` aktif. 3. Perbarui `CCR1..CCR4` berurutan; seluruh nilai baru serentak berlaku pada Update Event berikutnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: LED RGB menggunakan `TIM3_CH1..CH3` pada ARR = 255 dan frekuensi 2 kHz; menulis nilai `(R=200, G=100, B=50)` dengan preload aktif menghindari warna berkedip acak selama transisi. Latihan: apakah satu timer bisa menghasilkan dua frekuensi PWM berbeda di CH1 dan CH2 secara murni? Jawaban: tidak dalam mode PWM standar, karena keduanya berbagi satu ARR.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penjadwalan HRTIM asimetris.</p>
  <h4>Keterkaitan</h4>
  <p>Mendasari pengendalian motor H-bridge pada Bab 9.B. Rujukan: STMicroelectronics (2026), Bab 18.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan `OCxPE = 0` sehingga perubahan duty cycle di tengah siklus memicu pulsa sempit palsu.</p>
</details>
</details>
<details><summary><h2>Bab 9: Aplikasi PWM: LED, Servo, dan Pengendali Motor DC</h2></summary>
<details><summary><h3>A. Peredupan LED linear dengan koreksi gamma</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas peredupan LED linear dengan koreksi gamma pada cakupan Bab 9.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengubah persepsi kecerahan LED agar terasa merata bagi mata manusia sekaligus menghindari kedipan kamera.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan frekuensi PWM minimal di atas 200 Hz hingga 2 kHz</li>
    <li>Karakteristik respons logaritmik mata manusia (hukum Stevens/gamma)</li>
    <li>Penggunaan tabel lookup (LUT) gamma 2,2 untuk efisiensi CPU</li>
    <li>Pencegahan kedipan (flicker) saat perekaman video</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Koreksi gamma memetakan indeks kecerahan perseptual $x \in [0, 1]$ ke nilai duty cycle fisik melalui fungsi pangkat $D = x^{\gamma}$ (umumnya $\gamma \approx 2,2$) sehingga kenaikan dari 10% ke 20% terasa sebanding dengan 80% ke 90%.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Nilai register compare: $\text{CCR} = \text{round}\big((i / N_{\text{step}})^{\gamma} \cdot \text{ARR}\big)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dengan $\text{ARR} = 1000$ dan $\gamma = 2,2$, titik tengah kecerahan perseptual ($x = 0,5$) tidak memakai $\text{CCR} = 500$, melainkan $0,5^{2,2} \times 1000 \approx 218$. Latihan: mengapa PWM LED pada 60 Hz terasa mengganggu meski kadang tidak disadari? Jawaban: karena menyebabkan kelelahan mata dan pola garis hitam (banding) pada kamera.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas driver LED arus konstan analog.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan resolusi PWM dari Bab 8.B. Rujukan: White (2024), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menentukan frekuensi PWM LED terlalu rendah (50-100 Hz) atau menaikkan duty cycle secara linear tanpa koreksi gamma.</p>
</details>
<details><summary><h3>B. Pengendalian kecepatan dan arah motor DC dengan H-bridge</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas pengendalian kecepatan dan arah motor DC dengan H-bridge pada cakupan Bab 9.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih frekuensi PWM sesuai induktansi motor dan memahami mode kendali sign-magnitude vs locked anti-phase.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan frekuensi PWM motor (10-25 kHz) di atas batas pendengaran</li>
    <li>Peran rugi switching MOSFET vs riak arus kumparan motor</li>
    <li>Perbedaan mode coast (Hi-Z) dan brake (hubung singkat kumparan)</li>
    <li>Batas waktu mati (dead-time) untuk mencegah shoot-through jembatan H</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jembatan H (H-bridge) memungkinkan arus mengalir dua arah melewati motor DC. Dead-time adalah jeda singkat di mana transistor atas dan bawah pada satu kaki sama-sama mati guna mencegah hubung singkat rel catu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Riak arus perkiraan pada motor: $\Delta I \approx V_{\text{sup}} D (1 - D) / (L \cdot f_{\text{PWM}})$. Maksimum riak terjadi pada $D = 0,5$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: motor 12 V dengan induktansi $L = 1$ mH dan $f_{\text{PWM}} = 20$ kHz pada $D = 0,5$ memiliki riak arus $\Delta I = 12 \times 0,25 / (0,001 \times 20000) = 0,15$ A. Latihan: mengapa frekuensi PWM motor DC umumnya dipilih 20 kHz daripada 1 kHz? Jawaban: untuk menghilangkan bunyi mendenging bernada tinggi yang terdengar telinga manusia (<20 kHz).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kontrol posisi PID maupun estimasi torsi elektromagnetik.</p>
  <h4>Keterkaitan</h4>
  <p>Memanfaatkan MOSFET (Bab 4.B) dan timer sinkron (Bab 8.E). Rujukan: Valvano (2011), Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah arah pin IN1/IN2 tanpa mematikan PWM atau tanpa dead-time sehingga memicu lonjakan arus shoot-through.</p>
</details>
<details><summary><h3>C. Pengendalian motor servo hobi berbasis pulsa 50 Hz</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas pengendalian motor servo hobi berbasis pulsa 50 Hz pada cakupan Bab 9.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghasilkan pulsa kontrol posisi 1 ms hingga 2 ms secara presisi tinggi tanpa membebani CPU.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Spesifikasi standar servo: periode 20 ms (50 Hz), lebar pulsa 1-2 ms</li>
    <li>Resolusi sudut terhadap langkah tick timer</li>
    <li>Pencegahan jitter yang menyebabkan servo bergetar (hunting)</li>
    <li>Pemisahan catu daya servo arus tinggi dari regulator logika MCU</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Servo hobi membaca lebar pulsa aktif setiap 20 ms sebagai perintah sudut absolut: umumnya $1,0$ ms = $0^\circ$, $1,5$ ms = $90^\circ$, dan $2,0$ ms = $180^\circ$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dengan $f_{\text{cnt}} = 1$ MHz ($1\,\mu\text{s}$/tick): $\text{ARR} = 19999$ (20 ms). Rumus sudut: $\text{CCR} = 1000 + (\theta / 180) \times 1000$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk mengarahkan servo ke sudut $135^\circ$, $\text{CCR} = 1000 + (135/180) \times 1000 = 1750$ tick ($1,75$ ms). Resolusi sudutnya adalah $180^\circ / 1000 = 0,18^\circ$/tick. Latihan: mengapa servo sering membuat mikrokontroler reset saat mulai bergerak? Jawaban: karena lonjakan arus start servo menjatuhkan tegangan catu bersama.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas servo industri berbasis EtherCAT atau Modbus.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan konfigurasi timer prescaler dari Bab 6.B. Rujukan: Valvano (2011), Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Memberi daya beberapa servo langsung dari pin 5 V papan pengembangan mikrokontroler.</p>
</details>
<details><summary><h3>D. Komplementer PWM dan dead-time pada advanced timer</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas komplementer PWM dan dead-time pada advanced timer pada cakupan Bab 9.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan fitur perangkat keras advanced timer (seperti TIM1) untuk menggerakkan setengah jembatan tanpa risiko tembus arus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pasangan keluaran komplementer `CHx` dan `CHxN`</li>
    <li>Pengaturan register `BDTR` untuk panjang dead-time</li>
    <li>Perhitungan waktu mati berdasarkan $t_{\text{off}}$ MOSFET dan driver</li>
    <li>Penerapan masukan Break (`BKIN`) untuk mematikan PWM seketika saat overcurrent</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Advanced timer menambahkan generator dead-time otomatis di antara sinyal `CHx` dan kebalikannya `CHxN` serta pin Break (`BKIN`) yang mematikan keluaran secara asinkron dalam hitungan nanodetik tanpa melibatkan CPU.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih $t_{\text{dead}} > t_{d(\text{off}),\text{maks}} + t_{f,\text{maks}} - t_{d(\text{on}),\text{min}}$ ditambah margin aman (biasanya 100-500 ns).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika transistor memiliki waktu mati maksimum 180 ns dan waktu hidup minimum 40 ns, maka dead-time minimal 140 ns; aman menetapkan 300 ns (sekitar 50 siklus pada 168 MHz). Latihan: apa fungsi pin BKIN pada rangkaian motor? Jawaban: memutus paksa seluruh keluaran PWM di tingkat hardware ketika sensor arus mendeteksi hubung singkat.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain PCB driver gate terisolasi.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup fitur perlindungan daya untuk motor (Bab 9.B). Rujukan: STMicroelectronics (2026), Bab 17 (Advanced-control timers).</p>
  <h4>Kesalahan umum</h4>
  <p>Menetapkan dead-time terlalu pendek sehingga terjadi shoot-through atau terlalu panjang sehingga tegangan motor terdistorsi.</p>
</details>
<details><summary><h3>E. Kendali pemanas (heater) dengan PWM lambat dan SSR</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas kendali pemanas (heater) dengan PWM lambat dan SSR pada cakupan Bab 9.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan frekuensi PWM rendah (0,1-2 Hz) untuk beban termal lambat yang dikendalikan solid-state relay.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konstanta waktu termal yang jauh lebih lambat daripada listrik</li>
    <li>Perbedaan SSR zero-crossing vs random-turn-on</li>
    <li>Pemilihan periode jendela kontrol (time-proportioning control)</li>
    <li>Penggunaan output compare perangkat lunak pada tick 10 ms</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Beban termal seperti pemanas memiliki konstanta waktu orde detik hingga menit sehingga tidak memerlukan PWM kilohertz; periode jendela 1 detik dengan SSR zero-crossing meminimalkan gangguan EMI.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Siklus nyala dalam jendela $T_w$: $t_{\text{on}} = D \cdot T_w$, dibulatkan ke kelipatan setengah siklus AC (10 ms pada jaringan 50 Hz).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pemanas dengan jendela PWM 2 detik pada daya 35% dinyalakan selama $0,35 \times 2 = 0,7$ detik dan dimatikan $1,3$ detik. Latihan: mengapa relay mekanis sebaiknya tidak digerakkan oleh PWM 1 Hz terus-menerus? Jawaban: karena umur mekanis kontak relay cepat habis akibat ratusan ribu siklus per hari.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penyetelan PID suhu (Buku 70-71).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi antarmuka beban daya tinggi (Bab 4.C). Rujukan: White (2024), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan PWM 20 kHz untuk menggerakkan SSR zero-crossing AC 50 Hz sehingga kontrol tidak bekerja.</p>
</details>
</details>
<details><summary><h2>Bab 10: Dasar Konversi Analog-ke-Digital (ADC): Resolusi dan Sampling</h2></summary>
<details><summary><h3>A. Proses kuantisasi, resolusi bit, dan langkah LSB</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas proses kuantisasi, resolusi bit, dan langkah LSB pada cakupan Bab 10.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung tegangan per langkah terkecil (LSB) serta batas error kuantisasi pada ADC 10-bit hingga 16-bit.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengertian resolusi $N$-bit ($2^N$ tingkat diskrit)</li>
    <li>Rumus ukuran langkah tegangan 1 LSB terhadap $V_{\text{ref}}$</li>
    <li>Error kuantisasi ideal ($\pm 0,5$ LSB)</li>
    <li>Peran kestabilan dan derau tegangan referensi $V_{\text{ref}}$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kuantisasi adalah pemetaan rentang tegangan analog kontinu $[0, V_{\text{ref}}]$ ke bilangan bulat diskrit $0$ hingga $2^N - 1$. Langkah terkecil disebut 1 LSB (Least Significant Bit).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ukuran langkah: $\Delta V_{\text{LSB}} = V_{\text{ref}} / 2^N$ (atau $V_{\text{ref}}/(2^N-1)$ untuk skala penuh tepat). Tegangan estimasi: $V_{\text{in}} \approx (\text{kode} / (2^N - 1)) \cdot V_{\text{ref}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ADC 12-bit dengan $V_{\text{ref}} = 3,300$ V memiliki $\Delta V_{\text{LSB}} = 3,3 / 4096 \approx 0,806$ mV. Pembacaan kode 2048 setara $2048/4095 \times 3,3 \approx 1,650$ V. Latihan: berapa resolusi langkah ADC 10-bit pada referensi 5,0 V? Jawaban: $5,0 / 1024 \approx 4,88$ mV.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas arsitektur delta-sigma 24-bit presisi laboratorium.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pengukuran sensor analog pada Bab 12 dan Bab 17. Rujukan: Valvano (2011), Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan rel catu VDD digital yang penuh riak sebagai $V_{\text{ref}}$ saat mengharapkan akurasi 12-bit penuh.</p>
</details>
<details><summary><h3>B. Teorema sampling Nyquist-Shannon dan bahaya aliasing</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas teorema sampling Nyquist-Shannon dan bahaya aliasing pada cakupan Bab 10.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan laju sampling minimum dan merancang filter anti-aliasing sebelum sinyal masuk ke pin ADC.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat Nyquist ($f_s > 2 f_{\text{maks}}$)</li>
    <li>Fenomena aliasing (frekuensi tinggi menyamar menjadi frekuensi rendah)</li>
    <li>Perhitungan frekuensi alias yang terlipat</li>
    <li>Perancangan filter RC anti-aliasing sebelum masukan ADC</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aliasing terjadi ketika sinyal memiliki komponen frekuensi di atas setengah laju sampling ($f_s/2$, frekuensi Nyquist) sehingga komponen tersebut terlipat turun menjadi frekuensi palsu yang tidak dapat dipisahkan lagi secara digital.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Frekuensi alias hasil pelipatan: $f_{\text{alias}} = |f_{\text{in}} - k \cdot f_s|$ dengan $k$ bilangan bulat terdekat sehingga $f_{\text{alias}} \le f_s/2$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sinyal gangguan 900 Hz yang dicuplik pada $f_s = 1000$ Hz akan muncul sebagai sinyal palsu $f_{\text{alias}} = |900 - 1000| = 100$ Hz. Memasang filter RC dengan $f_c = 150$ Hz meredam gangguan 900 Hz sekitar $-15,6$ dB. Latihan: berapa laju sampling minimal untuk merekam getaran hingga 2,5 kHz secara bebas aliasing? Jawaban: minimal di atas $5$ kHz (praktisnya 10-20 kHz agar filter anti-aliasing lebih landai).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas transformasi Fourier cepat (FFT) atau perancangan filter FIR/IIR.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi verifikasi sinyal pada Bab 1.F. Rujukan: Valvano (2011), Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menarik sampel tanpa filter anti-aliasing di dekat motor PWM sehingga riak tinggi muncul sebagai osilasi rendah.</p>
</details>
<details><summary><h3>C. Parameter kualitas ADC nyata: INL, DNL, offset, dan ENOB</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas parameter kualitas ADC nyata: INL, DNL, offset, dan ENOB pada cakupan Bab 10.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan resolusi nominal pada datasheet dari Effective Number of Bits (ENOB) yang benar-benar tercapai di dunia nyata.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengertian error offset dan error penguatan (gain error)</li>
    <li>DNL (Differential Nonlinearity) dan risiko missing code</li>
    <li>INL (Integral Nonlinearity) dan kelurusan kurva konversi</li>
    <li>Hubungan SNR terhadap ENOB</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Meskipun sebuah ADC tertulis 12-bit, gangguan internal, nonlinearitas, dan noise papan sirkuit membatasi ketelitian nyatanya menjadi Effective Number of Bits (ENOB) yang selalu lebih rendah dari $N$ nominal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hubungan SNR terhadap ENOB: $\text{ENOB} = (\text{SNR}_{\text{dB}} - 1,76) / 6,02$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ADC 12-bit memiliki SNR ideal $6,02(12) + 1,76 = 74$ dB. Jika akibat noise papan SNR turun menjadi 62 dB, maka $\text{ENOB} = (62 - 1,76)/6,02 \approx 10,0$ bit. Latihan: jika $|\text{DNL}| > 1$ LSB, cacat apa yang dapat muncul? Jawaban: kode hilang (missing code) atau tanggapan tidak monoton.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metode kalibrasi multikurva tingkat pabrik.</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan saat mengevaluasi hasil oversampling (Bab 12.E). Rujukan: STMicroelectronics (2026), Bab 13 (ADC).</p>
  <h4>Kesalahan umum</h4>
  <p>Membaca 12-bit lalu menampilkan 4 angka di belakang koma seolah seluruh bit bebas dari noise.</p>
</details>
<details><summary><h3>D. Arsitektur SAR ADC internal dan impedansi sumber masukan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas arsitektur SAR ADC internal dan impedansi sumber masukan pada cakupan Bab 10.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung waktu pengisian kapasitor sample-and-hold ($C_{\text{ADC}}$) agar pembacaan tidak melorot saat sumber berimpedansi tinggi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cara kerja Successive Approximation Register (SAR) bit demi bit</li>
    <li>Struktur sakelar $R_{\text{ADC}}$ dan kapasitor pencuplik $C_{\text{ADC}}$</li>
    <li>Pengaruh resistansi sumber tinggi ($R_{\text{sumber}}$) terhadap akurasi</li>
    <li>Solusi penambahan waktu sampling atau kapasitor/op-amp penyangga</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>ADC SAR mencuplik tegangan masukan dengan menghubungkan sumber ke kapasitor internal kecil ($C_{\text{ADC}}$) melalui sakelar ($R_{\text{ADC}}$) selama waktu akuisisi tertentu sebelum proses konversi biner dimulai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk kesalahan settling di bawah $0,5$ LSB pada ADC $N$-bit, waktu akuisisi minimal: $t_{\text{acq}} \ge (N + 1) \ln(2) \cdot (R_{\text{sumber}} + R_{\text{ADC}}) C_{\text{ADC}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk ADC 12-bit ($9,0\tau$), jika $R_{\text{sumber}} = 10\,\text{k}\Omega$, $R_{\text{ADC}} = 1\,\text{k}\Omega$, dan $C_{\text{ADC}} = 5$ pF, dibutuhkan $t_{\text{acq}} \ge 9 \times 11000 \times 5\times 10^{-12} \approx 495$ ns. Latihan: mengapa pembagi tegangan $1\,\text{M}\Omega$ langsung ke pin ADC sering menghasilkan pembacaan salah? Jawaban: karena konstanta waktu RC terlalu besar untuk mengisi $C_{\text{ADC}}$ dalam waktu singkat.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ADC dual-slope atau flash ADC kecepatan gigahertz.</p>
  <h4>Keterkaitan</h4>
  <p>Mendasari pemilihan jumlah siklus `SMPR` pada Bab 11. Rujukan: STMicroelectronics (2026), Bab 13.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan waktu sampling terpendek (misal 3 siklus) ketika membaca pembagi tegangan baterai berimpedansi tinggi.</p>
</details>
<details><summary><h3>E. Pembacaan tegangan di luar rentang dengan pembagi tegangan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas pembacaan tegangan di luar rentang dengan pembagi tegangan pada cakupan Bab 10.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menskalakan tegangan sensor 0-5 V atau baterai 12-24 V agar aman dan akurat masuk ke ADC 0-3,3 V.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan rasio resistor agar tegangan maksimum tepat di bawah $V_{\text{ref}}$</li>
    <li>Keseimbangan impedansi Thevenin vs konsumsi arus diam</li>
    <li>Pengaruh toleransi resistor (1% vs 0,1%) terhadap akurasi akhir</li>
    <li>Pemasangan kapasitor kecil paralel resistor bawah untuk menyuplai arus $C_{\text{ADC}}$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pembagi tegangan ($R_1$ atas, $R_2$ bawah) mengecilkan rentang tegangan masukan sesuai rasio $R_2/(R_1+R_2)$, dengan impedansi keluaran ekuivalen Thevenin $R_{\text{th}} = R_1 \parallel R_2$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tegangan masukan ADC: $V_{\text{ADC}} = V_{\text{in}} \cdot R_2 / (R_1 + R_2)$. Arus diam: $I_q = V_{\text{in}} / (R_1 + R_2)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mengukur baterai hingga 16,8 V dengan ADC 3,3 V memakai $R_1 = 47\,\text{k}\Omega$ dan $R_2 = 10\,\text{k}\Omega$ menghasilkan $V_{\text{ADC,maks}} = 16,8 \times 10/57 = 2,95$ V, arus diam $0,29$ mA, dan $R_{\text{th}} = 8,25\,\text{k}\Omega$. Latihan: apa fungsi kapasitor 10 nF paralel dengan $R_2$? Jawaban: menyaring noise frekuensi tinggi dan memasok muatan sesaat untuk kapasitor $C_{\text{ADC}}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penguat instrumentasi diferensial untuk sensor jembatan Wheatstone.</p>
  <h4>Keterkaitan</h4>
  <p>Diterapkan pada pemantauan baterai pada Bab 17. Rujukan: Valvano (2011), Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan margin tegangan kepala (headroom) sehingga sedikit lonjakan baterai melebihi $V_{\text{ref}}$ atau batas VDD pin.</p>
</details>
</details>
<details><summary><h2>Bab 11: Konfigurasi Waktu Akuisisi, Mode Operasi, dan Pemicu ADC</h2></summary>
<details><summary><h3>A. Menghitung waktu konversi total dan laju sampling maksimum</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas menghitung waktu konversi total dan laju sampling maksimum pada cakupan Bab 11.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggabungkan waktu akuisisi (`SMPR`) dan waktu konversi inti ($N + 0,5$ siklus) untuk mendapatkan laju sampling nyata.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas frekuensi maksimum $f_{\text{ADCCLK}}$ pada datasheet</li>
    <li>Jumlah siklus konversi tetap (misal 12 siklus untuk 12-bit pada STM32F4)</li>
    <li>Rumus waktu total $T_{\text{conv}} = (T_{\text{samp}} + 12) / f_{\text{ADCCLK}}$</li>
    <li>Pemilihan $T_{\text{samp}}$ terpanjang yang masih memenuhi kecepatan target</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap konversi SAR terdiri atas dua tahap berurutan: tahap sampling (mengisi $C_{\text{ADC}}$ selama $T_{\text{samp}}$) dan tahap konversi (menentukan tiap bit selama $\sim N$ siklus clock ADC).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$T_{\text{conv}} = (T_{\text{samp}} + N_{\text{siklus}}) / f_{\text{ADCCLK}}$; laju maksimum $f_{s,\text{maks}} = 1 / T_{\text{conv}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $f_{\text{ADCCLK}} = 21$ MHz, memilih waktu sampling $T_{\text{samp}} = 84$ siklus dan konversi 12 siklus menghasilkan $T_{\text{conv}} = 96 / (21\times 10^6) \approx 4,57\,\mu\text{s}$ ($f_{s,\text{maks}} \approx 218,75$ kS/s). Latihan: mengapa menurunkan prescaler melebihi batas datasheet $f_{\text{ADCCLK}}$ berbahaya? Jawaban: karena komparator internal gagal stabil sehingga nilai bit bawah menjadi acak.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas mode dual/triple interleaved ADC.</p>
  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti syarat settling time pada Bab 10.D. Rujukan: STMicroelectronics (2026), Bab 13.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira $f_{\text{ADCCLK}}$ sama dengan laju sampling akhir tanpa membagi dengan total siklus sampling + konversi.</p>
</details>
<details><summary><h3>B. Mode single-conversion vs continuous conversion</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas mode single-conversion vs continuous conversion pada cakupan Bab 11.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih mode konversi satu kali untuk sensor lambat atau mode kontinu untuk pemantauan aliran sinyal berkecepatan tetap.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemicuan manual bit `SWSTART` pada mode single</li>
    <li>Pengaturan bit `CONT` untuk pengulangan otomatis segera setelah selesai</li>
    <li>Perbedaan konsumsi daya kedua mode pada sistem baterai</li>
    <li>Risiko overrun bila CPU terlambat membaca register data `DR`</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Mode single menjalankan satu konversi lalu berhenti hingga dipicu lagi, sedangkan mode kontinu segera memulai konversi baru begitu konversi sebelumnya selesai tanpa menunggu perintah CPU.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pada mode single, picu `SWSTART`, tunggu flag `EOC` (End of Conversion), lalu baca `DR`. 2. Pada mode kontinu, baca `DR` sebelum waktu $T_{\text{conv}}$ berakhir agar tidak terjadi overrun (`OVR`).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: membaca suhu ruang 1 kali per detik dengan mode single lalu tidur (sleep) menghemat daya jauh di atas 99% dibanding mode kontinu 200 kS/s. Latihan: flag apa yang menandakan CPU terlambat mengambil data lama sebelum tertimpa data baru? Jawaban: flag overrun (`OVR`).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konfigurasi interrupt EOC per kanal.</p>
  <h4>Keterkaitan</h4>
  <p>Bekerja bersama pembacaan multi-kanal (Bab 11.C). Rujukan: STMicroelectronics (2026), Bab 13.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan loop `while(!(ADC->SR & EOC))` tanpa batas timeout sehingga sistem macet bila clock ADC gagal.</p>
</details>
<details><summary><h3>C. Pemindaian multi-kanal (scan mode) dan urutan sekuens</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas pemindaian multi-kanal (scan mode) dan urutan sekuens pada cakupan Bab 11.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membaca beberapa sensor analog secara otomatis berurutan dalam satu pemicu tanpa mengganti mux manual di perangkat lunak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengaturan panjang sekuens (`SQR1:L`) dan urutan kanal (`SQR3..SQR1`)</li>
    <li>Pemakaian waktu sampling berbeda per kanal sesuai impedansi sensor</li>
    <li>Kebutuhan mutlak DMA karena register `DR` hanya satu untuk semua kanal</li>
    <li>Efek crosstalk saat berpindah dari kanal tegangan tinggi ke rendah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Scan mode secara otomatis memutar multiplexer analog melewati daftar kanal yang telah dijadwalkan; namun karena hasil seluruh kanal ditulis ke satu register `DR` yang sama, transfer data harus dikawal oleh DMA.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Waktu satu sapuan penuh $M$ kanal: $T_{\text{scan}} = \sum_{i=1}^{M} (T_{\text{samp},i} + N_{\text{siklus}}) / f_{\text{ADCCLK}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 4 sensor masing-masing memakai $T_{\text{samp}} = 56$ siklus + 12 konversi pada 21 MHz menyelesaikan satu sapuan penuh dalam $4 \times 68 / (21\times 10^6) \approx 12,95\,\mu\text{s}$. Latihan: apa yang terjadi jika scan mode aktif tanpa DMA dan CPU hanya membaca `DR` di akhir? Jawaban: hanya nilai kanal terakhir yang terbaca; kanal sebelumnya tertimpa.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas injected channel group tingkat tinggi.</p>
  <h4>Keterkaitan</h4>
  <p>Mengarah langsung ke pemakaian DMA circular pada Bab 12.A. Rujukan: STMicroelectronics (2026), Bab 13.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengaktifkan scan mode tanpa DMA atau membaca `DR` satu kali dengan mengira isinya berupa array.</p>
</details>
<details><summary><h3>D. Pemicu otomatis ADC dari timer (TRGO) untuk sampling akurat</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas pemicu otomatis ADC dari timer (TRGO) untuk sampling akurat pada cakupan Bab 11.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghilangkan jitter waktu pencuplikan dengan menyambungkan event timer langsung ke pemicu mulai ADC secara perangkat keras.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konfigurasi event keluaran Master Mode timer (`TRGO = Update Event`)</li>
    <li>Pemilihan sumber pemicu eksternal `EXTSEL` pada ADC</li>
    <li>Keunggulan sampling deterministik untuk pemrosesan sinyal (DSP/FFT)</li>
    <li>Penyelarasan titik sampling ADC dengan tengah pulsa PWM</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemicuan timer (`TRGO`) memulai setiap konversi ADC tepat pada interval waktu yang dikendalikan perangkat keras tanpa melewati antrean interupsi CPU sehingga laju sampling benar-benar konstan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Atur timer untuk menghasilkan Update Event tepat di frekuensi sampling $f_s$. 2. Set `MMS = 010` (Update as TRGO). 3. Atur ADC `EXTEN` ke rising edge dari timer tersebut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk mengambil 1000 sampel/detik pada sinyal getaran, timer diatur $f_{\text{cnt}} = 1$ MHz, $\text{ARR} = 999$, sehingga setiap $1000,0\,\mu\text{s}$ tepat satu konversi dimulai. Latihan: mengapa sampling memakai `delay(1)` di loop utama menghasilkan spektrum FFT yang rusak? Jawaban: karena eksekusi kode lain menambah jitter waktu antar sampel.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas arsitektur dual-ADC sinkron arus-tegangan.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan timer (Bab 6) dan scan mode (Bab 11.C). Rujukan: STMicroelectronics (2026), Bab 13.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan `CONT = 1` saat menggunakan pemicu timer sehingga ADC berjalan bebas di luar kendali interval timer.</p>
</details>
<details><summary><h3>E. Analog watchdog untuk deteksi batas bahaya tanpa CPU</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas analog watchdog untuk deteksi batas bahaya tanpa CPU pada cakupan Bab 11.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengonfigurasi komparator digital internal ADC agar langsung memicu interupsi apabila sinyal melewati ambang atas atau bawah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengaturan register batas bawah (`LTR`) dan batas atas (`HTR`)</li>
    <li>Penggunaan pada pemantauan arus lebih motor atau tegangan baterai lemah</li>
    <li>Penerapan bersama scan mode untuk memantau 1 kanal atau semua kanal</li>
    <li>Penghematan beban CPU dibanding perbandingan `if()` di setiap sampel</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Analog watchdog membandingkan setiap hasil konversi ADC terhadap rentang batas $[\text{LTR}, \text{HTR}]$ di tingkat perangkat keras dan segera memicu interupsi `AWD` begitu nilai keluar dari batas aman.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ambang kode: $\text{HTR} = \text{round}((V_{\text{maks}} / V_{\text{ref}}) \cdot (2^N - 1))$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sensor arus menghasilkan $0,1$ V/A dan batas bahaya arus 20 A ($2,0$ V) pada ADC 12-bit ($V_{\text{ref}} = 3,3$ V); set $\text{HTR} = \text{round}((2,0/3,3) \times 4095) = 2482$. Latihan: apa yang terjadi selama arus tetap di bawah 20 A? Jawaban: CPU tidak diganggu oleh satu pun interupsi batas.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas komparator analog eksternal terpisah.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi proteksi perangkat keras pada Bab 9.D. Rujukan: STMicroelectronics (2026), Bab 13.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memperbarui nilai `LTR/HTR` saat berpindah dari resolusi 12-bit ke 10-bit.</p>
</details>
</details>
<details><summary><h2>Bab 12: Otomasi ADC dengan DMA, Penyaringan, dan Oversampling</h2></summary>
<details><summary><h3>A. Akuisisi ADC bebas beban CPU memakai DMA circular buffer</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas akuisisi ADC bebas beban CPU memakai DMA circular buffer pada cakupan Bab 12.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyalin ratusan sampel dari register `DR` ADC ke array SRAM secara otomatis tanpa keterlibatan CPU.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konfigurasi arah transfer peripheral-ke-memory</li>
    <li>Pengaturan ukuran data (half-word 16-bit) dan kenaikan alamat memori</li>
    <li>Mode circular agar penunjuk memori otomatis kembali ke indeks 0</li>
    <li>Penggunaan interupsi half-transfer (HT) dan transfer-complete (TC) untuk double buffering</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>DMA (Direct Memory Access) memindahkan setiap hasil konversi ADC langsung ke array RAM di belakang layar; mode circular dipadukan dengan interupsi HT/TC memungkinkan CPU memproses separuh buffer sementara separuh lain diisi data baru.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Beban CPU dengan double buffer ukuran $2B$ pada laju $f_s$: frekuensi interupsi turun dari $f_s$ menjadi $f_s / B$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: merekam 10 kS/s memakai double buffer 200 sampel ($B = 100$) hanya memicu interupsi CPU sebanyak $10000 / 100 = 100$ kali/detik (tiap 10 ms), bukan 10.000 kali/detik. Latihan: mengapa mode increment alamat periferal harus dimatikan (`PINC = 0`)? Jawaban: karena seluruh hasil konversi selalu berasal dari alamat tunggal register `DR`.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas DMA memory-to-memory untuk grafis layar.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi standar baku pemrosesan data pada Bab 17. Rujukan: STMicroelectronics (2026), Bab 10 (DMA).</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan ukuran buffer terlalu kecil sehingga CPU belum selesai mengolah separuh buffer saat DMA sudah menimpanya.</p>
</details>
<details><summary><h3>B. Penapisan noise digital sederhana: rata-rata bergerak dan median</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas penapisan noise digital sederhana: rata-rata bergerak dan median pada cakupan Bab 12.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merendam fluktuasi bacaan sensor dengan algoritma ringan yang cocok untuk mikrokontroler terbatas RAM.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan filter rata-rata bergerak (moving average) dan median</li>
    <li>Kekuatan filter median dalam membuang lonjakan tunggal (spike/outlier)</li>
    <li>Efisiensi komputasi memakai penjumlahan berjalan (running sum)</li>
    <li>Tenggang waktu respons (group delay) akibat panjang jendela $M$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Filter moving average meratakan $M$ sampel terakhir untuk menekan noise acak Gaussian sebesar $\sqrt{M}$, sedangkan filter median mengurutkan jendela kecil (misal 3 atau 5) untuk membuang gangguan lonjakan impulsif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Moving average: $y[n] = (S[n-1] - x[n-M] + x[n]) / M$. Pengurangan simpangan baku noise putih: $\sigma_y = \sigma_x / \sqrt{M}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: merata-ratakan $M = 16$ sampel mengurangi simpangan baku noise menjadi $1/\sqrt{16} = 1/4$ ($25\%$). Latihan: jika satu sampel tiba-tiba melonjak menjadi 4095 akibat percikan relay di antara nilai normal ~1000, filter mana yang lebih bersih? Jawaban: filter median (misal jendela 3 atau 5) membuang nilai 4095 secara total.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perancangan filter IIR Butterworth atau Kalman filter.</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan pada pemrosesan sinyal sensor Bab 17. Rujukan: White (2024), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan pembagian bilangan float di dalam ISR padahal panjang jendela $M = 2^k$ dapat memakai bit-shift kanan (`>> k`).</p>
</details>
<details><summary><h3>C. Filter Exponential Moving Average (EMA) hemat memori</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas filter Exponential Moving Average (EMA) hemat memori pada cakupan Bab 12.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghaluskan data sensor dengan hanya menyimpan satu nilai kondisi sebelumnya di RAM.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan rekursif EMA orde-1</li>
    <li>Pemetaan parameter $\alpha$ terhadap konstanta waktu filter</li>
    <li>Implementasi fixed-point bebas float memakai pergeseran bit</li>
    <li>Keunggulan hemat RAM dibanding ring buffer panjang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>EMA adalah filter IIR orde-1 paling sederhana yang hanya membutuhkan 1 variabel akumulator di RAM untuk memperbarui estimasi halus setiap kali sampel baru masuk.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$y[n] = \alpha\,x[n] + (1 - \alpha)\,y[n-1]$, dengan $0 < \alpha \le 1$. Pada laju sampling $f_s$, frekuensi cutoff kira-kira $f_c \approx \alpha f_s / (2\pi)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: memilih $\alpha = 1/8 = 0,125$ pada $f_s = 100$ Hz memberi $f_c \approx 2$ Hz dan dapat ditulis cepat sebagai `y = y + ((x - y) >> 3)` memakai bilangan bulat berskala. Latihan: berapa byte RAM yang dibutuhkan untuk memfilter 1 sensor dengan EMA? Jawaban: hanya 1 variabel (2 hingga 4 byte).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas efek pembulatan truncation pada fixed-point presisi rendah.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pilihan filter pada Bab 12.B. Rujukan: White (2024), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memperbesar skala (shift kiri) sebelum melakukan EMA bilangan bulat sehingga selisih kecil selalu terpotong menjadi nol.</p>
</details>
<details><summary><h3>D. Oversampling dan desimasi untuk menambah resolusi efektif</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas oversampling dan desimasi untuk menambah resolusi efektif pada cakupan Bab 12.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menaikkan resolusi ADC 12-bit menjadi 13-bit atau 14-bit secara matematis dengan mengorbankan kecepatan sampling.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat mutlak keberadaan noise acak kecil (minimal $\sim 1$ LSB) atau dither</li>
    <li>Rumus kebutuhan $4^w$ sampel untuk tambahan $w$ bit resolusi</li>
    <li>Proses penjumlahan lalu pergeseran kanan $w$ bit (bukan rata-rata biasa)</li>
    <li>Peningkatan SNR teoritis sebesar 6 dB per tambahan 1 bit</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Oversampling dan desimasi menjumlahkan $4^w$ sampel berurutan yang mengandung sedikit noise acak lalu membagi hasilnya dengan $2^w$ (shift kanan $w$ bit) untuk mendapatkan tambahan $w$ bit resolusi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk menambah $w$ bit: kumpulkan $M = 4^w$ sampel, lalu $y_{\text{baru}} = (\sum_{k=1}^{4^w} x_k) \gg w$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk meningkatkan ADC 12-bit menjadi 14-bit ($w = 2$), jumlahkan $4^2 = 16$ sampel lalu geser kanan 2 bit (bagi 4). Laju keluaran efektif turun dari 16 kS/s menjadi 1 kS/s. Latihan: apakah oversampling berhasil menambah resolusi pada sinyal DC yang benar-benar bebas noise? Jawaban: tidak, karena seluruh 16 sampel akan bernilai sama persis sehingga informasi sub-LSB tidak muncul.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas modulator delta-sigma tingkat silikon.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaitkan batas ENOB pada Bab 10.C. Rujukan: STMicroelectronics (2026), Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi jumlah 16 sampel dengan 16 (rata-rata) alih-alih 4 (`>> 2`), sehingga bit tambahan langsung hilang.</p>
</details>
<details><summary><h3>E. Kalibrasi offset dan penguatan (gain) dua titik</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas kalibrasi offset dan penguatan (gain) dua titik pada cakupan Bab 12.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengoreksi penyimpangan sistematis rangkaian pengkondisi sinyal sensor dengan persamaan garis lurus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengukuran titik nol (offset) dan titik skala penuh (referensi presisi)</li>
    <li>Penyimpanan koefisien kalibrasi di memori non-volatil</li>
    <li>Perhitungan kemiringan $m$ dan perpotongan $c$</li>
    <li>Penerapan pembatasan (clamping) nilai akhir agar tidak keluar rentang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kalibrasi dua titik menghapus kesalahan linear sistematis (offset dan gain) dari gabungan sensor, resistor pembagi, op-amp, dan ADC menggunakan dua nilai acuan yang diketahui secara pasti.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$y_{\text{kal}} = m \cdot x + c$, dengan $m = (y_2 - y_1) / (x_2 - x_1)$ dan $c = y_1 - m \cdot x_1$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sensor tekanan 0-10 bar membaca kode 200 saat 0 bar dan kode 3800 saat 10 bar; maka $m = 10 / 3600 \approx 0,002778$ bar/kode dan $c = -0,556$ bar. Kode 2000 menghasilkan $5,00$ bar. Latihan: kapan kalibrasi dua titik saja tidak memadai? Jawaban: ketika sensor bersifat sangat nonlinear seperti termistor NTC.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pencocokan polinomial atau tabel interpolasi NTC.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup rangkaian pengolahan ADC sebelum masuk ke DAC (Bab 13). Rujukan: White (2024), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai nilai $x_1 = 0$ secara asumsi tanpa benar-benar mengukur kode keluaran nol aktual.</p>
</details>
</details>
<details><summary><h2>Bab 13: Arsitektur Konverter Digital-ke-Analog (DAC)</h2></summary>
<details><summary><h3>A. Prinsip kerja DAC, resolusi, dan tangga tegangan keluaran</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas prinsip kerja DAC, resolusi, dan tangga tegangan keluaran pada cakupan Bab 13.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung tegangan keluaran DAC 8-bit hingga 12-bit dan memahami batasan rel tegangan (rail-to-rail).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan keluaran DAC sejati vs PWM terfilter</li>
    <li>Hubungan linear antara kode digital dan tegangan keluaran</li>
    <li>Rentang keluaran aktual buffer internal (tidak selalu tepat 0 V hingga VDD)</li>
    <li>Penggunaan DAC untuk set-point analog, audio, dan kalibrasi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>DAC mengubah kode biner digital menjadi tegangan atau arus analog kontinu secara langsung tanpa harus merata-ratakan gelombang kotak seperti PWM.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tegangan keluaran ideal unipolar: $V_{\text{out}} = (\text{kode} / 2^N) \cdot V_{\text{ref}}$ (atau pembagi $2^N - 1$ tergantung arsitektur datasheet).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: DAC 12-bit dengan $V_{\text{ref}} = 3,3$ V pada kode 1024 mengeluarkan $V_{\text{out}} = (1024/4096) \times 3,3 = 0,825$ V. Latihan: berapa ukuran langkah minimum DAC 12-bit pada $V_{\text{ref}} = 3,3$ V? Jawaban: $3,3 / 4096 \approx 0,806$ mV.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas DAC arus 16-bit untuk aplikasi instrumen presisi.</p>
  <h4>Keterkaitan</h4>
  <p>Dibandingkan langsung dengan pseudo-DAC PWM pada Bab 8.D. Rujukan: Valvano (2011), Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengharapkan keluaran DAC ber-buffer internal menyentuh tepat 0,000 V atau 3,300 V penuh.</p>
</details>
<details><summary><h3>B. Arsitektur jaringan tangga R-2R dan string resistor</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas arsitektur jaringan tangga R-2R dan string resistor pada cakupan Bab 13.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami dua struktur perangkat keras utama pembentuk tegangan analog diskrit di dalam IC maupun rangkaian luar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kelebihan tangga R-2R yang hanya membutuhkan dua nilai resistor ($R$ dan $2R$)</li>
    <li>Sensitivitas R-2R terhadap kecocokan rasio resistor</li>
    <li>Struktur string resistor (Kelvin divider) yang menjamin sifat monoton</li>
    <li>Alasan DAC internal MCU sering memakai string resistor</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tangga R-2R menyusun pembagi arus biner dengan hanya dua nilai resistor sehingga mudah dibuat hingga 12-bit, sedangkan string resistor menyusun $2^N$ resistor seri dengan sakelar pemilihan yang selalu monoton.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada R-2R ideal 4-bit: $V_{\text{out}} = V_{\text{ref}} \cdot (b_3/2 + b_2/4 + b_1/8 + b_0/16)$. Rasio ketelitian resistor harus lebih baik dari $1/2^{N+1}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: DAC R-2R 4-bit dengan $V_{\text{ref}} = 4,0$ V dan masukan `1010` menghasilkan $4,0 \times (1/2 + 0 + 1/8 + 0) = 2,50$ V. Latihan: berapa toleransi maksimum resistor untuk menjamin ketelitian 8-bit ($1/512$)? Jawaban: sekitar $0,19\%$ atau lebih baik (pakai resistor $0,1\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain layout silikon resistor terintegrasi.</p>
  <h4>Keterkaitan</h4>
  <p>Mendasari pemilihan DAC eksternal maupun internal. Rujukan: Valvano (2011), Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Merakit DAC R-2R 10-bit di breadboard memakai resistor toleransi 5% sehingga hasil konversi melompat tidak monoton.</p>
</details>
<details><summary><h3>C. Waktu settling, slew rate, dan energi glitch transisi kode</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas waktu settling, slew rate, dan energi glitch transisi kode pada cakupan Bab 13.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengevaluasi seberapa cepat keluaran DAC mencapai nilai stabil baru ketika kode melompat besar (misal transisi tengah skala).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi settling time (biasanya menuju pita $\pm 0,5$ LSB)</li>
    <li>Pengaruh slew rate penguat buffer keluaran internal</li>
    <li>Penyebab lonjakan sesaat (glitch) pada transisi `0111` ke `1000`</li>
    <li>Batas frekuensi gelombang keluaran bersih maksimum</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Settling time adalah waktu yang dibutuhkan keluaran DAC sejak data baru dimuat hingga tegangan stabil dalam pita error tertentu (misal $\pm 0,5$ LSB atau $\pm 1\%$ skala penuh).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Laju update maksimum yang masih sempat stabil: $f_{\text{upd,maks}} \le 1 / t_{\text{settle}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: DAC internal STM32F4 dengan $t_{\text{settle}} \approx 3\,\mu\text{s}$ (dengan buffer aktif) mendukung laju pembaruan hingga sekitar 330 kS/s; untuk gelombang sinus halus 20 sampel/siklus, frekuensi sinus praktisnya sekitar $16,5$ kHz. Latihan: kapan glitch kode paling besar terjadi pada DAC biner? Jawaban: saat transisi mayor di tengah skala (semua bit berubah serentak, misal `01111111` ke `10000000`).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik deglitcher sample-and-hold eksternal.</p>
  <h4>Keterkaitan</h4>
  <p>Memengaruhi pemilihan filter rekonstruksi pada Bab 14. Rujukan: STMicroelectronics (2026), Bab 14 (DAC).</p>
  <h4>Kesalahan umum</h4>
  <p>Memperbarui register DAC pada 2 MS/s padahal buffer keluaran hanya mampu settling dalam $3\,\mu\text{s}$.</p>
</details>
<details><summary><h3>D. Buffer keluaran DAC dan kemampuan arus beban</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas buffer keluaran DAC dan kemampuan arus beban pada cakupan Bab 13.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan kapan buffer internal cukup dan kapan perlu menambahkan op-amp penguat penyangga eksternal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Impedansi keluaran tinggi ketika buffer internal dimatikan</li>
    <li>Batas beban resistif dan kapasitif maksimum buffer internal (misal $R_L \ge 5\,\text{k}\Omega$, $C_L \le 50$ pF)</li>
    <li>Dampak mematikan buffer guna mencapai tegangan lebih dekat ke rel 0 V</li>
    <li>Penggunaan op-amp voltage follower untuk beban berimpedansi rendah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Buffer internal DAC menurunkan impedansi keluaran agar mampu menggerakkan masukan rangkaian lain, tetapi tetap tidak dirancang untuk menggerakkan beban arus besar seperti speaker atau katup langsung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Agar penurunan tegangan $< 1\%$, pastikan $R_{\text{beban}} \ge 100 \cdot R_{\text{out}}$ (pada mode buffer mati, $R_{\text{out}}$ dapat mencapai belasan $\text{k}\Omega$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: DAC STM32F4 dengan buffer aktif mensyaratkan beban minimal $R_L = 5\,\text{k}\Omega$; menghubungkan speaker $8\,\Omega$ langsung akan menjatuhkan tegangan hingga mendekati 0 V. Latihan: apa keuntungan memasang op-amp rail-to-rail eksternal setelah DAC tanpa buffer? Jawaban: mendapat rentang penuh mendekati 0 V sekaligus kemampuan arus beban lebih tinggi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penguat daya audio kelas AB atau kelas D.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi syarat beban pada Bab 13.A. Rujukan: STMicroelectronics (2026), Bab 14.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira pin keluaran DAC mampu menyalakan motor kecil atau lampu pijar secara langsung.</p>
</details>
<details><summary><h3>E. Zero-order hold dan penataan spektrum sinyal keluaran</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas zero-order hold dan penataan spektrum sinyal keluaran pada cakupan Bab 13.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami mengapa keluaran DAC berbentuk tangga (staircase) dan dampaknya terhadap harmonisa frekuensi tinggi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Karakteristik respons frekuensi fungsi sinc akibat zero-order hold</li>
    <li>Munculnya replika frekuensi di sekitar kelipatan $f_s$</li>
    <li>Penghalusan bentuk tangga memakai filter rekonstruksi</li>
    <li>Aturan rasio oversampling praktis (16x hingga 64x frekuensi sinyal)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>DAC mempertahankan tegangan yang sama hingga sampel berikutnya tiba (zero-order hold) sehingga keluaran fisiknya berupa tangga yang mengandung energi harmonisa di sekitar kelipatan laju update $f_s$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pelemahan amplitudo sinc pada frekuensi sinyal $f$: $|H(f)| = |\text{sinc}(f / f_s)| = |\sin(\pi f/f_s)/(\pi f/f_s)|$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menghasilkan gelombang sinus 1 kHz dengan laju update 4 kS/s menghasilkan sudut tangga sangat kasar (4 titik/gelombang) dan replika kuat di 3 kHz. Menaikkan $f_s$ ke 32 kS/s mendorong replika pertama ke 31 kHz sehingga mudah dibuang filter RC sederhana. Latihan: berapa kali lipat sampel per periode yang ideal untuk sinyal sinus halus sebelum difilter? Jawaban: minimal 20 hingga 64 sampel per periode.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas koreksi pre-emphasis digital invers sinc.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan langsung ke Bab 14 (pembangkitan gelombang). Rujukan: Valvano (2011), Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menguji keluaran gelombang sinus hanya pada 4 sampel/siklus lalu menganggap bentuk kotaknya sebagai cacat IC.</p>
</details>
</details>
<details><summary><h2>Bab 14: Pembangkitan Gelombang dengan DAC, Timer, dan DMA</h2></summary>
<details><summary><h3>A. Tabel lookup (LUT) gelombang sinus, segitiga, dan gigi gergaji</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas tabel lookup (LUT) gelombang sinus, segitiga, dan gigi gergaji pada cakupan Bab 14.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyimpan satu siklus gelombang ke array konstanta di Flash untuk diumpankan ke DAC secara cepat tanpa fungsi `sin()` waktu-nyata.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembuatan array integer 12-bit dengan offset DC di tengah skala</li>
    <li>Penggunaan kata kunci `const` agar tabel tersimpan di Flash (menghemat SRAM)</li>
    <li>Perbandingan ketelitian dan ukuran tabel (64 vs 256 titik)</li>
    <li>Pengaturan amplitudo dan offset DC dinamis</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tabel lookup (LUT) menghitung nilai fungsi matematika saat kompilasi/perancangan dan menyimpannya di memori Flash sehingga pembacaan tiap sampel waktu-nyata hanya membutuhkan satu akses indeks array.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Nilai sampel ke-$k$ dari $M$ titik: $y[k] = \text{round}\big(2047 + A \cdot \sin(2\pi k / M)\big)$ untuk DAC 12-bit dengan $0 \le A \le 2047$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menyimpan LUT sinus 256 titik dalam tipe `uint16_t` hanya memakan $256 \times 2 = 512$ byte memori Flash. Latihan: mengapa titik tengah offset diletakkan di 2047 pada DAC unipolar 12-bit? Jawaban: karena DAC unipolar tidak dapat mengeluarkan tegangan negatif.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kompresi tabel seperempat gelombang.</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan bersama pemicu timer dan DMA pada Bab 14.B. Rujukan: Valvano (2011), Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Memanggil fungsi `sin()` floating-point di dalam ISR frekuensi tinggi padahal satu LUT Flash 50x lebih cepat.</p>
</details>
<details><summary><h3>B. Streaming gelombang kontinu berbasis timer TRGO dan DMA</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas streaming gelombang kontinu berbasis timer TRGO dan DMA pada cakupan Bab 14.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghasilkan gelombang analog halus terus-menerus tanpa membebani CPU sedikit pun.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyelarasan trigger Update Event timer ke kanal DAC</li>
    <li>Konfigurasi DMA circular dari SRAM/Flash ke register `DAC->DHR12R1`</li>
    <li>Perhitungan frekuensi gelombang akhir $f_{\text{wave}} = f_s / M$</li>
    <li>Uji kestabilan gelombang saat CPU sibuk menjalankan tugas lain</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dengan memasangkan timer TRGO dan DMA circular, nilai dari LUT dipindahkan secara otomatis ke DAC setiap tick timer sehingga CPU tetap 0% terbebani selama pembangkitan gelombang berlangsung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$f_{\text{wave}} = f_{\text{tim}} / ((\text{PSC}+1) \cdot (\text{ARR}+1) \cdot M)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dengan $f_{\text{tim}} = 84$ MHz, $\text{PSC} = 0$, $\text{ARR} = 327$ ($f_s \approx 256,1$ kS/s), dan LUT $M = 256$ titik, keluaran sinus memiliki frekuensi $256100 / 256 \approx 1000,4$ Hz. Latihan: bagaimana menaikkan frekuensi gelombang menjadi 2 kHz tanpa mengubah isi LUT? Jawaban: bagi nilai `(ARR + 1)` menjadi dua (menjadi 163) agar laju sampling berlipat ganda.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas audio stereo I2S.</p>
  <h4>Keterkaitan</h4>
  <p>Pasangan simetris dari ADC+DMA pada Bab 12.A. Rujukan: STMicroelectronics (2026), Bab 14.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah ukuran LUT saat DMA circular masih aktif tanpa menghentikan kanal DMA terlebih dahulu.</p>
</details>
<details><summary><h3>C. Filter rekonstruksi RC/op-amp untuk menghaluskan tangga DAC</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas filter rekonstruksi RC/op-amp untuk menghaluskan tangga DAC pada cakupan Bab 14.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merancang filter lolos rendah setelah keluaran DAC untuk membuang frekuensi undakan sampling $f_s$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan frekuensi cutoff di antara $f_{\text{wave}}$ dan $f_s$</li>
    <li>Redaman harmonisa orde-1 ($-20$ dB/dekade) vs orde-2 ($-40$ dB/dekade)</li>
    <li>Perhitungan komponen RC standar</li>
    <li>Evaluasi penurunan amplitudo pada frekuensi gelombang tertinggi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Filter rekonstruksi menghapus komponen tangga di frekuensi sampling $f_s$ dan kelipatannya sembari membiarkan frekuensi gelombang utama $f_{\text{wave}}$ lewat dengan pelemahan minimal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cutoff RC: $f_c = 1/(2\pi RC)$. Redaman pada frekuensi $f$: $|H(f)| = 1 / \sqrt{1 + (f/f_c)^2}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: gelombang 1 kHz pada laju $f_s = 100$ kS/s dilewatkan ke filter RC dengan $f_c = 5$ kHz ($R = 3,3\,\text{k}\Omega, C = 10$ nF, $f_c \approx 4,82$ kHz): sinyal 1 kHz turun hanya $-0,18$ dB sementara replika 100 kHz diredam $-26,3$ dB. Latihan: apa yang terjadi jika $f_c$ dipilih terlalu dekat ke 1 kHz (misal 1 kHz)? Jawaban: amplitudo sinus 1 kHz ikut turun 3 dB ($70,7\%$) dan fasa bergeser $45^\circ$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas filter eliptik Chebyshev orde tinggi.</p>
  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti zero-order hold pada Bab 13.E. Rujukan: Valvano (2011), Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Meletakkan filter RC tepat di frekuensi gelombang sehingga amplitudo keluaran menyusut jauh dari target.</p>
</details>
<details><summary><h3>D. Direct Digital Synthesis (DDS) sederhana dengan phase accumulator</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas direct Digital Synthesis (DDS) sederhana dengan phase accumulator pada cakupan Bab 14.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengubah frekuensi keluaran dengan resolusi sangat halus tanpa perlu mengubah prescaler atau ARR timer.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep phase accumulator 32-bit dan tuning word</li>
    <li>Pemetaan MSB akumulator sebagai indeks tabel LUT</li>
    <li>Resolusi frekuensi sub-hertz pada laju sampling tetap</li>
    <li>Kemudahan menyapu frekuensi (sweep) secara mulus</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>DDS memakai laju sampling timer yang selalu tetap, tetapi menambahkan angka `phase_increment` ke akumulator fasa 32-bit di tiap tick; bagian bit teratasnya dipakai memilih sampel dari LUT.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$f_{\text{out}} = (\text{phase\_inc} / 2^{32}) \cdot f_s$. Resolusi frekuensi minimum: $\Delta f = f_s / 2^{32}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $f_s = 100$ kS/s, resolusi frekuensi adalah $100000 / 2^{32} \approx 0,000023$ Hz. Untuk mengeluarkan 440 Hz (nada A4), $\text{phase\_inc} = \text{round}(440 \times 2^{32} / 100000) = 18897856$. Latihan: apa keuntungan utama DDS dibanding mengubah nilai ARR timer? Jawaban: perubahan frekuensi mulus tanpa klik fasa dan resolusi sangat rapat.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas IC DDS RF ratusan megahertz.</p>
  <h4>Keterkaitan</h4>
  <p>Mengembangkan penggunaan LUT pada Bab 14.A. Rujukan: White (2024), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah `phase_inc` tanpa membatasi frekuensi keluaran di bawah batas Nyquist $f_s/2$.</p>
</details>
<details><summary><h3>E. Pembangkitan noise putih (PRNG) dan dither untuk pengujian</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas pembangkitan noise putih (PRNG) dan dither untuk pengujian pada cakupan Bab 14.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan generator bilangan acak semu (LFSR) pada DAC guna menghasilkan noise terkendali untuk dither atau uji sistem.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep Linear Feedback Shift Register (LFSR) ringan</li>
    <li>Pencampuran sinyal noise kecil ke ADC untuk dither oversampling</li>
    <li>Pengujian respons frekuensi sistem dengan sweep atau noise putih</li>
    <li>Keterbatasan spektrum LFSR pendek</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>LFSR menghasilkan deretan bit acak semu hanya dengan beberapa operasi pergeseran dan XOR, sangat cocok dijalankan cepat pada mikrokontroler tanpa pengali perangkat keras.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Siapkan seed non-nol (misal `0xACE1`). 2. Geser dan XOR sesuai polinomial primitif (misal 16-bit taps 16, 14, 13, 11). 3. Skala hasil ke rentang tegangan target.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menambahkan dither segitiga atau acak beramplitudo $\sim 1$ LSB ($\approx 0,8$ mV pada ADC 12-bit 3,3 V) memungkinkan sinyal DC stabil menikmati manfaat oversampling Bab 12.D. Latihan: mengapa seed LFSR tidak boleh bernilai 0? Jawaban: karena operasi XOR terhadap nol hanya akan terus menghasilkan nol.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kriptografi atau TRNG perangkat keras.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung syarat noise acak oversampling pada Bab 12.D. Rujukan: White (2024), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menetapkan seed awal `0x0000` sehingga generator LFSR macet permanen di angka nol.</p>
</details>
</details>
<details><summary><h2>Bab 15: Arsitektur Driver Periferal, HAL vs Register, dan Isolasi Kesalahan</h2></summary>
<details><summary><h3>A. Perbandingan pendekatan akses register langsung, LL, dan HAL</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas perbandingan pendekatan akses register langsung, LL, dan HAL pada cakupan Bab 15.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih lapisan abstraksi perangkat lunak yang seimbang antara kecepatan eksekusi, ukuran Flash, dan portabilitas kode.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kelebihan akses register langsung (efisien siklus dan ukuran kode)</li>
    <li>Peran pustaka Low-Layer (LL) sebagai pembungkus tipis register</li>
    <li>Kemudahan dan biaya overhead dari pustaka HAL (Hardware Abstraction Layer)</li>
    <li>Strategi hibrida: HAL untuk inisialisasi, register/LL di dalam ISR cepat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>HAL menyediakan API seragam lintas keluarga chip dengan banyak pengecekan aman sehingga mudah dipelajari, tetapi memiliki overhead siklus yang lebih besar dibandingkan akses register langsung atau pustaka LL.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan HAL untuk konfigurasi awal (tidak kritis waktu). 2. Gunakan register langsung (`BSRR`, `CCR`) atau LL di dalam ISR berfrekuensi tinggi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: toggle satu pin GPIO melalui `HAL_GPIO_TogglePin()` memakan puluhan siklus CPU (karena pengecekan parameter dan pembacaan `ODR`), sedangkan `GPIOA->BSRR` selesai dalam 1-2 siklus. Latihan: kapan kode portabel HAL lebih menguntungkan? Jawaban: ketika proyek harus berpindah seri mikrokontroler dengan tenggat waktu pengembangan ketat.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sistem operasi Linux embedded atau device tree.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan disiplin kode periferal pada Bab 2-14. Rujukan: White (2024), Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebarkan panggilan API HAL berat ke dalam ISR 100 kHz sehingga CPU kewalahan.</p>
</details>
<details><summary><h3>B. Desain antarmuka driver (init, read, write, ioctl) yang modular</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas desain antarmuka driver (init, read, write, ioctl) yang modular pada cakupan Bab 15.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memisahkan logika aplikasi mesin dari detail pin fisik dan register chip menggunakan pola lapisan adapter.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyembunyian struktur register di balik file `.c` driver khusus</li>
    <li>Pemetaan konfigurasi pin pada satu file header konfigurasi papan (`board_pins.h`)</li>
    <li>Penulisan fungsi pengembalian kode status error eksplisit</li>
    <li>Kemudahan pengujian logika aplikasi dengan mock driver di komputer</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Modularisasi driver memisahkan logika pengendalian (misal 'nyalakan pompa') dari detail perangkat keras (misal 'set PA5 high') sehingga perubahan pin PCB hanya memengaruhi satu file konfigurasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Definisikan struct antarmuka fungsi (`init`, `set`, `get`). 2. Pisahkan konfigurasi perangkat keras dari algoritma kendali. 3. Pastikan setiap driver mengembalikan status `OK/ERR/TIMEOUT`.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mengganti motor driver dari PWM `TIM1_CH1` ke `TIM3_CH2` cukup mengedit satu definisi struct konfigurasi di `board_pins.h` tanpa menyentuh satu baris pun kode pengendali kecepatan. Latihan: apa keuntungan memisahkan driver dalam pengujian unit di PC? Jawaban: kita dapat mengganti driver hardware dengan tiruan (stub/mock) tanpa membutuhkan papan PCB fisik.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pola desain perangkat lunak berorientasi objek kompleks.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi tata letak proyek pada sistem tertanam. Rujukan: White (2024), Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis alamat register keras seperti `GPIOA->BSRR` secara tersebar di puluhan file logika aplikasi.</p>
</details>
<details><summary><h3>C. Konfigurasi brownout, watchdog, dan verifikasi register kritis</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas konfigurasi brownout, watchdog, dan verifikasi register kritis pada cakupan Bab 15.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjaga agar periferal dan keluaran mesin tidak terkunci pada kondisi salah akibat gangguan transien listrik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Peran Independent Watchdog (IWDG) berbasis osilator internal terpisah</li>
    <li>Pengaturan waktu timeout watchdog terhadap durasi maksimum loop utama</li>
    <li>Penyegaran watchdog hanya di satu tempat yang membuktikan seluruh modul sehat</li>
    <li>Deteksi brownout (BOR) sebelum tegangan terlalu rendah merusak logika</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Watchdog timer adalah pencacah mundur independen yang akan mereset seluruh mikrokontroler jika perangkat lunak gagal menyegarkannya tepat waktu akibat macet atau loop tak berhingga.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan $T_{\text{wdt}} > 3 \times T_{\text{loop,terburuk}}$ agar tidak terjadi reset palsu saat beban puncak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila loop utama normal selesai dalam 20 ms dan paling lambat 80 ms, menetapkan watchdog 500 ms melindungi sistem dari kemacetan tanpa risiko reset palsu. Latihan: mengapa menyegarkan watchdog di dalam ISR timer periodik adalah praktik buruk? Jawaban: karena jika `main()` macet total, ISR timer tetap jalan dan menyegarkan watchdog sehingga sistem tidak pernah pulih.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sertifikasi keamanan fungsional IEC 61508.</p>
  <h4>Keterkaitan</h4>
  <p>Menyempurnakan keamanan fail-safe Bab 4.E. Rujukan: White (2024), Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menaruh perintah `refresh_watchdog()` di dalam ISR timer 1 ms yang menyembunyikan kemacetan program utama.</p>
</details>
<details><summary><h3>D. Daftar periksa isolasi masalah perangkat keras vs perangkat lunak</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas daftar periksa isolasi masalah perangkat keras vs perangkat lunak pada cakupan Bab 15.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menemukan akar gangguan periferal secara sistematis dari lapisan catu daya hingga perangkat lunak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah 1: cek tegangan catu VDD, ground, dan sinyal reset</li>
    <li>Langkah 2: cek clock bus periferal dan konfigurasi mode/AF pin</li>
    <li>Langkah 3: uji isolasi keluaran dengan pola tes tetap (misal toggle 1 Hz)</li>
    <li>Langkah 4: cek sambungan fisik, resistansi, dan polaritas dioda</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Isolasi berlapis mencegah pemborosan waktu dengan memastikan lapisan fisik (daya, kabel, clock) benar sebelum membedah algoritma perangkat lunak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur VDD langsung di kaki chip. 2. Pastikan bit RCC periferal aktif di debugger. 3. Uji pin dengan toggle sederhana tanpa beban. 4. Pasang beban bertahap sambil memantau arus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pin PWM tidak mengeluarkan pulsa; pemeriksaan berlapis menunjukkan `TIM1` adalah advanced timer sehingga bit `MOE` (Main Output Enable) pada register `BDTR` belum diset `1`. Latihan: gejala apa yang membedakan kesalahan clock belum aktif dari kesalahan koneksi kabel? Jawaban: bila clock belum aktif, register periferal selalu terbaca 0 ketika dilihat di debugger.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perbaikan komponen SMD pada papan.</p>
  <h4>Keterkaitan</h4>
  <p>Menyelaraskan metodologi debugging Bab 1.F. Rujukan: White (2024), Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung mengganti IC mikrokontroler sebelum memeriksa apakah bit clock RCC atau MOE sudah diaktifkan.</p>
</details>
<details><summary><h3>E. Penghindaran kebocoran arus (back-powering) dan daya rendah</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas penghindaran kebocoran arus (back-powering) dan daya rendah pada cakupan Bab 15.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan pin I/O tidak membocorkan arus saat mikrokontroler masuk mode sleep atau salah satu modul dimatikan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bahaya sinyal HIGH dari sensor eksternal masuk ke pin MCU yang mati</li>
    <li>Penataan pin tidak terpakai menjadi mode Analog untuk mematikan Schmitt trigger</li>
    <li>Mematikan buffer DAC dan ADC sebelum tidur</li>
    <li>Perhitungan kontribusi arus pull-up saat tombol tertahan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Back-powering terjadi ketika tegangan eksternal pada pin masukan mengalir melewati dioda clamp internal menuju rel VDD mikrokontroler yang sedang mati, menimbulkan konsumsi bocor dan kondisi reset tidak tuntas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Arus bocor total pada mode sleep: $I_{\text{total}} = I_{\text{MCU,sleep}} + \sum I_{\text{pull}} + \sum I_{\text{sensor}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mengubah 20 pin tidak terpakai dari input mengambang ke mode Analog dapat menghemat arus bocor puluhan hingga ratusan mikroampere pada sistem baterai. Latihan: mengapa mode Analog dipilih untuk pin yang tidak terpakai? Jawaban: karena memutus buffer input Schmitt trigger sehingga tidak ada arus tembus akibat tegangan mengambang.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas regulator LDO ultra-low-power.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup perancangan perangkat keras sebelum studi kasus terpadu (Bab 16-17). Rujukan: STMicroelectronics (2026), Bab 8.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan seluruh pin cadangan dalam mode input pull-up sementara jalurnya tersambung ke ground.</p>
</details>
</details>
<details><summary><h2>Bab 16: Studi Kasus 1: Pengendali Kecepatan Motor DC dan Tachometer</h2></summary>
<details><summary><h3>A. Spesifikasi kebutuhan sistem dan pemetaan pinout</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas spesifikasi kebutuhan sistem dan pemetaan pinout pada cakupan Bab 16.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merancang peta pin lengkap untuk sistem kendali motor DC 12 V dengan umpan balik encoder kuadratur dan tombol kontrol.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan 1 kanal PWM 20 kHz, 2 kanal timer encoder, 1 pin arah, dan 2 tombol</li>
    <li>Pengecekan konflik Alternate Function pada datasheet</li>
    <li>Pemetaan batas arus sensor dan MOSFET H-bridge</li>
    <li>Penentuan frekuensi tick kontrol 100 Hz</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Studi kasus pertama menyatukan GPIO (Bab 2-3), EXTI/timebase (Bab 5-6), encoder input (Bab 7.D), dan PWM motor (Bab 9.B) pada satu papan mikrokontroler 84 MHz.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan `PA8` = `TIM1_CH1` (PWM 20 kHz). 2. Tetapkan `PA0/PA1` = `TIM2_CH1/CH2` (encoder x4). 3. Tetapkan `PB0` = arah, `PB1/PB2` = tombol start/stop ber-pull-up.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dengan $f_{\text{tim}} = 84$ MHz dan PWM 20 kHz, `TIM1` memakai $\text{PSC}=0$, $\text{ARR}=4199$ (resolusi $\log_2(4200) \approx 12,0$ bit). Latihan: mengapa tombol stop sebaiknya diberi debounce non-blocking 15 ms di tick 1 ms? Jawaban: agar satu tekanan tidak memicu perintah start-stop berulang kali.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas tuning algoritma PID (dijelaskan penuh pada Buku 70).</p>
  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 1, 2, 3, 6, 7, dan 9. Rujukan: STMicroelectronics (2026), Bab 17-18.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang PWM dan encoder pada timer yang sama sehingga keduanya saling memperebutkan nilai ARR.</p>
</details>
<details><summary><h3>B. Konfigurasi timer PWM 20 kHz dan rangkaian driver aman</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas konfigurasi timer PWM 20 kHz dan rangkaian driver aman pada cakupan Bab 16.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun inisialisasi timer PWM beserta prosedur fail-safe saat start-up sistem.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemasangan resistor pull-down $10\,\text{k}\Omega$ pada pin gate/enable driver</li>
    <li>Urutan inisialisasi: `CCR1 = 0`, aktifkan `OC1PE/ARPE`, aktifkan `MOE`, baru mulai timer</li>
    <li>Pencegahan sentakan motor saat daya baru menyala</li>
    <li>Verifikasi duty cycle 0%, 25%, 75%, dan 100% di osiloskop</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Konfigurasi start-up yang aman memastikan tidak ada pulsa awal liar sebelum driver dan pengendali kecepatan siap beroperasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada `ARR = 4199`, duty cycle $D\%$ ditulis sebagai `CCR1 = round(D * 4200 / 100)`. Untuk proteksi arus start, batasi kenaikan `CCR1` bertahap (soft-start).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: target duty cycle 60% menghasilkan `CCR1 = 2520`, tegangan rata-rata ke motor 12 V adalah $7,2$ V. Kenaikan 2% setiap 10 ms membuat motor mencapai 60% dengan halus dalam 0,3 detik. Latihan: berapa nilai `CCR1` untuk duty cycle 0%? Jawaban: `0`.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sensor arus shunt isolasi tinggi.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan prinsip fail-safe Bab 4.E dan Bab 9.B. Rujukan: Valvano (2011), Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyetel `CCR1` ke 60% sebelum `soft-start` sehingga arus start awal melonjak 5-8x arus nominal.</p>
</details>
<details><summary><h3>C. Pembacaan RPM presisi memakai mode encoder kuadratur x4</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas pembacaan RPM presisi memakai mode encoder kuadratur x4 pada cakupan Bab 16.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung kecepatan putaran motor setiap jendela 10 ms dari selisih nilai pencacah timer encoder.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengaturan `TIM2` 32-bit dalam mode Encoder Interface x4</li>
    <li>Pembacaan `delta = CNT_baru - CNT_lama` bertanda 32-bit setiap 10 ms</li>
    <li>Konversi jumlah pulsa per 10 ms ke RPM aktual</li>
    <li>Pemilihan filter masukan untuk menolak derau sikat motor DC</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penggunaan timer 32-bit menghilangkan risiko overflow saat motor berputar sangat cepat dan secara alami membedakan arah putaran lewat tanda positif/negatif selisih hitungan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\text{RPM} = (\Delta\text{CNT} / (4 \cdot \text{PPR})) \cdot (60 / T_s)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: motor dengan encoder 200 PPR ($800$ hitungan/putaran) mencatat $\Delta\text{CNT} = +40$ dalam $T_s = 0,01$ s; kecepatannya adalah $(40/800) \times (60/0,01) = 300$ RPM arah maju. Latihan: berapa resolusi kecepatan terkecil ($\Delta\text{CNT} = 1$) pada jendela 10 ms? Jawaban: $7,5$ RPM (jika ingin lebih halus, perbesar $T_s$ ke 50 ms menjadi $1,5$ RPM).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metode T-method (mengukur periode antar 1 pulsa untuk kecepatan sangat rendah).</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan Bab 7.D dan Bab 6.C. Rujukan: STMicroelectronics (2026), Bab 18.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai jendela ukur 1 ms pada encoder resolusi rendah sehingga bacaan RPM melompat kasar antara 0 dan 75 RPM.</p>
</details>
<details><summary><h3>D. Deteksi kemacetan motor (stall) dan proteksi batas waktu</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas deteksi kemacetan motor (stall) dan proteksi batas waktu pada cakupan Bab 16.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menambahkan logika deteksi dini apabila poros motor tertahan beban meskipun PWM tinggi telah diberikan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemantauan gabungan antara `duty_cycle` tinggi dan `RPM` mendekati nol</li>
    <li>Penerapan timer debounce/konfirmasi 300 ms agar start normal tidak salah terdeteksi</li>
    <li>Tindakan proteksi: matikan PWM (`CCR1 = 0`) dan nyalakan LED indikator alarm</li>
    <li>Prosedur reset alarm secara sadar oleh operator</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Deteksi stall mencegah motor DC dan MOSFET driver terbakar ketika poros terkunci mekanis dan motor terus menarik arus maksimum (stall current).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Syarat alarm: jika `duty >= 40%` dan `|RPM| < 20` bertahan kontinu selama $\ge 300$ ms, kunci sistem ke status `FAULT_STALL`.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: motor tertahan pada duty 70% menghasilkan arus stall 4,5 A; setelah 300 ms tidak ada pulsa encoder, sistem mematikan `TIM1` sehingga motor hanya menerima lonjakan sesaat yang aman. Latihan: mengapa jeda konfirmasi 300 ms wajib ada? Jawaban: karena pada awal start dari posisi diam, motor membutuhkan waktu puluhan milidetik untuk mulai bergerak.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemutus arus termal eksternal (PTC/fuse).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi proteksi fisik pada Bab 4.C dan Bab 11.E. Rujukan: White (2024), Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menyalakan kembali motor otomatis tiap 100 ms saat terjadi stall (hiccup tanpa batas).</p>
</details>
<details><summary><h3>E. Rencana uji benchtop dan pengukuran karakteristik akhir</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas rencana uji benchtop dan pengukuran karakteristik akhir pada cakupan Bab 16.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun skenario uji terukur untuk memverifikasi seluruh fungsi perangkat keras dan perangkat lunak motor.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji tanpa beban (sweep duty 0-100% dan catat kurva RPM)</li>
    <li>Uji respons tombol stop saat motor berkecepatan penuh</li>
    <li>Uji simulasi stall dengan menahan poros perlahan</li>
    <li>Pengamatan bentuk gelombang PWM dan tegangan VDD dengan osiloskop</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji benchtop memastikan rancangan bekerja dalam batas fisik aman dan menghasilkan data kalibrasi yang dibutuhkan sebelum dipasang pada mesin sebenarnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Catat duty minimum saat motor mulai berputar (dead-zone gesekan statis). 2. Catat RPM maksimum dan arus puncak. 3. Pastikan tidak ada overshoot tegangan VDD $> 3,6$ V.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hasil uji menunjukkan motor mulai bergerak pada duty $12\%$ (dead-zone) dan mencapai 1850 RPM pada duty $100\%$ dengan riak tegangan rel logika 3,3 V di bawah $40\,\text{mV}_{pp}$. Latihan: apa makna jika riak rel 3,3 V melonjak hingga $500\,\text{mV}_{pp}$ saat motor menyala? Jawaban: kapasitas decoupling catu daya kurang atau jalur ground motor berbagi terlalu panjang dengan ground MCU.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas uji ketahanan termal jangka panjang ruang iklim.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Studi Kasus 1. Rujukan: White (2024), Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung memasang motor ke beban penuh tanpa memeriksa suhu MOSFET dan riak catu daya terlebih dahulu.</p>
</details>
</details>
<details><summary><h2>Bab 17: Studi Kasus 2: Akuisisi Data Multi-Sensor dan Generator Kalibrasi DAC</h2></summary>
<details><summary><h3>A. Arsitektur papan pengukur 3 sensor analog + keluaran DAC</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas arsitektur papan pengukur 3 sensor analog + keluaran DAC pada cakupan Bab 17.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merancang sistem akuisisi 3 sensor (suhu NTC, arus shunt, tegangan baterai) berbasis Timer-ADC-DMA sekaligus keluaran sinus uji dari DAC.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Peta sumber daya: `TIM3 TRGO` (1 kHz) -> `ADC1 Scan` -> `DMA2 Circular`</li>
    <li>Peta keluaran uji: `TIM6 TRGO` (100 kHz) -> `DAC1` -> `DMA1 Circular`</li>
    <li>Pemisahan ground analog (AGND) dan digital (DGND)</li>
    <li>Pengolahan hasil pada loop utama memakai double buffer</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Studi kasus kedua mengintegrasikan ADC multi-kanal (Bab 11.C), pemicu timer (Bab 11.D), DMA circular (Bab 12.A), filter EMA (Bab 12.C), dan pembangkit gelombang DAC (Bab 14.B) secara bersamaan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buffer `adc_buf[2][30][3]` menampung 30 sapuan x 3 kanal pada tiap separuh buffer (interupsi tiap 30 ms pada laju 1 kHz).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: total kebutuhan SRAM untuk double buffer `uint16_t` adalah $2 \times 30 \times 3 \times 2 = 360$ byte. Latihan: mengapa frekuensi `TIM3` dan `TIM6` dipisahkan? Jawaban: agar laju sampling sensor 1 kHz dan laju update DAC 100 kHz dapat diatur sepenuhnya independen.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengiriman hasil lewat UART/USB (Buku 62).</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan Bab 10, 11, 12, 13, dan 14. Rujukan: STMicroelectronics (2026), Bab 10, 13, 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai satu pin ground panjang bersama untuk motor PWM dan sensor tegangan analog sehingga pembacaan penuh noise.</p>
</details>
<details><summary><h3>B. Konfigurasi ADC scan mode, waktu sampling, dan DMA</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas konfigurasi ADC scan mode, waktu sampling, dan DMA pada cakupan Bab 17.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menetapkan waktu sampling berbeda untuk sensor arus (impedansi rendah) dan pembagi tegangan baterai (impedansi tinggi).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengaturan `SMPR` 15 siklus untuk op-amp arus dan 112 siklus untuk pembagi tegangan</li>
    <li>Pencegahan error crosstalk antar kanal</li>
    <li>Konfigurasi transfer circular DMA2 16-bit half-word</li>
    <li>Verifikasi urutan kanal di dalam buffer memori</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Waktu sampling yang disesuaikan per kanal memastikan sumber berimpedansi tinggi tetap terisi penuh di $C_{\text{ADC}}$ tanpa memperlambat pembacaan kanal berimpedansi rendah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada $f_{\text{ADCCLK}} = 21$ MHz, total waktu 3 kanal = $((15+12) + (112+12) + (112+12)) / (21\times 10^6) \approx 13,1\,\mu\text{s}$ (jauh di bawah jendela 1 ms).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dengan total waktu sapuan $13,1\,\mu\text{s}$ dalam interval 1 ms, ADC diam selama $98,7\%$ waktu, menjaga disipasi internal tetap dingin. Latihan: jika urutan buffer tertukar (`ch0` berisi baterai dan `ch2` berisi arus), apa yang perlu dicek? Jawaban: urutan bit pada register `SQR3`.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas mode multi-ADC paralel.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 11.A, 11.C, dan 12.A. Rujukan: STMicroelectronics (2026), Bab 13.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengaktifkan hanya 1 waktu sampling pendek (3 siklus) untuk semua kanal meski ada pembagi tegangan $100\,\text{k}\Omega$.</p>
</details>
<details><summary><h3>C. Filter digital, kalibrasi, dan oversampling pada tiap kanal</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas filter digital, kalibrasi, dan oversampling pada tiap kanal pada cakupan Bab 17.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan algoritma pengolahan berbeda sesuai karakter masing-masing sensor.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Oversampling 16x pada tegangan baterai untuk menambah 2 bit resolusi</li>
    <li>Filter median 3-titik + EMA pada arus shunt untuk menolak spike switching</li>
    <li>Kalibrasi dua titik linear pada keluaran tegangan dan arus</li>
    <li>Pembaruan indikator peringatan bila melewati ambang aman</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap jenis sensor memiliki sifat gangguan berbeda sehingga memilih filter yang tepat untuk masing-masing kanal menghasilkan pembacaan lebih bersih dan responsif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tegangan baterai dihitung setiap 16 sapuan ($16$ ms) melalui jumlah 16 sampel `>> 2` sehingga menghasilkan rentang 14-bit (0 hingga 16380).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kode 14-bit `12285` pada rentang referensi $3,3$ V dengan rasio pembagi $1/6$ memberi tegangan aktual $(12285 / 16380) \times 3,3 \times 6 = 14,85$ V. Latihan: mengapa arus shunt motor diberi filter median? Jawaban: karena lonjakan impulsif transisi MOSFET mudah menciptakan nilai outlier sesaat.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kompensasi suhu resistansi shunt.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 12.B, 12.C, 12.D, dan 12.E. Rujukan: White (2024), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjalankan filter yang sangat lambat pada proteksi arus sehingga lonjakan bahaya baru terdeteksi setelah MOSFET rusak.</p>
</details>
<details><summary><h3>D. Pembangkit sinyal kalibrasi sinus 1 kHz dari DAC + DMA</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas pembangkit sinyal kalibrasi sinus 1 kHz dari DAC + DMA pada cakupan Bab 17.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengalirkan LUT 100 titik pada 100 kS/s melalui filter rekonstruksi RC untuk menguji balik kanal ADC.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembuatan array 100 titik sinus 12-bit (amplitudo 1,0 Vpp, offset 1,65 V)</li>
    <li>Konfigurasi `TIM6` pada $f_s = 100$ kHz (`ARR = 839` pada 84 MHz)</li>
    <li>Pemasangan filter rekonstruksi RC dengan $f_c \approx 5$ kHz</li>
    <li>Pembacaan balik sinyal oleh osiloskop untuk memverifikasi THD kasar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Membangun loop-back uji internal menggunakan DAC sendiri mempermudah verifikasi keseluruhan rantai pengukuran analog tanpa membutuhkan function generator eksternal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$f_{\text{wave}} = 84\times 10^6 / (840 \times 100) = 1000,0$ Hz tepat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: amplitudo $0,5$ V puncak pada referensi $3,3$ V membutuhkan amplitudo kode $\text{round}((0,5/3,3) \times 4095) = 620$ di atas/bawah titik tengah `2047` (rentang kode `1427` hingga `2667`). Latihan: berapa frekuensi replika pertama yang perlu diredam filter RC? Jawaban: $100 - 1 = 99$ kHz.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis harmonisa spektrum penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan Bab 14.A, 14.B, dan 14.C. Rujukan: Valvano (2011), Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira DAC mengeluarkan sinyal tanpa offset DC padahal tegangan minimum DAC unipolar adalah 0 V.</p>
</details>
<details><summary><h3>E. Validasi akurasi akhir terhadap multimeter presisi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas validasi akurasi akhir terhadap multimeter presisi pada cakupan Bab 17.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung galat absolut dan persentase terhadap alat ukur referensi pada lima titik uji sepanjang rentang kerja.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengambilan data di 10%, 25%, 50%, 75%, dan 90% skala penuh</li>
    <li>Perhitungan error absolut dan error relatif terhadap skala penuh (%FS)</li>
    <li>Pencatatan simpangan baku (noise floor) dari 100 sampel konstan</li>
    <li>Verifikasi apakah hasil akhir mencapai target ENOB sistem</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Validasi terhadap instrumen referensi memastikan seluruh rantai (pembagi tegangan, filter, ADC, oversampling, dan kalibrasi) bekerja selaras sesuai spesifikasi akurasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Error skala penuh: $\%\text{FS} = |V_{\text{ukur}} - V_{\text{ref}}| / V_{\text{maks}} \times 100\%$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada skala penuh 20 V, pembacaan 10,02 V saat multimeter menunjukkan 10,00 V memiliki galat $0,02$ V atau $0,1\%\text{FS}$. Latihan: jika simpangan baku noise bacaan DC adalah $1,5$ mV pada skala 3,3 V, berapa perkiraan resolusi bebas noise praktisnya? Jawaban: sekitar 3,3 V / (6 × 1,5 mV) $\approx 366$ tingkat ($\sim 8,5$ bit puncak-ke-puncak bebas flicker).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sertifikasi kalibrasi laboratorium terakreditasi.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Studi Kasus 2 sebelum bank soal evaluasi (Bab 18). Rujukan: White (2024), Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menguji akurasi pada satu titik tengah skala sehingga error kemiringan (gain) tidak terungkap.</p>
</details>
</details>
<details><summary><h2>Bab 18: Bank Soal Evaluasi Terpadu dan Daftar Periksa Desain Periferal</h2></summary>
<details><summary><h3>A. Soal evaluasi GPIO, beban daya, dan debounce</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas soal evaluasi GPIO, beban daya, dan debounce pada cakupan Bab 18.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguji penguasaan perhitungan resistor bias, arus sink, proteksi induktif, dan state machine debounce.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitungan resistor pull-up open-drain pada rel 5 V</li>
    <li>Hitungan arus LED dan daya resistor pada 3,3 V</li>
    <li>Pemilihan dioda flyback dan resistor gate MOSFET</li>
    <li>Evaluasi jendela waktu debounce non-blocking</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Evaluasi Bab 18.A menggunakan angka skenario baru yang belum pernah dihitung pada bab teori sebelumnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kerjakan hitungan secara bertahap dengan satuan eksplisit. 2. Bandingkan hasil terhadap batas aman pin chip.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh & latihan: jalur interupsi open-drain 5 V memakai batas $I_{\text{sink}} = 6$ mA dan $V_{\text{OL}} = 0,4$ V. Berapa nilai $R_{p,\text{min}}$ yang aman? Jawaban: $(5,0 - 0,4) / 0,006 = 766,7\,\Omega$ (disarankan $4,7\,\text{k}\Omega$ atau $10\,\text{k}\Omega$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang contoh Bab 2 atau Bab 4.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji ulang Bab 1 hingga Bab 4. Rujukan: Valvano (2011), Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai arus sink nominal alih-alih batas maksimum pin saat menghitung resistor minimum.</p>
</details>
<details><summary><h3>B. Soal evaluasi timer, input capture, dan encoder</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas soal evaluasi timer, input capture, dan encoder pada cakupan Bab 18.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguji perhitungan PSC, ARR, resolusi, rollover capture, dan pembacaan RPM encoder.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penentuan PSC dan ARR untuk tick 2,5 ms pada clock 72 MHz</li>
    <li>Perhitungan periode input capture melintasi rollover 16-bit</li>
    <li>Konversi jumlah hitungan encoder 360 PPR x4 ke RPM</li>
    <li>Evaluasi beban utilisasi CPU dari dua ISR</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Evaluasi terpadu memaksa pemilihan parameter bilangan bulat yang tepat dan penanganan overflow unsigned.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan $f_{\text{cnt}} = f_{\text{tim}}/(\text{PSC}+1)$ dan $\Delta C = (C_2 - C_1) \bmod (\text{ARR}+1)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh & latihan: pada clock 72 MHz untuk membuat periode 2,5 ms (400 Hz), pilih $\text{PSC} = 71$ ($f_{\text{cnt}} = 1$ MHz); berapa nilai ARR yang harus ditulis? Jawaban: $\text{ARR} = 2500 - 1 = 2499$.</p>
  <h4>Batas Cakupan</h4>
  <p>Angka berbeda dari Bab 6 dan Bab 7.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji ulang Bab 5 hingga Bab 7. Rujukan: STMicroelectronics (2026), Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengurangkan 1 saat menuliskan nilai ARR dan PSC ke register.</p>
</details>
<details><summary><h3>C. Soal evaluasi PWM motor, resolusi, dan servo</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas soal evaluasi PWM motor, resolusi, dan servo pada cakupan Bab 18.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguji trade-off resolusi PWM, riak filter RC, serta perhitungan pulsa kendali sudut servo.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Resolusi bit PWM 16 kHz pada clock 48 MHz</li>
    <li>Posisi pulsa servo untuk sudut $45^\circ$</li>
    <li>Riak keluaran RC pseudo-DAC</li>
    <li>Waktu dead-time minimum MOSFET</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Soal memadukan teori lebar pulsa dengan batasan praktis beban daya dan waktu mati.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan $N = \log_2(f_{\text{cnt}}/f_{\text{PWM}})$ dan rumus sudut servo standar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh & latihan: pada $f_{\text{cnt}} = 48$ MHz dengan PWM 16 kHz, berapa jumlah langkah ARR+1 dan resolusi bitnya? Jawaban: $48\times 10^6 / 16000 = 3000$ langkah, yaitu $\log_2(3000) \approx 11,55$ bit.</p>
  <h4>Batas Cakupan</h4>
  <p>Angka skenario baru dari Bab 8 dan Bab 9.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji ulang Bab 8 hingga Bab 9. Rujukan: Valvano (2011), Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira perubahan dari edge-aligned ke center-aligned tidak mengubah frekuensi keluaran PWM.</p>
</details>
<details><summary><h3>D. Soal evaluasi ADC, aliasing, oversampling, dan DAC</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas soal evaluasi ADC, aliasing, oversampling, dan DAC pada cakupan Bab 18.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguji penghitungan LSB, frekuensi alias, jumlah sampel oversampling, dan DDS.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tegangan 1 LSB ADC 12-bit pada $V_{\text{ref}} = 2,5$ V</li>
    <li>Frekuensi alias sinyal 1400 Hz pada $f_s = 1200$ Hz</li>
    <li>Jumlah sampel untuk naik 3 bit lewat oversampling</li>
    <li>Tuning word DDS sederhana</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Evaluasi menyatukan seluruh metrik kuantitatif konverter analog-digital dan digital-analog.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan rumus Nyquist, $\Delta V_{\text{LSB}} = V_{\text{ref}}/2^N$, dan $M = 4^w$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh & latihan: berapa nilai 1 LSB ADC 12-bit dengan referensi presisi $2,500$ V, dan berapa frekuensi alias bila sinyal 1400 Hz dicuplik pada 1200 Hz? Jawaban: $1\text{ LSB} = 2,5/4096 \approx 0,610$ mV; $f_{\text{alias}} = |1400 - 1200| = 200$ Hz.</p>
  <h4>Batas Cakupan</h4>
  <p>Angka skenario baru dari Bab 10 hingga Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji ulang Bab 10 hingga Bab 14. Rujukan: STMicroelectronics (2026), Bab 13-14.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung tambahan 3 bit oversampling sebagai $2^3 = 8$ sampel alih-alih $4^3 = 64$ sampel.</p>
</details>
<details><summary><h3>E. Daftar periksa tinjauan desain sebelum manufaktur PCB</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas daftar periksa tinjauan desain sebelum manufaktur PCB pada cakupan Bab 18.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyediakan daftar verifikasi akhir untuk mencegah kesalahan fatal pinout, daya, dan antarmuka sebelum mencetak papan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Validasi tabel Alternate Function dan batas arus total VDD/GND</li>
    <li>Pemeriksaan resistor pull-down/up fail-safe dan dioda flyback</li>
    <li>Pemeriksaan filter anti-aliasing dan impedansi sumber ADC</li>
    <li>Penyediaan titik uji (test point) untuk osiloskop dan logic analyzer</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Daftar periksa desain menangkap cacat mahal sebelum papan dikirim ke pabrik manufaktur PCB.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa satu per satu seluruh pin I/O terhadap datasheet. 2. Pastikan tersedia minimal 1 GND test point dan 1 pin GPIO cadangan untuk debug. 3. Tandai seluruh koneksi daya tinggi agar terpisah dari jalur sinyal analog.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh & latihan: sebuah desain menghubungkan tombol wake-up ke PA0 tanpa resistor pull eksternal, serta menyalakan motor lewat MOSFET tanpa resistor pull-down gate. Apa revisi wajib sebelum cetak PCB? Jawaban: tambahkan pull-up/pull-down eksternal pada tombol sesuai logika aktif dan resistor pull-down $10\,\text{k}\Omega$ pada gate MOSFET agar motor aman saat boot.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas aturan DRC jarak jalur tegangan tinggi AC 220 V.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup seluruh rangkaian Buku 61 dan menjadi jembatan menuju protokol serial Buku 62. Rujukan: White (2024), Bab 2 dan Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengirim file Gerber ke pabrik sebelum memeriksa ulang arah polaritas dioda flyback dan ketersediaan kanal timer pada pin fisik.</p>
</details>
</details>
