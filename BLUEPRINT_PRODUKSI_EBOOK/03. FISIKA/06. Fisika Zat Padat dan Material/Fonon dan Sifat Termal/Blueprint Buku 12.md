<h1>Resistivitas Listrik dan Suhu: Fonon-Elektron Scattering</h1>

<h2>Daftar Bab Buku 12</h2>

<p><strong>Batas Cakupan:</strong> Buku ini membahas resistivitas listrik logam dan ketergantungannya pada suhu: model Drude, aturan Matthiessen, hamburan elektron-fonon, rumus Bloch-Grüneisen (linear suhu tinggi dan T^5 suhu rendah), hamburan pengotor dan efek Kondo, hamburan elektron-elektron, batas Ioffe-Regel, superkonduktivitas di bawah T_c, efek phonon drag, serta pengukuran 4-probe. Resistivitas semikonduktor dibahas pada cabang Semikonduktor.</p>

<details>
<summary><h2>Bab 1: Pengantar Resistivitas Listrik Logam dan Ketergantungan Suhu</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas asal dan perubahan resistivitas logam akibat hamburan elektron oleh fonon termal dan pengotor, serta menetapkan batas pembahasan sebelum resistivitas semikonduktor.</p>
  <details>
  <summary><h3>A. Konduktivitas Drude sigma = n e^2 tau / m dan waktu tumbukan tau</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menghubungkan rapat pembawa muatan dan waktu tumbukan elektron dengan konduktivitas serta resistivitas logam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung sigma dan rho dari n, e, m, dan tau, beserta satuannya.</p>
  <h4>Poin bahasan</h4><p>Dalam model Drude, sigma = n e^2 tau / m dan rho = 1 / sigma = m / (n e^2 tau), dengan tau sebagai waktu relaksasi momentum efektif. Untuk n = 8,5 × 10^28 m^-3, e = 1,602 × 10^-19 C, m = 9,109 × 10^-31 kg, dan tau = 2,5 × 10^-14 s, sigma sekitar 5,99 × 10^7 S/m dan rho sekitar 1,67 × 10^-8 ohm m (Ashcroft &amp; Mermin, 1976, Ch. 25).</p>
  <h4>Definisi &amp; notasi</h4><p>sigma adalah konduktivitas listrik dalam S/m; rho adalah resistivitas dalam ohm m; n adalah rapat pembawa dalam m^-3; e adalah besar muatan elektron dalam C; tau adalah waktu relaksasi momentum dalam s; m adalah massa elektron dalam kg.</p>
  <h4>Rumus &amp; prosedur</h4><p>sigma = n e^2 tau / m; rho = 1 / sigma. Langkah 1: masukkan n, e, tau, dan m dengan satuan SI untuk memperoleh sigma. Langkah 2: hitung rho sebagai kebalikan sigma dan periksa satuannya dalam ohm m.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n = 8,5 × 10^28 m^-3 dan tau = 2,5 × 10^-14 s, perhitungan Drude menghasilkan sigma = 5,99 × 10^7 S/m dan rho = 1,67 × 10^-8 ohm m. Latihan: jika tau menjadi 5,0 × 10^-14 s dengan parameter lain tetap, tentukan sigma. (Jawaban: 1,20 × 10^8 S/m)</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada transport pembawa dalam logam dan tidak membahas resistivitas semikonduktor yang menjadi cakupan cabang Semikonduktor.</p>
  <h4>Keterkaitan</h4><p>Subbab 1A menetapkan hubungan Drude yang digunakan pada 1B untuk menafsirkan batas waktu tumbukan tak berhingga.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah menyamakan tau dengan waktu antara semua jenis tumbukan, padahal dalam persamaan Drude tau menyatakan waktu relaksasi momentum.</p>
  </details>
  <details>
  <summary><h3>B. Mengapa kristal periodik sempurna tanpa cacat memiliki resistivitas nol</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan bahwa periodisitas kisi ideal menghasilkan keadaan Bloch dan tidak menyebabkan hamburan resistif intrinsik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menjelaskan secara fisik mengapa batas tau menuju tak berhingga memberi rho menuju nol dalam model ideal.</p>
  <h4>Poin bahasan</h4><p>Potensial kisi yang periodik sempurna membentuk keadaan Bloch, sehingga periodisitas itu sendiri tidak bertindak sebagai sumber hamburan resistif. Dalam batas ideal tanpa fonon, pengotor, cacat, atau batas yang membatasi arus, tau menuju tak berhingga dan rho Drude menuju nol (Kittel, 2005, Ch. 5).</p>
  <h4>Definisi &amp; notasi</h4><p>Kristal periodik sempurna adalah kisi dengan keteraturan translasi tanpa cacat; keadaan Bloch adalah keadaan elektron dalam potensial periodik; tau adalah waktu relaksasi momentum dalam s; rho adalah resistivitas dalam ohm m.</p>
  <h4>Rumus &amp; prosedur</h4><p>rho = m / (n e^2 tau). Langkah 1: pertahankan n, e, dan m berhingga serta tetap, lalu ambil batas tau menuju tak berhingga. Langkah 2: hasilnya rho menuju 0 ohm m.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk model ideal dengan n = 8,5 × 10^28 m^-3 dan tau menuju tak berhingga, rho = m / (n e^2 tau) menuju 0 ohm m; angka nol ini adalah batas matematis, bukan klaim bahwa sampel nyata memiliki tau tak berhingga. Latihan: untuk n = 1,0 × 10^29 m^-3 dengan tau menuju tak berhingga, tentukan rho ideal. (Jawaban: 0 ohm m)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini hanya membahas kristal logam ideal dan tidak membahas resistivitas semikonduktor yang menjadi cakupan cabang Semikonduktor.</p>
  <h4>Keterkaitan</h4><p>Subbab 1B menerapkan hubungan waktu relaksasi dari 1A, lalu 1C membahas sumber hamburan yang menghilangkan idealisasi tersebut.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah menyimpulkan bahwa periodisitas kisi menyebabkan resistivitas, padahal pada kristal ideal periodisitas tidak dengan sendirinya merelaksasi momentum arus.</p>
  </details>
  <details>
  <summary><h3>C. Peran fonon termal dan pengotor dalam mematahkan periodisitas kisi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan hamburan elektron oleh getaran kisi termal dari hamburan oleh pengotor yang menghasilkan kontribusi residual.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung resistivitas total dengan pendekatan Matthiessen dan mengidentifikasi kontribusi residual pengotor.</p>
  <h4>Poin bahasan</h4><p>Fonon termal merupakan kuantum getaran kisi yang mengubah potensial periodik secara sesaat, sedangkan pengotor menghasilkan gangguan potensial yang relatif tetap. Dalam pendekatan Matthiessen, kontribusi resistivitas fonon dan pengotor dijumlahkan sebagai pendekatan ketika mekanisme hamburan dapat diperlakukan terpisah (Ashcroft &amp; Mermin, 1976, Ch. 25).</p>
  <h4>Definisi &amp; notasi</h4><p>Fonon adalah kuantum getaran kisi; rho_ph adalah kontribusi resistivitas fonon dalam ohm m; rho_0 adalah resistivitas residual akibat pengotor dan cacat dalam ohm m; rho adalah resistivitas total dalam ohm m.</p>
  <h4>Rumus &amp; prosedur</h4><p>rho(T) = rho_0 + rho_ph(T). Langkah 1: tentukan rho_0 dari kontribusi pengotor dan cacat pada suhu rendah. Langkah 2: tambahkan rho_ph(T) pada suhu yang ditinjau untuk memperoleh rho(T).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika rho_0 = 1,0 × 10^-10 ohm m dan rho_ph pada suatu suhu = 1,67 × 10^-8 ohm m, maka rho = 1,68 × 10^-8 ohm m. Latihan: jika rho_ph = 3,0 × 10^-9 ohm m dengan rho_0 sama, tentukan rho. (Jawaban: 3,1 × 10^-9 ohm m)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas hamburan dalam logam dan tidak membahas resistivitas semikonduktor yang menjadi cakupan cabang Semikonduktor.</p>
  <h4>Keterkaitan</h4><p>Subbab 1C mengaitkan sumber hamburan dengan batas ideal di 1B dan menyiapkan penjelasan kurva rho(T) pada 1D.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah menganggap rho_0 berubah sebanding dengan suhu, padahal kontribusi residual idealnya hampir konstan terhadap suhu.</p>
  </details>
  <details>
  <summary><h3>D. Gambaran kurva rho(T) logam dari suhu helium cair hingga titik leleh</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menafsirkan perubahan resistivitas logam dari suhu rendah sekitar 4,2 K sampai suhu tinggi mendekati titik leleh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengidentifikasi kontribusi residual pada suhu rendah, tren fonon pada suhu tinggi, dan batas validitas pendekatan sederhana.</p>
  <h4>Poin bahasan</h4><p>Pada suhu rendah, kontribusi fonon logam sederhana sering mengikuti hukum Bloch-Gruneisen dengan perilaku proporsional terhadap T^5 jauh di bawah suhu Debye; pada suhu tinggi, resistivitas fonon umumnya meningkat mendekati hubungan linear terhadap T. Mendekati titik leleh, perubahan struktur dan ketidakakuratan pendekatan sederhana perlu diperhatikan, sehingga kurva terukur tidak boleh diekstrapolasi tanpa batas (Kittel, 2005, Ch. 5).</p>
  <h4>Definisi &amp; notasi</h4><p>rho(T) adalah resistivitas pada suhu T dalam ohm m; T adalah suhu termodinamik dalam K; suhu Debye adalah skala karakteristik spektrum fonon dalam K; T^5 adalah perilaku asimtotik kontribusi fonon pada rentang suhu rendah tertentu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada rentang suhu rendah yang memenuhi pendekatan T^5, rho_ph(T) = A T^5, dengan A sebagai konstanta bahan dalam ohm m K^-5. Langkah 1: gunakan rasio rho_ph(T2) / rho_ph(T1) = (T2 / T1)^5. Langkah 2: kalikan kontribusi pada T1 dengan rasio itu untuk memperkirakan kontribusi pada T2 dalam rentang validitas hukum tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika kontribusi fonon pada 5 K adalah 1,0 × 10^-12 ohm m dan kedua suhu berada dalam rentang hukum T^5, kontribusi pada 10 K adalah 1,0 × 10^-12 × (10 / 5)^5 = 3,2 × 10^-11 ohm m. Latihan: berapa rasio kontribusi fonon pada 15 K terhadap 5 K menurut hukum yang sama? (Jawaban: 243)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini menjelaskan kurva resistivitas logam dan tidak membahas resistivitas semikonduktor yang menjadi cakupan cabang Semikonduktor.</p>
  <h4>Keterkaitan</h4><p>Subbab 1D menggunakan pemisahan rho_0 dan rho_ph dari 1C, lalu menyiapkan penggunaan resistivitas suhu rendah pada 1E.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah menerapkan hukum T^5 hingga mendekati titik leleh, padahal hukum itu hanya pendekatan suhu rendah.</p>
  </details>
  <details>
  <summary><h3>E. Definisi Residual Resistivity Ratio (RRR = rho_300K / rho_4,2K)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mendefinisikan RRR sebagai ukuran praktis kualitas logam berdasarkan perbandingan resistivitas suhu ruang dan suhu helium cair.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung RRR dari dua pengukuran resistivitas dan menafsirkan nilai besar sebagai indikasi kontribusi residual yang kecil.</p>
  <h4>Poin bahasan</h4><p>RRR didefinisikan sebagai rho_300K / rho_4,2K, sehingga nilainya tidak berdimensi karena pembilang dan penyebut memiliki satuan yang sama. Pada suhu rendah, rho_4,2K sering didominasi oleh kontribusi residual pengotor dan cacat, tetapi penafsiran RRR juga bergantung pada bahan dan kondisi pengukuran (Simon, 2013, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>RRR adalah Residual Resistivity Ratio tanpa satuan; rho_300K adalah resistivitas pada 300 K dalam ohm m; rho_4,2K adalah resistivitas pada 4,2 K dalam ohm m.</p>
  <h4>Rumus &amp; prosedur</h4><p>RRR = rho_300K / rho_4,2K. Langkah 1: pastikan kedua resistivitas menggunakan satuan yang sama. Langkah 2: bagi nilai rho_300K dengan rho_4,2K dan laporkan hasil tanpa satuan.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika rho_300K = 1,68 × 10^-8 ohm m dan rho_4,2K = 1,00 × 10^-10 ohm m, RRR = 1,68 × 10^-8 / 1,00 × 10^-10 = 168. Latihan: hitung RRR jika rho_300K = 2,00 × 10^-8 ohm m dan rho_4,2K = 2,00 × 10^-10 ohm m. (Jawaban: 100)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini menggunakan RRR untuk logam dan tidak membahas resistivitas semikonduktor yang menjadi cakupan cabang Semikonduktor.</p>
  <h4>Keterkaitan</h4><p>Subbab 1E memakai kurva rho(T) dan kontribusi residual yang dibahas pada 1D, lalu 1F menetapkan batas cakupan cabang buku.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah membalik pembilang dan penyebut sehingga menghitung rho_4,2K / rho_300K, bukan RRR yang didefinisikan.</p>
  </details>
  <details>
  <summary><h3>F. Pembagian cakupan Buku 12 terhadap resistivitas semikonduktor</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memisahkan kajian hamburan fonon-elektron dan resistivitas logam dari kajian resistivitas semikonduktor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengelompokkan topik dan contoh sesuai cakupan buku tentang resistivitas logam atau cabang Semikonduktor.</p>
  <h4>Poin bahasan</h4><p>Buku 12 membahas resistivitas logam melalui hamburan elektron oleh fonon, pengotor, dan cacat, termasuk pengukuran rho(T) serta RRR. Resistivitas semikonduktor, yang dapat bergantung pada pembawa dan proses transport khas semikonduktor, ditempatkan pada cabang Semikonduktor dan bukan dianalisis dengan pembahasan bab ini (Simon, 2013, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>Buku 12 adalah cakupan pembahasan resistivitas logam dalam rangkaian ini; cabang Semikonduktor adalah cakupan terpisah untuk sifat transport semikonduktor; rho adalah resistivitas dalam ohm m.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk logam dalam bab ini, rho = 1 / sigma dengan rho dalam ohm m dan sigma dalam S/m. Langkah 1: identifikasi apakah bahan dan mekanisme yang dikaji termasuk logam dengan hamburan fonon-elektron. Langkah 2: jika topiknya resistivitas semikonduktor, alihkan pembahasannya ke cabang Semikonduktor, bukan memakai rumus klasifikasi bab ini sebagai model transport semikonduktor.</p>
  <h4>Contoh &amp; latihan</h4><p>Tembaga dengan resistivitas sekitar 1,68 × 10^-8 ohm m pada 300 K merupakan contoh topik logam untuk Buku 12. Latihan: klasifikasikan pembahasan tentang resistivitas silikon yang berubah akibat konsentrasi pembawa. (Jawaban: cabang Semikonduktor)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini menetapkan bahwa resistivitas semikonduktor tidak dibahas karena menjadi cakupan cabang Semikonduktor.</p>
  <h4>Keterkaitan</h4><p>Subbab 1F merangkum batas yang berlaku bagi 1A sampai 1E dan menutup Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah menganggap model Drude logam beserta RRR cukup untuk menjelaskan seluruh perilaku resistivitas semikonduktor.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Aturan Matthiessen dan Pemisahan Sumber Hamburan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membatasi pembahasan pada pemisahan kontribusi hamburan dalam logam konduktor dan kondisi ketika pendekatan Matthiessen tidak lagi memadai.</p>
  <details>
  <summary><h3>A. Penjumlahan laju hamburan 1/tau = 1/tau_imp + 1/tau_ph + 1/tau_ee</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan penjumlahan laju hamburan sebagai pendekatan untuk proses hamburan independen dalam logam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung waktu relaksasi total dari tiga laju hamburan yang diketahui.</p>
  <h4>Poin bahasan</h4><p>Untuk proses independen, peluang hamburan per satuan waktu dijumlahkan sehingga laju total adalah jumlah laju dari pengotor, fonon, dan interaksi elektron-elektron. Kontribusi elektron-elektron terhadap resistivitas tidak selalu dapat diperlakukan sebagai suku Drude sederhana karena kekekalan momentum dapat membatasi resistivitasnya. (Ashcroft &amp; Mermin, 1976, Ch. 25)</p>
  <h4>Definisi &amp; notasi</h4><p>tau adalah waktu relaksasi total dalam sekon (s); tau_imp, tau_ph, dan tau_ee masing-masing waktu relaksasi akibat pengotor, fonon, dan interaksi elektron-elektron dalam s; 1/tau adalah laju hamburan dalam s pangkat minus satu.</p>
  <h4>Rumus &amp; prosedur</h4><p>1/tau = 1/tau_imp + 1/tau_ph + 1/tau_ee. Langkah 1: masukkan tau_imp = 2,0 × 10 pangkat minus 13 s, tau_ph = 5,0 × 10 pangkat minus 13 s, dan tau_ee = 1,0 × 10 pangkat minus 12 s untuk memperoleh laju total 5,5 × 10 pangkat 12 s pangkat minus satu. Langkah 2: balik laju total sehingga tau = 1,82 × 10 pangkat minus 13 s.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk tiga waktu relaksasi pada rumus, laju total adalah 5,0 × 10 pangkat 12 + 2,0 × 10 pangkat 12 + 1,0 × 10 pangkat 12 = 8,0 × 10 pangkat 12 s pangkat minus satu, sehingga tau total = 1,25 × 10 pangkat minus 13 s. Latihan: jika laju hamburan tambahan 2,0 × 10 pangkat 12 s pangkat minus satu ditambahkan, berapa tau total? Jawaban: 1,0 × 10 pangkat 13 s pangkat minus satu dan tau = 1,0 × 10 pangkat minus 13 s.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada penjumlahan laju dalam model logam, tidak membahas resistivitas semikonduktor yang menjadi cakupan cabang Semikonduktor.</p>
  <h4>Keterkaitan</h4><p>Subbab 2A menetapkan model laju total yang diterapkan pada kontribusi residu di 2B dan kontribusi fonon di 2C.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan waktu relaksasi secara langsung, bukan menjumlahkan kebalikannya, menghasilkan waktu total yang keliru.</p>
  </details>
  <details>
  <summary><h3>B. Resistivitas residu rho_0 akibat pengotor dan cacat kisi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memisahkan resistivitas residu sebagai kontribusi yang tersisa ketika hamburan fonon menjadi sangat kecil pada suhu rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung rho_0 dari konduktivitas sampel dan membedakannya dari kontribusi termal.</p>
  <h4>Poin bahasan</h4><p>Pengotor, kekosongan, dan cacat kisi lain dapat menghamburkan elektron serta memberi kontribusi yang mendekati konstan terhadap resistivitas pada suhu rendah. Pada pemisahan Matthiessen, kontribusi tersebut dinotasikan rho_0 dan ditambahkan pada kontribusi fonon jika interaksi antarproses dapat diabaikan. (Kittel, 2005, Ch. 5)</p>
  <h4>Definisi &amp; notasi</h4><p>rho_0 adalah resistivitas residu dalam ohm meter (Ω m); sigma adalah konduktivitas listrik dalam siemens per meter (S/m); cacat kisi adalah ketidakteraturan posisi atom pada kisi kristal.</p>
  <h4>Rumus &amp; prosedur</h4><p>rho_0 = 1/sigma_0. Langkah 1: untuk sigma_0 = 5,0 × 10 pangkat 7 S/m, hitung kebalikannya. Langkah 2: nyatakan hasilnya sebagai rho_0 = 2,0 × 10 pangkat minus 8 Ω m.</p>
  <h4>Contoh &amp; latihan</h4><p>Sampel logam memiliki sigma_0 = 2,5 × 10 pangkat 7 S/m pada suhu rendah. Maka rho_0 = 1/(2,5 × 10 pangkat 7) = 4,0 × 10 pangkat minus 8 Ω m. Latihan: berapa rho_0 jika sigma_0 = 1,0 × 10 pangkat 8 S/m? Jawaban: 1,0 × 10 pangkat minus 8 Ω m.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi pembahasan pada pengotor dan cacat kisi dalam logam, tidak membahas resistivitas semikonduktor yang menjadi cakupan cabang Semikonduktor.</p>
  <h4>Keterkaitan</h4><p>Subbab 2B menerapkan kerangka laju hamburan dari 2A dan menyediakan komponen dasar untuk penjumlahan dengan rho_ph(T) pada 2C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap rho_0 harus tepat nol pada suhu nol mengabaikan hamburan elastis oleh pengotor dan cacat kisi.</p>
  </details>
  <details>
  <summary><h3>C. Komponen rho_ph(T) yang bergantung kuat pada suhu</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan perubahan resistivitas akibat hamburan elektron oleh fonon ketika suhu berubah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung resistivitas total dari rho_0 dan rho_ph(T) pada suhu yang ditentukan.</p>
  <h4>Poin bahasan</h4><p>Pada suhu tinggi dibandingkan skala karakteristik Debye, kontribusi fonon pada banyak logam mendekati kenaikan linear terhadap suhu. Pada suhu rendah, ketergantungan dapat jauh lebih curam dan tidak dapat diwakili oleh satu hukum linear pada seluruh rentang suhu. (Kittel, 2005, Ch. 5)</p>
  <h4>Definisi &amp; notasi</h4><p>rho_ph(T) adalah resistivitas akibat hamburan fonon pada suhu T dalam Ω m; T adalah suhu termodinamik dalam kelvin (K); rho(T) adalah resistivitas total dalam Ω m.</p>
  <h4>Rumus &amp; prosedur</h4><p>rho(T) = rho_0 + rho_ph(T). Langkah 1: gunakan model lokal rho_ph(T) = aT dengan a = 2,0 × 10 pangkat minus 11 Ω m/K dan T = 300 K, sehingga rho_ph = 6,0 × 10 pangkat minus 9 Ω m. Langkah 2: tambahkan rho_0 = 1,0 × 10 pangkat minus 8 Ω m untuk memperoleh rho(T) = 1,6 × 10 pangkat minus 8 Ω m.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam model linear yang berlaku pada rentang suhu contoh, jika rho_0 = 2,0 × 10 pangkat minus 8 Ω m, a = 1,5 × 10 pangkat minus 11 Ω m/K, dan T = 200 K, maka rho_ph = 3,0 × 10 pangkat minus 9 Ω m dan rho(T) = 2,3 × 10 pangkat minus 8 Ω m. Latihan: berapa rho(T) pada 100 K dengan parameter yang sama? Jawaban: rho_ph = 1,5 × 10 pangkat minus 9 Ω m dan rho(T) = 2,15 × 10 pangkat minus 8 Ω m.</p>
  <h4>Batas Cakupan</h4><p>Model linear pada contoh hanya digunakan untuk rentang suhu yang dinyatakan, tidak membahas resistivitas semikonduktor yang menjadi cakupan cabang Semikonduktor.</p>
  <h4>Keterkaitan</h4><p>Subbab 2C menambahkan kontribusi suhu pada rho_0 dari 2B dan menyiapkan besaran yang dibandingkan dalam pengukuran RRR pada 2D.</p>
  <h4>Kesalahan umum</h4><p>Mengekstrapolasi hubungan linear rho_ph(T) hingga suhu rendah tanpa memeriksa rezim suhu dapat memberi prediksi yang salah.</p>
  </details>
  <details>
  <summary><h3>D. Mengukur kemurnian logam melalui rasio RRR</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menggunakan rasio resistivitas suhu ruang terhadap resistivitas suhu rendah sebagai indikator praktis kemurnian dan kualitas sampel logam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung RRR dari dua pengukuran resistivitas dan menafsirkan maknanya secara kualitatif.</p>
  <h4>Poin bahasan</h4><p>RRR biasanya didefinisikan sebagai resistivitas pada suhu acuan tinggi dibagi resistivitas pada suhu rendah, dengan suhu pengukuran harus dicantumkan. Nilai RRR yang lebih besar umumnya menunjukkan kontribusi residu lebih kecil, tetapi perbandingan yang bermakna memerlukan kondisi dan geometri pengukuran yang terkendali. (Simon, 2013, Ch. 2)</p>
  <h4>Definisi &amp; notasi</h4><p>RRR adalah residual resistivity ratio, besaran tak berdimensi; rho(300 K) dan rho(4,2 K) adalah resistivitas pada suhu masing-masing dalam Ω m.</p>
  <h4>Rumus &amp; prosedur</h4><p>RRR = rho(300 K)/rho(4,2 K). Langkah 1: masukkan rho(300 K) = 1,68 × 10 pangkat minus 8 Ω m dan rho(4,2 K) = 2,0 × 10 pangkat minus 10 Ω m. Langkah 2: bagi kedua nilai sehingga RRR = 84.</p>
  <h4>Contoh &amp; latihan</h4><p>Sampel memiliki rho(300 K) = 2,4 × 10 pangkat minus 8 Ω m dan rho(4,2 K) = 3,0 × 10 pangkat minus 10 Ω m. RRR = (2,4 × 10 pangkat minus 8)/(3,0 × 10 pangkat minus 10) = 80. Latihan: hitung RRR jika rho(300 K) = 1,0 × 10 pangkat minus 8 Ω m dan rho(4,2 K) = 2,0 × 10 pangkat minus 10 Ω m. Jawaban: RRR = 50.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas RRR sebagai indikator pada logam, tidak membahas resistivitas semikonduktor yang menjadi cakupan cabang Semikonduktor.</p>
  <h4>Keterkaitan</h4><p>Subbab 2D menggabungkan nilai resistivitas total dari 2C pada dua suhu dan menjadi konteks eksperimen untuk menguji penyimpangan di 2E.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan RRR dari sampel dengan suhu acuan berbeda seolah-olah definisinya identik dapat menghasilkan kesimpulan kemurnian yang tidak sah.</p>
  </details>
  <details>
  <summary><h3>E. Kapan penyimpangan dari Aturan Matthiessen mulai tampak nyata</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mengenali kondisi ketika kontribusi hamburan tidak lagi dapat dipisahkan sebagai penjumlahan sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung selisih antara resistivitas terukur dan prediksi Matthiessen serta menyatakannya sebagai persen prediksi.</p>
  <h4>Poin bahasan</h4><p>Penyimpangan dapat muncul ketika mekanisme hamburan saling berinteraksi, ketika hamburan bergantung kuat pada energi elektron, atau ketika struktur pita membuat waktu relaksasi tidak seragam. Karena itu, selisih antara hasil ukur dan jumlah kontribusi terpisah harus dinilai terhadap ketidakpastian eksperimen, bukan langsung dianggap bukti mekanisme baru. (Ashcroft &amp; Mermin, 1976, Ch. 25)</p>
  <h4>Definisi &amp; notasi</h4><p>rho_ukur adalah resistivitas terukur dalam Ω m; rho_M adalah prediksi Matthiessen dalam Ω m; delta_rho adalah selisih rho_ukur - rho_M dalam Ω m; delta_rho/rho_M adalah deviasi relatif tak berdimensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>rho_M = rho_0 + rho_ph dan deviasi relatif = (rho_ukur - rho_M)/rho_M × 100 persen. Langkah 1: untuk rho_0 = 1,0 × 10 pangkat minus 8 Ω m dan rho_ph = 5,0 × 10 pangkat minus 9 Ω m, hitung rho_M = 1,5 × 10 pangkat minus 8 Ω m. Langkah 2: jika rho_ukur = 1,8 × 10 pangkat minus 8 Ω m, deviasi relatif = (3,0 × 10 pangkat minus 9)/(1,5 × 10 pangkat minus 8) × 100 persen = 20 persen.</p>
  <h4>Contoh &amp; latihan</h4><p>Prediksi Matthiessen untuk suatu sampel adalah rho_M = 2,0 × 10 pangkat minus 8 Ω m, sedangkan hasil ukur rho_ukur = 2,2 × 10 pangkat minus 8 Ω m. Selisihnya 2,0 × 10 pangkat minus 9 Ω m dan deviasi relatifnya 10 persen. Latihan: jika rho_M = 4,0 × 10 pangkat minus 8 Ω m dan rho_ukur = 4,4 × 10 pangkat minus 8 Ω m, berapa deviasi relatif? Jawaban: 10 persen.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi penyimpangan pada resistivitas logam dan validitas penjumlahan kontribusi hamburan, tidak membahas resistivitas semikonduktor yang menjadi cakupan cabang Semikonduktor.</p>
  <h4>Keterkaitan</h4><p>Subbab 2E menguji penjumlahan yang diperkenalkan pada 2A menggunakan kontribusi 2B dan 2C serta data suhu yang dibahas pada 2D.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan Aturan Matthiessen gagal hanya dari selisih kecil tanpa membandingkannya dengan ketidakpastian pengukuran merupakan kesalahan interpretasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Hamburan Elektron-Fonon: Mekanisme Mikroskopis</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas mekanisme mikroskopis hamburan elektron oleh fonon pada logam, dari kopling kisi dan kekekalan hingga populasi fonon serta batas dominasi mode akustik longitudinal.</p>
  <details>
  <summary><h3>A. Potensial deformasi kisi akibat getaran ion atom</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada perubahan energi elektron akibat regangan lokal kisi yang timbul ketika ion bergetar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung perubahan energi elektron dari potensial deformasi dan regangan kisi beserta konversi hasilnya ke satuan SI.</p>
  <h4>Poin bahasan</h4><p>Dalam pendekatan potensial deformasi, pergeseran energi elektron lokal ditulis ΔE = D ε, dengan D sebagai konstanta potensial deformasi dan ε sebagai regangan volumetrik tak berdimensi. Untuk gelombang akustik, ε berkaitan dengan divergensi perpindahan kisi, sehingga getaran ion dapat mengkopel keadaan elektron yang berbeda (Kittel, 2005, Ch. 5).</p>
  <h4>Definisi &amp; notasi</h4><p>D adalah konstanta potensial deformasi dalam joule atau elektronvolt; ε = ∇·u adalah regangan volumetrik tak berdimensi; u adalah medan perpindahan ion dalam meter; ΔE adalah perubahan energi dalam joule atau elektronvolt.</p>
  <h4>Rumus &amp; prosedur</h4><p>ΔE = D ε. Langkah 1: masukkan D dalam satuan yang konsisten dan nilai ε. Langkah 2: kalikan D dengan ε, lalu konversikan elektronvolt ke joule bila diperlukan menggunakan 1 eV = 1,602176634 × 10^-19 J.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk D = 5,0 eV dan ε = 1,0 × 10^-4, diperoleh ΔE = 5,0 × 10^-4 eV = 8,0109 × 10^-23 J. Latihan: hitung ΔE untuk D = 3,0 eV dan ε = 2,0 × 10^-4. (Jawaban: 6,0 × 10^-4 eV = 9,6131 × 10^-23 J.)</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada kopling potensial deformasi dalam logam dan tidak membahas resistivitas semikonduktor yang menjadi cakupan cabang Semikonduktor.</p>
  <h4>Keterkaitan</h4><p>Subbab 3A menjadi dasar bagi 3B, karena potensial deformasi menyediakan mekanisme kopling untuk absorpsi dan emisi fonon.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum adalah mengalikan D dengan besar perpindahan u dalam meter, padahal rumus ini memerlukan regangan tak berdimensi.</p>
  </details>
  <details>
  <summary><h3>B. Proses absorpsi dan emisi fonon yang mematuhi kekekalan momentum</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada perubahan vektor gelombang dan energi elektron ketika fonon diserap atau dipancarkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menentukan vektor gelombang akhir elektron dan perubahan energinya untuk proses absorpsi fonon.</p>
  <h4>Poin bahasan</h4><p>Pada absorpsi fonon, elektron memperoleh energi ℏω dan perubahan vektor gelombangnya memenuhi k&#x27; = k + q + G; pada emisi, elektron kehilangan energi ℏω dan memenuhi k&#x27; = k − q + G. Vektor G adalah vektor kisi resiprokal yang memungkinkan kekekalan momentum kristal, sedangkan proses dengan G = 0 disebut proses normal (Ashcroft &amp; Mermin, 1976, Ch. 25).</p>
  <h4>Definisi &amp; notasi</h4><p>k dan k&#x27; adalah vektor gelombang elektron sebelum dan sesudah hamburan dalam m^-1; q adalah vektor gelombang fonon dalam m^-1; G adalah vektor kisi resiprokal dalam m^-1; ℏ adalah konstanta Planck tereduksi dalam J s; ω adalah frekuensi sudut fonon dalam rad s^-1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Absorpsi: k&#x27; = k + q + G dan E&#x27; − E = ℏω. Emisi: k&#x27; = k − q + G dan E&#x27; − E = −ℏω. Langkah 1: pilih tanda plus untuk absorpsi atau minus untuk emisi, lalu hitung k&#x27; dari kekekalan momentum kristal. Langkah 2: hitung perubahan energi dengan tanda yang sama, yakni +ℏω untuk absorpsi atau −ℏω untuk emisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk absorpsi dengan k = (1,00 × 10^10, 0, 0) m^-1, q = (1,00 × 10^9, 0, 0) m^-1, G = 0, dan energi fonon 4,00 meV, diperoleh k&#x27; = (1,10 × 10^10, 0, 0) m^-1 dan E&#x27; − E = +4,00 meV = 6,4087 × 10^-22 J. Latihan: berapa perubahan energi elektron jika ia mengemisikan fonon 4,00 meV? (Jawaban: −4,00 meV = −6,4087 × 10^-22 J.)</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada kekekalan dalam hamburan satu fonon di kristal logam dan tidak membahas resistivitas semikonduktor yang menjadi cakupan cabang Semikonduktor.</p>
  <h4>Keterkaitan</h4><p>Subbab 3B menerapkan kopling pada 3A dan menyediakan relasi momentum yang dipakai untuk menganalisis sudut hamburan pada 3C.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum adalah memberi tanda energi positif pada emisi, padahal elektron kehilangan energi sebesar ℏω.</p>
  </details>
  <details>
  <summary><h3>C. Syarat sudut hamburan besar vs kecil pada permukaan Fermi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada hubungan antara sudut hamburan elektron dan besar transfer momentum untuk keadaan pada permukaan Fermi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung besar transfer momentum dari sudut hamburan dan mengidentifikasi hamburan sudut kecil atau besar.</p>
  <h4>Poin bahasan</h4><p>Untuk hamburan elastik antara dua keadaan pada permukaan Fermi berbentuk bola, besar transfer momentum adalah q = 2kF sin(θ/2), dengan θ sudut antara vektor gelombang awal dan akhir. Sudut kecil menghasilkan q yang relatif kecil, sedangkan hamburan balik dengan θ mendekati 180° menghasilkan q yang mendekati 2kF (Ashcroft &amp; Mermin, 1976, Ch. 25).</p>
  <h4>Definisi &amp; notasi</h4><p>q adalah besar transfer vektor gelombang dalam m^-1; kF adalah besar vektor gelombang Fermi dalam m^-1; θ adalah sudut hamburan dalam radian atau derajat.</p>
  <h4>Rumus &amp; prosedur</h4><p>q = 2kF sin(θ/2). Langkah 1: tentukan θ dan hitung sin(θ/2). Langkah 2: kalikan hasilnya dengan 2kF; bandingkan q dengan 2kF untuk menilai apakah transfer momentumnya kecil atau besar.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk kF = 1,00 × 10^10 m^-1 dan θ = 10,0°, q = 2(1,00 × 10^10)sin(5,00°) = 1,743 × 10^9 m^-1, sehingga transfer momentumnya kecil dibandingkan 2kF. Latihan: hitung q untuk θ = 120° pada kF yang sama. (Jawaban: 1,732 × 10^10 m^-1.)</p>
  <h4>Batas Cakupan</h4><p>Analisis dibatasi pada permukaan Fermi berbentuk bola dan tidak membahas resistivitas semikonduktor yang menjadi cakupan cabang Semikonduktor.</p>
  <h4>Keterkaitan</h4><p>Subbab 3C menggunakan kekekalan momentum dari 3B dan membantu menafsirkan fonon termal yang dibahas pada 3D.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum adalah memakai sin(θ) alih-alih sin(θ/2), sehingga besar transfer momentum menjadi keliru.</p>
  </details>
  <details>
  <summary><h3>D. Faktor Bose-Einstein untuk jumlah populasi fonon termal</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada jumlah rata-rata fonon termal per mode sebagai fungsi frekuensi dan suhu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung populasi rata-rata fonon suatu mode pada suhu tertentu dan menafsirkan perubahan populasi ketika suhu berubah.</p>
  <h4>Poin bahasan</h4><p>Populasi rata-rata fonon pada mode berfrekuensi sudut ω dan suhu T adalah nB(ω,T) = 1/[exp(ℏω/kBT) − 1]. Faktor ini mengatur ketersediaan fonon untuk absorpsi dan emisi terstimulasi, sementara energi fonon ℏω tetap berhingga pada suhu nol (Kittel, 2005, Ch. 5).</p>
  <h4>Definisi &amp; notasi</h4><p>nB adalah jumlah rata-rata fonon per mode dan tak berdimensi; ω adalah frekuensi sudut dalam rad s^-1; T adalah suhu dalam kelvin; ℏ = 1,054571817 × 10^-34 J s; kB = 1,380649 × 10^-23 J K^-1.</p>
  <h4>Rumus &amp; prosedur</h4><p>nB = 1/[exp(ℏω/kBT) − 1]. Langkah 1: hitung x = ℏω/kBT menggunakan energi dan suhu dalam satuan SI. Langkah 2: evaluasi 1/[exp(x) − 1] untuk memperoleh populasi rata-rata.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk frekuensi f = 1,00 THz pada T = 300 K, gunakan ω = 2πf sehingga ℏω = hf; diperoleh x = hf/kBT = 0,15997 dan nB = 5,77 fonon per mode. Latihan: hitung populasi mode f = 2,00 THz pada T = 100 K. (Jawaban: nB = 0,621 fonon per mode.)</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada populasi termal fonon dalam kesetimbangan dan tidak membahas resistivitas semikonduktor yang menjadi cakupan cabang Semikonduktor.</p>
  <h4>Keterkaitan</h4><p>Subbab 3D memberi bobot termal bagi mode fonon yang dipertimbangkan pada 3E.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum adalah menggunakan frekuensi f langsung sebagai ω dalam ℏω, tanpa mengalikan f dengan 2π.</p>
  </details>
  <details>
  <summary><h3>E. Mengapa mode akustik longitudinal mendominasi pada suhu rendah</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada alasan mode akustik longitudinal sering memberi kontribusi utama terhadap hamburan elektron pada suhu rendah, dengan penegasan bahwa dominasi ini bergantung pada material dan kopling.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membandingkan populasi termal mode akustik dan optik pada suhu rendah serta menjelaskan batas kesimpulan dari perbandingan tersebut.</p>
  <h4>Poin bahasan</h4><p>Pada suhu rendah, mode akustik berfrekuensi rendah lebih mudah terisi secara termal daripada mode optik berfrekuensi tinggi, sehingga lebih tersedia untuk menghamburkan elektron. Dalam model potensial deformasi sederhana, gelombang akustik longitudinal menghasilkan perubahan kerapatan yang langsung mengkopel elektron; dominasi akhirnya tetap bergantung pada konstanta kopling dan ruang fase, sehingga tidak universal (Kittel, 2005, Ch. 5).</p>
  <h4>Definisi &amp; notasi</h4><p>Mode akustik longitudinal adalah getaran kisi dengan polarisasi sejajar arah rambat; mode optik adalah cabang fonon berfrekuensi lebih tinggi; f adalah frekuensi dalam hertz; T adalah suhu dalam kelvin; nB adalah populasi rata-rata fonon per mode.</p>
  <h4>Rumus &amp; prosedur</h4><p>nB = 1/[exp(hf/kBT) − 1]. Langkah 1: hitung hf/kBT untuk tiap mode pada suhu yang sama. Langkah 2: hitung nB dan bandingkan populasinya, tanpa menyamakan perbandingan populasi itu dengan perbandingan laju hamburan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada T = 10,0 K, mode akustik berfrekuensi 0,100 THz memiliki hf/kBT = 0,47996 dan nB = 1,62; mode optik berfrekuensi 5,00 THz memiliki hf/kBT = 24,00 dan nB = 3,78 × 10^-11. Jadi mode akustik jauh lebih terisi secara termal, tetapi angka populasi saja belum menentukan rasio laju hamburan. Latihan: hitung hf/kBT untuk mode 0,200 THz pada 10,0 K. (Jawaban: 0,9599.)</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada alasan termal dan kopling kualitatif dalam logam, tidak menggeneralisasi dominasi longitudinal untuk semua material, dan tidak membahas resistivitas semikonduktor yang menjadi cakupan cabang Semikonduktor.</p>
  <h4>Keterkaitan</h4><p>Subbab 3E menyatukan faktor populasi dari 3D dengan mekanisme kopling potensial deformasi pada 3A.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum adalah menyimpulkan laju hamburan hanya dari populasi fonon, tanpa memperhitungkan elemen matriks kopling dan ruang fase keadaan akhir.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Rumus Bloch-Grüneisen dan Rezim Suhu Tinggi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas resistivitas fonon-elektron pada logam melalui fungsi Bloch-Grüneisen, batas suhu tinggi, dan penggunaan koefisien suhu, tanpa menguraikan hamburan lain secara terperinci.</p>
  <details>
  <summary><h3>A. Bentuk integral Bloch-Grüneisen terhadap suhu Debye Theta_D</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menyajikan integral Bloch-Grüneisen dan arti suhu Debye sebagai skala karakteristik spektrum fonon yang berperan dalam hamburan elektron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menuliskan persamaan Bloch-Grüneisen dan menghitung kontribusi resistivitas fonon pada batas suhu rendah menggunakan limit integralnya.</p>
  <h4>Poin bahasan</h4><p>Kontribusi resistivitas fonon dalam model isotropik dapat ditulis sebagai rho_ph(T) = C (T/Theta_D)^5 integral dari 0 sampai Theta_D/T atas x^5 exp(x)/[exp(x)-1]^2 dx, dengan C sebagai konstanta bahan bersatuan ohm meter. Untuk T jauh lebih kecil daripada Theta_D, integral mendekati 120 zeta(5) = 124,431 dan rho_ph berbanding T pangkat lima (Kittel, 2005, Ch. 5)</p>
  <h4>Definisi &amp; notasi</h4><p>rho_ph adalah resistivitas fonon dalam ohm meter, T dan Theta_D adalah suhu dalam kelvin, x adalah variabel integrasi tanpa satuan, C adalah konstanta amplitudo dalam ohm meter, dan zeta adalah fungsi zeta Riemann.</p>
  <h4>Rumus &amp; prosedur</h4><p>rho_ph(T) = C (T/Theta_D)^5 integral_0^(Theta_D/T) x^5 exp(x)/[exp(x)-1]^2 dx. Langkah 1: hitung rasio T/Theta_D dan batas atas Theta_D/T. Langkah 2: evaluasi integral, lalu kalikan hasilnya dengan C(T/Theta_D)^5.</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil C = 1,00 x 10^-8 ohm meter dan T/Theta_D = 0,100, sehingga limit suhu rendah memberi rho_ph = 1,00 x 10^-8 x (0,100)^5 x 124,431 = 1,24431 x 10^-11 ohm meter. Latihan: hitung rho_ph jika C tetap dan T/Theta_D = 0,200 dengan limit suhu rendah; Jawaban: 3,982 x 10^-10 ohm meter.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi pembahasan pada integral resistivitas fonon logam dan tidak membahas resistivitas semikonduktor yang menjadi cakupan cabang Semikonduktor.</p>
  <h4>Keterkaitan</h4><p>Subbab 4A menjadi dasar fungsi integral untuk pendekatan suhu tinggi pada 4B.</p>
  <h4>Kesalahan umum</h4><p>Mengganti batas atas integral Theta_D/T dengan tak hingga pada suhu yang tidak jauh lebih kecil daripada Theta_D menghasilkan pendekatan limit suhu rendah yang tidak sah.</p>
  </details>
  <details>
  <summary><h3>B. Pendekatan linear rho(T) sebanding T untuk T lebih besar dari Theta_D</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menurunkan perilaku linear resistivitas fonon ketika suhu jauh melampaui suhu Debye dan membedakannya dari resistivitas residual.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memakai limit suhu tinggi Bloch-Grüneisen untuk menghitung perubahan resistivitas fonon antara dua suhu.</p>
  <h4>Poin bahasan</h4><p>Pada T jauh lebih besar daripada Theta_D, batas integral Theta_D/T kecil dan integran mendekati x pangkat tiga, sehingga rho_ph mendekati C T/(4 Theta_D). Bentuk linear ini berlaku untuk kontribusi fonon dalam rezim suhu tinggi, sedangkan resistivitas total dapat memuat resistivitas residual yang hampir tidak bergantung pada suhu (Ashcroft &amp; Mermin, 1976, Ch. 25)</p>
  <h4>Definisi &amp; notasi</h4><p>rho_ph adalah resistivitas fonon dalam ohm meter, C adalah konstanta amplitudo dalam ohm meter, T dan Theta_D adalah suhu dalam kelvin, dan gradien suhu tinggi C/(4 Theta_D) bersatuan ohm meter per kelvin.</p>
  <h4>Rumus &amp; prosedur</h4><p>rho_ph(T) mendekati [C/(4 Theta_D)]T. Langkah 1: tentukan m = C/(4 Theta_D). Langkah 2: hitung rho_ph = mT atau perubahan delta rho_ph = m delta T.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk C = 1,00 x 10^-8 ohm meter, Theta_D = 300 K, dan T = 3000 K, m = 1,00 x 10^-8/(4 x 300) = 8,3333 x 10^-12 ohm meter per kelvin dan rho_ph = mT = 2,500 x 10^-8 ohm meter. Latihan: hitung rho_ph pada 6000 K dengan parameter yang sama; Jawaban: 5,000 x 10^-8 ohm meter.</p>
  <h4>Batas Cakupan</h4><p>Pendekatan linear ini digunakan hanya untuk T jauh lebih besar daripada Theta_D dan tidak membahas resistivitas semikonduktor yang menjadi cakupan cabang Semikonduktor.</p>
  <h4>Keterkaitan</h4><p>Subbab 4B menerapkan integral 4A pada suhu tinggi dan menyediakan dasar bagi pembahasan gradien pada 4C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap rho_ph = mT sebagai resistivitas total tanpa menambahkan rho residual akan memberi nilai keliru ketika hamburan cacat atau batas butir signifikan.</p>
  </details>
  <details>
  <summary><h3>C. Hubungan gradien d rho / dT dengan kekuatan kopling elektron-fonon lambda</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menghubungkan gradien resistivitas suhu tinggi dengan kopling angkutan elektron-fonon dalam model logam isotropik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung lambda dari gradien resistivitas dan frekuensi plasma dalam kerangka Drude suhu tinggi yang dinyatakan.</p>
  <h4>Poin bahasan</h4><p>Dalam pendekatan Drude isotropik dengan frekuensi plasma omega_p, gradien suhu tinggi memenuhi d rho/dT = 2 pi k_B lambda_tr/(epsilon_0 hbar omega_p^2). Lambda_tr adalah konstanta kopling angkutan dan tidak selalu sama dengan konstanta kopling spektroskopi tanpa asumsi model serta definisi yang sepadan (Ashcroft &amp; Mermin, 1976, Ch. 25)</p>
  <h4>Definisi &amp; notasi</h4><p>rho adalah resistivitas dalam ohm meter, T adalah suhu dalam kelvin, lambda_tr adalah konstanta kopling angkutan tanpa satuan, k_B adalah konstanta Boltzmann dalam joule per kelvin, epsilon_0 adalah permitivitas vakum dalam farad per meter, hbar adalah konstanta Planck tereduksi dalam joule sekon, dan omega_p adalah frekuensi plasma sudut dalam radian per sekon.</p>
  <h4>Rumus &amp; prosedur</h4><p>S = d rho/dT = 2 pi k_B lambda_tr/(epsilon_0 hbar omega_p^2), sehingga lambda_tr = S epsilon_0 hbar omega_p^2/(2 pi k_B). Langkah 1: ukur atau tentukan S dan omega_p dalam satuan SI. Langkah 2: substitusikan keduanya ke persamaan lambda_tr dan periksa bahwa hasilnya tanpa satuan.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan S = 1,00 x 10^-10 ohm meter per kelvin dan omega_p = 1,00 x 10^16 radian per sekon, lambda_tr = S epsilon_0 hbar omega_p^2/(2 pi k_B) = 1,00 x 10^-10 x 8,8541878128 x 10^-12 x 1,054571817 x 10^-34 x 10^32/(2 pi x 1,380649 x 10^-23) = 0,1080. Latihan: jika S menjadi dua kali lipat dengan omega_p tetap, tentukan lambda_tr; Jawaban: 0,2160.</p>
  <h4>Batas Cakupan</h4><p>Hubungan ini dibatasi pada pendekatan Drude isotropik suhu tinggi dan tidak membahas resistivitas semikonduktor yang menjadi cakupan cabang Semikonduktor.</p>
  <h4>Keterkaitan</h4><p>Subbab 4C menggunakan gradien dari 4B dan menerapkan interpretasinya pada pengukuran bahan di 4D.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan omega_p dalam hertz alih-alih radian per sekon tanpa faktor 2 pi menyebabkan lambda_tr yang dihitung terlalu besar dengan faktor 4 pi pangkat dua.</p>
  </details>
  <details>
  <summary><h3>D. Menentukan koefisien suhu resistivitas (TCR) tembaga dan aluminium</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menentukan TCR dari resistivitas pada suhu acuan dan gradien yang terukur, dengan menyatakan batas pendekatan linear di sekitar suhu acuan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung gradien resistivitas tembaga dan aluminium dari TCR pada 20 derajat Celsius.</p>
  <h4>Poin bahasan</h4><p>Untuk rentang suhu yang cukup dekat dengan suhu acuan T0, TCR lokal didefinisikan sebagai alpha = (1/rho(T0))(d rho/dT)|T0 dan mempunyai satuan K pangkat minus satu. Nilai acuan sekitar suhu ruang untuk tembaga dan aluminium bergantung pada kemurnian serta kondisi bahan, sehingga angka tabel harus diperlakukan sebagai nilai tipikal, bukan konstanta universal (Kittel, 2005, Ch. 5)</p>
  <h4>Definisi &amp; notasi</h4><p>alpha adalah TCR dalam K pangkat minus satu, rho(T0) adalah resistivitas pada suhu acuan dalam ohm meter, T adalah suhu dalam kelvin atau derajat Celsius untuk selisih suhu, dan S = d rho/dT adalah gradien dalam ohm meter per kelvin.</p>
  <h4>Rumus &amp; prosedur</h4><p>S = alpha rho(T0) dan, untuk pendekatan linear setempat, rho(T) = rho(T0)[1 + alpha(T-T0)]. Langkah 1: kalikan alpha dengan rho(T0) untuk memperoleh gradien. Langkah 2: kalikan gradien dengan selisih suhu lalu tambahkan rho(T0).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 20 derajat Celsius, gunakan nilai tipikal tembaga rho = 1,68 x 10^-8 ohm meter dan alpha = 0,00393 K^-1, sehingga S = 6,6024 x 10^-11 ohm meter per kelvin; untuk aluminium rho = 2,82 x 10^-8 ohm meter dan alpha = 0,00429 K^-1, sehingga S = 1,20978 x 10^-10 ohm meter per kelvin. Latihan: hitung kenaikan resistivitas tembaga untuk kenaikan 10 K dengan gradien tetap; Jawaban: 6,6024 x 10^-10 ohm meter.</p>
  <h4>Batas Cakupan</h4><p>Nilai TCR yang digunakan bersifat tipikal untuk logam padat dekat suhu acuan dan tidak membahas resistivitas semikonduktor yang menjadi cakupan cabang Semikonduktor.</p>
  <h4>Keterkaitan</h4><p>Subbab 4D menggunakan konsep gradien pada 4C dan menyediakan contoh bahan untuk evaluasi kecocokan model pada 4E.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan TCR relatif alpha dengan gradien absolut d rho/dT mengabaikan faktor rho(T0) dan menghasilkan satuan yang salah.</p>
  </details>
  <details>
  <summary><h3>E. Kesesuaian model Bloch-Grüneisen untuk logam mulia sederhana</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menilai kecocokan model Bloch-Grüneisen bagi logam sederhana dengan membandingkan bentuk kurva, suhu Debye, dan kontribusi resistivitas residual.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membedakan ciri kecocokan kualitatif model dari bukti kecocokan kuantitatif berdasarkan data resistivitas terhadap suhu.</p>
  <h4>Poin bahasan</h4><p>Model Bloch-Grüneisen sering memberi gambaran baik untuk logam sederhana ketika hamburan fonon dominan dan pengaruh anisotropi serta struktur pita dapat diabaikan sebagai pendekatan awal. Kecocokan kuantitatif perlu diuji terhadap data rho(T), nilai rho residual, dan parameter suhu Debye atau suhu karakteristik angkutan yang sesuai, bukan disimpulkan hanya dari kemiringan linear suhu tinggi (Simon, 2013, Ch. 2)</p>
  <h4>Definisi &amp; notasi</h4><p>rho(T) adalah resistivitas total dalam ohm meter, rho0 adalah resistivitas residual dalam ohm meter, Theta_D adalah suhu Debye dalam kelvin, dan residu pencocokan adalah selisih antara data ukur dan nilai model dalam ohm meter.</p>
  <h4>Rumus &amp; prosedur</h4><p>rho_model(T) = rho0 + rho_ph(T), dengan rho_ph(T) diberikan oleh integral Bloch-Grüneisen. Langkah 1: sesuaikan rho0, amplitudo, dan suhu karakteristik terhadap data pada rentang suhu yang dipilih. Langkah 2: hitung residu rho_data - rho_model dan periksa pola residu serta konsistensi parameter pada rentang suhu lain.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada suhu tinggi, jika gradien hasil ukur tembaga adalah 6,60 x 10^-11 ohm meter per kelvin dan gradien model yang dipasang adalah 6,50 x 10^-11 ohm meter per kelvin, selisih relatifnya = |6,60-6,50|/6,60 x 100 persen = 1,52 persen; ini menunjukkan kesesuaian gradien pada rentang tersebut, bukan bukti kecocokan seluruh kurva. Latihan: hitung selisih relatif jika gradien model 6,00 x 10^-11 ohm meter per kelvin dengan gradien ukur yang sama; Jawaban: 9,09 persen.</p>
  <h4>Batas Cakupan</h4><p>Penilaian dibatasi pada logam sederhana dan tidak membahas resistivitas semikonduktor yang menjadi cakupan cabang Semikonduktor.</p>
  <h4>Keterkaitan</h4><p>Subbab 4E merangkum penerapan integral 4A, limit 4B, kopling 4C, dan contoh pengukuran 4D.</p>
  <h4>Kesalahan umum</h4><p>Kecocokan gradien suhu tinggi saja tidak membuktikan bahwa model cocok pada suhu rendah, sebab bentuk kurva dan kontribusi rho residual juga harus diuji.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Rezim Suhu Rendah: Hukum T^5 dan Faktor (1 - cos theta)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas hamburan fonon pada logam dalam rezim suhu rendah, asal hukum Bloch T^5, persaingannya dengan hamburan elektron-elektron, dan pengaruh resistivitas residu.</p>
  <details>
  <summary><h3>A. Mengapa jumlah fonon sebanding T^3 dan faktor sudut memberi tambahan T^2</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menghubungkan ruang fase fonon termal dengan pembobotan hamburan yang mengubah arah arus elektron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menjelaskan asal skala T^3 dan T^2 serta menghitung perubahan relatif kontribusi gabungannya saat suhu berubah.</p>
  <h4>Poin bahasan</h4><p>Dalam model Debye tiga dimensi, skala jumlah fonon termal mengikuti integral ruang fase hingga q_T yang sebanding k_B T/(hbar c), sehingga jumlahnya berskala T^3. Untuk hamburan elastik sudut kecil, faktor transport 1 - cos(theta) sebanding theta^2 dan theta sebanding q/k_F, sehingga rata-rata faktor ini memberi skala tambahan T^2 pada suhu rendah (Ashcroft &amp; Mermin, 1976, Ch. 25).</p>
  <h4>Definisi &amp; notasi</h4><p>T adalah suhu dalam kelvin (K), q adalah besar vektor gelombang fonon dalam m^-1, k_B adalah konstanta Boltzmann dalam J K^-1, hbar adalah konstanta Planck tereduksi dalam J s, c adalah kecepatan bunyi dalam m s^-1, k_F adalah vektor gelombang Fermi dalam m^-1, dan theta adalah sudut hamburan dalam radian.</p>
  <h4>Rumus &amp; prosedur</h4><p>q_T = k_B T/(hbar c), N_ph berskala q_T^3, dan 1 - cos(theta) sekitar theta^2/2 sekitar q^2/(2 k_F^2), sehingga kontribusi transport berskala T^3 T^2 = T^5. Langkah 1: untuk perubahan suhu dari 100 K ke 20 K, rasio jumlah fonon termal adalah (20/100)^3 = 0,008. Langkah 2: rasio faktor transport adalah (20/100)^2 = 0,04, sehingga rasio kontribusi gabungan adalah 0,008 kali 0,04 = 0,00032.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk penurunan suhu dari 100 K ke 20 K dalam pendekatan skala suhu rendah, jumlah fonon termal menjadi 0,008 kali nilai awal dan faktor transport menjadi 0,04 kali nilai awal, sehingga bobot hamburan transport menjadi 0,00032 kali nilai awal; Jawaban: 3,2 × 10^-4 dari nilai awal. Latihan: hitung rasio bobot transport saat suhu turun dari 80 K ke 40 K (Jawaban: 1/32).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan membatasi diri pada penskalaan fonon dan pembobotan sudut dalam logam, bukan resistivitas semikonduktor yang menjadi cakupan cabang Semikonduktor.</p>
  <h4>Keterkaitan</h4><p>Subbab 5A menyiapkan dasar penskalaan bagi penurunan hukum Bloch pada 5B.</p>
  <h4>Kesalahan umum</h4><p>Menghitung hanya jumlah fonon yang berskala T^3 tanpa memasukkan faktor transport sudut akan menghasilkan pangkat suhu yang salah.</p>
  </details>
  <details>
  <summary><h3>B. Penurunan hukum Bloch T^5 untuk resistivitas fonon di bawah Theta_D</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menurunkan bentuk suhu rendah hukum Bloch-Grüneisen dari ketersediaan fonon dan faktor transport.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menggunakan bentuk asimtotik T^5 untuk menghitung resistivitas fonon pada T yang jauh di bawah suhu Debye.</p>
  <h4>Poin bahasan</h4><p>Dalam model Bloch-Grüneisen, integrasi distribusi fonon dan faktor transport menghasilkan integral yang pada T jauh di bawah Theta_D memiliki perilaku sebanding (T/Theta_D)^5. Bentuk asimtotiknya dapat ditulis rho_ph = A(T/Theta_D)^5, dengan A sebagai skala resistivitas bahan dan Theta_D sebagai suhu Debye (Kittel, 2005, Ch. 5).</p>
  <h4>Definisi &amp; notasi</h4><p>rho_ph adalah resistivitas akibat fonon dalam ohm meter (ohm m), T adalah suhu dalam kelvin (K), Theta_D adalah suhu Debye dalam kelvin (K), dan A adalah koefisien resistivitas dalam ohm meter (ohm m).</p>
  <h4>Rumus &amp; prosedur</h4><p>rho_ph = A(T/Theta_D)^5 untuk T jauh di bawah Theta_D. Langkah 1: masukkan T = 30 K dan Theta_D = 300 K sehingga T/Theta_D = 0,1. Langkah 2: untuk A = 10 mikroohm cm, hitung rho_ph = 10(0,1)^5 = 0,0001 mikroohm cm = 1,0 × 10^-12 ohm m.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk A = 10 mikroohm cm, Theta_D = 300 K, dan T = 30 K, rho_ph = 10(30/300)^5 = 0,0001 mikroohm cm = 1,0 × 10^-12 ohm m; Jawaban: 0,0001 mikroohm cm. Latihan: hitung rho_ph pada 60 K dengan A dan Theta_D yang sama (Jawaban: 0,0032 mikroohm cm).</p>
  <h4>Batas Cakupan</h4><p>Bentuk pangkat lima berlaku pada limit T jauh di bawah Theta_D dan tidak dimaksudkan sebagai pendekatan untuk seluruh rentang suhu, serta tidak membahas resistivitas semikonduktor yang menjadi cakupan cabang Semikonduktor.</p>
  <h4>Keterkaitan</h4><p>Subbab 5B menerapkan penskalaan yang dijelaskan pada 5A dan menjadi acuan perbandingan dengan hamburan elektron-elektron pada 5C.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan hukum T^5 hingga suhu jauh di atas Theta_D mengabaikan perubahan rezim menuju perilaku resistivitas fonon suhu tinggi.</p>
  </details>
  <details>
  <summary><h3>C. Peralihan dominasi dari rho_ph ke hamburan elektron-elektron T^2</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membandingkan dua kontribusi suhu rendah dan menunjukkan cara menentukan suhu perpotongan modelnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menyelesaikan persamaan kesetaraan rho_ph dan rho_ee serta menilai kontribusi yang lebih besar pada suhu tertentu.</p>
  <h4>Poin bahasan</h4><p>Pada model sederhana, kontribusi fonon rendah-suhu sebanding T^5, sedangkan kontribusi hamburan elektron-elektron dalam rezim Fermi-liquid sebanding T^2. Suhu perpotongan dalam model tersebut diperoleh dengan menyamakan kedua kontribusi, tetapi nilai dan keteramatan peralihan bergantung pada koefisien bahan serta rentang berlakunya pendekatan (Ashcroft &amp; Mermin, 1976, Ch. 25).</p>
  <h4>Definisi &amp; notasi</h4><p>rho_ph dan rho_ee adalah kontribusi resistivitas fonon dan elektron-elektron dalam mikroohm cm; T adalah suhu dalam K; a adalah koefisien fonon dalam mikroohm cm K^-5; b adalah koefisien elektron-elektron dalam mikroohm cm K^-2; dan T_x adalah suhu perpotongan dalam K.</p>
  <h4>Rumus &amp; prosedur</h4><p>rho_ph = aT^5 dan rho_ee = bT^2, sehingga T_x = (b/a)^(1/3). Langkah 1: untuk a = 1,0 × 10^-10 mikroohm cm K^-5 dan b = 1,0 × 10^-4 mikroohm cm K^-2, hitung b/a = 1,0 × 10^6 K^3. Langkah 2: ambil akar pangkat tiga sehingga T_x = 100 K.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan a = 1,0 × 10^-10 mikroohm cm K^-5 dan b = 1,0 × 10^-4 mikroohm cm K^-2, pada 100 K diperoleh rho_ph = 1,0 mikroohm cm dan rho_ee = 1,0 mikroohm cm, sehingga kedua kontribusi sama; Jawaban: T_x = 100 K. Latihan: jika b dinaikkan menjadi 8,0 × 10^-4 mikroohm cm K^-2 dengan a tetap, tentukan T_x (Jawaban: 200 K).</p>
  <h4>Batas Cakupan</h4><p>Perpotongan ini merupakan hasil model dua kontribusi dan tidak mencakup semua mekanisme hamburan atau resistivitas semikonduktor yang menjadi cakupan cabang Semikonduktor.</p>
  <h4>Keterkaitan</h4><p>Subbab 5C memakai hukum fonon dari 5B dan mendahului pembahasan batas residu pada 5D.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan pangkat suhu kedua mekanisme akan membuat suhu perpotongan tidak dapat ditentukan dengan membandingkan kontribusi yang benar.</p>
  </details>
  <details>
  <summary><h3>D. Pengamatan praktis batas rho_0 yang mendatar pada logam murni</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan mengapa resistivitas logam murni mendekati nilai residu ketika kontribusi suhu menurun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung kontribusi fonon pada suhu rendah dan membandingkannya dengan resistivitas residu terukur.</p>
  <h4>Poin bahasan</h4><p>Pada logam dengan pengotor dan cacat yang relatif sedikit, hamburan statik menghasilkan resistivitas residu rho_0 yang hampir tidak bergantung pada suhu pada suhu rendah. Karena rho_ph menurun cepat seperti T^5, resistivitas total mendekati rho_0 ketika kontribusi fonon menjadi jauh lebih kecil daripada nilai residu (Kittel, 2005, Ch. 5).</p>
  <h4>Definisi &amp; notasi</h4><p>rho_total adalah resistivitas total dalam mikroohm cm; rho_0 adalah resistivitas residu akibat cacat dan pengotor dalam mikroohm cm; rho_ph adalah kontribusi fonon dalam mikroohm cm; T adalah suhu dalam K; A adalah koefisien dalam mikroohm cm; dan Theta_D adalah suhu Debye dalam K.</p>
  <h4>Rumus &amp; prosedur</h4><p>rho_total sekitar rho_0 + A(T/Theta_D)^5. Langkah 1: untuk rho_0 = 0,012 mikroohm cm, A = 10 mikroohm cm, Theta_D = 300 K, dan T = 2 K, hitung rho_ph = 10(2/300)^5 = 1,32 × 10^-9 mikroohm cm. Langkah 2: jumlahkan sehingga rho_total sekitar 0,01200000132 mikroohm cm, yang pada ketelitian pengukuran biasa tampak mendatar di sekitar rho_0.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan rho_0 = 0,012 mikroohm cm, A = 10 mikroohm cm, Theta_D = 300 K, dan T = 2 K, model memberi rho_ph = 1,32 × 10^-9 mikroohm cm dan rho_total sekitar 0,01200000132 mikroohm cm; Jawaban: kurva tampak mendatar pada 0,012 mikroohm cm. Latihan: berapa nilai pendekatan rho_total jika kontribusi fonon dapat diabaikan pada suhu terendah (Jawaban: 0,012 mikroohm cm).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas batas residu pada logam dan tidak membahas resistivitas semikonduktor yang menjadi cakupan cabang Semikonduktor.</p>
  <h4>Keterkaitan</h4><p>Subbab 5D menerapkan hukum 5B setelah perbandingan mekanisme di 5C dan menjadi dasar pembandingan kurva pada 5E.</p>
  <h4>Kesalahan umum</h4><p>Menganggap nilai mendatar sebagai resistivitas fonon akan keliru karena pada batas suhu rendah nilai itu terutama berasal dari hamburan statik.</p>
  </details>
  <details>
  <summary><h3>E. Perbedaan kurva logam murni vs paduan dengan konsentrasi pengotor tinggi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membandingkan pengaruh resistivitas residu pada bentuk kurva suhu rendah logam murni dan paduan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung resistivitas total dua sampel pada suhu yang sama dan membedakan kontribusi fonon dari kontribusi residu.</p>
  <h4>Poin bahasan</h4><p>Dalam pendekatan penjumlahan kontribusi, logam murni dan paduan dapat memiliki kontribusi fonon yang serupa tetapi rho_0 yang berbeda karena jumlah pusat hamburan statiknya berbeda. Paduan dengan rho_0 besar menunjukkan perubahan relatif total yang lebih kecil saat kontribusi fonon bertambah, meskipun kontribusi fonon absolutnya tidak harus lebih kecil (Ashcroft &amp; Mermin, 1976, Ch. 25).</p>
  <h4>Definisi &amp; notasi</h4><p>rho_total adalah resistivitas total dalam mikroohm cm; rho_0 adalah resistivitas residu dalam mikroohm cm; rho_ph adalah resistivitas fonon dalam mikroohm cm; A adalah koefisien fonon dalam mikroohm cm; T adalah suhu dalam K; dan Theta_D adalah suhu Debye dalam K.</p>
  <h4>Rumus &amp; prosedur</h4><p>rho_total sekitar rho_0 + A(T/Theta_D)^5. Langkah 1: pada T = 30 K, A = 10 mikroohm cm, dan Theta_D = 300 K, hitung rho_ph = 10(0,1)^5 = 0,0001 mikroohm cm. Langkah 2: dengan rho_0 murni = 0,01 mikroohm cm dan rho_0 paduan = 5 mikroohm cm, hitung rho_total masing-masing 0,0101 dan 5,0001 mikroohm cm.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 30 K dengan A = 10 mikroohm cm dan Theta_D = 300 K, rho_ph = 0,0001 mikroohm cm; untuk rho_0 murni 0,01 mikroohm cm didapat rho_total = 0,0101 mikroohm cm, sedangkan untuk rho_0 paduan 5 mikroohm cm didapat 5,0001 mikroohm cm; Jawaban: kontribusi fonon sama, tetapi kurva paduan berada jauh lebih tinggi karena rho_0. Latihan: berapa rho_total paduan jika rho_ph menjadi 0,001 mikroohm cm dengan rho_0 tetap 5 mikroohm cm (Jawaban: 5,001 mikroohm cm).</p>
  <h4>Batas Cakupan</h4><p>Perbandingan ini memakai model aditif pada logam dan tidak membahas resistivitas semikonduktor yang menjadi cakupan cabang Semikonduktor.</p>
  <h4>Keterkaitan</h4><p>Subbab 5E menggunakan konsep rho_0 dari 5D untuk menjelaskan perbedaan kurva sampel dengan kemurnian berbeda.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan bahwa kemiringan kurva paduan harus lebih kecil karena rho_0 besar mencampuradukkan perubahan relatif total dengan besar kontribusi fonon.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Resistivitas Paduan dan Hamburan Pengotor</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas kontribusi ketidakteraturan dan ukuran geometri terhadap resistivitas residual logam serta pemilihan paduan untuk resistor stabil, tanpa menguraikan hamburan fonon secara umum.</p>
  <details>
  <summary><h3>A. Aturan Nordheim untuk paduan biner rho_0 sebanding x(1 - x)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membatasi aturan Nordheim pada resistivitas residual paduan biner acak dan menunjukkan bahwa hamburan maksimum terjadi pada komposisi menengah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung rho_0 dari fraksi atom dan koefisien Nordheim serta menentukan komposisi yang memaksimalkan kontribusi tersebut.</p>
  <h4>Poin bahasan</h4><p>Untuk paduan biner acak dalam pendekatan Nordheim, resistivitas residual dinyatakan rho_0 = C x(1 - x), dengan C bergantung pada pasangan unsur dan kondisi bahan. Fungsi x(1 - x) maksimum pada x = 0,5, tetapi penyimpangan dari perilaku ideal dapat muncul akibat pengurutan atom atau perubahan struktur elektronik (Kittel, 2005, Ch. 5).</p>
  <h4>Definisi &amp; notasi</h4><p>rho_0 adalah resistivitas residual dalam Ω·m; x adalah fraksi atom salah satu unsur, tanpa satuan, dengan 0 ≤ x ≤ 1; C adalah koefisien Nordheim dalam Ω·m.</p>
  <h4>Rumus &amp; prosedur</h4><p>rho_0 = C x(1 - x). Langkah 1: masukkan x = 0,30 dan C = 1,00 × 10^-6 Ω·m. Langkah 2: hitung rho_0 = (1,00 × 10^-6)(0,30)(0,70) = 2,10 × 10^-7 Ω·m.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk paduan dengan C = 1,00 × 10^-6 Ω·m dan x = 0,30, rho_0 = 2,10 × 10^-7 Ω·m atau 21,0 μΩ·cm. Latihan: hitung rho_0 untuk x = 0,50 dengan C yang sama (Jawaban: 2,50 × 10^-7 Ω·m atau 25,0 μΩ·cm).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan tidak membahas resistivitas semikonduktor yang menjadi cakupan cabang Semikonduktor.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menjadi dasar komposisi paduan bagi pembahasan cacat pada 6B dan efek ukuran pada 6C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap rho_0 berbanding lurus dengan x saja mengabaikan faktor (1 - x) dan keliru memprediksi nilai pada paduan kaya unsur kedua.</p>
  </details>
  <details>
  <summary><h3>B. Pengaruh cacat titik, dislokasi, dan batas butir terhadap rho_0</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan kontribusi hamburan residual dari cacat kristal dan penggunaan pendekatan penjumlahan kontribusi untuk memperkirakan resistivitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menjumlahkan kontribusi resistivitas residual yang diberikan untuk cacat titik, dislokasi, dan batas butir.</p>
  <h4>Poin bahasan</h4><p>Dalam pendekatan Matthiessen, kontribusi hamburan yang relatif independen dapat diperkirakan dengan menjumlahkan resistivitas residualnya. Cacat titik, dislokasi, dan batas butir mengganggu keteraturan kisi, tetapi besarnya kontribusi bergantung pada konsentrasi cacat serta kondisi mikrostruktur (Ashcroft &amp; Mermin, 1976, Ch. 25).</p>
  <h4>Definisi &amp; notasi</h4><p>rho_0 adalah resistivitas residual dalam Ω·m; rho_titik, rho_dis lokasi, dan rho_batas adalah kontribusi masing-masing cacat dalam Ω·m; dislokasi adalah cacat garis dalam kristal dan batas butir adalah antarmuka antarbutir.</p>
  <h4>Rumus &amp; prosedur</h4><p>rho_0 ≈ rho_titik + rho_dis lokasi + rho_batas. Langkah 1: ubah semua kontribusi ke satuan yang sama, misalnya μΩ·cm. Langkah 2: jumlahkan kontribusi untuk memperoleh perkiraan rho_0.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika rho_titik = 0,80 μΩ·cm, rho_dis lokasi = 1,20 μΩ·cm, dan rho_batas = 0,50 μΩ·cm, maka rho_0 ≈ 2,50 μΩ·cm atau 2,50 × 10^-8 Ω·m. Latihan: jika anil mengurangi kontribusi dislokasi menjadi 0,40 μΩ·cm sementara dua kontribusi lain tetap, tentukan rho_0 (Jawaban: 1,70 μΩ·cm atau 1,70 × 10^-8 Ω·m).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan tidak membahas resistivitas semikonduktor yang menjadi cakupan cabang Semikonduktor.</p>
  <h4>Keterkaitan</h4><p>Subbab ini melanjutkan dasar komposisi paduan pada 6A dan menyiapkan perbandingan dengan hamburan permukaan pada 6C.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan kontribusi dalam satuan yang berbeda, misalnya μΩ·cm dan Ω·m, tanpa konversi menghasilkan nilai rho_0 yang salah.</p>
  </details>
  <details>
  <summary><h3>C. Efek ukuran permukaan (Fuchs-Sondheimer) pada kawat dan film tipis</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memperkenalkan koreksi resistivitas akibat hamburan elektron di permukaan ketika ukuran kawat atau ketebalan film mendekati lintasan bebas rata-rata elektron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memakai koreksi orde pertama Fuchs-Sondheimer untuk mengestimasi perubahan resistivitas film yang lebih tebal daripada lintasan bebas rata-rata.</p>
  <h4>Poin bahasan</h4><p>Pada film tipis, hamburan elektron di permukaan menambah resistivitas terukur ketika ketebalan film sebanding dengan lintasan bebas rata-rata. Bentuk orde pertama yang digunakan di sini berlaku untuk film dengan ketebalan jauh lebih besar daripada lintasan bebas rata-rata dan mengasumsikan permukaan difus saat parameter specularitas p = 0 (Simon, 2013, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>rho_film adalah resistivitas film dalam Ω·m; rho_bulk adalah resistivitas bulk dalam Ω·m; lambda adalah lintasan bebas rata-rata elektron dalam m; t adalah ketebalan film dalam m; p adalah parameter specularitas tanpa satuan, dengan p = 0 untuk hamburan difus.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk t jauh lebih besar daripada lambda, (rho_film - rho_bulk)/rho_bulk ≈ 3 lambda(1 - p)/(8t). Langkah 1: hitung rasio koreksi dengan memasukkan lambda, p, dan t dalam satuan meter. Langkah 2: kalikan rho_bulk dengan satu ditambah rasio koreksi untuk memperoleh rho_film.</p>
  <h4>Contoh &amp; latihan</h4><p>Film dengan rho_bulk = 10,0 μΩ·cm, lambda = 40 nm, t = 600 nm, dan p = 0 memberi koreksi relatif 3(40)/(8 × 600) = 0,025; maka rho_film ≈ 10,0(1 + 0,025) = 10,25 μΩ·cm. Latihan: untuk t = 300 nm dengan parameter lain tetap, hitung rho_film menggunakan pendekatan yang sama (Jawaban: koreksi relatif 0,050 dan rho_film ≈ 10,50 μΩ·cm).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan tidak membahas resistivitas semikonduktor yang menjadi cakupan cabang Semikonduktor.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengembangkan pembahasan hamburan cacat pada 6B dan mengantar pada pemilihan bahan paduan stabil di 6D.</p>
  <h4>Kesalahan umum</h4><p>Memakai pendekatan orde pertama saat t sebanding dengan atau lebih kecil daripada lambda tanpa menyatakan bahwa pendekatan tersebut tidak lagi memadai.</p>
  </details>
  <details>
  <summary><h3>D. Mengapa paduan seperti nichrome dan manganin punya TCR hampir nol</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan bahwa hamburan oleh komposisi paduan dapat mendominasi kontribusi fonon sehingga perubahan relatif resistivitas terhadap suhu menjadi kecil pada rentang operasi tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung perubahan resistansi dari TCR yang diketahui dan mengaitkan nilainya dengan kestabilan termal paduan.</p>
  <h4>Poin bahasan</h4><p>Dalam paduan resistansi, resistivitas residual yang besar akibat ketidakteraturan atom dapat membuat perubahan relatif akibat suhu lebih kecil daripada pada logam murni. Nichrome dan manganin dipakai untuk resistansi stabil, tetapi TCR aktualnya bergantung pada komposisi, perlakuan, dan rentang suhu, sehingga nilai untuk rancangan harus diambil dari spesifikasi bahan (Kittel, 2005, Ch. 5).</p>
  <h4>Definisi &amp; notasi</h4><p>TCR atau alpha adalah koefisien suhu resistansi dalam K^-1; R(T) adalah resistansi pada suhu T dalam Ω; R(T0) adalah resistansi acuan pada T0 dalam Ω; ΔT = T - T0 dalam K.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk rentang suhu kecil, R(T) ≈ R(T0)[1 + alpha ΔT]. Langkah 1: hitung ΔT = T - T0. Langkah 2: masukkan ΔT, alpha, dan R(T0) untuk memperoleh R(T).</p>
  <h4>Contoh &amp; latihan</h4><p>Manganin dengan resistansi 100,00 Ω pada 20 °C dan TCR 15 × 10^-6 K^-1 memiliki resistansi perkiraan pada 70 °C sebesar 100,00[1 + (15 × 10^-6)(50)] = 100,075 Ω. Latihan: hitung perubahan resistansi 100,00 Ω untuk kenaikan suhu 20 K dengan TCR yang sama (Jawaban: kenaikan 0,030 Ω, sehingga resistansi menjadi 100,030 Ω).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan tidak membahas resistivitas semikonduktor yang menjadi cakupan cabang Semikonduktor.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menerapkan gagasan resistivitas residual dari 6A dan menjadi dasar pemilihan resistor presisi pada 6E.</p>
  <h4>Kesalahan umum</h4><p>Menganggap TCR hampir nol berarti resistivitas tidak berubah pada semua suhu mengabaikan batas rentang suhu tempat pendekatan linear dan spesifikasi bahan berlaku.</p>
  </details>
  <details>
  <summary><h3>E. Penggunaan praktis paduan resistansi stabil untuk resistor presisi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menghubungkan TCR, daya disipasi, dan perubahan resistansi untuk menentukan kelayakan paduan resistansi stabil dalam rangkaian pengukuran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung tegangan, daya, dan pergeseran resistansi termal resistor presisi dari nilai resistansi, arus, serta TCR yang diberikan.</p>
  <h4>Poin bahasan</h4><p>Paduan stabil seperti manganin atau nichrome dapat dipilih untuk resistor presisi ketika resistansi yang relatif tetap terhadap suhu lebih penting daripada resistivitas rendah. Perancangan tetap harus memperhitungkan pemanasan Joule, toleransi nilai, koefisien suhu, dan kondisi pemasangan agar perubahan suhu resistor tidak melampaui anggaran kesalahan (Simon, 2013, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>R adalah resistansi dalam Ω; I adalah arus dalam A; V adalah tegangan dalam V; P adalah daya dalam W; alpha adalah TCR dalam K^-1; ΔR adalah perubahan resistansi dalam Ω; ΔT adalah perubahan suhu dalam K.</p>
  <h4>Rumus &amp; prosedur</h4><p>V = IR, P = I^2R, dan ΔR ≈ R alpha ΔT. Langkah 1: gunakan V = IR dan P = I^2R untuk menentukan tegangan serta daya pada kondisi operasi. Langkah 2: hitung perubahan resistansi dengan ΔR ≈ R alpha ΔT untuk menilai pergeseran termal.</p>
  <h4>Contoh &amp; latihan</h4><p>Resistor manganin 100 Ω dengan TCR 15 × 10^-6 K^-1 dialiri arus 1,00 mA: V = (1,00 × 10^-3)(100) = 0,100 V dan P = (1,00 × 10^-3)^2(100) = 1,00 × 10^-4 W atau 0,100 mW. Jika suhu resistor naik 2,0 K, ΔR ≈ 100(15 × 10^-6)(2,0) = 0,0030 Ω; latihan: hitung perubahan resistansi untuk kenaikan suhu 5,0 K (Jawaban: 0,0075 Ω).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan tidak membahas resistivitas semikonduktor yang menjadi cakupan cabang Semikonduktor.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menggunakan konsep TCR pada 6D dan menutup rangkaian materi Bab 6 dengan penerapan resistor presisi.</p>
  <h4>Kesalahan umum</h4><p>Menghitung pergeseran termal tanpa memperhitungkan pemanasan Joule dapat meremehkan perubahan suhu aktual resistor saat beroperasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Efek Kondo pada Logam dengan Pengotor Magnetik</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas kontribusi pengotor magnetik terhadap resistivitas logam konduksi pada suhu rendah melalui hamburan Kondo, tanpa mengulas teori lengkap keadaan dasar banyak-badan.</p>
  <details>
  <summary><h3>A. Munculnya minimum resistivitas anomali pada suhu sangat rendah</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan minimum resistivitas sebagai hasil persaingan antara kontribusi fonon yang menurun saat suhu turun dan kontribusi Kondo yang meningkat pada rentang suhu di atas T_K.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung suhu minimum dari model resistivitas yang menggabungkan suku fonon T⁵ dan suku logaritmik Kondo.</p>
  <h4>Poin bahasan</h4><p>Dalam model sederhana, resistivitas ditulis sebagai jumlah resistivitas dasar, suku fonon aT⁵, dan suku Kondo c ln(T₀/T), dengan a dan c positif. Meminimumkan model tersebut menghasilkan suhu minimum T_m=(c/5a)^(1/5), selama suhu itu berada dalam rentang keberlakuan model (Kittel, 2005, Ch. 5).</p>
  <h4>Definisi &amp; notasi</h4><p>ρ ialah resistivitas dalam Ω m; T dan T₀ ialah suhu dalam K; a ialah koefisien fonon dalam Ω m K⁻⁵; c ialah amplitudo Kondo dalam Ω m; T_m ialah suhu minimum dalam K.</p>
  <h4>Rumus &amp; prosedur</h4><p>ρ(T)=ρ₀+aT⁵+c ln(T₀/T); T_m=(c/5a)^(1/5). Langkah 1: turunkan terhadap T, sehingga dρ/dT=5aT⁴−c/T. Langkah 2: setarakan turunan dengan nol dan susun ulang untuk memperoleh T_m.</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil a=1,0×10⁻¹⁰ Ω m K⁻⁵ dan c=2,0×10⁻¹² Ω m; T_m=(2,0×10⁻¹²/(5×1,0×10⁻¹⁰))^(1/5)=0,525 K. Latihan: jika a=3,2×10⁻¹⁰ Ω m K⁻⁵ dengan c tetap, hitung T_m (Jawaban: 0,416 K).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada minimum resistivitas logam akibat persaingan suku fonon dan Kondo, bukan resistivitas semikonduktor yang menjadi cakupan cabang Semikonduktor.</p>
  <h4>Keterkaitan</h4><p>Subbab ini membuka urutan mekanisme suhu rendah dan menjadi dasar kuantitatif bagi uraian kenaikan logaritmik pada 7B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap minimum resistivitas sebagai titik transisi fase, padahal dalam model ini minimum muncul dari persaingan dua kontribusi resistivitas.</p>
  </details>
  <details>
  <summary><h3>B. Kenaikan logaritmik ρ(T) ~ −ln T akibat pengotor besi atau mangan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memusatkan perhatian pada kenaikan resistivitas berbentuk logaritmik yang dapat muncul saat suhu turun dalam logam dengan pengotor magnetik encer, termasuk besi atau mangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung perubahan resistivitas dari bentuk logaritmik untuk suhu awal dan akhir yang ditentukan.</p>
  <h4>Poin bahasan</h4><p>Pada rentang suhu di atas skala Kondo dan cukup rendah sehingga hamburan fonon tidak mendominasi, kontribusi Kondo orde perturbatif dapat memiliki bentuk Δρ_K=c ln(T₀/T). Bentuk ini meningkat saat T menurun, tetapi tidak boleh diekstrapolasi begitu saja melewati T_K karena pendekatan perturbatif kehilangan keberlakuannya (Ashcroft &amp; Mermin, 1976, Ch. 25).</p>
  <h4>Definisi &amp; notasi</h4><p>Δρ_K ialah kontribusi resistivitas Kondo dalam Ω m; c ialah koefisien positif dalam Ω m; T dan T₀ ialah suhu dalam K; ln ialah logaritma natural; T_K ialah suhu Kondo dalam K.</p>
  <h4>Rumus &amp; prosedur</h4><p>Δρ_K(T)=c ln(T₀/T). Langkah 1: masukkan T₀ dan T dalam satuan yang sama agar perbandingannya tak berdimensi. Langkah 2: hitung logaritma natural rasio itu lalu kalikan hasilnya dengan c.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk c=1,20×10⁻⁹ Ω m, T₀=100 K, dan T=10 K, Δρ_K=1,20×10⁻⁹ ln(10)=2,763×10⁻⁹ Ω m. Latihan: hitung Δρ_K pada T=20 K dengan c dan T₀ yang sama (Jawaban: 1,931×10⁻⁹ Ω m).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas bentuk logaritmik pada rentang suhu tempat pendekatan perturbatif berlaku, bukan resistivitas semikonduktor yang menjadi cakupan cabang Semikonduktor.</p>
  <h4>Keterkaitan</h4><p>Subbab 7B menjelaskan bentuk suhu dari efek yang muncul pada 7A dan mengantar pembahasan mekanisme hamburan spin-flip pada 7C.</p>
  <h4>Kesalahan umum</h4><p>Memakai ln(T₀/T) untuk menyimpulkan divergensi fisik saat T menuju nol tanpa memperhitungkan bahwa pendekatan perturbatif gagal dekat dan di bawah T_K.</p>
  </details>
  <details>
  <summary><h3>C. Hamburan spin-flip elektron konduksi oleh momen magnet lokal</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan pertukaran spin antara elektron konduksi dan momen magnet lokal sebagai mekanisme hamburan yang mendasari kontribusi Kondo.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung kontribusi resistivitas dari waktu relaksasi hamburan spin-flip menggunakan bentuk Drude.</p>
  <h4>Poin bahasan</h4><p>Interaksi pertukaran antara spin elektron konduksi dan momen lokal dapat mengubah orientasi spin elektron melalui proses spin-flip serta memindahkan momentum sehingga menambah resistivitas. Dalam pendekatan Drude, kontribusi tersebut dapat ditulis sebagai ρ_sf=m/(ne²τ_sf), dengan τ_sf waktu relaksasi efektif akibat hamburan spin-flip (Kittel, 2005, Ch. 5).</p>
  <h4>Definisi &amp; notasi</h4><p>ρ_sf ialah resistivitas akibat hamburan spin-flip dalam Ω m; m ialah massa efektif elektron dalam kg; n ialah kerapatan elektron dalam m⁻³; e ialah muatan elementer dalam C; τ_sf ialah waktu relaksasi dalam s.</p>
  <h4>Rumus &amp; prosedur</h4><p>ρ_sf=m/(ne²τ_sf). Langkah 1: hitung penyebut ne²τ_sf dengan n dalam m⁻³ dan τ_sf dalam s. Langkah 2: bagi m dalam kg dengan penyebut tersebut untuk memperoleh ρ_sf dalam Ω m.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan m=9,109×10⁻³¹ kg, n=8,00×10²⁸ m⁻³, e=1,602×10⁻¹⁹ C, dan τ_sf=1,00×10⁻¹³ s, diperoleh ρ_sf=4,44×10⁻⁹ Ω m. Latihan: jika τ_sf menjadi 2,00×10⁻¹³ s sementara besaran lain tetap, hitung ρ_sf (Jawaban: 2,22×10⁻⁹ Ω m).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas hamburan spin-flip pada logam konduksi dan tidak mengulas resistivitas semikonduktor yang menjadi cakupan cabang Semikonduktor.</p>
  <h4>Keterkaitan</h4><p>Subbab 7C memberi mekanisme mikroskopik bagi kenaikan resistivitas di 7B dan mempersiapkan makna skala energi pada 7D.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan setiap tumbukan spin-flip dengan hamburan momentum yang sama besar, padahal perubahan momentum dan waktu relaksasinya bergantung pada proses hamburan.</p>
  </details>
  <details>
  <summary><h3>D. Definisi suhu Kondo T_K sebagai batas pembentukan singlet</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mendefinisikan T_K sebagai skala energi tempat kopling antara elektron konduksi dan momen lokal menjadi kuat serta pembentukan keadaan singlet mulai relevan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengubah suhu Kondo menjadi skala energi k_B T_K dan memperkirakan T_K dalam model kopling lemah yang dinyatakan secara eksplisit.</p>
  <h4>Poin bahasan</h4><p>Energi termal pada skala Kondo dinyatakan sebagai E_K=k_B T_K, dan pada suhu sekitar T_K pendekatan hamburan perturbatif lemah tidak lagi memadai. Dalam model satu kanal kopling lemah dengan konvensi T_K≈(D/k_B) exp[−1/(2Jρ_F)], D ialah batas energi dan ρ_F ialah kerapatan keadaan per energi pada tingkat Fermi untuk konvensi model tersebut; T_K menandai crossover, bukan batas fase tajam (Simon, 2013, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>T_K ialah suhu Kondo dalam K; E_K ialah skala energi dalam J; k_B=1,380649×10⁻²³ J K⁻¹; D ialah batas energi dalam J; J ialah konstanta kopling pertukaran dalam J; ρ_F ialah kerapatan keadaan dalam J⁻¹ sehingga Jρ_F tak berdimensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>E_K=k_B T_K; T_K≈(D/k_B) exp[−1/(2Jρ_F)]. Langkah 1: hitung besaran tak berdimensi Jρ_F lalu evaluasi eksponennya. Langkah 2: kalikan exp[−1/(2Jρ_F)] dengan D/k_B untuk memperoleh T_K dalam K, kemudian gunakan E_K=k_B T_K bila skala energi diperlukan.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk D/k_B=1000 K dan Jρ_F=0,100, T_K≈1000 exp(−5)=6,738 K; skala energinya E_K≈1,380649×10⁻²³×6,738=9,305×10⁻²³ J. Latihan: jika D/k_B=500 K dan Jρ_F=0,100, hitung T_K (Jawaban: 3,369 K).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini memperkenalkan skala crossover Kondo pada logam, bukan teori lengkap keadaan dasar banyak-badan atau resistivitas semikonduktor yang menjadi cakupan cabang Semikonduktor.</p>
  <h4>Keterkaitan</h4><p>Subbab 7D memberi batas suhu untuk menafsirkan hukum logaritmik 7B dan membedakan perilaku logam murni dari logam berkadar pengotor pada 7E.</p>
  <h4>Kesalahan umum</h4><p>Mengartikan T_K sebagai suhu transisi fase yang selalu tajam, padahal pada model Kondo ia merupakan skala crossover yang bergantung pada konvensi dan parameter model.</p>
  </details>
  <details>
  <summary><h3>E. Perbedaan perilaku logam non-magnetik murni versus berkadar ppm magnetik</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membandingkan kontribusi suhu rendah pada logam non-magnetik murni dengan kontribusi tambahan dari sejumlah kecil pengotor magnetik berkadar bagian per sejuta.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung kontribusi resistivitas tambahan dari konsentrasi pengotor yang dinyatakan dalam ppm menggunakan koefisien per ppm yang diberikan.</p>
  <h4>Poin bahasan</h4><p>Logam non-magnetik murni tidak memiliki kontribusi Kondo dari momen magnet lokal, sedangkan pengotor magnetik yang sangat encer dapat menambahkan hamburan dan ketergantungan suhu yang khas. Pada model encer dengan interaksi antarpengotor yang diabaikan, kontribusi tambahan dapat diperkirakan sebanding dengan konsentrasi ppm, tetapi koefisiennya bergantung pada bahan dan kondisi pengukuran (Ashcroft &amp; Mermin, 1976, Ch. 25).</p>
  <h4>Definisi &amp; notasi</h4><p>x ialah konsentrasi pengotor dalam ppm, dengan 1 ppm=10⁻⁶ sebagai fraksi; α ialah koefisien kontribusi resistivitas dalam Ω m per ppm; Δρ_imp ialah resistivitas tambahan dalam Ω m; ρ_host ialah resistivitas host dalam Ω m.</p>
  <h4>Rumus &amp; prosedur</h4><p>Δρ_imp=αx; ρ_total=ρ_host+Δρ_imp. Langkah 1: kalikan konsentrasi ppm dengan koefisien α dalam Ω m per ppm. Langkah 2: tambahkan Δρ_imp pada ρ_host untuk memperoleh resistivitas total pada suhu yang dimaksud.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika x=5 ppm, α=4,00×10⁻¹⁰ Ω m per ppm, dan ρ_host=1,00×10⁻⁸ Ω m pada suhu acuan, maka Δρ_imp=2,00×10⁻⁹ Ω m dan ρ_total=1,20×10⁻⁸ Ω m. Latihan: hitung Δρ_imp untuk x=8 ppm dengan α yang sama (Jawaban: 3,20×10⁻⁹ Ω m).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membandingkan logam dengan dan tanpa pengotor magnetik encer, bukan resistivitas semikonduktor yang menjadi cakupan cabang Semikonduktor.</p>
  <h4>Keterkaitan</h4><p>Subbab 7E menerapkan mekanisme 7C dan skala 7D pada perbandingan konsentrasi pengotor, sekaligus merangkum implikasi pengamatan yang diperkenalkan pada 7A.</p>
  <h4>Kesalahan umum</h4><p>Menganggap koefisien resistivitas per ppm universal untuk semua logam, padahal nilainya bergantung pada host, jenis pengotor, dan kondisi pengukuran.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Hamburan Elektron-Elektron dan Cairan Fermi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membatasi pembahasan pada hamburan elektron-elektron dalam logam dan cairan Fermi, dengan fokus pada ruang fasa, hukum T kuadrat, relaksasi momentum, proses Umklapp, dan hubungan Kadowaki-Woods.</p>
  <details>
  <summary><h3>A. Pembatasan ruang fasa oleh prinsip larangan Pauli di sekitar E_F</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada mengapa hanya elektron dalam rentang energi sekitar k_B T dari energi Fermi yang dapat berpartisipasi efektif dalam hamburan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung skala relatif elektron aktif di sekitar permukaan Fermi pada suhu tertentu menggunakan k_B T/E_F.</p>
  <h4>Poin bahasan</h4><p>Pada T rendah, keadaan elektron yang terisi jauh di bawah E_F tidak dapat menjadi keadaan akhir karena prinsip larangan Pauli, sedangkan keadaan akhir yang tersedia terutama berada dalam rentang energi sekitar k_B T dari E_F. Fraksi elektron yang efektif aktif berorde k_B T/E_F, sehingga ruang fasa untuk tumbukan dua partikel menyusut kuat ketika T mendekati nol (Ashcroft &amp; Mermin, 1976, Ch. 25).</p>
  <h4>Definisi &amp; notasi</h4><p>E_F adalah energi Fermi dalam joule (J), k_B adalah konstanta Boltzmann dalam joule per kelvin (J K−1), T adalah suhu termodinamik dalam kelvin (K), dan k_B T/E_F adalah fraksi tak berdimensi yang memperkirakan proporsi elektron dekat permukaan Fermi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Fraksi energi termal: f = k_B T/E_F. Langkah 1: hitung energi termal k_B T; langkah 2: bagi hasilnya dengan E_F untuk memperoleh f.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk E_F = 5,00 eV dan T = 100 K, gunakan k_B = 8,61733 × 10−5 eV K−1: k_B T = 0,00861733 eV dan f = 0,00861733/5,00 = 0,00172347 atau 0,172%. Jawaban: fraksi elektron dalam skala energi termal sekitar 0,172%. Latihan: hitung f pada 50 K untuk E_F yang sama. Jawaban: 0,0862%.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada logam dengan permukaan Fermi dan tidak membahas resistivitas semikonduktor yang menjadi cakupan cabang Semikonduktor.</p>
  <h4>Keterkaitan</h4><p>Sebagai 8A, subbab ini menyediakan dasar ruang fasa bagi penurunan laju hamburan pada 8B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua elektron konduksi dapat mengalami hamburan tanpa memperhitungkan keadaan akhir yang sudah terisi melanggar pembatasan Pauli.</p>
  </details>
  <details>
  <summary><h3>B. Penurunan ketergantungan laju hamburan sebanding T^2</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada asal dua faktor energi termal yang menghasilkan laju hamburan elektron-elektron berorde T kuadrat dalam rezim cairan Fermi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menggunakan penskalaan laju hamburan T kuadrat untuk memperkirakan perubahan laju ketika suhu berubah.</p>
  <h4>Poin bahasan</h4><p>Dalam cairan Fermi, pembatasan Pauli membatasi energi awal dan akhir partikel yang terlibat pada skala k_B T, sehingga integral ruang fasa untuk tumbukan dua partikel menghasilkan faktor suhu kuadrat. Dengan mengabaikan faktor numerik dan rincian interaksi, skala laju hamburan dapat ditulis 1/τ ∼ (k_B T)^2/(ℏ E_F), dengan τ waktu relaksasi (Kittel, 2005, Ch. 5).</p>
  <h4>Definisi &amp; notasi</h4><p>τ adalah waktu relaksasi dalam sekon (s), ℏ adalah konstanta Planck tereduksi dalam joule sekon (J s), k_B adalah konstanta Boltzmann dalam J K−1, T adalah suhu dalam K, dan E_F adalah energi Fermi dalam J.</p>
  <h4>Rumus &amp; prosedur</h4><p>Skala laju: 1/τ ∼ (k_B T)^2/(ℏ E_F). Langkah 1: hitung (k_B T)^2; langkah 2: bagi dengan ℏ E_F untuk memperoleh skala laju dalam s−1.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan E_F = 5,00 eV, T = 100 K, k_B = 8,61733 × 10−5 eV K−1, dan ℏ = 6,58212 × 10−16 eV s, diperoleh (k_B T)^2 = 7,4258 × 10−5 eV² dan ℏ E_F = 3,29106 × 10−15 eV² s; lajunya 2,257 × 10^10 s−1. Jawaban: skala 1/τ sekitar 2,26 × 10^10 s−1, tanpa faktor numerik khusus interaksi. Latihan: berapa perbandingan laju pada 200 K terhadap 100 K jika rezim T kuadrat tetap berlaku? Jawaban: 4.</p>
  <h4>Batas Cakupan</h4><p>Penskalaan ini berlaku pada rezim suhu rendah cairan Fermi dan tidak membahas resistivitas semikonduktor yang menjadi cakupan cabang Semikonduktor.</p>
  <h4>Keterkaitan</h4><p>Subbab 8B menerapkan batas ruang fasa dari 8A dan menyiapkan pembahasan relaksasi momentum pada 8C.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan laju hamburan berbanding T, bukan T kuadrat, mengabaikan dua pembatasan energi termal dalam ruang fasa tumbukan.</p>
  </details>
  <details>
  <summary><h3>C. Mengapa hamburan Normal e-e tidak menghasilkan resistivitas</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada konservasi momentum total dalam tumbukan Normal dan perbedaannya dari relaksasi arus listrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membedakan laju tumbukan elektron-elektron dari laju relaksasi momentum total yang menentukan resistivitas.</p>
  <h4>Poin bahasan</h4><p>Dalam tumbukan Normal, momentum kristal total elektron sebelum dan sesudah tumbukan sama, sehingga tumbukan internal itu sendiri tidak menghilangkan momentum total arus dalam model elektron tunggal yang translasi-invarian. Karena itu, laju tumbukan e-e yang tidak nol tidak otomatis memberi resistivitas DC; relaksasi memerlukan mekanisme yang membuang momentum, seperti Umklapp atau hamburan oleh ketakteraturan (Ashcroft &amp; Mermin, 1976, Ch. 25).</p>
  <h4>Definisi &amp; notasi</h4><p>k_i adalah vektor gelombang elektron ke-i dalam m−1, ℏk_i adalah momentum dalam kg m s−1, dan resistivitas ρ adalah besaran dalam ohm meter (Ω m); tumbukan Normal memiliki jumlah vektor gelombang masuk sama dengan jumlah vektor gelombang keluar tanpa vektor kisi timbal balik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Konservasi pada tumbukan Normal: ℏk_1 + ℏk_2 = ℏk_3 + ℏk_4, sehingga ΔP = 0. Langkah 1: jumlahkan momentum dua elektron masuk; langkah 2: samakan dengan jumlah momentum dua elektron keluar dan simpulkan bahwa tumbukan itu tidak merelaksasi momentum total.</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil k_1 = 1,0 × 10^10 m−1, k_2 = −0,4 × 10^10 m−1, k_3 = 0,2 × 10^10 m−1, dan k_4 = 0,4 × 10^10 m−1 pada satu dimensi. Kedua jumlah bernilai 0,6 × 10^10 m−1, sehingga ΔP = 0 dan tumbukan Normal tersebut tidak memberi relaksasi momentum total. Jawaban: perubahan momentum total nol. Latihan: jika k_3 = 0,1 × 10^10 m−1, tentukan k_4 agar momentum tetap terkonservasi. Jawaban: 0,5 × 10^10 m−1.</p>
  <h4>Batas Cakupan</h4><p>Kesimpulan dibatasi pada tumbukan Normal dalam model tanpa mekanisme pembuang momentum lain dan tidak membahas resistivitas semikonduktor yang menjadi cakupan cabang Semikonduktor.</p>
  <h4>Keterkaitan</h4><p>Subbab 8C menggunakan laju dari 8B untuk membedakan tumbukan dari relaksasi momentum dan mengantar proses Umklapp pada 8D.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan setiap tumbukan elektron-elektron dengan resistivitas mengabaikan konservasi momentum total pada proses Normal.</p>
  </details>
  <details>
  <summary><h3>D. Peran proses Umklapp e-e pada logam transisi dan fermion berat</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada bagaimana vektor kisi timbal balik memungkinkan tumbukan elektron-elektron mentransfer momentum kristal ke kisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengenali syarat vektor gelombang untuk proses Umklapp dan menghitung besar vektor kisi timbal balik dalam kisi kubik sederhana.</p>
  <h4>Poin bahasan</h4><p>Pada proses Umklapp, jumlah vektor gelombang elektron berubah sebesar vektor kisi timbal balik G, sehingga elektron dapat kehilangan momentum kristal bersih kepada kisi. Proses ini dapat memberi kanal relaksasi momentum untuk resistivitas T kuadrat pada logam berkorelasi, termasuk sejumlah logam transisi dan fermion berat, bila geometri permukaan Fermi mengizinkan proses tersebut (Kittel, 2005, Ch. 5).</p>
  <h4>Definisi &amp; notasi</h4><p>k_i adalah vektor gelombang dalam m−1, G adalah vektor kisi timbal balik dalam m−1, a adalah konstanta kisi dalam meter (m), dan ℏG adalah skala momentum yang ditransfer kepada kisi dalam kg m s−1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat Umklapp: k_1 + k_2 − k_3 − k_4 = G, dengan G ≠ 0. Untuk kisi kubik sederhana, |G_min| = 2π/a. Langkah 1: hitung 2π/a; langkah 2: kalikan dengan ℏ jika skala momentum transfer diperlukan.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk kisi kubik sederhana dengan a = 0,400 nm = 4,00 × 10−10 m, |G_min| = 2π/(4,00 × 10−10 m) = 1,571 × 10^10 m−1. Dengan ℏ = 1,05457 × 10−34 J s, diperoleh ℏ|G_min| = 1,657 × 10−24 kg m s−1. Jawaban: besar vektor kisi timbal balik minimum 1,571 × 10^10 m−1 dan skala momentumnya 1,657 × 10−24 kg m s−1. Latihan: hitung |G_min| untuk a = 0,500 nm. Jawaban: 1,257 × 10^10 m−1.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan mencakup syarat kinematik Umklapp pada logam dan tidak membahas resistivitas semikonduktor yang menjadi cakupan cabang Semikonduktor.</p>
  <h4>Keterkaitan</h4><p>Subbab 8D melengkapi kontras dengan proses Normal pada 8C dan menyiapkan interpretasi koefisien T kuadrat pada 8E.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua tumbukan yang memenuhi konservasi energi pasti merupakan Umklapp mengabaikan syarat tambahan perubahan momentum sebesar G ≠ 0.</p>
  </details>
  <details>
  <summary><h3>E. Rasio Kadowaki-Woods antara koefisien A(T^2) dan gamma(panas jenis)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada perbandingan koefisien resistivitas kuadrat suhu dengan kuadrat koefisien panas jenis elektronik sebagai indikator empiris korelasi elektron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung rasio Kadowaki-Woods dari A dan gamma dengan satuan konvensional yang dinyatakan secara eksplisit.</p>
  <h4>Poin bahasan</h4><p>Jika ρ(T) = ρ_0 + A T², maka A adalah koefisien resistivitas dengan satuan Ω m K−2, sedangkan gamma adalah koefisien panas jenis molar elektronik dengan satuan J mol−1 K−2. Rasio A/gamma² sering dibandingkan dengan skala empiris sekitar 10−5 mikroohm cm (mol K/mJ)² pada kelas material tertentu, tetapi nilainya tidak universal dan bergantung antara lain pada degenerasi dan struktur pita (Kittel, 2005, Ch. 5).</p>
  <h4>Definisi &amp; notasi</h4><p>ρ adalah resistivitas dalam Ω m, ρ_0 adalah resistivitas residual dalam Ω m, A adalah koefisien T² dalam Ω m K−2, gamma adalah koefisien panas jenis molar dalam J mol−1 K−2, dan rasio Kadowaki-Woods R_KW = A/gamma² memiliki satuan yang bergantung pada pilihan satuan A dan gamma.</p>
  <h4>Rumus &amp; prosedur</h4><p>ρ(T) = ρ_0 + A T² dan R_KW = A/gamma². Langkah 1: nyatakan A dan gamma dalam satuan konvensional yang sama dengan pembanding, yakni mikroohm cm K−2 dan mJ mol−1 K−2; langkah 2: hitung A dibagi gamma kuadrat.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk A = 0,100 mikroohm cm K−2 dan gamma = 100 mJ mol−1 K−2, R_KW = 0,100/(100²) = 1,00 × 10−5 mikroohm cm (mol K/mJ)². Jawaban: rasio sama dengan skala empiris 1,00 × 10−5 dalam satuan tersebut. Latihan: hitung rasio jika A = 0,040 mikroohm cm K−2 dan gamma = 80 mJ mol−1 K−2. Jawaban: 6,25 × 10−6 mikroohm cm (mol K/mJ)².</p>
  <h4>Batas Cakupan</h4><p>Rasio dipakai sebagai pembanding empiris untuk logam berkorelasi dan tidak membahas resistivitas semikonduktor yang menjadi cakupan cabang Semikonduktor.</p>
  <h4>Keterkaitan</h4><p>Subbab 8E menutup rangkaian 8A sampai 8D dengan menghubungkan koefisien resistivitas T kuadrat terhadap panas jenis elektronik.</p>
  <h4>Kesalahan umum</h4><p>Menghitung A/gamma, bukan A/gamma², menghasilkan rasio yang salah dan tidak sesuai definisi Kadowaki-Woods.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Resistivitas Saturasi dan Batas Ioffe-Regel</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pemodelan dan penafsiran resistivitas yang mendekati atau melampaui skala Ioffe-Regel pada logam, tanpa menganggap batas tersebut sebagai hukum universal.</p>
  <details>
  <summary><h3>A. Penyimpangan sub-linear rho(T) pada suhu sangat tinggi di logam transisi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memodelkan pembengkokan kurva resistivitas terhadap suhu sebagai gejala saturasi empiris, bukan sebagai hukum mikroskopik universal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung resistivitas dan kemiringan kurva dari model saturasi serta membandingkannya dengan ekstrapolasi linear.</p>
  <h4>Poin bahasan</h4><p>Pada suhu tinggi, model resistivitas linear dapat menyimpang ketika pertambahan resistivitas melambat dan kurva menjadi sub-linear. Bentuk interpolasi yang dipakai di sini bersifat fenomenologis dan tidak menetapkan satu mekanisme mikroskopik untuk semua logam transisi. (Kittel, 2005, Ch. 5)</p>
  <h4>Definisi &amp; notasi</h4><p>rho(T) adalah resistivitas pada suhu T dalam ohm meter; rho0 adalah resistivitas residu dalam ohm meter; A adalah koefisien dalam ohm meter per kelvin; T dan T* adalah suhu dalam kelvin, dengan T* sebagai skala pembengkokan.</p>
  <h4>Rumus &amp; prosedur</h4><p>rho(T) = rho0 + A T/(1 + T/T*). Langkah 1: masukkan rho0, A, T, dan T* dengan satuan konsisten. Langkah 2: hitung suku A T/(1 + T/T*) lalu jumlahkan dengan rho0.</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil rho0 = 10 mikroohm sentimeter, A = 0,8 mikroohm sentimeter per kelvin, T = 1000 K, dan T* = 500 K. Hasilnya rho = 10 + (0,8 × 1000)/(1 + 1000/500) = 276,67 mikroohm sentimeter, lebih kecil daripada ekstrapolasi linear 810 mikroohm sentimeter. Latihan: hitung rho pada 500 K dengan parameter sama. (Jawaban: 210 mikroohm sentimeter)</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada logam transisi dan tidak membahas resistivitas semikonduktor yang menjadi cakupan cabang Semikonduktor.</p>
  <h4>Keterkaitan</h4><p>Subbab 9A menyiapkan pembahasan 9B dengan menunjukkan mengapa ekstrapolasi linear dapat gagal sebelum makna panjang bebas lintasan dibahas.</p>
  <h4>Kesalahan umum</h4><p>Menganggap setiap kurva sub-linear sebagai bukti langsung bahwa panjang bebas lintasan telah sama dengan jarak kisi mengabaikan kemungkinan bentuk kurva yang bergantung pada bahan dan model.</p>
  </details>
  <details>
  <summary><h3>B. Makna fisis batas Ioffe-Regel saat panjang bebas l mendekati jarak kisi a</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menafsirkan kriteria Ioffe-Regel sebagai penanda bahwa gambaran lintasan kuasiklasik kehilangan keterandalan ketika l sebanding dengan a.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung resistivitas Drude saat l = a dari kerapatan pembawa dan membedakan skala perkiraan itu dari batas universal.</p>
  <h4>Poin bahasan</h4><p>Dalam model Drude dengan permukaan Fermi bola, kriteria l mendekati a dapat dinyatakan sebagai kF l mendekati kF a, sehingga nilai resistivitas perkiraan bergantung pada kerapatan pembawa dan jarak kisi. Karena itu, batas Ioffe-Regel adalah tolok ukur rezim transportasi, bukan konstanta resistivitas yang sama untuk semua logam. (Ashcroft &amp; Mermin, 1976, Ch. 25)</p>
  <h4>Definisi &amp; notasi</h4><p>l adalah panjang bebas lintasan dalam meter; a adalah jarak kisi karakteristik dalam meter; kF adalah vektor gelombang Fermi dalam per meter; n adalah kerapatan pembawa dalam per meter kubik; e adalah muatan elementer dalam coulomb; hbar adalah konstanta Planck tereduksi dalam joule sekon; rho adalah resistivitas dalam ohm meter.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk model Drude bola, l = hbar kF/(n e² rho), sehingga pada l = a diperoleh rhoIR = hbar kF/(n e² a), dengan kF = (3 pi² n)^(1/3). Langkah 1: hitung kF dari n. Langkah 2: masukkan kF dan a ke rumus rhoIR dengan satuan SI.</p>
  <h4>Contoh &amp; latihan</h4><p>Gunakan n = 8,0 × 10^28 per meter kubik, a = 0,392 nanometer, hbar = 1,054571817 × 10^-34 joule sekon, dan e = 1,602176634 × 10^-19 coulomb. Diperoleh kF sekitar 1,333 × 10^10 per meter dan rhoIR sekitar 1,75 × 10^-6 ohm meter, yaitu 175 mikroohm sentimeter. Latihan: jika a menjadi 0,400 nanometer dengan n tetap, hitung rhoIR. (Jawaban: sekitar 171 mikroohm sentimeter)</p>
  <h4>Batas Cakupan</h4><p>Estimasi ini memakai model Drude isotropik dengan permukaan Fermi bola dan tidak membahas resistivitas semikonduktor yang menjadi cakupan cabang Semikonduktor.</p>
  <h4>Keterkaitan</h4><p>Subbab 9B menjadi dasar skala pembanding untuk model shunt pada 9C dan contoh bad metals pada 9D.</p>
  <h4>Kesalahan umum</h4><p>Menyebut rhoIR sebagai nilai universal mengabaikan bahwa hasil perhitungan berubah terhadap n, a, struktur pita, dan definisi panjang kisi karakteristik.</p>
  </details>
  <details>
  <summary><h3>C. Model shunt resistor paralel Wiesmann untuk resistivitas saturasi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menerangkan bentuk saturasi empiris melalui penjumlahan konduktivitas kanal Boltzmann dan kanal shunt.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung resistivitas gabungan dari resistivitas Boltzmann dan resistivitas saturasi serta mengenali limit suhu tinggi model.</p>
  <h4>Poin bahasan</h4><p>Model shunt Wiesmann menggabungkan konduktivitas Boltzmann yang berubah terhadap suhu dengan kanal konduktivitas shunt yang tetap. Bentuk paralel ini menghasilkan resistivitas efektif yang mendekati nilai saturasi saat resistivitas Boltzmann terus meningkat. (Simon, 2013, Ch. 2)</p>
  <h4>Definisi &amp; notasi</h4><p>rho adalah resistivitas efektif dalam ohm meter; rhoB adalah resistivitas kanal Boltzmann dalam ohm meter; rhosat adalah resistivitas saturasi kanal shunt dalam ohm meter; sigma = 1/rho adalah konduktivitas dalam siemens per meter.</p>
  <h4>Rumus &amp; prosedur</h4><p>1/rho = 1/rhoB + 1/rhosat, atau rho = rhoB rhosat/(rhoB + rhosat). Langkah 1: ubah kedua resistivitas ke satuan yang sama. Langkah 2: kalikan keduanya dan bagi dengan jumlahnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk rhoB = 200 mikroohm sentimeter dan rhosat = 150 mikroohm sentimeter, rho = (200 × 150)/(200 + 150) = 85,71 mikroohm sentimeter. Latihan: hitung rho jika rhoB = 300 mikroohm sentimeter dan rhosat tetap 150 mikroohm sentimeter. (Jawaban: 100 mikroohm sentimeter)</p>
  <h4>Batas Cakupan</h4><p>Model ini dibahas sebagai representasi fenomenologis resistivitas logam dan tidak membahas resistivitas semikonduktor yang menjadi cakupan cabang Semikonduktor.</p>
  <h4>Keterkaitan</h4><p>Subbab 9C menerapkan skala saturasi dari 9B dan menyediakan kerangka pembanding bagi kasus yang dibahas pada 9D.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan resistivitas rhoB dan rhosat secara langsung keliru karena elemen paralel menjumlahkan konduktivitas, bukan resistivitas.</p>
  </details>
  <details>
  <summary><h3>D. Bad metals (cuprate, ruthenate) yang melampaui batas Ioffe-Regel</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membandingkan resistivitas bad metals dengan skala Ioffe-Regel dan menekankan bahwa pelampauan skala itu menantang tafsir transportasi kuasipartikel sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengonversi satuan resistivitas, menghitung rasio terhadap estimasi Ioffe-Regel, dan menyatakan keterbatasan interpretasinya.</p>
  <h4>Poin bahasan</h4><p>Sebagian cuprate dan ruthenate menunjukkan rentang resistivitas yang ditafsirkan melampaui estimasi Ioffe-Regel berbasis Drude, sehingga istilah bad metal dipakai untuk menandai keterbatasan deskripsi logam kuasipartikel konvensional. Perbandingan kuantitatif harus menyebutkan bahan, arah kristal, suhu, dan asumsi skala Ioffe-Regel yang digunakan. (Ashcroft &amp; Mermin, 1976, Ch. 25)</p>
  <h4>Definisi &amp; notasi</h4><p>rho adalah resistivitas dalam ohm meter atau ohm sentimeter; rhoIR adalah estimasi resistivitas Ioffe-Regel dalam satuan yang sama; R adalah rasio tak berdimensi rho/rhoIR; 1 milimhohm sentimeter = 10^-5 ohm meter.</p>
  <h4>Rumus &amp; prosedur</h4><p>R = rho/rhoIR. Langkah 1: konversikan rho dan rhoIR ke satuan yang sama. Langkah 2: bagi rho dengan rhoIR dan tafsirkan R  lebih besar dari  1 sebagai pelampauan skala perkiraan tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika suatu sampel bad metal memiliki rho = 1,00 milimhohm sentimeter dan estimasi rhoIR = 175 mikroohm sentimeter, maka rho = 1000 mikroohm sentimeter dan R = 1000/175 = 5,71. Artinya, resistivitas terukur sekitar 5,71 kali skala perkiraan, bukan bahwa satu nilai batas universal telah dilanggar. Latihan: hitung R untuk rho = 0,70 milimhohm sentimeter dengan rhoIR sama. (Jawaban: 4,00)</p>
  <h4>Batas Cakupan</h4><p>Contoh dibatasi pada perbandingan resistivitas logam berkorelasi dan tidak membahas resistivitas semikonduktor yang menjadi cakupan cabang Semikonduktor.</p>
  <h4>Keterkaitan</h4><p>Subbab 9D menggunakan skala dari 9B dan 9C, lalu mengantar penilaian keabsahan kuasipartikel pada 9E.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan bahwa semua cuprate atau ruthenate melampaui batas pada setiap suhu dan arah kristal tanpa menyebut kondisi pengukuran merupakan generalisasi yang tidak sahih.</p>
  </details>
  <details>
  <summary><h3>E. Implikasi batas l ≈ a terhadap kevalidan gambaran kuasipartikel</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan bahwa l sebanding dengan a melemahkan asumsi lintasan kuasipartikel yang terdefinisi baik, tetapi tidak sendirinya membuktikan ketiadaan semua eksitasi kuasipartikel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung kF l dari parameter transportasi dan menilai secara terbatas implikasinya bagi gambaran kuasipartikel.</p>
  <h4>Poin bahasan</h4><p>Kriteria kF l mendekati satu menandai rezim ketika ketidakpastian momentum akibat tumbukan menjadi sebanding dengan skala momentum Fermi, sehingga pendekatan kuasipartikel tajam dapat gagal. Namun, l ≈ a adalah indikator kehati-hatian dan bukan bukti tunggal yang cukup untuk menetapkan seluruh sifat eksitasi suatu bahan. (Kittel, 2005, Ch. 5)</p>
  <h4>Definisi &amp; notasi</h4><p>kF adalah vektor gelombang Fermi dalam per meter; l adalah panjang bebas lintasan dalam meter; kF l adalah besaran tak berdimensi; vF adalah kecepatan Fermi dalam meter per sekon; tau adalah waktu relaksasi dalam sekon; a adalah jarak kisi dalam meter.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dalam model transportasi, l = vF tau dan kF l = kF vF tau. Langkah 1: hitung tau = l/vF. Langkah 2: hitung kF l dan bandingkan dengan satu sebagai kriteria diagnostik, bukan vonis universal.</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil l = 0,20 nanometer, a = 0,39 nanometer, vF = 1,0 × 10^6 meter per sekon, dan kF = 1,3 × 10^10 per meter. Diperoleh tau = 2,0 × 10^-16 sekon dan kF l = 2,6; nilai ini menunjukkan l  kurang dari  a, tetapi kF l masih lebih besar dari satu sehingga tidak tepat menyatakan kriteria kF l ≈ 1 telah tercapai. Latihan: hitung kF l jika l = 0,077 nanometer dengan kF sama. (Jawaban: sekitar 1,00)</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada makna kriteria transportasi untuk logam dan tidak membahas resistivitas semikonduktor yang menjadi cakupan cabang Semikonduktor.</p>
  <h4>Keterkaitan</h4><p>Subbab 9E merangkum batas interpretasi skala pada 9B serta implikasinya bagi bad metals yang dibahas pada 9D.</p>
  <h4>Kesalahan umum</h4><p>Mengidentikkan l  kurang dari  a secara otomatis dengan hilangnya semua kuasipartikel mengubah kriteria heuristik transportasi menjadi klaim mikroskopik yang terlalu kuat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Superkonduktivitas di Bawah Suhu Kritis T_c</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas transisi resistivitas pada superkonduktor konvensional dan menjelaskan hubungan antara pasangan Cooper, kopling elektron-fonon, suhu kritis, serta perbedaan perilaku beberapa logam.</p>
  <details>
  <summary><h3>A. Jatuhnya resistivitas secara tiba-tiba menjadi tepat nol di bawah T_c</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada transisi resistivitas listrik superkonduktor saat sampel didinginkan melewati suhu kritisnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung resistivitas dari hambatan dan geometri sampel serta mengidentifikasi perubahan idealnya menjadi nol di bawah T_c.</p>
  <h4>Poin bahasan</h4><p>Pada transisi superkonduktor, resistivitas listrik DC turun tajam menuju nol ketika suhu melintasi T_c, berbeda dari penurunan halus akibat hamburan fonon dalam logam normal. Nilai nol resistivitas berarti arus DC dapat bertahan tanpa disipasi dalam keadaan ideal, tetapi bukan berarti medan magnet selalu dapat menembus sampel. (Kittel, 2005, Ch. 5)</p>
  <h4>Definisi &amp; notasi</h4><p>T_c adalah suhu kritis dalam kelvin (K); ρ adalah resistivitas dalam ohm meter (Ω m); R adalah hambatan dalam ohm (Ω); L adalah panjang sampel dalam meter (m); A adalah luas penampang dalam meter persegi (m²).</p>
  <h4>Rumus &amp; prosedur</h4><p>ρ = RA/L. Langkah 1: hitung luas penampang A dari geometri sampel. Langkah 2: masukkan R, A, dan L ke persamaan; di bawah T_c, keadaan superkonduktor ideal memiliki ρ = 0 Ω m.</p>
  <h4>Contoh &amp; latihan</h4><p>Sampel dengan L = 0,010 m dan A = 1,0 × 10⁻⁶ m² memiliki R = 0,020 Ω pada suhu di atas T_c, sehingga ρ = (0,020)(1,0 × 10⁻⁶)/0,010 = 2,0 × 10⁻⁶ Ω m; pada suhu di bawah T_c, resistivitas idealnya 0 Ω m. Latihan: jika R = 0,030 Ω dengan L dan A yang sama, berapa ρ di atas T_c? (Jawaban: 3,0 × 10⁻⁶ Ω m.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas transisi resistivitas superkonduktor dan tidak membahas resistivitas semikonduktor yang menjadi cakupan cabang Semikonduktor.</p>
  <h4>Keterkaitan</h4><p>Subbab ini membuka rangkaian 10A hingga 10E dan mengantar ke 10B tentang mekanisme pembentukan pasangan Cooper.</p>
  <h4>Kesalahan umum</h4><p>Menganggap resistivitas nol di bawah T_c sama dengan hambatan kecil tetapi tetap positif mengabaikan perbedaan keadaan superkonduktor ideal dan logam normal.</p>
  </details>
  <details>
  <summary><h3>B. Pembentukan pasangan Cooper melalui mediasi fonon virtual (teori BCS)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada mekanisme tarik-menarik efektif antara elektron dekat permukaan Fermi yang dimediasi oleh kisi kristal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menjelaskan peran fonon virtual dalam pembentukan pasangan Cooper dan menghitung T_c dalam pendekatan BCS lemah yang disederhanakan.</p>
  <h4>Poin bahasan</h4><p>Dalam teori BCS, elektron mengubah posisi ion kisi dan menghasilkan gangguan kisi yang dapat menarik elektron lain, sehingga interaksi efektif pada rentang energi tertentu menjadi menarik. Pasangan Cooper terbentuk dari keadaan elektron yang berkorelasi, lazimnya dengan momentum dan spin berlawanan, dan bukan dari tumbukan klasik dua partikel. (Ashcroft &amp; Mermin, 1976, Ch. 25)</p>
  <h4>Definisi &amp; notasi</h4><p>T_c adalah suhu kritis dalam kelvin (K); Θ_D adalah suhu Debye dalam kelvin (K); λ adalah konstanta kopling efektif tak berdimensi dalam pendekatan BCS lemah; fonon virtual adalah eksitasi kisi perantara dalam interaksi efektif, bukan fonon nyata yang harus teramati.</p>
  <h4>Rumus &amp; prosedur</h4><p>k_B T_c ≈ 1,14 ħω_D exp(−1/λ), dengan ħω_D = k_B Θ_D, sehingga T_c ≈ 1,14 Θ_D exp(−1/λ). Langkah 1: hitung eksponen −1/λ. Langkah 2: kalikan 1,14 Θ_D dengan nilai eksponensial tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk model BCS lemah dengan Θ_D = 300 K dan λ = 0,30, diperoleh T_c ≈ 1,14(300)exp(−1/0,30) = 342exp(−3,3333) ≈ 12,2 K. Latihan: hitung T_c untuk Θ_D = 200 K dan λ = 0,40 dengan persamaan yang sama. (Jawaban: sekitar 18,7 K.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi pembahasan pada gambaran BCS fonon virtual dan pendekatan lemah, bukan superkonduktivitas nonkonvensional atau perhitungan mikroskopis rinci.</p>
  <h4>Keterkaitan</h4><p>Subbab 10A memperkenalkan keadaan resistivitas nol, sedangkan 10C menguraikan peran kuantitatif kuat kopling elektron-fonon.</p>
  <h4>Kesalahan umum</h4><p>Menyebut fonon virtual sebagai fonon nyata yang terus-menerus dipancarkan dan diserap secara teramati keliru karena fonon tersebut berperan sebagai perantara interaksi efektif.</p>
  </details>
  <details>
  <summary><h3>C. Kaitan antara kuatnya kopling elektron-fonon lambda dan T_c</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada definisi λ dan pengaruhnya terhadap T_c dalam pendekatan BCS lemah, dengan batasan bahwa persamaan tersebut bukan rumus universal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung λ dari pasangan nilai Θ_D dan T_c dalam pendekatan BCS lemah serta menjelaskan arah pengaruh perubahan λ.</p>
  <h4>Poin bahasan</h4><p>Dalam model BCS lemah, λ dapat dipandang sebagai ukuran tak berdimensi interaksi menarik efektif pada keadaan elektron di sekitar permukaan Fermi. Untuk Θ_D tetap, persamaan eksponensial BCS menunjukkan bahwa peningkatan λ menaikkan T_c, tetapi hubungan ini tidak menggantikan perhitungan yang memasukkan spektrum fonon dan tolakan Coulomb secara lebih lengkap. (Kittel, 2005, Ch. 5)</p>
  <h4>Definisi &amp; notasi</h4><p>λ adalah konstanta kopling elektron-fonon tak berdimensi; T_c adalah suhu kritis dalam kelvin (K); Θ_D adalah suhu Debye dalam kelvin (K); k_B adalah konstanta Boltzmann dalam joule per kelvin (J/K).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dalam pendekatan BCS lemah, T_c ≈ 1,14 Θ_D exp(−1/λ), sehingga λ = 1/ln(1,14 Θ_D/T_c). Langkah 1: hitung rasio 1,14 Θ_D/T_c. Langkah 2: ambil logaritma natural rasio tersebut lalu hitung kebalikannya.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika Θ_D = 250 K dan T_c = 38,6 K, maka 1,14 Θ_D/T_c = 285/38,6 ≈ 7,383 dan λ = 1/ln(7,383) ≈ 0,500. Latihan: untuk Θ_D = 200 K dan T_c = 18,7 K, hitung λ dengan persamaan yang sama. (Jawaban: sekitar 0,400.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas kecenderungan λ terhadap T_c dalam model BCS lemah dan tidak membahas penentuan λ dari pengukuran spektrum fonon.</p>
  <h4>Keterkaitan</h4><p>Subbab 10B memperkenalkan pasangan Cooper, sedangkan 10D memperluas kaitan kopling dan T_c melalui rumus McMillan.</p>
  <h4>Kesalahan umum</h4><p>Menganggap T_c berbanding lurus langsung dengan λ keliru karena dalam pendekatan BCS lemah λ muncul di dalam eksponen.</p>
  </details>
  <details>
  <summary><h3>D. Rumus McMillan untuk estimasi T_c superkonduktor konvensional</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada penggunaan rumus McMillan untuk memperkirakan T_c dengan mempertimbangkan kopling elektron-fonon dan tolakan Coulomb efektif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memasukkan λ, Θ_D, dan μ* ke rumus McMillan serta menghitung estimasi T_c dengan satuan kelvin.</p>
  <h4>Poin bahasan</h4><p>Rumus McMillan memperkirakan T_c superkonduktor konvensional dengan memasukkan konstanta kopling elektron-fonon λ dan parameter tolakan Coulomb efektif μ*. Estimasi ini bergantung pada parameter masukan dan pendekatan model, sehingga tidak boleh diperlakukan sebagai nilai eksperimen yang pasti untuk setiap bahan. (Ashcroft &amp; Mermin, 1976, Ch. 25)</p>
  <h4>Definisi &amp; notasi</h4><p>T_c adalah suhu kritis dalam kelvin (K); Θ_D adalah suhu Debye dalam kelvin (K); λ adalah konstanta kopling elektron-fonon tak berdimensi; μ* adalah parameter tolakan Coulomb efektif tak berdimensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>T_c = (Θ_D/1,45) exp{−1,04(1 + λ)/[λ − μ*(1 + 0,62λ)]}. Langkah 1: hitung penyebut dan eksponen dari λ serta μ*. Langkah 2: hitung Θ_D/1,45 lalu kalikan dengan eksponensialnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk parameter ilustratif Θ_D = 250 K, λ = 0,70, dan μ* = 0,13, penyebut eksponen ialah 0,70 − 0,13(1 + 0,62 × 0,70) = 0,51358; eksponennya ialah −1,04(1,70)/0,51358 ≈ −3,442. Maka T_c ≈ (250/1,45)exp(−3,442) ≈ 5,5 K. Latihan: dengan Θ_D = 200 K, λ = 0,70, dan μ* = 0,13, estimasikan T_c. (Jawaban: sekitar 4,4 K.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini menggunakan rumus McMillan sebagai estimasi bagi superkonduktor konvensional dan tidak membahas pemodelan numerik spektrum fonon secara terperinci.</p>
  <h4>Keterkaitan</h4><p>Subbab 10C menjelaskan arti kopling λ, sedangkan 10E membandingkan perilaku sejumlah logam dan superkonduktor.</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan μ* dari penyebut eksponen mengubah estimasi T_c dan tidak lagi menerapkan rumus McMillan yang dinyatakan.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan logam biasa (Cu/Au tidak superkonduktor) vs Nb/Pb/Al</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada perbandingan tembaga dan emas sebagai logam yang tidak menunjukkan superkonduktivitas dalam kondisi biasa dengan niobium, timbal, dan aluminium yang memiliki T_c terukur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membedakan contoh logam normal dan superkonduktor konvensional serta membandingkan T_c bahan superkonduktor yang diberikan.</p>
  <h4>Poin bahasan</h4><p>Tembaga dan emas tidak menunjukkan transisi superkonduktor pada kondisi biasa yang relevan di sini, sedangkan niobium, timbal, dan aluminium merupakan contoh superkonduktor konvensional dengan T_c masing-masing sekitar 9,25 K, 7,2 K, dan 1,2 K. Nilai T_c bahan bergantung pada kondisi dan sampel, sehingga perbandingan ini menggunakan nilai tipikal dan bukan klaim bahwa semua kondisi eksperimen identik. (Simon, 2013, Ch. 2)</p>
  <h4>Definisi &amp; notasi</h4><p>Cu adalah tembaga, Au adalah emas, Nb adalah niobium, Pb adalah timbal, dan Al adalah aluminium; T_c adalah suhu kritis dalam kelvin (K); rasio T_c tidak berdimensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rasio suhu kritis timbal terhadap aluminium adalah T_c(Pb)/T_c(Al). Langkah 1: masukkan nilai tipikal T_c(Pb) = 7,2 K dan T_c(Al) = 1,2 K. Langkah 2: bagi kedua nilai dengan satuan yang sama sehingga satuan saling menghapus.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan T_c(Pb) = 7,2 K dan T_c(Al) = 1,2 K, diperoleh T_c(Pb)/T_c(Al) = 7,2/1,2 = 6, sehingga T_c timbal sekitar enam kali T_c aluminium. Latihan: hitung rasio T_c(Nb)/T_c(Pb) memakai 9,25 K dan 7,2 K. (Jawaban: sekitar 1,28.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membandingkan contoh logam dan suhu kritisnya, bukan membahas resistivitas semikonduktor yang menjadi cakupan cabang Semikonduktor.</p>
  <h4>Keterkaitan</h4><p>Subbab 10D menjelaskan estimasi T_c melalui rumus McMillan, sedangkan 10E menutup bab dengan perbandingan bahan nyata.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan Cu dan Au tidak mungkin superkonduktor pada kondisi apa pun terlalu mutlak; perbandingan ini hanya menyatakan keduanya tidak menunjukkan superkonduktivitas dalam kondisi biasa yang dibahas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Efek Phonon Drag pada Termopower dan Transpor</h2></summary>
<p><strong>Catatan:</strong> Bab ini membatasi pembahasan pada kontribusi phonon drag terhadap koefisien Seebeck dan interpretasi transpor termal-elektrik pada logam, tanpa menurunkan teori mikroskopik lengkap hamburan elektron-fonon.</p>
  <details>
  <summary><h3>A. Aliran fonon mendorong elektron akibat gradien suhu</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan bagaimana fonon yang mengalir dari sisi panas ke sisi dingin mentransfer momentum kepada elektron konduksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung estimasi sederhana kontribusi phonon drag dari kapasitas kalor fonon, rapat elektron, dan rasio panjang lintasan bebas rata-rata.</p>
  <h4>Poin bahasan</h4><p>Gradien suhu menghasilkan fluks fonon bersih yang membawa momentum, lalu hamburan fonon-elektron memindahkan sebagian momentum itu kepada elektron sehingga timbul medan listrik Seebeck. Dalam model estimasi sederhana, besar kontribusi drag bergantung pada kapasitas kalor fonon dan rasio panjang lintasan bebas fonon terhadap elektron, sedangkan tandanya bergantung pada jenis pembawa muatan dan detail hamburan (Kittel, 2005, Ch. 5).</p>
  <h4>Definisi &amp; notasi</h4><p>S_drag adalah kontribusi phonon drag pada koefisien Seebeck dalam V/K; C_ph adalah kapasitas kalor fonon per volume dalam J m^-3 K^-1; n adalah rapat elektron dalam m^-3; e adalah muatan elementer 1,602176634 × 10^-19 C; l_ph dan l_e adalah panjang lintasan bebas fonon dan elektron dalam m.</p>
  <h4>Rumus &amp; prosedur</h4><p>Estimasi besar: |S_drag| ≈ C_ph/(3ne) × (l_ph/l_e). Langkah 1: hitung C_ph/(3ne) dalam V/K. Langkah 2: kalikan dengan l_ph/l_e dan tetapkan tanda berdasarkan konvensi tanda koefisien Seebeck bahan.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus ilustratif: C_ph = 1,00 × 10^5 J m^-3 K^-1, n = 8,50 × 10^28 m^-3, l_ph = 1,00 × 10^-6 m, dan l_e = 1,00 × 10^-7 m. Hasil: C_ph/(3ne) = 2,45 × 10^-6 V/K dan l_ph/l_e = 10, sehingga |S_drag| ≈ 24,5 μV/K. Latihan: jika l_ph/l_e menjadi 5 dengan besaran lain tetap, berapa |S_drag|? (Jawaban: 12,2 μV/K.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini memakai model estimasi untuk logam dan tidak membahas resistivitas semikonduktor yang menjadi cakupan cabang Semikonduktor.</p>
  <h4>Keterkaitan</h4><p>Subbab 11A menyiapkan mekanisme bagi 11B yang membahas letak puncak anomali Seebeck terhadap suhu Debye.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang perlu dihindari adalah menganggap tanda S_drag selalu positif, padahal tanda terukur bergantung pada pembawa dominan dan mekanisme hamburan.</p>
  </details>
  <details>
  <summary><h3>B. Puncak anomali koefisien Seebeck S(T) di sekitar 0,1-0,2 Theta_D</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mengaitkan puncak phonon drag yang sering dijumpai pada suhu menengah-rendah dengan skala suhu Debye, sambil menegaskan bahwa posisinya tidak universal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memperkirakan rentang suhu puncak dari suhu Debye dan menyatakan batas ketepatan perkiraan tersebut.</p>
  <h4>Poin bahasan</h4><p>Pada banyak logam murni, kontribusi phonon drag membentuk anomali pada S(T) yang dapat muncul sekitar 0,1-0,2 kali suhu Debye, karena populasi fonon dan efektivitas perpindahan momentumnya berubah terhadap suhu. Rentang itu merupakan pedoman empiris, bukan hukum universal, sebab struktur pita dan mekanisme hamburan dapat menggeser atau mengubah bentuk puncak (Ashcroft &amp; Mermin, 1976, Ch. 25).</p>
  <h4>Definisi &amp; notasi</h4><p>S(T) adalah koefisien Seebeck pada suhu T dalam V/K; T adalah suhu dalam K; Theta_D adalah suhu Debye dalam K; T_p adalah suhu karakteristik puncak dalam K.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perkiraan: 0,1 Theta_D ≤ T_p ≤ 0,2 Theta_D. Langkah 1: kalikan Theta_D dengan 0,1 untuk batas bawah dan 0,2 untuk batas atas. Langkah 2: laporkan hasil sebagai rentang perkiraan, bukan nilai puncak universal.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk tembaga dengan Theta_D ≈ 343 K, rentang perkiraan adalah 0,1 × 343 K = 34,3 K hingga 0,2 × 343 K = 68,6 K; nilai tengah praktis 0,15 Theta_D adalah 51,45 K. Jawaban: skala perkiraan puncak berada pada 34,3-68,6 K, tetapi posisi aktual harus ditentukan dari data S(T). Latihan: hitung rentang yang sama untuk Theta_D = 200 K. (Jawaban: 20-40 K.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas skala suhu anomali pada logam dan tidak membahas resistivitas semikonduktor yang menjadi cakupan cabang Semikonduktor.</p>
  <h4>Keterkaitan</h4><p>Subbab 11B memakai mekanisme 11A dan mengantar ke 11C tentang lenyapnya kontribusi drag pada suhu sangat rendah.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang perlu dihindari adalah menyatakan bahwa puncak S(T) harus tepat pada 0,15 Theta_D untuk setiap logam.</p>
  </details>
  <details>
  <summary><h3>C. Mengapa phonon drag lenyap pada suhu sangat rendah (hamburan batas)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan penekanan phonon drag saat kapasitas kalor fonon mengecil dan hamburan batas membatasi panjang lintasan bebas fonon.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung bagaimana estimasi S_drag berubah ketika kapasitas kalor fonon mengikuti hukum suhu rendah T^3 dan panjang lintasan bebas dibatasi ukuran sampel.</p>
  <h4>Poin bahasan</h4><p>Pada suhu jauh di bawah Theta_D, kapasitas kalor fonon Debye per volume berbanding T^3, sehingga jumlah fonon termal dan momentum yang tersedia untuk ditransfer menurun tajam. Dalam sampel berukuran terbatas, hamburan pada batas dapat membatasi l_ph dan mengurangi kontribusi drag lebih lanjut, meskipun besar efeknya bergantung pada geometri serta kondisi permukaan (Kittel, 2005, Ch. 5).</p>
  <h4>Definisi &amp; notasi</h4><p>C_ph adalah kapasitas kalor fonon per volume dalam J m^-3 K^-1; beta adalah koefisien Debye volumetrik dalam J m^-3 K^-4; T adalah suhu dalam K; l_ph dan l_e adalah panjang lintasan bebas fonon dan elektron dalam m; S_drag adalah kontribusi Seebeck dalam V/K.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada T jauh di bawah Theta_D, C_ph ≈ beta T^3 dan |S_drag| ≈ beta T^3/(3ne) × (l_ph/l_e). Langkah 1: hitung C_ph dengan beta T^3. Langkah 2: masukkan C_ph dan rasio lintasan bebas ke persamaan estimasi drag.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus ilustratif tembaga pada 2 K: gunakan beta = 0,0290 J m^-3 K^-4, n = 8,49 × 10^28 m^-3, l_ph = 1,0 × 10^-4 m yang dibatasi ukuran sampel, dan l_e = 1,0 × 10^-6 m. C_ph = 0,0290 × 2^3 = 0,232 J m^-3 K^-1; estimasi |S_drag| = [0,232/(3 × 8,49 × 10^28 × 1,602176634 × 10^-19)] × 100 = 5,68 × 10^-10 V/K = 0,568 nV/K. Latihan: pada T = 1 K dengan parameter lain tetap, berapa estimasinya? (Jawaban: 0,0710 nV/K.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi analisis pada fonon dalam logam pada suhu rendah dan tidak membahas resistivitas semikonduktor yang menjadi cakupan cabang Semikonduktor.</p>
  <h4>Keterkaitan</h4><p>Subbab 11C menjelaskan batas suhu rendah setelah puncak yang diperkirakan di 11B, sedangkan 11D membahas penurunan pada suhu tinggi.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang perlu dihindari adalah menyamakan hamburan batas yang membatasi l_ph dengan penghilangan fonon termal, sebab kapasitas kalor fononlah yang mengecil sebagai T^3.</p>
  </details>
  <details>
  <summary><h3>D. Penurunan phonon drag pada suhu tinggi akibat hamburan Umklapp</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas bagaimana proses Umklapp menghamburkan fonon dan menurunkan efisiensi aliran momentum fononik pada suhu tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membandingkan estimasi drag sebelum dan sesudah penurunan rasio panjang lintasan bebas fonon terhadap elektron.</p>
  <h4>Poin bahasan</h4><p>Ketika suhu meningkat, populasi fonon dengan vektor gelombang yang memungkinkan proses Umklapp bertambah, sehingga momentum kristal fonon lebih efektif direlaksasi dan l_ph dapat berkurang. Karena S_drag bergantung pada kapasitas kalor fonon dan rasio lintasan bebas dalam model sederhana, penurunan l_ph dapat menekan drag meskipun kapasitas kalor fonon telah mendekati nilai klasik (Ashcroft &amp; Mermin, 1976, Ch. 25).</p>
  <h4>Definisi &amp; notasi</h4><p>S_drag adalah kontribusi phonon drag dalam V/K; C_ph adalah kapasitas kalor fonon per volume dalam J m^-3 K^-1; n adalah rapat elektron dalam m^-3; e adalah muatan elementer dalam C; l_ph dan l_e adalah panjang lintasan bebas fonon dan elektron dalam m; Umklapp adalah proses hamburan fonon yang mengubah momentum kristal dengan pertukaran vektor kisi resiprokal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Estimasi besar: |S_drag| ≈ C_ph/(3ne) × (l_ph/l_e). Langkah 1: hitung faktor C_ph/(3ne) pada suhu yang ditinjau. Langkah 2: kalikan dengan rasio lintasan bebas yang mencakup penurunan l_ph akibat Umklapp.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus ilustratif pada suhu tinggi: C_ph = 3,52 × 10^6 J m^-3 K^-1, n = 8,49 × 10^28 m^-3, dan l_ph/l_e = 0,010 setelah hamburan Umklapp. C_ph/(3ne) = 86,6 μV/K, sehingga |S_drag| ≈ 0,866 μV/K. Jika rasio tersebut turun menjadi 0,002 dengan parameter lain tetap, estimasinya menjadi 0,173 μV/K. Latihan: berapa estimasi jika rasio 0,005? (Jawaban: 0,433 μV/K.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi pembahasan pada Umklapp fonon dan dampaknya terhadap phonon drag di logam, tanpa membahas resistivitas semikonduktor yang menjadi cakupan cabang Semikonduktor.</p>
  <h4>Keterkaitan</h4><p>Subbab 11D melengkapi penekanan drag suhu rendah pada 11C dan menyiapkan 11E tentang interpretasi pengukuran logam murni.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang perlu dihindari adalah menyimpulkan bahwa Umklapp selalu membuat S_drag tepat nol, padahal proses itu menekan kontribusi melalui relaksasi momentum dan panjang lintasan bebas yang terbatas.</p>
  </details>
  <details>
  <summary><h3>E. Dampak phonon drag terhadap interpretasi sifat logam murni</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menunjukkan bahwa koefisien Seebeck terukur pada logam murni dapat memuat kontribusi difusi elektron sekaligus phonon drag.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memisahkan secara aritmetis kontribusi difusi dan drag dalam nilai Seebeck total serta menyebutkan batas interpretasinya.</p>
  <h4>Poin bahasan</h4><p>Koefisien Seebeck terukur dapat ditulis sebagai jumlah kontribusi, antara lain S_total = S_diff + S_drag, sehingga anomali terhadap suhu tidak selalu dapat dijelaskan oleh hamburan elektron saja. Pada logam murni, phonon drag dapat besar pada rentang suhu tertentu dan perlu dipisahkan dengan model atau data tambahan sebelum parameter transpor intrinsik ditafsirkan (Simon, 2013, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>S_total adalah koefisien Seebeck terukur dalam V/K; S_diff adalah kontribusi difusi elektron dalam V/K; S_drag adalah kontribusi phonon drag dalam V/K; logam murni di sini berarti logam dengan pengaruh pengotor relatif kecil, bukan tanpa hamburan sama sekali.</p>
  <h4>Rumus &amp; prosedur</h4><p>Penjumlahan kontribusi: S_total = S_diff + S_drag. Langkah 1: samakan satuan dan konvensi tanda semua kontribusi. Langkah 2: jumlahkan nilai bertanda untuk memperoleh S_total, atau kurangi kontribusi yang diketahui untuk mengestimasi komponen lain.</p>
  <h4>Contoh &amp; latihan</h4><p></p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas pemisahan kontribusi Seebeck pada logam dan tidak membahas resistivitas semikonduktor yang menjadi cakupan cabang Semikonduktor.</p>
  <h4>Keterkaitan</h4><p>Subbab 11E menyatukan mekanisme 11A, anomali 11B, serta penekanan drag pada 11C dan 11D untuk menafsirkan pengukuran.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang perlu dihindari adalah menjumlahkan besar mutlak S_diff dan S_drag tanpa memperhatikan tandanya, sehingga nilai S_total dapat keliru.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Metode Pengukuran Resistivitas Terhadap Suhu (4-Probe)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membatasi pembahasan pada pengukuran resistivitas sampel konduktor terhadap suhu dengan geometri empat titik, prosedur van der Pauw, kendali suhu, dan koreksi artefak listrik serta termal, tanpa menguraikan teori hamburan fonon-elektron.</p>
  <details>
  <summary><h3>A. Keunggulan konfigurasi empat titik dalam menghilangkan pengaruh resistansi kabel</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan pemisahan jalur arus dan jalur tegangan serta penggunaan faktor geometri untuk mengubah hasil pengukuran menjadi resistivitas sampel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung resistivitas batang dari arus, tegangan empat titik, dan dimensi sampel dengan hasil dalam satuan SI.</p>
  <h4>Poin bahasan</h4><p>Dua kontak luar mengalirkan arus I, sedangkan dua kontak dalam mengukur tegangan V sehingga jatuh tegangan pada kabel arus tidak masuk langsung ke pembacaan tegangan. Untuk batang seragam, resistivitas dihitung dari geometri terukur dan bukan hanya dari nilai V/I. (Simon, 2013, Ch. 2)</p>
  <h4>Definisi &amp; notasi</h4><p>I adalah arus uji dalam ampere (A), V adalah beda potensial antara probe tegangan dalam volt (V), R adalah resistansi dalam ohm (Ω), ρ adalah resistivitas dalam ohm meter (Ω·m), L adalah jarak antarkontak tegangan dalam meter (m), w adalah lebar sampel dalam meter (m), dan t adalah tebal sampel dalam meter (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>R = V/I dan ρ = Rwt/L. Langkah 1: hitung R dari V/I; langkah 2: kalikan R dengan luas penampang wt, lalu bagi dengan L.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk V = 2,00 mV, I = 10,0 mA, w = 2,00 mm, t = 0,500 mm, dan L = 10,0 mm, R = 0,200 Ω dan ρ = 0,200 × (0,00200 × 0,000500)/0,0100 = 2,00 × 10⁻⁵ Ω·m. Latihan: jika V = 1,00 mV dengan I dan dimensi sama, berapa ρ? (Jawaban: 1,00 × 10⁻⁵ Ω·m)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas resistivitas semikonduktor yang menjadi cakupan cabang Semikonduktor.</p>
  <h4>Keterkaitan</h4><p>Subbab 12A menetapkan pengukuran dasar empat titik dan menjadi landasan bagi koreksi geometri sampel pada 12B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap V/I langsung sebagai resistivitas tanpa mengalikan luas penampang dan membagi dengan jarak antarkontak menghasilkan besaran yang salah dimensi.</p>
  </details>
  <details>
  <summary><h3>B. Metode van der Pauw untuk sampel pelat atau film tipis berbentuk sembarang</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas penempatan empat kontak kecil di keliling sampel dan penentuan resistivitas lembaran untuk pelat homogen yang memenuhi syarat metode van der Pauw.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung resistivitas sampel dengan resistansi dua konfigurasi yang sama dan ketebalan terukur.</p>
  <h4>Poin bahasan</h4><p>Metode van der Pauw berlaku untuk sampel tipis homogen, isotropik, bersambung, tanpa lubang, dengan kontak kecil di tepi. Untuk dua resistansi karakteristik yang sama, resistivitas lembaran adalah πR/ln 2 dan resistivitas volumetrik diperoleh dengan mengalikannya dengan ketebalan t. (Simon, 2013, Ch. 2)</p>
  <h4>Definisi &amp; notasi</h4><p>R_A dan R_B adalah resistansi transfer dalam ohm (Ω) dari dua konfigurasi kontak; R adalah nilai keduanya jika sama; R_s adalah resistivitas lembaran dalam ohm (Ω); t adalah ketebalan sampel dalam meter (m); ρ adalah resistivitas dalam ohm meter (Ω·m).</p>
  <h4>Rumus &amp; prosedur</h4><p>exp(−πR_A/R_s) + exp(−πR_B/R_s) = 1; jika R_A = R_B = R, maka R_s = πR/ln 2 dan ρ = tR_s. Langkah 1: ukur R_A dan R_B lalu gunakan persamaan van der Pauw untuk memperoleh R_s; langkah 2: kalikan R_s dengan t untuk memperoleh ρ.</p>
  <h4>Contoh &amp; latihan</h4><p></p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas resistivitas semikonduktor yang menjadi cakupan cabang Semikonduktor.</p>
  <h4>Keterkaitan</h4><p>Subbab 12B menerapkan geometri berbeda dari 12A dan hasil resistansinya dapat diukur dalam rentang suhu yang dijelaskan pada 12C.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan R_s sebagai resistivitas volumetrik tanpa mengalikannya dengan ketebalan menghasilkan satuan Ω, bukan Ω·m.</p>
  </details>
  <details>
  <summary><h3>C. Penggunaan kriostat helium cair dan sensor suhu Cernox atau PT100</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan pemasangan sensor dekat sampel, pengendalian suhu kriostat, dan konversi sinyal sensor memakai kalibrasi yang sesuai rentang suhu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menentukan suhu sampel dari kurva kalibrasi sensor dan membedakan suhu bak kriogenik dari suhu aktual sampel.</p>
  <h4>Poin bahasan</h4><p>Kriostat helium cair menyediakan lingkungan kriogenik, tetapi suhu bak tidak boleh dianggap identik dengan suhu sampel tanpa memperhitungkan kontak termal dan gradien suhu. Cernox sesuai untuk rentang kriogenik dengan kurva kalibrasi sensor, sedangkan PT100 adalah termometer resistansi platinum nominal 100 Ω pada 0 °C dan penggunaannya harus mengikuti kalibrasi serta rentang operasinya. (Simon, 2013, Ch. 2)</p>
  <h4>Definisi &amp; notasi</h4><p>T adalah suhu dalam kelvin (K) atau derajat Celsius (°C); R_sens adalah resistansi sensor dalam ohm (Ω); T_bath adalah suhu bak kriostat dalam kelvin (K); kurva kalibrasi adalah hubungan terukur antara R_sens dan T untuk sensor tertentu.</p>
  <h4>Rumus &amp; prosedur</h4><p>T = f(R_sens), dengan f ditentukan oleh kalibrasi sensor; untuk PT100, R_0 = 100 Ω pada 0 °C. Langkah 1: baca R_sens dengan arus ukur sensor yang sesuai dan catat T_bath; langkah 2: konversikan R_sens memakai kurva kalibrasi sensor yang terpasang untuk memperoleh T sampel.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam pengukuran kriostat helium cair, bak berada pada 4,20 K dan sensor Cernox yang dipasang dekat sampel memiliki R_sens = 1,000 kΩ; kurva kalibrasi sensor spesifik yang digunakan memetakan nilai tersebut ke T sampel = 4,20 K. Latihan: bila kurva kalibrasi pada pengukuran berikut memetakan R_sens = 1,020 kΩ ke 4,50 K, berapa suhu yang dilaporkan? (Jawaban: 4,50 K)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas resistivitas semikonduktor yang menjadi cakupan cabang Semikonduktor.</p>
  <h4>Keterkaitan</h4><p>Subbab 12C menyediakan kendali suhu untuk rangkaian 12A atau 12B dan menjadi prasyarat evaluasi pemanasan arus pada 12D.</p>
  <h4>Kesalahan umum</h4><p>Mengubah resistansi Cernox menjadi suhu memakai tabel sensor lain dapat memberi suhu keliru karena kurva kalibrasi bergantung pada sensor.</p>
  </details>
  <details>
  <summary><h3>D. Pencegahan pemanasan Joule akibat arus uji terlalu besar</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas pemilihan arus ukur melalui estimasi daya disipasi dan pemeriksaan perubahan suhu sampel saat arus diterapkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung daya Joule dan perkiraan kenaikan suhu tunak untuk menentukan apakah arus uji perlu dikurangi.</p>
  <h4>Poin bahasan</h4><p>Daya yang terdisipasi pada sampel meningkat sebanding dengan kuadrat arus, sehingga penggandaan arus menghasilkan empat kali daya pada resistansi tetap. Jika konduktansi termal sampel ke lingkungan adalah G, perkiraan kenaikan suhu tunak dalam model linear adalah P/G dan harus diverifikasi dengan pengukuran suhu. (Simon, 2013, Ch. 2)</p>
  <h4>Definisi &amp; notasi</h4><p>P adalah daya Joule dalam watt (W), I adalah arus uji dalam ampere (A), R adalah resistansi sampel dalam ohm (Ω), ΔT adalah kenaikan suhu dalam kelvin (K), dan G adalah konduktansi termal dalam watt per kelvin (W/K).</p>
  <h4>Rumus &amp; prosedur</h4><p>P = I²R dan ΔT = P/G. Langkah 1: hitung P dari kuadrat arus dikalikan resistansi; langkah 2: bagi P dengan G untuk memperkirakan ΔT, lalu turunkan I bila batas kenaikan suhu terlampaui.</p>
  <h4>Contoh &amp; latihan</h4><p></p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas resistivitas semikonduktor yang menjadi cakupan cabang Semikonduktor.</p>
  <h4>Keterkaitan</h4><p>Subbab 12D memakai suhu yang dipantau menurut 12C dan harus diterapkan pada pengukuran geometri 12A atau 12B.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan arus uji dua kali lipat sambil menganggap pemanasan juga hanya naik dua kali lipat mengabaikan ketergantungan P pada I².</p>
  </details>
  <details>
  <summary><h3>E. Pembalikan polaritas arus untuk membatalkan tegangan termal</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan pengukuran pada dua arah arus untuk memisahkan komponen tegangan resistif yang berubah tanda dari tegangan termal yang tetap tanda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung tegangan resistif terkoreksi dan resistansi sampel dari dua pembacaan polaritas berlawanan.</p>
  <h4>Poin bahasan</h4><p>Dengan besar arus yang sama, tegangan terukur dapat ditulis sebagai V(+) = IR + V_th dan V(−) = −IR + V_th, dengan V_th sebagai tegangan termal yang dianggap tetap selama pasangan pengukuran. Setengah selisih kedua pembacaan menghilangkan komponen tetap tersebut, sedangkan setengah jumlahnya mengestimasi tegangan termal. (Simon, 2013, Ch. 2)</p>
  <h4>Definisi &amp; notasi</h4><p>V(+) adalah tegangan terukur saat arus positif dalam volt (V); V(−) adalah tegangan saat arus dibalik dalam volt (V); V_odd adalah komponen tegangan yang berubah tanda dalam volt (V); V_th adalah tegangan termal dalam volt (V); I adalah besar arus dalam ampere (A); R adalah resistansi dalam ohm (Ω).</p>
  <h4>Rumus &amp; prosedur</h4><p>V_odd = [V(+) − V(−)]/2 = IR dan V_th = [V(+) + V(−)]/2; R = V_odd/I. Langkah 1: ukur V(+) dan V(−) dengan besar arus sama serta jeda singkat; langkah 2: hitung V_odd lalu bagi dengan I untuk memperoleh R.</p>
  <h4>Contoh &amp; latihan</h4><p></p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas resistivitas semikonduktor yang menjadi cakupan cabang Semikonduktor.</p>
  <h4>Keterkaitan</h4><p>Subbab 12E mengoreksi pembacaan tegangan pada konfigurasi 12A atau 12B setelah arus dan suhu dikendalikan menurut 12D dan 12C.</p>
  <h4>Kesalahan umum</h4><p>Menghitung resistansi dari satu pembacaan polaritas saja membuat tegangan termal tetap ikut dianggap sebagai tegangan akibat arus.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Anisotropi Resistivitas dan Logam Kuasi-1D/2D</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas asal dan pengukuran anisotropi transport pada bahan berlapis serta sistem kuasi-satu-dimensi dan kuasi-dua-dimensi, tanpa mengembangkan teori semikonduktor.</p>
  <details>
  <summary><h3>A. Perbedaan rho_ab (dalam bidang) dan rho_c (luar bidang) pada grafit</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada perbedaan resistivitas sejajar bidang grafit dan tegak lurus bidangnya akibat perbedaan lintasan transport antarlapisan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung rasio anisotropi dari nilai rho_ab dan rho_c yang diberikan serta menjelaskan arah transport yang lebih konduktif.</p>
  <h4>Poin bahasan</h4><p>Pada grafit, rho_ab mengukur respons listrik dalam bidang lapisan, sedangkan rho_c mengukur respons tegak lurus lapisan dan biasanya jauh lebih besar. Rasio rho_c/rho_ab membandingkan kedua komponen pada kondisi suhu dan sampel yang sama (Kittel, 2005, Ch. 5).</p>
  <h4>Definisi &amp; notasi</h4><p>rho_ab adalah resistivitas dalam bidang dan rho_c adalah resistivitas luar bidang, keduanya dalam ohm meter; rasio anisotropi gamma_rho = rho_c/rho_ab tidak berdimensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>gamma_rho = rho_c/rho_ab. Langkah 1: pastikan kedua resistivitas memakai satuan ohm meter dan kondisi pengukuran sebanding. Langkah 2: bagi rho_c dengan rho_ab untuk memperoleh rasio anisotropi.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk nilai ilustratif rho_ab = 4.0 × 10^-6 ohm meter dan rho_c = 1.0 × 10^-3 ohm meter, gamma_rho = (1.0 × 10^-3)/(4.0 × 10^-6) = 250, sehingga resistivitas luar bidang 250 kali lebih besar. Latihan: jika rho_c = 8.0 × 10^-4 ohm meter dan rho_ab = 4.0 × 10^-6 ohm meter, tentukan gamma_rho (Jawaban: 200).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada anisotropi transport grafit dan tidak membahas resistivitas semikonduktor yang menjadi cakupan cabang Semikonduktor.</p>
  <h4>Keterkaitan</h4><p>Subbab ini membuka pembahasan anisotropi dan menjadi dasar bagi 13B tentang dampak struktur lapisan terhadap mobilitas.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum adalah membalik rasio menjadi rho_ab/rho_c lalu tetap menyebutnya rasio rho_c terhadap rho_ab.</p>
  </details>
  <details>
  <summary><h3>B. Dampak struktur lapisan terhadap mobilitas pembawa muatan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada hubungan antara transport sejajar lapisan, hamburan, waktu relaksasi, dan mobilitas efektif dalam model Drude.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung mobilitas dari waktu relaksasi dan massa efektif serta membedakan mobilitas dalam bidang dari mobilitas luar bidang.</p>
  <h4>Poin bahasan</h4><p>Dalam model Drude, mobilitas bergantung pada waktu relaksasi dan massa efektif, sehingga perubahan hamburan atau dispersi pita dapat menghasilkan mobilitas berbeda menurut arah kristal. Pada bahan berlapis, transport tegak lurus lapisan juga dipengaruhi kopling antarlapisan dan tidak dapat disimpulkan hanya dari mobilitas dalam bidang (Ashcroft &amp; Mermin, 1976, Ch. 25).</p>
  <h4>Definisi &amp; notasi</h4><p>mu adalah mobilitas dalam meter persegi per volt detik, e adalah muatan elementer sebesar 1.602176634 × 10^-19 coulomb, tau adalah waktu relaksasi dalam sekon, dan m* adalah massa efektif dalam kilogram.</p>
  <h4>Rumus &amp; prosedur</h4><p>mu = e tau/m*. Langkah 1: ubah tau dan m* ke sekon dan kilogram, lalu substitusikan e, tau, dan m*. Langkah 2: evaluasi hasilnya dalam meter persegi per volt detik dan nyatakan arah kristal yang diwakili parameter tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk tau = 2.00 × 10^-14 sekon dan m* = 2m_e, dengan m_e = 9.1093837 × 10^-31 kilogram, mu = (1.602176634 × 10^-19 × 2.00 × 10^-14)/(2 × 9.1093837 × 10^-31) = 1.76 × 10^-3 meter persegi per volt detik. Latihan: jika tau tetap dan m* = m_e, hitung mu (Jawaban: 3.52 × 10^-3 meter persegi per volt detik).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan hanya memakai model mobilitas logam berlapis dan tidak membahas resistivitas semikonduktor yang menjadi cakupan cabang Semikonduktor.</p>
  <h4>Keterkaitan</h4><p>Subbab ini meneruskan 13A dan mengantar ke 13C tentang anomali transport ketika terbentuk gelombang kerapatan muatan.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum adalah menyimpulkan mobilitas luar bidang hanya dari nilai mobilitas dalam bidang tanpa mengukur atau memodelkan kopling antarlapisan.</p>
  </details>
  <details>
  <summary><h3>C. Transisi logam-insulator dan gelombang kerapatan muatan (CDW)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada perubahan resistivitas saat transisi terkait CDW dan cara mengukur besar perubahan tersebut tanpa menganggap satu bentuk kurva berlaku universal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung perubahan relatif resistivitas sebelum dan sesudah transisi serta mengidentifikasi anomali transport yang perlu diuji terhadap bukti struktural atau termodinamika.</p>
  <h4>Poin bahasan</h4><p>CDW adalah modulasi periodik kerapatan muatan yang dapat mengubah hamburan dan struktur pita, sehingga resistivitas dapat menunjukkan anomali di sekitar suhu transisi. Kenaikan resistivitas saja tidak cukup untuk membuktikan transisi logam-insulator atau keberadaan CDW karena pengaruh lain juga dapat menghasilkan perubahan transport (Ashcroft &amp; Mermin, 1976, Ch. 25).</p>
  <h4>Definisi &amp; notasi</h4><p>rho_atas dan rho_bawah adalah resistivitas sebelum dan sesudah transisi dalam ohm meter; delta_rho/rho_atas adalah perubahan relatif tak berdimensi; T_CDW adalah suhu karakteristik transisi dalam kelvin.</p>
  <h4>Rumus &amp; prosedur</h4><p>perubahan relatif = (rho_bawah - rho_atas)/rho_atas × 100 persen. Langkah 1: tentukan resistivitas pada dua suhu yang mewakili sisi berbeda dari anomali dan pertahankan geometri serta arah ukur yang sama. Langkah 2: masukkan kedua nilai ke persamaan dan kalikan rasio dengan 100 persen.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika rho_atas = 2.0 × 10^-6 ohm meter dan rho_bawah = 3.0 × 10^-6 ohm meter, perubahan relatif = [(3.0 × 10^-6 - 2.0 × 10^-6)/(2.0 × 10^-6)] × 100 persen = 50 persen. Latihan: jika rho_atas = 4.0 × 10^-6 dan rho_bawah = 3.0 × 10^-6 ohm meter, tentukan perubahan relatif (Jawaban: -25 persen).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas anomali transport yang berkaitan dengan CDW pada bahan konduktif dan tidak membahas resistivitas semikonduktor yang menjadi cakupan cabang Semikonduktor.</p>
  <h4>Keterkaitan</h4><p>Subbab ini meneruskan 13B dan mendahului 13D tentang resistivitas lembaran graphene.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum adalah menyatakan setiap lonjakan resistivitas sebagai bukti CDW tanpa konfirmasi independen atas keteraturan periodik muatan.</p>
  </details>
  <details>
  <summary><h3>D. Resistivitas lembaran (sheet resistance R_s) pada graphene</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada hubungan antara resistivitas tiga dimensi, ketebalan efektif, dan resistansi per lembar pada graphene.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung R_s dari kerapatan pembawa muatan dan mobilitas menggunakan model konduksi lembaran.</p>
  <h4>Poin bahasan</h4><p>Resistansi lembaran R_s dinyatakan dalam ohm per persegi dan untuk lembaran homogen sama dengan resistivitas dikalikan kebalikan ketebalan efektif. Dalam pendekatan satu jenis pembawa, konduktansi lembaran adalah e n_s mu, dengan n_s sebagai kerapatan pembawa per luas (Simon, 2013, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>R_s adalah resistansi lembaran dalam ohm per persegi; rho adalah resistivitas dalam ohm meter; t adalah ketebalan efektif dalam meter; n_s adalah kerapatan pembawa dalam meter pangkat minus dua; mu adalah mobilitas dalam meter persegi per volt detik.</p>
  <h4>Rumus &amp; prosedur</h4><p>R_s = rho/t = 1/(e n_s mu). Langkah 1: gunakan n_s dalam meter pangkat minus dua dan mu dalam meter persegi per volt detik agar e n_s mu menghasilkan siemens. Langkah 2: ambil kebalikan konduktansi lembaran untuk memperoleh R_s dalam ohm per persegi.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n_s = 1.00 × 10^16 meter pangkat minus dua dan mu = 0.500 meter persegi per volt detik, R_s = 1/(1.602176634 × 10^-19 × 1.00 × 10^16 × 0.500) = 1.248 × 10^3 ohm per persegi. Latihan: jika n_s tetap dan mu = 1.00 meter persegi per volt detik, hitung R_s (Jawaban: 624 ohm per persegi).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan terbatas pada konduksi lembaran graphene dan tidak membahas resistivitas semikonduktor yang menjadi cakupan cabang Semikonduktor.</p>
  <h4>Keterkaitan</h4><p>Subbab ini meneruskan 13C dan mendahului 13E tentang pengukuran tensor resistivitas pada kristal tunggal anisotropik.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum adalah menyamakan ohm per persegi dengan ohm tanpa menyebut geometri lembaran yang mendasari pengukuran.</p>
  </details>
  <details>
  <summary><h3>E. Pengukuran tensor resistivitas pada kristal tunggal anisotropik</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pengukuran komponen tensor resistivitas dengan orientasi sampel dan arah arus yang terdefinisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memperoleh satu komponen diagonal tensor resistivitas dari medan listrik dan rapat arus pada arah utama kristal.</p>
  <h4>Poin bahasan</h4><p>Hubungan lokal antara medan listrik dan rapat arus ditulis E_i = jumlah_j rho_ij J_j, dengan rho_ij sebagai komponen tensor resistivitas. Pada sumbu utama kristal anisotropik, tensor dapat dinyatakan diagonal, tetapi salah orientasi sampel dapat mencampurkan kontribusi komponen dan merusak interpretasi pengukuran (Kittel, 2005, Ch. 5).</p>
  <h4>Definisi &amp; notasi</h4><p>E_i adalah komponen medan listrik dalam volt per meter; J_j adalah komponen rapat arus dalam ampere per meter persegi; rho_ij adalah komponen tensor resistivitas dalam ohm meter; i dan j menandai arah koordinat kristal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk arus sejajar sumbu utama x dan komponen silang yang diabaikan, rho_xx = E_x/J_x. Langkah 1: ukur E_x sepanjang sumbu x kristal dan tentukan J_x = I/A menggunakan arus I dalam ampere serta luas penampang A dalam meter persegi. Langkah 2: bagi E_x dengan J_x dan periksa bahwa hasilnya berdimensi ohm meter.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika E_x = 2.00 × 10^-3 volt per meter dan J_x = 1.00 × 10^3 ampere per meter persegi, rho_xx = (2.00 × 10^-3)/(1.00 × 10^3) = 2.00 × 10^-6 ohm meter. Latihan: untuk E_x = 3.00 × 10^-3 volt per meter dan J_x = 1.00 × 10^3 ampere per meter persegi, tentukan rho_xx (Jawaban: 3.00 × 10^-6 ohm meter).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas pengukuran tensor pada kristal tunggal logam anisotropik dan tidak membahas resistivitas semikonduktor yang menjadi cakupan cabang Semikonduktor.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menutup Bab 13 setelah 13D dengan menghubungkan anisotropi lembaran dan pengukuran komponen tensor pada kristal tunggal.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum adalah memakai luas penampang yang tegak lurus arah lain dari arah arus saat menghitung rapat arus J_x.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Analisis Data Eksperimen Kurva rho(T)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membatasi analisis pada pemodelan kurva resistivitas logam rho(T), identifikasi ciri suhu, estimasi panjang bebas rata-rata, dan propagasi ketidakpastian geometri sampel.</p>
  <details>
  <summary><h3>A. Memisahkan rho_0, Komponen T^5, dan Gradien Linear</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas pemisahan resistivitas residual, suku T^5 suhu rendah, dan kontribusi linear melalui pencocokan data rho(T) pada rentang suhu yang dinyatakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mencocokkan model tiga suku pada data terukur dan melaporkan rho_0, koefisien T^5, serta koefisien linear beserta satuannya.</p>
  <h4>Poin bahasan</h4><p>Gunakan model rho(T) = rho_0 + aT^5 + bT hanya pada rentang yang mendukung pendekatan tersebut, dan periksa korelasi parameter karena suku-suku dapat saling menyerupai pada rentang suhu sempit. Untuk contoh koefisien yang ditetapkan, pada T = 10, 20, dan 30 K model menghasilkan 2,101; 2,232; dan 2,543 mikroohm cm. (Kittel, 2005, Ch. 5)</p>
  <h4>Definisi &amp; notasi</h4><p>rho adalah resistivitas dalam ohm m atau mikroohm cm; rho_0 adalah resistivitas residual pada T = 0 dalam satuan yang sama; a bersatuan resistivitas per K^5; b adalah gradien resistivitas terhadap suhu dalam ohm m/K atau mikroohm cm/K; T adalah suhu dalam K.</p>
  <h4>Rumus &amp; prosedur</h4><p>rho(T) = rho_0 + aT^5 + bT. Langkah 1: tetapkan rentang suhu dan satuan, lalu siapkan nilai rho(T) beserta ketidakpastiannya. Langkah 2: lakukan pencocokan kuadrat terkecil berbobot untuk memperoleh rho_0, a, dan b, lalu periksa residual terhadap T.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk data model dengan rho_0 = 2 mikroohm cm, a = 1,0 x 10^-7 mikroohm cm/K^5, dan b = 0,010 mikroohm cm/K, pada 20 K diperoleh rho = 2 + 0,032 + 0,200 = 2,232 mikroohm cm. Latihan: hitung rho pada 10 K untuk parameter yang sama. (Jawaban: 2,101 mikroohm cm)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas resistivitas semikonduktor yang menjadi cakupan cabang Semikonduktor.</p>
  <h4>Keterkaitan</h4><p>Subbab 14A menyiapkan parameterisasi kurva yang dilanjutkan dengan model fonon Bloch-Grüneisen pada 14B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap koefisien a dan b dapat ditentukan dengan andal dari rentang suhu sempit tanpa memeriksa korelasi parameter menghasilkan pemisahan komponen yang tidak stabil.</p>
  </details>
  <details>
  <summary><h3>B. Fitting Non-linear Bloch-Grüneisen untuk Mengekstrak Theta_D</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan pencocokan non-linear fungsi Bloch-Grüneisen pada data resistivitas fonon untuk memperoleh suhu Debye efektif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menyatakan fungsi yang dicocokkan, menetapkan parameter bebas, dan memperoleh Theta_D melalui minimisasi residual berbobot.</p>
  <h4>Poin bahasan</h4><p>Untuk hamburan fonon pada logam, bentuk Bloch-Grüneisen memuat integral suhu-tereduksi dan Theta_D, sehingga pencocokan langsung perlu mencakup rentang suhu yang informatif terhadap kelengkungan kurva. Nilai hasil fit harus dilaporkan bersama rentang data, model latar yang dipakai, dan ketidakpastian parameter. (Ashcroft &amp; Mermin, 1976, Ch. 25)</p>
  <h4>Definisi &amp; notasi</h4><p>rho_ph adalah kontribusi resistivitas fonon dalam ohm m; rho_0 adalah resistivitas residual dalam ohm m; A adalah amplitudo dengan satuan yang membuat hasil integral berunit ohm m; Theta_D adalah suhu Debye dalam K; T adalah suhu dalam K; x adalah variabel integrasi tanpa satuan.</p>
  <h4>Rumus &amp; prosedur</h4><p>rho(T) = rho_0 + A(T/Theta_D)^5 integral dari 0 sampai Theta_D/T atas [x^5/((exp(x)-1)(1-exp(-x)))] dx. Langkah 1: evaluasi integral secara numerik untuk setiap T dan tebakan parameter rho_0, A, serta Theta_D. Langkah 2: minimalkan jumlah kuadrat residual berbobot terhadap data untuk memperoleh parameter terbaik dan ketidakpastiannya.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk uji alur, buat data sintetis tanpa derau langsung dari persamaan dengan Theta_D = 300 K, rho_0 = 1,0 mikroohm cm, dan amplitudo A = 1,0 mikroohm cm; pencocokan terhadap data sintetis identik dengan model tersebut mengembalikan Theta_D = 300 K. Latihan: sebutkan satu pemeriksaan yang perlu dilakukan setelah fit. (Jawaban: periksa residual terhadap suhu untuk pola sistematis)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas resistivitas semikonduktor yang menjadi cakupan cabang Semikonduktor.</p>
  <h4>Keterkaitan</h4><p>Subbab 14B memakai kerangka pemodelan kurva dari 14A dan menyediakan model latar untuk pemeriksaan turunan pada 14C.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan bentuk pendekatan suhu rendah T^5 pada seluruh rentang suhu alih-alih mengevaluasi integral Bloch-Grüneisen dapat menggeser nilai Theta_D hasil fit.</p>
  </details>
  <details>
  <summary><h3>C. Mendeteksi Minimum Kondo atau Transisi Superkonduktor dari d rho/dT</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan penggunaan turunan numerik dan kurva resistivitas untuk menandai minimum resistivitas yang konsisten dengan upturn Kondo atau penurunan tajam saat transisi superkonduktor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung turunan beda terpusat dan mengidentifikasi perubahan tanda atau penurunan tajam tanpa menyamakan keduanya sebagai bukti tunggal mekanisme tertentu.</p>
  <h4>Poin bahasan</h4><p>Perubahan tanda d rho/dT di sekitar minimum menandai titik balik kurva, sedangkan transisi superkonduktor tampak sebagai penurunan resistivitas yang tajam menuju nol dalam batas resolusi pengukuran. Turunan memperbesar derau, sehingga identifikasi perlu dibandingkan dengan kurva rho(T) mentah dan prosedur penghalusan yang dilaporkan. (Simon, 2013, Ch. 2)</p>
  <h4>Definisi &amp; notasi</h4><p>rho adalah resistivitas dalam mikroohm cm; T adalah suhu dalam K; d rho/dT adalah gradien dalam mikroohm cm/K; beda terpusat memakai titik suhu di kedua sisi titik evaluasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>(d rho/dT)_i ≈ [rho(T_i + deltaT) - rho(T_i - deltaT)]/(2 deltaT). Langkah 1: hitung beda terpusat pada titik-titik suhu berjarak diketahui. Langkah 2: cari perubahan tanda di sekitar minimum dan cari penurunan tajam menuju rho mendekati nol sebagai kandidat transisi, lalu verifikasi pada kurva mentah.</p>
  <h4>Contoh &amp; latihan</h4><p>Data rho pada T = 2, 3, 4, 5, 6 K berturut-turut 12,4; 12,0; 11,8; 12,0; 12,4 mikroohm cm memberi turunan di 3 K sebesar (11,8 - 12,4)/(4 - 2) = -0,30 mikroohm cm/K dan di 5 K sebesar (12,4 - 11,8)/(6 - 4) = +0,30 mikroohm cm/K, sehingga minimum berada di sekitar 4 K. Latihan: berapa turunan beda terpusat di 4 K? (Jawaban: 0 mikroohm cm/K)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas resistivitas semikonduktor yang menjadi cakupan cabang Semikonduktor.</p>
  <h4>Keterkaitan</h4><p>Subbab 14C menggunakan kurva hasil analisis 14A atau 14B, lalu 14D menghubungkan resistivitas terukur dengan skala transport elektron.</p>
  <h4>Kesalahan umum</h4><p>Mengartikan perubahan tanda turunan sebagai bukti tunggal efek Kondo tanpa menyingkirkan artefak kontak atau ketidakstabilan suhu merupakan kesimpulan yang tidak memadai.</p>
  </details>
  <details>
  <summary><h3>D. Mengestimasi Panjang Bebas Rata-rata l dari rho dan Data Fermi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menerapkan model Drude untuk mengestimasi panjang bebas rata-rata elektron dari resistivitas dan parameter Fermi yang diketahui.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung l dalam meter dari rho, kerapatan pembawa, dan kecepatan Fermi serta menyatakan asumsi modelnya.</p>
  <h4>Poin bahasan</h4><p>Dalam model Drude isotropik, waktu relaksasi diperoleh dari resistivitas dan kerapatan pembawa, lalu dikalikan dengan kecepatan Fermi untuk menghasilkan panjang bebas rata-rata. Estimasi ini bergantung pada asumsi satu jenis pembawa dan parameter Fermi yang sesuai dengan material. (Ashcroft &amp; Mermin, 1976, Ch. 25)</p>
  <h4>Definisi &amp; notasi</h4><p>l adalah panjang bebas rata-rata dalam m; rho adalah resistivitas dalam ohm m; m_e adalah massa elektron dalam kg; v_F adalah kecepatan Fermi dalam m/s; n adalah kerapatan pembawa dalam m^-3; e adalah muatan elementer dalam C; tau adalah waktu relaksasi dalam s.</p>
  <h4>Rumus &amp; prosedur</h4><p>rho = m_e/(n e^2 tau) dan l = v_F tau, sehingga l = m_e v_F/(n e^2 rho). Langkah 1: ubah rho, n, dan v_F ke satuan SI serta hitung tau = m_e/(n e^2 rho). Langkah 2: hitung l = v_F tau dan laporkan asumsi model Drude.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan m_e = 9,109 x 10^-31 kg, v_F = 1,57 x 10^6 m/s, n = 8,5 x 10^28 m^-3, e = 1,602 x 10^-19 C, dan rho = 1,7 x 10^-8 ohm m, diperoleh l = m_e v_F/(n e^2 rho) = 3,86 x 10^-8 m, atau 38,6 nm. Latihan: nyatakan l dalam nm dengan pembulatan ke satu angka penting. (Jawaban: 40 nm)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas resistivitas semikonduktor yang menjadi cakupan cabang Semikonduktor.</p>
  <h4>Keterkaitan</h4><p>Subbab 14D memakai rho dari analisis 14A sampai 14C dan hasilnya perlu disertai ketidakpastian geometri yang dibahas pada 14E.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan rho dalam mikroohm cm langsung ke rumus SI tanpa mengubahnya menjadi ohm m menyebabkan panjang bebas rata-rata meleset dengan faktor 10^8.</p>
  </details>
  <details>
  <summary><h3>E. Melaporkan Ketidakpastian Dimensi Geometri Sampel (t, w, L)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas pengaruh ketidakpastian ketebalan, lebar, dan jarak antarkontak terhadap resistivitas yang dihitung dari resistansi sampel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung rho dari R, t, w, dan L serta mempropagasikan ketidakpastian independen ke hasil dalam satuan SI.</p>
  <h4>Poin bahasan</h4><p>Untuk sampel berbentuk balok dengan arus sepanjang L dan luas penampang t kali w, resistivitas diperoleh dari resistansi terukur dikalikan luas penampang dan dibagi panjang. Ketidakpastian relatif independen pada R, t, w, dan L digabungkan dengan penjumlahan kuadrat ketidakpastian relatif. (Kittel, 2005, Ch. 5)</p>
  <h4>Definisi &amp; notasi</h4><p>rho adalah resistivitas dalam ohm m; R adalah resistansi dalam ohm; t adalah ketebalan dalam m; w adalah lebar dalam m; L adalah jarak antarkontak dalam m; u_x adalah ketidakpastian baku besaran x.</p>
  <h4>Rumus &amp; prosedur</h4><p>rho = Rtw/L dan [u_rho/rho]^2 = [u_R/R]^2 + [u_t/t]^2 + [u_w/w]^2 + [u_L/L]^2. Langkah 1: ubah R, t, w, L, dan ketidakpastiannya ke satuan SI, lalu hitung rho. Langkah 2: hitung ketidakpastian relatif gabungan dengan persamaan dan kalikan hasilnya dengan rho untuk memperoleh u_rho.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk R = 1,00 ohm, t = 0,100 mm dengan u_t = 0,002 mm, w = 1,00 mm dengan u_w = 0,01 mm, dan L = 10,0 mm dengan u_L = 0,1 mm, rho = 1,00 x 10^-5 ohm m. Jika u_R = 0,01 ohm, ketidakpastian relatif gabungan = akar(0,01^2 + 0,02^2 + 0,01^2 + 0,01^2) = 0,0265, sehingga u_rho = 2,65 x 10^-7 ohm m. Latihan: laporkan hasil dalam bentuk rho ± u_rho. (Jawaban: (1,000 ± 0,027) x 10^-5 ohm m)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas resistivitas semikonduktor yang menjadi cakupan cabang Semikonduktor.</p>
  <h4>Keterkaitan</h4><p>Subbab 14E melengkapi hasil resistivitas pada 14A sampai 14D dengan ketidakpastian geometri sampel.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan ketidakpastian L atau mencampur satuan milimeter dan meter dalam rho = Rtw/L menghasilkan nilai dan ketidakpastian resistivitas yang keliru.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Studi Kasus Terhitung: Tembaga (Cu) dari 4 K ke 300 K</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghitung besaran transport elektron dan dampak praktis resistivitas tembaga dari suhu kriogenik hingga suhu ruang dengan model logam sederhana serta asumsi yang dinyatakan eksplisit.</p>
  <details>
  <summary><h3>A. Menghitung waktu relaksasi tau tembaga pada suhu ruang</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada penaksiran waktu relaksasi elektron tembaga pada 300 K menggunakan model Drude dan resistivitas bulk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung tau dalam sekurang-kurangnya dua angka penting dari resistivitas, kerapatan elektron, dan massa elektron.</p>
  <h4>Poin bahasan</h4><p>Untuk tembaga pada 300 K, gunakan resistivitas 1,68 × 10⁻⁸ ohm meter dan kerapatan elektron konduksi 8,47 × 10²⁸ per meter kubik, dengan pendekatan satu elektron konduksi per atom. Waktu relaksasi Drude merupakan waktu efektif antara tumbukan yang mengubah momentum elektron, bukan waktu lintasan bebas tanpa hamburan (Kittel, 2005, Ch. 5).</p>
  <h4>Definisi &amp; notasi</h4><p>tau adalah waktu relaksasi dalam sekon; rho adalah resistivitas dalam ohm meter; n adalah kerapatan elektron dalam per meter kubik; e adalah muatan elementer 1,602 × 10⁻¹⁹ coulomb; m_e adalah massa elektron 9,109 × 10⁻³¹ kilogram.</p>
  <h4>Rumus &amp; prosedur</h4><p>tau = m_e / (n e² rho). Langkah 1: hitung n e² rho dengan satuan kilogram per sekon. Langkah 2: bagi m_e dengan hasil itu untuk memperoleh tau dalam sekon.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: tau = (9,109 × 10⁻³¹) / [(8,47 × 10²⁸)(1,602 × 10⁻¹⁹)²(1,68 × 10⁻⁸)] = 2,49 × 10⁻¹⁴ sekon. Latihan: jika rho = 2,00 × 10⁻⁸ ohm meter dengan n tetap, hitung tau (Jawaban: 2,09 × 10⁻¹⁴ sekon).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan ini memakai model Drude dan nilai bulk sekitar 300 K, bukan uraian rinci hamburan pada permukaan, cacat, atau batas butir.</p>
  <h4>Keterkaitan</h4><p>Subbab ini membuka rangkaian hitungan dan menjadi dasar bagi 15B yang memakai tau untuk menaksir panjang bebas rata-rata.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah memasukkan rho dalam mikro-ohm meter tanpa mengubahnya menjadi ohm meter sehingga tau meleset enam orde besaran.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung panjang bebas rata-rata l terhadap jarak antar atom</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada panjang bebas rata-rata elektron tembaga pada 300 K dan perbandingannya dengan jarak tetangga terdekat dalam kisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung l dalam meter dan nanometer serta menyatakan perbandingannya terhadap jarak antar atom sebagai rasio tak berdimensi.</p>
  <h4>Poin bahasan</h4><p>Dalam pendekatan elektron bebas, panjang bebas rata-rata diperoleh dari kecepatan Fermi dikalikan waktu relaksasi, dengan kecepatan Fermi tembaga sekitar 1,57 × 10⁶ meter per sekon. Jarak tetangga terdekat tembaga berstruktur kubik berpusat muka sekitar 0,256 nanometer, sehingga perbandingan l terhadap jarak ini hanya pembanding skala, bukan jumlah tumbukan pasti (Ashcroft &amp; Mermin, 1976, Ch. 25).</p>
  <h4>Definisi &amp; notasi</h4><p>l adalah panjang bebas rata-rata dalam meter; v_F adalah kecepatan Fermi dalam meter per sekon; tau adalah waktu relaksasi dalam sekon; d_nn adalah jarak tetangga terdekat dalam meter.</p>
  <h4>Rumus &amp; prosedur</h4><p>l = v_F tau dan N = l / d_nn. Langkah 1: kalikan v_F dengan tau dari 15A untuk memperoleh l. Langkah 2: ubah d_nn ke meter lalu bagi l dengan d_nn untuk memperoleh N.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: l = (1,57 × 10⁶)(2,49 × 10⁻¹⁴) = 3,91 × 10⁻⁸ meter = 39,1 nanometer; N = 39,1 / 0,256 = 153. Latihan: jika tau = 2,00 × 10⁻¹⁴ sekon dengan v_F sama, hitung l (Jawaban: 31,4 nanometer).</p>
  <h4>Batas Cakupan</h4><p>Perbandingan ini hanya menilai skala panjang pada tembaga logam dan tidak membahas transport pada semikonduktor yang menjadi cakupan cabang Semikonduktor.</p>
  <h4>Keterkaitan</h4><p>Subbab 15A menyediakan tau untuk hitungan ini, sedangkan 15C beralih dari skala mikroskopik ke kemurnian tembaga.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah memakai kecepatan termal sebagai pengganti v_F dalam rumus l = v_F tau untuk logam degenerat.</p>
  </details>
  <details>
  <summary><h3>C. Membandingkan RRR tembaga industri (100) vs tembaga OFHC ultra-murni (1000)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada arti rasio resistivitas residual dan estimasi resistivitas suhu rendah untuk dua mutu tembaga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung resistivitas 4 K perkiraan dari rho pada 300 K dan RRR untuk kedua mutu tembaga.</p>
  <h4>Poin bahasan</h4><p>RRR didefinisikan sebagai perbandingan resistivitas pada 300 K terhadap resistivitas residual pada suhu rendah, dan dalam contoh ini suhu rendah ditetapkan 4 K. Dengan rho pada 300 K sebesar 1,68 × 10⁻⁸ ohm meter, nilai RRR yang lebih besar menghasilkan resistivitas residual perkiraan lebih kecil, tetapi nilai aktual bergantung pada kemurnian dan cacat sampel (Kittel, 2005, Ch. 5).</p>
  <h4>Definisi &amp; notasi</h4><p>RRR adalah rasio tak berdimensi rho_300K/rho_4K; rho_300K dan rho_4K masing-masing adalah resistivitas pada 300 K dan 4 K dalam ohm meter; OFHC berarti tembaga bebas oksigen dengan konduktivitas tinggi.</p>
  <h4>Rumus &amp; prosedur</h4><p>RRR = rho_300K / rho_4K, sehingga rho_4K = rho_300K / RRR. Langkah 1: tetapkan rho_300K = 1,68 × 10⁻⁸ ohm meter. Langkah 2: bagi nilai itu dengan RRR masing-masing mutu.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: tembaga industri dengan RRR 100 memiliki rho_4K perkiraan 1,68 × 10⁻¹⁰ ohm meter; OFHC ultra-murni dengan RRR 1000 memiliki rho_4K perkiraan 1,68 × 10⁻¹¹ ohm meter, sepuluh kali lebih kecil. Latihan: hitung rho_4K untuk RRR 200 (Jawaban: 8,40 × 10⁻¹¹ ohm meter).</p>
  <h4>Batas Cakupan</h4><p>Estimasi ini menganggap rho_300K sama untuk kedua sampel dan memakai RRR sebagai pendekatan, bukan data pengukuran sampel tertentu.</p>
  <h4>Keterkaitan</h4><p>Subbab 15B membahas panjang bebas rata-rata, sedangkan 15D memakai koefisien suhu untuk menghitung perubahan resistansi kabel.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah menafsirkan RRR 100 sebagai resistivitas suhu rendah 100 kali lebih besar, padahal resistivitas residualnya kira-kira 100 kali lebih kecil daripada rho_300K.</p>
  </details>
  <details>
  <summary><h3>D. Menaksir perubahan resistansi kabel Cu saat suhu naik 50 K</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada perubahan resistansi kabel tembaga ketika suhu naik dari 20 °C menjadi 70 °C dengan pendekatan linear di sekitar suhu ruang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung resistansi akhir, perubahan relatif, dan perubahan resistansi absolut dari koefisien suhu tembaga.</p>
  <h4>Poin bahasan</h4><p>Untuk rentang suhu moderat di sekitar suhu ruang, koefisien suhu resistansi tembaga dapat diperkirakan 0,00393 per kelvin. Model linear mengasumsikan geometri kabel tetap dan tidak menggambarkan perubahan sifat secara presisi pada seluruh rentang suhu (Simon, 2013, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>R_0 adalah resistansi awal dalam ohm; R_T adalah resistansi pada suhu akhir dalam ohm; alpha adalah koefisien suhu dalam per kelvin; delta T adalah perubahan suhu dalam kelvin.</p>
  <h4>Rumus &amp; prosedur</h4><p>R_T = R_0[1 + alpha delta T]. Langkah 1: hitung faktor perubahan 1 + alpha delta T. Langkah 2: kalikan faktor itu dengan R_0 untuk mendapatkan R_T dan kurangkan R_0 untuk memperoleh perubahan resistansi.</p>
  <h4>Contoh &amp; latihan</h4><p></p>
  <h4>Batas Cakupan</h4><p>Model ini tidak menghitung pemuaian panjang, perubahan luas penampang, atau koefisien suhu yang berubah di luar pendekatan rentang moderat sekitar suhu ruang.</p>
  <h4>Keterkaitan</h4><p>Subbab 15C membandingkan kemurnian pada suhu rendah, sedangkan 15E menerapkan resistansi untuk menghitung rugi daya Joule.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah memasukkan 50 °C sebagai suhu akhir, bukan menggunakan selisih suhu 50 K dalam persamaan perubahan resistansi.</p>
  </details>
  <details>
  <summary><h3>E. Mengevaluasi rugi daya Joule pada kawat transmisi suhu ruang vs kriogenik</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada perbandingan daya Joule untuk kawat tembaga yang sama pada 300 K dan 4 K dengan arus tetap serta asumsi nilai RRR tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung resistansi kawat dari resistivitas dan geometri, lalu membandingkan daya pada arus tetap di dua suhu.</p>
  <h4>Poin bahasan</h4><p>Pada arus tetap, daya Joule adalah I²R, sehingga perbandingan daya sama dengan perbandingan resistansi kawat jika panjang dan luas penampang tidak berubah. Untuk ilustrasi kriogenik digunakan rho_4K = rho_300K/RRR bagi OFHC dengan RRR 1000, sesuai pendekatan subbab 15C (Kittel, 2005, Ch. 5).</p>
  <h4>Definisi &amp; notasi</h4><p>P adalah daya dalam watt; I adalah arus dalam ampere; R adalah resistansi dalam ohm; rho adalah resistivitas dalam ohm meter; L adalah panjang kawat dalam meter; A adalah luas penampang dalam meter persegi.</p>
  <h4>Rumus &amp; prosedur</h4><p>P = I²R dan R = rho L/A, sehingga P = I² rho L/A. Langkah 1: hitung R pada tiap suhu menggunakan L dan A yang sama. Langkah 2: kalikan setiap R dengan I² untuk memperoleh daya dan bandingkan hasilnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: kawat sepanjang 1,00 meter dengan luas penampang 1,00 × 10⁻⁶ meter persegi membawa arus 10,0 ampere; pada 300 K, R = 1,68 × 10⁻² ohm dan P = 1,68 watt. Untuk OFHC dengan RRR 1000 pada 4 K, rho = 1,68 × 10⁻¹¹ ohm meter, R = 1,68 × 10⁻⁵ ohm, dan P = 1,68 × 10⁻³ watt, seribu kali lebih kecil; latihan: hitung P pada 4 K untuk arus 5,00 ampere (Jawaban: 4,20 × 10⁻⁴ watt).</p>
  <h4>Batas Cakupan</h4><p>Perbandingan menganggap arus, panjang, dan luas penampang tetap serta tidak menghitung energi untuk mendinginkan kawat atau perpindahan panas ke lingkungan.</p>
  <h4>Keterkaitan</h4><p>Subbab 15D menghitung kenaikan resistansi saat pemanasan, sedangkan subbab ini menutup Bab 15 dengan perbandingan rugi daya suhu ruang dan kriogenik.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah membandingkan daya pada arus tetap dengan rumus V²/R, padahal pada kondisi yang dinyatakan daya harus dihitung dengan I²R.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Kesalahan Umum dalam Memahami Resistivitas Logam</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedakan mekanisme hamburan elektron-fonon, batas pendekatan suhu, artefak pengukuran, dan pengaruh pengotor dalam resistivitas logam, tanpa membahas teori rinci superkonduktivitas.</p>
  <details>
  <summary><h3>A. Menganggap elektron bertumbukan langsung dengan tiap ion kisi statis</h3></summary>
  <p><strong>Catatan:</strong> Fokusnya adalah membetulkan gambaran klasik bahwa elektron menghantam ion diam, dengan menjelaskan peran getaran kisi dan hamburan elektron-fonon dalam logam nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membedakan hamburan oleh fonon dari tumbukan geometris dengan ion statis serta menghitung waktu relaksasi dan lintasan bebas rata-rata dari resistivitas.</p>
  <h4>Poin bahasan</h4><p>Dalam model Drude, resistivitas berkaitan dengan waktu relaksasi rata-rata elektron, sedangkan hamburan elektron-fonon muncul dari interaksi elektron dengan getaran kisi, bukan dari rangkaian tumbukan terhadap ion yang selalu diam. Pada suhu rendah, populasi fonon berkurang sehingga kontribusi hamburan fonon melemah, sementara cacat dan pengotor tetap dapat menghasilkan resistivitas residu (Kittel, 2005, Ch. 5).</p>
  <h4>Definisi &amp; notasi</h4><p>ρ adalah resistivitas dalam ohm meter; m adalah massa elektron dalam kilogram; n adalah konsentrasi elektron dalam meter pangkat minus tiga; e adalah muatan elementer dalam coulomb; τ adalah waktu relaksasi dalam sekon; vF adalah kecepatan Fermi dalam meter per sekon; ℓ adalah lintasan bebas rata-rata dalam meter.</p>
  <h4>Rumus &amp; prosedur</h4><p>ρ = m/(n e² τ) dan ℓ = vF τ. Langkah 1: hitung τ = m/(n e²ρ). Langkah 2: hitung ℓ = vFτ.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk tembaga dengan ρ = 1,68 × 10⁻⁸ ohm meter, n = 8,5 × 10²⁸ meter pangkat minus tiga, m = 9,109 × 10⁻³¹ kilogram, e = 1,602 × 10⁻¹⁹ coulomb, dan vF = 1,57 × 10⁶ meter per sekon, diperoleh τ = 2,49 × 10⁻¹⁴ sekon dan ℓ = 3,91 × 10⁻⁸ meter. Latihan: jika τ = 5,0 × 10⁻¹⁴ sekon dan vF = 1,0 × 10⁶ meter per sekon, tentukan ℓ (Jawaban: 5,0 × 10⁻⁸ meter).</p>
  <h4>Batas Cakupan</h4><p>Cakupan dibatasi pada gambaran hamburan di logam dan tidak membahas resistivitas semikonduktor yang menjadi cakupan cabang Semikonduktor.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menjadi landasan untuk 16B, yang membahas keterbatasan pendekatan linear terhadap suhu.</p>
  <h4>Kesalahan umum</h4><p>Menganggap ion kisi selalu diam mengabaikan bahwa getaran termal kisi menyediakan fonon yang menghamburkan elektron.</p>
  </details>
  <details>
  <summary><h3>B. Memakai rumus linear TCR pada suhu kriogenik di bawah Theta_D</h3></summary>
  <p><strong>Catatan:</strong> Fokusnya adalah membatasi penggunaan koefisien suhu resistansi linear pada rentang suhu tempat hamburan fonon dan kontribusi residu mengubah perilaku resistivitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung perubahan resistivitas dengan pendekatan linear pada rentang terbatas dan mengenali bahwa pendekatan itu tidak berlaku otomatis jauh di bawah suhu Debye.</p>
  <h4>Poin bahasan</h4><p>Koefisien suhu resistivitas yang ditentukan dekat suhu ruang dapat digunakan sebagai pendekatan lokal, bukan sebagai hukum universal pada semua suhu. Pada suhu rendah, kontribusi fonon pada logam sederhana dapat berubah tajam dan mengikuti perilaku pangkat suhu, sehingga resistivitas residu perlu diperhitungkan (Ashcroft &amp; Mermin, 1976, Ch. 25).</p>
  <h4>Definisi &amp; notasi</h4><p>ρ(T) adalah resistivitas pada suhu T dalam ohm meter; ρ(T₀) adalah resistivitas pada suhu acuan T₀; α adalah koefisien suhu resistivitas dalam kelvin pangkat minus satu; T dan T₀ adalah suhu dalam kelvin; ΘD adalah suhu Debye dalam kelvin.</p>
  <h4>Rumus &amp; prosedur</h4><p>ρ(T) ≈ ρ(T₀)[1 + α(T − T₀)]. Langkah 1: hitung ΔT = T − T₀ dan pastikan rentang suhu dekat dengan T₀. Langkah 2: hitung ρ(T) memakai α yang sesuai untuk rentang tersebut, bukan dengan ekstrapolasi tanpa validasi ke suhu kriogenik.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk tembaga, ambil ρ(20 °C) = 1,68 × 10⁻⁸ ohm meter dan α = 3,93 × 10⁻³ kelvin pangkat minus satu. Pada 30 °C, ΔT = 10 K sehingga ρ ≈ 1,68 × 10⁻⁸ × (1 + 0,0393) = 1,746 × 10⁻⁸ ohm meter. Latihan: dengan data yang sama, hitung pendekatan ρ pada 25 °C (Jawaban: 1,713 × 10⁻⁸ ohm meter).</p>
  <h4>Batas Cakupan</h4><p>Cakupan dibatasi pada penerapan pendekatan linear TCR pada resistivitas logam dan tidak membahas resistivitas semikonduktor yang menjadi cakupan cabang Semikonduktor.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menerapkan gagasan 16A dan menjadi pengantar ke koreksi pengukuran pada 16C.</p>
  <h4>Kesalahan umum</h4><p>Mengekstrapolasi α suhu ruang secara linear hingga suhu jauh di bawah ΘD mengabaikan perubahan kontribusi hamburan fonon dan resistivitas residu.</p>
  </details>
  <details>
  <summary><h3>C. Melupakan tegangan termoelektrik parasitik saat mengukur 4-probe DC</h3></summary>
  <p><strong>Catatan:</strong> Fokusnya adalah memisahkan tegangan resistif yang berubah tanda saat arus dibalik dari tegangan termoelektrik parasitik yang tidak ikut berubah tanda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengoreksi tegangan termoelektrik dengan pembalikan arus dan menghitung resistansi empat-probe dari komponen tegangan yang ganjil terhadap arus.</p>
  <h4>Poin bahasan</h4><p>Pada pengukuran DC, beda suhu di sambungan logam berbeda dapat menghasilkan tegangan termoelektrik yang menambah atau mengurangi tegangan terukur. Mengukur pada arus maju dan balik lalu mengambil setengah selisih tegangan meniadakan offset yang tidak berubah tanda terhadap pembalikan arus (Simon, 2013, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>V+ adalah tegangan terukur pada arus maju dalam volt; V− adalah tegangan terukur pada arus balik dalam volt; I adalah besar arus dalam ampere; R adalah resistansi dalam ohm; Vth adalah offset termoelektrik dalam volt.</p>
  <h4>Rumus &amp; prosedur</h4><p>Vres = (V+ − V−)/2 dan Vth = (V+ + V−)/2; R = Vres/I. Langkah 1: ukur V+ dan V− dengan besar arus sama serta polaritas berlawanan. Langkah 2: hitung Vres, lalu bagi dengan I untuk memperoleh R.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika V+ = 1,26 mV, V− = 0,74 mV, dan I = 10,0 mA, maka Vres = 0,26 mV, Vth = 1,00 mV, dan R = 0,026 ohm. Latihan: jika V+ = 2,4 mV, V− = 1,6 mV, dan I = 20 mA, tentukan R (Jawaban: 0,020 ohm).</p>
  <h4>Batas Cakupan</h4><p>Cakupan dibatasi pada offset termoelektrik dalam pengukuran resistansi DC empat-probe dan tidak membahas resistivitas semikonduktor yang menjadi cakupan cabang Semikonduktor.</p>
  <h4>Keterkaitan</h4><p>Subbab ini memakai hasil konsep 16B dan menjadi pengantar ke pembedaan konduktivitas normal serta suhu kritis pada 16D.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan V+/I tanpa membalik arus dapat menganggap offset termoelektrik sebagai bagian dari tegangan resistif sampel.</p>
  </details>
  <details>
  <summary><h3>D. Menyamakan logam konduktor terbaik suhu ruang (Ag/Cu) dengan T_c tinggi</h3></summary>
  <p><strong>Catatan:</strong> Fokusnya adalah membedakan kecilnya resistivitas normal pada suhu ruang dari suhu kritis superkonduktor, yang merupakan besaran berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengidentifikasi bahwa data resistivitas Ag atau Cu pada suhu ruang tidak cukup untuk menyimpulkan nilai suhu kritis suatu bahan.</p>
  <h4>Poin bahasan</h4><p>Perak dan tembaga memiliki resistivitas normal yang sangat rendah pada suhu ruang, tetapi rendahnya resistivitas normal bukan definisi ataupun ukuran suhu kritis superkonduktor. Suhu kritis T_c menandai transisi fase superkonduktor dan harus ditetapkan dari bukti transisi, bukan dari peringkat konduktivitas suhu ruang (Kittel, 2005, Ch. 5).</p>
  <h4>Definisi &amp; notasi</h4><p>ρ adalah resistivitas normal dalam ohm meter; T adalah suhu dalam kelvin; T_c adalah suhu kritis transisi superkonduktor dalam kelvin; Ag adalah perak dan Cu adalah tembaga.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perbandingan resistivitas normal: q = ρAg/ρCu. Langkah 1: gunakan data pada suhu yang sama, misalnya ρAg = 1,59 × 10⁻⁸ ohm meter dan ρCu = 1,68 × 10⁻⁸ ohm meter. Langkah 2: hitung q; nilai q membandingkan resistivitas normal saja dan tidak menghasilkan T_c.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 20 °C, q = (1,59 × 10⁻⁸)/(1,68 × 10⁻⁸) = 0,946. Jadi, resistivitas perak sekitar 5,4% lebih rendah daripada tembaga pada data tersebut, tetapi rasio ini tidak menentukan T_c. Latihan: hitung selisih resistivitas tembaga terhadap perak (Jawaban: 9,0 × 10⁻¹⁰ ohm meter).</p>
  <h4>Batas Cakupan</h4><p>Cakupan dibatasi pada pembedaan konduktivitas normal dan makna T_c, tanpa menguraikan mekanisme mikroskopis superkonduktivitas atau resistivitas semikonduktor yang menjadi cakupan cabang Semikonduktor.</p>
  <h4>Keterkaitan</h4><p>Subbab ini melanjutkan pembahasan pengukuran pada 16C dan mengantar ke peran pengotor pada 16E.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan T_c tinggi hanya karena Ag atau Cu memiliki resistivitas normal yang rendah pada suhu ruang mencampuradukkan dua sifat fisik berbeda.</p>
  </details>
  <details>
  <summary><h3>E. Mengira batas T^5 selalu terlihat tanpa memperhitungkan pengotor</h3></summary>
  <p><strong>Catatan:</strong> Fokusnya adalah menjelaskan bahwa hukum pangkat lima untuk kontribusi fonon suhu rendah dapat tertutup oleh resistivitas residu akibat pengotor dan cacat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menjumlahkan kontribusi residu dan fonon serta menilai secara kuantitatif apakah suku T^5 cukup besar untuk teramati.</p>
  <h4>Poin bahasan</h4><p>Dalam batas suhu rendah model logam sederhana, kontribusi resistivitas fonon dapat berperilaku sebanding dengan T pangkat lima. Resistivitas terukur juga mencakup kontribusi residu dari pengotor dan cacat, sehingga dominasi suku pangkat lima bergantung pada perbandingan besar kedua kontribusi itu (Ashcroft &amp; Mermin, 1976, Ch. 25).</p>
  <h4>Definisi &amp; notasi</h4><p>ρtotal adalah resistivitas total dalam ohm meter; ρ0 adalah resistivitas residu dalam ohm meter; A adalah koefisien fonon dalam ohm meter per kelvin pangkat lima; T adalah suhu dalam kelvin.</p>
  <h4>Rumus &amp; prosedur</h4><p>ρtotal(T) = ρ0 + AT⁵. Langkah 1: hitung kontribusi fonon ρph = AT⁵. Langkah 2: jumlahkan ρph dengan ρ0 dan bandingkan besar kedua suku.</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil ρ0 = 1,00 × 10⁻¹⁰ ohm meter, A = 2,00 × 10⁻¹⁵ ohm meter per kelvin pangkat lima, dan T = 5,00 K. Maka ρph = 2,00 × 10⁻¹⁵ × 5⁵ = 6,25 × 10⁻¹² ohm meter dan ρtotal = 1,0625 × 10⁻¹⁰ ohm meter; kontribusi residu lebih besar. Latihan: untuk data yang sama pada 10 K, hitung ρph (Jawaban: 2,00 × 10⁻¹⁰ ohm meter).</p>
  <h4>Batas Cakupan</h4><p>Cakupan dibatasi pada persaingan antara suku T pangkat lima dan resistivitas residu dalam logam serta tidak membahas resistivitas semikonduktor yang menjadi cakupan cabang Semikonduktor.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menggabungkan konsep 16A dan 16D untuk menjelaskan resistivitas terukur pada logam nyata.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kontribusi T pangkat lima pasti tampak pada data tanpa membandingkannya dengan resistivitas residu dari pengotor dan cacat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Ringkasan Persamaan Kunci Resistivitas dan Hamburan</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum persamaan transport logam dan panduan pengukuran resistivitas, dengan batas pada logam dan paduan logam dalam rezim transport elektronik biasa.</p>
  <details>
  <summary><h3>A. Kumpulan rumus: Drude, Matthiessen, Bloch-Grüneisen, T^5, Nordheim, dan Ioffe-Regel</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mengumpulkan model untuk memisahkan kontribusi hamburan pembawa muatan oleh fonon dan cacat atau atom paduan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memilih persamaan yang sesuai dan menghitung kontribusi hamburan atau resistivitas dengan satuan yang konsisten.</p>
  <h4>Poin bahasan</h4><p>Model Drude menghubungkan resistivitas dengan waktu relaksasi, sedangkan aturan Matthiessen mengaproksimasi resistivitas total sebagai jumlah kontribusi independen. Model Bloch-Grüneisen memberi ketergantungan suhu dari hamburan fonon, dengan hukum pangkat lima pada batas suhu rendah untuk logam sederhana, sementara hukum Nordheim dan kriteria Ioffe-Regel masing-masing mengaproksimasi hamburan paduan acak dan batas validitas gambaran kuasipartikel logam. (Ashcroft &amp; Mermin, 1976, Ch. 25)</p>
  <h4>Definisi &amp; notasi</h4><p>rho adalah resistivitas dalam ohm meter; rho0 adalah kontribusi residual; tau adalah waktu relaksasi dalam sekon; n adalah kerapatan pembawa dalam meter pangkat minus tiga; e adalah muatan elementer dalam coulomb; m adalah massa elektron dalam kilogram; Theta_D adalah suhu Debye dalam kelvin; c adalah fraksi atom zat terlarut tanpa satuan; kF adalah bilangan gelombang Fermi dalam meter pangkat minus satu; l adalah lintasan bebas rata-rata dalam meter.</p>
  <h4>Rumus &amp; prosedur</h4><p>Drude: sigma = ne^2 tau/m dan rho = m/(ne^2 tau). Matthiessen: rho(T) = rho0 + rho_ph(T) + rho_imp(T). Bloch-Grüneisen: rho_ph(T) = C(T/Theta_D)^5 integral dari 0 sampai Theta_D/T atas x^5/((exp(x)-1)(1-exp(-x))) dx, dengan C konstanta skala. Untuk T jauh di bawah Theta_D, rho_ph berbanding T^5; untuk T jauh di atas Theta_D, rho_ph mendekati berbanding T. Nordheim: rho_imp = A c(1-c), dengan A koefisien paduan. Kriteria Ioffe-Regel: kF l mendekati 1 menandai batas ketika gambaran kuasipartikel dengan lintasan bebas yang panjang tidak lagi andal. Langkah 1: tentukan kontribusi yang relevan dan parameter yang diketahui. Langkah 2: substitusikan dengan satuan SI, jumlahkan hanya kontribusi independen yang sesuai, lalu periksa asumsi rezimnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk model Drude dengan n = 8,5 × 10^28 meter pangkat minus tiga, tau = 2,5 × 10^-14 sekon, m = 9,11 × 10^-31 kg, dan e = 1,602 × 10^-19 C, rho = m/(ne^2 tau) = 1,67 × 10^-8 ohm meter. Latihan: jika tau menjadi 5,0 × 10^-14 sekon sementara parameter lain tetap, berapa rho? (Jawaban: 8,36 × 10^-9 ohm meter.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas resistivitas semikonduktor yang menjadi cakupan cabang Semikonduktor.</p>
  <h4>Keterkaitan</h4><p>Subbab 17A memberi landasan persamaan bagi tabel bahan pada 17B dan peta rezim pada 17E.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan kontribusi resistivitas dengan aturan Matthiessen tanpa memeriksa apakah mekanisme hamburannya dapat diperlakukan independen dapat menghasilkan model yang keliru.</p>
  </details>
  <details>
  <summary><h3>B. Tabel rho_300K, TCR, dan Theta_D untuk enam logam</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menyajikan nilai acuan praktis pada sekitar 300 K dan menandai bahwa nilai bahan nyata bergantung pada kemurnian serta proses pembuatannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membandingkan enam logam melalui resistivitas, koefisien suhu resistivitas, dan suhu Debye dengan satuan yang tepat.</p>
  <h4>Poin bahasan</h4><p>Tabel berikut memakai nilai pendekatan untuk logam curah dekat 300 K; resistivitas dan TCR dapat berubah nyata akibat kemurnian, perlakuan panas, serta kondisi sampel. Theta_D adalah skala karakteristik fonon dan nilainya dapat bergantung pada metode pengukuran serta konvensi yang digunakan. (Kittel, 2005, Ch. 5)</p>
  <h4>Definisi &amp; notasi</h4><p>rho_300K adalah resistivitas sekitar 300 K dalam ohm meter; TCR adalah koefisien suhu resistivitas dekat suhu acuan dalam kelvin pangkat minus satu; Theta_D adalah suhu Debye dalam kelvin. Nilai pendekatan: Cu 1,68 × 10^-8 ohm meter, 0,00393 K^-1, 343 K; Ag 1,59 × 10^-8 ohm meter, 0,0038 K^-1, 225 K; Au 2,44 × 10^-8 ohm meter, 0,0034 K^-1, 170 K; Al 2,65 × 10^-8 ohm meter, 0,00429 K^-1, 428 K; Fe 9,71 × 10^-8 ohm meter, 0,00651 K^-1, 470 K; Pb 2,20 × 10^-7 ohm meter, 0,00429 K^-1, 105 K.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk pendekatan linear dekat suhu acuan T0, rho(T) = rho(T0)[1 + alpha(T-T0)], dengan alpha TCR dalam K^-1. Langkah 1: pilih rho(T0) dan alpha yang sesuai dengan bahan serta suhu acuannya. Langkah 2: masukkan perubahan suhu dalam kelvin dan gunakan hasil hanya dekat T0 karena hubungan ini pendekatan lokal.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk Cu dengan rho_300K = 1,68 × 10^-8 ohm meter dan alpha = 0,00393 K^-1, perkiraan pada 310 K adalah rho = 1,68 × 10^-8[1 + 0,00393(10)] = 1,746 × 10^-8 ohm meter. Latihan: perkirakan rho Cu pada 290 K dengan pendekatan yang sama. (Jawaban: 1,614 × 10^-8 ohm meter.)</p>
  <h4>Batas Cakupan</h4><p>Nilai tabel adalah acuan pendekatan bagi logam curah dan tidak membahas resistivitas semikonduktor yang menjadi cakupan cabang Semikonduktor.</p>
  <h4>Keterkaitan</h4><p>Subbab 17B menggunakan persamaan 17A dan menyediakan acuan bahan untuk perencanaan eksperimen 17C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap nilai TCR konstan hingga rentang suhu kriogenik mengabaikan perubahan kontribusi fonon dan dominasi resistivitas residual.</p>
  </details>
  <details>
  <summary><h3>C. Daftar periksa eksperimen 4-probe kriogenik</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini merinci pemeriksaan sambungan, geometri, arus, suhu, dan akuisisi data untuk pengukuran resistivitas empat terminal pada suhu rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menyusun daftar pemeriksaan yang mencatat geometri sampel, pembacaan tegangan dan arus, serta suhu pada setiap titik ukur.</p>
  <h4>Poin bahasan</h4><p>Konfigurasi empat terminal mengurangi pengaruh resistansi kabel dan kontak pada pengukuran tegangan, tetapi tidak menghilangkan kesalahan geometri, gradien suhu, atau pemanasan Joule. Pengukuran arus bolak-balik atau pembalikan polaritas arus dapat membantu mengidentifikasi tegangan offset termoelektrik. (Simon, 2013, Ch. 2)</p>
  <h4>Definisi &amp; notasi</h4><p>I adalah arus uji dalam ampere; V adalah beda potensial antara terminal tegangan dalam volt; R adalah resistansi dalam ohm; A adalah luas penampang sampel dalam meter persegi; L adalah jarak antarterminal tegangan dalam meter; rho adalah resistivitas dalam ohm meter; T adalah suhu dalam kelvin.</p>
  <h4>Rumus &amp; prosedur</h4><p>R = V/I dan rho = RA/L untuk sampel seragam dengan geometri batang. Langkah 1: ukur A dan L, verifikasi kontinuitas terminal arus dan tegangan, lalu tetapkan arus yang tidak menyebabkan pemanasan terukur. Langkah 2: ukur V dan T pada setiap titik, hitung rho = (V/I)A/L, dan ulangi dengan polaritas arus terbalik untuk mengecek offset.</p>
  <h4>Contoh &amp; latihan</h4><p>Sampel Cu memiliki A = 1,00 × 10^-6 meter persegi, L = 0,0100 m, I = 0,100 A, dan V = 16,8 mikrovolt. Maka R = 16,8 × 10^-6/0,100 = 1,68 × 10^-4 ohm dan rho = RA/L = 1,68 × 10^-8 ohm meter. Latihan: jika V terukur 33,6 mikrovolt pada arus yang sama dan geometri tetap, berapa rho? (Jawaban: 3,36 × 10^-8 ohm meter.)</p>
  <h4>Batas Cakupan</h4><p>Daftar periksa ini membahas pengukuran resistivitas logam dengan metode empat terminal dan tidak membahas resistivitas semikonduktor yang menjadi cakupan cabang Semikonduktor.</p>
  <h4>Keterkaitan</h4><p>Subbab 17C menerapkan besaran dan satuan pada 17B, sedangkan konversi hasil ukur dibahas pada 17D.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan jarak antarterminal arus sebagai L, bukan jarak antarterminal tegangan, membuat perhitungan resistivitas geometri batang tidak konsisten.</p>
  </details>
  <details>
  <summary><h3>D. Konversi cepat ohm meter, mikro-ohm sentimeter, dan S/m</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memberikan relasi satuan agar hasil resistivitas dan konduktivitas dapat diperiksa serta dilaporkan tanpa faktor konversi yang tertukar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengubah resistivitas dari ohm meter ke mikro-ohm sentimeter dan konduktivitas dari resistivitas dalam ohm meter ke S/m.</p>
  <h4>Poin bahasan</h4><p>Konduktivitas merupakan kebalikan resistivitas untuk bahan isotropik dengan respons Ohmik, sehingga satuan S/m setara dengan kebalikan ohm meter. Faktor antara ohm meter dan mikro-ohm sentimeter berasal dari konversi panjang sentimeter dan faktor mikro. (Kittel, 2005, Ch. 5)</p>
  <h4>Definisi &amp; notasi</h4><p>rho adalah resistivitas dalam ohm meter atau mikro-ohm sentimeter; sigma adalah konduktivitas dalam siemens per meter; 1 mikro-ohm sentimeter adalah 10^-8 ohm meter.</p>
  <h4>Rumus &amp; prosedur</h4><p>rho dalam mikro-ohm sentimeter = rho dalam ohm meter × 10^8; sigma dalam S/m = 1/rho dalam ohm meter. Langkah 1: ubah resistivitas ke ohm meter sebelum mengambil kebalikannya untuk memperoleh S/m. Langkah 2: untuk mikro-ohm sentimeter, kalikan nilai ohm meter dengan 10^8 dan cantumkan satuan hasil.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk rho = 1,68 × 10^-8 ohm meter, rho = 1,68 mikro-ohm sentimeter dan sigma = 1/(1,68 × 10^-8) = 5,95 × 10^7 S/m. Latihan: ubah rho = 2,20 × 10^-7 ohm meter menjadi mikro-ohm sentimeter dan S/m. (Jawaban: 22,0 mikro-ohm sentimeter dan 4,55 × 10^6 S/m.)</p>
  <h4>Batas Cakupan</h4><p>Konversi ini berlaku bagi besaran resistivitas dan konduktivitas logam dalam SI dan tidak membahas resistivitas semikonduktor yang menjadi cakupan cabang Semikonduktor.</p>
  <h4>Keterkaitan</h4><p>Subbab 17D mengubah hasil eksperimen 17C ke satuan pelaporan dan menyiapkan perbandingan besaran pada 17E.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan rho dalam ohm meter dengan 10^6, bukan 10^8, untuk memperoleh mikro-ohm sentimeter menghasilkan nilai yang seratus kali terlalu kecil.</p>
  </details>
  <details>
  <summary><h3>E. Peta perbandingan rezim dominasi hamburan berdasarkan suhu</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memetakan perubahan mekanisme dominan dari hamburan cacat pada suhu rendah ke hamburan fonon pada suhu lebih tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengklasifikasikan tren resistivitas logam berdasarkan posisi suhu relatif terhadap Theta_D dan besar kontribusi residual.</p>
  <h4>Poin bahasan</h4><p>Pada suhu rendah, kontribusi fonon untuk logam sederhana mendekati hukum T^5, sehingga resistivitas residual akibat cacat dan pengotor dapat mendominasi. Pada suhu yang meningkat, hamburan fonon bertambah dan pada suhu tinggi relatif terhadap Theta_D kontribusinya mendekati ketergantungan linear terhadap suhu dalam model Bloch-Grüneisen. (Ashcroft &amp; Mermin, 1976, Ch. 25)</p>
  <h4>Definisi &amp; notasi</h4><p>T adalah suhu dalam kelvin; Theta_D adalah suhu Debye dalam kelvin; rho0 adalah resistivitas residual dalam ohm meter; rho_ph adalah kontribusi fonon dalam ohm meter; RRR adalah rasio resistivitas rho(300 K)/rho0 tanpa satuan.</p>
  <h4>Rumus &amp; prosedur</h4><p>rho(T) = rho0 + rho_ph(T). Peta rezim: T jauh di bawah Theta_D, rho_ph berbanding T^5; T sebanding Theta_D, gunakan integral Bloch-Grüneisen penuh; T jauh di atas Theta_D, rho_ph mendekati berbanding T. Langkah 1: bandingkan T dengan Theta_D dan ukur atau perkirakan rho0. Langkah 2: identifikasi apakah rho0 atau rho_ph lebih besar, lalu pilih hukum batas atau integral penuh sesuai rezim.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk kontribusi fonon pada rezim T jauh di bawah Theta_D, jika rho_ph pada 20 K adalah 3,2 × 10^-12 ohm meter, maka pada 10 K perkiraan hukum pangkat lima memberi rho_ph = 3,2 × 10^-12(10/20)^5 = 1,0 × 10^-13 ohm meter. Latihan: jika rho0 = 2,0 × 10^-10 ohm meter pada 20 K dan rho_ph mengikuti hukum pangkat lima tersebut, berapa rho total pada 10 K? (Jawaban: sekitar 2,001 × 10^-10 ohm meter.)</p>
  <h4>Batas Cakupan</h4><p>Peta ini menjelaskan rezim hamburan pada logam dan tidak membahas resistivitas semikonduktor yang menjadi cakupan cabang Semikonduktor.</p>
  <h4>Keterkaitan</h4><p>Subbab 17E menggabungkan rumus 17A, acuan Theta_D pada 17B, dan prosedur ukur 17C untuk menafsirkan tren suhu.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan hukum T^5 hingga suhu yang tidak jauh di bawah Theta_D tanpa memeriksa fungsi Bloch-Grüneisen dapat memberi estimasi resistivitas fonon yang tidak sah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Transisi Menuju Ekspansi Termal (Buku 13) dan Cabang Semikonduktor</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghubungkan hamburan elektron oleh fonon dengan ekspansi termal, membedakan tren resistivitas logam dan semikonduktor, lalu menutup rumpun Fonon melalui proyek komputasi dan evaluasi Buku 12.</p>
  <details>
  <summary><h3>A. Kaitan langsung kopling elektron-fonon dengan ekspansi termal Buku 13</h3></summary>
  <p><strong>Catatan:</strong> Uraian ini mengaitkan perubahan volume kristal akibat pemanasan dengan perubahan spektrum fonon dan hamburan elektron, tanpa menyamakan ekspansi termal dengan resistivitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung koefisien ekspansi volume dari parameter Grüneisen, kapasitas panas, modulus bulk, dan volume.</p>
  <h4>Poin bahasan</h4><p>Frekuensi fonon berubah ketika volume kisi berubah, sehingga pemuaian dapat menggeser skala suhu karakteristik fonon yang turut menentukan hamburan elektron. Dalam pendekatan Grüneisen isotropik, koefisien ekspansi volume terkait dengan kapasitas panas dan modulus bulk melalui alpha_V = gamma C_V/(B V). (Kittel, 2005, Ch. 5)</p>
  <h4>Definisi &amp; notasi</h4><p>alpha_V adalah koefisien ekspansi volume dalam K^-1, gamma adalah parameter Grüneisen tanpa satuan, C_V adalah kapasitas panas pada volume tetap dalam J K^-1, B adalah modulus bulk dalam Pa, dan V adalah volume dalam m^3.</p>
  <h4>Rumus &amp; prosedur</h4><p>alpha_V = gamma C_V/(B V). Langkah 1: hitung B V agar diperoleh skala energi dalam J. Langkah 2: kalikan gamma dengan C_V lalu bagi hasilnya dengan B V untuk memperoleh alpha_V dalam K^-1.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk gamma = 2,0, C_V = 20 J K^-1, B = 1,0 x 10^11 Pa, dan V = 1,0 x 10^-5 m^3, diperoleh B V = 1,0 x 10^6 J dan alpha_V = 4,0 x 10^-5 K^-1. Latihan: jika C_V menjadi 25 J K^-1 dengan parameter lain tetap, tentukan alpha_V. (Jawaban: 5,0 x 10^-5 K^-1)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas kaitan parameter fonon dan pemuaian padatan, bukan perhitungan resistivitas semikonduktor yang dibahas pada 18B.</p>
  <h4>Keterkaitan</h4><p>Subbab ini membuka Bab 18 dan menyiapkan pembaca untuk membedakan tren resistivitas logam pada 18D dari tren semikonduktor pada 18B.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang harus dihindari ialah memakai kapasitas panas per mol bersama volume sampel dalam m^3 tanpa menyamakan basis molar kedua besaran.</p>
  </details>
  <details>
  <summary><h3>B. Mengapa semikonduktor menunjukkan penurunan rho saat suhu naik</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan bahwa kenaikan konsentrasi pembawa muatan termal dapat mengalahkan penurunan mobilitas sehingga resistivitas semikonduktor intrinsik turun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung resistivitas dari konsentrasi pembawa dan mobilitas pada dua suhu serta menentukan arah perubahan resistivitas.</p>
  <h4>Poin bahasan</h4><p>Dalam semikonduktor intrinsik, pemanasan dapat meningkatkan konsentrasi elektron dan lubang secara tajam, sedangkan hamburan fonon cenderung menurunkan mobilitas. Karena konduktivitas bergantung pada hasil kali konsentrasi dan mobilitas, tanda perubahan resistivitas ditentukan oleh perubahan gabungan keduanya. (Ashcroft &amp; Mermin, 1976, Ch. 25)</p>
  <h4>Definisi &amp; notasi</h4><p>rho adalah resistivitas dalam ohm meter, sigma adalah konduktivitas dalam S m^-1, q = 1,602176634 x 10^-19 C adalah besar muatan elektron, n dan p adalah konsentrasi elektron dan lubang dalam m^-3, sedangkan mu_n dan mu_p adalah mobilitas dalam m^2 V^-1 s^-1.</p>
  <h4>Rumus &amp; prosedur</h4><p>sigma = q(n mu_n + p mu_p) dan rho = 1/sigma. Langkah 1: hitung sigma dari konsentrasi dan mobilitas semua jenis pembawa. Langkah 2: ambil kebalikan sigma untuk memperoleh rho.</p>
  <h4>Contoh &amp; latihan</h4><p>Abaikan kontribusi lubang. Pada suhu pertama, n = 1,0 x 10^16 m^-3 dan mu_n = 0,10 m^2 V^-1 s^-1, sehingga sigma = 1,6022 x 10^-4 S m^-1 dan rho = 6,241 x 10^3 ohm meter. Pada suhu lebih tinggi, n = 1,0 x 10^18 m^-3 dan mu_n = 0,050 m^2 V^-1 s^-1, sehingga sigma = 8,0109 x 10^-3 S m^-1 dan rho = 124,83 ohm meter. Latihan: jika n = 2,0 x 10^17 m^-3 dan mu_n = 0,040 m^2 V^-1 s^-1, hitung rho. (Jawaban: 780,2 ohm meter)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi pembahasan pada semikonduktor intrinsik dengan pembawa elektron dominan dan tidak membahas rincian doping, kontak, atau mekanisme hopping.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menerapkan gagasan kopling fonon dari 18A pada kasus semikonduktor dan mendahului proyek fitting logam pada 18C.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah menyimpulkan rho selalu naik karena mobilitas turun, tanpa memperhitungkan kenaikan konsentrasi pembawa.</p>
  </details>
  <details>
  <summary><h3>C. Proyek komputasi sederhana fitting kurva Bloch-Grüneisen</h3></summary>
  <p><strong>Catatan:</strong> Proyek ini memandu pembaca menyusun model Bloch-Grüneisen dan mencocokkan parameter resistivitas sisa, amplitudo hamburan, serta suhu karakteristik pada data logam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung pendekatan suhu rendah kurva Bloch-Grüneisen dan mengidentifikasi parameter yang perlu dicocokkan terhadap data.</p>
  <h4>Poin bahasan</h4><p>Model Bloch-Grüneisen menggambarkan kontribusi hamburan elektron-fonon terhadap resistivitas logam melalui integral atas spektrum fonon. Pada batas T jauh lebih kecil daripada suhu karakteristik Theta_R, integral dapat didekati dengan 5! zeta(5), sehingga kontribusi resistivitas berbanding dengan T^5. (Ashcroft &amp; Mermin, 1976, Ch. 25)</p>
  <h4>Definisi &amp; notasi</h4><p>rho(T) adalah resistivitas pada suhu T dalam ohm meter, rho_0 adalah resistivitas sisa dalam ohm meter, A adalah amplitudo dalam ohm meter, Theta_R adalah suhu karakteristik Bloch-Grüneisen dalam K, x adalah variabel integrasi tanpa satuan, dan zeta adalah fungsi zeta Riemann.</p>
  <h4>Rumus &amp; prosedur</h4><p>rho(T) = rho_0 + A(T/Theta_R)^5 integral dari 0 sampai Theta_R/T atas x^5/[(e^x - 1)(1 - e^-x)] dx. Langkah 1: untuk T/Theta_R kecil, ganti integral dengan 5! zeta(5) = 124,4316. Langkah 2: hitung rho(T) dengan parameter rho_0, A, T, dan Theta_R, lalu bandingkan dengan data.</p>
  <h4>Contoh &amp; latihan</h4><p>Gunakan rho_0 = 1,00 x 10^-8 ohm meter, A = 1,00 x 10^-6 ohm meter, T = 10,0 K, dan Theta_R = 100 K. Dengan pendekatan suhu rendah, rho - rho_0 = (1,00 x 10^-6)(0,1)^5(124,4316) = 1,244316 x 10^-9 ohm meter, sehingga rho = 1,1244316 x 10^-8 ohm meter. Latihan: untuk T = 20,0 K dengan parameter lain tetap, hitung rho memakai pendekatan yang sama. (Jawaban: 5,97299 x 10^-8 ohm meter)</p>
  <h4>Batas Cakupan</h4><p>Proyek ini memakai pendekatan suhu rendah untuk contoh numerik dan tidak mengklaim akurasinya pada suhu yang sebanding dengan Theta_R.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menggunakan konsep hamburan dari 18A, membedakannya dari mekanisme pembawa pada 18B, dan menyiapkan rangkuman 18D.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan numerik yang perlu dihindari ialah memasukkan T dan Theta_R dalam skala suhu berbeda sehingga rasio tak berdimensi T/Theta_R menjadi keliru.</p>
  </details>
  <details>
  <summary><h3>D. Rangkuman kesinambungan rumpun Fonon dan Sifat Termal</h3></summary>
  <p><strong>Catatan:</strong> Rangkuman ini menyatukan hubungan antara spektrum fonon, hamburan elektron, kapasitas panas, dan ekspansi termal sambil membedakan tren logam dari semikonduktor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menjelaskan dua kecenderungan resistivitas yang berbeda dan menghitung kontribusi linear suhu pada batas suhu tinggi logam.</p>
  <h4>Poin bahasan</h4><p>Pada logam, kenaikan suhu umumnya meningkatkan populasi fonon dan hamburan elektron, sehingga kontribusi resistivitas fonon meningkat. Pada batas suhu tinggi dibandingkan Theta_R, model Bloch-Grüneisen mendekati kenaikan linear terhadap suhu, sedangkan tren semikonduktor dapat berbeda karena konsentrasi pembawanya juga berubah. (Kittel, 2005, Ch. 5)</p>
  <h4>Definisi &amp; notasi</h4><p>rho adalah resistivitas dalam ohm meter, rho_0 adalah resistivitas sisa dalam ohm meter, k adalah kemiringan resistivitas terhadap suhu dalam ohm meter per kelvin, T adalah suhu dalam K, dan Theta_R adalah suhu karakteristik dalam K.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada rentang suhu tinggi yang sesuai, rho(T) kira-kira sama dengan rho_0 + kT. Langkah 1: tentukan k dari perubahan resistivitas dibagi perubahan suhu pada rentang data. Langkah 2: masukkan rho_0, k, dan T ke persamaan untuk memperkirakan rho(T).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika rho_0 = 1,0 x 10^-8 ohm meter, k = 2,0 x 10^-11 ohm meter per kelvin, dan T = 300 K, maka rho = 1,0 x 10^-8 + 6,0 x 10^-9 = 1,6 x 10^-8 ohm meter. Latihan: hitung rho pada 400 K dengan parameter yang sama. (Jawaban: 1,8 x 10^-8 ohm meter)</p>
  <h4>Batas Cakupan</h4><p>Rangkuman ini membahas batas model dan hubungan antarkonsep, bukan penurunan lengkap teori struktur pita atau seluruh teori ekspansi termal.</p>
  <h4>Keterkaitan</h4><p>Subbab ini merangkum hasil 18A, 18B, dan 18C sebelum evaluasi penguasaan pada 18E.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan konsep yang harus dihindari ialah menerapkan tren resistivitas logam yang naik terhadap suhu secara langsung pada semikonduktor.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi penguasaan 18 bab Buku 12</h3></summary>
  <p><strong>Catatan:</strong> Evaluasi ini memeriksa pemahaman terakumulasi tentang hamburan fonon, resistivitas, ekspansi termal, perbedaan logam dan semikonduktor, serta penggunaan model.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menjawab 18 butir evaluasi dan menghitung nilai persentase berdasarkan jumlah jawaban benar.</p>
  <h4>Poin bahasan</h4><p>Evaluasi memuat butir konseptual tentang hubungan suhu, fonon, dan hamburan serta butir kuantitatif tentang satuan, rasio tak berdimensi, dan resistivitas. Skor harus membedakan kesalahan konsep dari kesalahan aritmetika agar tindak lanjut belajar terarah. (Simon, 2013, Ch. 2)</p>
  <h4>Definisi &amp; notasi</h4><p>N adalah jumlah butir evaluasi, c adalah jumlah jawaban benar, dan S adalah skor persentase tanpa satuan; untuk evaluasi ini N = 18 dan setiap butir berbobot sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>S = 100 c/N persen. Langkah 1: hitung jumlah jawaban benar c dari 18 butir. Langkah 2: bagi c dengan 18 dan kalikan 100 untuk memperoleh skor persentase.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika peserta menjawab benar 15 dari 18 butir, S = 100 x 15/18 = 83,33 persen. Latihan: hitung skor untuk 16 jawaban benar. (Jawaban: 88,89 persen)</p>
  <h4>Batas Cakupan</h4><p>Evaluasi ini mengukur penguasaan materi Buku 12 yang relevan bagi transisi ke Buku 13 dan tidak menggantikan penilaian laboratorium atau analisis data eksperimen.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menutup Bab 18 setelah 18D dan mengarahkan pembaca kembali ke 18A bila konsep fonon dan sifat termal perlu diperkuat.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan penskoran yang harus dihindari ialah membagi jumlah jawaban benar dengan 20, bukan dengan jumlah butir aktual sebanyak 18.</p>
  </details>
</details>

<h2>Daftar Pustaka</h2><ul>
<li>Kittel, C. (2005). Introduction to Solid State Physics (8th ed.). John Wiley &amp; Sons. ISBN 978-0-471-41526-8.</li>
<li>Ashcroft, N. W., &amp; Mermin, N. D. (1976). Solid State Physics. Saunders College Publishing. ISBN 0-03-083993-9.</li>
<li>Simon, S. H. (2013). The Oxford Solid State Basics. Oxford University Press. ISBN 978-0-19-968077-1.</li>
</ul>