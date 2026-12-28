<h1>Digital Relay dan Microprocessor-Based Protection</h1>

<h2>Daftar Bab Buku 46</h2>

<p><strong>Batas Cakupan:</strong> Numerical relay; sampling 1 kHz; Fourier analysis; komunikasi IEC 61850; self-diagnostics; event recording; komisi. TIDAK membahas protective relay testing equipment (dibahas di bidang 04 KELISTRIKAN, rumpun Instrumentasi Pengukuran Listrik)</p>

<p><strong>Ringkasan Arsitektur Blueprint:</strong> Blueprint ini memuat 18 bab dan 94 subbab yang tersusun progresif dari evolusi relai numerik (IED), arsitektur perangkat keras (analog input, ADC, DSP, I/O), teori pencuplikan 1 kHz dan filter anti-aliasing, kuantisasi ADC, ekstraksi fasor dengan Analisis Fourier Diskrit (DFT), algoritma estimasi komponen simetris/daya/impedansi/ROCOF, logika proteksi digital dan kurva waktu-arus IEC 60255-151, arsitektur perangkat lunak RTOS dan self-diagnostics, redundansi dan keandalan, perekaman gangguan (DFR/SOE/COMTRADE), ekosistem komunikasi IEC 61850 (model data, MMS, GOOSE, SV, SCL), sinkronisasi waktu presisi (IRIG-B/SNTP/PTP), redundansi PRP/HSR dan keamanan siber IEC 62351, manajemen grup setelan/PSL/HMI, prosedur komisioning, hingga pemeliharaan berbasis kondisi (CBM) dan daftar periksa audit kepatuhan.</p>

<details>
<summary><h2>Bab 1: Evolusi Relai Proteksi Menuju Relai Digital dan IED Numerik</h2></summary>
<p><strong>Catatan:</strong> Perjalanan teknologi proteksi tenaga listrik dari relai elektromekanis, statis, hingga relai numerik berbasis mikroprosesor (IED).</p>

  <details>
  <summary><h3>A. Perbandingan Relai Elektromekanis, Statis, dan Numerik</h3></summary>
  <p><strong>Catatan:</strong> Perbedaan prinsip kerja, akurasi, fleksibilitas fungsi, dan beban (burden) pada CT/PT.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan keunggulan fungsional dan operasional relai numerik dibanding generasi elektromekanis dan statis (Sumber: IEC 60255-1; IEEE/ANSI C37.2).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Prinsip piringan induksi elektromekanis dan komponen elektronik analog diskrit pada relai statis.</li>
    <li>Integrasi multi-fungsi proteksi, pengukuran, kontrol, dan rekaman dalam satu sasis IED numerik.</li>
    <li>Penurunan drastis beban daya (VA burden) pada sekunder trafo arus (CT) dan trafo tegangan (VT).</li>
    <li>Kemampuan pemantauan kesehatan diri mandiri (self-diagnostics) yang tidak dimiliki relai lama.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>IED (Intelligent Electronic Device), Burden (VA), Relai Statis, Relai Numerik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi beban CT: S_burden = I_sek² × R_kawat + S_relai. Relai numerik umumnya memiliki S_relai < 0,1–0,5 VA per fasa.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Jika satu CT 5 A mensuplai relai elektromekanis ber-burden 4,0 VA sementara relai numerik hanya 0,2 VA, penghematan beban daya CT per fasa adalah 4,0 − 0,2 = 3,8 VA (turun 95%). <strong>Latihan:</strong> Hitung penghematan burden (VA) dan persentasenya bila relai lama 5,0 VA diganti relai numerik 0,25 VA.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rancangan perangkat keras alat uji injeksi relai (rumpun Instrumentasi Pengukuran Listrik).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan konseptual arsitektur perangkat keras pada Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap relai numerik hanya sebagai pengganti satu fungsi tunggal tanpa memanfaatkan rekaman kejadian dan self-diagnostics.</p>
  </details>

  <details>
  <summary><h3>B. Konsep Multifungsi dalam Satu Intelligent Electronic Device (IED)</h3></summary>
  <p><strong>Catatan:</strong> Penggabungan fungsi proteksi, pengawasan pemutus, telemetri, dan otomasi gardu pada satu perangkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi pembagian blok fungsional di dalam IED proteksi modern (Sumber: IEC 61850-7-4:2010+AMD1:2020; IEEE/ANSI C37.2).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Blok proteksi utama (mis. 50/51, 50N/51N, 21, 87) berjalan paralel secara digital.</li>
    <li>Blok kontrol bay: buka/tutup CB, interlock lokal, dan pengukuran P, Q, S, cos φ.</li>
    <li>Blok pencatatan: Sequence of Events (SOE), Digital Fault Recorder (DFR), dan penghitung operasi CB.</li>
    <li>Implikasi ketergantungan pada satu unit daya bantu (single point of failure) dan perlunya proteksi cadangan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi Proteksi, Pengukuran, Kontrol Bay, Single Point of Failure.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pendekatan pengelompokan risiko: jika satu IED rusak, tentukan berapa fungsi utama yang ikut padam dan apakah diperlukan relai cadangan terpisah (Main 1 & Main 2).</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Sebuah panel konvensional membutuhkan 6 relai terpisah (masing-masing lebar 15 cm, total 90 cm), sedangkan 1 IED multifungsi hanya selebar 20 cm. Penghematan ruang lebar panel adalah (90 − 20) / 90 × 100% ≈ 77,8%. <strong>Latihan:</strong> Hitung penghematan lebar panel (%) jika 5 relai masing-masing 16 cm digantikan 1 IED selebar 24 cm.</p>
  <h4>Batas Cakupan</h4>
  <p>Rincian redundansi Main 1 dan Main 2 dibahas pada Bab 9.</p>
  <h4>Keterkaitan</h4>
  <p>Terkait langsung dengan pemodelan Logical Node IEC 61850 pada Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyatukan proteksi utama dan proteksi cadangan pada satu prosesor IED yang sama tanpa pemisahan fisik.</p>
  </details>

  <details>
  <summary><h3>C. Karakteristik Operasional: Selektivitas, Kecepatan, Sensitivitas, Keandalan</h3></summary>
  <p><strong>Catatan:</strong> Empat pilar kinerja proteksi yang diterjemahkan ke dalam desain algoritma perangkat lunak numerik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan konsep dependability dan security dalam evaluasi keputusan trip relai digital (Sumber: IEC 60255-1; IEC 60255-151:2009).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dependability: kepastian relai bekerja saat benar-benar terjadi gangguan internal.</li>
    <li>Security: ketahanan relai agar tidak salah trip (mal-operation) saat gangguan eksternal atau normal.</li>
    <li>Keseimbangan waktu pemrosesan (latency 10–30 ms) terhadap kestabilan penyaringan sinyal.</li>
    <li>Dampak transien komponen DC dan kejenuhan CT pada ketepatan keputusan trip.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dependability, Security, Mal-Operation, Failure to Operate.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rasio kinerja historis: Dependability = N_trip_benar / N_gangguan_aktual; Security = N_tidak_salah_trip / N_total_operasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Dari 40 gangguan nyata pada suatu penyulang, relai trip benar sebanyak 39 kali; maka tingkat dependability-nya adalah (39 / 40) × 100% = 97,5%. <strong>Latihan:</strong> Hitung persentase dependability jika dari 50 gangguan nyata relai bekerja tepat sebanyak 48 kali.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis keandalan statistik MTBF perangkat keras dibahas tersendiri pada Bab 9.</p>
  <h4>Keterkaitan</h4>
  <p>Menentukan kebutuhan filter anti-aliasing di Bab 3 dan algoritma DFT di Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menaikkan sensitivitas pick-up secara ekstrem tanpa filter yang memadai sehingga mengorbankan aspek security.</p>
  </details>

  <details>
  <summary><h3>D. Standar Internasional Utama bagi Relai Numerik</h3></summary>
  <p><strong>Catatan:</strong> Peta standar seri IEC 60255, seri IEC 61850, IEEE C37.111 (COMTRADE), dan IEEE C37.2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan fungsi masing-masing standar internasional utama dalam siklus desain hingga komisioning IED (Sumber: IEC 60255-1; IEC 61850-8-1:2011+AMD1:2020).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>IEC 60255-1 dan IEC 60255-151 untuk persyaratan umum dan fungsional arus lebih.</li>
    <li>IEC 60255-24 / IEEE C37.111-2013 untuk pertukaran berkas rekaman gangguan (COMTRADE).</li>
    <li>Seri IEC 61850 untuk model data, SCL, MMS, GOOSE, dan Sampled Values.</li>
    <li>IEC 62351 dan IEEE 1686 untuk keamanan siber pada jaringan otomasi gardu induk.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>IEC 60255, IEC 61850, COMTRADE, IEC 62351, IEEE C37.2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi kepatuhan pengadaan: pastikan spesifikasi IED mencantumkan edisi tahun terbaru setiap standar yang dipersyaratkan (mis. IEC 61850 Ed. 2.1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Jika dari 8 persyaratan standar wajib pada spesifikasi teknis IED, pemasok hanya melampirkan sertifikat untuk 6 standar, tingkat kepatuhan awal dokumen baru (6 / 8) × 100% = 75%. <strong>Latihan:</strong> Hitung persentase kepatuhan jika 9 dari 10 dokumen sertifikasi standar telah lengkap.</p>
  <h4>Batas Cakupan</h4>
  <p>Rincian uji tipe EMC laboratorium pabrikan tidak diuraikan mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi rujukan lintas bab mulai dari Bab 7 hingga Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan spesifikasi standar lama (mis. IEC 61850 Ed. 1) tanpa memeriksa interoperabilitas terhadap sistem Ed. 2.1.</p>
  </details>

  <details>
  <summary><h3>E. Siklus Hidup Pengelolaan Relai Numerik di Gardu Induk</h3></summary>
  <p><strong>Catatan:</strong> Alur dari spesifikasi desain, rekayasa setelan, komisioning, operasi, hingga pembaruan firmware dan dekomisioning.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun urutan tahapan rekayasa relai numerik agar konsisten dan tertelusur (Sumber: IEC 61850-4; IEC 60255-1).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tahap perencanaan: penetapan fungsi proteksi, rasio CT/VT, dan arsitektur komunikasi.</li>
    <li>Tahap rekayasa: konfigurasi file SCL, setelan proteksi, logika terprogram, dan simulasi.</li>
    <li>Tahap komisioning lapangan (SAT) dan serah terima berkas rekaman awal (baseline).</li>
    <li>Tahap operasi, pemantauan self-diagnostics, pembaruan firmware, dan evaluasi gangguan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>FAT/SAT, Baseline Configuration, Firmware Lifecycle, Change Management.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prinsip kendali perubahan: setiap revisi parameter atau firmware wajib memiliki nomor versi, persetujuan insinyur proteksi, dan cadangan berkas sebelum diubah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Jika jadwal proyek mengganti 12 panel relai membutuhkan 2 hari rekayasa per panel dan 1 hari komisioning per panel, total hari kerja berurutan adalah 12 × (2 + 1) = 36 hari-panel. <strong>Latihan:</strong> Hitung total hari-panel untuk 8 panel jika rekayasa memerlukan 3 hari dan komisioning 1,5 hari per panel.</p>
  <h4>Batas Cakupan</h4>
  <p>Prosedur rinci komisioning lapangan dibahas pada Bab 17.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan seluruh materi buku menjadi satu alur kerja industri.</p>
  <h4>Kesalahan umum</h4>
  <p>Melakukan perubahan setelan relai di lapangan tanpa memperbarui arsip berkas konfigurasi induk di kantor.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Arsitektur Perangkat Keras Relai Numerik (Analog Input, ADC, DSP, I/O)</h2></summary>
<p><strong>Catatan:</strong> Anatomi internal relai numerik mulai dari trafo pemisah sinyal analog, pengkondisi sinyal, konverter ADC, prosesor DSP, hingga kontak output trip.</p>

  <details>
  <summary><h3>A. Trafo Pemisah Input Analog (CT/VT Internal) dan Pengkondisi Sinyal</h3></summary>
  <p><strong>Catatan:</strong> Isolasi galvanis tegangan tinggi dan penyesuaian level sinyal sekunder 1 A/5 A serta 100/110 V ke rentang tegangan elektronik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan peran trafo instrumen internal dan rangkaian beban presisi (shunt resistor) pada input analog IED (Sumber: IEC 60255-1).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Isolasi galvanis (umumnya 2–2,5 kV AC) melindungi mikroprosesor dari surja switching gardu.</li>
    <li>Konversi sinyal arus sekunder (1 A atau 5 A) menjadi sinyal tegangan proporsional melalui resistor shunt presisi.</li>
    <li>Penyesuaian batas linearitas agar sinyal gangguan hingga 20–40 × I_n tidak mengalami saturasi/clipping.</li>
    <li>Penggunaan proteksi surja TVS/varistor pada terminal masukan analog.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Isolasi Galvanis, Shunt Resistor, Rentang Dinamis (Dynamic Range), Clipping.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tegangan puncak masukan analog dari arus gangguan maksimum: V_p = √2 × I_gangguan_sek × R_shunt.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Input CT nominal 5 A memakai resistor shunt 0,04 Ω. Pada arus gangguan 20 × I_n (100 A RMS), tegangan RMS di shunt adalah 100 × 0,04 = 4,0 V RMS (puncak 5,66 V). <strong>Latihan:</strong> Hitung tegangan RMS dan puncak (V) bila arus gangguan 100 A RMS mengalir melalui shunt 0,02 Ω.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemodelan saturasi inti besi CT gardu induk secara mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Sinyal keluaran pengkondisi langsung masuk ke filter anti-aliasing di Subbab 3.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan arus nominal 5 A ke terminal input relai yang dikonfigurasi khusus untuk rating 1 A sehingga merusak shunt internal.</p>
  </details>

  <details>
  <summary><h3>B. Multiplexer (MUX), Sample-and-Hold (S/H), dan Konverter ADC</h3></summary>
  <p><strong>Catatan:</strong> Mekanisme pengambilan sampel serentak (simultaneous sampling) pada banyak kanal arus dan tegangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan arsitektur ADC bermultipleks dengan ADC simultan untuk menjaga akurasi sudut fasa (Sumber: IEC 60255-1; IEEE C37.111-2013).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Risiko pergeseran sudut fasa (phase skew) apabila kanal R-S-T dicuplik bergantian tanpa S/H.</li>
    <li>Keunggulan rangkaian Sample-and-Hold (S/H) simultan atau ADC Delta-Sigma independen per kanal.</li>
    <li>Resolusi ADC modern (umumnya 16-bit hingga 24-bit) untuk akurasi pengukuran arus beban kecil maupun gangguan besar.</li>
    <li>Kebutuhan sinkronisasi clock sampling terhadap frekuensi sistem 50/60 Hz.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>MUX (Multiplexer), Sample-and-Hold (S/H), Phase Skew, Resolusi ADC (Bit).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kesalahan sudut fasa akibat jeda pencuplikan Δt pada frekuensi f = 50 Hz: Δθ = 360° × f × Δt.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Jika MUX memindahkan sampel antar kanal dengan jeda Δt = 100 µs (0,0001 s) pada sistem 50 Hz tanpa S/H, pergeseran sudut fasa semu adalah Δθ = 360° × 50 × 0,0001 = 1,8°. <strong>Latihan:</strong> Hitung pergeseran sudut fasa semu (derajat) jika jeda MUX adalah 50 µs pada sistem 50 Hz.</p>
  <h4>Batas Cakupan</h4>
  <p>Rincian kuantisasi dan SNR ADC diuraikan tersendiri pada Bab 4.</p>
  <h4>Keterkaitan</h4>
  <p>Menentukan mutu ekstraksi fasor komponen simetris pada Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan kompensasi waktu skew pada arsitektur lama sehingga pengukuran daya aktif dan relai diferensial menjadi meleset.</p>
  </details>

  <details>
  <summary><h3>C. Unit Pemroses Digital (DSP/MCU), Memori, dan Bus Data Internal</h3></summary>
  <p><strong>Catatan:</strong> Pembagian tugas komputasi antara Digital Signal Processor (DSP) untuk proteksi real-time dan MCU/CPU untuk komunikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguraikan struktur memori non-volatil (Flash/EEPROM) dan RAM cepat untuk eksekusi algoritma proteksi (Sumber: IEC 60255-1).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Peran DSP menjalankan operasi Multiply-Accumulate (MAC) cepat untuk perhitungan DFT setiap sampel.</li>
    <li>Pemisahan memori program (Flash), data kalibrasi (EEPROM/FRAM), dan buffer rekaman gangguan (RAM/SD).</li>
    <li>Arsitektur dual-core atau multi-prosesor agar beban komunikasi Ethernet tidak mengganggu waktu trip proteksi.</li>
    <li>Pemantauan integritas memori menggunakan checksum/CRC dan ECC.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>DSP (Digital Signal Processor), MAC, Flash/EEPROM, CRC/ECC.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Beban komputasi per detik untuk DFT: N_ops ≈ N_kanal × f_s × N_instruksi_per_sampel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk 8 kanal analog pada laju pencuplikan 1.000 sampel/s (1 kHz) dengan 50 operasi MAC per kanal per sampel, total kebutuhan komputasi adalah 8 × 1.000 × 50 = 400.000 operasi/detik (0,4 MMACS). <strong>Latihan:</strong> Hitung kebutuhan operasi/detik jika terdapat 12 kanal pada f_s = 2.000 Hz dengan 40 operasi per kanal.</p>
  <h4>Batas Cakupan</h4>
  <p>Arsitektur sistem operasi real-time (RTOS) dibahas pada Bab 8.</p>
  <h4>Keterkaitan</h4>
  <p>Menopang kapasitas perekaman COMTRADE pada Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpan rekaman sementara pada RAM volatil saja tanpa backup non-volatil sehingga data gangguan hilang saat daya bantu padam.</p>
  </details>

  <details>
  <summary><h3>D. Modul Input Biner (Optocoupler) dan Output Kontak Trip</h3></summary>
  <p><strong>Catatan:</strong> Antarmuka sinyal status eksternal (posisi CB, trip eksternal) dan relai keluaran pemutus sirkuit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami prinsip isolasi optik, debouncing sinyal biner, dan rating kapasitas kontak trip (making/breaking) (Sumber: IEC 60255-1).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Isolasi optocoupler dan ambang tegangan pickup input biner (mis. 88 VDC untuk sistem baterai 110 VDC).</li>
    <li>Filter debouncing perangkat lunak (umumnya 1–20 ms) untuk menghilangkan pantulan mekanis kontak.</li>
    <li>Perbedaan kontak trip berkapasitas tinggi (heavy-duty untuk trip coil CB) vs kontak sinyal alarm.</li>
    <li>Kebutuhan pengawasan rangkaian trip (Trip Circuit Supervision / TCS).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Optocoupler, Debouncing, Making/Breaking Capacity, TCS (Trip Circuit Supervision).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Daya maksimum yang diputus kontak DC pada beban induktif: P = V_DC × I_putus (perhatikan rating L/R = 40 ms pada lembar data).</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Trip coil pemutus 110 VDC memiliki resistansi 22 Ω; arus kerja nominal yang harus dialirkan kontak output relai adalah I = 110 / 22 = 5,0 A (daya sesaat 550 W). <strong>Latihan:</strong> Hitung arus kerja (A) dan daya (W) untuk trip coil 48 VDC beresistansi 12 Ω.</p>
  <h4>Batas Cakupan</h4>
  <p>Skema wiring panel gardu tidak dibahas mendetail pada subbab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Terkait langsung dengan stempel waktu SOE pada Subbab 10.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan kontak sinyal alarm kecil untuk memutus langsung arus induktif trip coil CB sehingga kontak terbakar/lengket.</p>
  </details>

  <details>
  <summary><h3>E. Catu Daya Bantu DC/AC, Imunitas EMC, dan Lingkungan Kerja</h3></summary>
  <p><strong>Catatan:</strong> Desain power supply mode sakelar (SMPS) rentang lebar dan ketahanan elektromagnetik IED di gardu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi batas toleransi tegangan bantu DC, hold-up time, dan klasifikasi uji EMC gardu (Sumber: IEC 60255-26; IEC 60255-27).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rentang catu daya bantu universal (mis. 48–250 VDC) untuk mengatasi drop tegangan baterai saat beban puncak.</li>
    <li>Hold-up time (≥ 20–50 ms) agar prosesor tetap aktif selama kedip tegangan catu daya.</li>
    <li>Perlindungan EMC terhadap transien cepat (EFT/Burst), gelombang surja, dan pelepasan elektrostatik (ESD).</li>
    <li>Pengaruh suhu ambient tinggi di dalam panel gardu terhadap umur kapasitor elektrolit power supply.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>SMPS, Hold-Up Time, EFT/Burst, ESD, Ambient Temperature.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Margin tegangan baterai: pastikan tegangan baterai minimum saat pengosongan tetap ≥ tegangan operasi minimum power supply IED (mis. ≥ 80% × V_nom).</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada sistem baterai nominal 110 VDC dengan batas drop 80%, tegangan minimumnya adalah 0,8 × 110 = 88 VDC. Jika IED memiliki rentang input 48–250 VDC, masih terdapat margin aman 88 − 48 = 40 VDC. <strong>Latihan:</strong> Hitung tegangan minimum 80% untuk sistem baterai 48 VDC dan cek margin terhadap rentang input 24–110 VDC.</p>
  <h4>Batas Cakupan</h4>
  <p>Rincian desain charger dan bank baterai gardu tidak tercakup.</p>
  <h4>Keterkaitan</h4>
  <p>Dipantau secara berkala melalui fitur self-diagnostics di Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewatkan pemasangan kabel pembumian fungsional (shield/earth) sasis IED sehingga imunitas EMC menurun drastis.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Teori Pencuplikan (Sampling 1 kHz), Aliasing, dan Filter Anti-Aliasing</h2></summary>
<p><strong>Catatan:</strong> Dasar matematis konversi sinyal analog kontinu menjadi diskrit dengan laju pencuplikan tipikal 1 kHz (20 sampel/siklus pada 50 Hz).</p>

  <details>
  <summary><h3>A. Teorema Pencuplikan Nyquist-Shannon pada Sistem 50 Hz</h3></summary>
  <p><strong>Catatan:</strong> Syarat minimum laju pencuplikan agar informasi spektral sinyal daya listrik tidak hilang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung frekuensi Nyquist dan laju pencuplikan minimum untuk harmonisa target pada sistem 50 Hz (Sumber: IEEE C37.111-2013; IEC 60255-1).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi frekuensi pencuplikan f_s, periode pencuplikan T_s = 1/f_s, dan frekuensi Nyquist f_N = f_s/2.</li>
    <li>Representasi f_s = 1 kHz menghasilkan tepat 20 sampel per siklus pada frekuensi fundamental 50 Hz.</li>
    <li>Batas harmonisa maksimum yang dapat direkonstruksi tanpa aliasing pada f_s = 1 kHz (< 500 Hz, orde ke-9).</li>
    <li>Perbandingan laju 1 kHz (proteksi dasar) vs 4 kHz/4,8 kHz (Sampled Values IEC 61850-9-2).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>f_s (Frekuensi Pencuplikan), T_s (Periode Cuplik), f_N = f_s/2 (Frekuensi Nyquist), Sampel/Siklus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jumlah sampel per siklus: N = f_s / f_0; frekuensi Nyquist: f_N = f_s / 2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada sistem daya f_0 = 50 Hz dengan pencuplikan f_s = 1.000 Hz (1 kHz), periode cupliknya adalah T_s = 1/1.000 = 1 ms, jumlah sampel per siklus N = 1.000 / 50 = 20 sampel/siklus, dan frekuensi Nyquist f_N = 1.000 / 2 = 500 Hz. <strong>Latihan:</strong> Hitung T_s (ms), N (sampel/siklus), dan f_N (Hz) jika f_s dinaikkan menjadi 2.000 Hz pada sistem 50 Hz.</p>
  <h4>Batas Cakupan</h4>
  <p>Proses kuantisasi amplitudo ADC dibahas terpisah pada Bab 4.</p>
  <h4>Keterkaitan</h4>
  <p>Menentukan panjang jendela data DFT pada Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba mengukur harmonisa orde ke-11 (550 Hz) atau ke-13 (650 Hz) menggunakan laju pencuplikan hanya 1 kHz.</p>
  </details>

  <details>
  <summary><h3>B. Fenomena Aliasing dan Perhitungan Frekuensi Lipat</h3></summary>
  <p><strong>Catatan:</strong> Distorsi spektral ketika komponen frekuensi di atas f_N menyamar sebagai frekuensi rendah palsu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung frekuensi alias yang muncul akibat sinyal harmonisa/noise melebihi batas Nyquist (Sumber: IEEE C37.111-2013).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mekanisme pelipatan spektrum (spectral folding) di sekitar frekuensi Nyquist f_N.</li>
    <li>Contoh nyata: noise 650 Hz pada sistem f_s = 1 kHz terlipat menjadi 350 Hz (harmonisa ke-7 palsu).</li>
    <li>Dampak aliasing pada pengukuran fasor fundamental 50 Hz (mis. noise 950 Hz terlipat ke 50 Hz).</li>
    <li>Alasan mengapa kesalahan aliasing tidak dapat diperbaiki lagi secara digital setelah ADC.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aliasing, Spectral Folding, f_alias, Harmonisa Palsu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus frekuensi alias untuk f_in dalam rentang (f_N, f_s]: f_alias = |f_s − f_in| (umumnya f_alias = |f_in − k·f_s| terdekat ke [0, f_N]).</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Dengan f_s = 1.000 Hz (f_N = 500 Hz), sebuah noise transien berfrekuensi f_in = 950 Hz akan terlipat menjadi f_alias = |1.000 − 950| = 50 Hz, sehingga langsung mencemari estimasi arus fundamental. <strong>Latihan:</strong> Hitung frekuensi alias (Hz) yang muncul jika sinyal 750 Hz masuk ke ADC berkecepatan f_s = 1.000 Hz tanpa filter.</p>
  <h4>Batas Cakupan</h4>
  <p>Teknik oversampling digital untuk meringankan filter dibahas pada Subbab 3.E.</p>
  <h4>Keterkaitan</h4>
  <p>Mendasari desain filter analog anti-aliasing di Subbab 3.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Berusaha menghilangkan aliasing setelah data terlanjur dikonversi oleh ADC menggunakan filter digital.</p>
  </details>

  <details>
  <summary><h3>C. Desain dan Fungsi Filter Anti-Aliasing Analog</h3></summary>
  <p><strong>Catatan:</strong> Filter low-pass analog orde rendah (RC atau aktif Butterworth orde 2) sebelum tahap ADC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan frekuensi potong (cutoff f_c) filter anti-aliasing guna meredam komponen di atas f_N (Sumber: IEC 60255-1).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penempatan wajib filter anti-aliasing sebelum rangkaian Sample-and-Hold dan ADC.</li>
    <li>Pemilihan frekuensi potong f_c di antara frekuensi kerja maksimum dan frekuensi Nyquist f_N.</li>
    <li>Keterbatasan kompromi (trade-off): f_c terlalu rendah menimbulkan tunda fase (phase lag/group delay).</li>
    <li>Atenuasi filter low-pass Butterworth orde ke-n pada frekuensi di atas f_c.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>LPF (Low-Pass Filter), f_c (Cutoff Frequency), Butterworth, Atenuasi (dB).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Atenuasi magnitudo filter Butterworth orde n: |H(f)| = 1 / √[1 + (f / f_c)^(2n)], dalam dB = 20 log10|H(f)|.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Filter Butterworth orde 2 (n = 2) dengan f_c = 250 Hz menerima noise f = 500 Hz (f/f_c = 2). Atenuasinya adalah 1 / √(1 + 2^4) = 1 / √17 ≈ 0,243, atau −12,3 dB (amplitudo noise turun ~76%). <strong>Latihan:</strong> Hitung magnitudo |H(f)| dan atenuasi (dB) pada f = 1.000 Hz untuk filter Butterworth orde 2 dengan f_c = 250 Hz.</p>
  <h4>Batas Cakupan</h4>
  <p>Rangkaian elektronika analog filter aktif op-amp tidak dijabarkan level skematik PCB.</p>
  <h4>Keterkaitan</h4>
  <p>Berpasangan dengan filter digital penghapus DC pada Subbab 5.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan filter orde sangat tinggi dekat 50 Hz yang memperlambat waktu trip proteksi hingga puluhan milidetik.</p>
  </details>

  <details>
  <summary><h3>D. Hubungan Laju Pencuplikan dengan Waktu Tanggap (Group Delay)</h3></summary>
  <p><strong>Catatan:</strong> Pengaruh waktu tunggu jendela pencuplikan dan penundaan filter terhadap kecepatan pemutusan gangguan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung tunda kelompok (group delay) akibat pencuplikan diskrit dan filter analog pada relai cepat (Sumber: IEC 60255-151:2009).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tunda intrinsik pengambilan sampel T_s/2 dan jeda pemrosesan CPU.</li>
    <li>Kontribusi group delay filter anti-aliasing terhadap latensi total relai.</li>
    <li>Perbandingan kecepatan trip relai 1-siklus penuh (20 ms) vs setengah-siklus (10 ms).</li>
    <li>Pengaruh laju sampling lebih tinggi (mis. 4 kHz) dalam menangkap gangguan instan dengan resolusi waktu lebih halus.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Group Delay (τ_g), Latensi Total, Waktu Trip Relai, Half-Cycle Window.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Estimasi total waktu operasi relai cepat: t_op ≈ t_filter + t_window + t_komputasi + t_kontak_output.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Jika filter anti-aliasing memberi tunda 2,5 ms, jendela DFT penuh 50 Hz butuh 20 ms, komputasi 1 ms, dan penutupan kontak output mekanis 5 ms, total waktu operasi nominal adalah 2,5 + 20 + 1 + 5 = 28,5 ms. <strong>Latihan:</strong> Hitung total waktu operasi (ms) jika digunakan jendela setengah siklus (10 ms) dengan parameter lain tetap.</p>
  <h4>Batas Cakupan</h4>
  <p>Waktu pemutusan busur api Circuit Breaker eksternal tidak termasuk dalam waktu operasi relai.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi parameter penting dalam koordinasi proteksi di Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan waktu penutupan kontak output mekanis (4–8 ms) saat menghitung total waktu trip relai.</p>
  </details>

  <details>
  <summary><h3>E. Oversampling dan Decimation Filter dalam IED Modern</h3></summary>
  <p><strong>Catatan:</strong> Teknik mencuplik jauh di atas kebutuhan Nyquist lalu melakukan penyaringan dan penurunan laju digital.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan keuntungan arsitektur oversampling dalam menyederhanakan filter analog anti-aliasing (Sumber: IEEE C37.111-2013).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mencuplik pada kelipatan tinggi (mis. 16× atau 64× dari f_s akhir 1 kHz) sebelum decimation.</li>
    <li>Pengurangan kebutuhan komponen analog presisi mahal dan peningkatan rasio sinyal-terhadap-derau (SNR).</li>
    <li>Proses rata-rata bergerak digital dan low-pass FIR sebelum laju diturunkan menjadi 1 kHz.</li>
    <li>Ketersediaan dua keluaran berbeda: 1 kHz untuk algoritma proteksi dan 4–10 kHz untuk rekaman DFR.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Oversampling, Decimation Factor (M), FIR Filter, Peningkatan SNR.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Perolehan peningkatan SNR ideal dari faktor oversampling M (OSR): ΔSNR ≈ 6,02 × (0,5 log2 M) ≈ 3,01 log2(M) dB.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Jika faktor oversampling M = 16 terhadap laju efektif 1 kHz (artinya ADC mencuplik pada 16 kHz), peningkatan SNR teoretis adalah 3,01 × log2(16) = 3,01 × 4 ≈ 12,04 dB (setara tambahan 2 bit resolusi). <strong>Latihan:</strong> Hitung peningkatan SNR teoretis (dB) untuk faktor oversampling M = 64.</p>
  <h4>Batas Cakupan</h4>
  <p>Detail implementasi register ADC Delta-Sigma pabrikan berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4>
  <p>Berlanjut langsung ke pembahasan resolusi bit ADC pada Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Melakukan decimation (membuang sampel) secara langsung tanpa filter low-pass digital sehingga tetap memicu aliasing.</p>
  </details>

  <details>
  <summary><h3>F. Sinkronisasi Laju Pencuplikan terhadap Frekuensi Aktual (Frequency Tracking)</h3></summary>
  <p><strong>Catatan:</strong> Penyesuaian otomatis f_s ketika frekuensi jaringan menyimpang dari nominal 50 Hz.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami pentingnya frequency tracking agar tetap tepat 20 sampel/siklus saat deviasi frekuensi jaringan (Sumber: IEC 60255-151:2009).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Masalah kebocoran spektral (spectral leakage) jika frekuensi turun ke 48 Hz sementara f_s tetap 1.000 Hz.</li>
    <li>Mekanisme Phase-Locked Loop (PLL) digital menyesuaikan periode pencuplikan secara adaptif.</li>
    <li>Batas rentang pelacakan frekuensi tipikal relai numerik (mis. 45–55 Hz untuk sistem 50 Hz).</li>
    <li>Dampak positif pada kestabilan pembacaan fasor dan daya aktif saat terjadi ayunan frekuensi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Frequency Tracking, Spectral Leakage, PLL (Phase-Locked Loop).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Target periode pencuplikan adaptif untuk N = 20 sampel/siklus pada frekuensi f aktual: T_s_adaptif = 1 / (20 × f).</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Bila frekuensi jaringan turun sementara ke f = 48,0 Hz dan relai mempertahankan 20 sampel/siklus, maka periode cuplik disesuaikan menjadi T_s = 1 / (20 × 48) ≈ 1,042 ms (f_s = 960 Hz). <strong>Latihan:</strong> Hitung f_s (Hz) dan T_s (ms) jika frekuensi jaringan naik ke 51,5 Hz dengan 20 sampel/siklus.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengukuran laju perubahan frekuensi (ROCOF/81R) diuraikan pada Subbab 6.D.</p>
  <h4>Keterkaitan</h4>
  <p>Meminimalkan error perhitungan DFT pada Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mematikan fitur pelacakan frekuensi pada sistem pulau (islanded grid) yang frekuensinya sering berfluktuasi lebar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Representasi Sinyal Diskrit dan Kuantisasi ADC pada Sistem Proteksi</h2></summary>
<p><strong>Catatan:</strong> Konversi amplitudo analog ke nilai biner diskrit, kesalahan kuantisasi, dynamic range arus gangguan, dan format bilangan fixed/floating point.</p>

  <details>
  <summary><h3>A. Resolusi Bit ADC dan Lebar Langkah Kuantisasi (LSB)</h3></summary>
  <p><strong>Catatan:</strong> Hubungan antara jumlah bit konverter ADC dengan ukuran langkah tegangan terkecil (Least Significant Bit).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung resolusi LSB dan jumlah tingkat diskrit konverter ADC pada relai numerik (Sumber: IEC 60255-1).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jumlah tingkat kuantisasi untuk ADC N-bit adalah 2^N tingkat.</li>
    <li>Lebar satu langkah tegangan terkecil LSB = V_full_scale / 2^N.</li>
    <li>Perbandingan praktis ADC 12-bit (4.096 tingkat) vs 16-bit (65.536 tingkat).</li>
    <li>Implikasi lebar LSB terhadap ketelitian pembacaan arus beban kecil (0,05 × I_n).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>LSB (Least Significant Bit), V_FS (Full-Scale Voltage), Resolusi N-bit.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus ukuran langkah kuantisasi: Δ = V_FS / 2^N (dengan V_FS = V_max − V_min).</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> ADC 16-bit bipolar memiliki rentang penuh ±10 V (V_FS = 20 V). Ukuran 1 langkah LSB adalah 20 / 2^16 = 20 / 65.536 ≈ 0,305 mV. <strong>Latihan:</strong> Hitung ukuran LSB (mV) untuk ADC 12-bit dengan rentang penuh ±10 V (V_FS = 20 V).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas arsitektur transistor internal sirkuit terpadu ADC.</p>
  <h4>Keterkaitan</h4>
  <p>Memengaruhi ketelitian rekaman analog pada berkas COMTRADE di Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira ADC 12-bit cukup untuk mengukur arus gangguan 40× I_n sekaligus arus bocor tanah 0,01× I_n dengan presisi tinggi.</p>
  </details>

  <details>
  <summary><h3>B. Derau Kuantisasi dan Rasio Sinyal terhadap Derau (SNR)</h3></summary>
  <p><strong>Catatan:</strong> Kesalahan pembulatan maksimum ±0,5 LSB dan rumus klasik SNR ideal ADC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung nilai SNR ideal ADC untuk mengevaluasi mutu sinyal masukan arus dan tegangan (Sumber: IEC 60255-1).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Distribusi kesalahan kuantisasi seragam dengan batas maksimum ±Δ/2.</li>
    <li>Rumus daya derau kuantisasi e_rms = Δ / √12.</li>
    <li>Rumus pendekatan SNR ideal untuk gelombang sinus skala penuh: SNR ≈ 6,02 × N + 1,76 dB.</li>
    <li>Perbedaan antara resolusi nominal bit dan ENOB (Effective Number of Bits) di lingkungan gardu.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Quantization Noise, e_rms, SNR (dB), ENOB.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus SNR ideal ADC N-bit (input sinus penuh): SNR_dB = 6,02 × N + 1,76.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk ADC 16-bit ideal yang menerima gelombang sinus skala penuh, SNR maksimum teoretisnya adalah 6,02 × 16 + 1,76 = 98,08 dB. <strong>Latihan:</strong> Hitung SNR ideal (dB) untuk ADC 12-bit dan selisihnya terhadap ADC 16-bit.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis derau termal PCB eksternal tidak dijabarkan mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Berpasangan dengan peningkatan SNR oleh oversampling pada Subbab 3.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan ENOB nyata di gardu selalu sama persis dengan jumlah bit nominal pada brosur chip ADC.</p>
  </details>

  <details>
  <summary><h3>C. Kebutuhan Dynamic Range untuk Arus Beban Normal dan Gangguan</h3></summary>
  <p><strong>Catatan:</strong> Tantangan menangkap arus gangguan besar (20–40 × I_n) tanpa kehilangan akurasi arus rendah (0,1 × I_n).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung kebutuhan rentang dinamis dalam dB untuk masukan kanal arus proteksi vs pengukuran (Sumber: IEC 60255-151:2009).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan kebutuhan rentang dinamis kanal pengukuran (0,05–1,2 × I_n) dan proteksi (0,1–40 × I_n).</li>
    <li>Teknik dual-gain amplifier atau ADC 24-bit untuk menghindari clipping saat hubung singkat dekat GI.</li>
    <li>Risiko saturasi digital (digital overflow) jika faktor skala dipilih terlalu sempit.</li>
    <li>Rasio dinamis arus maksimum terhadap arus minimum terukur.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dynamic Range (dB), Dual-Gain, Digital Overflow, Scaling Factor.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dynamic range dalam desibel: DR_dB = 20 × log10(I_maks / I_min).</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Jika sebuah relai harus mengukur secara akurat mulai dari I_min = 0,05 × I_n hingga arus gangguan puncak I_maks = 40 × I_n, kebutuhan dynamic range adalah 20 × log10(40 / 0,05) = 20 × log10(800) ≈ 58,1 dB. <strong>Latihan:</strong> Hitung kebutuhan DR (dB) jika rentang pengukuran dari 0,02 × I_n hingga 30 × I_n.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup desain inti CT kelas 5P20 vs kelas 0,5S.</p>
  <h4>Keterkaitan</h4>
  <p>Terkait langsung dengan parameter penskalaan kanal analog COMTRADE di Subbab 10.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai kanal pengukuran presisi berbatas 1,2 × I_n untuk algoritma proteksi arus lebih instan.</p>
  </details>

  <details>
  <summary><h3>D. Bilangan Fixed-Point vs Floating-Point dalam Algoritma Relai</h3></summary>
  <p><strong>Catatan:</strong> Pertimbangan kecepatan eksekusi, konsumsi daya, dan risiko overflow pada perhitungan matematis internal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan karakteristik aritmetika integer/fixed-point dan floating-point IEEE 754 di DSP relai (Sumber: IEC 60255-1).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kecepatan dan determinisme tinggi aritmetika fixed-point (mis. Q15/Q31) pada DSP klasik.</li>
    <li>Rentang dinamis luas dan kemudahan pemrograman IEEE 754 floating-point 32-bit pada prosesor modern.</li>
    <li>Risiko pembulatan berulang dan saturation arithmetic untuk mencegah wrap-around nilai.</li>
    <li>Implikasi pemilihan format bilangan terhadap akurasi integrasi termal (I²t).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fixed-Point (Q-format), Floating-Point (IEEE 754), Saturation Arithmetic, Wrap-Around.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rentang nilai integer bertanda 16-bit: dari −2^15 (−32.768) hingga +2^15 − 1 (+32.767).</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Dalam format signed 16-bit, nilai maksimum yang dapat diwakili adalah +32.767. Jika nilai diskrit mewakili arus puncak 50 A, maka resolusi per hitungan digital (count) adalah 50 / 32.767 ≈ 1,526 mA/count. <strong>Latihan:</strong> Hitung resolusi (mA/count) bila nilai +32.767 mewakili arus puncak 100 A.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemrograman assembly DSP spesifik vendor.</p>
  <h4>Keterkaitan</h4>
  <p>Diterapkan pada perhitungan penjumlahan DFT di Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan mekanisme saturation sehingga nilai positif besar berbalik menjadi negatif (wrap-around) saat dijumlahkan.</p>
  </details>

  <details>
  <summary><h3>E. Normalisasi Per-Unit (pu) dalam Pemrosesan Sinyal Digital</h3></summary>
  <p><strong>Catatan:</strong> Menyederhanakan logika perhitungan arus, tegangan, dan impedansi dengan skala dasar nominal I_n dan V_n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengonversi data mentah hasil ADC menjadi besaran per-unit (pu) siap pakai untuk algoritma proteksi (Sumber: IEC 60255-1; IEEE C37.111-2013).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan jelas antara nilai primer (kA, kV), sekunder (A, V), dan per-unit (pu).</li>
    <li>Kemudahan portabilitas algoritma proteksi antara sistem 1 A dan 5 A tanpa mengubah rumus inti.</li>
    <li>Rumus faktor konversi kalibrasi yang tersimpan di memori non-volatil relai.</li>
    <li>Verifikasi konsistensi rasio CT/VT pada saat rekayasa awal dan komisioning.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Per-Unit (pu), Nilai Dasar (Base Value), Faktor Kalibrasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Nilai per-unit: X_pu = X_aktual / X_base (dengan I_base = I_nominal dan V_base = V_nominal).</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada relai dengan rating sekunder I_base = 5 A dan rasio CT 600/5 A, pembacaan arus primer 900 A sama dengan arus sekunder 900 / 120 = 7,5 A, atau dalam sistem per-unit: 7,5 / 5 = 1,50 pu. <strong>Latihan:</strong> Hitung arus sekunder (A) dan nilai pu untuk arus primer 1.200 A pada CT 400/5 A dengan I_base = 5 A.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan impedansi pu jaringan transmisi multitegangan.</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai pada seluruh persamaan proteksi digital di Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan nilai setelan arus primer langsung ke parameter yang meminta masukan dalam satuan per-unit (pu).</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Analisis Fourier Diskrit (DFT) untuk Ekstraksi Fasor Fundamental</h2></summary>
<p><strong>Catatan:</strong> Metode matematis inti relai numerik untuk mengekstrak magnitudo dan sudut fasa komponen fundamental 50 Hz dari sampel diskrit.</p>

  <details>
  <summary><h3>A. Konsep Dasar Korelasi Sinus dan Kosinus (Full-Cycle DFT)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung komponen real (X_r) dan imajiner (X_i) gelombang fundamental dari jendela N sampel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan rumus inti Full-Cycle DFT untuk mengekstrak fasor 50 Hz pada pencuplikan N = 20 sampel/siklus (Sumber: IEC 60255-151:2009; Phadke & Thorp, 2008).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat ortogonalitas fungsi sinus dan kosinus dalam menolak harmonisa orde bilangan bulat (ke-2, 3, 4, dst.).</li>
    <li>Pembentukan jendela geser (sliding window) yang diperbarui setiap datangnya 1 sampel baru.</li>
    <li>Perhitungan magnitudo puncak, nilai RMS, dan sudut fasa dari X_r dan X_i.</li>
    <li>Konsep DFT rekursif untuk menghemat operasi perkalian di dalam DSP.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>DFT (Discrete Fourier Transform), X_r, X_i, Magnitudo |X|, Sudut θ, Sliding Window.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus Full-Cycle DFT fundamental (k = 1) dengan N sampel per siklus: X_r = (2/N) Σ x[n] cos(2πn/N), X_i = −(2/N) Σ x[n] sin(2πn/N); |X_rms| = √(X_r² + X_i²) / √2; θ = atan2(X_i, X_r).</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Jika perhitungan Full-Cycle DFT pada satu jendela menghasilkan komponen puncak X_r = 6,0 A dan X_i = 8,0 A, maka magnitudo puncak adalah √(6² + 8²) = 10,0 A, nilai RMS adalah 10,0 / √2 ≈ 7,07 A, dan sudut fasanya θ = atan2(8, 6) ≈ 53,13°. <strong>Latihan:</strong> Hitung magnitudo puncak (A), nilai RMS (A), dan sudut fasa (derajat) jika X_r = 3,0 A dan X_i = 4,0 A.</p>
  <h4>Batas Cakupan</h4>
  <p>Fast Fourier Transform (FFT) lengkap hanya disinggung perbandingannya pada Subbab 5.E.</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan langsung pada perhitungan impedansi dan komponen simetris di Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa membagi magnitudo puncak DFT dengan √2 sehingga pembacaan arus RMS terlalu besar 41,4%.</p>
  </details>

  <details>
  <summary><h3>B. Penolakan Harmonisa Orde Bilangan Bulat oleh Full-Cycle DFT</h3></summary>
  <p><strong>Catatan:</strong> Mengapa DFT satu siklus penuh secara alami bernilai nol pada frekuensi kelipatan bulat 50 Hz.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan sifat penolakan harmonisa integer pada DFT 20 sampel/siklus terhadap beban non-linear (Sumber: Phadke & Thorp, 2008).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat integral satu periode penuh perkalian dua sinusoida berfrekuensi integer berbeda selalu nol.</li>
    <li>Keuntungan menolak harmonisa ke-2 (arus inrush trafo), ke-3, ke-5, dan ke-7 pada pengukuran 50 Hz.</li>
    <li>Penurunan kemampuan penolakan harmonisa bila frekuensi sistem menyimpang jauh dari 50 Hz.</li>
    <li>Pemanfaatan ekstraksi harmonisa ke-2 (k = 2) secara khusus untuk blokir inrush trafo (second harmonic restraint).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Harmonic Rejection, Ortogonalitas, Second Harmonic Restraint, Inrush Current.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada DFT komponen ke-k, frekuensi harmonisa ke-h (h ≠ k, keduanya integer < N/2) menghasilkan respons nol selama satu siklus penuh tepat berisi N sampel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada arus inrush trafo, jika hasil DFT orde fundamental (50 Hz) menunjukkan I_1 = 200 A dan DFT orde ke-2 (100 Hz) menunjukkan I_2 = 50 A, maka rasio harmonisa ke-2 adalah (50 / 200) × 100% = 25% (melampaui ambang tipikal 15–20% sehingga relai diferensial memblokir trip). <strong>Latihan:</strong> Hitung rasio harmonisa ke-2 (%) bila I_1 = 160 A dan I_2 = 28 A.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup desain filter aktif daya untuk eliminasi harmonisa jaringan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pemisahan arus gangguan vs inrush pada Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan Half-Cycle DFT untuk proteksi trafo yang justru tidak mampu menolak harmonisa genap (seperti harmonisa ke-2).</p>
  </details>

  <details>
  <summary><h3>C. Half-Cycle DFT: Kecepatan vs Kerentanan terhadap DC Offset</h3></summary>
  <p><strong>Catatan:</strong> Analisis kompromi penggunaan jendela setengah siklus (10 ms) untuk pemutusan gangguan super cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan keuntungan waktu tanggap Half-Cycle DFT terhadap kelemahan terhadap harmonisa genap dan DC offset (Sumber: Phadke & Thorp, 2008).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengurangan jendela data menjadi N/2 sampel (10 sampel pada 1 kHz / 50 Hz → 10 ms).</li>
    <li>Keunggulan pada aplikasi proteksi hubung singkat sangat tinggi (instantaneous high-set).</li>
    <li>Kelemahan: tidak menolak harmonisa genap (ke-2, ke-4) dan sangat sensitif terhadap peluruhan DC.</li>
    <li>Praktik gabungan: Half-Cycle untuk 50 super cepat dan Full-Cycle untuk 51/21/87 presisi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Half-Cycle DFT, Trade-Off Kecepatan, Harmonisa Genap, High-Set 50.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada N = 20 sampel/siklus, Full-Cycle DFT butuh 20 ms untuk pengisian penuh jendela baru, sedangkan Half-Cycle DFT hanya butuh 10 ms.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Bila terjadi gangguan instan besar tepat pada t = 0 ms, jendela Half-Cycle DFT (10 ms) terisi penuh dua kali lebih cepat daripada Full-Cycle DFT (20 ms), menghemat waktu deteksi awal sebesar 20 − 10 = 10 ms. <strong>Latihan:</strong> Hitung penghematan waktu pengisian jendela (ms) pada sistem 60 Hz (1 siklus = 16,67 ms) antara Full-Cycle dan Half-Cycle DFT.</p>
  <h4>Batas Cakupan</h4>
  <p>Kompensasi DC offset menggunakan filter mimic dibahas pada Subbab 5.D.</p>
  <h4>Keterkaitan</h4>
  <p>Relevan untuk pengaturan elemen instantaneous di Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengandalkan Half-Cycle DFT tanpa filter penghapus DC pada relai jarak (21) yang rawan mengalami overreach.</p>
  </details>

  <details>
  <summary><h3>D. Dampak Decaying DC Offset dan Metode Filter Penghapus DC</h3></summary>
  <p><strong>Catatan:</strong> Komponen arus searah eksponensial saat awal gangguan dan cara menekannya (Mimic Filter / Cosine Filter).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan penyebab overreach akibat DC offset dan cara kerja filter mimic atau algoritma cosine (Sumber: Phadke & Thorp, 2008; IEC 60255-121).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Timbulnya komponen DC i_dc(t) = I_0 · e^(−t/τ) tergantung sudut penyalaan gangguan dan rasio X/R saluran.</li>
    <li>Rasio X/R tinggi (gardu induk dekat pembangkit) menghasilkan konstanta waktu peluruhan τ yang panjang.</li>
    <li>Kesalahan overshoot pada magnitudo fasor DFT penuh akibat komponen DC yang meluruh tidak konstan.</li>
    <li>Mitigasi populer: filter mimic digital, modified DFT, atau pengurangan rata-rata dua jendela.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Decaying DC Offset, Konstanta Waktu (τ = L/R), Rasio X/R, Overreach.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Konstanta waktu peluruhan DC pada frekuensi nominal f_0 = 50 Hz: τ = (X/R) / (2π f_0).</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Sebuah penyulang dengan rasio X/R = 10 pada sistem 50 Hz memiliki konstanta waktu peluruhan DC sebesar τ = 10 / (2 × 3,1416 × 50) ≈ 0,0318 s (31,8 ms). Setelah 1 siklus (20 ms), komponen DC masih tersisa e^(−20/31,8) ≈ 53,3%. <strong>Latihan:</strong> Hitung τ (ms) dan persentase sisa DC pada t = 20 ms untuk saluran dengan rasio X/R = 15 pada 50 Hz.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik desain inti CT anti-saturasi TPX/TPY.</p>
  <h4>Keterkaitan</h4>
  <p>Memengaruhi akurasi estimasi impedansi pada Subbab 6.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan komponen DC meluruh pada penyulang ber-X/R tinggi sehingga elemen instantaneous trip saat gangguan berada di luar zona.</p>
  </details>

  <details>
  <summary><h3>E. Perbandingan Efisiensi Komputasi: DFT Tunggal vs FFT</h3></summary>
  <p><strong>Catatan:</strong> Alasan relai proteksi real-time lebih sering memilih DFT tunggal rekursif dibandingkan Fast Fourier Transform penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung kompleksitas operasi perkalian antara DFT satu harmonisa dan FFT lengkap (Sumber: Phadke & Thorp, 2008).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>DFT hanya menghitung komponen yang benar-benar diperlukan (mis. fundamental k = 1 dan harmonisa ke-2 k = 2).</li>
    <li>FFT (Radix-2) mensyaratkan jumlah sampel pangkat dua (mis. 16, 32, 64) dan menghitung semua bin spektrum.</li>
    <li>Kompleksitas komputasi: DFT 1 bin = O(N) (atau O(1) rekursif), sedangkan FFT = O(N log2 N).</li>
    <li>Pemanfaatan FFT lebih cocok untuk analisis mutu daya (PQ) luring atau perekaman gangguan pasca-kejadian.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>FFT (Fast Fourier Transform), DFT Rekursif, Kompleksitas O(N), Bin Frekuensi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Perkiraan jumlah operasi kompleks untuk menghitung K komponen frekuensi dari N sampel: DFT langsung ≈ K × N, sedangkan FFT lengkap ≈ (N/2) × log2(N).</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk N = 32 sampel/siklus, bila relai hanya memerlukan fundamental dan harmonisa ke-2 (K = 2), DFT langsung memerlukan ~2 × 32 = 64 operasi kompleks, sedangkan FFT lengkap memerlukan ~(32/2) × log2(32) = 16 × 5 = 80 operasi kompleks. <strong>Latihan:</strong> Bandingkan jumlah operasi kompleks untuk N = 64 sampel jika hanya dibutuhkan K = 2 bin frekuensi.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis wavelet untuk deteksi gelombang berjalan (traveling wave) berada di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi gambaran pemrosesan DSP yang dibahas di Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan FFT penuh setiap datangnya sampel baru untuk sekadar mengekstrak magnitudo 50 Hz sehingga membebani CPU.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Algoritma Estimasi Fasor, Frekuensi, dan Komponen Simetris</h2></summary>
<p><strong>Catatan:</strong> Pemanfaatan fasor hasil DFT untuk menghitung komponen simetris, impedansi gangguan, daya arah, frekuensi, dan ROCOF.</p>

  <details>
  <summary><h3>A. Transformasi Komponen Simetris (Fortescue) secara Digital</h3></summary>
  <p><strong>Catatan:</strong> Ekstraksi arus urutan positif (I_1), negatif (I_2), dan nol (I_0) dari tiga fasor fasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung besaran komponen simetris secara numerik untuk proteksi gangguan tidak seimbang (Sumber: IEC 60255-1; Phadke & Thorp, 2008).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Operator rotasi fasa a = 1∠120° = −0,5 + j0,866 dan a² = 1∠240°.</li>
    <li>Perhitungan I_0 = (I_a + I_b + I_c) / 3 untuk mendeteksi gangguan tanah residu.</li>
    <li>Peran komponen urutan negatif (I_2) sebagai indikator sensitif gangguan fasa-fasa dan putus fasa.</li>
    <li>Deteksi ketidakseimbangan akibat beban tidak merata vs gangguan jaringan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Komponen Simetris, I_1 (Urutan Positif), I_2 (Urutan Negatif), I_0 (Urutan Nol), Operator a.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus matriks Fortescue: I_0 = (I_a + I_b + I_c)/3; I_1 = (I_a + a·I_b + a²·I_c)/3; I_2 = (I_a + a²·I_b + a·I_c)/3.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada sistem 3-fasa seimbang I_a = 10∠0°, I_b = 10∠−120°, I_c = 10∠120°, maka I_0 = 0 A, I_2 = 0 A, dan I_1 = 10∠0° A. Jika terjadi putus fasa sehingga I_a = 0 A sementara I_b = 10∠−120° dan I_c = 10∠120°, maka I_0 = (−10)/3 = −3,33 A (magnitudo 3,33 A). <strong>Latihan:</strong> Hitung magnitudo I_0 (A) jika hanya fasa a yang berarus I_a = 12∠0° A (gangguan 1 fasa ke tanah ideal).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup analisis gangguan serentak multikategori pada jaringan transmisi panjang.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi masukan langsung untuk elemen proteksi urutan negatif (46) dan tanah (50N/51N) pada Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar urutan terminal fasa B dan C tanpa memperbarui konfigurasi relai sehingga I_1 dan I_2 tertukar.</p>
  </details>

  <details>
  <summary><h3>B. Perhitungan Daya Aktif, Reaktif, dan Sudut Arah Gangguan</h3></summary>
  <p><strong>Catatan:</strong> Algoritma perhitungan daya kompleks S = V·I* dan penentuan arah gangguan (forward/reverse) pada relai directional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan apakah gangguan berada di depan (forward) atau di belakang (reverse) relai berdasarkan sudut fasor (Sumber: IEC 60255-151:2009; IEEE/ANSI C37.2).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perkalian konjugat fasor tegangan dan arus untuk memperoleh daya aktif P dan reaktif Q.</li>
    <li>Konsep tegangan polarisasi (memori tegangan) saat terjadi gangguan 3-fasa dekat busbar (V ≈ 0).</li>
    <li>Sudut karakteristik relai (RCA / MTA) untuk mendefinisikan daerah trip directional.</li>
    <li>Penerapan elemen arah pada proteksi 67 (DOCR) dan 67N (DEF).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Daya Kompleks (S = P + jQ), RCA (Relay Characteristic Angle), Tegangan Memori, Elemen 67.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Daya aktif dan reaktif 1-fasa dari fasor RMS: P = V·I·cos(θ_v − θ_i); Q = V·I·sin(θ_v − θ_i).</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Fasor tegangan sekunder V = 57,7∠0° V dan arus I = 4,0∠−60° A menghasilkan daya aktif P = 57,7 × 4 × cos(60°) = 115,4 W dan daya reaktif Q = 57,7 × 4 × sin(60°) ≈ 199,9 VAR (arah forward induktif). <strong>Latihan:</strong> Hitung P (W) dan Q (VAR) bila V = 60∠0° V dan I = 5,0∠−30° A.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas integrasi kWh transaksi energi kelas 0,2S.</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan oleh blok fungsi 67/67N di Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan verifikasi polaritas CT/PT saat komisioning sehingga relai arah bekerja terbalik (trip pada gangguan reverse).</p>
  </details>

  <details>
  <summary><h3>C. Estimasi Impedansi Gangguan untuk Relai Jarak (Distance 21)</h3></summary>
  <p><strong>Catatan:</strong> Perhitungan rasio kompleks Z = V / I untuk mengukur jarak elektrik ke lokasi gangguan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan rumus loop impedansi fasa-fasa dan fasa-tanah beserta faktor kompensasi arus tanah k_0 (Sumber: IEC 60255-121; Phadke & Thorp, 2008).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Loop fasa-fasa: Z_pp = (V_a − V_b) / (I_a − I_b) untuk gangguan antar fasa.</li>
    <li>Loop fasa-tanah: Z_ag = V_a / (I_a + k_0 · 3I_0) menggunakan faktor kompensasi urutan nol k_0.</li>
    <li>Representasi karakteristik zona Mho dan Quadrilateral pada bidang R-X digital.</li>
    <li>Pengaruh resistansi busur gangguan terhadap pergeseran titik impedansi terukur.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Impedansi Loop (Z), Faktor k_0, Karakteristik Mho/Quad, Bidang R-X.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus faktor kompensasi urutan nol saluran: k_0 = (Z_0 − Z_1) / (3 × Z_1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Jika saluran transmisi memiliki Z_1 = 0,4 Ω/km dan Z_0 = 1,2 Ω/km (sudut sama untuk penyederhanaan), maka faktor kompensasi arus tanah adalah k_0 = (1,2 − 0,4) / (3 × 0,4) = 0,8 / 1,2 ≈ 0,667. <strong>Latihan:</strong> Hitung nilai k_0 bila Z_1 = 0,3 Ω/km dan Z_0 = 1,05 Ω/km (sudut sama).</p>
  <h4>Batas Cakupan</h4>
  <p>Koordinasi skema teleproteksi PUTT/POTT lanjutan tidak diuraikan penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Sangat bergantung pada akurasi filter DC offset di Subbab 5.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan nilai Z_0/Z_1 yang salah ke parameter k_0 sehingga relai jarak mengalami underreach atau overreach pada gangguan tanah.</p>
  </details>

  <details>
  <summary><h3>D. Estimasi Frekuensi dan Laju Perubahan Frekuensi (ROCOF / 81R)</h3></summary>
  <p><strong>Catatan:</strong> Pengukuran laju putaran sudut fasor θ(t) untuk proteksi frekuensi kurang/lebih dan deteksi islanding.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung frekuensi sesaat dan nilai ROCOF (df/dt) dari selisih sudut fasor berurutan (Sumber: IEC 60255-1; IEEE/ANSI C37.2).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Prinsip pengukuran frekuensi f = f_0 + (1 / 2π) · (dθ/dt) dari pergeseran sudut fasor DFT.</li>
    <li>Penggunaan pemulusan (averaging) beberapa siklus agar tidak salah ukur akibat lonjakan sudut transien.</li>
    <li>Peran ROCOF (81R) mendeteksi kehilangan jaringan utama (loss of mains) pada pembangkit tersebar.</li>
    <li>Penguncian (blocking) fungsi frekuensi saat tegangan masukan terlalu rendah (< 0,2–0,5 V_n).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>ROCOF (df/dt, Hz/s), Pergeseran Sudut (dθ/dt), Proteksi 81U/81O/81R.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pendekatan ROCOF rata-rata antara dua pengukuran frekuensi f_1 dan f_2 berselang Δt detik: ROCOF = (f_2 − f_1) / Δt.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Saat terjadi defisit daya besar, frekuensi jaringan turun dari 50,00 Hz menjadi 49,40 Hz dalam waktu 0,50 detik. Laju perubahan frekuensinya adalah ROCOF = (49,40 − 50,00) / 0,50 = −1,20 Hz/s. <strong>Latihan:</strong> Hitung nilai ROCOF (Hz/s) jika frekuensi turun dari 50,00 Hz ke 49,10 Hz dalam waktu 0,75 detik.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas skema Under-Frequency Load Shedding (UFLS) sistem interkoneksi nasional.</p>
  <h4>Keterkaitan</h4>
  <p>Berpasangan dengan mekanisme frequency tracking pada Subbab 3.F.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyetel ambang ROCOF terlalu sensitif tanpa tunda waktu sehingga gangguan transien lokal memicu trip palsu.</p>
  </details>

  <details>
  <summary><h3>E. Kompensasi Pergeseran Sudut dan Normalisasi Arus Diferensial (87)</h3></summary>
  <p><strong>Catatan:</strong> Penyelarasan magnitudo dan kelompok vektor trafo secara perangkat lunak tanpa trafo bantu interposing.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung faktor koreksi rasio dan kompensasi vektor Yd11/Dyn5 di dalam relai diferensial digital (Sumber: IEC 60255-1; IEEE/ANSI C37.2).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Keunggulan relai numerik melakukan kompensasi grup vektor secara matriks perangkat lunak.</li>
    <li>Pengurangan komponen arus urutan nol (zero-sequence elimination) pada sisi belitan bintang bertanah.</li>
    <li>Perhitungan arus diferensial I_diff = |I_1 + I_2| dan arus penahan (bias/restraint) I_bias.</li>
    <li>Kombinasi kurva persentase slope ganda dengan blokir harmonisa ke-2 (inrush) dan ke-5 (overexcitation).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>I_diff, I_bias (Restraint), Kompensasi Vektor Matriks, Slope Karakteristik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pendekatan arus diferensial dan penahan standar: I_diff = |I_HV + I_LV|; I_bias = (|I_HV| + |I_LV|) / 2 (dalam pu).</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Saat terjadi gangguan eksternal dengan sedikit ketidakcocokan CT, arus terkompensasi terbaca I_HV = 4,00 pu dan I_LV = −3,80 pu. Maka I_diff = |4,00 − 3,80| = 0,20 pu dan I_bias = (4,00 + 3,80) / 2 = 3,90 pu (rasio 5,1%, di bawah slope 25% sehingga relai tetap stabil tidak trip). <strong>Latihan:</strong> Hitung I_diff (pu) dan I_bias (pu) untuk gangguan internal dengan I_HV = 3,20 pu dan I_LV = 1,80 pu.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup proteksi diferensial busbar terdistribusi skala besar.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan ekstraksi harmonisa ke-2 dari Subbab 5.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambahkan trafo interposing luar padahal relai numerik sudah dikonfigurasi kompensasi vektor otomatis sehingga terjadi koreksi ganda.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Logika Proteksi Digital, Kurva Waktu-Arus, dan Nomor Fungsi IEEE C37.2</h2></summary>
<p><strong>Catatan:</strong> Implementasi persamaan kurva waktu-arus invers standar IEC/IEEE, timer digital, dan pengkodean fungsi proteksi baku.</p>

  <details>
  <summary><h3>A. Pemetaan Nomor Fungsi Proteksi IEEE/ANSI C37.2</h3></summary>
  <p><strong>Catatan:</strong> Kode numerik baku yang menghubungkan dokumen diagram satu garis (SLD) dengan fungsi di dalam relai digital.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi fungsi proteksi utama berdasarkan nomor standar IEEE/ANSI C37.2 dan padanan Logical Node IEC 61850 (Sumber: IEEE/ANSI C37.2; IEC 61850-7-4:2010+AMD1:2020).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kode arus lebih: 50 (Instantaneous OC), 51 (Time OC), 50N/51N (Ground/Neutral OC).</li>
    <li>Kode arah & jarak: 67/67N (Directional OC), 21 (Distance), 87 (Differential).</li>
    <li>Kode tegangan & frekuensi: 27 (Undervoltage), 59 (Overvoltage), 81 (Frequency), 86 (Lockout).</li>
    <li>Kode pengawasan pemutus: 50BF (Breaker Failure), 79 (Auto-Reclose), 25 (Synchrocheck).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>IEEE C37.2, 50/51, 67, 21, 87, 50BF, 79, 86, Padanan PTOC/PIOC/PDIS/PDIF.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pola pemetaan praktis ke IEC 61850: 50 → PIOC, 51 → PTOC, 21 → PDIS, 87 → PDIF, 27 → PTUV, 59 → PTOV, 81 → PTUF/PTOF.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Jika satu panel penyulang mengaktifkan fungsi 50, 51, 50N, 51N, 67, 79, dan 50BF, maka terdapat 7 fungsi proteksi IEEE C37.2 berbeda yang berjalan paralel pada satu IED tunggal. <strong>Latihan:</strong> Sebutkan padanan Logical Node IEC 61850 untuk kode 50, 51, 21, dan 87.</p>
  <h4>Batas Cakupan</h4>
  <p>Daftar seluruh kode pembantu pembangkitan skala besar tidak dicantumkan semua.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi bahasa bersama antara Bab 11 (IEC 61850) dan Bab 16 (PSL).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira kode 51N dan 50G adalah identik tanpa memeriksa apakah sinyal berasal dari CT residu atau perhitungan internal.</p>
  </details>

  <details>
  <summary><h3>B. Persamaan Kurva Waktu-Arus Invers IEC 60255-151 (SI, VI, EI)</h3></summary>
  <p><strong>Catatan:</strong> Implementasi digital persamaan matematis waktu kerja relai arus lebih invers berdasarkan kelipatan arus M = I/I_set.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung waktu trip relai arus lebih menggunakan rumus baku IEC Standard Inverse, Very Inverse, dan Extremely Inverse (Sumber: IEC 60255-151:2009).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus umum: t = TMS × [k / ((I / I_set)^α − 1)].</li>
    <li>Konstanta kurva IEC Standard Inverse (SI): k = 0,14; α = 0,02.</li>
    <li>Konstanta kurva IEC Very Inverse (VI): k = 13,5; α = 1,0.</li>
    <li>Konstanta kurva IEC Extremely Inverse (EI): k = 80,0; α = 2,0.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>TMS (Time Multiplier Setting), SI, VI, EI, Kelipatan Arus (M = I/I_set).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus waktu trip IEC Standard Inverse (SI): t = TMS × [0,14 / (M^0,02 − 1)], berlaku untuk M > 1,0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Relai disetel kurva IEC SI dengan TMS = 0,20 dan I_set = 200 A. Pada arus gangguan I = 1.000 A (M = 5,0), nilai M^0,02 = 5^0,02 ≈ 1,0327, sehingga waktu trip t = 0,20 × [0,14 / 0,0327] ≈ 0,856 s. <strong>Latihan:</strong> Hitung waktu trip (s) pada kurva IEC VI (k = 13,5, α = 1) untuk TMS = 0,20 dan kelipatan arus M = 5,0.</p>
  <h4>Batas Cakupan</h4>
  <p>Kurva IEEE/ANSI U1–U5 disinggung perbandingannya saja tanpa perhitungan seluruh variasi.</p>
  <h4>Keterkaitan</h4>
  <p>Menentukan waktu tanggap terhadap latensi DFT di Subbab 3.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai konstanta kurva SI pada perhitungan koordinasi relai yang ternyata disetel kurva VI di lapangan.</p>
  </details>

  <details>
  <summary><h3>C. Mekanisme Diskrit Integrasi Akumulator dan Reset Timer</h3></summary>
  <p><strong>Catatan:</strong> Cara relai digital menghitung waktu tunda saat arus gangguan berubah-ubah selama kejadian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan prinsip accumulator/integrator digital untuk kurva invers dan perilaku reset instan vs emulasi piringan (Sumber: IEC 60255-151:2009).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penjumlahan diskrit ΔA = Δt / t(I_n) setiap siklus hingga akumulator mencapai nilai 1,0 (trip).</li>
    <li>Keunggulan menangani arus gangguan yang naik-turun selama periode gangguan.</li>
    <li>Perbedaan reset instan (reset time ≈ 0 ms) vs reset emulasi elektromekanis (decayed reset).</li>
    <li>Batas ambang drop-off ratio (umumnya 95% dari I_set pada relai digital).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Akumulator Digital, Drop-Off Ratio, Disk Emulation Reset, Instantaneous Reset.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kondisi trip tercapai ketika Σ [Δt / t(I_k)] ≥ 1,0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Jika arus gangguan berubah: selama 0,20 s bekerja pada level yang memberi t(I) = 1,0 s (kontribusi 0,20), lalu naik ke level t(I) = 0,5 s. Sisa fraksi akumulator yang dibutuhkan adalah 1,0 − 0,20 = 0,80, sehingga sisa waktu hingga trip adalah 0,80 × 0,5 = 0,40 s (total waktu 0,60 s). <strong>Latihan:</strong> Hitung sisa waktu hingga trip jika 0,25 s pertama berkontribusi 0,25 lalu arus naik ke level t(I) = 0,40 s.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kurva termal overload motor (49) secara rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Memengaruhi uji waktu trip saat komisioning di Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyetel reset time terlalu lambat pada sistem dengan recloser cepat sehingga akumulator belum pulih saat gangguan kedua datang.</p>
  </details>

  <details>
  <summary><h3>D. Blok Logika Boolean, Gerbang AND/OR, dan Latching (Flip-Flop)</h3></summary>
  <p><strong>Catatan:</strong> Penyusunan skema interlocking dan tripping logis di dalam mesin pemroses logika relai numerik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merancang kombinasi logika Boolean dasar untuk memblokir trip atau mengaktifkan alarm pengaman (Sumber: IEC 60255-1; IEC 61850-7-4:2010+AMD1:2020).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggunaan gerbang AND, OR, NOT, dan RS Flip-Flop untuk pengunci lockout (86).</li>
    <li>Penerapan timer pickup (t_on) dan timer dropout (t_off) untuk stabilitas sinyal.</li>
    <li>Contoh praktis: logika pemblokiran relai 51 oleh sinyal gagal sekering VT (VTFF).</li>
    <li>Dokumentasi diagram logika agar mudah dibaca saat investigasi gangguan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Gerbang AND/OR/NOT, RS Flip-Flop, On-Delay/Off-Delay Timer, VTFF.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan logika contoh Trip Berbasis Izin: TRIP = (START_51) AND (NOT BLOCK_VTFF) AND (CB_CLOSED).</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada gerbang AND 3-masukan (A, B, C), dari total 2³ = 8 kombinasi biner, hanya 1 kombinasi (A=1, B=1, C=1) yang menghasilkan keluaran Trip = 1 (probabilitas acak 12,5%, meningkatkan security dari trip palsu akibat gangguan satu sinyal saja). <strong>Latihan:</strong> Tentukan jumlah kombinasi masukan yang menghasilkan keluaran 1 pada gerbang OR 3-masukan (A OR B OR C).</p>
  <h4>Batas Cakupan</h4>
  <p>Pemrograman Programmable Scheme Logic (PSL) tingkat lanjut dibahas pada Bab 16.</p>
  <h4>Keterkaitan</h4>
  <p>Menerima sinyal GOOSE dari IED lain sebagai masukan logika pada Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Merancang sinyal lockout (86) tanpa jalur reset yang terotorisasi atau terlupakan saat gangguan selesai.</p>
  </details>

  <details>
  <summary><h3>E. Elemen Proteksi Breaker Failure (50BF) dan Auto-Reclose (79)</h3></summary>
  <p><strong>Catatan:</strong> Koordinasi otomatis di dalam relai digital apabila pemutus gagal membuka atau gangguan bersifat sementara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung urutan waktu tunda t_BF1/t_BF2 pada 50BF serta dead time pada auto-reclose 79 (Sumber: IEEE/ANSI C37.2; IEC 60255-151:2009).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Deteksi gagal buka CB melalui kombinasi perintah trip aktif + arus masih mengalir di atas ambang 50BF.</li>
    <li>Tahap 1 (re-trip koil cadangan) dan tahap 2 (trip semua CB busbar sekitar).</li>
    <li>Siklus auto-reclose 1-shot atau multi-shot dengan reclaim time untuk mengunci setelah gangguan permanen.</li>
    <li>Pemblokiran otomatis 79 saat terjadi penutupan manual ke gangguan (SOTF).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>50BF (Breaker Failure), Re-Trip, Dead Time, Reclaim Time, SOTF.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Batas waktu setelan t_BF2: t_BF2 ≥ t_buka_CB_maks + t_reset_50BF + margin_aman.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Jika waktu buka maksimum CB adalah 60 ms, waktu reset detektor arus 50BF adalah 20 ms, dan margin aman 40 ms, maka setelan timer tahap 2 breaker failure (t_BF2) minimum adalah 60 + 20 + 40 = 120 ms. <strong>Latihan:</strong> Hitung t_BF2 minimum (ms) jika waktu buka CB 80 ms, reset 25 ms, dan margin aman 45 ms.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup mekanisme hidrolik/pegas fisik Circuit Breaker.</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung dengan distribusi sinyal trip GOOSE antar bay pada Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyetel t_BF2 lebih pendek daripada waktu buka normal CB sehingga memicu trip busbar massal saat gangguan normal.</p>
  </details>

  <details>
  <summary><h3>F. Penanganan Deteksi Switch-Onto-Fault (SOTF) dan Cold Load Pickup</h3></summary>
  <p><strong>Catatan:</strong> Adaptasi sementara ambang arus atau waktu trip saat penyulang baru dinyalakan kembali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan perbedaan kebutuhan percepatan trip SOTF dan penahanan sementara Cold Load Pickup (Sumber: IEC 60255-151:2009).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fenomena lonjakan arus beban dingin (CLPU) setelah pemadaman lama (motor & kompresor serentak).</li>
    <li>Penggunaan timer aktif singkat (mis. 1–10 detik) untuk menaikkan setelan sementara I_set selama CLPU.</li>
    <li>Logika SOTF yang mengaktifkan trip instan ketika CB ditutup ke kondisi grounding/hubung singkat tertinggal.</li>
    <li>Pengembalian otomatis ke setelan normal setelah durasi transien berakhir.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>CLPU (Cold Load Pickup), SOTF (Switch-Onto-Fault), Multiplier Sementara.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Setelan sementara CLPU: I_set_CLPU = k_CLPU × I_set_normal (tipikal k_CLPU = 1,5–2,0 selama beberapa detik).</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Penyulang dengan setelan normal I_set = 200 A mengalami arus lonjakan beban dingin 320 A selama 3 detik. Dengan pengali CLPU k = 1,8 selama 5 detik, ambang sementara menjadi 1,8 × 200 = 360 A sehingga relai tidak salah trip (margin +40 A). <strong>Latihan:</strong> Hitung ambang sementara (A) jika I_set normal = 250 A dan pengali CLPU k = 1,6.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas koordinasi pelebur primer FCO di jaringan luar.</p>
  <h4>Keterkaitan</h4>
  <p>Dikelola sebagai bagian dari parameter grup setelan pada Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan fungsi CLPU aktif terlalu lama (puluhan menit) sehingga relai tidak peka terhadap gangguan nyata.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Arsitektur Perangkat Lunak Real-Time, Watchdog, dan Self-Diagnostics</h2></summary>
<p><strong>Catatan:</strong> Sistem operasi waktu nyata (RTOS) di dalam relai numerik serta mekanisme pengawasan diri berkelanjutan untuk mencegah kegagalan diam.</p>

  <details>
  <summary><h3>A. Sistem Operasi Real-Time (RTOS) dan Determinisme Waktu</h3></summary>
  <p><strong>Catatan:</strong> Pembagian prioritas tugas (task scheduling) agar perhitungan proteksi selalu didahulukan dari tugas komunikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan arsitektur penjadwalan preemptive RTOS di dalam relai numerik (Sumber: IEC 60255-1).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Prioritas tertinggi: akuisisi sampel ADC (interrupt) dan perhitungan proteksi/logika trip.</li>
    <li>Prioritas menengah: perekaman COMTRADE, SOE, dan pengiriman pesan GOOSE.</li>
    <li>Prioritas rendah: layanan web HMI, MMS/SCADA, dan pembacaan log pengguna.</li>
    <li>Jaminan deadline komputasi (hard real-time) tanpa risiko starvation pada tugas proteksi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>RTOS, Preemptive Scheduling, Interrupt Service Routine (ISR), Hard Real-Time.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Syarat bebas kehilangan sampel: total waktu eksekusi tugas proteksi T_exec wajib lebih kecil dari periode pencuplikan T_s (pada 1 kHz, T_exec < 1,0 ms).</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada f_s = 1 kHz (T_s = 1.000 µs), jika ISR ADC membutuhkan 120 µs dan algoritma proteksi membutuhkan 480 µs, utilisasi CPU inti proteksi adalah (120 + 480) / 1.000 = 60% (tersisa headroom 40% atau 400 µs untuk tugas lain). <strong>Latihan:</strong> Hitung persentase utilisasi CPU dan headroom (µs) jika tugas ADC + proteksi membutuhkan 720 µs pada f_s = 1 kHz.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penulisan kernel RTOS dari nol.</p>
  <h4>Keterkaitan</h4>
  <p>Menopang isolasi prosesor DSP dan MCU pada Subbab 2.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggabungkan protokol jaringan berat pada prioritas sama dengan loop proteksi sehingga memicu keterlambatan trip.</p>
  </details>

  <details>
  <summary><h3>B. Mekanisme Watchdog Timer (Perangkat Keras & Perangkat Lunak)</h3></summary>
  <p><strong>Catatan:</strong> Pengawas otomatis yang mendeteksi kondisi hang/macet perangkat lunak dan melakukan restart aman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguraikan cara kerja watchdog timer independen dan aksi fail-safe saat terjadi kegagalan sistem (Sumber: IEC 60255-1).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mekanisme kick/pet watchdog secara periodik oleh task utama yang sehat.</li>
    <li>Pemisahan kontak watchdog (Normally Closed saat mati/fault) sebagai sinyal alarm 'Relay Healthy / Fail'.</li>
    <li>Aksi pemblokiran output trip saat prosesor reboot agar tidak menimbulkan trip palsu.</li>
    <li>Pencatatan alasan reset (watchdog timeout, brownout, stack overflow) dalam log diagnostik.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Watchdog Timer (WDT), Fail-Safe Contact, Relay Healthy Alarm, Brownout Reset.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Batas timeout watchdog T_wdt selalu ditetapkan lebih besar dari siklus task utama terpanjang (mis. T_wdt = 3–10 × T_cycle) namun cukup cepat untuk memberi alarm.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Jika loop pemantauan internal relai memberi sinyal kick ke watchdog setiap 20 ms, dan timeout watchdog disetel 100 ms, maka kegagalan eksekusi akan terdeteksi setelah 100 / 20 = 5 siklus berturut-turut tanpa kick. <strong>Latihan:</strong> Hitung jumlah siklus terlewat sebelum timeout jika perioda kick 15 ms dan timeout 90 ms.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup sirkuit reset eksternal PLC industri umum.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi komponen inti sistem pemantauan keandalan pada Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan kontak alarm watchdog 'Relay Fail' yang tidak disambungkan ke panel annunciator/SCADA gardu induk.</p>
  </details>

  <details>
  <summary><h3>C. Uji Integritas Memori (CRC, Checksum, ECC) dan Bus Data</h3></summary>
  <p><strong>Catatan:</strong> Deteksi otomatis kerusakan bit (bit-flip) pada memori firmware, setelan proteksi, dan RAM kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan perbedaan pemeriksaan CRC pada Flash/EEPROM dan koreksi error ECC pada RAM (Sumber: IEC 60255-1).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan Cyclic Redundancy Check (CRC-32) terhadap firmware dan file setelan saat boot maupun berkala.</li>
    <li>Penggunaan memori RAM ber-ECC (Single-Error Correction, Double-Error Detection).</li>
    <li>Aksi protektif: jika setelan korup, relai segera memblokir proteksi dan mengaktifkan alarm kritis.</li>
    <li>Perlindungan data akibat radiasi kosmik ringan atau gangguan elektromagnetik gardu.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>CRC-32, Checksum, ECC RAM (SECDED), Bit-Flip.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Probabilitas tidak terdeteksinya kesalahan acak pada CRC-32 adalah sekitar 1 / 2^32 ≈ 2,33 × 10^(−10).</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Sebuah file konfigurasi IED berukuran 256 kB dibagi menjadi blok pemeriksaan CRC 4 kB; total blok memori yang diverifikasi berkala adalah 256 / 4 = 64 blok memori. <strong>Latihan:</strong> Hitung jumlah blok yang harus diperiksa bila memori konfigurasi berukuran 512 kB dengan ukuran blok 8 kB.</p>
  <h4>Batas Cakupan</h4>
  <p>Detail polinomial matematika CRC-32 tidak diturunkan panjang.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga konsistensi berkas setelan pada Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Mematikan peringatan checksum error atau membiarkan relai terus beroperasi tanpa investigasi saat muncul alarm 'Memory Fault'.</p>
  </details>

  <details>
  <summary><h3>D. Diagnostik Mandiri Jalur Analog, ADC, dan Tegangan Referensi</h3></summary>
  <p><strong>Catatan:</strong> Pemantauan kontinu keseimbangan offset DC, referensi tegangan internal, dan koherensi sinyal 3-fasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi parameter self-diagnostics jalur analog untuk mendeteksi kerusakan sensor sebelum gangguan nyata (Sumber: IEC 60255-1).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Verifikasi periodik tegangan referensi presisi ADC dan tegangan catu daya internal (±5 V, +3,3 V).</li>
    <li>Deteksi kegagalan sekering VT (VT Fuse Failure / 60) menggunakan selisih urutan nol/negatif tegangan vs arus.</li>
    <li>Pengawasan rangkaian CT terbuka (CT Supervision / CTS) berdasarkan arus urutan nol tanpa tegangan urutan nol.</li>
    <li>Pengecekan batas drift nol (zero-offset) pengkondisi sinyal analog.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>VTFF (VT Fuse Failure), CTS (CT Supervision), Drift Nol, Self-Diagnostics.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ambang toleransi umum tegangan rail catu internal: ±5% dari nominal (mis. 5,0 V dijaga pada rentang 4,75–5,25 V).</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Bila relai memeriksa tegangan internal nominal +3,30 V dengan toleransi ±5%, batas bawah dan atas sehat adalah 3,30 × 0,95 = 3,135 V hingga 3,30 × 1,05 = 3,465 V. Pembacaan 3,05 V akan memicu alarm 'Internal Power Rail Fault'. <strong>Latihan:</strong> Hitung rentang sehat (±5%) untuk tegangan rail internal nominal +5,00 V.</p>
  <h4>Batas Cakupan</h4>
  <p>Uji fisik kalibrasi sekunder eksternal diuraikan pada Bab 17.</p>
  <h4>Keterkaitan</h4>
  <p>Menentukan jadwal pemeliharaan berbasis kondisi (CBM) pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira alarm VTFF berasal dari relai rusak padahal sebenarnya MCB sekunder VT di panel luar sedang trip.</p>
  </details>

  <details>
  <summary><h3>E. Pengawasan Rangkaian Trip (TCS) dan Pelaporan Alarm Self-Test</h3></summary>
  <p><strong>Catatan:</strong> Deteksi putusnya koil trip CB, kabel longgar, atau hilangnya suplai DC koil sebelum saat dibutuhkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan prinsip arus uji mikro pada Trip Circuit Supervision (TCS) dan klasifikasi alarm diagnostik (Sumber: IEC 60255-1; IEEE/ANSI C37.2).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengaliran arus pengawasan sangat kecil (< 5 mA) melewati koil trip CB tanpa membuat koil aktif.</li>
    <li>Kemampuan memantau kesehatan koil trip baik saat CB posisi tertutup maupun terbuka.</li>
    <li>Klasifikasi tingkat alarm: Minor (perlu jadwalkan cek, proteksi tetap aktif) vs Major/Fatal (proteksi terblokir).</li>
    <li>Integrasi status alarm self-diagnostics ke SCADA/HMI melalui titik data MMS/GOOSE.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>TCS (Trip Circuit Supervision), Arus Uji Mikro, Alarm Minor vs Major.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada rangkaian TCS dengan suplai 110 VDC dan resistor pembatas 22 kΩ, arus pengawasan kontinu: I_tcs ≈ V_DC / R_total.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Bila sistem baterai 110 VDC melewati resistor pembatas TCS 22 kΩ dan tahanan koil trip 22 Ω (total ≈ 22.022 Ω), arus pengawasannya adalah 110 / 22.022 ≈ 4,995 mA (jauh di bawah arus pickup koil ~5 A sehingga CB aman tidak trip). <strong>Latihan:</strong> Hitung arus pengawasan TCS (mA) jika suplai 48 VDC menggunakan resistor pembatas 12 kΩ (abaikan resistansi koil kecil).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemasangan kontak bantu mekanis CB di ruang switchyard.</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung langsung dengan sistem keamanan operasi pada Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menonaktifkan sinyal TCS ketika melakukan pengujian sehingga kabel trip yang terputus setelah komisioning tidak pernah terdeteksi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Redundansi, Keandalan Perangkat Keras, dan Ketersediaan Relai Numerik</h2></summary>
<p><strong>Catatan:</strong> Kuantifikasi keandalan perangkat elektronik (MTBF, MTTF, MTTR), arsitektur Main 1 & Main 2, serta perhitungan availability sistem proteksi.</p>

  <details>
  <summary><h3>A. Parameter Keandalan: MTBF, MTTR, Laju Kegagalan (λ), dan Availability</h3></summary>
  <p><strong>Catatan:</strong> Ukuran matematis seberapa sering relai numerik mengalami kerusakan dan seberapa cepat pemulihannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung ketersediaan (availability) dan laju kegagalan tahunan IED berdasarkan nilai MTBF dan MTTR (Sumber: IEC 60255-1; IEEE Std 493).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi MTBF (Mean Time Between Failures) dan MTTR (Mean Time To Repair/Replace).</li>
    <li>Laju kegagalan konstan λ = 1 / MTBF dalam masa umur pakai berguna (bathtub curve).</li>
    <li>Rumus ketersediaan tunak (steady-state availability): A = MTBF / (MTBF + MTTR).</li>
    <li>Pengaruh ketersediaan suku cadang (hot/cold spare) dalam memangkas nilai MTTR.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>MTBF, MTTR, λ (Failure Rate), Availability (A), Unavailability (U = 1 − A).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus availability dan waktu henti tahunan rata-rata: A = MTBF / (MTBF + MTTR); Downtime/tahun = (1 − A) × 8.760 jam.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Sebuah relai numerik memiliki MTBF = 100.000 jam dan MTTR = 8 jam (karena ada suku cadang siap pasang). Availability-nya adalah 100.000 / 100.008 ≈ 0,99992 (99,992%), setara downtime rata-rata 0,00008 × 8.760 ≈ 0,70 jam/tahun. <strong>Latihan:</strong> Hitung availability (%) dan rata-rata downtime per tahun (jam) jika MTBF = 50.000 jam dan MTTR = 10 jam.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemodelan Weibull degradasi umur komponen kapasitor dibahas ringkas pada Bab 18.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pembenaran investasi redundansi Main 1 & Main 2 pada Subbab 9.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpan stok relai cadangan nol sehingga MTTR melonjak menjadi berminggu-minggu dan availability anjlok.</p>
  </details>

  <details>
  <summary><h3>B. Arsitektur Proteksi Redundan Main 1 dan Main 2</h3></summary>
  <p><strong>Catatan:</strong> Pemisahan fisik penuh antara dua set relai, dua inti CT, dua koil trip CB, dan dua jalur catu daya DC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan prinsip eliminasi titik kegagalan tunggal (single point of failure) pada gardu vital (Sumber: IEC 60255-1; IEEE Std C37.119).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan penuh: Main 1 (inti CT-1, MCB DC-1, Trip Coil 1) vs Main 2 (inti CT-2, MCB DC-2, Trip Coil 2).</li>
    <li>Diversitas vendor atau algoritma berbeda untuk mencegah kegagalan serempak (common-cause failure).</li>
    <li>Perhitungan ketersediaan sistem paralel dua relai independen.</li>
    <li>Perbandingan arsitektur 1-out-of-2 (1oo2) untuk dependability tinggi vs 2-out-of-2 (2oo2) untuk security tinggi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Main 1 / Main 2, Common-Cause Failure (CCF), Sistem Paralel 1oo2, Diversitas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Unavailability sistem paralel 1oo2 independen: U_sistem = U_1 × U_2; Availability A_sistem = 1 − (U_1 × U_2).</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Jika satu relai memiliki unavailability U = 0,001 (availability 99,9%), maka dua relai independen dalam skema paralel 1oo2 memiliki U_sistem = 0,001 × 0,001 = 10^(−6), sehingga availability melonjak menjadi 99,9999%. <strong>Latihan:</strong> Hitung U_sistem dan A_sistem (%) bila dua relai paralel masing-masing memiliki availability 99,5% (U = 0,005).</p>
  <h4>Batas Cakupan</h4>
  <p>Skema voting 2oo3 khusus proteksi reaktor nuklir tidak dibahas.</p>
  <h4>Keterkaitan</h4>
  <p>Selaras dengan redundansi jaringan komunikasi PRP/HSR pada Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang dua relai Main 1 dan Main 2 yang mahal tetapi keduanya disuplai dari satu MCB baterai DC yang sama.</p>
  </details>

  <details>
  <summary><h3>C. Dampak Self-Diagnostics terhadap Pengurangan Probabilitas Kegagalan Diam</h3></summary>
  <p><strong>Catatan:</strong> Bagaimana deteksi mandiri otomatis mengubah kegagalan tersembunyi (hidden failure) menjadi kegagalan terdeteksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengukur penurunan risiko hidden failure ketika interval inspeksi manual diganti self-diagnostics kontinu (Sumber: IEC 60255-1).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Relai elektromekanis hanya diketahui rusak saat diuji tahunan (rata-rata hidden time = T_uji / 2).</li>
    <li>Relai numerik dengan self-diagnostics mendeteksi ~80–90% kerusakan dalam hitungan detik.</li>
    <li>Penurunan drastis rata-rata waktu tidak siap operasi (Mean Down Time / MDT).</li>
    <li>Implikasi perpanjangan interval pengujian injeksi sekunder tanpa mengorbankan keamanan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hidden Failure, MDT (Mean Down Time), Test Interval (T_i), Coverage Diagnostik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pendekatan rata-rata waktu tidak terdeteksi tanpa self-diagnostics: MDT_manual ≈ T_i / 2; dengan diagnostik otomatis ber-coverage c: MDT_eff ≈ c·MTTR + (1−c)·(T_i/2).</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada interval uji manual T_i = 8.760 jam (1 tahun), MDT tanpa diagnostik adalah 4.380 jam. Dengan self-diagnostics coverage c = 0,85 dan MTTR = 8 jam, MDT efektif turun menjadi 0,85 × 8 + 0,15 × 4.380 = 6,8 + 657 = 663,8 jam (turun 84,8%). <strong>Latihan:</strong> Hitung MDT efektif (jam) bila coverage c = 0,90, MTTR = 10 jam, dan T_i = 8.760 jam.</p>
  <h4>Batas Cakupan</h4>
  <p>Rincian strategi pemeliharaan CBM dibahas pada Bab 18.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi analisis mekanisme self-diagnostics pada Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira coverage self-diagnostics adalah 100% sehingga menghapus sama sekali pengujian fungsional kontak trip.</p>
  </details>

  <details>
  <summary><h3>D. Pengelolaan Suhu Panel dan Umur Kapasitor Elektrolit (Hukum Arrhenius)</h3></summary>
  <p><strong>Catatan:</strong> Pengaruh suhu lingkungan di dalam panel gardu terhadap laju penuaan komponen elektronik IED.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung estimasi penurunan umur komponen elektronik relai ketika suhu internal panel naik (Sumber: IEC 60255-1).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan praktis Arrhenius: setiap kenaikan suhu 10 °C memangkas umur kapasitor elektrolit menjadi separuhnya.</li>
    <li>Panas internal panel akibat kepadatan IED, power supply, dan sirkulasi udara yang buruk.</li>
    <li>Penggunaan kipas/ventilasi berfilter atau pendingin ruang panel kontrol gardu induk.</li>
    <li>Pemantauan suhu internal IED yang dibaca melalui fitur self-diagnostics.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hukum Arrhenius, Derating Suhu, Kapasitor Elektrolit, L_10 Life.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pendekatan umur pakai termal komponen elektronik: L_aktual = L_ref × 2^((T_ref − T_aktual) / 10).</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Sebuah kapasitor power supply memiliki umur acuan L_ref = 10 tahun pada suhu kerja T_ref = 40 °C. Jika panel tidak berventilasi sehingga suhunya naik menjadi 60 °C, estimasi umurnya turun menjadi 10 × 2^((40−60)/10) = 10 × 2^(−2) = 2,5 tahun. <strong>Latihan:</strong> Hitung estimasi umur (tahun) jika suhu internal panel berhasil dijaga pada 50 °C dengan L_ref = 10 tahun di 40 °C.</p>
  <h4>Batas Cakupan</h4>
  <p>Desain sistem HVAC gedung kontrol gardu induk tidak dirinci penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Dipantau dalam daftar periksa pemeliharaan pada Subbab 18.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menumpuk relai numerik rapat dalam panel tertutup tanpa lubang ventilasi di ruang gardu bersuhu panas.</p>
  </details>

  <details>
  <summary><h3>E. Redundansi Catu Daya Bantu (Dual Power Supply & Diode Auctioneering)</h3></summary>
  <p><strong>Catatan:</strong> Menjamin IED tetap aktif walaupun salah satu modul catu daya atau bus baterai DC padam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan konsep pasokan DC ganda dengan diode OR-ing untuk menjaga kontinuitas operasi IED kritis (Sumber: IEEE Std C37.119; IEC 60255-1).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konfigurasi dual-battery / dual-DC feeder melalui dioda pemisah (auctioneering diode).</li>
    <li>Arsitektur IED dengan dua modul power supply hot-swappable yang saling membackup.</li>
    <li>Pengawasan alarm tegangan hilang pada masing-masing sumber DC secara independen.</li>
    <li>Pencegahan arus balik antar dua sistem baterai yang berbeda tegangan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Diode Auctioneering, Hot-Swappable PSU, Dual DC Bus, Arus Balik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika dua sumber DC memiliki tegangan V_1 = 112 V dan V_2 = 110 V dengan jatuh tegangan dioda V_d = 0,7 V, sumber tertinggi (V_1) akan menyuplai beban pada tegangan 112 − 0,7 = 111,3 V.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Dua feeder DC 110 V masuk ke diode OR-ing dengan V_d = 0,8 V. Pada arus beban IED 0,5 A, rugi daya panas pada dioda aktif adalah P = 0,8 × 0,5 = 0,40 W. <strong>Latihan:</strong> Hitung tegangan keluaran bus DC dan rugi daya dioda (W) bila V_1 = 49 V, V_2 = 48 V, V_d = 0,7 V, dan arus beban 0,8 A.</p>
  <h4>Batas Cakupan</h4>
  <p>Desain kapasitas Ah bank baterai gardu induk tidak dibahas mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah hilangnya tegangan bantu yang dibahas pada Subbab 2.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan alarm hilangnya salah satu sumber DC cadangan sehingga sistem beroperasi tanpa redundansi hingga sumber utama ikut mati.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Perekaman Gangguan (DFR), Sequence of Events (SOE), dan Format COMTRADE</h2></summary>
<p><strong>Catatan:</strong> Mekanisme perekaman gelombang gangguan (oscillography), pencatatan urutan kejadian beresolusi milidetik, dan standar pertukaran data COMTRADE.</p>

  <details>
  <summary><h3>A. Prinsip Perekaman Gangguan (Digital Fault Recorder / Oscillography)</h3></summary>
  <p><strong>Catatan:</strong> Mekanisme buffer melingkar (circular buffer) untuk menyimpan gelombang sebelum, saat, dan sesudah gangguan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung kebutuhan memori penyimpanan untuk durasi pra-gangguan, gangguan, dan pasca-gangguan (Sumber: IEEE/IEC C37.111-2013).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggunaan circular buffer RAM yang terus menimpa data lama hingga pemicu (trigger) terjadi.</li>
    <li>Pembagian durasi jendela: pre-fault (mis. 0,2 s), fault (1,0 s), dan post-fault (0,5 s).</li>
    <li>Pemicu perekaman: sinyal trip, pickup arus/tegangan lebih, atau perintah manual.</li>
    <li>Rekaman mencakup kanal analog (arus/tegangan) sekaligus kanal digital (status biner/trip).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Circular Buffer, Pre-Fault, Post-Fault, Trigger, Oscillography.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kebutuhan memori 1 rekaman mentah (byte): M = f_s × T_total × (N_analog × B_analog + ⌈N_digital/8⌉).</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Rekaman pada f_s = 1.000 Hz selama total T = 2,0 s dengan 8 kanal analog (2 byte/sampel = 16-bit) dan 16 kanal digital (2 byte/sampel) membutuhkan memori sebesar 1.000 × 2,0 × (16 + 2) = 36.000 byte (≈ 35,2 kB). <strong>Latihan:</strong> Hitung kebutuhan memori (byte) untuk durasi 3,0 s, f_s = 2.000 Hz, 8 kanal analog (2 byte), dan 16 kanal digital (2 byte).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas unit Stand-Alone DFR khusus gardu induk ekstra tinggi.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi bahan utama investigasi trip gangguan pada Subbab 10.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menetapkan durasi pre-fault nol milidetik sehingga kondisi beban normal tepat sebelum gangguan tidak terekam.</p>
  </details>

  <details>
  <summary><h3>B. Sequence of Events (SOE) dan Resolusi Stempel Waktu 1 ms</h3></summary>
  <p><strong>Catatan:</strong> Pencatatan kronologis perubahan status biner dengan stempel waktu presisi untuk rekonstruksi kejadian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami pentingnya resolusi waktu ≤ 1 ms dan sinkronisasi jam antar IED pada log SOE (Sumber: IEC 61850-5; IEEE/IEC C37.111-2013).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi resolusi waktu SOE (umumnya 1 ms) untuk mengurutkan mana sinyal yang terjadi lebih dulu.</li>
    <li>Risiko kebingungan urutan kejadian jika dua IED di gardu memiliki selisih jam beberapa ratus ms.</li>
    <li>Penggunaan buffer melingkar non-volatil berkapasitas ratusan hingga ribuan baris kejadian.</li>
    <li>Penerapan filter chatter/debouncing agar kontak bergetar tidak membanjiri memori SOE.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>SOE (Sequence of Events), Timestamp, Debouncing, Event Flooding.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi waktu urut dua kejadian: Δt = t_event2 − t_event1; urutan hanya valid jika selisih sinkronisasi jam antar IED jauh lebih kecil dari Δt.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Relai A mencatat trip pada 10:15:02.120 dan relai B mencatat penerimaan GOOSE pada 10:15:02.124. Jika kedua jam tersinkronisasi ±0,1 ms, selisih latensi komunikasi nyata adalah 124 − 120 = 4,0 ms (±0,2 ms). <strong>Latihan:</strong> Tentukan apakah urutan kejadian dapat dipercaya jika Δt = 4 ms tetapi selisih jam antar dua IED tidak tersinkronisasi sebesar ±25 ms.</p>
  <h4>Batas Cakupan</h4>
  <p>Metode protokol sinkronisasi waktu diuraikan rinci pada Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Berpasangan dengan log diagnostik self-test pada Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganalisis urutan trip lintas gardu tanpa memeriksa status sinkronisasi GPS/PTP pada masing-masing IED.</p>
  </details>

  <details>
  <summary><h3>C. Struktur Berkas Standar COMTRADE (IEEE C37.111 / IEC 60255-24)</h3></summary>
  <p><strong>Catatan:</strong> Pengenalan struktur empat berkas terpisah (.cfg, .dat, .hdr, .inf) dan berkas tunggal (.cff) edisi 2013.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi peran setiap ekstensi berkas dalam paket data COMTRADE edisi 1999 dan 2013 (Sumber: IEEE/IEC C37.111-2013).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Berkas konfigurasi (.cfg): nama stasiun, jumlah kanal analog/digital, faktor skala, dan laju cuplik.</li>
    <li>Berkas data (.dat): deretan nilai sampel berstempel waktu (format ASCII, BINARY 16-bit, BINARY32, atau FLOAT32).</li>
    <li>Berkas informasi tambahan opsional: .hdr (teks bebas) dan .inf (metadata tambahan).</li>
    <li>Format berkas gabungan tunggal (.cff) yang diperkenalkan pada IEEE C37.111-2013 / IEC 60255-24 Ed. 2.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>COMTRADE, .cfg, .dat, .hdr, .inf, .cff, BINARY32/FLOAT32.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Perbedaan ukuran file: format ASCII mudah dibaca teks namun berukuran jauh lebih besar dibanding format BINARY 16-bit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Satu rekaman memiliki 1.000 sampel baris teks ASCII rata-rata 60 byte/baris (total 60.000 byte), sedangkan format BINARY 16-bit untuk 8 analog + 16 digital + indeks + timestamp (26 byte/baris) hanya 26.000 byte. Penghematan ruang simpan adalah (60.000 − 26.000) / 60.000 × 100% ≈ 56,7%. <strong>Latihan:</strong> Hitung ukuran file (byte) dan penghematan (%) untuk 2.000 sampel bila ASCII rata-rata 64 byte/baris dan BINARY 24 byte/baris.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas fitur perangkat lunak penampil gelombang pihak ketiga spesifik.</p>
  <h4>Keterkaitan</h4>
  <p>Berkaitan langsung dengan kuantisasi data di Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalin hanya berkas .dat tanpa berkas .cfg sehingga rekaman gangguan sama sekali tidak dapat dibuka atau diskalakan.</p>
  </details>

  <details>
  <summary><h3>D. Interpretasi Faktor Skala Analog (a·x + b) pada Berkas .cfg</h3></summary>
  <p><strong>Catatan:</strong> Rumus konversi angka mentah di dalam berkas .dat menjadi besaran fisik primer atau sekunder sebenarnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung nilai arus/tegangan fisik sebenarnya dari data mentah COMTRADE menggunakan koefisien a dan b (Sumber: IEEE/IEC C37.111-2013).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur baris kanal analog pada berkas .cfg: indeks, nama, fasa, satuan, pengali a, offset b, skew.</li>
    <li>Persamaan rekonstruksi fisik: y = a × x + b (dengan x adalah angka mentah di berkas .dat).</li>
    <li>Penandaan apakah nilai terskala sebagai besaran Primer (P) atau Sekunder (S).</li>
    <li>Peran nilai skew untuk mengoreksi jeda pencuplikan antar kanal pada perangkat lama.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Multiplier (a), Offset (b), Indikator P/S, Nilai Mentah (x).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus rekonstruksi nilai fisik: y_fisik = (a × x_mentah) + b.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada berkas .cfg kanal arus fasa R tercantum multiplier a = 0,0125 A/count dan offset b = −0,5 A. Jika nilai mentah pada .dat adalah x = +4.000 count, maka arus aktualnya adalah y = (0,0125 × 4.000) − 0,5 = 49,5 A. <strong>Latihan:</strong> Hitung arus aktual (A) jika a = 0,02 A/count, b = +0,1 A, dan x = +2.500 count.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penulisan parser biner tingkat rendah dari nol.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan konsep faktor penskalaan yang dikenalkan pada Subbab 4.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan tanda P/S pada berkas .cfg sehingga menganggap nilai arus primer sebagai arus sekunder.</p>
  </details>

  <details>
  <summary><h3>E. Alur Kerja Analisis Pasca-Gangguan Menggunakan COMTRADE & SOE</h3></summary>
  <p><strong>Catatan:</strong> Langkah terstruktur membaca rekaman gangguan untuk membuktikan kinerja relai dan mendeteksi akar masalah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun prosedur investigasi insiden gangguan berdasarkan gabungan sinyal analog, digital, dan SOE (Sumber: IEEE/IEC C37.111-2013; IEC 60255-1).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah 1: verifikasi jam/stempel waktu dan keselarasan label kanal analog-digital.</li>
    <li>Langkah 2: identifikasi jenis gangguan (1φ-G, 2φ, 3φ), magnitudo puncak, dan adanya DC offset.</li>
    <li>Langkah 3: ukur selisih waktu dari awal gangguan → pickup relai → perintah trip → pemutusan arus CB.</li>
    <li>Langkah 4: simpulkan kinerja (benar, lambat, overreach, gagal trip) dan terbitkan laporan rekomendasi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fault Clearing Time, Pickup Time, Relay Operating Time, CB Clearing Time.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus total waktu pembersihan gangguan: t_clear = t_arus_nol − t_awal_gangguan = t_relai + t_CB.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Dari rekaman COMTRADE, gangguan mulai pada t = 200 ms, relai mengeluarkan perintah trip pada t = 228 ms, dan arus fasa terputus penuh pada t = 288 ms. Maka waktu operasi relai adalah 28 ms, waktu buka CB adalah 60 ms, dan total fault clearing time = 88 ms. <strong>Latihan:</strong> Hitung waktu operasi relai (ms), waktu buka CB (ms), dan total clearing time (ms) jika gangguan mulai 150 ms, trip 182 ms, dan arus putus 240 ms.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemodelan ulang gangguan pada perangkat lunak EMTP berada di luar lingkup buku dasar ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi umpan balik langsung bagi evaluasi koordinasi proteksi di Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung mereset seluruh alarm dan menimpa rekaman gangguan sebelum berkas COMTRADE berhasil diunduh dan diarsipkan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Pengenalan Standar IEC 61850 dan Model Data Berorientasi Objek</h2></summary>
<p><strong>Catatan:</strong> Arsitektur tiga tingkat gardu induk digital, struktur bagian standar IEC 61850, dan hierarki penamaan objek data.</p>

  <details>
  <summary><h3>A. Arsitektur Tiga Tingkat Gardu Induk Digital (Station, Bay, Process)</h3></summary>
  <p><strong>Catatan:</strong> Pemisahan fisik dan logis antara peralatan primer, relai/IED, dan sistem pengawasan gardu induk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguraikan fungsi Station Bus dan Process Bus pada sistem otomasi gardu induk IEC 61850 (Sumber: IEC 61850-5; IEC 61850-7-2:2010+AMD1:2020).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Process Level: Merging Unit (MU), Breaker IED, sensor arus/tegangan di switchyard.</li>
    <li>Bay Level: IED proteksi, Bay Control Unit (BCU), meter digital.</li>
    <li>Station Level: HMI lokal, gateway SCADA, engineering workstation, GPS/PTP Grandmaster.</li>
    <li>Penggantian kabel tembaga sinyal paralel masif dengan jaringan fiber optik.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Station Bus, Process Bus, Merging Unit (MU), BCU, Interoperabilitas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prinsip aliran data vertikal-horizontal: Process ↔ Bay (SV & GOOSE cepat), Bay ↔ Bay (GOOSE), Bay ↔ Station (MMS).</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Jika satu gardu memiliki 10 bay yang masing-masing membutuhkan 30 kabel tembaga sinyal status/trip paralel ke ruang kontrol (300 kabel), penggunaan Process Bus/Station Bus fiber optik redundan (2 kabel per bay = 20 kabel) memangkas jumlah bentangan kabel fisik sebesar (300 − 20) / 300 × 100% ≈ 93,3%. <strong>Latihan:</strong> Hitung penghematan persentase jumlah kabel untuk 8 bay jika 25 kabel tembaga/bay diganti 2 kabel fiber optik/bay.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perencanaan konstruksi sipil saluran kabel gardu induk.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi peta arsitektur bagi layanan MMS/GOOSE/SV di Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggabungkan trafik Process Bus (SV besar) dan Station Bus (web/HMI) pada satu switch Ethernet non-managed tanpa VLAN.</p>
  </details>

  <details>
  <summary><h3>B. Struktur Bagian Utama Seri Standar IEC 61850</h3></summary>
  <p><strong>Catatan:</strong> Peta dokumen inti IEC 61850 bagian 1 hingga 10 termasuk edisi konsolidasi Ed. 2.1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan ruang lingkup masing-masing bagian utama standar IEC 61850 dalam proyek otomasi gardu (Sumber: IEC 61850-7-4:2010+AMD1:2020; IEC 61850-8-1:2011+AMD1:2020).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bagian 5 (Persyaratan Komunikasi) dan Bagian 6 (Bahasa Konfigurasi SCL).</li>
    <li>Bagian 7-1 s.d. 7-4 (Model Data, ACSI, CDC, Logical Nodes) dan 7-6:2024 (BAP).</li>
    <li>Bagian 8-1 (MMS & GOOSE) serta Bagian 9-2 (Sampled Values) dan 9-3 (PTP Profile).</li>
    <li>Bagian 10 (Pengujian Kepatuhan / Conformance Testing).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>ACSI, CDC, SCL, MMS, GOOSE, SV, IEC 61850 Ed. 2.1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi edisi dokumen: gunakan referensi lengkap (mis. IEC 61850-8-1:2011+AMD1:2020 Ed. 2.1) untuk menghindari konflik interoperabilitas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Jika dari 6 IED lintas vendor di satu gardu, 5 mendukung IEC 61850 Ed. 2.1 dan 1 hanya mendukung Ed. 1, rasio keselarasan native proyek adalah (5 / 6) × 100% ≈ 83,3% (perlu evaluasi kompatibilitas mundur SCL). <strong>Latihan:</strong> Hitung persentase keselarasan jika 14 dari 16 IED sudah mendukung Ed. 2.1.</p>
  <h4>Batas Cakupan</h4>
  <p>Bagian aplikasi DER/PLTS (IEC 61850-7-420) hanya disinggung sepintas.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi rujukan lintas bab pada Bab 12 hingga Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap semua perangkat berlabel 'IEC 61850' otomatis plug-and-play tanpa memverifikasi kesamaan edisi dan Basic Application Profile.</p>
  </details>

  <details>
  <summary><h3>C. Hierarki Model Data: Physical Device, LD, LN, DO, dan DA</h3></summary>
  <p><strong>Catatan:</strong> Penamaan objek berstruktur hierarkis yang konsisten lintas merek IED tanpa tabel alamat angka mentah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun path referensi objek data IEC 61850 lengkap dari Physical Device hingga Data Attribute (Sumber: IEC 61850-7-2:2010+AMD1:2020; IEC 61850-7-4:2010+AMD1:2020).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Physical Device (IED): perangkat keras fisik pada panel (mis. IED_F01).</li>
    <li>Logical Device (LD): pengelompokan fungsional (mis. PROT, MEAS, CTRL).</li>
    <li>Logical Node (LN): fungsi atomik baku 4 huruf (mis. PTOC1, XCBR1, MMXU1).</li>
    <li>Data Object (DO) dan Data Attribute (DA): nilai aktual (stVal, mag.f), kualitas (q), dan stempel waktu (t).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>LD (Logical Device), LN (Logical Node), DO (Data Object), DA (Data Attribute), FC (Functional Constraint).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Format path referensi standar: IEDName/LDName/LNPrefix+Class+Inst.DOName.DAName (contoh: F01_REL/PROT/PTOC1.Op.general).</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Path `BAY1/PROT/PTOC1.Str.general` memiliki tepat 5 tingkat hierarki penamaan: (1) IED `BAY1`, (2) LD `PROT`, (3) LN `PTOC1`, (4) DO `Str`, dan (5) DA `general`. <strong>Latihan:</strong> Uraikan kelima tingkat hierarki dari path `BAY2/CTRL/XCBR1.Pos.stVal`.</p>
  <h4>Batas Cakupan</h4>
  <p>Aturan ekstensi nama privat vendor (namespace) tidak diuraikan mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan langsung saat memetakan sinyal di berkas SCL pada Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah nama Logical Node standar atau mencampur huruf besar-kecil secara sembarangan yang merusak pemetaan SCD.</p>
  </details>

  <details>
  <summary><h3>D. Kelas Logical Node Kunci untuk Proteksi, Pengukuran, dan Kontrol</h3></summary>
  <p><strong>Catatan:</strong> Arti huruf awalan kelas Logical Node pada IEC 61850-7-4 (P, X, M, C, G, L).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi fungsi teknis Logical Node baku dari huruf pertama namanya (Sumber: IEC 61850-7-4:2010+AMD1:2020).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Awalan P (Proteksi): PTOC (51), PIOC (50), PDIS (21), PDIF (87), RBRF (50BF).</li>
    <li>Awalan X (Switchgear): XCBR (Circuit Breaker), XSWI (Disconnector/Earthing Switch).</li>
    <li>Awalan M (Pengukuran): MMXU (Arus/Tegangan/Daya), MSQI (Komponen Simetris).</li>
    <li>Awalan C (Kontrol): CSWI (Switch Controller), CILO (Interlocking).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>PTOC, PIOC, XCBR, XSWI, MMXU, CSWI, CILO, LLN0, LPHD.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap Logical Device wajib memuat dua LN sistem: `LLN0` (data umum LD) dan `LPHD` (identitas perangkat fisik/kesehatan IED).</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Satu Logical Device `PROT` pada relai penyulang yang memuat `LLN0`, `LPHD`, `PTOC1`, `PIOC1`, `PTOV1`, dan `RBRF1` memiliki total 6 Logical Node di dalamnya (2 LN sistem + 4 LN proteksi). <strong>Latihan:</strong> Tentukan total jumlah Logical Node pada LD `CTRL` yang memuat `LLN0`, `LPHD`, `CSWI1`, `CILO1`, `XCBR1`, dan `XSWI1`.</p>
  <h4>Batas Cakupan</h4>
  <p>LN khusus hidro/angin/baterai berada di luar cakupan buku proteksi ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambungkan kode IEEE C37.2 pada Subbab 7.A dengan nama digital IEC 61850.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memeriksa LN `LLN0` dan `LPHD` ketika melacak alarm mode simulasi atau kesehatan perangkat.</p>
  </details>

  <details>
  <summary><h3>E. Kualitas Data (Quality q) dan Penanda Validitas/Simulasi</h3></summary>
  <p><strong>Catatan:</strong> Metadata penting pada setiap nilai IEC 61850 untuk membedakan data nyata, invalid, test, dan substitusi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguraikan struktur bit Quality (q) dan implikasinya terhadap keputusan proteksi serta tampilan HMI (Sumber: IEC 61850-7-3:2010+AMD1:2020).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga nilai utama validity: Good (00), Invalid (01), Questionable (11).</li>
    <li>Bendera bit tambahan: test, operatorBlocked, substituted, dan detailQual (overflow, oldData, failure).</li>
    <li>Peran mode perilaku `Mod`/`Beh` (On, Blocked, Test, Test/Blocked, Off) saat komisioning.</li>
    <li>Perlindungan agar sinyal GOOSE berstatus `simulation` tidak memicu trip nyata saat operasi normal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Quality (q), Validity (Good/Invalid), Beh (Behavior), Simulation Flag.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan keamanan penerima: IED proteksi wajib menolak nilai `Invalid` atau mengaktifkan mode fail-safe alarm apabila sumber SV/GOOSE kehilangan validitas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Jika dari 20 sinyal pengukuran yang masuk ke HMI terdapat 18 sinyal berstatus `Good` dan 2 sinyal berstatus `Invalid`, persentase ketersediaan data valid saat ini adalah (18 / 20) × 100% = 90%. <strong>Latihan:</strong> Hitung persentase data valid jika 45 dari 50 sinyal berstatus `Good`.</p>
  <h4>Batas Cakupan</h4>
  <p>Rincian pengkodean bit ASN.1/BER tidak diuraikan level byte.</p>
  <h4>Keterkaitan</h4>
  <p>Krits saat pengujian isolasi sinyal pada Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan `Mod` IED berada pada posisi `Test` setelah komisioning selesai sehingga perintah trip tidak benar-benar membuka CB.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Layanan Komunikasi IEC 61850: MMS, GOOSE, dan Sampled Values (SV)</h2></summary>
<p><strong>Catatan:</strong> Tiga protokol komunikasi inti IEC 61850 untuk pengawasan vertikal (MMS), pesan proteksi cepat horizontal (GOOSE), dan arus/tegangan digital (SV).</p>

  <details>
  <summary><h3>A. Pemetaan MMS (Manufacturing Message Specification) untuk Station Bus</h3></summary>
  <p><strong>Catatan:</strong> Komunikasi client-server berbasis TCP/IP antara IED dan sistem SCADA/HMI gardu induk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan peran MMS dalam pelaporan data (Buffered/Unbuffered Reporting) dan perintah kontrol jarak jauh (Sumber: IEC 61850-8-1:2011+AMD1:2020).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Layanan MMS berjalan di atas TCP port 102 (atau TLS port 3782 bila diamankan IEC 62351-4).</li>
    <li>Perbedaan Unbuffered Report Control Block (URCB) untuk nilai analog berubah vs Buffered RCB (BRCB) untuk kejadian kritis/SOE.</li>
    <li>Model kontrol Select-Before-Operate (SBO) demi mencegah salah operasi CB dari ruang kontrol.</li>
    <li>Kesesuaian latensi MMS (100–1.000 ms) untuk HMI/SCADA, bukan untuk trip proteksi cepat.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>MMS, TCP/IP, BRCB (Buffered Report), URCB, SBO (Select-Before-Operate).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prinsip pemilihan RCB: gunakan BRCB untuk semua sinyal status, alarm, dan trip (buffer tidak hilang saat koneksi putus sesaat), dan URCB untuk besaran analog kontinu (I, V, P, Q).</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Jika satu BRCB memiliki buffer 200 kejadian dan terjadi gangguan yang menghasilkan 12 kejadian per detik saat link SCADA terputus selama 10 detik, buffer baru terisi 12 × 10 = 120 kejadian (60% penuh, masih aman tanpa data hilang). <strong>Latihan:</strong> Hitung berapa detik durasi putus link maksimum sebelum buffer BRCB 250 kejadian penuh jika laju kejadian 10 kejadian/detik.</p>
  <h4>Batas Cakupan</h4>
  <p>Konfigurasi gateway konversi MMS ke IEC 60870-5-104 dibahas ringkas pada Subbab 16.E.</p>
  <h4>Keterkaitan</h4>
  <p>Diamankan oleh TLS pada IEC 62351-4 di Subbab 15.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai URCB untuk sinyal trip dan alarm penting sehingga kejadian hilang ketika komputer HMI restart.</p>
  </details>

  <details>
  <summary><h3>B. GOOSE (Generic Object Oriented Substation Event) dan Mekanisme Multicast</h3></summary>
  <p><strong>Catatan:</strong> Protokol layer-2 Ethernet super cepat tanpa TCP/IP untuk sinyal trip, interlocking, dan breaker failure.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami arsitektur publish-subscribe, waktu transfer kurang dari 3 ms, dan skema retransmisi eksponensial GOOSE (Sumber: IEC 61850-8-1:2011+AMD1:2020).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemetaan langsung ke frame Ethernet Layer-2 (EtherType 0x88B8) melewati lapisan TCP/IP agar latensi minimal.</li>
    <li>Penggunaan alamat MAC multicast (01:0C:CD:01:xx:xx) dan VLAN priority tagging (IEEE 802.1Q/p).</li>
    <li>Skema retransmisi cepat saat ada perubahan data (T_0 = 1–4 ms) yang melambat bertahap hingga heartbeat T_max (1.000 ms).</li>
    <li>Batas waktu transfer kelas P1/P2/P3 menurut IEC 61850-5 (trip proteksi ≤ 3 ms).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>GOOSE, EtherType 0x88B8, Multicast, T_min / T_max, VLAN Priority (PCP).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Total waktu transfer GOOSE antar IED = t_encode_pub + t_switch + t_decode_sub (target kelas proteksi ≤ 3 ms).</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Saat terjadi perubahan status trip, IED publisher memancarkan ulang pesan GOOSE dengan pola interval 2 ms, 4 ms, 8 ms, 16 ms, 32 ms, hingga mencapai heartbeat. Lima paket pertama dikirim seluruhnya dalam 2 + 4 + 8 + 16 + 32 = 62 ms untuk menjamin keandalan tanpa mekanisme ACK TCP. <strong>Latihan:</strong> Hitung total waktu pengiriman (ms) untuk 4 interval awal dengan pola 1 ms, 2 ms, 4 ms, dan 8 ms.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengujian perangkat pengirim/penerima GOOSE pihak ketiga berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Dikonfigurasi melalui blok GoCB pada berkas SCL di Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan semua multicast GOOSE mengalir bebas ke seluruh port switch tanpa filter VLAN/MAC (multicast storm).</p>
  </details>

  <details>
  <summary><h3>C. Parameter Integritas GOOSE: stNum, sqNum, confRev, dan TimeAllowedToLive</h3></summary>
  <p><strong>Catatan:</strong> Mekanisme di sisi penerima (subscriber) untuk membedakan kejadian baru dari pengulangan heartbeat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan perilaku kenaikan stNum/sqNum dan deteksi putus koneksi lewat TAL (Sumber: IEC 61850-8-1:2011+AMD1:2020).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>`stNum` (State Number): bertambah +1 setiap kali nilai data GOOSE berubah.</li>
    <li>`sqNum` (Sequence Number): kembali ke 0 saat stNum naik, lalu bertambah +1 pada setiap pengulangan heartbeat.</li>
    <li>`confRev` (Configuration Revision): harus cocok persis antara publisher dan subscriber.</li>
    <li>`TimeAllowedToLive` (TAL): batas tunggu maksimum (biasanya 2 × T_next) sebelum subscriber menyatakan link putus.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>stNum, sqNum, confRev, TAL (TimeAllowedToLive), GOOSE Subscriber.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan deteksi kondisi: (stNum naik) → proses kejadian baru; (stNum tetap, sqNum naik) → pengulangan heartbeat; (t > TAL tanpa paket) → alarm 'GOOSE Comms Fail'.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada kondisi stabil heartbeat T_max = 1.000 ms, jika nilai TAL ditetapkan 2 × T_max = 2.000 ms, maka subscriber akan menunggu maksimum 2,0 detik tanpa paket sebelum menyatakan kehilangan komunikasi GOOSE. <strong>Latihan:</strong> Jika sebelum kejadian tercatat stNum = 14 dan sqNum = 88, tentukan nilai stNum dan sqNum tepat saat terjadi 1 perubahan status baru, lalu pada pengulangan heartbeat pertamanya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengamanan kriptografis GOOSE terhadap spoofing dibahas pada Subbab 15.D.</p>
  <h4>Keterkaitan</h4>
  <p>Sangat berguna saat pemecahan masalah komisioning di Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah daftar data di dalam dataset GOOSE tanpa memperbarui nilai `confRev` sehingga subscriber menolak seluruh paket.</p>
  </details>

  <details>
  <summary><h3>D. Sampled Values (SV) pada Process Bus (IEC 61850-9-2LE)</h3></summary>
  <p><strong>Catatan:</strong> Pengiriman sampel gelombang arus dan tegangan digital secara kontinu dari Merging Unit ke IED proteksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung laju paket dan kebutuhan bandwidth jaringan Ethernet untuk aliran SV 80 dan 256 sampel/siklus (Sumber: IEC 61850-9-2; IEC 61869-9).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Profil 9-2LE proteksi: 80 sampel/siklus (4.000 paket/detik pada sistem 50 Hz).</li>
    <li>Profil 9-2LE mutu daya: 256 sampel/siklus (12.800 paket/detik dalam 8 ASDU/paket = 1.600 paket/detik).</li>
    <li>Setiap frame membawa 4 nilai arus (Ia, Ib, Ic, In) + 4 tegangan (Va, Vb, Vc, Vn) beserta atribut kualitas.</li>
    <li>Ketergantungan mutlak pada sinkronisasi waktu PTP (≤ 1 µs) agar fasa antar Merging Unit sejajar.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>SV (Sampled Values), EtherType 0x88BA, 80 samp/cycle, ASDU, Merging Unit.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kebutuhan bandwidth satu aliran SV (Mbps): BW = (Laju Paket/s × Ukuran Frame Bit) / 10^6.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Satu aliran SV 80 sampel/siklus pada 50 Hz memancarkan 4.000 frame/detik. Bila ukuran rata-rata satu frame Ethernet adalah 126 byte (1.008 bit, belum termasuk overhead preamble/IFG), bandwidth-nya sekitar 4.000 × 1.008 / 10^6 ≈ 4,03 Mbps (atau ~4,8 Mbps dengan overhead L1 penuh). <strong>Latihan:</strong> Hitung total bandwidth dasar (Mbps) untuk 12 aliran SV identik berkapasitas 4,8 Mbps per aliran.</p>
  <h4>Batas Cakupan</h4>
  <p>Rincian optik sensor arus non-konvensional (NCIT) berada di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Wajib menggunakan sinkronisasi waktu presisi PTP di Subbab 14.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menumpuk puluhan aliran SV pada link 100 Mbps tanpa perencanaan kapasitas dan isolasi VLAN/PRP.</p>
  </details>

  <details>
  <summary><h3>E. Prioritas Trafik Ethernet (QoS / VLAN IEEE 802.1Q/p) dan Sizing Switch</h3></summary>
  <p><strong>Catatan:</strong> Pengaturan antrean prioritas agar paket GOOSE dan SV tidak terhambat oleh trafik MMS atau transfer COMTRADE.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menetapkan tingkat prioritas IEEE 802.1p dan menghitung estimasi latensi antrean switch (Sumber: IEC 61850-8-1:2011+AMD1:2020; IEC 61850-5).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tagging VLAN ID (memisahkan trafik SV, GOOSE, MMS, dan manajemen).</li>
    <li>Skema prioritas PCP 3-bit (0–7): SV/GOOSE umumnya diberi prioritas 4–6 (tertinggi), MMS prioritas 1–2.</li>
    <li>Dampak paket TCP berukuran besar (MTU 1.500 byte) terhadap jitter paket GOOSE pada link 100 Mbps vs 1 Gbps.</li>
    <li>Konfigurasi filter multicast statis agar port IED tidak kewalahan memproses paket yang tidak relevan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>VLAN (IEEE 802.1Q), PCP (802.1p), QoS, Store-and-Forward Latency.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Waktu serialisasi satu frame maksimum MTU 1.518 byte (12.144 bit) pada link kecepatan R: t_ser = 12.144 / R.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada port 100 Mbps (10^8 bit/s), satu frame TCP besar 1.518 byte membutuhkan waktu serialisasi 12.144 / 10^8 ≈ 121,4 µs. Pada port Gigabit (1 Gbps), waktu tersebut turun 10× menjadi hanya 12,1 µs, mengurangi jitter GOOSE secara signifikan. <strong>Latihan:</strong> Hitung waktu serialisasi (µs) untuk satu frame GOOSE berukuran 200 byte (1.600 bit) pada port 100 Mbps.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konfigurasi routing Layer-3 BGP/OSPF antar kota.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjang kinerja deterministik PRP/HSR pada Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur trafik download berkas COMTRADE besar dan aliran SV pada port 100 Mbps tanpa mengaktifkan antrean prioritas QoS.</p>
  </details>

  <details>
  <summary><h3>F. Perbandingan Penggunaan GOOSE, SV, dan MMS dalam Aplikasi Nyata</h3></summary>
  <p><strong>Catatan:</strong> Panduan praktis menentukan protokol mana yang tepat untuk setiap kebutuhan operasional gardu induk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih kombinasi protokol IEC 61850 paling tepat berdasarkan batas latensi dan arah komunikasi (Sumber: IEC 61850-5).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kapan memakai MMS: pembacaan status HMI, pengukuran periodik, transfer COMTRADE, kontrol SBO.</li>
    <li>Kapan memakai GOOSE: sinyal trip proteksi, transfer interlocking CB, inisiasi 50BF, blokir reverse.</li>
    <li>Kapan memakai SV: pengganti kabel sekunder CT/VT antara switchyard dan relai bay.</li>
    <li>Skema hybrid umum di Indonesia: CT/VT konvensional (kabel tembaga) + Station Bus GOOSE & MMS.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Station Bus Hybrid, Digital Substation Penuh, Latensi Maksimum.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Matriks pemilihan berbasis latensi: ≤ 3 ms (GOOSE/SV), 100–1.000 ms (MMS/SCADA).</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk aplikasi interlocking pemutus antar 3 bay dengan batas latensi 10 ms, protokol GOOSE (latensi tipikal 2–3 ms) memberikan margin keamanan minimal 10 − 3 = 7 ms, sedangkan MMS (latensi tipikal 150 ms) melanggar batas sebesar 140 ms. <strong>Latihan:</strong> Tentukan protokol IEC 61850 yang paling tepat untuk: (a) transfer file COMTRADE ke PC engineer, (b) sinyal inisiasi 50BF, (c) aliran arus 4.000 Hz dari Merging Unit.</p>
  <h4>Batas Cakupan</h4>
  <p>Aplikasi Routable GOOSE (R-GOOSE) antar gardu jarak jauh hanya disinggung sekilas.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan pemahaman arsitektur untuk konfigurasi SCL pada Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengirim perintah trip proteksi kritis melalui protokol MMS/TCP yang tidak dirancang untuk batas waktu 3 ms.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Bahasa Konfigurasi Gardu Induk (SCL: ICD, SSD, SCD, CID)</h2></summary>
<p><strong>Catatan:</strong> Standar berkas XML IEC 61850-6 yang menjembatani pertukaran konfigurasi antar perangkat lunak vendor berbeda.</p>

  <details>
  <summary><h3>A. Pengenalan Substation Configuration Language (SCL) Berbasis XML</h3></summary>
  <p><strong>Catatan:</strong> Struktur dokumen XML standar IEC 61850-6 yang mendeskripsikan topologi, jaringan, dan data IED.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan lima bagian utama di dalam dokumen XML SCL (Header, Substation, Communication, IED, DataTypeTemplates) (Sumber: IEC 61850-6).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Format teks terstruktur XML yang dapat dibaca mesin maupun diaudit manusia.</li>
    <li>Bagian `<Header>`: versi dokumen, riwayat revisi, dan ID proyek.</li>
    <li>Bagian `<Substation>` dan `<Communication>`: diagram fungsional serta alamat IP/VLAN/MAC.</li>
    <li>Bagian `<IED>` dan `<DataTypeTemplates>`: kapabilitas Logical Node, dataset, dan tipe data.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>SCL (Substation Configuration Language), XML, DataTypeTemplates, IED Section.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan validasi skema: setiap berkas SCL wajib divalidasi terhadap berkas XSD resmi IEC 61850-6 sebelum diimpor ke tool vendor lain.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Jika satu berkas SCD proyek mencakup 15 IED dengan rata-rata 400 objek sinyal per IED, total objek sinyal terstruktur yang dikelola di satu sumber kebenaran tunggal tersebut mencapai 15 × 400 = 6.000 objek sinyal. <strong>Latihan:</strong> Hitung total objek sinyal terkelola untuk gardu 24 IED dengan rata-rata 350 objek per IED.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengajarkan penulisan sintaks XML XSD secara manual dari baris pertama.</p>
  <h4>Keterkaitan</h4>
  <p>Mengorganisasi seluruh objek data yang diperkenalkan pada Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengedit berkas `.scd` secara manual di text editor tanpa menjalankan validasi skema XSD setelahnya.</p>
  </details>

  <details>
  <summary><h3>B. Perbedaan Berkas ICD, SSD, SCD, CID, IID, dan SED</h3></summary>
  <p><strong>Catatan:</strong> Alur rekayasa rekayasa atas-bawah (top-down) dan bawah-atas (bottom-up) melalui enam ekstensi berkas SCL.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan fungsi spesifik setiap ekstensi berkas SCL beserta pihak yang bertanggung jawab menerbitkannya (Sumber: IEC 61850-6).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>ICD (IED Capability Description): template kemampuan standar IED dari pabrikan.</li>
    <li>SSD (System Specification Description): spesifikasi topologi SLD dan fungsi gardu dari konsultan/pemilik.</li>
    <li>SCD (Substation Configuration Description): berkas induk gabungan seluruh gardu hasil System Integrator.</li>
    <li>CID (Configured IED Description): berkas konfigurasi akhir yang diunduh ke satu IED spesifik.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>ICD, SSD, SCD, CID, IID, SED, System Integrator.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan alur rekayasa standar: ICD + SSD → (System Configurator) → SCD → (IED Configurator) → CID → Unduh ke IED.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk gardu induk berisi 12 IED yang berasal dari 3 vendor berbeda, arsip proyek lengkap memerlukan 3 jenis file ICD (atau 12 instance), 1 file SSD, 1 file induk SCD, dan tepat 12 file CID (satu per perangkat fisik). <strong>Latihan:</strong> Tentukan jumlah minimum file SCD dan CID untuk proyek gardu induk dengan 18 IED.</p>
  <h4>Batas Cakupan</h4>
  <p>Alur pertukaran SED antar gardu induk jarak jauh tidak dijabarkan rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar administrasi arsip konfigurasi pada Bab 16 dan Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpan perubahan pemetaan GOOSE hanya di file CID lokal satu IED tanpa memperbarui file induk SCD gardu.</p>
  </details>

  <details>
  <summary><h3>C. Pembuatan Dataset dan Control Block (GoCB, RCB, SVCB)</h3></summary>
  <p><strong>Catatan:</strong> Pengelompokan data objek ke dalam paket komunikasi yang efisien agar tidak membebani jaringan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun Dataset, GOOSE Control Block (GoCB), dan Report Control Block (RCB) secara tepat (Sumber: IEC 61850-6; IEC 61850-8-1:2011+AMD1:2020).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Prinsip Dataset: kumpulkan hanya sinyal yang benar-benar dibutuhkan pelanggan (subscriber/SCADA).</li>
    <li>Pencegahan dataset GOOSE melebihi ukuran maksimum satu frame Ethernet (1.518 byte).</li>
    <li>Pengaturan nama `datSet`, `goID`, `appID`, `VLAN-ID`, dan `confRev` pada GoCB.</li>
    <li>Penggunaan Data Attribute vs Data Object (FCDA) dalam efisiensi bandwidth.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dataset, FCDA, GoCB, RCB, SVCB, AppID.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Perkiraan kapasitas anggota dataset GOOSE: setiap pasangan nilai boolean + kualitas membutuhkan ~6–10 byte ASN.1; jaga total ukuran frame jauh di bawah 1.500 byte.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Jika satu frame GOOSE memiliki overhead header sekitar 120 byte dan tiap sinyal boolean + kualitas membutuhkan 10 byte, maka dataset berisi 25 sinyal menghasilkan ukuran frame sekitar 120 + (25 × 10) = 370 byte (masih sangat aman di bawah batas MTU 1.500 byte). <strong>Latihan:</strong> Hitung perkiraan ukuran frame GOOSE (byte) untuk dataset berisi 40 sinyal boolean + kualitas.</p>
  <h4>Batas Cakupan</h4>
  <p>Rincian pengkodean biner BER ASN.1 tidak dibahas mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Menentukan isi paket yang dianalisis di Subbab 12.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan ratusan sinyal analog ke dalam satu dataset GOOSE sehingga ukuran paket melampaui MTU Ethernet dan gagal terkirim.</p>
  </details>

  <details>
  <summary><h3>D. Binding Sinyal GOOSE & SV (Inputs / ExtRef) Lintas Vendor</h3></summary>
  <p><strong>Catatan:</strong> Mekanisme berlangganan (subscription) sinyal dari IED publisher ke IED subscriber di dalam berkas SCD.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan konsep elemen `<Inputs>` dan `<ExtRef>` untuk menghubungkan sinyal antar merek IED (Sumber: IEC 61850-6).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pencocokan referensi sumber (`iedName`, `ldInst`, `prefix`, `lnClass`, `doName`, `daName`).</li>
    <li>Pemetaan sinyal eksternal masuk (`ExtRef`) ke variabel internal IED penerima.</li>
    <li>Verifikasi bahwa setiap subscriber memiliki pasangan publisher yang sah dan aktif.</li>
    <li>Dampak perubahan kecil pada nama instance LN publisher terhadap putusnya ikatan subscription.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>ExtRef, Inputs Section, Publisher-Subscriber Binding, SCD Validation.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Daftar periksa binding GOOSE: pastikan alamat MAC multicast, AppID, VLAN-ID, dan nilai `confRev` di subscriber sama persis dengan definisi GoCB di publisher.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Apabila satu Bay Control Unit (BCU) menerima status posisi CB dari 6 bay lain melalui GOOSE (masing-masing 2 atribut: `stVal` dan `q`), maka terdapat 6 × 2 = 12 entri `<ExtRef>` yang wajib terpetakan dan diverifikasi. <strong>Latihan:</strong> Hitung jumlah entri `<ExtRef>` bila satu IED menerima 4 sinyal trip dan masing-masing menyertakan 2 atribut (`general` dan `q`).</p>
  <h4>Batas Cakupan</h4>
  <p>Fitur late binding tingkat lanjut Ed. 2.1 hanya disinggung ringkas.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi objek pemeriksaan utama saat uji fungsional GOOSE pada Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghapus atau mengganti nama IED publisher tanpa memetakan ulang seluruh `<ExtRef>` di sisi subscriber.</p>
  </details>

  <details>
  <summary><h3>E. Validasi Konsistensi SCL, Checksum File, dan Manajemen Revisi</h3></summary>
  <p><strong>Catatan:</strong> Pengendalian mutu berkas SCD/CID agar gardu induk bebas dari konflik alamat IP, AppID, atau MAC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan prosedur pemeriksaan duplikasi pengenal jaringan dan pelacakan versi berkas SCL (Sumber: IEC 61850-6; IEC 61850-10).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan keunikan wajib: alamat IP, nama IED, MAC multicast GOOSE/SV, dan AppID di satu gardu.</li>
    <li>Penggunaan alat validator SCL otomatis untuk mendeteksi error sintaks dan semantik.</li>
    <li>Aturan penomoran versi file SCD (`version`, `revision`) setiap kali dilakukan modifikasi.</li>
    <li>Pengarsipan terpusat berkas SCL induk beserta hash SHA-256 sebagai bukti integritas.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Unique AppID, Unique MAC, SCL Validator, Revision Control, SHA-256.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah alokasi alamat: buat tabel standar penomoran MAC/AppID/VLAN sebelum membangun berkas SCD (mis. GOOSE range 0x0001–0x3FFF, SV range 0x4000–0x7FFF).</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Jika satu gardu menggunakan 20 GOOSE Control Block dengan alokasi AppID berurutan mulai dari `0x0001` hingga `0x0014` (desimal 1–20), maka tidak terjadi benturan pengenal dan masih tersisa 16.383 − 20 = 16.363 ruang AppID untuk ekspansi masa depan. <strong>Latihan:</strong> Hitung rentang desimal yang terpakai jika terdapat 35 GoCB bernomor urut mulai dari 100.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas manajemen repositori Git khusus insinyur perangkat lunak.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga kerapian integrasi proyek hingga tahap pemeliharaan Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan dua IED berbeda menggunakan alamat MAC multicast dan AppID identik sehingga data keduanya saling menimpa.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Sinkronisasi Waktu Presisi: IRIG-B, SNTP, dan PTP (IEEE 1588 / 61850-9-3)</h2></summary>
<p><strong>Catatan:</strong> Metode penyelarasan jam internal IED dari akurasi milidetik (SNTP) hingga sub-mikrodetik (PTP) untuk SOE, COMTRADE, dan Process Bus SV.</p>

  <details>
  <summary><h3>A. Kebutuhan Akurasi Waktu pada Berbagai Fungsi Proteksi</h3></summary>
  <p><strong>Catatan:</strong> Mengelompokkan target toleransi selisih jam dari level pemantauan SCADA hingga Sampled Values.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan kelas akurasi sinkronisasi waktu sesuai standar IEC 61850-5 untuk setiap fungsi IED (Sumber: IEC 61850-5; IEC/IEEE 61850-9-3:2016).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kelas T1 (±1 ms): pencatatan Sequence of Events (SOE) dan perekaman gangguan antar bay.</li>
    <li>Kelas T2 (±100 µs): aplikasi khusus seperti pemantauan sinkronisme fasa tertentu.</li>
    <li>Kelas T4/T5 (±4 µs hingga ±1 µs): Sampled Values (SV) Process Bus dan synchrophasor (PMU).</li>
    <li>Peran sumber referensi utama waktu universal (GNSS/GPS/GLONASS) dan holdover oscillator.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kelas Waktu T1–T5, GNSS/GPS, Holdover, Time Sync Accuracy.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kesalahan sudut fasa akibat kesalahan waktu Δt pada frekuensi 50 Hz: Δθ = 360° × 50 × Δt = 0,018° per µs.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Jika dua Merging Unit pada jaringan 50 Hz memiliki selisih waktu Δt = 1 µs (batas kelas T5), kesalahan sudut fasa yang ditimbulkan hanya 360° × 50 × 10^(−6) = 0,018°. Namun bila selisih mencapai 1 ms (1.000 µs), kesalahan sudut melonjak menjadi 18° (berbahaya bagi proteksi diferensial!). <strong>Latihan:</strong> Hitung kesalahan sudut fasa (derajat) pada sistem 50 Hz jika selisih waktu adalah 100 µs.</p>
  <h4>Batas Cakupan</h4>
  <p>Rincian teknis sistem satelit GNSS tidak diuraikan mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Menjamin keabsahan stempel waktu SOE di Subbab 10.B dan SV di Subbab 12.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan SNTP (akurasi beberapa milidetik) untuk menyinkronkan aliran Sampled Values Process Bus.</p>
  </details>

  <details>
  <summary><h3>B. Protokol Konvensional: IRIG-B dan SNTP/NTP</h3></summary>
  <p><strong>Catatan:</strong> Penerapan kabel koaksial/fiber khusus IRIG-B serta protokol jaringan IP SNTP untuk sinkronisasi Station Bus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan keunggulan dan keterbatasan IRIG-B (modulated/unmodulated) vs SNTP (Sumber: IEC 61850-5; IEEE C37.238-2017).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>IRIG-B unmodulated (TTL/fiber, akurasi < 1–10 µs) vs modulated (AM 1 kHz, akurasi ~1 ms).</li>
    <li>Penggunaan SNTP/NTP melalui Ethernet (akurasi tipikal 1–10 ms tergantung beban switch).</li>
    <li>Kebutuhan kabel distribusi waktu terpisah pada IRIG-B dibanding integrasi satu kabel Ethernet.</li>
    <li>Penanganan zona waktu (UTC vs WIB/WITA/WIT) dan detik kabisat (leap second).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>IRIG-B, SNTP/NTP, UTC, Leap Second, TTL/Fiber.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pemilihan praktis: gunakan SNTP hanya untuk HMI/SOE non-kritis (±1–5 ms); gunakan IRIG-B atau PTP untuk proteksi diferensial/SV.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Jika sebuah jam lokal gardu di Indonesia (WIB = UTC+7) menerima sinyal UTC pukul 03:15:00, maka tampilan waktu lokal pada HMI adalah 03:15:00 + 07:00 = 10:15:00 WIB. <strong>Latihan:</strong> Konversikan stempel waktu UTC 18:45:12 ke waktu lokal WIB (UTC+7) dan WITA (UTC+8).</p>
  <h4>Batas Cakupan</h4>
  <p>Detail format bingkai kode biner IRIG-B per bit tidak dibahas penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi latar perbandingan sebelum transisi ke PTP di Subbab 14.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur rekaman COMTRADE bertanda waktu UTC dengan log SCADA bertanda waktu lokal WIB tanpa penyesuaian selisih 7 jam.</p>
  </details>

  <details>
  <summary><h3>C. Precision Time Protocol (PTP / IEEE 1588) dan Profil IEC/IEEE 61850-9-3</h3></summary>
  <p><strong>Catatan:</strong> Sinkronisasi sub-mikrodetik melalui jaringan Ethernet yang sama dengan trafik data proteksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan mekanisme pertukaran pesan Sync/Delay dan peran switch Transparent/Boundary Clock (Sumber: IEEE 1588-2019; IEC/IEEE 61850-9-3:2016).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arsitektur Grandmaster Clock (GM), Boundary Clock (BC), Transparent Clock (TC), dan Slave Clock.</li>
    <li>Penggunaan stempel waktu perangkat keras (hardware timestamping) dan peer-to-peer path delay.</li>
    <li>Algoritma Best Master Clock (BMCA) untuk failover otomatis ke Grandmaster cadangan.</li>
    <li>Kepatuhan profil daya IEC/IEEE 61850-9-3:2016 (layer-2, target error ≤ 1 µs) dan IEEE C37.238-2017.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>PTP (IEEE 1588), Grandmaster (GM), Transparent Clock (TC), Boundary Clock (BC), BMCA.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus offset jam dasar (asumsi simetris): Offset = [(t_2 − t_1) − (t_4 − t_3)] / 2; Delay jalur = [(t_2 − t_1) + (t_4 − t_3)] / 2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Misalkan stempel waktu PTP (satuan µs): t_1 = 100, t_2 = 108, t_3 = 200, dan t_4 = 196. Maka delay jalur = [(108 − 100) + (196 − 200)] / 2 = (8 − 4) / 2 = 2 µs, dan offset jam slave = [(108 − 100) − (196 − 200)] / 2 = (8 + 4) / 2 = +6 µs (slave lebih cepat 6 µs). <strong>Latihan:</strong> Hitung delay jalur (µs) dan offset (µs) bila t_1 = 50, t_2 = 57, t_3 = 100, t_4 = 99.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup kalibrasi antena GNSS presisi tinggi.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat mutlak beroperasinya Sampled Values di Subbab 12.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang switch Ethernet kantor biasa (tanpa dukungan Transparent/Boundary Clock PTP) pada jalur Process Bus.</p>
  </details>

  <details>
  <summary><h3>D. Perilaku Holdover dan Monitoring Kualitas Waktu (Time Quality)</h3></summary>
  <p><strong>Catatan:</strong> Menjaga kesinambungan operasi saat sinyal satelit GPS terputus sementara akibat gangguan antena atau cuaca.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengevaluasi drift jam internal selama kondisi holdover dan interpretasi status kualitas waktu PTP (Sumber: IEEE C37.238-2017; IEC/IEEE 61850-9-3:2016).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Osilator internal Grandmaster (TCXO, OCXO, hingga Rubidium) menentukan laju drift saat holdover.</li>
    <li>Perubahan status `clockClass` (mis. kelas 6 terkunci GPS → kelas 7 holdover valid → kelas 187 degrade).</li>
    <li>Kebijakan proteksi ketika akurasi waktu melampaui batas aman (mis. blokir atau fallback diferensial/SV).</li>
    <li>Penerapan alarm dini 'Clock Sync Lost' di HMI/SCADA.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Holdover, Drift Osilator (ppm/ppb), clockClass, OCXO.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Perkiraan drift waktu akumulatif pada osilator berstabilitas δ (detik/detik) selama durasi T: Δt_drift = δ × T.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Grandmaster menggunakan osilator OCXO berstabilitas 0,05 ppm (5 × 10^(−8)). Setelah kehilangan GPS selama 1 jam (3.600 detik), potensi drift waktu maksimumnya adalah 5 × 10^(−8) × 3.600 = 180 µs. <strong>Latihan:</strong> Hitung potensi drift maksimum (µs) selama 30 menit (1.800 detik) untuk osilator berstabilitas 0,02 ppm.</p>
  <h4>Batas Cakupan</h4>
  <p>Perbandingan detail rangkaian internal jam atom rubidium berada di luar lingkup buku.</p>
  <h4>Keterkaitan</h4>
  <p>Dipantau dalam rutinitas kesehatan jaringan di Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan satu buah jam Grandmaster tunggal tanpa antena atau unit cadangan untuk seluruh Process Bus gardu induk.</p>
  </details>

  <details>
  <summary><h3>E. Penganggaran Kesalahan (Time Error Budget) pada Jaringan Gardu</h3></summary>
  <p><strong>Catatan:</strong> Distribusi alokasi batas kesalahan waktu 1 µs dari Grandmaster hingga perangkat akhir (Merging Unit/IED).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi apakah jumlah kesalahan switch berlapis masih memenuhi batas profil IEC/IEEE 61850-9-3 (Sumber: IEC/IEEE 61850-9-3:2016).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas total budget profilu 61850-9-3: ≤ 1.000 ns (1 µs) di perangkat terjauh.</li>
    <li>Kontribusi kesalahan tiap hop switch Transparent Clock (tipikal 50–100 ns/hop) dan Grandmaster (±100–250 ns).</li>
    <li>Dampak kedalaman topologi daisy-chain terhadap penumpukan kesalahan sinkronisasi.</li>
    <li>Batas maksimum jumlah hop switch yang diizinkan tanpa Boundary Clock.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Time Error Budget, ns/hop, Hop Count, Topologi Star vs Ring.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Total error maksimum terestimasi: E_total = E_GM + (N_hop × E_switch) + E_slave.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Jika Grandmaster memiliki akurasi ±200 ns, setiap switch TC menyumbang ±60 ns, dan IED slave ±100 ns, maka jaringan dengan 5 hop switch memiliki estimasi error maksimum 200 + (5 × 60) + 100 = 600 ns (≤ 1.000 ns, lulus). <strong>Latihan:</strong> Hitung jumlah maksimum hop switch TC yang diperbolehkan jika E_GM = 250 ns, E_switch = 100 ns, E_slave = 150 ns, dan batas total 1.000 ns.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis delay asimetri kabel serat optik panjang antar kota tidak tercakup.</p>
  <h4>Keterkaitan</h4>
  <p>Selaras dengan desain topologi PRP/HSR pada Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Membangun rantai daisy-chain terlalu panjang (> 15 switch) tanpa menghitung akumulasi kesalahan waktu per hop.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Redundansi Jaringan Ethernet Gardu (PRP/HSR) dan Keamanan Siber IEC 62351</h2></summary>
<p><strong>Catatan:</strong> Protokol pemulihan tanpa jeda (zero-recovery time) untuk jaringan proteksi serta perlindungan keamanan siber gardu induk digital.</p>

  <details>
  <summary><h3>A. Keterbatasan RSTP vs Pemulihan Nol-Milidetik (PRP & HSR)</h3></summary>
  <p><strong>Catatan:</strong> Mengapa waktu pemulihan RSTP puluhan milidetik terlalu lambat bagi aliran SV dan GOOSE proteksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan waktu pemulihan RSTP terhadap mekanisme duplikasi paket PRP/HSR pada IEC 62439-3 (Sumber: IEC 62439-3; IEC 61850-5).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Waktu pemulihan RSTP (Rapid Spanning Tree Protocol) berkisar beberapa ms hingga ratusan ms.</li>
    <li>Persyaratan GOOSE/SV kelas proteksi menuntut recovery time = 0 ms (seamless redundancy).</li>
    <li>Prinsip dasar IEC 62439-3: mengirim dua salinan identik setiap paket melalui dua jalur independen.</li>
    <li>Pembuangan salinan duplikat secara otomatis oleh lapisan jaringan di sisi penerima.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>RSTP, Zero-Recovery Time, Seamless Redundancy, IEC 62439-3, Duplicate Discard.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan penerimaan paket: paket pertama yang tiba diproses seketika; salinan kedua dengan nomor urut identik yang tiba belakangan langsung dibuang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada aliran SV 80 sampel/siklus (1 paket tiap 0,25 ms), kegagalan link RSTP berdurasi 50 ms akan menghilangkan 50 / 0,25 = 200 sampel berturut-turut (10 siklus penuh!). Sebaliknya, pada PRP/HSR kehilangan paket akibat putus 1 link adalah 0 sampel. <strong>Latihan:</strong> Hitung jumlah sampel SV yang hilang jika link putus selama 20 ms pada interval 0,25 ms/paket.</p>
  <h4>Batas Cakupan</h4>
  <p>Detail perancangan chip FPGA kontroler PRP/HSR berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4>
  <p>Menopang kelancaran operasi GOOSE dan SV pada Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan RSTP sebagai satu-satunya mekanisme redundansi pada Process Bus gardu induk digital.</p>
  </details>

  <details>
  <summary><h3>B. Arsitektur Parallel Redundancy Protocol (PRP)</h3></summary>
  <p><strong>Catatan:</strong> Jaringan ganda LAN-A dan LAN-B yang benar-benar terpisah secara fisik untuk keandalan maksimum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguraikan peran DANP, SAN, dan RedBox dalam topologi bintang ganda PRP (Sumber: IEC 62439-3).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>DANP (Doubly Attached Node implementing PRP): terhubung langsung ke LAN-A dan LAN-B.</li>
    <li>SAN (Singly Attached Node): perangkat biasa yang terhubung ke satu LAN atau melalui RedBox.</li>
    <li>Isolasi total: tidak ada hubungan silang kabel antara switch LAN-A dan LAN-B.</li>
    <li>Keuntungan: pemeliharaan firmware switch LAN-A dapat dilakukan tanpa memutus operasi LAN-B.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>PRP, LAN-A / LAN-B, DANP, SAN, RedBox (Redundancy Box).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prinsip evaluasi ketersediaan jaringan: bila satu LAN memiliki availability 99,9% (U = 0,001), dua LAN terpisah paralel PRP memberikan U_net = 0,001² = 10^(−6) (availability 99,9999%).</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Sebuah gardu memiliki 16 IED DANP yang terhubung ganda ke LAN-A dan LAN-B, serta 4 perangkat legacy SAN yang terhubung lewat 2 unit RedBox. Total port aktif yang dibutuhkan untuk koneksi IED/RedBox pada masing-masing LAN adalah 16 + 2 = 18 port. <strong>Latihan:</strong> Hitung jumlah minimum port switch per LAN bila terdapat 20 IED DANP dan 6 SAN yang dibagi ke 2 RedBox.</p>
  <h4>Batas Cakupan</h4>
  <p>Integrasi antar PRP dan HSR menggunakan QuadBox disinggung pada Subbab 15.C.</p>
  <h4>Keterkaitan</h4>
  <p>Sejalan dengan filosofi pemisahan Main 1 dan Main 2 pada Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyambungkan satu kabel patch cord antara LAN-A dan LAN-B yang langsung menghancurkan independensi redundansi PRP.</p>
  </details>

  <details>
  <summary><h3>C. Arsitektur High-availability Seamless Redundancy (HSR)</h3></summary>
  <p><strong>Catatan:</strong> Topologi cincin (ring) tanpa switch eksternal di mana setiap node meneruskan bingkai ke dua arah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan keuntungan hemat kabel/switch HSR beserta batasan kapasitas bandwidth cincin (Sumber: IEC 62439-3).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Setiap node HSR memiliki dua port jaringan dan fungsi forwarding internal.</li>
    <li>Keunggulan: memangkas jumlah switch Ethernet eksternal di ruang bay/panel.</li>
    <li>Kelemahan: semua trafik berputar di seluruh cincin sehingga bandwidth efektif dibagi bersama.</li>
    <li>Penggunaan QuadBox untuk menghubungkan cincin HSR ke backbone jaringan PRP.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>HSR, Ring Topology, DANH, QuadBox, Beban Bandwidth Cincin.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Total trafik efektif di cincin HSR mendekati jumlah seluruh aliran SV/GOOSE yang masuk ke cincin (berlaku dua arah).</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Satu cincin HSR menghubungkan 4 Merging Unit yang masing-masing memancarkan aliran SV 4,8 Mbps. Total beban SV yang harus diteruskan di dalam cincin tersebut minimal 4 × 4,8 = 19,2 Mbps per arah (aman pada link 100 Mbps, namun cepat penuh jika > 10–15 MU). <strong>Latihan:</strong> Hitung total beban SV (Mbps) dalam satu cincin HSR yang memuat 8 Merging Unit masing-masing 4,8 Mbps.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan detail waktu tunda store-and-forward ASIC HSR tidak dijabarkan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga sinkronisasi PTP lintas node cincin pada Subbab 14.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan terlalu banyak Merging Unit ke dalam satu cincin HSR 100 Mbps sehingga antrean paket penuh dan timbul packet drop.</p>
  </details>

  <details>
  <summary><h3>D. Keamanan Siber Protokol Gardu Induk (IEC 62351-4, 62351-6, 62351-8/9)</h3></summary>
  <p><strong>Catatan:</strong> Perlindungan enkripsi TLS, otentikasi pesan, manajemen peran (RBAC), dan pengelolaan kunci kriptografi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami peran bagian-bagian kunci standar IEC 62351 untuk mengamankan MMS, GOOSE, dan SV (Sumber: IEC 62351-4:2018+AMD1:2020; IEC 62351-6:2020; IEC 62351-9:2023).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>IEC 62351-4: pengamanan lalu lintas MMS melalui TLS (port 3782) dan otentikasi sertifikat.</li>
    <li>IEC 62351-6:2020: penambahan MAC/signature untuk otentikasi pesan GOOSE dan SV (menjaga latensi < 3 ms).</li>
    <li>IEC 62351-8: penerapan Role-Based Access Control (RBAC) memisahkan hak operator, engineer, dan auditor.</li>
    <li>IEC 62351-9:2023: manajemen kunci dan distribusi sertifikat digital otomatis pada perangkat gardu.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>IEC 62351, TLS, HMAC/Signature, RBAC, PKI/Certificate.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Catatan keamanan penting: `stNum` dan `sqNum` pada GOOSE biasa hanya mendeteksi perubahan/duplikasi, BUKAN pemeriksaan otentikasi kriptografis terhadap penyerang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Jika batas latensi GOOSE adalah 3,0 ms (3.000 µs) dan overhead kriptografis HMAC menambah waktu komputasi 150 µs di publisher serta 150 µs di subscriber, sementara waktu transmisi jaringan 1.200 µs, total latensi menjadi 150 + 1.200 + 150 = 1.500 µs (masih aman, 50% margin). <strong>Latihan:</strong> Hitung total latensi (µs) jika transmisi jaringan 1.800 µs dan komputasi keamanan total (pub + sub) sebesar 400 µs.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik penetrasi/uji keamanan ofensif jaringan TI.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi tata kelola akses pengguna dan pembaruan firmware pada Bab 16 dan Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai password default pabrikan pada seluruh IED dan membiarkan port Ethernet tidak terpakai dalam keadaan terbuka aktif.</p>
  </details>

  <details>
  <summary><h3>E. Segmentasi Zona, Penguncian Port, dan Standar IEC 62443 / IEEE 1686</h3></summary>
  <p><strong>Catatan:</strong> Praktik terbaik pertahanan berlapis (defense-in-depth) pada sistem otomasi gardu induk modern.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan prinsip isolasi jaringan OT, penguncian port fisik, dan log audit keamanan pada IED (Sumber: IEC 62443; IEEE 1686).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan zona dan conduit antara jaringan proteksi kritis (OT) dan jaringan korporat (IT).</li>
    <li>Penonaktifan port switch dan layanan tidak terpakai (HTTP, Telnet, FTP) serta penguncian port USB.</li>
    <li>Pencatatan log audit keamanan (login berhasil/gagal, perubahan setelan, update firmware) sesuai IEEE 1686.</li>
    <li>Prosedur pemeriksaan media penyimpanan USB bebas malware sebelum dipakai di engineering workstation.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Defense-in-Depth, DMZ, Port Hardening, Audit Log (IEEE 1686), IEC 62443.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Daftar periksa hardening IED minimum: (1) ganti password default, (2) aktifkan RBAC, (3) matikan protokol plaintext (Telnet/HTTP), (4) kunci port tidak terpakai, (5) aktifkan syslog audit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada sebuah switch gardu 24 port, hanya 14 port yang terhubung ke IED/uplink. Mengunci (admin shutdown) sisa port berarti menonaktifkan 24 − 14 = 10 port (41,7% permukaan akses fisik berhasil ditutup). <strong>Latihan:</strong> Hitung jumlah dan persentase port yang harus dinonaktifkan pada switch 16 port yang hanya menggunakan 11 port aktif.</p>
  <h4>Batas Cakupan</h4>
  <p>Kebijakan keamanan siber korporat tingkat perusahaan tidak dibahas.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi bagian wajib dari daftar periksa serah terima komisioning pada Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghubungkan laptop pribadi yang terhubung internet langsung ke switch Station Bus gardu induk.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Manajemen Grup Setelan, Logika Terprogram (PSL), dan Integrasi HMI/SCADA</h2></summary>
<p><strong>Catatan:</strong> Pengelolaan adaptif parameter proteksi melalui Setting Groups, pemrograman skema logika internal (PSL/CFC), dan integrasi ke ruang kontrol.</p>

  <details>
  <summary><h3>A. Arsitektur Multi Setting Groups untuk Operasi Adaptif</h3></summary>
  <p><strong>Catatan:</strong> Peralihan cepat profil setelan proteksi ketika topologi jaringan berubah (normal, paralel, atau pulau).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merancang pemanfaatan Setting Groups (SG1–SG4/SG8) secara aman tanpa perlu mengunduh ulang file konfigurasi (Sumber: IEC 60255-1; IEC 61850-7-4:2010+AMD1:2020).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggunaan SG1 untuk konfigurasi operasi normal dan SG2 saat suplai cadangan/beban transfer.</li>
    <li>Perpindahan grup setelan secara lokal via tombol HMI, input biner, atau perintah jarak jauh MMS/SGCB.</li>
    <li>Pencegahan trip palsu sesaat selama transisi antar grup setelan.</li>
    <li>Pencatatan riwayat perubahan grup aktif di dalam log SOE.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setting Group (SG), SGCB (Setting Group Control Block), Operasi Adaptif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prinsip dokumentasi: setiap grup setelan yang diaktifkan (SG1..SGk) wajib memiliki lembar hitung koordinasi resmi terpisah dan terverifikasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Jika satu penyulang memiliki arus gangguan maksimum 1.200 A pada SG1 (normal) dan 900 A pada SG2 (operasi radial cadangan), dengan rasio sensitivitas minimum 2× arus gangguan terhadap pickup, maka batas atas pickup SG1 = 600 A sedangkan SG2 = 450 A. <strong>Latihan:</strong> Tentukan batas atas pickup (A) untuk SG3 apabila arus gangguan minimumnya turun menjadi 700 A dengan faktor sensitivitas 2×.</p>
  <h4>Batas Cakupan</h4>
  <p>Skema adaptif otomatis berbasis Wide-Area Monitoring System (WAMS) di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi parameter grup setelan CLPU/SOTF pada Subbab 7.F.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengaktifkan SG2 tanpa pernah mengisi atau menguji parameter proteksi di dalam grup cadangan tersebut.</p>
  </details>

  <details>
  <summary><h3>B. Pemrograman Skema Logika Terprogram (PSL / CFC / Function Block)</h3></summary>
  <p><strong>Catatan:</strong> Merangkai blok logika, timer, dan pemetaan I/O menggunakan antarmuka grafis vendor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun aturan penamaan sinyal, urutan eksekusi blok logika, dan dokumentasi PSL yang bersih (Sumber: IEC 60255-1; IEC 61131-3).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemetaan sinyal input biner, bit GOOSE masuk, dan output trip/alarm di dalam diagram blok grafis.</li>
    <li>Penghindaran umpan balik tak terhingga (algebraic/combinational loop) tanpa elemen memori/tunda.</li>
    <li>Pemberian nama variabel deskriptif (mis. `CB_52A_Closed`, bukan hanya `BI_03`).</li>
    <li>Verifikasi waktu siklus eksekusi PSL agar tidak membebani CPU relai.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>PSL (Programmable Scheme Logic), CFC (Continuous Function Chart), Logic Loop, I/O Mapping.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah aman perubahan PSL: (1) dokumentasikan perubahan pada diagram, (2) simulasi offline, (3) unduh saat bay bebas beban, (4) uji fungsional tiap jalur input-ke-output.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Jika sebuah skema PSL memiliki 40 gerbang logika dan 10 timer dengan waktu proses rata-rata 5 µs per blok, maka total waktu eksekusi PSL per siklus adalah (40 + 10) × 5 = 250 µs (0,25 ms). <strong>Latihan:</strong> Hitung waktu eksekusi PSL (µs) jika terdapat 60 blok logika dengan rata-rata 4 µs per blok.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemrograman PLC otomasi pabrik non-proteksi.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan gerbang logika Boolean dasar yang dibahas pada Subbab 7.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Memodifikasi PSL di lapangan untuk mem-bypass interlock tanpa memperbarui dokumen gambar skema panel.</p>
  </details>

  <details>
  <summary><h3>C. Konfigurasi Panel Depan IED (LCD, LED Indikator, dan Tombol Lokal)</h3></summary>
  <p><strong>Catatan:</strong> Tata letak antarmuka lokal yang informatif bagi operator saat melakukan inspeksi cepat di ruang kontrol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menetapkan pengelompokan warna LED indikator, layar pengukuran utama, dan proteksi tombol kontrol lokal (Sumber: IEC 60255-1).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penugasan warna LED baku: Merah (Trip/Fault), Kuning/Oranye (Alarm/Start), Hijau (Healthy/CB Open sesuai standar PLN).</li>
    <li>Pembedaan LED latched (tetap menyala sampai di-reset operator) vs non-latched (mengikuti status nyata).</li>
    <li>Tampilan layar LCD default: arus 3-fasa, tegangan, daya, status SG aktif, dan status kesehatan.</li>
    <li>Penggunaan kata sandi atau kunci fisik (Local/Remote) pada tombol buka/tutup CB lokal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>LED Latched, Local/Remote Switch, Mimic Display, Interlock Lokal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah keselamatan antarmuka: seluruh sinyal Trip utama (50/51/21/87) wajib dikonfigurasi `Latched` pada LED agar operator mengetahui fungsi mana yang baru saja bekerja.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Bila panel depan IED menyediakan 12 LED pengguna yang dibagi menjadi 4 LED merah (trip proteksi), 4 LED kuning (alarm/start), dan 4 LED hijau (status CB/sinkronisasi), utilisasi indikator mencapai 100% tanpa tumpang tindih fungsi. <strong>Latihan:</strong> Bagi 16 LED pengguna secara proporsional jika dibutuhkan 6 indikator trip, 6 alarm, dan sisanya untuk status komunikasi/peralatan.</p>
  <h4>Batas Cakupan</h4>
  <p>Desain ergonomi ruang kontrol pusat (control room) berada di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Berpasangan dengan alarm `Relay Healthy` pada Subbab 8.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyetel LED Trip sebagai non-latched sehingga begitu CB terbuka dan arus nol, indikasi penyebab trip langsung padam.</p>
  </details>

  <details>
  <summary><h3>D. Struktur Perekaman Parameter, Penomoran Versi, dan Backup Konfigurasi</h3></summary>
  <p><strong>Catatan:</strong> Disiplin pengarsipan file konfigurasi, setelan, dan database IED agar mudah dipulihkan saat penggantian unit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun prosedur manajemen versi dan backup terstruktur untuk seluruh populasi IED gardu induk (Sumber: IEC 61850-4; IEC 61850-6).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konvensi penamaan berkas: `<Gardu>_<Bay>_<NamaIED>_<Versi>_<Tanggal>`.</li>
    <li>Penyimpanan rangkap dua (arsip server pusat + salinan luring di lemari panel gardu).</li>
    <li>Isi paket backup minimum: file setelan aktif, file PSL, file CID/SCD, dan catatan checksum.</li>
    <li>Pengujian pemulihan (restore test) pada suku cadang sebelum disimpan di gudang.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Backup Paket Lengkap, Version Control, Golden Configuration, Disaster Recovery.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Perhitungan ketersediaan arsip: pastikan rasio IED yang memiliki backup golden configuration terbaru mencapai 100% sebelum proyek dinyatakan selesai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Sebuah gardu memiliki 22 IED. Jika saat audit ditemukan 2 IED mengalami perubahan setelan lokal yang belum diarsipkan ulang ke server pusat, maka tingkat kepatuhan arsip baru ((22 − 2) / 22) × 100% ≈ 90,9%. <strong>Latihan:</strong> Hitung tingkat kepatuhan arsip (%) jika dari 30 IED terdapat 27 arsip yang sinkron dengan kondisi aktual.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas arsitektur backup cloud enterprise.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah kenaikan MTTR saat penggantian unit di Subbab 9.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpan satu-satunya salinan file konfigurasi IED di laptop pribadi engineer yang berisiko hilang atau rusak.</p>
  </details>

  <details>
  <summary><h3>E. Integrasi ke HMI Lokal, Gateway SCADA, dan Konversi Protokol</h3></summary>
  <p><strong>Catatan:</strong> Pemetaan sinyal IED melalui MMS ke sistem pemantauan lokal dan konversi menuju SCADA pusat (IEC 60870-5-104).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan alur pemetaan titik data (point list) dari IED hingga tampilan operator di pusat pengatur beban (Sumber: IEC 61850-8-1:2011+AMD1:2020; IEC 60870-5-104).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Peran HMI lokal menampilkan diagram satu garis interaktif, grafik tren beban, dan daftar alarm.</li>
    <li>Peran Gateway/RTU menerjemahkan model objek IEC 61850 MMS ke alamat IOA pada IEC 60870-5-104 atau DNP3.</li>
    <li>Verifikasi penskalaan nilai analog (A, kV, MW, MVAR) dan deadband pengiriman agar hemat bandwidth WAN.</li>
    <li>Pelaksanaan Point-to-Point (End-to-End) test dari terminal IED hingga layar dispatcher pusat.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>HMI Lokal, Gateway SCADA, IEC 60870-5-104, IOA (Information Object Address), Deadband.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Penghematan trafik akibat deadband analog: sinyal analog baru dikirim ke pusat apabila |X_baru − X_terakhir| ≥ ambang deadband (mis. 0,5–1,0% skala penuh).</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Jika arus beban nominal 400 A dikonfigurasi deadband 1,0%, perubahan kecil sebesar 2 A tidak dikirim; pengiriman laporan baru terjadi jika arus berubah minimal 0,01 × 400 = 4,0 A. <strong>Latihan:</strong> Hitung ambang perubahan minimum (kV) untuk pengukuran tegangan 150 kV dengan deadband 0,5%.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengembangan perangkat lunak SCADA master pusat di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Memakai mekanisme pelaporan BRCB/URCB dari Subbab 12.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menetapkan deadband nol persen pada semua sinyal analog sehingga link WAN ke pusat pengatur beban dipenuhi pembaruan noise mikro.</p>
  </details>

  <details>
  <summary><h3>F. Verifikasi Konsistensi Dokumen: SLD, Wiring, Setting Sheet, dan SCL</h3></summary>
  <p><strong>Catatan:</strong> Pencegahan ketidakcocokan antara gambar fisik di lapangan dengan parameter digital di dalam IED.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjalankan rekonsiliasi empat arah sebelum dan sesudah instalasi relai numerik (Sumber: IEC 61850-4; IEC 60255-1).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mencocokkan rasio CT/VT pada SLD, nameplate fisik, berkas setting sheet, dan parameter IED.</li>
    <li>Mencocokkan penomoran terminal input/output biner pada wiring diagram dengan logika PSL.</li>
    <li>Mencocokkan alamat IP/VLAN/AppID pada tabel komunikasi dengan file induk SCD.</li>
    <li>Penandatanganan lembar persetujuan oleh tim desain, konstruksi, dan operasi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rekonsiliasi 4-Arah, As-Built Drawing, Setting Sheet, Cross-Check.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Checklist konsistensi minimum: 100% parameter rasio CT/VT, kelompok vektor, dan fungsi proteksi aktif harus identik di keempat dokumen utama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Jika ditemukan 3 ketidakcocokan parameter rasio atau label dari total 60 titik pemeriksaan antara wiring diagram dan file CID, tingkat akurasi awal dokumentasi adalah ((60 − 3) / 60) × 100% = 95% dan wajib diperbaiki hingga 100% sebelum energize. <strong>Latihan:</strong> Hitung persentase akurasi dokumentasi jika 76 dari 80 titik pemeriksaan sudah cocok.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup prosedur penerbitan sertifikat hukum instalasi (SLO).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat awal dimulainya tahap komisioning di Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menjalankan pengujian komisioning memakai gambar revisi lama (Rev 0) sementara lapangan sudah berubah ke Rev 2.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Prosedur Komisioning Relai Numerik, Verifikasi Sinyal, dan Uji Fungsional</h2></summary>
<p><strong>Catatan:</strong> Tahapan sistematis Site Acceptance Test (SAT) untuk memastikan seluruh fungsi proteksi, komunikasi, dan rekaman relai bekerja tepat sebelum operasi.</p>

  <details>
  <summary><h3>A. Inspeksi Visual, Pemeriksaan Polaritas CT/VT, dan Pemberian Daya Awal</h3></summary>
  <p><strong>Catatan:</strong> Langkah pemeriksaan keselamatan sebelum relai numerik dinyalakan pertama kali di panel gardu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melaksanakan inspeksi fisik, verifikasi polaritas CT/VT, dan pengukuran tegangan bantu DC secara aman (Sumber: IEC 60255-1; IEEE Std C37.233).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan kerusakan fisik, kekencangan baut terminal, dan pemasangan pembumian sasis IED.</li>
    <li>Verifikasi rating tegangan bantu DC (48/110/220 VDC) dan polaritas (+/−) sebelum MCB DC ditutup.</li>
    <li>Konfirmasi tidak ada hubungan terbuka pada rangkaian sekunder CT (risiko tegangan tinggi fatal).</li>
    <li>Pengecekan versi firmware, nomor seri, dan tidak adanya alarm self-diagnostics saat boot selesai.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>SAT (Site Acceptance Test), Polaritas CT/VT, Grounding Sasis, Power-Up Check.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan aman power-up: (1) pastikan terminal trip CB terisolasi (test link terbuka), (2) ukur V_DC di terminal relai, (3) nyalakan IED, (4) pantau LED 'Healthy' menyala hijau dan tidak ada alarm fatal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pengukuran tegangan bantu DC di terminal IED menunjukkan 112,4 VDC pada sistem nominal 110 VDC. Deviasinya adalah ((112,4 − 110) / 110) × 100% ≈ +2,18% (berada jauh di dalam batas toleransi normal ±10%). <strong>Latihan:</strong> Hitung persentase deviasi tegangan jika pembacaan pada sistem nominal 48 VDC adalah 45,6 VDC.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain atau spesifikasi internal alat uji injeksi relai (rumpun Instrumentasi Pengukuran Listrik).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi gerbang pembuka sebelum pengujian pengukuran dan fungsi proteksi pada Subbab 17.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghidupkan relai numerik pertama kali dalam kondisi jalur koil trip CB sudah terhubung penuh tanpa link isolasi uji.</p>
  </details>

  <details>
  <summary><h3>B. Verifikasi Pengukuran Sekunder, Urutan Fasa, dan Threshold Pickup</h3></summary>
  <p><strong>Catatan:</strong> Evaluasi kesesuaian pembacaan magnitudo, sudut fasa, dan titik kerja proteksi terhadap spesifikasi setelan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menetapkan kriteria lulus deviasi magnitudo, sudut fasa, dan waktu trip pada verifikasi fungsional relai (Sumber: IEC 60255-151:2009; IEC 60255-1).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Verifikasi magnitudo arus/tegangan 3-fasa serta sudut fasa (0°, −120°, +120°) pada layar HMI IED.</li>
    <li>Pengecekan titik kerja (pickup) dan rasio jatuh kembali (drop-off ratio ~95%) elemen 50/51/27/59.</li>
    <li>Pengukuran waktu trip aktual dibanding nilai teoretis persamaan kurva IEC pada beberapa kelipatan arus.</li>
    <li>Pencatatan seluruh hasil verifikasi dalam lembar berita acara uji.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Toleransi Pickup, Drop-Off Ratio, Deviasi Waktu Trip, Sudut Fasa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus persentase deviasi uji: % Error = [(Nilai_Ukur − Nilai_Setelan) / Nilai_Setelan] × 100% (tipikal lulus ±5% untuk arus/waktu).</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Elemen 51 disetel I_set = 2,00 A sekunder dengan waktu trip teoretis t_teori = 0,856 s pada 5×I_set. Bila hasil verifikasi menunjukkan pickup pada 2,04 A (+2,0%) dan trip pada 0,840 s (−1,87%), kedua hasil lulus batas toleransi ±5%. <strong>Latihan:</strong> Hitung % error pickup dan waktu trip jika setelan adalah 3,00 A / 1,20 s sementara hasil aktual 2,91 A / 1,25 s.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menguraikan pengoperasian merek alat uji injeksi sekunder tertentu.</p>
  <h4>Keterkaitan</h4>
  <p>Memvalidasi perhitungan kurva waktu-arus dari Subbab 7.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya memverifikasi satu titik arus saja tanpa mengecek batas pickup, drop-off, dan kelipatan arus tinggi.</p>
  </details>

  <details>
  <summary><h3>C. Uji End-to-End Logika Trip, Input/Output Biner, dan TCS</h3></summary>
  <p><strong>Catatan:</strong> Pembuktian nyata bahwa sinyal proteksi benar-benar membuka Circuit Breaker dan memicu alarm yang tepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi kontinuitas jalur sinyal mulai dari logika internal IED hingga mekanisme pemutus fisik dan TCS (Sumber: IEC 60255-1; IEEE Std C37.233).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengecekan tiap input biner (CB Open/Closed, Disconnector, alarm eksternal) dengan simulasi kontak.</li>
    <li>Uji fungsi Trip Circuit Supervision (TCS) dalam kondisi CB terbuka maupun tertutup.</li>
    <li>Uji trip nyata (live trip test) melalui kontak output utama dan cadangan menuju Trip Coil 1 & 2 CB.</li>
    <li>Pengembalian seluruh test switch/link ke posisi normal operasi setelah uji selesai.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Live Trip Test, Test Link/Block, Input/Output Matrix, TCS Check.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prinsip pembuktian akhir: jangan nyatakan relai siap operasi sebelum terbuktinya CB benar-benar trip oleh perintah output kontak relai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada panel dengan 12 input biner dan 8 output kontak, jumlah jalur I/O minimum yang wajib diverifikasi satu per satu dan diberi tanda centang adalah 12 + 8 = 20 titik (100% tanpa dilewati). <strong>Latihan:</strong> Tentukan total titik I/O minimum yang harus diverifikasi untuk panel dengan 16 input biner dan 10 output kontak.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengukuran kecepatan buka mekanis kontak utama CB berada pada cakupan uji pemutus tenaga.</p>
  <h4>Keterkaitan</h4>
  <p>Memastikan keamanan sistem TCS yang dibahas pada Subbab 8.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengembalikan test link atau blok uji dari posisi `TEST` ke `SERVICE` setelah selesai pengujian.</p>
  </details>

  <details>
  <summary><h3>D. Verifikasi Komunikasi IEC 61850 (MMS, GOOSE, SV) dan Sinkronisasi Waktu</h3></summary>
  <p><strong>Catatan:</strong> Uji pertukaran data nyata di jaringan Ethernet gardu induk, latensi GOOSE, failover PRP/HSR, dan akurasi jam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun checklist pengujian komunikasi IEC 61850 dan failover redundansi jaringan saat komisioning (Sumber: IEC 61850-10; IEC 62439-3).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji pelaporan MMS BRCB/URCB serta perintah kontrol SBO antara IED dan HMI/SCADA lokal.</li>
    <li>Uji subscribe/publish GOOSE antar IED (trip, interlocking, 50BF) termasuk pemeriksaan `confRev` dan waktu transfer.</li>
    <li>Uji putus kabel LAN-A kemudian LAN-B secara bergantian untuk membuktikan failover PRP 0 ms tanpa alarm trip palsu.</li>
    <li>Verifikasi status terkunci (locked) sinkronisasi waktu PTP/IRIG-B serta tampilan zona waktu lokal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji Interoperabilitas, Failover Test PRP, Latency Check, Time Sync Locked.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi mode simulasi: setelah pengujian GOOSE simulasi selesai, pastikan flag `Sim` pada LN `LPHD` seluruh IED kembali ke posisi `FALSE` (normal).</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Dalam uji failover jaringan PRP di satu bay berisikan 4 IED DANP, masing-masing diuji lepas kabel LAN-A lalu LAN-B (2 skenario per IED). Total skenario failover yang harus dieksekusi tanpa kehilangan koneksi adalah 4 × 2 = 8 skenario. <strong>Latihan:</strong> Hitung total skenario uji lepas kabel untuk 6 IED DANP pada jaringan PRP.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengujian kepatuhan protokol laboratorium resmi (IEC 61850-10) dikerjakan oleh lembaga sertifikasi.</p>
  <h4>Keterkaitan</h4>
  <p>Menvalidasi desain komunikasi dari Bab 12 hingga Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewatkan uji lepas kabel LAN-A/LAN-B sehingga kabel LAN cadangan yang putus di panel tidak pernah diketahui.</p>
  </details>

  <details>
  <summary><h3>E. Perekaman Baseline, Pengujian Load Encroachment, dan Serah Terima</h3></summary>
  <p><strong>Catatan:</strong> Pengambilan rekaman kondisi normal awal (on-load check) saat sistem baru diberi beban penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan arah arus, polaritas CT, dan sudut fasa sudah benar secara nyata pada kondisi berbeban (Sumber: IEEE Std C37.233; IEC 60255-1).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengukuran arus beban nyata (on-load check) untuk mengonfirmasi polaritas CT dan pembacaan daya P/Q positif sesuai arah.</li>
    <li>Pengambilan 1 rekaman COMTRADE manual (manual trigger) sebagai bukti arsip baseline awal.</li>
    <li>Verifikasi akhir: seluruh LED alarm hijau, tidak ada flag `Test`/`Blocked`, pintu panel terkunci.</li>
    <li>Penyerahan berita acara SAT, file SCD/CID final, dan backup golden configuration.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>On-Load Check, Baseline COMTRADE, Punch List, Handover SAT.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kriteria lulus on-load check relai arah/diferensial: arus residu `3I_0` mendekati nol pada beban seimbang dan nilai `I_diff` berada jauh di bawah ambang pickup (umumnya < 0,05–0,10 pu).</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada pengujian on-load trafo dengan relai diferensial, arus terkompensasi terbaca I_HV = 0,60 pu dan I_LV = −0,59 pu. Maka I_diff = |0,60 − 0,59| = 0,01 pu (1% nominal, sangat baik dan membuktikan polaritas CT serta kompensasi vektor benar). <strong>Latihan:</strong> Hitung I_diff (pu) dan evaluasi apakah polaritas CT terbalik jika I_HV = 0,60 pu dan I_LV = +0,59 pu.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup prosedur administrasi tender/keuangan proyek.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup seluruh siklus verifikasi sebelum masuk ke operasi rutin Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyatakan komisioning selesai tanpa pernah melakukan on-load check saat arus beban nyata mulai mengalir.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Pemeliharaan Berbasis Kondisi, Manajemen Firmware, dan Daftar Periksa Audit</h2></summary>
<p><strong>Catatan:</strong> Strategi pengelolaan jangka panjang populasi relai numerik melalui pemantauan kondisi kontinu, pembaruan firmware aman, dan audit teknis berkala.</p>

  <details>
  <summary><h3>A. Pemeliharaan Berbasis Kondisi (CBM) Memanfaatkan Data Diagnostik IED</h3></summary>
  <p><strong>Catatan:</strong> Peralihan dari jadwal uji berkala kaku menuju inspeksi berbasis bukti kesehatan internal perangkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merancang matriks pemantauan CBM memanfaatkan self-diagnostics, suhu internal, dan penghitung operasi CB (Sumber: IEC 60255-1; IEEE Std C37.233).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemantauan rutin status alarm watchdog, suhu internal IED, dan integritas baterai/PSU.</li>
    <li>Pelacakan penghitung keausan mekanis dan kumulatif arus putus (ΣI²t) pemutus CB yang direkam relai.</li>
    <li>Inspeksi visual kebersihan filter udara panel, kerapatan terminal, dan indikator LED.</li>
    <li>Evaluasi tren nilai deviasi tegangan/arus residu untuk mendeteksi dini penurunan akurasi CT/VT.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>CBM (Condition-Based Maintenance), Kumulatif ΣI²t, Filter Panel, Alarm Watchdog.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi tren suhu: bila suhu internal IED konsisten naik > 10 °C di atas baseline musim yang sama, segera jadwalkan pembersihan filter ventilasi panel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Jika baseline suhu internal IED tercatat 42 °C pada beban penuh dan hasil pemantauan bulan ini menunjukkan 54 °C, kenaikan suhu sebesar 54 − 42 = 12 °C (> 10 °C) memicu tugas CBM untuk membersihkan filter kipas panel sebelum menurunkan umur kapasitor. <strong>Latihan:</strong> Hitung kenaikan suhu (°C) dan tentukan perlu tindakan atau tidak bila baseline 38 °C dan pembacaan terbaru 45 °C.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sistem perangkat lunak asset management enterprise spesifik.</p>
  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti perhitungan umur termal Arrhenius di Subbab 9.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan peringatan suhu tinggi atau debu tebal di saringan panel hingga modul power supply IED mati mendadak.</p>
  </details>

  <details>
  <summary><h3>B. Manajemen Pembaruan Firmware dan Patch Keamanan Siber</h3></summary>
  <p><strong>Catatan:</strong> Prosedur terkendali saat memperbarui firmware IED untuk menutup bug kritis atau kerentanan siber.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjalankan langkah pembaruan firmware relai numerik tanpa risiko menghentikan proteksi secara tidak terduga (Sumber: IEC 62351-9:2023; IEC 62443).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Evaluasi Release Notes pabrikan: hanya lakukan update bila menutup bug proteksi atau kerentanan keamanan signifikan.</li>
    <li>Uji coba firmware baru di unit cadangan/laboratorium sebelum diterapkan ke bay operasi.</li>
    <li>Pengambilan backup penuh setelan, PSL, dan file CID sebelum proses flashing firmware dimulai.</li>
    <li>Verifikasi ulang seluruh fungsi utama dan pemetaan IEC 61850 pasca-pembaruan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Release Notes, Firmware Rollback, Flashing, Security Patch.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan emas update firmware: (1) backup lengkap, (2) verifikasi hash file firmware resmi, (3) pastikan suplai DC stabil, (4) uji bertahap mulai dari satu bay/suku cadang, (5) dokumentasikan versi baru.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk memperbarui firmware pada 16 IED sejenis yang memakan waktu 45 menit/unit (termasuk backup dan verifikasi cepat), total waktu eksekusi pekerjaan berurutan adalah 16 × 45 = 720 menit (12 jam kerja). <strong>Latihan:</strong> Hitung total jam kerja yang diperlukan untuk memperbarui 12 IED jika masing-masing membutuhkan 30 menit.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengembangan kode firmware internal oleh pabrikan.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi tata kelola keamanan siber dari Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Melakukan update firmware serentak pada relai Main 1 dan Main 2 secara bersamaan di satu gardu yang berisiko membutakan proteksi total.</p>
  </details>

  <details>
  <summary><h3>C. Kesiapan Suku Cadang Kritis dan Rencana Penggantian Akhir Umur (Obsolescence)</h3></summary>
  <p><strong>Catatan:</strong> Pengelolaan stok modul/unit cadangan dan perencanaan migrasi ketika generasi IED mencapai End-of-Life.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan rasio suku cadang minimum berdasarkan jumlah populasi dan risiko waktu tunggu pengadaan (Sumber: IEC 60255-1; IEEE Std 493).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengelompokan suku cadang: modul PSU, papan I/O, atau unit IED utuh yang telah diuji.</li>
    <li>Menjaga kesamaan revisi perangkat keras/firmware suku cadang agar langsung kompatibel saat tukar cepat.</li>
    <li>Pemantauan siklus hidup produk (Active → Mature → Limited → Obsolete/End-of-Support).</li>
    <li>Strategi migrasi bertahap sebelum stok suku cadang resmi pabrikan habis.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>End-of-Life (EoL), Obsolescence, Spare Ratio, Cold Spare.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan praktis stok suku cadang minimum untuk populasi sejenis: N_spare = max(1, ⌈p × N_terpasang⌉) dengan p tipikal 5–10%.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Jika satu unit layanan mengoperasikan 28 unit IED seri identik dengan kebijakan rasio suku cadang p = 10%, jumlah minimum suku cadang yang harus tersedia adalah ⌈0,10 × 28⌉ = ⌈2,8⌉ = 3 unit siap pasang. <strong>Latihan:</strong> Hitung jumlah minimum suku cadang untuk populasi 15 unit IED identik dengan rasio p = 10%.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup analisis penyusutan akuntansi aset tetap.</p>
  <h4>Keterkaitan</h4>
  <p>Mempertahankan MTTR rendah sesuai perhitungan Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpan unit suku cadang selama bertahun-tahun di gudang lembap tanpa pernah dihidupkan atau dicek kondisi kapasitornya.</p>
  </details>

  <details>
  <summary><h3>D. Evaluasi Berkala Kinerja Proteksi dari Statistik Gangguan Tahunan</h3></summary>
  <p><strong>Catatan:</strong> Mengubah tumpukan berkas COMTRADE dan log SOE menjadi indikator kinerja mutu proteksi terukur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung indeks keberhasilan operasi proteksi (Correct Operation Rate) untuk perbaikan setelan berkelanjutan (Sumber: IEC 60255-1; IEEE/ANSI C37.2).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Klasifikasi setiap kejadian gangguan: operasi benar, gagal trip (failure to operate), dan salah trip (mal-operation).</li>
    <li>Tinjauan ulang tren waktu pembersihan gangguan (fault clearing time) dibanding target desain.</li>
    <li>Penyelarasan kembali koordinasi setelan bila terdapat penambahan pembangkit atau perubahan jaringan.</li>
    <li>Rapat tinjauan insiden tahunan lintas tim proteksi, operasi, dan SCADA.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Correct Operation Rate (COR), Mal-Operation, Failure to Operate, Post-Mortem Review.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus rasio operasi benar: COR = [N_benar / (N_benar + N_salah_trip + N_gagal_trip)] × 100%.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Dalam satu tahun tercatat 46 operasi proteksi benar, 1 salah trip, dan 1 gagal trip. Maka COR = [46 / (46 + 1 + 1)] × 100% = (46 / 48) × 100% ≈ 95,8%. <strong>Latihan:</strong> Hitung persentase COR apabila tercatat 38 operasi benar, 2 salah trip, dan 0 gagal trip.</p>
  <h4>Batas Cakupan</h4>
  <p>Indeks SAIDI/SAIFI jaringan distribusi umum berada pada pembahasan terpisah.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan arsip COMTRADE/SOE dari Bab 10 sebagai bukti objektif.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya memulihkan listrik pasca-gangguan tanpa pernah mengevaluasi alasan mengapa terjadi salah trip atau keterlambatan.</p>
  </details>

  <details>
  <summary><h3>E. Daftar Periksa Audit Akhir Kepatuhan Relai Numerik dan Referensi Standar</h3></summary>
  <p><strong>Catatan:</strong> Ringkasan verifikasi lintas bab untuk memastikan instalasi IED aman, terdokumentasi, dan mengacu standar aktif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyediakan alat bantu audit terpadu bagi tim inspeksi dan insinyur proteksi gardu induk (Sumber: IEC 60255-1; IEC 61850-7-4:2010+AMD1:2020; IEC 62351-6:2020).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perangkat Keras & Daya: rating 1 A/5 A sesuai, grounding sasis terhubung, dual DC sehat, suhu panel normal.</li>
    <li>Sinyal & Proteksi: sampling/anti-aliasing dipahami, kurva 50/51/21/87 terverifikasi, LED latched, TCS aktif.</li>
    <li>Rekaman & Waktu: buffer COMTRADE aktif (pre-fault ≥ 200 ms), SOE 1 ms, sinkronisasi PTP/IRIG-B locked.</li>
    <li>Komunikasi & Keamanan: SCD/CID mutakhir, failover PRP/HSR teruji, flag `Test`/`Sim` mati, password default diganti.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Audit Kepatuhan, Go-Live Gate, Daftar Periksa Terpadu, Standar Aktif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan keputusan audit: 100% item keselamatan kritis (CT tidak terbuka, TCS aktif, trip teruji, flag Test/Sim mati, password default diganti) wajib LULUS sebelum bay dioperasikan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada audit kesiapan operasi sebuah gardu digital, terdapat 15 item kritis dan 25 item pelengkap. Jika 15/15 item kritis lulus (100%) dan 23/25 item pelengkap lulus (92%), status diizinkan operasi bersyarat dengan tenggat perbaikan 2 item minor tersebut. <strong>Latihan:</strong> Tentukan status jika dari 15 item kritis baru 14 item yang lulus (flag `Sim` masih aktif pada 1 IED).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan kewenangan sertifikasi laik operasi (SLO) resmi negara.</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum inti seluruh Bab 1–17 menuju bagian Daftar Pustaka dan Standar Acuan Utama.</p>
  <h4>Kesalahan umum</h4>
  <p>Menutup audit hanya dengan memeriksa tampilan lampu hijau tanpa memverifikasi arsip backup SCD/CID dan status keamanan siber.</p>
  </details>
</details>
<section id="daftar-pustaka">
<h2>Daftar Pustaka dan Standar Acuan Utama</h2>

<h3>Standar IEC untuk Relai Proteksi Numerik dan Komponen</h3>
<ul>
  <li>IEC — <em>IEC 60255-1</em>: Measuring relays and protection equipment — Part 1: Common requirements.</li>
  <li>IEC — <em>IEC 60255-121</em>: Functional requirements for distance protection.</li>
  <li>IEC — <em>IEC 60255-151:2009</em>: Functional requirements for over/under current protection.</li>
  <li>IEC — <em>IEC 60255-24 Ed. 2.0 (2013)</em> / <em>IEEE/IEC C37.111-2013</em>: Common format for transient data exchange (COMTRADE) for power systems.</li>
  <li>IEC — <em>IEC 60255-26</em> dan <em>IEC 60255-27</em>: Electromagnetic compatibility requirements dan Product safety requirements for measuring relays and protection equipment.</li>
  <li>IEC — <em>IEC 61869-9</em>: Instrument transformers — Part 9: Digital interface for instrument transformers.</li>
  <li>IEC — <em>IEC 61131-3</em>: Programmable controllers — Programming languages (acuan blok fungsi CFC/PSL).</li>
  <li>IEC — <em>IEC 60870-5-104</em>: Telecontrol equipment and systems — Network access for IEC 60870-5-101 using standard transport profiles.</li>
</ul>

<h3>Seri Standar IEC 61850 (Otomasi dan Komunikasi Gardu Induk)</h3>
<ul>
  <li>IEC — <em>IEC 61850-4</em>: System and project management.</li>
  <li>IEC — <em>IEC 61850-5</em>: Communication requirements for functions and device models.</li>
  <li>IEC — <em>IEC 61850-6</em>: Configuration description language for communication in electrical substations related to IEDs (SCL).</li>
  <li>IEC — <em>IEC 61850-7-2:2010+AMD1:2020 (Ed. 2.1)</em>: Abstract communication service interface (ACSI).</li>
  <li>IEC — <em>IEC 61850-7-3:2010+AMD1:2020 (Ed. 2.1)</em>: Common data classes (CDC).</li>
  <li>IEC — <em>IEC 61850-7-4:2010+AMD1:2020 (Ed. 2.1)</em>: Compatible logical node classes and data object classes.</li>
  <li>IEC — <em>IEC 61850-7-6:2024</em>: Guideline for definition of Basic Application Profiles (BAPs).</li>
  <li>IEC — <em>IEC 61850-8-1:2011+AMD1:2020 (Ed. 2.1)</em>: Specific communication service mapping (SCSM) — Mappings to MMS (ISO 9506) and to ISO/IEC 8802-3 (GOOSE).</li>
  <li>IEC — <em>IEC 61850-9-2</em>: Sampled Values over ISO/IEC 8802-3.</li>
  <li>IEC — <em>IEC 61850-10</em>: Conformance testing.</li>
</ul>

<h3>Sinkronisasi Waktu, Redundansi Jaringan, dan Keamanan Siber</h3>
<ul>
  <li>IEEE / IEC — <em>IEEE 1588-2019</em> (Precision Clock Synchronization Protocol / PTP), <em>IEC/IEEE 61850-9-3:2016</em> (PTP Profile for Power Utility Automation), dan <em>IEEE C37.238-2017 (+ Amd a:2023)</em>.</li>
  <li>IEC — <em>IEC 62439-3</em>: Industrial communication networks — High availability automation networks — Part 3: Parallel Redundancy Protocol (PRP) and High-availability Seamless Redundancy (HSR).</li>
  <li>IEC — <em>IEC 62351-4:2018+AMD1:2020</em> (MMS/TLS security), <em>IEC 62351-6:2020</em> (GOOSE &amp; SV security), <em>IEC 62351-8</em> (RBAC), dan <em>IEC 62351-9:2023</em> (Key management).</li>
  <li>IEC / IEEE — <em>IEC 62443</em> (Industrial communication networks — Network and system security) dan <em>IEEE 1686</em> (Standard for Intelligent Electronic Devices Cyber Security Capabilities).</li>
</ul>

<h3>Standar IEEE dan Buku Rujukan Utama</h3>
<ul>
  <li>IEEE — <em>IEEE/ANSI C37.2</em>: Standard Electrical Power System Device Function Numbers, Acronyms, and Contact Designations.</li>
  <li>IEEE — <em>IEEE Std 493</em> (Design of Reliable Industrial and Commercial Power Systems), <em>IEEE Std C37.119</em> (Breaker Failure Protection), dan <em>IEEE Std C37.233</em> (Guide for Power System Protection Testing).</li>
  <li>Phadke, A. G., &amp; Thorp, J. S. (2008). <em>Synchronized Phasor Measurements and Their Applications</em>. Springer (rujukan teori DFT, fasor, dan penyaringan sinyal digital proteksi).</li>
</ul>
</section>
