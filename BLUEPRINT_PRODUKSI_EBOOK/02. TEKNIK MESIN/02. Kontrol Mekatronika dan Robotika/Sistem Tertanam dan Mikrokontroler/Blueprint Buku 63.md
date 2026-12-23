<h1>Interupsi dan Real-Time: Dari ISR ke Schedulability</h1>

<h2>Identitas Buku 63</h2>
<ul>
  <li><strong>Bidang:</strong> 02. Teknik Mesin</li>
  <li><strong>Cabang:</strong> Kontrol Mekatronika dan Robotika</li>
  <li><strong>Rumpun:</strong> Sistem Tertanam dan Mikrokontroler</li>
  <li><strong>Nomor Buku:</strong> Buku 63</li>
  <li><strong>Judul:</strong> Interupsi dan Real-Time: Dari ISR ke Schedulability</li>
  <li><strong>Total Bab &amp; Subbab:</strong> 18 bab, 92 subbab (variasi 5–6 subbab per bab)</li>
</ul>

<h2>Daftar Bab Buku 63</h2>

<p><strong>Batas Cakupan:</strong> Interupsi: tabel vektor, prioritas preemption dan sub-priority, latensi dan jitter; reentrancy, volatile, dan critical section; polling versus interrupt-driven; konsep real-time (hard, firm, dan soft); penjadwalan: non-preemptive/kooperatif, preemptive, round-robin, rate-monotonic (RMS), deadline-monotonic (DM), dan earliest deadline first (EDF) — analisis schedulability pengantar termasuk batas utilisasi Liu–Layland dan Response Time Analysis (RTA); worst-case execution time (WCET) pengantar; sumber keterlambatan mikroarsitektur dan mitigasinya; serta studi kasus sistem dengan deadline. TIDAK membahas teori antrian dan penjadwalan sistem operasi umum (cabang Sistem Operasi dan Arsitektur Komputer di bidang 08 Ilmu Komputer), tidak membahas detail task/queue/mutex/FreeRTOS (milik Buku 64), tidak membahas protokol serial UART/SPI/I2C (milik Buku 62), dan tidak membahas verifikasi formal/model checking (di luar cakupan seri ini).</p>

<details>
<summary><h2>Bab 1: Konsep Dasar Sistem Real-Time: Hard, Soft, dan Determinisme</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedakan kecepatan rata-rata dari ketepatan tenggat waktu (determinisme), mengklasifikasikan hard vs soft real-time, serta menetapkan metrik latensi dan jitter untuk sistem tertanam mekanikal.</p>
  <details>
  <summary><h3>A. Ketepatan Fungsional vs Ketepatan Waktu (Deadline)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa sistem real-time dinilai dari kebenaran hasil sekaligus ketepatan waktu penyelesaiannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan sistem tercepat secara rata-rata dari sistem deterministik yang menjamin pemenuhan tenggat (deadline).</p>
  <h4>Poin bahasan</h4><p>Definisi release time (r_i), start time (s_i), finish time (f_i), deadline (D_i); respons waktu R_i = f_i - r_i; syarat layak R_i &lt;= D_i.</p>
  <h4>Definisi &amp; notasi</h4><p>r_i waktu kedatangan kejadian (ms/µs); f_i waktu selesai eksekusi; D_i batas waktu relatif; slack S_i = D_i - R_i. Sumber: Buttazzo (2011), Bab 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung waktu respons R_i = f_i - r_i dan margin waktu (slack) S_i = D_i - R_i. Langkah: (1) tetapkan kejadian pemicu; (2) ukur R_i pada kondisi terburuk; (3) nyatakan memenuhi syarat hanya bila S_i &gt;= 0 untuk seluruh kejadian.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: loop kendali arus motor memiliki r_i = 0 µs, f_i = 42 µs, dan D_i = 50 µs, sehingga R_i = 42 µs dan slack S_i = +8 µs (lolos). Jika satu kali eksekusi mencapai f_i = 55 µs, maka S_i = -5 µs (gagal). Latihan: hitung slack bila R_i = 880 µs dan D_i = 1.000 µs.</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk analisis waktu tugas tingkat mikrokontroler; tidak membahas penjadwalan proses sistem operasi umum desktop (cabang Sistem Operasi).</p>
  <h4>Keterkaitan</h4><p>Menjadi kerangka ukur dasar bagi seluruh analisis latensi ISR (Bab 4–6) dan schedulability (Bab 12–15). Sumber: Buttazzo (2011), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Menganggap CPU berfrekuensi lebih tinggi otomatis membuat sistem real-time tanpa memeriksa keterlambatan terburuk.</p>
  </details>
  <details>
  <summary><h3>B. Perbedaan Hard Real-Time, Firm Real-Time, dan Soft Real-Time</h3></summary>
  <p><strong>Catatan:</strong> Mengklasifikasikan tingkat kekritisan pelanggaran deadline pada aplikasi kendali dan instrumentasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengelompokkan subsistem tertanam ke dalam kelas hard, firm, atau soft berdasarkan konsekuensi keterlambatan.</p>
  <h4>Poin bahasan</h4><p>Klasifikasi konsekuensi miss deadline; kurva nilai utilitas terhadap keterlambatan; contoh kendali aktuator, pembacaan sensor, dan telemetri.</p>
  <h4>Definisi &amp; notasi</h4><p>Hard: satu pelanggaran deadline berisiko kegagalan fatal sistem; Firm: hasil terlambat tidak berguna namun tak fatal; Soft: kinerja menurun bertahap. Sumber: Buttazzo (2011), Bab 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah klasifikasi: (1) tanya dampak 1 kali pelanggaran deadline; (2) jika merusak perangkat/keselamatan -&gt; Hard; (3) jika paket data dibuang tanpa bahaya -&gt; Firm; (4) jika hanya terasa sedikit lambat -&gt; Soft.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pemutusan PWM saat hubung singkat pada inverter motor berkelas Hard (deadline 5 µs); pemrosesan bingkai sensor optik kecepatan tinggi yang usang berkelas Firm; pembaruan angka layar indikator baterai berkelas Soft (deadline 500 ms). Latihan: klasifikasikan tugas pembacaan tombol panel operator.</p>
  <h4>Batas Cakupan</h4><p>Klasifikasi kebutuhan rekayasa; tidak membahas sertifikasi keselamatan fungsional IEC 61508 secara detail.</p>
  <h4>Keterkaitan</h4><p>Menentukan apakah subsistem memerlukan jaminan WCET dan uji schedulability ketat pada Bab 12 hingga Bab 16. Sumber: Buttazzo (2011), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Melabeli seluruh tugas dalam satu produk sebagai Hard Real-Time sehingga analisis menjadi terlalu mahal dan rumit.</p>
  </details>
  <details>
  <summary><h3>C. Task Periodik, Sporadik, dan Aperiodik</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan pola kedatangan beban kerja sistem tertanam agar dapat dihitung secara matematis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan parameter periode T_i untuk task periodik dan jarak kedatangan minimum (MIT) untuk task sporadik.</p>
  <h4>Poin bahasan</h4><p>Model (C_i, T_i, D_i); task periodik (timer), sporadik (encoder/alarm dengan batas minimum antar kejadian), dan aperiodik (tombol acak tanpa batas).</p>
  <h4>Definisi &amp; notasi</h4><p>C_i waktu eksekusi terburuk (WCET, µs/ms); T_i periode atau minimum inter-arrival time (µs/ms); D_i deadline relatif (sering D_i = T_i). Sumber: Liu &amp; Layland (1973).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pemodelan: (1) ukur waktu eksekusi terburuk C_i; (2) identifikasi periode tetap T_i atau batas fisik jarak antar pulsa minimum MIT; (3) hitung utilisasi individual U_i = C_i / T_i.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pembacaan ADC 1 kHz bersifat periodik dengan T_i = 1 ms dan C_i = 0,08 ms (U_i = 0,08 = 8%). Sensor batas darurat bersifat sporadik dengan MIT terukur 10 ms dan C_i = 0,05 ms (U_i maks = 0,005 = 0,5%). Latihan: hitung U_i untuk task kendali 200 Hz dengan C_i = 0,75 ms.</p>
  <h4>Batas Cakupan</h4><p>Model tugas sederhana untuk analisis pengantar; tidak mencakup grafik tugas bergantung (DAG).</p>
  <h4>Keterkaitan</h4><p>Menjadi input langsung bagi rumus batas utilisasi RMS dan EDF pada Bab 12 dan Bab 13. Sumber: Liu &amp; Layland (1973).</p>
  <h4>Kesalahan umum</h4><p>Memperlakukan kejadian sporadik berfrekuensi tinggi (seperti derau sakelar tanpa debounce) sebagai kejadian lambat tanpa batas laju.</p>
  </details>
  <details>
  <summary><h3>D. Definisi Latensi, Jitter, dan Dampaknya pada Kendali</h3></summary>
  <p><strong>Catatan:</strong> Membedakan besar rata-rata keterlambatan dari variasi acak antar siklus yang merusak kestabilan kendali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung nilai jitter dari rentang waktu respons minimum dan maksimum serta menjelaskan dampaknya pada sampling.</p>
  <h4>Poin bahasan</h4><p>Respons minimum R_min vs maksimum R_max; jitter relatif J_r = R_max - R_min; efek jitter sampling pada kendali PID digital dan motor.</p>
  <h4>Definisi &amp; notasi</h4><p>R_min, R_max waktu respons minimum dan maksimum (µs); J_r = R_max - R_min adalah response-time jitter (µs). Sumber: Buttazzo (2011), Bab 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah evaluasi: (1) rekam N = 1.000 sampel waktu respons dengan timer perangkat keras; (2) ambil nilai R_min dan R_max; (3) hitung jitter J_r = R_max - R_min dan persentase terhadap periode J_r / T_i * 100%.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dua sistem memiliki deadline T = 1.000 µs. Sistem A merespons antara 180–200 µs (J_r = 20 µs = 2% T). Sistem B merespons antara 50–450 µs (J_r = 400 µs = 40% T). Untuk kendali PID, Sistem A jauh lebih stabil meski waktu rata-rata awalnya tampak lebih lama. Latihan: hitung J_r untuk rentang 12 µs hingga 94 µs.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada jitter waktu perangkat lunak/interupsi; tidak membahas jitter osilator kristal clock fisik.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kualitas penjadwalan dan masking interupsi dengan Bab 4 (Latensi ISR) dan Bab 16 (Mitigasi). Sumber: Buttazzo (2011), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Hanya mencatat rata-rata waktu eksekusi sehingga lonjakan jitter sesekali yang memicu osilasi motor terlewatkan.</p>
  </details>
  <details>
  <summary><h3>E. Alur Kerja Desain dari Peristiwa Fisik ke Jaminan Schedulability</h3></summary>
  <p><strong>Catatan:</strong> Memetakan lima tahap rekayasa dari spesifikasi sinyal perangkat keras hingga pembuktian matematis pemenuhan deadline.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merangkai alur: spesifikasi deadline -&gt; arsitektur polling/ISR -&gt; pengukuran WCET -&gt; pemilihan penjadwal -&gt; verifikasi schedulability.</p>
  <h4>Poin bahasan</h4><p>Lima tahap perancangan; titik pemeriksaan iteratif bila uji gagal; batas cakupan antara bare-metal (Buku 63) dan RTOS penuh (Buku 64).</p>
  <h4>Definisi &amp; notasi</h4><p>Utilisasi total U = sum(C_i / T_i) menjadi indikator beban awal CPU sebelum uji kelayakan eksak. Sumber: Buttazzo (2011), Bab 1; Liu &amp; Layland (1973).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) daftar semua peristiwa dan deadline; (2) pisahkan tugas polling vs interrupt-driven; (3) buat ISR ramping dan ukur WCET; (4) pilih RMS/EDF/super-loop; (5) buktikan U dan R_i memenuhi batas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika U = 0,92 pada penjadwal RMS tiga task, desainer segera tahu bahwa uji batas Liu–Layland tidak lolos (77,98%) dan wajib menjalankan uji RTA eksak atau mengoptimasi kode ISR agar C_i turun. Latihan: sebutkan dua pilihan perbaikan jika sebuah task melanggar deadline.</p>
  <h4>Batas Cakupan</h4><p>Peta jalan konseptual buku ini; tidak membahas implementasi API FreeRTOS (milik Buku 64).</p>
  <h4>Keterkaitan</h4><p>Menyatukan seluruh Bab 2 hingga Bab 18 dalam satu alur kerja sistematis. Sumber: Buttazzo (2011), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Langsung menulis kode interupsi terlebih dahulu tanpa pernah mencatat anggaran periode T_i dan deadline D_i.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Polling versus Interrupt-Driven pada Mikrokontroler</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan dua mekanisme utama melayani peristiwa periferal—pemeriksaan berulang (polling) dan pemrosesan berbasis interupsi—secara kuantitatif dari sisi beban CPU dan latensi.</p>
  <details>
  <summary><h3>A. Mekanisme Polling (Super-Loop) dan Model Latensi Terburuk</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis bagaimana loop utama memeriksa status register bendera secara bergiliran dan menghitung keterlambatan terburuknya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung latensi respons maksimum sebuah sinyal input dalam arsitektur polling super-loop.</p>
  <h4>Poin bahasan</h4><p>Struktur while(1) dengan pengecekan flag periferal; kasus terburuk ketika sinyal tiba tepat setelah flag-nya baru saja dilewati; pertumbuhan latensi linear terhadap jumlah tugas.</p>
  <h4>Definisi &amp; notasi</h4><p>t_loop adalah waktu eksekusi total satu putaran super-loop terburuk (µs); latensi polling terburuk L_poll,max ≈ t_loop. Sumber: Yiu (2013), Bab 7.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung t_loop = sum_{k=1}^M C_k (jumlah WCET semua tugas dalam loop). Latensi terburuk sebuah sinyal adalah L_poll,max = t_loop + C_service. Langkah: pastikan L_poll,max &lt;= D_i untuk sinyal paling kritis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: super-loop menjalankan 4 tugas dengan WCET masing-masing 150 µs, 300 µs, 450 µs, dan 100 µs (t_loop = 1.000 µs). Sinyal encoder yang datang 1 µs setelah pemeriksaan dilewati harus menunggu 1.000 µs penuh sebelum terdeteksi. Latihan: apa yang terjadi jika tugas ke-5 ditambahkan dengan C_5 = 400 µs sementara deadline encoder 1.200 µs?</p>
  <h4>Batas Cakupan</h4><p>Analisis deterministik super-loop tanpa interupsi; tidak membahas driver protokol UART/SPI spesifik (Buku 62).</p>
  <h4>Keterkaitan</h4><p>Menjadi pembanding langsung terhadap keunggulan respons interrupt-driven di Subbab 2B. Sumber: Yiu (2013), Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan fungsi delay_ms() pemblokiran (blocking delay) di dalam super-loop yang langsung melipatgandakan latensi seluruh sensor.</p>
  </details>
  <details>
  <summary><h3>B. Mekanisme Interrupt-Driven dan Pengurangan Beban Siaga</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana perangkat keras memberi sinyal langsung ke CPU sehingga CPU hanya bekerja saat peristiwa nyata terjadi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan efisiensi CPU polling vs interrupt-driven untuk sinyal jarang dan sinyal berfrekuensi sangat tinggi.</p>
  <h4>Poin bahasan</h4><p>Pemicuan asinkron oleh periferal; perbandingan overhead context save/restore vs pengecekan flag kosong; titik impas (break-even frequency) polling vs interupsi.</p>
  <h4>Definisi &amp; notasi</h4><p>f_ev adalah frekuensi kejadian (Hz); C_poll biaya 1 kali pengecekan polling (µs); C_ov overhead masuk/keluar ISR (µs). Sumber: Yiu (2013), Bab 8.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung beban CPU polling P_poll = f_poll * C_poll dan beban overhead interupsi P_irq = f_ev * C_ov. Interupsi lebih hemat CPU ketika f_ev * C_ov &lt; f_poll * C_poll. Langkah: bila f_ev ekstrem sangat tinggi (interrupt storm), pertimbangkan kembali polling atau pembatasan laju.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tombol darurat ditekan rata-rata 0,01 Hz, sedangkan polling dilakukan 10.000 Hz dengan C_poll = 0,5 µs (beban 0,5%). Dengan interupsi dan C_ov = 2 µs, beban CPU praktis 0,000002%. Sebaliknya, pada aliran pulsa 500 kHz, overhead 2 µs per pulsa justru menghabiskan 100% CPU (thrashing). Latihan: hitung beban CPU interupsi untuk f_ev = 50 kHz dan C_ov = 1,5 µs.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan tingkat konsumsi siklus CPU; belum memperhitungkan akses DMA lanjutan.</p>
  <h4>Keterkaitan</h4><p>Mengantar ke arsitektur vektor interupsi dan NVIC pada Bab 3. Sumber: Yiu (2013), Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengaktifkan interupsi pada sinyal berderau tinggi tanpa filter RC atau debounce sehingga CPU terjebak interrupt storm.</p>
  </details>
  <details>
  <summary><h3>C. Desain Hibrida: Interupsi Cepat untuk Deteksi, Polling/Main-Loop untuk Proses</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan latensi rendah interupsi dengan keamanan eksekusi lambat di loop utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memisahkan pekerjaan ke dalam bagian top-half (ISR singkat) dan bottom-half (pemrosesan tertunda di main loop).</p>
  <h4>Poin bahasan</h4><p>Pola ISR set-flag atau push ke ring buffer; alasan tidak memformat teks/float berat di dalam ISR; pemeliharaan determinisme interupsi lain.</p>
  <h4>Definisi &amp; notasi</h4><p>Flag sinkronisasi bertipe volatile; ukuran ring buffer B &gt;= ceil(R_loop,max / T_ev,min). Sumber: Buttazzo (2011), Bab 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) di dalam ISR, simpan data mentah atau naikkan indeks buffer lalu segera keluar; (2) di main loop, ambil data dari buffer dan jalankan pemrosesan berat; (3) pastikan ukuran buffer cukup menahan lonjakan saat main loop sibuk.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada pembacaan serial 115.200 bps (~11.520 byte/detik, 1 byte tiap 86,8 µs), ISR cukup menyalin 1 byte ke ring buffer (eksekusi 1,5 µs) sementara parsing perintah teks (300 µs) dijalankan di main loop. Jika main loop maksimal sibuk 1,2 ms, buffer minimal menampung ceil(1,2 / 0,0868) = 14 byte (gunakan 32 atau 64 byte). Latihan: hitung ukuran buffer minimal untuk kecepatan 20.000 sampel/detik dengan t_loop = 0,5 ms.</p>
  <h4>Batas Cakupan</h4><p>Pola bare-metal top-half/bottom-half; antrian RTOS berbasis mutex/queue dibahas di Buku 64.</p>
  <h4>Keterkaitan</h4><p>Menjadi pola rekayasa utama yang mencegah bloating ISR pada Bab 5 dan Bab 7. Sumber: Buttazzo (2011), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan fungsi printf atau operasi penyimpanan Flash langsung di dalam ISR sehingga seluruh interupsi lain terlambat puluhan milidetik.</p>
  </details>
  <details>
  <summary><h3>D. Fenomena Interrupt Storm dan Mitigasi Berbasis Batas Laju</h3></summary>
  <p><strong>Catatan:</strong> Mendiagnosis kegagalan sistem ketika laju interupsi eksternal melebihi kapasitas pemrosesan CPU.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung frekuensi ambang saturasi CPU akibat interupsi dan merancang mitigasi perangkat keras/lunak.</p>
  <h4>Poin bahasan</h4><p>Kondisi livelock di mana main loop berhenti berjalan total (starvation); batas f_sat = 1 / (C_ov + C_isr); strategi interrupt coalescing atau masking sementara.</p>
  <h4>Definisi &amp; notasi</h4><p>f_sat = 1 / (C_ov + C_isr) adalah frekuensi saturasi interupsi (Hz). Sumber: Buttazzo (2011), Bab 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung utilisasi interupsi U_isr = f_ev * (C_ov + C_isr). Jaga agar total U_isr &lt;= 0,50–0,70 supaya main loop dan interupsi prioritas rendah tetap berjalan. Langkah: jika melampaui ambang, aktifkan filter glitch perangkat keras atau matikan sementara interupsi lalu baca berkala.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika C_ov = 1 µs dan C_isr = 3 µs (total 4 µs), maka f_sat = 1 / 4e-6 = 250 kHz. Pada f_ev = 200 kHz, 80% CPU tersedot satu sumber interupsi sehingga main loop merangkak 5 kali lebih lambat. Latihan: hitung utilisasi interupsi bila C_ov+C_isr = 2,5 µs dan f_ev = 100 kHz.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada analisis beban laju kejadian tunggal; analisis multi-interupsi diselesaikan di Bab 12–14.</p>
  <h4>Keterkaitan</h4><p>Menguatkan alasan pemilihan batas frekuensi pada Subbab 2B dan mitigasi Bab 16. Sumber: Buttazzo (2011), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Menghitung kelayakan interupsi hanya dari frekuensi nominal tanpa memperhitungkan lonjakan pantulan kontak mekanis.</p>
  </details>
  <details>
  <summary><h3>E. Matriks Keputusan Pemilihan Polling vs Interupsi vs Hibrida</h3></summary>
  <p><strong>Catatan:</strong> Menyusun panduan praktis memilih mekanisme layanan periferal untuk tiap jenis sinyal tertanam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan pendekatan optimal berdasarkan deadline, frekuensi kejadian, dan biaya pemrosesan.</p>
  <h4>Poin bahasan</h4><p>Empat variabel keputusan: deadline D_i, frekuensi maksimum f_max, waktu layanan C_i, dan sensitivitas jitter; tabel keputusan ringkas.</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria kualitatif/kuantitatif untuk memetakan sinyal ke Polling, ISR Penuh, atau Hibrida ISR+Buffer. Sumber: Yiu (2013), Bab 7.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) jika kejadian sangat cepat dan tetap konstan dengan deadline sub-10 µs -&gt; ISR Penuh ramping; (2) jika kejadian jarang namun mendesak (tombol darurat) -&gt; ISR Penuh; (3) jika aliran data masuk bertahap butuh parsing berat -&gt; Hibrida; (4) jika santai (LED/tombol menu) -&gt; Polling.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dalam sistem pengendali motor, proteksi arus lebih memakai ISR penuh, encoder memakai timer perangkat keras/ISR sangat singkat, komunikasi UART memakai pola hibrida ring buffer, dan pembacaan suhu bodi memakai polling 10 Hz. Latihan: tentukan pola terbaik untuk tombol reset non-darurat.</p>
  <h4>Batas Cakupan</h4><p>Panduan desain arsitektur bare-metal; tidak membandingkan modul RTOS pihak ketiga.</p>
  <h4>Keterkaitan</h4><p>Menutup bab pembanding dan membuka pembahasan teknis perangkat keras interupsi di Bab 3. Sumber: Yiu (2013), Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Memakai interupsi untuk tugas lambat tak kritis seperti mengedipkan LED status atau membaca potensiometer suhu.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Arsitektur Interupsi Perangkat Keras: Vektor, Masking, dan Prioritas</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas cara kerja mekanisme interupsi di dalam prosesor tertanam modern dengan rujukan konkret pada arsitektur ARM Cortex-M NVIC.</p>
  <details>
  <summary><h3>A. Tabel Vektor Interupsi (Interrupt Vector Table) dan Alur Eksekusi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana CPU menemukan alamat fungsi ISR dari tabel vektor saat sinyal interupsi tiba.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu melacak urutan penyimpanan alamat handler di memori Flash serta mekanisme lompatan otomatis prosesor.</p>
  <h4>Poin bahasan</h4><p>Struktur tabel vektor (SP awal, Reset, NMI, HardFault, IRQ0..IRQn); offset memori 4 byte per vektor pada 32-bit; relokasi tabel vektor (VTOR).</p>
  <h4>Definisi &amp; notasi</h4><p>VTOR adalah register alamat dasar tabel vektor pada ARM Cortex-M; alamat vektor ke-k adalah VTOR + 4 * k. Sumber: Yiu (2013), Bab 7.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) perangkat keras membangkitkan sinyal IRQ #m; (2) pengendali interupsi memeriksa status enable dan prioritas; (3) CPU menyimpan konteks register inti ke stack; (4) CPU membaca alamat handler pada indeks tabel vektor yang sesuai dan melompat ke ISR.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada Cortex-M, indeks 0 berisi Initial Main Stack Pointer, indeks 1 Reset_Handler, dan IRQ eksternal dimulai pada indeks 16. Jika VTOR = 0x08000000, maka alamat pointer IRQ #5 terletak pada 0x08000000 + 4 * (16 + 5) = 0x08000054. Latihan: hitung alamat pointer untuk IRQ #12 pada VTOR = 0x20000000.</p>
  <h4>Batas Cakupan</h4><p>Mengacu pada arsitektur 32-bit ARM Cortex-M sebagai contoh utama; arsitektur 8-bit/RISC-V memiliki offset vektor berbeda.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan fisik sebelum membahas penumpukan register dan latensi di Bab 4. Sumber: Yiu (2013), Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menaruh fungsi ISR dengan nama yang salah ketik sehingga linker mengarahkannya ke Default_Handler (infinite loop).</p>
  </details>
  <details>
  <summary><h3>B. Jenis Pemicu Interupsi: Edge-Triggered vs Level-Triggered</h3></summary>
  <p><strong>Catatan:</strong> Membedakan sensitivitas sisi (naik/turun) dari sensitivitas tingkat tegangan serta konsekuensinya terhadap penghapusan flag.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih mode pemicu yang tepat agar tidak kehilangan sinyal pendek maupun memicu interupsi berulang tak terbatas.</p>
  <h4>Poin bahasan</h4><p>Rising edge, falling edge, both edges vs active-low/high level; risiko missed pulse pada level-triggered lambat; risiko stuck ISR bila flag tidak dihapus.</p>
  <h4>Definisi &amp; notasi</h4><p>Flag pending IRQ wajib dibersihkan sebelum atau selama ISR pada periferal internal agar tidak langsung memicu ulang saat keluar. Sumber: Yiu (2013), Bab 7.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) gunakan edge-triggered untuk pulsa diskrit (encoder, zero-crossing AC); (2) gunakan level-triggered bila beberapa sumber berbagi satu jalur OR wired-AND; (3) bersihkan flag pending seawal mungkin sesuai petunjuk datasheet agar pulsa baru tidak hilang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sinyal gangguan arus lebih yang hanya bertahan 2 µs paling aman ditangkap dengan edge-triggered (atau latch perangkat keras) agar tidak terlewat jika CPU sedang di ISR lain selama 5 µs. Latihan: apa yang terjadi jika pada level-triggered rendah, sinyal tetap bernilai 0 V saat ISR selesai?</p>
  <h4>Batas Cakupan</h4><p>Aspek logika deteksi sinyal digital; tidak membahas rangkaian penekan derau analog RC secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Berkaitan langsung dengan pencegahan bug kehilangan kejadian pada Bab 7 dan Bab 16. Sumber: Yiu (2013), Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Lupa menghapus bit interrupt flag di dalam register periferal sehingga CPU langsung masuk ulang ke ISR yang sama selamanya.</p>
  </details>
  <details>
  <summary><h3>C. Register Masking Interupsi dan Status Pending</h3></summary>
  <p><strong>Catatan:</strong> Mengelola izin aktif/nonaktif interupsi pada tingkat global maupun per-periferal secara aman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan register global masking (PRIMASK, BASEPRI) dari enable bit lokal (ISER/ICER) serta memantau bit pending.</p>
  <h4>Poin bahasan</h4><p>Fungsi enable lokal vs global mask; perbedaan PRIMASK (memblokir semua IRQ dapat dimask) vs BASEPRI (memblokir hanya prioritas lebih rendah/sama dari ambang); register pending (ISPR/ICPR).</p>
  <h4>Definisi &amp; notasi</h4><p>PRIMASK = 1 menonaktifkan seluruh IRQ kecuali NMI dan HardFault; BASEPRI = nilai_ambang hanya memblokir IRQ dengan prioritas &gt;= nilai_ambang (pada skema angka kecil = prioritas tinggi). Sumber: Yiu (2013), Bab 7.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) untuk mematikan satu periferal saja, gunakan register lokal; (2) untuk melindungi data bersama yang hanya disentuh oleh IRQ prioritas sedang-rendah, gunakan BASEPRI agar IRQ darurat tetap hidup; (3) bersihkan status pending usang sebelum mengaktifkan kembali IRQ.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika IRQ proteksi motor memakai prioritas 0 dan IRQ sensor memakai prioritas 3–5, mengatur BASEPRI untuk memblokir prioritas &gt;= 3 melindungi data bersama sambil tetap memberi izin IRQ 0 memotong seketika. Latihan: mengapa mematikan PRIMASK terlalu lama merusak sistem hard real-time?</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada konsep masking perangkat keras; kode critical section dibahas detail pada Bab 6.</p>
  <h4>Keterkaitan</h4><p>Menyediakan alat perangkat keras utama untuk Subbab 6B dan Bab 16 (Mitigasi Blocking). Sumber: Yiu (2013), Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan PRIMASK global saat memodifikasi variabel kecil padahal sistem memiliki interupsi proteksi keselamatan prioritas tertinggi.</p>
  </details>
  <details>
  <summary><h3>D. Prioritas Preemption vs Sub-Priority (NVIC ARM Cortex-M)</h3></summary>
  <p><strong>Catatan:</strong> Memahami bagaimana nilai numerik prioritas menentukan siapa boleh memotong (preempt) siapa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengonfigurasi pengelompokan prioritas preemption dan sub-priority agar interupsi kritis selalu didahulukan.</p>
  <h4>Poin bahasan</h4><p>Aturan angka lebih kecil = prioritas lebih tinggi; perbedaan preemption priority (boleh memotong ISR berjalan) vs sub-priority (menentukan urutan bila dua IRQ tiba bersamaan); pembagian bit PRIGROUP.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika 4 bit prioritas tersedia (0..15), PRIGROUP membagi bit menjadi g bit preemption dan (4-g) bit sub-priority. Sumber: Yiu (2013), Bab 7.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) urutkan seluruh IRQ dari deadline paling pendek ke paling panjang; (2) berikan nilai preemption priority terkecil (0) untuk yang paling kritis; (3) gunakan sub-priority hanya untuk memecah kebuntuan (tie-break) saat dua IRQ berpreemption sama datang serentak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan 4 bit prioritas, tetapkan IRQ proteksi arus lebih = 0, IRQ timer kendali PWM = 1, IRQ encoder = 2, dan IRQ UART = 6. Jika UART (6) sedang berjalan lalu PWM (1) tiba, PWM segera memotong UART. Latihan: jika dua IRQ sama-sama berpreemption 2 dengan sub-priority 0 dan 1 tiba bersamaan, mana yang jalan lebih dulu?</p>
  <h4>Batas Cakupan</h4><p>Menggunakan skema Cortex-M NVIC; prosesor dengan skema angka besar = prioritas tinggi perlu disesuaikan pemetaannya.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar fisik untuk nested interrupts (Bab 5) dan penjadwalan fixed-priority RMS (Bab 12). Sumber: Yiu (2013), Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengira angka prioritas 15 lebih tinggi dari angka 1 karena kebiasaan penomoran umum.</p>
  </details>
  <details>
  <summary><h3>E. Interupsi Tak Tertutupi (NMI) dan Exception Sistem</h3></summary>
  <p><strong>Catatan:</strong> Mengenali peran sinyal interupsi darurat perangkat keras dan kesalahan CPU yang tidak dapat dimask perangkat lunak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan IRQ periferal normal dari NMI, HardFault, dan SysTick dalam hierarki exception.</p>
  <h4>Poin bahasan</h4><p>Prioritas tetap Reset (-3), NMI (-2), HardFault (-1); sifat NMI yang tetap berjalan saat PRIMASK = 1; peran SysTick sebagai detak penjadwal.</p>
  <h4>Definisi &amp; notasi</h4><p>Exception bernomor negatif memiliki prioritas lebih tinggi daripada seluruh IRQ periferal (&gt;= 0). Sumber: Yiu (2013), Bab 7.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) cadangkan NMI hanya untuk kejadian fatal (kegagalan tegangan catu/brown-out atau watchdog eksternal); (2) pastikan handler HardFault mencatat register stack untuk diagnosa tanpa menggantung diam; (3) atur prioritas SysTick sesuai kebutuhan aplikasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat daya catu 24 V mendadak jatuh, sinyal komparator memicu NMI. Meski firmware sedang menutup interupsi normal (PRIMASK = 1), NMI tetap berjalan untuk mematikan driver daya dan menyimpan log kesalahan ke memori non-volatil. Latihan: sebutkan perbedaan antara NMI dan IRQ prioritas 0.</p>
  <h4>Batas Cakupan</h4><p>Pengenalan hierarki exception; tidak membahas teknik pemulihan sistem pasca-HardFault secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Melengkapi gambaran utuh tabel vektor dari Subbab 3A sebelum mengukur latensi di Bab 4. Sumber: Yiu (2013), Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Memakai NMI untuk tugas biasa yang sebenarnya bisa ditangani IRQ periferal standar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Latensi Interupsi dan Anggaran Waktu Masuk-Keluar ISR</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengurai komponen demi komponen keterlambatan sejak pin periferal berubah hingga instruksi pertama ISR dijalankan beserta optimasi perangkat keras seperti tail-chaining.</p>
  <details>
  <summary><h3>A. Dekomposisi Komponen Latensi Interupsi End-to-End</h3></summary>
  <p><strong>Catatan:</strong> Memecah total waktu respons interupsi menjadi penundaan perangkat keras, blocking perangkat lunak, dan interferensi prioritas tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung batas atas latensi interupsi terburuk dari penjumlahan keempat komponen utamanya.</p>
  <h4>Poin bahasan</h4><p>Penundaan deteksi/sinkronisasi pin; blocking akibat masking (t_mask); interferensi ISR prioritas lebih tinggi (t_int); waktu stacking register CPU (t_stack).</p>
  <h4>Definisi &amp; notasi</h4><p>L_total = t_hw_sync + t_mask + t_int + t_stack (µs). Sumber: Yiu (2013), Bab 8; Buttazzo (2011), Bab 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) baca t_stack dari spesifikasi CPU (misal 12 siklus pada zero wait-state Cortex-M); (2) ukur durasi masking terlama di seluruh kode; (3) hitung interferensi dari IRQ berprioritas lebih tinggi; (4) jumlahkan semuanya dan bandingkan terhadap deadline.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada Cortex-M4 100 MHz (1 siklus = 10 ns), t_stack = 12 siklus (0,12 µs), t_hw_sync = 0,03 µs, t_mask = 1,5 µs, dan t_int = 3,0 µs. Maka L_total = 0,03 + 1,5 + 3,0 + 0,12 = 4,65 µs. Latihan: berapa persentase kontribusi t_mask dan t_int terhadap total latensi?</p>
  <h4>Batas Cakupan</h4><p>Model anggaran waktu batas atas deterministik; mengabaikan efek cache kompleks yang dibahas di Bab 11.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan secara terukur mengapa pengurangan t_mask pada Bab 6 jauh lebih efektif daripada menghemat 2 siklus di CPU. Sumber: Yiu (2013), Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengutip angka '12 siklus' dari brosur prosesor sebagai latensi nyata aplikasi tanpa menghitung blocking t_mask dan interferensi.</p>
  </details>
  <details>
  <summary><h3>B. Mekanisme Context Stacking pada ARM Cortex-M (12 Siklus)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan proses perangkat keras menyimpan delapan register inti secara otomatis ke stack saat masuk ISR.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung waktu masuk dan keluar interupsi dalam satuan mikrodetik dari frekuensi clock CPU.</p>
  <h4>Poin bahasan</h4><p>Delapan register yang di-stack otomatis (R0–R3, R12, LR, PC, xPSR); kebutuhan 32 byte di stack (ditambah register FPU bila aktif); pengaruh Flash wait-state terhadap angka 12 siklus.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada zero wait-state memory, latensi masuk Cortex-M3/M4 adalah 12 siklus clock; dengan N wait-state Flash, latensi membesar. Sumber: Yiu (2013), Bab 8.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung waktu stacking t_stack = N_siklus / f_CPU. Untuk FPU aktif dengan lazy stacking, tambahkan waktu ekstra jika ISR memakai operasi titik mengambang (floating point). Langkah: verifikasi jumlah wait-state Flash dari konfigurasi clock.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada f_CPU = 72 MHz (zero wait-state), 12 siklus setara 12 / 72e6 = 0,167 µs. Pada f_CPU = 168 MHz dengan tambahan wait-state sehingga terukur 18 siklus, t_stack = 18 / 168e6 = 0,107 µs. Latihan: hitung t_stack 12 siklus untuk CPU 48 MHz.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada prosesor ARM Cortex-M3/M4; prosesor tanpa stacking otomatis memerlukan prolog/epilog perangkat lunak.</p>
  <h4>Keterkaitan</h4><p>Mengonkretkan nilai t_stack yang dipakai pada Subbab 4A dan analisis overhead Bab 14. Sumber: Yiu (2013), Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menghitung ruang stack hanya untuk variabel lokal ISR tanpa menyisakan 32 byte stacking otomatis CPU (plus FPU bila dipakai).</p>
  </details>
  <details>
  <summary><h3>C. Tail-Chaining dan Late-Arriving pada Pengendali Interupsi Modern</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan fitur optimasi perangkat keras NVIC untuk memangkas overhead saat beberapa interupsi tiba berdekatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung penghematan siklus dari tail-chaining dibandingkan unstacking penuh lalu stacking ulang.</p>
  <h4>Poin bahasan</h4><p>Konsep tail-chaining (pindah dari akhir ISR A langsung ke awal ISR B dalam 6 siklus); konsep late-arriving (IRQ prioritas tinggi menyela fase stacking IRQ rendah).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada Cortex-M3/M4, tail-chaining membutuhkan sekitar 6 siklus dibanding unstacking+stacking normal (sekitar 22 siklus). Sumber: Yiu (2013), Bab 8.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) pahami bahwa saat dua IRQ berurutan antre, CPU tidak perlu memulihkan dan menyimpan ulang R0–xPSR; (2) perhatikan bahwa late-arriving tetap menjaga aturan prioritas tinggi didahulukan tanpa membuang fase stacking yang sudah berjalan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat 10 IRQ sedang menunggu secara beruntun pada CPU 100 MHz, tail-chaining memangkas ~16 siklus per transisi (160 siklus = 1,6 µs hemat total) dibanding metode tradisional tanpa tail-chaining. Latihan: mengapa tail-chaining tidak memperbesar ukuran pemakaian stack?</p>
  <h4>Batas Cakupan</h4><p>Optimasi perangkat keras internal NVIC; tidak mengubah arsitektur prioritas perangkat lunak.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan alasan arsitektur Cortex-M unggul untuk sistem real-time padat interupsi. Sumber: Yiu (2013), Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengira tail-chaining hanya berlaku jika kedua interupsi memiliki fungsi handler yang sama.</p>
  </details>
  <details>
  <summary><h3>D. Pengaruh Wait-State Flash, Pipeline, dan Eksekusi dari SRAM</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis bagaimana waktu akses memori memperlambat pengambilan instruksi pertama ISR.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menilai manfaat menempatkan ISR kritis di SRAM (zero wait-state) atau TCM dibanding memori Flash standar.</p>
  <h4>Poin bahasan</h4><p>Flash wait-state saat frekuensi tinggi; efek ART accelerator/prefetch cache; variasi latensi karena cache miss; keandalan deterministik ITCM/SRAM.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika 1 instruksi Flash membutuhkan w siklus wait-state, waktu fetch meningkat kira-kira (1 + w) kali lipat saat cache miss. Sumber: Yiu (2013), Bab 8; Wilhelm et al. (2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) periksa jumlah wait-state Flash pada clock sistem; (2) ukur variasi waktu eksekusi ISR saat kondisi dingin (cold cache) vs panas (hot cache); (3) jika jitter akibat miss mengganggu deadline ketat, pindahkan fungsi ISR tersebut ke ITCM/SRAM.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mikrokontroler 200 MHz biasanya membutuhkan 4–5 wait-state pada Flash. Jika satu ISR berdurasi 50 instruksi dijalankan tanpa prefetch/TCM, waktu eksekusinya bisa membengkak dari ~0,25 µs menjadi lebih dari 1 µs. Latihan: kapan pemindahan ISR ke SRAM tidak memberikan keuntungan berarti?</p>
  <h4>Batas Cakupan</h4><p>Pengenalan dampak arsitektur memori terhadap latensi; analisis WCET pipeline lebih luas dibahas pada Bab 11.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan fisik memori dengan sumber jitter pada Bab 11 dan Bab 16. Sumber: Wilhelm et al. (2008).</p>
  <h4>Kesalahan umum</h4><p>Menguji kinerja ISR hanya pada perulangan beruntun (hot cache) sehingga angka terburuk di lapangan ternyata 3–4 kali lebih lambat.</p>
  </details>
  <details>
  <summary><h3>E. Mengukur Latensi dan Jitter ISR Secara Empiris dengan Osiloskop</h3></summary>
  <p><strong>Catatan:</strong> Menyusun protokol pengukuran fisik yang akurat tanpa mengganggu perilaku sistem yang diukur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyiapkan eksperimen toggle pin GPIO dan timer DWT CYCCNT untuk mengukur latensi dan jitter nyata.</p>
  <h4>Poin bahasan</h4><p>Metode toggle pin GPIO (trigger input di CH1, pin ISR masuk/keluar di CH2); pengukuran internal DWT-&gt;CYCCNT; perbedaan probe invasif vs non-invasif.</p>
  <h4>Definisi &amp; notasi</h4><p>Resolusi DWT-&gt;CYCCNT = 1 siklus clock CPU (10 ns pada 100 MHz); metode osiloskop menangkap selisih t_pin_isr - t_pin_irq. Sumber: Yiu (2013), Bab 8.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) pasang instruksi tulis satu siklus (GPIO BSRR set) di baris pertama ISR dan clear di baris terakhir; (2) nyalakan mode persistence pada osiloskop selama beberapa menit di beban penuh; (3) baca nilai terpendek (R_min), terpanjang (R_max), dan durasi ISR (C_max).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: hasil persistence osiloskop menunjukkan waktu masuk berkisar 0,25–2,80 µs dan durasi ISR 3,10–4,20 µs. Didapat jitter masuk J_r = 2,55 µs dan estimasi empiris WCET ISR awal &gt;= 4,20 µs. Latihan: mengapa menulis pesan lewat UART di dalam ISR merusak total hasil pengukuran?</p>
  <h4>Batas Cakupan</h4><p>Pengukuran laboratorium dasar; bukan metode pembuktian matematis WCET statis formal.</p>
  <h4>Keterkaitan</h4><p>Menyediakan data input nyata C_i dan jitter bagi model schedulability Bab 12 hingga Bab 15. Sumber: Yiu (2013), Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengukur waktu eksekusi ISR menggunakan fungsi HAL_GetTick() beresolusi 1 ms untuk kode yang sebenarnya berdurasi 4 µs.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Nested Interrupts, Preemption, dan Anggaran Stack</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas eksekusi interupsi bersarang (nested interrupts), aturan aman memotong ISR lain, serta cara menghitung ukuran stack terburuk agar tidak terjadi stack overflow.</p>
  <details>
  <summary><h3>A. Prinsip Nested Interrupts dan Kondisi Pemotongan Sah</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kapan sebuah ISR sedang berjalan boleh disela oleh interupsi yang baru tiba.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan diagram waktu eksekusi untuk serangkaian permintaan interupsi dengan prioritas berbeda.</p>
  <h4>Poin bahasan</h4><p>Perbedaan flat interrupt (tak bersarang) vs nested interrupt (bersarang); syarat preemption priority lebih tinggi; penumpukan konteks bertingkat.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada NVIC, IRQ B memotong ISR A hanya jika preemption_priority(B) &lt; preemption_priority(A). Sumber: Yiu (2013), Bab 7.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) gambar garis waktu horizontal untuk setiap level prioritas; (2) saat IRQ lebih tinggi tiba, jeda eksekusi ISR rendah; (3) selesaikan ISR tinggi hingga tuntas sebelum melanjutkan sisa instruksi ISR rendah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ISR UART (prioritas 5, C = 10 µs) berjalan pada t = 0. Pada t = 4 µs, IRQ PWM (prioritas 1, C = 3 µs) tiba. PWM langsung menyela pada t = 4–7 µs, lalu UART melanjutkan sisa 6 µs-nya dan selesai pada t = 13 µs. Latihan: berapa total waktu respons ISR UART pada kasus tersebut?</p>
  <h4>Batas Cakupan</h4><p>Mekanisme nesting perangkat keras; penjadwalan task RTOS dibahas terpisah di Buku 64.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan visual untuk analisis response time (RTA) pada Bab 14. Sumber: Yiu (2013), Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menyusun level prioritas terbalik sehingga ISR lambat UART mampu memotong ISR cepat pengendali motor.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung Kedalaman Stack Terburuk untuk Interupsi Bersarang</h3></summary>
  <p><strong>Catatan:</strong> Menghindari kerusakan memori diam (silent corruption) akibat luapan stack pada kondisi preemption maksimum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung ukuran minimum stack sistem saat seluruh level prioritas interupsi bersarang serentak.</p>
  <h4>Poin bahasan</h4><p>Rumus jumlah kedalaman stack dari main loop ditambah setiap level prioritas preemption unik; biaya 32 byte frame dasar (plus 68 byte bila FPU aktif) + variabel lokal ISR terberat di tiap level.</p>
  <h4>Definisi &amp; notasi</h4><p>S_total = S_main + sum_{p=1}^P (S_frame + max_{i ∈ level p} S_local,i) (byte). Sumber: Yiu (2013), Bab 8.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) hitung jumlah level prioritas preemption unik P yang benar-benar dipakai; (2) pada tiap level p, cari ISR dengan pemakaian variabel lokal terbesar; (3) tambahkan ukuran frame hardware (32 byte tanpa FPU, atau ~104 byte dengan FPU); (4) kalikan hasil akhir dengan faktor aman 1,25–1,5.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sistem memakai P = 4 level preemption tanpa FPU (S_frame = 32 byte). Variabel lokal maksimum per level berturut-turut: 16, 48, 24, dan 32 byte. Jika S_main = 512 byte, maka S_total = 512 + (32+16) + (32+48) + (32+24) + (32+32) = 512 + 248 = 760 byte. Dengan faktor aman 1,5, alokasikan minimal 1.140 byte (misal 1.536 atau 2.048 byte). Latihan: hitung ulang jika FPU aktif (S_frame = 104 byte).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan stack bare-metal satu stack utama (MSP); pemisahan PSP per-task RTOS adalah materi Buku 64.</p>
  <h4>Keterkaitan</h4><p>Melengkapi verifikasi memori yang sering terabaikan dalam sistem tertanam padat interupsi. Sumber: Yiu (2013), Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menghitung stack hanya untuk satu ISR paling besar alih-alih menjumlahkan satu ISR dari setiap level preemption.</p>
  </details>
  <details>
  <summary><h3>C. Kapan Memilih Non-Nested (Disable Global di ISR) vs Nested</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kesederhanaan verifikasi non-nested melawan latensi superior nested interrupts.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih strategi nesting berdasarkan durasi ISR terpanjang dan ketersediaan RAM.</p>
  <h4>Poin bahasan</h4><p>Kelebihan non-nested (stack kecil, tak perlu khawatir balapan data antar ISR); kekurangan non-nested (latensi IRQ kritis terblokir oleh ISR paling lama); titik keputusan.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada mode non-nested, t_mask minimum untuk IRQ kritis sama dengan max_j(C_isr,j). Sumber: Buttazzo (2011), Bab 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) periksa durasi C_max dari ISR paling lambat; (2) jika C_max jauh lebih kecil dari deadline terkecil (misal C_max = 3 µs vs D_min = 50 µs), mode non-nested cukup dan lebih aman; (3) jika ada ISR berat (misal 100 µs) dan D_min = 20 µs, wajib gunakan nested interrupts.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sistem kontrol yang seluruh ISR-nya selesai di bawah 2 µs dapat berjalan nyaman secara non-nested untuk deadline 50 µs. Namun bila satu ISR kriptografi berdurasi 80 µs ditambahkan, deadline 50 µs langsung gagal kecuali nesting diaktifkan. Latihan: sebutkan satu risiko bug perangkat lunak yang meningkat saat nesting diaktifkan.</p>
  <h4>Batas Cakupan</h4><p>Trade-off arsitektur tingkat bare-metal; tidak membahas mutex RTOS.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan batas t_mask Bab 4A dengan pilihan desain perangkat lunak Bab 6. Sumber: Buttazzo (2011), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Mengaktifkan nested interrupts secara penuh padahal tidak ada satu pun ISR yang aman untuk reentrancy.</p>
  </details>
  <details>
  <summary><h3>D. Deteksi Stack Overflow dengan Canary Pattern dan MPU</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan teknik pengamanan praktis untuk menangkap luapan stack saat pengujian maupun operasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memasang pola nilai pengawas (stack watermark/canary) di ujung memori stack untuk mengukur pemakaian puncak nyata.</p>
  <h4>Poin bahasan</h4><p>Teknik stack painting (misal mengisi stack dengan 0xDEADBEEF atau 0xA5A5A5A5 saat startup); pembacaan batas tertinggi air (high-water mark); pemakaian MPU guard region.</p>
  <h4>Definisi &amp; notasi</h4><p>Margin stack tersisa = (alamat batas bawah stack) - (alamat tertinggi pola 0xA5A5A5A5 yang belum tertimpa). Sumber: Yiu (2013), Bab 8.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) saat reset awal, isi seluruh area stack yang belum dipakai dengan pola 0xA5A5A5A5; (2) jalankan uji beban terburuk semua interupsi serentak selama beberapa menit; (3) hitung berapa byte pola yang masih utuh; (4) jika sisa margin kurang dari 20%, perbesar alokasi stack.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dari alokasi stack 2.048 byte, setelah uji stres ditemukan 1.240 byte pola 0xA5A5A5A5 telah berubah. Artinya pemakaian puncak aktual adalah 1.240 byte (60,5%), menyisakan margin aman 808 byte (39,5%). Latihan: bagaimana MPU (Memory Protection Unit) bereaksi bila stack meluap melewati guard page?</p>
  <h4>Batas Cakupan</h4><p>Teknik diagnosa memori dasar; tidak mengulas detail proteksi keamanan siber.</p>
  <h4>Keterkaitan</h4><p>Memvalidasi perhitungan teoretis Subbab 5B secara empiris di perangkat keras nyata. Sumber: Yiu (2013), Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Tidak pernah memeriksa high-water mark stack sehingga bug stack overflow hanya meledak acak saat produk sudah di tangan pelanggan.</p>
  </details>
  <details>
  <summary><h3>E. Rantai Dependensi dan Prioritas yang Bertentangan (Priority Inversion Tingkat ISR)</h3></summary>
  <p><strong>Catatan:</strong> Mengenali situasi ketika penundaan antar-sumber interupsi memicu keterlambatan tak terduga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghindari pola ketergantungan terbalik di mana ISR prioritas tinggi menunggu sinyal dari ISR prioritas rendah.</p>
  <h4>Poin bahasan</h4><p>Bahaya busy-wait di dalam ISR; contoh klasik ISR tombol menunggu SysTick berdetak untuk delay debounce; aturan nol-loop-tunggu di dalam ISR.</p>
  <h4>Definisi &amp; notasi</h4><p>Deadlock/inversion ISR terjadi bila ISR_tinggi menunggu flag yang hanya bisa diubah oleh ISR_rendah atau main loop. Sumber: Buttazzo (2011), Bab 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) larang total perulangan tunggu `while (!flag)` di dalam ISR terhadap sumber prioritas lebih rendah/sama; (2) gunakan state machine non-blocking atau timer perangkat keras terpisah untuk penundaan debounce.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila SysTick (prioritas 3) digunakan untuk menaikkan counter milidetik, lalu ISR tombol (prioritas 1) memanggil `delay_ms(20)` di dalam handler-nya, counter tidak akan pernah bertambah sehingga sistem langsung membeku selamanya (deadlock). Latihan: perbaiki kasus tersebut menggunakan pola top-half/bottom-half Subbab 2C.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada interaksi antar-ISR; priority inversion berbasis mutex/task RTOS dibahas di Buku 64.</p>
  <h4>Keterkaitan</h4><p>Menutup bab nesting sekaligus mengantar langsung ke isu keamanan data bersama pada Bab 6. Sumber: Buttazzo (2011), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Memanggil fungsi pembantu library yang secara tersembunyi menggunakan polling SysTick di dalam handler interupsi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Reentrancy, Race Condition, dan Critical Section</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas ancaman kerusakan data akibat akses bersamaan antara main loop dan ISR, serta teknik perlindungan deterministik menggunakan critical section dan operasi atomik.</p>
  <details>
  <summary><h3>A. Anatomi Race Condition Antara Main Loop dan ISR</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana pembacaan/penulisan variabel bersama yang terpotong di tengah jalan menghasilkan nilai korup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi pola read-modify-write dan variabel multi-word yang rentan terhadap race condition.</p>
  <h4>Poin bahasan</h4><p>Operasi tidak atomik (`counter++` = load-add-store); variabel 64-bit pada CPU 32-bit (torn read/write); contoh bug jarang yang sulit direproduksi.</p>
  <h4>Definisi &amp; notasi</h4><p>Race condition terjadi ketika keluaran bergantung pada urutan tak terkendali penyelaan ISR terhadap instruksi main loop. Sumber: Buttazzo (2011), Bab 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah deteksi: (1) daftar semua variabel global/static yang diakses lebih dari satu konteks (main + ISR atau dua ISR berbeda); (2) periksa apakah akses tersebut berupa penulisan atau pembacaan multi-instruksi; (3) tandai seluruhnya sebagai rawan race condition.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada CPU 32-bit, variabel `uint64_t ticks` dibaca dalam dua instruksi (32-bit rendah lalu 32-bit tinggi). Jika nilai berubah dari `0x00000000_FFFFFFFF` menjadi `0x00000001_00000000` di antara kedua instruksi karena interupsi, main loop bisa membaca `0x00000000_00000000` (lompatan mundur 4,29 miliar hitungan!). Latihan: mengapa `uint32_t counter++` tetap tidak atomik di CPU 32-bit?</p>
  <h4>Batas Cakupan</h4><p>Fokus pada konkurensi main-ISR bare-metal; sinkronisasi antar-task RTOS (mutex/semaphore) adalah materi Buku 64.</p>
  <h4>Keterkaitan</h4><p>Menyediakan motivasi langsung bagi critical section (Subbab 6B) dan kata kunci volatile (Subbab 6C). Sumber: Buttazzo (2011), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Mengira race condition pasti selalu terlihat saat pengujian awal selama 5 menit padahal kejadiannya bisa muncul 1 kali dalam 10 juta siklus.</p>
  </details>
  <details>
  <summary><h3>B. Melindungi Critical Section dengan Masking Singkat</h3></summary>
  <p><strong>Catatan:</strong> Mengamankan urutan instruksi penting agar tidak dipotong oleh interupsi lain tanpa merusak latensi sistem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menulis blok critical section yang minimal, cepat, dan aman terhadap pemanggilan bersarang (nesting save/restore).</p>
  <h4>Poin bahasan</h4><p>Pola simpan-status-matikan-pulihkan (bukan enable buta di akhir); perbandingan PRIMASK vs BASEPRI; aturan durasi sangat singkat (beberapa siklus).</p>
  <h4>Definisi &amp; notasi</h4><p>Blok critical section membatasi waktu penutupan interupsi t_cs agar t_mask global tetap kecil. Sumber: Yiu (2013), Bab 7.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) simpan nilai PRIMASK/BASEPRI lama ke variabel lokal `prev`; (2) tutup interupsi; (3) salin/ubah variabel bersama ke variabel lokal secepat mungkin; (4) pulihkan `prev` (jangan langsung `__enable_irq()` karena bisa merusak caller yang sudah menutup IRQ).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: daripada menahan critical section selama perhitungan 50 µs, salin nilai `uint64_t ticks` ke variabel lokal `t_local` (durasi ~0,2 µs), pulihkan IRQ, lalu jalankan seluruh perhitungan 50 µs memakai `t_local`. Latihan: mengapa memanggil `__enable_irq()` langsung di akhir fungsi utilitas bisa menimbulkan bug halus?</p>
  <h4>Batas Cakupan</h4><p>Perlindungan akses data bare-metal; bukan mekanisme lock OS multi-core spinlock.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan register masking Subbab 3C dan menjaga anggaran t_mask Subbab 4A. Sumber: Yiu (2013), Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menaruh loop pemrosesan atau panggilan library komunikasi di dalam blok disable-interrupt.</p>
  </details>
  <details>
  <summary><h3>C. Peran Kata Kunci volatile dan Batas Kemampuannya</h3></summary>
  <p><strong>Catatan:</strong> Meluruskan kesalahpahaman umum bahwa `volatile` otomatis menjamin keamanan thread/interupsi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan secara tepat apa yang dicegah oleh `volatile` (optimasi cache register kompiler) dan apa yang TIDAK dicegahnya (atomisitas).</p>
  <h4>Poin bahasan</h4><p>Optimasi `while(!flag)` menjadi loop mati tanpa `volatile`; pembedaan `volatile` vs critical section; penggunaan memory barrier (`__DMB`).</p>
  <h4>Definisi &amp; notasi</h4><p>`volatile` memaksa kompiler selalu membaca/menulis variabel dari memori asli, bukan menyalin sementara di register CPU. Sumber: Yiu (2013), Bab 6.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) beri `volatile` pada semua register periferal dan flag bersama main-ISR; (2) bila operasi bersifat read-modify-write atau multi-word, tetap bungkus dengan critical section atau instruksi atomik; (3) tambahkan memory barrier bila urutan penulisan buffer dan flag kritis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menulis `volatile uint32_t cnt; cnt++;` tetap rentan hilang hitungan karena instruksi mesin masih terdiri dari load, add, dan store terpisah; jika ISR menyela di antara load dan store, salah satu penambahan lenyap. Latihan: mengapa sebuah program bisa berjalan normal di mode Debug (`-O0`) namun langsung gagal saat dikompilasi `-O2` tanpa `volatile`?</p>
  <h4>Batas Cakupan</h4><p>Standar bahasa C/C++ untuk sistem tertanam; tidak membahas model memori multi-core kompleks.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pasangan wajib `volatile` + critical section pada pola top-half/bottom-half Subbab 2C. Sumber: Yiu (2013), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengira menambahkan `volatile` pada `uint64_t` atau `cnt++` sudah otomatis membuatnya aman dari race condition.</p>
  </details>
  <details>
  <summary><h3>D. Reentrancy dan Syarat Fungsi yang Aman Dipanggil Ulang</h3></summary>
  <p><strong>Catatan:</strong> Merancang fungsi agar aman dipanggil bersamaan oleh main loop dan ISR tanpa saling merusak state internal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengaudit fungsi C untuk memastikan apakah ia reentrant atau non-reentrant.</p>
  <h4>Poin bahasan</h4><p>Tiga larangan fungsi reentrant: variabel `static` lokal yang berubah, variabel global tanpa proteksi, dan memanggil fungsi non-reentrant lain (misal `strtok`, `malloc`).</p>
  <h4>Definisi &amp; notasi</h4><p>Sebuah fungsi disebut reentrant jika eksekusinya dapat dijeda di tengah jalan lalu dipanggil lagi secara aman tanpa merusak hasil pemanggilan pertama. Sumber: Buttazzo (2011), Bab 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah audit: (1) periksa apakah fungsi hanya memakai parameter dan variabel lokal di stack; (2) pastikan tidak ada modifikasi variabel global/static tak terlindungi; (3) pastikan seluruh fungsi turunan yang dipanggilnya juga reentrant.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: fungsi `int clamp(int v, int lo, int hi)` bersifat reentrant murni karena hanya memakai register/stack. Sebaliknya, fungsi `int moving_avg(int x)` yang menyimpan `static int sum;` di dalamnya bersifat non-reentrant dan akan rusak bila dipanggil dari main loop sekaligus ISR. Latihan: ubah `moving_avg` menjadi reentrant dengan melewatkan pointer struct konteks.</p>
  <h4>Batas Cakupan</h4><p>Aturan rekayasa kode firmware C/C++; bukan pembahasan reentrancy sistem operasi virtual memory.</p>
  <h4>Keterkaitan</h4><p>Prasyarat mutlak bila sistem mengaktifkan nested interrupts pada Bab 5. Sumber: Buttazzo (2011), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Memanggil `malloc()`, `printf()`, atau `strtok()` dari dalam handler interupsi.</p>
  </details>
  <details>
  <summary><h3>E. Operasi Atomik Tanpa Mematikan Interupsi (LDREX/STREX &amp; Double-Read)</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan alternatif berlatensi nol untuk pembacaan variabel bersama yang sering diakses.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan teknik double-read untuk `uint64_t` serta memahami instruksi eksklusif perangkat keras (LDREX/STREX).</p>
  <h4>Poin bahasan</h4><p>Algoritma lock-free pembacaan konsisten `do { hi1 = hi; lo = lo_reg; hi2 = hi; } while (hi1 != hi2);`; konsep single-producer single-consumer (SPSC) ring buffer.</p>
  <h4>Definisi &amp; notasi</h4><p>Double-read dan SPSC ring buffer dengan indeks terpisah `head`/`tail` menghilangkan kebutuhan mematikan IRQ. Sumber: Yiu (2013), Bab 6.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) pada SPSC ring buffer, hanya ISR yang menulis `head` dan hanya main loop yang menulis `tail`; (2) pastikan pembaruan indeks bersifat satu kali tulis ukuran native word (32-bit teralign); (3) terapkan double-read pada counter waktu 64-bit.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ketika membaca `uint64_t ticks` dengan double-read, bila `hi1 != hi2` artinya terjadi rollover tepat di tengah pembacaan, sehingga loop otomatis mengulang sekali lagi dan selalu memperoleh angka konsisten tanpa pernah menutup IRQ selama 1 siklus pun. Latihan: mengapa buffer SPSC gagal bila dua ISR berbeda sama-sama menulis ke `head`?</p>
  <h4>Batas Cakupan</h4><p>Teknik lock-free sederhana single-core; algoritma multi-core lock-free lanjut di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Meminimalkan t_mask pada Subbab 4A menuju nol untuk sistem kontrol ultra-cepat. Sumber: Yiu (2013), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan ring buffer SPSC pada situasi banyak penulis (multi-producer) tanpa perlindungan tambahan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Pola Desain ISR yang Ramping, Aman, dan Terukur</h2></summary>
<p><strong>Catatan:</strong> Bab ini merumuskan standar praktis penulisan handler interupsi siap produksi untuk periferal umum (timer, eksternal, ADC, komunikasi) beserta daftar larangan.</p>
  <details>
  <summary><h3>A. Daftar Prinsip dan Larangan Wajib di Dalam Handler ISR</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan batasan kode yang boleh dan dilarang berada di dalam ISR untuk menjaga determinisme.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu meninjau (code review) sebuah ISR dan menandai baris yang melanggar kaidah real-time.</p>
  <h4>Poin bahasan</h4><p>Prinsip pendek dan deterministik; larangan blocking delay, printf, malloc, loop tak berbatas, serta akses I2C/SPI lambat di dalam ISR.</p>
  <h4>Definisi &amp; notasi</h4><p>Durasi ISR yang baik umumnya kurang dari 5–15% dari periode minimum kejadian T_min. Sumber: Buttazzo (2011), Bab 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah review: (1) pastikan tidak ada loop `while` tanpa batas iterasi pasti; (2) pastikan tidak ada fungsi alokasi memori atau I/O teks; (3) pastikan flag pending dihapus secara benar; (4) ukur WCET cabang terpanjang ISR.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah ISR UART yang mem-parsing JSON sepanjang 512 byte di dalamnya memblokir CPU selama 450 µs. Dengan memindahkan parsing ke main loop dan menyisakan `rb_push(byte)` (2 µs), beban interferensi turun 225 kali lipat. Latihan: periksa apakah penghitungan `atan2()` float ganda layak ditaruh di ISR 100 kHz.</p>
  <h4>Batas Cakupan</h4><p>Standar praktik firmware bare-metal; pengecualian khusus ISR kendali daya DSP dijelaskan di Bab 17.</p>
  <h4>Keterkaitan</h4><p>Menerapkan prinsip top-half/bottom-half Subbab 2C dalam bentuk checklist praktis. Sumber: Buttazzo (2011), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Menulis seluruh logika aplikasi di dalam ISR timer 1 ms hanya karena merasa lebih mudah dari pada membuat scheduler sederhana.</p>
  </details>
  <details>
  <summary><h3>B. Penanganan Debounce Tombol dan Sinyal Mekanis Tanpa Delay</h3></summary>
  <p><strong>Catatan:</strong> Mengatasi pantulan kontak mekanis (contact bounce 5–20 ms) secara bersih tanpa memblokir CPU.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang pola non-blocking debounce menggunakan kombinasi interupsi sisi dan timer/tick.</p>
  <h4>Poin bahasan</h4><p>Fenomena contact bounce yang memicu puluhan interupsi dalam 10 ms; pola disable IRQ + mulai timer one-shot vs sampling periodik 5 ms.</p>
  <h4>Definisi &amp; notasi</h4><p>Durasi pantulan tombol taktil tipikal t_bounce = 5–20 ms; jendela konfirmasi t_db &gt;= t_bounce. Sumber: Yiu (2013), Bab 7.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) saat tombol memicu IRQ pertama, matikan IRQ pin tersebut dan jadwalkan pemeriksaan status pin setelah 20 ms via timer; (2) bila status setelah 20 ms masih aktif, konfirmasikan penekanan valid; (3) aktifkan kembali IRQ untuk pelepasan berikutnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tombol start industri memantul 14 kali selama 8 ms. Tanpa mitigasi, CPU menangani 14 interupsi palsu. Dengan teknik masking+timer 20 ms, CPU hanya melayani 1 interupsi awal dan 1 pengecekan konfirmasi. Latihan: mengapa sampling seluruh tombol setiap 10 ms pada timer tick sering lebih sederhana daripada memakai EXTI?</p>
  <h4>Batas Cakupan</h4><p>Pola perangkat lunak untuk sinyal mekanis lambat; bukan pengganti filter Schmitt trigger perangkat keras.</p>
  <h4>Keterkaitan</h4><p>Menghindari interrupt storm Subbab 2D akibat sinyal mekanis dunia nyata. Sumber: Yiu (2013), Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menangani debounce dengan memanggil `delay_ms(20)` langsung di dalam handler interupsi tombol.</p>
  </details>
  <details>
  <summary><h3>C. Interupsi Timer Periodik dan Akurasi Basis Waktu (Tick)</h3></summary>
  <p><strong>Catatan:</strong> Merancang pembangkit detak waktu (timebase) akurat menggunakan timer perangkat keras.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung nilai prescaler (PSC) dan auto-reload (ARR) agar memperoleh periode interupsi eksak tanpa drift.</p>
  <h4>Poin bahasan</h4><p>Hubungan f_tick = f_clk / ((PSC + 1)(ARR + 1)); penentuan resolusi waktu; risiko drift akumulatif akibat mengubah ulang counter secara manual.</p>
  <h4>Definisi &amp; notasi</h4><p>PSC dan ARR adalah register bilangan bulat 16/32-bit; galat frekuensi e_f = |f_aktual - f_target| / f_target. Sumber: Yiu (2013), Bab 7.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) pilih PSC sehingga frekuensi hitung sesuai resolusi (misal 1 MHz = 1 µs/tick); (2) hitung ARR = (f_clk / ((PSC+1) * f_tick)) - 1; (3) biarkan hardware melakukan auto-reload otomatis agar tidak ada akumulasi latensi perangkat lunak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk f_clk = 72 MHz dan target tick 1 kHz (1 ms), setel PSC = 71 (sehingga timer berdetak di 1 MHz) dan ARR = 999 (1.000 hitungan per overflow). Didapat f_tick = 72e6 / (72 * 1000) = 1.000,00 Hz tepat tanpa galat pembulatan. Latihan: hitung PSC dan ARR untuk tick 20 kHz (50 µs) pada clock 84 MHz.</p>
  <h4>Batas Cakupan</h4><p>Konfigurasi timer dasar untuk basis waktu; teknik PWM kompleks motor bukan fokus bab ini.</p>
  <h4>Keterkaitan</h4><p>Menyediakan sumber detak periodik bagi penjadwal Bab 8 dan Bab 9. Sumber: Yiu (2013), Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menulis ulang nilai counter `CNT = 0` secara manual di akhir ISR sehingga waktu respons interupsi terus terakumulasi sebagai drift waktu.</p>
  </details>
  <details>
  <summary><h3>D. Interupsi Selesai Konversi ADC dan Pemanfaatan DMA</h3></summary>
  <p><strong>Catatan:</strong> Mengurangi beban CPU secara drastis ketika mengambil ribuan sampel sensor analog per detik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan jumlah interupsi per detik antara ADC per-sampel vs ADC+DMA half/full-transfer.</p>
  <h4>Poin bahasan</h4><p>Konsep Direct Memory Access (DMA) untuk memindahkan hasil ADC ke SRAM tanpa CPU; interupsi double-buffering (half-transfer dan transfer-complete).</p>
  <h4>Definisi &amp; notasi</h4><p>Dengan ukuran buffer DMA sebesar N sampel, frekuensi interupsi turun N/2 kali (memakai half+full transfer). Sumber: Yiu (2013), Bab 8.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) aktifkan DMA mode circular menuju array SRAM berukuran N (misal N = 64); (2) aktifkan interupsi half-transfer (HT) dan transfer-complete (TC); (3) saat HT aktif, CPU mengolah paruh pertama [0..N/2-1] sementara DMA mengisi paruh kedua [N/2..N-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada laju sampling 40 kHz, interupsi per sampel memicu 40.000 IRQ/detik (tiap 25 µs). Dengan DMA circular buffer N = 80 (HT/TC tiap 40 sampel), frekuensi interupsi turun menjadi 1.000 IRQ/detik (tiap 1 ms) — menghemat beban overhead 40 kali lipat! Latihan: hitung frekuensi interupsi DMA jika f_s = 100 kHz dan N = 200 sampel.</p>
  <h4>Batas Cakupan</h4><p>Tinjauan pengurangan beban interupsi dengan DMA; tidak membahas konfigurasi bus matriks AHB mendalam.</p>
  <h4>Keterkaitan</h4><p>Menjadi strategi mitigasi utama untuk beban interupsi tinggi di Bab 16. Sumber: Yiu (2013), Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengolah langsung seluruh buffer DMA tanpa double-buffering sehingga data yang sedang dibaca CPU tertimpa sampel baru.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Diagnostik dan Pengujian Beban ISR</h3></summary>
  <p><strong>Catatan:</strong> Memastikan setiap ISR diuji pada kondisi terburuk sebelum digabungkan ke sistem penjadwalan penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu melakukan pengujian terisolasi pada setiap ISR untuk mendapatkan angka WCET empiris yang dapat diandalkan.</p>
  <h4>Poin bahasan</h4><p>Pemberian sinyal buatan di frekuensi maksimum; pencatatan durasi minimum/rata-rata/maksimum; pemeriksaan flag overrun/missed interrupt.</p>
  <h4>Definisi &amp; notasi</h4><p>Flag overrun (ORE/UIF) pada periferal menandakan ISR terlambat melayani kejadian sebelumnya sebelum kejadian baru datang. Sumber: Yiu (2013), Bab 7.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) aktifkan pencatat overflow/overrun pada semua periferal; (2) jalankan uji stres dengan seluruh sumber interupsi aktif bersamaan pada laju terburuk; (3) pastikan counter overrun = 0 selama durasi uji penuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat uji stres 10 menit, counter overrun UART bernilai 3, membuktikan adanya momen ketika gabungan ISR lain menghambat layanan UART lebih dari 86,8 µs. Diagnosa langsung mengarah pada pemangkasan prioritas dan durasi ISR berlebih. Latihan: sebutkan 3 informasi wajib pada lembar data profil tiap ISR.</p>
  <h4>Batas Cakupan</h4><p>Metode verifikasi empiris pra-integrasi; tidak menggantikan uji schedulability matematis Bab 12–14.</p>
  <h4>Keterkaitan</h4><p>Menutup bagian fondasi interupsi (Bab 2–7) dan menyiapkan transisi ke teori penjadwalan di Bab 8. Sumber: Yiu (2013), Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menonaktifkan atau mengabaikan bit error overrun periferal sehingga data sensor hilang diam-diam.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Penjadwalan Dasar: Non-Preemptive dan Cooperative Super-Loop</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas strategi penjadwalan paling sederhana tanpa preemption antar-tugas beserta kelebihan determinisme dan keterbatasan waktu responsnya.</p>
  <details>
  <summary><h3>A. Arsitektur Time-Triggered Cooperative Scheduler (TTC)</h3></summary>
  <p><strong>Catatan:</strong> Menyusun tabel tugas berbasis timer tick yang berjalan tuntas satu per satu tanpa saling memotong.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang dan menghitung periode hiperperiode (hyperperiod) untuk jadwal kooperatif periodik.</p>
  <h4>Poin bahasan</h4><p>Struktur array task `{fungsi, periode, offset, counter}`; eksekusi run-to-completion; keuntungan tidak perlu mutex antar-task.</p>
  <h4>Definisi &amp; notasi</h4><p>Hiperperiode H = KPK(T_1, T_2, ..., T_n) (ms) adalah siklus pengulangan penuh jadwal periodik. Sumber: Buttazzo (2011), Bab 2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) pilih tick dasar t_tick = FPB(T_1..T_n); (2) hitung hiperperiode H = KPK(T_1..T_n); (3) atur offset/fase awal agar tidak semua task jatuh pada tick yang sama; (4) pastikan jumlah WCET task pada tick terpadat &lt;= t_tick.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tiga task memiliki periode T_1 = 10 ms, T_2 = 20 ms, dan T_3 = 50 ms. Didapat FPB = 10 ms (pilih t_tick = 10 ms) dan H = KPK(10, 20, 50) = 100 ms. Pola jadwal berulang identik setiap 100 ms. Latihan: hitung H untuk T = {4, 6, 10} ms.</p>
  <h4>Batas Cakupan</h4><p>Penjadwalan kooperatif bare-metal; tidak membahas RTOS preemptive (Bab 9 &amp; Buku 64).</p>
  <h4>Keterkaitan</h4><p>Menjadi baseline sederhana sebelum beralih ke penjadwalan preemptive di Bab 9. Sumber: Buttazzo (2011), Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Memilih task berperiode saling prima (misal 7 ms, 11 ms, 13 ms) sehingga hiperperiode meledak menjadi 1.001 ms dan sulit dianalisis.</p>
  </details>
  <details>
  <summary><h3>B. Penghindaran Beban Puncak Melalui Offset Fase (Phase Shifting)</h3></summary>
  <p><strong>Catatan:</strong> Meratakan beban eksekusi antar-tick agar tidak terjadi penumpukan seluruh task pada t = 0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih nilai offset phi_i sederhana guna mencegah lonjakan waktu eksekusi pada satu tick tertentu.</p>
  <h4>Poin bahasan</h4><p>Pola rilis serentak t = 0 yang memicu overrun; pemilihan offset bilangan bulat kelipatan t_tick; evaluasi beban maksimum per slot.</p>
  <h4>Definisi &amp; notasi</h4><p>phi_i adalah tunda rilis awal task ke-i dalam satuan tick dasar t_tick. Sumber: Buttazzo (2011), Bab 2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) petakan semua slot 0..H-1; (2) tempatkan task panjang pada slot yang berbeda fase; (3) periksa total waktu eksekusi pada tiap slot: load(s) = sum C_i &lt;= t_tick.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: task A (C = 4 ms, T = 20 ms) dan task B (C = 7 ms, T = 20 ms) dengan t_tick = 10 ms. Jika keduanya diberi phi = 0, beban slot 0 menjadi 11 ms &gt; 10 ms (overrun!). Dengan memberi phi_B = 1 tick (10 ms), slot 0 hanya 4 ms dan slot 1 hanya 7 ms — keduanya aman di bawah 10 ms. Latihan: cek slot terpadat bila ditambahkan task C (C = 2 ms, T = 10 ms).</p>
  <h4>Batas Cakupan</h4><p>Teknik penyeimbangan beban slot statis; optimasi bin-packing NP-hard kompleks di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan bagaimana keputusan sederhana offset menaikkan kelayakan jadwal tanpa mengganti prosesor. Sumber: Buttazzo (2011), Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menetapkan offset semua task = 0 lalu terkejut ketika overrun selalu terjadi tepat pada detik pertama dan setiap kelipatan hiperperiode.</p>
  </details>
  <details>
  <summary><h3>C. Fenomena Blocking Time pada Penjadwalan Non-Preemptive</h3></summary>
  <p><strong>Catatan:</strong> Mengukur keterlambatan maksimum task cepat akibat harus menunggu task lambat yang sedang berjalan tuntas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung waktu blocking B_i = max_{T_j &gt; T_i}(C_j) pada sistem non-preemptive.</p>
  <h4>Poin bahasan</h4><p>Perbedaan fatal non-preemptive vs preemptive; mengapa satu task lambat bisa menjatuhkan deadline task cepat meski utilisasi CPU sangat rendah.</p>
  <h4>Definisi &amp; notasi</h4><p>Blocking time B_i = max C_j untuk semua task berprioritas lebih rendah dari i (non-preemptive). Sumber: Buttazzo (2011), Bab 2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) urutkan task dari prioritas tertinggi; (2) hitung B_i = nilai C_j terbesar dari seluruh task di bawahnya; (3) periksa apakah C_i + B_i &lt;= D_i. Bila gagal, pecah task j panjang menjadi state machine kecil atau pindah ke preemptive.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: task cepat butuh D_1 = 5 ms dengan C_1 = 1 ms, sedangkan task lambat pencatatan SD card berdurasi C_2 = 8 ms dan T_2 = 500 ms. Utilisasi total hanya 1/5 + 8/500 = 21,6%, namun pada non-preemptive B_1 = 8 ms sehingga task cepat menunggu 8 ms &gt; D_1 = 5 ms (GAGAL!). Latihan: menjadi berapa potongan maksimal task C_2 harus dipecah agar aman?</p>
  <h4>Batas Cakupan</h4><p>Analisis blocking non-preemptive murni; tidak membahas blocking mutex (Buku 64).</p>
  <h4>Keterkaitan</h4><p>Memberikan alasan kuantitatif kapan seorang desainer wajib beralih ke preemptive pada Bab 9. Sumber: Buttazzo (2011), Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menghitung utilisasi CPU total saja (21,6%) dan menyimpulkan jadwal non-preemptive pasti aman tanpa memeriksa B_1.</p>
  </details>
  <details>
  <summary><h3>D. Memecah Tugas Panjang Menjadi State Machine Kooperatif</h3></summary>
  <p><strong>Catatan:</strong> Menjaga agar setiap irisan waktu eksekusi kooperatif tetap kecil di bawah batas blocking.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang tugas multi-tahap (misal baca sensor I2C -&gt; hitung -&gt; simpan) sebagai finite state machine non-blocking.</p>
  <h4>Poin bahasan</h4><p>Pola enum state + switch(state); penyimpanan konteks di struct statik; pemangkasan C_max per panggilan dari puluhan milidetik menjadi sub-milidetik.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap transisi state harus selesai dalam C_state &lt;= B_max yang diizinkan oleh task paling kritis. Sumber: Buttazzo (2011), Bab 2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) identifikasi titik tunggu lama pada tugas; (2) pecah menjadi langkah diskrit berdurasi pendek; (3) simpan progres pada variabel state dan kembalikan kendali ke scheduler segera di akhir tiap langkah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: operasi menulis 1 blok EEPROM membutuhkan waktu tunggu 5 ms. Alih-alih menunggu 5 ms di satu fungsi, state 0 mengirim perintah tulis (0,1 ms) lalu keluar; pada tick 10 ms berikutnya, state 1 memeriksa status selesai (0,05 ms) dan lanjut ke data berikutnya. Latihan: pecah proses pengiriman 3 paket SPI dengan jeda 2 ms menjadi 3 state.</p>
  <h4>Batas Cakupan</h4><p>Pola perancangan state machine dasar; tidak mengulas framework Harel statecharts penuh.</p>
  <h4>Keterkaitan</h4><p>Menjadi solusi efektif mempertahankan kesederhanaan TTC sebelum memerlukan preemption penuh. Sumber: Buttazzo (2011), Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menyimpan status langkah state machine pada variabel lokal otomatis di stack yang nilainya hilang tiap kali fungsi kembali.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Kelebihan dan Batas Penjadwal Kooperatif</h3></summary>
  <p><strong>Catatan:</strong> Menilai apakah suatu proyek tertanam cukup dengan TTC atau memerlukan arsitektur preemptive.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun argumen teknis memilih TTC untuk produk deterministik sederhana.</p>
  <h4>Poin bahasan</h4><p>Keunggulan: hampir nol overhead context switch, tanpa race condition antar-task, verifikasi mudah; batas: sulit untuk tugas panjang tak terpecah dan beban asimetris.</p>
  <h4>Definisi &amp; notasi</h4><p>Kelayakan TTC tinggi bila max(C_j) &lt;&lt; min(D_i) dan semua periode merupakan kelipatan harmonis dari t_tick. Sumber: Buttazzo (2011), Bab 2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah evaluasi: (1) periksa apakah max(C_j) &lt;= 0,5 * min(D_i); (2) periksa apakah semua task dapat ditulis non-blocking; (3) jika ya, gunakan TTC; jika tidak, lanjut ke penjadwalan preemptive (Bab 9).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pengontrol pompa air dan pemanas sederhana dengan task 10/50/100 ms dan C_max = 1,2 ms ideal memakai TTC. Sebaliknya, robot otonom yang menjalankan fusi sensor cepat 1 ms sekaligus pemetaan lambat 40 ms wajib memakai preemptive. Latihan: sebutkan dua syarat yang memaksa perpindahan dari TTC ke preemptive.</p>
  <h4>Batas Cakupan</h4><p>Evaluasi perbandingan tingkat arsitektur bare-metal.</p>
  <h4>Keterkaitan</h4><p>Menutup bab non-preemptive dan menyiapkan panggung bagi preemption di Bab 9. Sumber: Buttazzo (2011), Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan TTC pada aplikasi yang memiliki pustaka pihak ketiga blocking panjang tanpa kode sumber yang bisa dipecah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Penjadwalan Preemptive dan Round-Robin</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas konsep pemotongan paksa (preemption), perbandingan penjadwalan round-robin melawan prioritas, serta overhead perpindahan konteks.</p>
  <details>
  <summary><h3>A. Mekanisme Preemption dan Waktu Respons Berbasis Prioritas</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana penjadwal preemptive selalu memastikan task siap berprioritas tertinggi memegang CPU.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menelusuri diagram eksekusi preemptive dan menghitung waktu tunggu task rendah.</p>
  <h4>Poin bahasan</h4><p>Keadaan dasar task (Ready, Running, Blocked); pemicu rescheduling (tick timer atau selesai ISR); perbedaan starvation pada prioritas rendah.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada preemptive priority scheduling, task berjalan dapat dihentikan di tengah jalan setiap kali task berprioritas lebih tinggi menjadi Ready. Sumber: Buttazzo (2011), Bab 2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) pada tiap titik peristiwa (release/finish), pilih task Ready dengan prioritas tertinggi; (2) bila berbeda dari task saat ini, simpan konteks task lama dan pulihkan konteks task baru; (3) lanjutkan eksekusi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: task lambat C_2 = 8 ms (prioritas rendah) mulai di t = 0. Pada t = 2 ms, task cepat C_1 = 1 ms (prioritas tinggi) dirilis. Task 1 segera memotong pada t = 2–3 ms (respons R_1 = 1 ms, LOLOS D_1 = 5 ms!), lalu task 2 melanjutkan sisa 6 ms dan selesai di t = 9 ms. Latihan: bandingkan R_1 ini dengan hasil non-preemptive di Subbab 8C.</p>
  <h4>Batas Cakupan</h4><p>Konsep penjadwalan algoritmik; implementasi kernel FreeRTOS lengkap adalah materi Buku 64.</p>
  <h4>Keterkaitan</h4><p>Menjadi mekanisme dasar yang menjalankan RMS (Bab 12) dan EDF (Bab 13). Sumber: Buttazzo (2011), Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan perlindungan critical section saat beralih dari non-preemptive ke preemptive sehingga memunculkan race condition baru.</p>
  </details>
  <details>
  <summary><h3>B. Penjadwalan Round-Robin dan Pemilihan Time Quantum</h3></summary>
  <p><strong>Catatan:</strong> Mengulas pembagian waktu CPU adil bergiliran untuk task berprioritas sama beserta analisis batas waktu tunggunya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung waktu tunggu terburuk dan efisiensi CPU sebagai fungsi dari panjang time quantum q.</p>
  <h4>Poin bahasan</h4><p>Antrian sirkular FIFO; trade-off quantum terlalu kecil (overhead tinggi) vs terlalu besar (respons melambat seperti FCFS); waktu respons terburuk n * q.</p>
  <h4>Definisi &amp; notasi</h4><p>q adalah durasi irisan waktu (time slice/quantum, ms); C_sw adalah waktu perpindahan konteks (ms). Sumber: Buttazzo (2011), Bab 2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung efisiensi overhead eta = q / (q + C_sw) dan waktu tunggu terburuk untuk n task siap: W_max = (n - 1) * q (bila tiap task butuh 1 quantum). Langkah: jaga agar C_sw / q &lt;= 0,05 (overhead &lt;= 5%).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan 4 task sama prioritas, C_sw = 20 µs, dan q = 1.000 µs (1 ms), efisiensi adalah 1000 / 1020 = 98,04% (overhead hanya 1,96%), sedangkan waktu tunggu terburuk sebelum giliran pertama adalah 3 x 1 ms = 3 ms. Jika q dipangkas ke 50 µs, overhead melonjak menjadi 20 / 70 = 28,6%! Latihan: hitung efisiensi untuk q = 200 µs dan C_sw = 10 µs.</p>
  <h4>Batas Cakupan</h4><p>Analisis round-robin murni untuk task berprioritas setara; tidak membahas multi-level feedback queue OS umum.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan mengapa round-robin saja kurang cocok untuk tugas hard real-time berdeadline beragam. Sumber: Buttazzo (2011), Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Memilih time quantum sekecil mungkin dengan harapan respons menjadi seketika padahal CPU justru habis oleh context switch.</p>
  </details>
  <details>
  <summary><h3>C. Memodelkan Overhead Context Switch ke Dalam Utilisasi CPU</h3></summary>
  <p><strong>Catatan:</strong> Menghitung biaya nyata perpindahan konteks agar uji schedulability tidak terlalu optimistis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memasukkan biaya 2 * C_sw per pekerjaan periodik ke dalam rumus utilisasi efektif.</p>
  <h4>Poin bahasan</h4><p>Komponen C_sw (menyimpan R4–R11, memilih task berikut, memulihkan R4–R11); substitusi C_i_eff = C_i + 2 * C_sw; dampak pada task berperiode sangat pendek.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap kali task i memotong task lain lalu selesai kembali, terjadi dua kali context switch sehingga C_{i,eff} = C_i + 2 * C_sw. Sumber: Buttazzo (2011), Bab 2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) ukur C_sw aktual pada prosesor target; (2) tambahkan 2 * C_sw pada WCET setiap task periodik; (3) gunakan C_{i,eff} dalam perhitungan utilisasi U = sum(C_{i,eff} / T_i).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah task cepat memiliki C_1 = 20 µs dan T_1 = 100 µs (utilisasi murni 20%). Jika context switch memakan C_sw = 5 µs, maka C_{1,eff} = 20 + 2(5) = 30 µs, sehingga utilisasi nyata melonjak menjadi 30%! Latihan: hitung U_eff untuk C_2 = 100 µs, T_2 = 500 µs, dan C_sw = 5 µs.</p>
  <h4>Batas Cakupan</h4><p>Model overhead orde pertama yang konservatif untuk uji schedulability awal.</p>
  <h4>Keterkaitan</h4><p>Memastikan analisis Bab 12 hingga Bab 14 tetap aman saat dijalankan di perangkat keras asli. Sumber: Buttazzo (2011), Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Melupakan biaya context switch pada tugas berperiode mikrodetik sehingga utilisasi nyata diam-diam melewati 100%.</p>
  </details>
  <details>
  <summary><h3>D. Perbedaan Static Priority vs Dynamic Priority</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan sistem prioritas tetap (RMS) dengan sistem prioritas berubah dinamis saat runtime (EDF).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan kelebihan prediktabilitas prioritas tetap dan efisiensi utilisasi prioritas dinamis.</p>
  <h4>Poin bahasan</h4><p>Atribut tetap selama hidup task vs berubah per job sesuai sisa deadline; kompleksitas implementasi pada mikrokontroler kecil; perilaku saat overload.</p>
  <h4>Definisi &amp; notasi</h4><p>Static priority menetapkan nilai P_i sekali saat desain; dynamic priority menghitung ulang prioritas relatif pada tiap rilis job. Sumber: Liu &amp; Layland (1973).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah seleksi: (1) jika kemudahan implementasi, stabilitas saat overload, dan dukungan perangkat keras NVIC diutamakan -&gt; pilih static priority (RMS); (2) jika utilisasi CPU harus mendekati 100% tanpa overload -&gt; pilih dynamic priority (EDF).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mikrokontroler industri sering memilih prioritas tetap karena ketika terjadi lonjakan beban darurat (overload &gt; 100%), desainer dapat memprediksi dengan pasti hanya task berprioritas terendah yang terlambat — bukan efek domino seperti EDF. Latihan: sebutkan perbedaan utama saat sistem mengalami overload 105%.</p>
  <h4>Batas Cakupan</h4><p>Konsep komparatif; uji matematis masing-masing dijelaskan di Bab 12 dan Bab 13.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan pilihan antara RMS (Bab 12) dan EDF (Bab 13). Sumber: Liu &amp; Layland (1973).</p>
  <h4>Kesalahan umum</h4><p>Memilih EDF semata-mata karena angka batas 100% tanpa merancang mekanisme perlindungan overload.</p>
  </details>
  <details>
  <summary><h3>E. Starvation, Fairness, dan Pemantauan Beban CPU</h3></summary>
  <p><strong>Catatan:</strong> Mendeteksi dan mencegah kelaparan waktu CPU pada tugas prioritas rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang tugas idle counter untuk mengukur margin CPU kosong secara langsung.</p>
  <h4>Poin bahasan</h4><p>Definisi starvation; peran task idle berprioritas terendah; kalibrasi hitungan idle maksimum pada kondisi tanpa beban; ambang aman cadangan 15–25%.</p>
  <h4>Definisi &amp; notasi</h4><p>Estimasi utilisasi CPU empiris U_emp = (1 - N_idle / N_idle_max) * 100%. Sumber: Buttazzo (2011), Bab 2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) jalankan sistem hanya dengan task idle untuk merekam N_idle_max dalam jendela 1 detik; (2) jalankan seluruh beban aplikasi dan rekam N_idle; (3) hitung U_emp dan periksa apakah masih tersisa ruang cadangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tanpa beban aplikasi, loop idle menyelesaikan 500.000 putaran/detik. Saat beban penuh, putaran idle turun menjadi 140.000 putaran/detik. Maka U_emp = (1 - 140.000 / 500.000) x 100% = 72%, menyisakan headroom sehat sebesar 28%. Latihan: berapa utilisasi jika putaran idle tinggal 25.000?</p>
  <h4>Batas Cakupan</h4><p>Pengukuran beban rata-rata runtime; bukan pengganti pembuktian worst-case RTA Bab 14.</p>
  <h4>Keterkaitan</h4><p>Melengkapi verifikasi penjadwalan dengan alat pemantauan langsung di lapangan. Sumber: Buttazzo (2011), Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menganggap U_emp = 70% sudah menjamin tidak akan pernah ada pelanggaran deadline pada kondisi lonjakan sporadik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Pengantar Worst-Case Execution Time (WCET) dan Sumber Variasinya</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan konsep batas atas waktu eksekusi terburuk (WCET), perbedaan metode statis vs pengukuran, dan jebakan optimasi kompiler.</p>
  <details>
  <summary><h3>A. Definisi WCET, BCET, dan Rata-Rata Waktu Eksekusi</h3></summary>
  <p><strong>Catatan:</strong> Membedakan waktu eksekusi tercepat, rata-rata, dan terburuk beserta alasan sistem hard real-time hanya memercayai WCET.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menempatkan posisi BCET, ACET, pengukuran maksimum (HWM), dan WCET aman pada distribusi waktu eksekusi.</p>
  <h4>Poin bahasan</h4><p>Urutan BCET &lt;= ACET &lt;= max_measured &lt;= WCET_est; risiko meremehkan C_i (overrun) vs terlalu melebihkan C_i (boros biaya CPU); faktor margin aman.</p>
  <h4>Definisi &amp; notasi</h4><p>BCET (Best-Case), ACET (Average-Case), HWM (High-Water Mark terukur), WCET (Worst-Case teoretis sejati). Sumber: Wilhelm et al. (2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) pahami bahwa pengujian empiris selalu menghasilkan HWM &lt;= WCET sejati; (2) tambahkan margin rekayasa (misal 15–20%) di atas HWM untuk perangkat keras sederhana tanpa cache kompleks: C_design = 1,2 * HWM.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: satu fungsi kendali menunjukkan BCET = 12 µs, ACET = 18 µs, dan HWM terukur 29 µs. Menggunakan ACET (18 µs) dalam rumus RMS sangat berbahaya; gunakan nilai aman C_design = 1,2 x 29 = 34,8 µs (dibulatkan 35 µs). Latihan: mengapa margin 20% lebih kecil risikonya pada Cortex-M0 tanpa cache dibanding prosesor dengan cache bertingkat?</p>
  <h4>Batas Cakupan</h4><p>Pengantar rekayasa WCET; tidak membahas alat komersial pembuktian abstrak aiT secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Menyediakan parameter C_i yang sah bagi uji schedulability Bab 12 hingga Bab 15. Sumber: Wilhelm et al. (2008).</p>
  <h4>Kesalahan umum</h4><p>Memasukkan angka rata-rata eksekusi ACET ke dalam rumus Liu–Layland atau RTA.</p>
  </details>
  <details>
  <summary><h3>B. Analisis Jalur Program: Percabangan, Loop, dan Worst-Case Path</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi jalur kode terpanjang yang dapat dieksekusi oleh sebuah fungsi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan batas iterasi maksimum (loop bound) dan menjumlahkan waktu blok dasar pada cabang terberat.</p>
  <h4>Poin bahasan</h4><p>Grafik alir kendali (CFG) sederhana; cabang if-else terberat; batas loop konstan wajib untuk kode real-time; larangan rekursi tak berbatas.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada percabangan `if (c) A else B`, waktu terburuk = T_cond + max(T_A, T_B); pada loop maksimum N iterasi, T_loop &lt;= N * T_body. Sumber: Wilhelm et al. (2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) beri anotasi batas maksimum iterasi pada setiap `for`/`while`; (2) evaluasi biaya tiap blok instruksi; (3) pilih selalu cabang `if`/`else` yang paling lambat; (4) hindari rekursi dan input data tak dibatasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah fungsi menjalankan inisialisasi 5 µs, lalu `if (kalibrasi)` (45 µs) atau `else` (12 µs), dan loop `for (i=0; i&lt;N; i++)` dengan N_maks = 8 (tiap iterasi 4 µs). Jalur terburuknya: 5 + max(45, 12) + 8(4) = 82 µs. Latihan: mengapa memicu kondisi `kalibrasi = false` saat uji membuat hasil pengukuran meleset jauh dari 82 µs?</p>
  <h4>Batas Cakupan</h4><p>Analisis jalur alur kendali tingkat fungsi; belum memperhitungkan efek pipeline/cache (Bab 11).</p>
  <h4>Keterkaitan</h4><p>Membantu merancang kode firmware yang mudah diprediksi dan diukur. Sumber: Wilhelm et al. (2008).</p>
  <h4>Kesalahan umum</h4><p>Menulis loop `while (sensor_busy)` tanpa batas penghitung timeout maksimum.</p>
  </details>
  <details>
  <summary><h3>C. Metode Estimasi WCET: Statis, Pengukuran, dan Hibrida</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan pendekatan analitis berbasis model prosesor melawan pengukuran langsung pada papan uji.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih pendekatan estimasi WCET yang seimbang antara ketelitian dan ketersediaan alat.</p>
  <h4>Poin bahasan</h4><p>Metode statis (aman/konservatif namun butuh model mikroarsitektur akurat); metode pengukuran dinamis (mudah namun berisiko melewatkan jalur terburuk); metode hibrida (potong blok + ukur per blok + susun jalur terpanjang).</p>
  <h4>Definisi &amp; notasi</h4><p>Tiga kelas estimasi: Static Analysis, Measurement-Based Analysis, dan Hybrid Analysis. Sumber: Wilhelm et al. (2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) untuk proyek mikrokontroler standar, gunakan pendekatan hibrida: pecah kode menjadi blok jalur, paksa tiap cabang terburuk tereksekusi, ukur dengan DWT CYCCNT, lalu jumlahkan; (2) untuk sistem dirgantara/otomotif kritis, pakai static analyzer tersertifikasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada pengujian hibrida fungsi kendali motor, mode normal, mode saturasi, dan mode deteksi sesar diuji terpisah sehingga didapat HWM masing-masing cabang (18 µs, 27 µs, 41 µs). WCET aman diturunkan dari cabang sesar 41 µs ditambah margin. Latihan: sebutkan satu kelemahan utama metode pengukuran murni pada program berpercabangan kompleks.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan tingkat pengantar; tidak membahas Integer Linear Programming (ILP) / IPET secara formal.</p>
  <h4>Keterkaitan</h4><p>Memberikan jalur praktis mendapatkan angka C_i bagi pembaca di industri tertanam. Sumber: Wilhelm et al. (2008).</p>
  <h4>Kesalahan umum</h4><p>Menjalankan benchmark acak 100 kali pada satu input tetap dan menganggap angka maksimumnya sudah menjadi WCET sejati.</p>
  </details>
  <details>
  <summary><h3>D. Pengaruh Level Optimasi Kompiler (-O0 vs -O2 vs -Os)</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis bagaimana perubahan flag kompiler mengubah waktu eksekusi dan perilaku determinisme kode.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjaga konsistensi pengukuran WCET agar dilakukan pada konfigurasi build produksi yang sama persis.</p>
  <h4>Poin bahasan</h4><p>Perbedaan kecepatan kode -O0 (debug) vs -O2 (cepat) vs -Os (hemat Flash); bahaya optimasi -O3 (loop unrolling membengkakkan kode dan memicu cache miss); kewajiban ukur ulang tiap kali kompiler atau flag berubah.</p>
  <h4>Definisi &amp; notasi</h4><p>Flag kompiler produksi menentukan ukuran biner, penggunaan register, dan jumlah siklus eksekusi nyata. Sumber: Wilhelm et al. (2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) kunci versi kompiler dan flag optimasi pada sistem build; (2) jalankan seluruh pengukuran DWT/osiloskop pada binary rilis (bukan debug); (3) ulangi verifikasi WCET setiap kali ada pembaruan flag optimasi atau versi GCC/Clang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: fungsi filter digital yang berjalan 120 µs pada build `-O0` turun drastis menjadi 14 µs pada build `-O2`. Sebaliknya, pada kasus lain `-O2` bisa menghapus pengecekan non-volatile sehingga mengubah logika program. Latihan: mengapa hasil uji WCET pada build `-O0` tidak boleh dipakai sebagai justifikasi gagalnya hardware tanpa menguji `-O2`?</p>
  <h4>Batas Cakupan</h4><p>Praktik disiplin rekayasa perangkat lunak tertanam.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan keputusan kompiler dengan validitas data C_i pada Bab 12–15. Sumber: Wilhelm et al. (2008).</p>
  <h4>Kesalahan umum</h4><p>Mengubah flag build dari `-O2` ke `-Os` menjelang rilis tanpa mengulang pengukuran waktu eksekusi.</p>
  </details>
  <details>
  <summary><h3>E. Angka Praktis Penyusunan Tabel Beban Task untuk Uji Schedulability</h3></summary>
  <p><strong>Catatan:</strong> Mengemas hasil pengukuran WCET menjadi tabel terstruktur berisi (ID, T_i, D_i, C_i, U_i).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun lembar data beban waktu yang siap dimasukkan ke rumus RMS, EDF, dan RTA.</p>
  <h4>Poin bahasan</h4><p>Kolom wajib: Nama Task, Jenis (Periodik/Sporadik), T_i, D_i, HWM, Margin, C_design, Overhead C_ov, U_i.</p>
  <h4>Definisi &amp; notasi</h4><p>Utilisasi individu termasuk overhead: U_i = (C_{i,design} + C_{i,ov}) / T_i. Sumber: Liu &amp; Layland (1973); Wilhelm et al. (2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) catat setiap ISR dan task periodik ke dalam satu tabel tunggal; (2) pastikan semua waktu memakai satuan yang sama (seluruhnya µs atau seluruhnya ms); (3) jumlahkan kolom U_i untuk memperoleh beban total awal U.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tabel 3 tugas (dalam µs): Task 1 (T=100, D=100, C_eff=25, U=0,25); Task 2 (T=250, D=250, C_eff=50, U=0,20); Task 3 (T=1000, D=1000, C_eff=150, U=0,15). Total utilisasi U = 0,60 (60%). Latihan: konversikan nilai ms dan µs campuran menjadi satuan µs sebelum menjumlahkan.</p>
  <h4>Batas Cakupan</h4><p>Format kerja praktis; tidak membahas perangkat lunak manajemen proyek.</p>
  <h4>Keterkaitan</h4><p>Menjadi format input standar bagi seluruh contoh terhitung Bab 12 hingga Bab 17. Sumber: Liu &amp; Layland (1973).</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan nilai C_i dalam mikrodetik dengan T_i dalam milidetik tanpa menyamakan satuan terlebih dahulu.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Sumber Keterlambatan Mikroarsitektur dan Efek Memori</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas sumber ketidakpastian waktu pada prosesor modern seperti cache, branch prediction, wait-state memori, dan kontensi bus DMA.</p>
  <details>
  <summary><h3>A. Efek Cache Hit vs Cache Miss terhadap Jitter Waktu</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa fitur yang mempercepat rata-rata justru memperbesar variasi waktu terburuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung perbedaan durasi eksekusi fungsi ketika instruksi/data berada di cache vs memori utama.</p>
  <h4>Poin bahasan</h4><p>Instruction cache (I-Cache) dan Data cache (D-Cache); cache thrashing saat interupsi menggusur baris cache task utama; trade-off kecepatan rata-rata vs determinisme.</p>
  <h4>Definisi &amp; notasi</h4><p>t_hit waktu akses cache (~1 siklus); t_miss penalti akses memori lambat (~10–50 siklus). Sumber: Wilhelm et al. (2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) hitung rasio miss pada jalur kode terburuk; (2) ukur selisih waktu eksekusi antara kondisi cold cache dan hot cache; (3) bila selisih menimbulkan jitter besar, kunci baris kritis atau tempatkan di TCM/SRAM.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: satu blok kode membutuhkan 100 akses memori. Jika t_hit = 1 siklus dan t_miss = 20 siklus, kondisi hot cache (0% miss) selesai dalam 100 siklus, sedangkan kondisi cold cache (30% miss) memakan 70(1) + 30(20) = 670 siklus — melonjak 6,7 kali lipat! Latihan: hitung jumlah siklus jika tingkat miss adalah 10%.</p>
  <h4>Batas Cakupan</h4><p>Konsep mikroarsitektur tingkat pengantar; bukan desain rangkaian cache SRAM.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan secara fisik jarak lebar antara ACET dan WCET yang muncul di Bab 10. Sumber: Wilhelm et al. (2008).</p>
  <h4>Kesalahan umum</h4><p>Mengaktifkan cache lalu mengukur waktu eksekusi berulang di dalam satu loop kecil (hot cache) sebagai angka WCET produksi.</p>
  </details>
  <details>
  <summary><h3>B. Branch Prediction, Pipeline Flush, dan Determinisme Percabangan</h3></summary>
  <p><strong>Catatan:</strong> Memahami penalti pengosongan pipeline saat prosesor salah menebak arah percabangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menulis kode kritis berlatensi konstan (branchless) untuk menghilangkan variasi waktu akibat salah prediksi.</p>
  <h4>Poin bahasan</h4><p>Penalti flush pipeline 3–12 siklus; perbandingan kode `if-else` terhadap ekspresi bitwise/conditional move; stabilitas waktu jalur sensor.</p>
  <h4>Definisi &amp; notasi</h4><p>N_flush adalah jumlah siklus terbuang akibat misprediction pada pipeline. Sumber: Wilhelm et al. (2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) pada kode kendali berfrekuensi tinggi, kenali percabangan yang bergantung pada data acak; (2) pertimbangkan penggunaan instruksi kondisional (CMOV/IT block ARM) atau aritmetika bebas cabang; (3) ukur kembali dengan DWT CYCCNT.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada CPU berpenalti salah prediksi 5 siklus, fungsi pendek 15 siklus mengalami jitter 33% setiap kali data input berubah tanda secara acak. Bentuk kode branchless memangkas jitter menjadi 0 siklus. Latihan: kapan kode branchless tidak perlu dipaksakan?</p>
  <h4>Batas Cakupan</h4><p>Optimalisasi lokal bagian kode sangat kritis; tidak menggantikan keterbacaan kode umum.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 10B dalam menjaga konsistensi waktu eksekusi. Sumber: Wilhelm et al. (2008).</p>
  <h4>Kesalahan umum</h4><p>Mengoptimasi percabangan di kode tampilan layar lambat padahal hambatan utama berada pada ISR 100 kHz.</p>
  </details>
  <details>
  <summary><h3>C. Kontensi Bus Memori Antara CPU dan Pengendali DMA</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis pelambatan CPU ketika DMA memindahkan blok data besar pada jalur bus yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengestimasi tambahan penundaan akses memori akibat cycle stealing DMA.</p>
  <h4>Poin bahasan</h4><p>Konsep bus matrix dan arbitrase prioritas bus; cycle stealing oleh DMA kecepatan tinggi; pemisahan bank SRAM (ITCM/DTCM vs SRAM utama).</p>
  <h4>Definisi &amp; notasi</h4><p>Beban bus DMA dapat memperlambat akses CPU ke SRAM yang sama sebesar faktor penundaan f_bus. Sumber: Wilhelm et al. (2008); Yiu (2013), Bab 8.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) petakan jalur bus tempat buffer DMA dan stack CPU berada; (2) letakkan buffer DMA pada bank SRAM terpisah dari stack atau kode kritis; (3) ukur ulang WCET CPU saat seluruh kanal DMA beroperasi penuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat DMA menulis 10 MSPS ke SRAM utama secara serentak dengan eksekusi ISR dari SRAM yang sama, konflik arbitrase bus dapat menambah waktu tunggu akses instruksi hingga 15–30%. Pemindahan kode ISR ke ITCM menghilangkan konflik tersebut sepenuhnya. Latihan: mengapa ITCM ideal untuk kode ISR sistem berkecepatan tinggi?</p>
  <h4>Batas Cakupan</h4><p>Pengelolaan peta memori tingkat arsitektur; tidak membahas spesifikasi protokol AHB/AXI penuh.</p>
  <h4>Keterkaitan</h4><p>Melengkapi teknik pengurangan beban CPU DMA pada Subbab 7D. Sumber: Yiu (2013), Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengukur WCET ISR dengan DMA dimatikan lalu mengasumsikan waktunya tidak berubah saat DMA dihidupkan.</p>
  </details>
  <details>
  <summary><h3>D. Instruksi Multi-Siklus Tidak Terputus (Divide, Multiply, LDM/STM)</h3></summary>
  <p><strong>Catatan:</strong> Mengenali instruksi yang memengaruhi latensi masuk interupsi karena menunggu penyelesaian atau dibatalkan sebagian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memeriksa perilaku instruksi pembagian dan penyalinan memori blok pada latensi interupsi.</p>
  <h4>Poin bahasan</h4><p>Instruksi pembagian integer (SDIV/UDIV), floating-point, dan LDM/STM pada ARM Cortex-M; fitur abandon/restart pada LDM/STM.</p>
  <h4>Definisi &amp; notasi</h4><p>Instruksi LDM/STM (Load/Store Multiple) pada Cortex-M dapat dihentikan sementara atau diulang agar latensi IRQ tidak melonjak panjang. Sumber: Yiu (2013), Bab 8.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) hindari operasi pembagian 64-bit perangkat lunak di dalam kode yang sering menutup IRQ; (2) manfaatkan fitur hardware divide atau penggantian pembagi pangkat 2 dengan bit-shift bila memungkinkan; (3) periksa dokumentasi inti CPU terkait sifat interruptible LDM/STM.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menyalin blok 16 register (64 byte) pada inti lama tanpa fitur interruptible LDM menambah latensi IRQ sebesar 16+ siklus. Pada Cortex-M3/M4, operasi tersebut dapat diinterupsi di tengah jalan sehingga latensi terjaga rendah. Latihan: mengapa pembagian bilangan float di dalam ISR Cortex-M0 (tanpa FPU) jauh lebih lambat dari Cortex-M4F?</p>
  <h4>Batas Cakupan</h4><p>Fokus pada perilaku instruksi arsitektur Cortex-M terhadap latensi interupsi.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan deviasi kecil pada pengukuran latensi Subbab 4E. Sumber: Yiu (2013), Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menyimpan pembagian double-precision perangkat lunak di dalam ISR 50 kHz pada mikrokontroler tanpa FPU.</p>
  </details>
  <details>
  <summary><h3>E. Strategi Memangkas Sumber Variasi Waktu Tanpa Mengganti CPU</h3></summary>
  <p><strong>Catatan:</strong> Merangkum langkah praktis meningkatkan determinisme di atas perangkat keras yang sudah ada.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun rencana optimasi determinisme berurutan dari biaya termurah hingga tertinggi.</p>
  <h4>Poin bahasan</h4><p>Lima tuas: (1) kunci optimasi kompiler; (2) matikan fitur dinamis tak perlu pada jalur kritis; (3) tempatkan ISR di ITCM/SRAM; (4) pisahkan buffer DMA; (5) ganti operasi float/div berat dengan integer fixed-point.</p>
  <h4>Definisi &amp; notasi</h4><p>Urutan optimasi memaksimalkan penurunan jitter per jam kerja rekayasa. Sumber: Wilhelm et al. (2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) profilkan dulu sumber jitter terbesar dengan DWT/osiloskop; (2) terapkan satu perbaikan dalam satu waktu; (3) ukur kembali HWM dan J_r untuk membuktikan penurunan nyata.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan memindahkan satu ISR kendali arus ke ITCM dan mengganti satu pembagian float menjadi perkalian fixed-point Q15, jitter berkurang dari 3,8 µs menjadi 0,4 µs tanpa perlu menaikkan frekuensi CPU. Latihan: susun prioritas optimasi untuk sistem yang memiliki HWM 180 µs pada deadline 150 µs.</p>
  <h4>Batas Cakupan</h4><p>Panduan praktis optimasi waktu nyata pada mikrokontroler.</p>
  <h4>Keterkaitan</h4><p>Menutup bab mikroarsitektur dan menyiapkan masuknya teori penjadwalan formal Bab 12–14. Sumber: Wilhelm et al. (2008).</p>
  <h4>Kesalahan umum</h4><p>Langsung mengganti mikrokontroler lebih mahal padahal keterlambatan hanya berasal dari `printf` dan wait-state Flash yang belum dioptimalkan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Rate-Monotonic Scheduling (RMS) dan Batas Utilisasi Liu–Layland</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan dan menerapkan aturan penjadwalan prioritas tetap optimal Rate-Monotonic beserta syarat cukup utilisasi klasik Liu–Layland (1973).</p>
  <details>
  <summary><h3>A. Aturan Penetapan Prioritas Rate-Monotonic dan Asumsi Dasar</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan prioritas tetap berdasarkan kebalikan periode tugas (periode terpendek = prioritas tertinggi).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengurutkan himpunan task periodik menurut aturan RMS dan memeriksa lima asumsi klasik Liu–Layland.</p>
  <h4>Poin bahasan</h4><p>Aturan T_1 &lt;= T_2 &lt;= ... &lt;= T_n =&gt; P_1 &gt;= P_2 &gt;= ... &gt;= P_n; asumsi: periodik, independen (tanpa blocking), D_i = T_i, C_i konstan/WCET, overhead nol.</p>
  <h4>Definisi &amp; notasi</h4><p>Liu &amp; Layland (1973) membuktikan RMS optimal di antara seluruh algoritma prioritas tetap ketika D_i = T_i. Sumber: Liu &amp; Layland (1973).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) urutkan seluruh task dari periode T_i terkecil ke terbesar; (2) berikan prioritas tertinggi (misal NVIC angka 1) pada task berperiode paling pendek; (3) periksa apakah ada asumsi yang dilanggar (misal blocking atau D_i &lt; T_i).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tiga task memiliki periode T_A = 50 ms, T_B = 10 ms, dan T_C = 20 ms. Urutan prioritas RMS adalah: T_B (10 ms, tertinggi) -&gt; T_C (20 ms, sedang) -&gt; T_A (50 ms, terendah). Latihan: mengapa task berperiode 10 ms diberi prioritas lebih tinggi daripada task 50 ms meski C_A jauh lebih besar?</p>
  <h4>Batas Cakupan</h4><p>Teorema RMS klasik dengan D_i = T_i; kasus D_i &lt; T_i memakai Deadline-Monotonic (DM) yang dibahas singkat di Bab 15.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan konfigurasi prioritas perangkat keras Subbab 3D dengan teori penjadwalan formal. Sumber: Liu &amp; Layland (1973).</p>
  <h4>Kesalahan umum</h4><p>Memberikan prioritas tertinggi kepada task dengan waktu eksekusi C_i terbesar alih-alih periode T_i terpendek.</p>
  </details>
  <details>
  <summary><h3>B. Konsep Critical Instant dan Kasus Beban Terburuk</h3></summary>
  <p><strong>Catatan:</strong> Memahami mengapa rilis serentak seluruh task pada t = 0 menghasilkan waktu respons maksimum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan secara visual mengapa uji schedulability cukup diperiksa mulai dari critical instant.</p>
  <h4>Poin bahasan</h4><p>Definisi critical instant (saat task i dirilis bersamaan dengan semua task berprioritas lebih tinggi); penurunan waktu respons terburuk; relevansi pada pengujian empiris.</p>
  <h4>Definisi &amp; notasi</h4><p>Critical instant untuk task i terjadi ketika r_i = r_j untuk seluruh task j berprioritas lebih tinggi (j &lt; i). Sumber: Liu &amp; Layland (1973).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) gambar pelepasan serentak semua task di t = 0; (2) eksekusi selalu task siap berprioritas tertinggi; (3) periksa apakah setiap task pertama i selesai sebelum t = T_i. Jika lolos di critical instant, maka lolos di seluruh waktu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada dua task T_1 = 20 ms (C_1 = 8 ms) dan T_2 = 50 ms (C_2 = 12 ms), rilis serentak di t = 0 membuat T_2 baru mulai di t = 8 ms, terpotong lagi di t = 20–28 ms, lalu selesai di t = 28 ms. Tidak ada pergeseran fase lain yang membuat T_2 selesai lebih lambat dari 28 ms. Latihan: berapa kali T_1 memotong T_2 sebelum T_2 selesai?</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada tugas independen di prosesor tunggal.</p>
  <h4>Keterkaitan</h4><p>Menjadi pondasi matematis bagi batas utilisasi (Subbab 12C) maupun algoritma RTA (Bab 14). Sumber: Liu &amp; Layland (1973).</p>
  <h4>Kesalahan umum</h4><p>Mengira rilis tidak serentak (staggered) yang kebetulan mulus saat uji lab sudah menjamin sistem bebas miss deadline selamanya.</p>
  </details>
  <details>
  <summary><h3>C. Uji Batas Utilisasi Liu–Layland: U &lt;= n(2^(1/n) - 1)</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan syarat cukup cepat untuk memutuskan apakah himpunan task periodik pasti schedulable di bawah RMS.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung utilisasi total U dan membandingkannya terhadap batas atas Liu–Layland U_LL(n).</p>
  <h4>Poin bahasan</h4><p>Rumus U_LL(n) = n (2^(1/n) - 1); nilai tabel n=1 (100%), n=2 (82,84%), n=3 (77,98%), n=4 (75,68%), n=5 (74,35%), n -&gt; tak hingga (ln 2 ≈ 69,31%); sifat syarat cukup (sufficient) bukan perlu (necessary).</p>
  <h4>Definisi &amp; notasi</h4><p>U = sum_{i=1}^n (C_i / T_i); U_LL(n) = n * (2^(1/n) - 1). Sumber: Liu &amp; Layland (1973).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) hitung U = sum(C_i / T_i); (2) hitung U_LL(n) = n(2^(1/n) - 1); (3) jika U &lt;= U_LL(n), himpunan task DIJAMIN schedulable di bawah RMS; (4) jika U_LL(n) &lt; U &lt;= 1, status BELUM TENTU (wajib lanjut ke uji eksak RTA Bab 14).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tiga task: (C_1=2, T_1=10), (C_2=5, T_2=20), (C_3=10, T_3=50). Didapat U = 0,20 + 0,25 + 0,20 = 0,65 (65%). Batas n=3 adalah U_LL(3) = 3(2^(1/3) - 1) = 0,7798 (77,98%). Karena 0,65 &lt;= 0,7798, jadwal DIJAMIN lolos RMS! Latihan: berapa status jika U = 0,85 pada n = 3?</p>
  <h4>Batas Cakupan</h4><p>Syarat cukup saja; gagal uji ini BUKAN berarti jadwal pasti gagal memenuhi deadline.</p>
  <h4>Keterkaitan</h4><p>Menyediakan penyaringan cepat pertama sebelum melakukan perhitungan rekursif RTA di Bab 14. Sumber: Liu &amp; Layland (1973).</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan himpunan task pasti gagal di bawah RMS hanya karena utilisasi melewati 69,3% atau 77,98%.</p>
  </details>
  <details>
  <summary><h3>D. Batas Utilisasi 100% untuk Periode Harmonis</h3></summary>
  <p><strong>Catatan:</strong> Mengenali kasus khusus di mana batas atas RMS naik penuh menjadi 100%.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih periode kelipatan bulat (harmonis) saat mendesain sistem untuk memanfaatkan CPU secara maksimal.</p>
  <h4>Poin bahasan</h4><p>Definisi himpunan periode harmonis (T_{i+1} habis dibagi T_i); contoh 1 ms, 2 ms, 4 ms, 8 ms atau 10 ms, 20 ms, 100 ms; mengapa desainer tertanam menyukai periode harmonis.</p>
  <h4>Definisi &amp; notasi</h4><p>Bila setiap T_j merupakan kelipatan bulat dari T_i untuk semua i &lt; j, batas utilisasi RMS menjadi U &lt;= 1,00 (100%). Sumber: Buttazzo (2011), Bab 4.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) periksa apakah setiap periode membagi habis periode berikutnya; (2) jika ya, maka U &lt;= 1,00 menjadi syarat perlu sekaligus cukup untuk RMS; (3) sesuaikan periode task non-kritis agar harmonis dengan tick dasar bila memungkinkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tiga task dengan periode T_1 = 10 ms (C_1=3), T_2 = 20 ms (C_2=6), T_3 = 40 ms (C_3=16) bersifat harmonis (20 habis dibagi 10, 40 habis dibagi 20). Utilisasi total U = 0,3 + 0,3 + 0,4 = 1,00 (100%) dan seluruh task tetap tepat waktu di bawah RMS. Latihan: apakah himpunan {10, 20, 50} ms bersifat harmonis?</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan D_i = T_i dan overhead context switch nol (atau sudah diserap ke C_i).</p>
  <h4>Keterkaitan</h4><p>Menjelaskan strategi perancangan industri yang menandingi efisiensi EDF tanpa kerumitan runtime. Sumber: Buttazzo (2011), Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menganggap himpunan {10, 20, 50} ms harmonis padahal 50 tidak habis dibagi 20.</p>
  </details>
  <details>
  <summary><h3>E. Skenario RMS Tidak Lolos Uji Liu–Layland Namun Sebenarnya Valid</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan keterbatasan konservatisme batas Liu–Layland pada angka nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa batas atas perlu dilengkapi oleh Response Time Analysis (RTA).</p>
  <h4>Poin bahasan</h4><p>Contoh task berperiode hampir harmonis dengan U = 0,88 yang lolos secara aktual; alasan mengapa n(2^(1/n)-1) mengasumsikan rasio periode terburuk; pengantar Bab 14.</p>
  <h4>Definisi &amp; notasi</h4><p>Uji Liu–Layland konservatif karena hanya menggunakan U tunggal tanpa melihat struktur rasio T_j / T_i. Sumber: Liu &amp; Layland (1973); Joseph &amp; Pandya (1986).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) bila U_LL(n) &lt; U &lt;= 1,0, jangan langsung menolak desain atau menaikkan clock CPU; (2) jalankan analisis RTA eksak (Bab 14) untuk mengetahui secara pasti apakah semua R_i &lt;= D_i.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dua task (C_1=5, T_1=10) dan (C_2=8, T_2=20) memiliki U = 0,50 + 0,40 = 0,90 &gt; U_LL(2) = 0,8284. Namun karena periode harmonis, task 1 selesai di t = 5 dan task 2 selesai di t = 18 &lt;= 20 (LOLOS!). Latihan: mengapa mengetahui status pasti via RTA dapat menghemat biaya upgrade prosesor?</p>
  <h4>Batas Cakupan</h4><p>Jembatan konseptual menuju Bab 14; detail iterasi RTA dikerjakan penuh di Bab 14.</p>
  <h4>Keterkaitan</h4><p>Menutup kelemahan batas utilisasi RMS dan memberi motivasi kuat bagi EDF (Bab 13) dan RTA (Bab 14). Sumber: Joseph &amp; Pandya (1986).</p>
  <h4>Kesalahan umum</h4><p>Membuang waktu mengoptimasi ulang kode yang sebenarnya sudah schedulable hanya karena gagal uji batas konservatif 69,3%.</p>
  </details>
  <details>
  <summary><h3>F. Uji Himpunan Task Empat Tugas di Bawah Batas Liu–Layland</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan penerapan langsung rumus batas atas Liu–Layland pada empat tugas periodik dengan campuran margin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan status kelayakan cepat untuk himpunan empat tugas sebelum melangkah ke verifikasi eksak.</p>
  <h4>Poin bahasan</h4><p>Evaluasi U_i = C_i / T_i untuk n = 4; perbandingan U_total terhadap U_LL(4) = 0,7568; pemetaan keputusan LULUS LANGSUNG vs LANJUT KE RTA.</p>
  <h4>Definisi &amp; notasi</h4><p>U_LL(4) = 4 * (2^(1/4) - 1) ≈ 0,7568 (75,68%). Sumber: Liu &amp; Layland (1973).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung U_total = sum_{i=1}^4 (C_i / T_i). Jika U_total &lt;= 0,7568 (dan D_i = T_i tanpa blocking), langsung lolos; jika 0,7568 &lt; U_total &lt;= 1,0000, wajib uji RTA.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: empat task (C_i, T_i) dalam ms: (1, 10), (2, 16), (4, 25), dan (6, 40). Didapat U = 0,100 + 0,125 + 0,160 + 0,150 = 0,535 &lt;= 0,7568 (DIJAMIN LOLOS RMS). Latihan: berapa C_4 maksimum yang masih lolos uji Liu–Layland tanpa membuka RTA?</p>
  <h4>Batas Cakupan</h4><p>Latihan penerapan langsung syarat cukup RMS n = 4; tidak menggantikan uji RTA untuk kasus blocking.</p>
  <h4>Keterkaitan</h4><p>Menguatkan pemahaman praktis Subbab 12C sebelum beralih ke EDF pada Bab 13. Sumber: Liu &amp; Layland (1973).</p>
  <h4>Kesalahan umum</h4><p>Menuliskan batas U_LL(4) sebagai 0,693 (nilai limit tak hingga) alih-alih 0,7568.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Earliest Deadline First (EDF) dan Perbandingan terhadap RMS</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas algoritma penjadwalan prioritas dinamis optimal EDF, syarat utilisasi 100%, serta trade-off implementasinya pada mikrokontroler.</p>
  <details>
  <summary><h3>A. Aturan Penjadwalan Earliest Deadline First (EDF)</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan prioritas dinamis berdasarkan waktu deadline absolut terdekat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menelusuri urutan eksekusi EDF pada diagram waktu untuk himpunan task periodik.</p>
  <h4>Poin bahasan</h4><p>Definisi deadline absolut d_{i,k} = r_{i,k} + D_i; aturan selalu memilih job Ready dengan d_{i,k} terkecil; kemungkinan dua job dari task berbeda saling bertukar prioritas relatif.</p>
  <h4>Definisi &amp; notasi</h4><p>EDF adalah algoritma prioritas dinamis yang optimal pada prosesor tunggal preemptive untuk tugas independen. Sumber: Liu &amp; Layland (1973).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) setiap kali sebuah job dirilis, hitung deadline absolutnya d = t_sekarang + D_i; (2) urutkan seluruh job Ready menurut d terkecil; (3) jika ada job baru dengan d lebih kecil dari job yang sedang berjalan, lakukan preemption.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: task A (C=2, T=5) dan task B (C=4, T=7) sama-sama dirilis di t = 0 dengan d_A = 5, d_B = 7. A jalan di t = 0–2, lalu B jalan di t = 2–5. Pada t = 5, job A berikutnya dirilis dengan d_A = 10, sedangkan B yang tersisa masih punya d_B = 7 &lt; 10 -&gt; B TIDAK dipotong, B lanjut selesai di t = 6, lalu A2 selesai di t = 8 &lt;= 10! Latihan: berapa utilisasi total pasangan task ini?</p>
  <h4>Batas Cakupan</h4><p>Teori EDF prosesor tunggal preemptive; implementasi antrian prioritas heap di kernel dibahas terpisah di Buku 64.</p>
  <h4>Keterkaitan</h4><p>Menjadi pembanding utama RMS dari Bab 12. Sumber: Liu &amp; Layland (1973).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan deadline relatif D_i alih-alih deadline absolut d_{i,k} = r_{i,k} + D_i saat membandingkan prioritas EDF.</p>
  </details>
  <details>
  <summary><h3>B. Teorema Kelayakan EDF: Syarat Perlu dan Cukup U &lt;= 1</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan uji batas utilisasi eksak EDF untuk task periodik dengan D_i = T_i.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memeriksa kelayakan jadwal EDF secara langsung dari nilai utilisasi total U.</p>
  <h4>Poin bahasan</h4><p>Persamaan U = sum(C_i / T_i) &lt;= 1,00 sebagai syarat perlu sekaligus cukup (untuk D_i = T_i); arti fisis U &gt; 1 (overload pasti); dampak overhead C_sw.</p>
  <h4>Definisi &amp; notasi</h4><p>U = sum_{i=1}^n (C_i / T_i) &lt;= 1 (bila D_i = T_i tanpa blocking). Sumber: Liu &amp; Layland (1973).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) pastikan semua tugas memiliki D_i = T_i dan bebas blocking; (2) hitung U = sum(C_{i,eff} / T_i) termasuk overhead context switch; (3) jika U &lt;= 1,0, DIJAMIN tidak ada deadline terlewat; (4) jika U &gt; 1,0, tidak ada algoritma apa pun di prosesor tunggal yang mampu menyelamatkan jadwal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada pasangan task (C=2, T=5) dan (C=4, T=7), utilisasi total U = 2/5 + 4/7 = 0,400 + 0,571 = 0,971 &lt;= 1,000. Di bawah RMS, pasangan ini perlu diuji RTA (dan ternyata gagal karena 2+4+2 = 8 &gt; 7!), sedangkan di bawah EDF dijamin 100% lolos! Latihan: hitung U maksimum jika ditambahkan task ke-3 dengan T_3 = 20 ms.</p>
  <h4>Batas Cakupan</h4><p>Berlaku ketat untuk D_i = T_i; untuk D_i &lt; T_i diperlukan uji Processor Demand Criterion (Buttazzo).</p>
  <h4>Keterkaitan</h4><p>Memperlihatkan keunggulan utilisasi teoretis EDF atas RMS. Sumber: Liu &amp; Layland (1973).</p>
  <h4>Kesalahan umum</h4><p>Memakai syarat sederhana U &lt;= 1 pada himpunan task yang memiliki deadline ketat D_i &lt; T_i.</p>
  </details>
  <details>
  <summary><h3>C. Perilaku Saat Overload: Efek Domino EDF vs Prediktabilitas RMS</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis risiko kegagalan berantai pada EDF ketika beban CPU melampaui 100%.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa banyak sistem keselamatan kritis tetap memilih RMS meski utilisasi lebih rendah.</p>
  <h4>Poin bahasan</h4><p>Domino effect pada EDF (seluruh task ikut melewatkan deadline satu per satu); degradasi terarah pada RMS (hanya prioritas terendah yang gagal); kebutuhan admission control.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada overload (U &gt; 1), EDF memilih job dengan deadline terdekat yang mungkin sudah mustahil diselamatkan sehingga membuang waktu job berikutnya. Sumber: Buttazzo (2011), Bab 4.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah mitigasi: (1) jika memilih EDF, wajib sediakan margin cadangan utilisasi minimal 15–20% (U &lt;= 0,80–0,85); (2) batasi laju kejadian sporadik dengan perangkat keras atau filter; (3) bila overload tak terhindarkan, gunakan prioritas tetap RMS agar tugas keselamatan tertinggi terlindungi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ketika beban mendadak melonjak ke 110% akibat badai sensor eksternal, pada RMS kendali motor (prioritas 1) tetap berjalan sempurna tepat waktu dan hanya telemetri layar (prioritas rendah) yang macet. Pada EDF murni, telemetri dan kendali motor bisa gagal bergantian secara acak. Latihan: mengapa margin cadangan utilisasi tetap wajib pada sistem EDF?</p>
  <h4>Batas Cakupan</h4><p>Analisis perilaku overload konseptual; tidak membahas algoritma Total Bandwidth Server secara rinci.</p>
  <h4>Keterkaitan</h4><p>Melengkapi perbandingan static vs dynamic pada Subbab 9D dengan bukti perilaku nyata. Sumber: Buttazzo (2011), Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Mengoperasikan sistem EDF pada utilisasi 99,8% tanpa memperhitungkan lonjakan tak terduga WCET atau suhu.</p>
  </details>
  <details>
  <summary><h3>D. Overhead Implementasi EDF pada Mikrokontroler Sumber Daya Terbatas</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kebutuhan memori, waktu pencarian job, dan dukungan perangkat keras NVIC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menimbang biaya kode EDF (timer dinamis, queue terurut deadline) dibandingkan kesederhanaan RMS.</p>
  <h4>Poin bahasan</h4><p>NVIC ARM Cortex-M mendukung prioritas tetap langsung di perangkat keras; kebutuhan struktur min-heap atau sorted list untuk EDF; biaya perbandingan timestamp dan rollover counter.</p>
  <h4>Definisi &amp; notasi</h4><p>Kompleksitas penjadwalan EDF umumnya O(log n) atau O(n) saat rilis job vs O(1) bitmask untuk fixed-priority. Sumber: Buttazzo (2011), Bab 4.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) evaluasi jumlah task n dan ketersediaan RAM/Flash; (2) perhatikan apakah seluruh kebutuhan utilisasi berada di bawah 75–80%; (3) bila iya, manfaatkan kesederhanaan RMS/NVIC terlebih dahulu sebelum beralih ke EDF.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada mikrokontroler 8-bit atau Cortex-M0 kecil dengan 4 task dan U = 0,68, RMS memerlukan hampir nol kode penjadwal ekstra karena NVIC langsung mengatur preemption. Mengimplementasikan EDF penuh justru menambah overhead dan risiko bug rollover deadline absolut. Latihan: sebutkan 2 masalah implementasi EDF yang tidak muncul pada RMS.</p>
  <h4>Batas Cakupan</h4><p>Pertimbangan praktis firmware; tidak membandingkan pustaka RTOS komersial.</p>
  <h4>Keterkaitan</h4><p>Memberikan kriteria keputusan objektif pada Subbab 13E. Sumber: Buttazzo (2011), Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menganggap overhead penjadwal EDF bernilai nol seperti asumsi pada teorema dasar Liu–Layland.</p>
  </details>
  <details>
  <summary><h3>E. Matriks Perbandingan Akhir: TTC vs RMS vs EDF</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan ketiga paradigma penjadwalan utama dalam satu tabel keputusan rekayasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih paradigma penjadwalan paling sesuai untuk sebuah spesifikasi produk tertanam.</p>
  <h4>Poin bahasan</h4><p>Perbandingan pada dimensi: utilisasi maksimum, determinisme overload, kebutuhan RAM/stack, kompleksitas kode, dan kemudahan verifikasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Tiga kelas utama: Time-Triggered Cooperative (TTC), Rate-Monotonic (RMS), Earliest Deadline First (EDF). Sumber: Buttazzo (2011), Bab 4; Liu &amp; Layland (1973).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) gunakan TTC bila U rendah, periode harmonis, dan semua task pendek/terpecah; (2) gunakan RMS (atau DM) untuk mayoritas sistem hard real-time preemptive industri; (3) gunakan EDF hanya bila utilisasi tinggi &gt; 80% tak terhindarkan dan sumber daya memadai plus proteksi overload.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pengontrol blender cerdas -&gt; TTC; pengendali servo 6-sumbu industri -&gt; RMS (didukung NVIC); sistem komputasi radar multifungsi berbeban dinamis ketat -&gt; EDF dengan kontrol admisi. Latihan: pilih paradigma untuk pengendali drone quadcopter berkecepatan 400 Hz dengan U = 0,65.</p>
  <h4>Batas Cakupan</h4><p>Ringkasan keputusan arsitektur; tidak memasukkan penjadwalan multi-core global.</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan algoritma penjadwalan dan mengantar ke uji matematis eksak RTA pada Bab 14. Sumber: Buttazzo (2011), Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Memilih algoritma paling rumit secara default padahal sistem sudah lolos sempurna di atas TTC atau RMS sederhana.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Analisis Schedulability Eksak: Response Time Analysis (RTA)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengajarkan metode iterasi titik tetap Joseph &amp; Pandya (1986) untuk menghitung waktu respons terburuk eksak R_i pada setiap task prioritas tetap.</p>
  <details>
  <summary><h3>A. Persamaan Iterasi Titik Tetap Response Time Analysis (RTA)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan dan menyelesaikan persamaan rekursif waktu respons untuk sistem prioritas tetap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung secara tepat waktu respons terburuk R_i dari himpunan task yang memiliki prioritas tetap.</p>
  <h4>Poin bahasan</h4><p>Persamaan R_i^(k+1) = C_i + sum_{j ∈ hp(i)} ceil(R_i^(k) / T_j) * C_j; inisialisasi R_i^(0) = C_i; syarat konvergensi dan berhenti gagal.</p>
  <h4>Definisi &amp; notasi</h4><p>hp(i) adalah himpunan seluruh task yang berprioritas lebih tinggi daripada task i; fungsi ceil(x) membulatkan ke bilangan bulat atas. Sumber: Joseph &amp; Pandya (1986).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) tetapkan R_i^(0) = C_i (atau dengan blocking C_i + B_i); (2) hitung R_i^(k+1) = C_i + sum_{j ∈ hp(i)} ceil(R_i^(k) / T_j) * C_j; (3) jika R_i^(k+1) == R_i^(k), berhenti dan nyatakan konvergen (LOLOS jika R_i &lt;= D_i); (4) jika R_i^(k+1) &gt; D_i, berhenti dan nyatakan GAGAL.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dua task RMS: Task 1 (C_1=2, T_1=5, D_1=5) dan Task 2 (C_2=4, T_2=7, D_2=7). Task 1: R_1 = 2 &lt;= 5 (LOLOS). Task 2: R_2^(0) = 4; R_2^(1) = 4 + ceil(4/5)*2 = 6; R_2^(2) = 4 + ceil(6/5)*2 = 4 + 4 = 8 &gt; D_2 = 7 (GAGAL!). Hasil ini membuktikan secara eksak RMS tidak layak pada pasangan ini. Latihan: ubah C_2 menjadi 3 dan hitung ulang R_2.</p>
  <h4>Batas Cakupan</h4><p>Analisis eksak untuk prioritas tetap (RMS atau DM) pada prosesor tunggal; tidak berlaku untuk EDF.</p>
  <h4>Keterkaitan</h4><p>Menjawab kasus abu-abu saat U_LL &lt; U &lt;= 1,0 yang tidak terjawab di Subbab 12C. Sumber: Joseph &amp; Pandya (1986).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan pembulatan bawah `floor()` alih-alih `ceil()` sehingga meremehkan jumlah preemption yang menimpa task i.</p>
  </details>
  <details>
  <summary><h3>B. Memasukkan Waktu Blocking B_i dan Jitter Rilis J_j ke dalam RTA</h3></summary>
  <p><strong>Catatan:</strong> Memperluas rumus RTA dasar agar mencerminkan penundaan akibat critical section dan jitter kedatangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menulis dan menghitung persamaan RTA diperluas dengan suku blocking B_i dan release jitter J_j.</p>
  <h4>Poin bahasan</h4><p>Persamaan R_i^(k+1) = C_i + B_i + sum_{j ∈ hp(i)} ceil((R_i^(k) + J_j) / T_j) * C_j; definisi B_i = max durasi critical section task lebih rendah yang memblokir i.</p>
  <h4>Definisi &amp; notasi</h4><p>B_i waktu blocking terburuk yang menimpa task i (µs); J_j release jitter maksimum task j berprioritas lebih tinggi (µs). Sumber: Buttazzo (2011), Bab 4; Joseph &amp; Pandya (1986).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) masukkan B_i sebagai tambahan konstan di awal; (2) tambahkan J_j di dalam pembilang `ceil((R_i + J_j) / T_j)` untuk memodelkan efek rilis berhimpitan; (3) di akhir, tambahkan J_i sendiri: total respons end-to-end = R_i + J_i &lt;= D_i.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Task 1 (C_1=2, T_1=10, J_1=1) dan Task 2 (C_2=4, T_2=20, D_2=20, B_2=1). Iterasi Task 2: R_2^(0) = 4 + 1 = 5; R_2^(1) = 5 + ceil((5+1)/10)*2 = 7; R_2^(2) = 5 + ceil((7+1)/10)*2 = 7 (konvergen, 7 &lt;= 20 LOLOS). Latihan: bagaimana jika J_1 naik menjadi 6 ms?</p>
  <h4>Batas Cakupan</h4><p>Persamaan ekstensi RTA standar industri; tidak mencakup analisis cache-related preemption delay (CRPD).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ukuran t_mask (Bab 4 &amp; 6) langsung ke dampak kelayakan deadline sistem. Sumber: Buttazzo (2011), Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Lupa menambahkan jitter rilis J_i sendiri di akhir saat membandingkan terhadap deadline D_i.</p>
  </details>
  <details>
  <summary><h3>C. Uji RTA untuk Deadline Lebih Ketat dari Periode (D_i &lt; T_i)</h3></summary>
  <p><strong>Catatan:</strong> Memecahkan sistem real-time yang menuntut respons cepat meski kejadian muncul jarang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan mengapa aturan Deadline-Monotonic (DM) menggantikan RMS ketika D_i &lt; T_i.</p>
  <h4>Poin bahasan</h4><p>Aturan prioritas Deadline-Monotonic (deadline relatif terpendek = prioritas tertinggi); perbedaan hasil RMS vs DM saat D_i ≠ T_i; tetap memakai rumus RTA yang sama.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada DM, P_i &gt; P_j jika D_i &lt; D_j. Ketika D_i = T_i, DM identik dengan RMS. Sumber: Buttazzo (2011), Bab 4.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) urutkan task berdasarkan D_i terkecil; (2) tetapkan prioritas sesuai urutan DM; (3) jalankan iterasi RTA persis sama seperti Subbab 14A dan bandingkan R_i terhadap D_i (bukan T_i).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sensor darurat muncul minimal tiap T_1 = 50 ms namun wajib ditangani dalam D_1 = 2 ms (C_1 = 1 ms), sementara loop kendali berjalan tiap T_2 = 10 ms dengan D_2 = 10 ms (C_2 = 4 ms). Di bawah RMS, Task 2 diberi prioritas lebih tinggi sehingga R_1 = 5 ms &gt; 2 ms (GAGAL). Di bawah DM, Task 1 diberi prioritas tertinggi sehingga R_1 = 1 ms &lt;= 2 ms dan R_2 = 5 ms &lt;= 10 ms (LOLOS!). Latihan: sebutkan syarat ketika RMS tetap optimal.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada D_i &lt;= T_i; kasus D_i &gt; T_i membutuhkan busy-period analysis lanjutan.</p>
  <h4>Keterkaitan</h4><p>Menangani kasus umum sinyal alarm sporadik di mikrokontroler industri. Sumber: Buttazzo (2011), Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menetapkan prioritas sensor darurat berdasarkan periode T_1 yang panjang sehingga kalah dari tugas non-kritis berperiode sedang.</p>
  </details>
  <details>
  <summary><h3>D. Mengidentifikasi Batas Margin Kegagalan (Sensitivity Analysis)</h3></summary>
  <p><strong>Catatan:</strong> Mengetahui seberapa besar tambahan waktu C_i atau penurunan frekuensi CPU yang masih aman ditoleransi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung slack respons dan rasio skala kritis agar desain memiliki ruang tumbuh di masa depan.</p>
  <h4>Poin bahasan</h4><p>Slack absolut S_i = D_i - R_i; identifikasi task paling dekat dengan batas gagal (bottleneck); simulasi penambahan fitur baru.</p>
  <h4>Definisi &amp; notasi</h4><p>Task kritis adalah task dengan rasio margin R_i / D_i paling mendekati 1,0 (100%). Sumber: Joseph &amp; Pandya (1986).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) hitung R_i / D_i untuk seluruh task setelah RTA selesai; (2) tandai task dengan R_i / D_i &gt; 0,80 sebagai zona waspada; (3) uji apakah penambahan fitur baru sebesar delta_C masih menjaga seluruh R_i &lt;= D_i.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah sistem lolos RTA dengan Task 1 (R_1/D_1 = 0,25), Task 2 (0,60), dan Task 3 (0,94). Artinya sistem sangat sensitif di Task 3; sedikit saja peningkatan WCET atau gangguan baru dapat mendorong Task 3 melewati 1,00. Latihan: sebutkan 2 tindakan desain saat Task 3 mencapai 0,94.</p>
  <h4>Batas Cakupan</h4><p>Analisis sensitivitas praktis manual; tidak membahas optimasi parametrik otomatis penuh.</p>
  <h4>Keterkaitan</h4><p>Melengkapi verifikasi biner (LULUS/GAGAL) menjadi wawasan rekayasa siap produksi. Sumber: Joseph &amp; Pandya (1986).</p>
  <h4>Kesalahan umum</h4><p>Menganggap sistem yang lolos dengan R_3 = 99,9 ms untuk D_3 = 100 ms sudah aman untuk pembaruan firmware berikutnya.</p>
  </details>
  <details>
  <summary><h3>E. Contoh Skrip/Pseudocode Verifikasi RTA Otomatis</h3></summary>
  <p><strong>Catatan:</strong> Mengubah rumus rekursif RTA menjadi alat periksa berulang yang cepat dan bebas salah hitung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menulis logika iterasi RTA dalam kurang dari 20 baris kode Python/C untuk memeriksa seluruh task sekaligus.</p>
  <h4>Poin bahasan</h4><p>Pseudocode iterasi `while True` dengan pengaman `R_next &gt; D_i` dan deteksi konvergensi `R_next == R`; integrasi sebagai unit test CI.</p>
  <h4>Definisi &amp; notasi</h4><p>Kompleksitas satu panggilan RTA bergantung pada jumlah iterasi konvergensi hingga R &lt;= D. Sumber: Joseph &amp; Pandya (1986).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) simpan daftar tuple `(nama, C, T, D, B, J)` urut prioritas; (2) looping untuk tiap indeks i dari 0 sampai n-1; (3) hitung `R_next = C_i + B_i + sum(ceil((R + J_j)/T_j)*C_j)`; (4) keluarkan tabel `(nama, R, D, slack, status)`.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengotomatisasi RTA pada repositori firmware memungkinkan setiap perubahan kode yang menaikkan HWM/WCET langsung memicu peringatan jika membuat salah satu task melanggar deadline. Latihan: mengapa penting memastikan bahwa `T_j &gt; 0` sebelum membagi di dalam loop `ceil`?</p>
  <h4>Batas Cakupan</h4><p>Implementasi skrip analisis dasar; bukan verifikator model-checking formal.</p>
  <h4>Keterkaitan</h4><p>Menutup bab RTA dan menjadi alat hitung utama studi kasus Bab 17. Sumber: Joseph &amp; Pandya (1986).</p>
  <h4>Kesalahan umum</h4><p>Menghitung iterasi RTA secara manual di kertas untuk sistem 8 task sehingga rawan salah pembulatan ceil.</p>
  </details>
  <details>
  <summary><h3>F. Memperbaiki Jadwal yang Gagal RTA Melalui Tiga Tuas Desain</h3></summary>
  <p><strong>Catatan:</strong> Memberikan tindakan korektif terurut ketika satu atau lebih task menghasilkan R_i &gt; D_i.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang perbaikan kuantitatif agar jadwal yang gagal RTA kembali memenuhi seluruh deadline.</p>
  <h4>Poin bahasan</h4><p>Tiga tuas perbaikan: (1) menurunkan C_i melalui optimasi kode/DMA; (2) melonggarkan periode T_i task non-kritis; (3) memangkas blocking B_i.</p>
  <h4>Definisi &amp; notasi</h4><p>Defisit waktu delta_D = R_i - D_i (&gt; 0 menandakan kegagalan deadline). Sumber: Joseph &amp; Pandya (1986); Buttazzo (2011), Bab 4.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) kenali task j penyumbang terbesar dalam sum ceil(R_i/T_j)*C_j; (2) turunkan C_j atau naikkan T_j; (3) hitung ulang RTA dari task teratas hingga bawah sampai seluruh delta_D &lt;= 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada Subbab 14A, Task 1 (C_1=2, T_1=5) dan Task 2 (C_2=4, T_2=7) gagal dengan R_2 = 8 &gt; D_2 = 7 (defisit 1). Menurunkan C_2 dari 4 menjadi 3 membuat R_2^(0)=3, R_2^(1)=3+ceil(3/5)*2=5, R_2^(2)=5 &lt;= 7 (LOLOS dengan slack 2!). Latihan: bagaimana bila C_1 yang diturunkan dari 2 menjadi 1,5?</p>
  <h4>Batas Cakupan</h4><p>Optimasi parameter tugas sistem prioritas tetap; bukan desain ulang perangkat keras multi-core.</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung hasil gagal RTA Subbab 14A menjadi rencana perbaikan nyata. Sumber: Joseph &amp; Pandya (1986).</p>
  <h4>Kesalahan umum</h4><p>Langsung menaikkan frekuensi clock CPU tanpa memeriksa task mana yang paling dominan menghabiskan margin waktu.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Integrasi Analisis ISR dan Task pada Sistem Campuran</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyatukan beban interupsi perangkat keras (yang selalu berprioritas lebih tinggi dari task) ke dalam analisis schedulability terpadu.</p>
  <details>
  <summary><h3>A. Memodelkan ISR sebagai Task Berprioritas Tertinggi</h3></summary>
  <p><strong>Catatan:</strong> Menghindari titik buta umum di mana analis hanya menghitung task aplikasi dan melupakan beban CPU milik ISR.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memasukkan seluruh ISR periodik dan sporadik ke dalam himpunan `hp(i)` saat menjalankan RTA.</p>
  <h4>Poin bahasan</h4><p>Perbedaan ruang prioritas ISR (perangkat keras NVIC) vs prioritas task aplikasi; konversi frekuensi maksimum kejadian menjadi periode minimum T_isr.</p>
  <h4>Definisi &amp; notasi</h4><p>U_total = sum(U_isr) + sum(U_task); setiap ISR murni selalu berada di atas seluruh task dalam himpunan hp(i). Sumber: Buttazzo (2011), Bab 4.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) masukkan seluruh ISR ke baris teratas tabel RTA dengan prioritas di atas semua task; (2) pastikan C_isr mencakup overhead masuk-keluar (C_ov); (3) jalankan RTA berurutan mulai dari ISR tertinggi hingga task terendah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tiga task aplikasi terlihat hanya memakai U = 0,60 (aman), namun terdapat 2 ISR (encoder 20 kHz, C=10 µs -&gt; U=0,20; ADC 10 kHz, C=12 µs -&gt; U=0,12). Total utilisasi sebenarnya adalah 0,60 + 0,32 = 0,92! Mengabaikan ISR membuat desain meleset 32%. Latihan: hitung sisa anggaran utilisasi untuk task aplikasi bila ISR sudah menyedot 45% CPU.</p>
  <h4>Batas Cakupan</h4><p>Model beban campuran bare-metal/RTOS; tidak membahas arsitektur hypervisor.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 4–7 (ISR) dengan Bab 12–14 (penjadwalan task). Sumber: Buttazzo (2011), Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menganalisis schedulability task RTOS secara terpisah seolah-olah CPU 100% milik task tanpa gangguan ISR.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung Pengurangan Kapasitas akibat ISR Sporadik Berbobot</h3></summary>
  <p><strong>Catatan:</strong> Menentukan batas laju minimum MIT (Minimum Inter-arrival Time) yang aman untuk menjaga stabilitas task di bawahnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan persamaan batas frekuensi maksimum kejadian eksternal agar task kritis tetap memenuhi deadline.</p>
  <h4>Poin bahasan</h4><p>Konsep worst-case inter-arrival; proteksi perangkat keras terhadap lonjakan laju; perbandingan dampak ISR periodik konstan vs bursty.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk satu ISR sporadik dengan beban C_isr dan periode minimum MIT, utilisasi maksimumnya U_isr = C_isr / MIT. Sumber: Buttazzo (2011), Bab 4.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) tentukan sisa waktu bebas di dalam deadline task kritis; (2) hitung berapa kali maksimum ISR sporadik boleh menyela tanpa menggagalkan task tersebut; (3) batasi laju fisik atau tambahkan lockout timer jika lingkungan berisiko memicu burst lebih cepat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: task kendali (T=1 ms, D=1 ms, C=0,6 ms) memiliki sisa waktu 0,4 ms. Satu ISR komunikasi berdurasi 50 µs maksimal hanya boleh menyela 8 kali dalam 1 ms (f_max = 8 kHz); di atas laju itu, task kendali pasti gagal deadline. Latihan: hitung batas laju aman bila sisa waktu 0,3 ms dan C_isr = 60 µs.</p>
  <h4>Batas Cakupan</h4><p>Analisis laju kejadian sederhana; tidak memakai model leaky bucket / sporadic server penuh.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pencegahan interrupt storm Subbab 2D dengan kriteria deadline aplikasi. Sumber: Buttazzo (2011), Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rata-rata frekuensi tahunan kejadian sporadik alih-alih jarak kedatangan terpendek (MIT).</p>
  </details>
  <details>
  <summary><h3>C. Pemetaan Prioritas End-to-End: Dari Pin Input hingga Aktuator</h3></summary>
  <p><strong>Catatan:</strong> Merancang satu tangga prioritas menyeluruh yang konsisten antara level ISR perangkat keras dan level task.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghindari terbaliknya prioritas antara bagian top-half (ISR) dan bottom-half (task) suatu jalur kendali.</p>
  <h4>Poin bahasan</h4><p>Kasus buruk: ISR lambat komunikasi memotong task kendali cepat; solusi membatasi masking ISR kritis dan menyelaraskan urutan kepentingan fungsional.</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip konsistensi prioritas: ISR dari kejadian tidak penting tidak boleh memiliki durasi yang mengalahkan deadline task penting. Sumber: Yiu (2013), Bab 7.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) buat daftar semua rantai input -&gt; proses -&gt; output; (2) urutkan rantai berdasarkan deadline end-to-end terkecil; (3) pangkas durasi seluruh ISR non-kritis agar interferensi terhadap task paling kritis tetap kecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: meski jalur tombol panel memiliki prioritas task terendah, bila ISR-nya dirancang buruk sepanjang 500 µs, ia tetap mengalahkan seluruh task kendali motor 200 µs karena ISR berjalan di level perangkat keras lebih tinggi dari task. Solusinya: kecilkan ISR tombol menjadi &lt;= 2 µs (hanya set flag). Latihan: sebutkan dampak memindahkan logika dari ISR ke task terhadap prioritas.</p>
  <h4>Batas Cakupan</h4><p>Prinsip pemetaan arsitektur tingkat sistem; bukan konfigurasi API OS spesifik.</p>
  <h4>Keterkaitan</h4><p>Menjaga koherensi antara Bab 3D (NVIC) dan Bab 14C (DM). Sumber: Yiu (2013), Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan suatu jalur aman hanya karena task-nya diberi prioritas rendah padahal ISR pasangannya masih sangat berat.</p>
  </details>
  <details>
  <summary><h3>D. Menghitung Waktu Respons End-to-End (R_e2e = L_isr + R_task)</h3></summary>
  <p><strong>Catatan:</strong> Menjumlahkan keterlambatan dari perubahan pin eksternal hingga sinyal aktuator keluar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung waktu respons penuh gabungan latensi ISR, penjadwalan task, dan eksekusi.</p>
  <h4>Poin bahasan</h4><p>R_e2e = L_enter_isr + C_isr + J_release + R_task + t_act; pemeriksaan margin terhadap batas fisika aktuator.</p>
  <h4>Definisi &amp; notasi</h4><p>Deadline end-to-end D_e2e adalah batas waktu maksimum sejak peristiwa fisik masuk hingga respons fisik keluar. Sumber: Buttazzo (2011), Bab 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) jumlahkan waktu masuk ISR (L_enter_isr), durasi ISR (C_isr), jitter rilis ke task, dan waktu respons RTA task (R_task); (2) pastikan totalnya &lt;= D_e2e.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah sistem rem darurat mensyaratkan D_e2e &lt;= 2.000 µs. Jika L_enter = 5 µs, C_isr = 10 µs, dan R_task = 1.420 µs, maka R_e2e = 1.435 µs &lt;= 2.000 µs (margin aman 565 µs = 28,25%). Latihan: hitung ulang R_e2e bila R_task naik menjadi 1.990 µs.</p>
  <h4>Batas Cakupan</h4><p>Model rantai sekuensial linier dua tahap (ISR -&gt; Task).</p>
  <h4>Keterkaitan</h4><p>Menutup kembali lingkaran definisi deadline end-to-end yang dibuka pada Subbab 1A. Sumber: Buttazzo (2011), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Hanya memverifikasi R_task &lt;= D_task tanpa menambahkan latensi masuk ISR dan tunda pelepasan flag.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Verifikasi Sistem Campuran</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan daftar periksa final sebelum sistem campuran diuji stres di laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi lima syarat: daftar ISR lengkap, C_isr termasuk overhead, tidak ada blocking panjang, RTA seluruh level lolos, dan R_e2e &lt;= D_e2e.</p>
  <h4>Poin bahasan</h4><p>Checklist 5 poin verifikasi terpadu ISR+Task; keterlacakan data antar dokumen desain dan hasil ukur osiloskop.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap nilai C_i, T_i, D_i pada tabel RTA harus memiliki sumber bukti (datasheet atau log ukur). Sumber: Buttazzo (2011), Bab 4.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: tinjau kelima poin satu per satu bersama rekan tim sebelum membekukan konfigurasi prioritas dan timer pada firmware rilis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pemeriksaan checklist menemukan satu ISR watchdog eksternal lupa dimasukkan ke tabel RTA; penambahan ISR tersebut menggeser utilisasi total sebesar +1,2% dan tetap lolos verifikasi. Latihan: sebutkan dampak jika salah satu baris ISR pada checklist tidak memiliki batas MIT tertulis.</p>
  <h4>Batas Cakupan</h4><p>Alat kendali mutu rekayasa sistem tertanam.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan pembaca masuk ke Bab 16 (Mitigasi Keterlambatan) dan Bab 17 (Studi Kasus Penuh). Sumber: Buttazzo (2011), Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menyimpan asumsi periode dan WCET hanya di ingatan pengembang tanpa terdokumentasi di tabel verifikasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Sumber Keterlambatan Umum dan Teknik Mitigasinya</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum pola kegagalan waktu nyata paling sering terjadi di proyek industri beserta langkah perbaikan konkret yang terukur.</p>
  <details>
  <summary><h3>A. Mengurangi Blocking Time akibat Critical Section Terlalu Panjang</h3></summary>
  <p><strong>Catatan:</strong> Memangkas durasi penutupan interupsi agar tidak menghambat ISR prioritas tertinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memecah critical section panjang menjadi pola salin-lokal lalu proses di luar lock.</p>
  <h4>Poin bahasan</h4><p>Dampak t_mask terhadap semua IRQ; penggantian PRIMASK dengan BASEPRI; pemakaian ring buffer lock-free SPSC.</p>
  <h4>Definisi &amp; notasi</h4><p>Target rekayasa umum: jaga durasi critical section t_cs &lt; 2–5 µs pada sistem kontrol cepat. Sumber: Yiu (2013), Bab 7.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) audit seluruh blok `__disable_irq()` di kode; (2) ukur durasi tiap blok dengan DWT CYCCNT; (3) keluarkan seluruh komputasi, format teks, atau pemanggilan fungsi lambat ke luar blok.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah modul logging mematikan PRIMASK selama 180 µs saat menyalin string panjang ke Flash. Dengan memakai double-buffering dan hanya menukar pointer di dalam BASEPRI (0,2 µs), blocking time turun 900 kali lipat! Latihan: kapan BASEPRI gagal melindungi sebuah variabel?</p>
  <h4>Batas Cakupan</h4><p>Mitigasi sisi perangkat lunak bare-metal; mutex priority inheritance adalah materi Buku 64.</p>
  <h4>Keterkaitan</h4><p>Langsung menekan komponen t_mask pada rumus Subbab 4A dan B_i pada Subbab 14B. Sumber: Yiu (2013), Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menyalin ratusan byte buffer di dalam blok disable-interrupt padahal cukup menukar pointer buffer.</p>
  </details>
  <details>
  <summary><h3>B. Mengatasi Beban Komunikasi Serial dengan FIFO dan DMA</h3></summary>
  <p><strong>Catatan:</strong> Menghilangkan interupsi berfrekuensi tinggi per-byte pada antarmuka komunikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memanfaatkan hardware FIFO dan DMA untuk menurunkan laju interupsi komunikasi hingga puluhan kali lipat.</p>
  <h4>Poin bahasan</h4><p>Beban interupsi UART 921.600 bps (~92.160 IRQ/s); penggunaan FIFO 16-byte atau DMA circular + IDLE line interrupt.</p>
  <h4>Definisi &amp; notasi</h4><p>IDLE line interrupt hanya memicu CPU satu kali ketika aliran byte berhenti sejenak, bukan pada setiap byte masuk. Sumber: Yiu (2013), Bab 8.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) aktifkan RX DMA menuju ring buffer berukuran memadai; (2) aktifkan interupsi IDLE line (atau HT/TC); (3) baca sekaligus seluruh paket data baru di bottom-half main loop.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada UART 921.600 bps, mode per-byte menghasilkan ~92.000 IRQ/detik. Dengan DMA + IDLE line untuk paket 64 byte, jumlah interupsi anjlok menjadi ~1.440 IRQ/detik — turun 64 kali lipat. Latihan: berapa penghematan IRQ pada baud rate 115.200 bps dengan paket rata-rata 32 byte?</p>
  <h4>Batas Cakupan</h4><p>Strategi pengurangan overhead komunikasi; protokol framing UART/SPI/I2C sendiri dibahas di Buku 62.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan ulang teknik Subbab 7D khusus pada sumber keterlambatan komunikasi. Sumber: Yiu (2013), Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan baud rate komunikasi ke 1 Mbps untuk mempercepat transmisi tanpa mengaktifkan FIFO atau DMA.</p>
  </details>
  <details>
  <summary><h3>C. Mengganti Blocking Wait dan Busy-Loop dengan Timer/Interrupt</h3></summary>
  <p><strong>Catatan:</strong> Membersihkan seluruh pemanggilan delay tunggu yang menyia-nyiakan siklus CPU.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengubah fungsi `delay_ms()` menjadi mekanisme state machine berbasis timestamp non-blocking.</p>
  <h4>Poin bahasan</h4><p>Pola perbandingan `if ((now - last) &gt;= interval)` yang aman terhadap unsigned rollover; perbedaan waktu tidur CPU vs busy-wait.</p>
  <h4>Definisi &amp; notasi</h4><p>Ekspresi `(uint32_t)(now - last) &gt;= interval` selalu tepat bahkan saat counter 32-bit meluap dari 0xFFFFFFFF kembali ke 0. Sumber: Buttazzo (2011), Bab 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) cari seluruh `delay_ms`, `HAL_Delay`, dan `while(!flag)` di kode utama; (2) ganti dengan state machine non-blocking atau flag yang diset oleh interupsi; (3) tambahkan timeout pada setiap loop tunggu perangkat keras yang wajib ada.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengganti `HAL_Delay(50)` pada siklus pembacaan sensor suhu dengan pengecekan `(uint32_t)(now - t_prev) &gt;= 50` mengembalikan 50 ms penuh waktu CPU bagi tugas kendali lain. Latihan: mengapa perbandingan `if (now &gt;= last + interval)` rusak saat counter mengalami rollover?</p>
  <h4>Batas Cakupan</h4><p>Pola higienitas kode firmware real-time.</p>
  <h4>Keterkaitan</h4><p>Menghilangkan penyebab utama tingginya latensi super-loop Bab 2A dan blocking Bab 8C. Sumber: Buttazzo (2011), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Menulis `if (now &gt; target)` pada counter 32-bit yang memicu kegagalan satu kali setiap 49,7 hari (untuk tick 1 ms).</p>
  </details>
  <details>
  <summary><h3>D. Optimasi Komputasi Berat: Fixed-Point, Lookup Table, dan FPU</h3></summary>
  <p><strong>Catatan:</strong> Memangkas WCET fungsi matematis agar utilisasi kembali aman di bawah batas schedulability.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menimbang trade-off kecepatan vs presisi antara lookup table (LUT), fixed-point, dan hardware FPU.</p>
  <h4>Poin bahasan</h4><p>Masalah soft-float (emulasi perangkat lunak) yang 10–50x lebih lambat dari hardware FPU; contoh LUT sinus 256 titik; presisi fixed-point Q15.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada ARM Cortex-M4F, perkalian float 32-bit hardware selesai dalam 1–3 siklus, sedangkan double-precision lunak dapat memakan &gt;50 siklus. Sumber: Yiu (2013), Bab 21.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) identifikasi fungsi ber-WCET terbesar di tabel RTA; (2) periksa apakah fungsi memakai `double` tak disengaja (misal lupa akhiran `f` pada konstanta `3.14f`); (3) ganti dengan `float` hardware, fixed-point, atau LUT terinterpolasi; (4) ukur ulang WCET.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: di Cortex-M4F, menulis `y = x * 3.14159;` memaksa kompiler menaikkan `x` ke `double` dan memanggil emulasi perangkat lunak lambat. Mengubahnya menjadi `y = x * 3.14159f;` langsung memangkas durasi hingga belasan kali lipat. Latihan: mengapa lupa huruf `f` sering luput dalam tinjauan kode biasa?</p>
  <h4>Batas Cakupan</h4><p>Tips praktis pemangkasan C_i; tidak menurunkan algoritma DSP mendalam.</p>
  <h4>Keterkaitan</h4><p>Menjadi cara langsung memperbaiki kegagalan uji RTA Subbab 14A tanpa mengganti perangkat keras. Sumber: Yiu (2013), Bab 21.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan fungsi standar `sin()`/`pow()` double-precision di dalam loop kendali cepat pada prosesor tanpa FPU.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Diagnosa Cepat Saat Sistem Melewatkan Deadline</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan pohon diagnosa terstruktur ketika terjadi overrun atau jitter tinggi di laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menelusuri akar masalah keterlambatan secara sistematis dalam urutan probabilitas tertinggi.</p>
  <h4>Poin bahasan</h4><p>Pohon diagnosa 5 langkah: (1) cek overrun/interrupt storm -&gt; (2) cek blocking/delay -&gt; (3) cek prioritas terbalik -&gt; (4) cek WCET/float -&gt; (5) cek wait-state/cache.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap diagnosa wajib disertai bukti angka (DWT CYCCNT, osiloskop, atau counter error). Sumber: Buttazzo (2011), Bab 1; Wilhelm et al. (2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: jangan menebak dengan mengubah angka prioritas secara acak; ikuti pohon diagnosa dari langkah 1 hingga 5, rekam metrik sebelum dan sesudah perbaikan, lalu ulangi uji stres.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat motor sesekali tersentak setiap 2 detik, penelusuran langkah 2 mengungkap adanya blok `delay` di fungsi simpan EEPROM yang dipanggil periodik 0,5 Hz. Setelah dipecah menjadi state machine, sentakan hilang total. Latihan: sebutkan alat ukur paling tepat untuk langkah 1 vs langkah 4.</p>
  <h4>Batas Cakupan</h4><p>Metodologi debugging lapangan tingkat sistem.</p>
  <h4>Keterkaitan</h4><p>Menyambung semua teknik mitigasi Bab 16 sebagai panduan operasional untuk studi kasus Bab 17. Sumber: Buttazzo (2011), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan prioritas sebuah task yang bermasalah tanpa mencari tahu siapa yang sebenarnya menahan CPU.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Studi Kasus Lengkap: Sistem Kendali Motor dengan Tiga Deadline</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyatukan seluruh konsep Bab 1–16 pada satu studi kasus numerik utuh: merancang dan memverifikasi sistem kendali motor tertanam dari spesifikasi hingga lulus RTA.</p>
  <details>
  <summary><h3>A. Spesifikasi Beban, Peristiwa Fisik, dan Anggaran Deadline</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan seluruh daftar ISR dan task periodik beserta target waktu nyatanya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun lembar data lengkap 4 entitas waktu nyata (2 ISR + 2 task) dalam satuan mikrodetik yang konsisten.</p>
  <h4>Poin bahasan</h4><p>Spesifikasi: (1) ISR Proteksi Arus Lebih (sporadik/darurat); (2) ISR Kendali Arus FOC (periodik 20 kHz); (3) Task Kendali Kecepatan (periodik 1 kHz); (4) Task Telemetri/UI (periodik 50 ms).</p>
  <h4>Definisi &amp; notasi</h4><p>Data awal (dalam µs): E1 Proteksi (C=3, T=100, D=15); E2 FOC (C=18, T=50, D=50); E3 Kecepatan (C=180, T=1000, D=1000); E4 Telemetri (C=5000, T=50000, D=50000). Sumber: Buttazzo (2011), Bab 4.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) satukan seluruh satuan menjadi mikrodetik (µs); (2) hitung utilisasi masing-masing U_i = C_i / T_i; (3) periksa apakah U_total &lt;= 1,00; (4) catat bahwa E1 memiliki D_1 &lt; T_1 sehingga memerlukan prioritas Deadline-Monotonic (DM).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: perhitungan awal menghasilkan U_1 = 3/100 = 0,030 (3%), U_2 = 18/50 = 0,360 (36%), U_3 = 180/1000 = 0,180 (18%), dan U_4 = 5000/50000 = 0,100 (10%). Total utilisasi U = 0,670 (67%), menyisakan cadangan CPU sebesar 33%. Latihan: berapa persentase CPU yang dihabiskan khusus oleh kedua ISR (E1 + E2)?</p>
  <h4>Batas Cakupan</h4><p>Satu studi kasus kendali industri representatif; parameter spesifik disesuaikan pada hardware motor aktual.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan format tabel Subbab 10E dan pemodelan campuran Subbab 15A. Sumber: Buttazzo (2011), Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Lupa memasukkan overhead context switch atau waktu blocking critical section ke dalam model studi kasus.</p>
  </details>
  <details>
  <summary><h3>B. Penetapan Prioritas NVIC dan Perhitungan Batas Awal</h3></summary>
  <p><strong>Catatan:</strong> Mengurutkan prioritas keempat entitas menggunakan aturan Deadline-Monotonic (DM).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan prioritas sistem ke nilai numerik NVIC dan menghitung batas utilisasi Liu–Layland sebagai referensi cepat.</p>
  <h4>Poin bahasan</h4><p>Urutan deadline: D_1 (15 µs) &lt; D_2 (50 µs) &lt; D_3 (1.000 µs) &lt; D_4 (50.000 µs); pemetaan ke level preemption NVIC (0, 1, 2, 3); batas U_LL(4) = 0,7568.</p>
  <h4>Definisi &amp; notasi</h4><p>Urutan prioritas DM: P1 (NVIC 0, tertinggi) -&gt; P2 (NVIC 1) -&gt; P3 (NVIC 2) -&gt; P4 (NVIC 3, terendah). Sumber: Liu &amp; Layland (1973); Yiu (2013), Bab 7.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) tetapkan prioritas sesuai urutan D_i terkecil; (2) bandingkan U = 0,670 terhadap U_LL(4) = 0,7568; (3) karena D_1 &lt; T_1 (melanggar asumsi D=T pada uji Liu–Layland), tetap wajib menjalankan uji eksak RTA pada Subbab 17C.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: meskipun utilisasi total 67% tampak aman di bawah 75,68%, sifat D_1 = 15 µs &lt; T_1 = 100 µs membuat uji batas Liu–Layland saja tidak cukup secara formal — kita wajib membuktikan R_1 &lt;= 15 µs melalui RTA. Latihan: apa yang terjadi pada D_1 bila E1 diberi prioritas lebih rendah dari E2?</p>
  <h4>Batas Cakupan</h4><p>Penetapan prioritas tetap; tidak membahas algoritma EDF dinamis pada studi kasus ini.</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung aturan DM Subbab 14C dan NVIC Subbab 3D. Sumber: Yiu (2013), Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Langsung menyatakan studi kasus LULUS hanya berdasarkan angka utilisasi 67% tanpa memverifikasi R_1 &lt;= 15 µs.</p>
  </details>
  <details>
  <summary><h3>C. Uji Response Time Analysis (RTA) Eksak dengan Blocking</h3></summary>
  <p><strong>Catatan:</strong> Menghitung waktu respons terburuk eksak keempat entitas termasuk waktu blocking critical section B_i = 2 µs.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjalankan seluruh iterasi titik tetap RTA hingga konvergen dan membandingkan setiap R_i terhadap D_i.</p>
  <h4>Poin bahasan</h4><p>Asumsi blocking akibat critical section bersama B_1 = 2 µs (PRIMASK singkat), B_2 = 2 µs, B_3 = 2 µs, B_4 = 0 µs; evaluasi R_1, R_2, R_3, R_4.</p>
  <h4>Definisi &amp; notasi</h4><p>Semua angka dalam satuan mikrodetik (µs); persamaan R_i^(k+1) = C_i + B_i + sum_{j &lt; i} ceil(R_i^(k) / T_j) * C_j. Sumber: Joseph &amp; Pandya (1986).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: jalankan iterasi RTA berurutan dari E1 hingga E4. Catat setiap langkah iterasi hingga konvergen, lalu hitung slack S_i = D_i - R_i dan rasio R_i / D_i.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: E1: R_1 = 3 + 2 = 5 µs &lt;= 15 µs (S_1 = 10 µs, LOLOS). E2: R_2^(0) = 20, R_2^(1) = 20 + ceil(20/100)*3 = 23, R_2^(2) = 23 µs &lt;= 50 µs (LOLOS). E3: konvergen pada R_3 = 299 µs &lt;= 1.000 µs (S_3 = 701 µs, LOLOS). E4: konvergen pada R_4 = 11.744 µs &lt;= 50.000 µs (S_4 = 38.256 µs, LOLOS). Latihan: uji ulang E2 bila B_2 naik menjadi 30 µs akibat fungsi Flash blocking.</p>
  <h4>Batas Cakupan</h4><p>Verifikasi matematis statis satu inti prosesor; belum termasuk jitter rilis eksternal.</p>
  <h4>Keterkaitan</h4><p>Menjadi demonstrasi utuh persamaan RTA Bab 14 dan beban campuran Bab 15. Sumber: Joseph &amp; Pandya (1986).</p>
  <h4>Kesalahan umum</h4><p>Melupakan efek preemption berulang E2 terhadap E3 dan E4 selama eksekusi panjangnya.</p>
  </details>
  <details>
  <summary><h3>D. Analisis Anggaran Stack dan Verifikasi Desain Keseluruhan</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa kelayakan memori stack untuk keempat level preemption yang dapat bersarang serentak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung alokasi stack minimum aman menggunakan rumus Subbab 5B.</p>
  <h4>Poin bahasan</h4><p>Pemakaian lokal per level: E1 (16 B), E2 (64 B, dengan FPU), E3 (128 B), E4 (256 B); S_main = 512 B; frame FPU 104 B pada level E2–E4 dan 32 B non-FPU pada E1.</p>
  <h4>Definisi &amp; notasi</h4><p>S_total = S_main + sum(S_frame,p + S_local,p) dengan faktor aman 1,5. Sumber: Yiu (2013), Bab 8.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) jumlahkan ukuran frame dan lokal untuk tiap level preemption; (2) tambahkan stack main loop; (3) kalikan 1,5 untuk margin aman; (4) bulatkan ke kelipatan 512 byte terdekat di linker script.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: S_total = 512 + (32+16) + (104+64) + (104+128) + (104+256) = 512 + 48 + 168 + 232 + 360 = 1.320 byte. Dengan faktor aman 1,5 didapat 1.980 byte -&gt; alokasikan 2.048 byte (2 KB) untuk stack utama. Latihan: hitung ulang alokasi bila FPU tidak diaktifkan (semua frame 32 B).</p>
  <h4>Batas Cakupan</h4><p>Estimasi stack bare-metal satu MSP; bukan alokasi per-thread RTOS.</p>
  <h4>Keterkaitan</h4><p>Memastikan sistem tidak hanya lolos waktu (RTA) tetapi juga lolos ruang (memori stack). Sumber: Yiu (2013), Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menyisihkan hanya 512 byte stack karena mengabaikan penumpukan frame FPU dan nesting 4 level.</p>
  </details>
  <details>
  <summary><h3>E. Uji Stres Laboratorium dan Pengukuran Validasi Akhir</h3></summary>
  <p><strong>Catatan:</strong> Menyusun rencana uji akhir untuk membuktikan hasil teoretis RTA cocok dengan perilaku perangkat keras nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun protokol validasi 3 uji: toggle pin osiloskop, watermark stack 0xA5A5A5A5, dan counter overrun nol selama 1 jam.</p>
  <h4>Poin bahasan</h4><p>Suntikan pulsa E1 di frekuensi maksimum 10 kHz bersamaan dengan beban motor dan telemetri penuh; kriteria penerimaan produk.</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria lulus: R_max terukur &lt;= D_i untuk seluruh i, sisa stack &gt;= 20%, dan jumlah overrun = 0. Sumber: Buttazzo (2011), Bab 1; Yiu (2013), Bab 8.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) suntikkan beban maksimum sintetis pada semua input; (2) rekam persistence osiloskop untuk E1 dan E2 selama 60 menit; (3) baca watermark stack di akhir uji; (4) dokumentasikan seluruh hasil di laporan verifikasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: setelah uji stres 1 jam, osiloskop mencatat R_1,max = 5,4 µs (&lt;= 15 µs), R_2,max = 24,1 µs (&lt;= 50 µs), sisa stack 34%, dan 0 overrun -&gt; desain resmi disetujui untuk tahap produksi. Latihan: tindakan apa yang harus diambil bila R_2,max terukur justru 29 µs (6 µs di atas prediksi RTA 23 µs)?</p>
  <h4>Batas Cakupan</h4><p>Validasi prototipe akhir di laboratorium; tidak menggantikan uji sertifikasi EMC/keselamatan industri.</p>
  <h4>Keterkaitan</h4><p>Menutup studi kasus terpadu sebelum masuk ke bab sintesis terakhir. Sumber: Buttazzo (2011), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Menutup tahap verifikasi hanya dengan angka simulasi Excel tanpa pernah mengukur pin osiloskop di papan fisik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Sintesis Arsitektur Waktu Nyata dan Peta Jalan Menuju RTOS</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum seluruh prinsip desain interupsi dan schedulability serta menandai secara jelas kapan sebuah proyek tertanam harus berpindah dari bare-metal ke RTOS (Buku 64).</p>
  <details>
  <summary><h3>A. Pohon Keputusan: Super-Loop vs Bare-Metal ISR vs RTOS</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan ambang objektif kapan kompleksitas sistem layak ditangani oleh kernel RTOS.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjustifikasi pemilihan arsitektur perangkat lunak tertanam tanpa terjebak over-engineering.</p>
  <h4>Poin bahasan</h4><p>Indikator pindah ke RTOS: &gt;5 tugas konkuren berperiode berbeda jauh, adanya pustaka blocking jaringan/USB/filesystem, kebutuhan isolasi stack per task, dan pemeliharaan tim besar.</p>
  <h4>Definisi &amp; notasi</h4><p>Tiga tingkat arsitektur: Level 1 (Super-Loop/TTC), Level 2 (Interrupt-Driven + Main Loop), Level 3 (RTOS Preemptive — Buku 64). Sumber: Buttazzo (2011), Bab 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) jika tugas &lt;= 4 dan seluruhnya pendek non-blocking -&gt; Level 1 atau 2 sudah optimal dan hemat memori; (2) jika ada tumpukan TCP/IP, filesystem, dan kendali cepat bersamaan -&gt; beralih ke Level 3 (RTOS).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sistem sensor suhu dan log SD card lambat cukup dengan Level 2 (ISR + ring buffer). Sebaliknya, robot pengiriman barang yang menjalankan Wi-Fi, layar grafis, LIDAR, dan kendali motor secara paralel sangat diuntungkan oleh Level 3 (FreeRTOS di Buku 64). Latihan: pilih level arsitektur untuk pengontrol pompa otomatis sederhana.</p>
  <h4>Batas Cakupan</h4><p>Peta keputusan arsitektur tingkat tinggi; tidak mengajarkan API FreeRTOS.</p>
  <h4>Keterkaitan</h4><p>Menjaga batas ketat terhadap Buku 64 (*RTOS dari Dalam*). Sumber: Buttazzo (2011), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Memasang RTOS penuh pada proyek LED dan tombol sederhana yang sebenarnya cukup dengan 150 baris kode super-loop.</p>
  </details>
  <details>
  <summary><h3>B. Daftar Periksa Audit Real-Time Sebelum Rilis Firmware</h3></summary>
  <p><strong>Catatan:</strong> Mengemas seluruh kaidah pengendalian mutu dari Bab 1–17 menjadi checklist siap pakai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjalankan audit internal atas kode interupsi dan jadwal sebelum firmware dikirim ke lapangan.</p>
  <h4>Poin bahasan</h4><p>8 poin audit: spesifikasi deadline tertulis, prioritas DM/RMS konsisten, ISR ramping bebas delay, volatile + critical section bersih, stack watermark aman, build flag terkunci, uji RTA lulus, dan uji stres osiloskop selesai.</p>
  <h4>Definisi &amp; notasi</h4><p>Checklist 8 poin berstatus LULUS/GAGAL dengan bukti pengukuran. Sumber: Yiu (2013), Bab 7–8; Wilhelm et al. (2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: periksa satu per satu kedelapan butir pada binary rilis (bukan debug); tahan rilis apabila satu pun butir kritis (seperti R_i &gt; D_i atau stack overflow) gagal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: audit sebelum rilis menemukan bahwa binary rilis dikompilasi dengan `-Os` sementara uji WCET sebelumnya dilakukan pada `-O2`; pengujian ulang dilakukan dalam 2 jam dan mencegah potensi bug di lapangan. Latihan: tambahkan satu poin pemeriksaan khusus untuk periferal DMA bila sistem Anda memakainya.</p>
  <h4>Batas Cakupan</h4><p>Standar audit firmware tertanam; bukan standar audit keamanan siber.</p>
  <h4>Keterkaitan</h4><p>Merangkum seluruh disiplin mutu buku dalam satu halaman rujukan praktis. Sumber: Yiu (2013), Bab 7–8.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan audit waktu nyata ulang setelah melakukan perbaikan bug kecil di dalam fungsi ISR.</p>
  </details>
  <details>
  <summary><h3>C. Ringkasan Persamaan Kunci dan Konstanta Referensi</h3></summary>
  <p><strong>Catatan:</strong> Mengompilasi seluruh rumus utama buku ini ke dalam satu indeks cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merujuk dengan cepat rumus latensi, utilisasi, batas Liu–Layland, EDF, RTA, dan ukuran stack.</p>
  <h4>Poin bahasan</h4><p>Rumus: L_total, J_r = R_max - R_min, f_sat = 1/(C_ov + C_isr), U_LL(n), U_EDF &lt;= 1, RTA rekursif Joseph–Pandya, dan S_total.</p>
  <h4>Definisi &amp; notasi</h4><p>Konsistensi satuan wajib: samakan seluruh parameter waktu ke mikrodetik (µs) atau milidetik (ms) sebelum substitusi. Sumber: Liu &amp; Layland (1973); Joseph &amp; Pandya (1986).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: gunakan ringkasan persamaan ini sebagai panduan cepat saat meninjau desain atau mengajar anggota tim baru.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk pengecekan cepat 3 task berperiode D=T, cukup hitung U = sum(C_i/T_i) dan bandingkan terhadap U_LL(3) = 0,7798; bila melampaui angka itu, segera buka rumus RTA Bab 14. Latihan: tulis satu kartu rujukan cepat untuk proyek mikrokontroler utama Anda.</p>
  <h4>Batas Cakupan</h4><p>Indeks rujukan ringkas tanpa penurunan materi baru.</p>
  <h4>Keterkaitan</h4><p>Mengikat Bab 1 hingga Bab 17 menjadi satu referensi utuh. Sumber: Liu &amp; Layland (1973); Joseph &amp; Pandya (1986).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan konstanta batas 69,3% secara kaku tanpa membedakan jumlah task n atau sifat periode harmonis.</p>
  </details>
  <details>
  <summary><h3>D. Kesalahan Klasik Lintas Tahap yang Harus Dihindari</h3></summary>
  <p><strong>Catatan:</strong> Merekap lima pola kegagalan terbesar yang sering terulang pada pengembangan sistem tertanam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali gejala dini dan mengoreksi pola desain yang rapuh sejak tahap konsep.</p>
  <h4>Poin bahasan</h4><p>Lima jebakan: (1) menganggap CPU cepat = real-time; (2) memakai ACET alih-alih WCET; (3) melupakan volatile/atomisitas; (4) menaruh proses berat/delay di ISR; (5) melupakan beban ISR dalam perhitungan task.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap jebakan langsung mengaitkan kembali ke bab pemecahannya (Bab 1, 6, 7, 10, 15). Sumber: Buttazzo (2011), Bab 1; Wilhelm et al. (2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: jadikan daftar lima jebakan ini sebagai acuan tinjauan desain (design review) dan tinjauan kode (code review) tim.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat tinjauan desain awal, mengenali jebakan ke-5 sejak hari pertama menyelamatkan tim dari keterkejutan di minggu akhir saat integrasi task dan ISR. Latihan: jebakan mana yang paling sering terjadi pada proyek sebelumnya di tim Anda?</p>
  <h4>Batas Cakupan</h4><p>Sintesis pembelajaran defensif; tidak membahas kesalahan hardware PCB.</p>
  <h4>Keterkaitan</h4><p>Menutup rangkaian kehati-hatian teknis lintas bab. Sumber: Buttazzo (2011), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Menangani gejala bug waktu acak dengan menaikkan delay atau frekuensi clock secara membabi buta.</p>
  </details>
  <details>
  <summary><h3>E. Peta Jalan Lanjutan: Transisi ke Buku 64 (RTOS dari Dalam)</h3></summary>
  <p><strong>Catatan:</strong> Memetakan bagaimana seluruh teori interupsi dan schedulability buku ini menjadi pondasi langsung mempelajari RTOS.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan konsep apa saja di Buku 63 yang akan dikembangkan menjadi primitive OS di Buku 64.</p>
  <h4>Poin bahasan</h4><p>Pemetaan konsep: IRQ/ISR -&gt; deferred interrupt handling; critical section -&gt; mutex/semaphore; prioritas NVIC -&gt; prioritas task; RMS/RTA -&gt; scheduler preemptive FreeRTOS.</p>
  <h4>Definisi &amp; notasi</h4><p>Urutan rantai belajar: Buku 62 (Serial UART/SPI/I2C) -&gt; Buku 63 (Interupsi &amp; Schedulability) -&gt; Buku 64 (RTOS: Task, Queue, Mutex, FreeRTOS). Sumber: Buttazzo (2011), Bab 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) pastikan Anda telah mencoba sendiri implementasi ring buffer ISR, timer tick, dan perhitungan RTA di Buku 63; (2) lanjutkan ke Buku 64 untuk memahami task state machine, queue, mutex, priority inheritance, dan deadlock.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pemahaman mengapa `PRIMASK` tidak boleh ditahan lama pada Bab 6 akan membuat Anda langsung paham mengapa `mutex` di FreeRTOS (Buku 64) dirancang agar hanya memblokir task terkait sambil membiarkan interupsi lain tetap responsif. Latihan: tuliskan 2 alasan mengapa menguasai bare-metal dulu mempermudah debugging aplikasi RTOS.</p>
  <h4>Batas Cakupan</h4><p>Jembatan kurikulum seri Stepping-Stone; tidak membahas isi detail bab Buku 64.</p>
  <h4>Keterkaitan</h4><p>Menutup seluruh rangkaian Blueprint Buku 63 secara tuntas dan selaras dengan rumpun Sistem Tertanam dan Mikrokontroler. Sumber: Buttazzo (2011), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Langsung mempelajari FreeRTOS tanpa memahami mekanisme NVIC, masking interupsi, dan WCET dasarnya.</p>
  </details>
</details>

<h2>Daftar Pustaka Utama</h2>
<ul>
  <li>Buttazzo, G. C. (2011). <em>Hard Real-Time Computing Systems: Predictable Scheduling Algorithms and Applications</em> (3rd ed.). Springer. ISBN 978-1-4614-0675-4.</li>
  <li>Joseph, M., &amp; Pandya, P. (1986). Finding response times in a real-time system. <em>The Computer Journal</em>, 29(5), 390–395. DOI: 10.1093/comjnl/29.5.390.</li>
  <li>Liu, C. L., &amp; Layland, J. W. (1973). Scheduling algorithms for multiprogramming in a hard-real-time environment. <em>Journal of the ACM</em>, 20(1), 46–61. DOI: 10.1145/321738.321743.</li>
  <li>Wilhelm, R., et al. (2008). The worst-case execution-time problem—overview of methods and survey of tools. <em>ACM Transactions on Embedded Computing Systems (TECS)</em>, 7(3), 1–53. DOI: 10.1145/1347375.1347389.</li>
  <li>Yiu, J. (2013). <em>The Definitive Guide to ARM Cortex-M3 and Cortex-M4 Processors</em> (3rd ed.). Newnes/Elsevier. ISBN 978-0-12-408082-9.</li>
</ul>
