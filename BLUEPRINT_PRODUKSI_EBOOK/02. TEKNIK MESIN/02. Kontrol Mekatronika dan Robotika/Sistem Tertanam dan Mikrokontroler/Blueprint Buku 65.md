<h1>Papan yang Hidup: ESP32, STM32, dan Prototipe Cepat</h1>

<h2>Daftar Bab Buku 65</h2>

<p><strong>Batas Cakupan:</strong> Papan pengembangan dan teknik prototipe cepat sistem tertanam: perbandingan Arduino (Uno/Nano/Mega), ESP32 (WiFi/BLE), STM32 Nucleo/Discovery, dan Raspberry Pi Pico (RP2040); urutan boot, pin strapping, dan flashing firmware; USB-to-serial converter; toolchain ESP-IDF, STM32CubeIDE, PlatformIO, dan Pico SDK; perakitan breadboard aman dan isolasi daya motor; pengukuran multimeter digital; penguasaan osiloskop untuk sinyal analog, I2C/SPI/UART, dan PWM; analisis protokol dengan logic analyzer dan profiling GPIO; dasar debugging SWD/JTAG, breakpoint/watchpoint, SWO/RTT; manajemen dependensi pustaka dan reproduksibilitas build; integrasi sensor/aktuator dan pengujian daya baterai; konsol CLI dan logging CSV; uji coba lapangan awal; serta transisi menuju desain PCB produk. Tidak membahas pemrograman PLC (rumpun otomasi pabrik), tidak membahas Linux single-board computer penuh (Bidang 08 Ilmu Komputer), dan tidak membahas desain layout PCB produksi (materi Buku 66).</p>

<details>
<summary><h2>Bab 1: Ekosistem Papan Pengembangan Sistem Tertanam</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan peran papan pengembangan modern dalam mempercepat validasi ide mekatronika sebelum masuk ke desain PCB khusus.</p>
  <details>
  <summary><h3>A. Dari skema referensi ke papan siap uji</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah dari skema referensi ke papan siap uji dalam konteks Papan yang Hidup: ESP32, STM32, dan Prototipe Cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan komponen pendukung wajib yang sudah terintegrasi pada papan pengembangan dibandingkan chip MCU mentah.</p>
  <h4>Poin bahasan</h4><p>Regulator tegangan lokal; rangkaian clock kristal dan kapasitor beban; header I/O standar; jembatan USB-to-UART atau debugger on-board; tombol reset dan boot. (White, 2024; Noviello, 2025)</p>
  <h4>Definisi &amp; notasi</h4><p>Kapasitas daya papan: P_board = V_usb × I_max_reg, umumnya 500 mA hingga 800 mA pada rail 3,3 V.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi seluruh blok pendukung pada skema papan (LED power, regulator LDO, pin strapping boot, jumper ukur arus) sebelum menghubungkan beban aktuator eksternal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Papan STM32 Nucleo-64 sudah menyertakan ST-LINK/V2-1 atau ST-LINK/V3E yang dapat dipatahkan dari bagian MCU utama, menghemat pembelian probe debug terpisah. Latihan: Tandai pin mana pada papan referensi yang sudah terpakai oleh periferal bawaan.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup perancangan skematik papan PCB produksi yang merupakan materi Buku 66.</p>
  <h4>Keterkaitan</h4><p>Menjadi titik berangkat dari arsitektur chip murni (Buku 59) ke perangkat keras lab nyata.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan motor servo atau relay langsung ke rail 3,3 V regulator papan pengembangan hingga memicu brown-out reset.</p>
  </details>
  <details>
  <summary><h3>B. Keluarga papan Arduino (Uno, Nano, Mega) dan batasannya</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah keluarga papan arduino (uno, nano, mega) dan batasannya dalam konteks Papan yang Hidup: ESP32, STM32, dan Prototipe Cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi tempat yang tepat bagi ekosistem Arduino 8-bit AVR serta batas kinerjanya pada proyek mekatronika modern.</p>
  <h4>Poin bahasan</h4><p>ATmega328P (Uno/Nano, 16 MHz, 2 KB SRAM, 32 KB Flash) dan ATmega2560 (Mega); level logika 5 V; abstraksi Arduino core yang menyembunyikan register. (White, 2024)</p>
  <h4>Definisi &amp; notasi</h4><p>Energi per instruksi relatif tinggi dibanding ARM 32-bit; batas resolusi timer 8-bit dan 16-bit terbatas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan Arduino Uno/Nano untuk bukti konsep cepat berlogika 5 V sederhana; beralih ke STM32 atau ESP32 bila proyek membutuhkan RTOS, FPU, ADC 12-bit cepat, atau konektivitas nirkabel.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sensor lama 5 V tanpa level shifter langsung cocok dengan Arduino Nano, tetapi aplikasi kontrol PID 5 kHz dengan tampilan layar grafis TFT akan cepat kehabisan SRAM 2 KB. Latihan: Bandingkan jumlah pin PWM dan kapasitas SRAM Uno, Nano, dan Mega.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang dasar bahasa C dan manipulasi register GPIO dari Buku 60 dan Buku 61.</p>
  <h4>Keterkaitan</h4><p>Berfungsi sebagai pembanding awal sebelum mengulas ESP32, STM32, dan RP2040.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan proyek RTOS atau pengolahan sinyal FFT pada Arduino Uno 2 KB SRAM.</p>
  </details>
  <details>
  <summary><h3>C. Papan seri ESP32 dan keunggulan konektivitas terpadu</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah papan seri esp32 dan keunggulan konektivitas terpadu dalam konteks Papan yang Hidup: ESP32, STM32, dan Prototipe Cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan arsitektur papan pengembangan keluarga ESP32 untuk sistem tertanam terhubung dan antarmuka sensor nirkabel.</p>
  <h4>Poin bahasan</h4><p>ESP32-WROOM/WROVER klasik (dual-core Xtensa LX6 240 MHz); varian ESP32-S3 (SIMD vektor, USB native); varian ESP32-C3/C6 (RISC-V berdaya rendah); memori Flash eksternal QSPI dan PSRAM opsional. (Espressif Systems, 2026)</p>
  <h4>Definisi &amp; notasi</h4><p>Arus puncak transmisi WiFi dapat mencapai 240 hingga 350 mA pada 3,3 V; setiap pin GPIO memiliki arus keluaran maksimum terbatas (~20-40 mA).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu periksa datasheet modul spesifik untuk memastikan apakah pin GPIO tertentu dipakai internal oleh Flash/PSRAM (misal GPIO 6 hingga 11 pada ESP32 klasik) atau merupakan pin input-only (GPIO 34 hingga 39).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Memakai ESP32-DevKitC memungkinkan prototipe pengumpul data getaran dengan unggahan WiFi tanpa modul tambahan, asalkan pin strapping boot (GPIO 0, 2, 12, 15) tidak ditarik salah saat startup. Latihan: Pilih varian ESP32 yang tepat untuk node sensor bertenaga baterai dengan USB native.</p>
  <h4>Batas Cakupan</h4><p>Pengembangan protokol MQTT, TLS, dan pembaruan OTA dibahas lengkap pada Buku 67.</p>
  <h4>Keterkaitan</h4><p>Melengkapi perspektif dual-core RTOS yang diulas pada Buku 64 Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan pin GPIO 12 yang ditarik tinggi oleh sensor eksternal saat boot sehingga tegangan Flash beralih dari 3,3 V ke 1,8 V dan papan gagal menyala.</p>
  </details>
  <details>
  <summary><h3>D. Papan STM32 Nucleo dan Discovery untuk kendali presisi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah papan stm32 nucleo dan discovery untuk kendali presisi dalam konteks Papan yang Hidup: ESP32, STM32, dan Prototipe Cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memanfaatkan jajaran papan STMicroelectronics berbasis ARM Cortex-M untuk kebutuhan kontrol motor, timer presisi, dan debug profesional.</p>
  <h4>Poin bahasan</h4><p>Nucleo-32, Nucleo-64, Nucleo-144; lini F4/G4 (kontrol/DSP), L4/U5 (daya rendah), H7 (kinerja tinggi); konektor Arduino Uno V3 dan ST morpho; debugger ST-LINK terintegrasi. (Noviello, 2025; Yiu, 2013)</p>
  <h4>Definisi &amp; notasi</h4><p>Toleransi tegangan pin bertanda FT (Five-volt Tolerant) tetap tidak berlaku ketika pin dikonfigurasi sebagai input analog ADC.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan papan Nucleo ketika membutuhkan keandalan periferal industri (timer komplementer PWM dead-time, antarmuka encoder perangkat keras, CAN FD) dan dukungan STM32CubeIDE lengkap.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Nucleo-G431RB dilengkapi op-amp internal, komparator cepat, dan high-resolution timer yang ideal untuk prototipe kendali motor BLDC FOC. Latihan: Petakan perbedaan utama antara seri Nucleo dan Discovery untuk kebutuhan evaluasi layar sentuh.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sertifikasi industri otomotif atau desain filter EMC eksternal.</p>
  <h4>Keterkaitan</h4><p>Menjadi papan acuan utama pada bagian debugging SWD (Bab 10).</p>
  <h4>Kesalahan umum</h4><p>Memberikan sinyal 5 V pada pin STM32 non-FT atau pada pin FT yang sedang diaktifkan dalam mode ADC.</p>
  </details>
  <details>
  <summary><h3>E. Raspberry Pi Pico (RP2040) dan periferal PIO unik</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah raspberry pi pico (rp2040) dan periferal pio unik dalam konteks Papan yang Hidup: ESP32, STM32, dan Prototipe Cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai kekuatan papan berbasis RP2040 dengan dual Cortex-M0+ dan blok Programmable I/O (PIO) untuk antarmuka khusus.</p>
  <h4>Poin bahasan</h4><p>Dual ARM Cortex-M0+ hingga 133 MHz; 264 KB SRAM dalam 6 bank; Flash QSPI eksternal 2 MB; 2 blok PIO (total 8 state machine) untuk protokol kustom; USB boot UF2 tanpa driver. (Raspberry Pi Ltd, 2026)</p>
  <h4>Definisi &amp; notasi</h4><p>ADC 12-bit 500 kSPS (4 kanal termasuk sensor suhu internal); tegangan I/O 3,3 V tanpa toleransi 5 V.</p>
  <h4>Rumus &amp; prosedur</h4><p>Manfaatkan PIO state machine untuk menangani protokol pewaktuan ketat (seperti WS2812, step-dir CNC kecepatan tinggi, atau encoder kuadratur banyak kanal) tanpa membebani CPU utama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Satu papan Pico dapat membaca 4 encoder motor kecepatan tinggi secara paralel memakai state machine PIO sementara dua inti Cortex-M0+ fokus menjalankan kinematika balik dan PID. Latihan: Tentukan kapan PIO lebih baik dibanding bit-banging berbasis ISR.</p>
  <h4>Batas Cakupan</h4><p>Pemrograman assembly PIO tingkat lanjut hanya diperkenalkan pada tingkat konseptual.</p>
  <h4>Keterkaitan</h4><p>Alternatif hemat biaya untuk sistem kendali tanpa kebutuhan WiFi/BLE bawaan (atau pilih Pico W bila butuh nirkabel).</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan sinyal 5 V dari encoder industri langsung ke pin GPIO RP2040 tanpa pembagi tegangan atau level shifter.</p>
  </details>
  <details>
  <summary><h3>F. Ringkasan konvensi keselamatan tegangan rendah di meja kerja</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah ringkasan konvensi keselamatan tegangan rendah di meja kerja dalam konteks Papan yang Hidup: ESP32, STM32, dan Prototipe Cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan aturan keselamatan dasar saat menguji papan logika 3,3 V dan 5 V bersama aktuator berdaya menengah.</p>
  <h4>Poin bahasan</h4><p>Penggunaan alas kerja anti-statis (ESD mat) dan gelang tangan; larangan menyolder saat papan berdaya; pemisahan area kabel AC dari area prototipe DC. (White, 2024)</p>
  <h4>Definisi &amp; notasi</h4><p>Tegangan sentuh aman DC meja prototipe umum ≤ 24 V dengan arus terbatas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu matikan daya dan cabut kabel USB sebelum mencabut atau memasang ulang modul sensor pada breadboard.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mencabut kabel sensor I2C saat papan sedang menyala memicu lonjakan transien yang membuat chip sensor macet hingga power-cycle penuh. Latihan: Susun 4 aturan keselamatan meja kerja untuk tim laboratorium.</p>
  <h4>Batas Cakupan</h4><p>Regulasi keselamatan listrik AC tegangan tinggi mengikuti standar instalasi nasional.</p>
  <h4>Keterkaitan</h4><p>Melengkapi orientasi papan pengembangan pada Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Mengubah susunan kawat jumper di breadboard ketika papan masih tersambung ke catu daya 5 V atau 12 V.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Matriks Pemilihan Platform Terhadap Proyek</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan metode sistematis untuk memilih papan pengembangan berdasarkan batasan I/O, daya, konektivitas, ekosistem, dan biaya.</p>
  <details>
  <summary><h3>A. Analisis kebutuhan pin I/O, ADC, timer, dan bus komunikasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah analisis kebutuhan pin i/o, adc, timer, dan bus komunikasi dalam konteks Papan yang Hidup: ESP32, STM32, dan Prototipe Cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kebutuhan aktual pin fisik sekaligus margin ekspansi sebelum mengunci platform papan pengembangan.</p>
  <h4>Poin bahasan</h4><p>Pin digital I/O; kanal PWM independen; kanal ADC/DAC; bus UART, SPI, I2C, CAN; dukungan interrupt eksternal dan pin-multiplexing conflict. (White, 2024; Noviello, 2025)</p>
  <h4>Definisi &amp; notasi</h4><p>Anggaran pin aman: N_pin_tersedia ≥ ceil(1,25 × N_pin_terpakai) untuk menyediakan ruang pin debug dan cadangan revisi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Buat tabel pemetaan pin (pinout budget) yang memeriksa konflik fungsi alternatif (misal pin SPI berbagi dengan chip flash atau UART berbagi dengan USB serial) sejak hari pertama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Proyek robot mobil 4-roda dengan 4 encoder kuadratur (8 pin), 4 PWM (4 pin), 1 IMU I2C (2 pin), 1 LiDAR UART (2 pin), dan 1 telemetri nirkabel memerlukan minimal 16 pin khusus; dengan margin 25%, pilih papan dengan ≥ 20 pin bebas konflik. Latihan: Identifikasi konflik pin umum pada ESP32 saat WiFi dan ADC2 dipakai bersamaan.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup teknik ekspansi I/O menggunakan multiplexer eksternal.</p>
  <h4>Keterkaitan</h4><p>Menjadi syarat teknis pertama sebelum mengevaluasi konsumsi daya (Bab 2B).</p>
  <h4>Kesalahan umum</h4><p>Menghitung jumlah pin mentah di lembar pemasaran papan tanpa mengurangi pin boot strapping, SWD, kristal, dan LED onboard.</p>
  </details>
  <details>
  <summary><h3>B. Evaluasi anggaran daya dan kebutuhan operasi baterai</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah evaluasi anggaran daya dan kebutuhan operasi baterai dalam konteks Papan yang Hidup: ESP32, STM32, dan Prototipe Cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan arus aktif, arus tidur, dan efisiensi regulator papan pengembangan untuk perangkat portabel.</p>
  <h4>Poin bahasan</h4><p>Arus quiescent (I_q) regulator LDO bawaan papan; LED indikator power selalu menyala; perbandingan mode Deep Sleep ESP32, Stop 2 STM32L4, dan Dormant RP2040. (Espressif Systems, 2026; Noviello, 2025)</p>
  <h4>Definisi &amp; notasi</h4><p>I_standby_board = I_mcu_sleep + I_q_ldo + I_led_pwr + I_usb_bridge.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu ukur arus papan utuh secara fisik; pada papan pengembangan, chip USB-serial dan LED power sering memakan 5 hingga 15 mA sehingga harus diputus jumper-nya saat uji daya rendah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Chip ESP32 dalam Deep Sleep hanya memakan ~10 µA, namun papan DevKit murah yang dilengkapi AMS1117 dan CP2102 bisa menarik 10 mA saat tidur (1000× lebih besar!). Latihan: Hitung pemangkasan daya bila LED indikator power dan jumper USB dilepas saat pengujian baterai.</p>
  <h4>Batas Cakupan</h4><p>Desain rangkaian regulator efisiensi tinggi khusus produksi dibahas pada Buku 66.</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan optimasi tickless idle pada Buku 64 Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan angka arus tidur dari datasheet chip mentah untuk memprediksi umur baterai prototipe berbasis papan DevKit.</p>
  </details>
  <details>
  <summary><h3>C. Kesesuaian kemampuan komputasi, FPU, dan memori</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah kesesuaian kemampuan komputasi, fpu, dan memori dalam konteks Papan yang Hidup: ESP32, STM32, dan Prototipe Cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih arsitektur inti CPU dan ukuran SRAM/Flash agar aplikasi tidak kehabisan sumber daya di tengah pengembangan.</p>
  <h4>Poin bahasan</h4><p>Lebar bus 8-bit vs 32-bit; kecepatan clock; keberadaan FPU presisi tunggal dan ekstensi DSP SIMD; RAM eksternal PSRAM vs SRAM internal cepat. (Yiu, 2013; White, 2024)</p>
  <h4>Definisi &amp; notasi</h4><p>Margin memori minimum prototipe: Flash ≥ 1,5 × ukuran kode awal; SRAM ≥ 2 × kebutuhan buffer dan stack awal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika algoritma memakai banyak operasi trigonometri, matriks filter Kalman, atau FFT audio, prioritaskan MCU ber-FPU perangkat keras seperti Cortex-M4F (STM32F4/G4) atau ESP32-S3.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Filter Kalman 6-sumbu pada 200 Hz sangat nyaman di Cortex-M4F 80 MHz (~3% CPU) namun membebani AVR 8-bit tanpa FPU (~70% CPU). Latihan: Tentukan ukuran Flash minimum jika proyek perlu menyimpan halaman web konfigurasi dan fitur dual-bank OTA.</p>
  <h4>Batas Cakupan</h4><p>Benchmark DMIPS/CoreMark sintetik tidak dibahas detail sebagai penentu tunggal.</p>
  <h4>Keterkaitan</h4><p>Menjadi input pemilihan target perangkat keras untuk arsitektur RTOS Buku 64.</p>
  <h4>Kesalahan umum</h4><p>Memilih MCU paling murah dengan memori pas-pasan untuk prototipe pertama sehingga banyak minggu habis hanya untuk memangkas ukuran kode.</p>
  </details>
  <details>
  <summary><h3>D. Kebutuhan konektivitas kabel dan nirkabel</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah kebutuhan konektivitas kabel dan nirkabel dalam konteks Papan yang Hidup: ESP32, STM32, dan Prototipe Cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan opsi antarmuka komunikasi sesuai jarak, laju data, dan kondisi gangguan elektromagnetik lingkungan mesin.</p>
  <h4>Poin bahasan</h4><p>WiFi/BLE bawaan (ESP32); CAN bus untuk jaringan kendaraan/industri; Ethernet RMII (STM32F4/F7/H7); USB Device/Host native; RS-485 melalui transceiver eksternal. (Espressif Systems, 2026; Noviello, 2025)</p>
  <h4>Definisi &amp; notasi</h4><p>Pilihan berbasis topologi: kabel bising jarak &gt; 10 m gunakan CAN/RS-485; lokal kecepatan tinggi gunakan USB/Ethernet; nirkabel cloud gunakan WiFi; sensor jarak dekat gunakan BLE.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perhatikan apakah antarmuka membutuhkan transceiver fisik eksternal (misal TJA1050 untuk CAN atau MAX485 untuk RS-485) karena MCU hanya menyediakan pin logika TX/RX.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menghubungkan 4 node pengendali konveyor di bengkel penuh inverter motor lebih andal memakai STM32 + CAN bus dibanding WiFi 2,4 GHz yang rentan interferensi. Latihan: Tentukan kebutuhan hardware tambahan untuk mengaktifkan Ethernet pada Nucleo-F429ZI.</p>
  <h4>Batas Cakupan</h4><p>Implementasi tumpukan protokol aplikasi MQTT/HTTP dibahas pada Buku 67.</p>
  <h4>Keterkaitan</h4><p>Melengkapi dasar komunikasi serial chip-ke-chip pada Buku 62.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan pin CAN_TX/CAN_RX MCU langsung antar papan tanpa IC transceiver diferensial.</p>
  </details>
  <details>
  <summary><h3>E. Skor biaya total, ketersediaan komponen, dan dukungan komunitas</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah skor biaya total, ketersediaan komponen, dan dukungan komunitas dalam konteks Papan yang Hidup: ESP32, STM32, dan Prototipe Cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan matriks keputusan berbobot yang mencakup risiko rantai pasok dan kemudahan beralih ke desain PCB produksi.</p>
  <h4>Poin bahasan</h4><p>Harga per unit papan vs harga modul/chip produksi; ketersediaan dokumentasi errata; dukungan SDK resmi (ESP-IDF, STM32Cube, Pico SDK); ekosistem pustaka terbuka. (White, 2024)</p>
  <h4>Definisi &amp; notasi</h4><p>Skor akhir P = Σ w_k × nilai_k dengan bobot Σ w_k = 1,0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Utamakan keluarga MCU yang menyediakan jalur migrasi mulus dari papan pengembangan ke chip/modul siap solder pada tahap produksi (seperti modul ESP32-WROOM bersertifikat RF).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Proyek pemantau suhu komersial memilih ESP32-C3 dibanding chip radio langka karena modulnya telah memiliki sertifikasi FCC/CE/Postel sehingga mempercepat jalan menuju Buku 66. Latihan: Buat matriks keputusan berbobot membandingkan ESP32, STM32 Nucleo, dan RP2040 untuk alat ukur portabel.</p>
  <h4>Batas Cakupan</h4><p>Analisis regulasi impor dan pajak komponen berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menutup analisis pemilihan platform sebelum praktik boot dan flashing pada Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Memilih papan hobi edisi terbatas dengan pasokan tidak pasti untuk prototipe produk yang akan diproduksi ratusan unit.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Alur Boot, ROM Bootloader, dan Flashing Firmware</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan apa yang terjadi dari saat tegangan masuk hingga kode aplikasi berjalan, serta berbagai cara mengunggah firmware ke Flash.</p>
  <details>
  <summary><h3>A. Urutan boot perangkat keras (Reset Vector hingga main)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah urutan boot perangkat keras (reset vector hingga main) dalam konteks Papan yang Hidup: ESP32, STM32, dan Prototipe Cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menelusuri langkah awal prosesor memuat stack pointer, membaca reset vector, menginisialisasi memori, dan memanggil main().</p>
  <h4>Poin bahasan</h4><p>Vector table di awal Flash (0x08000000 pada STM32); inisialisasi .data dari Flash ke SRAM; pengosongan .bss; pengaturan sistem clock awal; pemanggilan main(). (Yiu, 2013; Noviello, 2025)</p>
  <h4>Definisi &amp; notasi</h4><p>Word 0 = initial Main Stack Pointer (MSP); Word 1 = alamat Reset_Handler.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pelajari berkas startup (*.s) dan linker script (*.ld) bawaan papan target untuk memahami bagaimana ukuran Flash dan SRAM dipetakan ke kode Anda.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada STM32F4, saat pin NRST dilepas, CPU membaca word pertama di 0x08000000 ke MSP, lalu melompat ke Reset_Handler untuk menjalankan SystemInit() sebelum masuk ke main(). Latihan: Periksa alamat awal RAM dan Flash pada berkas .ld proyek RP2040 atau STM32.</p>
  <h4>Batas Cakupan</h4><p>Pembuatan custom secure bootloader dibahas secara terpisah dari cakupan prototipe cepat ini.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan teori toolchain linker dari Buku 60.</p>
  <h4>Kesalahan umum</h4><p>Mengubah ukuran atau alamat awal memori Flash di linker script saat memakai bootloader tanpa menyesuaikan offset vector table (VTOR).</p>
  </details>
  <details>
  <summary><h3>B. Mekanisme strapping pin dan mode bootloader bawaan pabrik</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mekanisme strapping pin dan mode bootloader bawaan pabrik dalam konteks Papan yang Hidup: ESP32, STM32, dan Prototipe Cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengoperasikan pin konfigurasi boot pada STM32, ESP32, dan RP2040 untuk masuk ke mode pemrograman seri atau USB.</p>
  <h4>Poin bahasan</h4><p>Pin BOOT0/BOOT1 pada STM32; pin GPIO 0 dan EN/RST pada ESP32; tombol BOOTSEL (mode USB mass storage UF2) pada Raspberry Pi Pico. (Espressif Systems, 2026; Raspberry Pi Ltd, 2026)</p>
  <h4>Definisi &amp; notasi</h4><p>Kondisi masuk bootloader ESP32: tahan GPIO 0 ke LOW sambil memberi pulsa LOW ke EN lalu melepas EN terlebih dahulu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada papan tanpa rangkaian auto-reset transistor, tekan dan tahan tombol BOOT, tekan singkat RST, lalu lepas BOOT setelah pesan koneksi muncul di alat flasher.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Papan ESP32 gagal masuk mode download dengan pesan timeout 'Connecting...' karena kapasitor 10 µF di jalur EN belum terpasang sehingga pulsa auto-reset DTR/RTS terlalu pendek. Latihan: Jelaskan fungsi dua transistor NPN (S8050) pada sirkuit auto-download ESP32 DevKit.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup enkripsi flash atau eFuse permanent locking produksi (isue keamanan produk).</p>
  <h4>Keterkaitan</h4><p>Prasyarat untuk memahami alat flashing baris perintah pada Bab 3C.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan jumper BOOT0 STM32 tetap pada posisi HIGH setelah flashing sehingga program pengguna tidak berjalan saat power-cycle.</p>
  </details>
  <details>
  <summary><h3>C. Alat flashing: esptool, STM32CubeProgrammer, dan OpenOCD</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah alat flashing: esptool, stm32cubeprogrammer, dan openocd dalam konteks Papan yang Hidup: ESP32, STM32, dan Prototipe Cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan prosedur pengunggahan, pembacaan balik, dan penghapusan Flash secara deterministik melalui CLI.</p>
  <h4>Poin bahasan</h4><p>esptool.py (write_flash, erase_flash, chip_id) untuk ESP32; STM32_Programmer_CLI dan st-flash untuk STM32; OpenOCD dan picotool untuk RP2040. (Espressif Systems, 2026; Noviello, 2025)</p>
  <h4>Definisi &amp; notasi</h4><p>Kecepatan baud flashing umum: 115200 bps (aman untuk kabel panjang) hingga 921600 bps (cepat untuk kabel USB pendek berkualitas).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu verifikasi checksum biner setelah penulisan Flash dan catat offset alamat setiap partisi (bootloader, tabel partisi, aplikasi) saat mem-flash ESP32 secara manual.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada ESP32 klasik, bootloader ditulis di offset 0x1000, tabel partisi di 0x8000, dan firmware aplikasi di 0x10000. Kesalahan offset 0x0 membuat papan masuk boot loop. Latihan: Tulis perintah CLI esptool untuk menghapus flash dan mengunggah ketiga berkas biner tersebut.</p>
  <h4>Batas Cakupan</h4><p>Otomatisasi flashing massal di lini produksi pabrik berada di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi keterampilan dasar sebelum integrasi IDE pada Bab 4 dan Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan kabel USB khusus pengisian daya (tanpa jalur data D+/D-) lalu mengira papan rusak karena tidak terdeteksi komputer.</p>
  </details>
  <details>
  <summary><h3>D. USB-to-Serial converter dan masalah driver umum</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah usb-to-serial converter dan masalah driver umum dalam konteks Papan yang Hidup: ESP32, STM32, dan Prototipe Cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan IC jembatan USB-UART populer serta mendiagnosis kegagalan deteksi port serial di Windows, Linux, dan macOS.</p>
  <h4>Poin bahasan</h4><p>CP2102/CP2104 (Silicon Labs), CH340G/CH343 (WCH), FT232RL (FTDI); port COMx vs /dev/ttyUSB0 atau /dev/ttyACM0; izin grup dialout di Linux; perbandingan USB native CDC. (White, 2024)</p>
  <h4>Definisi &amp; notasi</h4><p>Laju baud UART aman tergantung toleransi clock jembatan dan osilator MCU (target kesalahan baud di bawah 2%).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada Linux, tambahkan pengguna ke grup dialout (atau plugdev) dan pasang aturan udev agar probe ST-LINK dan port USB-serial dapat diakses tanpa sudo.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Papan ESP32 klon berchip CH340 tidak muncul di daftar port Windows sebelum driver WCH dipasang, sedangkan papan dengan USB CDC native (seperti RP2040 atau ESP32-S3) langsung muncul sebagai /dev/ttyACM0. Latihan: Diagnosis penyebab karakter sampah pada baud rate 115200 bps.</p>
  <h4>Batas Cakupan</h4><p>Desain tata letak jalur diferensial USB 90 ohm dibahas pada Buku 66.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan perangkat keras host ke protokol UART (Buku 62).</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan dua adaptor USB-UART saling silang dengan satu papan aktif menggunakan level tegangan berbeda (5 V vs 3,3 V).</p>
  </details>
  <details>
  <summary><h3>E. Verifikasi biner, checksum, dan pemulihan papan bricked</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah verifikasi biner, checksum, dan pemulihan papan bricked dalam konteks Papan yang Hidup: ESP32, STM32, dan Prototipe Cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan prosedur penyelamatan ketika firmware rusak menonaktifkan pin SWD atau membuat papan terjebak boot loop.</p>
  <h4>Poin bahasan</h4><p>Mode Connect Under Reset pada ST-LINK/OpenOCD; penghapusan penuh (mass erase); pembacaan flash untuk validasi SHA-256; penanganan brown-out loop ESP32. (Noviello, 2025; Espressif Systems, 2026)</p>
  <h4>Definisi &amp; notasi</h4><p>Validasi integritas: bandingkan hash berkas .bin sumber dengan hasil pembacaan balik bagian Flash yang sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat papan STM32 tidak lagi merespons SWD karena firmware segera mematikan clock atau mengatur ulang pin PA13/PA14 menjadi GPIO biasa, tahan pin NRST lalu jalankan perintah erase dalam mode Connect Under Reset.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Firmware uji mengkonfigurasi ulang pin SWDIO sebagai output LED pada baris pertama main(). Debugger gagal terhubung hingga ST-LINK diaktifkan dengan opsi Connect Under Reset dan Flash dihapus penuh. Latihan: Susun langkah pemulihan untuk ESP32 yang terus reset akibat brown-out detector.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pemulihan Readout Protection Level 2 permanen pada STM32 yang memang mengunci chip secara fisik.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pengetahuan debugging SWD pada Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Langsung membuang papan pengembangan dan menganggap chip terbakar hanya karena pin debug dinonaktifkan oleh kode uji.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Lingkungan Pengembangan Modern: ESP-IDF, CubeIDE, dan PlatformIO</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas penyiapan toolchain, sistem build, dan perbandingan alur kerja antara SDK vendor resmi dan ekosistem terpadu.</p>
  <details>
  <summary><h3>A. Arsitektur ESP-IDF berbasis CMake dan Ninja</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah arsitektur esp-idf berbasis cmake dan ninja dalam konteks Papan yang Hidup: ESP32, STM32, dan Prototipe Cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyiapkan dan memahami struktur proyek ESP-IDF untuk pengembangan aplikasi ESP32 berskala produksi.</p>
  <h4>Poin bahasan</h4><p>Struktur folder main/, CMakeLists.txt, sdkconfig, idf.py menuconfig/build/flash/monitor; komponen lokal dan ESP Component Registry. (Espressif Systems, 2026)</p>
  <h4>Definisi &amp; notasi</h4><p>Alur perintah inti: idf.py set-target -> idf.py menuconfig -> idf.py build -> idf.py -p PORT flash monitor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Simpan berkas sdkconfig.defaults ke version control (Git) untuk merekam hanya konfigurasi sengaja yang diubah dari nilai bawaan, bukan seluruh berkas sdkconfig panjang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mengaktifkan opsi psram atau mengubah ukuran stack FreeRTOS utama dilakukan terstruktur melalui idf.py menuconfig tanpa menyunting header sistem secara manual. Latihan: Buat satu komponen custom 'sensor_drv' terpisah dari folder main/.</p>
  <h4>Batas Cakupan</h4><p>Integrasi cloud ESP RainMaker dan Matter tidak dibahas di buku ini.</p>
  <h4>Keterkaitan</h4><p>Melengkapi penggunaan papan ESP32 pada Bab 1C dan dual-core RTOS pada Buku 64.</p>
  <h4>Kesalahan umum</h4><p>Menyunting berkas sumber di dalam direktori instalasi ESP-IDF langsung sehingga proyek rusak saat SDK diperbarui.</p>
  </details>
  <details>
  <summary><h3>B. Alur kerja STM32CubeMX dan STM32CubeIDE</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah alur kerja stm32cubemx dan stm32cubeide dalam konteks Papan yang Hidup: ESP32, STM32, dan Prototipe Cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan generator kode grafis CubeMX secara aman tanpa merusak kode aplikasi saat pinout diperbarui ulang.</p>
  <h4>Poin bahasan</h4><p>Berkas konfigurasi .ioc; konfigurasi pohon clock (PLL); pemetaan pin dan DMA; blok perlindungan USER CODE BEGIN / USER CODE END; kompilasi GCC ARM bawaan. (Noviello, 2025)</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan emas CubeMX: seluruh logika aplikasi wajib berada di dalam pasangan komentar USER CODE atau di berkas .c/.h terpisah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pecah logika aplikasi ke berkas modul tersendiri (misal app_main.c) dan cukup panggil satu fungsi app_init() serta app_loop() dari dalam blok USER CODE di main.c.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat pin UART dipindah dari PA9/PA10 ke PB6/PB7 lewat CubeMX, seluruh kode di luar blok USER CODE ditulis ulang otomatis, sedangkan fungsi di app_main.c tetap utuh 100%. Latihan: Susun pohon clock STM32F4 dari kristal HSE 8 MHz menuju SYSCLK 168 MHz.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup konfigurasi middleware jaringan LwIP secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan proyek STM32 untuk debugging SWD pada Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menulis kode langsung di antara baris inisialisasi MX_*_Init() di luar blok USER CODE sehingga terhapus saat regenerasi kode.</p>
  </details>
  <details>
  <summary><h3>C. PlatformIO untuk proyek lintas-platform terpadu</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah platformio untuk proyek lintas-platform terpadu dalam konteks Papan yang Hidup: ESP32, STM32, dan Prototipe Cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengelola papan ESP32, STM32, Arduino, dan RP2040 dalam satu lingkungan VS Code yang seragam dan mudah direproduksi.</p>
  <h4>Poin bahasan</h4><p>Berkas platformio.ini; opsi platform, board, framework, monitor_speed, lib_deps; manajemen toolchain otomatis per proyek; isolasi dependensi antar-proyek. (White, 2024)</p>
  <h4>Definisi &amp; notasi</h4><p>Struktur minimal: [env:nama_board] dengan penguncian versi eksplisit (contoh: lib_deps = vendor/Lib@^1.2.3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu gunakan sintaks versi eksak atau rentang semantik terkendali di lib_deps dan pisahkan konfigurasi debug vs release menggunakan beberapa bagian [env:...].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Satu repositori pengendali robot memiliki dua lingkungan dalam satu platformio.ini: [env:esp32dev] untuk node komunikasi dan [env:nucleo_g431rb] untuk node motor, keduanya memakai pustaka matematika bersama di folder lib/. Latihan: Tambahkan flag kompilator -Wall -Wextra -Werror ke build_flags.</p>
  <h4>Batas Cakupan</h4><p>Skrip Python pra-kompilasi PlatformIO tingkat lanjut di luar cakupan pengantar ini.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan manajemen library pada Bab 11 dengan kontrol versi profesional.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan lib_deps tanpa nomor versi sehingga pembaruan pustaka tiba-tiba merusak build setahun kemudian.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan Arduino framework vs SDK vendor native</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah perbandingan arduino framework vs sdk vendor native dalam konteks Papan yang Hidup: ESP32, STM32, dan Prototipe Cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai secara objektif kapan prototipe cukup memakai kerangka Arduino dan kapan wajib beralih ke ESP-IDF atau STM32 HAL/LL.</p>
  <h4>Poin bahasan</h4><p>Kecepatan prototipe hari pertama; kontrol determinisme register; transparansi pengelolaan interupsi/DMA; kemudahan integrasi RTOS; ukuran biner. (White, 2024; Noviello, 2025)</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan keputusan: validasi sensor cepat (1-2 hari) -> Arduino; pengendalian waktu nyata, optimasi daya rendah, atau produk komersial -> SDK native (ESP-IDF/HAL/LL/Pico SDK).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pisahkan logika bisnis dan algoritma kontrol dari API kerangka papan (digitalWrite, HAL_GPIO_WritePin) agar kode inti mudah dipindahkan saat proyek naik kelas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah tim membuktikan konsep pemanas kopi pintar dalam 2 hari memakai Arduino ESP32, lalu memindahkan firmware akhir ke ESP-IDF agar mendapat kendali penuh atas partisi OTA dan Watchdog FreeRTOS. Latihan: Identifikasi 3 fungsi pembungkus HAL tipis untuk driver sensor suhu.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup ekosistem bahasa Rust embedded atau MicroPython.</p>
  <h4>Keterkaitan</h4><p>Sejalan dengan kriteria pemilihan platform pada Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menyalin ratusan baris pustaka komunitas Arduino yang memakai delay() blocking ke dalam produk kendali mesin nyata.</p>
  </details>
  <details>
  <summary><h3>E. Penggunaan Pico SDK (CMake + ARM GCC) untuk RP2040</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah penggunaan pico sdk (cmake + arm gcc) untuk rp2040 dalam konteks Papan yang Hidup: ESP32, STM32, dan Prototipe Cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membangun aplikasi C/C++ murni untuk Raspberry Pi Pico dengan dukungan dual-core dan PIO resmi.</p>
  <h4>Poin bahasan</h4><p>CMakeLists.txt Pico SDK; makro pico_add_extra_outputs() untuk menghasilkan berkas .uf2; pustaka hardware_pio, hardware_dma, dan pico_multicore. (Raspberry Pi Ltd, 2026)</p>
  <h4>Definisi &amp; notasi</h4><p>Keluaran build: target.elf (untuk SWD debug) dan target.uf2 (untuk drag-and-drop USB).</p>
  <h4>Rumus &amp; prosedur</h4><p>Atur variabel lingkungan PICO_SDK_PATH atau aktifkan FetchContent untuk memastikan setiap rekan tim membangun kode terhadap rilis SDK yang identik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menambahkan target_link_libraries(app pico_stdlib hardware_pwm hardware_adc) mengompilasi driver ringan langsung ke biner .uf2 yang langsung jalan saat diseret ke drive RPI-RP2. Latihan: Aktifkan keluaran serial stdio lewat USB agar printf() tampil tanpa kabel UART terpisah.</p>
  <h4>Batas Cakupan</h4><p>Penggunaan bahasa MicroPython pada Pico tidak diulas di buku ini.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan opsi platform RP2040 dari Bab 1E.</p>
  <h4>Kesalahan umum</h4><p>Lupa memanggil pico_enable_stdio_usb(target 1) di CMakeLists.txt sehingga tidak ada teks debug muncul di terminal USB.</p>
  </details>
  <details>
  <summary><h3>F. Tips navigasi dokumentasi resmi: datasheet vs reference manual</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah tips navigasi dokumentasi resmi: datasheet vs reference manual dalam konteks Papan yang Hidup: ESP32, STM32, dan Prototipe Cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan jenis dokumen teknis yang harus dibaca ketika mencari karakteristik listrik, deskripsi register, atau bug silikon.</p>
  <h4>Poin bahasan</h4><p>Datasheet (pinout, batas tegangan, konsumsi daya, kemasan); Reference Manual (arsitektur periferal dan peta register); Errata Sheet (daftar bug perangkat keras terkonfirmasi); Application Notes. (Noviello, 2025; Espressif Systems, 2026)</p>
  <h4>Definisi &amp; notasi</h4><p>Alur pencarian: butuh rating arus pin -> Datasheet; butuh bit konfigurasi timer -> Reference Manual; periferal bertindak aneh padahal kode benar -> Errata.</p>
  <h4>Rumus &amp; prosedur</h4><p>Unduh dan simpan versi PDF resmi datasheet, reference manual, dan errata chip target di folder docs/ proyek agar mudah dicari secara offline.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Seorang pengembang STM32F4 kebingungan mengapa mode tidur tertentu menarik arus berlebih hingga menemukan solusinya tercatat persis di halaman errata silikon revisi chip tersebut. Latihan: Tentukan dokumen mana yang dipakai untuk mengecek (a) tegangan absolut maksimum GPIO dan (b) rumus baud rate BRR.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas isi spesifik errata seluruh keluarga MCU.</p>
  <h4>Keterkaitan</h4><p>Mendukung pemecahan masalah teknis pada Bab 12 hingga Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan jawaban forum internet lawas sebagai satu-satunya acuan konfigurasi pin dan tegangan maksimum.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Prototipe Aman di Breadboard dan Pengkabelan Lab</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas teknik perakitan rangkaian prototipe sementara yang aman dari hubung singkat, jatuh tegangan, dan noise.</p>
  <details>
  <summary><h3>A. Anatomi, batas arus, dan kapasitansi parasitik breadboard</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah anatomi, batas arus, dan kapasitansi parasitik breadboard dalam konteks Papan yang Hidup: ESP32, STM32, dan Prototipe Cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami keterbatasan listrik breadboard agar tidak salah mengira kegagalan kontak atau noise sebagai bug perangkat lunak.</p>
  <h4>Poin bahasan</h4><p>Strip daya terputus di tengah pada beberapa breadboard; resistansi kontak pegas (~0,1-0,5 ohm); batas arus aman tipikal ~1 A; kapasitansi parasitik antar jalur ~2 hingga 5 pF. (Horowitz &amp; Hill, 2015; White, 2024)</p>
  <h4>Definisi &amp; notasi</h4><p>Pada arus 1 A dan resistansi kontak 0,3 Ω, jatuh tegangan V_drop = I × R = 0,3 V dan disipasi panas P = I²R = 0,3 W per titik sambung.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hindari melewatkan arus motor, pemanas, atau transmisi WiFi puncak lewat jalur panjang breadboard tipis; periksa kontinuitas rail daya dengan multimeter sebelum menyalakan daya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Modul ESP32 sering mengalami brown-out reset di breadboard akibat jatuh tegangan pada kabel jumper panjang tipis saat arus WiFi melonjak 300 mA. Memasang kapasitor elektrolit 100 µF langsung di dekat pin VIN/GND papan mengatasi gejala tersebut. Latihan: Ukur tegangan pada pin sensor saat beban LED/relay aktif.</p>
  <h4>Batas Cakupan</h4><p>Layout jalur tembaga PCB dan aturan lebar trace IPC dibahas lengkap pada Buku 66.</p>
  <h4>Keterkaitan</h4><p>Prasyarat fisik sebelum menghubungkan catu daya bench pada Bab 5C.</p>
  <h4>Kesalahan umum</h4><p>Merakit sinyal SPI 40 MHz atau kristal osilator MHz pada kabel jumper panjang di breadboard lalu bingung mengapa data acak.</p>
  </details>
  <details>
  <summary><h3>B. Disiplin kode warna kabel dan penataan topologi sinyal</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah disiplin kode warna kabel dan penataan topologi sinyal dalam konteks Papan yang Hidup: ESP32, STM32, dan Prototipe Cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan standar pengkabelan warna dan panjang kabel minimum untuk meminimalkan kesalahan sambung dan induktansi loop.</p>
  <h4>Poin bahasan</h4><p>Merah = VCC positif (tapi pisahkan label 3,3 V vs 5 V vs 12 V); Hitam = GND; Kuning/Hijau/Biru = sinyal data/clock; pengelompokan kabel sinyal berdekatan dengan kawat return GND. (White, 2024)</p>
  <h4>Definisi &amp; notasi</h4><p>Induktansi loop kawat sebanding dengan luas area loop (L ∝ A); memilin kabel sinyal berkecepatan tinggi dengan kawat GND mengurangi area loop dan radiasi EMI.</p>
  <h4>Rumus &amp; prosedur</h4><p>Potong kawat solid AWG 22 rata menempel papan untuk sambungan daya dan sinyal lokal; hindari tumpukan jumper duPont panjang yang membentuk 'sarang burung' sulit dilacak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mengganti kabel jumper 20 cm dengan kawat rapi 2 cm pada jalur SPI OLED/SD card menurunkan ringing pada tepi clock dari 1,2 V overshoot menjadi di bawah 0,2 V. Latihan: Rancang skema kode warna untuk prototipe berisi catu 12 V motor, 5 V servo, dan 3,3 V MCU.</p>
  <h4>Batas Cakupan</h4><p>Teknik pengkabelan panel kontrol industri (ferrule, trunking) berada pada rumpun otomasi pabrik.</p>
  <h4>Keterkaitan</h4><p>Membantu keterbacaan visual saat melakukan probing logic analyzer (Bab 9).</p>
  <h4>Kesalahan umum</h4><p>Menyambung kabel merah untuk jalur 3,3 V dan 5 V secara berdampingan tanpa label sehingga sensor 3,3 V terbakar saat salah tancap.</p>
  </details>
  <details>
  <summary><h3>C. Penggunaan bench power supply dengan batas arus (current limit)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah penggunaan bench power supply dengan batas arus (current limit) dalam konteks Papan yang Hidup: ESP32, STM32, dan Prototipe Cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengamankan prototipe baru saat penyalaan pertama (smoke test) menggunakan fitur pembatas arus konstan (CC) catu daya laboratorium.</p>
  <h4>Poin bahasan</h4><p>Mode Constant Voltage (CV) vs Constant Current (CC); penentuan batas arus awal sebesar 1,2× hingga 1,5× arus nominal terukur/perkiraan; pemantauan arus diam sebelum menghubungkan beban. (Horowitz &amp; Hill, 2015)</p>
  <h4>Definisi &amp; notasi</h4><p>P_fault_max = V_set × I_limit (semakin kecil I_limit saat uji awal, semakin kecil risiko kerusakan komponen).</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan smoke test berurutan: (1) uji kontinuitas VCC-GND tanpa daya (pastikan tidak ada hubung singkat), (2) atur V=3,3 V dan I_limit=100 mA sebelum menyambung beban, (3) nyalakan dan amati apakah arus masuk wajar dan indikator CC tetap mati.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah modul sensor terpasang terbalik di breadboard. Karena bench supply disetel pada I_limit 50 mA, arus tertahan aman dan tegangan turun ke 0,8 V tanpa membakar jalur papan maupun IC. Latihan: Hitung pengaturan awal I_limit untuk papan STM32 Nucleo ditambah satu modul GPS.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup perancangan catu daya switching internal.</p>
  <h4>Keterkaitan</h4><p>Langkah keselamatan wajib sebelum melakukan pengukuran osiloskop pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Langsung menyambung baterai Li-Po berarus lonjakan puluhan ampere ke prototipe yang belum pernah diuji hubung singkat.</p>
  </details>
  <details>
  <summary><h3>D. Isolasi domain daya motor/aktuator dari logika MCU</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah isolasi domain daya motor/aktuator dari logika mcu dalam konteks Papan yang Hidup: ESP32, STM32, dan Prototipe Cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah reset mendadak dan kerusakan pin MCU akibat lonjakan arus balik induktif (back-EMF) dan ground bounce dari beban mekanik.</p>
  <h4>Poin bahasan</h4><p>Dioda flyback untuk relay/selenoida; star-grounding satu titik di catu daya; pemisahan kabel return arus tinggi motor dari return sensor analog; penggunaan optocoupler atau driver MOSFET. (Horowitz &amp; Hill, 2015; Ott, 2009)</p>
  <h4>Definisi &amp; notasi</h4><p>Tegangan kejut induktif: V_emf = -L × (dI / dt). Tanpa jalur disipasi flyback, V_emf dapat mencapai ratusan volt saat transistor dimatikan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tarik kabel GND daya motor langsung ke terminal negatif catu daya utama, dan tarik kabel GND logika MCU secara terpisah ke titik negatif yang sama (star ground) agar arus motor tidak menggeser potensial referensi ADC.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat pompa DC 12 V aktif lewat relay mekanis, MCU di sampingnya langsung mengalami reset. Memasang dioda flyback 1N4007 antiparalel di koil relay dan memisahkan ground return menghilangkan reset 100%. Latihan: Gambarkan jalur arus kembali yang benar untuk satu papan MCU + satu driver motor DC.</p>
  <h4>Batas Cakupan</h4><p>Desain proteksi TVS dan layout ground plane PCB produksi diulas pada Buku 66.</p>
  <h4>Keterkaitan</h4><p>Menjaga keandalan pengujian papan saat berinteraksi dengan aktuator.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan jalur ground analog sensor suhu secara seri setelah jalur ground driver motor stepper 2 A.</p>
  </details>
  <details>
  <summary><h3>E. Level shifting aman antara sistem 5 V dan 3,3 V</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah level shifting aman antara sistem 5 v dan 3,3 v dalam konteks Papan yang Hidup: ESP32, STM32, dan Prototipe Cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan sensor atau modul 5 V ke mikrokontroler 3,3 V (ESP32, RP2040, STM32) tanpa merusak dioda clamp ESD internal pin.</p>
  <h4>Poin bahasan</h4><p>Pembagi tegangan resistif (hanya satu arah 5 V ke 3,3 V kecepatan rendah); MOSFET bidirectional shifter (untuk I2C); IC transceiver/buffer seperti 74LVC245 atau TXB0108. (Horowitz &amp; Hill, 2015)</p>
  <h4>Definisi &amp; notasi</h4><p>Pembagi tegangan: V_out = V_in × R2 / (R1 + R2). Untuk 5 V ke 3,3 V, pilih R1 = 1 kΩ dan R2 = 2 kΩ (atau 1,8 kΩ dan 3,3 kΩ) agar V_out ≈ 3,33 V (atau 3,24 V).</p>
  <h4>Rumus &amp; prosedur</h4><p>Perhatikan konstanta waktu RC = (R1||R2) × C_in untuk sinyal cepat; gunakan IC buffer terarah untuk SPI di atas 1 MHz dan MOSFET dengan pull-up yang benar untuk I2C.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sensor ultrasonik HC-SR04 mengeluarkan pulsa Echo 5 V ke ESP32 3,3 V. Memasang R1 = 10 kΩ dan R2 = 20 kΩ memangkas sinyal menjadi 3,33 V secara aman dengan arus beban hanya 167 µA. Latihan: Mengapa pembagi tegangan pasif tidak dapat dipakai untuk jalur I2C dua arah?</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup isolasi galvanik tegangan tinggi mains AC.</p>
  <h4>Keterkaitan</h4><p>Prasyarat teknis bagi integrasi sensor campuran pada proyek nyata.</p>
  <h4>Kesalahan umum</h4><p>Menganggap resistor seri tunggal 1 kΩ aman untuk semua pin tanpa mengecek arus maksimum dioda clamp ESD di datasheet MCU.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Pengukuran Dasar dengan Multimeter Digital</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penggunaan multimeter secara tepat sebagai alat pemeriksaan pertama sebelum menghubungkan osiloskop atau logic analyzer.</p>
  <details>
  <summary><h3>A. Pengukuran kontinuitas, resistansi, dan deteksi short circuit</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah pengukuran kontinuitas, resistansi, dan deteksi short circuit dalam konteks Papan yang Hidup: ESP32, STM32, dan Prototipe Cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi hubung singkat antara jalur daya dan jalur sinyal sebelum tegangan dinyalakan.</p>
  <h4>Poin bahasan</h4><p>Mode kontinuitas (buzzer kurang dari sekitar 30 hingga 50 ohm); mode dioda untuk memeriksa dioda proteksi pin; kewajiban mematikan daya total dan mengosongkan kapasitor sebelum mengukur resistansi. (Horowitz &amp; Hill, 2015)</p>
  <h4>Definisi &amp; notasi</h4><p>Saat mengukur dioda proteksi ESD pin (probe merah ke GND, hitam ke pin GPIO), pembacaan normal menunjukkan 0,4 hingga 0,7 V; jika 0,0 V berarti pin jebol hubung singkat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan pemetaan resistansi rail 3,3 V ke GND dan 5 V ke GND setiap kali selesai mengubah pengkabelan di breadboard.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Setelah memasang konektor baru, multimeter mencatat 1,2 Ω di antara 3,3 V dan GND, langsung mencegah penyalaan catu daya yang akan membakar regulator. Latihan: Gunakan mode dioda untuk memastikan apakah satu pin MCU yang tidak merespons masih memiliki proteksi ESD sehat.</p>
  <h4>Batas Cakupan</h4><p>Pengukuran resistansi rendah miliohm (4-wire Kelvin) berada di luar cakupan alat lab dasar.</p>
  <h4>Keterkaitan</h4><p>Langkah verifikasi pertama setelah perakitan breadboard pada Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengukur resistansi rangkaian saat papan masih tersambung ke kabel USB sehingga pembacaan salah dan berpotensi merusak sekering multimeter.</p>
  </details>
  <details>
  <summary><h3>B. Voltage drop, ripple kasar, dan pemeriksaan rail catu daya</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah voltage drop, ripple kasar, dan pemeriksaan rail catu daya dalam konteks Papan yang Hidup: ESP32, STM32, dan Prototipe Cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi stabilitas tegangan kerja di titik paling jauh dari regulator saat seluruh beban aktif.</p>
  <h4>Poin bahasan</h4><p>Akurasi tegangan DC; pembacaan tegangan AC mV untuk deteksi indikasi ripple kasar; pengukuran diferensial langsung pada kaki IC VCC dan GND. (Horowitz &amp; Hill, 2015)</p>
  <h4>Definisi &amp; notasi</h4><p>Toleransi umum rail 3,3 V MCU: 3,0 V hingga 3,6 V (target prototipe 3,25 hingga 3,35 V).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur tegangan langsung di pin chip (bukan di terminal catu daya) sambil mengaktifkan beban terbesar untuk mendeteksi jatuh tegangan akibat kabel atau breadboard.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Terminal bench supply terbaca 5,00 V tepat, namun pengukuran di pin modul sensor ujung kabel terbaca 4,35 V karena kabel jumper panjang beresistansi 0,65 Ω pada arus 1 A. Latihan: Hitung resistansi kawat bila V_sumber=3,32 V, V_chip=3,12 V, dan I=250 mA.</p>
  <h4>Batas Cakupan</h4><p>Deteksi noise switching frekuensi kHz hingga MHz tetap memerlukan osiloskop (Bab 8).</p>
  <h4>Keterkaitan</h4><p>Menjadi penunjang langsung diagnosis brown-out reset pada Bab 5A.</p>
  <h4>Kesalahan umum</h4><p>Menganggap bacaan DC 3,3 V rata-rata di multimeter menjamin tidak ada penurunan sesaat (dip) selama 50 µs saat WiFi memancarkan paket.</p>
  </details>
  <details>
  <summary><h3>C. Pengukuran arus DC dan bahaya burden voltage</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah pengukuran arus dc dan bahaya burden voltage dalam konteks Papan yang Hidup: ESP32, STM32, dan Prototipe Cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur konsumsi arus statis papan tanpa menimbulkan error besar atau reset akibat jatuh tegangan shunt internal multimeter.</p>
  <h4>Poin bahasan</h4><p>Pemindahan probe ke soket mA/µA; tegangan beban (burden voltage = I × R_shunt); proteksi sekering internal; kapan memakai mode mA vs µA. (Horowitz &amp; Hill, 2015; White, 2024)</p>
  <h4>Definisi &amp; notasi</h4><p>Contoh: Jika R_shunt rentang µA adalah 100 Ω, lonjakan arus aktif 20 mA menciptakan burden voltage sebesar 2,0 V yang langsung me-reset MCU 3,3 V!</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat mengukur arus tidur pada sistem yang sesekali aktif menarik arus tinggi, pasang sakelar pintas (bypass switch) paralel dengan multimeter selama fase boot, lalu buka sakelar hanya saat papan sudah masuk mode tidur.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Papan ESP32 yang terhubung seri dengan rentang µA multimeter gagal melakukan boot karena regulator drop akibat 100 Ω shunt. Setelah diberi jumper pintas saat boot dan dilepas ketika tidur, arus tidur terbaca stabil 18 µA. Latihan: Hitung burden voltage untuk I=50 mA pada R_shunt=10 Ω.</p>
  <h4>Batas Cakupan</h4><p>Teknik pengukuran profil arus dinamis beresolusi mikrodetik dibahas pada Bab 13/Buku 64 Bab 14E.</p>
  <h4>Keterkaitan</h4><p>Memverifikasi anggaran daya prototipe pada Bab 2B.</p>
  <h4>Kesalahan umum</h4><p>Meninggalkan kabel probe merah tertancap di lubang arus 10 A lalu mengukur tegangan sumber baterai sehingga memicu hubung singkat langsung.</p>
  </details>
  <details>
  <summary><h3>D. Uji logika lambat dan sinyal PWM dengan mode duty cycle</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah uji logika lambat dan sinyal pwm dengan mode duty cycle dalam konteks Papan yang Hidup: ESP32, STM32, dan Prototipe Cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan fitur frekuensi dan duty cycle multimeter untuk pemeriksaan cepat jalur PWM motor dan LED.</p>
  <h4>Poin bahasan</h4><p>Rata-rata tegangan PWM (V_avg ≈ D × V_high); batas bandwidth frekuensi multimeter murah; pembacaan duty cycle % pada sinyal kotak periodik. (Horowitz &amp; Hill, 2015)</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk PWM 3,3 V dengan duty cycle 25%, multimeter DC menampilkan tegangan rata-rata ≈ 0,25 × 3,3 = 0,825 V.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan multimeter hanya sebagai uji keberadaan awal sinyal PWM sebelum beralih ke osiloskop untuk memeriksa overshoot, rise time, dan dead-time.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Multimeter menampilkan 1,65 V stabil pada pin kontrol kecepatan kipas 3,3 V, mengonfirmasi duty cycle berada di sekitar 50%. Latihan: Prediksi pembacaan multimeter DC untuk sinyal PWM 5 V dengan duty cycle 70%.</p>
  <h4>Batas Cakupan</h4><p>Multimeter tidak dapat menangkap pulsa tunggal (glitch) atau memastikan pewaktuan tepi sinyal.</p>
  <h4>Keterkaitan</h4><p>Jembatan menuju pengukuran osiloskop pada Bab 7 dan Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan pembacaan rata-rata multimeter untuk mendebug sinyal bus SPI/I2C yang berubah jutaan kali per detik.</p>
  </details>
  <details>
  <summary><h3>E. Keselamatan penggunaan probe multimeter di bangku kerja</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah keselamatan penggunaan probe multimeter di bangku kerja dalam konteks Papan yang Hidup: ESP32, STM32, dan Prototipe Cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan praktik kerja aman untuk melindungi teknisi, instrumen, dan papan pengembangan dari kerusakan tak disengaja.</p>
  <h4>Poin bahasan</h4><p>Kategori keselamatan CAT II/III; pencegahan probe tergelincir (gunakan klip kait mini-grabber); pengecekan sekering multimeter sebelum pengukuran arus. (Horowitz &amp; Hill, 2015)</p>
  <h4>Definisi &amp; notasi</h4><p>Selalu kembalikan probe ke soket V/Ω setelah selesai melakukan pengukuran arus.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan kabel probe berujung klip kait (hook clip) pada kedua tangan saat menguji pin pitch rapat agar ujung logam tidak tergelincir dan menghubung-singkatkan dua kaki IC tetangga.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ujung probe tajam yang tergelincir di antara pin VCC 12 V dan GPIO 3,3 V pada papan kontrol motor seketika merusak MCU; memakai mini-grabber yang dipasang saat daya mati menghilangkan risiko tersebut. Latihan: Susun 4 langkah daftar periksa sebelum memindah rentang multimeter ke pengukuran arus.</p>
  <h4>Batas Cakupan</h4><p>Prosedur keselamatan instalasi listrik tegangan tinggi AC berada pada Bidang 04 Kelistrikan.</p>
  <h4>Keterkaitan</h4><p>Standar keselamatan dasar laboratorium sebelum mengulas osiloskop.</p>
  <h4>Kesalahan umum</h4><p>Menempelkan probe tangan kiri dan kanan pada kaki chip SMD sambil memandang layar sehingga tangan bergerak tak terkendali.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Penguasaan Osiloskop untuk Analisis Sinyal Embedded</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pemilihan probe, pengaturan trigger, dan teknik pengukuran analog serta digital menggunakan osiloskop penyimpanan digital (DSO).</p>
  <details>
  <summary><h3>A. Pemilihan bandwidth, sample rate, dan kompensasi probe</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah pemilihan bandwidth, sample rate, dan kompensasi probe dalam konteks Papan yang Hidup: ESP32, STM32, dan Prototipe Cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan spesifikasi osiloskop yang memadai untuk menangkap tepi sinyal digital cepat dan mengompensasi probe 10× dengan benar.</p>
  <h4>Poin bahasan</h4><p>Aturan bandwidth 5× frekuensi harmonik tertinggi (f_bw ≈ 0,35 / t_rise); Nyquist dan aturan 5× hingga 10× oversampling; fungsi kapasitor trimmer pada probe 10× terhadap gelombang kalibrasi 1 kHz. (Horowitz &amp; Hill, 2015)</p>
  <h4>Definisi &amp; notasi</h4><p>Bandwidth minimal untuk waktu naik t_rise: f_bw ≥ 0,35 / t_rise (contoh: t_rise = 5 ns menuntut f_bw ≥ 70 MHz).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu kalibrasi kompensasi probe 10× dengan menyentuh terminal kalibrasi 1 kHz bawaan osiloskop hingga sudut atas dan bawah gelombang kotak tampak rata tanpa overshoot maupun sudut membulat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sinyal SPI 10 MHz memiliki rise time 5 ns. Memakai probe 1× (bandwidth ~6 MHz) membulatkan gelombang dan menyembunyikan ringing; memakai probe 10× terkompensasi pada osiloskop 100 MHz menampilkan tepi aktual secara akurat. Latihan: Hitung bandwidth minimum untuk sinyal dengan t_rise = 2 ns.</p>
  <h4>Batas Cakupan</h4><p>Analisis sinyal RF di atas beberapa ratus MHz membutuhkan probe aktif dan berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Dasar akurat sebelum mengukur noise daya dan integritas sinyal pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan pengukuran sinyal cepat memakai probe pada sakelar 1× sehingga kapasitansi probe (~100 pF) membebani rangkaian dan merusak bentuk gelombang.</p>
  </details>
  <details>
  <summary><h3>B. Pemasangan ground lead pendek (ground spring) untuk cegah ringing palsu</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah pemasangan ground lead pendek (ground spring) untuk cegah ringing palsu dalam konteks Papan yang Hidup: ESP32, STM32, dan Prototipe Cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengurangi induktansi jepitan buaya ground probe agar hasil pengukuran tepi sinyal dan ripple switching bebas dari osilasi buatan.</p>
  <h4>Poin bahasan</h4><p>Induktansi kabel ground buaya panjang (~100-150 nH); osilasi LC dengan kapasitansi probe membentuk ringing palsu; teknik pegas ground (tip-and-barrel / ground spring). (Ott, 2009; Horowitz &amp; Hill, 2015)</p>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi resonansi palsu loop probe: f_res = 1 / (2π √(L_lead × C_probe)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Lepaskan kabel jepitan buaya hitam dan pasang pegas ground tepat di badan logam probe saat mengukur ripple regulator switching atau tepi clock di atas 10 MHz.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ripple catu daya 3,3 V terlihat memiliki lonjakan 600 mVpp saat diukur dengan kabel ground 12 cm; setelah diganti pegas ground 1 cm langsung di kaki kapasitor output, ripple sejati terbaca hanya 45 mVpp. Latihan: Hitung f_res jika L_lead = 120 nH dan C_probe = 12 pF.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup konstruksi probe diferensial aktif buatan sendiri.</p>
  <h4>Keterkaitan</h4><p>Sangat relevan untuk verifikasi ripple regulator switching pada Buku 66.</p>
  <h4>Kesalahan umum</h4><p>Mengklaim regulator papan cacat padahal osilasi 150 MHz di layar semata-mata merupakan antena ground loop probe.</p>
  </details>
  <details>
  <summary><h3>C. Bahaya ground loop soket listrik dan aturan grounding osiloskop</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah bahaya ground loop soket listrik dan aturan grounding osiloskop dalam konteks Papan yang Hidup: ESP32, STM32, dan Prototipe Cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah kerusakan fatal papan prototipe atau osiloskop saat mengukur titik rangkaian yang tidak terhubung ke ground bumi.</p>
  <h4>Poin bahasan</h4><p>Koneksi langsung klip ground probe ke Earth Ground listrik PLN melalui kabel tiga kawat; bahaya hubung singkat bila klip dijepit ke node berpotensial tinggi atau shunting negatif mengambang. (Horowitz &amp; Hill, 2015)</p>
  <h4>Definisi &amp; notasi</h4><p>Pada osiloskop standar non-terisolasi, seluruh klip ground Kanal 1 hingga Kanal 4 saling terhubung langsung ke tanah pelindung (protective earth).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk mengukur tegangan melayang (misal shunt arus sisi atas atau jembatan H-bridge motor), gunakan dua kanal dalam mode diferensial (CH1 minus CH2) atau probe diferensial aktif; jangan pernah memutus kabel earth listrik osiloskop.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menjepit klip ground probe ke titik low-side shunt ketika catu daya terhubung earth langsung menghung-singkatkan catu daya melewati kabel probe hingga melelehkan jalur PCB. Latihan: Jelaskan cara aman mengukur tegangan melintasi resistor shunt 0,1 Ω pada rail 12 V.</p>
  <h4>Batas Cakupan</h4><p>Penerapan transformator isolasi keselamatan AC mengikuti regulasi instalasi Bidang 04.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan protokol keselamatan bangku kerja dari Bab 6E.</p>
  <h4>Kesalahan umum</h4><p>Melepas pin ground colokan listrik osiloskop ('floating the scope') yang menimbulkan risiko sengatan listrik mematikan.</p>
  </details>
  <details>
  <summary><h3>D. Pengaturan trigger edge, pulse width, dan single-shot</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah pengaturan trigger edge, pulse width, dan single-shot dalam konteks Papan yang Hidup: ESP32, STM32, dan Prototipe Cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengunci kejadian transien langka (reset, glitch, lonjakan arus) secara stabil pada layar osiloskop untuk dianalisis mendalam.</p>
  <h4>Poin bahasan</h4><p>Mode Auto vs Normal vs Single; trigger Edge naik/turun; trigger Pulse Width untuk menangkap glitch pendek tak wajar; penempatan posisi trigger horizontal (pre-trigger buffer). (Horowitz &amp; Hill, 2015)</p>
  <h4>Definisi &amp; notasi</h4><p>Atur posisi trigger horizontal di 20% kiri layar agar 80% riwayat sesudah kejadian tampil jelas; atur 70% kanan bila ingin menyelidiki penyebab sebelum kejadian.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan mode Single-shot dengan pemicu Pulse Width (kurang dari X µs) untuk menangkap spike drop tegangan sesaat saat beban motor menyala.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat meneliti brown-out ESP32, pasang trigger falling edge di level 2,9 V mode Single pada rail 3,3 V. Ketika reset terjadi, layar langsung membekukan penurunan tegangan 180 µs ke 2,4 V tepat saat radio mulai memancar. Latihan: Rancang pengaturan trigger untuk menangkap sinyal chip-select SPI yang macet di LOW.</p>
  <h4>Batas Cakupan</h4><p>Trigger protokol digital khusus (SPI/I2C/CAN) dibandingkan dengan logic analyzer pada Bab 9.</p>
  <h4>Keterkaitan</h4><p>Digunakan langsung untuk debugging sinyal bus di Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan trigger pada mode Auto saat memburu glitch acak sehingga layar terus menggulir dan menimpa tangkapan penting.</p>
  </details>
  <details>
  <summary><h3>E. Pengukuran otomatis vs kursor manual pada bentuk gelombang</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah pengukuran otomatis vs kursor manual pada bentuk gelombang dalam konteks Papan yang Hidup: ESP32, STM32, dan Prototipe Cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memvalidasi rise time, overshoot, duty cycle, dan selisih fase dengan mengombinasikan pembacaan kursor dan statistik.</p>
  <h4>Poin bahasan</h4><p>Rise time 10% hingga 90%; overshoot = (V_max - V_steady) / V_steady; efek noise terhadap pengukuran otomatis; pemanfaatan mode averaging vs peak-detect. (Horowitz &amp; Hill, 2015)</p>
  <h4>Definisi &amp; notasi</h4><p>Gunakan mode Peak-Detect (bukan Averaging) saat mencari glitch sempit; gunakan Averaging hanya untuk memperhalus sinyal periodik stabil yang ber-noise acak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan verifikasi silang antara nilai pengukuran otomatis dengan posisi kursor manual, terutama jika sinyal mengandung ringing pada bagian datar atas/bawah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pengukuran otomatis membaca V_max = 4,1 V pada sinyal logika 3,3 V (overshoot 24%). Dengan memperbesar sumbu waktu dan meletakkan kursor, terlihat overshoot berlangsung hanya 8 ns akibat tidak adanya resistor redaman seri. Latihan: Hitung persentase overshoot bila V_steady=3,3 V dan V_peak=3,96 V.</p>
  <h4>Batas Cakupan</h4><p>Analisis spektrum FFT mendalam pada osiloskop dibahas secukupnya sebagai pengenalan.</p>
  <h4>Keterkaitan</h4><p>Menjadi penunjang langsung pengukuran diagnostik bus pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengaktifkan mode Averaging 64× saat berburu glitch acak sehingga lonjakan masalah terhapus sempurna oleh proses perataan.</p>
  </details>
  <details>
  <summary><h3>F. Studi singkat: menangkap pulsa glitch reset tak terduga</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah studi singkat: menangkap pulsa glitch reset tak terduga dalam konteks Papan yang Hidup: ESP32, STM32, dan Prototipe Cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan kombinasi trigger Single-shot dan pemetaan dua kanal untuk menemukan penyebab papan restart sendiri.</p>
  <h4>Poin bahasan</h4><p>Pemasangan CH1 pada pin NRST/EN dan CH2 pada rail 3,3 V; pembacaan urutan mana yang jatuh terlebih dahulu (daya turun dulu vs sinyal reset eksternal). (Horowitz &amp; Hill, 2015)</p>
  <h4>Definisi &amp; notasi</h4><p>Jika 3,3 V turun lebih dulu dibanding NRST, akar masalah adalah brown-out catu daya; jika NRST turun saat 3,3 V datar, periksa interferensi eksternal atau watchdog.</p>
  <h4>Rumus &amp; prosedur</h4><p>Atur trigger falling edge CH1 di 2,5 V, mode Single, rentang horizontal 100 µs/div, lalu jalankan beban yang dicurigai memicu reset.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dua kanal menunjukkan NRST turun tajam ke 0 V sementara rail 3,3 V tetap rata di 3,31 V tepat saat relay di dekatnya berpindah; solusinya adalah kapasitor filter 100 nF pada pin NRST. Latihan: Interpretasikan kasus ketika kedua kanal turun bersamaan.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup analisis EMI frekuensi tinggi menggunakan spectrum analyzer.</p>
  <h4>Keterkaitan</h4><p>Penerapan nyata dari pengaturan trigger pada Bab 7D.</p>
  <h4>Kesalahan umum</h4><p>Mengamati hanya satu kanal reset tanpa membandingkannya terhadap stabilitas tegangan suplai secara bersamaan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Analisis Sinyal Digital dan Bus dengan Osiloskop</h2></summary>
<p><strong>Catatan:</strong> Bab ini menunjukkan cara mendiagnosis masalah fisik pada bus UART, I2C, dan SPI sebelum memeriksa kode perangkat lunak.</p>
  <details>
  <summary><h3>A. Menghitung nilai pull-up I2C dari rise time aktual</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menghitung nilai pull-up i2c dari rise time aktual dalam konteks Papan yang Hidup: ESP32, STM32, dan Prototipe Cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan osiloskop untuk memeriksa apakah tepi naik sinyal SDA/SCL terlalu lambat akibat resistor pull-up terlalu besar atau kapasitansi kabel tinggi.</p>
  <h4>Poin bahasan</h4><p>Resistor pull-up eksternal I2C; bentuk eksponensial pengisian kapasitor RC; ambang tegangan V_IL dan V_IH standar; kompromi daya vs kecepatan (100 kHz vs 400 kHz). (Horowitz &amp; Hill, 2015)</p>
  <h4>Definisi &amp; notasi</h4><p>t_r ≈ 0,8473 × R_p × C_bus (untuk rentang 0,3 V_DD ke 0,7 V_DD). Pada mode cepat 400 kHz, standar I2C mensyaratkan t_r ≤ 300 ns.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur t_r aktual pada SCL/SDA dengan kursor 30%-70%; jika berbentuk sirip hiu lambat melampaui 300 ns, turunkan nilai resistor pull-up (misal dari 10 kΩ ke 4,7 kΩ atau 2,2 kΩ) selama arus sink ≤ 3 mA.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kabel sensor 50 cm memiliki kapasitansi total C_bus ≈ 120 pF. Dengan pull-up internal MCU ~40 kΩ, t_r mencapai 4 µs sehingga komunikasi 400 kHz gagal total. Memasang pull-up eksternal 2,2 kΩ menurunkan t_r menjadi ~224 ns dan komunikasi lancar. Latihan: Hitung nilai R_p maksimum bila C_bus = 80 pF dan target t_r ≤ 300 ns.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan bingkai protokol I2C (ACK/NACK, alamat) berada di Buku 62.</p>
  <h4>Keterkaitan</h4><p>Menyelesaikan masalah fisik yang sering disalahartikan sebagai bug kode driver I2C.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan resistor pull-up internal MCU (~30-50 kΩ) untuk bus I2C 400 kHz dengan beberapa modul sensor paralel.</p>
  </details>
  <details>
  <summary><h3>B. Inspeksi overshoot, ringing, dan refleksi pada jalur SPI cepat</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah inspeksi overshoot, ringing, dan refleksi pada jalur spi cepat dalam konteks Papan yang Hidup: ESP32, STM32, dan Prototipe Cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendeteksi pantulan sinyal pada jalur clock SPI dan meredamnya dengan resistor terminasi seri sederhana.</p>
  <h4>Poin bahasan</h4><p>Kecepatan tepi sinyal (slew rate) lebih menentukan daripada frekuensi clock; resistor redaman seri (22 hingga 47 Ω) di dekat pin pengirim; pencegahan false clock double-triggering. (Ott, 2009; Horowitz &amp; Hill, 2015)</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan kritis: jika t_rise &lt; 2 × t_prop (waktu rambat jalur), jalur mulai berperilaku sebagai saluran transmisi dan rawan refleksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika layar menampilkan lonjakan di tepi naik/turun SCLK melebihi V_DD + 0,5 V atau kembali turun melewati ambang logika tengah (non-monotonic edge), sisipkan resistor seri 33 Ω tepat di dekat pin SCLK output MCU.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada SPI 16 MHz di kabel 15 cm, tepi naik 2 ns menimbulkan overshoot hingga 4,4 V dan pantulan sesaat yang dibaca slave sebagai dua pulsa clock. Resistor seri 33 Ω meredam pantulan dan data kembali valid 100%. Latihan: Jelaskan mengapa resistor seri ditempatkan di sisi pengirim, bukan di sisi penerima.</p>
  <h4>Batas Cakupan</h4><p>Pencocokan impedansi terkendali PCB 50 Ω diulas pada Buku 66.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kualitas fisik sinyal dengan pembacaan logic analyzer (Bab 9).</p>
  <h4>Kesalahan umum</h4><p>Menurunkan frekuensi clock SPI dari 16 MHz ke 1 MHz dengan asumsi masalah selesai, padahal rise time tepi tetap cepat sehingga double-triggering masih terjadi.</p>
  </details>
  <details>
  <summary><h3>C. Verifikasi aktual baud rate dan integritas framing UART</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah verifikasi aktual baud rate dan integritas framing uart dalam konteks Papan yang Hidup: ESP32, STM32, dan Prototipe Cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur lebar satu bit fisik di layar osiloskop untuk memastikan tidak ada penyimpangan clock atau kebalikan logika.</p>
  <h4>Poin bahasan</h4><p>Lebar bit T_bit = 1 / baud_rate; identifikasi start bit, data bits (LSB first), dan stop bit; batas toleransi ketidakcocokan baud (~2%). (Horowitz &amp; Hill, 2015; White, 2024)</p>
  <h4>Definisi &amp; notasi</h4><p>Contoh: Pada 115200 bps, lebar 1 bit ideal adalah T_bit = 8,68 µs; total 10 bit (1 start + 8 data + 1 stop) = 86,8 µs.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kirim karakter 'U' (0x55 = 0b01010101) berulang kali untuk menghasilkan gelombang kotak sempurna; ukur periode 2 bit lalu hitung 1 / (T_2bit / 2) guna membaca baud rate aktual.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Karakter 'U' pada sistem yang diduga 115200 bps ternyata menunjukkan lebar bit 9,25 µs (108108 bps, error 6,2%) karena PLL clock MCU belum sesuai kristal eksternal, menyebabkan karakter akhir bingkai korup. Latihan: Hitung lebar 1 bit ideal untuk 9600 bps dan 921600 bps.</p>
  <h4>Batas Cakupan</h4><p>Konfigurasi RS-485 diferensial dan Modbus RTU berada pada cakupan Buku 62 dan buku otomasi industri.</p>
  <h4>Keterkaitan</h4><p>Verifikasi perangkat keras sebelum menggunakan decoder serial logic analyzer.</p>
  <h4>Kesalahan umum</h4><p>Mengecek baris kode inisialisasi baud berjam-jam tanpa mengukur apakah clock sistem HSE/PLL berjalan pada frekuensi yang diasumsikan.</p>
  </details>
  <details>
  <summary><h3>D. Pemeriksaan dead-time PWM dan lonjakan switching driver motor</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah pemeriksaan dead-time pwm dan lonjakan switching driver motor dalam konteks Papan yang Hidup: ESP32, STM32, dan Prototipe Cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan dua kanal osiloskop untuk memastikan sakelar sisi atas dan sisi bawah inverter motor tidak pernah aktif bersamaan.</p>
  <h4>Poin bahasan</h4><p>Pengertian shoot-through; jeda aman dead-time antara PWM_H dan PWM_L; pengukuran ringing pada gate MOSFET; penggunaan probe diferensial atau kalkulasi Math CH1-CH2. (Horowitz &amp; Hill, 2015)</p>
  <h4>Definisi &amp; notasi</h4><p>Waktu jeda minimum: t_dead ≥ t_off_max(MOSFET) + margin keamanan (umumnya 200 ns hingga 1 µs tergantung spesifikasi driver).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pasang CH1 pada gate sisi bawah dan CH2 pada sinyal komplementer dengan pemicu rising edge; perbesar skala horizontal hingga nanodetikan untuk mengonfirmasi jeda kosong nyata sebelum perubahan status berikutnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Uji papan kontrol BLDC 24 V menemukan jeda dead-time hanya 40 ns, jauh di bawah waktu mati MOSFET 180 ns sehingga MOSFET panas berlebih. Memperbesar register dead-time timer ke 500 ns langsung menurunkan suhu drastis. Latihan: Jelaskan risiko mengukur gate high-side langsung dengan klip ground osiloskop.</p>
  <h4>Batas Cakupan</h4><p>Desain kontrol FOC matematis tidak diulang di buku ini.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan nilai langsung osiloskop pada aplikasi mekatronika Teknik Mesin.</p>
  <h4>Kesalahan umum</h4><p>Menyetel dead-time terlalu panjang hingga memicu distorsi gelombang torsi motor pada kecepatan rendah.</p>
  </details>
  <details>
  <summary><h3>E. Pengukuran noise catu daya dan transient drop saat aktuasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah pengukuran noise catu daya dan transient drop saat aktuasi dalam konteks Papan yang Hidup: ESP32, STM32, dan Prototipe Cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai seberapa bersih rail 3,3 V dan 5 V MCU ketika beban radio WiFi, relay, atau motor dinyalakan serentak.</p>
  <h4>Poin bahasan</h4><p>Pengaturan AC coupling pada osiloskop untuk melihat ripple milivolt di atas tegangan DC 3,3 V; pemasangan batas bandwidth 20 MHz pada kanal guna menyaring derau frekuensi radio eksternal. (Ott, 2009; Horowitz &amp; Hill, 2015)</p>
  <h4>Definisi &amp; notasi</h4><p>Ambang batas prototipe sehat: ripple steady-state ≤ 50 mVpp (≈ 1,5% dari 3,3 V) dan drop transien ≤ 150 mV (tetap jauh di atas ambang brown-out detector).</p>
  <h4>Rumus &amp; prosedur</h4><p>Posisikan pegas ground tepat di kaki kapasitor decoupling dekat pin VDD MCU, aktifkan AC coupling dan BW limit 20 MHz, lalu picu mode Single saat beban terbesar menyala.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ketika motor servo mulai bergerak, rail 3,3 V anjlok 450 mV selama 80 µs dan memicu reset MCU meski tegangan rata-rata multimeter tetap 3,3 V. Menambah kapasitor bulk 470 µF di rail motor dan memisahkan jalurnya menyelesaikan masalah. Latihan: Rancang prosedur ukur ripple saat ESP32 melakukan transmisi MQTT.</p>
  <h4>Batas Cakupan</h4><p>Mitigasi desain decoupling dan layout power plane permanen diuraikan pada Buku 66.</p>
  <h4>Keterkaitan</h4><p>Penutup pengujian analog sebelum beralih ke analisis digital murni dengan logic analyzer (Bab 9).</p>
  <h4>Kesalahan umum</h4><p>Meninggalkan kanal pada mode DC coupling saat ingin melihat ripple 20 mV sehingga skala vertikal tidak bisa diperbesar ke 20 mV/div.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Penggunaan Logic Analyzer untuk Protokol dan Timing</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas cara memanfaatkan logic analyzer untuk merekam banyak kanal digital serentak, mendekode protokol serial, dan memvalidasi pewaktuan firmware.</p>
  <details>
  <summary><h3>A. Kapan memakai logic analyzer dibanding osiloskop</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah kapan memakai logic analyzer dibanding osiloskop dalam konteks Papan yang Hidup: ESP32, STM32, dan Prototipe Cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami perbedaan mendasar representasi digital biner versus gelombang analog untuk memilih instrumen paling efisien.</p>
  <h4>Poin bahasan</h4><p>Jumlah kanal (8 hingga 16 kanal digital vs 2 hingga 4 kanal analog); kedalaman buffer memori panjang (rekaman detik hingga menit); batas tegangan ambang V_th tetap; ketiadaan tampilan overshoot/rise time. (White, 2024)</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan emas: gunakan osiloskop untuk memverifikasi kualitas fisik sinyal (voltase, ringing, noise); gunakan logic analyzer untuk memverifikasi logika, urutan protokol, dan durasi antar-event.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulailah dari osiloskop bila komunikasi belum pernah berjalan sama sekali; berpindah ke logic analyzer setelah bentuk gelombang bersih guna menangkap ribuan bingkai protokol sekaligus.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Merekam transaksi inisialisasi kartu SD selama 2 detik penuh berisi ratusan paket SPI jauh lebih praktis di logic analyzer dengan PulseView atau Saleae daripada di osiloskop 2 kanal. Latihan: Tentukan alat mana yang tepat untuk mendiagnosis (a) ringing clock, (b) urutan ACK I2C, dan (c) jeda antar-task RTOS.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup analisis jitter sub-nanodetik pada antarmuka HDMI/PCIe.</p>
  <h4>Keterkaitan</h4><p>Melengkapi kemampuan osiloskop dari Bab 7 dan Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mencoba mendiagnosis kesalahan pull-up I2C yang lambat hanya menggunakan logic analyzer yang selalu menggambar tepi vertikal sempurna.</p>
  </details>
  <details>
  <summary><h3>B. Sample rate, ambang tegangan, dan aliasing digital</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah sample rate, ambang tegangan, dan aliasing digital dalam konteks Papan yang Hidup: ESP32, STM32, dan Prototipe Cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengatur kecepatan pencuplikan logic analyzer dan tegangan ambang logika agar tidak kehilangan pulsa sempit.</p>
  <h4>Poin bahasan</h4><p>Aturan oversampling minimal 4× hingga 10× frekuensi sinyal digital tertinggi; perbedaan ambang logika TTL 5 V, CMOS 3,3 V, dan 1,8 V; gejala aliasing bila sample rate terlalu rendah. (White, 2024)</p>
  <h4>Definisi &amp; notasi</h4><p>Lebar pulsa minimum yang pasti tertangkap: t_min_capture = 1 / f_sample (disarankan f_sample ≥ 8 × f_clock_bus).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu sambungkan pin GND logic analyzer ke GND papan target terlebih dahulu, pilih ambang logika sesuai tegangan I/O (misal 3,3 V), dan tetapkan sample rate minimal 24 MS/s untuk bus SPI 2 hingga 4 MHz.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Merekam SPI 4 MHz dengan sample rate 4 MS/s menyebabkan beberapa pulsa clock hilang dan decoder membaca byte acak; menaikkannya ke 24 MS/s (6×) menghasilkan rekaman akurat. Latihan: Hitung sample rate minimum untuk menangkap pulsa toggle debug GPIO selebar 200 ns.</p>
  <h4>Batas Cakupan</h4><p>Logic analyzer berbasis USB murah (FX2 24 MS/s) terbatas untuk bus di bawah ~3 hingga 4 MHz.</p>
  <h4>Keterkaitan</h4><p>Menjadi syarat akurasi bagi decoder protokol pada Bab 9C.</p>
  <h4>Kesalahan umum</h4><p>Merekam sinyal logika 1,8 V memakai ambang logic analyzer 5 V sehingga seluruh garis tampak datar di logika 0.</p>
  </details>
  <details>
  <summary><h3>C. Dekode protokol UART, SPI, dan I2C menggunakan PulseView/Saleae</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah dekode protokol uart, spi, dan i2c menggunakan pulseview/saleae dalam konteks Papan yang Hidup: ESP32, STM32, dan Prototipe Cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonfigurasi parameter decoder perangkat lunak untuk membaca lalu lintas byte mentah secara manusiawi.</p>
  <h4>Poin bahasan</h4><p>Pengaturan UART (baud, bit data, parity, stop bit); SPI (CPOL/CPHA mode 0-3, urutan MSB/LSB, CS active-low); I2C (penanganan alamat 7-bit vs 8-bit). (White, 2024)</p>
  <h4>Definisi &amp; notasi</h4><p>Cek kesesuaian mode SPI: Mode 0 (CPOL=0, CPHA=0) paling umum; salah memilih CPHA menggeser semua data terbaca sebesar 1 bit.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tambahkan decoder tumpukan (stacked decoder) bila tersedia, seperti decoder sensor spesifik di atas I2C/SPI, untuk langsung melihat nama register dan nilai fisiknya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Rekaman bus I2C menunjukkan transaksi tulis ke 0x68 (alamat MPU-6050) mendapat NACK; pemeriksaan fisik membuktikan pin AD0 tertarik HIGH sehingga alamat sebenarnya 0x69. Latihan: Rekam dan dekode transaksi baca 6 byte berturut-turut dari sensor IMU.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup reverse engineering protokol biner tertutup yang rumit.</p>
  <h4>Keterkaitan</h4><p>Memperkuat verifikasi komunikasi antar-chip dari Buku 62.</p>
  <h4>Kesalahan umum</h4><p>Mengira alamat I2C 0xD0 dan 0x68 berbeda, padahal 0xD0 adalah bentuk 8-bit (sudah digeser kiri) dari alamat 7-bit 0x68.</p>
  </details>
  <details>
  <summary><h3>D. Teknik GPIO toggle untuk memprofil eksekusi ISR dan task RTOS</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah teknik gpio toggle untuk memprofil eksekusi isr dan task rtos dalam konteks Papan yang Hidup: ESP32, STM32, dan Prototipe Cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjadikan pin I/O kosong sebagai probe pewaktuan ber-overhead nanodetik untuk memantau perilaku nyata firmware.</p>
  <h4>Poin bahasan</h4><p>Pemasangan makro DBG_PIN_HIGH() di awal fungsi dan DBG_PIN_LOW() di akhir fungsi; pengukuran durasi eksekusi maksimum, periode, dan tumpang tindih ISR/task pada 8 kanal paralel. (White, 2024; Barry, 2016)</p>
  <h4>Definisi &amp; notasi</h4><p>Overhead satu instruksi penulisan register BSRR STM32 hanya beberapa siklus CPU (≈ 20 hingga 60 ns pada 100 MHz), jauh lebih kecil daripada printf().</p>
  <h4>Rumus &amp; prosedur</h4><p>Alokasikan 3 hingga 4 pin test point saat prototipe khusus untuk toggle diagnostik: pin 0 = ISR timer, pin 1 = task kontrol, pin 2 = task sensor, pin 3 = task komunikasi; rekam selama 10 detik beban penuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Diagram 4 kanal di logic analyzer langsung memperlihatkan task kontrol 1 kHz terlambat 400 µs setiap kali task komunikasi menulis ke Flash internal, sehingga mudah diperbaiki dengan mengatur ulang prioritas. Latihan: Hitung jitter periode jika lebar pulsa bervariasi antara 980 µs dan 1035 µs.</p>
  <h4>Batas Cakupan</h4><p>Pelacakan nama variabel atau isi queue membutuhkan debugger/trace SWO pada Bab 10D.</p>
  <h4>Keterkaitan</h4><p>Bekerja sinergis dengan pengukuran overhead DWT pada Buku 64 Bab 5C.</p>
  <h4>Kesalahan umum</h4><p>Memakai fungsi abstraksi lambat digitalWrite() untuk toggle pin profil pada MCU kecepatan tinggi.</p>
  </details>
  <details>
  <summary><h3>E. Otomatisasi inspeksi timing dan ekspor CSV rekaman</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah otomatisasi inspeksi timing dan ekspor csv rekaman dalam konteks Papan yang Hidup: ESP32, STM32, dan Prototipe Cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyimpan tangkapan bukti pengujian sebagai berkas CSV atau sesi proyek guna verifikasi sebelum dan sesudah optimasi kode.</p>
  <h4>Poin bahasan</h4><p>Ekspor data hasil dekode; skrip Python sederhana untuk menghitung histogram lebar pulsa atau mendeteksi paket gagal ACK; dokumentasi bukti uji regresi. (White, 2024)</p>
  <h4>Definisi &amp; notasi</h4><p>Metrik kunci ekspor: periode minimum, rata-rata, maksimum, standar deviasi (jitter), dan jumlah pelanggaran tenggat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Simpan berkas tangkapan referensi sebelum mengubah driver atau konfigurasi clock agar Anda dapat membandingkan selisih pewaktuan secara objektif setelah revisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ekspor 10.000 siklus pulse-width loop PID ke CSV lalu dianalisis dengan Python mengungkapkan 3 lonjakan langka 2,1 ms yang terlewat oleh pandangan mata di layar grafik. Latihan: Tulis aturan pengecekan sederhana untuk menghitung berapa kali pin NACK terdeteksi.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup integrasi otomatis server Continuous Integration perangkat keras (Buku 68).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan disiplin bukti terukur sebelum masuk ke debugging SWD/JTAG.</p>
  <h4>Kesalahan umum</h4><p>Mengambil keputusan optimasi hanya berdasarkan 1 detik tangkapan layar yang kebetulan terlihat rapi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Dasar Debugging Perangkat Keras: SWD dan JTAG</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan cara kerja antarmuka debug on-chip, koneksi probe, dan penggunaan breakpoint serta watchpoint secara efektif.</p>
  <details>
  <summary><h3>A. Perbedaan antarmuka JTAG (4-5 pin) dan SWD (2 pin)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah perbedaan antarmuka jtag (4-5 pin) dan swd (2 pin) dalam konteks Papan yang Hidup: ESP32, STM32, dan Prototipe Cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan arsitektur, jumlah pin, dan fitur antara standar klasik JTAG dan antarmuka ARM Serial Wire Debug.</p>
  <h4>Poin bahasan</h4><p>JTAG IEEE 1149.1 (TCK, TMS, TDI, TDO, opsional nTRST); SWD ARM CoreSight (SWDIO, SWCLK, opsional SWO untuk trace); penghematan pin GPIO pada MCU paket kecil; dukungan boundary scan. (Yiu, 2013; Noviello, 2025)</p>
  <h4>Definisi &amp; notasi</h4><p>SWD hanya membutuhkan 2 pin sinyal + GND + VREF (opsional NRST) namun mempertahankan akses penuh memori, register, dan breakpoint inti Cortex-M.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu sisakan header debug standar (misal 2×5 pin pitch 1,27 mm Cortex Debug atau header 1×4/1×5 baris tunggal) pada setiap prototipe maupun PCB produksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada paket MCU 32-pin STM32G0, memakai SWD menghemat 2 hingga 3 pin berharga dibanding JTAG sekaligus menyediakan kanal SWO (bila tersedia) untuk teks trace. Latihan: Gambarkan pinout dasar penghubung SWD 4-kabel dan jelaskan fungsi jalur VTref.</p>
  <h4>Batas Cakupan</h4><p>Fitur boundary scan JTAG penuh untuk pengujian sambungan solder PCB pabrik tidak dibahas di sini.</p>
  <h4>Keterkaitan</h4><p>Menjadi syarat mutlak sebelum praktik breakpoint pada Bab 10B.</p>
  <h4>Kesalahan umum</h4><p>Lupa menghubungkan jalur GND atau mengira jalur VREF berfungsi sebagai pemberi daya utama papan target.</p>
  </details>
  <details>
  <summary><h3>B. Hardware breakpoint vs software breakpoint dan watchpoint (DWT)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah hardware breakpoint vs software breakpoint dan watchpoint (dwt) dalam konteks Papan yang Hidup: ESP32, STM32, dan Prototipe Cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memanfaatkan unit debug internal Cortex-M (FPB dan DWT) secara tepat saat kode berjalan di memori Flash maupun SRAM.</p>
  <h4>Poin bahasan</h4><p>Flash Patch and Breakpoint (FPB, biasanya 6 hingga 8 breakpoint perangkat keras); keterbatasan software breakpoint BKPT di Flash; Data Watchpoint and Trace (DWT, umumnya 4 komparator) untuk melacak perubahan variabel. (Yiu, 2013)</p>
  <h4>Definisi &amp; notasi</h4><p>Jika sebuah variabel global berubah menjadi nilai misterius, pasang DWT watchpoint pada alamat memori tersebut alih-alih menebak puluhan breakpoint kode.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan hardware breakpoint saat men-debug kode di Flash; bila kehabisan slot breakpoint, hapus breakpoint lama yang tidak lagi dibutuhkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah variabel setpoint motor tiba-tiba menjadi nol acak. Memasang data watchpoint (write access) pada alamat variabel tersebut langsung menghentikan CPU tepat di baris fungsi komunikasi yang meluap (buffer overflow). Latihan: Bedakan jumlah breakpoint maksimum di Flash vs RAM pada Cortex-M4.</p>
  <h4>Batas Cakupan</h4><p>Konfigurasi debug register internal tingkat assembly tidak diulang di sini.</p>
  <h4>Keterkaitan</h4><p>Sangat efektif untuk melacak korupsi memori yang dibahas pada Buku 64 Bab 17C.</p>
  <h4>Kesalahan umum</h4><p>Memasang 15 breakpoint bersamaan di IDE pada Cortex-M4 lalu bingung mengapa debugger menolak memulai sesi.</p>
  </details>
  <details>
  <summary><h3>C. Bahaya menghentikan CPU (halting) pada sistem kendali motor</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah bahaya menghentikan cpu (halting) pada sistem kendali motor dalam konteks Papan yang Hidup: ESP32, STM32, dan Prototipe Cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali risiko keselamatan fisik ketika breakpoint menghentikan eksekusi kode sementara periferal PWM tetap aktif.</p>
  <h4>Poin bahasan</h4><p>Perilaku timer PWM saat inti CPU berhenti (freeze vs keep running); risiko arus berlebih/stall pada motor atau pemanas tetap menyala penuh; register DBGMCU_APB1_FZ/APB2_FZ pada STM32. (Noviello, 2025; White, 2024)</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan keselamatan: jangan pernah meletakkan halting breakpoint di dalam loop kontrol motor aktif berbeban berat tanpa mengaktifkan fitur peripheral freeze atau memutus daya aktuator.</p>
  <h4>Rumus &amp; prosedur</h4><p>Konfigurasikan bit DBG_TIMx_STOP pada register DBGMCU (dan selalu lakukan uji awal dengan catu motor dinonaktifkan atau berarus dibatasi) sebelum menggunakan breakpoint.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Memasang breakpoint di tengah rutin kontrol PID pemanas listrik saat duty cycle 100% membuat elemen pemanas tetap menyala terus selama insinyur membaca layar hingga memicu overheating. Latihan: Jelaskan alternatif non-halting debugging (SWO/RTT/toggle pin).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup sirkuit pemutus daya darurat (E-stop) perangkat keras terpisah.</p>
  <h4>Keterkaitan</h4><p>Menjaga keselamatan lab saat mendebug perangkat mekatronika nyata.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan PWM motor berdaya penuh aktif saat men-debug langkah demi langkah (single-stepping).</p>
  </details>
  <details>
  <summary><h3>D. Output logging tanpa menghentikan CPU: SWO dan SEGGER RTT</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah output logging tanpa menghentikan cpu: swo dan segger rtt dalam konteks Papan yang Hidup: ESP32, STM32, dan Prototipe Cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengganti printf() UART yang lambat dengan kanal logging debug berkecepatan tinggi melalui probe SWD.</p>
  <h4>Poin bahasan</h4><p>Serial Wire Output (SWO/ITM stimulus port); SEGGER Real-Time Transfer (RTT) berbasis ring buffer di SRAM; latensi jauh lebih rendah dari UART 115200 bps. (Noviello, 2025; Yiu, 2013)</p>
  <h4>Definisi &amp; notasi</h4><p>Pengiriman string melalui RTT hanya menyalin byte ke SRAM (beberapa mikrodetik) lalu dibaca probe di latar belakang tanpa memblokir CPU.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan RTT atau SWO pada prototipe berbasis STM32 atau RP2040 untuk memantau nilai sensor dan log event RTOS secara real-time tanpa mengorbankan pin UART.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mencetak satu baris status PID 40 karakter lewat UART 115200 bps memakan ~3,5 ms (mengganggu loop 1 ms); mengirim string yang sama ke buffer RTT SRAM hanya memakan ~8 µs (400× lebih cepat). Latihan: Sebutkan perbedaan kebutuhan pin antara SWO dan RTT.</p>
  <h4>Batas Cakupan</h4><p>Penerapan RTT memerlukan dukungan debugger yang kompatibel (seperti J-Link, CMSIS-DAP tertentu, atau OpenOCD).</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan debugging trace RTOS pada Buku 64 Bab 17B.</p>
  <h4>Kesalahan umum</h4><p>Mengira SWO selalu tersedia pada Cortex-M0/M0+ (padahal unit ITM/SWO umumnya hanya ada di Cortex-M3/M4/M7/M33).</p>
  </details>
  <details>
  <summary><h3>E. Inspeksi register periferal (SVD) dan call stack</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah inspeksi register periferal (svd) dan call stack dalam konteks Papan yang Hidup: ESP32, STM32, dan Prototipe Cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca berkas System View Description (SVD) di debugger untuk memverifikasi status bit register periferal secara akurat.</p>
  <h4>Poin bahasan</h4><p>Pemuatan berkas .svd vendor pada VS Code (Cortex-Debug) atau STM32CubeIDE; inspeksi bit flag error UART/I2C/SPI; pembacaan tumpukan panggilan (call stack) saat crash. (Noviello, 2025)</p>
  <h4>Definisi &amp; notasi</h4><p>Ketika periferal tampak diam, periksa berturut-turut: (1) clock enable bit (RCC), (2) mode pin/AF (GPIO), (3) flag error (ORE/FE/BERR), (4) nilai register kontrol utama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan menebak apakah kode konfigurasi benar-benar menulis ke register; buka tab Peripherals di debugger dan konfirmasikan langsung bit per bit di perangkat keras aktual.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bus I2C selalu timeout setelah beberapa detik. Membuka register I2C_SR1 di jendela SVD memperlihatkan bit BUSY terkunci 1 dan bit AF aktif, langsung mengarahkan penyelidikan ke prosedur bus-recovery. Latihan: Gunakan jendela SVD untuk memverifikasi prescaler timer PWM yang sedang berjalan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembuatan berkas SVD kustom untuk IP FPGA.</p>
  <h4>Keterkaitan</h4><p>Melengkapi alur troubleshooting driver perangkat keras.</p>
  <h4>Kesalahan umum</h4><p>Mengubah nilai register status lewat tampilan debugger saat sedang debugging tanpa menyadari operasi baca tersebut dapat menghapus flag interupsi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Manajemen Dependensi Pustaka dan Reproduksibilitas Build</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas cara mengelola pustaka pihak ketiga, pengendalian versi Git, dan pencegahan regresi build antar-mesin.</p>
  <details>
  <summary><h3>A. Penguncian versi pustaka (semantic versioning) dan risiko pembaruan liar</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah penguncian versi pustaka (semantic versioning) dan risiko pembaruan liar dalam konteks Papan yang Hidup: ESP32, STM32, dan Prototipe Cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan prinsip semantic versioning (Major.Minor.Patch) agar build prototipe tetap dapat direproduksi berbulan-bulan kemudian.</p>
  <h4>Poin bahasan</h4><p>Semantic Versioning (MAJOR.MINOR.PATCH); risiko breaking change pada versi mayor; bahaya menyimpan tautan 'latest'; berkas lockfile. (White, 2024)</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan penguncian aman: kunci tepat versi mayor dan minor, serta verifikasi changelog sebelum menaikkan versi patch pada proyek aktif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat versi pasti seluruh SDK (ESP-IDF, STM32Cube FW, Pico SDK) dan pustaka eksternal di dalam README atau berkas konfigurasi proyek (platformio.ini / idf_component.yml).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah tim menarik versi terbaru library JSON tanpa penguncian, yang ternyata mengubah nama fungsi deserialisasi sehingga seluruh node sensor gagal dikompilasi tepat sehari sebelum demo klien. Latihan: Rancang kebijakan penguncian versi untuk proyek dengan 5 pustaka eksternal.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas manajemen keamanan supply-chain SBOM industri penuh.</p>
  <h4>Keterkaitan</h4><p>Melengkapi konfigurasi PlatformIO pada Bab 4C.</p>
  <h4>Kesalahan umum</h4><p>Menginstal pustaka secara global di folder Documents/Arduino/libraries sehingga dua proyek berbeda saling menimpa versi pustaka.</p>
  </details>
  <details>
  <summary><h3>B. Strategi vendoring: Git submodule vs penyalinan langsung</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah strategi vendoring: git submodule vs penyalinan langsung dalam konteks Papan yang Hidup: ESP32, STM32, dan Prototipe Cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan cara menyertakan kode pustaka pihak ketiga agar seluruh anggota tim memperoleh kode yang persis sama.</p>
  <h4>Poin bahasan</h4><p>Git submodule (merujuk commit hash eksak); vendoring lokal di folder third_party/; paket manajer otomatis (ESP Component Manager, PlatformIO registry); pencatatan lisensi open-source. (White, 2024)</p>
  <h4>Definisi &amp; notasi</h4><p>Verifikasi integritas: setiap pustaka eksternal harus selalu diikat ke satu commit SHA atau versi bertanda tangan, bukan nama branch seperti main.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan seluruh kode yang di-vendor dipisahkan jelas dari kode buatan sendiri sehingga proses audit perubahan dan pembaruan tetap mudah dilakukan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menyimpan driver sensor IMU di dalam repositori melalui Git submodule terkunci menjamin komputer laboratorium baru yang meng-clone proyek dengan --recursive langsung bisa melakukan build tanpa internet registry berubah. Latihan: Bandingkan risiko submodule (repo hulu dihapus) dengan vendoring langsung.</p>
  <h4>Batas Cakupan</h4><p>Tinjauan hukum mendalam mengenai kompatibilitas lisensi GPL vs MIT berada di luar cakupan teknis ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat bagi pipeline build otomatis pada Buku 68.</p>
  <h4>Kesalahan umum</h4><p>Menyunting berkas pustaka di dalam folder build sementara (.pio/libdeps/) yang akan langsung terhapus saat proyek dibersihkan.</p>
  </details>
  <details>
  <summary><h3>C. Audit ukuran kode dan RAM memakai berkas map dan size</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah audit ukuran kode dan ram memakai berkas map dan size dalam konteks Papan yang Hidup: ESP32, STM32, dan Prototipe Cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca laporan ukuran memori (.text, .rodata, .data, .bss) untuk mendeteksi pustaka bengkak sejak tahap awal.</p>
  <h4>Poin bahasan</h4><p>Alat arm-none-eabi-size dan xtensa-esp32-elf-size; segmen .text (kode di Flash), .rodata (konstanta), .data (variabel awal di RAM+Flash), .bss (variabel nol di RAM); opsi linker -Wl,--print-memory-usage. (Noviello, 2025; White, 2024)</p>
  <h4>Definisi &amp; notasi</h4><p>Total Flash ≈ .text + .rodata + .data; Total RAM statis ≈ .data + .bss (+ stack/heap).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan pemeriksaan ukuran memori setelah menambahkan setiap pustaka baru; jika sebuah library sederhana memicu lonjakan 30 KB Flash, curigai tarikan fungsi printf float atau alokator tersembunyi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menambahkan satu panggilan log format float dengan newlib penuh menaikkan ukuran Flash sebesar 28 KB. Beralih ke newlib-nano atau fixed-point memangkas lonjakan tersebut ke 3 KB. Latihan: Hitung pemakaian Flash dan RAM statis dari contoh keluaran perintah size.</p>
  <h4>Batas Cakupan</h4><p>Optimasi flag linker link-time optimization (LTO) tingkat lanjut hanya disinggung ringkas.</p>
  <h4>Keterkaitan</h4><p>Terhubung erat dengan anggaran memori RTOS pada Buku 64 Bab 18C.</p>
  <h4>Kesalahan umum</h4><p>Baru memeriksa sisa Flash saat muncul error 'region FLASH overflowed' beberapa jam sebelum demonstrasi.</p>
  </details>
  <details>
  <summary><h3>D. Pengelolaan peringatan kompilator dan kualitas kode awal</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah pengelolaan peringatan kompilator dan kualitas kode awal dalam konteks Papan yang Hidup: ESP32, STM32, dan Prototipe Cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memanfaatkan pemeriksaan statis bawaan GCC sejak prototipe pertama untuk menangkap bug konversi tipe dan variabel tak terinisialisasi.</p>
  <h4>Poin bahasan</h4><p>Flag kompilator -Wall -Wextra -Wshadow -Wconversion; perbedaan optimasi -O0 (debug) vs -O2/-Og (uji performa/rilis); penghindaran undefined behavior. (White, 2024; Noviello, 2025)</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan kebersihan build: targetkan tepat 0 peringatan (warnings) pada seluruh kode buatan sendiri (bukan menyembunyikan peringatan dengan flag -w).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aktifkan -Og saat sesi debugging SWD agar kode tetap cepat namun langkah baris-per-baris di debugger tetap masuk akal dan variabel jarang dioptimasi hilang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Peringatan -Wshadow menangkap bug halus di mana variabel lokal counter di dalam blok if menutupi variabel global counter sehingga hasil perhitungan sensor selalu tertinggal. Latihan: Uji proyek contoh dengan mengaktifkan -Wall -Wextra.</p>
  <h4>Batas Cakupan</h4><p>Konfigurasi penuh analyzer statis seperti cppcheck atau clang-tidy diulas pada Buku 68.</p>
  <h4>Keterkaitan</h4><p>Menjadi standar disiplin sebelum transisi menuju prototipe produksi.</p>
  <h4>Kesalahan umum</h4><p>Membangun dan menguji sistem kontrol hanya pada mode -O0 sehingga ketika diubah ke -O2 untuk rilis muncul bug variabel lupa diberi volatile.</p>
  </details>
  <details>
  <summary><h3>E. Isolasi berkas konfigurasi sensitif dan kredensial lokal</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah isolasi berkas konfigurasi sensitif dan kredensial lokal dalam konteks Papan yang Hidup: ESP32, STM32, dan Prototipe Cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah kata sandi WiFi, kunci API, atau sertifikat prototipe masuk secara tidak sengaja ke repositori Git bersama.</p>
  <h4>Poin bahasan</h4><p>Berkas template secrets.h.example; penyertaan secrets.h di .gitignore; pembacaan kredensial dari NVS/partisi konfigurasi pada tahap lanjut. (Espressif Systems, 2026; White, 2024)</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip keamanan dasar: 0 kredensial mentah (plaintext) di dalam riwayat commit Git.</p>
  <h4>Rumus &amp; prosedur</h4><p>Buat berkas secrets.h.example berisi placeholder aman untuk di-commit, sementara setiap pengembang menyalinnya menjadi secrets.h lokal yang diabaikan Git.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Memisahkan SSID/password laboratorium ke berkas lokal mencegah kebocoran akses jaringan kantor saat kode prototipe dibagikan atau dipresentasikan secara terbuka. Latihan: Susun isi .gitignore yang tepat untuk proyek ESP-IDF dan PlatformIO.</p>
  <h4>Batas Cakupan</h4><p>Pengelolaan rotasi kunci kriptografi dan provisioning produksi dibahas pada Buku 67.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan repositori yang bersih sebelum masuk ke konektivitas jaringan.</p>
  <h4>Kesalahan umum</h4><p>Menghapus kata sandi hanya pada commit terbaru tanpa menyadari bahwa ia masih tersimpan permanen di riwayat commit Git lama.</p>
  </details>
  <details>
  <summary><h3>F. Penggunaan skrip build dan otomasi flashing sekali klik</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah penggunaan skrip build dan otomasi flashing sekali klik dalam konteks Papan yang Hidup: ESP32, STM32, dan Prototipe Cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyederhanakan alur kerja berulang dari kompilasi, flashing, hingga pembukaan monitor serial dalam satu perintah.</p>
  <h4>Poin bahasan</h4><p>Berkas Makefile atau skrip shell/Python tipis; pengurangan risiko kesalahan ketik argumen offset alamat atau port COM; konsistensi antar anggota tim. (White, 2024)</p>
  <h4>Definisi &amp; notasi</h4><p>Satu perintah standar proyek: contoh 'make flash-monitor' atau 'idf.py flash monitor'.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dokumentasikan perintah build dan flash utama di bagian paling atas README.md repositori agar anggota baru dapat menjalankan prototipe dalam 10 menit.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Membungkus perintah esptool panjang berisi tiga offset biner ke dalam satu skrip flash.sh memangkas kesalahan penulisan partisi hingga nol selama pengembangan. Latihan: Rancang skrip singkat yang memeriksa ukuran biner sebelum memulai proses flashing.</p>
  <h4>Batas Cakupan</h4><p>Pipeline CI/CD server jarak jauh dibahas tuntas pada Buku 68.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan efisiensi pemakaian alat CLI dari Bab 3C.</p>
  <h4>Kesalahan umum</h4><p>Menghafal perintah flashing kompleks berisi angka heksadesimal panjang di kepala tanpa menyimpannya ke berkas skrip.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Sensor, Aktuator, dan Integrasi Cepat di Meja Kerja</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas pola praktis menghubungkan sensor dan aktuator umum ke ESP32, STM32, dan RP2040 secara bertahap.</p>
  <details>
  <summary><h3>A. Pengujian terisolasi satu modul (bring-up bertahap)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah pengujian terisolasi satu modul (bring-up bertahap) dalam konteks Papan yang Hidup: ESP32, STM32, dan Prototipe Cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan urutan pengujian satu per satu agar kesalahan perangkat keras dan perangkat lunak cepat terlokalisasi.</p>
  <h4>Poin bahasan</h4><p>Prinsip 'divide and conquer'; uji blink LED dan clock; uji komunikasi serial; uji satu sensor tunggal; uji aktuator tanpa beban mekanik. (White, 2024)</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan isolasi: jangan pernah menambahkan modul kedua sebelum modul pertama teruji konsisten minimal 100 siklus baca/tulis valid.</p>
  <h4>Rumus &amp; prosedur</h4><p>Buat skrip uji kecil (smoke test) untuk tiap modul baru sebelum menggabungkannya ke proyek utama guna mencegah saling menyalahkan antara driver dan rangkaian.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat merakit prototipe robot pemilah, tim lebih dulu menguji pembacaan I2C IMU di papan kosong, kemudian memverifikasi encoder motor tanpa mengaktifkan daya motor, baru akhirnya menutup loop PID. Latihan: Susun urutan bring-up 5 tahap untuk sistem hidroponik otomatis.</p>
  <h4>Batas Cakupan</h4><p>Pengujian integrasi perangkat lunak otomatis diulas di Buku 68.</p>
  <h4>Keterkaitan</h4><p>Menerapkan disiplin lab dari Bab 5 dan Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Merakit seluruh 8 modul sensor dan aktuator sekaligus di breadboard lalu langsung menyalakan catu daya untuk pertama kalinya.</p>
  </details>
  <details>
  <summary><h3>B. Verifikasi alamat I2C dan pemindaian bus (I2C scanner)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah verifikasi alamat i2c dan pemindaian bus (i2c scanner) dalam konteks Papan yang Hidup: ESP32, STM32, dan Prototipe Cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan skrip pemindai bus I2C sederhana sebagai alat diagnosis cepat keberadaan sensor dan kesehatan jalur.</p>
  <h4>Poin bahasan</h4><p>Rentang alamat 7-bit valid (0x08 hingga 0x77); interpretasi ACK/NACK; deteksi bus macet (SDA tertahan LOW); pengujian variasi tegangan VCC. (White, 2024; Noviello, 2025)</p>
  <h4>Definisi &amp; notasi</h4><p>Jika scanner mengembalikan 0 perangkat, cek pull-up, VCC, GND, dan kebalikan SDA/SCL; jika mengembalikan seluruh alamat 0x08-0x77, SDA kemungkinan besar hubung singkat ke GND.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan I2C scanner setiap kali memasang sensor baru atau mengganti panjang kabel untuk memastikan alamat perangkat cocok dengan header driver.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Driver BME280 gagal menginisialisasi karena mengasumsikan alamat 0x76, sementara scanner mendeteksi perangkat merespons di 0x77. Latihan: Jelaskan gejala di scanner apabila jalur SCL terputus saat SDA tetap terpasang pull-up.</p>
  <h4>Batas Cakupan</h4><p>Prosedur pemulihan bus I2C 9-pulsa tingkat driver dibahas singkat di Buku 64 Bab 9D dan Buku 62.</p>
  <h4>Keterkaitan</h4><p>Menghemat waktu debugging sebelum mengeluarkan logic analyzer (Bab 9).</p>
  <h4>Kesalahan umum</h4><p>Lupa bahwa alamat I2C pada beberapa papan breakout berubah berdasarkan jumper solder SDO/AD0.</p>
  </details>
  <details>
  <summary><h3>C. Kalibrasi cepat sensor analog dan efek impedansi sumber</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah kalibrasi cepat sensor analog dan efek impedansi sumber dalam konteks Papan yang Hidup: ESP32, STM32, dan Prototipe Cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Meningkatkan kestabilan pembacaan ADC internal ESP32/STM32/RP2040 dengan memperhatikan waktu sampling dan referensi tegangan.</p>
  <h4>Poin bahasan</h4><p>Non-linieritas ADC ESP32 di ujung rentang; impedansi sumber maksimum; waktu sampling S&amp;H; pemakaian rata-rata bergerak dan kapasitor filter kecil di pin ADC. (Espressif Systems, 2026; Noviello, 2025)</p>
  <h4>Definisi &amp; notasi</h4><p>Tegangan terukur: V_adc = (raw / (2^N - 1)) × V_ref; tambah kapasitor 10 nF hingga 100 nF ke GND di dekat pin ADC untuk membantu mengisi kapasitor internal S&amp;H.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hindari membaca sensor analog berimpedansi tinggi (&gt; 10 kΩ) tanpa buffer op-amp atau memperpanjang waktu sampling ADC; gunakan kurva kalibrasi dua titik atau referensi internal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pembacaan pembagi tegangan baterai 100 kΩ/100 kΩ pada STM32 meleset 8% akibat waktu sampling default terlalu pendek. Memasang kapasitor 100 nF dan menaikkan sampling time ke 480 siklus memulihkan akurasi di bawah 1%. Latihan: Hitung kesalahan pembacaan bila V_ref aktual 3,22 V bukan 3,30 V.</p>
  <h4>Batas Cakupan</h4><p>Desain filter anti-aliasing orde tinggi dibahas dalam buku pengolahan sinyal terkait.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan penggunaan periferal ADC dari Buku 61.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan fungsi analogRead() standar dengan asumsi tegangan referensi papan tepat 3,300 V padahal regulator USB memiliki toleransi ±3%.</p>
  </details>
  <details>
  <summary><h3>D. Penggerak relay, solenoida, dan motor DC secara aman</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah penggerak relay, solenoida, dan motor dc secara aman dalam konteks Papan yang Hidup: ESP32, STM32, dan Prototipe Cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan beban daya menengah melalui modul MOSFET atau H-bridge terisolasi tanpa membahayakan pin MCU.</p>
  <h4>Poin bahasan</h4><p>Logic-level MOSFET (V_GS(th) rendah); resistor pull-down gate 10 kΩ agar aktuator mati saat MCU reset; pembatasan arus driver L298N/TB6612/DRV8833. (Horowitz &amp; Hill, 2015)</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat aman saat boot: selama pin MCU dalam kondisi Hi-Z (reset/bootloader), resistor pull-down memastikan gerbang MOSFET tetap di 0 V.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji sinyal kendali motor terlebih dahulu memakai LED indikator kecil di keluaran pin MCU sebelum menghubungkan catu daya 12 V atau 24 V ke papan driver.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah pintu solenoida sempat mengklik membuka setiap kali ESP32 reset karena pin kendali mengambang sementara saat bootloader berjalan. Memasang pull-down 10 kΩ di gate MOSFET menghilangkan klik tersebut. Latihan: Pilih antara TB6612FNG dan L298N untuk robot baterai 7,4 V.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan panas heatsink daya besar dan motor AC dibahas pada rumpun penggerak industri.</p>
  <h4>Keterkaitan</h4><p>Melengkapi praktik isolasi daya dari Bab 5D.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan MOSFET standar V_GS = 10 V (seperti IRF540) langsung dari pin logika 3,3 V sehingga MOSFET hanya terbuka setengah dan menjadi sangat panas.</p>
  </details>
  <details>
  <summary><h3>E. Integrasi layar OLED/TFT untuk diagnostik lokal mandiri</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah integrasi layar oled/tft untuk diagnostik lokal mandiri dalam konteks Papan yang Hidup: ESP32, STM32, dan Prototipe Cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memanfaatkan layar kecil I2C/SPI sebagai papan instrumen lokal saat prototipe diuji jauh dari komputer.</p>
  <h4>Poin bahasan</h4><p>Layar OLED SSD1306 (I2C) vs TFT ST7789 (SPI); beban CPU dan bandwidth pembaruan layar; pembaruan diferensial agar tidak mengganggu loop waktu nyata. (White, 2024)</p>
  <h4>Definisi &amp; notasi</h4><p>Waktu transfer penuh layar OLED 128×64 (1024 byte) lewat I2C 400 kHz ≈ 23 ms; pada 100 kHz mencapai ≈ 92 ms.</p>
  <h4>Rumus &amp; prosedur</h4><p>Batasi frekuensi pembaruan layar diagnostik ke 2 hingga 5 Hz dan letakkan kode tampilan pada task prioritas rendah agar tidak menyita siklus kendali utama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Memperbarui layar OLED penuh di dalam loop kontrol motor 100 Hz menyebabkan laju kontrol anjlok ke 30 Hz. Memisahkan layar ke laju 4 Hz memulihkan kontrol ke 100 Hz. Latihan: Hitung waktu transfer frame buffer TFT 240×240 RGB565 pada SPI 20 MHz.</p>
  <h4>Batas Cakupan</h4><p>Pengembangan antarmuka grafis LVGL penuh berada di luar cakupan bab ini.</p>
  <h4>Keterkaitan</h4><p>Menyediakan visibilitas status untuk pengujian lapangan (Bab 18).</p>
  <h4>Kesalahan umum</h4><p>Menyalin ratusan piksel gambar melalui bus I2C yang sama dengan sensor IMU kritis sehingga mengganggu pembacaan gerak.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Manajemen Daya dan Pengujian Baterai pada Prototipe</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas cara menguji catu baterai Li-ion/Li-Po, memodifikasi papan DevKit untuk arus tidur rendah, dan memperkirakan masa pakai prototipe.</p>
  <details>
  <summary><h3>A. Pengukuran konsumsi arus tiap mode kerja papan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah pengukuran konsumsi arus tiap mode kerja papan dalam konteks Papan yang Hidup: ESP32, STM32, dan Prototipe Cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memecah anggaran arus prototipe menjadi komponen tidur, aktif komputasi, baca sensor, dan transmisi nirkabel.</p>
  <h4>Poin bahasan</h4><p>Arus mode aktif, Light Sleep, Deep Sleep, dan Shutdown; identifikasi arus bocor lewat pin pull-up atau LED indikator; pencatatan durasi masing-masing fase. (Espressif Systems, 2026; Noviello, 2025)</p>
  <h4>Definisi &amp; notasi</h4><p>I_avg = (Σ I_k × t_k) / (Σ t_k), dengan total periode siklus T = Σ t_k.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan pengukuran bertingkat: ukur arus papan kosong terlebih dahulu, lalu tambahkan satu sensor per langkah guna mengetahui modul mana yang menarik arus tidur berlebih.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Papan STM32L4 tidur menarik 3 µA, namun setelah sensor suhu dan modul GPS dihubungkan arus melonjak menjadi 25 mA karena GPS tetap aktif tanpa pin enable dimatikan. Latihan: Hitung pengurangan arus rata-rata bila modul GPS hanya dinyalakan 10 detik tiap 5 menit.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan termal sel baterai dan pengisian cepat USB-C PD dibahas pada Buku 66.</p>
  <h4>Keterkaitan</h4><p>Menguatkan verifikasi daya dari Bab 2B dan Buku 64 Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Meninggalkan kabel programmer ST-LINK tetap terhubung ke papan target saat mengukur arus tidur sehingga arus bocor melewati pin SWD.</p>
  </details>
  <details>
  <summary><h3>B. Modifikasi sementara papan DevKit untuk uji low-power</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah modifikasi sementara papan devkit untuk uji low-power dalam konteks Papan yang Hidup: ESP32, STM32, dan Prototipe Cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memisahkan jumper pengukuran daya (JP/IDD) atau memutus LED power agar hasil uji baterai prototipe lebih realistis.</p>
  <h4>Poin bahasan</h4><p>Jumper ukur arus IDD pada Nucleo; pemutusan jalur LED indikator power; pelepasan regulator LDO bawaan saat memberi daya 3,3 V langsung dari bench supply. (Noviello, 2025; White, 2024)</p>
  <h4>Definisi &amp; notasi</h4><p>Tegangan masuk aman langsung ke pin 3,3 V: hanya boleh dilakukan bila regulator lokal sudah dilepas atau dirancang aman terhadap arus balik (back-powering).</p>
  <h4>Rumus &amp; prosedur</h4><p>Beri label peringatan jelas pada papan DevKit yang telah dimodifikasi agar tidak ada anggota tim yang menyambung USB 5 V dan daya eksternal 3,3 V secara bersamaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Membuka jumper JP6 (IDD) pada Nucleo-L476RG dan menyambungkan amperemeter langsung memangkas pengaruh chip ST-LINK dan menurunkan pembacaan arus Stop mode ke beberapa mikroampere. Latihan: Periksa skema papan Anda untuk menemukan jumper pengukuran arus.</p>
  <h4>Batas Cakupan</h4><p>Desain PCB hemat daya final dilakukan pada Buku 66.</p>
  <h4>Keterkaitan</h4><p>Memvalidasi angka daya sebelum masuk ke tahap produksi.</p>
  <h4>Kesalahan umum</h4><p>Menyambung sumber 3,3 V langsung ke pin VCC sambil tetap menyolok kabel USB tanpa memutus jumper daya.</p>
  </details>
  <details>
  <summary><h3>C. Keamanan dasar pengujian baterai Li-Po dan modul charger</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah keamanan dasar pengujian baterai li-po dan modul charger dalam konteks Papan yang Hidup: ESP32, STM32, dan Prototipe Cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengoperasikan baterai litium secara aman di bangku kerja menggunakan papan proteksi dan modul pengisian arus terkendali.</p>
  <h4>Poin bahasan</h4><p>Tegangan nominal 3,7 V, penuh 4,2 V, batas aman potong bawah 3,0 V; peran IC proteksi (DW01/FS8205); modul charger TP4056; pencegahan pengisian berlebih atau hubung singkat. (Horowitz &amp; Hill, 2015)</p>
  <h4>Definisi &amp; notasi</h4><p>Kapasitas efektif desain: C_eff = 0,8 × C_nominal (margin derating 20% untuk penuaan dan suhu).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan pernah meninggalkan baterai Li-Po tanpa proteksi (unprotected cell) tersambung ke breadboard; selalu gunakan baterai dengan PCB proteksi bawaan (PCM) dan arus pengisian ≤ 0,5 C hingga 1 C.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Baterai Li-Po 1000 mAh diisi dengan modul TP4056 default (R_prog = 1,2 kΩ → 1000 mA = 1 C). Untuk baterai kecil 250 mAh, resistor wajib diganti ke 5 kΩ agar arus turun ke ~240 mA. Latihan: Hitung nilai R_prog untuk arus pengisian aman 500 mA.</p>
  <h4>Batas Cakupan</h4><p>Rancangan BMS multi-sel seri untuk kendaraan listrik berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Standar keselamatan bangku kerja bagi perangkat IoT portabel.</p>
  <h4>Kesalahan umum</h4><p>Mengisi baterai Li-Po 200 mAh langsung dengan TP4056 standar 1 A sehingga baterai membengkak dan berisiko terbakar.</p>
  </details>
  <details>
  <summary><h3>D. Estimasi umur baterai dan pemantauan tegangan sel</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah estimasi umur baterai dan pemantauan tegangan sel dalam konteks Papan yang Hidup: ESP32, STM32, dan Prototipe Cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperkirakan durasi operasi lapangan dan merancang pembacaan tegangan baterai yang hemat daya memakai MOSFET pemutus pembagi tegangan.</p>
  <h4>Poin bahasan</h4><p>Rumus umur pakai dasar T_life = C_eff / I_avg; kehilangan arus konstan melalui pembagi tegangan ADC permanen; sakelar high-side/low-side untuk pembacaan periodik. (White, 2024)</p>
  <h4>Definisi &amp; notasi</h4><p>Arus bocor pembagi tegangan 10 kΩ + 10 kΩ pada 4,2 V adalah 210 µA (lebih besar 10× dari arus tidur MCU modern!).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan resistor bernilai tinggi (100 kΩ hingga 470 kΩ) dengan kapasitor 100 nF paralel pada pin ADC, atau putus jalur pembagi tegangan dengan MOSFET saat tidak sedang diukur.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Node dengan arus tidur 20 µA akan kehilangan lebih dari 90% umur baterai jika diberi pembagi tegangan permanen 20 kΩ (210 µA). Menaikkan nilai menjadi 1 MΩ + 1 MΩ dengan kapasitor 100 nF memangkas kebocoran menjadi 2,1 µA. Latihan: Hitung umur baterai 2000 mAh dengan I_avg = 150 µA dan derating 80%.</p>
  <h4>Batas Cakupan</h4><p>Model kurva pelepasan non-linier LiFePO4 atau baterai primer Li-SOCl2 hanya disinggung singkat.</p>
  <h4>Keterkaitan</h4><p>Melengkapi evaluasi daya prototipe sebelum migrasi PCB pada Buku 66.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan tegangan baterai 4,2 V langsung ke pin ADC ESP32 atau STM32 3,3 V tanpa pembagi tegangan.</p>
  </details>
  <details>
  <summary><h3>E. Pengaruh suhu dan drop internal baterai saat beban puncak</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah pengaruh suhu dan drop internal baterai saat beban puncak dalam konteks Papan yang Hidup: ESP32, STM32, dan Prototipe Cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengantisipasi penurunan kapasitas dan lonjakan jatuh tegangan internal (ESR) ketika baterai menua atau beroperasi di luar ruangan.</p>
  <h4>Poin bahasan</h4><p>Resistansi internal baterai (R_int); penurunan tegangan V_term = V_ocv - (I_peak × R_int); kebutuhan kapasitor reservoir lokal saat transmisi radio. (Horowitz &amp; Hill, 2015; Espressif Systems, 2026)</p>
  <h4>Definisi &amp; notasi</h4><p>Jika V_ocv = 3,5 V, I_peak = 0,4 A, dan R_int = 0,5 Ω, maka V_term anjlok menjadi 3,3 V sebelum melewati regulator LDO (dropout).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji prototipe pada kondisi baterai hampir kosong (sekitar 3,4 V) dengan menyalakan transmisi nirkabel atau motor untuk memastikan tidak terjadi reset berulang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Node sensor bekerja sempurna saat baterai penuh 4,2 V, tetapi mulai terus reboot ketika baterai turun ke 3,55 V akibat gabungan drop ESR dan dropout LDO 0,3 V. Menambah kapasitor tantalum/elektrolit 220 µF dan memilih LDO low-dropout mengatasi masalah. Latihan: Hitung V_dropout maksimum LDO yang dibutuhkan untuk input 3,4 V ke 3,3 V.</p>
  <h4>Batas Cakupan</h4><p>Karakterisasi elektrokimia sel pada suhu di bawah nol derajat berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan spesifikasi catu daya untuk Buku 66.</p>
  <h4>Kesalahan umum</h4><p>Menguji kehandalan baterai hanya menggunakan catu daya bangku kerja yang memiliki resistansi internal mendekati nol.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Strategi Pinout, Shield, dan Prototipe Modular</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas cara mengatur konektor antarpapan, dokumentasi peta pin, dan pembuatan papan ekspansi sementara (protoboard/perfboard).</p>
  <details>
  <summary><h3>A. Dokumentasi tabel pinout tunggal (single source of truth)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah dokumentasi tabel pinout tunggal (single source of truth) dalam konteks Papan yang Hidup: ESP32, STM32, dan Prototipe Cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjaga kesinkronan antara pengkabelan fisik, berkas header pin_map.h, dan konfigurasi CubeMX/menuconfig.</p>
  <h4>Poin bahasan</h4><p>Pemetaan fungsi, arah, pull-up/down, level tegangan, dan konflik pin; penyimpanan tabel pinout dalam CSV atau Markdown di repositori Git. (White, 2024)</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap perubahan satu sambungan fisik di meja wajib diikuti pembaruan header pin_map.h pada commit yang sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tandai pin cadangan (spare) dan pin terlarang (boot/SWD/Flash) secara tegas di tabel agar tidak terpakai tanpa sengaja saat menambah sensor baru.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menyatukan seluruh definisi pin dalam board_pinout.h memungkinkan tim mengganti koneksi encoder dari PA0/PA1 ke PB6/PB7 hanya dengan mengubah dua baris konstanta tanpa menyunting kode driver. Latihan: Buat tabel pinout 6 kolom untuk proyek robot mobile.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembuatan simbol skematik KiCad (materi Buku 66).</p>
  <h4>Keterkaitan</h4><p>Mengurangi kesalahan fisik pada prototipe kompleks.</p>
  <h4>Kesalahan umum</h4><p>Menyebarkan angka nomor pin mentah (magic numbers) langsung di puluhan pemanggilan fungsi driver.</p>
  </details>
  <details>
  <summary><h3>B. Membuat papan antarmuka perfboard (proto-shield) yang andal</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah membuat papan antarmuka perfboard (proto-shield) yang andal dalam konteks Papan yang Hidup: ESP32, STM32, dan Prototipe Cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menaikkan keandalan prototipe dari breadboard yang mudah goyang menjadi rakitan solder permanen di perfboard untuk uji lapangan awal.</p>
  <h4>Poin bahasan</h4><p>Penggunaan female pin header untuk memudahkan pelepasan papan DevKit; jalur daya kawat timah tebal; penempatan konektor berlabel polaritas (JST/KF301); uji kontinuitas sesudah solder. (White, 2024)</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan mekanis: amankan kabel eksternal dengan pengikat (strain relief) agar tarikan tidak mematahkan pad tembaga perfboard.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan perfboard berlubang tembaga dua sisi (plated through-hole) dan soket header agar papan ESP32/Nucleo dapat dilepas untuk dipakai ulang bila perlu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Prototipe pengumpul data getaran yang sebelumnya gagal karena kabel breadboard lepas akibat getaran mesin berhasil berjalan stabil 30 hari setelah dipindah ke perfboard tersolder. Latihan: Susun daftar periksa pengujian setelah menyolder satu papan perfboard.</p>
  <h4>Batas Cakupan</h4><p>Proses fabrikasi PCB komersial dan DFM dibahas penuh pada Buku 66.</p>
  <h4>Keterkaitan</h4><p>Menjembatani prototipe meja kerja menuju transisi PCB produksi pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menyolder langsung modul mahal atau papan DevKit secara permanen ke perfboard tanpa soket header.</p>
  </details>
  <details>
  <summary><h3>C. Penggunaan konektor terkunci (keyed connector) dan anti-terbalik</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah penggunaan konektor terkunci (keyed connector) dan anti-terbalik dalam konteks Papan yang Hidup: ESP32, STM32, dan Prototipe Cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah kerusakan fatal akibat salah pasang kabel saat prototipe dirakit ulang atau diuji oleh orang lain.</p>
  <h4>Poin bahasan</h4><p>Konektor JST-XH/PH, Molex KK, terminal blok bersekrup dengan label jelas; penandaan pin 1; pemisahan jumlah pin untuk jalur tegangan berbeda. (White, 2024)</p>
  <h4>Definisi &amp; notasi</h4><p>Kaidah anti-salah: gunakan jumlah pin atau jenis konektor berbeda antara catu daya 12 V, jalur motor, dan sinyal sensor 3,3 V.</p>
  <h4>Rumus &amp; prosedur</h4><p>Berikan label singkat pada kabel maupun papan (misal 'I2C 3V3', 'PWR 12V') menggunakan selotip kertas atau label cetak tahan panas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Proyek memakai JST-XH 4-pin untuk bus I2C 3,3 V dan JST-XH 3-pin untuk keluaran servo 5 V, sehingga tidak mungkin tertukar saat perakitan di lapangan. Latihan: Identifikasi 3 risiko salah colok pada kotak kendali dengan 4 kabel keluar.</p>
  <h4>Batas Cakupan</h4><p>Pemilihan konektor IP67 industri tahan air dibahas pada Buku 66.</p>
  <h4>Keterkaitan</h4><p>Melengkapi praktik keselamatan perangkat keras dari Bab 5 dan Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Memakai konektor pin header tunggal telanjang (unkeyed DuPont) untuk kabel daya 12 V yang keluar dari kotak.</p>
  </details>
  <details>
  <summary><h3>D. Perlindungan sinyal sementara pada uji di luar ruangan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah perlindungan sinyal sementara pada uji di luar ruangan dalam konteks Papan yang Hidup: ESP32, STM32, dan Prototipe Cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menambahkan proteksi dasar seperti resistor seri dan filter RC sederhana saat prototipe sementara menghadapi kabel panjang.</p>
  <h4>Poin bahasan</h4><p>Resistor pembatas arus pada input digital eksternal; kapasitor filter debounce perangkat keras 100 nF; dioda zener atau TVS sederhana untuk uji gangguan. (Ott, 2009; Horowitz &amp; Hill, 2015)</p>
  <h4>Definisi &amp; notasi</h4><p>Konstanta waktu filter RC debounce: τ = R × C (contoh: 10 kΩ × 100 nF = 1 ms).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pasang resistor seri 1 kΩ hingga 4,7 kΩ di antara tombol atau limit switch panjang dan pin GPIO MCU guna melindungi dari lonjakan elektrostatik ringan saat pengujian bengkel.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kabel limit switch 2 meter di dekat motor CNC memicu interupsi palsu terus-menerus. Menambahkan pull-up kuat 2,2 kΩ, resistor seri 1 kΩ, dan kapasitor 100 nF ke GND menghilangkan pemicu palsu. Latihan: Hitung τ filter RC jika R=4,7 kΩ dan C=220 nF.</p>
  <h4>Batas Cakupan</h4><p>Desain proteksi ESD IEC 61000-4-2 terstandar diulas pada Buku 66.</p>
  <h4>Keterkaitan</h4><p>Menjaga keandalan uji prototipe sebelum masuk ke desain PCB produksi.</p>
  <h4>Kesalahan umum</h4><p>Menarik kabel sensor tanpa pelindung langsung ke pin interupsi sensitif MCU tanpa pull-up eksternal kuat.</p>
  </details>
  <details>
  <summary><h3>E. Pengemasan sementara (enclosure 3D print/box) dan manajemen panas</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah pengemasan sementara (enclosure 3d print/box) dan manajemen panas dalam konteks Papan yang Hidup: ESP32, STM32, dan Prototipe Cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperhatikan sirkulasi udara, posisi antena WiFi, dan titik panas komponen saat prototipe dimasukkan ke kotak uji.</p>
  <h4>Poin bahasan</h4><p>Area bebas logam (keep-out) di sekitar antena PCB ESP32; ventilasi regulator LDO dan driver motor; pemantauan suhu puncak dengan termometer IR atau termokopel. (Espressif Systems, 2026; White, 2024)</p>
  <h4>Definisi &amp; notasi</h4><p>Batas nyaman kotak tertutup: pastikan suhu permukaan komponen utama tetap jauh di bawah batas rating maksimum (umumnya ≤ 70 hingga 85 °C pada uji suhu ruang).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan menempelkan papan ESP32 ke dinding kotak logam atau menaruh baterai Li-Po tepat di depan antena PCB karena akan melemahkan sinyal nirkabel secara drastis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jarak jangkau WiFi ESP32 turun dari 40 meter menjadi 6 meter setelah dimasukkan ke kotak kontrol aluminium tanpa antena eksternal. Memakai kotak ABS/3D print PLA atau konektor antena U.FL memulihkan jangkauan penuh. Latihan: Identifikasi 3 titik panas utama di dalam kotak kendali prototipe.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan termal CFD dan heatsink industri berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan uji coba lingkungan nyata pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menutup rapat driver motor tanpa celah udara lalu membiarkan pengujian beban penuh selama berjam-jam.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Komunikasi Cepat Antar-Papan dan Host PC</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas integrasi serial diagnostik, antarmuka CLI interaktif, dan pencatatan data otomatis dari papan pengembangan ke komputer.</p>
  <details>
  <summary><h3>A. Membangun konsol perintah CLI ringan lewat UART/USB</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah membangun konsol perintah cli ringan lewat uart/usb dalam konteks Papan yang Hidup: ESP32, STM32, dan Prototipe Cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuat menu perintah teks sederhana agar parameter kontrol dapat diuji dan diubah tanpa melakukan flash ulang berkali-kali.</p>
  <h4>Poin bahasan</h4><p>Parsing baris perintah sederhana (misal 'set kp 1.5', 'status', 'reset'); pemisahan karakter akhir \r\n; non-blocking ring buffer RX. (White, 2024)</p>
  <h4>Definisi &amp; notasi</h4><p>Struktur tabel perintah: {nama_perintah, fungsi_handler, teks_bantuan} untuk memudahkan penambahan fitur uji baru.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sediakan perintah diagnostik standar di setiap prototipe: 'help', 'ver' (versi git commit), 'stat' (uptime, free heap, error count), dan perintah uji manual tiap aktuator.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat men-tuning gain PID lengan robot, insinyur dapat mengetik 'pid 2.4 0.1 0.05' langsung di terminal dan melihat responsnya dalam hitungan detik alih-alih menunggu kompilasi 30 detik per angka. Latihan: Rancang 4 perintah CLI untuk menguji sistem kipas PWM.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup enkripsi autentikasi konsol produksi.</p>
  <h4>Keterkaitan</h4><p>Meningkatkan kecepatan eksperimen pada Bab 15 dan pengujian lapangan.</p>
  <h4>Kesalahan umum</h4><p>Memanggil fungsi pembacaan konsol yang memblokir (blocking) di dalam loop kendali utama sehingga motor berhenti saat menunggu tombol Enter.</p>
  </details>
  <details>
  <summary><h3>B. Pencatatan data telemetri CSV dan plot waktu nyata di PC</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah pencatatan data telemetri csv dan plot waktu nyata di pc dalam konteks Papan yang Hidup: ESP32, STM32, dan Prototipe Cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengalirkan data pengukuran dari papan ke skrip Python (pyserial) atau Serial Plotter untuk visualisasi respons sistem.</p>
  <h4>Poin bahasan</h4><p>Format baris CSV ringkas (timestamp_ms, setpoint, actual, output); sinkronisasi baud rate; penyimpanan log otomatis ke berkas dengan stempel waktu. (White, 2024)</p>
  <h4>Definisi &amp; notasi</h4><p>Batas bandwidth UART pada 115200 bps ≈ 11520 byte/detik. Jika 1 baris CSV berukuran 30 byte, laju maksimum aman adalah sekitar 300 baris/detik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan stempel waktu internal MCU (millis/micros) di kolom pertama CSV agar grafik tetap akurat meski PC mengalami sedikit keterlambatan saat membaca port serial.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mencatat respons tangga (step response) kecepatan motor pada 200 Hz dalam format CSV lalu memplotnya dengan matplotlib memungkinkan penentuan overshoot dan settling time secara presisi. Latihan: Hitung baud rate minimum jika ingin mengirim 50 byte setiap 2 ms.</p>
  <h4>Batas Cakupan</h4><p>Visualisasi web dasbor cloud IoT dibahas pada Buku 67.</p>
  <h4>Keterkaitan</h4><p>Memvalidasi kinerja algoritma kontrol secara kuantitatif.</p>
  <h4>Kesalahan umum</h4><p>Mengirim string penjelasan panjang tiap 1 ms di baud 9600 bps sehingga buffer TX meluap dan laju loop kendali jatuh drastis.</p>
  </details>
  <details>
  <summary><h3>C. Pemisahan port log debug dari port data/protokol</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah pemisahan port log debug dari port data/protokol dalam konteks Papan yang Hidup: ESP32, STM32, dan Prototipe Cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah teks diagnostik manusia mengganggu aliran bingkai biner atau komunikasi dengan perangkat eksternal.</p>
  <h4>Poin bahasan</h4><p>Penggunaan UART0 khusus log debug dan UART1/UART2 untuk GPS/Modbus/LiDAR; pemanfaatan USB CDC atau SWO/RTT sebagai kanal log terpisah. (Noviello, 2025; Espressif Systems, 2026)</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan bersih: tidak boleh ada pesan printf() masuk ke port serial yang sedang dipakai untuk protokol mesin.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada papan dengan satu port UART saja, alihkan log diagnostik ke SEGGER RTT atau SWO sehingga port UART bebas sepenuhnya untuk periferal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pesan startup bootloader ESP32 sempat membingungkan sensor CO2 yang tersambung di UART0. Memindahkan sensor ke UART2 langsung menstabilkan komunikasi. Latihan: Petakan alokasi 3 kanal serial pada proyek dengan GPS, modul RS-485, dan konsol debug.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup multiplexing protokol biner PPP atau SLIP.</p>
  <h4>Keterkaitan</h4><p>Berkaitan dengan teknik logging RTT dari Bab 10D.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan modul sensor utama ke pin TX0/RX0 yang juga dipakai oleh chip jembatan USB-serial papan DevKit.</p>
  </details>
  <details>
  <summary><h3>D. Pengujian komunikasi antar-papan (Master-Slave) di meja</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah pengujian komunikasi antar-papan (master-slave) di meja dalam konteks Papan yang Hidup: ESP32, STM32, dan Prototipe Cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang harness uji sederhana dengan dua papan pengembangan saling terhubung untuk memvalidasi protokol sebelum perangkat akhir tersedia.</p>
  <h4>Poin bahasan</h4><p>Koneksi TX-RX silang, SPI, I2C, atau CAN dua node; uji injeksi kesalahan (kabel dicabut, paket rusak); verifikasi timeout dan retry. (White, 2024)</p>
  <h4>Definisi &amp; notasi</h4><p>Pastikan kedua papan selalu memiliki titik referensi GND bersama saat menggunakan antarmuka single-ended (UART/SPI/I2C).</p>
  <h4>Rumus &amp; prosedur</h4><p>Program satu papan sementara sebagai simulator sensor (emulator) untuk menguji reaksi firmware utama terhadap nilai ekstrem yang sulit dibangkitkan sensor fisik (misal suhu 120 °C).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebelum mesin pabrik tersedia, satu papan Nucleo kedua diprogram mengirim bingkai CAN status motor palsu dan sesekali menghentikan pengiriman untuk memverifikasi apakah papan utama memicu alarm timeout dalam 500 ms. Latihan: Rancang 3 skenario injeksi error untuk uji antar-papan UART.</p>
  <h4>Batas Cakupan</h4><p>Otomatisasi pengujian HIL berskala besar diulas di Buku 68.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan uji sistem terpadu pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menyambung TX ke TX dan RX ke RX atau lupa menyatukan kawat GND di antara dua papan bertenaga catu daya terpisah.</p>
  </details>
  <details>
  <summary><h3>E. Pencatatan metadata build (Git hash &amp; tanggal) di boot banner</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah pencatatan metadata build (git hash &amp; tanggal) di boot banner dalam konteks Papan yang Hidup: ESP32, STM32, dan Prototipe Cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menampilkan identitas pasti firmware saat papan menyala agar tidak pernah salah menguji versi kode lama.</p>
  <h4>Poin bahasan</h4><p>Penyisipan makro GIT_COMMIT_SHA, tanggal kompilasi, dan nama konfigurasi papan melalui skrip build CMake/PlatformIO; cetak satu baris banner pada startup. (White, 2024)</p>
  <h4>Definisi &amp; notasi</h4><p>Format banner ringkas: 'FW v0.4.2 | sha:9a3f1c2 | board:esp32dev | built:2026-12-24'.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi baris banner pada serial monitor setiap kali selesai flashing atau menerima laporan bug dari lapangan guna memastikan versi biner benar-benar yang terbaru.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat menyelidiki bug aneh yang sudah diperbaiki kemarin, banner boot mengungkap bahwa papan uji di meja masih menjalankan commit lama karena proses flashing sempat gagal tanpa disadari. Latihan: Tambahkan pencetakan penyebab reset (brown-out, watchdog, power-on) tepat di bawah banner.</p>
  <h4>Batas Cakupan</h4><p>Pipeline penomoran rilis semantik otomatis dibahas pada Buku 68.</p>
  <h4>Keterkaitan</h4><p>Menunjang reproduksibilitas proyek dari Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan hasil uji lapangan tanpa mencatat versi atau SHA commit firmware yang sedang terpasang di papan.</p>
  </details>
  <details>
  <summary><h3>F. Menghindari kebocoran arus balik lewat pin I/O (back-powering)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menghindari kebocoran arus balik lewat pin i/o (back-powering) dalam konteks Papan yang Hidup: ESP32, STM32, dan Prototipe Cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali dan mencegah fenomena sensor tetap menyala sebagian melalui dioda clamp ESD saat catu utamanya dimatikan.</p>
  <h4>Poin bahasan</h4><p>Jalur arus dari pin GPIO HIGH MCU menuju pin VCC sensor yang sedang dimatikan melalui dioda proteksi internal; pengosongan level pin ke LOW atau Hi-Z sebelum memutus VCC sensor. (Horowitz &amp; Hill, 2015; White, 2024)</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat mati bersih: sebelum memutus daya V_sensor, ubah seluruh pin komunikasi (TX, MOSI, SCLK, SDA, SCL) ke mode input/Hi-Z atau keluaran LOW.</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat mematikan modul eksternal (seperti GPS atau SD card) dengan MOSFET high-side untuk hemat daya, verifikasi menggunakan multimeter bahwa tegangan di pin VCC modul benar-benar turun mendekati 0 V.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Modul kartu SD tetap menarik 12 mA meski sakelar daya VCC-nya sudah dimatikan karena pin CS/SCK dari STM32 masih berada di 3,3 V dan mengaliri chip lewat dioda ESD. Mengubah pin ke mode analog/input sebelum mematikan daya menurunkan arus bocor ke 1 µA. Latihan: Daftar 4 pin yang wajib dinonaktifkan sebelum memutus daya modul UART.</p>
  <h4>Batas Cakupan</h4><p>Penerapan isolator digital bus tingkat produksi berada di luar cakupan bab ini.</p>
  <h4>Keterkaitan</h4><p>Melengkapi teknik pengukuran daya rendah pada Bab 13A dan Bab 13B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap mematikan jalur VCC sensor saja otomatis menurunkan konsumsi arusnya menjadi nol.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Uji Coba Lapangan Awal dan Validasi Prototipe</h2></summary>
<p><strong>Catatan:</strong> Bab ini memandu transisi dari keberhasilan di meja kerja laboratorium menuju pengujian ketahanan awal di lingkungan operasi nyata.</p>
  <details>
  <summary><h3>A. Checklist persiapan sebelum membawa prototipe keluar lab</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah checklist persiapan sebelum membawa prototipe keluar lab dalam konteks Papan yang Hidup: ESP32, STM32, dan Prototipe Cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan kelengkapan perangkat keras, instrumen cadangan, dan fitur pemulihan mandiri sebelum uji lapangan dimulai.</p>
  <h4>Poin bahasan</h4><p>Perlengkapan wajib: kabel USB data cadangan, multimeter saku, probe SWD, catatan skema/pinout cetak, baterai cadangan; verifikasi watchdog aktif. (White, 2024)</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan lapangan: prototipe tidak boleh bergantung pada laptop tersambung agar dapat beroperasi atau pulih dari gangguan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan uji cold-start (cabut daya penuh, tunggu 10 detik, sambung lagi) minimal 5 kali berturut-turut di meja sebelum berangkat menuju lokasi pengujian.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Di lokasi pengujian lapangan tanpa komputer, sebuah prototipe gagal menyala akibat lupa memindahkan mode boot atau menunggu koneksi serial USB CDC (while(!Serial)) sebelum memulai program. Latihan: Periksa kode Anda dari jebakan blocking USB serial.</p>
  <h4>Batas Cakupan</h4><p>Pengemasan produk komersial tahan banting (IP65/UL) dibahas dalam tahap produksi.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan persiapan perfboard (Bab 14B) dengan dokumentasi evaluasi.</p>
  <h4>Kesalahan umum</h4><p>Menyertakan baris while(!Serial) pada firmware uji lapangan sehingga papan membeku selamanya saat ditenagai adaptor dinding biasa.</p>
  </details>
  <details>
  <summary><h3>B. Deteksi gangguan listrik dan interferensi mesin di lapangan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah deteksi gangguan listrik dan interferensi mesin di lapangan dalam konteks Papan yang Hidup: ESP32, STM32, dan Prototipe Cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengamati perilaku anomali yang hanya muncul ketika prototipe berada dekat inverter, pompa, atau sakelar kontaktor nyata.</p>
  <h4>Poin bahasan</h4><p>Reset akibat brown-out atau ESD; lonjakan error checksum UART/I2C; pembacaan sensor acak saat aktuator menyala; pencatatan penghitung error runtime. (Ott, 2009; White, 2024)</p>
  <h4>Definisi &amp; notasi</h4><p>Catat rasio paket gagal: BER/PER = N_error / N_total selama durasi pengujian penuh.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sediakan layar status kecil atau simpan log error dalam memori non-volatil agar frekuensi gangguan selama 24 jam dapat dihitung secara objektif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sensor jarak ultrasonik bekerja sempurna di kantor, namun di dekat kompresor pabrik error timeout melonjak menjadi 12% akibat interferensi kabel daya. Menambahkan ferrite core pada kabel dan memisahkan rute kabel menurunkannya ke 0,1%. Latihan: Susun tabel pencatatan anomali lingkungan lapangan.</p>
  <h4>Batas Cakupan</h4><p>Pengujian kepatuhan EMC penuh di ruang anechoic berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi masukan perbaikan desain PCB pada Buku 66.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kegagalan acak di lapangan sebagai 'nasib buruk' dan sekadar menambahkan reset manual alih-alih mencatat bukti penyebab.</p>
  </details>
  <details>
  <summary><h3>C. Pengujian recovery dari power-glitch dan kabel terputus</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah pengujian recovery dari power-glitch dan kabel terputus dalam konteks Papan yang Hidup: ESP32, STM32, dan Prototipe Cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi kemampuan prototipe kembali ke operasi normal setelah gangguan listrik singkat atau sensor terlepas sementara.</p>
  <h4>Poin bahasan</h4><p>Uji cabut-pasang kabel sensor (hot-unplug simulasi); brown-out singkat; verifikasi state machine gagal-aman (fail-safe); penghindaran kunci permanen bus I2C/SPI. (White, 2024)</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria lulus pemulihan: sistem mendeteksi gangguan dalam batas timeout ≤ T_max dan kembali normal otomatis tanpa menekan tombol reset manual.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji masing-masing sensor dengan mencabut kabel datanya selama 5 detik lalu memasangnya kembali saat sistem berjalan; pastikan nilai korup tidak masuk ke pengendali aktuator.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat kabel sensor suhu tangki lepas, pembacaan berubah menjadi 0 °C sehingga pengendali pemanas menyala penuh 100%! Menambahkan deteksi rentang nilai tak wajar dan timeout langsung mematikan pemanas ke status aman. Latihan: Tentukan perilaku fail-safe untuk 3 sensor kritis proyek Anda.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup arsitektur redundansi dual-channel safety SIL.</p>
  <h4>Keterkaitan</h4><p>Berjalan paralel dengan mekanisme software watchdog pada Buku 64 Bab 12D.</p>
  <h4>Kesalahan umum</h4><p>Hanya menguji skenario ideal ketika semua sensor terhubung sempurna dan tegangan tidak pernah berkedip.</p>
  </details>
  <details>
  <summary><h3>D. Analisis data log lapangan untuk penyempurnaan spesifikasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah analisis data log lapangan untuk penyempurnaan spesifikasi dalam konteks Papan yang Hidup: ESP32, STM32, dan Prototipe Cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerjemahkan rekaman data nyata menjadi angka spesifikasi desain final seperti batas suhu, puncak arus, dan kebutuhan memori.</p>
  <h4>Poin bahasan</h4><p>Statistik min/max/rata-rata/persentil-99; perbandingan profil daya nyata dengan perhitungan teori; identifikasi kasus tepi (edge case). (White, 2024)</p>
  <h4>Definisi &amp; notasi</h4><p>Tetapkan margin desain minimum 25% di atas nilai puncak teramati selama uji lapangan (misal arus puncak, penggunaan RAM, suhu).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan semua asumsi awal di dokumen proyek dengan data lapangan dan catat revisi spesifikasi yang diperlukan sebelum mulai menggambar PCB di Buku 66.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Perhitungan awal memperkirakan arus puncak 1,2 A, namun log lapangan mencatat lonjakan stall motor 2,1 A selama 0,4 detik. Spesifikasi regulator dan lebar jalur PCB di Buku 66 langsung dinaikkan ke 3 A. Latihan: Daftar 4 parameter yang wajib dikonfirmasi dari log uji lapangan.</p>
  <h4>Batas Cakupan</h4><p>Pengolahan analitik big data cloud berada di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan data menuju desain produk akhir.</p>
  <h4>Kesalahan umum</h4><p>Langsung mencetak PCB produksi pertama tanpa memperbarui asumsi beban daya dari hasil uji lapangan.</p>
  </details>
  <details>
  <summary><h3>E. Dokumentasi laporan evaluasi prototipe dan keputusan Go/No-Go</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah dokumentasi laporan evaluasi prototipe dan keputusan go/no-go dalam konteks Papan yang Hidup: ESP32, STM32, dan Prototipe Cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun ringkasan teknis singkat yang memutuskan apakah desain prototipe siap berlanjut ke tahap desain PCB produksi.</p>
  <h4>Poin bahasan</h4><p>Ringkasan performa fungsional, konsumsi daya, keandalan, daftar isu terbuka, dan estimasi BOM chip/modul final. (White, 2024)</p>
  <h4>Definisi &amp; notasi</h4><p>Keputusan Go ke tahap PCB: seluruh fungsi inti lulus, 0 isu keselamatan kritis, anggaran daya dan pinout terkunci.</p>
  <h4>Rumus &amp; prosedur</h4><p>Simpan laporan evaluasi prototipe bersama foto perakitan, diagram pengkabelan final, dan versi SHA firmware yang digunakan sebagai arsip acuan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Laporan menyatakan Go dengan satu catatan revisi: mengganti regulator LDO prototipe menjadi buck converter karena suhu operasi di dalam kotak naik ke 68 °C. Latihan: Tulis template 1 halaman keputusan Go/No-Go untuk prototipe pengendali mesin.</p>
  <h4>Batas Cakupan</h4><p>Dokumen rencana bisnis dan pembiayaan manufaktur massal tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Mengakhiri fase prototipe papan dan membuka gerbang menuju Buku 66.</p>
  <h4>Kesalahan umum</h4><p>Melangkah ke biaya fabrikasi PCB ketika masih ada bug fungsional dasar yang belum terpecahkan di papan prototipe.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Kesalahan Umum Prototipe Cepat dan Pola Pencegahannya</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum pola kegagalan paling sering terjadi saat bekerja dengan ESP32, STM32, dan RP2040 beserta cara cepat menghindarinya.</p>
  <details>
  <summary><h3>A. Jebakan pin khusus, strapping pin, dan input-only</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah jebakan pin khusus, strapping pin, dan input-only dalam konteks Papan yang Hidup: ESP32, STM32, dan Prototipe Cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari bug misterius startup dan kegagalan output akibat menggunakan pin papan dengan batasan perangkat keras internal.</p>
  <h4>Poin bahasan</h4><p>Pin ESP32 input-only (GPIO 34-39 tanpa pull-up internal); pin strapping boot (GPIO 0, 2, 12, 15); pin flash QSPI (GPIO 6-11); pin SWD dan kristal pada STM32. (Espressif Systems, 2026; Noviello, 2025)</p>
  <h4>Definisi &amp; notasi</h4><p>Verifikasi wajib: selalu periksa tabel catatan kaki pinout resmi datasheet sebelum menetapkan satu pin untuk fungsi output atau interupsi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan daftar larangan pin per platform di awal berkas board_pinout.h sehingga anggota tim tidak menggunakannya secara tidak sengaja.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tombol ditekan pada GPIO 34 ESP32 selalu terbaca mengambang meski kode mengaktifkan INPUT_PULLUP, karena pin 34-39 secara fisik tidak memiliki resistor pull-up internal. Memasang pull-up eksternal 10 kΩ langsung menyelesaikan masalah. Latihan: Tandai 5 pin aman serba guna dan 5 pin berisiko pada ESP32-DevKitC.</p>
  <h4>Batas Cakupan</h4><p>Batasan pin khusus pada seri varian baru seperti ESP32-C6 atau STM32U5 merujuk pada manual resminya.</p>
  <h4>Keterkaitan</h4><p>Menjadi ringkasan pencegahan dari Bab 1 dan Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan relay atau LED ke pin strapping boot sehingga papan tidak bisa menyala saat beban terpasang.</p>
  </details>
  <details>
  <summary><h3>B. Konflik sumber clock, ADC2/WiFi, dan timer bersama</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah konflik sumber clock, adc2/wifi, dan timer bersama dalam konteks Papan yang Hidup: ESP32, STM32, dan Prototipe Cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah kegagalan tersembunyi akibat dua periferal papan berbagi sumber daya internal yang sama.</p>
  <h4>Poin bahasan</h4><p>Konflik ADC2 ESP32 saat WiFi aktif; berbagi channel DMA pada STM32; penggunaan satu hardware timer untuk PWM dan delay sistem sekaligus. (Espressif Systems, 2026; Noviello, 2025)</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan pemetaan: saat WiFi ESP32 aktif, selalu alokasikan seluruh sensor analog ke pin kanal ADC1 (GPIO 32 hingga 39).</p>
  <h4>Rumus &amp; prosedur</h4><p>Buat tabel peta sumber daya internal (Timer, DMA stream, kanal ADC) di samping tabel pin fisik untuk menangkap konflik sebelum menulis kode.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sistem pemantau baterai bekerja baik saat uji lokal, namun segera mengembalikan error saat WiFi dinyalakan karena sensor terbaca dari pin ADC2. Memindahkannya ke GPIO 35 (ADC1) mengatasi konflik selamanya. Latihan: Cari satu contoh konflik channel DMA pada keluarga STM32F4.</p>
  <h4>Batas Cakupan</h4><p>Daftar errata silikon lengkap masing-masing chip tetap harus dibaca dari situs resmi vendor.</p>
  <h4>Keterkaitan</h4><p>Melengkapi analisis arsitektur platform Bab 1 dan Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan timer yang sama untuk mengatur periode basis RTOS dan menghasilkan frekuensi PWM variabel.</p>
  </details>
  <details>
  <summary><h3>C. Mengabaikan kapasitor decoupling dan jalur daya lokal</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengabaikan kapasitor decoupling dan jalur daya lokal dalam konteks Papan yang Hidup: ESP32, STM32, dan Prototipe Cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali gejala tidak stabil (reset acak, data sensor melompat) akibat kurangnya cadangan muatan lokal di sekitar papan modul.</p>
  <h4>Poin bahasan</h4><p>Lonjakan arus sesaat (di/dt); penempatan kapasitor bulk (100 hingga 470 µF) dan keramik (100 nF) sedekat mungkin ke kaki daya modul. (Ott, 2009; Horowitz &amp; Hill, 2015)</p>
  <h4>Definisi &amp; notasi</h4><p>ΔV = L × (dI / dt); kapasitor lokal memangkas jarak loop arus lonjakan sehingga ΔV di kaki IC tetap kecil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat menguji modul nirkabel (ESP32, GSM, LoRa) di breadboard, selalu tancapkan kapasitor elektrolit 100 µF langsung di seberang pin VCC dan GND modul.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Modul WiFi gagal terhubung ke router setiap kali memancarkan frame beacon dan langsung memicu reset; penambahan kapasitor 220 µF di header papan menghilangkan reset seketika. Latihan: Jelaskan mengapa kombinasi kapasitor 100 µF dan 100 nF bekerja lebih baik dibanding satu jenis saja.</p>
  <h4>Batas Cakupan</h4><p>Analisis impedansi PDN multi-frekuensi pada papan PCB diuraikan pada Buku 66.</p>
  <h4>Keterkaitan</h4><p>Menyambung pengamatan ripple osiloskop (Bab 8E) dengan perbaikan cepat breadboard.</p>
  <h4>Kesalahan umum</h4><p>Menaruh kapasitor decoupling 10 cm jauhnya di sisi seberang breadboard melewati kabel tipis.</p>
  </details>
  <details>
  <summary><h3>D. Kesalahan grounding antar-instrumen dan catu daya ganda</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah kesalahan grounding antar-instrumen dan catu daya ganda dalam konteks Papan yang Hidup: ESP32, STM32, dan Prototipe Cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah kerusakan IC akibat perbedaan potensial ground atau pemberian dua sumber daya bertabrakan.</p>
  <h4>Poin bahasan</h4><p>Tanpa common ground saat membaca sinyal antar-papan; konflik daya USB 5 V vs adaptor eksternal 5 V tanpa dioda ORing; ground loop osiloskop. (Horowitz &amp; Hill, 2015)</p>
  <h4>Definisi &amp; notasi</h4><p>Seluruh tegangan sinyal logika V_sig diukur relatif terhadap pin GND lokal papan; tanpa sambungan GND bersama, referensi tegangan mengambang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat memberi daya eksternal ke papan DevKit, pastikan apakah papan memiliki dioda pemisah terhadap USB atau gunakan kabel USB yang jalur +5 V-nya diputus saat debugging.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mengirim data UART dari papan 12 V/5 V eksternal ke ESP32 yang ditenagai laptop tanpa menyambungkan kawat GND menyebabkan karakter acak; menghubungkan satu kawat GND referensi langsung memperbaiki komunikasi. Latihan: Gambarkan konfigurasi aman menyambung bench supply dan ST-LINK secara bersamaan.</p>
  <h4>Batas Cakupan</h4><p>Pemasangan isolator digital penuh berada di luar cakupan bab ini.</p>
  <h4>Keterkaitan</h4><p>Meringkas prinsip keselamatan dari Bab 5, Bab 6, dan Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mencabut jalur ground terlebih dahulu saat sistem masih berdaya sehingga arus mencari jalan balik melalui pin I/O data dan membakar IC.</p>
  </details>
  <details>
  <summary><h3>E. Terjebak dalam optimasi dini sebelum fungsi dasar teruji</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah terjebak dalam optimasi dini sebelum fungsi dasar teruji dalam konteks Papan yang Hidup: ESP32, STM32, dan Prototipe Cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari pemborosan waktu merapikan mikro-optimasi ketika jalur perangkat keras dasar belum terbukti bekerja.</p>
  <h4>Poin bahasan</h4><p>Urutan iterasi prototipe: (1) pastikan aman dan menyala, (2) buktikan fungsi inti berjalan, (3) ukur performa nyata, (4) optimasi hanya pada titik bottleneck terukur. (White, 2024)</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip 80/20: sebagian besar hambatan waktu nyata berasal dari sebagian kecil jalur kode yang teridentifikasi lewat pengukuran (Bab 9D).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu lakukan satu perubahan kecil pada satu waktu, uji ulang, dan lakukan commit Git sebelum melangkah ke perbaikan berikutnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Seorang insinyur menghabiskan 3 hari menulis driver SPI assembly manual untuk menghemat 5 µs, padahal bottleneck sebenarnya adalah delay 50 ms di fungsi baca sensor suhu. Latihan: Tentukan prioritas perbaikan berdasarkan hasil profil logic analyzer.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup metodologi manajemen proyek perangkat lunak Agile.</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan kebiasaan rekayasa yang sehat pada tahap prototipe.</p>
  <h4>Kesalahan umum</h4><p>Menulis ulang driver vendor yang sudah terbukti stabil hanya karena ingin mencoba gaya kode baru saat tenggat prototipe dekat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Transisi dari Papan Pengembangan ke Desain PCB Produk</h2></summary>
<p><strong>Catatan:</strong> Bab ini membantu pembaca memetakan apa saja yang harus dipersiapkan ketika prototipe ESP32, STM32, atau RP2040 siap naik kelas menjadi PCB khusus.</p>
  <details>
  <summary><h3>A. Menangkap BOM chip, modul bersertifikat, dan footprint akhir</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menangkap bom chip, modul bersertifikat, dan footprint akhir dalam konteks Papan yang Hidup: ESP32, STM32, dan Prototipe Cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun daftar komponen final yang menggantikan papan pengembangan utuh dengan chip atau modul siap solder produksi.</p>
  <h4>Poin bahasan</h4><p>Pilihan modul RF bersertifikat (ESP32-WROOM) vs chip mentah; pencatatan nomor komponen pabrikan (MPN) lengkap beserta alternatif setara; penentuan tipe kemasan (QFN vs LQFP). (Espressif Systems, 2026; Raspberry Pi Ltd, 2026)</p>
  <h4>Definisi &amp; notasi</h4><p>BOM produksi wajib mencakup: Designator, Nilai, Footprint, MPN spesifik, Produsen, dan Jumlah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk tahap produksi awal di bawah beberapa ribu unit yang memakai WiFi/BLE, utamakan modul teruji bersertifikat untuk menghemat biaya dan waktu uji regulasi RF.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Prototipe ESP32-DevKitC bertransisi ke modul ESP32-WROOM-32E di PCB khusus tanpa harus mendesain ulang matching jaringan antena 2,4 GHz. Latihan: Buat perbandingan biaya dan kerumitan antara modul jadi vs chip QFN mentah.</p>
  <h4>Batas Cakupan</h4><p>Prosedur tata letak PCB dan pemilihan pemasok PCB dibahas pada Buku 66.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan langsung dari Buku 65 menuju Buku 66.</p>
  <h4>Kesalahan umum</h4><p>Menggambar footprint tanpa mencocokkan paket fisik (misal salah memilih QFN vs LQFP) atau mengandalkan komponen tanpa stok industri.</p>
  </details>
  <details>
  <summary><h3>B. Menyiapkan kebutuhan daya dan urutan catu dari data prototipe</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menyiapkan kebutuhan daya dan urutan catu dari data prototipe dalam konteks Papan yang Hidup: ESP32, STM32, dan Prototipe Cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerjemahkan hasil pengukuran arus puncak, tidur, dan tegangan minimum prototipe ke dalam spesifikasi power supply PCB.</p>
  <h4>Poin bahasan</h4><p>Anggaran arus puncak + margin 30%; pemilihan awal LDO vs switching buck berdasarkan disipasi daya P_loss = (V_in - V_out) × I_load; kebutuhan decoupling tiap domain. (Horowitz &amp; Hill, 2015)</p>
  <h4>Definisi &amp; notasi</h4><p>Jika P_loss &gt; 0,5 W pada komponen SMD kecil tanpa heatsink, pertimbangkan kuat beralih dari LDO linear ke buck converter.</p>
  <h4>Rumus &amp; prosedur</h4><p>Serahkan tabel lengkap setiap rail tegangan (5 V, 3,3 V digital, 3,3 V analog, tegangan motor) beserta arus rata-rata dan arus puncak ke tahap desain Buku 66.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Prototipe STM32 dengan catu 12 V menarik 200 mA pada 3,3 V. Memakai LDO membuang panas (12 - 3,3) × 0,2 = 1,74 W (sangat panas!). Memakai buck converter efisiensi 88% menekan panas ke ~0,09 W. Latihan: Hitung disipasi LDO bila V_in=5 V, V_out=3,3 V, dan I=350 mA.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan induktor dan feedback loop buck converter dibahas mendalam pada Buku 66.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan data pengukuran nyata dari Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Memilih regulator linear AMS1117 untuk menurunkan tegangan 24 V industri menjadi 3,3 V pada PCB kecil tertutup.</p>
  </details>
  <details>
  <summary><h3>C. Menyertakan header pemrograman, test point, dan pin debug</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menyertakan header pemrograman, test point, dan pin debug dalam konteks Papan yang Hidup: ESP32, STM32, dan Prototipe Cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjamin papan PCB produksi pertama tetap mudah di-flash, diukur osiloskop, dan diuji tanpa menggores lapisan solder mask.</p>
  <h4>Poin bahasan</h4><p>Header SWD/JTAG atau pad pogo-pin; test point untuk rail 3,3 V, GND, TX/RX, dan sinyal kunci; tombol atau pad BOOT/RESET yang mudah dijangkau. (White, 2024; Noviello, 2025)</p>
  <h4>Definisi &amp; notasi</h4><p>Minimal sediakan 1 test point GND berlubang/loop besar untuk menancapkan klip osiloskop secara stabil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan menghapus jalur debug hanya demi menghemat 1 cm² luas papan; papan revisi pertama (Rev A) hampir pasti membutuhkan debugging SWD dan pengukuran sinyal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada PCB Rev A, keberadaan test point SPI dan header SWD 1,27 mm memungkinkan tim langsung melampirkan logic analyzer dalam 2 menit tanpa menyolder kawat tipis ke kaki QFN 0,5 mm. Latihan: Susun daftar test point wajib untuk papan pengendali motor berbasis STM32.</p>
  <h4>Batas Cakupan</h4><p>Strategi test fixture produksi massal (ICT/bed-of-nails) diulas pada Buku 66.</p>
  <h4>Keterkaitan</h4><p>Menjaga kelanjutan alur debug Bab 10 di perangkat keras final.</p>
  <h4>Kesalahan umum</h4><p>Mencetak PCB pertama tanpa test point GND atau akses tombol BOOT sehingga papan tidak dapat diprogram ulang jika firmware bermasalah.</p>
  </details>
  <details>
  <summary><h3>D. Mempertahankan kompatibilitas pinout firmware prototipe</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mempertahankan kompatibilitas pinout firmware prototipe dalam konteks Papan yang Hidup: ESP32, STM32, dan Prototipe Cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Meminimalkan perubahan perangkat lunak dengan menyelaraskan skematik PCB baru terhadap pemetaan pin yang sudah teruji.</p>
  <h4>Poin bahasan</h4><p>Penerapan pinout.h hasil prototipe; verifikasi ulang pin alternatif (PWM, ADC, UART, interrupt); penanganan pin tak terpakai agar tidak mengambang. (Noviello, 2025)</p>
  <h4>Definisi &amp; notasi</h4><p>Jika sebuah pin terpaksa dipindah saat routing PCB, pastikan pin pengganti mendukung fungsi alternatif perangkat keras yang sama persis di datasheet.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan sesi peninjauan silang antara insinyur firmware dan insinyur PCB (co-design review) sebelum file Gerber dikirim ke pabrik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat routing PCB, desainer menukar pin output PWM ke pin lain yang ternyata tidak memiliki kanal timer perangkat keras, memaksa pemakaian bit-banging lambat. Tinjauan silang mencegah kesalahan tersebut sebelum cetak. Latihan: Buat checklist tinjauan pinout 5 poin.</p>
  <h4>Batas Cakupan</h4><p>Detail aturan desain mekanis dan DFM jalur tembaga dibahas pada Buku 66.</p>
  <h4>Keterkaitan</h4><p>Menjaga keterlacakan dari Bab 14A menuju produksi.</p>
  <h4>Kesalahan umum</h4><p>Menyerahkan desain skematik ke tim PCB tanpa memberi tahu pin mana yang butuh timer, DMA, atau pull-up internal.</p>
  </details>
  <details>
  <summary><h3>E. Checklist penutupan Buku 65 dan serah terima ke Buku 66</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah checklist penutupan buku 65 dan serah terima ke buku 66 dalam konteks Papan yang Hidup: ESP32, STM32, dan Prototipe Cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum seluruh berkas keluaran fase prototipe yang menjadi input wajib perancangan PCB dan catu daya.</p>
  <h4>Poin bahasan</h4><p>Arsip repositori kode + SHA commit; tabel pinout terverifikasi; laporan pengukuran daya dan ripple; tangkapan logic analyzer referensi; daftar revisi proteksi. (White, 2024)</p>
  <h4>Definisi &amp; notasi</h4><p>Status siap transisi: 5/5 berkas serah terima lengkap dan bebas isu pemblokir kritis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Simpan seluruh tangkapan osiloskop/logic analyzer prototipe sebagai tolok ukur (baseline) untuk dibandingkan langsung terhadap hasil uji papan PCB Rev A nantinya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat PCB Rev A tiba dari pabrik dan menunjukkan sedikit noise pada sinyal ADC, tim langsung membandingkannya dengan rekaman baseline prototipe Buku 65 untuk memastikan apakah sumbernya berasal dari layout PCB baru. Latihan: Audit proyek Anda terhadap 5 poin serah terima.</p>
  <h4>Batas Cakupan</h4><p>Seluruh pembahasan layout PCB, ground plane, ESD, dan keandalan lingkungan dimulai secara resmi di Buku 66.</p>
  <h4>Keterkaitan</h4><p>Menjadi penutup Buku 65 sekaligus pintu masuk Buku 66.</p>
  <h4>Kesalahan umum</h4><p>Memulai desain PCB dengan mengandalkan ingatan lisan tanpa arsip data pengukuran prototipe.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Studi Kasus Terpadu: Prototipe Node Pemantau Getaran Mesin</h2></summary>
<p><strong>Catatan:</strong> Bab ini menggabungkan pemilihan papan, perakitan aman, pengujian osiloskop, debugging SWD, dan validasi daya dalam satu studi kasus utuh.</p>
  <details>
  <summary><h3>A. Perumusan kebutuhan dan pemilihan papan ESP32 vs STM32</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah perumusan kebutuhan dan pemilihan papan esp32 vs stm32 dalam konteks Papan yang Hidup: ESP32, STM32, dan Prototipe Cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan matriks keputusan Bab 2 untuk memilih platform terbaik bagi node pemantau getaran pompa industri.</p>
  <h4>Poin bahasan</h4><p>Sampling akselerometer 1,6 kHz via SPI; perhitungan RMS/FFT sederhana; pengiriman alarm WiFi; daya cadangan baterai 18650. (Espressif Systems, 2026; Noviello, 2025)</p>
  <h4>Definisi &amp; notasi</h4><p>Skor gabungan ESP32-S3 (WiFi terintegrasi + SIMD vektor) = 4,4 vs STM32 Nucleo + modul WiFi eksternal = 3,7.</p>
  <h4>Rumus &amp; prosedur</h4><p>Petakan pin SPI1 akselerometer, pin interupsi DRDY, pembagi tegangan baterai di kanal ADC1, dan pin LED indikator sebelum mulai merakit.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Memilih ESP32-S3 memungkinkan integrasi satu chip untuk akuisisi SPI dan pengiriman MQTT tanpa jembatan UART eksternal, sekaligus menyediakan antarmuka USB CDC native untuk diagnostik. Latihan: Evaluasi ulang skor bila lokasi pabrik tidak memiliki sinyal WiFi dan mewajibkan RS-485.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas arsitektur cloud broker MQTT (materi Buku 67).</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 1 dan Bab 2 secara menyeluruh.</p>
  <h4>Kesalahan umum</h4><p>Memilih papan tanpa mengecek apakah kanal ADC baterai bentrok dengan modul WiFi.</p>
  </details>
  <details>
  <summary><h3>B. Skema perakitan perfboard, decoupling, dan uji smoke test</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah skema perakitan perfboard, decoupling, dan uji smoke test dalam konteks Papan yang Hidup: ESP32, STM32, dan Prototipe Cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merakit node pemantau pada perfboard tersolder dilengkapi kapasitor reservoir dan konektor JST anti-terbalik.</p>
  <h4>Poin bahasan</h4><p>Jalur pendek SPI ke modul IMU; kapasitor 220 µF dekat pin daya modul radio; pembagi tegangan baterai 1 MΩ/1 MΩ + 100 nF; konektor terpisah untuk sensor luar. (Horowitz &amp; Hill, 2015; White, 2024)</p>
  <h4>Definisi &amp; notasi</h4><p>Verifikasi awal: resistansi rail 3,3 V-GND &gt; 1 kΩ, arus limit bench supply awal 150 mA saat boot pertama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji kontinuitas seluruh jalur daya sebelum menancapkan papan ESP32-S3 ke soket female header.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat smoke test, arus boot puncak terbaca 115 mA tanpa indikator CC menyala dan rail 3,3 V terbaca stabil 3,29 V. Latihan: Gambarkan daftar komponen pendukung minimal pada perfboard node getaran tersebut.</p>
  <h4>Batas Cakupan</h4><p>Layout PCB final produksi diselesaikan pada Buku 66.</p>
  <h4>Keterkaitan</h4><p>Menerapkan teknik Bab 5, Bab 6, dan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menyolder langsung kabel kaku dari sensor luar ke papan tanpa konektor atau pengikat tarikan.</p>
  </details>
  <details>
  <summary><h3>C. Verifikasi sinyal SPI dan waktu bangun menggunakan osiloskop dan logic analyzer</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah verifikasi sinyal spi dan waktu bangun menggunakan osiloskop dan logic analyzer dalam konteks Papan yang Hidup: ESP32, STM32, dan Prototipe Cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggabungkan kedua instrumen untuk memastikan integritas clock SPI dan jeda akuisisi bebas dari jitter.</p>
  <h4>Poin bahasan</h4><p>Osiloskop: rise time dan overshoot SCLK; logic analyzer: rekaman 500 ms transaksi DMA/SPI berturut-turut dan pemeriksaan pin toggle tugas FFT. (Horowitz &amp; Hill, 2015; White, 2024)</p>
  <h4>Definisi &amp; notasi</h4><p>Jitter periode akuisisi 1,6 kHz (625 µs) dijaga di bawah ±10 µs.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aktifkan BW limit 20 MHz pada osiloskop untuk memeriksa ripple 3,3 V saat modul radio memancarkan data tepat setelah pembacaan sensor selesai.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Logic analyzer mengungkap bahwa waktu transfer SPI 6 byte hanya 18 µs dan durasi hitung RMS 256 sampel hanya 420 µs, menyisakan margin waktu melimpah. Latihan: Tentukan parameter trigger osiloskop untuk menangkap lonjakan arus radio.</p>
  <h4>Batas Cakupan</h4><p>Tuning algoritma spektrum FFT lanjutan tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Menyatukan teknik Bab 7, Bab 8, dan Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menganggap hasil pembacaan sensor nol/konstan sebagai bug driver tanpa memeriksa sinyal CS dan SCLK fisik.</p>
  </details>
  <details>
  <summary><h3>D. Verifikasi profiling memori, peringatan kompilator, dan debugging akhir</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah verifikasi profiling memori, peringatan kompilator, dan debugging akhir dalam konteks Papan yang Hidup: ESP32, STM32, dan Prototipe Cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan build bersih tanpa peringatan, pemakaian memori sehat, dan tidak ada reset tak terduga selama burn-in meja.</p>
  <h4>Poin bahasan</h4><p>Pengecekan ukuran .text/.data/.bss; aktifkan -Wall -Wextra; penguncian versi pustaka platformio.ini; pengujian reboot brown-out dan pemutusan kabel sensor. (White, 2024; Espressif Systems, 2026)</p>
  <h4>Definisi &amp; notasi</h4><p>Target lulus uji meja: 0 peringatan build, sisa RAM ≥ 40%, 0 watchdog reset selama 24 jam.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cetak boot banner berisi versi commit Git dan alasan reset setiap kali node menyala untuk memverifikasi keandalan selama pengujian semalaman.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Uji cabut sensor saat berjalan membuktikan firmware mendeteksi timeout SPI dalam 50 ms dan mencetak kode fault terukur alih-alih membeku. Latihan: Buat satu perintah CLI 'selftest' untuk memverifikasi kesehatan sensor dan tegangan baterai.</p>
  <h4>Batas Cakupan</h4><p>Otomatisasi pengujian CI/CD penuh dibahas pada Buku 68.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 10, Bab 11, Bab 15, dan Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menghapus pemeriksaan timeout SPI demi menyederhanakan kode contoh.</p>
  </details>
  <details>
  <summary><h3>E. Rekap metrik daya dan berkas serah terima ke Buku 66</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah rekap metrik daya dan berkas serah terima ke buku 66 dalam konteks Papan yang Hidup: ESP32, STM32, dan Prototipe Cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyimpulkan hasil pengukuran prototipe menjadi spesifikasi masukan untuk perancangan PCB produksi dan catu daya.</p>
  <h4>Poin bahasan</h4><p>Arus tidur 25 µA, arus aktif 85 mA (durasi 120 ms tiap 60 detik), puncak radio 290 mA; daftar BOM modul/komponen final; berkas skema pinout terverifikasi. (Espressif Systems, 2026; White, 2024)</p>
  <h4>Definisi &amp; notasi</h4><p>I_avg = (0,085 × 0,12 + 0,000025 × 59,88) / 60 ≈ 195 µA. Pada sel 2500 mAh (derating 80% = 2000 mAh), estimasi umur pakai ≈ 1,17 tahun.</p>
  <h4>Rumus &amp; prosedur</h4><p>Simpan seluruh tabel metrik, tangkapan bentuk gelombang baseline, dan file konfigurasi proyek dalam satu arsip rilis prototipe rev1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Data puncak radio 290 mA dan estimasi suhu kotak 55 °C langsung diserahkan sebagai parameter kunci saat memilih buck converter ber-I_q rendah pada Buku 66. Latihan: Hitung peningkatan umur baterai bila interval kirim diperpanjang dari 60 detik menjadi 5 menit.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup kalkulasi biaya cetakan injeksi mekanik.</p>
  <h4>Keterkaitan</h4><p>Menutup seluruh rangkaian studi kasus Buku 65 dan menyambung ke Buku 66.</p>
  <h4>Kesalahan umum</h4><p>Melompat ke produksi PCB tanpa menyimpan hasil pengukuran arus dan gelombang acuan prototipe.</p>
  </details>
  <details>
  <summary><h3>F. Contoh daftar periksa verifikasi skematik sebelum cetak PCB</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah contoh daftar periksa verifikasi skematik sebelum cetak pcb dalam konteks Papan yang Hidup: ESP32, STM32, dan Prototipe Cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Meninjau lima area kritis paling rawan kesalahan pada skematik yang diturunkan dari prototipe papan pengembangan.</p>
  <h4>Poin bahasan</h4><p>Polaritas konektor daya; kapasitor decoupling pada setiap pin VCC; koneksi pin BOOT/NRST dan pull-up/down; jalur TX/RX tidak terbalik; ketersediaan test point dan header debug. (Noviello, 2025; White, 2024)</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap item dicek berpasangan antara insinyur perangkat keras dan insinyur firmware sebelum rilis file produksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cetak skematik atau tampilkan PDF besar dan beri tanda centang fisik pada setiap jaring daya dan setiap pin IC utama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tinjauan 15 menit menemukan jalur UART_TX MCU terhubung langsung ke TX modul Bluetooth (seharusnya silang ke RX), menghemat biaya dan waktu tunggu pembuatan PCB ulang selama 2 minggu. Latihan: Tambahkan 3 pemeriksaan khusus untuk papan yang memakai ESP32.</p>
  <h4>Batas Cakupan</h4><p>Pemeriksaan DRC (Design Rule Check) layout tembaga dijelaskan pada Buku 66.</p>
  <h4>Keterkaitan</h4><p>Penutup praktis sebelum melangkah ke perancangan PCB dan catu daya pada Buku 66.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan pemeriksaan otomatis Electrical Rule Check (ERC) CAD semata tanpa membaca arah sinyal fungsional.</p>
  </details>
</details>

<details>
<summary><h2>Daftar Pustaka</h2></summary>
<p><strong>Catatan:</strong> Seluruh sumber di bawah telah diverifikasi keberadaannya dan dirujuk langsung pada subbab terkait.</p>
<ul>
  <li>Barry, R. (2016). <em>Mastering the FreeRTOS Real Time Kernel: A Hands-On Tutorial Guide</em>. Real Time Engineers Ltd.</li>
  <li>Espressif Systems. (2026). <em>ESP32 Technical Reference Manual</em> (Version 5.9). Espressif Systems. https://documentation.espressif.com/esp32_technical_reference_manual_en.pdf</li>
  <li>Horowitz, P., &amp; Hill, W. (2015). <em>The Art of Electronics</em> (3rd ed.). Cambridge University Press. ISBN 978-0-521-80926-9.</li>
  <li>Noviello, C. (2025). <em>Mastering STM32</em> (2nd ed.). Leanpub. https://leanpub.com/mastering-stm32-2nd</li>
  <li>Ott, H. W. (2009). <em>Electromagnetic Compatibility Engineering</em>. John Wiley &amp; Sons. ISBN 978-0-470-50851-0.</li>
  <li>Raspberry Pi Ltd. (2026). <em>RP2040 Datasheet: A Microcontroller by Raspberry Pi</em>. Raspberry Pi Ltd. https://pip.raspberrypi.com/documents/RP-008371-DS-rp2040-datasheet.pdf</li>
  <li>White, E. (2024). <em>Making Embedded Systems: Design Patterns for Great Software</em> (2nd ed.). O'Reilly Media. ISBN 978-1-0981-5154-6.</li>
  <li>Yiu, J. (2013). <em>The Definitive Guide to ARM Cortex-M3 and Cortex-M4 Processors</em> (3rd ed.). Newnes/Elsevier. ISBN 978-0-12-408082-9.</li>
</ul>
</details>
