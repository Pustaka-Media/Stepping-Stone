<h1>Rantai Lengkap: Sensor-Kontroler-Aktuator dalam Satu Loop Mesin</h1>

<h2>Daftar Bab Buku 51</h2>

<p><strong>Batas Cakupan:</strong> Siklus loop tertutup dalam satu mesin: pengukuran (sensor) → pemrosesan (kontroler) → aksi (aktuator) → perubahan proses → pengukuran ulang; analisis latensi, noise, dan stabilitas loop; sizing aktuator terhadap beban mesin; contoh: mesin cetak, konveyor closed-loop, pengaturan posisi, dan pengaturan tekanan; fault propagation antar-domain; langkah sistematis desain loop mekatronik. Tidak membahas desain sensor (milik rumpun Sensor dan Aktuator), tidak membahas teori kendali penuh (milik rumpun Teori Sistem Kendali), dan tidak membahas keselamatan fungsional detail (milik Buku 22 di rumpun PLC, SCADA, dan Otomasi Pabrik).</p>

<details>
<summary><h2>Bab 1: Anatomi Rantai Tertutup Sensor-Kontroler-Aktuator</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan aliran sinyal dan energi dalam satu siklus loop tertutup mesin lengkap dari pembacaan kondisi fisik hingga koreksi aktuator.</p>
  <details>
  <summary><h3>A. Lima Tahap Siklus Loop Tertutup dalam Satu Mesin</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada lima tahap siklus loop tertutup dalam satu mesin dalam cakupan Bab 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan urutan pengukuran, pemrosesan kontrol, aktuasi daya, respons proses fisik, dan pengukuran ulang.</p>
  <h4>Poin bahasan</h4><p>Struktur loop umpan balik negatif: referensi r(t), galat e(t), aksi kontrol u(t), plant fisik, dan jalur umpan balik sensor y_m(t) (Bolton, 2019, Ch. 1.5; Åström &amp; Murray, 2021, Ch. 1).</p>
  <h4>Definisi &amp; notasi</h4><p>Galat kontrol: e(t) = r(t) - y_m(t), dengan r = nilai target dan y_m = keluaran terukur sensor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur 5 langkah: (1) ukur plant oleh sensor, (2) kondisikan &amp; digitasi ke MCU, (3) hitung sinyal perintah u, (4) perkuat daya oleh driver/aktuator, (5) amati perubahan proses.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Konveyor closed-loop menargetkan r = 0,80 m/s. Encoder membaca y_m = 0,74 m/s sehingga e = +0,06 m/s; kontroler menaikkan duty PWM sebesar +4% untuk mengembalikan kecepatan. Latihan: Jika kecepatan malah melonjak menjadi 0,85 m/s, berapakah nilai galat e(t) dan arah koreksi? Kunci: e = -0,05 m/s (turunkan PWM).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teori stabilitas root-locus penuh milik rumpun Teori Sistem Kendali.</p>
  <h4>Keterkaitan</h4><p>Menjadi kerangka induk bagi seluruh rantai pembahasan di Bab 2 sampai Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menganggap loop tertutup bebas galat meski sensor terpasang di lokasi yang tidak mewakili variabel proses sesungguhnya.</p>
  </details>
  <details>
  <summary><h3>B. Peran Domain Informasi versus Domain Energi dalam Loop</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada peran domain informasi versus domain energi dalam loop dalam cakupan Bab 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan jalur sinyal berdaya rendah (sensor ke kontroler) dari jalur daya tinggi (driver ke aktuator).</p>
  <h4>Poin bahasan</h4><p>Pemisahan arus informasi (mA/mV) dan aliran daya kerja (A/W) serta fungsi antarmuka penguatan daya (Alciatore, 2019, Ch. 1; Bolton, 2019, Ch. 1.4).</p>
  <h4>Definisi &amp; notasi</h4><p>Penguatan daya: G_p = P_aktuator / P_sinyal_kontrol (dapat mencapai 10³ hingga 10⁶ kali lipat).</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan pemisahan fisik tata letak papan dan pengkabelan tepat pada batas antara domain sinyal dan domain energi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pin GPIO MCU mengeluarkan 3,3 V pada 5 mA (16,5 mW) untuk mengendalikan motor DC 24 V pada 4 A (96 W). Penguatan daya G_p = 96 / 0,0165 ≈ 5.818×. Latihan: Berapa daya masukan sinyal jika arus GPIO dinaikkan menjadi 10 mA pada 3,3 V? Kunci: 33 mW (G_p ≈ 2.909×).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan internal penguat daya switching MOSFET.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan kebutuhan isolasi dan pengkondisi sinyal pada Bab 2 dan Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Membebani langsung pin output mikrokontroler untuk menggerakkan kumparan relay atau motor kecil tanpa transistor/driver.</p>
  </details>
  <details>
  <summary><h3>C. Satuan, Skala, dan Konsistensi Dimensi Sepanjang Rantai</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada satuan, skala, dan konsistensi dimensi sepanjang rantai dalam cakupan Bab 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan setiap konversi satuan fisik ke tegangan, hitungan ADC, torsi, dan kembali ke besaran fisik bebas salah faktor.</p>
  <h4>Poin bahasan</h4><p>Rantai konversi: variabel proses (SI) → tegangan (V) → kode digital (LSB) → perintah PWM (%) → arus (A) → torsi (N·m) (Fraden, 2016, Ch. 2; Bolton, 2019, Ch. 4.3).</p>
  <h4>Definisi &amp; notasi</h4><p>Resolusi LSB ADC: ΔV_LSB = V_ref / (2^N - 1) untuk ADC N-bit.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis faktor skala eksplisit pada setiap blok diagram dengan satuan masukan dan keluaran di atas panah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ADC 12-bit (4.095 langkah) dengan V_ref = 3,3 V memiliki ΔV_LSB = 3,3/4.095 = 0,806 mV/hitungan. Jika sensor tekanan menghasilkan 0,5-2,5 V untuk 0-10 bar (0,2 V/bar), maka 1 bar = 248 hitungan ADC. Latihan: Hitung tekanan saat pembacaan tegangan sensor 1,7 V. Kunci: (1,7-0,5)/0,2 = 6,0 bar.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada keterlacakan satuan dalam loop, bukan desain sirkuit ADC SAR internal.</p>
  <h4>Keterkaitan</h4><p>Menopang akurasi pembacaan sensor di Bab 2 dan pemetaan aktuator di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Melupakan offset nol 0,5 V pada sensor 0,5-2,5 V sehingga bacaan tekanan nol terbaca 2,5 bar.</p>
  </details>
  <details>
  <summary><h3>D. Loop Terbuka versus Loop Tertutup pada Mesin Nyata</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada loop terbuka versus loop tertutup pada mesin nyata dalam cakupan Bab 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai kapan mesin cukup memakai perintah terbuka tanpa umpan balik dan kapan wajib memakai umpan balik tertutup.</p>
  <h4>Poin bahasan</h4><p>Kepekaan terhadap gangguan beban, biaya sensor tambahan, serta perbandingan akurasi pada mesin cetak dan konveyor (Ogata, 2010, Ch. 1.3; Bolton, 2019, Ch. 1.5).</p>
  <h4>Definisi &amp; notasi</h4><p>Loop terbuka: aksi tidak bergantung pada keluaran aktual. Loop tertutup: aksi terus dikoreksi oleh deviasi keluaran.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji keputusan: pilih loop tertutup bila variasi beban/tegangan lebih dari 10% atau cacat posisi/kecepatan berdampak langsung pada mutu produk.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pemanas ruang kecil tanpa sensor suhu akan berfluktuasi ±8 °C saat suhu luar berubah. Menambah sensor PT100 dan loop PI menahan deviasi dalam ±0,5 °C. Latihan: Mengapa stepper motor beban sangat ringan kadang dibiarkan open-loop? Kunci: Bila torsi margin lebih dari 2× beban puncak dan kecepatan rendah, langkah jarang hilang sehingga hemat biaya encoder.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas arsitektur feedforward tingkat lanjut secara matematis.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan konteks pemilihan sensor pada Bab 2 dan studi kasus Bab 13-16.</p>
  <h4>Kesalahan umum</h4><p>Memakai loop terbuka pada penggerak sabuk beban berubah-ubah sambil menuntut kecepatan tetap ±1%.</p>
  </details>
  <details>
  <summary><h3>E. Posisi Buku 51 terhadap Buku 49, 50, dan Rumpun Tetangga</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada posisi buku 51 terhadap buku 49, 50, dan rumpun tetangga dalam cakupan Bab 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menegaskan batas cakupan Buku 51 agar fokus pada perilaku fisik dan waktu nyata satu loop mesin terpadu.</p>
  <h4>Poin bahasan</h4><p>Pembagian peran: Buku 49 (V-model &amp; integrasi sistem), Buku 50 (Model-Based Design), Buku 51 (rantai sensor-kontroler-aktuator nyata) (Bolton, 2019, Ch. 1.3; Alciatore, 2019, Ch. 11).</p>
  <h4>Definisi &amp; notasi</h4><p>Loop mesin tunggal: satu sumbu gerak, satu kendali tekanan, atau satu saluran kecepatan tertutup.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rujuk rumpun Sensor dan Aktuator untuk fisika detail elemen indera, dan rumpun Teori Sistem Kendali untuk perancangan Bode/Nyquist penuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Di Buku 51 kita menghitung berapa torsi motor dan berapa latensi ADC maksimum agar loop konveyor tetap stabil, tanpa menurunkan fisika semikonduktor sensor Hall. Latihan: Ke buku/rumpun mana analisis keselamatan fungsional SIL/PL dialihkan? Kunci: Buku 22 di rumpun PLC, SCADA, dan Otomasi Pabrik.</p>
  <h4>Batas Cakupan</h4><p>Menjaga buku tetap fokus pada rantai fisik satu loop tanpa melebar ke jaringan pabrik.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 51 dengan seri Mekatronika secara utuh.</p>
  <h4>Kesalahan umum</h4><p>Menyisipkan pembuktian teori kontrol state-space abstrak yang memutus alur praktik perancangan loop mesin.</p>
  </details>
  <details>
  <summary><h3>F. Representasi Diagram Blok Sinyal-Daya Terpadu</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada representasi diagram blok sinyal-daya terpadu dalam cakupan Bab 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggambar diagram satu halaman yang mencantumkan waktu tunda, noise sensor, gangguan beban, dan batas saturasi aktuator.</p>
  <h4>Poin bahasan</h4><p>Penambahan titik injeksi noise n(t), gangguan proses d(t), blok tunda e^(-sτ), serta saturasi driver pada diagram loop standar (Åström &amp; Murray, 2021, Ch. 11; Franklin et al., 2019, Ch. 4).</p>
  <h4>Definisi &amp; notasi</h4><p>Gangguan beban d(t): gaya/torsi/aliran luar tak terduga. Noise ukur n(t): fluktuasi acak dari sensor atau EMI.</p>
  <h4>Rumus &amp; prosedur</h4><p>Setiap panah wajib mencantumkan simbol variabel, satuan SI, dan perkiraan waktu tunda dominan dalam milidetik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Loop pengaturan tekanan pipa mencantumkan referensi 4,0 bar, delay baca transduser 2 ms, siklus kontrol 10 ms, respons katup proporsional 35 ms, dan gangguan pembukaan keran cabang d(t). Latihan: Berapakah jumlah total tunda waktu nominal dalam satu putaran loop tersebut? Kunci: 2 + 10 + 35 = 47 ms.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas notasi Bond-Graph lanjutan.</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan gambar kerja pada Bab 4 (analisis latensi) dan Bab 13-16.</p>
  <h4>Kesalahan umum</h4><p>Menggambar diagram blok ideal tanpa blok saturasi sehingga hasil analisis terlalu optimistis dibanding mesin asli.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Pengukuran dan Antarmuka Sensor dalam Loop</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas bagaimana karakteristik sensor (resolusi, bandwidth, waktu tunda, noise) membatasi kinerja maksimum seluruh loop kendali.</p>
  <details>
  <summary><h3>A. Parameter Dinamis Sensor: Waktu Respons, Bandwidth, dan Akurasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada parameter dinamis sensor: waktu respons, bandwidth, dan akurasi dalam cakupan Bab 2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi apakah sensor cukup cepat dan akurat untuk mengawal dinamika plant yang dikendalikan.</p>
  <h4>Poin bahasan</h4><p>Konstanta waktu orde satu τ_s, frekuensi potong f_c sensor, resolusi, linieritas, dan histeresis (Fraden, 2016, Ch. 2; Bolton, 2019, Ch. 2.2).</p>
  <h4>Definisi &amp; notasi</h4><p>Respons orde satu: y_m(t) = y_akhir · (1 - exp(-t / τ_s)); waktu 95% ≈ 3·τ_s.</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat umum loop tertutup: pilih bandwidth sensor ≥ 5-10× bandwidth loop tertutup agar pergeseran fase pengukuran minimal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sensor suhu termokopel berselubung tebal memiliki τ_s = 4 s (waktu 95% = 12 s). Ia cocok untuk tungku berkonstanta waktu 120 s, tetapi gagal untuk kontrol semprotan cepat 0,5 s. Latihan: Jika loop posisi butuh bandwidth 20 Hz, berapa batas bandwidth minimum sensor? Kunci: ≥100 Hz (ideal ≥200 Hz).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain elemen kimia atau MEMS di dalam kemasan sensor.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Subbab 1C dan mendasari pemilihan laju sampling Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Memilih sensor berdasarkan resolusi angka tinggi di brosur sambil mengabaikan waktu tunda filternya yang lambat.</p>
  </details>
  <details>
  <summary><h3>B. Pengkondisi Sinyal: Penguatan, Filter, dan Isolasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pengkondisi sinyal: penguatan, filter, dan isolasi dalam cakupan Bab 2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyesuaikan rentang keluaran sensor lemah (mV atau 4-20 mA) agar masuk ke rentang ADC kontroler secara bersih.</p>
  <h4>Poin bahasan</h4><p>Pencocokan impedansi, resistor shunt untuk loop arus 4-20 mA, penguat diferensial, dan batas tegangan proteksi input (Bolton, 2019, Ch. 3; Alciatore, 2019, Ch. 5).</p>
  <h4>Definisi &amp; notasi</h4><p>Loop arus 4-20 mA pada resistor shunt R_s: V = I · R_s (misal R_s = 150 Ω → 0,6-3,0 V).</p>
  <h4>Rumus &amp; prosedur</h4><p>Deteksi kabel putus otomatis: arus kurang dari 3,6 mA atau tegangan kurang dari 0,54 V langsung menandakan saluran sensor terbuka.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sensor tekanan industri 4-20 mA (0-10 bar) dihubungkan ke ADC 3,3 V lewat R_s = 150 Ω. Pada tekanan 5 bar (I = 12 mA), tegangan baca V = 0,012×150 = 1,80 V. Latihan: Berapa daya maksimum terbuang di R_s saat arus 20 mA? Kunci: P = I²·R = 0,02²×150 = 0,06 W (aman untuk resistor 0,25 W).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup penurunan rumus op-amp lanjutan atau desain PCB RF.</p>
  <h4>Keterkaitan</h4><p>Mengurangi risiko noise sebelum digitasi pada Bab 2C.</p>
  <h4>Kesalahan umum</h4><p>Memakai resistor shunt 250 Ω untuk ADC 3,3 V sehingga pada 20 mA tegangan mencapai 5,0 V dan merusak pin MCU.</p>
  </details>
  <details>
  <summary><h3>C. Kuantisasi ADC, Resolusi Efektif (ENOB), dan Dampak ke Loop</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada kuantisasi adc, resolusi efektif (enob), dan dampak ke loop dalam cakupan Bab 2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung step terkecil digital yang bisa dilihat kontroler dan pengaruhnya terhadap getaran mikro (limit cycle).</p>
  <h4>Poin bahasan</h4><p>Galat kuantisasi ±0,5 LSB, perbedaan bit nominal vs ENOB nyata akibat noise, dan efek deadband digital (Alciatore, 2019, Ch. 8; Fraden, 2016, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>Sinyal-ke-derau kuantisasi ideal: SNR_dB ≈ 6,02·N + 1,76.</p>
  <h4>Rumus &amp; prosedur</h4><p>Resolusi fisik per hitungan: Δx_LSB = Rentang_penuh / (2^N - 1); targetkan Δx_LSB ≤ 1/5 dari toleransi posisi yang diminta.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sensor posisi linier rentang 0-100 mm dibaca ADC 10-bit (1.023 langkah) → Δx_LSB = 97,7 μm/hitungan. Jika target akurasi ±50 μm, ADC 10-bit terlalu kasar; naik ke 12-bit (24,4 μm) atau 14-bit (6,1 μm). Latihan: Berapa SNR ideal ADC 12-bit? Kunci: 6,02×12 + 1,76 ≈ 74,0 dB.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas arsitektur internal delta-sigma atau pipeline ADC.</p>
  <h4>Keterkaitan</h4><p>Menjadi input langsung bagi analisis noise loop di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengira ADC 16-bit murah pasti memberi 16 bit bersih meski kabel daya dan ground sangat bising.</p>
  </details>
  <details>
  <summary><h3>D. Umpan Balik Posisi dan Kecepatan: Encoder Inkremental vs Absolut</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada umpan balik posisi dan kecepatan: encoder inkremental vs absolut dalam cakupan Bab 2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih metode pengukuran gerak putar dan memahami efek jeda pembaruan pada perhitungan kecepatan digital.</p>
  <h4>Poin bahasan</h4><p>PPR, decoding kuadratur 4×, perbedaan estimasi kecepatan metode M (hitung pulsa) vs metode T (ukur periode) (Bolton, 2019, Ch. 2.3-2.4; Alciatore, 2019, Ch. 9).</p>
  <h4>Definisi &amp; notasi</h4><p>Metode M: kecepatan n_rpm = (60 · Δpulsa) / (CPR · T_s), dengan CPR = 4 · PPR.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada kecepatan sangat rendah, gunakan metode T (ukur waktu antar-tepi) agar galat kuantisasi kecepatan tetap kecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Encoder 1.000 PPR (CPR = 4.000) disampling setiap T_s = 10 ms. Jika Δpulsa meleset 1 hitungan, error kecepatan = (60×1)/(4.000×0,01) = 1,5 rpm. Pada 30 rpm error itu mencapai 5%, namun pada 1.500 rpm hanya 0,1%. Latihan: Berapa error kecepatan bila T_s dipercepat menjadi 1 ms (1 kHz)? Kunci: Naik 10× menjadi 15 rpm/hitungan!</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain piringan optik atau sensor magnetoresistif GMR.</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan tuning suku derivatif (D) pada Bab 3 dan Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menurunkan kecepatan langsung dari beda posisi encoder tiap 1 ms pada putaran lambat sehingga memicu lonjakan noise ekstrem.</p>
  </details>
  <details>
  <summary><h3>E. Penempatan Fisik Sensor dan Efek Non-Kolokasi (Non-Collocated)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada penempatan fisik sensor dan efek non-kolokasi (non-collocated) dalam cakupan Bab 2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dampak elastisitas transmisi saat sensor berada di poros motor sementara beban yang dikontrol berada di ujung meja.</p>
  <h4>Poin bahasan</h4><p>Perbandingan kolokasi (sensor di sisi beban vs sisi motor), pengaruh backlash dan kelenturan poros, serta strategi dual-loop (Åström &amp; Murray, 2021, Ch. 14; Bolton, 2019, Ch. 8).</p>
  <h4>Definisi &amp; notasi</h4><p>Sensor kolokasi: berada tepat pada elemen aktuator yang dikendalikan. Non-kolokasi: terpisah oleh elemen elastis/backlash.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila ada backlash besar, pertahankan loop kecepatan pada encoder motor (stabil) dan loop posisi lambat pada encoder beban (akurat).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Konveyor karet panjang 4 m memiliki regangan sabuk 2 mm saat start. Jika hanya memakai encoder di poros motor, kontroler mengira posisi sudah tepat padahal produk masih tertinggal 2 mm. Latihan: Apa risiko langsung menempatkan satu-satunya sensor di ujung sabuk elastis tanpa encoder motor? Kunci: Kelenturan sabuk menambah lag fase besar sehingga loop mudah berosilasi.</p>
  <h4>Batas Cakupan</h4><p>Penurunan model resonansi dua-massa torsional mendalam dipelajari di Teori Sistem Kendali.</p>
  <h4>Keterkaitan</h4><p>Melengkapi analisis mekanik transmisi pada Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menutup loop posisi ber-gain tinggi melintasi gearbox ber-backlash longgar tanpa peredaman atau pengukuran sisi motor.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Pemrosesan Kontroler dan Siklus Waktu Nyata</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas bagaimana sinyal terukur diolah menjadi perintah aktuator dalam batas waktu diskret yang deterministik.</p>
  <details>
  <summary><h3>A. Arsitektur Loop Diskret: Sampling, Komputasi, dan Update Output</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada arsitektur loop diskret: sampling, komputasi, dan update output dalam cakupan Bab 3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan urutan waktu nyata dari pemicu timer, pembacaan ADC, perhitungan PID, hingga pembaruan register PWM.</p>
  <h4>Poin bahasan</h4><p>Konsep zero-order hold (ZOH), tunda komputasi t_comp, dan selisih waktu antara baca sensor sampai keluaran aktif (Franklin et al., 2019, Ch. 8; Alciatore, 2019, Ch. 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Tunda efektif diskret total: τ_d ≈ 0,5·T_s (ZOH) + t_comp.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan pembaruan PWM secara sinkron pada akhir perhitungan tanpa jeda acak (blocking delay) agar fasa tetap konstan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada T_s = 2 ms dan waktu komputasi t_comp = 0,25 ms, tunda efektif τ_d ≈ 1,0 + 0,25 = 1,25 ms. Jika t_comp diperkecil dengan menggeser logging ke tugas latar, τ_d mendekati 1,0 ms. Latihan: Berapa tambahan lag fase pada frekuensi silang f_c = 20 Hz akibat τ_d = 1,25 ms? Kunci: Δφ = 360° × 20 × 0,00125 = 9,0°.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penulisan driver register peripheral MCU tertentu.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar hitungan anggaran latensi lengkap pada Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Memakai fungsi delay() di tengah loop kontrol yang menghentikan pembacaan sensor dan komunikasi darurat.</p>
  </details>
  <details>
  <summary><h3>B. Implementasi PID Diskret, Anti-Windup, dan Filter Derivatif</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada implementasi pid diskret, anti-windup, dan filter derivatif dalam cakupan Bab 3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan algoritma PID praktis yang kebal terhadap noise sensor tinggi dan saturasi aktuator.</p>
  <h4>Poin bahasan</h4><p>Bentuk paralel diskret, derivative-on-measurement (menghindari derivative kick), filter low-pass pada suku D, dan anti-windup (Åström &amp; Murray, 2021, Ch. 11; Ogata, 2010, Ch. 8).</p>
  <h4>Definisi &amp; notasi</h4><p>Suku integral diskret: I[k] = I[k-1] + K_i · T_s · e[k].</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan turunan dari pengukuran (-d(y_m)/dt) alih-alih error agar perubahan setpoint mendadak tidak memicu lonjakan arus motor.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat setpoint melonjak dari 0 ke 100 mm dalam 1 ms dengan K_d = 0,5, derivative-on-error menghasilkan perintah sesaat 50.000 satuan (langsung saturasi!), sedangkan derivative-on-measurement = 0 pada saat awal. Latihan: Jika K_i = 4, T_s = 0,01 s, dan error tetap 2 mm selama 5 siklus, berapa penambahan integral? Kunci: 4 × 0,01 × 2 × 5 = 0,40.</p>
  <h4>Batas Cakupan</h4><p>Metode penalaan otomatis relay-feedback tidak dibahas rinci di sini.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan analisis noise di Bab 5 dan studi kasus Bab 13-16.</p>
  <h4>Kesalahan umum</h4><p>Menghitung turunan mentah (e[k]-e[k-1])/T_s tanpa filter sehingga noise 1 LSB berubah menjadi getaran motor kasar.</p>
  </details>
  <details>
  <summary><h3>C. Aritmetika Fixed-Point versus Floating-Point</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada aritmetika fixed-point versus floating-point dalam cakupan Bab 3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih representasi bilangan di dalam kontroler berdasarkan kecepatan CPU, presisi, dan risiko overflow.</p>
  <h4>Poin bahasan</h4><p>Waktu eksekusi float 32-bit pada MCU dengan/tanpa FPU, skala Q-format, dan pencegahan pembulatan hilang presisi (Alciatore, 2019, Ch. 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Resolusi float32: ~7 digit signifikan desimal. Overflow integer 16-bit bertanda terjadi melewati +32.767.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada mikrokontroler modern dengan FPU (misal ARM Cortex-M4F), float32 cukup cepat untuk loop hingga puluhan kHz; pakai double hanya bila perlu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Akumulator integral float32 kecil (0,0001) yang dijumlahkan ke angka besar (10.000,0) dapat kehilangan ketelitian pembulatan akibat keterbatasan 24-bit mantisa. Latihan: Berapa rentang nilai maksimum uint16_t untuk register PWM 16-bit? Kunci: 0 hingga 65.535.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas optimasi assembly SIMD atau instruksi DSP spesifik vendor.</p>
  <h4>Keterkaitan</h4><p>Mendukung ketepatan hitungan waktu nyata dalam Bab 3A.</p>
  <h4>Kesalahan umum</h4><p>Menyimpan hasil kali K_p × error pada variabel int16_t sehingga langsung berputar ke nilai negatif (wrap-around) saat error besar.</p>
  </details>
  <details>
  <summary><h3>D. Manajemen Jitter dan Prioritas Interupsi Waktu Nyata</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada manajemen jitter dan prioritas interupsi waktu nyata dalam cakupan Bab 3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjaga ketepatan interval antar-sampel agar parameter kontrol diskret tidak bergeser saat beban komunikasi naik.</p>
  <h4>Poin bahasan</h4><p>Penyebab jitter (blocking I/O, interrupt prioritas lebih tinggi), pengukuran jitter min/max lewat pin toggle/timer, dan strategi DMA (Alciatore, 2019, Ch. 8).</p>
  <h4>Definisi &amp; notasi</h4><p>Jitter: simpangan waktu eksekusi aktual terhadap periode ideal T_s (target jitter ≤ 5% dari T_s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Berikan prioritas interrupt tertinggi kedua (tepat di bawah E-stop/proteksi arus) kepada timer siklus kontrol.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Loop kontrol 1 kHz (T_s = 1.000 μs) mencatat waktu antar-eksekusi antara 980 μs dan 1.045 μs → jitter puncak 45 μs (4,5%, masih aman). Ketika komunikasi layar LCD diberi prioritas lebih tinggi, jitter melonjak ke 380 μs (38%, tidak stabil). Latihan: Sebutkan 1 cara menurunkan beban CPU saat membaca UART/ADC kontinu. Kunci: Gunakan DMA (Direct Memory Access).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teori penjadwalan real-time RTOS formal penuh.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan stabilitas firmware dengan Bab 4 (latensi).</p>
  <h4>Kesalahan umum</h4><p>Menjalankan parsing string JSON panjang di dalam interrupt prioritas lebih tinggi dari loop kendali.</p>
  </details>
  <details>
  <summary><h3>E. Saturasi, Rate Limiter, dan Peralihan Mode Tanpa Hentakan (Bumpless Transfer)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada saturasi, rate limiter, dan peralihan mode tanpa hentakan (bumpless transfer) dalam cakupan Bab 3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan perpindahan antara mode manual dan otomatis atau perubahan setpoint besar berlangsung mulus tanpa kejutan mekanik.</p>
  <h4>Poin bahasan</h4><p>Penginisialisasian akumulator integral saat masuk mode AUTO, pembatasan laju perubahan output du/dt, dan profil ramp setpoint (Åström &amp; Murray, 2021, Ch. 11).</p>
  <h4>Definisi &amp; notasi</h4><p>Bumpless transfer: saat berpindah dari MANUAL (output u_man) ke AUTO, inisialisasi I = u_man - P sehingga output awal tidak melompat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Batasi laju perintah arus/PWM menggunakan rate limiter maksimum sesuai batas akselerasi aman mekanik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mesin cetak berjalan manual pada u_man = 42%. Saat beralih ke AUTO dengan error 0, bila I di-reset ke 0, perintah langsung jatuh ke 0% (hentakan keras). Dengan I = 42%, transisi berjalan mulus tanpa getaran. Latihan: Jika rate limiter PWM adalah 5%/siklus pada T_s = 10 ms, berapa waktu naik dari 0% ke 50%? Kunci: 10 siklus = 100 ms.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas skema gain-scheduling multi-variabel penuh.</p>
  <h4>Keterkaitan</h4><p>Melengkapi keamanan operasional sebelum masuk ke analisis latensi Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Mengosongkan akumulator integral ke nol saat beralih dari mode manual ke otomatis di tengah beban berjalan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Analisis Latensi dan Anggaran Waktu Loop</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengajarkan cara menjumlahkan seluruh tunda waktu dari sensor hingga aktuator dan mengukur dampaknya terhadap margin fase stabilitas.</p>
  <details>
  <summary><h3>A. Komponen Latensi Total End-to-End dalam Satu Loop</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada komponen latensi total end-to-end dalam satu loop dalam cakupan Bab 4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memecah seluruh sumber keterlambatan menjadi daftar terukur agar bottleneck waktu mudah ditemukan.</p>
  <h4>Poin bahasan</h4><p>Komponen τ_total: τ_sensor + τ_filter_analog + τ_ADC/komunikasi + τ_ZOH + τ_komputasi + τ_driver + τ_aktuator (Franklin et al., 2019, Ch. 6; Bolton, 2019, Ch. 4).</p>
  <h4>Definisi &amp; notasi</h4><p>Tunda total: τ_total = Σ τ_i (detik atau milidetik).</p>
  <h4>Rumus &amp; prosedur</h4><p>Buat tabel anggaran latensi satu halaman yang mencatat nilai nominal dan nilai terburuk (worst-case) setiap blok.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: τ_sensor = 0,5 ms, τ_filter = 1,6 ms, τ_SPI = 0,2 ms, τ_ZOH = 0,5 ms, τ_CPU = 0,2 ms, τ_driver = 0,1 ms, τ_aktuator = 4,0 ms → τ_total = 7,1 ms. Latihan: Blok mana yang menyumbang persentase terbesar dan perlu dipantau pertama? Kunci: Aktuator (4,0/7,1 = 56,3%) dan filter analog (22,5%).</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup latensi dalam satu loop mesin, bukan latensi internet/cloud.</p>
  <h4>Keterkaitan</h4><p>Menjadi input langsung bagi perhitungan margin fase pada Subbab 4B.</p>
  <h4>Kesalahan umum</h4><p>Hanya menghitung waktu eksekusi kode C di CPU dan melupakan tunda filter analog serta aktuator fisik.</p>
  </details>
  <details>
  <summary><h3>B. Konversi Waktu Tunda Menjadi Pergeseran Fase (Phase Lag)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada konversi waktu tunda menjadi pergeseran fase (phase lag) dalam cakupan Bab 4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung seberapa besar keterlambatan waktu memakan margin fase sistem pada frekuensi silang (crossover frequency).</p>
  <h4>Poin bahasan</h4><p>Rumus kehilangan fase Δφ(f) = -360° · f · τ_total dan hubungannya dengan osilasi serta batas stabilitas (Åström &amp; Murray, 2021, Ch. 10; Ogata, 2010, Ch. 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Δφ = -360° · f_c · τ_total (dalam derajat), dengan f_c = frekuensi silang loop terbuka (Hz).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan aman: jaga kehilangan fase akibat seluruh tunda waktu digital dan sensor ≤ 10-15° pada f_c (ideal margin fase sisa ≥ 45°).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada sistem posisi dengan f_c = 10 Hz dan τ_total = 7,1 ms, kehilangan fase Δφ = 360°×10×0,0071 = 25,6°. Jika f_c dinaikkan ke 20 Hz, kehilangan fase melonjak menjadi 51,1° (sangat dekat ketidakstabilan!). Latihan: Hitung τ_total maksimum agar Δφ ≤ 15° pada f_c = 15 Hz. Kunci: τ_max = 15/(360×15) = 2,78 ms.</p>
  <h4>Batas Cakupan</h4><p>Penurunan kriteria Nyquist penuh dibahas di rumpun Teori Sistem Kendali.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan anggaran waktu Subbab 4A ke batas stabilitas Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan gain untuk mempercepat respons pada sistem ber-tunda besar sehingga loop malah semakin berosilasi.</p>
  </details>
  <details>
  <summary><h3>C. Latensi Komunikasi Bus Digital (SPI, I2C, CAN, RS-485)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada latensi komunikasi bus digital (spi, i2c, can, rs-485) dalam cakupan Bab 4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperkirakan waktu transmisi rangka data antar-sensor, MCU, dan driver motor pada kecepatan bus yang berbeda.</p>
  <h4>Poin bahasan</h4><p>Overhead bit framing, baud rate, serta efek collision/arbitrasi pada bus bersama seperti CAN/RS-485 (Bolton, 2019, Ch. 15; Alciatore, 2019, Ch. 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Waktu kirim bingkai: t_frame ≈ N_bit / baud_rate (detik).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prioritaskan komunikasi sinkron berkecepatan tinggi (SPI/parallel/encoder hardware) untuk loop cepat ≥1 kHz; pakai CAN untuk loop sedang 100-500 Hz.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sensor mengirim paket 4 byte (≈40 bit dengan start/stop/ack) lewat I2C 100 kHz: t ≈ 40/100.000 = 0,40 ms. Jika 8 sensor dibaca berurutan di satu bus, total waktu baca = 3,2 ms. Latihan: Berapa waktu baca 8 sensor jika bus dinaikkan ke 400 kHz? Kunci: 0,80 ms (hemat 2,4 ms).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas arsitektur protokol lapisan aplikasi CANopen penuh.</p>
  <h4>Keterkaitan</h4><p>Melengkapi sumber latensi pada Bab 4A.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan I2C lambat (100 kHz) dengan kabel panjang 1 m untuk membaca sensor kecepatan loop 1 kHz.</p>
  </details>
  <details>
  <summary><h3>D. Pengukuran Latensi Nyata di Bangku Uji</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pengukuran latensi nyata di bangku uji dalam cakupan Bab 4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan anggaran waktu teoritis menggunakan metode toggle pin GPIO dan osiloskop dua kanal.</p>
  <h4>Poin bahasan</h4><p>Pengukuran selisih waktu antara tepi sinyal gangguan/perubahan sensor (kanal 1) dan perubahan keluaran PWM/driver (kanal 2) (Alciatore, 2019, Ch. 11).</p>
  <h4>Definisi &amp; notasi</h4><p>Latensi ukur t_meas = t_respon_driver - t_trigger_sensor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan uji 100 kali beruntun memakai mode persistence osiloskop untuk menangkap nilai rata-rata maupun nilai terburuk (worst-case).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Trigger langkah masukan diberikan di CH1; sinyal perubahan duty cycle PWM keluar di CH2 setelah rata-rata 1,4 ms (puncak terburuk 2,1 ms). Latihan: Jika persyaratan latensi kontroler adalah ≤2,0 ms, apakah hasil uji tersebut lulus? Kunci: Tidak lulus karena worst-case 2,1 ms melewati batas 2,0 ms.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengajarkan pengoperasian osiloskop tingkat lanjut.</p>
  <h4>Keterkaitan</h4><p>Menjadi bukti verifikasi langsung untuk Subbab 4A.</p>
  <h4>Kesalahan umum</h4><p>Memercayai estimasi waktu di atas kertas tanpa pernah mengukurnya pada perangkat keras sebenarnya.</p>
  </details>
  <details>
  <summary><h3>E. Strategi Memangkas Latensi pada Loop Kritis</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada strategi memangkas latensi pada loop kritis dalam cakupan Bab 4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih teknik perbaikan paling berdampak ketika anggaran latensi melewati batas stabilitas yang diinginkan.</p>
  <h4>Poin bahasan</h4><p>Peringkat aksi: (1) geser filter berat/rate sensor, (2) optimasi bus &amp; DMA, (3) percepat aktuator, (4) sederhanakan komputasi (Franklin et al., 2019, Ch. 8).</p>
  <h4>Definisi &amp; notasi</h4><p>Penghematan relatif: Δτ / τ_total × 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu perbaiki penyumbang latensi terbesar terlebih dahulu sebelum melakukan optimasi mikro pada kode C yang sudah cepat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Memangkas waktu komputasi dari 0,10 ms ke 0,05 ms hanya menghemat 0,05 ms. Sebaliknya, mengganti filter moving-average 10 sampel pada f_s = 1 kHz (tunda grup 4,5 ms) menjadi filter orde satu τ = 1 ms menghemat 3,5 ms! Latihan: Mengapa filter moving-average panjang berbahaya dalam loop cepat? Kunci: Menambah tunda grup linear sebesar (N-1)·T_s/2 yang memakan margin fase.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas implementasi FPGA waktu nyata.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 4 dan mengantar ke analisis noise serta stabilitas di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menghabiskan berhari-hari mengoptimasi 20 mikrodetik kode C padahal ada filter analog 20 ms di depan ADC.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Noise, Gangguan, dan Stabilitas Loop</h2></summary>
<p><strong>Catatan:</strong> Bab ini menganalisis bagaimana noise pengukuran, gangguan beban, dan ketidakpastian parameter memengaruhi ketenangan gerak serta batas stabilitas loop tertutup.</p>
  <details>
  <summary><h3>A. Sumber Noise pada Rantai Mesin: Termal, EMI, dan Mekanik</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada sumber noise pada rantai mesin: termal, emi, dan mekanik dalam cakupan Bab 5.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan noise putih acak, riak periodik frekuensi jala-jala/PWM, dan getaran struktural yang masuk ke sensor.</p>
  <h4>Poin bahasan</h4><p>Karakterisasi noise: spektrum frekuensi, nilai RMS vs puncak-ke-puncak (p-p), serta sumber umum di mesin industri (Fraden, 2016, Ch. 2; Bolton, 2019, Ch. 3.7).</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio Sinyal terhadap Derau: SNR_dB = 20 · log10(V_sinyal_RMS / V_noise_RMS).</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi sumber dengan mencabut catu daya motor sementara: jika noise hilang, sumbernya adalah EMI/getaran motor; jika tetap, sumbernya rangkaian analog/catu daya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sinyal sensor memiliki simpangan RMS 2,0 V dan noise RMS 20 mV → SNR = 20·log10(100) = 40 dB. Jika kabel dipilin dan dipisahkan dari kabel motor, noise turun ke 2 mV → SNR naik menjadi 60 dB. Latihan: Perkiraan noise puncak-ke-puncak (6,6×RMS) untuk noise RMS 2 mV? Kunci: ≈13,2 mV p-p.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis derau termal fisika semikonduktor tingkat transistor.</p>
  <h4>Keterkaitan</h4><p>Menyambung diskusi noise ADC Bab 2C menuju teknik penekanan di Subbab 5B.</p>
  <h4>Kesalahan umum</h4><p>Menilai besarnya noise hanya dari satu tangkapan multimeter digital tanpa melihat bentuk gelombang puncak-ke-puncak.</p>
  </details>
  <details>
  <summary><h3>B. Penekanan Noise: Filter Analog vs Digital dalam Loop</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada penekanan noise: filter analog vs digital dalam loop dalam cakupan Bab 5.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyeimbangkan ketenangan sinyal terhadap tambahan tunda fase yang ditimbulkan oleh penyaringan.</p>
  <h4>Poin bahasan</h4><p>Kompromi frekuensi potong f_c filter RC pasif dan filter eksponensial digital (EMA) (Alciatore, 2019, Ch. 5 &amp; Ch. 8; Bolton, 2019, Ch. 3.4).</p>
  <h4>Definisi &amp; notasi</h4><p>Filter RC orde satu: f_c = 1 / (2·π·R·C); filter EMA: y_f[k] = α·y[k] + (1-α)·y_f[k-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Atur f_c setidaknya 3-5× lebih tinggi daripada frekuensi silang f_c,loop agar noise tinggi teredam tanpa mengacaukan stabilitas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: R = 10 kΩ dan C = 100 nF membentuk filter RC dengan f_c = 1/(2π×10⁴×10⁻⁷) = 159 Hz. Pada frekuensi PWM 20 kHz, redaman ≈ 20·log10(20.000/159) = 42 dB! Latihan: Jika C diganti 1 μF, berapa f_c barunya? Kunci: 15,9 Hz (berbahaya bila bandwidth loop 10 Hz).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain filter Chebyshev atau Kalman orde tinggi.</p>
  <h4>Keterkaitan</h4><p>Menyambung efek lag fase dari Bab 4B.</p>
  <h4>Kesalahan umum</h4><p>Memasang kapasitor filter terlalu besar pada sinyal umpan balik sehingga respons loop menjadi lamban dan berosilasi.</p>
  </details>
  <details>
  <summary><h3>C. Sensitivitas Penguatan Derivatif terhadap Noise Ukur</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada sensitivitas penguatan derivatif terhadap noise ukur dalam cakupan Bab 5.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bagaimana noise kecil di sensor diperkuat menjadi riak panas dan getaran keras di aktuator oleh aksi D.</p>
  <h4>Poin bahasan</h4><p>Penguatan frekuensi tinggi suku D (|s·K_d| naik +20 dB/dekade), kebutuhan filter N, dan batas praktis rasio T_d/N (Åström &amp; Murray, 2021, Ch. 11).</p>
  <h4>Definisi &amp; notasi</h4><p>Suku derivatif terfilter: D(s) = (K_d · s) / (1 + s · T_f), dengan T_f = waktu filter derivatif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi kesehatan aktuator: jika sinyal perintah PWM bergetar lebih dari ±10% saat mesin diam, turunkan K_d atau perbesar T_f.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Noise sensor sebesar 0,05 mm pada frekuensi 100 Hz yang masuk ke K_d = 0,8 tanpa filter menghasilkan fluktuasi perintah sebesar 0,8 × (2π×100) × 0,05 ≈ 25 satuan, cukup memanaskan driver meski mesin diam. Latihan: Mengapa memakai K_d = 0 (kontrol PI) sering dipilih pada loop tekanan/aliran ber-noise tinggi? Kunci: Sinyal aliran sangat fluktuatif sehingga suku D justru merusak katup dan pompa.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain filter Notch adaptif penuh.</p>
  <h4>Keterkaitan</h4><p>Memperkuat praktik PID diskret pada Bab 3B.</p>
  <h4>Kesalahan umum</h4><p>Menonaktifkan filter derivatif demi mengejar respons cepat pada kertas simulasi tanpa noise.</p>
  </details>
  <details>
  <summary><h3>D. Margin Stabilitas Praktis: Gain Margin dan Phase Margin</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada margin stabilitas praktis: gain margin dan phase margin dalam cakupan Bab 5.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerjemahkan konsep margin stabilitas menjadi panduan aman terhadap perubahan beban, keausan, dan suhu mesin.</p>
  <h4>Poin bahasan</h4><p>Definisi operasional gain margin (GM ≥ 6 dB) dan phase margin (PM ≥ 45°), serta arti fisiknya saat beban berubah (Ogata, 2010, Ch. 7.7; Franklin et al., 2019, Ch. 6).</p>
  <h4>Definisi &amp; notasi</h4><p>Gain margin: berapa kali lipat gain boleh naik sebelum osilasi tak teredam. Phase margin: cadangan fase sebelum -180°.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan batas PM 45-60° untuk menjaga overshoot langkah tetap rendah (≤15-20%) walau gesekan atau massa beban bergeser.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada mesin dengan beban kosong, PM = 55° (halus). Saat beban maksimum menaikkan inersia dan menurunkan frekuensi alami struktur, PM turun menjadi 38° (sedikit overshoot, masih aman). Latihan: Jika sistem awal hanya memiliki PM = 20°, apa yang mungkin terjadi saat keausan sedikit menambah backlash? Kunci: Sistem berisiko mengalami osilasi terus-menerus atau tak stabil.</p>
  <h4>Batas Cakupan</h4><p>Tidak melakukan perhitungan plotting diagram Bode/Nyquist manual penuh.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan lag fase Bab 4B dengan ketahanan operasional di Bab 13-16.</p>
  <h4>Kesalahan umum</h4><p>Menala kontroler di batas kritis hingga sangat tajam pada beban nominal kosong tanpa menguji kondisi beban penuh.</p>
  </details>
  <details>
  <summary><h3>E. Limit Cycle, Deadband, dan Osilasi Akibat Non-Linieritas</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada limit cycle, deadband, dan osilasi akibat non-linieritas dalam cakupan Bab 5.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali pola osilasi kecil terus-menerus yang disebabkan oleh gesekan statis (stiction), histeresis, dan backlash.</p>
  <h4>Poin bahasan</h4><p>Fenomena hunting pada katup/motor saat integrator terus memompa untuk melawan gesekan statis lalu melompat melewati target (Åström &amp; Murray, 2021, Ch. 11; Bolton, 2019, Ch. 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Deadband: pita toleransi kecil di sekitar setpoint di mana kontroler berhenti memicu koreksi mikro.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah mengatasi limit cycle kecil: (1) pastikan gesekan mekanik normal, (2) tambahkan deadband tipis (misal ±0,5% rentang), (3) kurangi K_i sedikit.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Katup tekanan memiliki gesekan statis 2%. Saat error +0,5%, integrator menumpuk hingga perintah melompat +2,5% lalu melewati target ke -0,8%, berulang terus tiap 3 detik. Deadband ±0,6% menghentikan osilasi dan menghemat umur katup. Latihan: Apa konsekuensi jika deadband disetel terlalu lebar (±5%)? Kunci: Akurasi tunak jatuh menjadi ±5%.</p>
  <h4>Batas Cakupan</h4><p>Analisis describing function non-linier berada di ranah kendali lanjut.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 5 dan menyiapkan fondasi pemilihan aktuator di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menambah gain K_i terus-menerus untuk menghilangkan hunting akibat stiction sehingga osilasi justru semakin besar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Sizing Aktuator Terhadap Beban Mesin</h2></summary>
<p><strong>Catatan:</strong> Bab ini memberikan prosedur terhitung untuk menentukan gaya, torsi, kecepatan, dan daya aktuator agar mampu melayani siklus kerja mesin dengan aman.</p>
  <details>
  <summary><h3>A. Pemodelan Beban Statis, Gesekan, dan Beban Inersia</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pemodelan beban statis, gesekan, dan beban inersia dalam cakupan Bab 6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjumlahkan seluruh komponen gaya dan torsi yang harus dilawan aktuator selama akselerasi, jelajah, dan deselerasi.</p>
  <h4>Poin bahasan</h4><p>Gaya gravitasi m·g·sinθ, gesekan Coulomb μ·N, gaya inersia m·a, serta torsi rotor+beban (Bolton, 2019, Ch. 8-9; Shetty &amp; Kolk, 2011, Ch. 1).</p>
  <h4>Definisi &amp; notasi</h4><p>Torsi total: τ_total = τ_beban + τ_gesek + (J_motor + J_transmisi + J_beban/N²) · α.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung τ di tiga segmen profil gerak: percepatan puncak (paling berat), kecepatan konstan, dan perlambatan (pengereman).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sumbu linier menggeser massa m = 8 kg pada rel horizontal (μ = 0,05) dengan percepatan a = 3 m/s². Gaya total F = 8×3 + 0,05×8×9,81 = 24 + 3,92 = 27,92 N. Latihan: Jika lintasan dimiringkan naik 30° (sin30° = 0,5, cos30° = 0,866), hitung gaya total barunya. Kunci: 24 + 8×9,81×0,5 + 0,05×8×9,81×0,866 = 24 + 39,24 + 3,40 = 66,64 N.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan tegangan tekuk batang atau umur lelah bantalan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan tuntutan profil gerak mesin dengan pemilihan motor di Subbab 6B.</p>
  <h4>Kesalahan umum</h4><p>Menghitung ukuran motor hanya dari gaya dorong konstan tanpa memasukkan gaya percepatan m·a.</p>
  </details>
  <details>
  <summary><h3>B. Torsi RMS dan Verifikasi Termal Siklus Kerja (Duty Cycle)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada torsi rms dan verifikasi termal siklus kerja (duty cycle) dalam cakupan Bab 6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan motor tidak kepanasan dengan menghitung nilai akar kuadrat rata-rata (RMS) torsi sepanjang satu siklus penuh.</p>
  <h4>Poin bahasan</h4><p>Definisi torsi puncak (dipakai memilih driver/peak current) versus torsi RMS (dipakai menjaga suhu kumparan motor) (Bolton, 2019, Ch. 9.9).</p>
  <h4>Definisi &amp; notasi</h4><p>τ_RMS = √[ (Σ τ_i² · t_i) / Σ t_i ].</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat lulus pemilihan motor: τ_puncak ≤ 0,8·τ_max_motor dan τ_RMS ≤ 0,8·τ_rated_kontinu_motor.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Satu siklus 4 s terdiri dari percepatan τ = 1,2 N·m selama 0,5 s, jelajah 0,3 N·m selama 2,0 s, deselerasi 0,8 N·m selama 0,5 s, dan diam 0,2 N·m selama 1,0 s. τ_RMS = √[(1,44×0,5 + 0,09×2 + 0,64×0,5 + 0,04×1)/4] = √(1,26/4) = 0,561 N·m. Latihan: Apakah motor dengan torsi kontinu 0,8 N·m aman? Kunci: Ya (0,561 ≤ 0,8×0,8 = 0,64 N·m).</p>
  <h4>Batas Cakupan</h4><p>Pemodelan jaringan termal transien motor tidak dibahas rinci.</p>
  <h4>Keterkaitan</h4><p>Melengkapi perhitungan sesaat di Subbab 6A.</p>
  <h4>Kesalahan umum</h4><p>Memakai torsi rata-rata aritmetika biasa alih-alih torsi RMS sehingga pemanasan I²R kumparan terhitung terlalu rendah.</p>
  </details>
  <details>
  <summary><h3>C. Kurva Torsi-Kecepatan dan Pemilihan Transmisi/Gearbox</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada kurva torsi-kecepatan dan pemilihan transmisi/gearbox dalam cakupan Bab 6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelaraskan titik kerja puncak beban ke area efisien kurva torsi-kecepatan motor menggunakan rasio reduksi gigi.</p>
  <h4>Poin bahasan</h4><p>Karakteristik jatuh torsi pada kecepatan tinggi (motor stepper vs BLDC/servo) dan persamaan refleksi rasio gigi N (Bolton, 2019, Ch. 8.5 &amp; Ch. 9.7-9.8).</p>
  <h4>Definisi &amp; notasi</h4><p>Dengan rasio N dan efisiensi η_g: ω_motor = N·ω_beban; τ_motor = τ_beban / (N·η_g).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan baik titik (τ_puncak, ω_max) maupun (τ_RMS, ω_RMS) berada di dalam amplop kurva aman motor dan tegangan suplai.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Beban membutuhkan τ = 4,0 N·m pada 120 rpm. Menggunakan gearbox N = 5 dengan η_g = 0,90 membuat motor bekerja pada ω = 600 rpm dan τ = 4,0/(5×0,90) = 0,89 N·m. Latihan: Jika rasio diperbesar menjadi N = 10 (η_g = 0,88), hitung titik kerja motor baru. Kunci: 1.200 rpm dan τ = 0,45 N·m.</p>
  <h4>Batas Cakupan</h4><p>Desain profil involute roda gigi dipelajari di rumpun Elemen Mesin.</p>
  <h4>Keterkaitan</h4><p>Meneruskan rasio inersia yang optimal bagi stabilitas loop.</p>
  <h4>Kesalahan umum</h4><p>Memilih motor stepper hanya dari angka holding torque (0 rpm) padahal torsinya turun tajam di atas 500 rpm.</p>
  </details>
  <details>
  <summary><h3>D. Sizing Driver Daya dan Perlindungan Pengereman Regeneratif</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada sizing driver daya dan perlindungan pengereman regeneratif dalam cakupan Bab 6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan kapasitas arus driver dan mengantisipasi energi balik saat beban berat diperlambat dengan cepat.</p>
  <h4>Poin bahasan</h4><p>Hubungan torsi ke arus (τ = K_t · I), batas arus kontinu/puncak driver, dan resistor pengereman (braking resistor) (Bolton, 2019, Ch. 9.5; Alciatore, 2019, Ch. 10).</p>
  <h4>Definisi &amp; notasi</h4><p>Energi kinetik pengereman: E_k = ½ · J · ω² (J).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika energi balik E_k menaikkan tegangan bus DC melewati batas aman driver, tambahkan resistor pembuang (brake chopper).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Roda inersia J = 0,02 kg·m² berputar 100 rad/s menyimpan E_k = 0,5×0,02×10.000 = 100 J. Jika dihentikan dalam 0,5 s, daya regeneratif rata-rata adalah 200 W (perlu kapasitor bulk besar atau resistor pengereman). Latihan: Jika kecepatan diperlambat menjadi 50 rad/s, berapa energi kinetik tersisa? Kunci: Turun menjadi 25 J (seperempatnya).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain rangkaian chopper PWM regeneratif.</p>
  <h4>Keterkaitan</h4><p>Mengamankan keandalan driver saat deselerasi tajam.</p>
  <h4>Kesalahan umum</h4><p>Memilih driver berdasarkan arus nominal motor tanpa memberi ruang untuk arus puncak percepatan 2-3×.</p>
  </details>
  <details>
  <summary><h3>E. Margin Sizing Aktuator untuk Perubahan Umur dan Lingkungan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada margin sizing aktuator untuk perubahan umur dan lingkungan dalam cakupan Bab 6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menambahkan faktor keamanan realistis untuk menyerap kenaikan gesekan akibat debu, suhu dingin, dan pelumas menua.</p>
  <h4>Poin bahasan</h4><p>Rekomendasi margin desain 1,3-1,5× untuk torsi servo dan 1,5-2,0× untuk motor stepper open-loop (Bolton, 2019, Ch. 9.9; Shetty &amp; Kolk, 2011, Ch. 1).</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor keamanan: SF = τ_tersedia / τ_dibutuhkan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hindari SF terlalu ekstrem (lebih dari 3×) karena menaikkan massa rotor, inersia internal, biaya, dan arus diam.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Beban puncak membutuhkan 0,60 N·m. Untuk servo closed-loop dipakai SF = 1,4 → pilih motor ≥0,84 N·m. Untuk stepper open-loop dipakai SF = 1,8 → pilih motor ≥1,08 N·m. Latihan: Mengapa stepper open-loop menuntut margin lebih tinggi daripada servo? Kunci: Karena stepper tidak memiliki encoder untuk mendeteksi dan memulihkan kehilangan langkah saat beban melonjak.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 6 sebelum masuk ke penalaan dan integrasi dinamis di Bab 7.</p>
  <h4>Keterkaitan</h4><p>Menjadi rujukan angka pada studi kasus Bab 13-16.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan margin ganda (margin di mekanik, margin di gear, margin di motor, margin di driver) hingga ukuran mesin membengkak 4×.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Langkah Sistematis Desain Loop Mekatronik</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum alur berurutan 7 langkah dari spesifikasi respons proses hingga verifikasi loop tertutup di mesin nyata.</p>
  <details>
  <summary><h3>A. Tahap 1-2: Spesifikasi Target Proses dan Pemilihan Sensor</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada tahap 1-2: spesifikasi target proses dan pemilihan sensor dalam cakupan Bab 7.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan bandwidth, toleransi tunak, batas overshoot, dan memilih sensor dengan resolusi serta kecepatan memadai.</p>
  <h4>Poin bahasan</h4><p>Aturan rasio resolusi sensor ≤ 1/5 toleransi proses dan bandwidth sensor ≥ 5-10× bandwidth loop tertutup (Fraden, 2016, Ch. 2; Bolton, 2019, Ch. 2.11).</p>
  <h4>Definisi &amp; notasi</h4><p>Toleransi dinamis: pita kesalahan maksimum yang diizinkan selama gerak maupun diam.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan cek awal: tulis angka target (akurasi, waktu settling, beban puncak) dalam tabel satu baris sebelum membuka katalog sensor.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mesin cetak label menuntut akurasi potong ±0,5 mm pada kecepatan 1,0 m/s. Resolusi sensor posisi minimum ≤0,1 mm (misal encoder dengan 0,05 mm/hitungan). Latihan: Pada kecepatan 1,0 m/s, berapa frekuensi pulsa yang dihasilkan bila resolusi 0,05 mm/pulsa? Kunci: 1.000 mm/s ÷ 0,05 = 20 kHz.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perbandingan merek atau vendor sensor spesifik.</p>
  <h4>Keterkaitan</h4><p>Menyatukan Bab 1 dan Bab 2 menjadi langkah kerja nyata.</p>
  <h4>Kesalahan umum</h4><p>Memilih sensor berbiaya mahal berakurasi tinggi padahal mekanik mesinnya sendiri bergoyang sepuluh kali lebih besar.</p>
  </details>
  <details>
  <summary><h3>B. Tahap 3-4: Sizing Aktuator dan Pemilihan Kontroler</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada tahap 3-4: sizing aktuator dan pemilihan kontroler dalam cakupan Bab 7.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan daya aktuator serta kemampuan komputasi/I/O kontroler mencukupi seluruh tuntutan siklus kerja.</p>
  <h4>Poin bahasan</h4><p>Pengecekan titik puncak/RMS aktuator, jumlah kanal timer encoder hardware, resolusi PWM, serta antarmuka komunikasi (Bolton, 2019, Ch. 9.9; Alciatore, 2019, Ch. 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Resolusi PWM: Δd = 1 / (2^B), dengan B = bit timer PWM (misal 12-bit ≈ 0,024%).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan PWM disetel di atas ambang pendengaran manusia (≥16-20 kHz) untuk motor DC/BLDC agar mesin tidak berdesing bising.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Driver motor DC 24 V memakai PWM 20 kHz 12-bit (langkah tegangan ≈ 5,86 mV). Kontroler MCU 80 MHz mampu melayani frekuensi PWM itu dengan timer hardware tanpa membebani CPU. Latihan: Jika timer PWM hanya 8-bit (255 langkah) pada 24 V, berapa tegangan per langkah? Kunci: 24/255 = 94,1 mV (terlalu kasar untuk gerak sangat pelan).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas arsitektur internal mikrokontroler secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 3 dan Bab 6 ke dalam prosedur kerja.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan PWM 1 kHz untuk motor DC kecil sehingga kumparan motor mengeluarkan suara dengung tajam.</p>
  </details>
  <details>
  <summary><h3>C. Tahap 5: Verifikasi Anggaran Latensi dan Stabilitas Awal</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada tahap 5: verifikasi anggaran latensi dan stabilitas awal dalam cakupan Bab 7.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyaring risiko osilasi sebelum perakitan melalui audit waktu tunda total dan batas frekuensi silang.</p>
  <h4>Poin bahasan</h4><p>Pengecekan τ_total, kehilangan fase ≤15° pada f_c, serta kecukupan filter anti-aliasing sebelum ADC (Franklin et al., 2019, Ch. 6; Åström &amp; Murray, 2021, Ch. 10).</p>
  <h4>Definisi &amp; notasi</h4><p>Batas praktis bandwidth loop: f_c ≤ 1 / (20 · τ_total).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika target bandwidth mesin melebihi batas rumus tersebut, turunkan sumber tunda dominan terlebih dahulu (filter, komunikasi, atau aktuator).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk τ_total = 4 ms, bandwidth loop yang masih menyisakan margin fase baik adalah f_c ≤ 1/(20×0,004) = 12,5 Hz. Latihan: Jika mesin cetak butuh f_c = 25 Hz, berapa batas τ_total maksimum? Kunci: τ_total ≤ 1/(20×25) = 2,0 ms.</p>
  <h4>Batas Cakupan</h4><p>Analisis kestabilan multi-variabel MIMO berada di luar cakupan Buku 51.</p>
  <h4>Keterkaitan</h4><p>Menerapkan hasil Bab 4 secara langsung.</p>
  <h4>Kesalahan umum</h4><p>Menetapkan bandwidth target terlalu agresif pada sistem yang memakai sensor serial lambat.</p>
  </details>
  <details>
  <summary><h3>D. Tahap 6: Penalaan Bertahap di Bangku Uji (Commissioning)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada tahap 6: penalaan bertahap di bangku uji (commissioning) dalam cakupan Bab 7.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melaksanakan urutan pengaktifan loop dari mode terbuka, uji arah umpan balik, P murni, PI, hingga penambahan D bila perlu.</p>
  <h4>Poin bahasan</h4><p>Prosedur aman: batasi arus driver ≤30% saat uji pertama, pastikan tanda umpan balik negatif benar, lalu naikkan gain bertahap (Ogata, 2010, Ch. 8; Åström &amp; Murray, 2021, Ch. 11).</p>
  <h4>Definisi &amp; notasi</h4><p>Uji polaritas: dorong perlahan poros/beban searah error positif; jika motor melawan balik ke target, polaritas benar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan langkah kecil (step 10% rentang) sambil memantau arus, suhu driver, dan grafik error posisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat menala loop kecepatan konveyor, K_p dinaikkan dari 0,1 → 0,4 → 0,8 hingga respons cepat namun stabil; lalu K_i ditambah perlahan untuk menghapus galat tunak dari 4% menjadi kurang dari 0,2%. Latihan: Apa gejala paling jelas saat polaritas encoder terbalik pada uji pertama? Kunci: Motor langsung melesat kencang ke satu arah dan membentur batas arus (runaway).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma auto-tuning adaptif kompleks.</p>
  <h4>Keterkaitan</h4><p>Menjembatani desain analitis dengan realitas perangkat keras.</p>
  <h4>Kesalahan umum</h4><p>Langsung memasukkan angka K_p, K_i, K_d besar hasil simulasi ideal tanpa memeriksa tanda umpan balik terlebih dahulu.</p>
  </details>
  <details>
  <summary><h3>E. Tahap 7: Validasi Beban Penuh dan Penguncian Parameter</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada tahap 7: validasi beban penuh dan penguncian parameter dalam cakupan Bab 7.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji loop pada beban minimum, nominal, dan maksimum sekaligus mendokumentasikan parameter final.</p>
  <h4>Poin bahasan</h4><p>Uji gangguan langkah beban, verifikasi overshoot dan waktu settling, serta pencatatan seluruh konstanta PID dan batas saturasi (Bolton, 2019, Ch. 1.5; Åström &amp; Murray, 2021, Ch. 11).</p>
  <h4>Definisi &amp; notasi</h4><p>Pita toleransi kinerja: nilai batas error yang wajib dipenuhi pada ketiga kondisi beban (min, nominal, max).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kunci parameter tuning bersama versi firmware dan nomor seri unit mekanik agar reproduksibel.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada beban 2 kg, 10 kg, dan 20 kg, kecepatan konveyor 0,80 m/s tetap terjaga ±0,01 m/s dengan waktu pemulihan kurang dari 0,35 s setelah beban dijatuhkan. Latihan: Mengapa pengujian pada beban kosong saja berbahaya? Kunci: Pada beban kosong inersia kecil, loop tampak sangat stabil tetapi bisa berosilasi hebat atau saturasi saat beban penuh dipasang.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 7 sebelum mendalami pemodelan aktuator khusus di Bab 8-9.</p>
  <h4>Keterkaitan</h4><p>Dipakai ulang sebagai template commissioning pada studi kasus Bab 13-16.</p>
  <h4>Kesalahan umum</h4><p>Menyimpan parameter PID hanya di RAM kontroler tanpa menyalinnya ke memori permanen atau repositori versi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Loop Arus, Kecepatan, dan Posisi Bertingkat (Cascade)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan susunan kontrol bertingkat yang memisahkan dinamika cepat (arus motor) dari dinamika sedang (kecepatan) dan lambat (posisi).</p>
  <details>
  <summary><h3>A. Arsitektur Cascade: Loop Dalam Cepat, Loop Luar Lambat</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada arsitektur cascade: loop dalam cepat, loop luar lambat dalam cakupan Bab 8.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan keuntungan membagi satu masalah gerak kompleks menjadi dua atau tiga loop bersarang yang mudah ditala.</p>
  <h4>Poin bahasan</h4><p>Struktur loop arus/torsi (10-20 kHz), loop kecepatan (1-2 kHz), dan loop posisi (200-500 Hz) pada servo modern (Franklin et al., 2019, Ch. 4; Bolton, 2019, Ch. 9.8).</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan pemisahan frekuensi: bandwidth loop dalam idealnya 5-10× lebih cepat dari loop luar di atasnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tala dari dalam ke luar: selesaikan loop arus hingga tenang, baru loop kecepatan, terakhir loop posisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Servo drive CNC memakai loop arus 16 kHz (bandwidth 1,5 kHz), loop kecepatan 2 kHz (bandwidth 150 Hz), dan loop posisi 500 Hz (bandwidth 25 Hz). Rasio bandwidth 150/25 = 6× (stabil dan responsif). Latihan: Apa akibatnya jika bandwidth loop posisi dipaksa mendekati bandwidth loop kecepatan (misal sama-sama 100 Hz)? Kunci: Kedua loop saling berinteraksi dan memicu osilasi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penurunan matematis vektor kontrol FOC penuh motor sinkron.</p>
  <h4>Keterkaitan</h4><p>Melengkapi implementasi kontroler Bab 3 pada penggerak presisi tinggi.</p>
  <h4>Kesalahan umum</h4><p>Menala loop posisi di luar sebelum loop kecepatan di dalam benar-benar stabil dan bebas noise.</p>
  </details>
  <details>
  <summary><h3>B. Loop Dalam Arus sebagai Pembatas Torsi Otomatis</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada loop dalam arus sebagai pembatas torsi otomatis dalam cakupan Bab 8.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memanfaatkan pengukuran arus fase/kumparan untuk melindungi motor dari lonjakan torsi berbahaya dan meniadakan efek drop tegangan.</p>
  <h4>Poin bahasan</h4><p>Resistor shunt/sensor Hall arus, hubungan τ = K_t · I, serta penolakan cepat gangguan tegangan catu daya (Alciatore, 2019, Ch. 10; Bolton, 2019, Ch. 9.5).</p>
  <h4>Definisi &amp; notasi</h4><p>Batas arus puncak I_max membatasi torsi mekanik maksimum menjadi τ_max = K_t · I_max.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jadikan keluaran loop kecepatan sebagai perintah arus (torsi), bukan langsung nilai PWM tegangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor dengan K_t = 0,25 N·m/A dibatasi arusnya pada 6 A sehingga torsi puncak tertahan di 1,5 N·m meski meja menabrak penghalang keras. Latihan: Jika tegangan suplai turun 15% saat baterai melemah, apakah loop arus otomatis menaikkan duty PWM? Kunci: Ya, untuk mempertahankan arus dan torsi konstan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain rangkaian penguat arus high-side diferensial terinci.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ukuran torsi Bab 6 dengan perlindungan fisik loop.</p>
  <h4>Kesalahan umum</h4><p>Mengendalikan motor hanya lewat duty PWM terbuka tanpa memantau arus sehingga kumparan terbakar saat rotor macet.</p>
  </details>
  <details>
  <summary><h3>C. Loop Kecepatan dan Penolakan Gangguan Beban</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada loop kecepatan dan penolakan gangguan beban dalam cakupan Bab 8.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjaga laju putar atau kecepatan linier tetap stabil meski gesekan atau beban material berubah mendadak.</p>
  <h4>Poin bahasan</h4><p>Peran suku PI pada loop kecepatan, penekanan error tunak nol terhadap beban langkah konstan, serta penapisan riak encoder (Ogata, 2010, Ch. 5; Bolton, 2019, Ch. 9.8).</p>
  <h4>Definisi &amp; notasi</h4><p>Sinyal kecepatan terfilter ω_f dipakai agar variasi beban tidak langsung diterjemahkan ke getaran torsi kasar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi performa loop kecepatan dengan memberi gangguan torsi kejut dan mengukur penurunan puncak (droop) serta waktu pulih.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Konveyor 0,80 m/s diberi paket 5 kg mendadak; kecepatan sempat turun ke 0,74 m/s (droop 7,5%) dan kembali ke 0,80 m/s dalam 0,22 s. Latihan: Jika diinginkan droop kurang dari 4%, tindakan penalaan mana yang paling relevan? Kunci: Naikkan K_p dan K_i loop kecepatan secukupnya (selama margin fase tetap aman).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kompensasi torsi gesek adaptif penuh.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan studi kasus konveyor closed-loop di Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan error posisi besar mendorong loop kecepatan melewati batas kecepatan aman mekanik.</p>
  </details>
  <details>
  <summary><h3>D. Loop Posisi dan Peran Profil Gerak (Trajectory Generator)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada loop posisi dan peran profil gerak (trajectory generator) dalam cakupan Bab 8.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memisahkan pembangkit lintasan halus (trapesium/S-curve) dari loop pelacak posisi agar motor tidak terkejut oleh lompatan setpoint.</p>
  <h4>Poin bahasan</h4><p>Perbedaan input langkah tajam (step) versus profil kecepatan terbatas (trapesium/S-curve), serta tracking error (Franklin et al., 2019, Ch. 4; Bolton, 2019, Ch. 8.9).</p>
  <h4>Definisi &amp; notasi</h4><p>Following error: e_pos(t) = x_cmd(t) - x_aktual(t) yang terus dipantau setiap siklus.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan batas following error timeout (misal lebih dari 2 mm selama 50 ms) untuk langsung menghentikan gerak bila terjadi tabrakan atau macet.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Meminta motor langsung berpindah 200 mm lewat input step langsung menyebabkan saturasi arus 100%. Dengan profil trapesium (akselerasi 2 m/s², v_max 0,5 m/s), arus tetap di bawah 65% batas puncak. Latihan: Berapa waktu akselerasi dari 0 ke 0,5 m/s pada a = 2 m/s²? Kunci: t_acc = v/a = 0,25 s.</p>
  <h4>Batas Cakupan</h4><p>Perencanaan lintasan robot 6-DOF berada di rumpun Robotika.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat bagi studi kasus pengaturan posisi di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Memberi perintah posisi langkah besar langsung tanpa profil gerak sehingga arus selalu jenuh dan mekanik bergetar hebat.</p>
  </details>
  <details>
  <summary><h3>E. Feedforward Kecepatan dan Akselerasi untuk Menekan Lag</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada feedforward kecepatan dan akselerasi untuk menekan lag dalam cakupan Bab 8.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menambahkan perkiraan sinyal kontrol berbasis model fisik sehingga loop umpan balik cukup mengoreksi sisa gangguan kecil.</p>
  <h4>Poin bahasan</h4><p>Kombinasi u = u_FB (PID) + u_FF (k_v·v_cmd + k_a·a_cmd) guna memangkas error pelacakan secara drastis tanpa menaikkan gain terlalu tinggi (Åström &amp; Murray, 2021, Ch. 11).</p>
  <h4>Definisi &amp; notasi</h4><p>Feedforward kecepatan mengompensasi back-EMF/gesekan viskos; feedforward akselerasi mengompensasi inersia J·α.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tala u_FF pada nilai 80-95% dari perhitungan teoritis untuk menghindari overshoot awal akibat salah estimasi massa.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tanpa feedforward, sumbu XY saat melaju 0,3 m/s tertinggal 1,2 mm dari target. Setelah ditambah feedforward kecepatan 90%, error pelacakan turun menjadi 0,18 mm (-85%) tanpa menaikkan gain PID. Latihan: Jika massa beban naik dua kali lipat secara tak terduga, siapa yang mengoreksi kekurangan u_FF? Kunci: Loop umpan balik (PID).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kontrol invers dinamika non-linier penuh.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 8 sebelum membahas loop fluida dan tekanan pada Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Memakai feedforward 120% berbasis parameter yang keliru sehingga justru memicu overshoot besar saat awal gerak.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Rantai Sensor-Kontroler-Aktuator untuk Tekanan dan Fluida</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyesuaikan konsep loop mesin ke domain tekanan udara/hidrolik di mana kompresibilitas, katup proporsional, dan waktu tunda fluida mendominasi.</p>
  <details>
  <summary><h3>A. Karakteristik Dinamis Sistem Tekanan Udara dan Hidrolik</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada karakteristik dinamis sistem tekanan udara dan hidrolik dalam cakupan Bab 9.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami perbedaan kekakuan fluida (hidrolik cepat/kaku vs pneumatik lentur/lamban) terhadap tuning loop kontrol.</p>
  <h4>Poin bahasan</h4><p>Kompresibilitas udara, volume tangki/pipa sebagai kapasitor fluida, serta hubungan aliran ke laju ubah tekanan (Ogata, 2010, Ch. 4.3-4.4; Bolton, 2019, Ch. 7.2).</p>
  <h4>Definisi &amp; notasi</h4><p>Kapasitansi fluida: C_f = V_ruang / β (dengan β = modulus bulk fluida; udara jauh lebih kecil dari oli hidrolik).</p>
  <h4>Rumus &amp; prosedur</h4><p>Semakin besar volume ruang bertekanan, semakin lambat tekanan merespons sehingga bandwidth loop wajib diturunkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mengatur tekanan di selang pendek 0,2 L merespons dalam 0,15 s, sedangkan tangki buffer 20 L merespons dalam 12 s pada aliran pompa yang sama. Latihan: Mengapa pneumatik sering lebih sulit diposisikan presisi ±0,1 mm dibanding hidrolik atau servo listrik? Kunci: Karena udara bersifat kompresibel (seperti pegas lunak) sehingga beban kecil pun menggeser posisi piston.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rumus Navier-Stokes atau dinamika pipa panjang penuh.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar bagi studi kasus pengaturan tekanan pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menyalakan kontroler dengan gain posisi/tekanan hidrolik pada sistem pneumatik sehingga katup bergetar liar.</p>
  </details>
  <details>
  <summary><h3>B. Pemilihan Transduser Tekanan dan Perlindungan Lonjakan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pemilihan transduser tekanan dan perlindungan lonjakan dalam cakupan Bab 9.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menempatkan sensor tekanan di lokasi representatif serta melindunginya dari palu air (water hammer) dan getaran pompa.</p>
  <h4>Poin bahasan</h4><p>Rentang tekan aman (overpressure ≥2× nominal), snubber/peredam pulsa mekanik, dan orientasi port sensor agar tidak memerangkap udara/endapan (Fraden, 2016, Ch. 11; Bolton, 2019, Ch. 2.6).</p>
  <h4>Definisi &amp; notasi</h4><p>Overpressure rating: batas tekanan puncak sesaat sebelum diafragma sensor rusak permanen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih rentang nominal sensor sekitar 1,5-2,0× tekanan kerja maksimum agar titik kerja berada di area paling linier dan tahan lonjakan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sistem bekerja pada 4 bar dengan lonjakan buka-tutup katup sesaat 7,5 bar. Pilih sensor 0-10 bar (dengan batas rusak ≥20 bar), bukan sensor 0-6 bar. Latihan: Mengapa snubber dipasang di depan transduser tekanan pompa piston? Kunci: Meredam pulsa tekanan frekuensi tinggi dari tiap langkah piston agar pembacaan rata-rata tenang.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain internal strain gauge piezoresistif.</p>
  <h4>Keterkaitan</h4><p>Menjaga umur pakai dan akurasi sensor dalam loop tekanan.</p>
  <h4>Kesalahan umum</h4><p>Memasang transduser tekanan 0-5 bar tepat di outlet pompa bertekanan kejut 12 bar tanpa peredam snubber.</p>
  </details>
  <details>
  <summary><h3>C. Aktuator Fluida: Katup On-Off, Proporsional, dan Servo</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada aktuator fluida: katup on-off, proporsional, dan servo dalam cakupan Bab 9.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih jenis katup kontrol berdasarkan kebutuhan kehalusan pengaturan tekanan, kebocoran, dan waktu respons.</p>
  <h4>Poin bahasan</h4><p>Perbandingan kontrol bang-bang (solenoid on-off dengan histeresis) vs katup proporsional PWM/analog (Bolton, 2019, Ch. 7.3-7.6).</p>
  <h4>Definisi &amp; notasi</h4><p>Dither: getaran arus kecil frekuensi tinggi (100-400 Hz) pada kumparan katup proporsional untuk mengatasi gesekan statis spool.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan solenoid on-off dengan pita histeresis jika toleransi tekanan ±0,3-0,5 bar cukup; pakai katup proporsional bila butuh ±0,05 bar mulus.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tangki udara bervolume besar dijaga pada 6,0 ± 0,4 bar memakai sakelar tekanan on-off (murah dan awet). Mesin penguji kebocoran menuntut 2,00 ± 0,02 bar sehingga wajib memakai regulator proporsional tertutup. Latihan: Mengapa sinyal dither berguna pada katup proporsional? Kunci: Mencegah spool menempel (stiction) sehingga gerak bukaan kecil tetap linier dan bebas lompatan.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup perhitungan koefisien aliran katup Cv/Kv terinci untuk kilang kimia.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar sizing aktuator fluida di Subbab 9D.</p>
  <h4>Kesalahan umum</h4><p>Memakai katup on-off untuk mengatur tekanan konstan ketat sehingga relai terus berdetak cepat dan cepat aus.</p>
  </details>
  <details>
  <summary><h3>D. Batas Aliran, Non-Linieritas Katup, dan Anti-Windup Tekanan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada batas aliran, non-linieritas katup, dan anti-windup tekanan dalam cakupan Bab 9.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menangani sifat saturasi buka penuh/tutup penuh katup dan kurva aliran non-linier terhadap beda tekanan.</p>
  <h4>Poin bahasan</h4><p>Kaitan bukaan katup dengan debit aliran, efek katup mentok 100%, serta pencegahan lonjakan tekanan (pressure spike) saat beban ditutup mendadak (Bolton, 2019, Ch. 7.7; Åström &amp; Murray, 2021, Ch. 11).</p>
  <h4>Definisi &amp; notasi</h4><p>Anti-windup wajib aktif saat bukaan katup mencapai 0% atau 100% agar tekanan tidak melampaui batas aman (relief valve).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu sediakan katup pelepas tekanan mekanik (safety relief valve) independen sebagai pengaman puncak di luar kontroler elektronik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika tekanan pipa turun ke 1 bar karena keran cabang terbuka lebar, katup proporsional mentok 100%. Tanpa anti-windup, saat keran ditutup tiba-tiba, katup tetap terbuka lama dan memicu lonjakan tekanan 9 bar. Latihan: Komponen mekanik apa yang mencegah pipa pecah bila kontroler hang dan katup terkunci 100%? Kunci: Mechanical pressure relief valve.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan desain keselamatan bejana tekan berstandar ASME.</p>
  <h4>Keterkaitan</h4><p>Melengkapi perlindungan lintas domain untuk Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan perangkat lunak semata untuk membatasi tekanan maksimum di atas batas pecah selang.</p>
  </details>
  <details>
  <summary><h3>E. Strategi Tuning PI untuk Loop Tekanan dan Aliran</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada strategi tuning pi untuk loop tekanan dan aliran dalam cakupan Bab 9.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun prosedur penalaan konservatif dengan dominasi proporsional-integral yang tenang terhadap riak turbulensi.</p>
  <h4>Poin bahasan</h4><p>Alasan mengapa suku D biasanya dihindari (K_d = 0), pengaturan filter pengukuran sedang, dan uji gangguan buka/tutup keran cepat (Ogata, 2010, Ch. 8).</p>
  <h4>Definisi &amp; notasi</h4><p>Kontroler PI standar: u(t) = K_p·e(t) + K_i·∫e(t)dt.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dari K_p rendah dan K_i kecil; naikkan K_i hanya sampai galat tunak hilang tanpa menimbulkan gelombang osilasi panjang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada uji gangguan buka keran cabang 30%, tekanan turun 0,4 bar lalu pulih dalam 1,8 s tanpa overshoot melebihi 0,1 bar. Latihan: Jika tekanan malah berayun naik-turun lambat berperiode 5 detik setelah gangguan, parameter mana yang kemungkinan terlalu besar? Kunci: K_i (aksi integral terlalu agresif).</p>
  <h4>Batas Cakupan</h4><p>Menutup pembahasan domain fluida sebelum masuk ke perambatan kegagalan di Bab 10.</p>
  <h4>Keterkaitan</h4><p>Digunakan langsung pada Studi Kasus 4 di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan suku derivatif pada sinyal aliran turbulen sehingga katup terus membuka-menutup liar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Perambatan Kegagalan (Fault Propagation) Antar-Domain</h2></summary>
<p><strong>Catatan:</strong> Bab ini melacak bagaimana gangguan lokal di sensor, kabel, perangkat lunak, mekanik, atau aktuator menyebar ke seluruh loop dan merusak mesin.</p>
  <details>
  <summary><h3>A. Pola Perambatan Galat dari Sensor ke Aktuator</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pola perambatan galat dari sensor ke aktuator dalam cakupan Bab 10.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis efek sinyal sensor macet (stuck), offset bergeser (drift), atau kabel putus pada aksi kontroler tertutup.</p>
  <h4>Poin bahasan</h4><p>Contoh kegagalan sensor umpan balik: bila nilai terbaca nol terus, error menjadi maksimum sehingga kontroler memerintahkan aktuator bekerja 100% terus-menerus (Bolton, 2019, Ch. 1.5; VDI 2206, 2021).</p>
  <h4>Definisi &amp; notasi</h4><p>Runaway loop: kondisi berbahaya saat loop umpan balik memerintahkan daya penuh akibat sensor palsu atau polaritas terbalik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Wajib aktifkan deteksi keluar rentang (out-of-range) dan deteksi sinyal beku (stuck-value) sebelum error masuk ke PID.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kabel sensor suhu PT100 putus sehingga terbaca 0 °C padahal oven sudah 180 °C. Kontroler mengira oven dingin dan menyalakan pemanas 100% hingga terbakar. Deteksi open-circuit (bacaan kurang dari -20 °C atau lebih dari 250 °C) langsung memutus daya. Latihan: Bagaimana mendeteksi sensor suhu yang macet tepat di 50 °C (masih dalam rentang normal)? Kunci: Jika output pemanas 100% selama 60 detik namun bacaan tidak naik sama sekali (plausibility check), picu FAULT_SENSOR.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma diagnosis berbasis model parity-space lanjut.</p>
  <h4>Keterkaitan</h4><p>Menerapkan konsep integritas sinyal Bab 2 ke keandalan seluruh loop.</p>
  <h4>Kesalahan umum</h4><p>Hanya membatasi nilai ADC ke dalam rentang normal (clamping) sehingga error kabel putus tidak pernah terdeteksi.</p>
  </details>
  <details>
  <summary><h3>B. Perambatan Galat dari Mekanik ke Elektrik dan Termal</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada perambatan galat dari mekanik ke elektrik dan termal dalam cakupan Bab 10.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melacak rantai akibat dari pelumasan kering, salah pasang kopling, atau macetnya mekanik menuju panas driver dan reset daya.</p>
  <h4>Poin bahasan</h4><p>Hubungan kenaikan torsi gesek → lonjakan arus I = τ/K_t → kenaikan panas I²R → drop tegangan bus DC → reset MCU (Shetty &amp; Kolk, 2011, Ch. 1; Bolton, 2019, Ch. 9).</p>
  <h4>Definisi &amp; notasi</h4><p>Indikator awal mekanik: kenaikan arus RMS tunak ≥15-20% pada profil gerak dan beban yang sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pasang alarm pemeliharaan prediktif sederhana berbasis rata-rata arus motor dibandingkan baseline mesin baru.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bantalan roller konveyor mulai seret sehingga arus motor naik dari 2,4 A menjadi 3,1 A (+29%). Bila dibiarkan, suhu kumparan melewati isolasi kelas B (130 °C) dalam beberapa jam. Alarm dini di 2,9 A menghentikan kerusakan. Latihan: Berapa persen kenaikan rugi panas tembaga (I²R) saat arus naik dari 2,4 A ke 3,1 A? Kunci: (3,1/2,4)² - 1 = 1,668 - 1 = +66,8%!</p>
  <h4>Batas Cakupan</h4><p>Analisis getaran FFT untuk prediksi umur bantalan dipelajari di rumpun Keandalan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman thermal derating driver pada Bab 6B.</p>
  <h4>Kesalahan umum</h4><p>Menghapus sekering atau menaikkan batas arus di driver setiap kali mesin trip tanpa memeriksa hambatan mekanik.</p>
  </details>
  <details>
  <summary><h3>C. Perambatan Galat dari Daya Listrik ke Logika Digital</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada perambatan galat dari daya listrik ke logika digital dalam cakupan Bab 10.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana brownout, lonjakan tegangan kejut, dan noise ground merusak perhitungan kontrol dan komunikasi.</p>
  <h4>Poin bahasan</h4><p>Brownout reset (BOR), bit flip jalur SPI/I2C akibat EMI motor, dan kegagalan memori saat tegangan jatuh (Alciatore, 2019, Ch. 2; Bolton, 2019, Ch. 3.7).</p>
  <h4>Definisi &amp; notasi</h4><p>Brownout: penurunan tegangan logika di bawah batas operasi aman sehingga MCU berperilaku tak menentu sebelum reset.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aktifkan Brownout Detector (BOD) perangkat keras MCU dan gunakan CRC/checksum pada setiap paket komunikasi sensor penting.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat dua motor start serentak, tegangan rel 24 V jatuh sesaat ke 16 V sehingga regulator linier 3,3 V kehilangan margin dan MCU reset di tengah gerak. Solusi: pisahkan rel daya logika dengan kapasitor hold-up dan dioda Schottky. Latihan: Jika paket SPI sensor rusak oleh noise 1-bit tanpa CRC, apa dampaknya pada PID? Kunci: Nilai lompatan posisi acak memicu sentakan arus besar dari suku P dan D.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pengujian ESD/surge standar IEC 61000-4 secara penuh.</p>
  <h4>Keterkaitan</h4><p>Menguatkan alasan proteksi komunikasi pada Bab 4C dan Bab 5A.</p>
  <h4>Kesalahan umum</h4><p>Mematikan fitur CRC pada bus industri atau membiarkan jalur komunikasi tanpa resistor pull-up/terminasi.</p>
  </details>
  <details>
  <summary><h3>D. Perambatan Galat dari Perangkat Lunak ke Aktuator Fisik</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada perambatan galat dari perangkat lunak ke aktuator fisik dalam cakupan Bab 10.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali bahaya bug perangkat lunak (overflow, divide-by-zero, hang, race condition) yang langsung menggerakkan beban fisik.</p>
  <h4>Poin bahasan</h4><p>Contoh dampak kode tak aman terhadap mesin nyata: nilai NaN masuk register PWM, loop terhenti saat output aktif, serta salah konversi satuan (Alciatore, 2019, Ch. 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Sanitasi output: pemeriksaan akhir isfinite(u) dan clamp(u, u_min, u_max) tepat sebelum menulis register PWM.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan watchdog timer perangkat keras memaksa pin driver ke kondisi mati/aman apabila loop berhenti merespons.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pembagian dengan nol pada rumus kalibrasi menghasilkan nilai NaN. Tanpa sanitasi, sebagian implementasi mengonversi NaN menjadi 0 atau angka maksimum sehingga motor melaju liar. Latihan: Sebutkan 1 lapisan pengaman perangkat keras terhadap bug firmware yang membuat motor menabrak ujung rel. Kunci: Limit switch fisik NC yang langsung memutus daya/enable driver.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan kajian standar perangkat lunak kritis DO-178C atau MISRA-C penuh.</p>
  <h4>Keterkaitan</h4><p>Menutup rantai pemetaan kegagalan lintas empat domain.</p>
  <h4>Kesalahan umum</h4><p>Menulis nilai keluaran PID langsung ke register hardware tanpa pengecekan NaN dan batas atas/bawah.</p>
  </details>
  <details>
  <summary><h3>E. Matriks Pemutus Rantai Kegagalan (Fault Barrier Matrix)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada matriks pemutus rantai kegagalan (fault barrier matrix) dalam cakupan Bab 10.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun tabel ringkas yang memastikan setiap titik pemicu kegagalan memiliki minimal satu lapisan deteksi dan pemutus aman.</p>
  <h4>Poin bahasan</h4><p>Pemetaan pemicu, domain asal, gejala antara, pemutus perangkat lunak, dan pemutus perangkat keras independen (VDI 2206, 2021).</p>
  <h4>Definisi &amp; notasi</h4><p>Defense in depth: berlapisnya pengaman antara perangkat lunak (alarm cepat) dan perangkat keras (batas fisik/E-stop).</p>
  <h4>Rumus &amp; prosedur</h4><p>Setiap kegagalan berisiko tinggi wajib memiliki minimal 1 barrier perangkat keras yang tidak bergantung pada berjalannya kode MCU.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk risiko 'meja menabrak ujung sumbu': barrier SW = soft-limit 5 mm sebelum ujung; barrier HW = limit switch NC + stopper karet mekanik. Latihan: Tentukan barrier SW dan HW untuk risiko 'driver motor overheat'. Kunci: SW = sensor suhu NTC + derating arus di 70 °C; HW = thermal shut-down internal IC driver / pemutus termal.</p>
  <h4>Batas Cakupan</h4><p>Rincian desain keselamatan fungsional PL/SIL penuh berada di Buku 22 rumpun PLC/SCADA.</p>
  <h4>Keterkaitan</h4><p>Menjadi panduan uji injeksi galat pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan hanya satu barrier perangkat lunak untuk risiko yang berpotensi merusak mesin atau melukai operator.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Diagnostik, Pengukuran, dan Commissioning Loop</h2></summary>
<p><strong>Catatan:</strong> Bab ini memandu teknik pemeriksaan lapangan, alat ukur yang diperlukan, serta metode isolasi masalah saat loop belum berperilaku sesuai target.</p>
  <details>
  <summary><h3>A. Peralatan Ukur Esensial untuk Debugging Loop Mesin</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada peralatan ukur esensial untuk debugging loop mesin dalam cakupan Bab 11.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih alat ukur yang tepat sesuai kecepatan gejala (multimeter, osiloskop, logic analyzer, power meter, kamera termal).</p>
  <h4>Poin bahasan</h4><p>Batas multimeter (lambat, hanya nilai rata-rata/RMS) vs osiloskop (tangkap transien mikrodetik) dan logic analyzer (dekode bus) (Alciatore, 2019, Ch. 11; Bolton, 2019, Ch. 6.7).</p>
  <h4>Definisi &amp; notasi</h4><p>Sampling rate alat ukur: minimal 5-10× frekuensi tertinggi sinyal yang diamati agar bentuk gelombang tidak terdistorsi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pasangkan probe arus (clamp meter DC/AC) untuk melihat langsung hubungan error posisi dengan perintah torsi motor.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Multimeter menunjukkan tegangan rel 24 V normal (23,8 V), tetapi osiloskop mengungkap jatuh tegangan sesaat (dip) hingga 15 V selama 2 ms setiap kali solenoid aktif. Latihan: Alat mana yang paling tepat untuk mendecode kesalahan bingkai data SPI/CAN? Kunci: Logic analyzer (atau osiloskop dengan dekoder protokol).</p>
  <h4>Batas Cakupan</h4><p>Tidak mengajarkan kalibrasi laboratorium alat ukur terakreditasi.</p>
  <h4>Keterkaitan</h4><p>Mendukung verifikasi latensi Bab 4D dan noise Bab 5A.</p>
  <h4>Kesalahan umum</h4><p>Mencoba mendiagnosis noise PWM 20 kHz atau drop tegangan 2 ms hanya menggunakan multimeter digital genggam.</p>
  </details>
  <details>
  <summary><h3>B. Prosedur Isolasi Masalah: Memotong Loop (Open-Loop Test)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada prosedur isolasi masalah: memotong loop (open-loop test) dalam cakupan Bab 11.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memisahkan masalah sensor, kontroler, atau aktuator dengan memutus sementara umpan balik dan menguji tiap blok mandiri.</p>
  <h4>Poin bahasan</h4><p>Metode divide-and-conquer: uji sinyal sensor manual → uji keluaran kontroler terhadap sinyal simulasi → uji respon aktuator perintah tetap (Bolton, 2019, Ch. 1.5).</p>
  <h4>Definisi &amp; notasi</h4><p>Open-loop injection: memberi perintah PWM tetap (misal 20%) dan mengamati apakah respons sensor naik mulus ke arah benar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika aktuator bergetar saat perintah PWM tetap konstan, masalah berada di mekanik/driver/daya (bukan di kode PID!).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Meja berosilasi keras saat loop posisi aktif. Saat diuji open-loop pada PWM konstan 15%, gerakan ternyata halus tanpa getaran → masalah ada di tuning PID, latensi, atau noise encoder. Latihan: Apa kesimpulan jika saat PWM tetap 15% motor tetap tersendat dan berbunyi kasar? Kunci: Masalah ada pada driver, kabel fase motor, catu daya, atau mekanik seret.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur pengujian papan PCB tingkat komponen SMD.</p>
  <h4>Keterkaitan</h4><p>Menjadi alat diagnostik utama bagi teknisi commissioning.</p>
  <h4>Kesalahan umum</h4><p>Langsung mengubah-ubah angka K_p dan K_i secara acak saat masalah sebenarnya adalah kabel fase motor kendur.</p>
  </details>
  <details>
  <summary><h3>C. Uji Respons Langkah dan Pembacaan Grafik Sinyal</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada uji respons langkah dan pembacaan grafik sinyal dalam cakupan Bab 11.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi kualitas tuning loop dari tiga kurva serempak: setpoint (r), keluaran terukur (y_m), dan perintah aktuator (u).</p>
  <h4>Poin bahasan</h4><p>Cara membaca rise time, overshoot, osilasi teredam, serta apakah sinyal u menabrak batas saturasi 100% (Ogata, 2010, Ch. 5.3; Åström &amp; Murray, 2021, Ch. 11).</p>
  <h4>Definisi &amp; notasi</h4><p>Tanda saturasi: kurva u mendatar rata pada batas atas/bawah sementara error masih besar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu tampilkan kurva u bersama kurva y_m; melihat y_m saja sering menyembunyikan kerja keras berlebihan dari aktuator.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Grafik y_m tampak halus tanpa overshoot, tetapi kurva u bergetar liar antara 10% dan 90% setiap 20 ms karena K_d terlalu tinggi. Dalam 1 jam driver kepanasan. Latihan: Grafik menunjukkan y_m selalu berhenti 3% di bawah setpoint dan u diam di 45% (belum saturasi). Apa penyebab utamanya? Kunci: Suku integral K_i = 0 atau terlalu kecil.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas identifikasi fungsi transfer Bode otomatis.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan data logger ring buffer yang disiapkan di Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Hanya melihat angka akhir di layar tanpa pernah memplot kurva perintah aktuator u(t).</p>
  </details>
  <details>
  <summary><h3>D. Uji Injeksi Galat Terkendali Sebelum Serah Terima</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada uji injeksi galat terkendali sebelum serah terima dalam cakupan Bab 11.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan seluruh pengaman loop (cabut kabel sensor, batas arus, E-stop, watchdog) bereaksi tepat sesuai desain.</p>
  <h4>Poin bahasan</h4><p>Prosedur aman menjalankan uji kegagalan buatan dan mencatat waktu respons deteksi hingga kondisi aman tercapai (VDI 2206, 2021).</p>
  <h4>Definisi &amp; notasi</h4><p>Waktu reaksi pengaman: t_safe = t_daya_terputus - t_galat_terjadi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dokumentasikan bukti log/foto untuk setiap skenario gagal agar status keamanan mesin dapat diaudit di kemudian hari.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kabel encoder dicabut saat motor berputar 300 rpm; firmware mendeteksi kehilangan pulsa dalam 30 ms, mematikan PWM, dan menampilkan kode galat ERR_ENC_LOSS. Latihan: Mengapa uji cabut kabel harus dilakukan pada kecepatan rendah terlebih dahulu? Kunci: Agar tidak menimbulkan hentakan mekanik berbahaya bila proteksi ternyata gagal.</p>
  <h4>Batas Cakupan</h4><p>Bukan prosedur pengujian sertifikasi SIL/PL laboratorium.</p>
  <h4>Keterkaitan</h4><p>Memvalidasi matriks pemutus rantai kegagalan Bab 10E.</p>
  <h4>Kesalahan umum</h4><p>Menghindari uji injeksi galat karena takut mesin rusak di akhir jadwal proyek.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Kesehatan Loop untuk Pemeliharaan Berkala</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada daftar periksa kesehatan loop untuk pemeliharaan berkala dalam cakupan Bab 11.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun indikator praktis agar operator/teknisi dapat menilai penurunan kondisi loop sebelum terjadi kerusakan mendadak.</p>
  <h4>Poin bahasan</h4><p>Pemantauan arus diam, deviasi suhu driver, following error rata-rata, dan tingkat noise pembacaan sensor (Bolton, 2019, Ch. 6.7; Shetty &amp; Kolk, 2011, Ch. 1).</p>
  <h4>Definisi &amp; notasi</h4><p>Baseline kesehatan: rekaman parameter normal saat mesin baru lolos FAT sebagai pembanding masa pakai.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan perbandingan kuartalan antara baseline awal dan kondisi berjalan untuk menjadwalkan pelumasan atau kalibrasi ulang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Arus beban konveyor kosong saat baru adalah 1,1 A; enam bulan kemudian naik ke 1,5 A (+36%) → jadwal pelumasan/penyetelan sabuk segera diaktifkan. Latihan: Sebutkan 1 indikator penurunan kesehatan pada sensor posisi optik. Kunci: Kenaikan frekuensi noise lonjakan kecil atau peringatan encoder index hilang.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas platform analitik prediktif berbasis cloud.</p>
  <h4>Keterkaitan</h4><p>Menutup bagian metodologi sebelum masuk ke latihan &amp; 4 studi kasus nyata di Bab 12-16.</p>
  <h4>Kesalahan umum</h4><p>Menunggu mesin berhenti total (breakdown) tanpa pernah mencatat perubahan tren arus atau error posisi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Latihan Terhitung Rantai Sensor-Kontroler-Aktuator</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih pembaca mengerjakan lima perhitungan inti yang paling sering muncul saat mendesain loop mesin tunggal.</p>
  <details>
  <summary><h3>A. Latihan Konversi Rantai Satuan: Beban ke Hitungan ADC dan PWM</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada latihan konversi rantai satuan: beban ke hitungan adc dan pwm dalam cakupan Bab 12.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung nilai digital eksak sepanjang rantai pengukuran tekanan dan perintah katup proporsional.</p>
  <h4>Poin bahasan</h4><p>Konversi bar → mA → V → ADC 12-bit → % error → % PWM dengan offset nol dan faktor skala penuh (Fraden, 2016, Ch. 2; Bolton, 2019, Ch. 4.3).</p>
  <h4>Definisi &amp; notasi</h4><p>Sensor 4-20 mA (0-16 bar), resistor shunt 150 Ω (0,6-3,0 V), ADC 12-bit V_ref = 3,3 V.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung tegangan pada tekanan target, lalu konversi ke hitungan ADC = (V / V_ref) × 4.095.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada tekanan 8 bar (tengah rentang), I = 12 mA, V = 1,80 V, sehingga hitungan ADC = (1,80/3,3)×4.095 = 2.234. Latihan: Hitung hitungan ADC untuk tekanan 0 bar (4 mA) dan 16 bar (20 mA). Kunci: 0 bar → 0,6 V → 745 hitungan; 16 bar → 3,0 V → 3.723 hitungan.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada rantai sinyal tunak bebas noise.</p>
  <h4>Keterkaitan</h4><p>Melatih langsung rumus Bab 1C dan Bab 2B.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rentang penuh 0-4.095 untuk sensor 0,6-3,0 V sehingga skala tekanan meleset jauh.</p>
  </details>
  <details>
  <summary><h3>B. Latihan Anggaran Latensi dan Batas Frekuensi Silang</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada latihan anggaran latensi dan batas frekuensi silang dalam cakupan Bab 12.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung total tunda waktu loop dan menentukan bandwidth tertutup maksimum agar margin fase aman.</p>
  <h4>Poin bahasan</h4><p>Penjumlahan tunda sensor, filter digital EMA, komunikasi bus, ZOH, komputasi, dan aktuator (Franklin et al., 2019, Ch. 6; Åström &amp; Murray, 2021, Ch. 10).</p>
  <h4>Definisi &amp; notasi</h4><p>Δφ = 360° · f_c · τ_total.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan kehilangan fase terhadap batas aman 15°; bila terlampaui, usulkan 1 pemangkasan tunda terbesar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sensor 0,8 ms + filter EMA 2,0 ms + CAN 1,0 ms + ZOH 0,5 ms + CPU 0,2 ms + aktuator 1,5 ms = 6,0 ms. Pada f_c = 12 Hz, Δφ = 360×12×0,006 = 25,9° (terlalu besar!). Latihan: Jika filter EMA dipangkas ke 0,5 ms dan CAN diganti SPI 0,1 ms, berapa τ_total dan Δφ baru? Kunci: τ_total = 3,6 ms; Δφ = 15,6° (mendekati aman).</p>
  <h4>Batas Cakupan</h4><p>Tidak menyertakan perhitungan plot Bode penuh.</p>
  <h4>Keterkaitan</h4><p>Menguji penguasaan materi Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan lag ZOH sebesar 0,5·T_s saat menaikkan periode sampling.</p>
  </details>
  <details>
  <summary><h3>C. Latihan Sizing Motor DC/Servo dan Verifikasi Torsi RMS</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada latihan sizing motor dc/servo dan verifikasi torsi rms dalam cakupan Bab 12.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan torsi puncak, torsi RMS, dan rasio gearbox untuk menggerakkan meja vertikal berprofil siklus berulang.</p>
  <h4>Poin bahasan</h4><p>Pemodelan beban gravitasi, percepatan, gesekan, serta perhitungan siklus 5 detik (Bolton, 2019, Ch. 9.9; Shetty &amp; Kolk, 2011, Ch. 1).</p>
  <h4>Definisi &amp; notasi</h4><p>τ_RMS = √[Σ(τ_i² · t_i) / Σ t_i].</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa baik syarat puncak maupun syarat RMS dengan faktor keamanan 1,4×.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Siklus 5 s: naik cepat (τ=1,5 N·m, 1 s), tahan diam atas (τ=0,6 N·m, 2 s), turun lambat (τ=0,3 N·m, 1 s), diam bawah (τ=0,6 N·m, 1 s). τ_RMS = √[(2,25+0,72+0,09+0,36)/5] = √0,684 = 0,827 N·m. Latihan: Tentukan torsi kontinu motor minimum dengan margin 1,25× (atau SF 1,4). Kunci: 0,827×1,25 = 1,03 N·m (dengan SF 1,4 → 1,16 N·m).</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung penurunan torsi motor pada ketinggian/suhu tinggi ekstrem.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 6A-6B.</p>
  <h4>Kesalahan umum</h4><p>Lupa bahwa menahan beban vertikal diam tetap memakan torsi dan arus pemanas I²R jika tidak ada rem penahan.</p>
  </details>
  <details>
  <summary><h3>D. Latihan Menentukan Filter RC Anti-Aliasing dan Slew Rate</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada latihan menentukan filter rc anti-aliasing dan slew rate dalam cakupan Bab 12.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung nilai komponen R-C untuk menekan riak PWM 20 kHz tanpa memakan margin fase pada loop 15 Hz.</p>
  <h4>Poin bahasan</h4><p>Pemilihan f_c antara 5-10× bandwidth loop dan ≤ f_s/4, lalu hitung C dari nilai R standar (Alciatore, 2019, Ch. 5; Bolton, 2019, Ch. 3.4).</p>
  <h4>Definisi &amp; notasi</h4><p>f_c = 1 / (2·π·R·C).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih R sekitar 1-10 kΩ agar arus beban rendah namun noise termal tetap kecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bandwidth loop 15 Hz, f_s = 1 kHz → target f_c ≈ 150 Hz. Dengan R = 10 kΩ, C = 1/(2π×10.000×150) = 106 nF (pilih nilai standar 100 nF → f_c = 159 Hz). Latihan: Berapa lag fase filter tersebut pada frekuensi silang 15 Hz? Kunci: arctan(15/159) = 5,4° (sangat kecil dan aman!).</p>
  <h4>Batas Cakupan</h4><p>Hanya menggunakan filter pasif orde satu.</p>
  <h4>Keterkaitan</h4><p>Menguatkan pemahaman Bab 5B.</p>
  <h4>Kesalahan umum</h4><p>Memilih resistor 1 MΩ yang sangat rentan menangkap interferensi kapasitif lingkungan mesin.</p>
  </details>
  <details>
  <summary><h3>E. Latihan Identifikasi Akar Masalah dari Gejala Fault Propagation</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada latihan identifikasi akar masalah dari gejala fault propagation dalam cakupan Bab 12.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis tiga skenario gangguan lapangan dan menentukan pemutus rantai kegagalan yang paling tepat.</p>
  <h4>Poin bahasan</h4><p>Studi kasus mini: encoder lepas, arus motor naik perlahan tiap bulan, dan MCU reset saat solenoid aktif (VDI 2206, 2021; Bolton, 2019, Ch. 1.5).</p>
  <h4>Definisi &amp; notasi</h4><p>Diagnosis berjenjang: gejala → domain penyebab → mekanisme rambatan → barrier SW &amp; HW.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pisahkan gejala sesaat dari penyebab akar mekanik/elektrik yang sebenarnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Gejala 'motor tersendat saat solenoid menutup': akar = jatuh tegangan rel 24 V + absence dioda flyback; barrier = dioda flyback + pemisahan catu daya/kapasitor hold-up. Latihan: Tentukan akar dan barrier untuk gejala 'suhu pemanas melambung sampai sekering termal putus meski setpoint 80 °C'. Kunci: Akar = sensor suhu putus/lepas (bacaan rendah palsu); barrier SW = deteksi out-of-range/stuck, barrier HW = thermal cutoff.</p>
  <h4>Batas Cakupan</h4><p>Menutup latihan Bab 12 sebelum masuk ke empat studi kasus mesin lengkap di Bab 13-16.</p>
  <h4>Keterkaitan</h4><p>Menguji penerapan menyeluruh Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Langsung mengganti papan MCU saat gejala sebenarnya dipicu oleh beban mekanik macet atau dioda flyback hilang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Studi Kasus 1: Sinkronisasi Rol pada Mesin Cetak</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah loop kontrol kecepatan dan tegangan kertas (web tension) pada mesin cetak gulung berkecepatan tinggi.</p>
  <details>
  <summary><h3>A. Tuntutan Akurasi Registrasi dan Ketegangan Kertas</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada tuntutan akurasi registrasi dan ketegangan kertas dalam cakupan Bab 13.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan batas kesalahan posisi cetak antar-warna serta menjaga tarikan kertas agar tidak putus atau mengkerut.</p>
  <h4>Poin bahasan</h4><p>Parameter kecepatan web 2,0 m/s, toleransi registrasi warna ±0,2 mm, dan rentang ketegangan kertas 40-80 N (Bolton, 2019, Ch. 1.7; Åström &amp; Murray, 2021, Ch. 1).</p>
  <h4>Definisi &amp; notasi</h4><p>Error registrasi: selisih fase posisi antar-silinder cetak dalam satuan mm.</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversi batas waktu dari batas jarak pada kecepatan web: t_tol = Δx / v_web.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada kecepatan web v = 2,0 m/s dan toleransi registrasi ±0,2 mm, toleransi waktu maksimum hanyalah t_tol = 0,0002 / 2,0 = 0,10 ms (100 μs)! Latihan: Jika kecepatan cetak diturunkan menjadi 1,0 m/s, berapa batas waktu toleransinya? Kunci: 0,20 ms (200 μs).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kimia tinta cetak atau mekanisme pengeringan UV.</p>
  <h4>Keterkaitan</h4><p>Membuka rangkaian 4 studi kasus nyata pada Bab 13-16.</p>
  <h4>Kesalahan umum</h4><p>Mengira kontrol kecepatan rata-rata cukup untuk menjamin keselarasan antar-warna tanpa pemantauan fase tanda registrasi.</p>
  </details>
  <details>
  <summary><h3>B. Rantai Sensor: Encoder Rol dan Load Cell Dancer</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada rantai sensor: encoder rol dan load cell dancer dalam cakupan Bab 13.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih penempatan sensor posisi rol (encoder resolusi tinggi) dan sensor tegangan kertas (load cell/lengan dancer).</p>
  <h4>Poin bahasan</h4><p>Perbandingan respons cepat lengan dancer mekanik vs pembacaan kaku load cell pada perubahan diameter gulungan (Fraden, 2016, Ch. 9; Bolton, 2019, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>Perubahan jari-jari gulungan R(t) menyebabkan hubungan kecepatan linier dan torsi berubah terus: τ = T_web · R(t).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan sinyal encoder rol utama sebagai referensi kecepatan garis (master) dan load cell untuk trim koreksi halus tegangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat gulungan penuh (R = 0,25 m) ketegangan 60 N butuh torsi 15 N·m; saat hampir habis (R = 0,05 m), torsi yang sama hanya 3,0 N·m (turun 5×!). Latihan: Bila kecepatan linier kertas tetap 2,0 m/s, berapa laju putar rol saat R = 0,25 m vs R = 0,05 m? Kunci: 8 rad/s (76 rpm) vs 40 rad/s (382 rpm).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain struktur lengan dancer secara rinci.</p>
  <h4>Keterkaitan</h4><p>Menerapkan konsep skala dinamis Bab 1C dan Bab 2D.</p>
  <h4>Kesalahan umum</h4><p>Memakai satu nilai gain K_p tetap sepanjang pengosongan gulungan tanpa memperhitungkan perubahan jari-jari 5×.</p>
  </details>
  <details>
  <summary><h3>C. Anggaran Latensi Sinkronisasi Antar-Silinder</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada anggaran latensi sinkronisasi antar-silinder dalam cakupan Bab 13.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan keterlambatan komunikasi dan pembacaan sensor tanda registrasi tidak melewati batas 100 μs.</p>
  <h4>Poin bahasan</h4><p>Penggunaan interupsi hardware capture untuk sensor mata optik tanda cetak dan pembacaan encoder kuadratur langsung (Alciatore, 2019, Ch. 7-8).</p>
  <h4>Definisi &amp; notasi</h4><p>Metode input capture: penguncian nilai hitungan encoder oleh hardware tepat saat tepi pulsa tanda registrasi muncul.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hindari pembacaan polling berbasis software untuk sinyal tanda cetak kecepatan tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika software terlambat merespons selama 0,25 ms pada web 2,0 m/s, kesalahan ukur mencapai 0,50 mm (2,5× batas toleransi!). Input capture hardware menekan jitter menjadi kurang dari 1 μs (0,002 mm). Latihan: Berapa mm kesalahan jika latensi baca sensor 50 μs pada v = 2,0 m/s? Kunci: 0,10 mm.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas arsitektur fieldbus sinkron waktu EtherCAT penuh.</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung analisis latensi Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Mengirim sinyal tanda cetak melalui bus serial lambat yang menambah jeda acak antar-siklus.</p>
  </details>
  <details>
  <summary><h3>D. Sizing Motor Penggulung dan Perlindungan Putus Kertas</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada sizing motor penggulung dan perlindungan putus kertas dalam cakupan Bab 13.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung torsi puncak saat akselerasi gulungan penuh serta deteksi putus kertas (web break).</p>
  <h4>Poin bahasan</h4><p>Inersia gulungan kertas besar J = ½·m·R², kebutuhan torsi pengereman, dan alarm turunnya tegangan mendadak (Bolton, 2019, Ch. 9.9).</p>
  <h4>Definisi &amp; notasi</h4><p>Web break: kondisi tegangan jatuh mendekati nol saat motor penggulung tetap berputar cepat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pasang batas kecepatan lebih (overspeed cutoff) dan henti cepat saat load cell membaca kurang dari 5 N selama lebih dari 100 ms.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Gulungan penuh bermassa 40 kg dan jari-jari 0,25 m memiliki J = 0,5×40×0,0625 = 1,25 kg·m². Untuk percepatan sudut α = 2 rad/s², dibutuhkan torsi inersia τ = 2,5 N·m di luar torsi tegangan 15 N·m. Latihan: Berapa torsi total percepatan gulungan tersebut? Kunci: 17,5 N·m.</p>
  <h4>Batas Cakupan</h4><p>Hanya menganalisis satu unit penggulung utama.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 6A dan Bab 10A.</p>
  <h4>Kesalahan umum</h4><p>Menentukan motor penggulung hanya dari kecepatan kosong tanpa memasukkan inersia gulungan penuh.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Verifikasi Loop Mesin Cetak</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada ringkasan verifikasi loop mesin cetak dalam cakupan Bab 13.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun kriteria uji cetak uji coba pada kecepatan rendah hingga kecepatan penuh 2,0 m/s.</p>
  <h4>Poin bahasan</h4><p>Uji keselarasan warna ±0,2 mm selama 500 m kertas, uji ramp start/stop tanpa kerut, dan simulasi kertas putus (VDI 2206, 2021).</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria lulus: 98% sampel registrasi dalam ±0,2 mm; mesin berhenti aman kurang dari 1,5 s saat web break.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rekam error registrasi dan arus motor bersama di ring buffer selama perubahan diameter gulungan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pengukuran 50 titik sepanjang 500 m menunjukkan deviasi maksimum 0,14 mm pada kecepatan 2,0 m/s (lulus batas ±0,2 mm). Latihan: Sebutkan 1 penyebab jika deviasi membesar hanya saat diameter gulungan mengecil. Kunci: Perubahan rasio inersia dan gain efektif loop akibat R mengecil.</p>
  <h4>Batas Cakupan</h4><p>Menutup Studi Kasus 1.</p>
  <h4>Keterkaitan</h4><p>Menjadi pembanding kecepatan tinggi untuk konveyor closed-loop di Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menyetujui hasil cetak hanya pada mode pelan 0,2 m/s lalu langsung menaikkan ke 2,0 m/s tanpa pengujian transisi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Studi Kasus 2: Konveyor Closed-Loop Berbeban Berubah</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas loop kecepatan tertutup konveyor pabrik yang mampu menjaga jarak antar-produk tetap konstan walau beban berfluktuasi tajam.</p>
  <details>
  <summary><h3>A. Spesifikasi Kecepatan Konstan dan Beban Kejut</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada spesifikasi kecepatan konstan dan beban kejut dalam cakupan Bab 14.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan kecepatan kerja, batas droop saat barang dijatuhkan, dan waktu pemulihan kecepatan.</p>
  <h4>Poin bahasan</h4><p>Target v = 0,60 ± 0,015 m/s (±2,5%), beban 0-25 kg mendadak, waktu pulih ≤0,35 s (Bolton, 2019, Ch. 1.7; Ogata, 2010, Ch. 5).</p>
  <h4>Definisi &amp; notasi</h4><p>Droop maksimum: penurunan kecepatan sesaat (%) tepat ketika beban kejut masuk.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan loop kecepatan PI dengan anti-windup dan pemantauan arus motor untuk mendeteksi sabuk selip.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika barang 15 kg dijatuhkan ke konveyor, kecepatan turun dari 0,60 m/s ke 0,56 m/s (droop 6,7%), lalu pulih ke 0,60 m/s dalam 0,28 s (memenuhi ≤0,35 s). Latihan: Hitung rentang kecepatan aman bila toleransi tunak ±2,5% dari 0,60 m/s. Kunci: 0,585 hingga 0,615 m/s.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas tata letak sistem konveyor antar-gedung.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 8C (loop kecepatan).</p>
  <h4>Kesalahan umum</h4><p>Mengira motor induksi AC tanpa inverter dan tanpa umpan balik kecepatan sanggup menahan kecepatan konstan pada beban kejut.</p>
  </details>
  <details>
  <summary><h3>B. Penempatan Sensor Kecepatan: Poros Motor vs Roller Ekor</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada penempatan sensor kecepatan: poros motor vs roller ekor dalam cakupan Bab 14.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis kompromi antara kestabilan pembacaan di motor dan pendeteksian selip sabuk di roller non-penggerak.</p>
  <h4>Poin bahasan</h4><p>Penerapan dual-sensor sederhana: encoder motor untuk loop kontrol cepat dan sensor pulsa roller ekor untuk deteksi selip (Åström &amp; Murray, 2021, Ch. 14).</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio selip: slip = (v_motor - v_sabuk) / v_motor × 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Picu peringatan perawatan sabuk bila slip melebihi 3-5% secara berulang selama beban normal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kecepatan teoritis motor setara 0,62 m/s, sementara sensor roller ekor membaca 0,57 m/s → slip = (0,62-0,57)/0,62 = 8,1% (sabuk kendor, wajib dikencangkan!). Latihan: Jika tidak ada sensor roller ekor, risiko apa yang tersembunyi? Kunci: Motor berputar normal tetapi barang tertinggal tanpa ada alarm selip.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan elastisitas viskoelastik sabuk karet.</p>
  <h4>Keterkaitan</h4><p>Menerapkan konsep kolokasi Bab 2E.</p>
  <h4>Kesalahan umum</h4><p>Memasang satu-satunya encoder di roller yang licin tanpa alur karet sehingga pembacaan sering melompat.</p>
  </details>
  <details>
  <summary><h3>C. Sizing Motor Gearbox dan Verifikasi Efisiensi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada sizing motor gearbox dan verifikasi efisiensi dalam cakupan Bab 14.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan torsi kontinu, torsi puncak percepatan, dan rasio gearbox untuk konveyor beban 25 kg.</p>
  <h4>Poin bahasan</h4><p>Perhitungan gaya gesek sabuk-pelat (μ = 0,25), gaya percepatan, serta torsi pada drum Ø100 mm (Bolton, 2019, Ch. 8-9).</p>
  <h4>Definisi &amp; notasi</h4><p>Torsi drum: τ_drum = F_total · R_drum (dengan R_drum = 0,05 m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih motor BLDC + gearbox planetary/worm sesuai titik kerja kecepatan 115 rpm pada drum.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Beban total (sabuk + barang) m = 35 kg, μ = 0,25, percepatan start 0,5 m/s². F_total = 35×(0,5 + 0,25×9,81) = 103,3 N → τ_drum = 103,3×0,05 = 5,17 N·m. Dengan gearbox N = 20 (η = 0,85), torsi motor = 5,17/(20×0,85) = 0,304 N·m pada 2.300 rpm. Latihan: Berapa daya mekanik kontinu saat jelajah (a=0)? Kunci: F = 85,8 N; P = 85,8×0,60 = 51,5 W.</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung tegangan sabuk atau kekuatan poros drum.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 6A-6C.</p>
  <h4>Kesalahan umum</h4><p>Lupa memasukkan gesekan sabuk dengan pelat geser bawah (sliding bed) sehingga ukuran motor kurang tenaga.</p>
  </details>
  <details>
  <summary><h3>D. Tuning PI Loop Kecepatan dan Filter Noise Arus</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada tuning pi loop kecepatan dan filter noise arus dalam cakupan Bab 14.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghilangkan getaran pada kecepatan rendah serta menjaga pulih cepat setelah beban kejut.</p>
  <h4>Poin bahasan</h4><p>Pengaturan laju sampling 200 Hz, filter kecepatan EMA, anti-windup batas arus 100%, serta verifikasi suhu driver (Alciatore, 2019, Ch. 8; Ogata, 2010, Ch. 8).</p>
  <h4>Definisi &amp; notasi</h4><p>Kontrol PI kecepatan tanpa suku D untuk menghindari penguatan noise pulsa encoder.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji bertahap pada beban 0 kg, 12 kg, dan 25 kg sebelum mengunci konstanta PI.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat filter kecepatan terlalu berat (α = 0,05), loop terasa lamban dan droop membengkak menjadi 14%. Saat disetel α = 0,25, noise tetap halus dan droop turun kembali ke 6%. Latihan: Berapa periode sampel jika loop kecepatan berjalan pada 200 Hz? Kunci: T_s = 5 ms.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup tuning 1 sumbu kecepatan.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 3B dan Bab 5B.</p>
  <h4>Kesalahan umum</h4><p>Mengaktifkan K_d besar pada sinyal encoder konveyor yang kasar sehingga gearbox berbunyi berisik.</p>
  </details>
  <details>
  <summary><h3>E. Fault Propagation: Barang Macet dan Penanganan Aman</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada fault propagation: barang macet dan penanganan aman dalam cakupan Bab 14.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah sabuk terbakar atau driver rusak saat produk tersangkut di rel pengarah.</p>
  <h4>Poin bahasan</h4><p>Deteksi lonjakan arus bertahan lama (jam/stall timeout), penonaktifan teratur, dan peringatan operator (VDI 2206, 2021).</p>
  <h4>Definisi &amp; notasi</h4><p>Stall timeout: bila I_motor lebih dari 90% I_max dan v_aktual kurang dari 0,05 m/s selama lebih dari 0,5 s → trip FAULT.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan mekanisme reset mengharuskan konfirmasi operator setelah hambatan fisik dibersihkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kotak tersangkut di ujung; arus melesat ke 5,5 A (batas 6,0 A) dan kecepatan jatuh ke 0 m/s. Setelah 0,5 s kontroler mematikan driver, mencegah panas berlebih kumparan. Latihan: Mengapa fitur auto-restart berulang berbahaya pada konveyor macet? Kunci: Bisa merusak produk berulang kali atau membahayakan tangan operator yang sedang membersihkan macet.</p>
  <h4>Batas Cakupan</h4><p>Menutup Studi Kasus 2.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 10B ke sistem nyata.</p>
  <h4>Kesalahan umum</h4><p>Mematikan batas stall timeout agar konveyor tidak sering menampilkan alarm saat beban berat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Studi Kasus 3: Pengaturan Posisi Presisi Satu Sumbu</h2></summary>
<p><strong>Catatan:</strong> Bab ini mendemonstrasikan perancangan lengkap loop posisi tertutup pada aktuator ballscrew untuk penempatan komponen elektronik.</p>
  <details>
  <summary><h3>A. Spesifikasi Posisi, Kecepatan, dan Profil Gerak</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada spesifikasi posisi, kecepatan, dan profil gerak dalam cakupan Bab 15.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan target langkah 100 mm dalam 0,30 s dengan repeatabilitas ±15 μm dan overshoot ≤5%.</p>
  <h4>Poin bahasan</h4><p>Pemilihan profil gerak S-curve/trapesium terbatas percepatan untuk meredam getaran ujung lengan (Bolton, 2019, Ch. 8.9; Franklin et al., 2019, Ch. 4).</p>
  <h4>Definisi &amp; notasi</h4><p>Resolusi target: ≤3 μm/hitungan (aturan 1/5 dari toleransi ±15 μm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan profil kecepatan puncak berada dalam batas kecepatan kritis ballscrew.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ballscrew lead 5 mm dengan encoder 2.000 PPR kuadratur (CPR = 8.000) menghasilkan resolusi 5.000/8.000 = 0,625 μm/hitungan (jauh lebih halus dari 3 μm). Latihan: Berapa putaran motor untuk menempuh langkah 100 mm? Kunci: 100/5 = 20 putaran (160.000 hitungan).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas interpolasi gerak multi-sumbu G-code CNC.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 7A dan Bab 8D.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan spesifikasi langkah panjang tanpa menyertakan waktu settling di pita ±15 μm.</p>
  </details>
  <details>
  <summary><h3>B. Arsitektur Dual-Loop Posisi (Encoder Motor + Skala Linier)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada arsitektur dual-loop posisi (encoder motor + skala linier) dalam cakupan Bab 15.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan kapan skala linier optik tambahan diperlukan di atas encoder motor untuk menghapus error pitch sekrup.</p>
  <h4>Poin bahasan</h4><p>Kombinasi loop kecepatan cepat dari encoder motor (stabilitas) dan koreksi posisi halus dari skala linier beban (akurasi) (Åström &amp; Murray, 2021, Ch. 14).</p>
  <h4>Definisi &amp; notasi</h4><p>Error pitch ballscrew: penyimpangan posisi kumulatif akibat ketidaksempurnaan ulir (misal ±23 μm/300 mm untuk kelas C5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila toleransi absolut lebih ketat dari error pitch sekrup, tambahkan skala linier kaca/magnetik pada kereta beban.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Encoder motor mengira meja sudah maju 200,000 mm, padahal skala linier beban membaca 199,975 mm karena mulur termal sekrup 25 μm. Loop luar mengoreksi sisa 25 μm secara otomatis. Latihan: Mengapa encoder motor tetap dipertahankan walau sudah ada skala linier? Kunci: Untuk menjaga stabilitas loop kecepatan tanpa terpengaruh backlash/kelenturan sekrup.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan sensor interferometri laser.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan langsung konsep Bab 2E.</p>
  <h4>Kesalahan umum</h4><p>Menonaktifkan encoder motor dan menutup loop kecepatan ber-gain tinggi langsung dari skala linier di ujung transmisi longgar.</p>
  </details>
  <details>
  <summary><h3>C. Loop Cascade Arus-Kecepatan-Posisi dan Feedforward</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada loop cascade arus-kecepatan-posisi dan feedforward dalam cakupan Bab 15.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun laju eksekusi tiga tingkat dan penalaan feedforward agar tracking error minimal selama gerak cepat.</p>
  <h4>Poin bahasan</h4><p>Loop arus 16 kHz, loop kecepatan 2 kHz, loop posisi 500 Hz, ditambah feedforward kecepatan 90% (Franklin et al., 2019, Ch. 4; Ogata, 2010, Ch. 8).</p>
  <h4>Definisi &amp; notasi</h4><p>Following error alarm: dipicu jika |e_pos| lebih dari 0,5 mm selama lebih dari 20 ms.</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat kurva e_pos sepanjang profil trapesium untuk memverifikasi kinerja feedforward.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Penambahan feedforward kecepatan memangkas lag pelacakan puncak dari 1,4 mm menjadi 0,15 mm sehingga waktu settling setelah berhenti berkurang dari 95 ms menjadi 25 ms. Latihan: Mengapa waktu settling berkurang saat lag pelacakan diperkecil? Kunci: Karena saat perintah berhenti, energi sisa yang harus diserap integrator jauh lebih kecil.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain notch filter otomatis peredam resonansi rangka.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 8A dan Bab 8E secara utuh.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan K_p loop posisi secara agresif tanpa feedforward sehingga muncul overshoot dan getaran rangka.</p>
  </details>
  <details>
  <summary><h3>D. Prosedur Homing Presisi dan Batas Perjalanan Aman</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada prosedur homing presisi dan batas perjalanan aman dalam cakupan Bab 15.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan urutan penemuan titik nol berulang dan pemasangan limit switch keras maupun lunak.</p>
  <h4>Poin bahasan</h4><p>Homing 2 tahap (ke switch kasar lalu mundur lambat ke pulsa indeks Z), soft-limit SW, dan hard-limit HW (Alciatore, 2019, Ch. 9; VDI 2206, 2021).</p>
  <h4>Definisi &amp; notasi</h4><p>Jarak aman: hard-limit switch dipasang di luar soft-limit, dan stopper mekanik dipasang di luar hard-limit.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan arah mundur homing menuju pulsa indeks Z selalu konsisten satu arah untuk menghindari hysteresis switch.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Rentang kerja berguna 0-300 mm. Soft-limit disetel di -1 mm dan +301 mm; hard-limit NC di -4 mm dan +304 mm; stopper karet keras di -8 mm dan +308 mm. Latihan: Jika kecepatan homing tahap 2 adalah 2 mm/s dan pembacaan indeks Z setiap 5 mm (1 putaran), berapa jarak mundur maksimum untuk menemukan Z? Kunci: Kurang dari 5 mm (waktu ≤2,5 s).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sensor absolut multi-turn baterai.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 10E.</p>
  <h4>Kesalahan umum</h4><p>Menjadikan sakelar limit ujung langsung sebagai referensi titik nol akhir tanpa pulsa indeks Z.</p>
  </details>
  <details>
  <summary><h3>E. Verifikasi Repeatabilitas dan Uji Drift Suhu</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada verifikasi repeatabilitas dan uji drift suhu dalam cakupan Bab 15.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan keandalan penempatan memakai indikator dial eksternal dan pengujian pemanasan 1 jam.</p>
  <h4>Poin bahasan</h4><p>Uji 20 siklus bolak-balik pada 3 titik lintasan, pengukuran 3σ repeatabilitas, dan pencatatan perubahan posisi akibat panas sekrup (Bolton, 2019, Ch. 6.8).</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria lulus: 3σ ≤ 15 μm, overshoot ≤ 5%, settling time ≤ 40 ms.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan posisi di menit ke-0 (dingin) dan menit ke-60 (hangat) untuk mendeteksi pemuaian termal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Hasil uji dingin menunjukkan error rata-rata +2 μm dengan 3σ = 8 μm (lulus). Setelah 60 menit gerak cepat tanpa henti, sekrup memuai +18 μm di ujung 300 mm sehingga diperlukan pemanasan singkat (warm-up) atau skala linier. Latihan: Jika 3σ terukur 18 μm, apakah syarat ±15 μm terpenuhi? Kunci: Belum terpenuhi; perlu periksa kekakuan kopling, noise, dan tuning.</p>
  <h4>Batas Cakupan</h4><p>Menutup Studi Kasus 3.</p>
  <h4>Keterkaitan</h4><p>Menuju studi kasus domain fluida pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menguji repeatabilitas hanya satu arah sehingga backlash mekanik tidak pernah tampak.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Studi Kasus 4: Pengaturan Tekanan Tertutup pada Mesin Uji</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas perancangan loop tekanan udara proporsional untuk pengujian kebocoran kemasan dan komponen industri.</p>
  <details>
  <summary><h3>A. Spesifikasi Tekanan Uji, Rentang Kerja, dan Stabilitas</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada spesifikasi tekanan uji, rentang kerja, dan stabilitas dalam cakupan Bab 16.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan target tekanan 0,5-6,0 bar dengan kestabilan ±0,03 bar dan waktu naik ≤2,0 s tanpa overshoot berbahaya.</p>
  <h4>Poin bahasan</h4><p>Kebutuhan volume ruang uji 0,5 L, pasokan udara masuk 8 bar kering tersaring, serta batas safety relief 7,0 bar (Bolton, 2019, Ch. 7.2; Ogata, 2010, Ch. 4.3).</p>
  <h4>Definisi &amp; notasi</h4><p>Overshoot maksimum yang diizinkan: ≤0,10 bar agar produk uji tidak rusak atau bocor palsu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan pengisian bertahap (ramp) saat memasuki tekanan uji untuk meredam lonjakan kompresi udara.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk mencapai 4,00 bar dalam 1,5 s tanpa lonjakan, setpoint dinaikkan linier 2,67 bar/detik (≈0,027 bar per siklus 10 ms). Latihan: Hitung batas kestabilan persen saat target kerja 3,00 bar ± 0,03 bar. Kunci: ±1,0%.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas standar pengujian kebocoran medis ISO 11607 penuh.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan konsep fluida Bab 9A.</p>
  <h4>Kesalahan umum</h4><p>Memberikan perintah langkah langsung 0 ke 6 bar pada katup besar sehingga tekanan melonjak ke 7,2 bar.</p>
  </details>
  <details>
  <summary><h3>B. Rantai Sensor Tekanan 4-20 mA dan Filter Noise</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada rantai sensor tekanan 4-20 ma dan filter noise dalam cakupan Bab 16.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih transduser tekanan 0-10 bar, shunt 150 Ω, dan filter anti-noise yang tidak memperlambat loop.</p>
  <h4>Poin bahasan</h4><p>Perhitungan resolusi ADC 12-bit, penempatan sensor jauh dari turbulensi saluran masuk, serta proteksi overpressure (Fraden, 2016, Ch. 11; Bolton, 2019, Ch. 2.6).</p>
  <h4>Definisi &amp; notasi</h4><p>Resolusi fisik: 10 bar pada rentang 0,6-3,0 V (2.978 hitungan ADC 12-bit) ≈ 0,0034 bar/hitungan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan resolusi ADC ≤ 1/5 toleransi (0,0034 ≤ 0,006 bar, terpenuhi!).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pemasangan filter RC 15 Hz menekan riak listrik pompa namun hanya menambah lag fase kecil pada bandwidth loop tekanan 1 Hz (arctan(1/15) = 3,8°). Latihan: Berapa nilai tegangan keluaran shunt 150 Ω pada tekanan uji 4,0 bar? Kunci: I = 4 + (4/10)×16 = 10,4 mA → V = 0,0104×150 = 1,56 V.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sensor tekanan absolut referensi vakum.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 2B-2C dan Bab 9B.</p>
  <h4>Kesalahan umum</h4><p>Memasang sensor 0-10 bar tepat di depan lubang semprotan katup masuk sehingga terpapar tekanan dinamis palsu.</p>
  </details>
  <details>
  <summary><h3>C. Aktuator Katup Proporsional dan Relief Valve Independen</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada aktuator katup proporsional dan relief valve independen dalam cakupan Bab 16.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memadukan katup proporsional 3/2 (isi dan buang) dengan katup pengaman mekanik agar tekanan selalu terkendali.</p>
  <h4>Poin bahasan</h4><p>Kebutuhan jalur pembuangan (exhaust) agar tekanan dapat diturunkan dengan cepat saat overshoot atau selesai uji (Bolton, 2019, Ch. 7.6).</p>
  <h4>Definisi &amp; notasi</h4><p>Relief valve mekanik disetel 7,0 bar (lebih tinggi dari kerja maks 6,0 bar namun di bawah batas pecah ruang uji 10 bar).</p>
  <h4>Rumus &amp; prosedur</h4><p>Sediakan sinyal dither kecil bila katup proporsional menunjukkan lonjakan buka akibat gesekan statis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika hanya memakai katup pengisi 2/2 tanpa pembuangan proporsional, saat tekanan naik ke 4,15 bar kontroler tidak bisa menurunkannya kembali ke 4,00 bar kecuali menunggu bocor. Latihan: Apa syarat wajib sumber pasokan udara sebelum masuk ke katup proporsional? Kunci: Udara kering dan tersaring (filter-regulator-dryer 5 μm) agar partikel tidak menyumbat spool.</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung ukuran orifice katup sonik/subsonik secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 9C-9D.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kualitas udara masuk sehingga uap air dan debu membuat katup proporsional macet dalam beberapa bulan.</p>
  </details>
  <details>
  <summary><h3>D. Loop PI Tekanan, Anti-Windup, dan Deteksi Kebocoran</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada loop pi tekanan, anti-windup, dan deteksi kebocoran dalam cakupan Bab 16.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menala loop tekanan yang halus tanpa suku D dan memisahkan siklus stabilisasi dari siklus ukur penurunan tekanan.</p>
  <h4>Poin bahasan</h4><p>Kontrol PI 100 Hz (T_s = 10 ms), anti-windup clamping 0-100%, serta jeda isolasi katup saat fase ukur kebocoran (Åström &amp; Murray, 2021, Ch. 11).</p>
  <h4>Definisi &amp; notasi</h4><p>Laju bocor: Δp / Δt (bar/menit) diukur setelah katup pengisi ditutup rapat selama t_ukur.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tahan kontroler dalam status STANDBY saat fase ukur kebocoran agar regulator tidak menutupi kebocoran kecil produk.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada tekanan uji 4,00 bar, ruang diisolasi 10 s; tekanan turun menjadi 3,96 bar → laju bocor 0,04 bar/10 s = 0,24 bar/menit (gagal jika batas ≤0,05 bar/menit). Latihan: Mengapa mengukur kebocoran saat loop PI masih aktif akan gagal? Kunci: Karena katup PI akan terus menambah udara untuk menjaga 4,00 bar sehingga kebocoran kecil tersembunyi.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup metode kalibrasi volume ruang uji terstandar.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 9E dan Bab 3E.</p>
  <h4>Kesalahan umum</h4><p>Mengaktifkan kontroler PI terus-menerus selama fase ukur kebocoran lalu mengira semua produk 100% kedap.</p>
  </details>
  <details>
  <summary><h3>E. Validasi Keamanan Tekanan dan Laporan Uji</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada validasi keamanan tekanan dan laporan uji dalam cakupan Bab 16.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji reaksi saat udara suplai putus, kabel sensor lepas, dan uji paksa katup terbuka penuh.</p>
  <h4>Poin bahasan</h4><p>Verifikasi pembukaan safety relief valve di 7,0 bar, uji cabut kabel 4-20 mA (arus jatuh ke 0 mA → tutup katup &amp; buang udara), serta kestabilan 2 jam (VDI 2206, 2021).</p>
  <h4>Definisi &amp; notasi</h4><p>Kondisi fail-safe tekanan: saat listrik mati, katup kembali oleh pegas ke posisi buang (normally exhaust).</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat hasil 30 siklus uji beruntun untuk membuktikan tidak ada penyimpangan setpoint lebih dari ±0,03 bar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat kabel sensor dicabut, arus jatuh ke 0 mA (kurang dari 3,6 mA), MCU langsung memutus katup isi dan membuka jalur buang dalam 25 ms sehingga tekanan turun ke 0 bar dengan aman. Latihan: Mengapa katup pengisi harus berjenis Normally Closed (NC) saat listrik padam? Kunci: Agar ruang uji tidak terus terisi udara tanpa pengawasan saat kontroler mati.</p>
  <h4>Batas Cakupan</h4><p>Menutup seluruh rangkaian 4 studi kasus di Buku 51.</p>
  <h4>Keterkaitan</h4><p>Menyediakan data pembanding menuju Bab 17 (kesalahan umum lintas kasus).</p>
  <h4>Kesalahan umum</h4><p>Memakai katup pengisi Normally Open (NO) tanpa pengaman mekanik saat listrik padam.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Kesalahan Umum pada Rantai Loop Mesin</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum kesalahan berulang dari keempat studi kasus beserta cara cepat mencegah dan mengenalinya di lapangan.</p>
  <details>
  <summary><h3>A. Salah Menempatkan Sensor atau Mengukur Variabel yang Salah</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada salah menempatkan sensor atau mengukur variabel yang salah dalam cakupan Bab 17.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengingatkan bahwa kontroler tidak dapat memperbaiki proses jika titik ukur sensor tidak mencerminkan kondisi produk.</p>
  <h4>Poin bahasan</h4><p>Perbandingan titik ukur terlalu dekat gangguan/heater vs posisi representatif serta isu non-kolokasi (Fraden, 2016, Ch. 2; Bolton, 2019, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>Kesalahan observabilitas: variabel penting produk tidak terbaca jelas oleh sensor yang dipilih.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tanyakan selalu: 'Apakah jika y_m bernilai tepat di setpoint, produk akhir pasti bermutu benar?'</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Memasang sensor suhu tepat di atas koil pemanas menghasilkan bacaan 120 °C padahal benda kerja di tengah oven baru 75 °C. Latihan: Bagaimana cara memverifikasi posisi sensor terbaik saat commissioning? Kunci: Bandingkan bacaan sensor tetap dengan alat ukur referensi independen di lokasi benda kerja.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penempatan sensor modal getaran struktur.</p>
  <h4>Keterkaitan</h4><p>Mengikat kembali pelajaran Bab 2E, 13B, 14B, dan 16B.</p>
  <h4>Kesalahan umum</h4><p>Memilih posisi sensor hanya karena 'mudah dipasang baut' tanpa memeriksa keterwakilan fisiknya.</p>
  </details>
  <details>
  <summary><h3>B. Mengabaikan Waktu Tunda dan Bandwidth Tersembunyi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada mengabaikan waktu tunda dan bandwidth tersembunyi dalam cakupan Bab 17.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa menaikkan kecepatan loop CPU menjadi percuma bila sensor atau aktuatornya lambat.</p>
  <h4>Poin bahasan</h4><p>Analisis rantai terlemah (bottleneck) pada filter EMA panjang, bus serial lambat, dan aktuator solenoid/pneumatik (Franklin et al., 2019, Ch. 6).</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan rantai terlemah: performa dinamis loop dibatasi oleh elemen paling lambat di dalam lintasan tertutup.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu cetak dan tinjau tabel anggaran latensi 1 halaman sebelum memulai tuning PID.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Loop CPU berjalan 10 kHz (0,1 ms), namun memakai sensor suhu USB/serial dengan pembaruan tiap 200 ms. Mengubah kecepatan CPU menjadi 50 kHz tidak mempercepat loop sedikit pun. Latihan: Jika T_s sensor adalah 50 ms, berapa batas f_c realistis loop tersebut? Kunci: Sekitar 1/(20×0,05) = 1 Hz.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sistem multi-rate control lanjutan.</p>
  <h4>Keterkaitan</h4><p>Menegaskan inti Bab 4A-4E.</p>
  <h4>Kesalahan umum</h4><p>Menumpuk banyak filter digital berbeda (median + moving average + EMA) tanpa menghitung total tunda grupnya.</p>
  </details>
  <details>
  <summary><h3>C. Menganggap Simulasi Ideal Sama dengan Mesin Fisik</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada menganggap simulasi ideal sama dengan mesin fisik dalam cakupan Bab 17.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi fenomena fisik nyata yang sering hilang dari simulasi dasar (gesekan statis, backlash, saturasi, noise).</p>
  <h4>Poin bahasan</h4><p>Daftar celah realitas-ke-model: stiction, dead-time bus, quantisasi ADC, drop tegangan PSU, dan pemuaian termal (Åström &amp; Murray, 2021, Ch. 11; Shetty &amp; Kolk, 2011, Ch. 1).</p>
  <h4>Definisi &amp; notasi</h4><p>Sim-to-real gap: selisih performa antara hasil simulasi komputer dan uji bangku mesin nyata.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu sertakan noise sintetis, batas saturasi driver, dan variasi beban ±20% saat memverifikasi tuning sebelum turun ke mesin.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kontroler di simulasi ideal memberi settling time 10 ms dengan K_d tinggi; di mesin nyata motor langsung bergetar panas dan saturasi karena noise encoder 1 LSB dan backlash 0,03 mm. Latihan: Sebutkan 2 non-linieritas paling umum yang wajib dicatat sebelum commissioning. Kunci: Saturasi aktuator dan gesekan statis (stiction) / backlash.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik domain randomization machine learning.</p>
  <h4>Keterkaitan</h4><p>Menjadi pengingat penting untuk pengguna Buku 50 dan Buku 51.</p>
  <h4>Kesalahan umum</h4><p>Langsung menguji hasil tuning agresif di mesin berdaya penuh tanpa uji bertahap arus terbatas.</p>
  </details>
  <details>
  <summary><h3>D. Menutup Loop Sebelum Subsistem Mandiri Terbukti Sehat</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada menutup loop sebelum subsistem mandiri terbukti sehat dalam cakupan Bab 17.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menekankan disiplin pengujian open-loop setiap blok (sensor, driver, mekanik) sebelum mengaktifkan umpan balik otomatis.</p>
  <h4>Poin bahasan</h4><p>Biaya waktu tinggi ketika mencoba mencari kesalahan kabel fase, arah encoder, dan suara mekanik di dalam mode closed-loop aktif (Alciatore, 2019, Ch. 11).</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan isolasi: satu loop otomatis hanya boleh dinyalakan bila seluruh komponen penyusunnya lulus uji mandiri.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan cek 3 langkah singkat: (1) geser mekanik dengan tangan (mulus?), (2) baca sensor (arah &amp; skala benar?), (3) beri PWM rendah terbuka (gerak searah?).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mengaktifkan loop posisi saat salah satu kabel motor terputus hanya membuat integrator menumpuk hingga 100% dan membahayakan driver saat kabel tersambung kembali. Latihan: Mengapa uji dorong tangan tanpa daya sangat berharga? Kunci: Langsung mengungkap gesekan keras, baut mengunci, atau ketidaksejajaran rel.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup uji keandalan massal di lini produksi.</p>
  <h4>Keterkaitan</h4><p>Memperkuat prosedur Bab 7D dan Bab 11B.</p>
  <h4>Kesalahan umum</h4><p>Langsung menekan tombol AUTO setelah perakitan selesai tanpa memverifikasi tanda umpan balik.</p>
  </details>
  <details>
  <summary><h3>E. Tidak Menyimpan Log Bukti dan Versi Parameter Tuning</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada tidak menyimpan log bukti dan versi parameter tuning dalam cakupan Bab 17.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah hilangnya konfigurasi loop terbaik akibat modifikasi percobaan tanpa pencatatan.</p>
  <h4>Poin bahasan</h4><p>Kebiasaan menyimpan pasangan parameter PID, batas saturasi, versi firmware, dan tangkapan grafik respons langkah (VDI 2206, 2021).</p>
  <h4>Definisi &amp; notasi</h4><p>Golden baseline: rekaman kurva dan berkas parameter resmi terakhir yang terbukti memenuhi semua uji beban.</p>
  <h4>Rumus &amp; prosedur</h4><p>Setiap kali mengubah parameter lebih dari 10%, simpan versi lama sebagai cadangan dan catat alasan serta hasil uji grafiknya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Setelah 2 hari percobaan, teknisi lupa nilai K_i terbaik kemarin yang memberi overshoot hanya 2%. Menyimpan parameter di file konfigurasi terversi mencegah kerugian waktu tersebut. Latihan: Tiga kurva apa yang wajib disimpan dalam satu tangkapan bukti tuning? Kunci: Setpoint r(t), keluaran ukur y_m(t), dan perintah aktuator u(t).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 17 sebelum rangkuman akhir di Bab 18.</p>
  <h4>Keterkaitan</h4><p>Mengikat kembali Bab 3 dan Bab 11C.</p>
  <h4>Kesalahan umum</h4><p>Mengubah angka tuning di memori kontroler langsung saat produksi tanpa mencatat perubahan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Sintesis Rantai Loop dan Peta Pengembangan Lanjutan</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum daftar periksa desain satu loop mesin serta menghubungkan pembaca ke materi kontrol lanjut, sensor khusus, dan sistem keselamatan.</p>
  <details>
  <summary><h3>A. Daftar Periksa Lengkap Desain Satu Loop Mesin</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada daftar periksa lengkap desain satu loop mesin dalam cakupan Bab 18.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyediakan acuan ringkas 10 butir untuk memastikan seluruh elemen rantai sensor-kontroler-aktuator telah terverifikasi.</p>
  <h4>Poin bahasan</h4><p>Rangkuman verifikasi: target proses, skala satuan, resolusi sensor, bandwidth/filter, latensi total, torsi RMS/puncak, proteksi arus/E-stop, anti-windup, fault barrier, dan uji beban penuh (Bolton, 2019, Ch. 1.5; VDI 2206, 2021).</p>
  <h4>Definisi &amp; notasi</h4><p>Readiness checklist: daftar lulus/ulang sebelum menyalakan loop otomatis pada beban produksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan tidak ada butir bernilai merah pada proteksi perangkat keras dan anggaran latensi sebelum masuk ke uji daya penuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebelum commissioning sumbu konveyor baru, 10 butir dicek dalam 15 menit; bila sensor slip belum terpasang, status diberi catatan risiko terkendali atau ditahan hingga dipasang. Latihan: Butir mana yang paling fatal jika dilewati pada mesin berdaya besar? Kunci: Proteksi perangkat keras independen (E-stop, batas arus, relief valve, limit switch NC).</p>
  <h4>Batas Cakupan</h4><p>Berfungsi sebagai sintesis praktis tanpa menambah teori baru.</p>
  <h4>Keterkaitan</h4><p>Merangkum inti Bab 1 sampai Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan checklist hanya secara lisan tanpa mencatat nilai terukur dan nama pemeriksa.</p>
  </details>
  <details>
  <summary><h3>B. Indikator Keberhasilan Loop Tertutup di Industri</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada indikator keberhasilan loop tertutup di industri dalam cakupan Bab 18.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan tolok ukur objektif untuk menilai kualitas loop di luar sekadar 'mesin bisa jalan'.</p>
  <h4>Poin bahasan</h4><p>Kombinasi metrik presisi (error tunak/repeatabilitas), kecepatan (settling time), efisiensi (arus RMS &amp; suhu), dan keandalan (fault recovery bersih) (Åström &amp; Murray, 2021, Ch. 11; Shetty &amp; Kolk, 2011, Ch. 1).</p>
  <h4>Definisi &amp; notasi</h4><p>Skor kinerja seimbang: tidak boleh mengejar kecepatan tinggi dengan mengorbankan suhu driver atau tingkat osilasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan keempat metrik terhadap target spesifikasi di awal proyek dalam satu tabel laporan FAT.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Konveyor mencapai v = 0,60 ± 0,01 m/s, droop 5%, suhu driver 56 °C (batas 75 °C), dan berhenti E-stop 140 mm (batas 200 mm) → keempat metrik hijau. Latihan: Jika settling time membaik dari 0,4 s ke 0,2 s tetapi suhu driver melonjak dari 56 °C ke 88 °C, apakah layak? Kunci: Tidak layak karena merusak keandalan termal.</p>
  <h4>Batas Cakupan</h4><p>Bukan sistem KPI bisnis manajemen pabrik.</p>
  <h4>Keterkaitan</h4><p>Menguatkan standar evaluasi dari Bab 11 dan Bab 13-16.</p>
  <h4>Kesalahan umum</h4><p>Menganggap waktu naik tercepat sebagai satu-satunya ukuran keberhasilan loop.</p>
  </details>
  <details>
  <summary><h3>C. Kapan Membutuhkan Teori Kendali Lanjut dan Model-Based Design</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada kapan membutuhkan teori kendali lanjut dan model-based design dalam cakupan Bab 18.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membantu pembaca mengenali batas pendekatan satu loop PID sederhana dan kapan harus naik ke metode lanjut.</p>
  <h4>Poin bahasan</h4><p>Kondisi transisi: sistem MIMO saling kopel kuat, plant non-linier ekstrem, tunda waktu sangat besar, atau tuntutan sertifikasi tinggi (Franklin et al., 2019, Ch. 1; Ogata, 2010, Ch. 9).</p>
  <h4>Definisi &amp; notasi</h4><p>Coupled MIMO: sistem dengan beberapa masukan dan keluaran yang saling memengaruhi satu sama lain secara bersamaan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rujuk rumpun Teori Sistem Kendali untuk LQR/MPC/state-space dan Buku 50 untuk simulasi SIL/HIL terstruktur.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mengendalikan lengan robot 6 sumbu dengan inersia yang berubah drastis antar-pose membutuhkan model dinamika terkopel (di luar loop PID tunggal Buku 51). Latihan: Sebutkan 1 tanda bahwa PID satu loop masih cukup memadai. Kunci: Plant dominan satu sumbu (SISO), tunda waktu kecil, dan non-linieritas dapat diatasi dengan feedforward + anti-windup.</p>
  <h4>Batas Cakupan</h4><p>Menegaskan kembali batas cakupan Buku 51 terhadap cabang kendali lanjut.</p>
  <h4>Keterkaitan</h4><p>Melengkapi peta pembelajaran lintas buku di cabang Kontrol Mekatronika.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan metode kontrol optimal sangat rumit pada pemanas air sederhana yang sebenarnya cukup dengan PI standar.</p>
  </details>
  <details>
  <summary><h3>D. Daftar Pustaka Inti Buku 51</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada daftar pustaka inti buku 51 dalam cakupan Bab 18.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyediakan rujukan buku teks utama yang terverifikasi untuk setiap aspek rantai sensor, kontroler, dan aktuator.</p>
  <h4>Poin bahasan</h4><p>Pustaka terverifikasi: Bolton (2019), Alciatore (2019), Fraden (2016), Ogata (2010), Franklin et al. (2019), Åström &amp; Murray (2021), Shetty &amp; Kolk (2011), dan VDI 2206 (2021).</p>
  <h4>Definisi &amp; notasi</h4><p>Keterlacakan: setiap bab merujuk tepat pada bagian relevan buku teks edisi mapan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan buku Bolton dan Alciatore untuk integrasi perangkat keras, Fraden untuk fisika sensor, serta Åström &amp; Murray / Franklin untuk perilaku loop.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk memperdalam anti-windup dan implementasi PID diskret industri, rujuk Åström &amp; Murray (2021, Ch. 11). Latihan: Buku mana yang paling tepat untuk spesifikasi dasar transduser tekanan? Kunci: Fraden (2016, Ch. 11) atau Bolton (2019, Ch. 2.6).</p>
  <h4>Batas Cakupan</h4><p>Menjadi indeks rujukan resmi tanpa menyalin isi sumber.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan seluruh kutipan di Bab 1-17.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan angka batas desain dari artikel populer tanpa memverifikasi ke standar atau lembar data primer.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Akhir: Satu Loop Mesin yang Andal, Aman, dan Terukur</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada ringkasan akhir: satu loop mesin yang andal, aman, dan terukur dalam cakupan Bab 18.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menutup buku dengan penekanan pada keharmonisan antara ketepatan mekanik, kebersihan sinyal listrik, disiplin waktu nyata, dan pengaman fisik.</p>
  <h4>Poin bahasan</h4><p>Sintesis tiga pilar keberhasilan loop: (1) ukuran fisik dan margin benar, (2) latensi &amp; noise terkendali, (3) proteksi fail-safe berlapis (Bolton, 2019, Ch. 1.5; VDI 2206, 2021).</p>
  <h4>Definisi &amp; notasi</h4><p>Keandalan sistem = kecocokan desain lintas domain pada kondisi nominal, beban puncak, dan skenario kegagalan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tindak lanjut pembaca: lanjutkan ke Buku 52 untuk topik integrasi mesin cerdas berikutnya atau Buku 22 PLC/SCADA untuk keselamatan fungsional rinci.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mesin yang mengintegrasikan sensor tepat skala, loop PI tenang, torsi RMS aman, dan E-stop NC terpisah akan bekerja stabil bertahun-tahun dengan downtime minimal. Latihan: Sebutkan 3 pertanyaan terakhir sebelum melepas mesin ke produksi. Kunci: Apakah margin daya/torsi cukup? Apakah noise &amp; latensi aman? Apakah kegagalan sensor selalu mengarah ke kondisi aman?</p>
  <h4>Batas Cakupan</h4><p>Menutup Buku 51 secara utuh tanpa memperluas ke topik di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menyelesaikan estafet seri Buku 49 dan Buku 51.</p>
  <h4>Kesalahan umum</h4><p>Melepas mesin yang hanya berhasil sekali saat demo tanpa dokumentasi parameter dan uji gangguan.</p>
  </details>
</details>

<h2>Daftar Pustaka Utama</h2>
<ul>
  <li>Alciatore, D. G. (2019). <em>Introduction to Mechatronics and Measurement Systems</em> (5th ed.). McGraw-Hill Education. ISBN 978-1-259-89234-9.</li>
  <li>Åström, K. J., &amp; Murray, R. M. (2021). <em>Feedback Systems: An Introduction for Scientists and Engineers</em> (2nd ed.). Princeton University Press. ISBN 978-0-691-19398-4.</li>
  <li>Bolton, W. (2019). <em>Mechatronics: Electronic Control Systems in Mechanical and Electrical Engineering</em> (7th ed.). Pearson Education Limited. ISBN 978-1-292-25097-7.</li>
  <li>Fraden, J. (2016). <em>Handbook of Modern Sensors: Physics, Designs, and Applications</em> (5th ed.). Springer. ISBN 978-3-319-19302-1.</li>
  <li>Franklin, G. F., Powell, J. D., &amp; Emami-Naeini, A. (2019). <em>Feedback Control of Dynamic Systems</em> (8th ed.). Pearson. ISBN 978-0-13-468571-7.</li>
  <li>Ogata, K. (2010). <em>Modern Control Engineering</em> (5th ed.). Prentice Hall / Pearson. ISBN 978-0-13-615673-4.</li>
  <li>Shetty, D., &amp; Kolk, R. A. (2011). <em>Mechatronics System Design</em> (2nd ed.). Cengage Learning. ISBN 978-1-439-06198-5.</li>
  <li>VDI 2206. (2021). <em>Development of Mechatronic and Cyber-Physical Systems</em>. Verein Deutscher Ingenieure.</li>
</ul>
