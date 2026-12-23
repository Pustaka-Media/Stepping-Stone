<h1>PLC dan SCADA untuk Kontrol Industri</h1>

<h2>Daftar Bab Buku 06</h2>

<p><strong>Batas Cakupan:</strong> PLC ladder diagram; I/O modules; SCADA HMI; komunikasi Modbus/Profibus; aplikasi monitoring MCC. TIDAK membahas DCS (dibahas di bidang 02 TEKNIK MESIN, rumpun PLC, SCADA, dan Otomasi Pabrik)</p>

<p><strong>Sumber Utama:</strong> <a href="https://www.intertekinform.com/en-gb/standards/iec-61131-3-2025-562238_saig_iec_iec_3631417/">IEC 61131-3:2025 — Programmable controllers Part 3: Programming languages</a>; <a href="https://www.modbus.org/file/secure/modbusprotocolspecification.pdf">Modbus.org — Modbus Application Protocol Specification V1.1b3 (2012)</a>; <a href="https://support.industry.siemens.com/cs/attachments/109977302/s71200_system_manual_en-US.pdf">Siemens — SIMATIC S7-1200 Programmable Controller System Manual V4.7 (12/2024)</a>; <a href="https://www.profibus-profinet.cz/images/Dokumenty/PROFIBUS/27052_Guideline_Assembling_8022_V114_May15.pdf">PROFIBUS International — PROFIBUS Installation Guideline V1.14 (2015)</a>; <a href="https://productinfo.se.com/tesys_tera_pfug/tesys-tera-motor-management-system-profibus-dp-guide/EN/DOCA0256_Tera_Profibus%20DP_Guide_0000960934.xml/$/W2_PB_PROFIBUSDPNetworkCharacteristics_0000961766">Schneider Electric — TeSys Tera Motor Management System PROFIBUS DP Guide</a>; <a href="https://www.yokogawa.com/mx/library/resources/media-publications/isa-101-toward-a-more-effective-hmi-strategy/">Yokogawa — ISA-101: Toward a More Effective HMI Strategy</a>; <a href="https://plcprogramming.io/blog/plc-scan-cycle-explained">PLCprogramming.io — PLC Watchdog Timer: Scan Time, Faults &amp; Diagnosis (2026)</a>.</p>


<details>
<summary><h2>Bab 1: Arsitektur PLC, Siklus Scan, dan Pemilihan CPU Industri</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas blok fungsional utama PLC, urutan deterministik siklus scan, dan perhitungan ukuran memori serta waktu respons CPU untuk aplikasi kontrol industri.</p>
  <details>
  <summary><h3>A. Komponen perangkat keras PLC: CPU, backplane, PSU, dan rak I/O</h3></summary>
  <p><strong>Catatan:</strong> Memetakan fungsi tiap modul rak PLC dari catu daya hingga antarmuka lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi tugas CPU, memori program/data, bus backplane, dan modul I/O dalam satu rak kontrol industri.</p>
  <h4>Poin bahasan</h4><p>Membahas arsitektur modular sesuai referensi Siemens SIMATIC S7-1200 System Manual V4.7 (12/2024) dan struktur konfigurasi resource/task pada IEC 61131-3:2025. Sumber: Siemens, SIMATIC S7-1200 System Manual V4.7 (2024); IEC 61131-3:2025.</p>
  <h4>Definisi &amp; notasi</h4><p><code>CPU</code>: unit pemroses sentral; <code>PII</code>: Process Image Input; <code>PIQ</code>: Process Image Output; <code>I_rack</code>: arus total konsumsi bus backplane (mA).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jumlahkan konsumsi arus 5 VDC atau 24 VDC internal seluruh modul I/O pada rak lalu pastikan <code>&Sigma;I_modul &le; 0,8 &times; I_PSU,backplane</code> untuk menyisakan margin 20%.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Satu rak PLC berisi 4 modul DI (masing-masing 40 mA), 3 modul DO (70 mA), dan 2 modul AI (90 mA) sehingga total beban backplane <code>4&times;40 + 3&times;70 + 2&times;90 = 550 mA</code>. Jika kapasitas backplane CPU 800 mA, utilitasnya <code>550/800 = 68,75%</code> (LULUS). <strong>Latihan:</strong> Hitung total arus backplane dan sisa kapasitas CPU (kapasitas 1.000 mA) untuk rak dengan 6 DI (45 mA), 4 DO (85 mA), dan 3 AI (100 mA).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada PLC modular dan compact untuk kontrol mesin/MCC; tidak membahas arsitektur redundan DCS pabrik kimia berskala besar.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pemilihan modul I/O (Bab 2–3) dan ukuran catu daya panel 24 VDC (Bab 4).</p>
  <h4>Kesalahan umum</h4><p>Hanya menghitung arus beban eksternal 24 VDC tanpa memeriksa batas arus suplai bus backplane 5 VDC internal CPU.</p>
  </details>
  <details>
  <summary><h3>B. Urutan siklus scan PLC: baca input, eksekusi logika, tulis output, housekeeping</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan empat fase siklus scan siklik dan konsekuensi pembaruan image table.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung waktu total satu siklus scan dan memprediksi keterlambatan respons output dari logika internal.</p>
  <h4>Poin bahasan</h4><p>Membahas model empat fase scan siklik, pembaruan PII/PIQ, dan beban komunikasi latar berdasarkan PLCprogramming.io (2026) dan Siemens SIMATIC S7-1200 System Manual V4.7 (12/2024). Sumber: PLCprogramming.io (2026); Siemens, SIMATIC S7-1200 System Manual V4.7 (2024).</p>
  <h4>Definisi &amp; notasi</h4><p><code>T_scan</code>: waktu satu siklus scan (ms); <code>T_in</code>: waktu baca input; <code>T_prog</code>: waktu eksekusi program; <code>T_out</code>: waktu tulis output; <code>T_comm</code>: waktu housekeeping &amp; komunikasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung <code>T_scan = T_in + T_prog + T_out + T_comm</code>. Waktu respons terburuk (input tepat setelah fase baca) mendekati <code>2 &times; T_scan + t_filter_in + t_delay_out</code>.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Jika <code>T_in = 1,2 ms</code>, <code>T_prog = 6,5 ms</code>, <code>T_out = 0,8 ms</code>, dan <code>T_comm = 3,5 ms</code>, maka <code>T_scan = 12,0 ms</code>. Respons terburuk tanpa filter eksternal mencapai <code>2 &times; 12,0 = 24,0 ms</code>. <strong>Latihan:</strong> Sebuah PLC memiliki <code>T_in = 0,9 ms</code>, <code>T_prog = 11,4 ms</code>, <code>T_out = 1,1 ms</code>, <code>T_comm = 4,6 ms</code>, dan filter input <code>4 ms</code>; hitung <code>T_scan</code> dan respons terburuk.</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk eksekusi siklik standar; tugas interupsi perangkat keras berprioritas tinggi dibahas ringkas pada Bab 10.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan penentuan batas watchdog timer pada Bab 10 dan perancangan pulsa encoder di Subbab 1C.</p>
  <h4>Kesalahan umum</h4><p>Mengira output langsung berubah saat instruksi coil tereksekusi di tengah scan tanpa menunggu fase penulisan PIQ.</p>
  </details>
  <details>
  <summary><h3>C. Lebar pulsa minimum yang dapat terdeteksi oleh scan siklik</h3></summary>
  <p><strong>Catatan:</strong> Menentukan kapan input cepat tidak boleh dibaca melalui scan biasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi apakah pulsa sensor jarak/encoder akan terbaca reliabel atau membutuhkan High-Speed Counter (HSC).</p>
  <h4>Poin bahasan</h4><p>Membahas aturan Nyquist praktis untuk input siklik berdasarkan PLCprogramming.io (2026) dan fitur HSC pada Siemens SIMATIC S7-1200 System Manual V4.7 (12/2024). Sumber: PLCprogramming.io (2026); Siemens, SIMATIC S7-1200 System Manual V4.7 (2024).</p>
  <h4>Definisi &amp; notasi</h4><p><code>t_ON</code>, <code>t_OFF</code>: durasi pulsa tinggi dan rendah (ms); <code>f_max</code>: frekuensi maksimum sinyal (Hz); <code>T_scan,max</code>: scan maksimum terukur (ms).</p>
  <h4>Rumus &amp; prosedur</h4><p>Agar pulsa terjamin tertangkap pada scan siklik tanpa hilang, penuhi syarat <code>t_ON &ge; T_scan,max + t_filter</code> dan <code>t_OFF &ge; T_scan,max + t_filter</code>.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada PLC dengan <code>T_scan,max = 15 ms</code> dan filter input <code>3 ms</code>, lebar pulsa minimum adalah <code>18 ms</code> (periode minimum <code>36 ms</code>, setara <code>f_max = 1/0,036 = 27,8 Hz</code>). <strong>Latihan:</strong> Tentukan apakah sensor putaran <code>40 Hz</code> (duty cycle 50%) aman dibaca input siklik pada PLC dengan <code>T_scan,max = 10 ms</code> dan filter <code>2 ms</code>.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas konfigurasi detail kartu encoder absolut atau kontrol gerak servo.</p>
  <h4>Keterkaitan</h4><p>Melengkapi analisis filter digital input pada Subbab 2C.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan input digital biasa untuk menghitung pulsa flowmeter atau encoder 500 Hz sehingga banyak pulsa terlewat.</p>
  </details>
  <details>
  <summary><h3>D. Perencanaan kapasitas memori kerja dan memori retentif CPU</h3></summary>
  <p><strong>Catatan:</strong> Memperkirakan kebutuhan memori berdasarkan jumlah I/O, blok program, dan data tren.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung alokasi memori kerja (work memory) serta data retentif untuk proyek otomasi pabrik.</p>
  <h4>Poin bahasan</h4><p>Membahas pembagian work memory, load memory, dan retentive memory sesuai Siemens SIMATIC S7-1200 System Manual V4.7 (12/2024). Sumber: Siemens, SIMATIC S7-1200 System Manual V4.7 (2024).</p>
  <h4>Definisi &amp; notasi</h4><p><code>M_prog</code>: memori kode program (kB); <code>M_data</code>: memori tag dan DB (kB); <code>M_ret</code>: data retentif saat mati listrik (kB).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jumlahkan <code>M_tot = M_prog + M_data + M_reserve</code> dengan cadangan minimal 30%–50% untuk ekspansi pabrik dan fungsi diagnostik.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Proyek MCC 12 feeder membutuhkan kode <code>38 kB</code>, data DB/status <code>14 kB</code>, dan buffer alarm <code>12 kB</code> (subtotal <code>64 kB</code>). Dengan cadangan 40%, ukuran CPU minimum adalah <code>64 &times; 1,40 = 89,6 kB</code> (pilih CPU <code>100 kB</code> atau <code>150 kB</code>). <strong>Latihan:</strong> Hitung ukuran memori kerja CPU minimum (margin 35%) bila kode <code>52 kB</code>, data PID/SCADA <code>28 kB</code>, dan array histori <code>20 kB</code>.</p>
  <h4>Batas Cakupan</h4><p>Estimasi memori bersifat lintas-platform dan tetap harus diverifikasi dengan ukuran kompilasi perangkat lunak vendor.</p>
  <h4>Keterkaitan</h4><p>Berkaitan dengan desain Data Block di Bab 8 dan manajemen tag SCADA di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Memilih CPU dengan utilisasi memori awal 95% sehingga modifikasi kecil saat komisioning gagal diunduh.</p>
  </details>
  <details>
  <summary><h3>E. Cadangan I/O (spare capacity) dan skenario ekspansi masa depan</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan persentase cadangan terminal terpasang dan ruang slot rak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung jumlah titik DI, DO, AI, dan AO minimum termasuk spare 20% saat spesifikasi proyek.</p>
  <h4>Poin bahasan</h4><p>Membahas praktik standar spesifikasi rekayasa panel PLC industri dengan mengacu pada arsitektur modular Siemens SIMATIC S7-1200 System Manual V4.7 (12/2024). Sumber: Siemens, SIMATIC S7-1200 System Manual V4.7 (2024).</p>
  <h4>Definisi &amp; notasi</h4><p><code>N_aktif</code>: jumlah titik sinyal terpakai; <code>N_pasang</code>: jumlah kanal terpasang termasuk spare; <code>S_spare</code>: rasio cadangan (umumnya 0,20).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung <code>N_pasang = ceil(N_aktif &times; (1 + S_spare))</code> lalu bulatkan ke kelipatan ukuran modul pabrikan (8, 16, atau 32 kanal untuk DI/DO; 4 atau 8 kanal untuk AI/AO).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Kebutuhan aktif <code>36 DI</code> memerlukan minimum <code>ceil(36 &times; 1,20) = 44</code> titik. Dengan modul 16 kanal, pasang <code>3 modul = 48 DI</code> (cadangan aktual <code>12/36 = 33,3%</code>). <strong>Latihan:</strong> Tentukan jumlah modul DO (8 kanal) dan AI (4 kanal) yang diperlukan untuk <code>19 DO</code> dan <code>10 AI</code> aktif dengan syarat spare minimal 20%.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup jumlah kanal; pemilihan tipe sinking/sourcing dan isolasi dibahas di Bab 2–3.</p>
  <h4>Keterkaitan</h4><p>Digunakan langsung pada studi kasus 12 feeder MCC di Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Membeli modul pas dengan jumlah sinyal awal sehingga satu sensor tambahan memaksa pengadaan rak ekstensi baru.</p>
  </details>
  <details>
  <summary><h3>F. Kriteria pemilihan PLC compact vs modular vs distributed I/O</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan trade-off biaya, keterawatan, dan jarak pengawatan antar-arsitektur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih arsitektur PLC yang paling ekonomis berdasarkan jumlah I/O dan jarak kabinet motor.</p>
  <h4>Poin bahasan</h4><p>Membahas evaluasi topologi terpusat vs I/O terdistribusi berbasis PROFIBUS DP/Modbus menurut Siemens SIMATIC S7-1200 System Manual V4.7 (12/2024) dan Schneider Electric TeSys Tera Guide. Sumber: Siemens, SIMATIC S7-1200 System Manual V4.7 (2024); Schneider Electric, TeSys Tera PROFIBUS DP Guide.</p>
  <h4>Definisi &amp; notasi</h4><p><code>L_k</code>: jarak rata-rata sinyal lapangan ke panel (m); <code>C_k</code>: biaya kabel kontrol terpasang per meter (Rp/m atau USD/m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan biaya kabel paralel <code>N &times; L_k &times; C_k</code> terhadap biaya satu remote I/O station + kabel bus ganda <code>2 &times; L_k &times; C_bus + C_RIO</code>.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk 40 sinyal sejauh <code>80 m</code>, kabel paralel <code>40 &times; 80 &times; USD 2 = USD 6.400</code>. Remote I/O berharga <code>USD 1.400</code> ditambah kabel bus <code>80 &times; USD 5 = USD 400</code> (total <code>USD 1.800</code>, hemat <code>USD 4.600</code>). <strong>Latihan:</strong> Hitung titik impas jarak (meter) antara pengawatan paralel 24 sinyal (USD 2/m per kabel) dan remote I/O seharga USD 900 dengan kabel bus USD 6/m.</p>
  <h4>Batas Cakupan</h4><p>Tidak membandingkan arsitektur DCS redundan berskala pabrik petrokimia.</p>
  <h4>Keterkaitan</h4><p>Menjembatani pembahasan komunikasi lapangan di Bab 11–14.</p>
  <h4>Kesalahan umum</h4><p>Menarik ratusan kabel sinyal analog/digital panjang tanpa menghitung rugi tegangan dan biaya instalasi conduit.</p>
  </details>
</details>


<details>
<summary><h2>Bab 2: Modul Digital Input (DI) dan Digital Output (DO) 24 VDC / 230 VAC</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan karakteristik kelistrikan kanal diskrit, polaritas sinking/sourcing, dan perhitungan batas arus beban output relay maupun transistor.</p>
  <details>
  <summary><h3>A. Rangkaian sinking (NPN) vs sourcing (PNP) pada Digital Input 24 VDC</h3></summary>
  <p><strong>Catatan:</strong> Menghindari kesalahan fatal salah polaritas antara sensor dan terminal common DI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memasangkan sensor PNP atau NPN dengan polaritas common modul DI yang benar dan menghitung arus input.</p>
  <h4>Poin bahasan</h4><p>Membahas konfigurasi terminal M/1M sinking dan sourcing pada modul DI 24 VDC sesuai Siemens SIMATIC S7-1200 System Manual V4.7 (12/2024). Sumber: Siemens, SIMATIC S7-1200 System Manual V4.7 (2024).</p>
  <h4>Definisi &amp; notasi</h4><p><code>R_in</code>: resistansi input tipikal modul DI (&Omega;); <code>I_in</code>: arus per kanal saat logika 1 (mA); <code>U_high</code>: ambang minimum tegangan logika 1 (V).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk sensor PNP (sourcing), hubungkan terminal common DI (1M) ke <code>0 VDC (M)</code>. Untuk sensor NPN (sinking), hubungkan common DI ke <code>+24 VDC</code>. Hitung arus input <code>I_in = U_suplai / R_in</code>.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Modul DI 24 VDC memiliki <code>R_in = 6 k&Omega;</code>; pada tegangan <code>24 V</code>, arus per kanal <code>I_in = 24 / 6.000 = 4,0 mA</code>. Jika tegangan turun ke <code>19,2 V</code>, arus turun ke <code>3,2 mA</code> (masih di atas ambang tipikal 2,0 mA). <strong>Latihan:</strong> Hitung arus input 16 kanal aktif bersamaan jika <code>U_suplai = 24,5 V</code> dan <code>R_in = 4,8 k&Omega;</code>.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas input 24 VDC standar Tipe 1/Tipe 3; input tegangan tinggi 230 VAC dibahas di Subbab 2B.</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan pengawatan sensor batas dan kontak bantu kontaktor MCC di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mencampur sensor PNP dan NPN pada satu grup common yang sama sehingga separuh kanal tidak terbaca.</p>
  </details>
  <details>
  <summary><h3>B. Karakteristik Digital Input 230 VAC dan efek arus bocor kapasitif</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan risiko tegangan induksi palsu pada kabel panjang 230 VAC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung arus bocor kapasitif kabel kontrol panjang dan menilai perlunya resistor beban (bleeder).</p>
  <h4>Poin bahasan</h4><p>Membahas batas ambang ON/OFF input AC dan efek kapasitansi antar-urat kabel berdasarkan Siemens SIMATIC S7-1200 System Manual V4.7 (12/2024). Sumber: Siemens, SIMATIC S7-1200 System Manual V4.7 (2024).</p>
  <h4>Definisi &amp; notasi</h4><p><code>C_k</code>: kapasitansi antar-konduktor (pF/m); <code>f</code>: frekuensi jaringan (Hz); <code>X_c</code>: reaktansi kapasitif (&Omega;); <code>I_bocor</code>: arus bocor ke input (mA).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung <code>C_tot = C_k &times; L</code>, lalu <code>X_c = 1 / (2&pi; f C_tot)</code> dan <code>I_bocor = U_AC / X_c</code>. Jika <code>I_bocor</code> mendekati ambang ON input AC, pasang resistor paralel atau migrasi ke 24 VDC.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Kabel 230 VAC, 50 Hz sepanjang <code>250 m</code> memiliki <code>C_k = 120 pF/m</code> sehingga <code>C_tot = 30 nF</code>. Reaktansi <code>X_c = 106,1 k&Omega;</code> menghasilkan arus bocor <code>I_bocor = 230 / 106.103 = 2,17 mA</code> (dapat menyalakan input AC sensitif). <strong>Latihan:</strong> Hitung <code>I_bocor</code> pada kabel <code>180 m</code> (<code>C_k = 100 pF/m</code>, <code>220 V</code>, <code>50 Hz</code>) dan tentukan batas daya resistor bleeder <code>22 k&Omega;</code> jika dipasang paralel.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada saluran sinyal AC frekuensi daya 50/60 Hz tanpa filter harmonisa.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan mengapa instalasi modern lebih memprioritaskan DI 24 VDC pada Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menganggap input AC yang menyala terus berasal dari kerusakan CPU padahal dipicu kapasitansi kabel panjang.</p>
  </details>
  <details>
  <summary><h3>C. Pengaturan filter input digital dan debounce kontak mekanis</h3></summary>
  <p><strong>Catatan:</strong> Menghilangkan pantulan kontak (contact bounce) tombol dan relai bantu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih waktu filter digital yang menghilangkan bounce sekaligus tidak memotong sinyal proses.</p>
  <h4>Poin bahasan</h4><p>Membahas parameter input delay filter (0,2–20 ms) sesuai Siemens SIMATIC S7-1200 System Manual V4.7 (12/2024). Sumber: Siemens, SIMATIC S7-1200 System Manual V4.7 (2024).</p>
  <h4>Definisi &amp; notasi</h4><p><code>t_bounce</code>: durasi pantulan kontak mekanis (ms); <code>t_filter</code>: setting filter digital DI (ms); <code>t_pulse</code>: lebar pulsa valid minimum (ms).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih <code>t_filter</code> memenuhi <code>t_bounce &lt; t_filter &lt; 0,5 &times; t_pulse</code> agar gangguan mekanis teredam penuh namun sinyal sah tetap lolos.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Kontak bantu kontaktor memiliki pantulan hingga <code>3,5 ms</code> dan pulsa status terpendek adalah <code>50 ms</code>. Pengaturan <code>t_filter = 6,4 ms</code> berada aman di antara <code>3,5 ms</code> dan <code>25 ms</code>. <strong>Latihan:</strong> Pilih setting filter paling tepat dari pilihan <code>{0,8; 3,2; 6,4; 12,8; 20 ms}</code> untuk tombol tekan dengan <code>t_bounce = 5 ms</code> dan durasi tekan minimum <code>100 ms</code>.</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku untuk input encoder berkecepatan tinggi yang memerlukan filter sub-mikrodetik.</p>
  <h4>Keterkaitan</h4><p>Langsung terkait dengan syarat lebar pulsa siklus scan pada Subbab 1C.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan filter input di 0,2 ms untuk sakelar mekanis sehingga satu penekanan tombol terbaca sebagai 3–5 pulsa pada counter.</p>
  </details>
  <details>
  <summary><h3>D. Digital Output Relay vs Transistor (Solid State) dan batas arus</h3></summary>
  <p><strong>Catatan:</strong> Memilih tipe output sesuai frekuensi switching dan jenis beban.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan umur mekanis relay terhadap kecepatan switching transistor serta menghitung arus grup maksimum.</p>
  <h4>Poin bahasan</h4><p>Membahas rating kontak relay 2 A dan transistor 0,5 A pada modul DO sesuai Siemens SIMATIC S7-1200 System Manual V4.7 (12/2024). Sumber: Siemens, SIMATIC S7-1200 System Manual V4.7 (2024).</p>
  <h4>Definisi &amp; notasi</h4><p><code>N_ops</code>: jumlah operasi per jam; <code>N_life</code>: umur mekanis/elektrik relay (siklus); <code>I_grup</code>: arus total per common output (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>Perkirakan umur relay dalam tahun: <code>T_umur = N_life / (N_ops &times; 24 &times; 365)</code>. Pastikan pula arus per kanal dan total arus satu grup common tidak melampaui rating pabrikan.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Output relay berumur elektrik <code>100.000 siklus</code> dipakai memicu katup solenoid <code>120 kali/jam</code> pada operasi 24/7: umurnya hanya <code>100.000 / (120 &times; 8.760) = 0,095 tahun</code> (~35 hari). Untuk siklus cepat, wajib pakai output transistor. <strong>Latihan:</strong> Hitung umur relay (<code>250.000 siklus</code>) bila dipakai mengontrol pompa <code>6 kali/jam</code> selama <code>12 jam/hari</code>, <code>300 hari/tahun</code>.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada beban kumparan kontaktor, lampu indikator, dan solenoid tegangan rendah.</p>
  <h4>Keterkaitan</h4><p>Mempengaruhi pemilihan relai perantara (interposing relay) pada integrasi MCC Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan beban induktif 2 A langsung ke DO transistor 0,5 A atau memakai DO relay untuk modulasi PWM cepat.</p>
  </details>
  <details>
  <summary><h3>E. Proteksi beban induktif: dioda flyback, RC snubber, dan varistor MOV</h3></summary>
  <p><strong>Catatan:</strong> Mencegah lonjakan tegangan balik yang merusak kontak relay dan transistor DO.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung arus puncak dan energi tersimpan pada kumparan relai DC/AC serta memilih komponen peredam.</p>
  <h4>Poin bahasan</h4><p>Membahas hukum induksi balik dan pemasangan dioda freewheeling/MOV sesuai Siemens SIMATIC S7-1200 System Manual V4.7 (12/2024). Sumber: Siemens, SIMATIC S7-1200 System Manual V4.7 (2024).</p>
  <h4>Definisi &amp; notasi</h4><p><code>L</code>: induktansi kumparan (H); <code>I</code>: arus kerja kumparan (A); <code>E</code>: energi magnetik tersimpan (J); <code>t_off</code>: waktu pemutusan arus (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung energi tersimpan <code>E = 0,5 &times; L &times; I^2</code>. Untuk beban DC gunakan dioda flyback antiparalel ber-rating tegangan &ge;2&times; tegangan suplai; untuk beban AC gunakan RC snubber atau varistor MOV.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Kumparan solenoid 24 VDC dengan <code>L = 0,18 H</code> dan <code>I = 0,5 A</code> menyimpan energi <code>E = 0,5 &times; 0,18 &times; 0,25 = 0,0225 J</code> (22,5 mJ). Tanpa dioda, jika arus terputus dalam <code>0,2 ms</code>, lonjakan induksi mencapai <code>V = L &times; dI/dt = 0,18 &times; (0,5/0,0002) = 450 V</code>. <strong>Latihan:</strong> Hitung energi magnetik dan perkiraan tegangan balik bila <code>L = 0,30 H</code>, <code>I = 0,35 A</code>, dan <code>t_off = 0,5 ms</code>.</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk beban kumparan kecil pada panel kontrol PLC.</p>
  <h4>Keterkaitan</h4><p>Menjaga keandalan sistem pengawatan 24 VDC di Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Memasang dioda flyback pada beban 230 VAC sehingga terjadi hubung singkat saat setengah siklus negatif.</p>
  </details>
</details>


<details>
<summary><h2>Bab 3: Modul Analog Input (AI) dan Analog Output (AO) 4–20 mA / 0–10 V</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas konversi ADC/DAC, skala baku Siemens 0–27648, resolusi bit, dan kompensasi rugi beban loop arus.</p>
  <details>
  <summary><h3>A. Standar sinyal 4–20 mA vs 0–10 V dan keunggulan live-zero</h3></summary>
  <p><strong>Catatan:</strong> Memilih jenis sinyal analog berdasarkan jarak transmisi dan deteksi kabel putus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan ketahanan noise serta menghitung jatuh tegangan pada loop 0–10 V dibandingkan loop arus 4–20 mA.</p>
  <h4>Poin bahasan</h4><p>Membahas keunggulan live-zero 4 mA untuk deteksi wire-break sesuai Siemens SIMATIC S7-1200 System Manual V4.7 (12/2024). Sumber: Siemens, SIMATIC S7-1200 System Manual V4.7 (2024).</p>
  <h4>Definisi &amp; notasi</h4><p><code>R_k</code>: resistansi kabel dua arah (&Omega;); <code>R_in</code>: impedansi input AI (&Omega;); <code>U_drop</code>: jatuh tegangan kabel (V).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada sinyal 0–10 V, hitung galat tegangan akibat kabel: <code>%galat = R_k / (R_k + R_in) &times; 100%</code>. Pada sinyal 4–20 mA, arus tetap terjaga selama tegangan loop mencukupi.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Kabel sepanjang 150 m (pulang-pergi 300 m, <code>R_k = 10,8 &Omega;</code>) dihubungkan ke input 0–10 V berimpedansi <code>100 k&Omega;</code> memberi galat <code>0,01%</code>, tetapi jika terhubung ke beban <code>1 k&Omega;</code> galat melonjak ke <code>10,8/1010,8 = 1,07%</code>. Pada 4–20 mA, putus kabel terbaca <code>0 mA</code> (alarm). <strong>Latihan:</strong> Hitung batas resistansi kabel maksimum agar galat pembacaan 0–10 V tetap &le;0,2% pada impedansi input <code>10 k&Omega;</code>.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas protokol komunikasi digital HART di atas loop 4–20 mA.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pemilihan sensor level, tekanan, dan arus motor pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Memakai sinyal 0–20 mA tanpa live-zero sehingga sensor mati atau kabel putus tampak seperti nilai nol yang normal.</p>
  </details>
  <details>
  <summary><h3>B. Konversi nilai mentah integer (0–27648) ke satuan teknik (EU)</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan rumus normalisasi dan penskalaan linier pada PLC industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung nilai raw integer ADC untuk sembarang arus 4–20 mA dan mengonversinya ke bar, °C, atau ampere.</p>
  <h4>Poin bahasan</h4><p>Membahas rentang nominal integer 0–27648 (dan batas overflow 32767) berdasarkan Siemens SIMATIC S7-1200 System Manual V4.7 (12/2024). Sumber: Siemens, SIMATIC S7-1200 System Manual V4.7 (2024).</p>
  <h4>Definisi &amp; notasi</h4><p><code>N_raw</code>: nilai integer ADC (0–27648 untuk 4–20 mA); <code>EU_min</code>, <code>EU_max</code>: batas bawah dan atas satuan teknik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung nilai normalisasi <code>x = N_raw / 27648</code>, lalu <code>EU = EU_min + x &times; (EU_max - EU_min)</code>. Untuk arus: <code>I_mA = 4 + 16 &times; (N_raw / 27648)</code>.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pemancar tekanan <code>0–16 bar</code> (4–20 mA) menghasilkan nilai raw <code>17.280</code>. Rasio normalisasi <code>17.280 / 27.648 = 0,625</code>; sehingga tekanan terbaca <code>10,00 bar</code> dan arus loop <code>14,00 mA</code>. <strong>Latihan:</strong> Tentukan <code>N_raw</code> dan <code>I_mA</code> apabila sensor suhu <code>-20 hingga +130 &deg;C</code> mengukur <code>85 &deg;C</code>.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada rentang nominal bipolar/unipolar linier tanpa kurva termokopel nonlinier.</p>
  <h4>Keterkaitan</h4><p>Diimplementasikan langsung sebagai blok fungsi `NORM_X`/`SCALE_X` di Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Membagi <code>N_raw</code> dengan <code>32767</code> alih-alih <code>27648</code> sehingga pembacaan seluruh sensor meleset sebesar 15,6%.</p>
  </details>
  <details>
  <summary><h3>C. Resolusi bit ADC dan langkah kuantisasi terkecil</h3></summary>
  <p><strong>Catatan:</strong> Menilai ketelitian pembacaan sinyal analog berdasarkan jumlah bit modul AI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung jumlah level diskrit dan resolusi fisik terkecil dari modul ADC 10-bit, 12-bit, atau 16-bit.</p>
  <h4>Poin bahasan</h4><p>Membahas resolusi konverter A/D pada modul analog industri menurut Siemens SIMATIC S7-1200 System Manual V4.7 (12/2024). Sumber: Siemens, SIMATIC S7-1200 System Manual V4.7 (2024).</p>
  <h4>Definisi &amp; notasi</h4><p><code>n</code>: jumlah bit resolusi efektif ADC; <code>L_step</code>: ukuran langkah kuantisasi (mA atau EU).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung jumlah tingkat <code>2^n</code> dan resolusi fisik <code>L_step = (EU_max - EU_min) / (2^n - 1)</code>.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Sensor arus motor <code>0–250 A</code> dibaca modul AI 12-bit (<code>4.095</code> langkah): resolusi terkecilnya <code>250 / 4.095 = 0,061 A</code> per bit. Pada modul 10-bit (<code>1.023</code> langkah), resolusinya <code>0,244 A</code> per bit. <strong>Latihan:</strong> Hitung resolusi suhu (&deg;C/bit) untuk rentang <code>0–500 &deg;C</code> menggunakan modul AI 14-bit.</p>
  <h4>Batas Cakupan</h4><p>Belum memperhitungkan noise termal, drift suhu, dan ketidaklinearan sensor.</p>
  <h4>Keterkaitan</h4><p>Menentukan pilihan spesifikasi kartu AI pada dokumen pembelian proyek.</p>
  <h4>Kesalahan umum</h4><p>Menganggap resolusi bit tinggi otomatis menjamin akurasi sensor jika tidak memperhitungkan akurasi transmitter.</p>
  </details>
  <details>
  <summary><h3>D. Perhitungan beban loop maksimum (loop resistance budget) 4–20 mA</h3></summary>
  <p><strong>Catatan:</strong> Memastikan catu daya loop 24 VDC sanggup mendorong 20 mA melewati semua beban seri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi apakah tegangan suplai loop cukup untuk kabel panjang, modul AI, dan isolator sinyal.</p>
  <h4>Poin bahasan</h4><p>Membahas analisis tegangan loop 2-wire transmitter dengan resistansi beban modul AI (umumnya 250–500 &Omega;) sesuai Siemens SIMATIC S7-1200 System Manual V4.7 (12/2024). Sumber: Siemens, SIMATIC S7-1200 System Manual V4.7 (2024).</p>
  <h4>Definisi &amp; notasi</h4><p><code>U_psu</code>: tegangan suplai loop (V); <code>U_min,tx</code>: tegangan kerja minimum transmitter (V); <code>R_AI</code>: impedansi input AI (&Omega;); <code>R_max</code>: batas resistansi loop (&Omega;).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung <code>R_max = (U_psu - U_min,tx) / 0,020</code>, lalu pastikan <code>R_k + R_AI + R_isolator &le; R_max</code>.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Transmitter 2-wire butuh <code>U_min,tx = 12 V</code> pada suplai <code>24 VDC</code>. Batas resistansi total loop <code>R_max = (24 - 12) / 0,020 = 600 &Omega;</code>. Dengan modul AI <code>250 &Omega;</code> dan kabel <code>120 &Omega;</code> (total <code>370 &Omega;</code>), tersisa margin <code>230 &Omega;</code> (LULUS). <strong>Latihan:</strong> Cek apakah loop lulus bila ditambah isolator <code>250 &Omega;</code> pada sistem yang sama.</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk transmitter pasif 2-wire; konfigurasi aktif 4-wire menggunakan suplai terpisah.</p>
  <h4>Keterkaitan</h4><p>Melengkapi perencanaan catu daya panel PLC pada Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan terlalu banyak indikator seri ke satu loop 4–20 mA sehingga pembacaan jenuh di 15–16 mA.</p>
  </details>
  <details>
  <summary><h3>E. Pengawatan Analog Output (AO) 4–20 mA ke VFD dan katup kendali</h3></summary>
  <p><strong>Catatan:</strong> Mengatur mode fail-safe output analog ketika PLC berhenti (STOP).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung nilai raw AO untuk setpoint tertentu dan menetapkan nilai fallback aman saat gangguan CPU.</p>
  <h4>Poin bahasan</h4><p>Membahas konfigurasi output analog 4–20 mA dan perilaku saat CPU STOP berdasarkan Siemens SIMATIC S7-1200 System Manual V4.7 (12/2024). Sumber: Siemens, SIMATIC S7-1200 System Manual V4.7 (2024).</p>
  <h4>Definisi &amp; notasi</h4><p><code>SP</code>: setpoint proses atau frekuensi VFD (Hz); <code>N_out</code>: integer dikirim ke register AO.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung <code>N_out = round(27648 &times; (SP - SP_min) / (SP_max - SP_min))</code>. Pastikan beban input VFD tidak melebihi batas impedansi maksimum modul AO (biasanya 500–600 &Omega;).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Mengirim setpoint <code>35 Hz</code> ke VFD berentang <code>0–50 Hz</code> via AO 4–20 mA memerlukan <code>N_out = round(27648 &times; 35 / 50) = 19.354</code> (arus output <code>15,20 mA</code>). <strong>Latihan:</strong> Hitung nilai <code>N_out</code> dan arus output AO untuk membuka katup kendali pada posisi <code>65%</code> (rentang 0–100%).</p>
  <h4>Batas Cakupan</h4><p>Integrasi logika PID lanjutan tidak dibahas mendalam karena fokus pada monitoring MCC dan kontrol diskrit.</p>
  <h4>Keterkaitan</h4><p>Berkaitan dengan pemantauan kecepatan VFD di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan AO mempertahankan nilai terakhir (hold last value) saat CPU STOP pada pompa bertekanan tinggi yang seharusnya turun ke 0%.</p>
  </details>
  <details>
  <summary><h3>F. Deteksi overflow, underflow, dan kabel putus pada diagnostik AI</h3></summary>
  <p><strong>Catatan:</strong> Membedakan kondisi gangguan sensor dari batas proses ekstrem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menetapkan ambang integer alarm kabel putus (&lt;3,6 mA) dan over-range (&gt;21 mA) di program PLC.</p>
  <h4>Poin bahasan</h4><p>Membahas tabel rentang nilai integer diagnostik (underflow/overflow) pada Siemens SIMATIC S7-1200 System Manual V4.7 (12/2024). Sumber: Siemens, SIMATIC S7-1200 System Manual V4.7 (2024).</p>
  <h4>Definisi &amp; notasi</h4><p><code>N_raw</code>: nilai integer aktual; batas <code>4–20 mA</code> = <code>0–27648</code>; <code>1 mA = 1728</code> unit raw.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk arus <code>I &lt; 4 mA</code>, hitung <code>N_raw = (I - 4) &times; 1728</code>. Gunakan ambang alarm wire-break pada <code>3,6 mA</code> (<code>N_raw = -691</code>) dan saturasi atas <code>21,0 mA</code> (<code>N_raw = 29376</code>).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pembacaan <code>N_raw = -1.728</code> menunjukkan arus turun ke <code>3,0 mA</code> (indikasi gangguan sensor atau loop terbuka). <strong>Latihan:</strong> Hitung arus loop (mA) apabila modul AI membaca <code>N_raw = 30.240</code> dan tentukan apakah termasuk rentang over-range normal atau overflow.</p>
  <h4>Batas Cakupan</h4><p>Ambang diagnostik mengacu pada konvensi NAMUR NE43 (3,6 mA / 21 mA).</p>
  <h4>Keterkaitan</h4><p>Dipakai langsung untuk memicu alarm prioritas tinggi HMI ISA-101 pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan tanda negatif pada integer bertanda (INT) sehingga kabel putus terbaca sebagai angka acak.</p>
  </details>
</details>


<details>
<summary><h2>Bab 4: Pengawatan Panel PLC, Catu Daya 24 VDC, dan Grounding Sinyal</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas perhitungan daya PSU, segregasi jalur kabel daya vs sinyal, dan teknik pentanahan bebas gangguan EMC.</p>
  <details>
  <summary><h3>A. Sizing catu daya 24 VDC (SMPS) termasuk margin dan lonjakan start</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kapasitas arus PSU agar tidak drop saat seluruh solenoid aktif serentak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjumlahkan seluruh beban 24 VDC panel dan menentukan rating PSU standar dengan faktor keamanan.</p>
  <h4>Poin bahasan</h4><p>Membahas estimasi beban daya 24 VDC untuk CPU, modul I/O, HMI, dan relai berdasarkan Siemens SIMATIC S7-1200 System Manual V4.7 (12/2024). Sumber: Siemens, SIMATIC S7-1200 System Manual V4.7 (2024).</p>
  <h4>Definisi &amp; notasi</h4><p><code>I_tot</code>: jumlah arus beban 24 VDC (A); <code>k_m</code>: faktor margin ekspansi (umumnya 1,25–1,35).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung <code>P_PSU = 24 &times; I_tot &times; k_m</code> lalu pilih kapasitas PSU standar terdekat di atasnya (misalnya 2,5 A; 5 A; 10 A; atau 20 A).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Beban panel terdiri dari CPU+I/O (<code>1,2 A</code>), panel HMI 10 inci (<code>0,8 A</code>), 24 input aktif (<code>0,12 A</code>), dan 12 relai bantu aktif (<code>0,60 A</code>), total <code>I_tot = 2,72 A</code>. Dengan margin 30%, <code>I_PSU = 3,54 A</code> (pilih PSU <code>5 A / 120 W</code>). <strong>Latihan:</strong> Tentukan rating PSU (A dan W) untuk beban <code>CPU 1,5 A</code>, <code>HMI 1,1 A</code>, <code>sensor 0,9 A</code>, dan <code>solenoid 3,2 A</code> dengan margin 25%.</p>
  <h4>Batas Cakupan</h4><p>Belum memperhitungkan durasi backup baterai UPS 24 VDC (dibahas pada Subbab 4B).</p>
  <h4>Keterkaitan</h4><p>Mendukung operasi stabil jaringan MCC di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Memakai PSU 24 VDC pas 100% beban sehingga saat suhu panel mencapai 50 °C PSU melakukan derating dan mematikan PLC.</p>
  </details>
  <details>
  <summary><h3>B. Waktu cadang UPS 24 VDC untuk shutdown terkendali</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kapasitas baterai (Ah) agar PLC dan SCADA sempat menyimpan log saat listrik padam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan kapasitas aki/baterai UPS 24 VDC dengan mempertimbangkan efisiensi inverter dan kedalaman pengosongan.</p>
  <h4>Poin bahasan</h4><p>Membahas perhitungan cadangan daya 24 VDC untuk pencatatan alarm saat padam listrik mengacu praktik panel PLC Siemens SIMATIC S7-1200 System Manual V4.7 (12/2024). Sumber: Siemens, SIMATIC S7-1200 System Manual V4.7 (2024).</p>
  <h4>Definisi &amp; notasi</h4><p><code>I_beban</code>: arus kritis saat padam (A); <code>t_backup</code>: waktu cadang (jam); <code>DoD</code>: Depth of Discharge maksimum baterai (umumnya 0,80).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung <code>C_Ah = (I_beban &times; t_backup) / (DoD &times; &eta;_UPS)</code> lalu tambahkan faktor penuaan 1,25.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Beban kritis PLC+switch+HMI menarik <code>2,4 A</code> dengan target backup <code>0,5 jam</code> (30 menit), <code>DoD = 0,80</code>, <code>&eta; = 0,90</code>. Kapasitas minimum <code>(2,4 &times; 0,5) / 0,72 = 1,67 Ah</code>; dengan faktor penuaan 1,25 menjadi <code>2,08 Ah</code> (pilih <code>2,5–3,2 Ah</code>). <strong>Latihan:</strong> Hitung kapasitas baterai minimum untuk beban <code>4,0 A</code> selama <code>15 menit</code> dengan <code>DoD = 0,75</code> dan efisiensi <code>0,88</code>.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup UPS AC sentral untuk seluruh ruang kontrol.</p>
  <h4>Keterkaitan</h4><p>Berhubungan dengan kestabilan logging alarm SCADA di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menghitung kapasitas baterai hanya dari arus nominal tanpa faktor DoD dan penuaan sehingga baterai cepat drop.</p>
  </details>
  <details>
  <summary><h3>C. Segregasi jalur kabel daya 400 VAC, kontrol, dan sinyal analog/bus</h3></summary>
  <p><strong>Catatan:</strong> Mencegah kopling induktif dan kapasitif dari kabel motor VFD ke kabel sinyal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan jarak pemisah minimum antar-duct kabel sesuai kelas tegangan di dalam panel dan tray.</p>
  <h4>Poin bahasan</h4><p>Membahas praktik pemisahan EMC antara kabel daya dan kabel komunikasi/analog berdasarkan PROFIBUS Installation Guideline V1.14 (2015) dan Siemens SIMATIC S7-1200 System Manual V4.7 (12/2024). Sumber: PROFIBUS International, Installation Guideline V1.14 (2015); Siemens, SIMATIC S7-1200 System Manual V4.7 (2024).</p>
  <h4>Definisi &amp; notasi</h4><p><code>d_min</code>: jarak pemisah minimum antar-berkas kabel (mm); sudut persilangan wajib <code>90&deg;</code>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pisahkan kabel analog/PROFIBUS minimal <code>100–200 mm</code> dari kabel daya 400 VAC (atau gunakan sekat logam terpentanahan). Jika terpaksa bersilangan, lakukan tegak lurus <code>90&deg;</code>.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada panel lebar 800 mm, jalur kabel motor 400 VAC diletakkan di duct sisi kiri (<code>x = 50 mm</code>) dan kabel analog/PROFIBUS di duct sisi kanan (<code>x = 700 mm</code>) dengan jarak bersih <code>650 mm</code> (jauh melampaui syarat 200 mm). <strong>Latihan:</strong> Jika satu duct selebar <code>120 mm</code> hanya terisi 40% dan Anda ingin menempatkan kabel 24 VDC bersama kabel 400 VAC, jelaskan batas fisik pemisah yang wajib ditambahkan.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada pengawatan dalam panel PLC dan tray koridor MCC.</p>
  <h4>Keterkaitan</h4><p>Sangat menentukan kestabilan sinyal PROFIBUS DP di Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menyatukan kabel 4–20 mA dan kabel keluaran VFD dalam satu trunking plastik sehingga pembacaan sensor berfluktuasi liar.</p>
  </details>
  <details>
  <summary><h3>D. Teknik pentanahan (grounding) pelindung kabel (shield) satu sisi vs dua sisi</h3></summary>
  <p><strong>Catatan:</strong> Menghilangkan ground loop pada sinyal analog sekaligus melindungi komunikasi frekuensi tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih terminasi shield satu sisi untuk 4–20 mA frekuensi rendah dan dua sisi 360° untuk PROFIBUS/Ethernet.</p>
  <h4>Poin bahasan</h4><p>Membahas perbedaan pentanahan shield berdasarkan frekuensi sinyal sesuai PROFIBUS Installation Guideline V1.14 (2015). Sumber: PROFIBUS International, Installation Guideline V1.14 (2015).</p>
  <h4>Definisi &amp; notasi</h4><p><code>Z_ground</code>: impedansi bumi (&Omega;); <code>&Delta;U_PE</code>: beda potensial bumi antar-panel (V).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk analog 4–20 mA frekuensi rendah, hubungkan shield di satu sisi (sisi panel PLC) guna memutus arus ground loop 50 Hz. Untuk PROFIBUS DP (&ge;1,5 Mbps), klem shield 360° pada kedua ujung melalui ikatan potensial yang setara.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Beda potensial bumi <code>0,5 V</code> antar-dua panel melalui shield beresistansi <code>0,2 &Omega;</code> menghasilkan arus ground loop <code>0,5 / 0,2 = 2,5 A</code> yang merusak akurasi 4–20 mA. Memutus satu ujung shield menghilangkan arus ini menjadi <code>0 A</code>. <strong>Latihan:</strong> Jelaskan risiko jika shield kabel PROFIBUS DP 12 Mbps hanya diterminasi pada satu ujung menggunakan kawat pigtail panjang 15 cm.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sistem penangkal petir gedung.</p>
  <h4>Keterkaitan</h4><p>Mengurangi error CRC pada komunikasi Modbus/PROFIBUS di Bab 11–13.</p>
  <h4>Kesalahan umum</h4><p>Memakai sambungan kawat pigtail tipis panjang untuk shield PROFIBUS sehingga efektivitas perisai EMC hilang di frekuensi MHz.</p>
  </details>
  <details>
  <summary><h3>E. Disipasi panas internal panel PLC dan sizing kipas ventilasi</h3></summary>
  <p><strong>Catatan:</strong> Menjaga suhu ruang panel di bawah batas kerja CPU dan PSU (umumnya 50 °C).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung total disipasi panas komponen panel dan menentukan laju aliran udara kipas (m³/jam).</p>
  <h4>Poin bahasan</h4><p>Membahas keseimbangan termal panel tertutup berdasarkan disipasi daya modul pada Siemens SIMATIC S7-1200 System Manual V4.7 (12/2024). Sumber: Siemens, SIMATIC S7-1200 System Manual V4.7 (2024).</p>
  <h4>Definisi &amp; notasi</h4><p><code>P_loss</code>: total panas komponen (W); <code>&Delta;T</code>: selisih suhu internal maksimum terhadap ambien (K); <code>V_dot</code>: aliran udara kipas (m&sup3;/jam).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan rumus standar pendinginan paksa udara permukaan laut: <code>V_dot = 3,1 &times; P_loss / &Delta;T</code> (dalam m&sup3;/jam).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Panel berisi PSU 120 W (efisiensi 88%, rugi <code>16,4 W</code>), CPU+I/O (<code>28 W</code>), switch (<code>12 W</code>), dan relai (<code>18,6 W</code>), total <code>P_loss = 75 W</code>. Pada ambien 35 °C dan target dalam 45 °C (<code>&Delta;T = 10 K</code>), aliran udara minimum <code>V_dot = 3,1 &times; 75 / 10 = 23,25 m&sup3;/jam</code>. <strong>Latihan:</strong> Hitung aliran udara kipas minimum bila <code>P_loss = 140 W</code>, suhu ambien 38 °C, dan batas internal 50 °C.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada tekanan udara normal dekat permukaan laut; koreksi ketinggian &gt;1.000 m memerlukan debit lebih besar.</p>
  <h4>Keterkaitan</h4><p>Menutup perancangan perangkat keras sebelum masuk pemrograman Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan rugi daya PSU dan switch jaringan sehingga CPU mengalami thermal fault di ruang panel tanpa ventilasi.</p>
  </details>
</details>


<details>
<summary><h2>Bab 5: Dasar Pemrograman Ladder Diagram (LD) IEC 61131-3</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas sintaks baku Ladder Diagram, logika kontak dan coil, latching, edge detection, dan pencegahan double coil.</p>
  <details>
  <summary><h3>A. Kontak NO/NC, coil standar, dan hubungan dengan input lapangan</h3></summary>
  <p><strong>Catatan:</strong> Membedakan logika fail-safe tombol Stop NC di lapangan dari instruksi kontak di program.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerjemahkan wiring tombol NC/NO ke instruksi kontak LD yang menghasilkan kondisi STOP fail-safe.</p>
  <h4>Poin bahasan</h4><p>Membahas semantik grafis LD sesuai IEC 61131-3:2025. Sumber: IEC 61131-3:2025.</p>
  <h4>Definisi &amp; notasi</h4><p><code>--| |--</code>: kontak Normally Open (NO); <code>--|/|--</code>: kontak Normally Closed (NC); <code>--( )--</code>: output coil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tombol Stop fisik wajib dikawati NC (saat normal mengalirkan 24 VDC = logika 1). Di program LD, gunakan instruksi kontak <code>--| |--</code> (NO) sehingga jika kabel putus (logika 0), rangkaian otomatis berhenti.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Dengan tombol Stop NC (logika 1 saat sehat), Start NO (logika 1 saat ditekan), dan motor Q0.0, maka Start OR Q0.0 diserikan dengan <code>--| |-- Stop</code>. Saat kabel Stop putus, nilai input menjadi 0 dan Q0.0 langsung mati. <strong>Latihan:</strong> Tuliskan ekspresi Boolean dan tentukan status motor Q0.0 jika seseorang keliru memakai instruksi NC <code>--|/|--</code> untuk tombol Stop NC fisik.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada logika diskrit dasar IEC 61131-3.</p>
  <h4>Keterkaitan</h4><p>Dipakai langsung dalam penyusunan rangkaian start/stop motor Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan kontak NC dalam program untuk tombol Stop NC fisik sehingga motor justru baru menyala ketika kabel Stop putus.</p>
  </details>
  <details>
  <summary><h3>B. Rangkaian latching (seal-in) vs instruksi Set/Reset (SR/RS)</h3></summary>
  <p><strong>Catatan:</strong> Memilih mekanisme penahan memori status yang aman terhadap gangguan listrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan perilaku latch seal-in terhadap flip-flop SR (reset dominant) dan RS (set dominant).</p>
  <h4>Poin bahasan</h4><p>Membahas function block bistabil baku SR/RS menurut IEC 61131-3:2025. Sumber: IEC 61131-3:2025.</p>
  <h4>Definisi &amp; notasi</h4><p><code>SR</code>: dominan Reset (jika S=1 dan R=1 maka Q=0); <code>RS</code>: dominan Set (jika S=1 dan R=1 maka Q=1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk kontrol motor dan pengaman, utamakan blok dominan Reset (<code>SR</code>) atau seal-in dengan syarat Stop seri agar perintah berhenti selalu menang saat kedua sinyal aktif bersamaan.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Jika tombol Start lengket (<code>S = 1</code>) dan operator menekan Stop (<code>R = 1</code>), blok <code>SR</code> menghasilkan <code>Q = 0</code> (motor berhenti aman), sedangkan blok <code>RS</code> menghasilkan <code>Q = 1</code> (berbahaya). <strong>Latihan:</strong> Susun tabel kebenaran 4 baris lengkap untuk perbandingan keluaran <code>SR</code> dan <code>RS</code> ketika kondisi input biner berganti dari (1,0) ke (1,1) lalu (0,0).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas memori retentif saat daya hilang secara penuh (dirinci pada Subbab 5C).</p>
  <h4>Keterkaitan</h4><p>Menjadi aturan keselamatan pemrograman Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Memakai bit Set yang lupa di-Reset pada cabang lain sehingga motor terus berjalan meski kondisi izin hilang.</p>
  </details>
  <details>
  <summary><h3>C. Deteksi sisi naik (R_TRIG) dan sisi turun (F_TRIG)</h3></summary>
  <p><strong>Catatan:</strong> Menangkap transisi logika satu-scan untuk pencacahan dan toggle.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan blok deteksi tepi positif dan negatif agar aksi hanya dieksekusi tepat satu kali per penekanan.</p>
  <h4>Poin bahasan</h4><p>Membahas elemen deteksi transisi sinyal pada IEC 61131-3:2025. Sumber: IEC 61131-3:2025.</p>
  <h4>Definisi &amp; notasi</h4><p><code>R_TRIG</code>: menghasilkan pulsa 1 selama tepat 1 scan saat input 0&rarr;1; <code>F_TRIG</code>: saat 1&rarr;0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Setiap instansiasi <code>R_TRIG</code> wajib memiliki tag memori status sebelumnya (<code>M_prev</code>) yang unik dan tidak boleh dipakai ulang di jaringan lain.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Jika tombol hitung ditekan selama <code>400 ms</code> pada PLC dengan <code>T_scan = 8 ms</code>, tanpa <code>R_TRIG</code> nilai counter melonjak <code>50</code> kali; dengan <code>R_TRIG</code> counter hanya bertambah tepat <code>1</code>. <strong>Latihan:</strong> Berapa kali sebuah variabel integer terinkrementasi jika sinyal sensor aktif selama <code>1,2 s</code> pada <code>T_scan = 15 ms</code> tanpa edge detection?</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku pada sinyal yang memenuhi batas lebar pulsa minimum Subbab 1C.</p>
  <h4>Keterkaitan</h4><p>Digunakan bersama counter Bab 6 dan pengurutan langkah Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Memakai satu bit memori <code>M_prev</code> yang sama untuk dua instruksi <code>R_TRIG</code> sehingga deteksi tepi saling menimpa.</p>
  </details>
  <details>
  <summary><h3>D. Bahaya double coil (multiple writes) dan urutan evaluasi rung</h3></summary>
  <p><strong>Catatan:</strong> Mencegah konflik penulisan output yang memicu perilaku satu-scan acak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi kesalahan double coil dan mengonsolidasikannya menjadi satu jaringan output tunggal.</p>
  <h4>Poin bahasan</h4><p>Membahas evaluasi top-to-bottom left-to-right dan bahaya multiple writes berdasarkan IEC 61131-3:2025 dan PLCprogramming.io (2026). Sumber: IEC 61131-3:2025; PLCprogramming.io (2026).</p>
  <h4>Definisi &amp; notasi</h4><p><code>Last-write-wins</code>: pada fase PIQ akhir scan, hanya nilai penulisan coil terakhir yang dikirim ke terminal fisik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gabungkan seluruh kondisi penggerak satu output fisik melalui bit perantara internal (<code>Mode_Auto</code>, <code>Mode_Man</code>) lalu gerakkan coil fisik tepat satu kali.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Jika Rung 3 menulis <code>Q0.1 = 1</code> (Mode Auto) dan Rung 14 menulis <code>Q0.1 = 0</code> (Mode Manual tidak aktif), maka PIQ mengirim <code>0</code> meskipun Auto sedang aktif. <strong>Latihan:</strong> Rancang ulang logika kontrol katup <code>Q0.4</code> dari dua jaringan terpisah (Auto dan Manual) menggunakan dua bit perantara agar bebas double coil.</p>
  <h4>Batas Cakupan</h4><p>Pengecualian terkendali hanya berlaku untuk pasangan Set/Reset terpisah yang terdokumentasi jelas.</p>
  <h4>Keterkaitan</h4><p>Menjadi cek wajib audit kode FAT di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan rung darurat di bagian akhir program tanpa menyadari rung tersebut selalu menimpa logika utama di atasnya.</p>
  </details>
  <details>
  <summary><h3>E. Organisasi program berbasis tag simbolik dan konvensi penamaan</h3></summary>
  <p><strong>Catatan:</strong> Mempercepat pembacaan dan perawatan kode PLC oleh teknisi pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang skema penamaan tag yang konsisten untuk sinyal DI, DO, AI, AO, dan alarm MCC.</p>
  <h4>Poin bahasan</h4><p>Membahas struktur variabel global/lokal serta tipe data IEC 61131-3:2025. Sumber: IEC 61131-3:2025.</p>
  <h4>Definisi &amp; notasi</h4><p>Format contoh: <code>[Area]_[TagAlat]_[Tipe]_[Fungsi]</code>, misalnya <code>PMP01_DI_RunFB</code>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hindari penggunaan alamat absolut tanpa simbol; pisahkan prefiks <code>DI_</code>, <code>DO_</code>, <code>AI_</code>, <code>AO_</code>, <code>CMD_</code>, <code>STS_</code>, dan <code>ALM_</code> agar mudah disinkronkan ke SCADA.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk 12 feeder MCC, masing-masing memiliki 8 tag terstandar sehingga seluruh tabel berisi <code>12 &times; 8 = 96</code> tag seragam yang siap diimpor langsung ke basis data SCADA. <strong>Latihan:</strong> Buat 5 nama tag simbolik konsisten untuk pompa pendingin <code>CWP-03</code> (perintah start, umpan balik jalan, trip overload, arus fasa, dan alarm gangguan komunikasi).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada keterbacaan proyek industri tanpa mengikat pada satu merek IDE saja.</p>
  <h4>Keterkaitan</h4><p>Memudahkan pemetaan tag HMI/SCADA pada Bab 15–17.</p>
  <h4>Kesalahan umum</h4><p>Menamai tag secara acak seperti <code>M10.1</code> atau <code>TesBaru2</code> sehingga menyulitkan troubleshooting saat malam hari.</p>
  </details>
  <details>
  <summary><h3>F. Logika permisif, bypass pemeliharaan, dan audit keselamatan</h3></summary>
  <p><strong>Catatan:</strong> Membedakan kondisi pengaman mutlak (trip keras) dari permisif operasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun urutan bit permisif sehingga penyebab gagal start motor langsung terlihat di HMI.</p>
  <h4>Poin bahasan</h4><p>Membahas pemetaan logika permisif dan keselamatan dasar IEC 61131-3:2025. Sumber: IEC 61131-3:2025.</p>
  <h4>Definisi &amp; notasi</h4><p><code>Permissive</code>: syarat proses yang boleh dibypass terkendali saat uji; <code>Interlock Safety</code>: syarat pengaman keras yang tidak boleh dibypass perangkat lunak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kumpulkan setiap syarat start ke dalam satu <code>WORD</code> diagnostik (misalnya bit 0 = Remote, bit 1 = Ready, bit 2 = Level OK, dst.) sehingga operator tahu persis bit mana yang bernilai 0.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Jika <code>WORD_Perm = 0x000B</code> (biner <code>1011</code>) sedangkan syarat lengkap adalah <code>0x000F</code> (<code>1111</code>), bit ke-2 (<code>Level OK</code>) adalah syarat tunggal yang menghalangi start. <strong>Latihan:</strong> Tentukan bit mana yang gagal apabila syarat lengkap 6 bit adalah <code>0x003F</code> namun status aktual terbaca <code>0x0035</code>.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan sirkuit E-Stop keras berbasis safety relay/SIL.</p>
  <h4>Keterkaitan</h4><p>Digunakan langsung dalam faceplate HMI Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan semua syarat start tanpa bit diagnostik sehingga operator tidak tahu mengapa motor menolak menyala.</p>
  </details>
</details>


<details>
<summary><h2>Bab 6: Timer (TON, TOF, TP) dan Counter (CTU, CTD, CTUD) pada Kontrol Motor</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan penerapan timer dan counter baku IEC 61131-3 untuk penundaan start bertahap, anti-cycling, dan pencatatan jam operasi.</p>
  <details>
  <summary><h3>A. Timer On-Delay (TON) untuk stagging start motor dan konfirmasi feedback</h3></summary>
  <p><strong>Catatan:</strong> Mencegah lonjakan arus serentak dan memverifikasi kontaktor benar-benar menutup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung waktu jeda start bertahap dan batas timeout feedback jalan kontaktor.</p>
  <h4>Poin bahasan</h4><p>Membahas perilaku timer TON dan tipe data `TIME` (`T#...`) sesuai IEC 61131-3:2025. Sumber: IEC 61131-3:2025.</p>
  <h4>Definisi &amp; notasi</h4><p><code>PT</code>: Preset Time; <code>ET</code>: Elapsed Time; <code>Q</code>: output aktif setelah <code>IN = 1</code> selama <code>PT</code> kontinu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat mengirim perintah start <code>CMD_Start = 1</code>, jalankan <code>TON</code> dengan <code>IN = CMD_Start AND NOT DI_RunFB</code>. Jika <code>ET &ge; PT</code> (misal <code>T#3s</code>), picu alarm <code>Fail to Start</code>.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Empat pompa 45 kW distart berurutan dengan jeda <code>T#8s</code> antar-motor agar arus inrush tidak bertumpuk. Pompa ke-4 mulai aktif pada detik <code>3 &times; 8 = 24 s</code> setelah perintah urutan dimulai. <strong>Latihan:</strong> Tentukan waktu total yang diperlukan untuk menyalakan 6 kipas secara bertahap dengan jeda <code>T#6s500ms</code>.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada aplikasi urutan motor dan deteksi kegagalan feedback.</p>
  <h4>Keterkaitan</h4><p>Melengkapi proteksi termal/motor pada rangkaian MCC Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mereset perintah <code>CMD_Start</code> setiap kali feedback belum masuk dalam 1 scan sehingga alarm <code>Fail to Start</code> tidak pernah aktif.</p>
  </details>
  <details>
  <summary><h3>B. Timer Off-Delay (TOF) untuk pendinginan lanjutan (run-on) kipas</h3></summary>
  <p><strong>Catatan:</strong> Memastikan kipas pendingin atau pompa pelumas tetap beroperasi setelah motor utama berhenti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan blok TOF untuk menjaga sirkulasi pasca-stop tanpa menahan perintah proses.</p>
  <h4>Poin bahasan</h4><p>Membahas blok timer TOF sesuai IEC 61131-3:2025. Sumber: IEC 61131-3:2025.</p>
  <h4>Definisi &amp; notasi</h4><p><code>TOF</code>: output <code>Q = 1</code> segera saat <code>IN = 1</code>, lalu bertahan aktif selama <code>PT</code> setelah <code>IN</code> berubah 1&rarr;0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hubungkan status jalan motor utama ke input <code>IN</code> blok TOF; keluaran <code>Q</code> menggerakkan kipas pendingin. Pastikan kondisi E-Stop tetap memutus output secara keras bila diperlukan.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Motor tungku berhenti pada menit <code>14:20:00</code>; dengan blok TOF ber-preset <code>T#5m</code>, kipas pendingin terus berjalan dan berhenti otomatis pada <code>14:25:00</code>. <strong>Latihan:</strong> Gambarkan urutan status keluaran TOF (<code>PT = T#10s</code>) apabila input menyala pada <code>t=2s</code>, mati pada <code>t=7s</code>, menyala lagi pada <code>t=12s</code>, dan mati pada <code>t=15s</code>.</p>
  <h4>Batas Cakupan</h4><p>Tidak cocok untuk menyimpan waktu retentif ketika listrik panel padam di tengah hitung mundur.</p>
  <h4>Keterkaitan</h4><p>Digunakan pada interlock pendingin motor di Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mengira TOF mulai menghitung saat input berubah 0&rarr;1 (seperti TON) sehingga kipas tidak berhenti sesuai rencana.</p>
  </details>
  <details>
  <summary><h3>C. Timer Pulse (TP) untuk durasi tetap klakson, lampu, dan reset alarm</h3></summary>
  <p><strong>Catatan:</strong> Membangkitkan pulsa output berdurasi pasti sekalipun input hanya sekejap atau ditahan lama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung perilaku blok TP terhadap sinyal pemicu singkat maupun berkepanjangan.</p>
  <h4>Poin bahasan</h4><p>Membahas fungsi pembangkit pulsa TP pada IEC 61131-3:2025. Sumber: IEC 61131-3:2025.</p>
  <h4>Definisi &amp; notasi</h4><p><code>TP</code>: output <code>Q = 1</code> tepat selama <code>PT</code> terhitung sejak tepi naik <code>IN</code> dan mengabaikan perubahan <code>IN</code> selama waktu tersebut.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan <code>TP</code> untuk pulsa reset relai overload jarak jauh (misalnya <code>T#1s</code>) agar tombol reset yang macet tidak memicu arus terus-menerus pada koil reset.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Sinyal <code>IN</code> aktif hanya <code>0,2 s</code>; blok <code>TP</code> dengan <code>PT = T#3s</code> tetap membunyikan sirene peringatan tepat selama <code>3,0 s</code> lalu mati. <strong>Latihan:</strong> Berapa lama keluaran <code>TP</code> (<code>PT = T#4s</code>) tetap aktif bila input <code>IN</code> menyala pada <code>t=0s</code> lalu ditahan terus selama <code>9 s</code>?</p>
  <h4>Batas Cakupan</h4><p>Berbeda dari monostabil yang dapat di-retrigger; blok TP standar IEC non-retriggerable.</p>
  <h4>Keterkaitan</h4><p>Dipakai untuk fungsi reset alarm SCADA pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan TP pada kontrol katup keselamatan padahal output TP tidak langsung mati saat input kembali ke 0 sebelum PT selesai.</p>
  </details>
  <details>
  <summary><h3>D. Counter CTU, CTD, dan CTUD untuk jumlah start/jam dan stok batch</h3></summary>
  <p><strong>Catatan:</strong> Melacak frekuensi start motor per jam agar tidak melampaui batas termal pabrikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggabungkan counter up-down dan reset berkala untuk membatasi jumlah start motor per jam.</p>
  <h4>Poin bahasan</h4><p>Membahas blok CTU, CTD, dan CTUD menurut IEC 61131-3:2025. Sumber: IEC 61131-3:2025.</p>
  <h4>Definisi &amp; notasi</h4><p><code>PV</code>: Preset Value; <code>CV</code>: Current Value; <code>CU/CD</code>: input cacah naik/turun (sensitif tepi naik).</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat setiap tepi naik <code>DI_RunFB</code> menggunakan <code>CTU</code> ber-preset <code>PV = 4</code> (batas start/jam). Reset otomatis counter setiap jendela 60 menit selesai.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pompa 132 kW hanya mengizinkan <code>3 start/jam</code>. Saat counter mencapai <code>CV = 3</code>, bit interlock <code>Q = 1</code> mengunci tombol Start selama sisa waktu <code>22 menit</code> hingga jendela jam berakhir. <strong>Latihan:</strong> Sebuah konveyor mengemas <code>24 karton/palet</code>; tentukan nilai akhir <code>CV</code> dan status output <code>Q</code> blok CTUD setelah menerima <code>52 pulsa CU</code> dan <code>2 pulsa CD</code> tanpa reset.</p>
  <h4>Batas Cakupan</h4><p>Batas frekuensi rendah; untuk pulsa kecepatan tinggi gunakan HSC perangkat keras.</p>
  <h4>Keterkaitan</h4><p>Terhubung langsung ke indikator pemeliharaan preventif di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan tipe data <code>INT</code> (maks 32.767) untuk totalizer produksi jangka panjang sehingga meluap ke angka negatif.</p>
  </details>
  <details>
  <summary><h3>E. Hour meter (penghitung jam jalan motor) tanpa kehilangan presisi</h3></summary>
  <p><strong>Catatan:</strong> Menghindari kesalahan pembulatan akumulasi waktu pada tipe data floating point besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang penghitung jam jalan berbasis `DINT` detik/menit agar akurat hingga puluhan tahun.</p>
  <h4>Poin bahasan</h4><p>Membahas tipe data integer 32-bit (`DINT`/`UDINT`) untuk akumulasi waktu sesuai IEC 61131-3:2025. Sumber: IEC 61131-3:2025.</p>
  <h4>Definisi &amp; notasi</h4><p><code>DINT</code>: integer bertanda 32-bit (maks <code>2.147.483.647</code>); <code>1 jam = 3.600 detik</code>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan pulsa <code>1 Hz</code> (detik) saat <code>DI_RunFB = 1</code> untuk menambah variabel retentif <code>DINT_Detik</code>, lalu hitung <code>Jam = DINT_Detik / 3600</code> untuk ditampilkan di SCADA.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Motor yang beroperasi <code>20 jam/hari</code> selama <code>10 tahun</code> mengumpulkan <code>73.000 jam = 262.800.000 detik</code> (hanya <code>12,2%</code> dari kapasitas maksimum <code>DINT</code>). <strong>Latihan:</strong> Hitung berapa tahun sebuah penghitung menit berbasis <code>UINT</code> (maks 65.535) akan meluap bila motor berjalan kontinu 24/7.</p>
  <h4>Batas Cakupan</h4><p>Tidak memerlukan akurasi sub-detik untuk pencatatan pemeliharaan motor.</p>
  <h4>Keterkaitan</h4><p>Menyuplai KPI runtime ke layar HMI Bab 16 dan Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan nilai <code>0,01 detik</code> berulang kali ke variabel <code>REAL</code> sehingga setelah ratusan jam presisi float habis dan angka berhenti bertambah.</p>
  </details>
</details>


<details>
<summary><h2>Bab 7: Tipe Data, Operasi Matematika, Komparator, dan Scaling Sinyal</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas aturan tipe data IEC 61131-3, pencegahan overflow/division-by-zero, serta konversi satuan rekayasa dan filter sinyal.</p>
  <details>
  <summary><h3>A. Tipe data elementer: BOOL, BYTE, WORD, INT, DINT, dan REAL</h3></summary>
  <p><strong>Catatan:</strong> Memilih ukuran bit yang tepat agar efisien memori sekaligus aman dari luapan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan rentang nilai dan byte penyimpanan masing-masing tipe data elementer PLC.</p>
  <h4>Poin bahasan</h4><p>Membahas daftar tipe data baku (`BOOL` hingga `LREAL`) sesuai IEC 61131-3:2025. Sumber: IEC 61131-3:2025.</p>
  <h4>Definisi &amp; notasi</h4><p><code>INT</code>: 16-bit (-32.768 s.d. 32.767); <code>UINT</code>: 16-bit (0 s.d. 65.535); <code>REAL</code>: IEEE-754 32-bit float.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan <code>INT</code> untuk raw AI, <code>WORD</code>/<code>DWORD</code> untuk status register Modbus, <code>DINT</code> untuk counter besar, dan <code>REAL</code> untuk rumus fisik pecahan.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Blok status 16 motor dikemas dalam satu <code>WORD</code> (2 byte) dibandingkan 16 variabel <code>BOOL</code> terpisah; pemetaan Modbus hanya memerlukan <code>1 holding register</code> alih-alih 16 transaksi coil. <strong>Latihan:</strong> Hitung total byte data yang dibutuhkan untuk menyimpan array berisi <code>20 tag REAL</code>, <code>15 tag DINT</code>, dan <code>12 tag INT</code>.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas tipe `USTRING` UTF-8 kecuali relevan untuk pesan alarm HMI.</p>
  <h4>Keterkaitan</h4><p>Sangat penting saat pemetaan register Modbus RTU/TCP pada Bab 11–12.</p>
  <h4>Kesalahan umum</h4><p>Membaca register unsigned 16-bit (misal 40.000) sebagai <code>INT</code> bertanda sehingga tampil sebagai <code>-25.536</code>.</p>
  </details>
  <details>
  <summary><h3>B. Operasi aritmatika dan proteksi division-by-zero</h3></summary>
  <p><strong>Catatan:</strong> Mencegah gangguan CPU atau nilai `NaN`/`INF` pada rumus pembagian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan penjagaan penyebut nol dan mengonversi tipe data sebelum perhitungan daya atau efisiensi.</p>
  <h4>Poin bahasan</h4><p>Membahas fungsi aritmatika standar IEC 61131-3:2025 dan aturan tipe eksplisit. Sumber: IEC 61131-3:2025.</p>
  <h4>Definisi &amp; notasi</h4><p><code>&epsilon;</code>: ambang minimum penyebut (misal <code>0,001</code>); <code>DIV</code>: instruksi bagi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu tambahkan komparator <code>ABS(penyebut) &gt; &epsilon;</code> sebelum instruksi pembagian; bila tidak terpenuhi, paksa hasil keluaran ke <code>0,0</code>.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Menghitung beban motor relatif <code>%Beban = (I_aktual / I_FLA) &times; 100</code>. Jika parameter <code>I_FLA</code> belum diisi (<code>0,0 A</code>), tanpa penjaga nilai menghasilkan <code>INF</code> yang merusak grafik tren SCADA. <strong>Latihan:</strong> Tuliskan kondisi logika guard untuk menghitung daya semu <code>S = P / cos &phi;</code> bila faktor daya berada di rentang <code>0,01–1,00</code>.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada komputasi numerik dasar PLC.</p>
  <h4>Keterkaitan</h4><p>Melengkapi penanganan error pada Subbab 10C.</p>
  <h4>Kesalahan umum</h4><p>Melakukan pembagian integer <code>7 / 10</code> tanpa konversi ke <code>REAL</code> sehingga hasilnya selalu terpotong menjadi <code>0</code>.</p>
  </details>
  <details>
  <summary><h3>C. Komparator nilai dan histeresis (deadband) untuk mencegah hunting</h3></summary>
  <p><strong>Catatan:</strong> Menstabilkan start/stop pompa otomatis agar tidak berkedip di sekitar titik ambang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung ambang ON/OFF memakai deadband dan memverifikasi pengurangan siklus start pompa.</p>
  <h4>Poin bahasan</h4><p>Membahas instruksi komparator (`GT`, `GE`, `LT`, `LE`, `EQ`, `NE`) sesuai IEC 61131-3:2025. Sumber: IEC 61131-3:2025.</p>
  <h4>Definisi &amp; notasi</h4><p><code>SP</code>: setpoint tengah; <code>DB</code>: lebar deadband; <code>ON = SP + DB/2</code>; <code>OFF = SP - DB/2</code>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tambahkan histeresis minimal 3–5&times; amplitudo noise/riak sensor agar motor tidak melakukan chattering saat proses melintasi setpoint.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pompa pengisian tangki ber-setpoint <code>60%</code> dengan deadband <code>10%</code> diatur start saat level <code>&le; 55%</code> dan stop saat level <code>&ge; 65%</code>. Dengan riak gelombang <code>&plusmn;1,5%</code>, pompa tidak lagi ON/OFF berulang. <strong>Latihan:</strong> Tentukan ambang start dan stop untuk kompresor udara dengan tekanan target <code>7,2 bar</code> dan deadband <code>0,8 bar</code>.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada kendali ON/OFF sederhana, bukan tuning PID penuh.</p>
  <h4>Keterkaitan</h4><p>Diterapkan pada alarm batas proses HMI di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menulis logika <code>Level &lt; 60% = Start</code> dan <code>Level &ge; 60% = Stop</code> tanpa deadband sehingga kontaktor cepat hangus.</p>
  </details>
  <details>
  <summary><h3>D. Filter rata-rata bergerak (moving average) untuk meredam noise analog</h3></summary>
  <p><strong>Catatan:</strong> Menghaluskan fluktuasi cepat pembacaan arus atau level tanpa memperlambat alarm.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung respons filter orde satu (EMA) dan memilih konstanta penghalus yang tepat.</p>
  <h4>Poin bahasan</h4><p>Membahas implementasi filter eksponensial sederhana pada PLC mengacu prinsip pemrosesan sinyal Siemens SIMATIC S7-1200 System Manual V4.7 (12/2024). Sumber: Siemens, SIMATIC S7-1200 System Manual V4.7 (2024).</p>
  <h4>Definisi &amp; notasi</h4><p><code>y[k]</code>: nilai terfilter saat ini; <code>x[k]</code>: sampel mentah; <code>&alpha;</code>: faktor bobot (0 &lt; &alpha; &le; 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung <code>y[k] = y[k-1] + &alpha; &times; (x[k] - y[k-1])</code>. Konstanta waktu filter adalah <code>&tau; &asymp; T_samp / &alpha;</code>.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada periode cuplik <code>T_samp = 0,2 s</code> dan <code>&alpha; = 0,1</code>, konstanta waktu filter adalah <code>&tau; = 2,0 s</code>. Setelah lonjakan mendadak <code>0&rarr;100 A</code>, sampel pertama naik ke <code>10 A</code>, sampel kedua ke <code>19 A</code>, sampel ketiga ke <code>27,1 A</code>. <strong>Latihan:</strong> Hitung nilai <code>&alpha;</code> yang dibutuhkan agar tercapai <code>&tau; = 5 s</code> pada interval sampling <code>0,25 s</code>.</p>
  <h4>Batas Cakupan</h4><p>Jangan terapkan filter berat pada sinyal proteksi arus trip cepat.</p>
  <h4>Keterkaitan</h4><p>Meningkatkan keterbacaan tren arus pada layar SCADA Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengatur <code>&alpha; = 0,001</code> pada alarm level tinggi sehingga kondisi meluap terlambat terdeteksi beberapa menit.</p>
  </details>
  <details>
  <summary><h3>E. Clamping (LIMIT) dan proteksi nilai setpoint dari HMI</h3></summary>
  <p><strong>Catatan:</strong> Membatasi angka yang dimasukkan operator agar tidak merusak aktuator atau motor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan blok `LIMIT` di sisi PLC selain batas input grafis di HMI.</p>
  <h4>Poin bahasan</h4><p>Membahas fungsi pembatas `LIMIT(MN, IN, MX)` sesuai IEC 61131-3:2025. Sumber: IEC 61131-3:2025.</p>
  <h4>Definisi &amp; notasi</h4><p><code>MN</code>: batas bawah aman; <code>MX</code>: batas atas aman; <code>IN</code>: nilai masukan operator.</p>
  <h4>Rumus &amp; prosedur</h4><p>Keluaran <code>OUT = LIMIT(MN, IN, MX)</code> menjamin nilai selalu berada pada <code>[MN, MX]</code> sekalipun ada penulisan ilegal dari komunikasi Modbus.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Frekuensi VFD pompa dibatasi <code>20–50 Hz</code>. Jika tag Modbus tidak sengaja tertulis <code>85 Hz</code>, blok <code>LIMIT(20.0, IN, 50.0)</code> menahan keluaran tepat di <code>50,0 Hz</code>. <strong>Latihan:</strong> Tentukan keluaran fungsi <code>LIMIT(15.0, x, 90.0)</code> untuk tiga input berturut-turut: <code>x = 12,4</code>, <code>x = 47,8</code>, dan <code>x = 105,0</code>.</p>
  <h4>Batas Cakupan</h4><p>Hanya menjaga batas perangkat lunak; proteksi lebih fisik tetap memakai limit switch dan overload.</p>
  <h4>Keterkaitan</h4><p>Melengkapi keamanan parameter SCADA di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Hanya menaruh validasi batas di layar HMI sehingga penulisan langsung ke register PLC melanggar batas mekanis mesin.</p>
  </details>
  <details>
  <summary><h3>F. Penggabungan dan pemisahan bit (Word-to-Bool / Masking)</h3></summary>
  <p><strong>Catatan:</strong> Mengoptimalkan pertukaran data status MCC melalui register 16-bit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengonversi status individual bit motor ke satu `WORD` menggunakan operasi AND/OR dan bit-shift.</p>
  <h4>Poin bahasan</h4><p>Membahas operasi bitwise IEC 61131-3:2025 dan pengemasan register Modbus.org V1.1b3 (2012). Sumber: IEC 61131-3:2025; Modbus.org, Application Protocol Specification V1.1b3 (2012).</p>
  <h4>Definisi &amp; notasi</h4><p><code>Mask</code>: nilai heksadesimal untuk mengisolasi bit tertentu; <code>bit k = 2^k</code>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk menguji bit ke-<code>k</code> dari register <code>W</code>, periksa apakah <code>(W AND 2^k) &ne; 0</code>.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Register status starter MCC bernilai <code>0x0025</code> (desimal <code>37</code> = biner <code>0010 0101</code>). Bit aktif adalah bit 0 (Ready), bit 2 (Running), dan bit 5 (Remote). <strong>Latihan:</strong> Dekode bit-bit yang bernilai 1 apabila register status MCC membaca <code>0x004A</code> (desimal <code>74</code>).</p>
  <h4>Batas Cakupan</h4><p>Memerlukan kesepakatan dokumentasi urutan bit (bit 0 = LSB) antara tim PLC dan tim SCADA.</p>
  <h4>Keterkaitan</h4><p>Dipakai intensif pada pembacaan intelligent MCC Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Salah memetakan urutan LSB/MSB sehingga alarm Trip justru terbaca sebagai indikator Running di HMI.</p>
  </details>
</details>


<details>
<summary><h2>Bab 8: Program Organization Unit (POU): Function, Function Block, dan Data Block</h2></summary>
<p><strong>Catatan:</strong> Bab ini memaparkan arsitektur kode modular agar satu blok logika motor dapat dipakai ulang pada puluhan feeder MCC.</p>
  <details>
  <summary><h3>A. Perbedaan Function (FC) dan Function Block (FB) dengan instance memory</h3></summary>
  <p><strong>Catatan:</strong> Memilih blok tanpa memori internal vs blok bermemori untuk pengendalian alat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan kapan perhitungan cukup memakai FC dan kapan wajib memakai FB.</p>
  <h4>Poin bahasan</h4><p>Membahas kategori POU (Program, FB, FC) sesuai IEC 61131-3:2025. Sumber: IEC 61131-3:2025.</p>
  <h4>Definisi &amp; notasi</h4><p><code>FC</code>: tanpa status statis (stateless); <code>FB</code>: memiliki instance data block untuk timer, edge, dan latch.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan <code>FC</code> untuk fungsi matematis murni (scaling, konversi daya); gunakan <code>FB</code> untuk kontrol peralatan (motor, katup, starter) yang mengingat status scan sebelumnya.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Proyek 12 feeder MCC membuat 1 <code>FB_MotorDOL</code> standar lalu menginstansiasinya 12 kali, menghemat ~75% waktu pemrograman dan meminimalkan bug ketidaksinkronan. <strong>Latihan:</strong> Klasifikasikan 4 blok berikut ke FC atau FB: (1) konversi kW ke arus, (2) kontrol pompa start/stop + alarm fail-to-start, (3) normalisasi raw AI, (4) hour meter retentif.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada pemrograman terstruktur IEC 61131-3 tanpa OOP lanjutan.</p>
  <h4>Keterkaitan</h4><p>Menjadi cetak biru kontrol 12 feeder MCC di Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Mencoba menyimpan nilai timer atau latch di variabel lokal sementara (TEMP) pada FC sehingga nilainya hilang tiap scan.</p>
  </details>
  <details>
  <summary><h3>B. Multi-instance FB untuk menjaga kerapian hierarki Data Block</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan puluhan instance FB motor ke dalam satu Data Block area.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung penghematan jumlah Data Block dengan teknik multi-instance.</p>
  <h4>Poin bahasan</h4><p>Membahas instansiasi bertingkat pada Siemens SIMATIC S7-1200 System Manual V4.7 (12/2024) dan IEC 61131-3:2025. Sumber: Siemens, SIMATIC S7-1200 System Manual V4.7 (2024); IEC 61131-3:2025.</p>
  <h4>Definisi &amp; notasi</h4><p><code>Single-instance</code>: 1 DB per motor; <code>Multi-instance</code>: seluruh motor berada dalam 1 DB induk area.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika 1 motor memakai 1 FB utama + 2 timer TON + 1 R_TRIG, multi-instance menyatukan 4 blok data tersebut menjadi 1 struktur rapi.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk 24 motor, pendekatan single-instance dengan timer/edge terpisah menghasilkan <code>24 &times; 4 = 96 DB</code>; multi-instance dalam 1 `FB_AreaMCC` memadatkannya menjadi <code>1 DB</code> induk. <strong>Latihan:</strong> Hitung pengurangan jumlah DB apabila 15 katup masing-masing memiliki 2 timer dan 1 deteksi tepi.</p>
  <h4>Batas Cakupan</h4><p>Perhatikan ukuran maksimum satu DB sesuai batas CPU yang dipilih.</p>
  <h4>Keterkaitan</h4><p>Memudahkan ekspor struktur tag massal ke SCADA Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan satu DB tunggal sebagai instance untuk dua pemanggilan motor berbeda sehingga status kedua motor saling bertabrakan.</p>
  </details>
  <details>
  <summary><h3>C. Global Data Block (DB) vs Instance DB dan penataan offset memori</h3></summary>
  <p><strong>Catatan:</strong> Memahami batas alignment byte pada protokol komunikasi eksternal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung alamat byte offset variabel dalam blok data tidak-teroptimasi (non-optimized) untuk akses Modbus/SCADA.</p>
  <h4>Poin bahasan</h4><p>Membahas perbedaan optimized vs standard DB pada Siemens SIMATIC S7-1200 System Manual V4.7 (12/2024). Sumber: Siemens, SIMATIC S7-1200 System Manual V4.7 (2024).</p>
  <h4>Definisi &amp; notasi</h4><p><code>Offset</code>: jarak byte dari awal DB; aturan alignment: <code>INT/WORD</code> mulai di kelipatan 2 byte, <code>REAL/DINT</code> di kelipatan 2 byte (atau 4 byte pada sebagian CPU).</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun variabel besar (<code>REAL/DINT</code>) lebih dahulu, diikuti <code>INT/WORD</code>, lalu <code>BOOL</code> di bagian akhir untuk meminimalkan byte padding kosong.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Susunan <code>[BOOL, REAL, BOOL, INT]</code> menghasilkan ukuran ter-align <code>12 byte</code> akibat padding; penyusunan ulang <code>[REAL, INT, BOOL, BOOL]</code> hanya memakan <code>8 byte</code> (hemat 33,3%). <strong>Latihan:</strong> Hitung total ukuran byte (alignment 2 byte) untuk susunan <code>[BOOL, INT, BOOL, REAL]</code> dibandingkan <code>[REAL, INT, BOOL, BOOL]</code>.</p>
  <h4>Batas Cakupan</h4><p>Penting saat menghubungkan PLC Siemens ke SCADA/HMI pihak ketiga berbasis offset absolut.</p>
  <h4>Keterkaitan</h4><p>Menentukan alamat register yang dipakai Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengubah urutan field di tengah Global DB saat proyek sudah jalan sehingga seluruh tag HMI/SCADA menunjuk ke data yang salah.</p>
  </details>
  <details>
  <summary><h3>D. Parameter formal IN, OUT, IN_OUT, STAT, dan TEMP</h3></summary>
  <p><strong>Catatan:</strong> Mencegah efek samping tak terduga akibat salah memilih arah pengiriman variabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan setiap sinyal I/O dan perintah HMI ke tipe parameter interface blok yang tepat.</p>
  <h4>Poin bahasan</h4><p>Membahas aturan ruang lingkup variabel POU sesuai IEC 61131-3:2025. Sumber: IEC 61131-3:2025.</p>
  <h4>Definisi &amp; notasi</h4><p><code>IN</code>: baca saja; <code>OUT</code>: tulis saja; <code>IN_OUT</code>: baca &amp; tulis (referensi); <code>STAT</code>: memori antar-scan; <code>TEMP</code>: scratchpad satu scan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan <code>IN_OUT</code> untuk bit perintah HMI (reset/start) yang perlu di-clear oleh PLC sendiri setelah dieksekusi (handshake).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Perintah <code>HMI_Reset</code> dikirim HMI sebagai nilai <code>1</code>; melalui parameter <code>IN_OUT</code>, blok motor mereset alarm lalu menulis balik <code>HMI_Reset := 0</code> agar tidak tertahan aktif. <strong>Latihan:</strong> Tentukan tipe parameter interface paling tepat untuk (a) <code>DI_Overload</code>, (b) <code>DO_Contactor</code>, (c) <code>CMD_HMI_Start</code>, (d) <code>Timer_Start</code>, (e) <code>SelisihSementara</code>.</p>
  <h4>Batas Cakupan</h4><p>Aturan ini berlaku lintas-bahasa (LD, FBD, ST) pada IEC 61131-3.</p>
  <h4>Keterkaitan</h4><p>Mencegah bug kehilangan status ketika merefaktor blok standar.</p>
  <h4>Kesalahan umum</h4><p>Membaca variabel <code>TEMP</code> sebelum menuliskan nilai awal kepadanya sehingga berisi sisa data blok fungsi sebelumnya.</p>
  </details>
  <details>
  <summary><h3>E. Pemisahan rutinitas berdasarkan fungsi (OB/Program terstruktur)</h3></summary>
  <p><strong>Catatan:</strong> Mengorganisasi panggilan blok agar mudah diaudit saat gangguan produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun urutan eksekusi logika dari pemetaan input, pengolahan data, interlock, hingga pemetaan output.</p>
  <h4>Poin bahasan</h4><p>Membahas struktur pemanggilan siklik pada IEC 61131-3:2025 dan Siemens SIMATIC S7-1200 System Manual V4.7 (12/2024). Sumber: IEC 61131-3:2025; Siemens, SIMATIC S7-1200 System Manual V4.7 (2024).</p>
  <h4>Definisi &amp; notasi</h4><p>Urutan standar: <code>01_InputMap &rarr; 02_AnalogScale &rarr; 03_Alarm &rarr; 04_Interlock &rarr; 05_MotorControl &rarr; 06_OutputMap &rarr; 07_Comm</code>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pisahkan pemetaan alamat fisik (<code>%I/%Q</code>) dari logika utama sehingga pergantian modul I/O rusak hanya mengubah satu berkas pemetaan.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Ketika satu kanal DO <code>%Q1.3</code> rusak dan dipindah ke spare <code>%Q2.6</code>, teknisi cukup mengubah 1 baris di `06_OutputMap` alih-alih menyisir 15 rutinitas. <strong>Latihan:</strong> Urutkan kembali langkah-langkah berikut agar pemrosesan bebas jeda 1 scan tambahan: Kontrol Motor, Pemetaan Input, Scaling Analog, Pemetaan Output.</p>
  <h4>Batas Cakupan</h4><p>Struktur ini cocok untuk proyek kecil hingga menengah (50–1.000 I/O).</p>
  <h4>Keterkaitan</h4><p>Memudahkan prosedur simulasi FAT pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menulis logika kontrol motor langsung menyebar di 20 tempat tanpa pemisahan pemetaan I/O.</p>
  </details>
</details>


<details>
<summary><h2>Bab 9: Logika Interlock, Start/Stop Motor, dan Urutan Sekuensial Industri</h2></summary>
<p><strong>Catatan:</strong> Bab ini merupakan puncak perancangan logika kontrol motor, mulai dari kontrol lokal/remote hingga urutan kaskade multi-peralatan.</p>
  <details>
  <summary><h3>A. Kontrol mode Hand-Off-Auto (HOA) dan perpindahan tanpa hentakan (bumpless)</h3></summary>
  <p><strong>Catatan:</strong> Memastikan perpindahan antara operasi lokal dan SCADA tidak mematikan atau menyalakan motor mendadak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang logika HOA yang menjaga konsistensi perintah start saat mode berubah.</p>
  <h4>Poin bahasan</h4><p>Membahas pola kontrol standar industri berdasarkan IEC 61131-3:2025 dan Schneider Electric TeSys Tera Guide. Sumber: IEC 61131-3:2025; Schneider Electric, TeSys Tera PROFIBUS DP Guide.</p>
  <h4>Definisi &amp; notasi</h4><p><code>HOA</code>: Hand (lokal tombol panel), Off (isolasi kontrol), Auto (PLC/SCADA).</p>
  <h4>Rumus &amp; prosedur</h4><p>Reset seluruh perintah latched ketika selektor berpindah melalui posisi <code>Off</code>; pada transisi Auto&harr;Manual, samakan bit perintah internal dengan status aktual <code>DI_RunFB</code>.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Jika motor sedang berjalan (<code>DI_RunFB = 1</code>) dalam mode Auto lalu operator beralih ke Manual, mode Manual otomatis menginisialisasi <code>Man_Run = 1</code> sehingga motor tidak berhenti sesaat (bumpless). <strong>Latihan:</strong> Jelaskan apa yang terjadi bila motor sedang jalan di mode Auto dan operator memindahkan sakelar HOA ke posisi <code>Off</code>.</p>
  <h4>Batas Cakupan</h4><p>Mode lokal tombol panel tetap menghormati proteksi overload keras.</p>
  <h4>Keterkaitan</h4><p>Terhubung langsung ke kontrol starter MCC di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan reset latch mode Auto saat beralih ke Hand sehingga ketika dikembalikan ke Auto motor menyala sendiri tanpa operator.</p>
  </details>
  <details>
  <summary><h3>B. Rangkaian start/stop DOL 3-kawat dengan umpan balik kontaktor</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan perintah start/stop, proteksi overload, dan deteksi gagal jalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun tabel kebenaran dan parameter timeout untuk starter Direct-On-Line (DOL) dikontrol PLC.</p>
  <h4>Poin bahasan</h4><p>Membahas integrasi I/O starter DOL ke PLC berdasarkan Schneider Electric TeSys Tera Guide dan IEC 61131-3:2025. Sumber: Schneider Electric, TeSys Tera PROFIBUS DP Guide; IEC 61131-3:2025.</p>
  <h4>Definisi &amp; notasi</h4><p><code>DO_KM</code>: output koil kontaktor; <code>DI_RunFB</code>: kontak bantu NO kontaktor; <code>DI_OL</code>: kontak NC relai overload.</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat jalan: <code>DO_KM = (Start OR DO_KM) AND Stop_NC AND DI_OL_NC AND Permissive AND NOT Alarm_FTS</code>. Set timer <code>Fail-to-Start</code> pada <code>2–3 s</code>.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Perintah <code>DO_KM = 1</code> aktif pada <code>t = 0,0 s</code>. Jika kontak bantu kontaktor lengket atau MCB trip sehingga <code>DI_RunFB</code> tetap <code>0</code> hingga <code>t = 2,5 s</code> (preset <code>2,0 s</code>), maka <code>Alarm_FTS</code> aktif dan <code>DO_KM</code> langsung diputus. <strong>Latihan:</strong> Hitung waktu maksimum dari munculnya gangguan MCB trip saat motor berjalan hingga alarm <code>Fail-to-Stop/Loss-of-Feedback</code> muncul bila timer konfirmasi dipasang <code>T#1s500ms</code>.</p>
  <h4>Batas Cakupan</h4><p>Pengawatan tenaga DOL sendiri telah dibahas pada Buku 02.</p>
  <h4>Keterkaitan</h4><p>Menjadi blok dasar `FB_MotorDOL` pada Bab 8 dan Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menahan latch menggunakan bit internal <code>DO_KM</code> tanpa memantau <code>DI_RunFB</code> sehingga PLC melapor Running padahal kontaktor tidak pernah menutup.</p>
  </details>
  <details>
  <summary><h3>C. Logika interlock pembalikan arah (Forward–Reverse) dengan jeda mati</h3></summary>
  <p><strong>Catatan:</strong> Mencegah hubung singkat antar-fasa akibat perubahan arah motor terlalu cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang interlock perangkat lunak saling kunci dan menghitung waktu jeda mati (dead-time).</p>
  <h4>Poin bahasan</h4><p>Membahas proteksi pembalikan arah motor dan interlock silang berdasarkan IEC 61131-3:2025. Sumber: IEC 61131-3:2025.</p>
  <h4>Definisi &amp; notasi</h4><p><code>t_dead</code>: jeda mati minimum antara kontaktor maju dan mundur (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aktifkan kontaktor Forward hanya bila <code>NOT DO_Rev AND NOT DI_RevFB</code> telah terpenuhi minimal selama <code>t_dead</code> (melalui timer TOF atau TON dari kedua feedback mati).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Motor konveyor besar berhenti meluncur (coast down) dalam <code>4,0 s</code>. Timer jeda mati dipasang <code>T#5s</code> sehingga perintah Reverse yang ditekan pada detik ke-1 baru mengeksekusi kontaktor pada detik ke-5. <strong>Latihan:</strong> Berapa minimum <code>t_dead</code> yang aman bila waktu henti aktual motor <code>6,8 s</code> dan disyaratkan faktor pengaman 1,25?</p>
  <h4>Batas Cakupan</h4><p>Tetap wajib memasang interlock mekanis dan elektrik NC keras di dalam laci MCC.</p>
  <h4>Keterkaitan</h4><p>Menerapkan kontrol motor khusus pada studi kasus Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengunci dengan bit software <code>NOT DO_Rev</code> tanpa menunggu kontak bantu <code>NOT DI_RevFB</code> terbuka penuh.</p>
  </details>
  <details>
  <summary><h3>D. Urutan start kaskade (upstream–downstream) pada sistem konveyor</h3></summary>
  <p><strong>Catatan:</strong> Menghindari penumpukan material akibat urutan start yang terbalik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun urutan start mundur (dari hilir ke hulu) dan trip berantai otomatis.</p>
  <h4>Poin bahasan</h4><p>Membahas prinsip interlock proses berurutan sesuai IEC 61131-3:2025. Sumber: IEC 61131-3:2025.</p>
  <h4>Definisi &amp; notasi</h4><p><code>C3</code> (hilir) &rarr; <code>C2</code> (tengah) &rarr; <code>C1</code> (hulu).</p>
  <h4>Rumus &amp; prosedur</h4><p>Start dijalankan dari <code>C3 &rarr; C2 &rarr; C1</code> (masing-masing menunggu feedback jalan alat di hilirnya selama jeda stabilisasi). Trip pada <code>C3</code> langsung mematikan <code>C2</code> dan <code>C1</code>.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Tiga konveyor berjeda <code>5 s</code> antar-tahap: <code>C3</code> jalan di <code>t = 0 s</code>, <code>C2</code> jalan di <code>t = 5 s</code>, <code>C1</code> jalan di <code>t = 10 s</code>. Saat stop normal (pengosongan material), <code>C1</code> berhenti duluan lalu <code>C2</code> di <code>+20 s</code> dan <code>C3</code> di <code>+40 s</code>. <strong>Latihan:</strong> Jika <code>C2</code> tiba-tiba trip overload saat semua berjalan, tentukan status segera dari <code>C1</code> dan <code>C3</code>.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada logika interlock diskrit tanpa timbangan belt scale.</p>
  <h4>Keterkaitan</h4><p>Diterapkan pada contoh urutan pabrik terpadu di Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menyalakan konveyor hulu lebih dulu sehingga material tumpah sebelum konveyor hilir berputar.</p>
  </details>
  <details>
  <summary><h3>E. Kontrol Lead–Lag (Duty–Standby) dan rotasi jam operasi pompa</h3></summary>
  <p><strong>Catatan:</strong> Meratakan keausan mekanis pada pasangan pompa paralel dan mengaktifkan backup otomatis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang aturan pemilihan pompa Duty berdasarkan jam operasi terendah dan auto-switchover saat trip.</p>
  <h4>Poin bahasan</h4><p>Membahas pola rotasi duty/standby pompa mengacu praktik industri IEC 61131-3:2025. Sumber: IEC 61131-3:2025.</p>
  <h4>Definisi &amp; notasi</h4><p><code>HM_1</code>, <code>HM_2</code>: jam operasi pompa 1 dan 2 (jam); <code>Lag</code>: pompa cadangan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih pompa dengan <code>HM</code> terkecil sebagai <code>Duty</code> pada setiap awal siklus baru; jika pompa Duty mengalami <code>Trip</code> atau <code>Fail-to-Start</code>, alihkan seketika ke <code>Standby</code>.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Saat permintaan baru masuk, <code>HM_1 = 1.420 jam</code> dan <code>HM_2 = 1.385 jam</code>, maka Pompa 2 terpilih sebagai Duty. Bila Pompa 2 trip pada detik ke-4, logika switchover langsung menyalakan Pompa 1 dalam <code>0,5 s</code>. <strong>Latihan:</strong> Dengan 3 pompa berjam operasi <code>2.100</code>, <code>2.040</code>, dan <code>2.075</code> jam, tentukan urutan prioritas Duty, Lag-1, dan Lag-2.</p>
  <h4>Batas Cakupan</h4><p>Hanya mengatur rotasi saat start siklus atau pergantian terjadwal (misal mingguan).</p>
  <h4>Keterkaitan</h4><p>Sangat relevan untuk monitoring pompa utilitas MCC di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Tidak membatasi jumlah perpindahan switchover jika kedua pompa trip sehingga terjadi osilasi perintah.</p>
  </details>
  <details>
  <summary><h3>F. Logika urutan berbasis state machine integer (Step 0, 10, 20...)</h3></summary>
  <p><strong>Catatan:</strong> Menggantikan rangkaian latch rumit dengan langkah terstruktur yang mudah dipantau HMI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun diagram transisi langkah bernomor kelipatan 10 dan mencegah loncat dua langkah dalam satu scan.</p>
  <h4>Poin bahasan</h4><p>Membahas konsep terstruktur mirip Sequential Function Chart (SFC) di dalam Ladder sesuai IEC 61131-3:2025. Sumber: IEC 61131-3:2025.</p>
  <h4>Definisi &amp; notasi</h4><p><code>Step_Reg</code>: variabel integer langkah aktif; <code>Step_Next</code>: langkah tujuan untuk di-copy di akhir scan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan kelipatan 10 (<code>0, 10, 20, 30</code>) agar mudah menyisipkan langkah baru (<code>15</code>) di masa depan, serta simpan transisi ke <code>Step_Next</code> lalu salin ke <code>Step_Reg</code> di akhir jaringan.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Transisi <code>10&rarr;20</code> di awal scan tidak akan memicu evaluasi langkah <code>20&rarr;30</code> pada scan yang sama karena <code>Step_Reg</code> baru diperbarui di baris terakhir. <strong>Latihan:</strong> Hitung jumlah kode langkah cadangan yang tersisa di antara Step <code>20</code> dan Step <code>30</code> bila menggunakan penomoran kelipatan 10.</p>
  <h4>Batas Cakupan</h4><p>Alternatif ringan untuk CPU yang tidak mengaktifkan lisensi bahasa SFC.</p>
  <h4>Keterkaitan</h4><p>Memudahkan tampilan teks langkah aktif pada SCADA Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengubah langsung nilai <code>Step_Reg</code> di tiap rung sehingga PLC melompati beberapa langkah sekaligus dalam satu siklus scan.</p>
  </details>
  <details>
  <summary><h3>G. Pemulihan pasca-gangguan (Safe Reset) dan pencegahan auto-restart tak terduga</h3></summary>
  <p><strong>Catatan:</strong> Memastikan mesin tidak bergerak mendadak setelah tombol E-Stop dilepas atau daya kembali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi syarat reset eksplisit agar motor hanya aktif kembali atas perintah operator baru.</p>
  <h4>Poin bahasan</h4><p>Membahas perilaku restart terkendali sesuai PLCprogramming.io (2026) dan IEC 61131-3:2025. Sumber: PLCprogramming.io (2026); IEC 61131-3:2025.</p>
  <h4>Definisi &amp; notasi</h4><p><code>OB_Startup</code>: blok inisialisasi satu kali saat transisi STOP&rarr;RUN.</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat power-up atau keluar dari E-Stop, paksa semua perintah `CMD_Start` ke `0`, reset sequence ke `Step = 0`, dan wajibkan tepi naik tombol `Reset` diikuti perintah `Start` baru.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Setelah listrik padam selama 40 menit dan kembali menyala, seluruh 12 feeder MCC berada dalam status <code>Stopped / Ready</code> menunggu konfirmasi operator, bukan langsung menarik arus starting serentak. <strong>Latihan:</strong> Jelaskan dua bahaya utama (keselamatan personel dan kelistrikan) jika seluruh motor dibiarkan langsung auto-restart saat daya pulih.</p>
  <h4>Batas Cakupan</h4><p>Tanggung jawab utama penghentian darurat tetap berada pada sirkuit keselamatan keras.</p>
  <h4>Keterkaitan</h4><p>Menjembatani pembahasan startup/restart CPU pada Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Membuat bit perintah start retentif sehingga mesin langsung berputar kembali saat teknisi masih memeriksa gangguan.</p>
  </details>
</details>


<details>
<summary><h2>Bab 10: Watchdog Timer, Diagnostik Siklus Scan, dan Penanganan Gangguan CPU</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas pengawasan waktu eksekusi runtime, pencegahan timeout loop tak terbatas, dan analisis buffer diagnostik.</p>
  <details>
  <summary><h3>A. Konsep watchdog timer vs timer aplikasi TON</h3></summary>
  <p><strong>Catatan:</strong> Membedakan pengawas runtime perangkat keras dari timer logika proses.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan cara kerja watchdog timer serta menentukan ambang default/kustom yang dapat dipertanggungjawabkan.</p>
  <h4>Poin bahasan</h4><p>Membahas definisi dan perilaku maksimum cycle time (default 150 ms, rentang 1–6.000 ms pada CPU non-redundan) sesuai PLCprogramming.io (2026) dan Siemens SIMATIC S7-1200 System Manual V4.7 (12/2024). Sumber: PLCprogramming.io (2026); Siemens, SIMATIC S7-1200 System Manual V4.7 (2024).</p>
  <h4>Definisi &amp; notasi</h4><p><code>T_wd</code>: batas watchdog maksimum siklus scan (ms); <code>T_scan,wc</code>: worst-case execution time (ms).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur <code>T_scan,wc</code> pada beban komunikasi dan program penuh; tetapkan <code>T_wd &ge; 2,0 &times; T_scan,wc</code> namun tetap di bawah batas waktu reaksi aman proses.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Jika waktu scan rata-rata <code>14 ms</code> dan puncak terukur <code>38 ms</code> (saat Modbus polling padat), setting default <code>150 ms</code> memiliki rasio aman <code>150 / 38 = 3,95&times;</code>. <strong>Latihan:</strong> Tentukan apakah <code>T_wd = 50 ms</code> aman bila <code>T_scan,wc</code> terukur <code>42 ms</code> dengan jitter interupsi <code>12 ms</code>.</p>
  <h4>Batas Cakupan</h4><p>Nilai default spesifik merujuk pada lini non-redundan standar; cek manual CPU target.</p>
  <h4>Keterkaitan</h4><p>Terkait erat dengan pengukuran fase scan di Subbab 1B.</p>
  <h4>Kesalahan umum</h4><p>Langsung menaikkan watchdog ke 6.000 ms saat terjadi fault tanpa menyelidiki kode program yang melambat.</p>
  </details>
  <details>
  <summary><h3>B. Penyebab umum watchdog overrun: loop tak terbatas dan beban komunikasi</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi jalur kode dan aktivitas jaringan yang memperpanjang scan secara tiba-tiba.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung iterasi maksimum loop `FOR/WHILE` dan menghindari lonjakan beban scan.</p>
  <h4>Poin bahasan</h4><p>Membahas akar penyebab watchdog timeout dan pertumbuhan waktu scan menurut PLCprogramming.io (2026). Sumber: PLCprogramming.io (2026).</p>
  <h4>Definisi &amp; notasi</h4><p><code>N_iter</code>: jumlah iterasi loop; <code>t_iter</code>: durasi satu iterasi (&mu;s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ganti <code>WHILE</code> tanpa batas dengan <code>FOR</code> berbatas eksplisit atau tambahkan penghitung keluar paksa (escape counter).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Loop pemrosesan array <code>10.000 elemen</code> dengan biaya <code>18 &mu;s</code> per elemen memakan waktu <code>180 ms</code> dalam satu scan—melampaui watchdog default <code>150 ms</code>. Membagi pekerjaan menjadi <code>1.000 elemen/scan</code> menurunkannya menjadi <code>18 ms</code>. <strong>Latihan:</strong> Hitung waktu tambahan scan jika rutinitas rata-rata array <code>4.000 elemen</code> memerlukan <code>12 &mu;s</code> per elemen.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada kode kontrol aplikasi dan polling komunikasi.</p>
  <h4>Keterkaitan</h4><p>Membantu optimasi performa SCADA di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mengubah flag komunikasi di dalam kondisi loop `WHILE` yang hanya diperbarui pada akhir siklus scan.</p>
  </details>
  <details>
  <summary><h3>C. Membaca diagnostic buffer dan penanganan OB kesalahan waktu/IO</h3></summary>
  <p><strong>Catatan:</strong> Mempertahankan bukti gangguan sebelum menekan tombol reset CPU.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menginterpretasikan urutan stempel waktu buffer diagnostik dan memilih aksi aman saat modul I/O hilang.</p>
  <h4>Poin bahasan</h4><p>Membahas praktik pelestarian bukti gangguan sebelum reset sesuai PLCprogramming.io (2026) dan Siemens SIMATIC S7-1200 System Manual V4.7 (12/2024). Sumber: PLCprogramming.io (2026); Siemens, SIMATIC S7-1200 System Manual V4.7 (2024).</p>
  <h4>Definisi &amp; notasi</h4><p><code>OB80</code>: interupsi kesalahan waktu; <code>OB82/OB86</code>: diagnostik modul &amp; kegagalan rack/PROFIBUS.</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat model CPU, firmware, mode, kode event, dan waktu kejadian pertama dari buffer diagnostik sebelum melakukan reset atau download ulang.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Buffer mencatat <code>Event 16#02:3501</code> (cycle time exceeded) tepat <code>2 ms</code> setelah panggilan fungsi logging TCP massal; hal ini membuktikan pemicunya bukan kerusakan hardware CPU. <strong>Latihan:</strong> Sebutkan 3 tindakan awal wajib sebelum menekan reset ketika PLC tiba-tiba masuk mode <code>STOP</code>.</p>
  <h4>Batas Cakupan</h4><p>Penamaan blok OB merujuk standar Siemens; platform lain memakai Fault Routine setara.</p>
  <h4>Keterkaitan</h4><p>Digunakan saat pengujian kesalahan simulasi FAT/SAT di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Memasang OB kosong hanya untuk mencegah CPU masuk mode STOP sehingga alarm serius tersembunyi diam-diam.</p>
  </details>
  <details>
  <summary><h3>D. Perilaku keluaran (Output Fault State) saat CPU STOP atau kehilangan komunikasi</h3></summary>
  <p><strong>Catatan:</strong> Menjamin posisi aman aktuator ketika pengendali berhenti memproses logika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengonfigurasi opsi `Set to 0` vs `Keep last value` vs `Substitute value` per kanal DO/AO.</p>
  <h4>Poin bahasan</h4><p>Membahas respons output saat fault berdasarkan PLCprogramming.io (2026) dan Siemens SIMATIC S7-1200 System Manual V4.7 (12/2024). Sumber: PLCprogramming.io (2026); Siemens, SIMATIC S7-1200 System Manual V4.7 (2024).</p>
  <h4>Definisi &amp; notasi</h4><p><code>Fail-safe state</code>: kondisi daya teraman (umumnya berhenti/tutup) ketika CPU kehilangan kendali.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan semua output penggerak motor (<code>DO_KM</code>) ke <code>0</code> saat CPU STOP; pengecualian `Keep last value` hanya boleh bila diwajibkan kajian risiko proses.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada pemanas industri 120 kW, konfigurasi DO ke <code>Set to 0</code> memastikan elemen pemanas mati saat PLC fault, mencegah risiko kebakaran. <strong>Latihan:</strong> Tentukan state fault paling aman (0, 1, atau hold) untuk: (a) pompa kimia dosis asam, (b) katup buang darurat normally-closed, (c) lampu indikator sehat panel.</p>
  <h4>Batas Cakupan</h4><p>Verifikasi aktual dengan uji cabut komunikasi fisik pada saat komisioning.</p>
  <h4>Keterkaitan</h4><p>Melengkapi keamanan pemulihan daya pada Subbab 9G.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan seluruh modul output otomatis mati saat watchdog timeout tanpa memeriksa pengaturan kanal masing-masing.</p>
  </details>
  <details>
  <summary><h3>E. Cyclic Interrupt OB dan task periodik untuk pembacaan stabil</h3></summary>
  <p><strong>Catatan:</strong> Menjaga konsistensi interval sampling pada kalkulasi integral atau deteksi pulsa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memisahkan beban tugas berprioritas tinggi (periodik tetap) dari tugas siklik latar.</p>
  <h4>Poin bahasan</h4><p>Membahas penjadwalan task periodik dan pengaruh jitter sesuai IEC 61131-3:2025 dan PLCprogramming.io (2026). Sumber: IEC 61131-3:2025; PLCprogramming.io (2026).</p>
  <h4>Definisi &amp; notasi</h4><p><code>T_int</code>: periode interupsi (ms); <code>t_exec</code>: waktu eksekusi interupsi (ms); utilisasi CPU <code>U = t_exec / T_int</code>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jaga utilisasi total seluruh interupsi periodik <code>&Sigma;(t_exec / T_int) &le; 30%</code> agar tugas siklik utama dan komunikasi tidak kelaparan waktu (starvation).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Dua interupsi berjalan dengan beban <code>2 ms</code> tiap <code>20 ms</code> (<code>10%</code>) dan <code>3 ms</code> tiap <code>25 ms</code> (<code>12%</code>). Total utilisasi interupsi <code>22%</code> (aman, tersisa 78% untuk siklik &amp; komunikasi). <strong>Latihan:</strong> Hitung total utilisasi bila ditambahkan interupsi ketiga berdurasi <code>1,5 ms</code> setiap <code>10 ms</code>.</p>
  <h4>Batas Cakupan</h4><p>Tidak digunakan untuk kendali servo sub-milidetik.</p>
  <h4>Keterkaitan</h4><p>Mempengaruhi kestabilan total scan pada Subbab 10A.</p>
  <h4>Kesalahan umum</h4><p>Membuat interupsi 1 ms berisi logika berat sehingga menghabiskan 100% CPU dan memicu watchdog fault beruntun.</p>
  </details>
  <details>
  <summary><h3>F. Pengukuran performa jangka panjang: tren min/cur/max scan time</h3></summary>
  <p><strong>Catatan:</strong> Mendeteksi pembengkakan kode atau kebocoran antrean komunikasi sejak dini.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menampilkan nilai scan time saat ini dan puncak di SCADA untuk pemeliharaan prediktif.</p>
  <h4>Poin bahasan</h4><p>Membahas pencatatan statistik scan time sebagai bagian manajemen kesehatan PLC sesuai PLCprogramming.io (2026). Sumber: PLCprogramming.io (2026).</p>
  <h4>Definisi &amp; notasi</h4><p><code>T_min</code>, <code>T_cur</code>, <code>T_max</code>: nilai siklus minimum, aktual, dan maksimum (ms).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan rasio <code>T_max / T_cur</code>; bila melebihi <code>3,0</code> secara berulang atau <code>T_max &gt; 0,7 &times; T_wd</code>, terbitkan peringatan dini ke tim rekayasa.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Sebuah CPU mencatat <code>T_cur = 18 ms</code> dan <code>T_max = 112 ms</code> pada <code>T_wd = 150 ms</code> (<code>74,7%</code> dari batas watchdog); sistem wajib diaudit sebelum menyebabkan trip produksi. <strong>Latihan:</strong> Hitung persentase utilisasi watchdog bila <code>T_max = 88 ms</code> dan <code>T_wd = 120 ms</code>, lalu berikan status normal atau waspada.</p>
  <h4>Batas Cakupan</h4><p>Gunakan variabel statistik bawaan CPU agar overhead pengukuran minimal.</p>
  <h4>Keterkaitan</h4><p>Menutup bagian logika internal PLC sebelum masuk komunikasi jaringan di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Tidak pernah mencatat nilai puncak scan sehingga lonjakan periodik tiap pergantian shift tidak pernah terlihat.</p>
  </details>
</details>


<details>
<summary><h2>Bab 11: Protokol Modbus RTU (RS-485): Frame, Function Code, dan CRC-16</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas komunikasi serial setengah dupleks Modbus RTU di atas RS-485, struktur ADU/PDU, pengalamatan register, dan waktu transmisi.</p>
  <details>
  <summary><h3>A. Arsitektur Master/Slave (Client/Server) dan topologi RS-485 daisy-chain</h3></summary>
  <p><strong>Catatan:</strong> Memastikan pengawatan fisik 2-kawat RS-485 bebas pantulan sinyal dan stub berlebih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung batas jumlah node per segmen RS-485 dan memasang resistor terminasi serta bias.</p>
  <h4>Poin bahasan</h4><p>Membahas model Client/Server dan lapisan serial Modbus RTU sesuai Modbus.org Application Protocol Specification V1.1b3 (2012). Sumber: Modbus.org, Application Protocol Specification V1.1b3 (2012).</p>
  <h4>Definisi &amp; notasi</h4><p><code>ADU_RTU</code>: maks 256 byte (1 byte alamat + maks 253 byte PDU + 2 byte CRC); terminasi ujung <code>120 &Omega;</code>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan topologi daisy-chain lurus tanpa cabang bintang (star); pasang tepat 2 resistor terminasi <code>120 &Omega;</code> di kedua ujung terjauh saluran (total impedansi efektif paralel <code>60 &Omega;</code>).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Sebuah trunk RS-485 sepanjang <code>450 m</code> menghubungkan 1 PLC Master dan 16 relay proteksi MCC (total <code>17 perangkat</code> &le; 32 unit load standar) dengan terminasi <code>120 &Omega;</code> hanya di node 1 dan node 17. <strong>Latihan:</strong> Hitung berapa nilai resistansi DC ideal yang terbaca multimeter saat saluran mati (tanpa bias) jika dua resistor <code>120 &Omega;</code> terpasang benar, dibandingkan bila terpasang 3 buah resistor terminasi.</p>
  <h4>Batas Cakupan</h4><p>Batas alamat logis Modbus RTU adalah 1–247 (0 = broadcast).</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar fisik integrasi inteligent MCC di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Memasang topologi bintang (star) atau mengaktifkan resistor terminasi di setiap perangkat sehingga komunikasi sering timeout.</p>
  </details>
  <details>
  <summary><h3>B. Struktur ADU/PDU Modbus RTU, Function Code, dan Exception Code</h3></summary>
  <p><strong>Catatan:</strong> Membaca byte frame hex untuk mendiagnosis permintaan dan respons error.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun frame permintaan `FC03` (Read Holding Registers) dan mengartikan kode exception 0x01–0x04.</p>
  <h4>Poin bahasan</h4><p>Membahas pengkodean Function Code (1–127) dan Exception (128–255 / +0x80) sesuai Modbus.org Application Protocol Specification V1.1b3 (2012). Sumber: Modbus.org, Application Protocol Specification V1.1b3 (2012).</p>
  <h4>Definisi &amp; notasi</h4><p><code>FC01/02</code>: Coil/Discrete Input; <code>FC03/04</code>: Holding/Input Register; <code>FC05/06</code>: Write Single; <code>FC15/16</code>: Write Multiple.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk respons exception, kurangi byte fungsi dengan <code>0x80</code> guna menemukan kode perintah gagal (misal <code>0x83</code> berarti error pada <code>FC03</code>).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Permintaan baca 4 register mulai alamat PDU <code>0x0000</code> ke slave <code>0x02</code> memiliki PDU <code>03 00 00 00 04</code> (5 byte); ADU lengkap berisi <code>1 + 5 + 2 = 8 byte</code>. Respons normal membawa <code>1 + 1 + 1 + 8 + 2 = 13 byte</code>. <strong>Latihan:</strong> Hitung jumlah byte total pada respons normal `FC03` apabila Master membaca <code>10 register</code> (20 byte data).</p>
  <h4>Batas Cakupan</h4><p>Pengkodean alamat numerik bersifat Big-Endian (MSB dikirim lebih dulu).</p>
  <h4>Keterkaitan</h4><p>Digunakan langsung saat analisis paket komunikasi Modbus TCP di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Membingungkan alamat 1-based (`40001`) dengan alamat PDU 0-based (`0x0000`) sehingga pembacaan bergeser 1 register.</p>
  </details>
  <details>
  <summary><h3>C. Penghitungan waktu transmisi byte dan jeda hening t3.5 antar-frame</h3></summary>
  <p><strong>Catatan:</strong> Menentukan batas throughput polling per detik pada berbagai baud rate.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung waktu kirim satu transaksi RTU (request + turnaround + response) dan maksimum polling rate.</p>
  <h4>Poin bahasan</h4><p>Membahas format karakter 11-bit (1 start, 8 data, 1 parity, 1 stop) dan interval 3,5 karakter berdasarkan Modbus.org Application Protocol Specification V1.1b3 (2012). Sumber: Modbus.org, Application Protocol Specification V1.1b3 (2012).</p>
  <h4>Definisi &amp; notasi</h4><p><code>B</code>: baud rate (bps); <code>t_char = 11 / B</code> (detik); <code>t3.5 = 3,5 &times; t_char</code> (tetap <code>1,75 ms</code> untuk B &gt; 19.200 bps).</p>
  <h4>Rumus &amp; prosedur</h4><p>Total waktu satu siklus polling = <code>(N_req + N_resp) &times; (11 / B) + 2 &times; t3.5 + t_turnaround</code>.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada <code>9.600 bps</code>, <code>t_char = 1,146 ms</code> dan <code>t3.5 = 4,01 ms</code>. Membaca 10 register (req 8 byte + resp 25 byte = 33 byte) memakan <code>33 &times; 1,146 = 37,8 ms</code> + jeda <code>2 &times; 4,01 = 8,0 ms</code> + turnaround <code>10 ms</code> = <code>55,8 ms</code> (~17,9 transaksi/detik). <strong>Latihan:</strong> Hitung total waktu satu transaksi (req 8 byte, resp 25 byte, turnaround 8 ms) pada baud rate <code>19.200 bps</code>.</p>
  <h4>Batas Cakupan</h4><p>Untuk 12 feeder MCC, polling berkelompok (block read) jauh lebih cepat daripada baca satuan.</p>
  <h4>Keterkaitan</h4><p>Dipakai langsung dalam anggaran bandwidth SCADA Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Memaksa polling 100 ms pada 30 slave di 9.600 bps sehingga bus selalu jenuh dan timeout.</p>
  </details>
  <details>
  <summary><h3>D. Endianness dan susunan byte/word pada data 32-bit (REAL / DINT)</h3></summary>
  <p><strong>Catatan:</strong> Mengatasi pembacaan angka arus/daya acak akibat urutan register terbalik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali 4 varian urutan byte (`ABCD`, `CDAB`, `DCBA`, `BADC`) pada meter daya dan relay MCC.</p>
  <h4>Poin bahasan</h4><p>Membahas aturan Big-Endian Modbus.org V1.1b3 (2012) serta praktik interoperabilitas vendor (swap word/byte). Sumber: Modbus.org, Application Protocol Specification V1.1b3 (2012).</p>
  <h4>Definisi &amp; notasi</h4><p><code>AB CD</code>: Big-Endian murni; <code>CD AB</code>: Word-swap; <code>DC BA</code>: Little-Endian penuh; <code>BA DC</code>: Byte-swap.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cocokkan nilai integer heksadesimal referensi (misalnya <code>230,0 V = 0x43660000</code> dalam IEEE-754) untuk memastikan mode word-swap perangkat.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Register 1 membaca <code>0x0000</code> dan Register 2 membaca <code>0x4366</code>. Jika digabung tanpa swap (<code>0x00004366</code>) terbaca mendekati nol; setelah word-swap (<code>CDAB</code>) menjadi <code>0x43660000</code> = <code>230,0 V</code>. <strong>Latihan:</strong> Jika arus terukur <code>100,0 A</code> (IEEE-754 = <code>0x42C80000</code>), tuliskan dua register 16-bit yang dikirim bila perangkat menggunakan format <code>CDAB</code>.</p>
  <h4>Batas Cakupan</h4><p>Modbus.org hanya menstandardisasi urutan byte dalam satu register 16-bit, bukan urutan antar-register 32-bit.</p>
  <h4>Keterkaitan</h4><p>Berlaku sama persis pada Modbus TCP di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Langsung menyalahkan kalibrasi sensor atau kabel RS-485 padahal masalah hanya perbedaan urutan word 32-bit.</p>
  </details>
  <details>
  <summary><h3>E. Verifikasi integritas data dengan CRC-16 dan penanganan timeout</h3></summary>
  <p><strong>Catatan:</strong> Memahami deteksi error transmisi dan strategi retry yang tidak membebani bus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung ukuran overhead CRC-16 dan merancang logika timeout/retry untuk satu slave yang mati.</p>
  <h4>Poin bahasan</h4><p>Membahas pemeriksaan CRC-16 (polinomial 0xA001) pada frame RTU sesuai Modbus.org Application Protocol Specification V1.1b3 (2012). Sumber: Modbus.org, Application Protocol Specification V1.1b3 (2012).</p>
  <h4>Definisi &amp; notasi</h4><p><code>CRC-16</code>: 2 byte terakhir frame RTU (dikirim LSB dulu, berbeda dari data Big-Endian).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila satu slave tidak merespons, terapkan timeout singkat (misal <code>150–300 ms</code>) dan maksimal <code>2 retry</code> sebelum menandai status <code>Comm_Fault</code> lalu lanjut ke slave berikutnya (back-off).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Dengan 12 slave dan 1 slave mati, bila timeout diset <code>2.000 ms</code> dengan <code>3 retry</code>, seluruh siklus terhenti <code>8.000 ms</code> per putaran. Menurunkannya ke <code>200 ms &times; 2</code> hanya menahan <code>600 ms</code> lalu ditandai fault sementara 11 slave lain tetap segar. <strong>Latihan:</strong> Hitung total waktu tunda satu putaran jika 2 dari 16 slave mati pada konfigurasi timeout <code>250 ms</code> dan <code>1 retry</code>.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada ketahanan jaringan RS-485 terhadap gangguan EMC industri.</p>
  <h4>Keterkaitan</h4><p>Menjaga keterbaharuan alarm MCC di SCADA Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menghentikan seluruh urutan polling saat satu perangkat sedang dicabut untuk perawatan.</p>
  </details>
</details>


<details>
<summary><h2>Bab 12: Protokol Modbus TCP/IP: MBAP Header, Port 502, dan Pemetaan Register</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas adaptasi Modbus di atas Ethernet industri, struktur header MBAP 7 byte, dan manajemen koneksi simultan.</p>
  <details>
  <summary><h3>A. Struktur frame Modbus TCP: MBAP header 7 byte dan penghapusan CRC</h3></summary>
  <p><strong>Catatan:</strong> Membedakan paket Modbus TCP dari RTU serta memanfaatkan TCP checksum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung panjang ADU Modbus TCP maksimum dan membaca kolom Transaction ID serta Unit ID.</p>
  <h4>Poin bahasan</h4><p>Membahas pemetaan ADU TCP (MBAP 7 byte + PDU maks 253 byte = 260 byte) sesuai Modbus.org Application Protocol Specification V1.1b3 (2012). Sumber: Modbus.org, Application Protocol Specification V1.1b3 (2012).</p>
  <h4>Definisi &amp; notasi</h4><p><code>MBAP</code>: Transaction ID (2 B) + Protocol ID `0x0000` (2 B) + Length (2 B) + Unit ID (1 B).</p>
  <h4>Rumus &amp; prosedur</h4><p>CRC-16 dihapus karena integritas paket telah ditangani Ethernet FCS dan TCP checksum; panjang total <code>ADU_TCP = 7 + panjang_PDU</code>.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Permintaan `FC03` membaca 12 holding register (PDU = 5 byte) memiliki ukuran ADU Modbus TCP tepat <code>7 + 5 = 12 byte</code> dengan field Length bernilai <code>6</code> (1 B Unit ID + 5 B PDU). <strong>Latihan:</strong> Hitung ukuran ADU Modbus TCP dan nilai field Length untuk respons `FC03` yang mengembalikan <code>12 register</code> (24 byte data).</p>
  <h4>Batas Cakupan</h4><p>Port standar IANA adalah <code>TCP 502</code>.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan komunikasi antara PLC, gateway serial, dan server SCADA Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan byte CRC-16 di akhir paket Modbus TCP atau mengira field Length ikut menghitung 6 byte header MBAP pertama.</p>
  </details>
  <details>
  <summary><h3>B. Peran Unit ID pada gateway Modbus TCP-to-RTU</h3></summary>
  <p><strong>Catatan:</strong> Mengakses puluhan relay serial MCC melalui satu alamat IP gateway tunggal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang tabel routing IP + Unit ID untuk sistem hybrid Ethernet-serial.</p>
  <h4>Poin bahasan</h4><p>Membahas fungsi Unit Identifier dalam arsitektur gateway sesuai Modbus.org Application Protocol Specification V1.1b3 (2012). Sumber: Modbus.org, Application Protocol Specification V1.1b3 (2012).</p>
  <h4>Definisi &amp; notasi</h4><p><code>Unit ID</code>: 1–247 untuk perangkat serial di belakang gateway; umumnya <code>0</code> atau <code>255</code> untuk perangkat TCP langsung.</p>
  <h4>Rumus &amp; prosedur</h4><p>Arahkan semua permintaan untuk satu segmen RS-485 ke IP gateway yang sama, lalu bedakan setiap slave dengan <code>Unit ID</code> unik.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Gateway IP <code>192.168.10.50:502</code> meneruskan paket <code>Unit ID = 1..12</code> ke 12 starter MCC pada satu kabel RS-485. Total port IP yang dipakai di switch tetap <code>1</code>. <strong>Latihan:</strong> Jika satu gateway hanya melayani maksimum 16 slave dengan baud rate 19.200 bps, berapa gateway minimal yang dibutuhkan untuk 44 feeder MCC tanpa menurunkan kinerja?</p>
  <h4>Batas Cakupan</h4><p>Gateway tidak boleh dibanjiri permintaan paralel dari banyak client tanpa antrean internal.</p>
  <h4>Keterkaitan</h4><p>Diterapkan pada topologi jaringan MCC cerdas Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menulis alamat IP yang sama namun lupa mengubah `Unit ID` sehingga 12 faceplate HMI menampilkan data motor yang sama.</p>
  </details>
  <details>
  <summary><h3>C. Pengalamatan blok register (0x, 1x, 3x, 4x) dan aturan blok maksimum</h3></summary>
  <p><strong>Catatan:</strong> Mengoptimalkan jumlah paket TCP untuk membaca ratusan tag secara efisien.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung batas maksimum 125 register per transaksi `FC03` dan jumlah paket yang diperlukan.</p>
  <h4>Poin bahasan</h4><p>Membahas batas jumlah elemen per perintah Modbus (`FC03` maks 125 register; `FC16` maks 123 register) sesuai Modbus.org Application Protocol Specification V1.1b3 (2012). Sumber: Modbus.org, Application Protocol Specification V1.1b3 (2012).</p>
  <h4>Definisi &amp; notasi</h4><p><code>4xxxx</code>: Holding Register (R/W); <code>3xxxx</code>: Input Register (R); <code>0xxxx</code>: Coil; <code>1xxxx</code>: Discrete Input.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bagi blok register kontinu berukuran <code>N</code> ke dalam <code>ceil(N / 125)</code> transaksi `FC03` agar meminimalkan latensi round-trip.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk menyalin <code>320 holding register</code> data tren MCC, bagi menjadi <code>ceil(320 / 125) = 3 transaksi</code> (125 + 125 + 70 register). <strong>Latihan:</strong> Tentukan jumlah minimum transaksi `FC16` (maks 123 register) untuk menulis <code>260 holding register</code> parameter setpoint ke PLC.</p>
  <h4>Batas Cakupan</h4><p>Tidak mendukung transaksi lintas-celah alamat yang tidak diizinkan server.</p>
  <h4>Keterkaitan</h4><p>Meningkatkan efisiensi akuisisi data SCADA Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Membaca 120 register dalam 120 transaksi terpisah sehingga menambah overhead jaringan lebih dari 100&times;.</p>
  </details>
  <details>
  <summary><h3>D. Manajemen koneksi soket TCP simultan dan keep-alive</h3></summary>
  <p><strong>Catatan:</strong> Menghindari habisnya slot soket koneksi pada modul PLC atau gateway.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung batas koneksi TCP klien sekaligus menghindari kebocoran soket menggantung (half-open).</p>
  <h4>Poin bahasan</h4><p>Membahas batas resource koneksi TCP pada PLC kelas S7-1200 sesuai Siemens SIMATIC S7-1200 System Manual V4.7 (12/2024). Sumber: Siemens, SIMATIC S7-1200 System Manual V4.7 (2024).</p>
  <h4>Definisi &amp; notasi</h4><p><code>N_socket</code>: jumlah maksimum koneksi simultan yang diizinkan server Modbus TCP.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan satu koneksi TCP persisten per klien (HMI, SCADA, Historian) dan aktifkan TCP keep-alive agar soket terputus segera dibebaskan.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Server gateway menyediakan <code>8 slot TCP</code>. Dengan 2 server SCADA, 2 HMI, dan 1 PLC (total <code>5 koneksi</code>), tersisa <code>3 slot</code> cadangan untuk laptop komisioning. <strong>Latihan:</strong> Jelaskan apa yang terjadi bila 4 client tidak menutup koneksi dengan rapi saat restart dan batas server hanya 6 soket.</p>
  <h4>Batas Cakupan</h4><p>Untuk keamanan siber, batasi akses port 502 menggunakan VLAN kontrol/firewall.</p>
  <h4>Keterkaitan</h4><p>Penting saat merancang arsitektur redundan HMI–SCADA Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Membuka lalu menutup koneksi TCP baru setiap 200 ms sehingga memicu penumpukan status `TIME_WAIT`.</p>
  </details>
  <details>
  <summary><h3>E. Pemetaan skala integer vs floating point pada register Modbus</h3></summary>
  <p><strong>Catatan:</strong> Menghemat separuh bandwidth register dengan memakai skala tetap (fixed-point).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengonversi nilai arus/tegangan dengan faktor skala `0,1` atau `0,01` di dalam 1 register `INT/UINT`.</p>
  <h4>Poin bahasan</h4><p>Membahas efisiensi pemodelan register 16-bit vs 32-bit sesuai Modbus.org Application Protocol Specification V1.1b3 (2012). Sumber: Modbus.org, Application Protocol Specification V1.1b3 (2012).</p>
  <h4>Definisi &amp; notasi</h4><p><code>Nilai_EU = Raw_UINT &times; Faktor_Skala</code>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pakai faktor skala <code>0,1</code> untuk tegangan/arus (rentang <code>0–6.553,5</code>) bila hanya butuh 1 angka desimal, guna memotong ukuran register 50% dibandingkan `REAL`.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Tegangan <code>398,4 V</code> dikirim sebagai integer <code>3984</code> (1 register, faktor <code>0,1</code>). Untuk 12 feeder &times; 6 parameter, kebutuhan hanya <code>72 register</code> (hemat 72 register vs `REAL`). <strong>Latihan:</strong> Hitung nilai integer yang dikirim untuk arus <code>142,75 A</code> dengan faktor skala <code>0,01</code> dan periksa apakah muat dalam tipe <code>UINT</code>.</p>
  <h4>Batas Cakupan</h4><p>Dokumentasikan faktor skala dan satuan tiap register dalam Modbus Register Map resmi.</p>
  <h4>Keterkaitan</h4><p>Langsung dipakai pada integrasi meter daya MCC Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Tidak mendokumentasikan faktor skala `0,1` sehingga arus `25,0 A` ditampilkan di SCADA sebagai `250 A`.</p>
  </details>
  <details>
  <summary><h3>F. Pertimbangan dasar segmentasi jaringan OT dan firewall port 502</h3></summary>
  <p><strong>Catatan:</strong> Melindungi protokol Modbus TCP yang tanpa autentikasi dari akses tak berwenang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memisahkan VLAN kontrol dari jaringan kantor dan menyusun aturan whitelist IP sederhana.</p>
  <h4>Poin bahasan</h4><p>Membahas risiko keamanan bawaan Modbus TCP (tanpa enkripsi/autentikasi) menurut Modbus.org V1.1b3 (2012) dan arsitektur industri Siemens SIMATIC S7-1200 System Manual V4.7 (12/2024). Sumber: Modbus.org, Application Protocol Specification V1.1b3 (2012); Siemens, SIMATIC S7-1200 System Manual V4.7 (2024).</p>
  <h4>Definisi &amp; notasi</h4><p><code>VLAN OT</code>: jaringan terisolasi khusus PLC, HMI, dan MCC; <code>ACL</code>: Access Control List firewall.</p>
  <h4>Rumus &amp; prosedur</h4><p>Batasi port <code>TCP 502</code> hanya antara IP server SCADA dan PLC terdaftar; blokir penulisan (`FC05/06/15/16`) dari perangkat diagnostik baca-saja.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Menempatkan seluruh PLC (<code>10.20.1.0/24</code>) dan SCADA (<code>10.20.2.0/24</code>) di belakang firewall dengan aturan allow hanya <code>TCP 502</code> dari IP <code>10.20.2.10</code> mencegah PC kantor mengirim perintah Start liar. <strong>Latihan:</strong> Sebutkan 3 tindakan dasar pengamanan saat menghubungkan panel MCC Modbus TCP ke jaringan pabrik.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas audit penetrasi IEC 62443 secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Menjaga integritas kendali jarak jauh SCADA Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan port Ethernet PLC langsung ke router Wi-Fi kantor tanpa isolasi VLAN.</p>
  </details>
</details>


<details>
<summary><h2>Bab 13: Jaringan PROFIBUS DP: Lapisan Fisik RS-485, Baud Rate, dan Terminasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan aturan instalasi fisik PROFIBUS DP berkecepatan tinggi hingga 12 Mbps, panjang segmen, dan terminasi aktif.</p>
  <details>
  <summary><h3>A. Hubungan baud rate dan panjang maksimum segmen kabel Tipe A</h3></summary>
  <p><strong>Catatan:</strong> Memilih kecepatan bus yang sesuai dengan total jarak bentangan kabel lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mencocokkan baud rate 9,6 kbps–12 Mbps dengan batas panjang segmen dan menentukan kebutuhan repeater.</p>
  <h4>Poin bahasan</h4><p>Membahas tabel baud rate vs panjang segmen RS-485 PROFIBUS sesuai Contrologica (2019), PR electronics, dan PROFIBUS Installation Guideline V1.14 (2015). Sumber: PROFIBUS International, Installation Guideline V1.14 (2015); Schneider Electric, TeSys Tera PROFIBUS DP Guide.</p>
  <h4>Definisi &amp; notasi</h4><p>Kabel Tipe A: impedansi <code>135–165 &Omega;</code>; batas segmen: <code>1.200 m</code> (9,6 kbps), <code>1.000 m</code> (93,75 kbps), <code>400 m</code> (500 kbps), <code>200 m</code> (1,5 Mbps), <code>100 m</code> (3–12 Mbps).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika total panjang rute melebihi batas pada baud rate target, turunkan baud rate atau sisipkan repeater RS-485 (maksimal 9 repeater seri antar-node).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Ruang MCC sepanjang <code>160 m</code> dengan target kecepatan <code>1,5 Mbps</code> masih muat dalam 1 segmen (batas <code>200 m</code>). Namun jika kecepatan dinaikkan ke <code>12 Mbps</code> (batas <code>100 m</code>), wajib memasang <code>1 repeater</code> di titik tengah (2 segmen &times; 80 m). <strong>Latihan:</strong> Tentukan jumlah minimum repeater untuk rute total <code>340 m</code> pada baud rate <code>1,5 Mbps</code>.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada PROFIBUS DP tembaga RS-485; tidak membahas PROFIBUS PA instrumen proses (1.900 m).</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan desain fisik jaringan MCC di Bab 14 dan Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan 12 Mbps pada bentangan kabel 250 m tanpa repeater sehingga paket data rusak terus-menerus.</p>
  </details>
  <details>
  <summary><h3>B. Batas 32 perangkat per segmen dan aturan penghitungan repeater</h3></summary>
  <p><strong>Catatan:</strong> Menghindari kelebihan beban elektrik transceiver RS-485 dalam satu segmen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung jumlah segmen dan repeater untuk panel MCC berjumlah puluhan hingga ratusan starter.</p>
  <h4>Poin bahasan</h4><p>Membahas batas 32 node fisik per segmen (termasuk master, slave, repeater, dan alat pemrograman) berdasarkan PROFIBUS Installation Guideline V1.14 (2015). Sumber: PROFIBUS International, Installation Guideline V1.14 (2015).</p>
  <h4>Definisi &amp; notasi</h4><p><code>N_seg = ceil(N_total / 30)</code> (menyisakan 2 slot per segmen untuk repeater masuk/keluar atau laptop diagnostik).</p>
  <h4>Rumus &amp; prosedur</h4><p>Batas keras alamat logis satu bus PROFIBUS adalah 126 stasiun (0–125); setiap repeater dihitung sebagai 1 beban fisik pada masing-masing sisi segmen yang disentuhnya.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Sebuah MCC memiliki <code>48 starter</code> cerdas + <code>1 PLC Master</code> (49 perangkat). Segmen 1 memuat Master + 29 starter + Repeater 1 (31 beban); Segmen 2 memuat Repeater 1 + 19 starter (20 beban). Total hanya perlu <code>1 repeater</code>. <strong>Latihan:</strong> Hitung jumlah minimum repeater yang dibutuhkan bila sebuah pabrik memiliki <code>90 unit</code> starter PROFIBUS DP dan <code>1 Master</code>.</p>
  <h4>Batas Cakupan</h4><p>Repeater hanya memperluas segmen elektrik tanpa memperbesar batas alamat logis 126.</p>
  <h4>Keterkaitan</h4><p>Melengkapi batas panjang segmen pada Subbab 13A.</p>
  <h4>Kesalahan umum</h4><p>Melupakan bahwa konektor repeater dan perangkat pemrograman ikut dihitung dalam kuota 32 perangkat per segmen.</p>
  </details>
  <details>
  <summary><h3>C. Terminasi aktif RS-485 (390 Ω – 220 Ω – 390 Ω) dan suplai 5 V</h3></summary>
  <p><strong>Catatan:</strong> Memahami alasan teknis mengapa perangkat ujung PROFIBUS tidak boleh dimatikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung impedansi efektif rangkaian terminasi aktif dan memverifikasi ketersediaan daya +5 V.</p>
  <h4>Poin bahasan</h4><p>Membahas rangkaian terminasi aktif 3 resistor dengan suplai +5 V sesuai PROFIBUS Installation Guideline V1.14 (2015) dan Felser PROFIBUS Manual. Sumber: PROFIBUS International, Installation Guideline V1.14 (2015).</p>
  <h4>Definisi &amp; notasi</h4><p><code>390 &Omega;</code> pull-up (+5 V ke B), <code>220 &Omega;</code> antar-jalur (A–B), <code>390 &Omega;</code> pull-down (A ke DGND).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk sinyal AC frekuensi tinggi, suplai +5 V dianggap hubung singkat sehingga impedansi terminasi efektif adalah <code>220 || (390 + 390) = 171,6 &Omega;</code>.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Hitung paralel <code>(220 &times; 780) / (220 + 780) = 171.600 / 1.000 = 171,6 &Omega;</code> (menjaga batas atas toleransi impedansi gelombang kabel Tipe A). Ketika sakelar terminator aktif, kedua ujung bus harus selalu berdaya. <strong>Latihan:</strong> Jelaskan apa yang terjadi pada sinyal PROFIBUS bila perangkat terakhir pada bus dimatikan untuk perawatan sementara kabel terminasinya masih terpasang di konektor perangkat tersebut.</p>
  <h4>Batas Cakupan</h4><p>Konektor M12 atau D-Sub 9 pin resmi menyediakan sakelar terminasi ON/OFF bawaan.</p>
  <h4>Keterkaitan</h4><p>Merupakan akar penyebab #1 kegagalan bus PROFIBUS pada komisioning Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menyalakan sakelar terminasi `ON` pada perangkat tengah atau mematikan suplai 5 V pada node ujung.</p>
  </details>
  <details>
  <summary><h3>D. Panjang kabel cabang (spur line) dan batas kapasitansi pada 12 Mbps</h3></summary>
  <p><strong>Catatan:</strong> Menghindari pantulan lokal akibat kabel cabang pendek menuju port diagnostik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan apakah panjang spur line masih diizinkan pada baud rate operasional bus.</p>
  <h4>Poin bahasan</h4><p>Membahas batas panjang spur line berdasarkan PROFIBUS Interconnection Technology V1.4 (2007) dan Installation Guideline V1.14 (2015). Sumber: PROFIBUS International, Installation Guideline V1.14 (2015).</p>
  <h4>Definisi &amp; notasi</h4><p><code>L_spur</code>: panjang kumulatif seluruh kabel cabang dalam 1 segmen (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada baud rate <code>&ge; 3 Mbps</code> (terutama <code>12 Mbps</code>), hindari spur line sama sekali (<code>0 m</code>); gunakan konektor D-Sub 9 pin piggyback dengan induktor 110 nH internal.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada <code>1,5 Mbps</code>, total seluruh spur line yang masih diizinkan adalah <code>6,6 m</code> (maks ~0,3 m per cabang). Memasang 10 cabang masing-masing <code>1,0 m</code> (total <code>10 m</code>) akan memicu error telegram. <strong>Latihan:</strong> Berapa maksimum rata-rata panjang per cabang jika terdapat 12 perangkat pada satu segmen 1,5 Mbps dengan batas total spur <code>6,6 m</code>?</p>
  <h4>Batas Cakupan</h4><p>Kabel Tipe A memiliki kapasitansi tipikal &le;30 pF/m.</p>
  <h4>Keterkaitan</h4><p>Meningkatkan margin kualitas sinyal saat diuji dengan osiloskop/bus analyzer.</p>
  <h4>Kesalahan umum</h4><p>Menyambung kabel cabang 2 m memakai terminal blok biasa untuk mengambil sinyal ke alat uji.</p>
  </details>
  <details>
  <summary><h3>E. Pinout konektor D-Sub 9 pin dan aturan kabel masuk (IN) / keluar (OUT)</h3></summary>
  <p><strong>Catatan:</strong> Mencegah terbaliknya sinyal A (hijau) dan B (merah) serta hilangnya sambungan downstream.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi sambungan Pin 3 (B/Red), Pin 8 (A/Green), Pin 5 (DGND), Pin 6 (+5V) serta fungsi sakelar terminator.</p>
  <h4>Poin bahasan</h4><p>Membahas standar D-Sub 9 pin RS-485 sesuai PROFIBUS Installation Guideline V1.14 (2015) dan Schneider Electric TeSys Tera Guide. Sumber: PROFIBUS International, Installation Guideline V1.14 (2015); Schneider Electric, TeSys Tera PROFIBUS DP Guide.</p>
  <h4>Definisi &amp; notasi</h4><p>Pin 3 = <code>RxD/TxD-P (B, Merah)</code>; Pin 8 = <code>RxD/TxD-N (A, Hijau)</code>; Pin 5 = <code>DGND</code>; Pin 6 = <code>+5 V VP</code>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada node ujung dengan terminasi `ON`, kabel wajib masuk ke port bertanda panah masuk (`IN`). Mengaktifkan terminasi `ON` akan memutus jalur fisik ke port `OUT`.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Jika 10 laci MCC terhubung seri dan teknisi tak sengaja menaikkan sakelar terminasi ke `ON` pada laci ke-4, maka laci ke-5 hingga ke-10 langsung putus dari jaringan seketika. <strong>Latihan:</strong> Sebutkan pasangan warna dan nomor pin standar PROFIBUS serta cek gejala apa yang muncul jika kabel A dan B tertukar di satu titik tengah.</p>
  <h4>Batas Cakupan</h4><p>Gunakan konektor dengan jendela inspeksi tembus pandang dan terminal IDC/sekrup terverifikasi.</p>
  <h4>Keterkaitan</h4><p>Menjadi cek fisik wajib sebelum energize panel MCC di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan kabel node ujung ke lubang `OUT` alih-alih `IN` sehingga terminator aktif tidak tersambung ke saluran.</p>
  </details>
  <details>
  <summary><h3>F. Panjang minimum kabel antar-perangkat (≥1 m pada baud rate tinggi)</h3></summary>
  <p><strong>Catatan:</strong> Mencegah distorsi sinyal akibat kopling kapasitif terlalu rapat pada bus ≥1,5 Mbps.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merencanakan panjang loop kabel patch antar-laci MCC yang bersebelahan.</p>
  <h4>Poin bahasan</h4><p>Membahas jarak minimum antar-node pada 1,5–12 Mbps menurut PROFIBUS Installation Guideline V1.14 (2015). Sumber: PROFIBUS International, Installation Guideline V1.14 (2015).</p>
  <h4>Definisi &amp; notasi</h4><p><code>L_min = 1 m</code> direkomendasikan antar-dua stasiun pada baud rate <code>&ge; 1,5 Mbps</code>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Meskipun laci MCC hanya berjarak fisik 20 cm, bentuk gulungan atau loop rapi sepanjang <code>1,0 m</code> agar impedansi jalur stabil dan bebas pantulan dekat.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Dalam 1 kolom vertikal berisi 6 laci starter MCC, penggunaan 5 kabel patch masing-masing <code>1,0 m</code> (total <code>5 m</code>) menjaga sinyal tetap bersih dan menyediakan kelonggaran saat laci ditarik keluar. <strong>Latihan:</strong> Hitung total panjang kabel dalam satu kabinet MCC berisi 4 kolom @ 6 laci bila jarak antar-laci <code>1,0 m</code> dan transisi antar-kolom <code>2,5 m</code>.</p>
  <h4>Batas Cakupan</h4><p>Tidak memengaruhi instalasi baud rate rendah (&le;500 kbps).</p>
  <h4>Keterkaitan</h4><p>Melengkapi kaidah panjang total segmen Subbab 13A.</p>
  <h4>Kesalahan umum</h4><p>Memotong kabel patch PROFIBUS terlalu pendek (15 cm) sehingga memicu pantulan gelombang di 12 Mbps.</p>
  </details>
</details>


<details>
<summary><h2>Bab 14: Konfigurasi Master-Slave PROFIBUS DP, File GSD, dan Diagnostik Bus</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas konfigurasi perangkat lunak bus, integrasi file GSD pabrikan MCC, serta estimasi waktu siklus token PROFIBUS.</p>
  <details>
  <summary><h3>A. Peran Master Kelas 1, Master Kelas 2, dan Slave pasif</h3></summary>
  <p><strong>Catatan:</strong> Membedakan pengendali siklik utama dari perangkat diagnostik atau HMI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan jumlah Master Kelas 1 dan 2 serta memetakan pertukaran data siklik vs asiklik.</p>
  <h4>Poin bahasan</h4><p>Membahas arsitektur komunikasi DP-V0/DP-V1 (Master Class 1 & 2) sesuai PR electronics dan Schneider Electric TeSys Tera Guide. Sumber: Schneider Electric, TeSys Tera PROFIBUS DP Guide.</p>
  <h4>Definisi &amp; notasi</h4><p><code>MS1</code>: Master Kelas 1 (PLC utama, baca/tulis siklik); <code>MS2</code>: Master Kelas 2 (laptop/alat konfigurasi, baca/tulis asiklik).</p>
  <h4>Rumus &amp; prosedur</h4><p>Setiap slave PROFIBUS hanya boleh dimiliki oleh 1 Master Kelas 1 untuk kendali output siklik; Master Kelas 2 hanya mengakses parameter asiklik sesuai permintaan.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> PLC S7-1200/1500 bertindak sebagai `MS1` membaca status 24 starter MCC setiap beberapa milidetik, sementara PC pemeliharaan bertindak sebagai `MS2` membaca log trip secara asiklik. <strong>Latihan:</strong> Sebutkan satu perbedaan utama antara pertukaran data `MS1` dan `MS2` terhadap waktu siklus bus.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada fungsi standar DP-V0 dan parameterisasi DP-V1.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan arsitektur monitoring MCC Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan dua PLC `MS1` yang mencoba menulis ke alamat slave output yang sama.</p>
  </details>
  <details>
  <summary><h3>B. Integrasi file GSD (General Station Description) ke konfigurasi perangkat keras</h3></summary>
  <p><strong>Catatan:</strong> Mengimpor definisi modul data slave pihak ketiga ke dalam perangkat lunak PLC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membaca versi revisi GSD, memilih telegram I/O yang tepat, dan menetapkan alamat byte input/output PLC.</p>
  <h4>Poin bahasan</h4><p>Membahas struktur file GSD dan pemetaan byte I/O sesuai Schneider Electric TeSys Tera Guide. Sumber: Schneider Electric, TeSys Tera PROFIBUS DP Guide.</p>
  <h4>Definisi &amp; notasi</h4><p><code>GSD</code>: berkas teks ASCII dari pabrikan slave yang memuat baud rate didukung, ukuran byte I/O, dan parameter diagnostik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu gunakan file GSD resmi sesuai revisi firmware perangkat MCC; pilih telegram ringkas yang memuat seluruh parameter yang benar-benar dibutuhkan SCADA.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Setiap starter pintar TeSys menggunakan telegram <code>8 byte Input / 4 byte Output</code>. Untuk 15 starter, total alamat memori proses yang dipesan adalah <code>120 byte Input</code> dan <code>60 byte Output</code>. <strong>Latihan:</strong> Hitung total alamat Input dan Output (byte) untuk 22 slave apabila masing-masing memakai telegram <code>12 byte In / 6 byte Out</code>.</p>
  <h4>Batas Cakupan</h4><p>GSD file untuk PROFIBUS berbeda dari file GSDML milik PROFINET.</p>
  <h4>Keterkaitan</h4><p>Mempengaruhi ukuran telegram dan waktu siklus bus di Subbab 14C.</p>
  <h4>Kesalahan umum</h4><p>Mengimpor file GSD versi lama yang tidak cocok dengan modul slave terbaru sehingga muncul error konfigurasi mismatch.</p>
  </details>
  <details>
  <summary><h3>C. Estimasi waktu siklus target token rotation (T_tr) PROFIBUS DP</h3></summary>
  <p><strong>Catatan:</strong> Memprediksi seberapa cepat PLC menerima pembaruan status dari seluruh slave MCC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung perkiraan waktu satu putaran polling siklik seluruh slave pada baud rate tertentu.</p>
  <h4>Poin bahasan</h4><p>Membahas perhitungan token passing dan waktu telegram RS-485 PROFIBUS sesuai PROFIBUS Installation Guideline V1.14 (2015). Sumber: PROFIBUS International, Installation Guideline V1.14 (2015).</p>
  <h4>Definisi &amp; notasi</h4><p><code>T_tr</code>: Target Token Rotation Time (ms); 1 karakter UART PROFIBUS = <code>11 bit</code> (even parity).</p>
  <h4>Rumus &amp; prosedur</h4><p>Perkirakan waktu 1 putaran untuk <code>N</code> slave: <code>T_bus &asymp; N &times; (N_in + N_out + 18) &times; (11 / B) + N &times; t_delay</code>.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada <code>1,5 Mbps</code> (1 byte = <code>7,33 &mu;s</code>), 20 slave dengan 10 B In + 4 B Out (total frame + overhead = 32 B/slave) dan jeda <code>0,1 ms</code>/slave membutuhkan <code>20 &times; (32 &times; 0,00733 + 0,1) = 6,69 ms</code>. <strong>Latihan:</strong> Perkirakan waktu siklus bus 20 slave yang sama apabila baud rate diturunkan menjadi <code>500 kbps</code>.</p>
  <h4>Batas Cakupan</h4><p>Nilai aktual sedikit bervariasi bergantung pada parameter `Min TSDR` dan lalu lintas asiklik.</p>
  <h4>Keterkaitan</h4><p>Dipakai untuk menilai waktu respons alarm MCC di SCADA Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan lonjakan `T_tr` saat banyak perangkat MS2/diagnostik aktif bersamaan sehingga memicu bus timeout.</p>
  </details>
  <details>
  <summary><h3>D. Alokasi alamat stasiun (Node Address) dan dokumentasi peta bus</h3></summary>
  <p><strong>Catatan:</strong> Menghindari konflik alamat ganda di dalam ruang MCC yang besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun tabel penomoran alamat logis PROFIBUS yang terstruktur menurut kolom panel.</p>
  <h4>Poin bahasan</h4><p>Membahas aturan pengalamatan 0–125 (biasanya 1–2 untuk Master, 3–125 untuk Slave) sesuai PROFIBUS Installation Guideline V1.14 (2015). Sumber: PROFIBUS International, Installation Guideline V1.14 (2015).</p>
  <h4>Definisi &amp; notasi</h4><p>Skema contoh: Kolom 1 = alamat <code>11–19</code>; Kolom 2 = <code>21–29</code>; Kolom 3 = <code>31–39</code>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sediakan alamat <code>0</code> untuk perangkat diagnostik/laptop dan tetapkan alamat melalui DIP switch atau konfigurasi permanen sebelum kabel bus disambungkan.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Dalam MCC 4 kolom berisi 6 laci per kolom, pola puluhan membuat teknisi langsung tahu bahwa node alamat <code>24</code> adalah Kolom 2, Laci ke-4 tanpa membuka denah. <strong>Latihan:</strong> Susun rentang alamat untuk 5 kolom MCC yang masing-masing memiliki 7 feeder cerdas dengan Master di alamat <code>2</code>.</p>
  <h4>Batas Cakupan</h4><p>Alamat 126 hanya dipakai sementara untuk slave baru sebelum diberi alamat operasional.</p>
  <h4>Keterkaitan</h4><p>Memudahkan troubleshooting cepat pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menetapkan dua laci MCC pada alamat yang sama sehingga kedua perangkat gagal masuk pertukaran data (data exchange).</p>
  </details>
  <details>
  <summary><h3>E. Diagnostik slave gagal (SF/BF LED) dan pembacaan byte diagnostik</h3></summary>
  <p><strong>Catatan:</strong> Mempercepat pencarian lokasi putus kabel atau node mati di dalam ruang MCC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menginterpretasikan indikator LED BF (Bus Fault) vs SF (System Fault) dan memetakan status koneksi tiap slave ke HMI.</p>
  <h4>Poin bahasan</h4><p>Membahas mekanisme status diagnostik PROFIBUS DP sesuai Schneider Electric TeSys Tera Guide. Sumber: Schneider Electric, TeSys Tera PROFIBUS DP Guide.</p>
  <h4>Definisi &amp; notasi</h4><p><code>BF</code>: Bus Fault (masalah komunikasi/kabel/alamat); <code>SF</code>: System Fault (konfigurasi atau gangguan internal perangkat).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tampilkan satu bit `Comm_OK` per slave pada layar ikhtisar diagnostik SCADA agar lokasi gangguan kabel putus langsung menunjuk antara node sehat terakhir dan node mati pertama.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Jika node 11–14 menunjukkan `Comm_OK = 1` dan node 15–20 menunjukkan `0`, titik putus kabel atau sakelar terminasi `ON` nyasar hampir pasti berada di antara laci 14 dan 15. <strong>Latihan:</strong> Jelaskan perbedaan dugaan akar masalah bila LED `BF` berkedip merah terus-menerus dibandingkan LED `BF` mati namun LED `SF` menyala.</p>
  <h4>Batas Cakupan</h4><p>Untuk analisis gelombang fisik lanjut diperlukan PROFIBUS analyzer.</p>
  <h4>Keterkaitan</h4><p>Terhubung langsung ke layar diagnostik sistem di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan kegagalan satu slave MCC hanya terlihat dari LED kecil di pintu panel tanpa alarm ke ruang kontrol.</p>
  </details>
</details>


<details>
<summary><h2>Bab 15: Arsitektur SCADA, Akuisisi Data, dan Polling Bandwidth Komunikasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas hubungan PLC–Server SCADA–Client HMI, perhitungan beban tag, historian, dan ketersediaan sistem.</p>
  <details>
  <summary><h3>A. Peran PLC vs SCADA vs HMI lokal pada sistem kontrol industri</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan logika kontrol kritis di PLC dan visualisasi/histori di SCADA.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan batas tanggung jawab masing-masing lapisan piramida otomasi untuk MCC pabrik.</p>
  <h4>Poin bahasan</h4><p>Membahas pembagian fungsi antara pengendali deterministik dan antarmuka supervisi berdasarkan ISA-101 (Yokogawa) dan arsitektur Modbus.org V1.1b3 (2012). Sumber: Yokogawa, ISA-101 HMI Strategy; Modbus.org, Application Protocol Specification V1.1b3 (2012).</p>
  <h4>Definisi &amp; notasi</h4><p><code>PLC</code>: kontrol waktu-nyata &amp; interlock; <code>SCADA</code>: supervisi, tren, alarm, laporan; <code>HMI</code>: panel operator lokal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan pernah menaruh interlock keselamatan atau kontrol urutan kritis di skrip server SCADA; seluruh logika pengaman wajib berjalan mandiri di PLC meskipun SCADA mati.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Jika komputer server SCADA restart selama 3 menit akibat pembaruan sistem, seluruh 12 pompa MCC yang dikendalikan PLC tetap berjalan normal dan aman tanpa gangguan. <strong>Latihan:</strong> Kelompokkan 4 fungsi berikut ke PLC atau SCADA: (1) interlock Forward-Reverse, (2) grafik tren arus 30 hari, (3) timer Fail-to-Start, (4) ekspor laporan bulanan kWh.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas lapisan DCS terintegrasi pabrik besar (dibahas pada bidang 02).</p>
  <h4>Keterkaitan</h4><p>Menjembatani lapisan PLC Bab 1–10 ke desain antarmuka Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan logika stop otomatis berdasarkan tangki penuh di skrip VB/Python SCADA sehingga saat PC hang tangki meluap.</p>
  </details>
  <details>
  <summary><h3>B. Perhitungan jumlah tag lisensi SCADA dan pertumbuhan tag ekspansi</h3></summary>
  <p><strong>Catatan:</strong> Memilih tingkat lisensi SCADA yang tepat tanpa membayar berlebih atau kehabisan kuota.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjumlahkan tag analog, diskrit, alarm, dan tag internal untuk seluruh feeder MCC.</p>
  <h4>Poin bahasan</h4><p>Membahas strukturisasi tag sistem supervisi sesuai praktik ISA-101 (Yokogawa). Sumber: Yokogawa, ISA-101 HMI Strategy.</p>
  <h4>Definisi &amp; notasi</h4><p><code>N_tag = N_alat &times; tag_per_alat + N_sistem + N_spare</code>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung tag per tipe peralatan standar (misal motor DOL = 12 tag, VFD = 20 tag, power meter = 18 tag), lalu tambahkan margin 25%–30% untuk ekspansi.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Sistem berisi 16 DOL (12 tag = 192), 6 VFD (20 tag = 120), 4 power meter (18 tag = 72), dan tag sistem (40) menghasilkan <code>424 tag</code>. Dengan margin 30%, totalnya <code>551,2</code> (pilih paket lisensi <code>1.000 tag</code>). <strong>Latihan:</strong> Hitung total tag minimum dengan margin 25% untuk 20 starter DOL (10 tag), 8 VFD (22 tag), dan 2 feeder incoming (25 tag).</p>
  <h4>Batas Cakupan</h4><p>Beberapa vendor hanya menghitung tag I/O eksternal dan menggratiskan tag internal.</p>
  <h4>Keterkaitan</h4><p>Digunakan langsung pada studi kasus Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan tag alarm turunan dan status komunikasi sehingga kuota lisensi habis di tengah proyek.</p>
  </details>
  <details>
  <summary><h3>C. Perhitungan bandwidth jaringan polling SCADA (kbps)</h3></summary>
  <p><strong>Catatan:</strong> Memastikan jaringan Ethernet atau tautan radio/VPN tidak jenuh akibat polling cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung laju data (bps/kbps) berdasarkan jumlah register, header TCP/IP, dan scan class.</p>
  <h4>Poin bahasan</h4><p>Membahas overhead paket Modbus TCP/Ethernet mengacu Modbus.org Application Protocol Specification V1.1b3 (2012). Sumber: Modbus.org, Application Protocol Specification V1.1b3 (2012).</p>
  <h4>Definisi &amp; notasi</h4><p>Overhead satu transaksi request+response Ethernet+IP+TCP &asymp; <code>132 byte</code> + payload data.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kelompokkan tag ke beberapa scan class: cepat (<code>1 s</code>) untuk status &amp; alarm, sedang (<code>5 s</code>) untuk arus/tegangan, lambat (<code>60 s</code>) untuk jam jalan &amp; kWh.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Membaca <code>100 register</code> (200 B payload) tiap <code>1 s</code> menimbulkan trafik <code>(132 + 200) &times; 8 = 2.656 bps</code> (<code>2,66 kbps</code>). Jika dibaca satu-satu (100 transaksi), trafik melonjak menjadi <code>107,2 kbps</code> (40&times; lebih boros). <strong>Latihan:</strong> Hitung bandwidth (kbps) bila 4 PLC masing-masing dipolling <code>120 register</code> (240 B payload) tiap <code>2 s</code> dalam 1 blok transaksi per PLC.</p>
  <h4>Batas Cakupan</h4><p>Pada LAN 100 Mbps, bandwidth Modbus umumnya sangat kecil namun kritis pada tautan seluler/radio jarak jauh.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pemilihan kecepatan jaringan di Bab 12 dan Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menyetel seluruh 500 tag (termasuk suhu ruang dan hour meter) pada laju polling 200 ms.</p>
  </details>
  <details>
  <summary><h3>D. Estimasi kapasitas penyimpanan Historian (deadband dan kompresi)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung ukuran hard disk/SSD server untuk penyimpanan tren 1 hingga 5 tahun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memperkirakan kebutuhan ruang disk mentah vs setelah penerapan deadband perubahan nilai.</p>
  <h4>Poin bahasan</h4><p>Membahas efisiensi pencatatan tren proses yang mendukung visualisasi histori ISA-101 (Yokogawa). Sumber: Yokogawa, ISA-101 HMI Strategy.</p>
  <h4>Definisi &amp; notasi</h4><p><code>Bytes_raw = N_analog &times; (3600 / T_log) &times; 8760 &times; B_rec &times; Tahun</code> (<code>B_rec &asymp; 16 byte/sampel</code> termasuk timestamp + quality).</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan logging berbasis perubahan (deadband <code>0,5%–1%</code>) untuk memangkas ukuran basis data rata-rata 60%–85% tanpa kehilangan informasi lonjakan.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Mencatat <code>100 tag analog</code> setiap <code>5 s</code> selama <code>3 tahun</code> menghasilkan <code>100 &times; 720 &times; 8.760 &times; 16 &times; 3 = 30,27 GB</code> data mentah. Dengan efisiensi deadband 75%, ukuran turun menjadi <code>7,57 GB</code>. <strong>Latihan:</strong> Hitung ukuran data mentah (GB) untuk <code>60 tag</code> dicatat tiap <code>10 s</code> selama <code>5 tahun</code> (asumsi <code>16 byte/sampel</code>).</p>
  <h4>Batas Cakupan</h4><p>Tambahkan cadangan 2&times; untuk indeks basis data, log alarm, dan backup.</p>
  <h4>Keterkaitan</h4><p>Mendukung tampilan tren historis HMI ISA-101 di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Merekam data 1 detik tanpa deadband sehingga disk server penuh sebelum tahun kedua berakhir.</p>
  </details>
  <details>
  <summary><h3>E. Sinkronisasi waktu (NTP) antar-PLC, server SCADA, dan SOE</h3></summary>
  <p><strong>Catatan:</strong> Menjamin urutan kronologis stempel waktu alarm saat terjadi trip beruntun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menilai kesalahan urutan kejadian apabila jam internal PLC dan server SCADA berbeda.</p>
  <h4>Poin bahasan</h4><p>Membahas pentingnya keselarasan timestamp untuk analisis gangguan lintas-perangkat mengacu standar diagnostik industri PLCprogramming.io (2026) dan Siemens SIMATIC S7-1200 System Manual V4.7 (12/2024). Sumber: PLCprogramming.io (2026); Siemens, SIMATIC S7-1200 System Manual V4.7 (2024).</p>
  <h4>Definisi &amp; notasi</h4><p><code>NTP</code>: Network Time Protocol (port UDP 123); akurasi tipikal LAN industri <code>1–10 ms</code>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan 1 server NTP lokal (di jaringan OT tanpa harus terhubung langsung ke internet) dan sinkronkan seluruh PLC, switch terkelola, serta server SCADA.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Tanpa NTP, jam PLC MCC melenceng <code>+3 menit 15 detik</code> dari SCADA. Saat feeder trip pukul <code>10:00:00</code>, log PLC mencatat <code>10:03:15</code> sehingga tampak seolah terjadi sesudah pompa berhenti. <strong>Latihan:</strong> Jelaskan mengapa akurasi NTP <code>&plusmn;5 ms</code> cukup untuk analisis alarm SCADA normal namun tidak memadai untuk urutan trip proteksi relay <code>1 ms</code> (SOE).</p>
  <h4>Batas Cakupan</h4><p>Urutan kejadian sub-milidetik membutuhkan sinkronisasi PTP (IEEE 1588) atau modul SOE khusus.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan diagnostik log gangguan Bab 10 dan Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan zona waktu (UTC vs WIB) sehingga timestamp alarm bergeser tepat 7 jam.</p>
  </details>
  <details>
  <summary><h3>F. Redundansi server SCADA dan ketersediaan (availability) sistem</h3></summary>
  <p><strong>Catatan:</strong> Menghitung peningkatan keandalan saat menggunakan pasangan server Primary–Standby.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung availability tahunan dan downtime rata-rata sistem tunggal vs redundan.</p>
  <h4>Poin bahasan</h4><p>Membahas ketersediaan operasi supervisi pabrik berbasis arsitektur keandalan standar industri. Sumber: Yokogawa, ISA-101 HMI Strategy.</p>
  <h4>Definisi &amp; notasi</h4><p><code>A = MTBF / (MTBF + MTTR)</code>; sistem paralel: <code>A_par = 1 - (1 - A_1)(1 - A_2)</code>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan perhitungan downtime tahunan <code>(1 - A) &times; 8.760 jam</code> untuk menjustifikasi biaya server kedua.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Server tunggal memiliki <code>A = 99,5%</code> (downtime <code>43,8 jam/tahun</code>). Dengan 2 server redundan paralel, <code>A_par = 1 - (0,005)^2 = 99,9975%</code> (downtime teoretis <code>0,22 jam/tahun</code> atau ~13 menit). <strong>Latihan:</strong> Hitung availability dan perkiraan jam downtime per tahun satu server dengan <code>MTBF = 4.000 jam</code> dan <code>MTTR = 8 jam</code>.</p>
  <h4>Batas Cakupan</h4><p>Faktor common-cause (seperti UPS atau switch tunggal) tetap harus dipisahkan agar angka teoretis tercapai.</p>
  <h4>Keterkaitan</h4><p>Melengkapi perancangan panel PSU/UPS Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Memasang dua server SCADA redundan tetapi keduanya dicolok ke satu MCB dan satu switch Ethernet yang sama.</p>
  </details>
</details>


<details>
<summary><h2>Bab 16: Desain High-Performance HMI Berbasis ISA-101 dan Manajemen Alarm</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan prinsip antarmuka operator modern yang mengurangi beban kognitif dan mempercepat diagnosis gangguan.</p>
  <details>
  <summary><h3>A. Hierarki tampilan 4 tingkat (Level 1–Level 4) sesuai ISA-101</h3></summary>
  <p><strong>Catatan:</strong> Menyusun navigasi layar yang konsisten dari ikhtisar seluruh pabrik hingga detail satu motor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang struktur layar Level 1 (Overview), Level 2 (Unit/Area), Level 3 (Detail/Sub-unit), dan Level 4 (Diagnostik).</p>
  <h4>Poin bahasan</h4><p>Membahas filosofi desain HMI dan hierarki navigasi sesuai Yokogawa ISA-101 Strategy. Sumber: Yokogawa, ISA-101 HMI Strategy.</p>
  <h4>Definisi &amp; notasi</h4><p><code>L1</code>: ringkasan KPI &amp; alarm pabrik; <code>L2</code>: kendali area MCC; <code>L3</code>: kontrol alat/faceplate; <code>L4</code>: konfigurasi &amp; diagnostik jaringan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan operator dapat berpindah dari layar ikhtisar `L1` ke faceplate motor bermasalah di `L3` dalam maksimal <code>2–3 klik</code>.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Sistem MCC 12 feeder menggunakan <code>1 layar L1</code> (status busbar &amp; ringkasan alarm), <code>2 layar L2</code> (Area Pompa &amp; Area Kipas), <code>1 faceplate template L3</code> (dipakai ulang 12&times;), dan <code>2 layar L4</code> (diagnostik Modbus/PROFIBUS &amp; setelan). <strong>Latihan:</strong> Hitung total layar unik yang dibutuhkan bila pabrik memiliki 4 area proses dan masing-masing memakai 1 faceplate template bersama.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada konsistensi tata letak dan navigasi fungsional, bukan animasi 3D.</p>
  <h4>Keterkaitan</h4><p>Menjadi panduan langsung pembuatan tampilan studi kasus Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menumpuk seluruh 12 motor, 30 meter, dan grafik dalam satu layar P&ID padat tanpa pembagian hierarki.</p>
  </details>
  <details>
  <summary><h3>B. Prinsip warna netral (grayscale) dan warna alarm bermakna</h3></summary>
  <p><strong>Catatan:</strong> Menghentikan penggunaan warna merah/hijau mencolok untuk status operasi normal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan palet warna kontras rendah untuk kondisi normal dan warna cerah khusus untuk kondisi abnormal.</p>
  <h4>Poin bahasan</h4><p>Membahas pendekatan visualisasi modern dan faktor manusia sesuai Yokogawa ISA-101 Strategy. Sumber: Yokogawa, ISA-101 HMI Strategy.</p>
  <h4>Definisi &amp; notasi</h4><p>Latar: abu-abu muda; Running: putih/abu terang; Stopped: abu gelap; Alarm Prioritas 1/2/3: merah / oranye / kuning (dengan bentuk unik).</p>
  <h4>Rumus &amp; prosedur</h4><p>Larang warna merah untuk mewakili kondisi `Running` normal atau hijau terang ber-gradasi pada pipa statis agar warna cerah hanya menarik mata saat terjadi alarm.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada layar L2 tradisional dengan 20 pompa berwarna hijau/merah menyala, operator membutuhkan rata-rata <code>8–12 detik</code> menemukan satu pompa trip. Pada layar ISA-101 abu-abu, satu ikon merah berkedip dengan segitiga peringatan terlihat dalam <code>&lt;1 detik</code>. <strong>Latihan:</strong> Buat tabel aturan warna dan simbol bentuk (redundant coding untuk buta warna) untuk 4 kondisi motor: Normal Run, Normal Stop, Warning, dan Trip.</p>
  <h4>Batas Cakupan</h4><p>Gunakan pengodean ganda (warna + ikon/huruf) agar ramah bagi operator dengan gangguan penglihatan warna.</p>
  <h4>Keterkaitan</h4><p>Meningkatkan kecepatan respons terhadap alarm MCC Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan warna merah untuk motor Running dan hijau untuk motor Stopped sehingga operator kebingungan saat ada trip.</p>
  </details>
  <details>
  <summary><h3>C. Visualisasi konteks angka: indikator rentang analog dan sparkline</h3></summary>
  <p><strong>Catatan:</strong> Mengubah angka mentah di layar menjadi informasi yang langsung terbaca baik/buruknya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggabungkan bar rentang operasi normal dengan penunjuk nilai aktual pada HMI.</p>
  <h4>Poin bahasan</h4><p>Membahas teknik penyajian nilai proses dalam konteks rentang normal sesuai Yokogawa ISA-101 Strategy. Sumber: Yokogawa, ISA-101 HMI Strategy.</p>
  <h4>Definisi &amp; notasi</h4><p>Rentang bar: biru/abu muda = zona normal; garis tepi = batas warning/trip; segitiga penunjuk = nilai aktual.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tambahkan sparkline tren singkat (misal <code>15–30 menit</code> terakhir) di samping variabel kritis (arus motor, tekanan header) agar operator tahu arah perubahan (naik/stabil/turun).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Menampilkan angka <code>148 A</code> sendirian tidak menjelaskan apa-apa. Dengan indikator rentang <code>0–200 A</code> (zona normal <code>90–150 A</code>, alarm <code>165 A</code>) dan tren naik, operator langsung tahu motor hampir mencapai beban puncak. <strong>Latihan:</strong> Rancang batas zona bar untuk pompa berkapasitas <code>I_FLA = 75 A</code> (zona normal 50%–95%, warning 100%, trip 115%).</p>
  <h4>Batas Cakupan</h4><p>Tetap tampilkan angka eksak di samping bar untuk pembacaan presisi.</p>
  <h4>Keterkaitan</h4><p>Memperkaya tampilan faceplate motor di Subbab 16D.</p>
  <h4>Kesalahan umum</h4><p>Hanya menampilkan puluhan kotak angka desimal 3 digit di layar tanpa batas normal atau indikator tren.</p>
  </details>
  <details>
  <summary><h3>D. Perancangan Faceplate motor standar dan kontrol konfirmasi dua langkah</h3></summary>
  <p><strong>Catatan:</strong> Menyeragamkan popup kontrol Start/Stop/Reset dan mencegah salah klik operator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendesain isi minimum faceplate MCC serta prosedur konfirmasi perintah kritis.</p>
  <h4>Poin bahasan</h4><p>Membahas konsistensi modul grafis toolkit HMI sesuai Yokogawa ISA-101 Strategy. Sumber: Yokogawa, ISA-101 HMI Strategy.</p>
  <h4>Definisi &amp; notasi</h4><p>Isi wajib faceplate: Tag &amp; Deskripsi, Status (Run/Stop/Trip/Ready), Mode (Auto/Man), Arus aktual, Jam jalan, Tombol perintah, dan daftar Permisif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan dialog konfirmasi (two-step execute) untuk perintah Start/Stop jarak jauh dari HMI serta batasi tombol Reset/Override hanya untuk level pengguna berwenang.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Satu faceplate generik `FP_MotorMCC` dipanggil secara dinamis menggunakan parameter indeks tag sehingga perbaikan tata letak cukup dilakukan di 1 tempat untuk seluruh 24 feeder. <strong>Latihan:</strong> Sebutkan 3 dampak keamanan bila tombol Start motor langsung mengeksekusi perintah hanya dengan 1 klik tanpa dialog konfirmasi dan pemeriksaan hak akses.</p>
  <h4>Batas Cakupan</h4><p>Hak akses pengguna (Operator, Teknisi, Engineer) diatur melalui login ber-role.</p>
  <h4>Keterkaitan</h4><p>Digunakan langsung untuk integrasi data starter MCC Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Membuat 24 layar popup terpisah dengan tata letak berbeda untuk motor yang sejenis.</p>
  </details>
  <details>
  <summary><h3>E. Manajemen alarm: prioritas, laju alarm, dan pencegahan alarm flood</h3></summary>
  <p><strong>Catatan:</strong> Menjaga jumlah alarm tetap dapat ditangani operator saat terjadi gangguan pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengelompokkan alarm ke 3 prioritas dan menghitung laju alarm per 10 menit.</p>
  <h4>Poin bahasan</h4><p>Membahas filosofi prioritas alarm sebagai bagian integral HMI sesuai Yokogawa ISA-101 Strategy. Sumber: Yokogawa, ISA-101 HMI Strategy.</p>
  <h4>Definisi &amp; notasi</h4><p>Target operasi stabil: <code>&le; 1–2 alarm per 10 menit</code> per operator; <code>&gt; 10 alarm per 10 menit</code> dikategorikan alarm flood.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan rasio distribusi sehat: ~<code>5%</code> Kritis/Tinggi, ~<code>15%</code> Sedang, ~<code>80%</code> Rendah; sembunyikan alarm turunan ketika induk gangguan (misal `Busbar Trip`) sudah aktif.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Saat tegangan busbar MCC padam, tanpa suppression akan muncul <code>24 alarm</code> (12 Undervoltage + 12 Loss-of-Feedback). Dengan alarm induk `Busbar Undervoltage`, 24 alarm turunan ditekan sehingga operator hanya melihat 1 akar masalah. <strong>Latihan:</strong> Jika satu shift 8 jam mencatat <code>144 alarm</code>, hitung rata-rata laju alarm per 10 menit dan tentukan apakah melebihi target ideal 2 alarm/10 menit.</p>
  <h4>Batas Cakupan</h4><p>Seluruh alarm harus memiliki tindakan operator yang jelas (actionable).</p>
  <h4>Keterkaitan</h4><p>Menentukan pemetaan bit alarm pada program PLC Bab 5 dan Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menyetel seluruh 100 pesan status (termasuk `Motor Started` normal) sebagai alarm merah berbunyi keras.</p>
  </details>
  <details>
  <summary><h3>F. Pengaturan dokumen HMI Philosophy dan HMI Style Guide proyek</h3></summary>
  <p><strong>Catatan:</strong> Menjamin keseragaman visual ketika dikerjakan oleh beberapa engineer berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun daftar periksa standar desain (font, ukuran tombol sentuh, hierarki, dan warna) sebelum coding layar.</p>
  <h4>Poin bahasan</h4><p>Membahas siklus hidup dokumentasi HMI Philosophy, Style Guide, dan Toolkit berdasarkan Yokogawa ISA-101 Strategy. Sumber: Yokogawa, ISA-101 HMI Strategy.</p>
  <h4>Definisi &amp; notasi</h4><p>Ukuran target sentuh HMI minimum: <code>44 &times; 44 px</code> (atau &ge;12 mm fisik) agar mudah ditekan dengan sarung tangan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kunci dokumen Style Guide sebelum pembuatan layar massal; lakukan review bersama operator lapangan pada tahap prototipe awal.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada layar HMI 10 inci resolusi <code>1024&times;600</code> (lebar fisik 220 mm), tombol selebar <code>80 px</code> memiliki ukuran fisik <code>17,2 mm</code> (aman ditekan operator). <strong>Latihan:</strong> Hitung lebar tombol minimum dalam piksel pada layar 15 inci (<code>1920&times;1080</code>, lebar fisik <code>344 mm</code>) agar mencapai ukuran fisik minimal <code>12 mm</code>.</p>
  <h4>Batas Cakupan</h4><p>Dokumen disimpan bersama paket arsip as-built proyek.</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan penerimaan visual saat uji FAT Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menyerahkan seluruh keputusan warna dan tata letak ke selera masing-masing programmer.</p>
  </details>
</details>


<details>
<summary><h2>Bab 17: Integrasi Monitoring MCC Cerdas: Status Starter, Arus, dan Trip</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengintegrasikan PLC, protokol Modbus/PROFIBUS, dan HMI dengan laci starter MCC pintar untuk pemantauan beban dan diagnostik.</p>
  <details>
  <summary><h3>A. Daftar sinyal standar monitoring feeder MCC (hardwired vs komunikasi bus)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kelengkapan data pengawatan diskrit tradisional terhadap intelligent motor starter.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung penghematan jumlah kabel fisik dan titik I/O PLC ketika beralih ke MCC cerdas.</p>
  <h4>Poin bahasan</h4><p>Membahas kemampuan integrasi data starter cerdas (arus 3 fasa, thermal capacity, trip code) sesuai Schneider Electric TeSys Tera Guide. Sumber: Schneider Electric, TeSys Tera PROFIBUS DP Guide.</p>
  <h4>Definisi &amp; notasi</h4><p>Hardwired dasar: <code>DI_Run</code>, <code>DI_Trip</code>, <code>DI_Remote</code>, <code>DO_Start</code> (4 titik + kabel terpisah); Bus cerdas: 20+ parameter via 1 kabel komunikasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk motor kecil &le;15 kW tanpa kebutuhan metrik daya, hardwired sederhana lebih hemat; untuk motor kritis atau MCC &gt;12 feeder, bus cerdas menekan biaya pengawatan secara drastis.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Panel MCC 20 feeder memakai hardwired penuh memerlukan <code>20 &times; 5 = 100 titik I/O</code> (minimal 7 modul 16-kanal). Dengan PROFIBUS DP/Modbus, seluruh 20 feeder + data arus 3 fasa cukup memakai <code>1 port komunikasi</code>. <strong>Latihan:</strong> Hitung penghematan jumlah kabel kontrol (total meter) untuk 16 feeder berjarak <code>25 m</code> dari PLC bila tiap feeder hardwired butuh 6 urat kabel terpisah vs 1 trunk bus sepanjang <code>45 m</code>.</p>
  <h4>Batas Cakupan</h4><p>Interlock darurat E-Stop tetap wajib dikawati keras (hardwired).</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan langsung dari Buku 01 (Desain MCC) ke buku ini.</p>
  <h4>Kesalahan umum</h4><p>Menganggap data komunikasi bus bisa menggantikan tombol E-Stop atau pemutus sirkuit mekanis.</p>
  </details>
  <details>
  <summary><h3>B. Pemetaan data pengukuran arus 3-fasa, tegangan, dan ketidakseimbangan</h3></summary>
  <p><strong>Catatan:</strong> Mendeteksi beban mekanis berlebih atau kehilangan satu fasa sejak dini.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung persentase beban motor dan ketidakseimbangan arus fasa dari register Modbus/PROFIBUS.</p>
  <h4>Poin bahasan</h4><p>Membahas metrik diagnostik listrik yang dikirim relay manajemen motor menurut Schneider Electric TeSys Tera Guide. Sumber: Schneider Electric, TeSys Tera PROFIBUS DP Guide.</p>
  <h4>Definisi &amp; notasi</h4><p><code>%Imbalance = max(|I_f - I_avg|) / I_avg &times; 100%</code>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terbitkan alarm peringatan dini di HMI apabila <code>%Imbalance &gt; 10%</code> secara kontinu atau beban motor melewati <code>95%</code> dari `I_FLA`.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pembacaan register arus menunjukkan <code>I_R = 82 A</code>, <code>I_S = 80 A</code>, <code>I_T = 68 A</code>. Rata-rata <code>I_avg = 76,67 A</code>; deviasi maksimum <code>|68 - 76,67| = 8,67 A</code> sehingga <code>%Imbalance = 11,3%</code> (picu peringatan pemeriksaan terminal/motor). <strong>Latihan:</strong> Hitung <code>I_avg</code> dan <code>%Imbalance</code> apabila <code>I_R = 118 A</code>, <code>I_S = 114 A</code>, dan <code>I_T = 112 A</code>.</p>
  <h4>Batas Cakupan</h4><p>Threshold imbalance dapat disesuaikan untuk beban yang memang sedikit tidak simetris.</p>
  <h4>Keterkaitan</h4><p>Ditampilkan pada bar rentang HMI Subbab 16C.</p>
  <h4>Kesalahan umum</h4><p>Hanya memantau satu fasa (R) sehingga gangguan kendor terminal pada fasa T tidak pernah terdeteksi.</p>
  </details>
  <details>
  <summary><h3>C. Pemantauan kapasitas termal (Thermal Capacity Used / TCU %)</h3></summary>
  <p><strong>Catatan:</strong> Memberi peringatan dini sebelum relai overload memutus motor saat beban puncak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membaca nilai TCU (%) dan merancang ambang pre-alarm sebelum trip termal 100%.</p>
  <h4>Poin bahasan</h4><p>Membahas fungsi model termal elektronik dan informasi TCU sesuai Schneider Electric TeSys Tera Guide. Sumber: Schneider Electric, TeSys Tera PROFIBUS DP Guide.</p>
  <h4>Definisi &amp; notasi</h4><p><code>TCU</code>: persentase memori panas motor aktual (0% dingin, 100% trip overload).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pasang alarm <code>Thermal Pre-Warning</code> di <code>TCU &ge; 80%</code> sehingga operator dapat menurunkan beban produksi sebelum motor mati mendadak.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pompa mengalami kenaikan TCU dari <code>55%</code> menjadi <code>86%</code> akibat penyumbatan strainer. Operator menerima alarm kuning <code>80%</code> dan segera memindahkan ke pompa Standby tanpa mematikan lini. <strong>Latihan:</strong> Jika motor berada pada <code>TCU = 92%</code> setelah trip dan waktu pendinginan rata-rata <code>3% per menit</code>, berapa menit hingga motor kembali berada di bawah ambang aman izin start <code>TCU &le; 60%</code>?</p>
  <h4>Batas Cakupan</h4><p>Nilai kurva trip termal sendiri mengacu pada kelas overload IEC 60947-4-1 (dibahas pada Buku 04).</p>
  <h4>Keterkaitan</h4><p>Melengkapi tampilan diagnostik faceplate motor Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan parameter `TCU` dan memaksa operator mencoba start ulang berulang-ulang ketika motor masih panas.</p>
  </details>
  <details>
  <summary><h3>D. Kode penyebab trip (Trip Cause Codes) dan diagnostik riwayat gangguan</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan angka kode fault numerik dari relay MCC menjadi teks bahasa Indonesia jelas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuat tabel lookup di PLC/SCADA untuk menampilkan penyebab trip spesifik (Overload, Phase Loss, Jammed, Ground Fault).</p>
  <h4>Poin bahasan</h4><p>Membahas penyajian kode diagnostik terstruktur starter pintar menurut Schneider Electric TeSys Tera Guide dan prinsip ISA-101 (Yokogawa). Sumber: Schneider Electric, TeSys Tera PROFIBUS DP Guide; Yokogawa, ISA-101 HMI Strategy.</p>
  <h4>Definisi &amp; notasi</h4><p>Contoh kode: <code>0 = Normal</code>, <code>1 = Thermal Overload</code>, <code>2 = Phase Loss</code>, <code>3 = Locked Rotor</code>, <code>4 = Earth Fault</code>, <code>5 = Undercurrent</code>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Simpan 5 kode trip terakhir beserta stempel waktu di array retentif PLC sehingga riwayat tidak hilang saat tombol Reset ditekan.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Teknisi tidak perlu membuka pintu MCC bertegangan hanya untuk melihat LED trip; layar SCADA langsung menampilkan teks <code>Kode 2: Phase Loss pada Fasa S (14:22:08)</code>. <strong>Latihan:</strong> Jelaskan mengapa pencatatan riwayat 5 trip terakhir (ring buffer) sangat membantu saat gangguan motor bersifat intermiten.</p>
  <h4>Batas Cakupan</h4><p>Kode aktual bergantung pada tabel register manual pabrikan relay.</p>
  <h4>Keterkaitan</h4><p>Meningkatkan keselamatan kerja (mengurangi paparan arc flash saat membuka pintu MCC).</p>
  <h4>Kesalahan umum</h4><p>Menampilkan hanya angka mentah `Error 14` di layar SCADA tanpa kamus terjemahan teks bagi operator.</p>
  </details>
  <details>
  <summary><h3>E. Pemantauan energi kWh dan biaya listrik per feeder motor</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan data konsumsi daya aktif dan energi harian untuk efisiensi energi pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung energi kumulatif (kWh) dan biaya operasi harian motor dari pembacaan daya aktif (kW).</p>
  <h4>Poin bahasan</h4><p>Membahas pemanfaatan data power meter dan relay MCC untuk pelaporan SCADA. Sumber: Schneider Electric, TeSys Tera PROFIBUS DP Guide; Yokogawa, ISA-101 HMI Strategy.</p>
  <h4>Definisi &amp; notasi</h4><p><code>E_kWh = P_kW &times; t_jam</code>; pembacaan langsung dari register <code>UINT32</code> meter.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan selisih register kWh kumulatif akhir shift dikurangi awal shift (<code>E_shift = kWh_akhir - kWh_awal</code>) agar kebal terhadap restart SCADA.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Feeder pompa 75 kW beroperasi rata-rata pada <code>62 kW</code> selama <code>18 jam/hari</code>, menyerap <code>1.116 kWh/hari</code>. Dengan tarif industri <code>Rp1.114/kWh</code>, biaya hariannya <code>Rp1.243.224</code> (~Rp37,3 juta/bulan). <strong>Latihan:</strong> Hitung total konsumsi energi (kWh) dan biaya bulanan (30 hari, tarif Rp1.114/kWh) untuk motor berdaya rata-rata <code>48 kW</code> yang jalan <code>14 jam/hari</code>.</p>
  <h4>Batas Cakupan</h4><p>Untuk penagihan resmi utilitas tetap gunakan meter kelas transaksi tersertifikasi.</p>
  <h4>Keterkaitan</h4><p>Melengkapi KPI dashboard energi Level 1 di SCADA Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengintegrasikan nilai `kW` hanya dengan skrip polling SCADA 5 detik sehingga angka kWh hilang ketika server mati.</p>
  </details>
</details>


<details>
<summary><h2>Bab 18: Pengujian FAT/SAT, Simulasi I/O, dan Komisioning PLC–SCADA–MCC</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan prosedur uji sistematis dari bengkel panel (FAT) hingga pengujian berbeban di lokasi pabrik (SAT).</p>
  <details>
  <summary><h3>A. Persiapan Factory Acceptance Test (FAT) dan daftar periksa pre-power</h3></summary>
  <p><strong>Catatan:</strong> Memastikan tidak ada hubung singkat atau kesalahan tegangan sebelum PLC dinyalakan pertama kali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengeksekusi pemeriksaan kontinuitas, polaritas 24 VDC, dan nilai resistansi isolasi pra-energize.</p>
  <h4>Poin bahasan</h4><p>Membahas prosedur keselamatan dan verifikasi perangkat keras sesuai Siemens SIMATIC S7-1200 System Manual V4.7 (12/2024) dan PROFIBUS Installation Guideline V1.14 (2015). Sumber: Siemens, SIMATIC S7-1200 System Manual V4.7 (2024); PROFIBUS International, Installation Guideline V1.14 (2015).</p>
  <h4>Definisi &amp; notasi</h4><p>Uji pra-energize: torsi terminal, kontinuitas PE, polaritas <code>+24V/0V</code>, serta uji isolasi dengan melepas modul elektronik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lepas koneksi kabel ke modul PLC sebelum melakukan uji megger/insulation tester 500 VDC agar komponen semikonduktor tidak rusak.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pengukuran tegangan keluaran SMPS 24 VDC tanpa beban mencatat <code>24,1 VDC</code> (batas aman <code>24 &plusmn; 0,5 V</code>); barulah MCB cabang suplai CPU dan I/O dinaikkan satu per satu. <strong>Latihan:</strong> Sebutkan 3 titik pengukuran wajib sebelum menaikkan MCB suplai utama panel PLC baru.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup tahap pra-energize panel kontrol tegangan rendah.</p>
  <h4>Keterkaitan</h4><p>Menjadi syarat mutlak sebelum uji I/O loop check di Subbab 18B.</p>
  <h4>Kesalahan umum</h4><p>Menyuntikkan tegangan megger 500 V/1.000 V saat kabel masih terhubung ke kanal AI/DI PLC.</p>
  </details>
  <details>
  <summary><h3>B. Point-to-point I/O loop check dan uji polaritas sinyal</h3></summary>
  <p><strong>Catatan:</strong> Memastikan setiap nomor label terminal fisik tepat cocok dengan tag di SCADA.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang lembar uji simulasi DI, DO, AI (4/12/20 mA), dan AO secara menyeluruh.</p>
  <h4>Poin bahasan</h4><p>Membahas verifikasi titik ke titik dan konversi nilai raw sesuai Siemens SIMATIC S7-1200 System Manual V4.7 (12/2024). Sumber: Siemens, SIMATIC S7-1200 System Manual V4.7 (2024).</p>
  <h4>Definisi &amp; notasi</h4><p>Titik uji analog wajib: <code>0% (4 mA)</code>, <code>25% (8 mA)</code>, <code>50% (12 mA)</code>, <code>75% (16 mA)</code>, <code>100% (20 mA)</code>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan kalibrator arus 4–20 mA di terminal lapangan (ujung sensor) dan catat nilai terbaca di SCADA serta deviasi maksimum (target <code>&le; 0,2%</code> skala penuh).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada pemancar tekanan <code>0–20 bar</code>, injeksi <code>12,00 mA</code> menghasilkan raw <code>13.824</code> dan tampilan SCADA <code>10,02 bar</code> (galat <code>+0,10%</code>, LULUS). <strong>Latihan:</strong> Hitung nilai raw ideal dan persentase galat apabila injeksi <code>16,00 mA</code> pada sensor <code>0–100 &deg;C</code> terbaca <code>74,6 &deg;C</code> di SCADA.</p>
  <h4>Batas Cakupan</h4><p>Jangan lupa mencabut semua jumper simulasi sebelum menutup berita acara uji.</p>
  <h4>Keterkaitan</h4><p>Menjamin akurasi seluruh tampilan HMI Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan sinyal simulasi `force` aktif di PLC setelah komisioning selesai.</p>
  </details>
  <details>
  <summary><h3>C. Uji kegagalan komunikasi (cable pull test) dan respons fail-safe</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi perilaku motor dan alarm ketika kabel Modbus atau PROFIBUS terputus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang skenario uji cabut kabel serta mengukur waktu deteksi alarm `Comm_Fault`.</p>
  <h4>Poin bahasan</h4><p>Membahas verifikasi batas timeout komunikasi dan kondisi output aman berdasarkan Modbus.org V1.1b3 (2012) dan PLCprogramming.io (2026). Sumber: Modbus.org, Application Protocol Specification V1.1b3 (2012); PLCprogramming.io (2026).</p>
  <h4>Definisi &amp; notasi</h4><p><code>t_detect</code>: selisih waktu dari kabel dicabut hingga alarm muncul di SCADA (detik).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji tiga kondisi wajib: (1) kabel bus terputus, (2) 1 slave dimatikan, (3) SCADA server dimatikan sementara motor sedang beroperasi.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Saat kabel PROFIBUS ke feeder #5 dicabut, alarm `Comm Fault Feeder 5` muncul di SCADA dalam <code>1,2 s</code> dan feeder #1–4 serta #6–12 tetap beroperasi normal. <strong>Latihan:</strong> Catat hasil apa yang wajib terjadi pada seluruh motor MCC apabila server SCADA kehilangan daya listrik total.</p>
  <h4>Batas Cakupan</h4><p>Lakukan uji ini pada kondisi tanpa beban berbahaya (dry-run).</p>
  <h4>Keterkaitan</h4><p>Membuktikan rancangan timeout Bab 11 dan output fault state Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Hanya menguji sistem pada kondisi sempurna tanpa pernah mensimulasikan putus kabel atau kehilangan daya.</p>
  </details>
  <details>
  <summary><h3>D. Uji fungsional urutan kontrol, interlock, dan alarm HMI</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan setiap baris spesifikasi fungsional (FDS) berjalan sesuai rencana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji logika Start/Stop, HOA, Forward–Reverse dead-time, Fail-to-Start, dan prioritas alarm.</p>
  <h4>Poin bahasan</h4><p>Membahas verifikasi logika IEC 61131-3:2025 dan kriteria penerimaan tampilan ISA-101 (Yokogawa). Sumber: IEC 61131-3:2025; Yokogawa, ISA-101 HMI Strategy.</p>
  <h4>Definisi &amp; notasi</h4><p><code>FDS</code>: Functional Design Specification; <code>Punch List</code>: daftar temuan perbaikan uji.</p>
  <h4>Rumus &amp; prosedur</h4><p>Setiap skenario dicatat status `PASS` / `FAIL` beserta bukti tangkapan layar HMI; kelompokkan temuan menjadi Kategori A (kritis/wajib beres sebelum SAT) dan Kategori B (minor).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pengujian `Fail-to-Start` dilakukan dengan memutus MCB kontrol kontaktor lalu menekan Start; alarm muncul tepat pada <code>t = 3,05 s</code> (preset <code>3,0 s</code>, selisih 50 ms akibat scan, LULUS). <strong>Latihan:</strong> Tentukan kategori temuan (A kritis atau B minor) untuk: (1) interlock Forward-Reverse tidak mengunci, (2) salah eja label deskripsi unit pompa di footer layar.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada keterlacakan pengujian terhadap FDS yang telah disetujui.</p>
  <h4>Keterkaitan</h4><p>Menutup persiapan sebelum pengiriman panel ke lokasi pabrik.</p>
  <h4>Kesalahan umum</h4><p>Melakukan uji coba tanpa daftar skenario tertulis sehingga kasus kegagalan langka terlewat.</p>
  </details>
  <details>
  <summary><h3>E. Site Acceptance Test (SAT) dengan motor berbeban dan tuning akhir</h3></summary>
  <p><strong>Catatan:</strong> Memvalidasi kinerja sistem saat motor aktual berputar bersama gangguan listrik nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memantau arus aktual, lonjakan EMC saat starting VFD, dan waktu siklus scan di lokasi.</p>
  <h4>Poin bahasan</h4><p>Membahas pemeriksaan kestabilan EMC dan scan CPU di lingkungan produksi sesuai Siemens SIMATIC S7-1200 System Manual V4.7 (12/2024) dan PROFIBUS Installation Guideline V1.14 (2015). Sumber: Siemens, SIMATIC S7-1200 System Manual V4.7 (2024); PROFIBUS International, Installation Guideline V1.14 (2015).</p>
  <h4>Definisi &amp; notasi</h4><p>Pengamatan wajib: <code>T_scan,max</code>, error counter CRC/RS-485, stabilitas sinyal 4–20 mA saat motor terbesar start.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan uji beban penuh minimal <code>2–4 jam</code> (atau 24–72 jam endurance run untuk proyek besar) sambil mencatat error komunikasi total (target <code>0</code> error kritis).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Saat pengujian SAT pompa 90 kW, arus 4–20 mA sensor tekanan berosilasi <code>&plusmn;0,4 mA</code> tepat ketika VFD akselerasi; penambahan klem shield 360° pada gland panel langsung menekannya ke <code>&plusmn;0,02 mA</code>. <strong>Latihan:</strong> Hitung tingkat error paket (%) apabila dalam 4 jam operasi tercatat <code>12 error CRC</code> dari total <code>288.000 transaksi</code> Modbus.</p>
  <h4>Batas Cakupan</h4><p>Pastikan koordinasi ketat dengan tim produksi dan keselamatan LOTO selama uji berbeban.</p>
  <h4>Keterkaitan</h4><p>Memastikan keandalan sistem sebelum serah terima operasi.</p>
  <h4>Kesalahan umum</h4><p>Menganggap lulus FAT di bengkel bebas gangguan otomatis menjamin bebas noise EMC di lapangan pabrik.</p>
  </details>
  <details>
  <summary><h3>F. Serah terima dokumen as-built, backup program, dan pelatihan operator</h3></summary>
  <p><strong>Catatan:</strong> Menjamin tim pemeliharaan pabrik mampu merawat dan memulihkan sistem di masa depan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun paket serah terima lengkap meliputi backup PLC/HMI, peta alamat bus, dan prosedur restore.</p>
  <h4>Poin bahasan</h4><p>Membahas praktik pengelolaan siklus hidup sistem otomasi sesuai Yokogawa ISA-101 Strategy. Sumber: Yokogawa, ISA-101 HMI Strategy.</p>
  <h4>Definisi &amp; notasi</h4><p>Paket wajib: kode sumber PLC+HMI/SCADA terbaru, file GSD, gambar wiring as-built, tabel tag &amp; register Modbus/PROFIBUS, serta daftar password terkelola.</p>
  <h4>Rumus &amp; prosedur</h4><p>Simpan salinan backup program di minimal dua media terpisah (komputer server OT + penyimpanan arsip perusahaan) lengkap dengan nomor versi dan tanggal komisioning.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Versi rilis final diberi label <code>MCC_AreaA_v1.0.0_2026-12-23</code> beserta checksum SHA-256 dan lembar tanda tangan berita acara serah terima. <strong>Latihan:</strong> Sebutkan 4 berkas paling kritis yang wajib tersedia di lemari dokumentasi agar CPU PLC rusak dapat diganti dan dioperasikan kembali dalam &lt;1 jam.</p>
  <h4>Batas Cakupan</h4><p>Password admin tidak boleh ditulis di kertas tempel pintu panel.</p>
  <h4>Keterkaitan</h4><p>Menutup siklus rekayasa sebelum masuk studi kasus terpadu Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menyerahkan pabrik tanpa kode sumber asli (terkunci) atau hanya versi lama sebelum revisi lapangan.</p>
  </details>
</details>


<details>
<summary><h2>Bab 19: Studi Kasus Terpadu: Monitoring & Kontrol 12 Feeder MCC dengan PLC dan SCADA</h2></summary>
<p><strong>Catatan:</strong> Bab ini memadukan seluruh konsep Buku 06—arsitektur PLC, I/O, Ladder, Modbus/PROFIBUS, HMI ISA-101, dan FAT—pada satu proyek lengkap.</p>
  <details>
  <summary><h3>A. Spesifikasi kebutuhan sistem 12 feeder MCC dan pembagian arsitektur</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan daftar beban nyata pabrik sebagai basis seluruh perhitungan proyek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan 12 feeder (8 DOL, 4 VFD) ke arsitektur PLC, bus komunikasi, dan server SCADA.</p>
  <h4>Poin bahasan</h4><p>Mengintegrasikan standar IEC 61131-3:2025, Siemens SIMATIC S7-1200 System Manual V4.7 (12/2024), dan Schneider Electric TeSys Tera Guide. Sumber: IEC 61131-3:2025; Siemens, SIMATIC S7-1200 System Manual V4.7 (2024); Schneider Electric, TeSys Tera PROFIBUS DP Guide.</p>
  <h4>Definisi &amp; notasi</h4><p>Beban: 8 motor DOL (7,5–37 kW) + 4 motor VFD (22–75 kW) + 1 incoming power meter + 12 alarm/status panel.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan kontrol diskrit &amp; interlock penting di PLC utama, bus komunikasi Modbus/PROFIBUS untuk telemetri lengkap 12 feeder, dan 1 PC SCADA + 1 HMI lokal 10 inci.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Total daya terpasang 12 feeder adalah <code>8&times;18,5 + 4&times;45 = 328 kW</code>. Sistem membutuhkan kontrol Start/Stop/HOA lokal-remote, pemantauan arus 3-fasa, TCU%, jam jalan, serta logging kWh. <strong>Latihan:</strong> Hitung total daya terpasang (kW) apabila ditambahkan 2 feeder DOL cadangan berdaya masing-masing <code>15 kW</code>.</p>
  <h4>Batas Cakupan</h4><p>Seluruh proteksi termal/hubung singkat kabel tetap merujuk pada Buku 04 dan Buku 05.</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan hitung I/O dan bus pada Subbab 19B–19F.</p>
  <h4>Kesalahan umum</h4><p>Tidak membedakan sinyal kontrol wajib hardwired dari parameter monitoring yang lebih ekonomis dikirim melalui bus.</p>
  </details>
  <details>
  <summary><h3>B. Rekapitulasi daftar I/O (termasuk spare 20%) dan sizing PSU 24 VDC</h3></summary>
  <p><strong>Catatan:</strong> Menghitung jumlah modul rak PLC dan kapasitas catu daya panel kontrol utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung jumlah modul DI, DO, AI, AO, konsumsi arus backplane, dan rating SMPS 24 VDC.</p>
  <h4>Poin bahasan</h4><p>Menerapkan metode Bab 1–4 berdasarkan Siemens SIMATIC S7-1200 System Manual V4.7 (12/2024). Sumber: Siemens, SIMATIC S7-1200 System Manual V4.7 (2024).</p>
  <h4>Definisi &amp; notasi</h4><p>I/O aktif: <code>38 DI</code>, <code>20 DO</code>, <code>8 AI</code> (tekanan/level/suhu), <code>4 AO</code> (setpoint VFD).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan dengan <code>1,20</code> untuk spare minimum: <code>46 DI</code>, <code>24 DO</code>, <code>10 AI</code>, <code>5 AO</code>; bulatkan ke ukuran modul standar pabrikan.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Dengan modul 16-DI, 16-DO, 8-AI, dan 4-AO, konfigurasi terpilih adalah <code>3&times;16 DI (48)</code>, <code>2&times;16 DO (32)</code>, <code>2&times;8 AI (16)</code>, dan <code>2&times;4 AO (8)</code>. Beban 24 VDC total <code>3,6 A</code> &times; 1,30 = <code>4,68 A</code> (pilih SMPS <code>10 A / 240 W</code>). <strong>Latihan:</strong> Hitung persentase cadangan aktual (spare %) yang tersisa pada masing-masing tipe kanal DI, DO, AI, dan AO.</p>
  <h4>Batas Cakupan</h4><p>Daya kumparan kontaktor 230 VAC dipisah ke trafo/MCB kontrol tersendiri.</p>
  <h4>Keterkaitan</h4><p>Melengkapi arsitektur panel pada Subbab 19A.</p>
  <h4>Kesalahan umum</h4><p>Memakai SMPS 5 A pada beban 4,68 A sehingga margin ekspansi hampir nol.</p>
  </details>
  <details>
  <summary><h3>C. Anggaran waktu komunikasi Modbus TCP/RTU dan PROFIBUS DP untuk 12 feeder</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi waktu pembaruan data SCADA jauh di bawah batas 1 detik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung waktu polling 12 feeder pada kedua skenario protokol dan membandingkannya.</p>
  <h4>Poin bahasan</h4><p>Menerapkan rumus Bab 11–14 berdasarkan Modbus.org V1.1b3 (2012) dan PROFIBUS Installation Guideline V1.14 (2015). Sumber: Modbus.org, Application Protocol Specification V1.1b3 (2012); PROFIBUS International, Installation Guideline V1.14 (2015).</p>
  <h4>Definisi &amp; notasi</h4><p>Payload per feeder: 12 register (24 byte) data status, arus, TCU, kW, dan trip code.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan waktu polling Modbus RTU 19.200 bps (req 8 B + resp 29 B) terhadap PROFIBUS DP 1,5 Mbps (12 slave).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada Modbus RTU <code>19.200 bps</code>, satu feeder butuh <code>37 &times; 0,573 + 2 &times; 1,75 + 8 = 32,7 ms</code>; 12 feeder selesai dalam <code>392 ms</code> (~2,5 Hz refresh). Pada PROFIBUS DP <code>1,5 Mbps</code>, 12 feeder selesai dalam <code>&lt;5 ms</code>. <strong>Latihan:</strong> Hitung total waktu polling 12 feeder pada Modbus RTU bila baud rate diturunkan menjadi <code>9.600 bps</code> dan turnaround tetap <code>8 ms</code>.</p>
  <h4>Batas Cakupan</h4><p>Pada SCADA HMI, refresh layar 1 detik sudah lebih dari cukup untuk pemantauan operator.</p>
  <h4>Keterkaitan</h4><p>Menentukan pilihan media komunikasi terbaik berdasarkan jarak dan biaya.</p>
  <h4>Kesalahan umum</h4><p>Menurunkan baud rate ke 4.800 bps lalu mengeluh mengapa indikator status HMI terasa lambat.</p>
  </details>
  <details>
  <summary><h3>D. Struktur program PLC: 1 FB standar, multi-instance, dan pemetaan tag SCADA</h3></summary>
  <p><strong>Catatan:</strong> Membangun seluruh logika 12 feeder dengan sangat ringkas dan konsisten.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung jumlah tag total, struktur `FB_FeederMCC`, dan estimasi waktu siklus scan CPU.</p>
  <h4>Poin bahasan</h4><p>Menerapkan prinsip Bab 5–10 berdasarkan IEC 61131-3:2025 dan PLCprogramming.io (2026). Sumber: IEC 61131-3:2025; PLCprogramming.io (2026).</p>
  <h4>Definisi &amp; notasi</h4><p>1 <code>FB_MotorDOL</code> dipakai 8&times;, 1 <code>FB_MotorVFD</code> dipakai 4&times;, seluruhnya di dalam 1 DB induk <code>DB_MCC_Area</code>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alokasikan tepat 16 tag simbolik terstruktur per feeder + 32 tag sistem/utilitas; pastikan `T_scan,max` berada jauh di bawah 50% batas watchdog.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Total tag fungsional proyek adalah <code>12 &times; 16 + 32 = 224 tag</code>; dengan margin 30% menjadi <code>291 tag</code> (cukup lisensi SCADA <code>500 tag</code>). Estimasi scan <code>11 ms</code> (hanya <code>7,3%</code> dari watchdog <code>150 ms</code>). <strong>Latihan:</strong> Hitung total tag termasuk spare 25% apabila tiap feeder VFD ditambah 8 tag diagnostik khusus.</p>
  <h4>Batas Cakupan</h4><p>Kode interlock proses lintas-feeder diletakkan di rutinitas terpisah `04_Interlock`.</p>
  <h4>Keterkaitan</h4><p>Menjadi daftar impor langsung ke basis data SCADA di Subbab 19E.</p>
  <h4>Kesalahan umum</h4><p>Menyalin-tempel 12 jaringan logika manual tanpa FB sehingga perbaikan satu bug harus diulang 12 kali.</p>
  </details>
  <details>
  <summary><h3>E. Rancangan layar HMI ISA-101 dan pemetaan alarm prioritas</h3></summary>
  <p><strong>Catatan:</strong> Menyusun antarmuka siap operasi untuk 12 feeder yang bersih dan cepat dibaca.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merinci tata letak layar Level 1–4, daftar alarm induk, dan aturan suppression.</p>
  <h4>Poin bahasan</h4><p>Menerapkan filosofi ISA-101 (Yokogawa) yang dibahas pada Bab 16. Sumber: Yokogawa, ISA-101 HMI Strategy.</p>
  <h4>Definisi &amp; notasi</h4><p>Struktur: 1 layar L1 (Ringkasan Daya &amp; Status MCC), 1 layar L2 (Grid 12 Feeder), 1 Faceplate L3 bersama, 1 layar L4 (Diagnostik Bus &amp; Pengaturan).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kategorikan alarm menjadi Tinggi (Trip Overload/Ground Fault/Busbar Trip), Sedang (Fail-to-Start, Comm Fault, Imbalance &gt;10%), dan Rendah (TCU &gt;80%).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk 12 feeder, alarm potensial maksimum berjumlah <code>12 &times; 6 = 72 alarm</code> + 4 alarm sistem (<code>76 alarm</code>). Dengan suppression `Busbar Undervoltage`, kondisi padam listrik hanya memunculkan <code>1 alarm induk</code>. <strong>Latihan:</strong> Kelompokkan 5 alarm berikut ke prioritas Tinggi, Sedang, atau Rendah: (1) Busbar Trip, (2) TCU 82%, (3) Comm Fault Feeder 3, (4) Ground Fault, (5) Imbalance 12%.</p>
  <h4>Batas Cakupan</h4><p>Seluruh ikon status menggunakan pengodean ganda (warna + teks/simbol).</p>
  <h4>Keterkaitan</h4><p>Menyediakan acuan langsung bagi desainer SCADA saat tahap produksi.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan 76 alarm berbunyi sama dan berwarna merah tanpa hierarki prioritas.</p>
  </details>
  <details>
  <summary><h3>F. Ringkasan dokumen pengujian FAT/SAT dan serah terima proyek</h3></summary>
  <p><strong>Catatan:</strong> Menutup studi kasus dengan daftar periksa verifikasi menyeluruh dari pabrik ke lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi 6 gerbang lulus proyek sebelum sistem dinyatakan siap operasi penuh.</p>
  <h4>Poin bahasan</h4><p>Mengintegrasikan prosedur Bab 18 bersama acuan IEC 61131-3:2025, Siemens SIMATIC S7-1200 System Manual V4.7 (12/2024), Modbus.org V1.1b3 (2012), dan Yokogawa ISA-101 Strategy. Sumber: IEC 61131-3:2025; Siemens, SIMATIC S7-1200 System Manual V4.7 (2024); Modbus.org, Application Protocol Specification V1.1b3 (2012); Yokogawa, ISA-101 HMI Strategy.</p>
  <h4>Definisi &amp; notasi</h4><p>Enam gerbang lulus: (1) Pra-energize, (2) Loop check I/O 4–20 mA &amp; DI/DO, (3) Cable pull test, (4) Interlock &amp; alarm, (5) SAT beban penuh 4 jam, (6) As-built &amp; backup.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tandatangani berita acara hanya setelah 0 temuan Kategori A tersisa, seluruh jumper simulasi dilepas, dan backup program terbaru terarsip.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Hasil uji akhir mencatat <code>46/46 DI</code>, <code>24/24 DO</code>, <code>10/10 AI</code> (galat maks <code>0,12%</code>), <code>T_scan,max = 14 ms</code>, dan <code>0 error CRC</code> selama endurance run 4 jam. <strong>Latihan:</strong> Susun 3 parameter ukur kuantitatif utama yang wajib dicantumkan pada lembar ringkasan komisioning agar tim pemeliharaan punya baseline tahunan.</p>
  <h4>Batas Cakupan</h4><p>Menutup keseluruhan cakupan Blueprint Buku 06; bahasan lanjutan keselamatan kelistrikan industri diteruskan ke Buku 07.</p>
  <h4>Keterkaitan</h4><p>Berakhir rapi sebagai rujukan produksi naskah lengkap.</p>
  <h4>Kesalahan umum</h4><p>Menutup proyek tanpa arsip checksum backup kode PLC/SCADA dan tabel register Modbus terbaru.</p>
  </details>
</details>
