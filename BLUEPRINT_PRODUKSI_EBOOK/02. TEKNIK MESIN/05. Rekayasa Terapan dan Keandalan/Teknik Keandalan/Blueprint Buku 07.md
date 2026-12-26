<h1>Tersedia Setiap Saat: Availability, Maintainability, dan RAM</h1>

<h2>Daftar Bab Buku 07</h2>

<p><strong>Batas Cakupan:</strong> Buku ini membahas availability (inherent, achieved, operational), maintainability M(t) dan MTTR, diagram blok keandalan (RBD), Markov, Monte Carlo, lingkup RAM pabrik baru, pengadaan/penerimaan, optimasi suku cadang, RCM, KPI lapangan, serta SIL. Mekanisme fisika dasar dibahas pada Buku 05 dan pengujian ALT/HALT pada Buku 06.</p>

<details>
<summary><h2>Bab 1: Fondasi Availability, Maintainability, dan RAM</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedakan keandalan, keterawatan, dan ketersediaan sebagai pilar utama rekayasa RAM pabrik.</p>
  <details>
  <summary><h3>A. Segitiga RAM: Reliability, Availability, Maintainability</h3></summary>
  <p><strong>Catatan:</strong> Reliability mencegah gagal, Maintainability mempercepat pulih, dan Availability menggabungkan keduanya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menganalisis segitiga ram: reliability, availability, maintainability menggunakan besaran Segitiga secara terukur.</p>
  <h4>Poin bahasan</h4><p>Reliability mencegah gagal, Maintainability mempercepat pulih, dan Availability menggabungkan keduanya. (Smith, 2021, Ch. 2)</p>
  <h4>Definisi &amp; notasi</h4><p>A = Uptime / (Uptime + Downtime); target pabrik proses umumnya &gt;= 97-99%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah uji segitiga ram: reliability, availability, maintainability: identifikasi kondisi kerja, ukur besaran Reliability, hitung proyeksi umur, lalu validasi toleransi.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Dalam 1 tahun (8.760 jam), downtime 87,6 jam menghasilkan Availability = 99,0%. Hitung batas jam downtime jika target 99,5% (43,8 jam).</p>
  <h4>Batas Cakupan</h4><p>Asumsi 41A: mekanisme tunggal dominan pada segitiga ram: reliability, availability, maintainability tanpa efek interaksi di luar data Smith.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan konsep Reliability dari &#x27;Bab 0&#x27; sekaligus menjadi masukan kritis bagi &#x27;B. Membedakan sistem non-repairable versus repairable&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Mengekstrapolasi kurva Segitiga melampaui rentang eksperimen sehingga prediksi Reliability meleset jauh.</p>
  </details>
  <details>
  <summary><h3>B. Membedakan sistem non-repairable versus repairable</h3></summary>
  <p><strong>Catatan:</strong> Sistem sekali pakai memakai R(t) dan MTTF, sedangkan mesin pabrik memakai A(t), MTBF, dan MTTR.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung indikator membedakan sistem non-repairable versus repairable berdasarkan hubungan sistem dan repairable.</p>
  <h4>Poin bahasan</h4><p>Sistem sekali pakai memakai R(t) dan MTTF, sedangkan mesin pabrik memakai A(t), MTBF, dan MTTR. (Elsayed, 2021, Ch. 1)</p>
  <h4>Definisi &amp; notasi</h4><p>MTTF = mean time to failure; MTBF = MTTF + MTTR.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: tentukan parameter Membedakan serta sistem, jalankan kalkulasi repairable, kemudian audit kewajaran fisik hasilnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Pompa industri dengan MTTF = 2.000 jam dan MTTR = 10 jam memiliki MTBF = 2.010 jam. Hitung rasio MTTR terhadap MTBF (0,50%).</p>
  <h4>Batas Cakupan</h4><p>Eksklusi 41B: prosedur kalibrasi instrumen laboratorium tidak dirinci karena fokus pada fisika sistem.</p>
  <h4>Keterkaitan</h4><p>Jembatan logika antara &#x27;A. Segitiga RAM: Reliability, Availability, Maintainability&#x27; (Bab 1) menuju penerapan &#x27;C. Inherent Availability (A_i)&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan satuan Membedakan saat mensubstitusi nilai membedakan sistem non-repairable versus repairable ke rumus Elsayed.</p>
  </details>
  <details>
  <summary><h3>C. Inherent Availability (A_i)</h3></summary>
  <p><strong>Catatan:</strong> Mengukur ketersediaan desain murni tanpa waktu tunggu logistik, izin kerja, atau suku cadang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai dampak inherent availability (a_i) terhadap keandalan komponen lewat parameter Inherent.</p>
  <h4>Poin bahasan</h4><p>Mengukur ketersediaan desain murni tanpa waktu tunggu logistik, izin kerja, atau suku cadang. (Smith, 2021, Ch. 2)</p>
  <h4>Definisi &amp; notasi</h4><p>A_i = MTBF / (MTBF + MTTR) = MTTF / (MTTF + MTTR).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ekstrak data Availability lapangan, transformasikan ke skala rumus inherent availability (a_i), periksa margin keselamatan terhadap ambang kritis.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Mesin MTTF = 990 jam, MTTR = 10 jam memberi A_i = 99,00%. Hitung A_i bila MTTR dipangkas ke 5 jam (99,50%).</p>
  <h4>Batas Cakupan</h4><p>Ruang lingkup 41C berhenti pada pemodelan inherent availability (a_i); eksekusi perawatan lapangan diserahkan ke Buku 05/06.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan keluaran &#x27;B. Membedakan sistem non-repairable versus repairable&#x27; dan memasok parameter Inherent untuk &#x27;D. Achieved Availability (A_a)&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Memakai konstanta Availability generik tanpa menguji apakah kondisi kerja cocok dengan inherent availability (a_i).</p>
  </details>
  <details>
  <summary><h3>D. Achieved Availability (A_a)</h3></summary>
  <p><strong>Catatan:</strong> Memasukkan perawatan preventif (PM) terencana bersama perbaikan korektif (CM).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan evaluasi achieved availability (a_a) untuk mendukung keputusan desain berbasis Availability.</p>
  <h4>Poin bahasan</h4><p>Memasukkan perawatan preventif (PM) terencana bersama perbaikan korektif (CM). (Smith, 2021, Ch. 2)</p>
  <h4>Definisi &amp; notasi</h4><p>A_a = MTBM / (MTBM + M_bar); MTBM waktu rata-rata antar perawatan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dari spesifikasi nominal Achieved, hitung koreksi faktor MTBM, dan dokumentasikan deviasi achieved availability (a_a) bila ada.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Jika MTBM = 500 jam dan rata-rata waktu perawatan M_bar = 8 jam, A_a = 500 / 508 = 98,43%. Hitung A_a bila M_bar naik ke 12 jam.</p>
  <h4>Batas Cakupan</h4><p>Bab 1D membatasi bahasan pada achieved availability (a_a); uji fisik chamber dikerjakan terpisah pada Buku 06.</p>
  <h4>Keterkaitan</h4><p>Berawal dari &#x27;C. Inherent Availability (A_i)&#x27;, hasil achieved availability (a_a) diteruskan langsung guna memodelkan &#x27;E. Operational Availability (A_o)&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Menyamaratakan batas MTBM untuk semua paduan logam saat mengevaluasi achieved availability (a_a).</p>
  </details>
  <details>
  <summary><h3>E. Operational Availability (A_o)</h3></summary>
  <p><strong>Catatan:</strong> Ketersediaan nyata yang dirasakan operasi termasuk MLDT (waktu tunggu logistik dan administrasi).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi batas aman operational availability (a_o) memakai kriteria MTBM sesuai standar.</p>
  <h4>Poin bahasan</h4><p>Ketersediaan nyata yang dirasakan operasi termasuk MLDT (waktu tunggu logistik dan administrasi). (Smith, 2021, Ch. 2)</p>
  <h4>Definisi &amp; notasi</h4><p>A_o = MTBM / (MTBM + MDT); MDT = M_bar + MLDT.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Catat nilai input Operational. 2) Masukkan ke persamaan pada Operational Availability (A_o). 3) Bandingkan keluaran dengan batas izin.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Dengan MTBM = 500 jam, M_bar = 8 jam, dan tunggu suku cadang MLDT = 17 jam (MDT = 25 jam), A_o anjlok ke 500 / 525 = 95,24%. Hitung A_o jika stok lokal menekan MLDT ke 2 jam.</p>
  <h4>Batas Cakupan</h4><p>Cakupan 41E khusus fenomena Operational dan Availability; analisis RAM tingkat pabrik ada di Buku 05/06.</p>
  <h4>Keterkaitan</h4><p>Tersambung ke belakang dengan &#x27;D. Achieved Availability (A_a)&#x27; dan menyiapkan landasan kuantitatif menuju &#x27;F. Hubungan RAM dengan kontrak pengadaan dan biaya siklus hidup&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Melupakan efek variansi manufaktur yang memperburuk hasil estimasi operational availability (a_o) secara signifikan.</p>
  </details>
  <details>
  <summary><h3>F. Hubungan RAM dengan kontrak pengadaan dan biaya siklus hidup</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan klausul penerimaan kinerja sistem sebelum serah terima pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menganalisis hubungan ram dengan kontrak pengadaan dan biaya siklus hidup menggunakan besaran Hubungan secara terukur.</p>
  <h4>Poin bahasan</h4><p>Menetapkan klausul penerimaan kinerja sistem sebelum serah terima pabrik. (Smith, 2021, Ch. 19)</p>
  <h4>Definisi &amp; notasi</h4><p>LCC = biaya modal + biaya operasi + biaya perawatan + biaya kehilangan produksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah uji hubungan ram dengan kontrak pengadaan dan biaya siklus hidup: identifikasi kondisi kerja, ukur besaran dengan, hitung proyeksi umur, lalu validasi toleransi.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Jika kehilangan produksi bernilai Rp50 juta/jam, kenaikan A_o sebesar 1% (87,6 jam/tahun) menyelamatkan Rp4,38 miliar/tahun. Hitung nilai 0,5% (Rp2,19 miliar).</p>
  <h4>Batas Cakupan</h4><p>Asumsi 41F: mekanisme tunggal dominan pada hubungan ram dengan kontrak pengadaan dan biaya siklus hidup tanpa efek interaksi di luar data Smith.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan konsep dengan dari &#x27;E. Operational Availability (A_o)&#x27; sekaligus menjadi masukan kritis bagi &#x27;Bab 2&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Mengekstrapolasi kurva Hubungan melampaui rentang eksperimen sehingga prediksi dengan meleset jauh.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Statistik Maintainability dan Fungsi Perawatan M(t)</h2></summary>
<p><strong>Catatan:</strong> Bab ini memodelkan distribusi waktu perbaikan serta perhitungan MTTR dan MDT.</p>
  <details>
  <summary><h3>A. Fungsi kepadatan waktu perbaikan M(t)</h3></summary>
  <p><strong>Catatan:</strong> Peluang bahwa kerusakan dapat dipulihkan dalam waktu kurang dari atau sama dengan t.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menganalisis fungsi kepadatan waktu perbaikan m(t) menggunakan besaran Fungsi secara terukur.</p>
  <h4>Poin bahasan</h4><p>Peluang bahwa kerusakan dapat dipulihkan dalam waktu kurang dari atau sama dengan t. (Elsayed, 2021, Ch. 5)</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk distribusi eksponensial: M(t) = 1 - exp(-mu t); mu = 1 / MTTR.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah uji fungsi kepadatan waktu perbaikan m(t): identifikasi kondisi kerja, ukur besaran kepadatan, hitung proyeksi umur, lalu validasi toleransi.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Dengan MTTR = 4 jam (mu = 0,25/jam), peluang selesai dalam 4 jam adalah 1 - e^-1 = 63,2%. Hitung M(8 jam) (86,5%).</p>
  <h4>Batas Cakupan</h4><p>Asumsi 42A: mekanisme tunggal dominan pada fungsi kepadatan waktu perbaikan m(t) tanpa efek interaksi di luar data Elsayed.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan konsep kepadatan dari &#x27;Bab 1&#x27; sekaligus menjadi masukan kritis bagi &#x27;B. Distribusi lognormal untuk waktu perbaikan nyata&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Mengekstrapolasi kurva Fungsi melampaui rentang eksperimen sehingga prediksi kepadatan meleset jauh.</p>
  </details>
  <details>
  <summary><h3>B. Distribusi lognormal untuk waktu perbaikan nyata</h3></summary>
  <p><strong>Catatan:</strong> Waktu perbaikan umumnya miring kanan karena mayoritas selesai cepat tetapi beberapa kasus sulit lama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung indikator distribusi lognormal untuk waktu perbaikan nyata berdasarkan hubungan lognormal dan untuk.</p>
  <h4>Poin bahasan</h4><p>Waktu perbaikan umumnya miring kanan karena mayoritas selesai cepat tetapi beberapa kasus sulit lama. (Smith, 2021, Ch. 15)</p>
  <h4>Definisi &amp; notasi</h4><p>Median perbaikan (MTTR_med) berbeda dari rata-rata aritmetika (MTTR_mean).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: tentukan parameter Distribusi serta lognormal, jalankan kalkulasi untuk, kemudian audit kewajaran fisik hasilnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Jika ln(T_rep) ~ N(1,5; 0,6^2), median = exp(1,5) = 4,48 jam dan mean = exp(1,5 + 0,18) = 5,37 jam. Hitung selisihnya (0,89 jam).</p>
  <h4>Batas Cakupan</h4><p>Eksklusi 42B: prosedur kalibrasi instrumen laboratorium tidak dirinci karena fokus pada fisika lognormal.</p>
  <h4>Keterkaitan</h4><p>Jembatan logika antara &#x27;A. Fungsi kepadatan waktu perbaikan M(t)&#x27; (Bab 2) menuju penerapan &#x27;C. Persentil M_max (maksimum waktu perbaikan 90/95%)&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan satuan Distribusi saat mensubstitusi nilai distribusi lognormal untuk waktu perbaikan nyata ke rumus Smith.</p>
  </details>
  <details>
  <summary><h3>C. Persentil M_max (maksimum waktu perbaikan 90/95%)</h3></summary>
  <p><strong>Catatan:</strong> Batas waktu pemulihan yang tidak boleh dilampaui pada 90% atau 95% kejadian gagal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai dampak persentil m_max (maksimum waktu perbaikan 90/95%) terhadap keandalan komponen lewat parameter Persentil.</p>
  <h4>Poin bahasan</h4><p>Batas waktu pemulihan yang tidak boleh dilampaui pada 90% atau 95% kejadian gagal. (Smith, 2021, Ch. 15)</p>
  <h4>Definisi &amp; notasi</h4><p>M_max95 = exp(mu_ln + 1,645 sigma_ln) untuk lognormal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ekstrak data M_max lapangan, transformasikan ke skala rumus persentil m_max (maksimum waktu perbaikan 90/95%), periksa margin keselamatan terhadap ambang kritis.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Dengan mu_ln = 1,5 dan sigma_ln = 0,6, M_max95 = exp(2,487) = 12,02 jam. Hitung M_max90 (z = 1,282).</p>
  <h4>Batas Cakupan</h4><p>Ruang lingkup 42C berhenti pada pemodelan persentil m_max (maksimum waktu perbaikan 90/95%); eksekusi perawatan lapangan diserahkan ke Buku 05/06.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan keluaran &#x27;B. Distribusi lognormal untuk waktu perbaikan nyata&#x27; dan memasok parameter Persentil untuk &#x27;D. Rincian komponen waktu turun (downtime breakdown)&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Memakai konstanta M_max generik tanpa menguji apakah kondisi kerja cocok dengan persentil m_max (maksimum waktu perbaikan 90/95%).</p>
  </details>
  <details>
  <summary><h3>D. Rincian komponen waktu turun (downtime breakdown)</h3></summary>
  <p><strong>Catatan:</strong> Memecah downtime menjadi deteksi, mobilisasi, diagnosis, tunggu part, bongkar-pasang, dan uji fungsi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan evaluasi rincian komponen waktu turun (downtime breakdown) untuk mendukung keputusan desain berbasis komponen.</p>
  <h4>Poin bahasan</h4><p>Memecah downtime menjadi deteksi, mobilisasi, diagnosis, tunggu part, bongkar-pasang, dan uji fungsi. (Smith, 2021, Ch. 14)</p>
  <h4>Definisi &amp; notasi</h4><p>MDT = T_det + T_mob + T_diag + T_log + T_rep + T_test.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dari spesifikasi nominal Rincian, hitung koreksi faktor waktu, dan dokumentasikan deviasi rincian komponen waktu turun (downtime breakdown) bila ada.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Dari total MDT 18 jam: deteksi 1 jam, diagnosis 2 jam, tunggu part 10 jam, perbaikan fisik 4 jam, uji 1 jam. Pangkas tunggu part ke 2 jam -&gt; MDT turun 44% (10 jam).</p>
  <h4>Batas Cakupan</h4><p>Bab 2D membatasi bahasan pada rincian komponen waktu turun (downtime breakdown); uji fisik chamber dikerjakan terpisah pada Buku 06.</p>
  <h4>Keterkaitan</h4><p>Berawal dari &#x27;C. Persentil M_max (maksimum waktu perbaikan 90/95%)&#x27;, hasil rincian komponen waktu turun (downtime breakdown) diteruskan langsung guna memodelkan &#x27;E. Perhitungan MTTR berbobot untuk sistem multi-komponen&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Menyamaratakan batas waktu untuk semua paduan logam saat mengevaluasi rincian komponen waktu turun (downtime breakdown).</p>
  </details>
  <details>
  <summary><h3>E. Perhitungan MTTR berbobot untuk sistem multi-komponen</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan laju gagal dan MTTR tiap subsistem menjadi MTTR rata-rata sistem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi batas aman perhitungan mttr berbobot untuk sistem multi-komponen memakai kriteria berbobot sesuai standar.</p>
  <h4>Poin bahasan</h4><p>Menggabungkan laju gagal dan MTTR tiap subsistem menjadi MTTR rata-rata sistem. (Smith, 2021, Ch. 15)</p>
  <h4>Definisi &amp; notasi</h4><p>MTTR_sis = sum(lambda_i x MTTR_i) / sum(lambda_i).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Catat nilai input Perhitungan. 2) Masukkan ke persamaan pada Perhitungan MTTR berbobot untuk sistem multi-komponen. 3) Bandingkan keluaran dengan batas izin.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Subsistem A (lambda=0,002, MTTR=2 jam) dan B (lambda=0,001, MTTR=8 jam) -&gt; MTTR_sis = (0,004+0,008)/0,003 = 4,0 jam. Hitung jika MTTR B turun ke 4 jam.</p>
  <h4>Batas Cakupan</h4><p>Cakupan 42E khusus fenomena Perhitungan dan MTTR; analisis RAM tingkat pabrik ada di Buku 05/06.</p>
  <h4>Keterkaitan</h4><p>Tersambung ke belakang dengan &#x27;D. Rincian komponen waktu turun (downtime breakdown)&#x27; dan menyiapkan landasan kuantitatif menuju &#x27;Bab 3&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Melupakan efek variansi manufaktur yang memperburuk hasil estimasi perhitungan mttr berbobot untuk sistem multi-komponen secara signifikan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Design for Maintainability dan Faktor Manusia</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerjemahkan target MTTR ke fitur fisik peralatan seperti aksesibilitas, modularitas, dan standardisasi.</p>
  <details>
  <summary><h3>A. Prinsip aksesibilitas dan modularitas LRU</h3></summary>
  <p><strong>Catatan:</strong> Penggantian modul cepat (Line Replaceable Unit) menekan waktu henti jauh di bawah perbaikan di tempat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menganalisis prinsip aksesibilitas dan modularitas lru menggunakan besaran Prinsip secara terukur.</p>
  <h4>Poin bahasan</h4><p>Penggantian modul cepat (Line Replaceable Unit) menekan waktu henti jauh di bawah perbaikan di tempat. (Smith, 2021, Ch. 14)</p>
  <h4>Definisi &amp; notasi</h4><p>Mengganti cartridge seal jadi (2 jam) vs bongkar komponen satuan (12 jam).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah uji prinsip aksesibilitas dan modularitas lru: identifikasi kondisi kerja, ukur besaran aksesibilitas, hitung proyeksi umur, lalu validasi toleransi.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Mengubah desain pompa ke cartridge LRU menghemat 10 jam per perbaikan; untuk 4 kali gagal/tahun hemat 40 jam downtime. Hitung untuk 6 kali gagal/tahun.</p>
  <h4>Batas Cakupan</h4><p>Asumsi 43A: mekanisme tunggal dominan pada prinsip aksesibilitas dan modularitas lru tanpa efek interaksi di luar data Smith.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan konsep aksesibilitas dari &#x27;Bab 2&#x27; sekaligus menjadi masukan kritis bagi &#x27;B. Built-in Test (BIT) dan diagnostik otomatis&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Mengekstrapolasi kurva Prinsip melampaui rentang eksperimen sehingga prediksi aksesibilitas meleset jauh.</p>
  </details>
  <details>
  <summary><h3>B. Built-in Test (BIT) dan diagnostik otomatis</h3></summary>
  <p><strong>Catatan:</strong> Sensor getaran/suhu online memangkas waktu deteksi dan isolasi akar kerusakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung indikator built-in test (bit) dan diagnostik otomatis berdasarkan hubungan Test dan diagnostik.</p>
  <h4>Poin bahasan</h4><p>Sensor getaran/suhu online memangkas waktu deteksi dan isolasi akar kerusakan. (Smith, 2021, Ch. 14)</p>
  <h4>Definisi &amp; notasi</h4><p>Target isolasi kesalahan BIT &gt;= 90% dengan tingkat alarm palsu di bawah 5%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: tentukan parameter Built serta Test, jalankan kalkulasi diagnostik, kemudian audit kewajaran fisik hasilnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Jika BIT memangkas waktu diagnosis dari 3 jam ke 0,5 jam pada MTTR awal 6 jam, MTTR turun 41,7% (menjadi 3,5 jam). Hitung kenaikan A_i dari MTTF 500 jam.</p>
  <h4>Batas Cakupan</h4><p>Eksklusi 43B: prosedur kalibrasi instrumen laboratorium tidak dirinci karena fokus pada fisika Test.</p>
  <h4>Keterkaitan</h4><p>Jembatan logika antara &#x27;A. Prinsip aksesibilitas dan modularitas LRU&#x27; (Bab 3) menuju penerapan &#x27;C. Standardisasi baut, perkakas, dan pencegahan salah pasang&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan satuan Built saat mensubstitusi nilai built-in test (bit) dan diagnostik otomatis ke rumus Smith.</p>
  </details>
  <details>
  <summary><h3>C. Standardisasi baut, perkakas, dan pencegahan salah pasang</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan pengikat seragam dan fitur poka-yoke mempercepat kerja dan mencegah human error.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai dampak standardisasi baut, perkakas, dan pencegahan salah pasang terhadap keandalan komponen lewat parameter Standardisasi.</p>
  <h4>Poin bahasan</h4><p>Menggunakan pengikat seragam dan fitur poka-yoke mempercepat kerja dan mencegah human error. (Smith, 2021, Ch. 8)</p>
  <h4>Definisi &amp; notasi</h4><p>Mengurangi variasi ukuran kunci dari 12 jenis menjadi 3 jenis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ekstrak data baut lapangan, transformasikan ke skala rumus standardisasi baut, perkakas, dan pencegahan salah pasang, periksa margin keselamatan terhadap ambang kritis.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Pencegahan salah pasang menurunkan rasio rework perawatan dari 10% menjadi 2% (turun 80%). Hitung penghematan kejadian rework dari 50 tugas/tahun.</p>
  <h4>Batas Cakupan</h4><p>Ruang lingkup 43C berhenti pada pemodelan standardisasi baut, perkakas, dan pencegahan salah pasang; eksekusi perawatan lapangan diserahkan ke Buku 05/06.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan keluaran &#x27;B. Built-in Test (BIT) dan diagnostik otomatis&#x27; dan memasok parameter Standardisasi untuk &#x27;D. Alokasi target MTTR ke tiap subsistem&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Memakai konstanta baut generik tanpa menguji apakah kondisi kerja cocok dengan standardisasi baut, perkakas, dan pencegahan salah pasang.</p>
  </details>
  <details>
  <summary><h3>D. Alokasi target MTTR ke tiap subsistem</h3></summary>
  <p><strong>Catatan:</strong> Membagi anggaran downtime maksimum tahunan ke unit penggerak, kontrol, dan utilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan evaluasi alokasi target mttr ke tiap subsistem untuk mendukung keputusan desain berbasis target.</p>
  <h4>Poin bahasan</h4><p>Membagi anggaran downtime maksimum tahunan ke unit penggerak, kontrol, dan utilitas. (Smith, 2021, Ch. 15)</p>
  <h4>Definisi &amp; notasi</h4><p>Gunakan pembobotan berbasis laju kegagalan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dari spesifikasi nominal Alokasi, hitung koreksi faktor MTTR, dan dokumentasikan deviasi alokasi target mttr ke tiap subsistem bila ada.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Dari anggaran 20 jam downtime/tahun, penggerak diberi jatah 10 jam, kontrol 4 jam, utilitas 6 jam (100%). Hitung persen porsi kontrol (20%).</p>
  <h4>Batas Cakupan</h4><p>Bab 3D membatasi bahasan pada alokasi target mttr ke tiap subsistem; uji fisik chamber dikerjakan terpisah pada Buku 06.</p>
  <h4>Keterkaitan</h4><p>Berawal dari &#x27;C. Standardisasi baut, perkakas, dan pencegahan salah pasang&#x27;, hasil alokasi target mttr ke tiap subsistem diteruskan langsung guna memodelkan &#x27;E. Demonstrasi uji maintainability sebelum serah terima&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Menyamaratakan batas MTTR untuk semua paduan logam saat mengevaluasi alokasi target mttr ke tiap subsistem.</p>
  </details>
  <details>
  <summary><h3>E. Demonstrasi uji maintainability sebelum serah terima</h3></summary>
  <p><strong>Catatan:</strong> Melakukan simulasi pelepasan-pemasangan modul dengan teknisi lapangan dan stopwatch.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi batas aman demonstrasi uji maintainability sebelum serah terima memakai kriteria sebelum sesuai standar.</p>
  <h4>Poin bahasan</h4><p>Melakukan simulasi pelepasan-pemasangan modul dengan teknisi lapangan dan stopwatch. (Smith, 2021, Ch. 15)</p>
  <h4>Definisi &amp; notasi</h4><p>Minimal 10 tugas perbaikan representatif untuk menghitung rata-rata MTTR.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Catat nilai input Demonstrasi. 2) Masukkan ke persamaan pada Demonstrasi uji maintainability sebelum serah terima. 3) Bandingkan keluaran dengan batas izin.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Jika 10 uji simulasi rata-ratanya 3,6 jam dengan target kontrak 4,0 jam, margin keberhasilan = 10%. Hitung margin jika rata-rata 3,2 jam.</p>
  <h4>Batas Cakupan</h4><p>Cakupan 43E khusus fenomena Demonstrasi dan maintainability; analisis RAM tingkat pabrik ada di Buku 05/06.</p>
  <h4>Keterkaitan</h4><p>Tersambung ke belakang dengan &#x27;D. Alokasi target MTTR ke tiap subsistem&#x27; dan menyiapkan landasan kuantitatif menuju &#x27;Bab 4&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Melupakan efek variansi manufaktur yang memperburuk hasil estimasi demonstrasi uji maintainability sebelum serah terima secara signifikan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Diagram Blok Keandalan (RBD) Seri dan Paralel</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun model jaringan logis dari data komponen menuju ketersediaan pabrik.</p>
  <details>
  <summary><h3>A. Sistem seri dan hukum rantai terlemah</h3></summary>
  <p><strong>Catatan:</strong> Seluruh blok harus aktif agar sistem berfungsi; satu kegagalan menghentikan lini.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menganalisis sistem seri dan hukum rantai terlemah menggunakan besaran Sistem secara terukur.</p>
  <h4>Poin bahasan</h4><p>Seluruh blok harus aktif agar sistem berfungsi; satu kegagalan menghentikan lini. (Elsayed, 2021, Ch. 2)</p>
  <h4>Definisi &amp; notasi</h4><p>R_s = prod(R_i); lambda_s = sum(lambda_i).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah uji sistem seri dan hukum rantai terlemah: identifikasi kondisi kerja, ukur besaran seri, hitung proyeksi umur, lalu validasi toleransi.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Tiga unit seri masing-masing A = 98% menghasilkan A_sistem = 0,98^3 = 94,12%. Hitung jika ada 5 unit seri (90,39%).</p>
  <h4>Batas Cakupan</h4><p>Asumsi 44A: mekanisme tunggal dominan pada sistem seri dan hukum rantai terlemah tanpa efek interaksi di luar data Elsayed.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan konsep seri dari &#x27;Bab 3&#x27; sekaligus menjadi masukan kritis bagi &#x27;B. Redundansi paralel aktif (1-out-of-2)&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Mengekstrapolasi kurva Sistem melampaui rentang eksperimen sehingga prediksi seri meleset jauh.</p>
  </details>
  <details>
  <summary><h3>B. Redundansi paralel aktif (1-out-of-2)</h3></summary>
  <p><strong>Catatan:</strong> Sistem tetap beroperasi selama minimal satu jalur masih berfungsi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung indikator redundansi paralel aktif (1-out-of-2) berdasarkan hubungan paralel dan aktif.</p>
  <h4>Poin bahasan</h4><p>Sistem tetap beroperasi selama minimal satu jalur masih berfungsi. (Smith, 2021, Ch. 7)</p>
  <h4>Definisi &amp; notasi</h4><p>R_p = 1 - prod(1 - R_i); A_p = 1 - prod(1 - A_i).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: tentukan parameter Redundansi serta paralel, jalankan kalkulasi aktif, kemudian audit kewajaran fisik hasilnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Dua pompa paralel masing-masing A = 95% menaikkan A_sistem menjadi 1 - 0,05^2 = 99,75%. Hitung untuk 3 pompa paralel (99,9875%).</p>
  <h4>Batas Cakupan</h4><p>Eksklusi 44B: prosedur kalibrasi instrumen laboratorium tidak dirinci karena fokus pada fisika paralel.</p>
  <h4>Keterkaitan</h4><p>Jembatan logika antara &#x27;A. Sistem seri dan hukum rantai terlemah&#x27; (Bab 4) menuju penerapan &#x27;C. Redundansi k-out-of-n (partial redundancy)&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan satuan Redundansi saat mensubstitusi nilai redundansi paralel aktif (1-out-of-2) ke rumus Smith.</p>
  </details>
  <details>
  <summary><h3>C. Redundansi k-out-of-n (partial redundancy)</h3></summary>
  <p><strong>Catatan:</strong> Contoh klasik 2-out-of-3: tiga kompresor kapasitas 50% terpasang agar cukup dua yang hidup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai dampak redundansi k-out-of-n (partial redundancy) terhadap keandalan komponen lewat parameter Redundansi.</p>
  <h4>Poin bahasan</h4><p>Contoh klasik 2-out-of-3: tiga kompresor kapasitas 50% terpasang agar cukup dua yang hidup. (Elsayed, 2021, Ch. 2)</p>
  <h4>Definisi &amp; notasi</h4><p>R = sum_{i=k}^{n} C(n,i) R^i (1-R)^(n-i).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ekstrak data partial lapangan, transformasikan ke skala rumus redundansi k-out-of-n (partial redundancy), periksa margin keselamatan terhadap ambang kritis.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Tiga kompresor masing-masing A = 95% dalam konfigurasi 2-out-of-3 memberi A_sis = 3(0,95^2)(0,05) + 0,95^3 = 99,28%. Hitung untuk A_unit = 90% (97,2%).</p>
  <h4>Batas Cakupan</h4><p>Ruang lingkup 44C berhenti pada pemodelan redundansi k-out-of-n (partial redundancy); eksekusi perawatan lapangan diserahkan ke Buku 05/06.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan keluaran &#x27;B. Redundansi paralel aktif (1-out-of-2)&#x27; dan memasok parameter Redundansi untuk &#x27;D. Redundansi siaga (cold vs warm standby)&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Memakai konstanta partial generik tanpa menguji apakah kondisi kerja cocok dengan redundansi k-out-of-n (partial redundancy).</p>
  </details>
  <details>
  <summary><h3>D. Redundansi siaga (cold vs warm standby)</h3></summary>
  <p><strong>Catatan:</strong> Unit cadangan tidak mengalami kelelahan sama saat dimatikan (cold standby).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan evaluasi redundansi siaga (cold vs warm standby) untuk mendukung keputusan desain berbasis siaga.</p>
  <h4>Poin bahasan</h4><p>Unit cadangan tidak mengalami kelelahan sama saat dimatikan (cold standby). (Elsayed, 2021, Ch. 2)</p>
  <h4>Definisi &amp; notasi</h4><p>MTTF_2_cold = 2 / lambda (dua kali lipat unit tunggal).</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dari spesifikasi nominal Redundansi, hitung koreksi faktor cold, dan dokumentasikan deviasi redundansi siaga (cold vs warm standby) bila ada.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Satu unit tunggal MTTF = 1.000 jam menjadi 2.000 jam saat memakai cold standby sempurna (probabilitas switch 100%). Hitung jika keberhasilan switch 95%.</p>
  <h4>Batas Cakupan</h4><p>Bab 4D membatasi bahasan pada redundansi siaga (cold vs warm standby); uji fisik chamber dikerjakan terpisah pada Buku 06.</p>
  <h4>Keterkaitan</h4><p>Berawal dari &#x27;C. Redundansi k-out-of-n (partial redundancy)&#x27;, hasil redundansi siaga (cold vs warm standby) diteruskan langsung guna memodelkan &#x27;E. Analisis komponen penyebab kegagalan bersama (CCF)&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Menyamaratakan batas cold untuk semua paduan logam saat mengevaluasi redundansi siaga (cold vs warm standby).</p>
  </details>
  <details>
  <summary><h3>E. Analisis komponen penyebab kegagalan bersama (CCF)</h3></summary>
  <p><strong>Catatan:</strong> Redundansi gagal bila kedua jalur mati akibat satu sumber listrik atau banjir yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi batas aman analisis komponen penyebab kegagalan bersama (ccf) memakai kriteria penyebab sesuai standar.</p>
  <h4>Poin bahasan</h4><p>Redundansi gagal bila kedua jalur mati akibat satu sumber listrik atau banjir yang sama. (Smith, 2021, Ch. 8)</p>
  <h4>Definisi &amp; notasi</h4><p>Model faktor beta: lambda_CCF = beta x lambda_total (beta umumnya 0,02-0,10).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Catat nilai input Analisis. 2) Masukkan ke persamaan pada Analisis komponen penyebab kegagalan bersama (CCF). 3) Bandingkan keluaran dengan batas izin.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Meski dua pompa paralel sangat andal (unavailability 0,0004), CCF dengan beta = 0,05 pada unit q = 0,02 menambahkan unavailability 0,001 sehingga total naik 3,5x. Hitung jika beta = 0,02.</p>
  <h4>Batas Cakupan</h4><p>Cakupan 44E khusus fenomena Analisis dan komponen; analisis RAM tingkat pabrik ada di Buku 05/06.</p>
  <h4>Keterkaitan</h4><p>Tersambung ke belakang dengan &#x27;D. Redundansi siaga (cold vs warm standby)&#x27; dan menyiapkan landasan kuantitatif menuju &#x27;Bab 5&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Melupakan efek variansi manufaktur yang memperburuk hasil estimasi analisis komponen penyebab kegagalan bersama (ccf) secara signifikan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Pemodelan Ketersediaan dengan Rantai Markov</h2></summary>
<p><strong>Catatan:</strong> Bab ini menangani sistem repairable dengan ketergantungan urutan, transisi terbatas, dan tim perbaikan terbatas.</p>
  <details>
  <summary><h3>A. Diagram ruang keadaan (state-space diagram)</h3></summary>
  <p><strong>Catatan:</strong> Memetakan seluruh status operasi, terdegradasi, dan mati beserta laju transisi lambda dan mu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menganalisis diagram ruang keadaan (state-space diagram) menggunakan besaran Diagram secara terukur.</p>
  <h4>Poin bahasan</h4><p>Memetakan seluruh status operasi, terdegradasi, dan mati beserta laju transisi lambda dan mu. (Smith, 2021, Ch. 8)</p>
  <h4>Definisi &amp; notasi</h4><p>Jumlah baris matriks laju transisi selalu nol.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah uji diagram ruang keadaan (state-space diagram): identifikasi kondisi kerja, ukur besaran ruang, hitung proyeksi umur, lalu validasi toleransi.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Sistem 1 unit memiliki 2 keadaan: UP (0) dan DOWN (1), dengan laju turun lambda dan naik mu. Hitung peluang UP = mu / (lambda + mu) saat lambda = 0,01, mu = 0,99 (99%).</p>
  <h4>Batas Cakupan</h4><p>Asumsi 45A: mekanisme tunggal dominan pada diagram ruang keadaan (state-space diagram) tanpa efek interaksi di luar data Smith.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan konsep ruang dari &#x27;Bab 4&#x27; sekaligus menjadi masukan kritis bagi &#x27;B. Sistem dua unit paralel dengan 1 vs 2 kru perbaikan&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Mengekstrapolasi kurva Diagram melampaui rentang eksperimen sehingga prediksi ruang meleset jauh.</p>
  </details>
  <details>
  <summary><h3>B. Sistem dua unit paralel dengan 1 vs 2 kru perbaikan</h3></summary>
  <p><strong>Catatan:</strong> Ketika kru tunggal terbatas, antrean perbaikan menurunkan ketersediaan dibanding kru paralel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung indikator sistem dua unit paralel dengan 1 vs 2 kru perbaikan berdasarkan hubungan unit dan paralel.</p>
  <h4>Poin bahasan</h4><p>Ketika kru tunggal terbatas, antrean perbaikan menurunkan ketersediaan dibanding kru paralel. (Smith, 2021, Ch. 8)</p>
  <h4>Definisi &amp; notasi</h4><p>2 kru: mu_2-&gt;1 = 2 mu; 1 kru: mu_2-&gt;1 = mu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: tentukan parameter Sistem serta unit, jalankan kalkulasi paralel, kemudian audit kewajaran fisik hasilnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Dengan lambda = 0,01/jam dan mu = 0,5/jam, unavailability 2 kru = 0,00038 sedangkan 1 kru = 0,00076 (dua kali lebih buruk). Hitung selisih jam downtime per 8.760 jam.</p>
  <h4>Batas Cakupan</h4><p>Eksklusi 45B: prosedur kalibrasi instrumen laboratorium tidak dirinci karena fokus pada fisika unit.</p>
  <h4>Keterkaitan</h4><p>Jembatan logika antara &#x27;A. Diagram ruang keadaan (state-space diagram)&#x27; (Bab 5) menuju penerapan &#x27;C. Menangani kapasitas terdegradasi (partial output)&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan satuan Sistem saat mensubstitusi nilai sistem dua unit paralel dengan 1 vs 2 kru perbaikan ke rumus Smith.</p>
  </details>
  <details>
  <summary><h3>C. Menangani kapasitas terdegradasi (partial output)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung production availability ketika satu jalur rusak tetapi output masih 60%.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai dampak menangani kapasitas terdegradasi (partial output) terhadap keandalan komponen lewat parameter Menangani.</p>
  <h4>Poin bahasan</h4><p>Menghitung production availability ketika satu jalur rusak tetapi output masih 60%. (Smith, 2021, Ch. 8)</p>
  <h4>Definisi &amp; notasi</h4><p>A_prod = sum(kapasitas_i x P_i) / kapasitas_nominal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ekstrak data kapasitas lapangan, transformasikan ke skala rumus menangani kapasitas terdegradasi (partial output), periksa margin keselamatan terhadap ambang kritis.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Jika output 100% terjadi 90% waktu, 60% terjadi 8% waktu, dan 0% terjadi 2% waktu, maka A_prod = 90 + 4,8 = 94,8%. Hitung jika output 60% naik menjadi 75%.</p>
  <h4>Batas Cakupan</h4><p>Ruang lingkup 45C berhenti pada pemodelan menangani kapasitas terdegradasi (partial output); eksekusi perawatan lapangan diserahkan ke Buku 05/06.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan keluaran &#x27;B. Sistem dua unit paralel dengan 1 vs 2 kru perbaikan&#x27; dan memasok parameter Menangani untuk &#x27;D. Perbedaan hasil RBD statis vs Markov dinamis&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Memakai konstanta kapasitas generik tanpa menguji apakah kondisi kerja cocok dengan menangani kapasitas terdegradasi (partial output).</p>
  </details>
  <details>
  <summary><h3>D. Perbedaan hasil RBD statis vs Markov dinamis</h3></summary>
  <p><strong>Catatan:</strong> RBD cepat untuk sistem independen besar; Markov akurat untuk ketergantungan dan antrean.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan evaluasi perbedaan hasil rbd statis vs markov dinamis untuk mendukung keputusan desain berbasis hasil.</p>
  <h4>Poin bahasan</h4><p>RBD cepat untuk sistem independen besar; Markov akurat untuk ketergantungan dan antrean. (Elsayed, 2021, Ch. 2)</p>
  <h4>Definisi &amp; notasi</h4><p>Gunakan pendekatan hibrida: Markov untuk blok kecil kritis lalu masukkan ke RBD pabrik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dari spesifikasi nominal Perbedaan, hitung koreksi faktor statis, dan dokumentasikan deviasi perbedaan hasil rbd statis vs markov dinamis bila ada.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Untuk 20 unit seri independen, RBD butuh 1 persamaan sedangkan Markov butuh 2^20 keadaan. Hitung jumlah keadaan untuk 5 unit (32).</p>
  <h4>Batas Cakupan</h4><p>Bab 5D membatasi bahasan pada perbedaan hasil rbd statis vs markov dinamis; uji fisik chamber dikerjakan terpisah pada Buku 06.</p>
  <h4>Keterkaitan</h4><p>Berawal dari &#x27;C. Menangani kapasitas terdegradasi (partial output)&#x27;, hasil perbedaan hasil rbd statis vs markov dinamis diteruskan langsung guna memodelkan &#x27;E. Evaluasi sensitivitas ketersediaan tunak&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Menyamaratakan batas statis untuk semua paduan logam saat mengevaluasi perbedaan hasil rbd statis vs markov dinamis.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi sensitivitas ketersediaan tunak</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi laju transisi mana yang paling kuat mendongkrak ketersediaan sistem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi batas aman evaluasi sensitivitas ketersediaan tunak memakai kriteria ketersediaan sesuai standar.</p>
  <h4>Poin bahasan</h4><p>Mengidentifikasi laju transisi mana yang paling kuat mendongkrak ketersediaan sistem. (Smith, 2021, Ch. 8)</p>
  <h4>Definisi &amp; notasi</h4><p>Hitung perubahan A terhadap reduksi 10% lambda vs peningkatan 10% mu.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Catat nilai input Evaluasi. 2) Masukkan ke persamaan pada Evaluasi sensitivitas ketersediaan tunak. 3) Bandingkan keluaran dengan batas izin.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Pada A_i = 95%, menurunkan MTTR 10% memberi kenaikan availability hampir sama dengan menaikkan MTBF 11%. Hitung A_i baru dari MTBF 190, MTTR 9 (95,48%).</p>
  <h4>Batas Cakupan</h4><p>Cakupan 45E khusus fenomena Evaluasi dan sensitivitas; analisis RAM tingkat pabrik ada di Buku 05/06.</p>
  <h4>Keterkaitan</h4><p>Tersambung ke belakang dengan &#x27;D. Perbedaan hasil RBD statis vs Markov dinamis&#x27; dan menyiapkan landasan kuantitatif menuju &#x27;Bab 6&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Melupakan efek variansi manufaktur yang memperburuk hasil estimasi evaluasi sensitivitas ketersediaan tunak secara signifikan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Simulasi Monte Carlo untuk RAM Pabrik</h2></summary>
<p><strong>Catatan:</strong> Bab ini menangkap variasi acak waktu gagal, waktu perbaikan, tangki penyangga, dan jadwal turnaround.</p>
  <details>
  <summary><h3>A. Prinsip simulasi kejadian diskrit (discrete-event)</h3></summary>
  <p><strong>Catatan:</strong> Memutar ribuan skenario umur pabrik 20 tahun secara acak guna menghasilkan distribusi output.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menganalisis prinsip simulasi kejadian diskrit (discrete-event) menggunakan besaran Prinsip secara terukur.</p>
  <h4>Poin bahasan</h4><p>Memutar ribuan skenario umur pabrik 20 tahun secara acak guna menghasilkan distribusi output. (Smith, 2021, Ch. 8)</p>
  <h4>Definisi &amp; notasi</h4><p>Menghasilkan kurva probabilitas P10, P50, P90 untuk production availability.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah uji prinsip simulasi kejadian diskrit (discrete-event): identifikasi kondisi kerja, ukur besaran simulasi, hitung proyeksi umur, lalu validasi toleransi.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Dari 1.000 simulasi, bila nilai rata-rata A_prod = 96,2% tetapi P90 terendah 94,5%, tim dapat menilai risiko penalti kontrak. Hitung rentang risiko 1,7%.</p>
  <h4>Batas Cakupan</h4><p>Asumsi 46A: mekanisme tunggal dominan pada prinsip simulasi kejadian diskrit (discrete-event) tanpa efek interaksi di luar data Smith.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan konsep simulasi dari &#x27;Bab 5&#x27; sekaligus menjadi masukan kritis bagi &#x27;B. Memodelkan kapasitas tangki penyangga (buffer storage)&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Mengekstrapolasi kurva Prinsip melampaui rentang eksperimen sehingga prediksi simulasi meleset jauh.</p>
  </details>
  <details>
  <summary><h3>B. Memodelkan kapasitas tangki penyangga (buffer storage)</h3></summary>
  <p><strong>Catatan:</strong> Tangki perantara mencegah kegagalan singkat di hulu langsung menghentikan unit hilir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung indikator memodelkan kapasitas tangki penyangga (buffer storage) berdasarkan hubungan kapasitas dan tangki.</p>
  <h4>Poin bahasan</h4><p>Tangki perantara mencegah kegagalan singkat di hulu langsung menghentikan unit hilir. (Smith, 2021, Ch. 9)</p>
  <h4>Definisi &amp; notasi</h4><p>Waktu bertahan buffer t_buf = Volume_efektif / Laju_alir.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: tentukan parameter Memodelkan serta kapasitas, jalankan kalkulasi tangki, kemudian audit kewajaran fisik hasilnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Tangki 600 m^3 dengan laju konsumsi hilir 100 m^3/jam memberi perlindungan 6 jam. Bila MTTR hulu 4 jam, gangguan tertutup 100%. Hitung jika laju naik ke 150 m^3/jam (4 jam).</p>
  <h4>Batas Cakupan</h4><p>Eksklusi 46B: prosedur kalibrasi instrumen laboratorium tidak dirinci karena fokus pada fisika kapasitas.</p>
  <h4>Keterkaitan</h4><p>Jembatan logika antara &#x27;A. Prinsip simulasi kejadian diskrit (discrete-event)&#x27; (Bab 6) menuju penerapan &#x27;C. Integrasi jadwal turnaround dan perawatan besar&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan satuan Memodelkan saat mensubstitusi nilai memodelkan kapasitas tangki penyangga (buffer storage) ke rumus Smith.</p>
  </details>
  <details>
  <summary><h3>C. Integrasi jadwal turnaround dan perawatan besar</h3></summary>
  <p><strong>Catatan:</strong> Memasukkan henti pabrik terencana 14-30 hari setiap 2-4 tahun ke kurva availability.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai dampak integrasi jadwal turnaround dan perawatan besar terhadap keandalan komponen lewat parameter Integrasi.</p>
  <h4>Poin bahasan</h4><p>Memasukkan henti pabrik terencana 14-30 hari setiap 2-4 tahun ke kurva availability. (Smith, 2021, Ch. 9)</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter inti pada integrasi jadwal turnaround dan perawatan besar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ekstrak data jadwal lapangan, transformasikan ke skala rumus integrasi jadwal turnaround dan perawatan besar, periksa margin keselamatan terhadap ambang kritis.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Turnaround 20 hari setiap 4 tahun (35.040 jam) menyumbang rugi ketersediaan 1,37% per tahun. Hitung untuk 15 hari setiap 3 tahun (1,37%).</p>
  <h4>Batas Cakupan</h4><p>Ruang lingkup 46C berhenti pada pemodelan integrasi jadwal turnaround dan perawatan besar; eksekusi perawatan lapangan diserahkan ke Buku 05/06.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan keluaran &#x27;B. Memodelkan kapasitas tangki penyangga (buffer storage)&#x27; dan memasok parameter Integrasi untuk &#x27;D. Identifikasi peralatan bottleneck (bad actors)&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Memakai konstanta jadwal generik tanpa menguji apakah kondisi kerja cocok dengan integrasi jadwal turnaround dan perawatan besar.</p>
  </details>
  <details>
  <summary><h3>D. Identifikasi peralatan bottleneck (bad actors)</h3></summary>
  <p><strong>Catatan:</strong> Meranking penyumbang kehilangan produksi terbesar berdasarkan simulasi Pareto.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan evaluasi identifikasi peralatan bottleneck (bad actors) untuk mendukung keputusan desain berbasis peralatan.</p>
  <h4>Poin bahasan</h4><p>Meranking penyumbang kehilangan produksi terbesar berdasarkan simulasi Pareto. (Smith, 2021, Ch. 9)</p>
  <h4>Definisi &amp; notasi</h4><p>Umumnya 20% peralatan menyebabkan 80% total kehilangan output.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dari spesifikasi nominal Identifikasi, hitung koreksi faktor bottleneck, dan dokumentasikan deviasi identifikasi peralatan bottleneck (bad actors) bila ada.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Dari 500 jam rugi/tahun, 3 kompresor dan 2 pompa menyumbang 375 jam (75%). Hitung sisa 125 jam dibagi rata ke 25 unit lain (5 jam/unit).</p>
  <h4>Batas Cakupan</h4><p>Bab 6D membatasi bahasan pada identifikasi peralatan bottleneck (bad actors); uji fisik chamber dikerjakan terpisah pada Buku 06.</p>
  <h4>Keterkaitan</h4><p>Berawal dari &#x27;C. Integrasi jadwal turnaround dan perawatan besar&#x27;, hasil identifikasi peralatan bottleneck (bad actors) diteruskan langsung guna memodelkan &#x27;E. Validasi konvergensi jumlah iterasi simulasi&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Menyamaratakan batas bottleneck untuk semua paduan logam saat mengevaluasi identifikasi peralatan bottleneck (bad actors).</p>
  </details>
  <details>
  <summary><h3>E. Validasi konvergensi jumlah iterasi simulasi</h3></summary>
  <p><strong>Catatan:</strong> Memastikan rata-rata output tidak berubah signifikan ketika iterasi ditambah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi batas aman validasi konvergensi jumlah iterasi simulasi memakai kriteria jumlah sesuai standar.</p>
  <h4>Poin bahasan</h4><p>Memastikan rata-rata output tidak berubah signifikan ketika iterasi ditambah. (Elsayed, 2021, Ch. 2)</p>
  <h4>Definisi &amp; notasi</h4><p>Target kestabilan: perubahan mean kurang dari 0,05% antar kelipatan iterasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Catat nilai input Validasi. 2) Masukkan ke persamaan pada Validasi konvergensi jumlah iterasi simulasi. 3) Bandingkan keluaran dengan batas izin.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Menambah iterasi dari 500 ke 1.000 mengubah mean A_prod dari 96,18% ke 96,16% (selisih 0,02%, sudah konvergen). Hitung selisih bila 96,35% ke 96,16% (0,19%).</p>
  <h4>Batas Cakupan</h4><p>Cakupan 46E khusus fenomena Validasi dan konvergensi; analisis RAM tingkat pabrik ada di Buku 05/06.</p>
  <h4>Keterkaitan</h4><p>Tersambung ke belakang dengan &#x27;D. Identifikasi peralatan bottleneck (bad actors)&#x27; dan menyiapkan landasan kuantitatif menuju &#x27;Bab 7&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Melupakan efek variansi manufaktur yang memperburuk hasil estimasi validasi konvergensi jumlah iterasi simulasi secara signifikan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Lingkup Studi RAM untuk Pabrik Baru (Greenfield)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyusun kerangka kerja studi RAM sejak fase FEED hingga desain rinci pabrik.</p>
  <details>
  <summary><h3>A. Mendefinisikan batas sistem (system boundary) dan basis desain</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan aliran bahan baku, produk, utilitas listrik/uap, dan asumsi cuaca.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menganalisis mendefinisikan batas sistem (system boundary) dan basis desain menggunakan besaran Mendefinisikan secara terukur.</p>
  <h4>Poin bahasan</h4><p>Menetapkan aliran bahan baku, produk, utilitas listrik/uap, dan asumsi cuaca. (Smith, 2021, Ch. 18)</p>
  <h4>Definisi &amp; notasi</h4><p>Mencegah cakupan kabur yang mengabaikan gangguan listrik eksternal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah uji mendefinisikan batas sistem (system boundary) dan basis desain: identifikasi kondisi kerja, ukur besaran batas, hitung proyeksi umur, lalu validasi toleransi.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Bila suplai listrik PLN memiliki 4 kali padam/tahun @ 3 jam, rugi ketersediaan eksternal = 12 jam/tahun (0,14%). Hitung untuk 8 kali padam.</p>
  <h4>Batas Cakupan</h4><p>Asumsi 47A: mekanisme tunggal dominan pada mendefinisikan batas sistem (system boundary) dan basis desain tanpa efek interaksi di luar data Smith.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan konsep batas dari &#x27;Bab 6&#x27; sekaligus menjadi masukan kritis bagi &#x27;B. Mengumpulkan data laju gagal generik (OREDA/IEEE)&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Mengekstrapolasi kurva Mendefinisikan melampaui rentang eksperimen sehingga prediksi batas meleset jauh.</p>
  </details>
  <details>
  <summary><h3>B. Mengumpulkan data laju gagal generik (OREDA/IEEE)</h3></summary>
  <p><strong>Catatan:</strong> Memakai database industri bila aset pabrik baru belum memiliki riwayat lokal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung indikator mengumpulkan data laju gagal generik (oreda/ieee) berdasarkan hubungan data dan laju.</p>
  <h4>Poin bahasan</h4><p>Memakai database industri bila aset pabrik baru belum memiliki riwayat lokal. (Smith, 2021, Ch. 4)</p>
  <h4>Definisi &amp; notasi</h4><p>Sesuaikan nilai generik dengan faktor lingkungan keras atau beban tinggi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: tentukan parameter Mengumpulkan serta data, jalankan kalkulasi laju, kemudian audit kewajaran fisik hasilnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Pompa sentrifugal OREDA memiliki MTTF rata-rata 15.000 jam; faktor korosi 0,8 menurunkannya ke 12.000 jam. Hitung laju gagal lambda baru (8,33x10^-5/jam).</p>
  <h4>Batas Cakupan</h4><p>Eksklusi 47B: prosedur kalibrasi instrumen laboratorium tidak dirinci karena fokus pada fisika data.</p>
  <h4>Keterkaitan</h4><p>Jembatan logika antara &#x27;A. Mendefinisikan batas sistem (system boundary) dan basis desain&#x27; (Bab 7) menuju penerapan &#x27;C. Menentukan target ketersediaan sistem berbasis bisnis&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan satuan Mengumpulkan saat mensubstitusi nilai mengumpulkan data laju gagal generik (oreda/ieee) ke rumus Smith.</p>
  </details>
  <details>
  <summary><h3>C. Menentukan target ketersediaan sistem berbasis bisnis</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan target produksi tahunan kontrak dengan target A_prod.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai dampak menentukan target ketersediaan sistem berbasis bisnis terhadap keandalan komponen lewat parameter Menentukan.</p>
  <h4>Poin bahasan</h4><p>Menghubungkan target produksi tahunan kontrak dengan target A_prod. (Smith, 2021, Ch. 18)</p>
  <h4>Definisi &amp; notasi</h4><p>A_target = Volume_kontrak / Kapasitas_nama_pabrik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ekstrak data target lapangan, transformasikan ke skala rumus menentukan target ketersediaan sistem berbasis bisnis, periksa margin keselamatan terhadap ambang kritis.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Pabrik kapasitas 100.000 ton/tahun dengan kontrak pasok 95.000 ton membutuhkan A_prod &gt;= 95,0%. Hitung jika kapasitas naik ke 105.000 ton (90,5%).</p>
  <h4>Batas Cakupan</h4><p>Ruang lingkup 47C berhenti pada pemodelan menentukan target ketersediaan sistem berbasis bisnis; eksekusi perawatan lapangan diserahkan ke Buku 05/06.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan keluaran &#x27;B. Mengumpulkan data laju gagal generik (OREDA/IEEE)&#x27; dan memasok parameter Menentukan untuk &#x27;D. Alokasi target keandalan antar unit proses (RBD allocation)&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Memakai konstanta target generik tanpa menguji apakah kondisi kerja cocok dengan menentukan target ketersediaan sistem berbasis bisnis.</p>
  </details>
  <details>
  <summary><h3>D. Alokasi target keandalan antar unit proses (RBD allocation)</h3></summary>
  <p><strong>Catatan:</strong> Memecah target global menjadi batas keandalan per unit atau paket vendor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan evaluasi alokasi target keandalan antar unit proses (rbd allocation) untuk mendukung keputusan desain berbasis target.</p>
  <h4>Poin bahasan</h4><p>Memecah target global menjadi batas keandalan per unit atau paket vendor. (Smith, 2021, Ch. 7)</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter inti pada alokasi target keandalan antar unit proses (rbd allocation).</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dari spesifikasi nominal Alokasi, hitung koreksi faktor keandalan, dan dokumentasikan deviasi alokasi target keandalan antar unit proses (rbd allocation) bila ada.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Jika 4 unit seri memiliki target total 96%, masing-masing perlu sekitar 96%^(1/4) = 98,98%. Hitung untuk 5 unit seri (99,19%).</p>
  <h4>Batas Cakupan</h4><p>Bab 7D membatasi bahasan pada alokasi target keandalan antar unit proses (rbd allocation); uji fisik chamber dikerjakan terpisah pada Buku 06.</p>
  <h4>Keterkaitan</h4><p>Berawal dari &#x27;C. Menentukan target ketersediaan sistem berbasis bisnis&#x27;, hasil alokasi target keandalan antar unit proses (rbd allocation) diteruskan langsung guna memodelkan &#x27;E. Analisis trade-off belanja modal (CapEx) vs kehilangan produksi&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Menyamaratakan batas keandalan untuk semua paduan logam saat mengevaluasi alokasi target keandalan antar unit proses (rbd allocation).</p>
  </details>
  <details>
  <summary><h3>E. Analisis trade-off belanja modal (CapEx) vs kehilangan produksi</h3></summary>
  <p><strong>Catatan:</strong> Menjustifikasi penambahan unit cadangan atau tangki melalui penghematan downtime.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi batas aman analisis trade-off belanja modal (capex) vs kehilangan produksi memakai kriteria belanja sesuai standar.</p>
  <h4>Poin bahasan</h4><p>Menjustifikasi penambahan unit cadangan atau tangki melalui penghematan downtime. (Smith, 2021, Ch. 3)</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter inti pada analisis trade-off belanja modal (capex) vs kehilangan produksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Catat nilai input Analisis. 2) Masukkan ke persamaan pada Analisis trade-off belanja modal (CapEx) vs kehilangan produksi. 3) Bandingkan keluaran dengan batas izin.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Unit pompa cadangan seharga Rp1,5 miliar yang menghemat rugi Rp600 juta/tahun memiliki payback 2,5 tahun. Hitung payback jika rugi Rp1 miliar/tahun.</p>
  <h4>Batas Cakupan</h4><p>Cakupan 47E khusus fenomena Analisis dan trade; analisis RAM tingkat pabrik ada di Buku 05/06.</p>
  <h4>Keterkaitan</h4><p>Tersambung ke belakang dengan &#x27;D. Alokasi target keandalan antar unit proses (RBD allocation)&#x27; dan menyiapkan landasan kuantitatif menuju &#x27;Bab 8&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Melupakan efek variansi manufaktur yang memperburuk hasil estimasi analisis trade-off belanja modal (capex) vs kehilangan produksi secara signifikan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Keandalan sebagai Parameter Pengadaan dan Penerimaan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan cara menuliskan klausul RAM di dokumen tender dan mengujinya saat commissioning.</p>
  <details>
  <summary><h3>A. Merumuskan klausul spesifikasi MTBF dan MTTR yang terukur</h3></summary>
  <p><strong>Catatan:</strong> Hindari kalimat kabur seperti &#x27;mesin harus sangat andal&#x27;; tetapkan definisi gagal dan batas uji.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menganalisis merumuskan klausul spesifikasi mtbf dan mttr yang terukur menggunakan besaran Merumuskan secara terukur.</p>
  <h4>Poin bahasan</h4><p>Hindari kalimat kabur seperti &#x27;mesin harus sangat andal&#x27;; tetapkan definisi gagal dan batas uji. (Smith, 2021, Ch. 19)</p>
  <h4>Definisi &amp; notasi</h4><p>Wajib sebutkan kondisi operasi, definisi downtime, dan standar referensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah uji merumuskan klausul spesifikasi mtbf dan mttr yang terukur: identifikasi kondisi kerja, ukur besaran klausul, hitung proyeksi umur, lalu validasi toleransi.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Spesifikasi kontrak: MTBF &gt;= 4.000 jam, MTTR kurang dari atau sama dengan 6 jam, sehingga A_i &gt;= 99,85%. Hitung A_i jika vendor hanya menjamin MTBF 2.000 jam dan MTTR 8 jam.</p>
  <h4>Batas Cakupan</h4><p>Asumsi 48A: mekanisme tunggal dominan pada merumuskan klausul spesifikasi mtbf dan mttr yang terukur tanpa efek interaksi di luar data Smith.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan konsep klausul dari &#x27;Bab 7&#x27; sekaligus menjadi masukan kritis bagi &#x27;B. Meminta data keandalan dan FMECA dari pemasok&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Mengekstrapolasi kurva Merumuskan melampaui rentang eksperimen sehingga prediksi klausul meleset jauh.</p>
  </details>
  <details>
  <summary><h3>B. Meminta data keandalan dan FMECA dari pemasok</h3></summary>
  <p><strong>Catatan:</strong> Evaluasi tender tidak hanya berbasis harga terendah tetapi total biaya siklus hidup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung indikator meminta data keandalan dan fmeca dari pemasok berdasarkan hubungan data dan keandalan.</p>
  <h4>Poin bahasan</h4><p>Evaluasi tender tidak hanya berbasis harga terendah tetapi total biaya siklus hidup. (Smith, 2021, Ch. 19)</p>
  <h4>Definisi &amp; notasi</h4><p>Minta riwayat lapangan 3 tahun atau laporan uji kualifikasi ALT.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: tentukan parameter Meminta serta data, jalankan kalkulasi keandalan, kemudian audit kewajaran fisik hasilnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Vendor A harga Rp2 miliar (A=95%) vs Vendor B Rp2,3 miliar (A=98%); selisih rugi 3% downtime sering bernilai miliaran. Hitung titik impas bila rugi Rp500 juta per 1%.</p>
  <h4>Batas Cakupan</h4><p>Eksklusi 48B: prosedur kalibrasi instrumen laboratorium tidak dirinci karena fokus pada fisika data.</p>
  <h4>Keterkaitan</h4><p>Jembatan logika antara &#x27;A. Merumuskan klausul spesifikasi MTBF dan MTTR yang terukur&#x27; (Bab 8) menuju penerapan &#x27;C. Uji penerimaan pabrik (FAT) dan lapangan (SAT)&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan satuan Meminta saat mensubstitusi nilai meminta data keandalan dan fmeca dari pemasok ke rumus Smith.</p>
  </details>
  <details>
  <summary><h3>C. Uji penerimaan pabrik (FAT) dan lapangan (SAT)</h3></summary>
  <p><strong>Catatan:</strong> Verifikasi parameter maintainability, alarm, dan fungsi switch cadangan saat serah terima.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai dampak uji penerimaan pabrik (fat) dan lapangan (sat) terhadap keandalan komponen lewat parameter penerimaan.</p>
  <h4>Poin bahasan</h4><p>Verifikasi parameter maintainability, alarm, dan fungsi switch cadangan saat serah terima. (Smith, 2021, Ch. 19)</p>
  <h4>Definisi &amp; notasi</h4><p>Uji perpindahan otomatis pompa cadangan wajib di bawah 15 detik tanpa drop tekanan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ekstrak data pabrik lapangan, transformasikan ke skala rumus uji penerimaan pabrik (fat) dan lapangan (sat), periksa margin keselamatan terhadap ambang kritis.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Jika 5 kali simulasi failover berhasil dengan rata-rata 8 detik, kinerja memenuhi target dengan margin 46,7%. Hitung jika rata-rata 12 detik.</p>
  <h4>Batas Cakupan</h4><p>Ruang lingkup 48C berhenti pada pemodelan uji penerimaan pabrik (fat) dan lapangan (sat); eksekusi perawatan lapangan diserahkan ke Buku 05/06.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan keluaran &#x27;B. Meminta data keandalan dan FMECA dari pemasok&#x27; dan memasok parameter penerimaan untuk &#x27;D. Masa uji keandalan operasi (reliability run test)&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Memakai konstanta pabrik generik tanpa menguji apakah kondisi kerja cocok dengan uji penerimaan pabrik (fat) dan lapangan (sat).</p>
  </details>
  <details>
  <summary><h3>D. Masa uji keandalan operasi (reliability run test)</h3></summary>
  <p><strong>Catatan:</strong> Menjalankan pabrik 72 hingga 720 jam kontinu di kapasitas penuh sebelum berita acara serah terima.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan evaluasi masa uji keandalan operasi (reliability run test) untuk mendukung keputusan desain berbasis keandalan.</p>
  <h4>Poin bahasan</h4><p>Menjalankan pabrik 72 hingga 720 jam kontinu di kapasitas penuh sebelum berita acara serah terima. (Smith, 2021, Ch. 19)</p>
  <h4>Definisi &amp; notasi</h4><p>Target tipikal: minimal 98% uptime selama 30 hari (720 jam).</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dari spesifikasi nominal Masa, hitung koreksi faktor operasi, dan dokumentasikan deviasi masa uji keandalan operasi (reliability run test) bila ada.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Batas downtime diizinkan selama uji 720 jam pada target 98% = 14,4 jam. Hitung jika target 99% (7,2 jam).</p>
  <h4>Batas Cakupan</h4><p>Bab 8D membatasi bahasan pada masa uji keandalan operasi (reliability run test); uji fisik chamber dikerjakan terpisah pada Buku 06.</p>
  <h4>Keterkaitan</h4><p>Berawal dari &#x27;C. Uji penerimaan pabrik (FAT) dan lapangan (SAT)&#x27;, hasil masa uji keandalan operasi (reliability run test) diteruskan langsung guna memodelkan &#x27;E. Skema insentif dan penalti garansi kinerja (liquidated damages)&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Menyamaratakan batas operasi untuk semua paduan logam saat mengevaluasi masa uji keandalan operasi (reliability run test).</p>
  </details>
  <details>
  <summary><h3>E. Skema insentif dan penalti garansi kinerja (liquidated damages)</h3></summary>
  <p><strong>Catatan:</strong> Menyelaraskan kepentingan vendor dengan pemilik pabrik pasca serah terima.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi batas aman skema insentif dan penalti garansi kinerja (liquidated damages) memakai kriteria penalti sesuai standar.</p>
  <h4>Poin bahasan</h4><p>Menyelaraskan kepentingan vendor dengan pemilik pabrik pasca serah terima. (Smith, 2021, Ch. 19)</p>
  <h4>Definisi &amp; notasi</h4><p>Penalti dihitung proporsional terhadap kekurangan persen ketersediaan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Catat nilai input Skema. 2) Masukkan ke persamaan pada Skema insentif dan penalti garansi kinerja (liquidated damages). 3) Bandingkan keluaran dengan batas izin.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Jika denda Rp100 juta per 0,1% di bawah 97,0%, capaian aktual 96,4% memicu penalti Rp600 juta. Hitung pada capaian 96,8%.</p>
  <h4>Batas Cakupan</h4><p>Cakupan 48E khusus fenomena Skema dan insentif; analisis RAM tingkat pabrik ada di Buku 05/06.</p>
  <h4>Keterkaitan</h4><p>Tersambung ke belakang dengan &#x27;D. Masa uji keandalan operasi (reliability run test)&#x27; dan menyiapkan landasan kuantitatif menuju &#x27;Bab 9&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Melupakan efek variansi manufaktur yang memperburuk hasil estimasi skema insentif dan penalti garansi kinerja (liquidated damages) secara signifikan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Optimasi Suku Cadang (Spare Parts Optimization)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menggunakan distribusi Poisson untuk menentukan jumlah stok kritis tanpa menumpuk modal mati.</p>
  <details>
  <summary><h3>A. Klasifikasi suku cadang kritis (insurance spares)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan barang habis pakai rutin dari komponen mahal berwaktu tunggu panjang (lead time).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menganalisis klasifikasi suku cadang kritis (insurance spares) menggunakan besaran Klasifikasi secara terukur.</p>
  <h4>Poin bahasan</h4><p>Membedakan barang habis pakai rutin dari komponen mahal berwaktu tunggu panjang (lead time). (Smith, 2021, Ch. 15)</p>
  <h4>Definisi &amp; notasi</h4><p>Insurance spare: motor besar, impeller khusus, atau modul PLC utama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah uji klasifikasi suku cadang kritis (insurance spares): identifikasi kondisi kerja, ukur besaran suku, hitung proyeksi umur, lalu validasi toleransi.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Motor dengan lead time 180 hari tanpa stok dapat memicu rugi Rp18 miliar bila rugi Rp100 juta/hari. Bandingkan dengan harga motor Rp1,5 miliar.</p>
  <h4>Batas Cakupan</h4><p>Asumsi 49A: mekanisme tunggal dominan pada klasifikasi suku cadang kritis (insurance spares) tanpa efek interaksi di luar data Smith.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan konsep suku dari &#x27;Bab 8&#x27; sekaligus menjadi masukan kritis bagi &#x27;B. Model Poisson untuk probabilitas kehabisan stok (stockout)&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Mengekstrapolasi kurva Klasifikasi melampaui rentang eksperimen sehingga prediksi suku meleset jauh.</p>
  </details>
  <details>
  <summary><h3>B. Model Poisson untuk probabilitas kehabisan stok (stockout)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung peluang tersedianya part selama waktu tunggu pemesanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung indikator model poisson untuk probabilitas kehabisan stok (stockout) berdasarkan hubungan Poisson dan untuk.</p>
  <h4>Poin bahasan</h4><p>Menghitung peluang tersedianya part selama waktu tunggu pemesanan. (Smith, 2021, Ch. 15)</p>
  <h4>Definisi &amp; notasi</h4><p>P(&lt;= S) = sum_{k=0}^{S} exp(-L) L^k / k!; L = N x lambda x lead_time.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: tentukan parameter Model serta Poisson, jalankan kalkulasi untuk, kemudian audit kewajaran fisik hasilnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Jika rata-rata pemakaian selama lead time L = 0,5, stok S = 1 memberi tingkat layanan (fill rate) = e^-0,5(1 + 0,5) = 90,98%. Hitung untuk S = 2 (98,56%).</p>
  <h4>Batas Cakupan</h4><p>Eksklusi 49B: prosedur kalibrasi instrumen laboratorium tidak dirinci karena fokus pada fisika Poisson.</p>
  <h4>Keterkaitan</h4><p>Jembatan logika antara &#x27;A. Klasifikasi suku cadang kritis (insurance spares)&#x27; (Bab 9) menuju penerapan &#x27;C. Pertukaran biaya simpan vs biaya downtime produksi&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan satuan Model saat mensubstitusi nilai model poisson untuk probabilitas kehabisan stok (stockout) ke rumus Smith.</p>
  </details>
  <details>
  <summary><h3>C. Pertukaran biaya simpan vs biaya downtime produksi</h3></summary>
  <p><strong>Catatan:</strong> Mencari jumlah stok optimal yang meminimalkan total biaya harapan tahunan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai dampak pertukaran biaya simpan vs biaya downtime produksi terhadap keandalan komponen lewat parameter Pertukaran.</p>
  <h4>Poin bahasan</h4><p>Mencari jumlah stok optimal yang meminimalkan total biaya harapan tahunan. (Smith, 2021, Ch. 3)</p>
  <h4>Definisi &amp; notasi</h4><p>Biaya total = S x biaya_simpan + P_stockout x biaya_downtime.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ekstrak data biaya lapangan, transformasikan ke skala rumus pertukaran biaya simpan vs biaya downtime produksi, periksa margin keselamatan terhadap ambang kritis.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Menambah stok dari 1 ke 2 unit menambah biaya simpan Rp20 juta/tahun tetapi memangkas risiko rugi Rp80 juta/tahun (untung bersih Rp60 juta). Hitung rasio manfaat-biaya (4x).</p>
  <h4>Batas Cakupan</h4><p>Ruang lingkup 49C berhenti pada pemodelan pertukaran biaya simpan vs biaya downtime produksi; eksekusi perawatan lapangan diserahkan ke Buku 05/06.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan keluaran &#x27;B. Model Poisson untuk probabilitas kehabisan stok (stockout)&#x27; dan memasok parameter Pertukaran untuk &#x27;D. Strategi pooling suku cadang antar fasilitas&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Memakai konstanta biaya generik tanpa menguji apakah kondisi kerja cocok dengan pertukaran biaya simpan vs biaya downtime produksi.</p>
  </details>
  <details>
  <summary><h3>D. Strategi pooling suku cadang antar fasilitas</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan gudang kritis untuk beberapa lini atau pabrik berdekatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan evaluasi strategi pooling suku cadang antar fasilitas untuk mendukung keputusan desain berbasis pooling.</p>
  <h4>Poin bahasan</h4><p>Menggabungkan gudang kritis untuk beberapa lini atau pabrik berdekatan. (Smith, 2021, Ch. 15)</p>
  <h4>Definisi &amp; notasi</h4><p>Menurunkan kebutuhan stok total secara signifikan akibat efek agregasi variansi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dari spesifikasi nominal Strategi, hitung koreksi faktor suku, dan dokumentasikan deviasi strategi pooling suku cadang antar fasilitas bila ada.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Tiga pabrik masing-masing simpan 2 unit (total 6); pooling bersama sering cukup 3-4 unit (hemat 33-50% modal). Hitung nilai hemat bila 1 unit Rp200 juta.</p>
  <h4>Batas Cakupan</h4><p>Bab 9D membatasi bahasan pada strategi pooling suku cadang antar fasilitas; uji fisik chamber dikerjakan terpisah pada Buku 06.</p>
  <h4>Keterkaitan</h4><p>Berawal dari &#x27;C. Pertukaran biaya simpan vs biaya downtime produksi&#x27;, hasil strategi pooling suku cadang antar fasilitas diteruskan langsung guna memodelkan &#x27;E. Evaluasi berkala umur simpan (shelf life) di gudang&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Menyamaratakan batas suku untuk semua paduan logam saat mengevaluasi strategi pooling suku cadang antar fasilitas.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi berkala umur simpan (shelf life) di gudang</h3></summary>
  <p><strong>Catatan:</strong> Memastikan seal karet, kapasitor, dan oli cadangan tidak kedaluwarsa sebelum dipakai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi batas aman evaluasi berkala umur simpan (shelf life) di gudang memakai kriteria umur sesuai standar.</p>
  <h4>Poin bahasan</h4><p>Memastikan seal karet, kapasitor, dan oli cadangan tidak kedaluwarsa sebelum dipakai. (Smith, 2021, Ch. 13)</p>
  <h4>Definisi &amp; notasi</h4><p>Terapkan metode FEFO (First Expired, First Out).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Catat nilai input Evaluasi. 2) Masukkan ke persamaan pada Evaluasi berkala umur simpan (shelf life) di gudang. 3) Bandingkan keluaran dengan batas izin.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Dari 40 seal cadangan, 6 unit melewati umur simpan 5 tahun (15%) dan wajib diganti sebelum insiden terjadi. Hitung sisa unit layak pakai (34).</p>
  <h4>Batas Cakupan</h4><p>Cakupan 49E khusus fenomena Evaluasi dan berkala; analisis RAM tingkat pabrik ada di Buku 05/06.</p>
  <h4>Keterkaitan</h4><p>Tersambung ke belakang dengan &#x27;D. Strategi pooling suku cadang antar fasilitas&#x27; dan menyiapkan landasan kuantitatif menuju &#x27;Bab 10&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Melupakan efek variansi manufaktur yang memperburuk hasil estimasi evaluasi berkala umur simpan (shelf life) di gudang secara signifikan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Strategi Perawatan Berbasis Keandalan (RCM)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghubungkan output RAM dengan pemilihan tugas perawatan preventif, prediktif, atau run-to-failure.</p>
  <details>
  <summary><h3>A. Prinsip RCM dan tujuh pertanyaan baku</h3></summary>
  <p><strong>Catatan:</strong> Menentukan fungsi aset, mode gagal, konsekuensi keselamatan/ekonomi, serta tugas pencegahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menganalisis prinsip rcm dan tujuh pertanyaan baku menggunakan besaran Prinsip secara terukur.</p>
  <h4>Poin bahasan</h4><p>Menentukan fungsi aset, mode gagal, konsekuensi keselamatan/ekonomi, serta tugas pencegahan. (Smith, 2021, Ch. 16)</p>
  <h4>Definisi &amp; notasi</h4><p>Fokus melestarikan fungsi sistem, bukan sekadar merawat fisik mesin.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah uji prinsip rcm dan tujuh pertanyaan baku: identifikasi kondisi kerja, ukur besaran tujuh, hitung proyeksi umur, lalu validasi toleransi.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Dari 20 mode gagal di satu pompa, biasanya hanya 4-5 yang memerlukan jadwal PM/PdM ketat (20-25%). Hitung sisa mode yang cukup run-to-failure (15-16).</p>
  <h4>Batas Cakupan</h4><p>Asumsi 50A: mekanisme tunggal dominan pada prinsip rcm dan tujuh pertanyaan baku tanpa efek interaksi di luar data Smith.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan konsep tujuh dari &#x27;Bab 9&#x27; sekaligus menjadi masukan kritis bagi &#x27;B. Memilih PM berbasis waktu vs PdM berbasis kondisi&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Mengekstrapolasi kurva Prinsip melampaui rentang eksperimen sehingga prediksi tujuh meleset jauh.</p>
  </details>
  <details>
  <summary><h3>B. Memilih PM berbasis waktu vs PdM berbasis kondisi</h3></summary>
  <p><strong>Catatan:</strong> PM berbasis waktu efektif hanya pada pola aus (beta &gt; 1); PdM cocok untuk kegagalan acak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung indikator memilih pm berbasis waktu vs pdm berbasis kondisi berdasarkan hubungan berbasis dan waktu.</p>
  <h4>Poin bahasan</h4><p>PM berbasis waktu efektif hanya pada pola aus (beta &gt; 1); PdM cocok untuk kegagalan acak. (Smith, 2021, Ch. 16)</p>
  <h4>Definisi &amp; notasi</h4><p>Analisis getaran, termografi, dan oli mendeteksi awal kerusakan P-F interval.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: tentukan parameter Memilih serta berbasis, jalankan kalkulasi waktu, kemudian audit kewajaran fisik hasilnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Jika interval P-F bantalan adalah 6 minggu, jadwal inspeksi PdM wajib kurang dari atau sama dengan 3 minggu (setengah P-F). Hitung jadwal untuk P-F 10 minggu (&lt;= 5 minggu).</p>
  <h4>Batas Cakupan</h4><p>Eksklusi 50B: prosedur kalibrasi instrumen laboratorium tidak dirinci karena fokus pada fisika berbasis.</p>
  <h4>Keterkaitan</h4><p>Jembatan logika antara &#x27;A. Prinsip RCM dan tujuh pertanyaan baku&#x27; (Bab 10) menuju penerapan &#x27;C. Uji deteksi kegagalan tersembunyi (failure-finding)&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan satuan Memilih saat mensubstitusi nilai memilih pm berbasis waktu vs pdm berbasis kondisi ke rumus Smith.</p>
  </details>
  <details>
  <summary><h3>C. Uji deteksi kegagalan tersembunyi (failure-finding)</h3></summary>
  <p><strong>Catatan:</strong> Katup pengaman dan alarm tidak diketahui rusak sampai dites secara periodik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai dampak uji deteksi kegagalan tersembunyi (failure-finding) terhadap keandalan komponen lewat parameter deteksi.</p>
  <h4>Poin bahasan</h4><p>Katup pengaman dan alarm tidak diketahui rusak sampai dites secara periodik. (Smith, 2021, Ch. 16)</p>
  <h4>Definisi &amp; notasi</h4><p>Unavailability rata-rata = lambda x T_uji / 2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ekstrak data kegagalan lapangan, transformasikan ke skala rumus uji deteksi kegagalan tersembunyi (failure-finding), periksa margin keselamatan terhadap ambang kritis.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Katup dengan lambda = 0,02/tahun diuji tiap 1 tahun memiliki PFD rata-rata 0,01 (1%). Hitung jika diuji tiap 6 bulan (0,005).</p>
  <h4>Batas Cakupan</h4><p>Ruang lingkup 50C berhenti pada pemodelan uji deteksi kegagalan tersembunyi (failure-finding); eksekusi perawatan lapangan diserahkan ke Buku 05/06.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan keluaran &#x27;B. Memilih PM berbasis waktu vs PdM berbasis kondisi&#x27; dan memasok parameter deteksi untuk &#x27;D. Menilai biaya perawatan berlebih (over-maintenance)&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Memakai konstanta kegagalan generik tanpa menguji apakah kondisi kerja cocok dengan uji deteksi kegagalan tersembunyi (failure-finding).</p>
  </details>
  <details>
  <summary><h3>D. Menilai biaya perawatan berlebih (over-maintenance)</h3></summary>
  <p><strong>Catatan:</strong> Membongkar mesin terlalu sering justru memicu kegagalan bayi akibat human error.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan evaluasi menilai biaya perawatan berlebih (over-maintenance) untuk mendukung keputusan desain berbasis biaya.</p>
  <h4>Poin bahasan</h4><p>Membongkar mesin terlalu sering justru memicu kegagalan bayi akibat human error. (Smith, 2021, Ch. 16)</p>
  <h4>Definisi &amp; notasi</h4><p>Bandingkan biaya PM tahunan terhadap penurunan risiko gagal yang nyata.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dari spesifikasi nominal Menilai, hitung koreksi faktor perawatan, dan dokumentasikan deviasi menilai biaya perawatan berlebih (over-maintenance) bila ada.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Mengurangi frekuensi bongkar kompresor dari 2x menjadi 1x setahun menghemat Rp120 juta/tahun tanpa menaikkan downtime. Hitung penghematan 5 tahun (Rp600 juta).</p>
  <h4>Batas Cakupan</h4><p>Bab 10D membatasi bahasan pada menilai biaya perawatan berlebih (over-maintenance); uji fisik chamber dikerjakan terpisah pada Buku 06.</p>
  <h4>Keterkaitan</h4><p>Berawal dari &#x27;C. Uji deteksi kegagalan tersembunyi (failure-finding)&#x27;, hasil menilai biaya perawatan berlebih (over-maintenance) diteruskan langsung guna memodelkan &#x27;E. Integrasi jadwal RCM ke dalam sistem CMMS&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Menyamaratakan batas perawatan untuk semua paduan logam saat mengevaluasi menilai biaya perawatan berlebih (over-maintenance).</p>
  </details>
  <details>
  <summary><h3>E. Integrasi jadwal RCM ke dalam sistem CMMS</h3></summary>
  <p><strong>Catatan:</strong> Mengubah rencana perawatan menjadi perintah kerja otomatis dan melacak rasio kepatuhan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi batas aman integrasi jadwal rcm ke dalam sistem cmms memakai kriteria dalam sesuai standar.</p>
  <h4>Poin bahasan</h4><p>Mengubah rencana perawatan menjadi perintah kerja otomatis dan melacak rasio kepatuhan. (Smith, 2021, Ch. 13)</p>
  <h4>Definisi &amp; notasi</h4><p>Target kepatuhan jadwal PM &gt;= 90% dan porsi kerja terencana &gt;= 80%.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Catat nilai input Integrasi. 2) Masukkan ke persamaan pada Integrasi jadwal RCM ke dalam sistem CMMS. 3) Bandingkan keluaran dengan batas izin.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Jika 45 dari 50 jadwal PM selesai tepat waktu bulan ini, kepatuhan = 90%. Hitung selisih bila hanya 38 selesai (76%).</p>
  <h4>Batas Cakupan</h4><p>Cakupan 50E khusus fenomena Integrasi dan jadwal; analisis RAM tingkat pabrik ada di Buku 05/06.</p>
  <h4>Keterkaitan</h4><p>Tersambung ke belakang dengan &#x27;D. Menilai biaya perawatan berlebih (over-maintenance)&#x27; dan menyiapkan landasan kuantitatif menuju &#x27;Bab 11&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Melupakan efek variansi manufaktur yang memperburuk hasil estimasi integrasi jadwal rcm ke dalam sistem cmms secara signifikan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Analisis Data Lapangan dan Pengukuran KPI RAM</h2></summary>
<p><strong>Catatan:</strong> Bab ini memastikan pabrik merekam kejadian gagal dengan benar agar model RAM terus diperbarui.</p>
  <details>
  <summary><h3>A. Taksonomi pencatatan kegagalan standar (ISO 14224)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan kegagalan kritis, terdegradasi, dan insipien secara konsisten di CMMS.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menganalisis taksonomi pencatatan kegagalan standar (iso 14224) menggunakan besaran Taksonomi secara terukur.</p>
  <h4>Poin bahasan</h4><p>Membedakan kegagalan kritis, terdegradasi, dan insipien secara konsisten di CMMS. (Smith, 2021, Ch. 13)</p>
  <h4>Definisi &amp; notasi</h4><p>Catat kode situs, mode, mekanisme, waktu henti, dan biaya perbaikan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah uji taksonomi pencatatan kegagalan standar (iso 14224): identifikasi kondisi kerja, ukur besaran pencatatan, hitung proyeksi umur, lalu validasi toleransi.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Jika 20% tiket kerja diisi tanpa kode penyebab, akurasi analisis Pareto turun drastis. Hitung target perbaikan menuju kelengkapan &gt;= 95%.</p>
  <h4>Batas Cakupan</h4><p>Asumsi 51A: mekanisme tunggal dominan pada taksonomi pencatatan kegagalan standar (iso 14224) tanpa efek interaksi di luar data Smith.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan konsep pencatatan dari &#x27;Bab 10&#x27; sekaligus menjadi masukan kritis bagi &#x27;B. Memisahkan downtime terencana vs tak terencana&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Mengekstrapolasi kurva Taksonomi melampaui rentang eksperimen sehingga prediksi pencatatan meleset jauh.</p>
  </details>
  <details>
  <summary><h3>B. Memisahkan downtime terencana vs tak terencana</h3></summary>
  <p><strong>Catatan:</strong> Mencampur keduanya mengaburkan kinerja keandalan intrinsik peralatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung indikator memisahkan downtime terencana vs tak terencana berdasarkan hubungan downtime dan terencana.</p>
  <h4>Poin bahasan</h4><p>Mencampur keduanya mengaburkan kinerja keandalan intrinsik peralatan. (Smith, 2021, Ch. 13)</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio downtime tak terencana = jam henti paksa / total jam terjadwal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: tentukan parameter Memisahkan serta downtime, jalankan kalkulasi terencana, kemudian audit kewajaran fisik hasilnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Dari 300 jam henti setahun, 200 jam PM terencana dan 100 jam gagal mendadak (fraksi tak terencana 33,3%). Hitung porsi jika gagal mendadak ditekan ke 50 jam.</p>
  <h4>Batas Cakupan</h4><p>Eksklusi 51B: prosedur kalibrasi instrumen laboratorium tidak dirinci karena fokus pada fisika downtime.</p>
  <h4>Keterkaitan</h4><p>Jembatan logika antara &#x27;A. Taksonomi pencatatan kegagalan standar (ISO 14224)&#x27; (Bab 11) menuju penerapan &#x27;C. Dasbor KPI RAM bulanan bagi manajemen&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan satuan Memisahkan saat mensubstitusi nilai memisahkan downtime terencana vs tak terencana ke rumus Smith.</p>
  </details>
  <details>
  <summary><h3>C. Dasbor KPI RAM bulanan bagi manajemen</h3></summary>
  <p><strong>Catatan:</strong> Melacak tren A_o, MTBF, MTTR, backlog kerja, dan rasio PM vs CM.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai dampak dasbor kpi ram bulanan bagi manajemen terhadap keandalan komponen lewat parameter Dasbor.</p>
  <h4>Poin bahasan</h4><p>Melacak tren A_o, MTBF, MTTR, backlog kerja, dan rasio PM vs CM. (Smith, 2021, Ch. 13)</p>
  <h4>Definisi &amp; notasi</h4><p>Indikator awal membantu intervensi sebelum target kuartalan meleset.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ekstrak data bulanan lapangan, transformasikan ke skala rumus dasbor kpi ram bulanan bagi manajemen, periksa margin keselamatan terhadap ambang kritis.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Jika rasio PM:CM bergeser dari 80:20 ke 60:40, segera periksa kualitas suku cadang atau keterampilan teknisi. Hitung selisih poin persen (20 poin).</p>
  <h4>Batas Cakupan</h4><p>Ruang lingkup 51C berhenti pada pemodelan dasbor kpi ram bulanan bagi manajemen; eksekusi perawatan lapangan diserahkan ke Buku 05/06.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan keluaran &#x27;B. Memisahkan downtime terencana vs tak terencana&#x27; dan memasok parameter Dasbor untuk &#x27;D. Pembaruan Bayesian untuk data lapangan baru&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Memakai konstanta bulanan generik tanpa menguji apakah kondisi kerja cocok dengan dasbor kpi ram bulanan bagi manajemen.</p>
  </details>
  <details>
  <summary><h3>D. Pembaruan Bayesian untuk data lapangan baru</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan estimasi laju gagal generik awal (prior) dengan kejadian gagal aktual.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan evaluasi pembaruan bayesian untuk data lapangan baru untuk mendukung keputusan desain berbasis Bayesian.</p>
  <h4>Poin bahasan</h4><p>Menggabungkan estimasi laju gagal generik awal (prior) dengan kejadian gagal aktual. (Elsayed, 2021, Ch. 4)</p>
  <h4>Definisi &amp; notasi</h4><p>Menghasilkan estimasi laju gagal spesifik pabrik (posterior) yang semakin akurat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dari spesifikasi nominal Pembaruan, hitung koreksi faktor untuk, dan dokumentasikan deviasi pembaruan bayesian untuk data lapangan baru bila ada.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Jika prior memprediksi 4 gagal/tahun namun dalam 2 tahun aktual hanya 2 gagal (1/tahun), laju posterior bergeser turun. Hitung rasio penurunan observasi vs prior (0,25x).</p>
  <h4>Batas Cakupan</h4><p>Bab 11D membatasi bahasan pada pembaruan bayesian untuk data lapangan baru; uji fisik chamber dikerjakan terpisah pada Buku 06.</p>
  <h4>Keterkaitan</h4><p>Berawal dari &#x27;C. Dasbor KPI RAM bulanan bagi manajemen&#x27;, hasil pembaruan bayesian untuk data lapangan baru diteruskan langsung guna memodelkan &#x27;E. Analisis akar masalah (RCA) untuk kegagalan berulang&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Menyamaratakan batas untuk untuk semua paduan logam saat mengevaluasi pembaruan bayesian untuk data lapangan baru.</p>
  </details>
  <details>
  <summary><h3>E. Analisis akar masalah (RCA) untuk kegagalan berulang</h3></summary>
  <p><strong>Catatan:</strong> Menghentikan siklus bad actor yang memakan sebagian besar anggaran perawatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi batas aman analisis akar masalah (rca) untuk kegagalan berulang memakai kriteria masalah sesuai standar.</p>
  <h4>Poin bahasan</h4><p>Menghentikan siklus bad actor yang memakan sebagian besar anggaran perawatan. (Smith, 2021, Ch. 13)</p>
  <h4>Definisi &amp; notasi</h4><p>Gunakan pohon logika atau 5-Why didukung bukti fisik Buku 05.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Catat nilai input Analisis. 2) Masukkan ke persamaan pada Analisis akar masalah (RCA) untuk kegagalan berulang. 3) Bandingkan keluaran dengan batas izin.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Menyelesaikan 1 bad actor pompa yang gagal 6 kali/tahun menghemat 60 jam downtime/tahun. Hitung penghematan bila nilai produksi Rp20 juta/jam (Rp1,2 miliar).</p>
  <h4>Batas Cakupan</h4><p>Cakupan 51E khusus fenomena Analisis dan akar; analisis RAM tingkat pabrik ada di Buku 05/06.</p>
  <h4>Keterkaitan</h4><p>Tersambung ke belakang dengan &#x27;D. Pembaruan Bayesian untuk data lapangan baru&#x27; dan menyiapkan landasan kuantitatif menuju &#x27;Bab 12&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Melupakan efek variansi manufaktur yang memperburuk hasil estimasi analisis akar masalah (rca) untuk kegagalan berulang secara signifikan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: RAM untuk Sistem Keselamatan dan Integritas SIL</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan irisan antara ketersediaan produksi dan keandalan fungsi keselamatan (SIS).</p>
  <details>
  <summary><h3>A. Probability of Failure on Demand (PFD_avg)</h3></summary>
  <p><strong>Catatan:</strong> Peluang sistem keselamatan gagal bekerja saat bahaya muncul.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menganalisis probability of failure on demand (pfd_avg) menggunakan besaran Probability secara terukur.</p>
  <h4>Poin bahasan</h4><p>Peluang sistem keselamatan gagal bekerja saat bahaya muncul. (Smith, 2021, Ch. 22)</p>
  <h4>Definisi &amp; notasi</h4><p>PFD_avg menentukan tingkat Safety Integrity Level (SIL 1 sampai 4).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah uji probability of failure on demand (pfd_avg): identifikasi kondisi kerja, ukur besaran Failure, hitung proyeksi umur, lalu validasi toleransi.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: SIL 2 menuntut PFD_avg antara 10^-3 sampai 10^-2 (keandalan saat diminta 99-99,9%). Hitung rentang Risk Reduction Factor (100 hingga 1.000).</p>
  <h4>Batas Cakupan</h4><p>Asumsi 52A: mekanisme tunggal dominan pada probability of failure on demand (pfd_avg) tanpa efek interaksi di luar data Smith.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan konsep Failure dari &#x27;Bab 11&#x27; sekaligus menjadi masukan kritis bagi &#x27;B. Arsitektur voting 1oo2 vs 2oo3 pada instrumen keselamatan&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Mengekstrapolasi kurva Probability melampaui rentang eksperimen sehingga prediksi Failure meleset jauh.</p>
  </details>
  <details>
  <summary><h3>B. Arsitektur voting 1oo2 vs 2oo3 pada instrumen keselamatan</h3></summary>
  <p><strong>Catatan:</strong> Menyeimbangkan risiko gagal berbahaya (safety) dan risiko trip palsu (availability).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung indikator arsitektur voting 1oo2 vs 2oo3 pada instrumen keselamatan berdasarkan hubungan voting dan 1oo2.</p>
  <h4>Poin bahasan</h4><p>Menyeimbangkan risiko gagal berbahaya (safety) dan risiko trip palsu (availability). (Smith, 2021, Ch. 22)</p>
  <h4>Definisi &amp; notasi</h4><p>1oo2 kuat secara safety tetapi rentan trip palsu; 2oo3 unggul di keduanya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: tentukan parameter Arsitektur serta voting, jalankan kalkulasi 1oo2, kemudian audit kewajaran fisik hasilnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Tiga sensor tekanan 2oo3 memangkas trip palsu hampir seratus kali lipat dibanding 1oo2 sembari menjaga PFD rendah. Hitung jumlah jalur minimal harus setuju (2).</p>
  <h4>Batas Cakupan</h4><p>Eksklusi 52B: prosedur kalibrasi instrumen laboratorium tidak dirinci karena fokus pada fisika voting.</p>
  <h4>Keterkaitan</h4><p>Jembatan logika antara &#x27;A. Probability of Failure on Demand (PFD_avg)&#x27; (Bab 12) menuju penerapan &#x27;C. Partial Valve Stroke Testing (PVST)&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan satuan Arsitektur saat mensubstitusi nilai arsitektur voting 1oo2 vs 2oo3 pada instrumen keselamatan ke rumus Smith.</p>
  </details>
  <details>
  <summary><h3>C. Partial Valve Stroke Testing (PVST)</h3></summary>
  <p><strong>Catatan:</strong> Menguji gerak katup pengaman sebagian saat pabrik tetap berjalan untuk mendeteksi macet.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai dampak partial valve stroke testing (pvst) terhadap keandalan komponen lewat parameter Partial.</p>
  <h4>Poin bahasan</h4><p>Menguji gerak katup pengaman sebagian saat pabrik tetap berjalan untuk mendeteksi macet. (Smith, 2021, Ch. 22)</p>
  <h4>Definisi &amp; notasi</h4><p>Menaikkan faktor cakupan diagnostik tanpa harus shutdown penuh.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ekstrak data Valve lapangan, transformasikan ke skala rumus partial valve stroke testing (pvst), periksa margin keselamatan terhadap ambang kritis.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: PVST yang mendeteksi 70% mode gagal macet memperpanjang interval proof test penuh dari 1 tahun ke 2-3 tahun. Hitung sisa risiko tak terdeteksi (30%).</p>
  <h4>Batas Cakupan</h4><p>Ruang lingkup 52C berhenti pada pemodelan partial valve stroke testing (pvst); eksekusi perawatan lapangan diserahkan ke Buku 05/06.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan keluaran &#x27;B. Arsitektur voting 1oo2 vs 2oo3 pada instrumen keselamatan&#x27; dan memasok parameter Partial untuk &#x27;D. Peran Common Cause Failure dalam desain SIS&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Memakai konstanta Valve generik tanpa menguji apakah kondisi kerja cocok dengan partial valve stroke testing (pvst).</p>
  </details>
  <details>
  <summary><h3>D. Peran Common Cause Failure dalam desain SIS</h3></summary>
  <p><strong>Catatan:</strong> Satu kerusakan kabel atau korosi bersama dapat melumpuhkan seluruh jalur voting.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan evaluasi peran common cause failure dalam desain sis untuk mendukung keputusan desain berbasis Common.</p>
  <h4>Poin bahasan</h4><p>Satu kerusakan kabel atau korosi bersama dapat melumpuhkan seluruh jalur voting. (Smith, 2021, Ch. 8)</p>
  <h4>Definisi &amp; notasi</h4><p>Wajib pisahkan rute kabel dan pemasok teknologi bila memungkinkan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dari spesifikasi nominal Peran, hitung koreksi faktor Cause, dan dokumentasikan deviasi peran common cause failure dalam desain sis bila ada.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Nilai beta untuk arsitektur identik umumnya 5-10%, sedangkan beragam (diverse) turun ke 1-2%. Hitung rasio penurunan risiko (hingga 5x).</p>
  <h4>Batas Cakupan</h4><p>Bab 12D membatasi bahasan pada peran common cause failure dalam desain sis; uji fisik chamber dikerjakan terpisah pada Buku 06.</p>
  <h4>Keterkaitan</h4><p>Berawal dari &#x27;C. Partial Valve Stroke Testing (PVST)&#x27;, hasil peran common cause failure dalam desain sis diteruskan langsung guna memodelkan &#x27;E. Dokumentasi siklus hidup keselamatan (IEC 61508/61511)&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Menyamaratakan batas Cause untuk semua paduan logam saat mengevaluasi peran common cause failure dalam desain sis.</p>
  </details>
  <details>
  <summary><h3>E. Dokumentasi siklus hidup keselamatan (IEC 61508/61511)</h3></summary>
  <p><strong>Catatan:</strong> Menjaga bukti kepatuhan uji berkala katup dan logika keselamatan untuk audit regulasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi batas aman dokumentasi siklus hidup keselamatan (iec 61508/61511) memakai kriteria hidup sesuai standar.</p>
  <h4>Poin bahasan</h4><p>Menjaga bukti kepatuhan uji berkala katup dan logika keselamatan untuk audit regulasi. (Smith, 2021, Ch. 22)</p>
  <h4>Definisi &amp; notasi</h4><p>Target penyelesaian proof test tepat waktu = 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Catat nilai input Dokumentasi. 2) Masukkan ke persamaan pada Dokumentasi siklus hidup keselamatan (IEC 61508/61511). 3) Bandingkan keluaran dengan batas izin.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Dari 25 instrumen SIS, jika 24 diuji tepat waktu dan 1 tertunda, kepatuhan = 96% (wajib segera dijadwalkan). Hitung kekurangan unit (1).</p>
  <h4>Batas Cakupan</h4><p>Cakupan 52E khusus fenomena Dokumentasi dan siklus; analisis RAM tingkat pabrik ada di Buku 05/06.</p>
  <h4>Keterkaitan</h4><p>Tersambung ke belakang dengan &#x27;D. Peran Common Cause Failure dalam desain SIS&#x27; dan menyiapkan landasan kuantitatif menuju &#x27;Bab 13&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Melupakan efek variansi manufaktur yang memperburuk hasil estimasi dokumentasi siklus hidup keselamatan (iec 61508/61511) secara signifikan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Risiko Teknis, K3, dan Manajemen Keandalan</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum integrasi aspek keselamatan kerja, lingkungan, dan organisasi dalam pelaksanaan RAM.</p>
  <details>
  <summary><h3>A. Keselamatan saat melakukan perbaikan (LOTO)</h3></summary>
  <p><strong>Catatan:</strong> Memastikan target MTTR rendah tidak pernah mengorbankan prosedur isolasi energi aman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menganalisis keselamatan saat melakukan perbaikan (loto) menggunakan besaran Keselamatan secara terukur.</p>
  <h4>Poin bahasan</h4><p>Memastikan target MTTR rendah tidak pernah mengorbankan prosedur isolasi energi aman. (Smith, 2021, Ch. 20)</p>
  <h4>Definisi &amp; notasi</h4><p>Waktu LOTO wajib dimasukkan sebagai bagian sah dari perencanaan MTTR.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah uji keselamatan saat melakukan perbaikan (loto): identifikasi kondisi kerja, ukur besaran saat, hitung proyeksi umur, lalu validasi toleransi.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Menambahkan 30 menit prosedur LOTO wajib pada perbaikan 3 jam memberi total 3,5 jam aman. Hitung selisih persen waktu (+16,7%).</p>
  <h4>Batas Cakupan</h4><p>Asumsi 53A: mekanisme tunggal dominan pada keselamatan saat melakukan perbaikan (loto) tanpa efek interaksi di luar data Smith.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan konsep saat dari &#x27;Bab 12&#x27; sekaligus menjadi masukan kritis bagi &#x27;B. Mengelola kompetensi teknisi dan tim keandalan&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Mengekstrapolasi kurva Keselamatan melampaui rentang eksperimen sehingga prediksi saat meleset jauh.</p>
  </details>
  <details>
  <summary><h3>B. Mengelola kompetensi teknisi dan tim keandalan</h3></summary>
  <p><strong>Catatan:</strong> Pelatihan diagnosis dan perakitan presisi menekan human error saat overhaul.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung indikator mengelola kompetensi teknisi dan tim keandalan berdasarkan hubungan kompetensi dan teknisi.</p>
  <h4>Poin bahasan</h4><p>Pelatihan diagnosis dan perakitan presisi menekan human error saat overhaul. (Smith, 2021, Ch. 18)</p>
  <h4>Definisi &amp; notasi</h4><p>Sertifikasi dasar vibrasi, pelumasan, dan alignment meningkatkan MTBF pasca servis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: tentukan parameter Mengelola serta kompetensi, jalankan kalkulasi teknisi, kemudian audit kewajaran fisik hasilnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Penurunan kesalahan perakitan dari 8% ke 2% menaikkan rasio sukses overhaul dari 92% ke 98%. Hitung tambahan unit sukses dari 50 overhaul (+3).</p>
  <h4>Batas Cakupan</h4><p>Eksklusi 53B: prosedur kalibrasi instrumen laboratorium tidak dirinci karena fokus pada fisika kompetensi.</p>
  <h4>Keterkaitan</h4><p>Jembatan logika antara &#x27;A. Keselamatan saat melakukan perbaikan (LOTO)&#x27; (Bab 13) menuju penerapan &#x27;C. Penyelarasan insentif produksi dan pemeliharaan&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan satuan Mengelola saat mensubstitusi nilai mengelola kompetensi teknisi dan tim keandalan ke rumus Smith.</p>
  </details>
  <details>
  <summary><h3>C. Penyelarasan insentif produksi dan pemeliharaan</h3></summary>
  <p><strong>Catatan:</strong> Mencegah budaya menunda PM demi mengejar target output jangka pendek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai dampak penyelarasan insentif produksi dan pemeliharaan terhadap keandalan komponen lewat parameter Penyelarasan.</p>
  <h4>Poin bahasan</h4><p>Mencegah budaya menunda PM demi mengejar target output jangka pendek. (Smith, 2021, Ch. 18)</p>
  <h4>Definisi &amp; notasi</h4><p>Gunakan KPI bersama berupa ketersediaan produksi jangka panjang dan biaya/ton.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ekstrak data insentif lapangan, transformasikan ke skala rumus penyelarasan insentif produksi dan pemeliharaan, periksa margin keselamatan terhadap ambang kritis.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Menunda PM pompa 2 minggu dapat memicu rusak fatal senilai 10x biaya PM (misal Rp300 juta vs Rp30 juta). Hitung rasio kerugian bersih (9x).</p>
  <h4>Batas Cakupan</h4><p>Ruang lingkup 53C berhenti pada pemodelan penyelarasan insentif produksi dan pemeliharaan; eksekusi perawatan lapangan diserahkan ke Buku 05/06.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan keluaran &#x27;B. Mengelola kompetensi teknisi dan tim keandalan&#x27; dan memasok parameter Penyelarasan untuk &#x27;D. Audit berkala program RAM organisasi&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Memakai konstanta insentif generik tanpa menguji apakah kondisi kerja cocok dengan penyelarasan insentif produksi dan pemeliharaan.</p>
  </details>
  <details>
  <summary><h3>D. Audit berkala program RAM organisasi</h3></summary>
  <p><strong>Catatan:</strong> Meninjau efektivitas studi RAM, stok suku cadang, dan tindak lanjut RCA tiap tahun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan evaluasi audit berkala program ram organisasi untuk mendukung keputusan desain berbasis berkala.</p>
  <h4>Poin bahasan</h4><p>Meninjau efektivitas studi RAM, stok suku cadang, dan tindak lanjut RCA tiap tahun. (Smith, 2021, Ch. 18)</p>
  <h4>Definisi &amp; notasi</h4><p>Target penutupan rekomendasi audit kritis dalam 90 hari.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dari spesifikasi nominal Audit, hitung koreksi faktor program, dan dokumentasikan deviasi audit berkala program ram organisasi bila ada.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Dari 10 rekomendasi audit RAM, 8 selesai tepat waktu (80%) dan 2 dalam proses. Hitung kekurangan untuk 100% (2).</p>
  <h4>Batas Cakupan</h4><p>Bab 13D membatasi bahasan pada audit berkala program ram organisasi; uji fisik chamber dikerjakan terpisah pada Buku 06.</p>
  <h4>Keterkaitan</h4><p>Berawal dari &#x27;C. Penyelarasan insentif produksi dan pemeliharaan&#x27;, hasil audit berkala program ram organisasi diteruskan langsung guna memodelkan &#x27;E. Transparansi pelaporan ketidakpastian kepada eksekutif&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Menyamaratakan batas program untuk semua paduan logam saat mengevaluasi audit berkala program ram organisasi.</p>
  </details>
  <details>
  <summary><h3>E. Transparansi pelaporan ketidakpastian kepada eksekutif</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan hasil RAM sebagai rentang P10-P50-P90 agar keputusan modal realistis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi batas aman transparansi pelaporan ketidakpastian kepada eksekutif memakai kriteria ketidakpastian sesuai standar.</p>
  <h4>Poin bahasan</h4><p>Menyajikan hasil RAM sebagai rentang P10-P50-P90 agar keputusan modal realistis. (Smith, 2021, Ch. 18)</p>
  <h4>Definisi &amp; notasi</h4><p>Menghindari janji palsu ketersediaan 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Catat nilai input Transparansi. 2) Masukkan ke persamaan pada Transparansi pelaporan ketidakpastian kepada eksekutif. 3) Bandingkan keluaran dengan batas izin.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Pabrik baru diproyeksikan beroperasi pada P50 = 96,5% dengan P90 = 94,8% dan P10 = 97,8%. Hitung lebar pita ketidakpastian (3,0%).</p>
  <h4>Batas Cakupan</h4><p>Cakupan 53E khusus fenomena Transparansi dan pelaporan; analisis RAM tingkat pabrik ada di Buku 05/06.</p>
  <h4>Keterkaitan</h4><p>Tersambung ke belakang dengan &#x27;D. Audit berkala program RAM organisasi&#x27; dan menyiapkan landasan kuantitatif menuju &#x27;Bab 14&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Melupakan efek variansi manufaktur yang memperburuk hasil estimasi transparansi pelaporan ketidakpastian kepada eksekutif secara signifikan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Studi Kasus RAM 1: Stasiun Pompa Proses Industri</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan RBD, Markov, dan evaluasi biaya siklus hidup pada sistem pompa 2x100%.</p>
  <details>
  <summary><h3>A. Deskripsi konfigurasi dan data gagal awal</h3></summary>
  <p><strong>Catatan:</strong> Dua pompa sentrifugal (1 jalan, 1 siaga panas) melayani laju 500 m^3/jam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menganalisis deskripsi konfigurasi dan data gagal awal menggunakan besaran Deskripsi secara terukur.</p>
  <h4>Poin bahasan</h4><p>Dua pompa sentrifugal (1 jalan, 1 siaga panas) melayani laju 500 m^3/jam. (Smith, 2021, Ch. 7)</p>
  <h4>Definisi &amp; notasi</h4><p>Pompa MTTF = 8.760 jam (1 gagal/tahun), MTTR = 12 jam, A_unit = 99,86%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah uji deskripsi konfigurasi dan data gagal awal: identifikasi kondisi kerja, ukur besaran konfigurasi, hitung proyeksi umur, lalu validasi toleransi.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Dengan switch otomatis andal, A_sistem naik ke 99,999%. Hitung jam downtime tahunan satu pompa tunggal (12 jam).</p>
  <h4>Batas Cakupan</h4><p>Asumsi 54A: mekanisme tunggal dominan pada deskripsi konfigurasi dan data gagal awal tanpa efek interaksi di luar data Smith.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan konsep konfigurasi dari &#x27;Bab 13&#x27; sekaligus menjadi masukan kritis bagi &#x27;B. Dampak waktu tunggu seal cadangan pada A_o&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Mengekstrapolasi kurva Deskripsi melampaui rentang eksperimen sehingga prediksi konfigurasi meleset jauh.</p>
  </details>
  <details>
  <summary><h3>B. Dampak waktu tunggu seal cadangan pada A_o</h3></summary>
  <p><strong>Catatan:</strong> Tanpa stok mechanical seal lokal, lead time pengiriman 7 hari (168 jam) melumpuhkan sistem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung indikator dampak waktu tunggu seal cadangan pada a_o berdasarkan hubungan waktu dan tunggu.</p>
  <h4>Poin bahasan</h4><p>Tanpa stok mechanical seal lokal, lead time pengiriman 7 hari (168 jam) melumpuhkan sistem. (Smith, 2021, Ch. 15)</p>
  <h4>Definisi &amp; notasi</h4><p>Downtime total membengkak dari 12 jam menjadi 180 jam saat kedua pompa terdampak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: tentukan parameter Dampak serta waktu, jalankan kalkulasi tunggu, kemudian audit kewajaran fisik hasilnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Menyimpan 2 seal lokal seharga Rp40 juta memangkas MDT kembali ke 12 jam. Hitung rasio penurunan downtime (93,3%).</p>
  <h4>Batas Cakupan</h4><p>Eksklusi 54B: prosedur kalibrasi instrumen laboratorium tidak dirinci karena fokus pada fisika waktu.</p>
  <h4>Keterkaitan</h4><p>Jembatan logika antara &#x27;A. Deskripsi konfigurasi dan data gagal awal&#x27; (Bab 14) menuju penerapan &#x27;C. Penambahan faktor gagal bersama (CCF) kelistrikan&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan satuan Dampak saat mensubstitusi nilai dampak waktu tunggu seal cadangan pada a_o ke rumus Smith.</p>
  </details>
  <details>
  <summary><h3>C. Penambahan faktor gagal bersama (CCF) kelistrikan</h3></summary>
  <p><strong>Catatan:</strong> Kedua pompa tersambung ke satu panel MCC yang sama tanpa suplai cadangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai dampak penambahan faktor gagal bersama (ccf) kelistrikan terhadap keandalan komponen lewat parameter Penambahan.</p>
  <h4>Poin bahasan</h4><p>Kedua pompa tersambung ke satu panel MCC yang sama tanpa suplai cadangan. (Smith, 2021, Ch. 8)</p>
  <h4>Definisi &amp; notasi</h4><p>Unavailability panel listrik = 0,0005 mendominasi seluruh sistem pompa.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ekstrak data faktor lapangan, transformasikan ke skala rumus penambahan faktor gagal bersama (ccf) kelistrikan, periksa margin keselamatan terhadap ambang kritis.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Pemisahan jalur MCC ke dua busbar menurunkan unavailability bersama hingga 80%. Hitung unavailability baru (0,0001).</p>
  <h4>Batas Cakupan</h4><p>Ruang lingkup 54C berhenti pada pemodelan penambahan faktor gagal bersama (ccf) kelistrikan; eksekusi perawatan lapangan diserahkan ke Buku 05/06.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan keluaran &#x27;B. Dampak waktu tunggu seal cadangan pada A_o&#x27; dan memasok parameter Penambahan untuk &#x27;D. Evaluasi opsi modifikasi dan payback&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Memakai konstanta faktor generik tanpa menguji apakah kondisi kerja cocok dengan penambahan faktor gagal bersama (ccf) kelistrikan.</p>
  </details>
  <details>
  <summary><h3>D. Evaluasi opsi modifikasi dan payback</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan biaya pasang busbar terpisah + stok seal vs penurunan risiko rugi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan evaluasi evaluasi opsi modifikasi dan payback untuk mendukung keputusan desain berbasis opsi.</p>
  <h4>Poin bahasan</h4><p>Membandingkan biaya pasang busbar terpisah + stok seal vs penurunan risiko rugi. (Smith, 2021, Ch. 3)</p>
  <h4>Definisi &amp; notasi</h4><p>Total investasi modifikasi Rp300 juta; penghematan risiko rugi Rp450 juta/tahun.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dari spesifikasi nominal Evaluasi, hitung koreksi faktor modifikasi, dan dokumentasikan deviasi evaluasi opsi modifikasi dan payback bila ada.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Payback period tercapai dalam 8 bulan (0,67 tahun). Hitung penghematan bersih 5 tahun (Rp1,95 miliar).</p>
  <h4>Batas Cakupan</h4><p>Bab 14D membatasi bahasan pada evaluasi opsi modifikasi dan payback; uji fisik chamber dikerjakan terpisah pada Buku 06.</p>
  <h4>Keterkaitan</h4><p>Berawal dari &#x27;C. Penambahan faktor gagal bersama (CCF) kelistrikan&#x27;, hasil evaluasi opsi modifikasi dan payback diteruskan langsung guna memodelkan &#x27;E. Rekomendasi jadwal PM dan rotasi pompa&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Menyamaratakan batas modifikasi untuk semua paduan logam saat mengevaluasi evaluasi opsi modifikasi dan payback.</p>
  </details>
  <details>
  <summary><h3>E. Rekomendasi jadwal PM dan rotasi pompa</h3></summary>
  <p><strong>Catatan:</strong> Menukar pompa aktif setiap 500 jam agar keausan seal merata dan pompa siaga tetap siap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi batas aman rekomendasi jadwal pm dan rotasi pompa memakai kriteria rotasi sesuai standar.</p>
  <h4>Poin bahasan</h4><p>Menukar pompa aktif setiap 500 jam agar keausan seal merata dan pompa siaga tetap siap. (Smith, 2021, Ch. 16)</p>
  <h4>Definisi &amp; notasi</h4><p>Rotasi rutin mencegah macet poros (shaft seizure) pada unit cadangan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Catat nilai input Rekomendasi. 2) Masukkan ke persamaan pada Rekomendasi jadwal PM dan rotasi pompa. 3) Bandingkan keluaran dengan batas izin.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Dalam 1 tahun (8.760 jam), rotasi tiap 500 jam menghasilkan sekitar 17 kali pertukaran. Hitung jika interval 720 jam (12 kali).</p>
  <h4>Batas Cakupan</h4><p>Cakupan 54E khusus fenomena Rekomendasi dan jadwal; analisis RAM tingkat pabrik ada di Buku 05/06.</p>
  <h4>Keterkaitan</h4><p>Tersambung ke belakang dengan &#x27;D. Evaluasi opsi modifikasi dan payback&#x27; dan menyiapkan landasan kuantitatif menuju &#x27;Bab 15&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Melupakan efek variansi manufaktur yang memperburuk hasil estimasi rekomendasi jadwal pm dan rotasi pompa secara signifikan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Studi Kasus RAM 2: Lini Manufaktur Seri dengan Buffer</h2></summary>
<p><strong>Catatan:</strong> Bab ini menganalisis efek tangki/konveyor penyangga terhadap ketersediaan lini produksi.</p>
  <details>
  <summary><h3>A. Pemetaan 4 stasiun kerja seri tanpa penyangga</h3></summary>
  <p><strong>Catatan:</strong> Mesin A (97%), B (96%), C (98%), D (97%) terhubung langsung tanpa stok antara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menganalisis pemetaan 4 stasiun kerja seri tanpa penyangga menggunakan besaran Pemetaan secara terukur.</p>
  <h4>Poin bahasan</h4><p>Mesin A (97%), B (96%), C (98%), D (97%) terhubung langsung tanpa stok antara. (Elsayed, 2021, Ch. 2)</p>
  <h4>Definisi &amp; notasi</h4><p>Ketersediaan total = 0,97 x 0,96 x 0,98 x 0,97 = 88,52%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah uji pemetaan 4 stasiun kerja seri tanpa penyangga: identifikasi kondisi kerja, ukur besaran stasiun, hitung proyeksi umur, lalu validasi toleransi.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Rugi produksi mencapai 11,48% (~1.005 jam/tahun). Hitung jika seluruh mesin diperbaiki ke 98% (92,24%).</p>
  <h4>Batas Cakupan</h4><p>Asumsi 55A: mekanisme tunggal dominan pada pemetaan 4 stasiun kerja seri tanpa penyangga tanpa efek interaksi di luar data Elsayed.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan konsep stasiun dari &#x27;Bab 14&#x27; sekaligus menjadi masukan kritis bagi &#x27;B. Penambahan buffer antara mesin terlemah (B dan C)&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Mengekstrapolasi kurva Pemetaan melampaui rentang eksperimen sehingga prediksi stasiun meleset jauh.</p>
  </details>
  <details>
  <summary><h3>B. Penambahan buffer antara mesin terlemah (B dan C)</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan konveyor penyangga berkapasitas 2 jam kerja setelah Mesin B.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung indikator penambahan buffer antara mesin terlemah (b dan c) berdasarkan hubungan buffer dan antara.</p>
  <h4>Poin bahasan</h4><p>Menempatkan konveyor penyangga berkapasitas 2 jam kerja setelah Mesin B. (Smith, 2021, Ch. 9)</p>
  <h4>Definisi &amp; notasi</h4><p>Gangguan singkat di bawah 2 jam pada B tidak menghentikan C dan D.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: tentukan parameter Penambahan serta buffer, jalankan kalkulasi antara, kemudian audit kewajaran fisik hasilnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Bila 70% kerusakan Mesin B berdurasi di bawah 2 jam, rugi propagasi turun 70%. Hitung kenaikan ketersediaan efektif sekitar +2,8%.</p>
  <h4>Batas Cakupan</h4><p>Eksklusi 55B: prosedur kalibrasi instrumen laboratorium tidak dirinci karena fokus pada fisika buffer.</p>
  <h4>Keterkaitan</h4><p>Jembatan logika antara &#x27;A. Pemetaan 4 stasiun kerja seri tanpa penyangga&#x27; (Bab 15) menuju penerapan &#x27;C. Penargetan perbaikan pada bottleneck utama&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan satuan Penambahan saat mensubstitusi nilai penambahan buffer antara mesin terlemah (b dan c) ke rumus Smith.</p>
  </details>
  <details>
  <summary><h3>C. Penargetan perbaikan pada bottleneck utama</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan MTTR Mesin B dari 6 jam menjadi 3 jam lewat penerapan LRU dan stok lokal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai dampak penargetan perbaikan pada bottleneck utama terhadap keandalan komponen lewat parameter Penargetan.</p>
  <h4>Poin bahasan</h4><p>Menurunkan MTTR Mesin B dari 6 jam menjadi 3 jam lewat penerapan LRU dan stok lokal. (Smith, 2021, Ch. 14)</p>
  <h4>Definisi &amp; notasi</h4><p>Availability Mesin B naik dari 96,0% menjadi 97,96%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ekstrak data perbaikan lapangan, transformasikan ke skala rumus penargetan perbaikan pada bottleneck utama, periksa margin keselamatan terhadap ambang kritis.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Kenaikan hampir 2% pada 1 mesin langsung mendongkrak total lini menjadi di atas 90,3%. Hitung persentase penurunan jam gagal B (50%).</p>
  <h4>Batas Cakupan</h4><p>Ruang lingkup 55C berhenti pada pemodelan penargetan perbaikan pada bottleneck utama; eksekusi perawatan lapangan diserahkan ke Buku 05/06.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan keluaran &#x27;B. Penambahan buffer antara mesin terlemah (B dan C)&#x27; dan memasok parameter Penargetan untuk &#x27;D. Perbandingan investasi buffer vs mesin ganda&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Memakai konstanta perbaikan generik tanpa menguji apakah kondisi kerja cocok dengan penargetan perbaikan pada bottleneck utama.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan investasi buffer vs mesin ganda</h3></summary>
  <p><strong>Catatan:</strong> Buffer jauh lebih murah daripada membeli satu Mesin B cadangan penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan evaluasi perbandingan investasi buffer vs mesin ganda untuk mendukung keputusan desain berbasis investasi.</p>
  <h4>Poin bahasan</h4><p>Buffer jauh lebih murah daripada membeli satu Mesin B cadangan penuh. (Smith, 2021, Ch. 3)</p>
  <h4>Definisi &amp; notasi</h4><p>Biaya buffer Rp200 juta vs mesin cadangan Rp2,5 miliar (lebih hemat 92%).</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dari spesifikasi nominal Perbandingan, hitung koreksi faktor buffer, dan dokumentasikan deviasi perbandingan investasi buffer vs mesin ganda bila ada.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Buffer menutup 70% masalah dengan hanya 8% biaya mesin cadangan. Hitung rasio efisiensi biaya.</p>
  <h4>Batas Cakupan</h4><p>Bab 15D membatasi bahasan pada perbandingan investasi buffer vs mesin ganda; uji fisik chamber dikerjakan terpisah pada Buku 06.</p>
  <h4>Keterkaitan</h4><p>Berawal dari &#x27;C. Penargetan perbaikan pada bottleneck utama&#x27;, hasil perbandingan investasi buffer vs mesin ganda diteruskan langsung guna memodelkan &#x27;E. Pemantauan pasca implementasi selama 6 bulan&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Menyamaratakan batas buffer untuk semua paduan logam saat mengevaluasi perbandingan investasi buffer vs mesin ganda.</p>
  </details>
  <details>
  <summary><h3>E. Pemantauan pasca implementasi selama 6 bulan</h3></summary>
  <p><strong>Catatan:</strong> Memvalidasi prediksi simulasi terhadap capaian OEE dan A_o aktual di lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi batas aman pemantauan pasca implementasi selama 6 bulan memakai kriteria implementasi sesuai standar.</p>
  <h4>Poin bahasan</h4><p>Memvalidasi prediksi simulasi terhadap capaian OEE dan A_o aktual di lapangan. (Smith, 2021, Ch. 13)</p>
  <h4>Definisi &amp; notasi</h4><p>Target evaluasi: selisih aktual vs model kurang dari plus-minus 1,5%.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Catat nilai input Pemantauan. 2) Masukkan ke persamaan pada Pemantauan pasca implementasi selama 6 bulan. 3) Bandingkan keluaran dengan batas izin.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Jika model memprediksi 91,0% dan aktual mencapai 90,4%, galat hanya 0,6% (valid). Hitung jika aktual 88,5% (2,5%, perlu kalibrasi ulang).</p>
  <h4>Batas Cakupan</h4><p>Cakupan 55E khusus fenomena Pemantauan dan pasca; analisis RAM tingkat pabrik ada di Buku 05/06.</p>
  <h4>Keterkaitan</h4><p>Tersambung ke belakang dengan &#x27;D. Perbandingan investasi buffer vs mesin ganda&#x27; dan menyiapkan landasan kuantitatif menuju &#x27;Bab 16&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Melupakan efek variansi manufaktur yang memperburuk hasil estimasi pemantauan pasca implementasi selama 6 bulan secara signifikan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Kesalahan Umum dalam Pemodelan dan Penerapan RAM</h2></summary>
<p><strong>Catatan:</strong> Bab ini mencegah perangkap klasik yang membuat angka ketersediaan tinggi di atas kertas tetapi rendah di pabrik.</p>
  <details>
  <summary><h3>A. Menyamakan A_i dengan A_o saat menjanjikan output</h3></summary>
  <p><strong>Catatan:</strong> Mengabaikan waktu tunggu logistik, izin kerja, dan turnaround terencana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menganalisis menyamakan a_i dengan a_o saat menjanjikan output menggunakan besaran Menyamakan secara terukur.</p>
  <h4>Poin bahasan</h4><p>Mengabaikan waktu tunggu logistik, izin kerja, dan turnaround terencana. (Smith, 2021, Ch. 2)</p>
  <h4>Definisi &amp; notasi</h4><p>A_i bisa 99,2% sementara A_o aktual hanya 94,0%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah uji menyamakan a_i dengan a_o saat menjanjikan output: identifikasi kondisi kerja, ukur besaran dengan, hitung proyeksi umur, lalu validasi toleransi.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Selisih 5,2% setara kehilangan 455 jam produksi per tahun. Hitung nilai kerugian jika Rp30 juta/jam (Rp13,65 miliar).</p>
  <h4>Batas Cakupan</h4><p>Asumsi 56A: mekanisme tunggal dominan pada menyamakan a_i dengan a_o saat menjanjikan output tanpa efek interaksi di luar data Smith.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan konsep dengan dari &#x27;Bab 15&#x27; sekaligus menjadi masukan kritis bagi &#x27;B. Mengabaikan Common Cause Failure pada sistem paralel&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Mengekstrapolasi kurva Menyamakan melampaui rentang eksperimen sehingga prediksi dengan meleset jauh.</p>
  </details>
  <details>
  <summary><h3>B. Mengabaikan Common Cause Failure pada sistem paralel</h3></summary>
  <p><strong>Catatan:</strong> Menghitung dua unit seri listrik tunggal sebagai 1 - q^2 sempurna.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung indikator mengabaikan common cause failure pada sistem paralel berdasarkan hubungan Common dan Cause.</p>
  <h4>Poin bahasan</h4><p>Menghitung dua unit seri listrik tunggal sebagai 1 - q^2 sempurna. (Smith, 2021, Ch. 8)</p>
  <h4>Definisi &amp; notasi</h4><p>CCF membuat unavailability realistis 5-20x lebih buruk dari rumus independen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: tentukan parameter Mengabaikan serta Common, jalankan kalkulasi Cause, kemudian audit kewajaran fisik hasilnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Rumus polos memberi 0,0001 tetapi CCF menaikkan ke 0,0015 (15x lipat). Hitung jam downtime pada 8.760 jam (13,1 jam vs 0,88 jam).</p>
  <h4>Batas Cakupan</h4><p>Eksklusi 56B: prosedur kalibrasi instrumen laboratorium tidak dirinci karena fokus pada fisika Common.</p>
  <h4>Keterkaitan</h4><p>Jembatan logika antara &#x27;A. Menyamakan A_i dengan A_o saat menjanjikan output&#x27; (Bab 16) menuju penerapan &#x27;C. Memakai data generik tanpa penyesuaian lingkungan&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan satuan Mengabaikan saat mensubstitusi nilai mengabaikan common cause failure pada sistem paralel ke rumus Smith.</p>
  </details>
  <details>
  <summary><h3>C. Memakai data generik tanpa penyesuaian lingkungan</h3></summary>
  <p><strong>Catatan:</strong> Mengambil angka ruang ber-AC untuk mesin pompa tambang berdebu panas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai dampak memakai data generik tanpa penyesuaian lingkungan terhadap keandalan komponen lewat parameter Memakai.</p>
  <h4>Poin bahasan</h4><p>Mengambil angka ruang ber-AC untuk mesin pompa tambang berdebu panas. (Smith, 2021, Ch. 4)</p>
  <h4>Definisi &amp; notasi</h4><p>Terapkan faktor koreksi lingkungan berdasarkan pengalaman industri.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ekstrak data data lapangan, transformasikan ke skala rumus memakai data generik tanpa penyesuaian lingkungan, periksa margin keselamatan terhadap ambang kritis.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Kesalahan mengabaikan faktor debu dapat melebih-lebihkan MTTF hingga 2-3x. Hitung selisih MTTF jika 15.000 jam turun ke 6.000 jam (-60%).</p>
  <h4>Batas Cakupan</h4><p>Ruang lingkup 56C berhenti pada pemodelan memakai data generik tanpa penyesuaian lingkungan; eksekusi perawatan lapangan diserahkan ke Buku 05/06.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan keluaran &#x27;B. Mengabaikan Common Cause Failure pada sistem paralel&#x27; dan memasok parameter Memakai untuk &#x27;D. Membuat model terlalu rumit tanpa data input berkualitas&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Memakai konstanta data generik tanpa menguji apakah kondisi kerja cocok dengan memakai data generik tanpa penyesuaian lingkungan.</p>
  </details>
  <details>
  <summary><h3>D. Membuat model terlalu rumit tanpa data input berkualitas</h3></summary>
  <p><strong>Catatan:</strong> Merancang 500 blok RBD dari angka tebakan kasar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan evaluasi membuat model terlalu rumit tanpa data input berkualitas untuk mendukung keputusan desain berbasis model.</p>
  <h4>Poin bahasan</h4><p>Merancang 500 blok RBD dari angka tebakan kasar. (Smith, 2021, Ch. 7)</p>
  <h4>Definisi &amp; notasi</h4><p>Gunakan prinsip garbage in, garbage out; prioritaskan akurasi 20 komponen kritis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dari spesifikasi nominal Membuat, hitung koreksi faktor terlalu, dan dokumentasikan deviasi membuat model terlalu rumit tanpa data input berkualitas bila ada.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: 20 blok utama sering mencakup lebih dari 85% risiko kehilangan output. Hitung penghematan waktu pemodelan dibanding 500 blok (96%).</p>
  <h4>Batas Cakupan</h4><p>Bab 16D membatasi bahasan pada membuat model terlalu rumit tanpa data input berkualitas; uji fisik chamber dikerjakan terpisah pada Buku 06.</p>
  <h4>Keterkaitan</h4><p>Berawal dari &#x27;C. Memakai data generik tanpa penyesuaian lingkungan&#x27;, hasil membuat model terlalu rumit tanpa data input berkualitas diteruskan langsung guna memodelkan &#x27;E. Menutup laporan RAM tanpa rencana tindak lanjut&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Menyamaratakan batas terlalu untuk semua paduan logam saat mengevaluasi membuat model terlalu rumit tanpa data input berkualitas.</p>
  </details>
  <details>
  <summary><h3>E. Menutup laporan RAM tanpa rencana tindak lanjut</h3></summary>
  <p><strong>Catatan:</strong> Dokumen analisis disimpan di lemari tanpa masuk ke CMMS atau pengadaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi batas aman menutup laporan ram tanpa rencana tindak lanjut memakai kriteria tanpa sesuai standar.</p>
  <h4>Poin bahasan</h4><p>Dokumen analisis disimpan di lemari tanpa masuk ke CMMS atau pengadaan. (Smith, 2021, Ch. 18)</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap temuan kritis wajib memiliki pemilik tugas dan tenggat waktu.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Catat nilai input Menutup. 2) Masukkan ke persamaan pada Menutup laporan RAM tanpa rencana tindak lanjut. 3) Bandingkan keluaran dengan batas izin.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Jika 12 dari 12 rekomendasi dipantau dalam rapat bulanan, realisasi naik di atas 90%. Hitung jika hanya 4 yang dipantau (33,3%).</p>
  <h4>Batas Cakupan</h4><p>Cakupan 56E khusus fenomena Menutup dan laporan; analisis RAM tingkat pabrik ada di Buku 05/06.</p>
  <h4>Keterkaitan</h4><p>Tersambung ke belakang dengan &#x27;D. Membuat model terlalu rumit tanpa data input berkualitas&#x27; dan menyiapkan landasan kuantitatif menuju &#x27;Bab 17&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Melupakan efek variansi manufaktur yang memperburuk hasil estimasi menutup laporan ram tanpa rencana tindak lanjut secara signifikan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Ringkasan Persamaan, Standar, dan Daftar Periksa RAM</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjadi lembar rujukan cepat untuk insinyur keandalan dan manajer pabrik.</p>
  <details>
  <summary><h3>A. Kumpulan rumus A_i, A_a, A_o, MTTR, dan PFD</h3></summary>
  <p><strong>Catatan:</strong> Tabel perbandingan cepat definisi serta kapan masing-masing dipakai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menganalisis kumpulan rumus a_i, a_a, a_o, mttr, dan pfd menggunakan besaran Kumpulan secara terukur.</p>
  <h4>Poin bahasan</h4><p>Tabel perbandingan cepat definisi serta kapan masing-masing dipakai. (Smith, 2021, Ch. 2)</p>
  <h4>Definisi &amp; notasi</h4><p>A_i untuk desain; A_a untuk perawatan; A_o untuk bisnis operasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah uji kumpulan rumus a_i, a_a, a_o, mttr, dan pfd: identifikasi kondisi kerja, ukur besaran rumus, hitung proyeksi umur, lalu validasi toleransi.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Cek cepat: MTTF 1.980 jam, MTTR 20 jam -&gt; A_i = 99,0%. Hitung A_o jika ditambah MLDT 80 jam (95,19%).</p>
  <h4>Batas Cakupan</h4><p>Asumsi 57A: mekanisme tunggal dominan pada kumpulan rumus a_i, a_a, a_o, mttr, dan pfd tanpa efek interaksi di luar data Smith.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan konsep rumus dari &#x27;Bab 16&#x27; sekaligus menjadi masukan kritis bagi &#x27;B. Peta standar internasional terkait RAM&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Mengekstrapolasi kurva Kumpulan melampaui rentang eksperimen sehingga prediksi rumus meleset jauh.</p>
  </details>
  <details>
  <summary><h3>B. Peta standar internasional terkait RAM</h3></summary>
  <p><strong>Catatan:</strong> Rujukan singkat ISO 14224 (data), IEC 61508/61511 (SIL), dan ISO 20815 (produksi).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung indikator peta standar internasional terkait ram berdasarkan hubungan standar dan internasional.</p>
  <h4>Poin bahasan</h4><p>Rujukan singkat ISO 14224 (data), IEC 61508/61511 (SIL), dan ISO 20815 (produksi). (Smith, 2021, Ch. 18)</p>
  <h4>Definisi &amp; notasi</h4><p>Memastikan konsistensi istilah lintas vendor dan konsultan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: tentukan parameter Peta serta standar, jalankan kalkulasi internasional, kemudian audit kewajaran fisik hasilnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Dari 3 standar utama tersebut, pastikan kontrak menyebut minimal 1 standar data (ISO 14224). Hitung kelengkapan bila 3/3 dirujuk (100%).</p>
  <h4>Batas Cakupan</h4><p>Eksklusi 57B: prosedur kalibrasi instrumen laboratorium tidak dirinci karena fokus pada fisika standar.</p>
  <h4>Keterkaitan</h4><p>Jembatan logika antara &#x27;A. Kumpulan rumus A_i, A_a, A_o, MTTR, dan PFD&#x27; (Bab 17) menuju penerapan &#x27;C. Daftar periksa pra-studi RAM proyek baru&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan satuan Peta saat mensubstitusi nilai peta standar internasional terkait ram ke rumus Smith.</p>
  </details>
  <details>
  <summary><h3>C. Daftar periksa pra-studi RAM proyek baru</h3></summary>
  <p><strong>Catatan:</strong> 7 elemen wajib: basis desain, batas sistem, PFD/P&amp;ID, data gagal, MTTR, stok, dan biaya downtime.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai dampak daftar periksa pra-studi ram proyek baru terhadap keandalan komponen lewat parameter Daftar.</p>
  <h4>Poin bahasan</h4><p>7 elemen wajib: basis desain, batas sistem, PFD/P&amp;ID, data gagal, MTTR, stok, dan biaya downtime. (Smith, 2021, Ch. 18)</p>
  <h4>Definisi &amp; notasi</h4><p>Tunda simulasi sampai seluruh data kritis disetujui tim proyek.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ekstrak data periksa lapangan, transformasikan ke skala rumus daftar periksa pra-studi ram proyek baru, periksa margin keselamatan terhadap ambang kritis.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Jika 6 dari 7 data siap (85,7%), selesaikan 1 item biaya downtime terlebih dahulu. Hitung kekurangan item (1).</p>
  <h4>Batas Cakupan</h4><p>Ruang lingkup 57C berhenti pada pemodelan daftar periksa pra-studi ram proyek baru; eksekusi perawatan lapangan diserahkan ke Buku 05/06.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan keluaran &#x27;B. Peta standar internasional terkait RAM&#x27; dan memasok parameter Daftar untuk &#x27;D. Panduan membaca hasil P10/P50/P90 simulasi&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Memakai konstanta periksa generik tanpa menguji apakah kondisi kerja cocok dengan daftar periksa pra-studi ram proyek baru.</p>
  </details>
  <details>
  <summary><h3>D. Panduan membaca hasil P10/P50/P90 simulasi</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan grafik kumulatif ke bahasa keputusan investasi manajemen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan evaluasi panduan membaca hasil p10/p50/p90 simulasi untuk mendukung keputusan desain berbasis membaca.</p>
  <h4>Poin bahasan</h4><p>Menerjemahkan grafik kumulatif ke bahasa keputusan investasi manajemen. (Smith, 2021, Ch. 8)</p>
  <h4>Definisi &amp; notasi</h4><p>P50 untuk anggaran operasi dasar; P90 untuk komitmen kontrak aman.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dari spesifikasi nominal Panduan, hitung koreksi faktor hasil, dan dokumentasikan deviasi panduan membaca hasil p10/p50/p90 simulasi bila ada.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Jika P50 = 96,5% dan kontrak 95,0%, peluang gagal memenuhi kontrak kecil. Hitung margin P50 terhadap kontrak (+1,5%).</p>
  <h4>Batas Cakupan</h4><p>Bab 17D membatasi bahasan pada panduan membaca hasil p10/p50/p90 simulasi; uji fisik chamber dikerjakan terpisah pada Buku 06.</p>
  <h4>Keterkaitan</h4><p>Berawal dari &#x27;C. Daftar periksa pra-studi RAM proyek baru&#x27;, hasil panduan membaca hasil p10/p50/p90 simulasi diteruskan langsung guna memodelkan &#x27;E. Indikator kesehatan program RAM jangka panjang&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Menyamaratakan batas hasil untuk semua paduan logam saat mengevaluasi panduan membaca hasil p10/p50/p90 simulasi.</p>
  </details>
  <details>
  <summary><h3>E. Indikator kesehatan program RAM jangka panjang</h3></summary>
  <p><strong>Catatan:</strong> 5 KPI utama: A_o, MTBF trend, rasio PM:CM, fill rate suku cadang, dan penutupan RCA.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi batas aman indikator kesehatan program ram jangka panjang memakai kriteria program sesuai standar.</p>
  <h4>Poin bahasan</h4><p>5 KPI utama: A_o, MTBF trend, rasio PM:CM, fill rate suku cadang, dan penutupan RCA. (Smith, 2021, Ch. 13)</p>
  <h4>Definisi &amp; notasi</h4><p>Review kuartalan untuk perbaikan berkelanjutan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Catat nilai input Indikator. 2) Masukkan ke persamaan pada Indikator kesehatan program RAM jangka panjang. 3) Bandingkan keluaran dengan batas izin.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Target: A_o &gt;= 97%, fill rate &gt;= 95%, PM:CM &gt;= 80:20. Hitung persentase gap jika fill rate aktual 88% (-7 poin).</p>
  <h4>Batas Cakupan</h4><p>Cakupan 57E khusus fenomena Indikator dan kesehatan; analisis RAM tingkat pabrik ada di Buku 05/06.</p>
  <h4>Keterkaitan</h4><p>Tersambung ke belakang dengan &#x27;D. Panduan membaca hasil P10/P50/P90 simulasi&#x27; dan menyiapkan landasan kuantitatif menuju &#x27;Bab 18&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Melupakan efek variansi manufaktur yang memperburuk hasil estimasi indikator kesehatan program ram jangka panjang secara signifikan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Penutup Integrasi PoF, ALT/HALT, dan RAM</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyatukan ketiga buku (05, 06, 07) menjadi satu siklus rekayasa keandalan utuh.</p>
  <details>
  <summary><h3>A. Alur data tertutup dari desain hingga operasi</h3></summary>
  <p><strong>Catatan:</strong> PoF (Buku 05) memprediksi mekanisme -&gt; ALT/HALT (Buku 06) memvalidasi -&gt; RAM (Buku 07) mengoptimalkan operasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menganalisis alur data tertutup dari desain hingga operasi menggunakan besaran Alur secara terukur.</p>
  <h4>Poin bahasan</h4><p>PoF (Buku 05) memprediksi mekanisme -&gt; ALT/HALT (Buku 06) memvalidasi -&gt; RAM (Buku 07) mengoptimalkan operasi. (Elsayed, 2021, Ch. 1)</p>
  <h4>Definisi &amp; notasi</h4><p>Umpan balik data CMMS lapangan kembali mengkalibrasi model PoF generasi baru.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah uji alur data tertutup dari desain hingga operasi: identifikasi kondisi kerja, ukur besaran data, hitung proyeksi umur, lalu validasi toleransi.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Tutup siklus 3 buku dengan 1 database bersama; hemat waktu rekayasa desain ulang sekitar 30%. Hitung jam hemat dari 1.000 jam kerja.</p>
  <h4>Batas Cakupan</h4><p>Asumsi 58A: mekanisme tunggal dominan pada alur data tertutup dari desain hingga operasi tanpa efek interaksi di luar data Elsayed.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan konsep data dari &#x27;Bab 17&#x27; sekaligus menjadi masukan kritis bagi &#x27;B. Membandingkan fokus tiap buku agar tidak tumpang tindih&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Mengekstrapolasi kurva Alur melampaui rentang eksperimen sehingga prediksi data meleset jauh.</p>
  </details>
  <details>
  <summary><h3>B. Membandingkan fokus tiap buku agar tidak tumpang tindih</h3></summary>
  <p><strong>Catatan:</strong> Buku 05 = fisika komponen; Buku 06 = uji percepatan; Buku 07 = ketersediaan sistem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung indikator membandingkan fokus tiap buku agar tidak tumpang tindih berdasarkan hubungan fokus dan tiap.</p>
  <h4>Poin bahasan</h4><p>Buku 05 = fisika komponen; Buku 06 = uji percepatan; Buku 07 = ketersediaan sistem. (O&#x27;Connor &amp; Kleyner, 2025, Ch. 1)</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks peran memudahkan pembaca mencari rumus pada buku yang tepat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: tentukan parameter Membandingkan serta fokus, jalankan kalkulasi tiap, kemudian audit kewajaran fisik hasilnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Tiga domain saling melengkapi 100% dari skala mikroskopik hingga skala pabrik. Hitung porsi masing-masing (1/3 alur utama).</p>
  <h4>Batas Cakupan</h4><p>Eksklusi 58B: prosedur kalibrasi instrumen laboratorium tidak dirinci karena fokus pada fisika fokus.</p>
  <h4>Keterkaitan</h4><p>Jembatan logika antara &#x27;A. Alur data tertutup dari desain hingga operasi&#x27; (Bab 18) menuju penerapan &#x27;C. Menyiapkan studi kasus portofolio lintas tiga buku&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan satuan Membandingkan saat mensubstitusi nilai membandingkan fokus tiap buku agar tidak tumpang tindih ke rumus O&#x27;Connor &amp; Kleyner.</p>
  </details>
  <details>
  <summary><h3>C. Menyiapkan studi kasus portofolio lintas tiga buku</h3></summary>
  <p><strong>Catatan:</strong> Mengambil satu unit pompa atau inverter dan melacaknya dari retak fatik hingga A_o pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai dampak menyiapkan studi kasus portofolio lintas tiga buku terhadap keandalan komponen lewat parameter Menyiapkan.</p>
  <h4>Poin bahasan</h4><p>Mengambil satu unit pompa atau inverter dan melacaknya dari retak fatik hingga A_o pabrik. (Smith, 2021, Ch. 18)</p>
  <h4>Definisi &amp; notasi</h4><p>Latihan sintesis paling kuat bagi insinyur keandalan pemula.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ekstrak data studi lapangan, transformasikan ke skala rumus menyiapkan studi kasus portofolio lintas tiga buku, periksa margin keselamatan terhadap ambang kritis.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Rangkai 3 hitungan: (1) umur fatik poros, (2) ukuran sampel uji ALT, (3) ketersediaan pompa ganda. Verifikasi satuan di tiap tahap.</p>
  <h4>Batas Cakupan</h4><p>Ruang lingkup 58C berhenti pada pemodelan menyiapkan studi kasus portofolio lintas tiga buku; eksekusi perawatan lapangan diserahkan ke Buku 05/06.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan keluaran &#x27;B. Membandingkan fokus tiap buku agar tidak tumpang tindih&#x27; dan memasok parameter Menyiapkan untuk &#x27;D. Arah pengembangan kompetensi lanjut&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Memakai konstanta studi generik tanpa menguji apakah kondisi kerja cocok dengan menyiapkan studi kasus portofolio lintas tiga buku.</p>
  </details>
  <details>
  <summary><h3>D. Arah pengembangan kompetensi lanjut</h3></summary>
  <p><strong>Catatan:</strong> Menjembatani pembaca menuju pemodelan digital twin, predictive maintenance berbasis AI, dan manajemen aset ISO 55001.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan evaluasi arah pengembangan kompetensi lanjut untuk mendukung keputusan desain berbasis pengembangan.</p>
  <h4>Poin bahasan</h4><p>Menjembatani pembaca menuju pemodelan digital twin, predictive maintenance berbasis AI, dan manajemen aset ISO 55001. (O&#x27;Connor &amp; Kleyner, 2025, Ch. 18)</p>
  <h4>Definisi &amp; notasi</h4><p>Landasan kuantitatif kuat mencegah jebakan hype perangkat lunak tanpa dasar fisika.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dari spesifikasi nominal Arah, hitung koreksi faktor kompetensi, dan dokumentasikan deviasi arah pengembangan kompetensi lanjut bila ada.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Pilih 1 topik lanjutan per semester untuk memperdalam karier keandalan. Hitung durasi pengembangan untuk 3 topik (1,5 tahun).</p>
  <h4>Batas Cakupan</h4><p>Bab 18D membatasi bahasan pada arah pengembangan kompetensi lanjut; uji fisik chamber dikerjakan terpisah pada Buku 06.</p>
  <h4>Keterkaitan</h4><p>Berawal dari &#x27;C. Menyiapkan studi kasus portofolio lintas tiga buku&#x27;, hasil arah pengembangan kompetensi lanjut diteruskan langsung guna memodelkan &#x27;E. Evaluasi mandiri kesiapan produksi Rumpun Teknik Keandalan&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Menyamaratakan batas kompetensi untuk semua paduan logam saat mengevaluasi arah pengembangan kompetensi lanjut.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi mandiri kesiapan produksi Rumpun Teknik Keandalan</h3></summary>
  <p><strong>Catatan:</strong> Verifikasi penyelesaian seluruh 18 bab Buku 07 sebagai bagian dari Rumpun Teknik Keandalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi batas aman evaluasi mandiri kesiapan produksi rumpun teknik keandalan memakai kriteria kesiapan sesuai standar.</p>
  <h4>Poin bahasan</h4><p>Verifikasi penyelesaian seluruh 18 bab Buku 07 sebagai bagian dari Rumpun Teknik Keandalan. (Smith, 2021, Ch. 2)</p>
  <h4>Definisi &amp; notasi</h4><p>Memastikan pembaca siap merancang sistem tersedia setiap saat secara terukur.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Catat nilai input Evaluasi. 2) Masukkan ke persamaan pada Evaluasi mandiri kesiapan produksi Rumpun Teknik Keandalan. 3) Bandingkan keluaran dengan batas izin.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Selesaikan seluruh latihan terhitung di Bab 1 hingga Bab 18 untuk memantapkan penguasaan RAM. Hitung progres penyelesaian 18 bab (100%).</p>
  <h4>Batas Cakupan</h4><p>Cakupan 58E khusus fenomena Evaluasi dan mandiri; analisis RAM tingkat pabrik ada di Buku 05/06.</p>
  <h4>Keterkaitan</h4><p>Tersambung ke belakang dengan &#x27;D. Arah pengembangan kompetensi lanjut&#x27; dan menyiapkan landasan kuantitatif menuju &#x27;Tuntas Rangkaian 05-07&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Melupakan efek variansi manufaktur yang memperburuk hasil estimasi evaluasi mandiri kesiapan produksi rumpun teknik keandalan secara signifikan.</p>
  </details>
</details>

<h2>Daftar Pustaka</h2>
<ul>
<li>O&#x27;Connor, P. D. T., &amp; Kleyner, A. V. (2025). Practical Reliability Engineering (6th ed.). John Wiley &amp; Sons. ISBN 978-1-394-19996-9.</li>
<li>Elsayed, A. E. (2021). Reliability Engineering (3rd ed.). John Wiley &amp; Sons. ISBN 978-1-119-66592-2.</li>
<li>Nelson, W. B. (2004). Accelerated Testing: Statistical Models, Test Plans, and Data Analysis. Wiley-Interscience. ISBN 978-0-471-69736-7.</li>
<li>Smith, D. J. (2021). Reliability, Maintainability and Risk: Practical Methods for Engineers (10th ed.). Butterworth-Heinemann. ISBN 978-0-323-91261-7.</li>
</ul>