<h1>Memprogram di Level Mesin: Bahasa C untuk Sistem Tertanam</h1>

<p><strong>Identitas Buku:</strong> Bidang 02. Teknik Mesin | Cabang 02. Kontrol Mekatronika dan Robotika | Kelompok Sistem Tertanam dan Mikrokontroler | Blueprint Buku 60 | Cakupan 18 bab, 92 subbab | Bahasa Indonesia baku | Sistem satuan SI.</p>

<p><strong>Batas Cakupan:</strong> Embedded C: subset C untuk MCU; toolchain (cross-compiler, assembler, linker, loader, map file); struktur program (main, ISR), volatile dan pengaksesan register; pointer, bit-field, union untuk register; memori layout (stack, heap, data, BSS); debugging dasar (breakpoint, watch, serial print); portabilitas dan standar (MISRA C:2025 pengantar); perbedaan host-based versus embedded execution. TIDAK membahas bahasa C penuh dan struktur data mendalam (milik bidang 08 ILMU KOMPUTER), tidak membahas sistem operasi desktop dan server (milik bidang 08 ILMU KOMPUTER), dan tidak membahas pemrograman PLC (milik rumpun PLC, SCADA, dan Otomasi Pabrik).</p>

<h2>Daftar Pustaka Utama</h2>
<ul>
<li>MISRA. (2025). <em>MISRA C:2025 — Guidelines for the use of the C language in critical systems</em> (Updated March 2025). Nuneaton: The MISRA Consortium Limited.</li>
<li>ISO/IEC. (2024). <em>ISO/IEC 9899:2024 — Information technology — Programming languages — C (C23)</em>. Geneva: ISO/IEC.</li>
<li>Arm. (2021). <em>ARMv7-M Architecture Reference Manual</em> (DDI 0403E.e). Cambridge: Arm Limited.</li>
<li>Barr, M., &amp; Massa, A. (2006). <em>Programming Embedded Systems: With C and GNU Development Tools</em> (Ed. 2). Sebastopol: O'Reilly Media.</li>
<li>Yiu, J. (2013). <em>The Definitive Guide to ARM Cortex-M3 and Cortex-M4 Processors</em> (Ed. 3). Oxford: Newnes/Elsevier.</li>
<li>Valvano, J. W. (2016). <em>Embedded Systems: Introduction to ARM Cortex-M Microcontrollers</em> (Vol. 1, Ed. 5). Austin: Jonathan W. Valvano.</li>
<li>Mazidi, M. A., Naimi, S., &amp; Naimi, S. (2017). <em>AVR Microcontroller and Embedded Systems: Using Assembly and C</em> (Ed. 2). MicroDigitalEd.</li>
<li>Kernighan, B. W., &amp; Ritchie, D. M. (1988). <em>The C Programming Language</em> (Ed. 2). Englewood Cliffs: Prentice Hall.</li>
</ul>

<h2>Daftar Bab Buku 60</h2>

<details>
<summary><h2>Bab 1: Karakteristik Embedded C dan Perbedaan terhadap Host C</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan perbedaan pemrograman C pada mikrokontroler (<em>freestanding</em>) terhadap komputer desktop (<em>hosted</em>).</p>
  <details>
  <summary><h3>A. Lingkungan Hosted versus Freestanding (ISO/IEC 9899:2024)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membedakan program C di atas sistem operasi penuh dengan firmware yang berjalan langsung di atas silikon.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan program C di atas sistem operasi penuh dengan firmware yang berjalan langsung di atas silikon.</p>
  <h4>Poin bahasan</h4><p>Pada lingkungan <strong>hosted</strong> (desktop/server), program dimulai oleh OS dengan akses <code>stdin/stdout</code>, heap raksasa, dan pengembalian <code>return 0</code>. Pada <strong>freestanding</strong> (MCU), tidak ada OS; program berjalan selamanya di dalam <code>while(1)</code> dengan pustaka standar terbatas.</p>
  <h4>Definisi &amp; notasi</h4><p>Standar <strong>ISO/IEC 9899:2024 (C23)</strong> tetap mendukung lingkungan <em>freestanding</em> tanpa pustaka I/O penuh (ISO/IEC, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Cek header wajib freestanding (<code>stdint.h</code>, <code>stddef.h</code>, <code>stdbool.h</code>). 2. Hindari <code>fopen</code>, <code>system</code>, atau alokasi heap dinamis besar. 3. Sediakan loop utama abadi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada MCU STM32 ber-RAM <code>20 KB</code>, memanggil <code>printf()</code> penuh dengan dukungan float sering langsung menelan <code>15–20 KB</code> Flash. Latihan: sebutkan dua konsekuensi bila fungsi <code>main()</code> selesai keluar pada MCU bare-metal.</p>
  <h4>Batas Cakupan</h4><p>Fondasi pemrograman sistem tertanam. Berlaku untuk model eksekusi bare-metal C23; manajemen memori statis/dinamis dibahas pada Bab 6 dan konsep RTOS disinggung pada Bab 10.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan pemahaman arsitektur Buku 59.</p>
  <h4>Kesalahan umum</h4><p>Menulis <code>return 0;</code> di akhir <code>main()</code> lalu berharap aplikasi kembali ke layar terminal.</p>
  </details>
  <details>
  <summary><h3>B. Keterbatasan Sumber Daya dan Determinisme Waktu</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Merancang struktur program dengan anggaran ketat pada kapasitas Flash, SRAM, dan waktu eksekusi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang struktur program dengan anggaran ketat pada kapasitas Flash, SRAM, dan waktu eksekusi.</p>
  <h4>Poin bahasan</h4><p>Firmware industri mengutamakan <strong>determinisme</strong> (waktu eksekusi dapat diprediksi) dibanding kelincahan fitur abstrak. Kode harus berjalan stabil tanpa henti selama bertahun-tahun tanpa kebocoran memori.</p>
  <h4>Definisi &amp; notasi</h4><p>Penggunaan memori statis menghilangkan risiko kegagalan alokasi saat waktu jalan (<em>runtime out-of-memory</em>) (Barr &amp; Massa, 2006).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung ukuran buffer maksimum di waktu kompilasi. 2. Gunakan alokasi array statis. 3. Verifikasi pemakaian di berkas <code>.map</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengganti <code>float</code> dengan aritmetika <em>fixed-point</em> pada MCU 8-bit memangkas ukuran biner serta mempercepat siklus kendali puluhan kali lipat. Latihan: mengapa konsumsi RAM puncak lebih berbahaya pada MCU tanpa MMU?</p>
  <h4>Batas Cakupan</h4><p>Prinsip disiplin rekayasa firmware. Berlaku untuk model eksekusi bare-metal C23; manajemen memori statis/dinamis dibahas pada Bab 6 dan konsep RTOS disinggung pada Bab 10.</p>
  <h4>Keterkaitan</h4><p>Diperdalam pada Bab 6 tentang tata letak memori.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan pustaka string dinamis berat pada papan dengan SRAM hanya <code>4 KB</code>.</p>
  </details>
  <details>
  <summary><h3>C. Tipe Data Lebar Pasti (Fixed-Width Integers)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menggunakan <code>stdint.h</code> agar ukuran variabel selalu konsisten lintas arsitektur 8-bit, 16-bit, dan 32-bit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan <code>stdint.h</code> agar ukuran variabel selalu konsisten lintas arsitektur 8-bit, 16-bit, dan 32-bit.</p>
  <h4>Poin bahasan</h4><p>Tipe bawaan <code>int</code> atau <code>long</code> berbeda ukurannya antar kompiler (<code>int</code> = 16-bit pada AVR, 32-bit pada ARM). Standar <code>&lt;stdint.h&gt;</code> menyediakan <strong><code>uint8_t</code>, <code>int16_t</code>, <code>uint32_t</code>, dan <code>int32_t</code></strong> dengan ukuran pasti.</p>
  <h4>Definisi &amp; notasi</h4><p>Penggunaan tipe lebar pasti diwajibkan oleh direktif <strong>MISRA C:2025 D4.6</strong> untuk kejelasan ukuran dan tanda bilangan (MISRA, 2025).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ganti <code>int</code> dengan <code>int32_t</code> atau <code>uint16_t</code> sesuai rentang data. 2. Gunakan sufiks <code>U</code> untuk literal tak bertanda (contoh <code>100U</code>).</p>
  <h4>Contoh &amp; latihan</h4><p>Menghindari tipe ambigu <code>int</code> mencegah bug <em>overflow</em> diam-diam saat kode dipindahkan dari ARM Cortex-M ke AVR 8-bit. Latihan: berapa rentang maksimum nilai yang muat dalam <code>uint16_t</code> dan <code>int16_t</code>?</p>
  <h4>Batas Cakupan</h4><p>Dasar portabilitas kode tertanam. Berlaku untuk model eksekusi bare-metal C23; manajemen memori statis/dinamis dibahas pada Bab 6 dan konsep RTOS disinggung pada Bab 10.</p>
  <h4>Keterkaitan</h4><p>Digunakan di seluruh bab berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Memakai <code>int</code> polos untuk menyimpan nilai register periferal 32-bit atau paket protokol biner.</p>
  </details>
  <details>
  <summary><h3>D. Integer Promotion dan Konversi Tipe Aman</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mencegah perubahan hasil logika tak terduga saat mencampur variabel bertanda dan tak bertanda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah perubahan hasil logika tak terduga saat mencampur variabel bertanda dan tak bertanda.</p>
  <h4>Poin bahasan</h4><p>C secara otomatis mempromosikan tipe kecil (<code>uint8_t</code>, <code>uint16_t</code>) menjadi <code>int</code> sebelum operasi aritmetika atau bitwise. Mencampur <code>int32_t</code> dengan <code>uint32_t</code> dapat mengubah bilangan negatif menjadi angka positif raksasa.</p>
  <h4>Definisi &amp; notasi</h4><p>Konversi eksplisit (<em>explicit cast</em>) di kedua sisi ekspresi mencegah bug akibat <em>usual arithmetic conversions</em> (MISRA, 2025).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Uji perbandingan <code>(-1 &lt; 1U)</code> dalam C → hasil bernilai <strong>FALSE</strong> (<code>0</code>) karena <code>-1</code> dipromosikan ke <code>UINT_MAX</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Bug halus semacam ini sering lolos pengujian normal namun memicu kegagalan saat nilai sensor turun di bawah nol. Latihan: tulis cara aman membandingkan <code>int32_t suhu</code> dengan <code>uint32_t ambang</code>.</p>
  <h4>Batas Cakupan</h4><p>Penulisan ekspresi aritmetika defensif. Berlaku untuk model eksekusi bare-metal C23; manajemen memori statis/dinamis dibahas pada Bab 6 dan konsep RTOS disinggung pada Bab 10.</p>
  <h4>Keterkaitan</h4><p>Menunjang standar MISRA Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menghitung <code>(uint32_t)(a - b)</code> tanpa memastikan <code>a ≥ b</code> terlebih dahulu.</p>
  </details>
  <details>
  <summary><h3>E. Struktur Program Superloop versus Interrupt-Driven</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengorganisasi tugas latar di <code>while(1)</code> sambil menangani kejadian cepat lewat ISR.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengorganisasi tugas latar di <code>while(1)</code> sambil menangani kejadian cepat lewat ISR.</p>
  <h4>Poin bahasan</h4><p>Pola <strong>superloop</strong> menjalankan fungsi inisialisasi sekali lalu mengulang serangkaian tugas non-blokir (<code>baca_sensor()</code>, <code>hitung_kontrol()</code>, <code>update_ui()</code>). Kejadian waktu-kritis dilayani oleh <strong>ISR</strong> yang menaikkan flag <code>volatile</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Tidak ada fungsi di dalam superloop yang boleh memanggil <code>delay()</code> blokir panjang agar seluruh tugas tetap responsif (Valvano, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Inisialisasi periferal dan NVIC. 2. Loop <code>while(1)</code>: cek flag <code>volatile</code>, proses cepat, lalu opsional masuk mode <em>Sleep</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Pola superloop terstruktur dengan <em>state machine</em> mampu mengendalikan mesin pengemas industri tanpa memerlukan RTOS berat. Latihan: sebutkan gejala bila satu tugas dalam superloop memakan <code>500 ms</code> sedangkan batas baca tombol <code>50 ms</code>.</p>
  <h4>Batas Cakupan</h4><p>Arsitektur perangkat lunak bare-metal. Berlaku untuk model eksekusi bare-metal C23; manajemen memori statis/dinamis dibahas pada Bab 6 dan konsep RTOS disinggung pada Bab 10.</p>
  <h4>Keterkaitan</h4><p>Diterapkan pada studi kasus Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menulis <code>delay_ms(1000)</code> di tengah superloop sehingga tombol berhenti darurat tidak terbaca.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Toolchain Embedded: Cross-Compiler, Assembler, dan Linker</h2></summary>
<p><strong>Catatan:</strong> Bab ini menelusuri perjalanan berkas kode sumber <code>.c</code> hingga berubah menjadi citra biner siap unggah ke Flash.</p>
  <details>
  <summary><h3>A. Konsep Cross-Compilation (Host x86 → Target ARM)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memahami mengapa kompilasi firmware menggunakan kompiler silang yang berbeda dari arsitektur PC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami mengapa kompilasi firmware menggunakan kompiler silang yang berbeda dari arsitektur PC.</p>
  <h4>Poin bahasan</h4><p><strong>Native compiler</strong> (<code>gcc</code>) menghasilkan instruksi x86_64 untuk PC sendiri. <strong>Cross-compiler</strong> (<code>arm-none-eabi-gcc</code>) berjalan di PC tetapi menghasilkan kode mesin Thumb-2 untuk mikrokontroler target.</p>
  <h4>Definisi &amp; notasi</h4><p>Rantai lengkap: Preprocessing → Compilation → Assembly → Linking → Object Copy (<code>.elf</code> → <code>.bin/.hex</code>) (Barr &amp; Massa, 2006).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Kompilasi <code>main.c</code> → <code>main.o</code>. 2. Link semua <code>.o</code> + <code>startup.o</code> dengan <code>linker.ld</code> → <code>firmware.elf</code>. 3. Ekstrak <code>.bin</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Penamaan triple <code>arm-none-eabi</code> berarti target <strong>ARM</strong>, tanpa OS (<strong>none</strong>), dan mengikuti <strong>Embedded Application Binary Interface</strong> (<strong>eabi</strong>). Latihan: apa makna setiap komponen nama <code>arm-none-eabi-gcc</code>?</p>
  <h4>Batas Cakupan</h4><p>Peta alur kerja pengembangan firmware. Fokus pada tipe bilangan bulat fixed-width dan konversi aman; aritmetika fixed-point/Q15 serta floating-point dibahas pada Bab 8.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembahasan linker script Bab 2/D.</p>
  <h4>Kesalahan umum</h4><p>Mencoba mengunggah hasil kompilasi <code>gcc</code> biasa PC ke dalam memori Flash mikrokontroler.</p>
  </details>
  <details>
  <summary><h3>B. Tahap Preprocessor, Makro Aman, dan Include Guards</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengendalikan substitusi teks sebelum kompilasi sekaligus mencegah penyertaan ganda berkas header.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengendalikan substitusi teks sebelum kompilasi sekaligus mencegah penyertaan ganda berkas header.</p>
  <h4>Poin bahasan</h4><p><strong>Preprocessor</strong> menangani <code>#include</code>, <code>#define</code>, dan kompilasi bersyarat (<code>#ifdef</code>). Selalu lindungi berkas <code>.h</code> dengan <strong>include guard</strong> (<code>#ifndef HEADER_H</code>) agar simbol tidak terdefinisi dua kali.</p>
  <h4>Definisi &amp; notasi</h4><p>Sesuai <strong>MISRA C:2025 D4.9</strong>, utamakan <code>static inline</code> function dibanding function-like macro untuk keamanan tipe dan debug (MISRA, 2025).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gunakan <code>#ifndef APP_H / #define APP_H / #endif</code>. 2. Ganti <code>#define SQ(x) x*x</code> dengan <code>static inline int32_t sq(int32_t x)</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Makro <code>SQ(a+1)</code> tanpa tanda kurung berubah menjadi <code>a+1*a+1</code>, sumber bug klasik yang sangat membingungkan. Latihan: mengapa <code>static inline</code> lebih unggul daripada makro pada pemeriksaan tipe?</p>
  <h4>Batas Cakupan</h4><p>Praktik bersih pemrograman modular. Fokus pada tipe bilangan bulat fixed-width dan konversi aman; aritmetika fixed-point/Q15 serta floating-point dibahas pada Bab 8.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 13 tentang modularitas.</p>
  <h4>Kesalahan umum</h4><p>Memakai makro dengan argumen <em>side-effect</em> seperti <code>MAX(i++, j++)</code>.</p>
  </details>
  <details>
  <summary><h3>C. Flag Optimasi Kompiler (<code>-O0</code>, <code>-O2</code>, <code>-Os</code>, <code>-Og</code>)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memilih tingkat optimasi tepat antara kemudahan debugging, ukuran Flash, dan kecepatan eksekusi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih tingkat optimasi tepat antara kemudahan debugging, ukuran Flash, dan kecepatan eksekusi.</p>
  <h4>Poin bahasan</h4><p><code>-O0</code> mematikan optimasi (mudah di-debug, ukuran bengkak, lambat). <code>-Os</code> mengoptimalkan ukuran kode terkecil di Flash. <code>-O2</code> mengoptimalkan kecepatan. <strong><code>-Og</code></strong> direkomendasikan saat debugging agar tidak mengacaukan breakpoint.</p>
  <h4>Definisi &amp; notasi</h4><p>Kode produksi wajib diuji pada tingkat optimasi finalnya karena bug <em>missing volatile</em> sering baru muncul di <code>-O2/-Os</code> (Barr &amp; Massa, 2006).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Selama debug: pakai <code>-Og -g3</code>. 2. Sebelum rilis produksi: uji ulang seluruh fungsi di <code>-Os</code> atau <code>-O2</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Selalu aktifkan peringatan ketat <strong><code>-Wall -Wextra -Werror</code></strong> agar bug potensial tertangkap sejak tahap kompilasi. Latihan: mengapa sebuah program bisa jalan lancar di <code>-O0</code> namun macet di <code>-O2</code>?</p>
  <h4>Batas Cakupan</h4><p>Pengaturan build sistem profesional. Fokus pada tipe bilangan bulat fixed-width dan konversi aman; aritmetika fixed-point/Q15 serta floating-point dibahas pada Bab 8.</p>
  <h4>Keterkaitan</h4><p>Terkait dengan <code>volatile</code> Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Melakukan seluruh pengujian di <code>-O0</code> lalu langsung merilis biner produksi dengan <code>-O2</code> tanpa uji ulang.</p>
  </details>
  <details>
  <summary><h3>D. Linker Script (<code>.ld</code>) dan Penempatan Seksi Memori</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membaca berkas skrip linker yang memetakan seksi <code>.text</code>, <code>.rodata</code>, <code>.data</code>, dan <code>.bss</code> ke alamat fisik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca berkas skrip linker yang memetakan seksi <code>.text</code>, <code>.rodata</code>, <code>.data</code>, dan <code>.bss</code> ke alamat fisik.</p>
  <h4>Poin bahasan</h4><p><strong>Linker script</strong> memberitahu linker alamat awal dan ukuran Flash (<code>ORIGIN = 0x08000000</code>) serta SRAM (<code>ORIGIN = 0x20000000</code>). Seksi <code>.text/.rodata</code> ditaruh di Flash; <code>.data/.bss</code> ditempatkan di SRAM.</p>
  <h4>Definisi &amp; notasi</h4><p>Kata kunci <code>AT &gt; FLASH</code> memastikan nilai awal variabel <code>.data</code> tersimpan permanen di Flash meski alamat jalannya (VMA) di SRAM (Yiu, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Definisikan blok <code>MEMORY { FLASH ... RAM ... }</code>. 2. Petakan <code>.isr_vector</code> paling depan di Flash. 3. Ekspor simbol <code>_sbss/_ebss</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Memahami skrip linker wajib saat membagi Flash untuk <strong>bootloader</strong> kustom atau menempatkan fungsi cepat di dalam <code>ITCM/SRAM</code>. Latihan: sebutkan perbedaan antara alamat <em>LMA</em> dan <em>VMA</em> pada seksi <code>.data</code>.</p>
  <h4>Batas Cakupan</h4><p>Jembatan langsung dari peta memori Buku 59. Fokus pada tipe bilangan bulat fixed-width dan konversi aman; aritmetika fixed-point/Q15 serta floating-point dibahas pada Bab 8.</p>
  <h4>Keterkaitan</h4><p>Digunakan pada analisis map file Bab 2/E.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan nilai ukuran RAM melebihi spesifikasi fisik chip di dalam linker script.</p>
  </details>
  <details>
  <summary><h3>E. Membaca Map File dan Perintah <code>size</code></h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menganalisis pemakaian Flash dan SRAM secara presisi dari hasil keluaran linker.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis pemakaian Flash dan SRAM secara presisi dari hasil keluaran linker.</p>
  <h4>Poin bahasan</h4><p>Perintah <code>arm-none-eabi-size firmware.elf</code> mencetak total tiga kolom: <strong><code>text</code></strong> (kode + konstanta di Flash), <strong><code>data</code></strong> (global bernilai awal di Flash &amp; SRAM), dan <strong><code>bss</code></strong> (global nol di SRAM). <strong>Map file</strong> merinci ukuran tiap fungsi dan variabel.</p>
  <h4>Definisi &amp; notasi</h4><p>Total Flash ≈ <code>text + data</code>; Total SRAM ≈ <code>data + bss</code> (belum termasuk puncak stack/heap) (Barr &amp; Massa, 2006).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Jalankan <code>size firmware.elf</code> → <code>text=24.500</code>, <code>data=420</code>, <code>bss=3.200</code>. 2. Flash terpakai <code>24.920 B</code>, SRAM statis <code>3.620 B</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Memantau <code>.map</code> pada setiap rilis mencegah pertumbuhan ukuran firmware diam-diam akibat pustaka matematika berat. Latihan: hitung total Flash dan SRAM statis jika <code>text=40.000</code>, <code>data=1.024</code>, dan <code>bss=8.192</code>.</p>
  <h4>Batas Cakupan</h4><p>Alat kendali anggaran memori. Fokus pada tipe bilangan bulat fixed-width dan konversi aman; aritmetika fixed-point/Q15 serta floating-point dibahas pada Bab 8.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 6 tentang memori.</p>
  <h4>Kesalahan umum</h4><p>Melupakan pemakaian <code>.data</code> saat menghitung total konsumsi memori Flash.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Pointer, Alamat Memori, dan Akses Register</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguasai manipulasi pointer secara aman untuk mengakses buffer dan register perangkat keras <em>memory-mapped</em>.</p>
  <details>
  <summary><h3>A. Konsep Dasar Pointer, Dereferensi, dan Aritmetika Pointer</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memahami bagaimana pointer menyimpan alamat memori dan cara langkah penambahannya mengikuti ukuran tipe.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami bagaimana pointer menyimpan alamat memori dan cara langkah penambahannya mengikuti ukuran tipe.</p>
  <h4>Poin bahasan</h4><p><strong>Pointer</strong> adalah variabel penyimpan alamat memori (<code>sizeof(ptr) = 4 byte</code> pada ARM 32-bit). Menambah <code>p + 1</code> tidak selalu menambah 1 byte, melainkan menambah <code>sizeof(*p)</code> byte.</p>
  <h4>Definisi &amp; notasi</h4><p>Alamat efektif <code>p + n = addr(p) + n × sizeof(*p)</code> (Kernighan &amp; Ritchie, 1988).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. <code>uint32_t *p = (uint32_t*)0x20000000</code>. 2. <code>p + 1</code> menunjuk ke <code>0x20000004</code> (naik 4 byte, bukan 1 byte).</p>
  <h4>Contoh &amp; latihan</h4><p>Kesalahan paling sering saat membaca register adalah menambahkan offset byte ke pointer <code>uint32_t*</code> sehingga melompat 4× terlalu jauh. Latihan: berapa alamat <code>q + 3</code> jika <code>uint16_t *q = (uint16_t*)0x20001000</code>?</p>
  <h4>Batas Cakupan</h4><p>Dasar navigasi buffer dan register. Fokus pada pointer, alignment, dan strict aliasing pada buffer byte; larangan type-punning union dibahas pada Bab 5/C.</p>
  <h4>Keterkaitan</h4><p>Dipakai pada DMA dan protokol serial Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Melakukan penambahan offset byte langsung pada pointer bertipe <code>uint32_t*</code>.</p>
  </details>
  <details>
  <summary><h3>B. Pointer <code>const</code>, <code>NULL</code> Check, dan MISRA C:2025 Rule 11.11</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menulis kontrak fungsi aman yang mencegah modifikasi data tak disengaja dan dereferensi alamat nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menulis kontrak fungsi aman yang mencegah modifikasi data tak disengaja dan dereferensi alamat nol.</p>
  <h4>Poin bahasan</h4><p>Tandai parameter buffer baca-saja dengan <code>const uint8_t *buf</code>. Selalu periksa pointer terhadap <code>NULL</code> secara eksplisit (<code>if (ptr != NULL)</code>) sesuai aturan terbaru <strong>MISRA C:2025 Rule 11.11</strong> (bukan <code>if (ptr)</code> implisit).</p>
  <h4>Definisi &amp; notasi</h4><p>Dereferensi pointer <code>NULL</code> (<code>0x00000000</code>) pada Cortex-M membaca tabel vektor atau memicu <em>HardFault</em> seketika (MISRA, 2025).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gunakan signature <code>void send_buf(const uint8_t *buf, size_t len)</code>. 2. Di baris awal: <code>if (buf == NULL) return;</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Pemeriksaan eksplisit <code>ptr != NULL</code> meningkatkan keterbacaan dan kepatuhan analisis statis pada firmware kritis. Latihan: bedakan makna antara <code>const uint8_t *p</code> dan <code>uint8_t * const p</code>.</p>
  <h4>Batas Cakupan</h4><p>Keamanan fungsi dan antarmuka modul. Fokus pada pointer, alignment, dan strict aliasing pada buffer byte; larangan type-punning union dibahas pada Bab 5/C.</p>
  <h4>Keterkaitan</h4><p>Menunjang standar MISRA Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menulis fungsi pengirim paket tanpa memeriksa apakah pointer sumber bernilai <code>NULL</code>.</p>
  </details>
  <details>
  <summary><h3>C. Mengakses Register Periferal dengan Pointer dan <code>struct</code></h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memetakan alamat dasar perangkat keras menjadi struktur bahasa C yang rapi seperti CMSIS.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan alamat dasar perangkat keras menjadi struktur bahasa C yang rapi seperti CMSIS.</p>
  <h4>Poin bahasan</h4><p>Daripada menulis banyak makro <code>#define REG_ADDR</code>, pustaka modern seperti CMSIS memetakan blok register berurutan ke dalam satu <strong><code>typedef struct</code></strong> beralamat base periferal.</p>
  <h4>Definisi &amp; notasi</h4><p>Jarak setiap field <code>struct</code> wajib tepat mencerminkan offset register di Reference Manual tanpa <em>padding</em> tersembunyi (Yiu, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Definisikan struct dengan field <code>volatile uint32_t</code> berurutan. 2. Definisikan <code>#define GPIOA ((GPIO_TypeDef*)0x40020000U)</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Gaya CMSIS ini memungkinkan auto-complete di IDE dan pemeriksaan tipe ketat di waktu kompilasi. Latihan: mengapa field register <em>reserved</em> di tengah blok periferal tetap harus dideklarasikan sebagai <code>uint32_t reserved[N]</code>?</p>
  <h4>Batas Cakupan</h4><p>Standar industri penulisan driver MCU. Fokus pada pointer, alignment, dan strict aliasing pada buffer byte; larangan type-punning union dibahas pada Bab 5/C.</p>
  <h4>Keterkaitan</h4><p>Menerapkan peta memori Buku 59.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan field <em>reserved</em> sehingga alamat seluruh register di bawahnya ikut bergeser salah.</p>
  </details>
  <details>
  <summary><h3>D. Function Pointer untuk Tabel Callback dan State Machine</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menerapkan pointer fungsi untuk memisahkan driver tingkat rendah dari logika aplikasi atas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan pointer fungsi untuk memisahkan driver tingkat rendah dari logika aplikasi atas.</p>
  <h4>Poin bahasan</h4><p><strong>Function pointer</strong> menyimpan alamat awal kode fungsi sehingga modul driver (misal timer/UART) dapat memanggil fungsi <em>callback</em> milik aplikasi tanpa ketergantungan sirkular.</p>
  <h4>Definisi &amp; notasi</h4><p>Sintaks dasar: <code>typedef void (*cb_t)(uint32_t val);</code>, selalu cek <code>!= NULL</code> sebelum pemanggilan (Barr &amp; Massa, 2006).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Deklarasikan <code>static cb_t user_cb = NULL;</code>. 2. Registrasikan fungsi aplikasi. 3. Di ISR: <code>if (user_cb != NULL) user_cb(data);</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Tabel pointer fungsi juga sangat bersih dipakai membangun <em>Finite State Machine</em> (FSM) daripada blok <code>switch-case</code> raksasa. Latihan: sebutkan bahaya memanggil <code>user_cb()</code> sebelum mengecek nilainya bukan <code>NULL</code>.</p>
  <h4>Batas Cakupan</h4><p>Pola arsitektur driver yang lentur. Fokus pada pointer, alignment, dan strict aliasing pada buffer byte; larangan type-punning union dibahas pada Bab 5/C.</p>
  <h4>Keterkaitan</h4><p>Diterapkan pada FSM Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Melompat ke function pointer tak terinisialisasi (bernilai <code>0</code> atau acak) yang memicu <em>HardFault</em>.</p>
  </details>
  <details>
  <summary><h3>E. Endianness (Little-Endian vs Big-Endian) dan Serialization</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghindari bug pertukaran urutan byte saat mengirim bilangan 16/32-bit lewat UART, SPI, atau CAN.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari bug pertukaran urutan byte saat mengirim bilangan 16/32-bit lewat UART, SPI, atau CAN.</p>
  <h4>Poin bahasan</h4><p>ARM Cortex-M umumnya bekerja secara <strong>little-endian</strong> (byte terkecil / LSB berada di alamat terendah). Banyak protokol jaringan (<em>network byte order</em>) memakai <strong>big-endian</strong> (MSB terlebih dahulu).</p>
  <h4>Definisi &amp; notasi</h4><p>Gunakan operasi geser bit eksplisit (geser kanan 8 bit dan masking <code>0xFFU</code>) daripada <em>type-punning pointer</em> saat menyusun paket protokol (ISO/IEC, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pecah <code>uint16_t x = 0x1234</code> big-endian: <code>buf[0] = (uint8_t)(x &gt;&gt; 8); buf[1] = (uint8_t)(x &amp; 0xFFU);</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Metode geser bit eksplisit 100% portabel, bebas masalah <em>unaligned access</em>, dan aman dari pelanggaran <em>strict aliasing</em>. Latihan: bagaimana urutan byte <code>0x12345678</code> di SRAM little-endian dari alamat terendah ke tertinggi?</p>
  <h4>Batas Cakupan</h4><p>Kunci keandalan protokol komunikasi. Fokus pada pointer, alignment, dan strict aliasing pada buffer byte; larangan type-punning union dibahas pada Bab 5/C.</p>
  <h4>Keterkaitan</h4><p>Digunakan pada komunikasi Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Melakukan <code>*(uint32_t*)&amp;buf[1]</code> yang rawan memicu <em>UsageFault</em> akibat alamat tidak sejajar 4-byte.</p>
  </details>
  <details>
  <summary><h3>F. Koreksi Strict Aliasing dan Akses Memori Aman</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghindari optimasi kompiler tak terduga saat mengonversi pointer antar tipe berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari optimasi kompiler tak terduga saat mengonversi pointer antar tipe berbeda.</p>
  <h4>Poin bahasan</h4><p>Standar C melarang mengakses satu objek memakai pointer bertipe tidak kompatibel (<strong>strict aliasing</strong>). Pelanggaran sering muncul saat melakukan <em>cast</em> buffer <code>uint8_t*</code> ke <code>uint32_t*</code> atau <code>float*</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Gunakan <strong><code>memcpy()</code></strong> untuk menyalin byte mentah ke variabel bertipe lain secara 100% aman dan portabel (ISO/IEC, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hindari <code>uint32_t v = *(uint32_t*)&amp;buf[i];</code>. 2. Ganti dengan <code>memcpy(&amp;v, &amp;buf[i], sizeof(v));</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Selain kebal pelanggaran strict aliasing, <code>memcpy()</code> juga bebas masalah <em>unaligned access</em> pada Cortex-M0+. Latihan: mengapa <code>uint8_t*</code> selalu diizinkan mengakses objek tipe apa pun di C?</p>
  <h4>Batas Cakupan</h4><p>Keamanan optimasi pointer tingkat lanjut. Fokus pada pointer, alignment, dan strict aliasing pada buffer byte; larangan type-punning union dibahas pada Bab 5/C.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 5 tentang <code>union</code>.</p>
  <h4>Kesalahan umum</h4><p>Memakai pointer casting mentah untuk membaca angka <code>float</code> dari tengah paket UART.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Qualifier volatile, const, dan static</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas tiga kata kunci terpenting Embedded C yang mengatur optimasi kompiler, lokasi memori, dan lingkup simbol.</p>
  <details>
  <summary><h3>A. Cara Kerja <code>volatile</code> pada Register dan Flag ISR</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memaksa kompiler selalu membaca ulang atau menulis ke alamat fisik tanpa menyimpannya di cache register CPU.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memaksa kompiler selalu membaca ulang atau menulis ke alamat fisik tanpa menyimpannya di cache register CPU.</p>
  <h4>Poin bahasan</h4><p><strong><code>volatile</code></strong> memberi tahu kompiler bahwa nilai sebuah objek dapat berubah kapan saja dari luar alur kode saat ini (oleh perangkat keras MMIO, DMA, atau ISR). Tanpanya, optimasi <code>-O2</code> bisa menghapus loop tunggu.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap register periferal dan variabel global yang diubah di dalam ISR wajib diberi qualifier <code>volatile</code> (Barr &amp; Massa, 2006).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Flag: <code>static volatile uint8_t rx_ready = 0U;</code>. 2. ISR menulis <code>rx_ready = 1U;</code>. 3. Main loop membaca ulang setiap iterasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Ingat bahwa <code>volatile</code> <strong>tidak</strong> menjamin atomisitas maupun urutan memori multi-core; untuk variabel 64-bit tetap perlu <em>critical section</em>. Latihan: mengapa loop <code>while(flag == 0)</code> sering berubah jadi macet abadi pada <code>-O2</code> tanpa <code>volatile</code>?</p>
  <h4>Batas Cakupan</h4><p>Syarat mutlak keandalan Embedded C. Fokus pada qualifier C pada target tertanam; tata letak memori fisik Flash/SRAM oleh linker dibahas pada Bab 6 dan 7.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan ISR Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengira <code>volatile</code> otomatis membuat operasi <code>counter++</code> kebal terhadap <em>race condition</em>.</p>
  </details>
  <details>
  <summary><h3>B. Bahaya Komputasi dengan <code>volatile</code> Ganda dan Pola Snapshot</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menjaga efisiensi serta konsistensi ketika membaca variabel <code>volatile</code> lebih dari sekali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjaga efisiensi serta konsistensi ketika membaca variabel <code>volatile</code> lebih dari sekali.</p>
  <h4>Poin bahasan</h4><p>Jika sebuah variabel <code>volatile</code> dibaca dua kali dalam satu ekspresi, nilainya bisa berubah di tengah-tengah oleh ISR. Salin terlebih dahulu ke variabel lokal sementara (<strong>snapshot</strong>) sebelum dihitung.</p>
  <h4>Definisi &amp; notasi</h4><p>Menyalin sekali <code>uint32_t snap = tick_ms;</code> menjamin nilai konsisten sekaligus menghemat akses memori berulang (Valvano, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Buat salinan <code>uint32_t cur = adc_raw;</code>. 2. Gunakan <code>cur</code> untuk seluruh perhitungan filter dan perbandingan batas.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sensor 32-bit yang diperbarui lewat interupsi frekuensi tinggi, pola <em>snapshot</em> mencegah kondisi aneh (<code>cur &lt; min</code> tapi lalu <code>cur &gt; max</code>). Latihan: sebutkan dampak memanggil fungsi matematika memakai argumen <code>volatile</code> langsung.</p>
  <h4>Batas Cakupan</h4><p>Teknik penulisan kode bersih bebas race. Fokus pada qualifier C pada target tertanam; tata letak memori fisik Flash/SRAM oleh linker dibahas pada Bab 6 dan 7.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 7 tentang atomisitas.</p>
  <h4>Kesalahan umum</h4><p>Mengira dua pembacaan berurutan <code>if (x &gt; 0 &amp;&amp; x &lt; 10)</code> selalu melihat nilai <code>x</code> sama.</p>
  </details>
  <details>
  <summary><h3>C. Pemanfaatan <code>const</code> untuk Menyimpan Tabel di Flash</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghemat SRAM berharga dengan menempatkan konstanta dan lookup table permanen di memori program.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghemat SRAM berharga dengan menempatkan konstanta dan lookup table permanen di memori program.</p>
  <h4>Poin bahasan</h4><p>Variabel global atau <code>static</code> yang diberi <strong><code>const</code></strong> dipetakan linker ke seksi <strong><code>.rodata</code></strong> di dalam memori <strong>Flash</strong> (tidak disalin ke SRAM). Sangat efektif untuk tabel sinus, font LCD, dan koefisien filter.</p>
  <h4>Definisi &amp; notasi</h4><p>Penempatan <code>const</code> di Flash langsung membebaskan 100% ruang SRAM dari data tetap tersebut (Yiu, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Deklarasikan <code>static const uint16_t cal_lut[64] = { ... };</code>. 2. Cek <code>.map</code> → masuk seksi <code>.rodata</code> (Flash).</p>
  <h4>Contoh &amp; latihan</h4><p>Memakai <code>const</code> juga membantu kompiler menolak penulisan tak sengaja ke tabel parameter kalibrasi. Latihan: di mana lokasi penyimpanan variabel lokal <code>static const</code> dibanding variabel <code>const</code> otomatis?</p>
  <h4>Batas Cakupan</h4><p>Optimalisasi pemakaian SRAM mikro. Fokus pada qualifier C pada target tertanam; tata letak memori fisik Flash/SRAM oleh linker dibahas pada Bab 6 dan 7.</p>
  <h4>Keterkaitan</h4><p>Menunjang manajemen memori Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Lupa menambahkan <code>const</code> pada array font bitmap 8 KB sehingga menghabiskan seluruh SRAM.</p>
  </details>
  <details>
  <summary><h3>D. Kata Kunci <code>static</code> untuk Enkapsulasi Modul</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membatasi visibilitas fungsi dan variabel internal agar tidak mencemari ruang nama global.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membatasi visibilitas fungsi dan variabel internal agar tidak mencemari ruang nama global.</p>
  <h4>Poin bahasan</h4><p>Di luar fungsi, <strong><code>static</code></strong> membuat variabel atau fungsi bersifat <em>private</em> hanya di dalam berkas <code>.c</code> tersebut (<em>internal linkage</em>). Di dalam fungsi, <strong><code>static</code></strong> menyimpan nilainya di SRAM antar pemanggilan.</p>
  <h4>Definisi &amp; notasi</h4><p>Pembatasan ruang nama menekan benturan simbol linker dan mencegah modul luar merusak status internal driver (MISRA, 2025).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Deklarasikan state internal sebagai <code>static uint32_t state;</code>. 2. Ekspos hanya fungsi publik di berkas <code>.h</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Menjadikan semua fungsi pembantu <code>static</code> juga memberi peluang kompiler melakukan <em>inlining</em> lebih agresif di <code>-Os/-O2</code>. Latihan: apa perbedaan <code>static</code> di luar fungsi versus di dalam fungsi?</p>
  <h4>Batas Cakupan</h4><p>Fondasi arsitektur modular bersih. Fokus pada qualifier C pada target tertanam; tata letak memori fisik Flash/SRAM oleh linker dibahas pada Bab 6 dan 7.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 13 tentang modularitas.</p>
  <h4>Kesalahan umum</h4><p>Mendeklarasikan semua variabel bantu sebagai global terbuka tanpa <code>static</code>.</p>
  </details>
  <details>
  <summary><h3>E. Kombinasi <code>const volatile</code> untuk Register Read-Only</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menggambarkan register perangkat keras yang nilainya berubah mandiri namun dilarang ditulis firmware.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggambarkan register perangkat keras yang nilainya berubah mandiri namun dilarang ditulis firmware.</p>
  <h4>Poin bahasan</h4><p>Register status perangkat keras (misal <code>ADC-&gt;DR</code> atau <code>UART-&gt;SR</code>) dapat berubah sendiri akibat kejadian fisik, namun kode C tidak boleh menulis ke sana. Gabungan <strong><code>const volatile</code></strong> merepresentasikan hal tersebut secara tepat.</p>
  <h4>Definisi &amp; notasi</h4><p>Qualifiers dapat digabung: <code>volatile</code> mencegah caching nilai, <code>const</code> melarang penulisan lewat kode C (Kernighan &amp; Ritchie, 1988).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tulis <code>#define ADC_DR (*(const volatile uint32_t*)0x4001204CU)</code>. 2. Penulisan tak sengaja <code>ADC_DR = 0;</code> ditolak kompiler.</p>
  <h4>Contoh &amp; latihan</h4><p>Pola ini sangat efektif membuat kontrak akses register jelas sejak tahap kompilasi. Latihan: sebutkan satu contoh register di mikrokontroler yang tepat diberi tipe <code>const volatile</code>.</p>
  <h4>Batas Cakupan</h4><p>Presisi semantik antarmuka register. Fokus pada qualifier C pada target tertanam; tata letak memori fisik Flash/SRAM oleh linker dibahas pada Bab 6 dan 7.</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan qualifiers Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Memakai <code>const</code> saja tanpa <code>volatile</code> untuk register status perangkat keras.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Operasi Bitwise, Bit-Field, dan Union</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas teknik mengeset, membersihkan, membalik, serta menguji bit tunggal register secara presisi dan aman.</p>
  <details>
  <summary><h3>A. Lima Pola Emas Manipulasi Bit (Set, Clear, Toggle, Test, Mask)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menulis operasi bit tunggal dan multi-bit dengan idiom standar bebas bug.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menulis operasi bit tunggal dan multi-bit dengan idiom standar bebas bug.</p>
  <h4>Poin bahasan</h4><p>Pengaturan periferal mengandalkan empat operator bitwise: <strong><code>|</code></strong> (OR set), <strong><code>&amp; ~</code></strong> (AND NOT clear), <strong><code>^</code></strong> (XOR toggle), dan <strong><code>&amp;</code></strong> (test). Selalu gunakan konstanta tak bertanda (<code>1U</code>) sebelum menggeser bit.</p>
  <h4>Definisi &amp; notasi</h4><p>Sesuai <strong>MISRA C:2025</strong>, menggeser nilai bertanda negatif adalah <em>undefined behavior</em> — selalu pakai basis <code>1U</code> (MISRA, 2025).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Set bit 3: <code>reg |= (1U &lt;&lt; 3);</code>. 2. Clear bit 3: <code>reg &amp;= ~(1U &lt;&lt; 3);</code>. 3. Toggle bit 3: <code>reg ^= (1U &lt;&lt; 3);</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk mengubah field 3-bit, bersihkan dahulu dengan mask lebar <code>~(0x7U &lt;&lt; pos)</code> baru tulis nilai baru dengan OR. Latihan: tulis ekspresi aman untuk mengubah bit 4–5 menjadi nilai biner <code>10</code>.</p>
  <h4>Batas Cakupan</h4><p>Keterampilan wajib harian Embedded C. Fokus pada struct, union, dan bit-field portabel; aturan akses pointer/aliasing dan memcpy() merujuk pada Bab 3/F.</p>
  <h4>Keterkaitan</h4><p>Digunakan di semua driver Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menulis <code>reg = (1U &lt;&lt; 3);</code> ketika berniat hanya menyalakan bit 3 tanpa mengganggu bit lainnya.</p>
  </details>
  <details>
  <summary><h3>B. Risiko Portabilitas Struct Bit-Field pada Register</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memahami mengapa urutan bit di dalam <em>C bit-field</em> bergantung kompiler dan tidak selalu cocok untuk protokol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami mengapa urutan bit di dalam <em>C bit-field</em> bergantung kompiler dan tidak selalu cocok untuk protokol.</p>
  <h4>Poin bahasan</h4><p>Bahasa C mengizinkan <code>uint32_t mode : 2;</code>, namun <strong>standar C tidak menjamin urutan bit</strong> (LSB-first vs MSB-first) maupun lebar instruksi baca-tulis yang dihasilkan kompiler.</p>
  <h4>Definisi &amp; notasi</h4><p>Akses register memakai shift + mask eksplisit 100% deterministik dan portabel lintas kompiler GCC/Clang/IAR (ISO/IEC, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hindari bit-field langsung untuk bingkai paket komunikasi luar. 2. Gunakan shift-mask eksplisit <code>(val &gt;&gt; 2) &amp; 0x3U</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Bit-field tetap nyaman dipakai untuk bendera logika murni internal di RAM bila mengutamakan penghematan byte. Latihan: sebutkan dua alasan menghindari bit-field pada pemetaan register perangkat keras lintas kompiler.</p>
  <h4>Batas Cakupan</h4><p>Pencegahan bug portabilitas halus. Fokus pada struct, union, dan bit-field portabel; aturan akses pointer/aliasing dan memcpy() merujuk pada Bab 3/F.</p>
  <h4>Keterkaitan</h4><p>Menunjang standar MISRA Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengirim langsung struct bit-field melalui UART ke sistem komputer berarsitektur berbeda.</p>
  </details>
  <details>
  <summary><h3>C. Bahaya Membaca Anggota Union Tidak Aktif (MISRA C:2025 Rule 19.3)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghindari perilaku tak terdefinisi saat memanfaatkan <code>union</code> untuk konversi tipe mentah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari perilaku tak terdefinisi saat memanfaatkan <code>union</code> untuk konversi tipe mentah.</p>
  <h4>Poin bahasan</h4><p><strong><code>union</code></strong> menempatkan beberapa anggota di alamat memori sama. Aturan terbaru <strong>MISRA C:2025 Rule 19.3</strong> secara tegas melarang membaca anggota <em>union</em> selain anggota yang terakhir kali ditulis (<em>inactive member</em>).</p>
  <h4>Definisi &amp; notasi</h4><p>Alternatif standar dan 100% legal untuk menyalin byte mentah ke <code>float</code> atau <code>uint32_t</code> adalah fungsi <strong><code>memcpy()</code></strong> (MISRA, 2025).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hindari pola <em>union type-punning</em> (<code>u.f = x; return u.u32;</code>). 2. Ganti dengan <code>memcpy(&amp;u32, &amp;f, sizeof(u32));</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Kompiler modern seperti GCC/Clang pada <code>-O2</code> mengoptimalkan <code>memcpy()</code> 4 byte langsung menjadi satu instruksi register tunggal tanpa penalti kecepatan. Latihan: mengapa <code>memcpy()</code> lebih aman daripada <em>union</em>?</p>
  <h4>Batas Cakupan</h4><p>Kepatuhan standar C modern dan MISRA C:2025. Fokus pada struct, union, dan bit-field portabel; aturan akses pointer/aliasing dan memcpy() merujuk pada Bab 3/F.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pembahasan strict aliasing Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Memakai <code>union</code> untuk menafsirkan ulang byte paket jaringan ke struct <em>floating-point</em> secara sembarangan.</p>
  </details>
  <details>
  <summary><h3>D. Akses Bit Atomik versus Read-Modify-Write</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengatasi potensi korupsi data ketika main loop dan ISR sama-sama mengubah bit di satu register.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengatasi potensi korupsi data ketika main loop dan ISR sama-sama mengubah bit di satu register.</p>
  <h4>Poin bahasan</h4><p>Pola <code>reg |= MASK</code> dijalankan dalam tiga langkah mesin: <em>baca → ubah → tulis</em>. Jika ISR memotong di antara baca dan tulis, perubahan ISR akan langsung tertimpa hilang.</p>
  <h4>Definisi &amp; notasi</h4><p>Gunakan register set/reset atomik seperti <strong><code>BSRR</code></strong> atau bungkus dalam <em>critical section</em> singkat (Yiu, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Untuk pin GPIO STM32 → pakai <code>GPIOx-&gt;BSRR</code>. 2. Untuk register umum → matikan interupsi sesaat, ubah bit, nyalakan lagi.</p>
  <h4>Contoh &amp; latihan</h4><p>Teknik atomik sederhana ini menghilangkan bug paling sulit direproduksi yang hanya muncul sekali dalam ribuan siklus. Latihan: gambarkan kronologi terjadinya <em>lost update</em> pada <code>reg |=</code> tanpa proteksi.</p>
  <h4>Batas Cakupan</h4><p>Keamanan konkurensi level register. Fokus pada struct, union, dan bit-field portabel; aturan akses pointer/aliasing dan memcpy() merujuk pada Bab 3/F.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pembahasan Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan <em>critical section</em> ketika tugas utama dan ISR memodifikasi register status bersama.</p>
  </details>
  <details>
  <summary><h3>E. Membungkus Shift-Mask ke dalam Inline Helper</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menjaga kejelasan kode aplikasi tanpa mengorbankan kinerja instruksi bit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjaga kejelasan kode aplikasi tanpa mengorbankan kinerja instruksi bit.</p>
  <h4>Poin bahasan</h4><p>Untuk menghindari baris penuh operasi bit yang sulit dibaca, bungkus ke dalam fungsi <code>static inline</code> bernama jelas seperti <code>reg_set_field()</code> atau <code>bit_is_set()</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi <code>static inline</code> tetap terurai menjadi instruksi tunggal tanpa biaya panggilan fungsi di tingkat optimasi <code>-Os/-O2</code> (Barr &amp; Massa, 2006).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tulis <code>static inline uint8_t is_bit_set(uint32_t r, uint8_t b)</code>. 2. Uji <code>(r &amp; (1U &lt;&lt; b)) != 0U</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Gaya penulisan ini memudahkan tim peninjau kode memverifikasi kebenaran bit tanpa membuka ulang halaman tabel datasheet. Latihan: buat fungsi <code>static inline</code> untuk membersihkan satu bit ke nol.</p>
  <h4>Batas Cakupan</h4><p>Praktik keterbacaan kode profesional. Fokus pada struct, union, dan bit-field portabel; aturan akses pointer/aliasing dan memcpy() merujuk pada Bab 3/F.</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan bitwise Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menyebar angka ajaib heksadesimal (<code>0x482A</code>) langsung di seluruh file aplikasi tanpa nama bermakna.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Tata Letak Memori: Stack, Heap, .data, dan .bss</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas pembagian memori runtime agar program bebas dari stack overflow dan kebocoran heap.</p>
  <details>
  <summary><h3>A. Anatomi Segmen Memori Runtime Mikrokontroler</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memetakan lokasi tiap jenis variabel C ke dalam Flash dan SRAM fisik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan lokasi tiap jenis variabel C ke dalam Flash dan SRAM fisik.</p>
  <h4>Poin bahasan</h4><p>Tiga wilayah utama SRAM: <strong><code>.data</code></strong> (global/static bernilai awal ≠ 0), <strong><code>.bss</code></strong> (global/static bernilai 0), dan area bebas yang dibagi oleh <strong>stack</strong> (tumbuh turun) serta <strong>heap</strong> (tumbuh naik).</p>
  <h4>Definisi &amp; notasi</h4><p>Total konsumsi SRAM tidak boleh melebihi batas fisik sehingga stack dan <code>.bss</code>/heap tidak pernah bersinggungan (Yiu, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. <code>const char s[]</code> → Flash (<code>.rodata</code>). 2. <code>int a = 5;</code> → <code>.data</code>. 3. <code>int b;</code> → <code>.bss</code>. 4. <code>int c;</code> lokal → stack/register.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengetahui di mana tiap variabel tinggal membuat pengembang langsung tahu cara memangkas pemakaian RAM saat memori hampir penuh. Latihan: ke segmen mana array global <code>static uint8_t log[512] = {0};</code> ditempatkan?</p>
  <h4>Batas Cakupan</h4><p>Peta mental wajib setiap pemrogram C. Fokus pada penempatan segmen memori (.data, .bss, stack, heap); sintaks skrip linker .ld diperdalam pada Bab 7.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 2/D tentang linker script.</p>
  <h4>Kesalahan umum</h4><p>Mengira variabel global tak diinisialisasi berisi angka acak alih-alih nol (<code>.bss</code>).</p>
  </details>
  <details>
  <summary><h3>B. Analisis Stack Frame dan Deteksi Stack Overflow</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghitung konsumsi stack maksimum serta mendeteksi luapan sebelum merusak variabel lain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung konsumsi stack maksimum serta mendeteksi luapan sebelum merusak variabel lain.</p>
  <h4>Poin bahasan</h4><p>Setiap panggilan fungsi mendorong parameter, alamat kembali (<code>LR</code>), dan variabel lokal ke <strong>stack</strong>. Jika tumpukan tumbuh menabrak batas bawah, ia diam-diam menimpa area <code>.bss</code> atau memicu <em>HardFault</em>.</p>
  <h4>Definisi &amp; notasi</h4><p>Teknik <strong>stack painting</strong> mengisi seluruh area stack dengan pola tetap (misal <code>0xDEADBEEF</code>) saat startup untuk mengukur puncak pemakaian (Valvano, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Isi stack awal dengan <code>0xA5A5A5A5</code>. 2. Jalankan skenario beban terberat. 3. Hitung sisa byte yang belum berubah.</p>
  <h4>Contoh &amp; latihan</h4><p>Sisakan minimal <strong><code>25%–30%</code> margin kosong</strong> pada stack puncak untuk menampung interupsi bersarang terburuk. Latihan: sebutkan dua kesalahan penulisan C yang paling cepat memicu <em>stack overflow</em>.</p>
  <h4>Batas Cakupan</h4><p>Verifikasi keamanan memori nyata. Fokus pada penempatan segmen memori (.data, .bss, stack, heap); sintaks skrip linker .ld diperdalam pada Bab 7.</p>
  <h4>Keterkaitan</h4><p>Terkait dengan MPU guard Buku 59.</p>
  <h4>Kesalahan umum</h4><p>Memakai fungsi rekursif tanpa batas kedalaman pada mikrokontroler ber-RAM kecil.</p>
  </details>
  <details>
  <summary><h3>C. Mengapa <code>malloc()</code> dan Heap Dihindari pada Sistem Kritis</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memahami risiko fragmentasi, latensi tak menentu, dan larangan MISRA terhadap memori dinamis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami risiko fragmentasi, latensi tak menentu, dan larangan MISRA terhadap memori dinamis.</p>
  <h4>Poin bahasan</h4><p><strong>Heap</strong> (<code>malloc</code>/<code>free</code>) sangat mudah mengalami <strong>fragmentasi eksternal</strong> setelah siklus alokasi-pembebasan berulang, sehingga gagal mengalokasikan blok meski total byte bebas masih cukup.</p>
  <h4>Definisi &amp; notasi</h4><p><strong>MISRA C:2025 D4.12</strong> secara tegas melarang penggunaan alokasi memori dinamis pada sistem kritis (MISRA, 2025).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ganti <code>malloc(128)</code> dengan buffer pool statis <code>static uint8_t pool[8][128];</code>. 2. Kelola lewat flag pemakaian.</p>
  <h4>Contoh &amp; latihan</h4><p>Pola <em>static memory pool</em> menawarkan fleksibilitas mirip alokasi dinamis namun dengan waktu O(1) yang 100% deterministik. Latihan: mengapa <code>free()</code> pada MCU tanpa MMU tidak selalu dapat mengembalikan ruang besar utuh?</p>
  <h4>Batas Cakupan</h4><p>Kunci keandalan operasi jangka panjang. Fokus pada penempatan segmen memori (.data, .bss, stack, heap); sintaks skrip linker .ld diperdalam pada Bab 7.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 1 tentang determinisme.</p>
  <h4>Kesalahan umum</h4><p>Memanggil <code>malloc()</code> di dalam loop komunikasi tanpa pernah memeriksa nilai kembali <code>NULL</code>.</p>
  </details>
  <details>
  <summary><h3>D. Alignment Memori dan Struct Padding</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Meminimalkan ruang terbuang akibat penyelipan byte kosong otomatis oleh kompiler di dalam <code>struct</code>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Meminimalkan ruang terbuang akibat penyelipan byte kosong otomatis oleh kompiler di dalam <code>struct</code>.</p>
  <h4>Poin bahasan</h4><p>Pada prosesor 32-bit, tipe <code>uint32_t</code> idealnya ditempatkan di alamat kelipatan 4 byte. Kompiler menyisipkan <strong>padding</strong> kosong antar field kecil dan besar untuk menjaga kecepatan akses.</p>
  <h4>Definisi &amp; notasi</h4><p>Mengurutkan field dari <strong>terbesar ke terkecil</strong> (<code>uint32_t → uint16_t → uint8_t</code>) sering menghemat puluhan persen RAM tanpa atribut <em>packed</em> (Barr &amp; Massa, 2006).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Struct acak <code>{uint8_t a; uint32_t b; uint8_t c;}</code> = <strong><code>12 byte</code></strong>. 2. Diurutkan <code>{uint32_t b; uint8_t a; uint8_t c;}</code> = <strong><code>8 byte</code></strong>.</p>
  <h4>Contoh &amp; latihan</h4><p>Hindari <code>__attribute__((packed))</code> kecuali benar-benar wajib, karena akses tak sejajar melambat dan berisiko memicu fault di Cortex-M0/M0+. Latihan: hitung ukuran struct <code>{uint16_t x; uint32_t y; uint8_t z;}</code> sebelum dan sesudah diurutkan.</p>
  <h4>Batas Cakupan</h4><p>Optimasi struktur data hemat RAM. Fokus pada penempatan segmen memori (.data, .bss, stack, heap); sintaks skrip linker .ld diperdalam pada Bab 7.</p>
  <h4>Keterkaitan</h4><p>Melengkapi serialisasi Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan <code>__packed</code> di semua struct aplikasi sehingga menurunkan kecepatan akses CPU.</p>
  </details>
  <details>
  <summary><h3>E. Verifikasi Batas Array dan Buffer Overflow</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mencegah penulisan melampaui ujung array yang merusak variabel tetangga atau stack frame.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah penulisan melampaui ujung array yang merusak variabel tetangga atau stack frame.</p>
  <h4>Poin bahasan</h4><p>Bahasa C tidak melakukan pemeriksaan batas array otomatis saat waktu jalan. Selalu kirim ukuran kapasitas maksimum bersama pointer ke setiap fungsi pemroses string atau buffer.</p>
  <h4>Definisi &amp; notasi</h4><p>Sesuai <strong>MISRA C:2025 D4.11</strong>, periksa selalu validitas panjang dan indeks sebelum menyalin data ke buffer tujuan (MISRA, 2025).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hindari <code>strcpy()</code> dan <code>sprintf()</code>. 2. Selalu gunakan <code>strncpy()</code> atau <code>snprintf(buf, sizeof(buf), ...)</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Satu bug <em>off-by-one</em> (<code>i &lt;= LEN</code> alih-alih <code>i &lt; LEN</code>) pada buffer stack sering memicu perilaku acak yang baru tampak berminggu-minggu kemudian. Latihan: mengapa <code>snprintf()</code> jauh lebih aman daripada <code>sprintf()</code>?</p>
  <h4>Batas Cakupan</h4><p>Pertahanan utama keamanan firmware. Fokus pada penempatan segmen memori (.data, .bss, stack, heap); sintaks skrip linker .ld diperdalam pada Bab 7.</p>
  <h4>Keterkaitan</h4><p>Menunjang kepatuhan MISRA Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menulis loop <code>for (i = 0; i &lt;= N; i++) buf[i] = 0;</code> yang melampaui 1 elemen akhir array.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Penulisan Interrupt Service Routine (ISR) yang Aman</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas aturan penulisan ISR, perlindungan data bersama (<em>critical section</em>), serta pertukaran data lewat <em>ring buffer</em>.</p>
  <details>
  <summary><h3>A. Struktur ISR Ringkas dan Pola Deferred Processing</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memisahkan respons perangkat keras cepat di ISR dari pemrosesan berat di konteks latar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memisahkan respons perangkat keras cepat di ISR dari pemrosesan berat di konteks latar.</p>
  <h4>Poin bahasan</h4><p>ISR harus berjalan sangat singkat: hapus flag interupsi, salin byte/nilai sensor ke buffer, naikkan penanda <code>volatile</code>, lalu keluar. Pemrosesan protokol, matematika berat, dan cetak layar dilakukan di <code>main()</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan praktis: jaga durasi tiap ISR tetap jauh di bawah <code>10%–20%</code> periode antar interupsi tercepat (Valvano, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Di <code>USART_IRQHandler</code>: simpan byte ke ring buffer. 2. Di <code>main()</code>: periksa ketersediaan paket lalu urai pesan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pola ini menjaga latensi interupsi lain tetap sangat rendah sekaligus mempermudah pengujian unit fungsi pengolahan data. Latihan: sebutkan dua bahaya memanggil <code>HAL_Delay()</code> di dalam sebuah ISR.</p>
  <h4>Batas Cakupan</h4><p>Arsitektur perangkat lunak waktu nyata. Fokus pada alur toolchain GCC dan startup sebelum main(); konfigurasi register periferal dimulai pada Bab 9.</p>
  <h4>Keterkaitan</h4><p>Menerapkan NVIC Buku 59.</p>
  <h4>Kesalahan umum</h4><p>Menulis penguraian string JSON lengkap atau pengiriman I2C lambat di dalam ISR.</p>
  </details>
  <details>
  <summary><h3>B. Critical Section dan Perlindungan Data Bersama</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mencegah <em>race condition</em> ketika main loop dan ISR sama-sama mengakses variabel multi-byte atau struktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah <em>race condition</em> ketika main loop dan ISR sama-sama mengakses variabel multi-byte atau struktur.</p>
  <h4>Poin bahasan</h4><p>Variabel 32-bit biasanya atomik pada ARM, namun struktur data atau variabel 64-bit membutuhkan <strong>critical section</strong> (menonaktifkan interupsi sementara dengan menyimpan/memulihkan status <code>PRIMASK</code>).</p>
  <h4>Definisi &amp; notasi</h4><p>Selalu simpan state <code>PRIMASK</code> lama sebelum <code>__disable_irq()</code> agar aman saat dipanggil bersarang (Yiu, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. <code>uint32_t primask = __get_PRIMASK(); __disable_irq();</code> 2. Akses data bersama. 3. <code>__set_PRIMASK(primask);</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Jaga isi critical section tetap sangat pendek (hanya beberapa instruksi salin) agar tidak menunda interupsi waktu-kritis lain. Latihan: mengapa memanggil <code>__enable_irq()</code> mentah di akhir fungsi berbahaya?</p>
  <h4>Batas Cakupan</h4><p>Kunci konkurensi aman bebas <em>race</em>. Fokus pada alur toolchain GCC dan startup sebelum main(); konfigurasi register periferal dimulai pada Bab 9.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 4 tentang <code>volatile</code>.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan <code>critical section</code> aktif terlalu lama selama ratusan mikrodetik.</p>
  </details>
  <details>
  <summary><h3>C. Ring Buffer (Circular Buffer) Producer–Consumer</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membangun antrean FIFO berkapasitas tetap yang bebas <em>race condition</em> untuk komunikasi ISR → <code>main()</code>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membangun antrean FIFO berkapasitas tetap yang bebas <em>race condition</em> untuk komunikasi ISR → <code>main()</code>.</p>
  <h4>Poin bahasan</h4><p><strong>Ring buffer</strong> memiliki indeks <code>head</code> (ditulis producer/ISR) dan <code>tail</code> (ditulis consumer/<code>main()</code>). Dengan ukuran pangkat dua (<code>N = 64, 128</code>), pembungkus indeks cukup memakai operasi cepat <code>&amp; (N − 1)</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada skenario <em>single-producer single-consumer</em> dengan indeks atomik, transfer data aman tanpa mematikan interupsi (Barr &amp; Massa, 2006).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tulis: <code>next = (head + 1) &amp; (N - 1)</code>. 2. Jika <code>next != tail</code>, simpan byte dan perbarui <code>head = next</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Antrean melingkar ini menjadi tulang punggung driver UART, CAN, dan logger sensor berkecepatan tinggi. Latihan: mengapa ukuran buffer berkapasitas <code>N</code> umumnya hanya menampung <code>N − 1</code> elemen efektif?</p>
  <h4>Batas Cakupan</h4><p>Struktur data inti firmware tertanam. Fokus pada alur toolchain GCC dan startup sebelum main(); konfigurasi register periferal dimulai pada Bab 9.</p>
  <h4>Keterkaitan</h4><p>Diterapkan pada driver serial Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menulis ulang array <em>shift</em> satu per satu (<code>memmove</code>) di dalam ISR setiap kali satu byte dibaca.</p>
  </details>
  <details>
  <summary><h3>D. Menghindari Fungsi Non-Reentrant di Dalam ISR</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengenali fungsi pustaka standar C yang menyimpan status global internal sehingga rusak jika terpotong.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali fungsi pustaka standar C yang menyimpan status global internal sehingga rusak jika terpotong.</p>
  <h4>Poin bahasan</h4><p>Fungsi <strong>non-reentrant</strong> seperti <code>strtok</code>, <code>malloc</code>, <code>printf</code>, dan sebagian pustaka <code>math</code> dengan <code>errno</code> global tidak aman dipanggil bersamaan dari <code>main()</code> dan ISR.</p>
  <h4>Definisi &amp; notasi</h4><p>Pastikan seluruh fungsi yang dipanggil dari ISR bersifat <strong>re-entrant</strong> (hanya memakai variabel lokal stack/register dan parameter) (ISO/IEC, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hindari <code>strtok()</code> di ISR. 2. Gunakan varian aman atau salin data mentah untuk diproses nanti.</p>
  <h4>Contoh &amp; latihan</h4><p>Bug akibat fungsi non-reentrant sangat licik karena hanya muncul tepat saat interupsi memotong di tengah panggilan fungsi yang sama. Latihan: sebutkan syarat agar sebuah fungsi C dijamin bersifat <em>re-entrant</em>.</p>
  <h4>Batas Cakupan</h4><p>Disiplin pemanggilan fungsi lintas konteks. Fokus pada alur toolchain GCC dan startup sebelum main(); konfigurasi register periferal dimulai pada Bab 9.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 6 tentang memori.</p>
  <h4>Kesalahan umum</h4><p>Memakai <code>sprintf()</code> di main loop sekaligus di dalam ISR pada saat bersamaan.</p>
  </details>
  <details>
  <summary><h3>E. Penanganan Debouncing Tombol Tanpa Delay</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membaca masukan mekanis sakelar dengan bersih menggunakan timer berkala alih-alih interupsi tepi mentah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca masukan mekanis sakelar dengan bersih menggunakan timer berkala alih-alih interupsi tepi mentah.</p>
  <h4>Poin bahasan</h4><p>Kontak tombol mekanis memantul (<em>bounce</em>) selama <strong><code>5–20 ms</code></strong> tiap kali ditekan. Menghubungkan tombol mentah ke interupsi EXTI memicu puluhan interupsi palsu sekaligus.</p>
  <h4>Definisi &amp; notasi</h4><p>Pencuplikan periodik tiap <code>10 ms</code> pada timer lalu meminta 3 bacaan sama berturut-turut menghilangkan pantulan 100% (Valvano, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Timer <code>10 ms</code> membaca pin GPIO. 2. Geser bit ke variabel <code>state = (state &lt;&lt; 1) | pin</code>. 3. Valid bila 3 bit akhir identik.</p>
  <h4>Contoh &amp; latihan</h4><p>Pendekatan timer ini kebal terhadap lonjakan listrik sesaat (<em>glitch</em>) maupun keausan mekanis sakelar tua. Latihan: mengapa <code>delay_ms(20)</code> di dalam EXTI handler adalah solusi buruk?</p>
  <h4>Batas Cakupan</h4><p>Pola antarmuka manusia yang tangguh. Fokus pada alur toolchain GCC dan startup sebelum main(); konfigurasi register periferal dimulai pada Bab 9.</p>
  <h4>Keterkaitan</h4><p>Diterapkan pada studi kasus Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menyambung tombol darurat mentah langsung ke interupsi pencacah tanpa filter debouncing.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Aritmetika Fixed-Point dan Optimasi Numerik</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas teknik perhitungan bilangan pecahan cepat berbasis integer untuk MCU tanpa FPU.</p>
  <details>
  <summary><h3>A. Format Q-Notation (Q15 dan Q31) untuk Pecahan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Merepresentasikan bilangan pecahan presisi dalam tipe <code>int16_t</code> atau <code>int32_t</code> standar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merepresentasikan bilangan pecahan presisi dalam tipe <code>int16_t</code> atau <code>int32_t</code> standar.</p>
  <h4>Poin bahasan</h4><p>Dalam notasi <strong>Qm.n</strong>, bit integer dan pecahan digeser tetap. Misalnya <strong>Q15</strong> menyimpan nilai antara <code>−1,0</code> hingga <code>+0,99997</code> di dalam <code>int16_t</code> dengan faktor skala <strong><code>2¹⁵ = 32.768</code></strong>.</p>
  <h4>Definisi &amp; notasi</h4><p>Konversi float ke Q15: <code>q = (int16_t)(x × 32768.0f)</code>; kembali ke float: <code>x = q / 32768.0f</code> (Yiu, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ubah <code>x = 0,25</code> ke Q15 → <code>0,25 × 32.768 = 8.192</code> (<code>0x2000</code>). 2. Resolusi <code>1 LSB ≈ 3,05×10⁻⁵</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Format Q15 memungkinkan kontrol PI/PID kecepatan sangat tinggi pada MCU murah Cortex-M0+ tanpa FPU perangkat keras. Latihan: berapa representasi Q15 untuk angka <code>−0,5</code> dan <code>+0,75</code>?</p>
  <h4>Batas Cakupan</h4><p>Dasar komputasi DSP ekonomis. Fokus pada efisiensi aritmetika integer, fixed-point, dan FPU; penerapan pada loop kendali PID dibahas pada Bab 17.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pembahasan ALU Buku 59.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan dua nilai Q15 langsung ke variabel <code>int16_t</code> sehingga hasilnya meluap (<em>overflow</em>).</p>
  </details>
  <details>
  <summary><h3>B. Perkalian dan Penjumlahan Fixed-Point Tanpa Overflow</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghitung hasil perkalian Q15 dengan benar memakai akumulator lebar ganda (<code>int32_t</code>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung hasil perkalian Q15 dengan benar memakai akumulator lebar ganda (<code>int32_t</code>).</p>
  <h4>Poin bahasan</h4><p>Perkalian dua bilangan Q15 menghasilkan format <strong>Q30</strong> di dalam variabel sementara <code>int32_t</code>. Untuk kembali ke Q15, hasil digeser kanan sebanyak 15 bit (dengan pembulatan opsional).</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus aman: <code>c_q15 = (int16_t)(((int32_t)a_q15 * b_q15) &gt;&gt; 15)</code> (Barr &amp; Massa, 2006).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. <code>a = 0,5</code> (<code>16.384</code>), <code>b = 0,5</code> (<code>16.384</code>). 2. Produk 32-bit = <code>268.435.456</code>. 3. Geser kanan 15 → <code>8.192</code> (<code>0,25</code>).</p>
  <h4>Contoh &amp; latihan</h4><p>Menambahkan setengah skala (<code>+16.384</code>) sebelum menggeser kanan memangkas error pemotongan (<em>truncation bias</em>). Latihan: hitung hasil langkah demi langkah untuk <code>0,5 × 0,25</code> dalam format Q15.</p>
  <h4>Batas Cakupan</h4><p>Presisi dan kecepatan kontrol loop tertutup. Fokus pada efisiensi aritmetika integer, fixed-point, dan FPU; penerapan pada loop kendali PID dibahas pada Bab 17.</p>
  <h4>Keterkaitan</h4><p>Terkait dengan saturasi subbab berikut.</p>
  <h4>Kesalahan umum</h4><p>Melakukan penggeseran kanan sebelum mengalikan sehingga seluruh presisi pecahan hilang jadi nol.</p>
  </details>
  <details>
  <summary><h3>C. Aritmetika Saturasi (Clamping) untuk Kendali Industri</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mencegah nilai melingkar ekstrem (<em>wrap-around</em>) saat penjumlahan mencapai batas maksimum tipe integer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah nilai melingkar ekstrem (<em>wrap-around</em>) saat penjumlahan mencapai batas maksimum tipe integer.</p>
  <h4>Poin bahasan</h4><p>Pada aritmetika C biasa, <code>32.767 + 1</code> melingkar menjadi <strong><code>−32.768</code></strong> (berbalik arah seketika pada aktuator motor!). <strong>Aritmetika saturasi</strong> mengunci hasilnya tepat di batas atas (<code>32.767</code>) atau bawah (<code>−32.768</code>).</p>
  <h4>Definisi &amp; notasi</h4><p>Gunakan fungsi <code>sat_add</code> berbasis tipe lebar atau instruksi SIMD perangkat keras seperti <code>__QADD16</code> di Cortex-M4 (Arm, 2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung jumlah di <code>int32_t tmp = (int32_t)a + b;</code>. 2. Bila <code>tmp &gt; 32767</code> kunci <code>32767</code>; bila <code>&lt; -32768</code> kunci <code>-32768</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Saturasi wajib dipakai pada integrator kontrol PID (<strong>anti-windup</strong>) agar keluaran motor tidak tiba-tiba berbalik penuh. Latihan: sebutkan dampak <em>wrap-around</em> pada perintah kecepatan motor PWM.</p>
  <h4>Batas Cakupan</h4><p>Keselamatan matematis kendali aktuator. Fokus pada efisiensi aritmetika integer, fixed-point, dan FPU; penerapan pada loop kendali PID dibahas pada Bab 17.</p>
  <h4>Keterkaitan</h4><p>Diterapkan pada kontrol PID Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Memakai penjumlahan integer mentah pada integrator PID tanpa batas jepitan (<em>clamping</em>).</p>
  </details>
  <details>
  <summary><h3>D. Lookup Table (LUT) untuk Fungsi Trigonometri Cepat</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menggantikan pemanggilan <code>sin()</code>/<code>cos()</code> lambat dengan pembacaan array konstanta di Flash.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggantikan pemanggilan <code>sin()</code>/<code>cos()</code> lambat dengan pembacaan array konstanta di Flash.</p>
  <h4>Poin bahasan</h4><p>Fungsi pustaka matematika standar (<code>sin</code>, <code>exp</code>, <code>atan</code>) memakan ratusan siklus. Dengan <strong>lookup table</strong> berukuran <code>256</code> entri <code>const</code>, nilai sinus diperoleh dalam <strong>1–2 siklus</strong> akses memori.</p>
  <h4>Definisi &amp; notasi</h4><p>Interpolasi linear dua titik tetangga meningkatkan ketelitian LUT tanpa memperbesar ukuran tabel di Flash (Valvano, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Simpan <code>static const int16_t sin_lut[256]</code> (Q15). 2. Ambil sudut <code>idx = angle &amp; 0xFFU</code>. 3. Baca <code>sin_lut[idx]</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kendali motor FOC, pembacaan tabel sinus kuadran tunggal dapat menghemat 75% ruang Flash lagi. Latihan: mengapa ukuran tabel pangkat dua (<code>256</code>, <code>512</code>) mempercepat pengindeksan sudut melingkar?</p>
  <h4>Batas Cakupan</h4><p>Trik klasik optimasi sistem waktu nyata. Fokus pada efisiensi aritmetika integer, fixed-point, dan FPU; penerapan pada loop kendali PID dibahas pada Bab 17.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 4 tentang <code>.rodata</code>.</p>
  <h4>Kesalahan umum</h4><p>Memanggil fungsi <code>sin()</code> versi <code>double</code> 64-bit di dalam ISR <code>20 kHz</code> pada Cortex-M0+.</p>
  </details>
  <details>
  <summary><h3>E. Penggunaan Sufiks <code>f</code> dan Jebakan Promosi <code>double</code></h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menjaga agar kode <em>floating-point</em> pada Cortex-M4F tetap memakai FPU perangkat keras 32-bit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjaga agar kode <em>floating-point</em> pada Cortex-M4F tetap memakai FPU perangkat keras 32-bit.</p>
  <h4>Poin bahasan</h4><p>Di bahasa C, literal pecahan tanpa sufiks seperti <code>3.14159</code> bertipe <strong><code>double</code> (64-bit)</strong>. Pada Cortex-M4F (FPU hanya 32-bit <code>float</code>), satu literal tanpa huruf <strong><code>f</code></strong> memaksa seluruh ekspresi turun ke emulasi perangkat lunak yang 10× lebih lambat.</p>
  <h4>Definisi &amp; notasi</h4><p>Selalu tambahkan sufiks <code>f</code> pada setiap konstanta dan panggil varian fungsi <code>sinf()</code>, <code>sqrtf()</code>, <code>fabsf()</code> (Yiu, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ganti <code>y = x * 3.14;</code> menjadi <code>y = x * 3.14f;</code>. 2. Aktifkan flag peringatan <code>-Wdouble-promotion</code> pada GCC.</p>
  <h4>Contoh &amp; latihan</h4><p>Flag <code>-Wdouble-promotion</code> langsung memunculkan daftar semua baris kode yang diam-diam memicu emulasi 64-bit lambat. Latihan: mengapa penambahan satu huruf <code>f</code> bisa memangkas waktu eksekusi ISR hingga separuh?</p>
  <h4>Batas Cakupan</h4><p>Disiplin pemanfaatan FPU Cortex-M. Fokus pada efisiensi aritmetika integer, fixed-point, dan FPU; penerapan pada loop kendali PID dibahas pada Bab 17.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 13 Buku 59.</p>
  <h4>Kesalahan umum</h4><p>Menulis <code>float rad = deg * (3.14159 / 180.0);</code> pada proyek dengan FPU single-precision.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Debugging Dasar: Breakpoint, Watch, dan Serial Log</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas teknik sistematis melacak bug firmware menggunakan debugger perangkat keras dan log serial.</p>
  <details>
  <summary><h3>A. Alur Kerja Debugging Sistematis (Reproduce → Isolate → Fix)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghindari kebiasaan menebak-nebak acak saat melacak perilaku aneh pada mikrokontroler.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari kebiasaan menebak-nebak acak saat melacak perilaku aneh pada mikrokontroler.</p>
  <h4>Poin bahasan</h4><p>Proses debug efektif dimulai dari <strong>membuat ulang bug secara konsisten</strong>, <strong>mempersempit wilayah</strong> (pakai <em>binary search</em> komentar/breakpoint), <strong>mengamati keadaan register/variabel</strong>, baru memperbaiki akar penyebab.</p>
  <h4>Definisi &amp; notasi</h4><p>Catat hipotesis sebelum mengubah satu baris kode agar perubahan dapat diverifikasi dampaknya secara objektif (Barr &amp; Massa, 2006).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Reproduksi gejala. 2. Pasang breakpoint sebelum titik gagal. 3. Periksa isi <em>call stack</em> dan register. 4. Perbaiki &amp; uji ulang.</p>
  <h4>Contoh &amp; latihan</h4><p>Memasang <code>assert()</code> pada asumsi batas parameter sangat membantu menangkap bug di lokasi aslinya bukan jauh di hilir. Latihan: mengapa mengubah lima hal sekaligus saat debug memperlambat penemuan akar masalah?</p>
  <h4>Batas Cakupan</h4><p>Metodologi rekayasa pemecahan masalah. Fokus pada driver periferal tingkat register (GPIO, timer, UART); penggunaan DMA dan ISR berkecepatan tinggi dibahas pada Bab 10–11.</p>
  <h4>Keterkaitan</h4><p>Melengkapi debugging HW Buku 59.</p>
  <h4>Kesalahan umum</h4><p>Langsung menambal gejala dengan menambah <code>delay_ms(50)</code> tanpa memahami penyebab asli.</p>
  </details>
  <details>
  <summary><h3>B. Penggunaan Breakpoint, Step Over/Into, dan Call Stack</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menavigasi alur eksekusi baris demi baris sambil memantau urutan pemanggilan fungsi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menavigasi alur eksekusi baris demi baris sambil memantau urutan pemanggilan fungsi.</p>
  <h4>Poin bahasan</h4><p><strong>Step Over (<code>F10</code>)</strong> melangkahi panggilan fungsi utuh; <strong>Step Into (<code>F11</code>)</strong> masuk ke dalam tubuh fungsi; <strong>Step Out</strong> kembali ke pemanggil. Panel <strong>Call Stack</strong> menampilkan rantai fungsi aktif menuju baris berhenti.</p>
  <h4>Definisi &amp; notasi</h4><p>Jumlah breakpoint di Flash terbatas (4–8 unit FPB pada Cortex-M); matikan breakpoint tak terpakai agar slot lega (Yiu, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pasang breakpoint di awal driver bermasalah. 2. Gunakan <em>Step Over</em> sampai variabel menyimpang. 3. Baca <em>Call Stack</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengamati nilai parameter pada panel Call Stack sering langsung mengungkap pointer rusak yang dikirim oleh fungsi pemanggil. Latihan: kapan sebaiknya memakai <em>Step Into</em> dibanding <em>Step Over</em>?</p>
  <h4>Batas Cakupan</h4><p>Penguasaan fitur dasar IDE modern. Fokus pada driver periferal tingkat register (GPIO, timer, UART); penggunaan DMA dan ISR berkecepatan tinggi dibahas pada Bab 10–11.</p>
  <h4>Keterkaitan</h4><p>Terkait dengan FPB Buku 59.</p>
  <h4>Kesalahan umum</h4><p>Menghentikan CPU dengan breakpoint pada loop PWM yang sedang menggerakkan motor berarus besar.</p>
  </details>
  <details>
  <summary><h3>C. Watch Expression, Memory View, dan Register View</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memeriksa isi array, struct, dan bit status register periferal secara langsung di IDE.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa isi array, struct, dan bit status register periferal secara langsung di IDE.</p>
  <h4>Poin bahasan</h4><p><strong>Watch</strong> memantau variabel yang berubah. <strong>Memory View</strong> menampilkan isi byte mentah SRAM/Flash (sangat berguna mengecek DMA/ring buffer). <strong>Register View</strong> menerjemahkan bit status periferal seperti <code>TIM_SR</code> atau <code>SPI_SR</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemeriksaan flag error periferal (<code>ORE</code> overrun, <code>FE</code> framing error) langsung menjelaskan mengapa komunikasi serial berhenti (Valvano, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pause CPU saat UART macet. 2. Buka Register View → <code>USART-&gt;SR</code>. 3. Cek bit <code>ORE</code> (Overrun Error) menyala <code>1</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebagian besar masalah komunikasi &#x27;misterius&#x27; ternyata hanya disebabkan satu flag error overrun yang belum pernah dibersihkan. Latihan: mengapa Memory View lebih tepat daripada Watch untuk melihat pola <em>stack painting</em>?</p>
  <h4>Batas Cakupan</h4><p>Inspeksi menyeluruh kondisi perangkat keras. Fokus pada driver periferal tingkat register (GPIO, timer, UART); penggunaan DMA dan ISR berkecepatan tinggi dibahas pada Bab 10–11.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 6 tentang stack.</p>
  <h4>Kesalahan umum</h4><p>Hanya menatap variabel C tanpa pernah memeriksa register status error milik periferal.</p>
  </details>
  <details>
  <summary><h3>D. Serial Printf Ringan dan Makro Logging Bertingkat</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyediakan diagnostik teks fleksibel tanpa mengorbankan kinerja saat rilis produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyediakan diagnostik teks fleksibel tanpa mengorbankan kinerja saat rilis produksi.</p>
  <h4>Poin bahasan</h4><p>Gunakan makro log bertingkat (<code>LOG_ERR</code>, <code>LOG_WARN</code>, <code>LOG_INFO</code>, <code>LOG_DBG</code>) yang bisa dimatikan total lewat satu flag <code>#define LOG_LEVEL</code> saat kompilasi produksi.</p>
  <h4>Definisi &amp; notasi</h4><p>Menonaktifkan <code>LOG_DBG</code> saat rilis menghilangkan 100% beban Flash string dan waktu kirim UART (Barr &amp; Massa, 2006).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Definisikan <code>#if LOG_LEVEL &gt;= 3</code> untuk <code>LOG_DBG</code>. 2. Cetak angka integer/heksa ringkas alih-alih string panjang.</p>
  <h4>Contoh &amp; latihan</h4><p>Pastikan <em>printf</em> diarahkan ke buffer non-blokir (DMA/ring buffer) agar pencetakan log tidak mengacaukan waktu nyata. Latihan: sebutkan kerugian membiarkan <code>printf</code> debug tetap aktif di dalam loop kontrol motor.</p>
  <h4>Batas Cakupan</h4><p>Instrumentasi perangkat lunak rapi. Fokus pada driver periferal tingkat register (GPIO, timer, UART); penggunaan DMA dan ISR berkecepatan tinggi dibahas pada Bab 10–11.</p>
  <h4>Keterkaitan</h4><p>Melengkapi SWV/ITM Buku 59.</p>
  <h4>Kesalahan umum</h4><p>Menghapus dan menulis ulang perintah <code>printf</code> manual satu per satu menjelang rilis produk.</p>
  </details>
  <details>
  <summary><h3>E. Penggunaan Pin Toggle dan Osiloskop untuk Profiling Waktu</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengukur durasi eksekusi fungsi dan jeda antar kejadian secara fisik tanpa memperlambat CPU.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur durasi eksekusi fungsi dan jeda antar kejadian secara fisik tanpa memperlambat CPU.</p>
  <h4>Poin bahasan</h4><p>Mengangkat satu pin GPIO menjadi HIGH di awal fungsi dan LOW di akhirnya (<strong>pin toggling</strong>) memungkinkan pengukuran waktu sangat akurat memakai osiloskop atau <em>logic analyzer</em> murah.</p>
  <h4>Definisi &amp; notasi</h4><p>Biaya dua instruksi tulis <code>BSRR</code> hanya beberapa nanodetik sehingga nyaris 0% memengaruhi timing asli firmware (Valvano, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pasang <code>DEBUG_PIN_HIGH()</code> di awal ISR. 2. <code>DEBUG_PIN_LOW()</code> di akhir ISR. 3. Baca lebar pulsa di osiloskop (contoh <code>14,2 µs</code>).</p>
  <h4>Contoh &amp; latihan</h4><p>Selain durasi, osiloskop langsung memperlihatkan variasi waktu (<em>jitter</em>) dan apakah satu interupsi sempat memotong interupsi lain. Latihan: mengapa <code>pin toggle</code> jauh lebih akurat daripada mencetak <code>tick_ms</code> lewat UART?</p>
  <h4>Batas Cakupan</h4><p>Teknik profiling perangkat keras klasik. Fokus pada driver periferal tingkat register (GPIO, timer, UART); penggunaan DMA dan ISR berkecepatan tinggi dibahas pada Bab 10–11.</p>
  <h4>Keterkaitan</h4><p>Diterapkan pada uji ISR Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan <code>DEBUG_PIN</code> tetap tersambung ke beban luar saat pengujian papan produksi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Pengendalian Waktu Tanpa Blokir (Software Timers)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas teknik menjadwalkan berbagai tugas periodik hanya dari satu timer sistem (<em>tick</em>) tanpa <code>delay()</code>.</p>
  <details>
  <summary><h3>A. Masalah <code>delay_ms()</code> dan Pola Timestamp <code>tick_ms</code></h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengganti penundaan blokir dengan perbandingan selisih waktu <em>non-blocking</em> berbasis pencacah milidetik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengganti penundaan blokir dengan perbandingan selisih waktu <em>non-blocking</em> berbasis pencacah milidetik.</p>
  <h4>Poin bahasan</h4><p>Pola <code>if ((uint32_t)(now - last) &gt;= period)</code> memanfaatkan aritmetika modulo tak bertanda sehingga 100% aman saat pencacah <code>uint32_t</code> melingkar (<em>wrap-around</em>) setiap 49,7 hari pada <code>1 ms/tick</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Pengurangan tak bertanda <code>(uint32_t)(now - last)</code> selalu menghasilkan selisih waktu sejati selama <code>period &lt; 2³¹</code> (Valvano, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. <code>last = 0xFFFFFFF0U</code>, <code>now = 0x00000010U</code>. 2. <code>(uint32_t)(now - last) = 0x00000020U = 32 ms</code> (tetap akurat!).</p>
  <h4>Contoh &amp; latihan</h4><p>Sebaliknya, menulis <code>if (now &gt;= last + period)</code> langsung gagal parah tepat saat nilai melingkar melewati <code>UINT32_MAX</code>. Latihan: hitung berapa hari pencacah <code>uint32_t</code> pada <code>1 ms/tick</code> sebelum kembali ke nol.</p>
  <h4>Batas Cakupan</h4><p>Dasar penjadwalan superloop responsif. Fokus pada ISR bare-metal yang deterministik; desain arsitektur RTOS penuh berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Diterapkan pada seluruh tugas Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Memakai <code>if (tick_ms &gt;= next_time)</code> yang macet setelah sistem menyala 49,7 hari terus-menerus.</p>
  </details>
  <details>
  <summary><h3>B. Cooperative Scheduler Sederhana Berbasis Tabel Tugas</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menjalankan beberapa tugas berfrekuensi berbeda (10 ms, 50 ms, 500 ms) dari satu loop utama rapi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan beberapa tugas berfrekuensi berbeda (10 ms, 50 ms, 500 ms) dari satu loop utama rapi.</p>
  <h4>Poin bahasan</h4><p>Daftar tugas disimpan dalam array <code>struct task_t { fn, period_ms, last_ms }</code>. Superloop memeriksa tiap tugas dan memanggil <code>fn()</code> hanya bila periode waktunya tercapai.</p>
  <h4>Definisi &amp; notasi</h4><p>Kinerja tetap deterministik selama setiap tugas cooperatif menyelesaikan kerjanya dalam waktu singkat (Barr &amp; Massa, 2006).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tugas sensor <code>20 ms</code>. 2. Tugas kontrol <code>10 ms</code>. 3. Tugas LED/UI <code>500 ms</code> — semua diatur rapi dalam satu tabel.</p>
  <h4>Contoh &amp; latihan</h4><p>Pola <em>cooperative scheduler</em> jauh lebih ringan dibanding RTOS penuh karena hanya membutuhkan satu stack tunggal. Latihan: sebutkan satu risiko utama scheduler kooperatif jika salah satu fungsi tugas mengalami <em>infinite loop</em>.</p>
  <h4>Batas Cakupan</h4><p>Struktur aplikasi tertanam terorganisasi. Fokus pada ISR bare-metal yang deterministik; desain arsitektur RTOS penuh berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pola superloop Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Menulis puluhan <code>if (tick - lastX &gt;= ...) ...</code> yang tercecer acak di sepanjang <code>main()</code>.</p>
  </details>
  <details>
  <summary><h3>C. Pembangkitan Timeout Komunikasi Non-Blokir</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menjamin driver UART/I2C/SPI tidak pernah menggantung selamanya saat perangkat luar mati atau kabel putus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjamin driver UART/I2C/SPI tidak pernah menggantung selamanya saat perangkat luar mati atau kabel putus.</p>
  <h4>Poin bahasan</h4><p>Setiap transaksi menunggu flag perangkat keras wajib memantau selisih waktu <code>(now - start) &gt;= timeout_ms</code> lalu mengembalikan kode error status (misal <code>ERR_TIMEOUT</code>).</p>
  <h4>Definisi &amp; notasi</h4><p>Sesuai <strong>MISRA C:2025 D4.7</strong>, seluruh nilai kembalian kode error wajib diperiksa oleh pemanggil fungsi (MISRA, 2025).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Catat <code>start = tick_ms</code>. 2. Loop cek flag <em>ready</em> ATAU timeout <code>50 ms</code>. 3. Kembalikan <code>ERR_TIMEOUT</code> bila habis.</p>
  <h4>Contoh &amp; latihan</h4><p>Timeout terstruktur menyelamatkan perangkat lapangan dari risiko hang total akibat gangguan satu sensor saja. Latihan: mengapa <code>while(!flag)</code> tanpa timeout wajib dihindari pada kode produksi?</p>
  <h4>Batas Cakupan</h4><p>Pola ketahanan komunikasi driver. Fokus pada ISR bare-metal yang deterministik; desain arsitektur RTOS penuh berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Melengkapi driver serial Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan nilai balik status <code>HAL_TIMEOUT</code> saat membaca sensor I2C.</p>
  </details>
  <details>
  <summary><h3>D. Penghitungan Jitter dan Waktu Eksekusi Terburuk (WCET)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memastikan beban puncak gabungan seluruh tugas tidak melampaui siklus periode dasar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan beban puncak gabungan seluruh tugas tidak melampaui siklus periode dasar.</p>
  <h4>Poin bahasan</h4><p><strong>WCET</strong> (<em>Worst-Case Execution Time</em>) adalah durasi paling lama yang pernah dihabiskan suatu fungsi. Total utilisasi <code>U = Σ (WCET_i / T_i)</code> harus dijaga jauh di bawah <code>100%</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Margin aman <code>U ≤ 70%</code> menyediakan ruang bagi lonjakan interupsi serta pengembangan fitur masa depan (Yiu, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tugas A <code>0,5 ms / 5 ms</code> (<code>10%</code>), Tugas B <code>2 ms / 10 ms</code> (<code>20%</code>). 2. Total utilisasi = <code>30%</code> (sangat lega).</p>
  <h4>Contoh &amp; latihan</h4><p>Ukur WCET memakai <code>DWT-&gt;CYCCNT</code> atau <em>pin toggle</em> osiloskop pada kondisi masukan paling berat. Latihan: hitung total utilisasi jika Tugas C menambah <code>4 ms</code> tiap <code>10 ms</code>.</p>
  <h4>Batas Cakupan</h4><p>Analisis kelayakan waktu nyata. Fokus pada ISR bare-metal yang deterministik; desain arsitektur RTOS penuh berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Melengkapi profiling Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengukur waktu eksekusi rata-rata alih-alih waktu terburuk saat jalur cabang paling panjang aktif.</p>
  </details>
  <details>
  <summary><h3>E. Transisi ke Real-Time Operating System (Pengantar RTOS)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengetahui kapan kompleksitas aplikasi menuntut perpindahan dari superloop ke RTOS seperti FreeRTOS.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengetahui kapan kompleksitas aplikasi menuntut perpindahan dari superloop ke RTOS seperti FreeRTOS.</p>
  <h4>Poin bahasan</h4><p>Superloop cukup untuk 3–6 tugas sederhana. Bila aplikasi memadukan stack TCP/IP, layar GUI, enkripsi TLS, dan kontrol motor cepat secara serempak, <strong>RTOS preemptif</strong> mempermudah pemisahan prioritas.</p>
  <h4>Definisi &amp; notasi</h4><p>Biaya tambahan RTOS mencakup overhead konteks switch serta kebutuhan RAM stack terpisah untuk setiap <em>task</em> (Valvano, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Cek jumlah tugas independen &amp; kompleksitas blokir. 2. Hitung RAM total (<code>stack_task_1 + ... + kernel</code>). 3. Putuskan superloop vs RTOS.</p>
  <h4>Contoh &amp; latihan</h4><p>Memahami arsitektur superloop dan ring buffer dahulu membuat penguasaan RTOS jauh lebih cepat dan kokoh. Latihan: sebutkan satu kerugian menambah RTOS pada MCU dengan SRAM hanya <code>4 KB</code>.</p>
  <h4>Batas Cakupan</h4><p>Batas cakupan menuju sistem kompleks. Fokus pada ISR bare-metal yang deterministik; desain arsitektur RTOS penuh berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan waktu Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Memasang RTOS berat hanya untuk mengendalikan satu pompa dan satu tombol sederhana.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Menulis Driver Periferal dari Nol (GPIO, Timer, UART)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mempraktikkan penulisan driver C bersih, modular, dan mudah dipindahkan tanpa ketergantungan framework berat.</p>
  <details>
  <summary><h3>A. Antarmuka Driver GPIO Berbasis Struct Konfigurasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Merancang fungsi <code>gpio_init</code>, <code>gpio_write</code>, dan <code>gpio_read</code> yang jelas dan mudah dibaca.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang fungsi <code>gpio_init</code>, <code>gpio_write</code>, dan <code>gpio_read</code> yang jelas dan mudah dibaca.</p>
  <h4>Poin bahasan</h4><p>Driver membungkus akses register (<code>MODER</code>, <code>OTYPER</code>, <code>OSPEEDR</code>, <code>BSRR</code>) ke balik API sederhana sehingga aplikasi atas tidak perlu menghafal nomor bit register.</p>
  <h4>Definisi &amp; notasi</h4><p>Gunakan <code>enum</code> bertipe jelas untuk mode, kecepatan, dan level logika alih-alih angka mentah (Barr &amp; Massa, 2006).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Definisikan <code>gpio_cfg_t</code>. 2. Validasi pointer <code>!= NULL</code>. 3. Aktifkan clock port dahulu sebelum menulis register mode.</p>
  <h4>Contoh &amp; latihan</h4><p>Urutan wajib di ARM MCU adalah <strong>mengaktifkan clock periferal terlebih dahulu</strong>; menulis register sebelum clock hidup akan diabaikan atau memicu <em>BusFault</em>. Latihan: mengapa port GPIO dipisah ke dalam <code>.h</code>/<code>.c</code> tersendiri?</p>
  <h4>Batas Cakupan</h4><p>Pola enkapsulasi driver tingkat rendah. Fokus pada periferal komunikasi serial sinkron/asinkron dasar; tumpukan protokol jaringan kompleks berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 3 dan Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menulis register konfigurasi GPIO sebelum mengaktifkan bit clock di register <code>RCC</code>.</p>
  </details>
  <details>
  <summary><h3>B. Driver Timer Periodik dan PWM Berbasis Hz</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengubah kebutuhan manusia (<code>frekuensi Hz</code>, <code>duty %</code>) menjadi nilai <code>PSC</code>, <code>ARR</code>, dan <code>CCR</code> otomatis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah kebutuhan manusia (<code>frekuensi Hz</code>, <code>duty %</code>) menjadi nilai <code>PSC</code>, <code>ARR</code>, dan <code>CCR</code> otomatis.</p>
  <h4>Poin bahasan</h4><p>Driver menghitung prescaler dan auto-reload dari frekuensi clock bus <code>f_tim</code> yang diketahui, memeriksa batas 16-bit (<code>≤ 65.535</code>), dan mengembalikan kode status bila frekuensi di luar jangkauan.</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus dasar: <code>ARR = (f_tim / ((PSC + 1) × f_pwm)) − 1</code> (Mazidi et al., 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. <code>f_tim = 72 MHz</code>, <code>f_pwm = 1 kHz</code>, pilih <code>PSC = 71</code> (<code>1 MHz</code>). 2. <code>ARR = 999</code>. 3. Duty <code>40%</code> → <code>CCR = 400</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Menghitung <em>duty cycle</em> dengan integer (<code>(arr + 1) * pct / 100</code>) menghindarkan pemakaian <code>float</code> di dalam driver ringan. Latihan: berapa nilai <code>CCR</code> untuk duty <code>25%</code> jika <code>ARR = 1.999</code>?</p>
  <h4>Batas Cakupan</h4><p>Abstraksi timer yang praktis dan aman. Fokus pada periferal komunikasi serial sinkron/asinkron dasar; tumpukan protokol jaringan kompleks berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 5 Buku 59.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan frekuensi clock bus selalu sama tanpa memverifikasi <code>PSC</code> di <em>clock tree</em>.</p>
  </details>
  <details>
  <summary><h3>C. Driver UART Berbasis Ring Buffer dan Interupsi RX</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menerima aliran data serial asinkron tanpa kehilangan satu byte pun saat CPU sedang sibuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerima aliran data serial asinkron tanpa kehilangan satu byte pun saat CPU sedang sibuk.</p>
  <h4>Poin bahasan</h4><p>Byte yang masuk memicu <code>RXNE</code> interrupt → ISR langsung mendorong byte ke <code>rx_ring_buf</code> → aplikasi membaca kapan saja via <code>uart_read_byte()</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Selalu periksa dan bersihkan flag error overrun (<code>ORE</code>) di dalam handler agar penerima tidak terkunci (Valvano, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Inisialisasi <code>rx_buf[128]</code>. 2. Set baud rate register <code>BRR = f_clk / baud</code>. 3. Aktifkan <code>RXNEIE</code> dan NVIC.</p>
  <h4>Contoh &amp; latihan</h4><p>Driver berbasis <em>ring buffer</em> ini membebaskan program utama dari kewajiban mengecek pin serial tiap mikrodetik. Latihan: apa akibatnya jika <code>rx_buf</code> penuh karena aplikasi terlalu lambat membaca?</p>
  <h4>Batas Cakupan</h4><p>Pola driver komunikasi standar industri. Fokus pada periferal komunikasi serial sinkron/asinkron dasar; tumpukan protokol jaringan kompleks berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 7 tentang ring buffer.</p>
  <h4>Kesalahan umum</h4><p>Membaca data UART memakai loop polling blocking di dalam <code>main()</code> saat mengontrol aktuator.</p>
  </details>
  <details>
  <summary><h3>D. Driver Pembacaan Sensor dengan Validasi CRC-8/16</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memastikan data yang diterima lewat I2C/SPI/UART bebas dari kerusakan derau listrik kabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan data yang diterima lewat I2C/SPI/UART bebas dari kerusakan derau listrik kabel.</p>
  <h4>Poin bahasan</h4><p>Setiap bingkai data protokol industri dilengkapi <strong>CRC</strong> (<em>Cyclic Redundancy Check</em>). Penerima menghitung ulang CRC atas byte payload lalu membandingkannya dengan CRC kiriman sebelum memakai nilainya.</p>
  <h4>Definisi &amp; notasi</h4><p>Sesuai <strong>MISRA C:2025 D4.14</strong>, seluruh nilai yang datang dari sumber eksternal wajib diverifikasi keabsahannya (MISRA, 2025).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Baca 2 byte data + 1 byte CRC sensor suhu. 2. Hitung <code>crc8(data, 2)</code>. 3. Bila cocok, perbarui suhu; bila tidak, hitung error.</p>
  <h4>Contoh &amp; latihan</h4><p>Pemeriksaan CRC mencegah satu lonjakan gangguan elektromagnetik berubah menjadi perintah suhu palsu <code>+300 °C</code> yang mematikan mesin. Latihan: apa perbedaan kekuatan deteksi error <em>checksum</em> jumlah sederhana dengan CRC-16?</p>
  <h4>Batas Cakupan</h4><p>Pertahanan integritas data eksternal. Fokus pada periferal komunikasi serial sinkron/asinkron dasar; tumpukan protokol jaringan kompleks berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Diterapkan pada komunikasi Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Langsung memasukkan nilai mentah paket komunikasi UART ke kendali motor tanpa cek CRC atau rentang.</p>
  </details>
  <details>
  <summary><h3>E. Pemisahan Lapisan HAL/BSP dari Logika Aplikasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memudahkan migrasi kode dari satu vendor mikrokontroler ke vendor lain tanpa menulis ulang logika bisnis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memudahkan migrasi kode dari satu vendor mikrokontroler ke vendor lain tanpa menulis ulang logika bisnis.</p>
  <h4>Poin bahasan</h4><p><strong>BSP</strong> (<em>Board Support Package</em>) memetakan nama fungsional papan (misal <code>LED_STATUS</code>, <code>RELAY_PUMP</code>) ke pin fisik (<code>PA5</code>, <code>PB3</code>). Logika kontrol hanya memanggil <code>bsp_pump_on()</code>, bukan <code>GPIOA-&gt;BSRR</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemisahan <em>Hardware Abstraction</em> memungkinkan logika kendali diuji di atas PC host (<em>unit testing</em>) tanpa perangkat keras fisik (Barr &amp; Massa, 2006).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. <code>app/</code> (logika PID/FSM) → hanya panggil API <code>bsp/</code>. 2. <code>drivers/</code> (akses register). 3. Saat ganti chip, ubah <code>drivers/</code> saja.</p>
  <h4>Contoh &amp; latihan</h4><p>Arsitektur berlapis ini adalah investasi terbaik saat proyek bertumbuh atau chip mengalami kelangkaan stok global. Latihan: sebutkan satu manfaat besar memisahkan <code>app/</code> dan <code>drivers/</code> untuk pengujian otomatis.</p>
  <h4>Batas Cakupan</h4><p>Pola arsitektur perangkat lunak unggulan. Fokus pada periferal komunikasi serial sinkron/asinkron dasar; tumpukan protokol jaringan kompleks berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 13 tentang portabilitas.</p>
  <h4>Kesalahan umum</h4><p>Menulis akses register langsung <code>TIM1-&gt;CCR1</code> tersebar di puluhan file logika aplikasi.</p>
  </details>
  <details>
  <summary><h3>F. Validasi Parameter dan Penanganan Error Konsisten</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyeragamkan kode balik status fungsi driver agar mudah diintegrasikan ke lapisan aplikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyeragamkan kode balik status fungsi driver agar mudah diintegrasikan ke lapisan aplikasi.</p>
  <h4>Poin bahasan</h4><p>Seluruh driver sebaiknya memakai satu tipe status seragam (<code>drv_status_t</code>: <code>DRV_OK</code>, <code>DRV_ERR_PARAM</code>, <code>DRV_ERR_BUSY</code>, <code>DRV_ERR_TIMEOUT</code>) untuk memudahkan pemrosesan error terpusat.</p>
  <h4>Definisi &amp; notasi</h4><p>Sesuai <strong>MISRA C:2025 D4.7</strong>, setiap informasi error yang dikembalikan fungsi wajib diperiksa pemanggilnya (MISRA, 2025).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Definisikan <code>typedef enum { DRV_OK = 0, ... } drv_status_t;</code>. 2. Periksa setiap parameter batas di awal fungsi driver.</p>
  <h4>Contoh &amp; latihan</h4><p>Pola kode status seragam mempermudah pencatatan diagnostik sekaligus pengujian unit mock di host PC. Latihan: sebutkan dampak mengabaikan nilai balik <code>DRV_ERR_BUSY</code> saat memicu transaksi SPI kedua.</p>
  <h4>Batas Cakupan</h4><p>Kontrak kualitas antarmuka driver. Fokus pada periferal komunikasi serial sinkron/asinkron dasar; tumpukan protokol jaringan kompleks berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan driver Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengembalikan <code>0</code> untuk sukses pada satu driver tetapi <code>1</code> untuk sukses pada driver lain.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: State Machine (FSM) dalam Embedded C</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas implementasi <em>Finite State Machine</em> terstruktur untuk menggantikan percabangan <code>if-else</code> bertumpuk yang rapuh.</p>
  <details>
  <summary><h3>A. Konsep State, Event, Guard, dan Action</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memodelkan perilaku mesin industri ke dalam diagram keadaan yang tegas dan mudah diverifikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memodelkan perilaku mesin industri ke dalam diagram keadaan yang tegas dan mudah diverifikasi.</p>
  <h4>Poin bahasan</h4><p><strong>State</strong> adalah keadaan sistem saat ini (<code>IDLE</code>, <code>RUNNING</code>, <code>FAULT</code>). <strong>Event</strong> adalah pemicu (<code>EV_START</code>, <code>EV_STOP</code>). <strong>Guard</strong> adalah syarat (<code>suhu &lt; 80</code>). <strong>Action</strong> adalah keluaran saat transisi.</p>
  <h4>Definisi &amp; notasi</h4><p>Model FSM memastikan mesin selalu berada di tepat satu keadaan terdefinisi pada setiap waktu (Valvano, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. State <code>IDLE</code> + <code>EV_START</code> + <code>[guard pintu tertutup]</code> → transisi ke <code>RUNNING</code> + nyalakan motor.</p>
  <h4>Contoh &amp; latihan</h4><p>Penggunaan FSM menyingkirkan keadaan &#x27;antara&#x27; yang membingungkan saat dua tombol ditekan berbarengan. Latihan: sebutkan mengapa status <code>FAULT</code> sebaiknya memiliki transisi keluar khusus (<em>reset eksplisit</em>).</p>
  <h4>Batas Cakupan</h4><p>Dasar logika kendali sekuensial bersih. Fokus pada pola arsitektur firmware seperti state machine dan ring buffer; pengujian unit host dibahas pada Bab 15.</p>
  <h4>Keterkaitan</h4><p>Diterapkan pada studi kasus Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan 6 variabel boolean terpisah (<code>is_run</code>, <code>is_stop</code>, <code>is_err</code>, ...) yang bisa bertentangan.</p>
  </details>
  <details>
  <summary><h3>B. Implementasi FSM Menggunakan <code>enum</code> dan <code>switch-case</code></h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menulis pola FSM klasik yang ringan, terbaca jelas, dan efisien di semua mikrokontroler.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menulis pola FSM klasik yang ringan, terbaca jelas, dan efisien di semua mikrokontroler.</p>
  <h4>Poin bahasan</h4><p>Definisikan seluruh status sebagai <code>typedef enum { ST_IDLE, ST_RUN, ST_ERR } state_t;</code>. Di dalam fungsi <code>fsm_step(event_t ev)</code>, gunakan <code>switch(current_state)</code> dengan blok <code>default:</code> aman.</p>
  <h4>Definisi &amp; notasi</h4><p>Cabang <code>default:</code> wajib ada untuk memulihkan sistem ke <code>ST_ERR</code> atau <code>ST_IDLE</code> bila terjadi nilai korup (<strong>MISRA C:2025</strong>) (MISRA, 2025).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Deklarasikan <code>static state_t st = ST_IDLE;</code>. 2. Evaluasi <code>switch(st)</code> terhadap event masuk. 3. Perbarui <code>st</code> secara terpusat.</p>
  <h4>Contoh &amp; latihan</h4><p>Pola <code>switch-case</code> sangat cepat dikompilasi GCC menjadi <em>jump table</em> di Flash tanpa menghabiskan RAM. Latihan: apa yang terjadi bila satu <code>case</code> lupa menambahkan <code>break;</code>?</p>
  <h4>Batas Cakupan</h4><p>Pola FSM paling populer untuk tim kecil. Fokus pada pola arsitektur firmware seperti state machine dan ring buffer; pengujian unit host dibahas pada Bab 15.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 14 tentang MISRA.</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan cabang <code>default:</code> dengan anggapan nilai <code>enum</code> tidak mungkin rusak akibat gangguan listrik.</p>
  </details>
  <details>
  <summary><h3>C. Implementasi FSM Berbasis Tabel Transisi (Table-Driven)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyusun aturan transisi sebagai data tabel <code>const</code> di Flash agar mudah diaudit dan diperluas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun aturan transisi sebagai data tabel <code>const</code> di Flash agar mudah diaudit dan diperluas.</p>
  <h4>Poin bahasan</h4><p>Setiap baris tabel berisi <code>{state_awal, event, state_tujuan, fungsi_aksi}</code>. Mesin FSM cukup memindai tabel dan menjalankan fungsi aksi bila pasangan cocok.</p>
  <h4>Definisi &amp; notasi</h4><p>Menempatkan tabel transisi sebagai <code>static const</code> menyimpannya 100% di Flash (<code>.rodata</code>) (Barr &amp; Massa, 2006).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tambah aturan baru cukup menambah satu baris di array tabel. 2. Tidak perlu membongkar ulang <code>switch-case</code> besar.</p>
  <h4>Contoh &amp; latihan</h4><p>Struktur tabel sangat cocok ditinjau bersama insinyur mekanik/proses karena menyerupai matriks aksi nyata. Latihan: kapan FSM <em>table-driven</em> lebih menguntungkan dibanding <code>switch-case</code>?</p>
  <h4>Batas Cakupan</h4><p>Pola FSM berskala menengah-besar. Fokus pada pola arsitektur firmware seperti state machine dan ring buffer; pengujian unit host dibahas pada Bab 15.</p>
  <h4>Keterkaitan</h4><p>Menerapkan function pointer Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menaruh pointer fungsi yang belum dicek <code>!= NULL</code> di dalam tabel transisi.</p>
  </details>
  <details>
  <summary><h3>D. Pola Entry Action, Do Activity, dan Exit Action</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengelola pembersihan sumber daya otomatis saat meninggalkan suatu keadaan menuju keadaan lain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengelola pembersihan sumber daya otomatis saat meninggalkan suatu keadaan menuju keadaan lain.</p>
  <h4>Poin bahasan</h4><p><strong>Entry</strong> berjalan sekali saat masuk state (misal nyalakan pemanas). <strong>Do</strong> berjalan berulang selama berada di state (jaga suhu). <strong>Exit</strong> berjalan sekali saat keluar (matikan pemanas).</p>
  <h4>Definisi &amp; notasi</h4><p>Pemisahan <code>on_exit</code> mencegah aktuator tertinggal menyala saat terjadi perpindahan darurat ke <code>FAULT</code> (Valvano, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. <code>IDLE → HEAT</code>: jalankan <code>entry_heat()</code>. 2. Saat <code>EV_ESTOP</code>: jalankan <code>exit_heat()</code> (SSR mati) → masuk <code>FAULT</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Menempatkan perintah mematikan aktuator pada aksi <code>exit</code> menjamin tidak ada jalur keluar darurat yang lupa mematikan beban. Latihan: beri satu contoh aksi yang tepat ditaruh di <code>entry</code> state <code>CALIBRATE</code>.</p>
  <h4>Batas Cakupan</h4><p>Pola kontrol sekuensial tangguh. Fokus pada pola arsitektur firmware seperti state machine dan ring buffer; pengujian unit host dibahas pada Bab 15.</p>
  <h4>Keterkaitan</h4><p>Diterapkan pada mesin uji Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mematikan relay hanya pada jalur transisi normal tetapi lupa mematikannya di jalur transisi error.</p>
  </details>
  <details>
  <summary><h3>E. Mencatat Histori Transisi State untuk Diagnostik</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyimpan 8–16 transisi keadaan terakhir di SRAM untuk melacak urutan pemicu kegagalan lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyimpan 8–16 transisi keadaan terakhir di SRAM untuk melacak urutan pemicu kegagalan lapangan.</p>
  <h4>Poin bahasan</h4><p>Sebuah array melingkar kecil menyimpan pasangan <code>{timestamp, state_lama, event, state_baru}</code> setiap kali transisi terjadi. Bila mesin masuk <code>FAULT</code>, urutan kejadian sebelumnya siap dibaca lewat UART.</p>
  <h4>Definisi &amp; notasi</h4><p>Biaya ruang sangat minim (contoh 16 entri × 8 byte = hanya <code>128 byte</code> SRAM) dengan nilai diagnostik tinggi (Barr &amp; Massa, 2006).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Catat kode <code>event</code> saat tiap transisi. 2. Saat <code>ST_FAULT</code>, cetak 8 kejadian terakhir ke log serial.</p>
  <h4>Contoh &amp; latihan</h4><p>Log transisi kecil ini langsung menjawab pertanyaan klasik di pabrik: &#x27;tombol atau sensor mana yang terakhir memicu trip?&#x27;. Latihan: mengapa mencatat hanya kode state saat ini kurang cukup saat investigasi?</p>
  <h4>Batas Cakupan</h4><p>Kemudahan diagnosis lapangan. Fokus pada pola arsitektur firmware seperti state machine dan ring buffer; pengujian unit host dibahas pada Bab 15.</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan FSM Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Melakukan <code>printf()</code> panjang setiap kali FSM berpindah state di dalam loop sangat cepat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Portabilitas Kode dan Modularitas Proyek</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas struktur folder proyek, pemisahan header/sumber, serta penulisan kode C yang tahan perubahan chip.</p>
  <details>
  <summary><h3>A. Struktur Direktori Proyek Embedded Profesional</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyusun tata letak folder <code>app/</code>, <code>drivers/</code>, <code>bsp/</code>, <code>third_party/</code>, dan <code>tests/</code> secara rapi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun tata letak folder <code>app/</code>, <code>drivers/</code>, <code>bsp/</code>, <code>third_party/</code>, dan <code>tests/</code> secara rapi.</p>
  <h4>Poin bahasan</h4><p>Memisahkan kode bisnis aplikasi dari driver periferal dan pustaka pihak ketiga mempermudah pencarian bug, peninjauan kode, dan pembaruan pustaka vendor.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap modul memiliki sepasang berkas <code>nama.h</code> (kontrak publik) dan <code>nama.c</code> (implementasi tersembunyi) (Barr &amp; Massa, 2006).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. <code>include/ &amp; src/</code> untuk aplikasi. 2. <code>drivers/</code> untuk periferal chip. 3. <code>tests/</code> untuk pengujian unit host.</p>
  <h4>Contoh &amp; latihan</h4><p>Hindari mengedit langsung berkas di dalam folder <code>third_party/</code> atau pustaka HAL vendor agar pembaruan versi tetap mulus. Latihan: sebutkan dampak menumpuk seluruh 3.000 baris kode di dalam satu berkas <code>main.c</code>.</p>
  <h4>Batas Cakupan</h4><p>Standar kerja tim rekayasa firmware. Fokus pada teknik optimasi ukuran dan kecepatan GCC; audit kepatuhan keamanan statis dibahas pada Bab 14.</p>
  <h4>Keterkaitan</h4><p>Menunjang pemeliharaan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mencampur logika aplikasi buatan sendiri di dalam berkas hasil generate otomatis IDE.</p>
  </details>
  <details>
  <summary><h3>B. Aturan Header Bersih dan Mencegah Tentative Definition (MISRA C:2025)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menjaga berkas <code>.h</code> hanya berisi deklarasi antarmuka tanpa alokasi variabel ganda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjaga berkas <code>.h</code> hanya berisi deklarasi antarmuka tanpa alokasi variabel ganda.</p>
  <h4>Poin bahasan</h4><p>Jangan pernah mendefinisikan variabel atau badan fungsi biasa di dalam berkas <code>.h</code>. Aturan baru <strong>MISRA C:2025 Rule 8.18</strong> dan <strong>8.19</strong> memperketat larangan <em>tentative definition</em> di header dan deklarasi <code>extern</code> liar di file <code>.c</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap deklarasi <code>extern</code> publik wajib berada tepat di berkas <code>.h</code> modul pemiliknya (MISRA, 2025).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Di <code>sensor.c</code>: <code>uint32_t g_count = 0U;</code>. 2. Di <code>sensor.h</code>: <code>extern uint32_t g_count;</code> (atau lebih baik fungsi getter).</p>
  <h4>Contoh &amp; latihan</h4><p>Menghindari deklarasi <code>extern</code> tersembunyi di tengah file <code>.c</code> membuat ketergantungan antar modul 100% transparan. Latihan: mengapa fungsi <em>getter</em> lebih aman dibanding mengekspos variabel global <code>extern</code>?</p>
  <h4>Batas Cakupan</h4><p>Kepatuhan standar modern MISRA C:2025. Fokus pada teknik optimasi ukuran dan kecepatan GCC; audit kepatuhan keamanan statis dibahas pada Bab 14.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 4 tentang <code>static</code>.</p>
  <h4>Kesalahan umum</h4><p>Menulis <code>int x;</code> tanpa <code>extern</code> di berkas header yang di-include oleh tiga berkas <code>.c</code>.</p>
  </details>
  <details>
  <summary><h3>C. Menghilangkan Ekstensi Kompiler Tidak Standar</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengisolasi fitur khusus GCC/IAR/ARMCC di balik makro abstraksi tipis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengisolasi fitur khusus GCC/IAR/ARMCC di balik makro abstraksi tipis.</p>
  <h4>Poin bahasan</h4><p>Kata kunci spesifik vendor seperti <code>__attribute__((aligned(4)))</code>, <code>__IO</code>, atau <code>asm(&quot;nop&quot;)</code> sebaiknya dibungkus makro (misal <code>ALIGNED(4)</code> atau <code>MEM_BARRIER()</code>), agar kode mudah pindah kompiler.</p>
  <h4>Definisi &amp; notasi</h4><p>Direktif <strong>MISRA C:2025 D4.3</strong> menyarankan kode <em>assembly</em> diisolasi rapat di dalam fungsi/makro khusus (MISRA, 2025).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Buat header <code>port_compiler.h</code>. 2. Petakan <code>#ifdef __GNUC__</code> ke sintaks GCC. 3. Kode aplikasi tetap 100% ISO C standar.</p>
  <h4>Contoh &amp; latihan</h4><p>Isolasi ini mempermudah menjalankan <em>unit test</em> kode aplikasi memakai GCC desktop x86 maupun analisis statis lintas platform. Latihan: sebutkan satu risiko bila menyebar instruksi <code>asm(...)</code> mentah di banyak file.</p>
  <h4>Batas Cakupan</h4><p>Strategi portabilitas jangka panjang. Fokus pada teknik optimasi ukuran dan kecepatan GCC; audit kepatuhan keamanan statis dibahas pada Bab 14.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 11 tentang HAL/BSP.</p>
  <h4>Kesalahan umum</h4><p>Menaruh ekstensi GCC tidak standar langsung di dalam algoritma kendali PID murni.</p>
  </details>
  <details>
  <summary><h3>D. Automasi Build dengan Makefile atau CMake</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memastikan kompilasi proyek dapat direproduksi identik di komputer mana pun dan server CI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan kompilasi proyek dapat direproduksi identik di komputer mana pun dan server CI.</p>
  <h4>Poin bahasan</h4><p>Ketergantungan penuh pada tombol &#x27;Build&#x27; di dalam satu IDE tertentu menyulitkan otomasi pengujian. Berkas <strong>Makefile/CMake</strong> merekam seluruh flag kompiler, path include, dan linker script secara eksplisit.</p>
  <h4>Definisi &amp; notasi</h4><p>Build yang dapat direproduksi (<em>reproducible build</em>) memastikan biner identik keluar dari kode sumber yang sama (Barr &amp; Massa, 2006).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Definisikan target <code>all</code>, <code>clean</code>, dan <code>flash</code> di Makefile. 2. Jalankan <code>make</code> dari terminal/CI.</p>
  <h4>Contoh &amp; latihan</h4><p>Penggunaan CMake/Makefile memungkinkan pengecekan kompilasi <code>-Wall -Wextra -Werror</code> otomatis setiap kali commit didorong ke Git. Latihan: mengapa flag <code>-Werror</code> sangat membantu menjaga kualitas kode tim?</p>
  <h4>Batas Cakupan</h4><p>Fondasi praktik DevOps firmware. Fokus pada teknik optimasi ukuran dan kecepatan GCC; audit kepatuhan keamanan statis dibahas pada Bab 14.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pengujian Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengandalkan pengaturan GUI IDE lokal yang tidak disimpan ke repositori Git.</p>
  </details>
  <details>
  <summary><h3>E. Penggunaan <code>static_assert</code> untuk Verifikasi Waktu Kompilasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memeriksa asumsi ukuran struct, ukuran buffer, dan konstanta konfigurasi sebelum biner dibuat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa asumsi ukuran struct, ukuran buffer, dan konstanta konfigurasi sebelum biner dibuat.</p>
  <h4>Poin bahasan</h4><p>C11/C23 menyediakan <strong><code>static_assert(kondisi, pesan)</code></strong> yang menghentikan proses kompilasi seketika bila asumsi ukuran memori atau offset register meleset.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemeriksaan waktu kompilasi memakan <strong>0 byte Flash</strong> dan <strong>0 siklus CPU</strong> saat program berjalan (ISO/IEC, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tulis <code>static_assert(sizeof(pkt_t) == 16U, &quot;Ukuran paket harus 16 byte&quot;);</code>. 2. Bila berubah, kompilasi langsung gagal.</p>
  <h4>Contoh &amp; latihan</h4><p>Teknik defensif murah ini langsung menangkap perubahan padding struct atau salah konfigurasi makro sebelum kode sempat diunggah ke chip. Latihan: beri satu contoh asumsi hardware yang cocok diuji memakai <code>static_assert</code>.</p>
  <h4>Batas Cakupan</h4><p>Jaminan kebenaran sejak tahap build. Fokus pada teknik optimasi ukuran dan kecepatan GCC; audit kepatuhan keamanan statis dibahas pada Bab 14.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 6 tentang alignment.</p>
  <h4>Kesalahan umum</h4><p>Mengira pengecekan <code>assert()</code> waktu jalan gratis tanpa memakan ruang Flash string pesan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Pengantar Standar Kualitas dan Keamanan: MISRA C:2025</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan aturan utama MISRA C:2025 yang paling relevan untuk firmware mesin dan industri kritis.</p>
  <details>
  <summary><h3>A. Tujuan dan Kategori Aturan MISRA C:2025</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memahami pembagian 223 pedoman MISRA C:2025 ke dalam tingkat <em>Mandatory</em>, <em>Required</em>, dan <em>Advisory</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami pembagian 223 pedoman MISRA C:2025 ke dalam tingkat <em>Mandatory</em>, <em>Required</em>, dan <em>Advisory</em>.</p>
  <h4>Poin bahasan</h4><p><strong>MISRA C:2025</strong> (pembaruan Maret 2025 yang menggantikan 2023/2012) berisi <strong>223 pedoman</strong> (22 Directives dan 201 Rules): <strong>22 Mandatory</strong> (wajib mutlak), <strong>153 Required</strong> (wajib kecuali penyimpangan terdokumentasi), dan <strong>47 Advisory</strong> (saran kuat).</p>
  <h4>Definisi &amp; notasi</h4><p>Tujuan utama MISRA adalah menghilangkan <em>undefined</em>, <em>unspecified</em>, dan <em>implementation-defined behavior</em> dari bahasa C (MISRA, 2025).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Mulai dari subset aturan <em>Mandatory</em> terlebih dahulu. 2. Catat setiap penyimpangan resmi beserta alasan teknisnya (<em>deviation record</em>).</p>
  <h4>Contoh &amp; latihan</h4><p>Menerapkan MISRA bertahap pada proyek mekatronika langsung memangkas kelas bug memori dan konversi tipe yang paling mahal. Latihan: sebutkan perbedaan tingkat <em>Mandatory</em> dan <em>Required</em> dalam MISRA.</p>
  <h4>Batas Cakupan</h4><p>Pengenalan standar industri keselamatan. Fokus pada disiplin keselamatan MISRA C:2025 dan analisis statis; sertifikasi produk fungsional (ISO 26262/IEC 61508) di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Terkait dengan standar IEC 61508/ISO 26262.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kepatuhan MISRA berarti menonaktifkan aturan secara diam-diam tanpa dokumentasi.</p>
  </details>
  <details>
  <summary><h3>B. Lima Aturan MISRA Paling Berdampak di Proyek Harian</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengenali aturan praktis yang langsung meningkatkan keamanan kode tanpa memperlambat pengembangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali aturan praktis yang langsung meningkatkan keamanan kode tanpa memperlambat pengembangan.</p>
  <h4>Poin bahasan</h4><p>Prioritas cepat: (1) <strong>D4.6</strong> tipe lebar pasti <code>stdint.h</code>; (2) <strong>D4.12</strong> larangan <code>malloc/free</code>; (3) <strong>R11.11</strong> cek <code>ptr != NULL</code> eksplisit; (4) <strong>R19.3</strong> larangan baca anggota union tidak aktif; (5) <strong>R15.x</strong> cabang <code>default</code> wajib di <code>switch</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan-aturan ini mencegah kelas error paling sering penyebab crash di sistem tertanam (MISRA, 2025).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Audit 1 berkas driver terhadap 5 aturan di atas. 2. Perbaiki temuan konversi tipe dan pengecekan <code>NULL</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Menjalankan pemeriksaan 5 aturan inti ini saja sudah membuat kualitas kode melompat drastis dibanding kode hobi biasa. Latihan: mana dari lima aturan tersebut yang paling sering dilanggar pemula saat mengolah protokol biner?</p>
  <h4>Batas Cakupan</h4><p>Penerapan praktis dan realistis. Fokus pada disiplin keselamatan MISRA C:2025 dan analisis statis; sertifikasi produk fungsional (ISO 26262/IEC 61508) di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Merangkum aturan pada Bab 1, 3, 5, 6, 12.</p>
  <h4>Kesalahan umum</h4><p>Mencoba mengaktifkan semua 223 aturan sekaligus di kode legasi tanpa rencana prioritas bertahap.</p>
  </details>
  <details>
  <summary><h3>C. Static Code Analysis (<code>cppcheck</code> dan Flag Peringatan GCC)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menggunakan alat otomatis untuk menemukan bug potensial tanpa menjalankan perangkat keras.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan alat otomatis untuk menemukan bug potensial tanpa menjalankan perangkat keras.</p>
  <h4>Poin bahasan</h4><p><strong>Static analyzer</strong> seperti <code>cppcheck</code>, Polyspace, atau flag ketat GCC (<code>-Wall -Wextra -Wconversion -Wshadow -Wundef</code>) memeriksa jalur kode yang jarang tereksekusi saat pengujian normal.</p>
  <h4>Definisi &amp; notasi</h4><p>Menangkap <em>variable shadowing</em>, perbandingan selalu benar/salah, dan kebocoran resource sejak di komputer pengembang (Barr &amp; Massa, 2006).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Jalankan <code>cppcheck --enable=all src/</code>. 2. Aktifkan <code>-Wall -Wextra -Wshadow</code> di Makefile. 3. Targetkan <code>0 warnings</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Integrasi <code>cppcheck</code> pada setiap commit Git menjaga kebersihan basis kode ketika dikerjakan banyak insinyur. Latihan: jelaskan risiko bug akibat <em>variable shadowing</em> (variabel lokal bernama sama dengan variabel global).</p>
  <h4>Batas Cakupan</h4><p>Otomasi kendali mutu perangkat lunak. Fokus pada disiplin keselamatan MISRA C:2025 dan analisis statis; sertifikasi produk fungsional (ISO 26262/IEC 61508) di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menunjang CI/CD Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan 150 peringatan kompiler menumpuk hingga peringatan kritis baru tenggelam tak terbaca.</p>
  </details>
  <details>
  <summary><h3>D. Defensive Programming dan Assert Waktu Jalan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memvalidasi prasyarat fungsi internal secara eksplisit serta memulihkan keadaan tak terduga dengan aman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memvalidasi prasyarat fungsi internal secara eksplisit serta memulihkan keadaan tak terduga dengan aman.</p>
  <h4>Poin bahasan</h4><p>Gunakan <strong>assert</strong> selama pengembangan untuk menangkap pelanggaran kontrak internal (misal indeks di luar rentang), dan siapkan penanganan error eksplisit (<strong>fallback aman</strong>) untuk seluruh data eksternal.</p>
  <h4>Definisi &amp; notasi</h4><p>Sesuai <strong>MISRA C:2025 D4.14</strong>, nilai dari sensor, ADC, atau paket komunikasi wajib selalu divalidasi batasnya (MISRA, 2025).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Cek <code>if (rpm &gt; RPM_MAX) return ERR_RANGE;</code>. 2. Saat assertion gagal di lab, catat baris dan file lalu hentikan aman.</p>
  <h4>Contoh &amp; latihan</h4><p>Perlu dibedakan tegas: <em>assert</em> menangkap bug programmer; <em>error handling</em> menangkap gangguan nyata dari dunia luar. Latihan: mengapa validasi input pengguna tidak boleh hanya mengandalkan makro <code>assert()</code> yang dimatikan di mode Release?</p>
  <h4>Batas Cakupan</h4><p>Penulisan kode tangguh tahan gangguan. Fokus pada disiplin keselamatan MISRA C:2025 dan analisis statis; sertifikasi produk fungsional (ISO 26262/IEC 61508) di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 11 tentang CRC.</p>
  <h4>Kesalahan umum</h4><p>Memakai <code>assert()</code> sebagai satu-satunya proteksi terhadap kabel sensor putus di lapangan.</p>
  </details>
  <details>
  <summary><h3>E. Memahami Kode <em>Undefined Behavior</em> yang Sering Terjadi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghindari konstruksi C yang dapat diubah atau dihapus tak terduga oleh optimasi kompiler.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari konstruksi C yang dapat diubah atau dihapus tak terduga oleh optimasi kompiler.</p>
  <h4>Poin bahasan</h4><p>Contoh klasik <strong>UB</strong> (<em>Undefined Behavior</em>): pembagian oleh nol, pergeseran bit ≥ lebar tipe (contoh <code>1U &lt;&lt; 32</code>), overflow integer bertanda (<code>signed</code>), serta dereferensi pointer <code>NULL</code> atau <em>dangling</em>.</p>
  <h4>Definisi &amp; notasi</h4><p>Kompiler modern berasumsi UB tidak pernah terjadi sehingga berhak menghapus blok <code>if</code> terkait saat <code>-O2/-O3</code> (ISO/IEC, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Uji <code>if (shift &lt; 32U) val = 1U &lt;&lt; shift;</code>. 2. Pastikan pembagi <code>!= 0</code> sebelum operasi <code>/</code> atau <code>%</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Banyak bug aneh &#x27;hanya rusak saat <code>-O2</code>&#x27; berakar dari kode yang memicu <em>undefined behavior</em>. Latihan: mengapa <code>int x = INT_MAX; if (x + 1 &lt; x)</code> bisa dihapus oleh kompiler modern?</p>
  <h4>Batas Cakupan</h4><p>Kesadaran mendalam semantik bahasa C. Fokus pada disiplin keselamatan MISRA C:2025 dan analisis statis; sertifikasi produk fungsional (ISO 26262/IEC 61508) di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan standar Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan hasil overflow <em>signed integer</em> melingkar normal seperti <em>unsigned</em>.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Pola Pengujian Unit Firmware pada Komputer Host</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas teknik menguji logika algoritma kontrol dan pengurai protokol di PC sebelum diunggah ke chip.</p>
  <details>
  <summary><h3>A. Mengapa Unit Testing Host-Based Mempercepat Rekayasa</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menguji ribuan kasus batas dalam milidetik tanpa menunggu proses <em>flash</em> dan <em>debug</em> hardware.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji ribuan kasus batas dalam milidetik tanpa menunggu proses <em>flash</em> dan <em>debug</em> hardware.</p>
  <h4>Poin bahasan</h4><p>Bila logika murni (PID, FSM, CRC, parser paket) dipisahkan dari register MCU, kode tersebut bisa dikompilasi memakai GCC biasa di PC dan diuji otomatis oleh framework ringan seperti <strong>Unity</strong> atau <strong>CMocka</strong>.</p>
  <h4>Definisi &amp; notasi</h4><p>Menemukan bug logika di komputer host berbiaya jauh lebih murah dibanding melacaknya di mesin pabrik (Barr &amp; Massa, 2006).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pisahkan <code>pid.c</code> (tanpa <code>#include &quot;stm32...&quot;</code>). 2. Kompilasi di PC bersama <code>test_pid.c</code>. 3. Jalankan <code>assert_equal</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Pengujian ratusan skenario ekstrem (suhu −50 °C, paket terpotong, wrap-around waktu) selesai dalam kurang dari 1 detik. Latihan: sebutkan dua modul firmware yang sangat cocok diuji di host PC.</p>
  <h4>Batas Cakupan</h4><p>Pendekatan pengembangan modern. Fokus pada pengujian unit host, stub hardware, dan CI firmware; pengujian mekanis/HIL penuh dibahas bersama integrasi sistem.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan modularitas Bab 11 dan Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Hanya menguji logika algoritma kompleks langsung di papan target fisik secara manual.</p>
  </details>
  <details>
  <summary><h3>B. Membuat Mock/Stub untuk Lapisan Perangkat Keras</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mensimulasikan keluaran ADC, waktu <code>tick_ms</code>, dan penerimaan UART palsu saat uji unit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mensimulasikan keluaran ADC, waktu <code>tick_ms</code>, dan penerimaan UART palsu saat uji unit.</p>
  <h4>Poin bahasan</h4><p>Dengan membuat berkas tiruan (<strong>mock/stub</strong>) <code>mock_hal.c</code> yang menggantikan driver fisik, fungsi aplikasi dapat diuji terhadap respon sensor ekstrem atau kegagalan timeout tanpa menyentuh kabel fisik.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemisahan antarmuka header memungkinkan linker host menukar <code>driver_real.c</code> dengan <code>driver_mock.c</code> secara bersih (Valvano, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Buat <code>mock_adc_set(4095)</code>. 2. Panggil <code>app_step()</code>. 3. Pastikan output <code>mock_relay_state()</code> bernilai <code>OFF</code> (alarm over-temp).</p>
  <h4>Contoh &amp; latihan</h4><p>Pola ini sangat efektif menguji cabang penanganan error yang sulit direproduksi di dunia nyata (seperti sensor korsleting). Latihan: bagaimana cara menguji perilaku <em>wrap-around</em> <code>tick_ms</code> di komputer PC?</p>
  <h4>Batas Cakupan</h4><p>Teknik isolasi pengujian perangkat lunak. Fokus pada pengujian unit host, stub hardware, dan CI firmware; pengujian mekanis/HIL penuh dibahas bersama integrasi sistem.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 10 tentang timeout.</p>
  <h4>Kesalahan umum</h4><p>Menulis <code>#include &lt;stm32f4xx.h&gt;</code> langsung di dalam berkas logika kontrol bisnis.</p>
  </details>
  <details>
  <summary><h3>C. Pengujian Kasus Batas (Boundary Value &amp; Fuzzing Sederhana)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menemukan celah buffer overflow dan saturasi dengan menyuntikkan nilai ekstrem ke fungsi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menemukan celah buffer overflow dan saturasi dengan menyuntikkan nilai ekstrem ke fungsi.</p>
  <h4>Poin bahasan</h4><p>Selalu uji lima titik penting: <strong><code>min - 1</code>, <code>min</code>, <code>nominal</code>, <code>max</code>, dan <code>max + 1</code></strong>, ditambah masukan acak panjang nol atau pointer <code>NULL</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Uji batas secara sistematis langsung mengungkap bug <em>off-by-one</em> pada ring buffer dan parser protokol (MISRA, 2025).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Uji parser dengan panjang <code>0</code>, <code>1</code>, <code>MAX</code>, <code>MAX + 1</code>, dan CRC rusak. 2. Pastikan tidak ada crash maupun baca di luar batas.</p>
  <h4>Contoh &amp; latihan</h4><p>Penemuan satu celah <em>off-by-one</em> di lab jauh lebih baik daripada terjadinya <em>HardFault</em> di lokasi pelanggan. Latihan: sebutkan empat kasus uji batas untuk fungsi <code>ring_buf_push()</code>.</p>
  <h4>Batas Cakupan</h4><p>Kedisiplinan verifikasi kualitas. Fokus pada pengujian unit host, stub hardware, dan CI firmware; pengujian mekanis/HIL penuh dibahas bersama integrasi sistem.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 6 dan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Hanya menguji skenario ideal (<em>happy path</em>) lalu menyatakan modul sudah siap produksi.</p>
  </details>
  <details>
  <summary><h3>D. Hardware-in-the-Loop (HIL) Sederhana di Meja Kerja</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menggabungkan pengujian otomatis kode nyata di MCU fisik memakai stimulator sinyal luar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggabungkan pengujian otomatis kode nyata di MCU fisik memakai stimulator sinyal luar.</p>
  <h4>Poin bahasan</h4><p>Setelah unit test host lulus, papan target diuji memakai skrip Python + adaptor serial/logic analyzer untuk menyuntikkan input listrik nyata serta memeriksa pulsa PWM keluaran.</p>
  <h4>Definisi &amp; notasi</h4><p>HIL memverifikasi perilaku timing nyata, interupsi, dan konfigurasi clock yang tidak dapat diuji penuh di PC (Valvano, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Skrip mengirim paket perintah lewat USB-UART. 2. Board merespons. 3. Skrip memvalidasi keluaran dan durasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pengujian regresi otomatis memastikan perbaikan bug baru tidak merusak fitur lama yang sudah jalan. Latihan: apa yang dapat ditemukan oleh uji HIL tetapi tidak dapat ditemukan oleh unit test PC?</p>
  <h4>Batas Cakupan</h4><p>Jembatan antara kode dan hardware nyata. Fokus pada pengujian unit host, stub hardware, dan CI firmware; pengujian mekanis/HIL penuh dibahas bersama integrasi sistem.</p>
  <h4>Keterkaitan</h4><p>Menutup siklus verifikasi Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menganggap unit test PC lulus sudah menjamin 100% konfigurasi pin dan register MCU benar.</p>
  </details>
  <details>
  <summary><h3>E. Integrasi Pengujian ke Dalam Alur Kerja Git (CI)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menjalankan build silang, static analysis, dan unit test otomatis pada setiap perubahan kode.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan build silang, static analysis, dan unit test otomatis pada setiap perubahan kode.</p>
  <h4>Poin bahasan</h4><p>Dengan pipeline CI sederhana (seperti GitHub Actions), setiap push kode otomatis menjalankan: kompilasi <code>arm-none-eabi-gcc</code>, <code>size</code>, <code>cppcheck</code>, dan unit test GCC host.</p>
  <h4>Definisi &amp; notasi</h4><p>Umpan balik otomatis menjaga cabang utama repositori selalu berada dalam keadaan bersih dan siap produksi (Barr &amp; Massa, 2006).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Step 1: compile target (<code>-Werror</code>). 2. Step 2: lapor ukuran Flash/SRAM. 3. Step 3: run host unit tests.</p>
  <h4>Contoh &amp; latihan</h4><p>Melihat tren ukuran Flash dan RAM pada setiap build langsung memberi peringatan dini jika pustaka baru terlalu gemuk. Latihan: sebutkan dua keuntungan menjalankan build CI di server bersih terpisah.</p>
  <h4>Batas Cakupan</h4><p>Praktik rekayasa firmware modern. Fokus pada pengujian unit host, stub hardware, dan CI firmware; pengujian mekanis/HIL penuh dibahas bersama integrasi sistem.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Makefile Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengandalkan satu laptop pengembang tertentu untuk membangun biner produksi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Studi Kasus 1: Parser Protokol Serial &amp; State Machine Tangguh</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkai ring buffer, parser non-blokir, validasi CRC-16, dan FSM menjadi modul komunikasi industri siap pakai.</p>
  <details>
  <summary><h3>A. Format Bingkai Paket Biner yang Aman</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Merancang struktur paket komunikasi tahan sinkronisasi ulang saat satu byte hilang di jalur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang struktur paket komunikasi tahan sinkronisasi ulang saat satu byte hilang di jalur.</p>
  <h4>Poin bahasan</h4><p>Paket biner andal terdiri dari: <strong>Header sinkronisasi</strong> (<code>0xAA 0x55</code>), <strong>Panjang payload</strong> (<code>LEN</code>), <strong>Tipe perintah</strong> (<code>CMD</code>), <strong>Payload</strong>, dan <strong>CRC-16</strong> di ujung akhir.</p>
  <h4>Definisi &amp; notasi</h4><p>Penggunaan header 2-byte dan batas maksimum <code>LEN ≤ MAX_PAYLOAD</code> mencegah alokasi berlebih akibat byte korup (Barr &amp; Massa, 2006).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Format: <code>[0xAA][0x55][LEN][CMD][DATA...][CRC_L][CRC_H]</code>. 2. Tolak segera jika <code>LEN &gt; 64</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Jangan mengandalkan jeda waktu diam semata untuk memisahkan paket jika jalur komunikasi rentan terpotong. Latihan: mengapa dua byte header sinkronisasi lebih baik dibanding satu byte saja?</p>
  <h4>Batas Cakupan</h4><p>Desain protokol lapangan kokoh. Fokus pada verifikasi integritas firmware (CRC, watchdog, fail-safe); kriptografi penuh berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 3, Bab 11, dan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengirim struct C mentah langsung tanpa header penanda awal maupun pemeriksaan CRC.</p>
  </details>
  <details>
  <summary><h3>B. Implementasi Parser Byte-per-Byte Berbasis FSM</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengurai paket komunikasi secara inkremental dari ring buffer tanpa pernah memblokir loop utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengurai paket komunikasi secara inkremental dari ring buffer tanpa pernah memblokir loop utama.</p>
  <h4>Poin bahasan</h4><p>Parser menerima satu byte tiap panggilan (<code>parser_feed(uint8_t b)</code>) dan berpindah melewati status: <code>WAIT_HDR1 → WAIT_HDR2 → READ_LEN → READ_CMD → READ_PAYLOAD → READ_CRC</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Desain inkremental menjamin satu byte cacat tidak akan mengunci seluruh sistem, melainkan langsung kembali ke <code>WAIT_HDR1</code> (Valvano, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Selama belum lengkap, fungsi segera kembali. 2. Bila <code>CRC</code> cocok, naikkan flag <code>packet_ready</code>. 3. Bila gagal, buang dan reset state.</p>
  <h4>Contoh &amp; latihan</h4><p>Parser byte-per-byte mudah diuji di host PC memakai unit test karena tidak membutuhkan periferal UART asli. Latihan: apa yang terjadi bila nilai <code>LEN</code> terbaca rusak sebesar <code>250</code> tanpa pengecekan batas atas?</p>
  <h4>Batas Cakupan</h4><p>Penerapan nyata FSM Bab 12. Fokus pada verifikasi integritas firmware (CRC, watchdog, fail-safe); kriptografi penuh berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menyatu dengan ring buffer Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Memakai loop tunggu hingga <code>N</code> byte terkumpul penuh di dalam satu panggilan fungsi.</p>
  </details>
  <details>
  <summary><h3>C. Implementasi CRC-16/CCITT dan Verifikasi Integritas</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menulis rutin CRC-16 ringkas yang kebal gangguan burst derau di kabel pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menulis rutin CRC-16 ringkas yang kebal gangguan burst derau di kabel pabrik.</p>
  <h4>Poin bahasan</h4><p><strong>CRC-16/CCITT</strong> (<code>poly = 0x1021</code>, init <code>0xFFFF</code>) mampu mendeteksi seluruh error bit tunggal, ganda, ganjil, dan <em>burst error</em> hingga 16 bit secara deterministik.</p>
  <h4>Definisi &amp; notasi</h4><p>Versi <em>bitwise loop</em> memakan sangat sedikit Flash (kurang dari 100 byte); versi tabel 256 entri di Flash jauh lebih cepat (MISRA, 2025).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung CRC atas <code>[LEN, CMD, DATA...]</code>. 2. Bandingkan dengan <code>[CRC_H, CRC_L]</code> akhir. 3. Tolak bila selisih.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada jalur RS-485 panjang dekat inverter, verifikasi CRC-16 secara efektif memblokir seluruh perintah korup akibat induksi listrik. Latihan: kapan sebaiknya memilih CRC-16 versi tabel dibanding <em>loop bitwise</em>?</p>
  <h4>Batas Cakupan</h4><p>Keamanan data komunikasi eksternal. Fokus pada verifikasi integritas firmware (CRC, watchdog, fail-safe); kriptografi penuh berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 11 dan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menghitung CRC menggunakan buffer yang indeksnya lupa dikunci pada ukuran maksimum.</p>
  </details>
  <details>
  <summary><h3>D. Timeout Antar-Byte dan Reset State Parser</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mencegah parser terjebak permanen di tengah paket ketika pengirim mati mendadak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah parser terjebak permanen di tengah paket ketika pengirim mati mendadak.</p>
  <h4>Poin bahasan</h4><p>Jika pengirim berhenti setelah mengirim setengah paket, parser akan terus menunggu sisa byte. Tambahkan <strong>inter-byte timeout</strong> (misal <code>50 ms</code>) berbasis <code>tick_ms</code> untuk mereset parser kembali ke <code>WAIT_HDR1</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Gunakan perbandingan tak bertanda <code>(uint32_t)(now - last_byte_ms) &gt;= 50U</code> agar aman terhadap wrap-around (Valvano, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Perbarui <code>last_byte_ms</code> tiap byte masuk. 2. Di tugas periodik: jika <code>state != WAIT_HDR1</code> dan timeout → reset parser.</p>
  <h4>Contoh &amp; latihan</h4><p>Penambahan 3 baris kode timeout ini menuntaskan skenario kegagalan paling umum pada komunikasi lapangan RS-485/UART. Latihan: berapa nilai timeout ideal untuk paket berkecepatan <code>9.600 bps</code>?</p>
  <h4>Batas Cakupan</h4><p>Ketahanan operasi komunikasi penuh. Fokus pada verifikasi integritas firmware (CRC, watchdog, fail-safe); kriptografi penuh berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 10 tentang timeout.</p>
  <h4>Kesalahan umum</h4><p>Tidak memasang batas waktu tunggu antar byte sehingga paket setengah jadi mengacaukan paket berikutnya.</p>
  </details>
  <details>
  <summary><h3>E. Unit Test Parser Lengkap pada Host GCC</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memverifikasi lima skenario utama protokol langsung di komputer sebelum menyentuh papan target.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi lima skenario utama protokol langsung di komputer sebelum menyentuh papan target.</p>
  <h4>Poin bahasan</h4><p>Siapkan uji otomatis: (1) paket valid tunggal; (2) dua paket menempel; (3) derau acak sebelum header; (4) CRC salah; dan (5) paket terpotong dilanjutkan timeout.</p>
  <h4>Definisi &amp; notasi</h4><p>Cakupan lima skenario ini menjamin keandalan parser pada 99% kondisi gangguan kabel nyata (Barr &amp; Massa, 2006).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Jalankan kelima tes di PC dengan <code>gcc -Wall -Wextra -Werror</code>. 2. Pastikan seluruh asersi lulus 100%.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan parser yang sudah teruji penuh di PC, proses <em>bring-up</em> komunikasi di papan MCU nyata biasanya langsung bekerja pada percobaan pertama. Latihan: tambahkan satu skenario uji untuk <em>payload</em> panjang nol.</p>
  <h4>Batas Cakupan</h4><p>Validasi menyeluruh studi kasus 1. Fokus pada verifikasi integritas firmware (CRC, watchdog, fail-safe); kriptografi penuh berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Langsung menguji parser di papan target tanpa simulasi paket rusak atau derau acak.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Studi Kasus 2: Loop Kontrol PID Diskret Waktu Nyata</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyusun algoritma kendali PID berbasis fixed-point/float aman, anti-windup, serta verifikasi durasi eksekusi.</p>
  <details>
  <summary><h3>A. Persamaan PID Diskret dan Disiplin Periode Sampling <code>T_s</code></h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menerjemahkan rumus kontrol proporsional, integral, dan derivatif ke fungsi C periodik deterministik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerjemahkan rumus kontrol proporsional, integral, dan derivatif ke fungsi C periodik deterministik.</p>
  <h4>Poin bahasan</h4><p>Bentuk diskret memakai selang waktu tetap <code>T_s</code>: <strong><code>u = Kp·e + Ki·Σ(e·T_s) + Kd·(e − e_prev)/T_s</code></strong>. Konsistensi <code>T_s</code> mutlak agar suku <code>Ki</code> dan <code>Kd</code> bermakna fisis tepat.</p>
  <h4>Definisi &amp; notasi</h4><p>Jalankan perhitungan PID dari pemicu <strong>timer perangkat keras</strong> tetap, bukan dari loop utama berperiode acak (Valvano, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pilih <code>T_s = 1 ms</code> (<code>1 kHz</code>). 2. Lipat <code>T_s</code> ke konstanta <code>Ki_eff = Ki * T_s</code> dan <code>Kd_eff = Kd / T_s</code> di luar loop.</p>
  <h4>Contoh &amp; latihan</h4><p>Melipat faktor <code>T_s</code> di waktu inisialisasi menghemat dua operasi perkalian/pembagian di setiap siklus ISR cepat. Latihan: mengapa <code>Kd_eff</code> justru menjadi sangat sensitif derau bila <code>T_s</code> diperkecil terlalu ekstrem?</p>
  <h4>Batas Cakupan</h4><p>Penerapan teori kendali ke kode C. Fokus pada studi kasus kendali real-time di mikrokontroler; penurunan teori kendali domain-s/frekuensi ada di Buku 71–74.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Buku 59 tentang timer.</p>
  <h4>Kesalahan umum</h4><p>Menghitung PID di dalam superloop utama yang periodenya berubah-ubah saat mencetak log UART.</p>
  </details>
  <details>
  <summary><h3>B. Anti-Windup Integrator dan Saturasi Keluaran</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mencegah suku integral membengkak ekstrem saat aktuator sudah mencapai batas maksimum (100% PWM).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah suku integral membengkak ekstrem saat aktuator sudah mencapai batas maksimum (100% PWM).</p>
  <h4>Poin bahasan</h4><p>Jika motor tertahan macet atau diberi target tinggi, error bertahan lama sehingga integrator terus menjumlah (<em>integral windup</em>). Begitu target turun, keluaran terlambat bereaksi dan memicu <em>overshoot</em> besar.</p>
  <h4>Definisi &amp; notasi</h4><p>Solusi <strong>conditional integration (clamping)</strong>: bekukan penambahan integral saat keluaran telah jenuh ke batas atas/bawah dengan tanda error sama (Valvano, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung <code>u_unsat</code>. 2. Jepit <code>u_out</code> ke <code>[u_min, u_max]</code>. 3. Hanya perbarui <code>integrator</code> jika tidak jenuh di arah sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Menambah batas jepit (<em>clamping</em>) hanya membutuhkan 4 baris kode C namun langsung mengubah respons sistem jauh lebih stabil. Latihan: sebutkan gejala fisik motor bila anti-windup lupa dipasang.</p>
  <h4>Batas Cakupan</h4><p>Keselamatan dan stabilitas aktuator. Fokus pada studi kasus kendali real-time di mikrokontroler; penurunan teori kendali domain-s/frekuensi ada di Buku 71–74.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 8 tentang saturasi.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan akumulator integral <code>float</code> tumbuh mencapai jutaan ketika katup sudah terbuka penuh 100%.</p>
  </details>
  <details>
  <summary><h3>C. Derivative on Measurement untuk Mencegah Derivative Kick</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghilangkan lonjakan keluaran tajam sesaat ketika operator mengubah <em>setpoint</em> secara mendadak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghilangkan lonjakan keluaran tajam sesaat ketika operator mengubah <em>setpoint</em> secara mendadak.</p>
  <h4>Poin bahasan</h4><p>Saat <em>setpoint</em> melompat dari <code>100</code> ke <code>200</code>, turunan error <code>(e − e_prev)</code> melonjak raksasa (<em>kick</em>). Menggantinya dengan turunan negatif pengukuran <strong><code>−Kd · (y − y_prev)</code></strong> menghasilkan respons halus identik tanpa lonjakan.</p>
  <h4>Definisi &amp; notasi</h4><p>Turunan pengukuran menjaga sinyal aktuator bebas hentakan mekanis pada perubahan setpoint tangga (Barr &amp; Massa, 2006).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Simpan <code>y_prev = y</code>. 2. Hitung <code>d_term = -kd_eff * (y - y_prev)</code>. 3. Tambahkan filter low-pass ringan pada suku D bila berderau.</p>
  <h4>Contoh &amp; latihan</h4><p>Pola sederhana ini hampir selalu dipakai pada pengendali suhu heater, servo, dan motor industri komersial. Latihan: mengapa filter low-pass ringan sering dipasang khusus pada suku derivatif?</p>
  <h4>Batas Cakupan</h4><p>Penyempurnaan praktis kontrol diskret. Fokus pada studi kasus kendali real-time di mikrokontroler; penurunan teori kendali domain-s/frekuensi ada di Buku 71–74.</p>
  <h4>Keterkaitan</h4><p>Melengkapi subbab sebelumnya.</p>
  <h4>Kesalahan umum</h4><p>Menurunkan langsung selisih error mentah sehingga arus motor menyentak setiap kali setpoint diubah.</p>
  </details>
  <details>
  <summary><h3>D. Pilihan Implementasi: Q15 Fixed-Point versus Float (<code>f</code>)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membandingkan kecepatan eksekusi PID pada Cortex-M0+ (tanpa FPU) dan Cortex-M4F (ber-FPU).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan kecepatan eksekusi PID pada Cortex-M0+ (tanpa FPU) dan Cortex-M4F (ber-FPU).</p>
  <h4>Poin bahasan</h4><p>Pada <strong>Cortex-M0+</strong>, implementasi <strong>Q15/Q31</strong> berjalan 5–10× lebih cepat dari emulasi float lunak. Pada <strong>Cortex-M4F</strong>, memakai <code>float</code> 32-bit (wajib sufiks <code>f</code>!) sama cepatnya dan jauh lebih mudah dirawat.</p>
  <h4>Definisi &amp; notasi</h4><p>Selalu hindari promosi ke <code>double</code> dengan mengaktifkan flag <code>-Wdouble-promotion</code> pada proyek ber-FPU tunggal (Yiu, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Target M4F: pakai <code>float</code> + sufiks <code>f</code> + <code>-mfpu=fpv4-sp-d16</code>. 2. Target M0+: pakai <code>int32_t</code> fixed-point.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengukur waktu kedua versi memakai <code>DWT-&gt;CYCCNT</code> membuktikan trade-off secara objektif di atas chip nyata. Latihan: mengapa <code>float</code> sering dipilih pada M4F dibanding fixed-point bila margin CPU masih 75%?</p>
  <h4>Batas Cakupan</h4><p>Keputusan optimasi berbasis data. Fokus pada studi kasus kendali real-time di mikrokontroler; penurunan teori kendali domain-s/frekuensi ada di Buku 71–74.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 8 secara utuh.</p>
  <h4>Kesalahan umum</h4><p>Memakai <code>float</code> tanpa akhiran <code>f</code> di Cortex-M4F sehingga kompiler memanggil pustaka <code>double</code> lunak.</p>
  </details>
  <details>
  <summary><h3>E. Profiling Durasi PID dan Verifikasi Batas Aman</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengukur waktu nyata eksekusi fungsi PID memakai <em>pin toggle</em> dan osiloskop.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur waktu nyata eksekusi fungsi PID memakai <em>pin toggle</em> dan osiloskop.</p>
  <h4>Poin bahasan</h4><p>Sebelum menyambungkan daya ke aktuator besar, uji fungsi PID dengan input simulasi di host PC, lalu ukur durasi siklus di MCU menggunakan <strong>pin toggle</strong> atau <strong>DWT→CYCCNT</strong>.</p>
  <h4>Definisi &amp; notasi</h4><p>Pastikan waktu eksekusi maksimum PID jauh di bawah batas <code>T_s</code> (target kurang dari 25% T_s) (Valvano, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Toggle pin HIGH sebelum <code>pid_update()</code>, LOW sesudah. 2. Amati lebar pulsa di osiloskop (misal <code>4,2 µs</code> pada <code>T_s = 50 µs</code>).</p>
  <h4>Contoh &amp; latihan</h4><p>Memvalidasi kode secara aman pada daya rendah mencegah kerusakan mekanis maupun MOSFET saat pengujian awal. Latihan: hitung beban CPU persen bila <code>pid_update</code> memakan <code>6 µs</code> pada periode <code>40 µs</code>.</p>
  <h4>Batas Cakupan</h4><p>Validasi menyeluruh studi kasus 2. Fokus pada studi kasus kendali real-time di mikrokontroler; penurunan teori kendali domain-s/frekuensi ada di Buku 71–74.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 9 dan Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Langsung menghubungkan aktuator berdaya penuh pada percobaan pertama kode kontrol baru.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Rilis Produksi, Pemeliharaan, dan Langkah Lanjutan</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum disiplin versi firmware, audit pra-rilis, dokumentasi, serta arah pengembangan lanjutan.</p>
  <details>
  <summary><h3>A. Penomoran Versi Semantik dan Rekam Commit Git</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyematkan nomor versi jelas di dalam berkas biner agar setiap unit lapangan dapat dilacak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyematkan nomor versi jelas di dalam berkas biner agar setiap unit lapangan dapat dilacak.</p>
  <h4>Poin bahasan</h4><p>Gunakan <strong>Semantic Versioning</strong> (<code>MAJOR.MINOR.PATCH</code>) ditambah <em>short Git hash</em> yang disuntikkan otomatis saat build ke konstanta <code>.rodata</code> di Flash.</p>
  <h4>Definisi &amp; notasi</h4><p>Menyimpan versi firmware yang mudah dibaca lewat perintah diagnostik UART mempermudah pelacakan bug lapangan (Barr &amp; Massa, 2006).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Suntikkan <code>-DFW_VER=&quot;1.2.0&quot;</code> dari Makefile/CMake. 2. Cetak versi dan tanggal build saat startup.</p>
  <h4>Contoh &amp; latihan</h4><p>Ketika pelanggan melaporkan gangguan, pertanyaan pertama selalu: &#x27;unit tersebut memakai versi firmware berapa?&#x27;. Latihan: kapan angka <code>PATCH</code> dinaikkan dibanding angka <code>MINOR</code>?</p>
  <h4>Batas Cakupan</h4><p>Tata kelola rilis perangkat lunak. Sintesis arsitektur firmware dan peta jalan menuju seri kendali tertanam lanjutan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi automasi build Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menerbitkan berkas biner bernama <code>firmware_final_baru2.bin</code> tanpa catatan tag Git.</p>
  </details>
  <details>
  <summary><h3>B. Daftar Periksa Rilis Produksi (Release Checklist)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memastikan seluruh pengaman dan uji akhir telah dilalui sebelum biner dikirim ke lini perakitan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan seluruh pengaman dan uji akhir telah dilalui sebelum biner dikirim ke lini perakitan.</p>
  <h4>Poin bahasan</h4><p>Checklist wajib: (1) build <code>-Werror</code> nol peringatan; (2) semua unit test &amp; HIL lulus; (3) margin Flash/SRAM/Stack ≥ 25%; (4) <code>watchdog</code> &amp; <code>BOD</code> aktif; (5) debug <code>semihosting</code> mati; (6) checksum SHA-256 terarsip.</p>
  <h4>Definisi &amp; notasi</h4><p>Dokumentasi rilis beserta berkas <code>.elf/.map</code> diarsipkan permanen untuk analisis <em>HardFault</em> masa depan (Yiu, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Jalankan skrip CI rilis. 2. Verifikasi margin ukuran di <code>.map</code>. 3. Tag repositori Git (<code>v1.2.0</code>).</p>
  <h4>Contoh &amp; latihan</h4><p>Disiplin 10 menit sebelum rilis menghindarkan bencana <em>recall</em> massal akibat satu baris kode debug yang tertinggal. Latihan: mengapa berkas <code>.elf</code> wajib disimpan terpisah dari berkas <code>.bin</code> produksi?</p>
  <h4>Batas Cakupan</h4><p>Standar mutu rilis industri. Sintesis arsitektur firmware dan peta jalan menuju seri kendali tertanam lanjutan.</p>
  <h4>Keterkaitan</h4><p>Merangkum seluruh kaidah Buku 59–60.</p>
  <h4>Kesalahan umum</h4><p>Mengunggah biner dari mode <code>-O0 Debug</code> langsung ke unit yang dikirim ke pengguna.</p>
  </details>
  <details>
  <summary><h3>C. Membaca Stack Trace dan Post-Mortem Debugging</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Melacak baris kode tepat penyebab <em>HardFault</em> yang terjadi di lapangan tanpa koneksi debugger.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melacak baris kode tepat penyebab <em>HardFault</em> yang terjadi di lapangan tanpa koneksi debugger.</p>
  <h4>Poin bahasan</h4><p>Saat <em>HardFault</em> terjadi, handler darurat menyimpan register inti (<code>PC</code>, <code>LR</code>, <code>CFSR</code>, <code>HFSR</code>) ke blok kecil SRAM (<em>noinit section</em>) lalu mereset chip. Setelah bangun, laporan fault dikirim ke log serial.</p>
  <h4>Definisi &amp; notasi</h4><p>Perintah <code>arm-none-eabi-addr2line -e firmware.elf &lt;PC&gt;</code> langsung menerjemahkan alamat <code>PC</code> ke nama berkas dan nomor baris (Arm, 2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ambil nilai <code>PC = 0x08003A14</code> dari log pasca-reset. 2. Jalankan <code>addr2line</code>. 3. Temukan baris tepat penyebab crash.</p>
  <h4>Contoh &amp; latihan</h4><p>Teknik <em>post-mortem</em> ini sangat berharga untuk melacak bug langka yang hanya terjadi sekali dalam beberapa minggu di pabrik. Latihan: mengapa area SRAM penyimpanan log crash wajib ditandai <code>NOLOAD</code> / <code>.noinit</code>?</p>
  <h4>Batas Cakupan</h4><p>Pemeliharaan tingkat lanjut lapangan. Sintesis arsitektur firmware dan peta jalan menuju seri kendali tertanam lanjutan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 7 Buku 59.</p>
  <h4>Kesalahan umum</h4><p>Mengosongkan seluruh SRAM pada startup sehingga catatan penyebab crash langsung terhapus.</p>
  </details>
  <details>
  <summary><h3>D. Tinjauan Kode (Code Review) Khusus Firmware</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memfokuskan tinjauan sejawat pada aspek paling rawan di sistem tertanam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memfokuskan tinjauan sejawat pada aspek paling rawan di sistem tertanam.</p>
  <h4>Poin bahasan</h4><p>Saat meninjau <em>pull request</em> firmware, fokuskan cek pada: qualifier <code>volatile</code>, atomisitas data ISR, cek pointer <code>NULL</code>, batas buffer/array, potensi overflow/promosi tipe, dan kepatuhan timeout.</p>
  <h4>Definisi &amp; notasi</h4><p>Daftar fokus tinjauan mempercepat pemeriksaan dan menangkap bug yang sering terlewat oleh mata penulis kode sendiri (MISRA, 2025).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa setiap variabel global baru (apakah perlu <code>static</code>/<code>volatile</code>/<code>const</code>?). 2. Periksa setiap loop tunggu (apakah ada timeout?).</p>
  <h4>Contoh &amp; latihan</h4><p>Budaya <em>code review</em> ringan antar insinyur menjaga standar kualitas tim tetap seragam seiring bertambahnya ukuran proyek. Latihan: sebutkan dua pertanyaan kunci yang harus ditanyakan saat meninjau fungsi ISR baru.</p>
  <h4>Batas Cakupan</h4><p>Peningkatan mutu kolaboratif tim. Sintesis arsitektur firmware dan peta jalan menuju seri kendali tertanam lanjutan.</p>
  <h4>Keterkaitan</h4><p>Menunjang standar MISRA Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menyetujui perubahan kode hanya dengan membaca sekilas apakah program berhasil dikompilasi.</p>
  </details>
  <details>
  <summary><h3>E. Peta Belajar Lanjutan: RTOS, DMA Lanjutan, dan Keselamatan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghubungkan fondasi Embedded C pada buku ini ke arsitektur sistem tertanam tingkat lanjut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan fondasi Embedded C pada buku ini ke arsitektur sistem tertanam tingkat lanjut.</p>
  <h4>Poin bahasan</h4><p>Setelah menguasai Embedded C, toolchain, pointer/register, <code>volatile</code>, bitwise, memory layout, ISR/ring buffer, fixed-point, FSM, serta MISRA C:2025, langkah lanjut alami mencakup <strong>FreeRTOS/Zephyr</strong>, <strong>driver DMA tingkat lanjut</strong>, dan standar <strong>IEC 61508</strong>.</p>
  <h4>Definisi &amp; notasi</h4><p>Fondasi C bare-metal yang bersih membuat pemrogram mampu mengendalikan perilaku RTOS dan komunikasi jaringan secara sadar (ISO/IEC, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Bangun proyek terpadu: parser + FSM + PID + unit test host. 2. Eksplorasi FreeRTOS setelah beban tugas meningkat.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan menuntaskan 18 bab ini, pembaca telah siap merancang firmware mikrokontroler yang rapi, deterministik, aman, dan berstandar industri. Latihan: pilih satu proyek kecil untuk menggabungkan ring buffer, FSM, dan timer non-blokir.</p>
  <h4>Batas Cakupan</h4><p>Penutup sintesis seri Buku 60. Sintesis arsitektur firmware dan peta jalan menuju seri kendali tertanam lanjutan.</p>
  <h4>Keterkaitan</h4><p>Menutup pasangan Buku 59–60.</p>
  <h4>Kesalahan umum</h4><p>Langsung melompat ke kerangka kerja besar kompleks tanpa menguasai konsep memori dan pointer C.</p>
  </details>
</details>
