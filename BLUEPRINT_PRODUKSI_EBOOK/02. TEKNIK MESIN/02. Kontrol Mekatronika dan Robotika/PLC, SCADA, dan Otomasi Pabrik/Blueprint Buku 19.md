<h1>Sinyal Kontinu: Analog 4-20 mA, Penskalaan, dan PID di Dalam PLC</h1>

<p><strong>Bidang:</strong> 02. TEKNIK MESIN<br>
<strong>Cabang:</strong> 02. Kontrol Mekatronika dan Robotika<br>
<strong>Rumpun:</strong> PLC, SCADA, dan Otomasi Pabrik<br>
<strong>Buku:</strong> 19</p>

<h2>Daftar Bab Buku 19</h2>

<p><strong>Batas Cakupan:</strong> Isyarat analog pada PLC (4-20 mA live-zero dan 0-10 V) serta karakteristiknya: rentang, live-zero, deteksi kabel putus secara fungsional; resolusi ADC/DAC (12/16-bit) secara fungsional; penskalaan PV ke engineering units dan fault handling di level PLC (indikator wire-break); fungsi PID di PLC (bentuk P-PI-PID, parameter gain/reset/derivative secara prosedural, pemantauan dan bumpless transfer ringkas) hanya pada tingkat pemrosesan di PLC. <strong>TIDAK</strong> membahas rantai pengukuran dan akuisisi data (milik Buku 44 Kontrol Mekatronika dan Robotika), tidak membahas teori kendali proses penuh (milik rumpun Teori Sistem Kendali), tidak membahas DCS detail (milik Buku 21 Kontrol Mekatronika dan Robotika), dan tidak membahas analisis harmonik dan sinyal (milik bidang 01 Matematika).</p>

<p><strong>Rujukan Standar dan Buku Teks Utama:</strong><br>
1. IEC 60381-1:1982 (ed. ke-2.0) / ANSI/ISA-50.00.01, <em>Analogue signals for process control systems</em>.<br>
2. NAMUR NE 43, <em>Standardization of the Signal Level for the Failure Information of Digital Transmitters</em>.<br>
3. IEC 61131-3:2025 (ed. ke-4.0), <em>Programmable controllers - Part 3: Programming languages</em>.<br>
4. Petruzella, F. D. (2023). <em>Programmable Logic Controllers</em> (ed. ke-6). McGraw-Hill LLC (Bab 2 &amp; Bab 14).<br>
5. Bolton, W. (2015). <em>Programmable Logic Controllers</em> (ed. ke-6). Newnes / Elsevier.<br>
6. John, K.-H., &amp; Tiegelkamp, M. (2010). <em>IEC 61131-3: Programming Industrial Automation Systems</em> (ed. ke-2). Springer.</p>

<details>
<summary><h2>Bab 1: Fondasi Sinyal Kontinu pada PLC</h2></summary>
<p><strong>Catatan:</strong> Dasar</p>
  <details>
  <summary><h3>A. Sinyal Diskret vs Sinyal Analog dalam Otomasi Pabrik</h3></summary>
  <p><strong>Catatan:</strong> Konsep</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan besaran biner dan besaran kontinu yang diolah CPU PLC.</p>
  <h4>Poin bahasan</h4><p>Karakteristik ON/OFF diskret; besaran proses kontinu (tekanan, suhu, level, laju alir); peran modul analog I/O.</p>
  <h4>Definisi &amp; notasi</h4><p>Sinyal Analog: sinyal listrik kontinu yang merepresentasikan besarnya variabel proses secara proporsional dalam suatu rentang ukur.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sinyal 4-20 mA memetakan 0% proses ke 4 mA dan 100% proses ke 20 mA secara linear.</p>
  <h4>Contoh &amp; latihan</h4><p>Sensor level tangki 0-5 m mengirimkan 12 mA ketika ketinggian air 2,5 m. Latihan: klasifikasikan 6 instrumen lapangan ke diskret atau analog.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teori sampling Nyquist atau pengkondisian sinyal analog mendalam (Buku 44).</p>
  <h4>Keterkaitan</h4><p>Membuka ruang lingkup Buku 19 setelah arsitektur POU di Buku 18. Sumber: Petruzella (2023), ed. ke-6, Bab 2; Bolton (2015), ed. ke-6, Bab 2.</p>
  </details>
  <details>
  <summary><h3>B. Standar Sinyal Arus 4-20 mA (Live-Zero)</h3></summary>
  <p><strong>Catatan:</strong> Standar</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami alasan standar industri memakai arus 4-20 mA dibanding 0-20 mA.</p>
  <h4>Poin bahasan</h4><p>Konsep live-zero; kekebalan terhadap jatuh tegangan kabel seri; kemampuan suplai daya transmitter 2-kawat.</p>
  <h4>Definisi &amp; notasi</h4><p>Live-Zero: titik nol proses diwakili oleh arus bukan-nol (4 mA) sehingga 0 mA dapat dibedakan sebagai gangguan kabel putus atau transmitter mati.</p>
  <h4>Rumus &amp; prosedur</h4><p>Span arus = 20 mA - 4 mA = 16 mA; fraksi = (I - 4) / 16 untuk I dalam rentang 4..20 mA.</p>
  <h4>Contoh &amp; latihan</h4><p>Arus 4 mA pada sensor 0-10 bar berarti 0 bar sehat; arus 0 mA berarti loop terbuka. Latihan: hitung persen span untuk 7,2 mA, 12 mA, dan 18,4 mA.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup desain rangkaian elektronika penguat operasional internal transmitter.</p>
  <h4>Keterkaitan</h4><p>Berpedoman pada standar internasional arus analog industri. Sumber: IEC 60381-1:1982; ANSI/ISA-50.00.01; Petruzella (2023), ed. ke-6, Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rentang 0-20 mA pada loop kritis sehingga kabel putus tampak sama dengan pembacaan nol.</p>
  </details>
  <details>
  <summary><h3>C. Standar Sinyal Tegangan 0-10 V dan 1-5 V</h3></summary>
  <p><strong>Catatan:</strong> Standar</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan sinyal tegangan 0-10 V dan 1-5 V dengan sinyal arus 4-20 mA.</p>
  <h4>Poin bahasan</h4><p>Pengaruh resistansi kabel pada sinyal tegangan; konversi arus ke tegangan dengan resistor shunt 250 Ohm; aplikasi jarak dekat.</p>
  <h4>Definisi &amp; notasi</h4><p>Shunt Resistor 250 Ohm: resistor presisi yang mengubah arus 4-20 mA menjadi tegangan 1-5 V sesuai Hukum Ohm (V = I x R).</p>
  <h4>Rumus &amp; prosedur</h4><p>4 mA x 250 Ohm = 1,0 V; 20 mA x 250 Ohm = 5,0 V. Jatuh tegangan kabel V_drop = I x R_kabel.</p>
  <h4>Contoh &amp; latihan</h4><p>Input tegangan VFD di dalam panel yang sama cocok memakai 0-10 V berjarak 2 m. Latihan: hitung error pembacaan tegangan jika resistansi kabel 5 Ohm pada beban input 1 kOhm.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kabel instrumentasi tegangan tinggi atau isolasi galvanik tingkat sirkuit.</p>
  <h4>Keterkaitan</h4><p>Melengkapi perbandingan sinyal standar dengan subbab 1B. Sumber: IEC 60381-1:1982; Petruzella (2023), ed. ke-6, Bab 2.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan Loop 2-Kawat, 3-Kawat, dan 4-Kawat</h3></summary>
  <p><strong>Catatan:</strong> Pengkabelan</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih konfigurasi pengkabelan transmitter analog sesuai kebutuhan daya perangkat.</p>
  <h4>Poin bahasan</h4><p>Transmitter loop-powered (2-kawat); referensi common bersama (3-kawat); catu daya terpisah (4-kawat); polaritas sink/source kartu analog.</p>
  <h4>Definisi &amp; notasi</h4><p>Loop-Powered (2-Wire): transmitter mengambil daya operasinya dari arus 4 mA yang sama dengan sinyal pengukuran.</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat tegangan kepatuhan: V_psu &amp;gt;= V_tx_min + (0,020 A x (R_kabel + R_input)).</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan PSU 24 VDC, R_input 250 Ohm, dan R_kabel 50 Ohm, tegangan tersisa di transmitter saat 20 mA adalah 24 - (0,02 x 300) = 18 V. Latihan: hitung resistansi kabel maksimum jika V_tx_min = 12 V.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas tata letak kabel panel daya tiga fasa.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sifat fisik sinyal ke input kartu PLC di Bab 3. Sumber: Petruzella (2023), ed. ke-6, Bab 2; ANSI/ISA-50.00.01.</p>
  </details>
  <details>
  <summary><h3>E. Batas Cakupan Buku 19 dan Peta Belajar</h3></summary>
  <p><strong>Catatan:</strong> Orientasi</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan posisi fungsional PLC terhadap rantai pengukuran dan teori kendali lanjutan.</p>
  <h4>Poin bahasan</h4><p>Pembedaan ranah Buku 19 (penskalaan, wire-break, PID level PLC) vs Buku 44 (akuisisi data &amp;amp; Nyquist) vs Teori Sistem Kendali.</p>
  <h4>Definisi &amp; notasi</h4><p>PV (Process Variable): nilai aktual besaran proses yang diukur transmitter dan dikonversi PLC ke satuan teknik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur fungsional: Sensor -&gt; Loop 4-20 mA -&gt; Kartu ADC -&gt; Raw Count -&gt; Scaling PV -&gt; Blok PID -&gt; DAC -&gt; Aktuator.</p>
  <h4>Contoh &amp; latihan</h4><p>Menempatkan deteksi kabel putus di PLC sebagai bagian dari Buku 19, sementara analisis spektrum noise berada di Buku 44. Latihan: sebutkan 3 topik di luar cakupan Buku 19.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas DCS detail (Buku 21) atau analisis sinyal Fourier (bidang 01 Matematika).</p>
  <h4>Keterkaitan</h4><p>Mengunci orientasi agar seluruh bab fokus pada praktik PLC. Sumber: Petruzella (2023), ed. ke-6, Bab 2 &amp;amp; 14.</p>
  </details>
</details>
<details>
<summary><h2>Bab 2: Diagnostik Sinyal dan Standar NAMUR NE 43</h2></summary>
<p><strong>Catatan:</strong> Diagnostik</p>
  <details>
  <summary><h3>A. Rentang Pengukuran Normal vs Sinyal Kegagalan</h3></summary>
  <p><strong>Catatan:</strong> Standar</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi batas sinyal valid dan sinyal gangguan sesuai rekomendasi NAMUR NE 43.</p>
  <h4>Poin bahasan</h4><p>Batas valid 3,8-20,5 mA; zona underrange gagal (&amp;lt;= 3,6 mA); zona overrange gagal (&amp;gt;= 21,0 mA); margin kalibrasi.</p>
  <h4>Definisi &amp; notasi</h4><p>NAMUR NE 43: rekomendasi industri yang memisahkan sinyal proses sah (3,8..20,5 mA) dari sinyal kegagalan instrumen (&amp;lt;= 3,6 mA atau &amp;gt;= 21,0 mA).</p>
  <h4>Rumus &amp; prosedur</h4><p>Status sinyal: Valid jika 3,8 &amp;lt;= I &amp;lt;= 20,5 mA; Fail-Low jika I &amp;lt;= 3,6 mA; Fail-High jika I &amp;gt;= 21,0 mA.</p>
  <h4>Contoh &amp; latihan</h4><p>Transmitter suhu mendeteksi RTD putus lalu memaksa arus ke 3,2 mA sehingga PLC memicu alarm sensor rusak. Latihan: klasifikasikan pembacaan 3,5 mA, 3,9 mA, 20,3 mA, dan 21,5 mA.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas protokol HART digital atau diagnostik SIL perangkat.</p>
  <h4>Keterkaitan</h4><p>Menerapkan keunggulan live-zero dari Bab 1B ke logika alarm. Sumber: NAMUR NE 43; Petruzella (2023), ed. ke-6, Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Kartu analog murahan yang memotong (clamp) nilai di bawah 4 mA ke 0% sehingga sinyal 3,6 mA gagal terdeteksi.</p>
  </details>
  <details>
  <summary><h3>B. Deteksi Wire-Break (Kabel Putus) pada Level PLC</h3></summary>
  <p><strong>Catatan:</strong> Logika</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menulis logika deteksi kabel putus, hubung singkat, dan nilai di luar rentang di program PLC.</p>
  <h4>Poin bahasan</h4><p>Bit diagnostik hardware modul; ambang perangkat lunak berbasis raw count; debounce timer untuk mencegah false alarm.</p>
  <h4>Definisi &amp; notasi</h4><p>Wire-Break Fault: kondisi arus mendekati 0 mA akibat konduktor putus, terminal longgar, atau sekring loop putus.</p>
  <h4>Rumus &amp; prosedur</h4><p>bWireBreak := (iRaw &amp;lt; iMinValidRaw) AND TON(IN := TRUE, PT := T#200MS).Q.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kartu Siemens nominal 0..27648, arus 3,6 mA setara raw sekitar -691; ambang fail-low dipasang pada raw &amp;lt;= -691. Latihan: hitung raw untuk 3,6 mA dan 21,0 mA pada kartu 0..27648.</p>
  <h4>Batas Cakupan</h4><p>Bukan perbaikan listrik fisik atau pelacakan kabel menggunakan TDR.</p>
  <h4>Keterkaitan</h4><p>Mengandalkan struktur modul diagnostik dan watchdog di Buku 18. Sumber: NAMUR NE 43; John &amp;amp; Tiegelkamp (2010), ed. ke-2, Bab 3.</p>
  </details>
  <details>
  <summary><h3>C. Pemilihan Fail-Safe Upscale vs Downscale</h3></summary>
  <p><strong>Catatan:</strong> Keselamatan</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan perilaku keluaran gagal transmitter dan reaksi aman PLC (hold, fail-low, atau fail-high).</p>
  <h4>Poin bahasan</h4><p>Strategi downscale (3,6 mA) untuk shutdown aman; upscale (21,0 mA) untuk kondisi alarm tinggi; mode fallback PID ke manual.</p>
  <h4>Definisi &amp; notasi</h4><p>Fail-Safe State: nilai keluaran kendali paling aman ketika umpan balik sensor hilang agar tidak merusak peralatan atau membahayakan operator.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika bSensorFault = TRUE maka paksa output kendali ke nilai aman (mis. katup uap 0%) dan kunci mode PID ke Manual.</p>
  <h4>Contoh &amp; latihan</h4><p>Sensor tekanan boiler disetel upscale agar kabel putus menghentikan pemanas seolah tekanan berlebih. Latihan: pilih upscale atau downscale untuk sensor level tangki pengisian.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan analisis risiko keselamatan ISO 12100 atau SIS.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan status diagnostik Bab 2B ke blok PID di Bab 12. Sumber: NAMUR NE 43; Petruzella (2023), ed. ke-6, Bab 14.</p>
  </details>
  <details>
  <summary><h3>D. Deteksi Freeze (Nilai Beku) dan Laju Perubahan Tidak Wajar</h3></summary>
  <p><strong>Catatan:</strong> Diagnostik</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menambah deteksi sekunder untuk transmitter yang macet pada satu nilai di dalam rentang 4-20 mA.</p>
  <h4>Poin bahasan</h4><p>Pemeriksaan selisih absolut |PV(k) - PV(k-1)|; timer stagnansi; batas slew-rate maksimum (lompatan mustahil).</p>
  <h4>Definisi &amp; notasi</h4><p>Frozen Signal: kegagalan diam saat transmitter tetap mengirim mis. 12 mA konstan padahal proses berubah aktif.</p>
  <h4>Rumus &amp; prosedur</h4><p>bRateFault := ABS(rPV - rPV_prev) / rDt &amp;gt; rMaxRate; jika TRUE tahan nilai aman dan aktifkan peringatan.</p>
  <h4>Contoh &amp; latihan</h4><p>Suhu tangki 500 L tidak mungkin melonjak 40 C dalam 100 ms; PLC menandai spike tersebut sebagai anomali sinyal. Latihan: rancang ambang rate-of-change untuk pompa sentrifugal.</p>
  <h4>Batas Cakupan</h4><p>Bukan model deteksi anomali berbasis pembelajaran mesin.</p>
  <h4>Keterkaitan</h4><p>Melengkapi diagnostik NAMUR NE 43 pada zona dalam rentang valid. Sumber: Petruzella (2023), ed. ke-6, Bab 13.</p>
  </details>
  <details>
  <summary><h3>E. Pencegahan Ground Loop dan Praktik Perisai Kabel</h3></summary>
  <p><strong>Catatan:</strong> Instalasi</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami dampak ground loop pada pembacaan analog dan aturan grounding satu titik.</p>
  <h4>Poin bahasan</h4><p>Perbedaan potensial tanah dua titik; aturan shield grounded di sisi PLC saja; pemisahan jalur kabel analog dari kabel daya VFD.</p>
  <h4>Definisi &amp; notasi</h4><p>Ground Loop: arus liar yang mengalir akibat dua titik pentanahan pada jalur sinyal memiliki potensial listrik berbeda.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan praktis: hubungkan shield kabel 4-20 mA ke earth hanya pada satu ujung (biasanya panel PLC) dan isolasi ujung transmitter.</p>
  <h4>Contoh &amp; latihan</h4><p>Memisahkan kabel sensor dari kabel motor 400 VAC sejauh minimal 30 cm menghilangkan fluktuasi 0,3 mA pada grafik PV. Latihan: buat checklist instalasi 5 butir untuk kabel analog baru.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup perancangan sistem penangkal petir atau EMC pabrik lengkap.</p>
  <h4>Keterkaitan</h4><p>Menutup aspek kualitas sinyal fisik sebelum konversi ADC Bab 3. Sumber: Petruzella (2023), ed. ke-6, Bab 2 &amp;amp; 13.</p>
  </details>
</details>
<details>
<summary><h2>Bab 3: Arsitektur Fungsional ADC dan DAC pada Modul PLC</h2></summary>
<p><strong>Catatan:</strong> Perangkat Keras</p>
  <details>
  <summary><h3>A. Resolusi 12-Bit vs 16-Bit dan Hitungan Kuantisasi</h3></summary>
  <p><strong>Catatan:</strong> Konsep</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung jumlah langkah diskret dan ukuran langkah terkecil (LSB) pada modul analog PLC.</p>
  <h4>Poin bahasan</h4><p>Rumus 2^N langkah; pengaruh resolusi bit terhadap ketelitian PV; perbedaan resolusi ADC fisik vs format register 16-bit.</p>
  <h4>Definisi &amp; notasi</h4><p>LSB (Least Significant Bit): perubahan nilai teknik atau arus terkecil yang dapat membedakan dua kode biner berurutan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jumlah kode = 2^N; Step_I = 16 mA / (2^N - 1); Step_EU = (URV - LRV) / (2^N - 1).</p>
  <h4>Contoh &amp; latihan</h4><p>ADC 12-bit memiliki 4096 tingkat (0..4095) sehingga untuk 0-100 C tiap step ~ 0,0244 C; 16-bit (0..65535) memberi ~ 0,0015 C. Latihan: hitung resolusi 12-bit dan 14-bit untuk sensor 0-250 bar.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rangkaian internal SAR atau sigma-delta ADC (Buku 44).</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pemilihan rentang raw count saat penskalaan di Bab 4. Sumber: Petruzella (2023), ed. ke-6, Bab 2; Bolton (2015), ed. ke-6, Bab 2.</p>
  </details>
  <details>
  <summary><h3>B. Konvensi Rentang Raw Count Antar Vendor PLC</h3></summary>
  <p><strong>Catatan:</strong> Standar</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan rentang angka mentah yang dihasilkan berbagai keluarga modul analog industri.</p>
  <h4>Poin bahasan</h4><p>Siemens S7 (0..27648, overrange hingga 32511); Rockwell/Generic INT16 (0..32767); unipolar 12-bit (0..4095); format persen (0..10000).</p>
  <h4>Definisi &amp; notasi</h4><p>Raw Count: bilangan bulat (INT/WORD) di register memori input analog PLC sebelum diubah ke satuan teknik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek manual modul: nilai 4 mA -&gt; Raw_Min (mis. 0 atau 819); nilai 20 mA -&gt; Raw_Max (mis. 27648, 32767, atau 4095).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada Siemens S7-1200, pembacaan 12 mA menghasilkan raw 13824 (tepat 50% dari 27648). Latihan: buat tabel perbandingan raw pada 4 mA, 12 mA, dan 20 mA untuk 3 konvensi vendor.</p>
  <h4>Batas Cakupan</h4><p>Angka spesifik selalu harus diverifikasi terhadap datasheet modul terkait.</p>
  <h4>Keterkaitan</h4><p>Mencegah kesalahan paling umum dalam blok penskalaan Bab 4. Sumber: Petruzella (2023), ed. ke-6, Bab 2; Dynamic Automation Scaling Guide.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan semua PLC memakai 0..32767 padahal modul aktif memakai 0..27648 atau 0..4095.</p>
  </details>
  <details>
  <summary><h3>C. Unipolar vs Bipolar dan Format Data Register</h3></summary>
  <p><strong>Catatan:</strong> Konsep</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan input analog searah (0-10 V, 4-20 mA) dan dua arah (-10 hingga +10 V) dalam representasi bilangan.</p>
  <h4>Poin bahasan</h4><p>Representasi signed INT (-27648..+27648) vs unsigned UINT; right-justified vs left-justified pada register 16-bit.</p>
  <h4>Definisi &amp; notasi</h4><p>Bipolar Input: kanal analog yang mampu mengukur sinyal positif maupun negatif terhadap referensi nol volt.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada format signed 16-bit, bit paling kiri (MSB) menandakan tanda negatif (two's complement).</p>
  <h4>Contoh &amp; latihan</h4><p>Sensor torsi -10..+10 V memberikan raw -27648 pada -10 V, 0 pada 0 V, dan +27648 pada +10 V. Latihan: tentukan nilai raw untuk +2,5 V pada kartu bipolar 0..27648.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas aritmatika titik tetap (fixed-point) tingkat perakitan.</p>
  <h4>Keterkaitan</h4><p>Beririsan dengan konversi tipe data INT ke REAL pada Bab 4. Sumber: Petruzella (2023), ed. ke-6, Bab 2 &amp;amp; 3.</p>
  </details>
  <details>
  <summary><h3>D. Waktu Konversi Modul dan Filter Perangkat Keras</h3></summary>
  <p><strong>Catatan:</strong> Performa</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami dampak waktu konversi kanal (scanning multiplexing) dan filter noise bawaan kartu analog.</p>
  <h4>Poin bahasan</h4><p>Simultaneous vs multiplexed channels; frekuensi penolakan 50/60 Hz; trade-off kecepatan respons vs kestabilan sinyal.</p>
  <h4>Definisi &amp; notasi</h4><p>Module Conversion Time: waktu yang dibutuhkan kartu analog untuk menyelesaikan satu pembacaan ADC pada seluruh kanal aktifnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Total_Update = n_kanal_aktif x t_konversi_kanal; jangan memilih waktu siklus PID jauh lebih cepat dari Total_Update.</p>
  <h4>Contoh &amp; latihan</h4><p>Kartu 8-kanal dengan 10 ms/kanal memiliki waktu update 80 ms sehingga pembacaan PV baru tersedia tiap 80 ms. Latihan: hitung dampak mematikan 4 kanal tidak terpakai.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan filter analog aktif RLC/Butterworth (Buku 44).</p>
  <h4>Keterkaitan</h4><p>Menentukan pemilihan periode eksekusi task PID di Bab 11. Sumber: Petruzella (2023), ed. ke-6, Bab 2; Bolton (2015), ed. ke-6, Bab 2.</p>
  </details>
  <details>
  <summary><h3>E. Keluaran Analog DAC untuk Pengendali Aktuator</h3></summary>
  <p><strong>Catatan:</strong> Praktik</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan sinyal kendali persentase (0-100%) kembali ke arus 4-20 mA atau tegangan 0-10 V lewat modul DAC.</p>
  <h4>Poin bahasan</h4><p>Sinyal perintah katup kontrol dan VFD; saturasi/clamp keluaran; perilaku output saat CPU masuk mode STOP (hold last vs zero).</p>
  <h4>Definisi &amp; notasi</h4><p>Hold Last Value: opsi konfigurasi modul DAC untuk mempertahankan nilai keluaran terakhir saat komunikasi CPU terputus.</p>
  <h4>Rumus &amp; prosedur</h4><p>Raw_Out = Raw_Min + (u_pct / 100.0) x (Raw_Max - Raw_Min), dengan u_pct di-clamp pada [0,0; 100,0].</p>
  <h4>Contoh &amp; latihan</h4><p>Perintah bukaan katup 65% pada kartu Siemens 4-20 mA ditulis sebagai INT 17971 (0,65 x 27648). Latihan: hitung nilai raw DAC dan arus keluaran untuk perintah 25%, 50%, dan 80%.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup elektronika inverter PWM di dalam VFD.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan tahap akhir keluaran blok PID pada Bab 9-12. Sumber: Petruzella (2023), ed. ke-6, Bab 2 &amp;amp; 14.</p>
  </details>
</details>
<details>
<summary><h2>Bab 4: Penskalaan Linear PV ke Satuan Teknik</h2></summary>
<p><strong>Catatan:</strong> Penskalaan</p>
  <details>
  <summary><h3>A. Persamaan Penskalaan Linear dan Unscaling</h3></summary>
  <p><strong>Catatan:</strong> Matematika</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan rumus konversi dua arah antara raw count, persen span, dan satuan teknik (LRV-URV).</p>
  <h4>Poin bahasan</h4><p>Normalisasi ke [0..1]; penskalaan ke [LRV..URV]; unscaling untuk output DAC; pemakaian tipe REAL agar tidak terpotong.</p>
  <h4>Definisi &amp; notasi</h4><p>LRV &amp;amp; URV: Lower Range Value (nilai teknik pada 4 mA/0%) dan Upper Range Value (nilai teknik pada 20 mA/100%).</p>
  <h4>Rumus &amp; prosedur</h4><p>PV = LRV + ((Raw - Raw_Min) / (Raw_Max - Raw_Min)) x (URV - LRV); hindari pembagian bulat dengan konversi REAL terlebih dahulu.</p>
  <h4>Contoh &amp; latihan</h4><p>Sensor tekanan 0-10 bar (raw 0..27648) membaca raw 16589 -&gt; PV = 0 + (16589/27648) x 10 = 6,00 bar. Latihan: hitung PV untuk sensor -50..+150 C saat raw = 6912.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk hubungan sensor-ke-besaran yang linear.</p>
  <h4>Keterkaitan</h4><p>Menerapkan parameter raw vendor dari Bab 3B ke fungsi FC/FB. Sumber: Petruzella (2023), ed. ke-6, Bab 2; Dynamic Automation Scaling Guide.</p>
  <h4>Kesalahan umum</h4><p>Melakukan pembagian bilangan bulat `(Raw - RawMin) / (RawMax - RawMin)` sebelum dikonversi ke REAL sehingga hasilnya selalu 0.</p>
  </details>
  <details>
  <summary><h3>B. Implementasi NORM_X/SCALE_X dan Blok ST Modular</h3></summary>
  <p><strong>Catatan:</strong> Implementasi</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menulis fungsi penskalaan reusable dalam Structured Text (ST) yang aman dari pembagian nol.</p>
  <h4>Poin bahasan</h4><p>Pola NORM_X dan SCALE_X; guard jika Raw_Max == Raw_Min; parameter opsional clamping [LRV..URV].</p>
  <h4>Definisi &amp; notasi</h4><p>Clamping: pembatasan keluaran PV agar tidak melampaui batas wajar akibat noise kecil di dekat 0% atau 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>rSpan := rRawMax - rRawMin; jika ABS(rSpan) &amp;lt; 1e-6 maka kembalikan bError := TRUE; else rNorm := (rRaw - rRawMin) / rSpan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pemanggilan `FC_Scale(rRaw := INT_TO_REAL(iRaw), rInMin := 0.0, rInMax := 27648.0, rOutMin := 0.0, rOutMax := 100.0)` menghasilkan persentase akurat. Latihan: tambahkan output `bOverrange` saat rNorm &amp;gt; 1,02.</p>
  <h4>Batas Cakupan</h4><p>Sintaks grafis spesifik vendor bervariasi tetapi rumus intinya identik.</p>
  <h4>Keterkaitan</h4><p>Menggunakan prinsip FC murni dan defensive coding dari Buku 18. Sumber: IEC 61131-3:2025; Petruzella (2023), ed. ke-6, Bab 2.</p>
  </details>
  <details>
  <summary><h3>C. Skala Terbalik (Reverse Scaling) dan Offset Kalibrasi</h3></summary>
  <p><strong>Catatan:</strong> Praktik</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menangani sensor yang nilainya menurun saat level/jarak naik serta koreksi bias titik nol sederhana.</p>
  <h4>Poin bahasan</h4><p>Level ultrasonik dari atas tangki (20 mA = kosong, 4 mA = penuh); penyesuaian offset nol dan gain kalibrasi lapangan.</p>
  <h4>Definisi &amp; notasi</h4><p>Zero Offset: selisih konstan antara pembacaan transmitter dan nilai referensi alat ukur standar saat proses berada di nol.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk skala terbalik cukup tetapkan rOutMin = URV (mis. 5,0 m) dan rOutMax = LRV (mis. 0,0 m); tambah koreksi akhir PV_kal = PV + rOffset.</p>
  <h4>Contoh &amp; latihan</h4><p>Tangki tinggi 4 m dengan sensor ultrasonik terpasang di atas: 4 mA = 4,0 m penuh, 20 mA = 0,0 m kosong. Latihan: hitung pembacaan pada 10 mA ditambah offset kalibrasi +0,05 m.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan kalibrasi ulang bersertifikat pada transmitter.</p>
  <h4>Keterkaitan</h4><p>Memperluas rumus 4A untuk instalasi instrumen nyata. Sumber: Petruzella (2023), ed. ke-6, Bab 2.</p>
  </details>
  <details>
  <summary><h3>D. Validasi Satuan, Bias Pembulatan, dan Anti-NaN</h3></summary>
  <p><strong>Catatan:</strong> Kualitas</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjamin konsistensi satuan (bar vs kPa vs psi) dan mencegah nilai tak terdefinisi (NaN/INF) merambat ke PID.</p>
  <h4>Poin bahasan</h4><p>Penandaan satuan pada nama tag (mis. rPress_bar); pemeriksaan batas REAL; penolakan nilai non-finit sebelum masuk PID.</p>
  <h4>Definisi &amp; notasi</h4><p>NaN Propagation: satu nilai tidak valid di input PID dapat membuat akumulator integral rusak permanen hingga blok di-reset.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika nilai berada di luar batas fisik yang masuk akal atau bFault = TRUE maka tahan PV aman dan hentikan integrasi PID.</p>
  <h4>Contoh &amp; latihan</h4><p>Menamai `rTempReactor_degC` mencegah teknisi mengira nilai dalam Fahrenheit. Latihan: buat daftar 5 aturan penamaan tag analog beserta satuannya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas standar manajemen mutu kalibrasi ISO/IEC 17025.</p>
  <h4>Keterkaitan</h4><p>Menerapkan standar penamaan Buku 18 pada variabel proses analog. Sumber: PLCopen Coding Guidelines v1.0; John &amp;amp; Tiegelkamp (2010), ed. ke-2, Bab 3.</p>
  </details>
  <details>
  <summary><h3>E. Studi Kasus Penskalaan Multi-Sensor dalam Satu Stasiun</h3></summary>
  <p><strong>Catatan:</strong> Praktik</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengintegrasikan 4 sensor analog (tekanan, level, suhu, aliran) dengan satu FB penskalaan seragam.</p>
  <h4>Poin bahasan</h4><p>Struktur UDT_AnalogIn (Raw, LRV, URV, PV, AlarmHH/H/L/LL, WireBreak); loop pemrosesan bersih; verifikasi lintas tabel.</p>
  <h4>Definisi &amp; notasi</h4><p>FB_AnalogInput: pembungkus standar yang menyatukan penskalaan, deteksi wire-break NAMUR NE 43, filtering ringan, dan alarm batas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Satu panggilan `FB_AnalogInput` memproses setiap sensor dari nilai INT mentah menjadi UDT siap pakai untuk HMI dan PID.</p>
  <h4>Contoh &amp; latihan</h4><p>Empat sensor tangki pencampur berbagi definisi `FB_AnalogInput` dengan konfigurasi UDT masing-masing. Latihan: rancang daftar field `UDT_AnalogIn` minimal 10 anggota.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup desain grafis HMI (dibahas pada buku HMI/SCADA rumpun ini).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan penskalaan linear ke pemrosesan non-linear Bab 5. Sumber: Petruzella (2023), ed. ke-6, Bab 2; John &amp;amp; Tiegelkamp (2010), ed. ke-2, Bab 3.</p>
  </details>
  <details>
  <summary><h3>F. Verifikasi Tabel Kalibrasi 5-Titik di PLC</h3></summary>
  <p><strong>Catatan:</strong> Pengujian</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa kelurusan penskalaan analog pada 5 titik uji standar (0%, 25%, 50%, 75%, 100%).</p>
  <h4>Poin bahasan</h4><p>Injeksi arus 4, 8, 12, 16, dan 20 mA; pencatatan raw count dan PV aktual; perhitungan galat persen span.</p>
  <h4>Definisi &amp; notasi</h4><p>5-Point Calibration Check: verifikasi lapangan yang memastikan linieritas dan offset kartu ADC serta rumus penskalaan sudah tepat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Galat (%) = ((PV_baca - PV_ideal) / (URV - LRV)) x 100%; target lulus komisioning umumnya &amp;lt;= +/- 0,25% span.</p>
  <h4>Contoh &amp; latihan</h4><p>Sensor 0-10 bar diuji pada 8 mA (2,5 bar), 12 mA (5,0 bar), dan 16 mA (7,5 bar). Latihan: hitung persen galat jika pembacaan pada 12 mA adalah 5,02 bar.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan sertifikat kalibrasi laboratorium terakreditasi.</p>
  <h4>Keterkaitan</h4><p>Melengkapi validasi multi-sensor Bab 4E sebelum masuk non-linear Bab 5. Sumber: Petruzella (2023), ed. ke-6, Bab 2.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Penskalaan Non-Linear dan Linearisasi di PLC</h2></summary>
<p><strong>Catatan:</strong> Penskalaan</p>
  <details>
  <summary><h3>A. Ekstraksi Akar Kuadrat untuk Pengukuran Aliran DP</h3></summary>
  <p><strong>Catatan:</strong> Implementasi</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonversi sinyal tekanan diferensial (orifice plate) menjadi laju alir menggunakan akar kuadrat.</p>
  <h4>Poin bahasan</h4><p>Hubungan Q berbanding lurus dengan akar delta-P; low-flow cutoff untuk mencegah noise sekitar nol; larangan double square-root.</p>
  <h4>Definisi &amp; notasi</h4><p>Square-Root Extraction: transformasi Q = Q_max x sqrt(fraksi_DP) ketika transmitter belum melakukan ekstraksi akar internal.</p>
  <h4>Rumus &amp; prosedur</h4><p>f = MAX(0.0, (I - 4.0) / 16.0); jika f &amp;lt; f_cutoff maka Q = 0.0; else Q = Q_max x SQRT(f).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sinyal DP 12 mA (f = 0,5), aliran aktual adalah sqrt(0,5) = 70,71% dari Q_max, bukan 50%. Latihan: hitung aliran pada 5 mA, 8 mA, dan 16 mA untuk Q_max = 120 m3/jam.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan geometri orifice plate ISO 5167.</p>
  <h4>Keterkaitan</h4><p>Melengkapi penskalaan linear Bab 4 dengan kasus aliran industri paling umum. Sumber: Petruzella (2023), ed. ke-6, Bab 2; DYAII Scaling Guide.</p>
  <h4>Kesalahan umum</h4><p>Melakukan ekstraksi akar di PLC padahal transmitter DP sudah disetel ke mode keluaran square-root (double root).</p>
  </details>
  <details>
  <summary><h3>B. Interpolasi Linear Sepotong-sepotong (Lookup Table)</h3></summary>
  <p><strong>Catatan:</strong> Algoritma</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melinearisasi tangki berpenampang tidak seragam (silinder horizontal/kerucut) dengan tabel titik di PLC.</p>
  <h4>Poin bahasan</h4><p>Array pasangan (x_i, y_i) terurut menaik; pencarian interval aktif; interpolasi linear antar dua titik terdekat.</p>
  <h4>Definisi &amp; notasi</h4><p>Piecewise Linear Lookup: pendekatan kurva non-linear dengan serangkaian segmen garis lurus berurutan yang mudah dihitung PLC.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk x_i &amp;lt;= x &amp;lt;= x_{i+1}: y = y_i + ((x - x_i) / (x_{i+1} - x_i)) x (y_{i+1} - y_i).</p>
  <h4>Contoh &amp; latihan</h4><p>Tangki bahan bakar horizontal memakai 11 titik kalibrasi level-ke-liter; level 1,25 m diinterpolasi di antara titik 1,0 m dan 1,5 m. Latihan: hitung volume terinterpolasi pada x = 1,25 m jika (1,0; 800 L) dan (1,5; 1450 L).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas regresi polinomial orde tinggi atau splines kubik.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan struktur array/UDT dari Buku 18 untuk perhitungan cepat. Sumber: John &amp;amp; Tiegelkamp (2010), ed. ke-2, Bab 3.</p>
  </details>
  <details>
  <summary><h3>C. Pemrosesan Termokopel dan RTD secara Fungsional</h3></summary>
  <p><strong>Catatan:</strong> Sensor</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami opsi kartu input suhu langsung vs transmitter 4-20 mA untuk pembacaan RTD/termokopel.</p>
  <h4>Poin bahasan</h4><p>Resolusi 0,1 C pada kartu RTD/TC; kompensasi sambungan dingin (CJC) di level kartu; keuntungan transmitter kepala sensor.</p>
  <h4>Definisi &amp; notasi</h4><p>Cold-Junction Compensation (CJC): koreksi tegangan referensi pada terminal input termokopel agar pembacaan suhu akurat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada kartu input RTD/TC Siemens, nilai suhu langsung terbaca sebagai INT / 10.0 (mis. raw 253 = 25,3 C).</p>
  <h4>Contoh &amp; latihan</h4><p>Sinyal RTD Pt100 di dekat motor besar lebih stabil jika dikonversi ke 4-20 mA di kepala sensor sebelum ditarik 40 m ke PLC. Latihan: bandingkan 2 kelebihan dan 2 kekurangan kartu RTD langsung vs transmitter 4-20 mA.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas fisika efek Seebeck atau kurva Callendar-Van Dusen detail (Buku 44).</p>
  <h4>Keterkaitan</h4><p>Melengkapi strategi pemetaan sinyal lapangan Bab 1-4. Sumber: Petruzella (2023), ed. ke-6, Bab 2.</p>
  </details>
  <details>
  <summary><h3>D. Low-Flow Cutoff dan Hysteresis Sekitar Titik Nol</h3></summary>
  <p><strong>Catatan:</strong> Kualitas</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghilangkan akumulasi aliran palsu (totalizer drift) akibat noise kecil saat pompa berhenti.</p>
  <h4>Poin bahasan</h4><p>Penetapan ambang cutoff 1-3% dari span; pemakaian hysteresis kecil agar pembacaan tidak berkedip di ambang.</p>
  <h4>Definisi &amp; notasi</h4><p>Low-Flow Cutoff: aturan perangkat lunak yang memaksa laju alir ke nol saat sinyal DP berada di bawah ambang kebisingan dasar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika f &amp;lt;= 0,01 (mis. 4,16 mA) paksa Q = 0,0; buka kembali hanya jika f &amp;gt;= 0,015.</p>
  <h4>Contoh &amp; latihan</h4><p>Mencegah totalizer air bertambah 20 L semalam ketika katup sudah tertutup rapat namun sinyal bergetar di 4,05 mA. Latihan: hitung arus batas cutoff 2% pada 4-20 mA.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku pada sinyal aliran yang tidak mengukur kebocoran mikro.</p>
  <h4>Keterkaitan</h4><p>Melindungi integritas totalizer pada subbab 5E. Sumber: Petruzella (2023), ed. ke-6, Bab 2.</p>
  </details>
  <details>
  <summary><h3>E. Totalizer Aliran Sederhana dan Pencegahan Akumulasi Error</h3></summary>
  <p><strong>Catatan:</strong> Implementasi</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengintegrasikan laju alir sesaat terhadap waktu scan task untuk mendapatkan volume kumulatif.</p>
  <h4>Poin bahasan</h4><p>Pemilihan satuan dt sesuai task; risiko kehilangan presisi REAL pada angka besar (gunakan LREAL atau dual-counter).</p>
  <h4>Definisi &amp; notasi</h4><p>Precision Loss (Float): penambahan angka sangat kecil (mis. 0,001 L) ke totalizer REAL besar (mis. 1.000.000 L) berhenti menambah karena batas mantissa 24-bit.</p>
  <h4>Rumus &amp; prosedur</h4><p>dV = Q_Lps x (dt_ms / 1000.0); pisahkan penghitung fraksi `rFrac` (0..1000 L) dan penghitung integer `diTotal_m3`.</p>
  <h4>Contoh &amp; latihan</h4><p>Setiap kali `rFrac &amp;gt;= 1000.0`, kurangi 1000.0 dan naikkan `diTotal_m3 := diTotal_m3 + 1`. Latihan: hitung volume 1 jam untuk laju 2,5 L/s.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan flow computer bersertifikat Custody Transfer.</p>
  <h4>Keterkaitan</h4><p>Menutup bagian penskalaan sebelum masuk filtering ringan Bab 6. Sumber: IEC 61131-3:2025; John &amp;amp; Tiegelkamp (2010), ed. ke-2, Bab 3.</p>
  </details>
</details>
<details>
<summary><h2>Bab 6: Filtering Ringan dan Alarm Batas pada Level PLC</h2></summary>
<p><strong>Catatan:</strong> Pemrosesan Sinyal</p>
  <details>
  <summary><h3>A. Filter Rata-Rata Bergerak (Moving Average)</h3></summary>
  <p><strong>Catatan:</strong> Algoritma</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Meredam fluktuasi acak pembacaan PV menggunakan jendela rata-rata sederhana di PLC.</p>
  <h4>Poin bahasan</h4><p>Buffer sirkular N sampel; trade-off kelancaran sinyal vs keterlambatan fasa; pemilihan N sesuai frekuensi noise.</p>
  <h4>Definisi &amp; notasi</h4><p>Moving Average: rata-rata aritmetika dari N pembacaan terakhir PV untuk memperhalus tren tanpa komputasi berat.</p>
  <h4>Rumus &amp; prosedur</h4><p>PV_f[k] = (1 / N) x sum(PV[k - i] untuk i = 0..N-1). Pembaruan efisien: Sum := Sum - Old + New.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan N = 8 sampel pada task 100 ms, jendela filter mencakup 0,8 s dan meredam riak pompa kecil. Latihan: hitung output rata-rata bergerak N = 4 untuk deret 10, 12, 11, 13, 14.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan filter IIR/FIR orde tinggi atau analisis Nyquist (Buku 44).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan penskalaan Bab 4-5 ke sinyal PV siap alarm dan PID. Sumber: Petruzella (2023), ed. ke-6, Bab 2; Bolton (2015), ed. ke-6, Bab 2.</p>
  </details>
  <details>
  <summary><h3>B. Filter Eksponensial (First-Order Lag / EMA)</h3></summary>
  <p><strong>Catatan:</strong> Algoritma</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan filter orde satu ringan yang hanya membutuhkan satu variabel memori state.</p>
  <h4>Poin bahasan</h4><p>Faktor smoothing alpha (0 &amp;lt; alpha &amp;lt;= 1); hubungan konstanta waktu tau dengan periode scan dt; perilaku step response.</p>
  <h4>Definisi &amp; notasi</h4><p>EMA (Exponential Moving Average): filter digital orde satu yang memberi bobot lebih besar pada pembacaan terbaru dan meluruhkan riwayat secara eksponensial.</p>
  <h4>Rumus &amp; prosedur</h4><p>y[k] = y[k-1] + alpha x (x[k] - y[k-1]), dengan alpha = dt / (tau + dt).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika dt = 0,1 s dan tau = 0,9 s maka alpha = 0,1; perubahan step PV mencapai ~63,2% setelah 0,9 s. Latihan: hitung alpha untuk dt = 0,05 s dan tau = 0,45 s.</p>
  <h4>Batas Cakupan</h4><p>Bukan pengganti peredaman noise perangkat keras atau anti-aliasing (Buku 44).</p>
  <h4>Keterkaitan</h4><p>Digunakan pula untuk memperhalus suku derivatif PID pada Bab 9. Sumber: Petruzella (2023), ed. ke-6, Bab 14.</p>
  </details>
  <details>
  <summary><h3>C. Filter Median untuk Menolak Lonjakan (Spike Rejection)</h3></summary>
  <p><strong>Catatan:</strong> Algoritma</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghapus spike sesaat satu siklus tanpa mengaburkan tepi perubahan nyata pada PV.</p>
  <h4>Poin bahasan</h4><p>Jendela ganjil kecil (N = 3 atau N = 5); perbandingan keunggulan terhadap moving average saat menghadapi lonjakan besar.</p>
  <h4>Definisi &amp; notasi</h4><p>Median Filter: memilih nilai tengah dari tiga atau lima sampel berurutan sehingga satu pembacaan liar langsung terbuang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk N = 3 sampel (a, b, c): urutkan menjadi (min, mid, max) lalu ambil mid sebagai nilai valid.</p>
  <h4>Contoh &amp; latihan</h4><p>Deret level tangki [50, 51, 98, 51, 52] menghasilkan median 51 saat terjadi spike 98 akibat interferensi kontaktor. Latihan: hitung rata-rata vs median pada deret tersebut.</p>
  <h4>Batas Cakupan</h4><p>Kurang efektif jika gangguan bertahan lebih dari separuh ukuran jendela.</p>
  <h4>Keterkaitan</h4><p>Melengkapi filter EMA 6B untuk lingkungan industri berisik. Sumber: John &amp;amp; Tiegelkamp (2010), ed. ke-2, Bab 3.</p>
  </details>
  <details>
  <summary><h3>D. Alarm Batas HH, H, L, LL dengan Deadband</h3></summary>
  <p><strong>Catatan:</strong> Implementasi</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membangun logika alarm empat tingkat untuk variabel proses dengan deadband anti-chattering.</p>
  <h4>Poin bahasan</h4><p>Pemisahan peringatan (H/L) dan batas kritis (HH/LL); hysteresis/deadband reset; delay on-timer alarm.</p>
  <h4>Definisi &amp; notasi</h4><p>Deadband Alarm: selisih ambang antara titik pengaktifan alarm dan titik pembersihan alarm agar tidak berkedip saat PV berada tepat di batas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alarm H aktif jika PV &amp;gt;= SP_H selama t_delay; Alarm H reset hanya jika PV &amp;lt;= SP_H - Deadband.</p>
  <h4>Contoh &amp; latihan</h4><p>Alarm suhu tinggi aktif pada 80,0 C (delay 2 s) dan baru pulih saat suhu turun di bawah 78,0 C (deadband 2,0 C). Latihan: rancang ambang HH/H/L/LL untuk tangki 0-100%.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup tata kelola rasionalisasi alarm ISA-18.2 skala pabrik.</p>
  <h4>Keterkaitan</h4><p>Memakai struktur alarm terpusat dari Buku 18 Bab 16. Sumber: Petruzella (2023), ed. ke-6, Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengatur alarm tanpa deadband sehingga menghasilkan ratusan notifikasi berkedip dalam satu menit.</p>
  </details>
  <details>
  <summary><h3>E. Prioritas Sinyal untuk Display vs Kendali PID</h3></summary>
  <p><strong>Catatan:</strong> Praktik</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih tingkat filtering berbeda antara tampilan grafik operator dan umpan balik loop PID.</p>
  <h4>Poin bahasan</h4><p>Bahaya over-filtering pada PV PID (menambah lag/dead-time); panduan tau filter kecil untuk PID vs sedikit lebih besar untuk tren HMI.</p>
  <h4>Definisi &amp; notasi</h4><p>Filter Lag Penalty: keterlambatan fasa akibat filter yang terlalu berat memperburuk kestabilan loop kendali tertutup.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan praktis: tau_filter_PID sebaiknya kurang dari 0,1 x konstanta waktu dominan proses; untuk tren HMI boleh lebih halus.</p>
  <h4>Contoh &amp; latihan</h4><p>Suhu tungki lambat memakai filter tau 2 s untuk HMI namun tau 0,2 s untuk masukan PID agar respons tidak tertunda. Latihan: identifikasi risiko jika filter EMA 10 s dipasang pada loop tekanan cepat.</p>
  <h4>Batas Cakupan</h4><p>Analisis margin fasa mendalam berada di rumpun Teori Sistem Kendali.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 6 sebelum pembahasan kendali ON/OFF dan PID Bab 7. Sumber: Petruzella (2023), ed. ke-6, Bab 14.</p>
  </details>
</details>
<details>
<summary><h2>Bab 7: Pengantar Kendali ON/OFF dan Transisi ke PID di PLC</h2></summary>
<p><strong>Catatan:</strong> Kendali Dasar</p>
  <details>
  <summary><h3>A. Anatomi Loop Tertutup di Dalam Program PLC</h3></summary>
  <p><strong>Catatan:</strong> Konsep</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi empat elemen utama kendali umpan balik: SP, PV, Error, dan CO/MV.</p>
  <h4>Poin bahasan</h4><p>Definisi Setpoint (SP), Process Variable (PV), Error (e = SP - PV), Control Output (CO/MV); mode Direct vs Reverse Acting.</p>
  <h4>Definisi &amp; notasi</h4><p>Error (e): selisih antara nilai target (SP) dan nilai terukur (PV) yang menjadi masukan utama algoritma kendali.</p>
  <h4>Rumus &amp; prosedur</h4><p>Reverse Acting (pemanas): e = SP - PV (naikkan output saat PV di bawah SP). Direct Acting (pendingin): e = PV - SP.</p>
  <h4>Contoh &amp; latihan</h4><p>Pemanas air (SP = 60 C, PV = 55 C) memiliki e = +5 C sehingga elemen pemanas dinaikkan. Latihan: tentukan direct atau reverse acting untuk sistem pendingin ruangan dan pengosongan tangki.</p>
  <h4>Batas Cakupan</h4><p>Bukan pemodelan fungsi alih domain Laplace (rumpun Teori Sistem Kendali).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sinyal PV Bab 4-6 ke mekanisme kendali Bab 7-12. Sumber: Petruzella (2023), ed. ke-6, Bab 14.</p>
  </details>
  <details>
  <summary><h3>B. Kendali Dua Posisi (ON/OFF) dengan Hysteresis</h3></summary>
  <p><strong>Catatan:</strong> Implementasi</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengimplementasikan kendali bang-bang sederhana untuk proses termal atau level berinersia besar.</p>
  <h4>Poin bahasan</h4><p>Zona mati/hysteresis; osilasi alamiah di sekitar SP; perlindungan umur kontak relay/kontaktor.</p>
  <h4>Definisi &amp; notasi</h4><p>Hysteresis Kendali: lebar pita di sekitar SP tempat output mempertahankan status sebelumnya untuk mencegah switching cepat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pemanas: ON jika PV &amp;lt;= SP - H/2; OFF jika PV &amp;gt;= SP + H/2.</p>
  <h4>Contoh &amp; latihan</h4><p>SP = 70 C dengan hysteresis 4 C: pemanas menyala di bawah 68 C dan mati di atas 72 C. Latihan: tulis logika ST kendali ON/OFF pompa pengisian tangki antara 30% dan 80%.</p>
  <h4>Batas Cakupan</h4><p>Kurang cocok untuk proses yang menuntut kestabilan presisi tinggi.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan keterbatasan ON/OFF yang memotivasi pemakaian PID. Sumber: Petruzella (2023), ed. ke-6, Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan pembanding sederhana PV &amp;lt; SP tanpa hysteresis sehingga kontaktor menggetar cepat (chattering) hingga rusak.</p>
  </details>
  <details>
  <summary><h3>C. Waktu Siklus Minimum dan Proteksi Aktuator Diskret</h3></summary>
  <p><strong>Catatan:</strong> Operasional</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menambahkan batas waktu minimum ON dan OFF agar kompresor/pompa tidak cepat aus.</p>
  <h4>Poin bahasan</h4><p>Timer minimum ON time; timer minimum OFF time (dwell); perlindungan arus lonjakan start ulang motor.</p>
  <h4>Definisi &amp; notasi</h4><p>Minimum Dwell Time: jeda paksa sebelum aktuator boleh berpindah status lagi meski error sudah melewati ambang.</p>
  <h4>Rumus &amp; prosedur</h4><p>bAllowStart := NOT bIsRunning AND TON_MinOff.Q; bAllowStop := bIsRunning AND TON_MinOn.Q.</p>
  <h4>Contoh &amp; latihan</h4><p>Kompresor pendingin diberi minimum OFF time 180 detik agar tekanan refrigeran sempat seimbang sebelum start ulang. Latihan: gabungkan logika hysteresis 7B dengan minimum OFF time.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan starter soft-start atau VFD.</p>
  <h4>Keterkaitan</h4><p>Melengkapi keandalan kontrol ON/OFF sebelum kendali kontinu. Sumber: Petruzella (2023), ed. ke-6, Bab 7 &amp;amp; 14.</p>
  </details>
  <details>
  <summary><h3>D. Kapan Memilih ON/OFF vs PID di Proyek Otomasi</h3></summary>
  <p><strong>Catatan:</strong> Keputusan</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih strategi kendali paling sederhana yang mampu memenuhi toleransi proses.</p>
  <h4>Poin bahasan</h4><p>Kriteria toleransi deviasi; jenis aktuator (kontaktor vs katup analog/VFD); biaya perangkat keras; kemudahan pemeliharaan teknisi.</p>
  <h4>Definisi &amp; notasi</h4><p>Control Adequacy: memilih algoritma sesuai kebutuhan proses fisik tanpa menambah kompleksitas tuning yang tidak perlu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika toleransi +/- 2-5% memadai dan aktuator diskret -&gt; pilih ON/OFF; jika butuh kestabilan ketat dan aktuator modulasi -&gt; pilih P/PI/PID.</p>
  <h4>Contoh &amp; latihan</h4><p>Tangki penampungan air limbah cukup memakai ON/OFF, sedangkan penukar panas pasteurisasi wajib memakai PID. Latihan: tentukan pilihan kendali untuk 5 aplikasi pabrik.</p>
  <h4>Batas Cakupan</h4><p>Teori kendali lanjutan dan MPC di luar cakupan Buku 19.</p>
  <h4>Keterkaitan</h4><p>Memandu keputusan desain sebelum masuk struktur P/PI/PID di Bab 8. Sumber: Petruzella (2023), ed. ke-6, Bab 14.</p>
  </details>
  <details>
  <summary><h3>E. Kendali Proporsional Waktu (PWM / Time-Proportioned Output)</h3></summary>
  <p><strong>Catatan:</strong> Implementasi</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjembatani keluaran PID kontinu (0-100%) ke aktuator diskret (SSR pemanas) menggunakan duty cycle.</p>
  <h4>Poin bahasan</h4><p>Periode PWM lambat (1-10 s untuk SSR pemanas); perhitungan T_on = (u / 100) x T_pwm; batas minimum pulsa.</p>
  <h4>Definisi &amp; notasi</h4><p>Time-Proportioned Control: teknik menyalakan dan mematikan output digital dalam periode tetap dengan rasio ON sebanding nilai output PID.</p>
  <h4>Rumus &amp; prosedur</h4><p>T_on = (CLAMP(u_pct, 0, 100) / 100.0) x T_pwm; output TRUE selama waktu siklus lokal &amp;lt; T_on.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan T_pwm = 4 s dan output PID 35%, SSR pemanas ON selama 1,4 s lalu OFF selama 2,6 s. Latihan: hitung T_on untuk keluaran PID 20%, 60%, dan 85% pada T_pwm = 10 s.</p>
  <h4>Batas Cakupan</h4><p>Hindari periode cepat di bawah 1 s untuk relay mekanik.</p>
  <h4>Keterkaitan</h4><p>Menjadi opsi aktuasi penting bagi blok PID Bab 8-10. Sumber: Petruzella (2023), ed. ke-6, Bab 14.</p>
  </details>
</details>
<details>
<summary><h2>Bab 8: Bentuk P dan PI di Dalam PLC</h2></summary>
<p><strong>Catatan:</strong> PID PLC</p>
  <details>
  <summary><h3>A. Suku Proporsional (P) dan Konsep Proportional Band</h3></summary>
  <p><strong>Catatan:</strong> Konsep</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami respons proporsional langsung antara error dan keluaran kendali di PLC.</p>
  <h4>Poin bahasan</h4><p>Rumus u_P = Kp x e + Bias; hubungan Proportional Band PB (%) = 100 / Kp; munculnya steady-state error (offset).</p>
  <h4>Definisi &amp; notasi</h4><p>Proportional Band (PB): persentase rentang error yang menghasilkan perubahan keluaran kendali penuh 0% hingga 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>u_P = Kp x e + u_bias; Kp = 100 / PB(%). Contoh: PB = 25% setara Kp = 4,0.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan Kp = 2,0 dan u_bias = 50%, error +10% memberi keluaran 70%; pada e = 0% output kembali ke 50%. Latihan: hitung u_P untuk e = -5%, 0%, +8% dengan Kp = 3,0 dan bias 40%.</p>
  <h4>Batas Cakupan</h4><p>Analisis domain frekuensi Bode/Nyquist berada di rumpun Teori Sistem Kendali.</p>
  <h4>Keterkaitan</h4><p>Membangun fondasi bentuk PI dan PID pada bab berikutnya. Sumber: Petruzella (2023), ed. ke-6, Bab 14.</p>
  </details>
  <details>
  <summary><h3>B. Suku Integral (I) untuk Menghilangkan Offset</h3></summary>
  <p><strong>Catatan:</strong> Konsep</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami cara kerja akumulator integral dalam menghapus galat tunak (steady-state error).</p>
  <h4>Poin bahasan</h4><p>Penjumlahan error terhadap waktu dt; parameter Ti (integral/reset time) vs Ki = Kp / Ti; satuan repeats/minute vs detik.</p>
  <h4>Definisi &amp; notasi</h4><p>Reset Time (Ti): waktu yang dibutuhkan suku integral untuk menggandakan kontribusi suku proporsional saat error konstan.</p>
  <h4>Rumus &amp; prosedur</h4><p>u_I[k] = u_I[k-1] + (Kp / Ti) x e[k] x dt (bentuk ISA diskret paralel sederhana).</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan Kp = 2,0, Ti = 20 s, e = 5%, dan dt = 0,1 s, tambahan integral tiap siklus adalah (2/20) x 5 x 0,1 = +0,05%. Latihan: hitung kenaikan u_I setelah 10 detik error konstan.</p>
  <h4>Batas Cakupan</h4><p>Hanya pada tingkat implementasi prosedural di PLC.</p>
  <h4>Keterkaitan</h4><p>Melengkapi keterbatasan P-only pada subbab 8A. Sumber: Petruzella (2023), ed. ke-6, Bab 14.</p>
  </details>
  <details>
  <summary><h3>C. Mengapa PI Cukup untuk Sebagian Besar Loop Pabrik</h3></summary>
  <p><strong>Catatan:</strong> Praktik</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali jenis proses yang stabil dan cukup dikendalikan dengan mode PI tanpa derivatif.</p>
  <h4>Poin bahasan</h4><p>Loop aliran dan tekanan yang berisik; sensitivitas D terhadap noise pengukuran; kemudahan pemeliharaan 2 parameter.</p>
  <h4>Definisi &amp; notasi</h4><p>PI Dominance: di industri proses, sebagian besar loop aliran, tekanan, dan level memakai PI karena suku D justru memperkuat noise sinyal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Start point prosedural: gunakan PI untuk aliran/tekanan/level; pertimbangkan penambahan D terutama pada proses termal yang lambat.</p>
  <h4>Contoh &amp; latihan</h4><p>Loop laju alir pompa VFD berfluktuasi tajam jika D diaktifkan, tetapi halus dan akurat dalam mode PI. Latihan: klasifikasikan 4 loop pabrik ke kandidat P, PI, atau PID.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan kaskade atau feedforward kompleks (rumpun Teori Sistem Kendali).</p>
  <h4>Keterkaitan</h4><p>Memandu keputusan sebelum mempelajari suku D di Bab 9. Sumber: Petruzella (2023), ed. ke-6, Bab 14.</p>
  </details>
  <details>
  <summary><h3>D. Integral Windup dan Pencegahan (Anti-Windup)</h3></summary>
  <p><strong>Catatan:</strong> Keandalan</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah kejenuhan akumulator integral ketika aktuator mencapai batas 0% atau 100%.</p>
  <h4>Poin bahasan</h4><p>Penyebab windup (katup sudah penuh tapi error masih ada); metode clamping/conditional integration; back-calculation ringkas.</p>
  <h4>Definisi &amp; notasi</h4><p>Integral Windup: penumpukan nilai integral berlebihan saat output tersaturasi sehingga sistem mengalami overshoot parah saat setpoint tercapai.</p>
  <h4>Rumus &amp; prosedur</h4><p>Conditional integration: hentikan penambahan u_I jika (u_total &amp;gt;= u_max AND e &amp;gt; 0) OR (u_total &amp;lt;= u_min AND e &amp;lt; 0).</p>
  <h4>Contoh &amp; latihan</h4><p>Saat tangki masih kosong, katup sudah 100% terbuka; anti-windup membekukan integral agar tidak menumpuk hingga tangki meluap. Latihan: tulis 4 baris logika ST conditional integration.</p>
  <h4>Batas Cakupan</h4><p>Analisis kestabilan anti-windup matematis di luar cakupan Buku 19.</p>
  <h4>Keterkaitan</h4><p>Wajib dipasang di setiap blok PI/PID yang dipakai di produksi. Sumber: Petruzella (2023), ed. ke-6, Bab 14; John &amp;amp; Tiegelkamp (2010), ed. ke-2, Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan akumulator integral terus bertambah tanpa batas selama aktuator tertahan di 100%.</p>
  </details>
  <details>
  <summary><h3>E. Perbedaan Bentuk ISA (Dependent) vs Paralel (Independent)</h3></summary>
  <p><strong>Catatan:</strong> Standar</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca persamaan blok PID vendor agar tidak salah memasukkan nilai gain/reset/derivative.</p>
  <h4>Poin bahasan</h4><p>Bentuk ISA: u = Kp x (e + (1/Ti) int e dt + Td de/dt); bentuk paralel: u = Kp e + Ki int e dt + Kd de/dt; konversi parameter.</p>
  <h4>Definisi &amp; notasi</h4><p>Konversi Parameter: hubungan Ki = Kp / Ti dan Kd = Kp x Td antara bentuk paralel dan standar ISA.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika blok memakai menit per repeat (min/rep), konversi ke detik: Ti(s) = 60 x Ti(min/rep); jika repeats/min: Ti(s) = 60 / rpm.</p>
  <h4>Contoh &amp; latihan</h4><p>Gain Kp = 2,0 dan Ti = 0,5 menit/repeat pada bentuk ISA setara Ki = 2,0 / 30 s = 0,0667 s^-1 pada bentuk paralel. Latihan: konversi 3 set parameter antara ISA dan paralel.</p>
  <h4>Batas Cakupan</h4><p>Selalu periksa manual instruksi PID pada platform PLC yang dipakai.</p>
  <h4>Keterkaitan</h4><p>Mencegah kesalahan besar saat memindahkan parameter antar merek PLC. Sumber: Petruzella (2023), ed. ke-6, Bab 14.</p>
  </details>
</details>
<details>
<summary><h2>Bab 9: Suku Derivatif (D) dan Bentuk PID Lengkap di PLC</h2></summary>
<p><strong>Catatan:</strong> PID PLC</p>
  <details>
  <summary><h3>A. Peran Suku Derivatif dalam Meredam Overshoot</h3></summary>
  <p><strong>Catatan:</strong> Konsep</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami cara kerja aksi derivatif dalam mengantisipasi laju perubahan proses lambat.</p>
  <h4>Poin bahasan</h4><p>Karakteristik prediktif/pengereman; cocok untuk suhu reaktor/oven berinersia besar; ketidakcocokan pada sinyal berisik.</p>
  <h4>Definisi &amp; notasi</h4><p>Derivative Time (Td): parameter waktu yang menentukan seberapa kuat suku D bereaksi terhadap kemiringan perubahan PV.</p>
  <h4>Rumus &amp; prosedur</h4><p>u_D = Kd x (de / dt) atau versi praktis pada PV: u_D = -Kd x (dPV / dt).</p>
  <h4>Contoh &amp; latihan</h4><p>Saat suhu oven naik cepat menuju setpoint, suku D mengurangi daya pemanas lebih awal untuk mencegah overshoot. Latihan: jelaskan efek tanda negatif pada dPV/dt saat suhu naik cepat.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan kestabilan pole/zero domain-s ada di rumpun Teori Sistem Kendali.</p>
  <h4>Keterkaitan</h4><p>Melengkapi bentuk PI Bab 8 menjadi PID lengkap. Sumber: Petruzella (2023), ed. ke-6, Bab 14.</p>
  </details>
  <details>
  <summary><h3>B. Derivative on Measurement untuk Mencegah Derivative Kick</h3></summary>
  <p><strong>Catatan:</strong> Praktik</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung turunan hanya dari PV (bukan dari error e) agar perubahan setpoint mendadak tidak memicu hentakan output.</p>
  <h4>Poin bahasan</h4><p>Penyebab spike output saat SP berubah tangga (step); keunggulan rumus -dPV/dt; perilaku respons saat gangguan beban.</p>
  <h4>Definisi &amp; notasi</h4><p>Derivative Kick: lonjakan sesaat keluaran PID yang sangat besar ketika operator mengubah nilai SP secara mendadak.</p>
  <h4>Rumus &amp; prosedur</h4><p>u_D[k] = -Kp x Td x ((PV[k] - PV[k-1]) / dt), sehingga delta_SP tidak masuk ke suku turunan.</p>
  <h4>Contoh &amp; latihan</h4><p>Perubahan SP dari 50 C ke 60 C dalam satu scan menghasilkan lonjakan D = 0 jika menggunakan Derivative on Measurement. Latihan: hitung kick jika dE/dt dipakai pada dt = 0,1 s, Kp = 2, Td = 5 s.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan fungsi setpoint ramping jika proses sangat sensitif.</p>
  <h4>Keterkaitan</h4><p>Praktik standar pada hampir seluruh blok PID industri modern. Sumber: Petruzella (2023), ed. ke-6, Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menghitung derivatif langsung dari error e sehingga setiap perubahan SP memukul katup kontrol dengan spike tajam.</p>
  </details>
  <details>
  <summary><h3>C. Filter Suku Derivatif (Low-Pass pada D)</h3></summary>
  <p><strong>Catatan:</strong> Implementasi</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memadukan suku D dengan filter orde satu agar noise kuantisasi ADC tidak diperkuat.</p>
  <h4>Poin bahasan</h4><p>Koefisien filter N (umumnya N = 8..20); waktu filter tau_D = Td / N; trade-off redaman noise vs efektivitas pengereman.</p>
  <h4>Definisi &amp; notasi</h4><p>Filtered Derivative: suku D yang dilewatkan filter EMA ringan agar lonjakan kecil 1-2 LSB tidak mengguncang aktuator.</p>
  <h4>Rumus &amp; prosedur</h4><p>tau_D = Td / N; terapkan EMA (Bab 6B) pada nilai u_D mentah dengan alpha_D = dt / (tau_D + dt).</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan Td = 10 s dan N = 10, filter memiliki tau_D = 1,0 s yang cukup meredam noise ADC 12-bit tanpa mematikan fungsi D. Latihan: hitung tau_D untuk Td = 6 s dan N = 12.</p>
  <h4>Batas Cakupan</h4><p>Perancangan filter notch atau spektral berada di Buku 44.</p>
  <h4>Keterkaitan</h4><p>Memakai kembali teknik filter EMA dari Bab 6B. Sumber: Petruzella (2023), ed. ke-6, Bab 14.</p>
  </details>
  <details>
  <summary><h3>D. Struktur Pseudocode FB_PID Lengkap dalam ST</h3></summary>
  <p><strong>Catatan:</strong> Implementasi</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyatukan P, I (anti-windup), D (on PV + terfilter), dan saturasi output ke satu blok ST transparan.</p>
  <h4>Poin bahasan</h4><p>Parameter input/output standar; urutan hitung setiap scan dt; proteksi pembagian dt nol; batas u_min..u_max.</p>
  <h4>Definisi &amp; notasi</h4><p>Cyclic PID Call: pemanggilan blok PID pada interval waktu tetap dt agar perhitungan integral dan derivatif akurat.</p>
  <h4>Rumus &amp; prosedur</h4><p>rOutRaw := rP + rI_next + rD_filt; rOut := LIMIT(rOutMin, rOutRaw, rOutMax).</p>
  <h4>Contoh &amp; latihan</h4><p>Blok `FB_PID_Simple` dipanggil di task siklik 100 ms dengan `rDt := 0.1` dan batas keluaran `0.0..100.0%`. Latihan: tulis daftar variabel `VAR_INPUT`, `VAR_OUTPUT`, dan `VAR` untuk `FB_PID_Simple`.</p>
  <h4>Batas Cakupan</h4><p>Untuk aplikasi kritis produksi, utamakan blok PID tersertifikasi bawaan vendor bila tersedia.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan aturan POU modular Buku 18 dengan rumus Bab 8-9. Sumber: IEC 61131-3:2025; Petruzella (2023), ed. ke-6, Bab 14.</p>
  </details>
  <details>
  <summary><h3>E. Memeriksa Tanda Aksi dan Batasan Operasional Blok PID</h3></summary>
  <p><strong>Catatan:</strong> Pengujian</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi arah keluaran PID dan saturasi menggunakan simulator sebelum menyentuh proses nyata.</p>
  <h4>Poin bahasan</h4><p>Uji step error kecil (SP naik -&gt; CO naik pada reverse acting); uji batas 0% dan 100%; uji perubahan mode.</p>
  <h4>Definisi &amp; notasi</h4><p>Action Direction Check: verifikasi wajib bahwa arah gerak katup/output PID benar-benar melawan penyimpangan PV.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika PV turun di bawah SP pada pemanas dan CO justru turun, berarti konfigurasi Direct/Reverse terbalik.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji kering menunjukkan error +2 C menaikkan output pemanas dari 40% ke 44% (sesuai Kp = 2,0). Latihan: buat 4 skenario uji simulasi untuk `FB_PID_Simple`.</p>
  <h4>Batas Cakupan</h4><p>Bukan pengujian keselamatan fungsional penuh.</p>
  <h4>Keterkaitan</h4><p>Menjadi pintu masuk menuju prosedur mode &amp;amp; bumpless transfer di Bab 10. Sumber: Petruzella (2023), ed. ke-6, Bab 14.</p>
  </details>
</details>
<details>
<summary><h2>Bab 10: Mode Manual/Auto, Bumpless Transfer, dan Tracking</h2></summary>
<p><strong>Catatan:</strong> Operasional</p>
  <details>
  <summary><h3>A. Arsitektur Mode Operasi Blok PID</h3></summary>
  <p><strong>Catatan:</strong> Konsep</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan mode kerja standar blok PID di lantai produksi (Manual, Auto, Track/Hold, Fault).</p>
  <h4>Poin bahasan</h4><p>Perbedaan kontrol operator (Manual) vs kontrol loop tertutup (Auto); mode Override/Tracking untuk interlock keselamatan.</p>
  <h4>Definisi &amp; notasi</h4><p>Operating Mode: status kendali blok PID yang menentukan apakah nilai keluaran berasal dari input operator atau dari algoritma PID.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prioritas mode aman: Fault/Safety Override &amp;gt; Manual &amp;gt; Auto.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat operator menekan tombol Manual di HMI, keluaran katup mengikuti `rManVal` sambil tetap diproteksi batas 0..100%. Latihan: buat tabel transisi mode antara Manual, Auto, dan Fault.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas tata letak grafis faceplate HMI.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan implementasi FB_PID Bab 9 ke pengoperasian pabrik. Sumber: Petruzella (2023), ed. ke-6, Bab 14; John &amp;amp; Tiegelkamp (2010), ed. ke-2, Bab 3.</p>
  </details>
  <details>
  <summary><h3>B. Bumpless Transfer dari Manual ke Auto</h3></summary>
  <p><strong>Catatan:</strong> Implementasi</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari lonjakan mendadak pada aktuator saat operator beralih dari mode Manual ke Auto.</p>
  <h4>Poin bahasan</h4><p>Inisialisasi akumulator integral I := u_man - u_P; penyelarasan PV/SP saat transisi; hasil keluaran mulus tanpa sentakan.</p>
  <h4>Definisi &amp; notasi</h4><p>Bumpless Transfer: perpindahan mode kendali yang menjaga nilai output tepat sama sesaat sebelum dan sesudah tombol Auto ditekan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selama mode Manual: u_I := u_man - (Kp x e); saat pindah ke Auto, nilai total output mulai persis di u_man.</p>
  <h4>Contoh &amp; latihan</h4><p>Operator menyetel bukaan katup manual 42%; ketika beralih ke Auto pada e = +1%, integral otomatis disetel ke 40% sehingga katup tidak melonjak. Latihan: hitung nilai inisialisasi u_I jika u_man = 60%, Kp = 2,5, dan e = -2%.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup mekanisme dasar di level PLC.</p>
  <h4>Keterkaitan</h4><p>Syarat wajib pengalaman operasi yang aman di ruang kontrol. Sumber: Petruzella (2023), ed. ke-6, Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengosongkan akumulator integral ke 0 setiap pindah ke Auto sehingga katup langsung menutup/melonjak drastis.</p>
  </details>
  <details>
  <summary><h3>C. Setpoint Tracking dan Setpoint Ramping</h3></summary>
  <p><strong>Catatan:</strong> Praktik</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari hentakan akibat perbedaan besar antara SP dan PV saat start-up atau perubahan resep.</p>
  <h4>Poin bahasan</h4><p>SP mengikuti PV selama Manual (SP := PV); batas laju naik/turun SP (ramp rate EU/detik) saat Auto.</p>
  <h4>Definisi &amp; notasi</h4><p>Setpoint Tracking: teknik menyamakan SP dengan PV saat berada di mode Manual sehingga error bernilai nol tepat ketika Auto diaktifkan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Delta_max = rRampRate x dt; jika |SP_target - SP_aktif| &amp;gt; Delta_max maka geser SP_aktif bertahap sebesar Delta_max per siklus.</p>
  <h4>Contoh &amp; latihan</h4><p>Pemanas reaktor membatasi laju kenaikan SP pada 0,5 C/detik agar tidak memicu thermal shock. Latihan: hitung waktu yang dibutuhkan untuk menaikkan SP dari 30 C ke 90 C dengan ramp 0,25 C/detik.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup penjadwalan profil resep batch ISA-88 penuh.</p>
  <h4>Keterkaitan</h4><p>Melengkapi bumpless transfer 10B untuk start-up mulus. Sumber: Petruzella (2023), ed. ke-6, Bab 14.</p>
  </details>
  <details>
  <summary><h3>D. Output Tracking dan Clamp Dinamis (Hi/Lo Limits)</h3></summary>
  <p><strong>Catatan:</strong> Implementasi</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membatasi keluaran PID sesuai batas mekanik atau kondisi operasi (mis. batas kecepatan VFD minimum).</p>
  <h4>Poin bahasan</h4><p>Batas bawah/atas dinamis (20-100% untuk pompa agar tidak panas/stall); sinyal tracking saat perangkat di-bypass.</p>
  <h4>Definisi &amp; notasi</h4><p>Dynamic Output Limit: pembatasan keluaran PID yang dapat berubah mengikuti status peralatan terkait tanpa memicu windup.</p>
  <h4>Rumus &amp; prosedur</h4><p>u_out := LIMIT(rDynMin, u_raw, rDynMax); pastikan anti-windup membaca batas dinamis yang sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat pompa sentrifugal berjalan, PID membatasi frekuensi VFD minimal 20 Hz untuk mencegah pendinginan motor kurang. Latihan: jelaskan efek bila batas dinamis tidak terhubung ke anti-windup.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kontrol split-range kompleks atau override selector multi-loop.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan anti-windup dari Bab 8D secara dinamis. Sumber: Petruzella (2023), ed. ke-6, Bab 14.</p>
  </details>
  <details>
  <summary><h3>E. Rekam Jejak Perubahan Mode dan Parameter Tuning</h3></summary>
  <p><strong>Catatan:</strong> Tata Kelola</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencatat setiap perubahan SP, mode, atau parameter Kp/Ti/Td untuk kemudahan investigasi gangguan.</p>
  <h4>Poin bahasan</h4><p>Pendeteksian tepi perubahan nilai; pembatasan hak akses operator vs insinyur di HMI; backup nilai tuning aktif.</p>
  <h4>Definisi &amp; notasi</h4><p>Audit Trail Parameter: catatan waktu dan nilai lama/baru ketika parameter kendali dimodifikasi di lantai produksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat event hanya saat |param_baru - param_lama| &amp;gt; epsilon untuk menghindari spam log.</p>
  <h4>Contoh &amp; latihan</h4><p>Perubahan Kp dari 1,8 menjadi 3,2 tercatat dengan stempel waktu sebelum lonjakan osilasi terjadi. Latihan: daftarkan 6 parameter PID yang wajib dicatat perubahannya.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan sistem kontrol perubahan dokumen teknik formal.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan operasional Bab 10 dengan penjadwalan eksekusi PID Bab 11. Sumber: John &amp;amp; Tiegelkamp (2010), ed. ke-2, Bab 8.</p>
  </details>
</details>
<details>
<summary><h2>Bab 11: Penjadwalan Task Siklik dan Timing Eksekusi PID</h2></summary>
<p><strong>Catatan:</strong> Integrasi</p>
  <details>
  <summary><h3>A. Mengapa Blok PID Wajib Berjalan di Cyclic Interrupt</h3></summary>
  <p><strong>Catatan:</strong> Konsep</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami kesalahan fatal jika PID dipanggil pada main scan dengan waktu siklus yang berubah-ubah.</p>
  <h4>Poin bahasan</h4><p>Perbedaan free-running OB1/main task vs cyclic interrupt konstan; pengaruh jitter dt pada suku I dan D.</p>
  <h4>Definisi &amp; notasi</h4><p>Cyclic Interrupt Task: tugas terjadwal dengan periode tetap (mis. 100 ms) yang menyela program utama agar interval dt selalu konsisten.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika dt berubah 20% akibat beban jaringan, suku integral berubah 20% lebih cepat/lambat dan suku derivatif melonjak tajam.</p>
  <h4>Contoh &amp; latihan</h4><p>Memindahkan PID suhu dari main scan (15-45 ms) ke cyclic interrupt 200 ms langsung menstabilkan keluaran katup. Latihan: jelaskan efek pada suku D jika dt tiba-tiba menyempit separuh.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penjadwalan real-time kernel RTOS internal CPU.</p>
  <h4>Keterkaitan</h4><p>Menerapkan disiplin task dan prioritas Buku 18 Bab 7. Sumber: IEC 61131-3:2025, Klausa 6.7; Petruzella (2023), ed. ke-6, Bab 5 &amp;amp; 14.</p>
  <h4>Kesalahan umum</h4><p>Memanggil blok PID dengan konstanta dt hardcoded di dalam main loop yang waktu scan-nya tidak tetap.</p>
  </details>
  <details>
  <summary><h3>B. Memilih Periode Sampling PID Berdasarkan Jenis Proses</h3></summary>
  <p><strong>Catatan:</strong> Praktik</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan interval eksekusi PID yang memadai tanpa membebani CPU secara berlebihan.</p>
  <h4>Poin bahasan</h4><p>Panduan praktis: tekanan/aliran cepat (50-200 ms); level sedang (200-500 ms); suhu/pH lambat (500-2000 ms); selaras waktu konversi ADC.</p>
  <h4>Definisi &amp; notasi</h4><p>Sampling Appropriateness: pemilihan interval Ts sekitar 1/10 hingga 1/20 konstanta waktu dominan proses tanpa melampaui kecepatan pembaruan modul ADC.</p>
  <h4>Rumus &amp; prosedur</h4><p>T_s_valid &amp;gt;= max(T_konversi_ADC, T_batas_CPU) dan sekitar 0,05..0,10 x tau_proses.</p>
  <h4>Contoh &amp; latihan</h4><p>Oven dengan konstanta waktu 60 s cukup memakai Ts = 1000 ms (1 s), jauh menghemat beban CPU dibanding 10 ms. Latihan: rekomendasikan Ts untuk 4 jenis loop proses.</p>
  <h4>Batas Cakupan</h4><p>Teori pemilihan frekuensi cuplik Nyquist formal berada di Buku 44.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan waktu konversi modul analog Bab 3D ke penjadwalan CPU. Sumber: Petruzella (2023), ed. ke-6, Bab 14.</p>
  </details>
  <details>
  <summary><h3>C. Mengukur Waktu Scan Aktual dan Beban CPU Multi-Loop</h3></summary>
  <p><strong>Catatan:</strong> Pemantauan</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung utilisasi task siklik ketika sebuah PLC menjalankan banyak loop PID sekaligus.</p>
  <h4>Poin bahasan</h4><p>Formula sum(WCET/T_i); margin aman CPU minimal 30%; pemantauan overrun counter.</p>
  <h4>Definisi &amp; notasi</h4><p>Loop Scheduling Margin: sisa kapasitas CPU di dalam periode task untuk mencegah penundaan siklus berikutnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Beban (%) = (n_loop x t_eksekusi_per_loop / T_s) x 100%.</p>
  <h4>Contoh &amp; latihan</h4><p>10 loop PID dengan waktu eksekusi 0,3 ms pada task 100 ms hanya memakai 3% kapasitas task tersebut. Latihan: hitung beban jika semua loop dipindahkan ke task 10 ms.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas optimasi paralelisme multi-core tingkat firmware.</p>
  <h4>Keterkaitan</h4><p>Melengkapi audit waktu eksekusi dari Buku 18 Bab 16D. Sumber: John &amp;amp; Tiegelkamp (2010), ed. ke-2, Bab 4.</p>
  </details>
  <details>
  <summary><h3>D. Sinkronisasi Data Antar Task (PV, SP, dan Output DAC)</h3></summary>
  <p><strong>Catatan:</strong> Arsitektur</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah data terpotong (torn read/write) saat main task bertukar nilai dengan task siklik PID.</p>
  <h4>Poin bahasan</h4><p>Salin snapshot variabel penting; pemisahan pembacaan HMI (task lambat) dari perhitungan PID (task siklik).</p>
  <h4>Definisi &amp; notasi</h4><p>Task Boundary Safety: memastikan nilai perintah dan batas terbaru disalin secara konsisten sebelum siklus PID berikutnya berjalan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan struktur buffer `stCmdFromHMI` yang dibaca sekali di awal siklus task PID dan `stStsToHMI` yang ditulis sekali di akhir siklus.</p>
  <h4>Contoh &amp; latihan</h4><p>Mencegah perubahan setengah jadi pada parameter `Kp` dan `Ti` saat insinyur menekan tombol simpan di HMI. Latihan: gambar alur data 3-task untuk sistem kontrol suhu.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemrograman lock-free concurrent tingkat sistem operasi.</p>
  <h4>Keterkaitan</h4><p>Mengamankan komunikasi antar task sesuai pola Buku 18 Bab 7. Sumber: IEC 61131-3:2025, Klausa 6.7.</p>
  </details>
  <details>
  <summary><h3>E. Penanganan Nilai dt pada Siklus Pertama (First Scan Init)</h3></summary>
  <p><strong>Catatan:</strong> Implementasi</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari lonjakan output saat PLC baru menyala atau blok PID baru diaktifkan kembali.</p>
  <h4>Poin bahasan</h4><p>Inisialisasi PV_prev := PV_curr; pengosongan flag error lama; penundaan penghitungan D satu siklus pertama.</p>
  <h4>Definisi &amp; notasi</h4><p>Bumpless Start-Up: prosedur menginisialisasi memori internal blok PID pada scan pertama sehingga tidak muncul spike awal dari PV_prev = 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika bFirstScan maka PV_prev := PV; u_I := u_init; u_D := 0.0; bFirstScan := FALSE.</p>
  <h4>Contoh &amp; latihan</h4><p>Tanpa inisialisasi `PV_prev := PV`, suhu 100 C akan dibaca sebagai lonjakan dari 0 C ke 100 C dalam satu scan. Latihan: tulis cabang inisialisasi untuk `FB_PID_Simple`.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup perilaku cold-start hardware PSU.</p>
  <h4>Keterkaitan</h4><p>Menghindari kesalahan paling sering saat komisioning pertama. Sumber: Petruzella (2023), ed. ke-6, Bab 14.</p>
  </details>
</details>
<details>
<summary><h2>Bab 12: Fault Handling Terpadu dan Pemantauan Loop PID</h2></summary>
<p><strong>Catatan:</strong> Keandalan</p>
  <details>
  <summary><h3>A. Integrasi Status Wire-Break ke Blok PID</h3></summary>
  <p><strong>Catatan:</strong> Integrasi</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan flag diagnostik analog NAMUR NE 43 langsung ke mode aman blok PID.</p>
  <h4>Poin bahasan</h4><p>Pemicu otomatis ke Manual/Safe Output saat sensor gagal; penguncian alarm agar operator sadar; blokir kembali ke Auto sebelum sensor sehat.</p>
  <h4>Definisi &amp; notasi</h4><p>Sensor Fault Fallback: pengalihan kendali otomatis dari loop tertutup ke nilai keluaran aman saat umpan balik PV tidak valid.</p>
  <h4>Rumus &amp; prosedur</h4><p>bAutoPermit := NOT bWireBreak AND NOT bRangeFault AND NOT bSafetyTrip; jika FALSE paksa u_out := rSafeOut.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat kabel RTD putus (raw &amp;lt; -691), katup pemanas otomatis menutup ke 0% dan HMI memunculkan banner `Sensor Fault`. Latihan: rancang tabel perilaku gagal untuk 3 loop berbeda.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan interlock keras terpisah untuk proteksi ledakan/tekanan tinggi.</p>
  <h4>Keterkaitan</h4><p>Menyatukan diagnostik Bab 2 dengan mode kontrol Bab 10. Sumber: NAMUR NE 43; Petruzella (2023), ed. ke-6, Bab 13 &amp;amp; 14.</p>
  </details>
  <details>
  <summary><h3>B. Deteksi Saturasi Aktuator Berkepanjangan</h3></summary>
  <p><strong>Catatan:</strong> Diagnostik</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi kondisi output PID tertahan di 0% atau 100% dalam waktu lama.</p>
  <h4>Poin bahasan</h4><p>Timer saturasi (mis. 60 s); indikasi pompa kurang kapasitas, katup macet, atau setpoint tidak realistis.</p>
  <h4>Definisi &amp; notasi</h4><p>Sustained Saturation Alarm: peringatan dini bahwa loop kendali telah kehilangan kendali karena aktuator mentok di batas.</p>
  <h4>Rumus &amp; prosedur</h4><p>bSatAlarm := TON(IN := (u_out &amp;gt;= 99.5 OR u_out &amp;lt;= 0.5) AND bAutoMode, PT := tSatLimit).Q.</p>
  <h4>Contoh &amp; latihan</h4><p>Output katup uap bertahan 100% selama 5 menit namun suhu tetap 10 C di bawah SP -&gt; memicu alarm kemungkinan suplai uap kurang. Latihan: tentukan tSatLimit untuk loop level vs loop suhu.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas diagnosis kebocoran fisik pipa.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pengawasan aktif terhadap anti-windup Bab 8D. Sumber: Petruzella (2023), ed. ke-6, Bab 14.</p>
  </details>
  <details>
  <summary><h3>C. Deteksi Deviasi Besar (Deviation Alarm |SP - PV|)</h3></summary>
  <p><strong>Catatan:</strong> Diagnostik</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memberi peringatan dini saat variabel proses menyimpang terlalu jauh dari setpoint.</p>
  <h4>Poin bahasan</h4><p>Ambang deviasi absolut; delay agar perubahan SP normal tidak langsung memicu alarm; pemisahan Warning vs Trip.</p>
  <h4>Definisi &amp; notasi</h4><p>Deviation Alarm: alarm berbasis selisih |SP - PV| yang mendeteksi gangguan beban besar sebelum PV mencapai batas HH/LL.</p>
  <h4>Rumus &amp; prosedur</h4><p>bDevAlarm := TON(IN := bAutoMode AND (ABS(SP - PV) &amp;gt; rDevLimit), PT := tDevDelay).Q.</p>
  <h4>Contoh &amp; latihan</h4><p>Loop suhu dengan SP 75 C memicu peringatan jika |75 - PV| &amp;gt; 5 C selama lebih dari 30 detik. Latihan: bedakan fungsi Deviation Alarm vs High/Low Alarm Bab 6D.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan strategi kendali adaptif lanjutan.</p>
  <h4>Keterkaitan</h4><p>Menambah lapisan keandalan pada pengoperasian Auto. Sumber: Petruzella (2023), ed. ke-6, Bab 13 &amp;amp; 14.</p>
  </details>
  <details>
  <summary><h3>D. Indikator Kinerja Dasar Loop untuk Pemantauan HMI</h3></summary>
  <p><strong>Catatan:</strong> Pemantauan</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menampilkan metrik ringkas yang memudahkan operator menilai kesehatan loop kendali.</p>
  <h4>Poin bahasan</h4><p>Waktu dalam mode Auto (%); error rata-rata absolut sederhana; jumlah intervensi manual; tren SP, PV, dan CO satu grafik.</p>
  <h4>Definisi &amp; notasi</h4><p>Loop Health Snapshot: kumpulan metrik ringan di PLC untuk membantu tim pemeliharaan mengenali loop yang mulai berosilasi atau sering di-manual-kan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Auto_Ratio (%) = (t_auto / t_total_run) x 100%; loop sehat umumnya beroperasi di Auto &amp;gt; 90% waktu produksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika satu loop hanya 25% waktu di Auto, itu tanda kuat adanya masalah sensor, aktuator, atau parameter tuning yang perlu ditinjau. Latihan: daftarkan 5 elemen wajib faceplate PID di HMI.</p>
  <h4>Batas Cakupan</h4><p>Bukan platform analytics performa kontrol pabrik berbasis cloud.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan data status rapi untuk integrasi HMI/SCADA buku berikutnya. Sumber: Petruzella (2023), ed. ke-6, Bab 14.</p>
  </details>
  <details>
  <summary><h3>E. Proteksi Output Terbalik dan Verifikasi Umpan Balik Katup</h3></summary>
  <p><strong>Catatan:</strong> Keselamatan</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan perintah output analog CO ke katup dengan sinyal umpan balik posisi katup (jika ada).</p>
  <h4>Poin bahasan</h4><p>Selisih |CO - ValvePosFB|; timer deteksi macet (stiction/stuck); alarm mismatch posisi.</p>
  <h4>Definisi &amp; notasi</h4><p>Command-Feedback Mismatch: perbedaan signifikan antara perintah keluaran PLC dan posisi aktual aktuator setelah waktu gerak terlampaui.</p>
  <h4>Rumus &amp; prosedur</h4><p>bValveFault := TON(IN := ABS(rCmd_pct - rPosFB_pct) &amp;gt; 5.0, PT := T#5S).Q.</p>
  <h4>Contoh &amp; latihan</h4><p>PLC memerintahkan bukaan katup 60% tetapi feedback posisi tetap di 12% selama 5 detik sehingga memicu alarm `Valve Stuck`. Latihan: hitung toleransi mismatch jika resolusi katup +/- 2%.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku pada katup/aktuator yang dilengkapi transmitter posisi.</p>
  <h4>Keterkaitan</h4><p>Menutup lapisan diagnostik loop lengkap sebelum panduan penalaan praktis Bab 13. Sumber: Petruzella (2023), ed. ke-6, Bab 13.</p>
  </details>
</details>
<details>
<summary><h2>Bab 13: Prosedur Praktis Penalaan Awal di PLC</h2></summary>
<p><strong>Catatan:</strong> Komisioning</p>
  <details>
  <summary><h3>A. Persiapan Aman Sebelum Uji Step Terbuka</h3></summary>
  <p><strong>Catatan:</strong> Keselamatan</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan proses, sensor, dan operator siap sebelum menguji respons open-loop untuk mencari parameter awal.</p>
  <h4>Poin bahasan</h4><p>Pastikan mode Manual; sinyal PV stabil &amp;amp; sudah terkalibrasi; batas alarm aktif; koordinasi dengan operator lapangan.</p>
  <h4>Definisi &amp; notasi</h4><p>Open-Loop Step Test: menaikkan output manual sebesar langkah kecil (mis. +5% hingga +10%) dan merekam respons PV terhadap waktu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Persyaratan uji: tunggu hingga PV tunak sebelum memulai step agar perubahan yang terukur murni berasal dari input uji.</p>
  <h4>Contoh &amp; latihan</h4><p>Operator menaikkan katup uap dari 30% ke 35% dan merekam kenaikan suhu setiap 1 detik hingga stabil di nilai baru. Latihan: buat checklist kesiapan 5 butir sebelum step test.</p>
  <h4>Batas Cakupan</h4><p>Penalaan matematis mendalam (root locus, frekuensi, IMC) dibahas di rumpun Teori Sistem Kendali.</p>
  <h4>Keterkaitan</h4><p>Menggunakan grafik PV bersih dari Bab 4-6 dan mode Manual Bab 10. Sumber: Petruzella (2023), ed. ke-6, Bab 14.</p>
  </details>
  <details>
  <summary><h3>B. Mengestimasi Gain Proses, Dead Time, dan Konstanta Waktu</h3></summary>
  <p><strong>Catatan:</strong> Analisis</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca tiga parameter dasar kurva respons reaksi secara grafis dan sederhana.</p>
  <h4>Poin bahasan</h4><p>Gain proses K = delta_PV(%) / delta_CO(%); dead time (theta) hingga PV mulai bereaksi; konstanta waktu (tau) hingga 63,2% perubahan.</p>
  <h4>Definisi &amp; notasi</h4><p>FOPDT (First-Order Plus Dead Time): pendekatan kurva reaksi proses paling praktis untuk menentukan tebakan awal parameter PI/PID.</p>
  <h4>Rumus &amp; prosedur</h4><p>K = (PV_akhir - PV_awal) / (CO_akhir - CO_awal); tau = waktu dari akhir dead time hingga mencapai 63,2% total perubahan PV.</p>
  <h4>Contoh &amp; latihan</h4><p>Step CO +10% menaikkan PV suhu sebesar +15% (K = 1,5) dengan dead time 5 s dan tau 50 s. Latihan: hitung K untuk step +5% yang menghasilkan kenaikan PV +8%.</p>
  <h4>Batas Cakupan</h4><p>Pendekatan tingkat praktisi komisioning; bukan identifikasi sistem ARX/ARMAX.</p>
  <h4>Keterkaitan</h4><p>Menjadi input bagi rumus tebakan awal PI/PID di subbab 13C. Sumber: Petruzella (2023), ed. ke-6, Bab 14.</p>
  </details>
  <details>
  <summary><h3>C. Tebakan Awal Konservatif untuk Mode PI dan PID</h3></summary>
  <p><strong>Catatan:</strong> Praktik</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung parameter awal Kp, Ti, dan Td yang tenang dan aman tanpa osilasi agresif.</p>
  <h4>Poin bahasan</h4><p>Aturan praktis konservatif berbasis K, theta, tau; memulai dari P/PI sebelum mengaktifkan D; perbandingan agresif vs halus.</p>
  <h4>Definisi &amp; notasi</h4><p>Conservative Tuning: menyetel parameter awal sedikit lebih lambat agar proses tetap stabil dan aman selama pengamatan pertama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan awal PI konservatif sederhana (Lambda kasar tau_cl = tau): Kp ~ 1 / K, Ti ~ tau (atau uji bertahap dari Kp kecil).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk contoh K = 1,5 dan tau = 50 s, tebakan awal konservatif PI mulai dari Kp = 0,65 dan Ti = 50 s. Latihan: bandingkan respons terlalu tinggi vs konservatif pada proses termal.</p>
  <h4>Batas Cakupan</h4><p>Bukan rumus optimal tunggal untuk semua jenis proses pabrik.</p>
  <h4>Keterkaitan</h4><p>Menjaga kestabilan awal sebelum penyesuaian halus subbab 13D. Sumber: Petruzella (2023), ed. ke-6, Bab 14.</p>
  </details>
  <details>
  <summary><h3>D. Penyesuaian Halus Berbasis Gejala Respons</h3></summary>
  <p><strong>Catatan:</strong> Troubleshooting</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperbaiki respons loop dengan membaca bentuk tren SP, PV, dan CO di HMI.</p>
  <h4>Poin bahasan</h4><p>Gejala terlalu lambat; osilasi cepat (Kp terlalu besar atau Ti terlalu kecil); offset tidak hilang (integral mati); noise tajam (D terlalu besar).</p>
  <h4>Definisi &amp; notasi</h4><p>Symptom-Based Fine Tuning: prosedur penyesuaian satu parameter sekaligus sebesar 20-30% sambil mengamati efeknya 2-3 konstanta waktu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ubah hanya 1 parameter per percobaan; catat nilai lama sebelum mengubah agar mudah dikembalikan (rollback).</p>
  <h4>Contoh &amp; latihan</h4><p>Osilasi lambat terus-menerus dikurangi dengan menaikkan Ti sebesar 30% atau menurunkan Kp sebesar 20%. Latihan: hubungkan 4 gejala tren ke tindakan perbaikan yang sesuai.</p>
  <h4>Batas Cakupan</h4><p>Hindari mengubah parameter berulang saat gangguan beban besar sedang berlangsung.</p>
  <h4>Keterkaitan</h4><p>Mengandalkan audit trail parameter Bab 10E. Sumber: Petruzella (2023), ed. ke-6, Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengubah Kp, Ti, dan Td bersamaan secara acak sehingga penyebab osilasi tidak pernah diketahui.</p>
  </details>
  <details>
  <summary><h3>E. Penggunaan Fitur Auto-Tune Bawaan PLC secara Bijak</h3></summary>
  <p><strong>Catatan:</strong> Alat Bantu</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami kapan fitur auto-tune IDE PLC membantu dan keterbatasannya di lapangan.</p>
  <h4>Poin bahasan</h4><p>Prinsip kerja relay/step auto-tune vendor; syarat kondisi stabil sebelum dijalankan; kewajiban meninjau ulang hasil parameter.</p>
  <h4>Definisi &amp; notasi</h4><p>PLC Auto-Tuning: wizard bawaan pabrikan yang memicu uji otomatis untuk menghitung tebakan parameter Kp/Ti/Td.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan pernah mengaktifkan auto-tune pada proses tak stabil, berisiko keselamatan tinggi, atau saat sensor masih berisik.</p>
  <h4>Contoh &amp; latihan</h4><p>Auto-tune pada pemanas laboratorium memberi hasil awal baik, lalu insinyur memperhalus Kp sebesar -15% agar bebas overshoot. Latihan: tuliskan 3 syarat wajib sebelum menjalankan auto-tune.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan algoritma identifikasi adaptif lanjutan berada di rumpun Teori Sistem Kendali.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 13 sebelum studi kasus terpadu Bab 14-15. Sumber: Petruzella (2023), ed. ke-6, Bab 14.</p>
  </details>
</details>
<details>
<summary><h2>Bab 14: Studi Kasus 1: Kendali Level Tangki 4-20 mA</h2></summary>
<p><strong>Catatan:</strong> Studi Kasus</p>
  <details>
  <summary><h3>A. Arsitektur Perangkat Keras dan Pemetaan I/O Tangki</h3></summary>
  <p><strong>Catatan:</strong> Desain</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang pemetaan lengkap sensor level 4-20 mA, kartu ADC/DAC, dan pompa/katup pengisian.</p>
  <h4>Poin bahasan</h4><p>Sensor level 0-4,0 m (4-20 mA, 2-kawat); kartu AI 0..27648; katup kontrol AO 4-20 mA; saklar level tinggi keras (LSHH).</p>
  <h4>Definisi &amp; notasi</h4><p>Defense in Depth: menggabungkan pembacaan analog kontinu dengan saklar level diskret keras sebagai pengaman luapan independen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Resolusi 16-bit (0..27648): 1 m = 6912 raw count; 1 mm = 6,91 raw count (memadai untuk kendali level).</p>
  <h4>Contoh &amp; latihan</h4><p>Pemetaan `%IW64` -&gt; `FB_AnalogInput_Level` -&gt; `FB_PID_Level` -&gt; `FC_Unscale` -&gt; `%QW64` (katup). Latihan: hitung arus keluaran dan raw count pada level 1,2 m dan 3,0 m.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup perhitungan NPSH pompa atau ukuran pipa (bidang mekanika fluida).</p>
  <h4>Keterkaitan</h4><p>Menerapkan arsitektur sinyal Bab 1-4 pada kasus nyata. Sumber: Petruzella (2023), ed. ke-6, Bab 2 &amp;amp; 14.</p>
  </details>
  <details>
  <summary><h3>B. Konfigurasi Penskalaan, Filter, dan Alarm Wire-Break</h3></summary>
  <p><strong>Catatan:</strong> Implementasi</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan penskalaan linear 0..4,0 m beserta filter ringan dan proteksi kabel putus NAMUR NE 43.</p>
  <h4>Poin bahasan</h4><p>Parameter LRV 0,0 m, URV 4,0 m; filter EMA tau 0,5 s untuk meredam riak permukaan air; ambang wire-break raw &amp;lt;= -691.</p>
  <h4>Definisi &amp; notasi</h4><p>Wave Ripple Damping: filter ringan untuk mencegah riak permukaan tangki diteruskan sebagai gerakan katup yang melelahkan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alarm level: LL = 0,4 m, L = 0,8 m, H = 3,2 m, HH = 3,6 m (deadband 0,08 m).</p>
  <h4>Contoh &amp; latihan</h4><p>Saat kabel sensor putus, `bWireBreak := TRUE` dalam 200 ms dan katup pengisian langsung ditutup ke 0%. Latihan: hitung raw count untuk ambang L, H, dan HH.</p>
  <h4>Batas Cakupan</h4><p>Bukan model dinamika sloshing fluida tangki.</p>
  <h4>Keterkaitan</h4><p>Menggunakan pola `FB_AnalogInput` Bab 4E dan filter Bab 6B. Sumber: NAMUR NE 43; Petruzella (2023), ed. ke-6, Bab 2.</p>
  </details>
  <details>
  <summary><h3>C. Pemilihan Mode PI dan Aksi Kendali Direct/Reverse</h3></summary>
  <p><strong>Catatan:</strong> Konfigurasi</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan aksi kendali yang tepat dan alasan menonaktifkan suku derivatif pada loop level.</p>
  <h4>Poin bahasan</h4><p>Katup masuk (reverse acting: level kurang -&gt; buka katup); katup buang (direct acting: level tinggi -&gt; buka katup); penggunaan PI.</p>
  <h4>Definisi &amp; notasi</h4><p>Level Loop Characteristic: proses level bersifat integrator sehingga biasanya cukup dikendalikan dengan P atau PI lembut.</p>
  <h4>Rumus &amp; prosedur</h4><p>SP = 2,0 m; dengan mode PI (Kp = 1,5, Ti = 40 s, Td = 0 s), mode berjalan di task siklik 200 ms.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat aliran keluar tiba-tiba naik, level turun sesaat lalu suku PI membuka katup masuk untuk mengembalikan level ke 2,0 m. Latihan: tentukan aksi kendali jika katup berada di pipa keluar.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kontrol level kaskade aliran (rumpun Teori Sistem Kendali).</p>
  <h4>Keterkaitan</h4><p>Menerapkan prinsip PI Bab 8 dan penjadwalan Bab 11. Sumber: Petruzella (2023), ed. ke-6, Bab 14.</p>
  </details>
  <details>
  <summary><h3>D. Pengaturan Bumpless Transfer dan Batas Aman Aktuator</h3></summary>
  <p><strong>Catatan:</strong> Operasional</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyiapkan perpindahan mulus Manual/Auto dan batasan bukaan minimum/maksimum katup.</p>
  <h4>Poin bahasan</h4><p>Batas katup 0-100%; SP tracking saat Manual; batas laju perubahan SP 0,05 m/detik; interlock HH keras memotong ke 0%.</p>
  <h4>Definisi &amp; notasi</h4><p>Safe Override Priority: saklar LSHH keras selalu dapat menutup katup meskipun blok PID masih berada pada mode Auto.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika bLSHH_Hardwired = TRUE maka paksa output katup 0% dan turunkan status PID ke Fault/Hold.</p>
  <h4>Contoh &amp; latihan</h4><p>Operator memindahkan tangki dari pengisian manual 35% ke Auto tanpa lonjakan bukaan katup. Latihan: uji skenario apa yang terjadi jika LSHH aktif di tengah mode Auto.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan panel proteksi luapan keras.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan Bab 10 dan Bab 12 pada satu studi kasus utuh. Sumber: Petruzella (2023), ed. ke-6, Bab 14.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Verifikasi Simulasi dan Komisioning Tangki</h3></summary>
  <p><strong>Catatan:</strong> Pengujian</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun urutan uji penerimaan (FAT/SAT) loop level dari kalibrasi hingga gangguan beban.</p>
  <h4>Poin bahasan</h4><p>Uji injeksi 4-12-20 mA; uji kabel putus; uji step Manual-Auto; uji perubahan SP; uji respons gangguan beban.</p>
  <h4>Definisi &amp; notasi</h4><p>Loop Verification Checklist: bukti terukur bahwa seluruh rantai analog dan PID bekerja sesuai desain sebelum produksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kriteria lulus: akurasi PV &amp;lt;= +/- 0,5% span di 3 titik uji, wire-break aktif &amp;lt; 0,5 s, bumpless delta &amp;lt; 0,5% output.</p>
  <h4>Contoh &amp; latihan</h4><p>Pengujian injeksi 12,0 mA menunjukkan tepat 2,00 m di HMI dan 50% pada raw span. Latihan: susun tabel hasil uji 5 skenario untuk komisioning tangki.</p>
  <h4>Batas Cakupan</h4><p>Bukan sertifikasi uji hidrostati tangki.</p>
  <h4>Keterkaitan</h4><p>Menjadi teladan untuk studi kasus termal di Bab 15. Sumber: Petruzella (2023), ed. ke-6, Bab 2 &amp;amp; 14.</p>
  </details>
  <details>
  <summary><h3>F. Evaluasi Efisiensi Aktuator dan Pencegahan Keausan Katup</h3></summary>
  <p><strong>Catatan:</strong> Pemeliharaan</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memantau jumlah siklus dan total perjalanan bukaan katup kontrol untuk jadwal pemeliharaan preventif.</p>
  <h4>Poin bahasan</h4><p>Akumulasi total gerakan bukaan (|u[k] - u[k-1]|); penentuan ambang perawatan seal/packing katup.</p>
  <h4>Definisi &amp; notasi</h4><p>Valve Travel Totalizer: metrik kumulatif pergerakan aktuator yang mendeteksi tanda-tanda tuning terlalu agresif (hunting).</p>
  <h4>Rumus &amp; prosedur</h4><p>rTravelTotal := rTravelTotal + ABS(u_pct - u_pct_prev); pantau laju kenaikan per hari produksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika total perjalanan katup melonjak 5x lipat dibanding minggu sebelumnya, segera periksa noise PV atau nilai Kp terlalu tinggi. Latihan: tulis 3 baris logika ST akumulator perjalanan katup.</p>
  <h4>Batas Cakupan</h4><p>Bukan model keandalan Weibull suku cadang katup.</p>
  <h4>Keterkaitan</h4><p>Melengkapi verifikasi komisioning Bab 14E untuk operasi jangka panjang. Sumber: Petruzella (2023), ed. ke-6, Bab 14.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Studi Kasus 2: Kendali Suhu Pemanas dengan PID dan PWM</h2></summary>
<p><strong>Catatan:</strong> Studi Kasus</p>
  <details>
  <summary><h3>A. Spesifikasi Proses Termal dan Pemilihan Sensor RTD</h3></summary>
  <p><strong>Catatan:</strong> Desain</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang pemantauan suhu oven 0-200 C memakai transmitter Pt100 4-20 mA dan aktuator SSR.</p>
  <h4>Poin bahasan</h4><p>Inersia termal besar; proteksi thermostat mekanis terpisah (over-temp limit); output SSR berbasis duty cycle.</p>
  <h4>Definisi &amp; notasi</h4><p>SSR (Solid-State Relay): saklar elektronik tanpa kontak mekanik yang mampu melakukan switching cepat berulang untuk kendali PWM.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rentang 0-200 C pada raw 0..27648: 1 C = 138,24 raw count; akurasi penskalaan memadai untuk stabilitas +/- 0,5 C.</p>
  <h4>Contoh &amp; latihan</h4><p>Sinyal `rTemp_degC` diumpankan ke `FB_PID_Temp` (mode PID), lalu keluaran 0-100% dikirim ke `FB_PWM_Slow` untuk SSR. Latihan: hitung arus keluaran transmitter pada suhu 50 C, 125 C, dan 180 C.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup perpindahan panas radiasi/konveksi ruang oven.</p>
  <h4>Keterkaitan</h4><p>Melengkapi studi kasus level Bab 14 dengan proses lambat yang memanfaatkan suku D. Sumber: Petruzella (2023), ed. ke-6, Bab 2 &amp;amp; 14.</p>
  </details>
  <details>
  <summary><h3>B. Konfigurasi PID dengan Suku Derivatif Terfilter</h3></summary>
  <p><strong>Catatan:</strong> Implementasi</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengaktifkan P, I, dan D (on PV, terfilter) pada cyclic interrupt 500 ms untuk menekan overshoot termal.</p>
  <h4>Poin bahasan</h4><p>Ts = 500 ms; Derivative on Measurement (-dPV/dt); filter N = 10; anti-windup conditional integration.</p>
  <h4>Definisi &amp; notasi</h4><p>Overshoot Suppression: peran suku D mengerem daya pemanas sebelum suhu melewati target pada sistem berinersia besar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Contoh parameter awal: Kp = 2,0, Ti = 80 s, Td = 12 s, tau_D = 12 / 10 = 1,2 s.</p>
  <h4>Contoh &amp; latihan</h4><p>Ketika suhu melaju naik 0,5 C/s mendekati SP 150 C, suku D langsung mengurangi keluaran pemanas untuk mendarat mulus. Latihan: hitung waktu filter tau_D jika Td = 15 s dan N = 12.</p>
  <h4>Batas Cakupan</h4><p>Tuning final di lapangan tetap wajib mengacu pada uji step termal nyata.</p>
  <h4>Keterkaitan</h4><p>Menerapkan rumus Bab 9 dan jadwal siklik Bab 11. Sumber: Petruzella (2023), ed. ke-6, Bab 14.</p>
  </details>
  <details>
  <summary><h3>C. Konversi Keluaran PID ke Duty Cycle PWM SSR</h3></summary>
  <p><strong>Catatan:</strong> Implementasi</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah persentase keluaran kontinu 0-100% menjadi pulsa digital untuk SSR pada periode 4 detik.</p>
  <h4>Poin bahasan</h4><p>T_pwm = 4,0 s; batas pulsa minimum (mis. 0,1 s) agar switching bersih; perilaku aman saat output 0% atau 100%.</p>
  <h4>Definisi &amp; notasi</h4><p>PWM Duty Cycle: persentase waktu output bernilai ON selama satu jendela periode tetap T_pwm.</p>
  <h4>Rumus &amp; prosedur</h4><p>T_on = (u_pct / 100.0) x 4,0 s; contoh u = 25% -&gt; ON 1,0 s dan OFF 3,0 s.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat suhu stabil di 150 C dengan u_pid = 42,5%, SSR aktif 1,7 s setiap siklus 4,0 s. Latihan: hitung T_on untuk keluaran 15%, 50%, dan 78% pada T_pwm = 5,0 s.</p>
  <h4>Batas Cakupan</h4><p>Jangan memakai periode PWM kurang dari 5 s bila beban memakai kontaktor mekanik.</p>
  <h4>Keterkaitan</h4><p>Menerapkan teknik time-proportioned output dari Bab 7E. Sumber: Petruzella (2023), ed. ke-6, Bab 14.</p>
  </details>
  <details>
  <summary><h3>D. Setpoint Ramping dan Interlock Over-Temperature</h3></summary>
  <p><strong>Catatan:</strong> Keselamatan</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membatasi laju pemanasan untuk melindungi elemen serta memotong daya saat batas suhu kritis terlampaui.</p>
  <h4>Poin bahasan</h4><p>Laju ramp 1,0 C/s; alarm H = 175 C, HH = 185 C; wire-break memaksa SSR OFF; proteksi thermostat mekanis seri.</p>
  <h4>Definisi &amp; notasi</h4><p>Thermal Shock Protection: peningkatan SP bertahap agar elemen pemanas dan produk tidak retak akibat pemuaian mendadak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika bWireBreak OR bOverTempHH OR bEStop maka paksa u_out = 0% dan SSR = FALSE.</p>
  <h4>Contoh &amp; latihan</h4><p>Pemanasan dari 25 C ke 145 C berjalan mulus dalam 120 s lewat ramp otomatis 1,0 C/s. Latihan: tulis kondisi interlock reset pasca kejadian Over-Temp HH.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan thermostat pengaman mekanis independen.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 10C dan Bab 12A pada proses termal nyata. Sumber: Petruzella (2023), ed. ke-6, Bab 13 &amp;amp; 14.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi Tren Respons dan Dokumentasi Komisioning</h3></summary>
  <p><strong>Catatan:</strong> Pengujian</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi grafik SP, PV, dan CO pada uji pemanasan penuh dan gangguan pembukaan pintu oven.</p>
  <h4>Poin bahasan</h4><p>Pengukuran overshoot (%), waktu menetap (settling time), dan error tunak; pencatatan parameter final di repositori.</p>
  <h4>Definisi &amp; notasi</h4><p>Acceptance Metric: angka kinerja terukur hasil komisioning untuk acuan pemeliharaan tahunan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Overshoot (%) = ((PV_max - SP) / (SP - PV_awal)) x 100%; target praktis &amp;lt; 3% untuk oven presisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Hasil uji menunjukkan overshoot 1,6% dan error tunak +/- 0,3 C pada SP 150 C. Latihan: hitung persen overshoot jika PV_awal = 25 C, SP = 125 C, dan PV_max = 129 C.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pemetaan keseragaman suhu 9-titik (TUS) standar dirgantara.</p>
  <h4>Keterkaitan</h4><p>Menutup studi kasus utama sebelum bahasan troubleshooting lapangan Bab 16. Sumber: Petruzella (2023), ed. ke-6, Bab 14.</p>
  </details>
</details>
<details>
<summary><h2>Bab 16: Troubleshooting Sinyal Analog dan Loop PID</h2></summary>
<p><strong>Catatan:</strong> Pemeliharaan</p>
  <details>
  <summary><h3>A. Diagram Alur Diagnosis Masalah Loop 4-20 mA</h3></summary>
  <p><strong>Catatan:</strong> Diagnostik</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melacak masalah pembacaan PV secara sistematis dari sensor, kabel, catu daya, hingga program PLC.</p>
  <h4>Poin bahasan</h4><p>Ukur arus seri dengan multimeter/calibrator; uji simulasi injeksi 4/12/20 mA; bandingkan nilai raw vs nilai terskala.</p>
  <h4>Definisi &amp; notasi</h4><p>Divide and Conquer (Loop): teknik membelah jalur sinyal di terminal panel untuk mengetahui apakah gangguan berasal dari sisi lapangan atau kartu/program PLC.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika injeksi 12,0 mA di terminal kartu menghasilkan PV 50% tepat, maka kartu dan program PLC sehat -&gt; periksa kabel/transmitter.</p>
  <h4>Contoh &amp; latihan</h4><p>Pembacaan macet 0% ternyata disebabkan sekring suplai 24 VDC loop putus, bukan kerusakan blok skala. Latihan: urutkan 5 langkah diagnosis saat PV terbaca 100% terus-menerus.</p>
  <h4>Batas Cakupan</h4><p>Wajib mematuhi prosedur keselamatan listrik pabrik saat menyentuh panel.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan pemahaman hardware Bab 1-3 dan software Bab 4. Sumber: Petruzella (2023), ed. ke-6, Bab 2 &amp;amp; 13.</p>
  </details>
  <details>
  <summary><h3>B. Menangani Gejala Noise, Lonjakan, dan Drift</h3></summary>
  <p><strong>Catatan:</strong> Troubleshooting</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan noise elektromagnetik, masalah pentanahan, dan drift kalibrasi sensor.</p>
  <h4>Poin bahasan</h4><p>Pola riak periodik 50/60 Hz vs lonjakan acak saat motor start; pemeriksaan grounding shield satu sisi; verifikasi drift nol.</p>
  <h4>Definisi &amp; notasi</h4><p>Signal Drift: pergeseran bertahap titik nol atau gain sensor seiring waktu atau perubahan suhu lingkungan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji drift: ukur arus saat proses berada di nol nyata; jika selisih &amp;gt; 0,08 mA (&amp;gt; 0,5% span) jadwalkan kalibrasi ulang.</p>
  <h4>Contoh &amp; latihan</h4><p>Lonjakan PV tiap kali konveyor besar menyala teratasi setelah memisahkan jalur kabel analog dari kabel VFD. Latihan: klasifikasikan 4 pola gangguan grafik ke kemungkinan akar masalah.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan analisis osiloskop kualitas daya listrik.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan praktik grounding Bab 2E dengan filter Bab 6. Sumber: Petruzella (2023), ed. ke-6, Bab 2 &amp;amp; 13.</p>
  </details>
  <details>
  <summary><h3>C. Mengenali Masalah Mekanis Katup (Stiction dan Deadband)</h3></summary>
  <p><strong>Catatan:</strong> Troubleshooting</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan osilasi akibat salah tuning dari osilasi akibat katup macet atau aktuator longgar.</p>
  <h4>Poin bahasan</h4><p>Ciri stiction (PV bergelombang persegi/gergaji saat CO bergerak kecil); uji manual step 1-2% untuk mengecek respons katup.</p>
  <h4>Definisi &amp; notasi</h4><p>Valve Stiction: gesekan statis berlebih pada packing/batang katup yang menyebabkan katup menahan posisi lalu melompat tiba-tiba.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika perubahan CO manual +2% tidak menggerakkan PV tetapi +5% langsung melompat tajam, curigai masalah mekanis katup bukan parameter PID.</p>
  <h4>Contoh &amp; latihan</h4><p>Teknisi menaikkan/menurunkan CO manual 1% dan mendapati posisi katup tidak berubah hingga beda perintah mencapai 4%. Latihan: jelaskan mengapa tuning ulang tidak menyembuhkan stiction.</p>
  <h4>Batas Cakupan</h4><p>Perbaikan fisik packing katup berada di luar ranah pemrograman PLC.</p>
  <h4>Keterkaitan</h4><p>Melengkapi deteksi mismatch katup Bab 12E. Sumber: Petruzella (2023), ed. ke-6, Bab 14.</p>
  </details>
  <details>
  <summary><h3>D. Kesalahan Pemrograman Umum pada Scaling dan PID</h3></summary>
  <p><strong>Catatan:</strong> Audit</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi 6 bug perangkat lunak paling sering ditemui saat komisioning analog dan PID.</p>
  <h4>Poin bahasan</h4><p>Integer division; raw range vendor salah; double square-root; PID di main scan bukan cyclic interrupt; tanpa anti-windup; tanpa bumpless transfer.</p>
  <h4>Definisi &amp; notasi</h4><p>Quick Audit List: pemeriksaan cepat kode ST/LD sebelum mencurigai kerusakan perangkat keras di lapangan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi berurutan: Raw -&gt; Tipe REAL -&gt; LRV/URV -&gt; Flag Fault -&gt; Arah Direct/Reverse -&gt; Nilai dt aktual.</p>
  <h4>Contoh &amp; latihan</h4><p>Menemukan bahwa blok `PID_Compact` berjalan pada OB1 (scan bervariasi) alih-alih OB30 (cyclic 100 ms) langsung menyelesaikan osilasi aneh. Latihan: audit 1 contoh kode skala terhadap 6 bug umum.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup audit keamanan siber PLC.</p>
  <h4>Keterkaitan</h4><p>Merangkum seluruh peringatan kesalahan umum Bab 1-12. Sumber: John &amp;amp; Tiegelkamp (2010), ed. ke-2, Bab 3; Petruzella (2023), ed. ke-6, Bab 14.</p>
  </details>
  <details>
  <summary><h3>E. Prosedur Eskalasi dan Dokumentasi Perbaikan Lapangan</h3></summary>
  <p><strong>Catatan:</strong> Operasional</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencatat akar masalah, perubahan parameter, dan bukti uji pasca perbaikan agar masalah tidak berulang.</p>
  <h4>Poin bahasan</h4><p>Log temuan (gejala, penyebab, tindakan, nilai sebelum/sesudah); pembaruan backup Git proyek; komunikasi serah terima shift.</p>
  <h4>Definisi &amp; notasi</h4><p>Post-Fix Verification: mengamati stabilitas loop minimal selama 2-3 konstanta waktu proses sebelum menutup tiket gangguan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Setiap modifikasi parameter PID atau ambang alarm di lapangan wajib disinkronkan kembali ke repositori utama.</p>
  <h4>Contoh &amp; latihan</h4><p>Catatan tiket menyebutkan: 'Ganti resistor beban 250 Ohm rusak pada AI2; verifikasi injeksi 4/12/20 mA OK'. Latihan: tulis format laporan perbaikan loop 6 kolom.</p>
  <h4>Batas Cakupan</h4><p>Bukan sistem manajemen pemeliharaan terkomputerisasi (CMMS) skala penuh.</p>
  <h4>Keterkaitan</h4><p>Menerapkan disiplin kontrol versi dan rekonsiliasi Buku 18 Bab 12. Sumber: John &amp;amp; Tiegelkamp (2010), ed. ke-2, Bab 8.</p>
  </details>
</details>
<details>
<summary><h2>Bab 17: Pustaka Standar dan Arsitektur Multi-Loop</h2></summary>
<p><strong>Catatan:</strong> Skalabilitas</p>
  <details>
  <summary><h3>A. Merancang Template Standar Analog dan PID Lintas Proyek</h3></summary>
  <p><strong>Catatan:</strong> Arsitektur</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membungkus logika penskalaan, alarm, dan PID ke dalam pustaka perusahaan siap pakai.</p>
  <h4>Poin bahasan</h4><p>Pola pasangan `FB_AnalogInput` + `FB_PID_Loop` + `FB_AnalogOutput`; UDT seragam untuk HMI; dokumentasi parameter default.</p>
  <h4>Definisi &amp; notasi</h4><p>Reusable Control Module: paket POU teruji yang dapat dipakai ulang pada puluhan loop suhu/level/tekanan tanpa menulis ulang logika inti.</p>
  <h4>Rumus &amp; prosedur</h4><p>Setiap loop baru cukup menginstansiasi 1 `UDT_LoopCfg`, 1 `FB_AnalogInput`, dan 1 `FB_PID_Loop`.</p>
  <h4>Contoh &amp; latihan</h4><p>Pabrik dengan 24 tangki memakai satu definisi pustaka standar dengan parameter LRV/URV dan SP terpisah per instansi. Latihan: rancang struktur folder pustaka `Lib_ProcessControl`.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup arsitektur DCS skala kilang penuh (Buku 21).</p>
  <h4>Keterkaitan</h4><p>Menerapkan konsep pustaka standar Buku 18 Bab 13 pada kontrol analog. Sumber: John &amp;amp; Tiegelkamp (2010), ed. ke-2, Bab 3 &amp;amp; 8.</p>
  </details>
  <details>
  <summary><h3>B. Penamaan Tag Instrumentasi Mengacu Pola ISA-5.1</h3></summary>
  <p><strong>Catatan:</strong> Standar</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjaga konsistensi nama tag analog dan PID agar mudah dipetakan ke diagram P&amp;amp;ID pabrik.</p>
  <h4>Poin bahasan</h4><p>Kode huruf fungsi (PT, TT, LT, FT, PIC, TIC, LIC, FIC); sufiks arah (_PV, _SP, _CO, _RAW); korelasi dengan daftar I/O.</p>
  <h4>Definisi &amp; notasi</h4><p>P&amp;amp;ID Tagging: konvensi penamaan simbolik yang menghubungkan instrumen fisik di lapangan langsung ke nama tag PLC dan HMI.</p>
  <h4>Rumus &amp; prosedur</h4><p>Format: &amp;lt;Area&amp;gt;_&amp;lt;KodeISA&amp;gt;&amp;lt;Nomor&amp;gt;_&amp;lt;Sufiks&amp;gt;, mis. `T01_LT101_PV` atau `R02_TIC204_CO`.</p>
  <h4>Contoh &amp; latihan</h4><p>Tag `P01_PT102_PV` langsung dipahami teknisi sebagai nilai terukur pemancar tekanan nomor 102 di area P01. Latihan: buat nama tag standar untuk 4 instrumen pada tangki pencampur.</p>
  <h4>Batas Cakupan</h4><p>Hanya mengadaptasi pola penamaan dasar untuk PLC; tidak membahas simbol grafis P&amp;amp;ID lengkap.</p>
  <h4>Keterkaitan</h4><p>Memperluas standar penamaan variabel Buku 18 Bab 6 ke dunia proses. Sumber: ANSI/ISA-5.1; Petruzella (2023), ed. ke-6, Bab 14.</p>
  </details>
  <details>
  <summary><h3>C. Mengelola Banyak Loop pada Satu CPU PLC</h3></summary>
  <p><strong>Catatan:</strong> Integrasi</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun pemanggilan multi-loop agar beban CPU merata dan mudah dipantau.</p>
  <h4>Poin bahasan</h4><p>Staggering/penjadwalan task terpisah antara loop cepat dan lambat; pengumpulan status ke array ringkasan; batas memori retentive.</p>
  <h4>Definisi &amp; notasi</h4><p>Load Staggering: membagi loop cepat (aliran/tekanan) dan lambat (suhu/level) ke dua cyclic interrupt berbeda agar puncak beban CPU turun.</p>
  <h4>Rumus &amp; prosedur</h4><p>Loop cepat -&gt; Tsk_PID_100ms; Loop lambat -&gt; Tsk_PID_500ms; pembaruan tren HMI -&gt; Tsk_Slow_1000ms.</p>
  <h4>Contoh &amp; latihan</h4><p>Memisahkan 8 loop aliran (100 ms) dan 12 loop suhu (500 ms) menjaga margin CPU tetap di atas 45%. Latihan: kelola alokasi task untuk 16 loop pabrik minuman.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas redundansi CPU hot-standby.</p>
  <h4>Keterkaitan</h4><p>Menerapkan perhitungan utilisasi Bab 11C pada skala sistem. Sumber: IEC 61131-3:2025, Klausa 6.7.</p>
  </details>
  <details>
  <summary><h3>D. Menyiapkan Antarmuka Data untuk HMI, SCADA, dan Historian</h3></summary>
  <p><strong>Catatan:</strong> Integrasi</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyediakan data analog dan PID yang bersih dan hemat bandwidth bagi sistem pemantauan atas.</p>
  <h4>Poin bahasan</h4><p>Pengelompokan UDT read-only (status/PV/CO) vs read-write (SP/Mode/Tuning); deadband pelaporan; stempel kualitas sinyal (Good/Bad).</p>
  <h4>Definisi &amp; notasi</h4><p>Signal Quality Bit: indikator biner yang menyertai setiap nilai PV agar SCADA/Historian menandai data saat terjadi wire-break sebagai tidak valid.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kirim `bQualityGood := NOT bWireBreak AND NOT bRangeFault` bersama `rPV` ke layar operator.</p>
  <h4>Contoh &amp; latihan</h4><p>Historian tidak memasukkan lonjakan -999 C palsu ke laporan rata-rata produksi saat sensor putus. Latihan: daftarkan field minimum `UDT_PID_HMI`.</p>
  <h4>Batas Cakupan</h4><p>Detail protokol OPC UA/Modbus TCP dibahas pada buku komunikasi rumpun ini.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan jembatan rapi menuju buku HMI/SCADA berikutnya. Sumber: Petruzella (2023), ed. ke-6, Bab 14.</p>
  </details>
  <details>
  <summary><h3>E. Checklist Pengujian Regresi Pustaka Analog &amp;amp; PID</h3></summary>
  <p><strong>Catatan:</strong> Kualitas</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan revisi pustaka analog atau PID tidak merusak kinerja loop pada proyek lama.</p>
  <h4>Poin bahasan</h4><p>Suite uji unit (scaling 0/50/100%, wire-break, anti-windup, bumpless transfer, saturasi, NaN guard); arsip hasil uji.</p>
  <h4>Definisi &amp; notasi</h4><p>Regression Gate: syarat lulus 100% uji simulasi sebelum versi baru pustaka `Lib_ProcessControl` dirilis ke tim.</p>
  <h4>Rumus &amp; prosedur</h4><p>Seluruh 8 kasus uji wajib berstatus PASS sebelum menaikkan versi SemVer pustaka.</p>
  <h4>Contoh &amp; latihan</h4><p>Perubahan penambahan filter median opsional pada `FB_AnalogInput` lulus seluruh uji regresi v1.3.0. Latihan: buat daftar 6 kasus uji wajib untuk `FB_PID_Loop`.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup uji beban jaringan SCADA penuh.</p>
  <h4>Keterkaitan</h4><p>Menyatukan kontrol kualitas Buku 18 Bab 11 &amp;amp; 13 pada ranah sinyal kontinu. Sumber: John &amp;amp; Tiegelkamp (2010), ed. ke-2, Bab 7 &amp;amp; 8.</p>
  </details>
</details>
<details>
<summary><h2>Bab 18: Penutup, Checklist Kesiapan Loop, dan Transisi ke Buku 20</h2></summary>
<p><strong>Catatan:</strong> Penutup</p>
  <details>
  <summary><h3>A. Sintesis Alur Lengkap Sinyal Kontinu di Dalam PLC</h3></summary>
  <p><strong>Catatan:</strong> Ringkasan</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyatukan konsep 4-20 mA, ADC/DAC, penskalaan, filter, alarm, dan PID dalam satu peta utuh.</p>
  <h4>Poin bahasan</h4><p>Rantai end-to-end: Sensor -&gt; NAMUR NE 43 -&gt; ADC -&gt; Scaling -&gt; Filter -&gt; PID (Cyclic) -&gt; Anti-Windup/Bumpless -&gt; DAC -&gt; Aktuator.</p>
  <h4>Definisi &amp; notasi</h4><p>End-to-End Analog Mastery: kemampuan merancang, memverifikasi, dan mendiagnosis satu loop kontinu dari kabel hingga layar HMI.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kualitas Loop = Validitas Sinyal (Bab 1-3) + Akurasi Skala (Bab 4-6) + Implementasi PID Aman (Bab 7-12) + Komisioning Disiplin (Bab 13-16).</p>
  <h4>Contoh &amp; latihan</h4><p>Diagram alur satu halaman menjadi lembar acuan tim teknik saat merancang panel kontrol proses baru. Latihan: gambar peta alur lengkap satu loop favorit Anda.</p>
  <h4>Batas Cakupan</h4><p>Ringkasan konseptual tanpa menambah standar atau rumus baru.</p>
  <h4>Keterkaitan</h4><p>Merangkum Bab 1 hingga Bab 17 sebagai acuan praktis. Sumber: Petruzella (2023), ed. ke-6, Bab 2 &amp;amp; 14; NAMUR NE 43.</p>
  </details>
  <details>
  <summary><h3>B. Checklist Kesiapan Komisioning Loop Analog dan PID</h3></summary>
  <p><strong>Catatan:</strong> Tata Kelola</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyediakan daftar periksa final sebelum loop analog dioperasikan pada mode Auto di lantai produksi.</p>
  <h4>Poin bahasan</h4><p>Verifikasi grounding satu sisi; uji injeksi 4-12-20 mA; uji wire-break fail-safe; cek cyclic interrupt; cek anti-windup dan bumpless transfer.</p>
  <h4>Definisi &amp; notasi</h4><p>Loop Readiness Gate: titik verifikasi biner LULUS/GAGAL sebelum operator diizinkan menekan tombol Auto.</p>
  <h4>Rumus &amp; prosedur</h4><p>Seluruh butir keselamatan (wire-break, interlock keras, batas output) wajib 100% LULUS sebelum mode Auto dibuka.</p>
  <h4>Contoh &amp; latihan</h4><p>Checklist 12 butir ditandatangani sebelum uji coba tangki pencampur dan pemanas oven. Latihan: adaptasikan checklist ke kebutuhan proyek Anda.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan sertifikasi keselamatan fungsional pihak ketiga.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan standar mutu seluruh bab Buku 19. Sumber: Petruzella (2023), ed. ke-6, Bab 2, 13 &amp;amp; 14.</p>
  </details>
  <details>
  <summary><h3>C. Panduan Ringkas Operator dan Teknisi Pemeliharaan</h3></summary>
  <p><strong>Catatan:</strong> Operasional</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memudahkan tim lapangan memahami indikasi status loop, arti alarm, dan langkah pemulihan aman.</p>
  <h4>Poin bahasan</h4><p>Perbedaan warna/status Manual, Auto, Fault; cara mereset alarm wire-break setelah perbaikan kabel; prosedur lapor deviasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Operator Loop Card: kartu panduan satu halaman di dekat HMI agar tidak salah menekan mode saat gangguan terjadi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur aman: (1) amankan proses, (2) pindah Manual bila perlu, (3) periksa penyebab di alarm, (4) reset hanya setelah kondisi normal.</p>
  <h4>Contoh &amp; latihan</h4><p>Operator mengenali bahwa nilai PV berkedip merah berarti `Sensor Fault` (kabel putus), bukan proses benar-benar dingin. Latihan: tulis panduan 5 baris untuk kondisi `Valve Stuck`.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pelatihan mekanik/instrumentasi lanjutan.</p>
  <h4>Keterkaitan</h4><p>Memaksimalkan keandalan operasional di ruang kontrol. Sumber: Petruzella (2023), ed. ke-6, Bab 13 &amp;amp; 14.</p>
  </details>
  <details>
  <summary><h3>D. Rekomendasi Eksperimen Mandiri dengan Simulator PLC</h3></summary>
  <p><strong>Catatan:</strong> Pengembangan</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memberikan panduan latihan simulasi bertahap untuk memperdalam pemahaman penskalaan dan PID.</p>
  <h4>Poin bahasan</h4><p>Model tangki orde satu sederhana di dalam ST; uji step manual; uji efek perubahan Kp/Ti/Td; simulasi injeksi kabel putus.</p>
  <h4>Definisi &amp; notasi</h4><p>Simulated Plant FB: Function Block tiruan sederhana yang meniru tangki atau pemanas agar insinyur dapat berlatih tuning tanpa risiko kerusakan alat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Model diskret orde satu sederhana: PV[k] = PV[k-1] + (dt / tau) x (K x CO[k-1] - PV[k-1]).</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan menjalankan `FB_SimTank` (K = 1,0, tau = 20 s) bersama `FB_PID_Simple` pada task 100 ms, seluruh fitur bumpless dan anti-windup dapat diamati langsung. Latihan: tambahkan noise kecil +/- 0,2% untuk melihat efek filter EMA.</p>
  <h4>Batas Cakupan</h4><p>Bukan pengganti perangkat lunak simulasi proses dinamis industri penuh.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan teknik mocking dari Buku 18 Bab 11B. Sumber: John &amp;amp; Tiegelkamp (2010), ed. ke-2, Bab 7; Petruzella (2023), ed. ke-6, Bab 14.</p>
  </details>
  <details>
  <summary><h3>E. Peta Transisi Menuju Buku 20 dan Rumpun Terkait</h3></summary>
  <p><strong>Catatan:</strong> Transisi</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengarahkan pembaca menuju topik lanjutan komunikasi industri, HMI/SCADA, DCS (Buku 21), atau teori kendali penuh.</p>
  <h4>Poin bahasan</h4><p>Perbedaan cakupan Buku 19 (PID dalam PLC) vs Buku 20 (langkah berikutnya pada otomasi pabrik), Buku 44 (akuisisi data &amp;amp; Nyquist), dan Teori Sistem Kendali.</p>
  <h4>Definisi &amp; notasi</h4><p>Learning Pathway: panduan memilih bacaan lanjutan sesuai fokus pekerjaan (integrator panel, insinyur proses, atau perancang kontrol).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kuasai fondasi Buku 18-19 sebelum melangkah ke integrasi jaringan, DCS, atau analisis domain frekuensi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pembaca yang ingin mendalami penalaan kaskade dan stabilitas Bode diarahkan ke rumpun Teori Sistem Kendali; yang ingin merancang rantai sensor analog diarahkan ke Buku 44. Latihan: tentukan 2 topik prioritas belajar berikutnya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas isi rinci buku-buku di luar Buku 19.</p>
  <h4>Keterkaitan</h4><p>Menutup Buku 19 secara rapi dan membuka jalan ke Buku 20. Sumber: Petruzella (2023), ed. ke-6, Bab 14; IEC 61131-3:2025.</p>
  </details>
</details>

<h2>Daftar Pustaka</h2>
<ul>
<li>ANSI/ISA-50.00.01 / IEC 60381-1:1982. <em>Analogue signals for process control systems (4-20 mA)</em>.</li>
<li>Bolton, W. (2015). <em>Programmable Logic Controllers</em> (ed. ke-6). Newnes / Elsevier.</li>
<li>Dynamic Automation GmbH. <em>4-20 mA Scaling Reference Guide (IEC/Siemens Raw Count)</em>. https://www.dynamic-automation.de/en/4-20ma-scaling</li>
<li>IEC 61131-3:2025. <em>Programmable controllers - Part 3: Programming languages</em> (ed. ke-4.0). https://webstore.iec.ch/en/publication/68533</li>
<li>John, K.-H., &amp; Tiegelkamp, M. (2010). <em>IEC 61131-3: Programming Industrial Automation Systems</em> (ed. ke-2). Springer.</li>
<li>NAMUR NE 43. <em>Standardization of the Signal Level for the Failure Information of Digital Transmitters</em>.</li>
<li>Petruzella, F. D. (2023). <em>Programmable Logic Controllers</em> (ed. ke-6). McGraw-Hill LLC.</li>
<li>PLCopen. <em>PLCopen Logic / IEC 61131-3 &amp; Coding Guidelines v1.0</em>. https://www.plcopen.org/standards/logic/</li>
</ul>
