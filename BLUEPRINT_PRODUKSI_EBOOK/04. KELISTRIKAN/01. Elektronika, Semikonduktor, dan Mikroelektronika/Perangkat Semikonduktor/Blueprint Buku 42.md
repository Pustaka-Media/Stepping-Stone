<h1>BJT: NPN dan PNP, Gain, dan Region Operasi</h1>

<h2>Daftar Bab Buku 42</h2>

<p><strong>Batas Cakupan:</strong> Struktur fisik <em>bipolar junction transistor</em> (BJT) NPN dan PNP, profil doping, dan mekanisme transport pembawa minoritas; relasi arus dasar <code>I_C = beta * I_B</code> dan <code>I_E = I_B + I_C</code>; empat region operasi (<em>cutoff</em>, <em>forward-active</em>, <em>saturation</em>, <em>reverse-active</em>) beserta batas tegangan sambungan; variasi <code>h_FE</code> terhadap arus kolektor <code>I_C</code>, tegangan <code>V_CE</code>, dan suhu sambungan <code>T_j</code>; efek Early (<em>base-width modulation</em>) dan resistansi keluaran <code>r_o</code>; bias DC, garis beban, dan stabilitas titik Q; sakelar BJT <em>low-side</em> NPN dan <em>high-side</em> PNP dengan <em>forced beta</em>; peringkat batas tegangan (<code>V_CEO</code>, <code>V_CBO</code>, <code>V_EBO</code>), disipasi daya, <em>derating</em> termal, dan SOA; model Ebers-Moll serta Gummel-Poon untuk simulasi SPICE; serta pengujian kurva I-V dan pemecahan masalah perangkat referensi (<code>2N3904</code>, <code>2N3906</code>, <code>PN2222A</code>, <code>BC547B</code>). <strong>Pengecualian tegas:</strong> Buku ini TIDAK membahas derau (<em>noise</em>) BJT yang dibahas terpisah di rumpun Elektronika Analog dan Penguat (Elektronika, Semikonduktor, dan Mikroelektronika).</p>

<p><strong>Rujukan Utama:</strong> <a href="https://www.onsemi.com/download/data-sheet/pdf/2n3903-d.pdf">onsemi 2N3903/2N3904 NPN General Purpose Amplifier Datasheet</a>; <a href="https://www.farnell.com/datasheets/1849425.pdf">onsemi/Fairchild 2N3904 SPICE Model &amp; Specifications (Farnell)</a>; <a href="https://www.onsemi.com/download/data-sheet/pdf/2n3906-d.pdf">onsemi 2N3905/2N3906 PNP General Purpose Amplifier Datasheet</a>; <a href="https://www.mouser.com/datasheet/2/308/2N3906-1118275.pdf">2N3906 PNP General Purpose Amplifier Datasheet (Mouser)</a>; <a href="https://www.mouser.com/datasheet/2/302/nxp_pn2222a-1189038.pdf">NXP PN2222A NPN Switching Transistor Datasheet (Mouser)</a>; <a href="https://www.onsemi.com/download/data-sheet/pdf/bc550-d.pdf">onsemi BC546/BC547/BC548/BC550 General Purpose Transistors Datasheet</a>.</p>

<details>
<summary><h2>Bab 1: Peta Peran BJT dan Struktur Fisik Dasar</h2></summary>

<p><strong>Catatan:</strong> Mengenalkan struktur fisik tiga lapis transistor bipolar NPN dan PNP, posisi perangkat ini terhadap MOSFET, serta batasan cakupan buku tanpa membahas derau BJT.</p>


  <details>
  <summary><h3>A. Kedudukan BJT dalam Rangkaian Analog dan Sakelar</h3></summary>
  <p><strong>Catatan:</strong> Buku ini tidak membahas analisis derau (noise) BJT karena dicakup di rumpun Elektronika Analog dan Penguat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan keunggulan utama BJT pada penguatan arus, kepekaan transkonduktansi tinggi, dan fungsi sakelar arus kecil-menengah.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>BJT dikendalikan oleh arus basis I_B yang mengatur arus kolektor I_C melalui sambungan PN ganda.</li>
<li>Perangkat acuan buku ini meliputi 2N3904 (NPN, 200 mA), 2N3906 (PNP, 200 mA), PN2222A (NPN, 600 mA), dan BC547B (NPN, 100 mA).</li>
<li>Perbandingan singkat BJT vs dioda PN tunggal: sambungan kedua memungkinkan kendali arus aktif.</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/2n3903-d.pdf">onsemi 2N3903/2N3904 NPN General Purpose Amplifier Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Bipolar junction transistor</em> (BJT) adalah perangkat semikonduktor tiga terminal (Emitter, Base, Collector) yang menghantarkan arus dengan kontribusi dua jenis pembawa muatan sekaligus, yakni elektron dan lubang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Identifikasi apakah beban memerlukan kendali arus kecil (&lt;100 mA), sakelar beban menengah (&lt;600 mA), atau penguatan tegangan linear.</li><li>Tentukan polaritas suplai untuk memilih NPN (sisi rendah) atau PNP (sisi tinggi).</li><li>Cocokkan kebutuhan tegangan tembus V_CEO dan arus kontinu I_C terhadap <em>datasheet</em> referensi.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk menyalakan LED 20 mA dari pin mikrokontroler 3,3 V dengan suplai LED 12 V, 2N3904 memiliki rating I_C maksimum 200 mA dan V_CEO 40 V sehingga memberikan margin arus 10 kali dan tegangan lebih dari 3 kali. Latihan: Mengapa BC547B kurang cocok untuk beban relai 250 mA? [Jawaban: Rating arus kolektor kontinu BC547B hanya 100 mA, sehingga beban 250 mA melampaui batas maksimum dan berisiko merusak perangkat].</p>

  <h4>Batas Cakupan</h4>
  <p>Buku ini tidak membahas analisis derau (noise) BJT karena dicakup di rumpun Elektronika Analog dan Penguat.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi landasan pemilihan perangkat sebelum mendalami fisika sambungan di Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap semua transistor paket TO-92 memiliki batas arus yang sama sehingga memasang BC547B pada beban 500 mA.</p>

  </details>

  <details>
  <summary><h3>B. Struktur Tiga Lapis NPN dan PNP serta Asimetri Doping</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas proses litografi fabrikasi CMOS atau wafer silikon.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguraikan alasan mengapa lapisan emiter didoping sangat berat, basis dibuat sangat tipis, dan kolektor berluas besar dengan doping ringan.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>NPN terdiri dari lapisan N+ (emiter), P (basis tipis), dan N- (kolektor); PNP adalah kebalikannya (P+, N, P-).</li>
<li>Lebar basis W_B jauh lebih kecil daripada panjang difusi pembawa minoritas L_B agar rekombinasi di basis minimal.</li>
<li>Kolektor tidak simetris dengan emiter; menukar terminal E dan C menurunkan gain secara drastis dan menurunkan V_EBO ke sekitar 5–6 V.</li>
<li>Sumber: <a href="https://www.farnell.com/datasheets/1849425.pdf">onsemi/Fairchild 2N3904 SPICE Model &amp; Specifications (Farnell)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Asimetri doping menyatakan bahwa konsentrasi doping emiter (N_E) jauh melebihi basis (N_B), dan doping basis melebihi kolektor (N_C), yakni N_E &gt;&gt; N_B &gt; N_C.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Periksa gambar struktur penampang untuk menandai daerah N+, P, dan N- pada NPN.</li><li>Gunakan syarat W_B &lt;&lt; L_B untuk menjelaskan mengapa hampir seluruh elektron dari emiter berhasil mencapai kolektor.</li><li>Verifikasi orientasi pin E-B-C pada <em>datasheet</em> sebelum penyolderan PCB.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada 2N3904, V_CBO mencapai 60 V sedangkan V_EBO hanya 6,0 V karena sambungan BE didoping jauh lebih berat daripada sambungan BC. Latihan: Apa akibatnya jika transistor NPN dipasang terbalik (E dan C tertukar) pada rangkaian 12 V? [Jawaban: Sambungan BE yang terpanjar balik hanya tahan 6,0 V sehingga mengalami tembus balik dan gain arus turun drastis ke nilai beta terbalik yang kecil].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas proses litografi fabrikasi CMOS atau wafer silikon.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara fisik nilai beta terbalik (Br) yang kecil di model Ebers-Moll pada Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira BJT adalah dua dioda terpisah yang dipasang seri belakang-ke-belakang sehingga dapat disimulasikan dengan dua 1N4148.</p>

  </details>

  <details>
  <summary><h3>C. Simbol Skematik, Arah Arus, dan Konvensi Tegangan</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas tata letak kaki pinout vendor khusus selain acuan TO-92 standar.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membakukan simbol IEC/IEEE dan tanda panah emiter untuk NPN maupun PNP serta konvensi polaritas tegangan V_BE, V_CE, dan V_CB.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Tanda panah pada emiter selalu menunjukkan arah arus konvensional saat sambungan BE terpanjar maju (keluar pada NPN, masuk pada PNP).</li>
<li>Pada NPN aktif: V_BE &gt; 0 (+0,65 s.d. +0,75 V), V_CE &gt; 0, arus I_C dan I_B masuk ke perangkat.</li>
<li>Pada PNP aktif: V_EB &gt; 0 (+0,65 s.d. +0,75 V) atau V_BE &lt; 0, V_EC &gt; 0, arus I_C dan I_B keluar dari perangkat.</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/2n3906-d.pdf">onsemi 2N3905/2N3906 PNP General Purpose Amplifier Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Hukum arus Kirchhoff pada BJT selalu berlaku di semua region operasi: I_E = I_B + I_C (menggunakan magnitudo arus untuk PNP atau konvensi tanda positif masuk).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tentukan jenis transistor dari arah panah emiter sebelum menulis persamaan node.</li><li>Ukur tegangan jatuh dari basis ke emiter (V_BE untuk NPN) dan dari emiter ke basis (V_EB untuk PNP).</li><li>Pastikan tanda tegangan kolektor selalu lebih tinggi dari emiter pada NPN aktif (V_CE &gt; V_CE(sat)).</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah 2N3906 (PNP) bekerja dengan V_E = 5,0 V, V_B = 4,3 V, dan V_C = 1,2 V. Maka V_EB = 0,7 V (sambungan BE maju) dan V_EC = 3,8 V (aktif). Latihan: Jika I_E = 10,1 mA dan I_B = 0,1 mA, berapakah I_C? [Jawaban: I_C = I_E - I_B = 10,1 - 0,1 = 10,0 mA].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas tata letak kaki pinout vendor khusus selain acuan TO-92 standar.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai secara konsisten di seluruh perhitungan bias Bab 7–11.</p>

  <h4>Kesalahan umum</h4>
  <p>Tertukar menulis tanda negatif pada V_BE dan V_CE transistor PNP sehingga hasil perhitungan titik kerja tidak masuk akal.</p>

  </details>

  <details>
  <summary><h3>D. Konfigurasi Paket TO-92 dan Identifikasi Pinout Lintas Vendor</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas teknik penyolderan SMD reflow.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghindari kesalahan pemasangan fisik akibat perbedaan urutan pin E-B-C antara seri Amerika (2N3904/2N3906/PN2222A) dan seri Eropa (BC547B).</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Paket TO-92 seri 2N3904 dan 2N3906 (sisi datar menghadap pembaca, kaki di bawah) umumnya berurutan E-B-C dari kiri ke kanan.</li>
<li>Paket TO-92 seri BC547B (Eropa) umumnya berurutan C-B-E, yakni kebalikan dari 2N3904.</li>
<li>PN2222A memiliki variasi pinout E-B-C (standar) atau C-B-E (P2N2222A) tergantung pabrikan.</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/bc550-d.pdf">onsemi BC546/BC547/BC548/BC550 General Purpose Transistors Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pinout fisik adalah pemetaan antara posisi kaki mekanis paket semikonduktor dengan terminal listrik Emitter (E), Base (B), dan Collector (C).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Baca kode cetak lengkap pada sisi datar paket TO-92.</li><li>Unduh <em>datasheet</em> persis milik pabrikan untuk memverifikasi diagram kaki Bottom View atau Front View.</li><li>Gunakan multimeter mode dioda untuk memastikan terminal basis (tengah pada TO-92 sinyal kecil standar) sebelum penyolderan.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mengganti BC547B dengan 2N3904 secara langsung tanpa memutar badan paket 180 derajat akan menukar posisi kolektor dan emiter. Latihan: Saat diuji dengan multimeter mode dioda pada transistor NPN normal, probe merah di basis dan probe hitam di emiter menunjukkan sekitar 0,68 V; berapa pembacaan saat probe dibalik? [Jawaban: <em>Open circuit</em> (OL) karena sambungan BE terpanjar balik].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik penyolderan SMD reflow.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung dengan prosedur uji cepat laboratorium pada Bab 19.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap seluruh transistor TO-92 memiliki susunan kaki E-B-C yang identik.</p>

  </details>

  <details>
  <summary><h3>E. Parameter Kunci Datasheet yang Wajib Dibaca</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas parameter figur derau (NF) pada <em>datasheet</em>.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyaring tabel <em>datasheet</em> BJT untuk menemukan angka paling menentukan bagi perancangan DC maupun sakelar.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Kelompok Absolute Maximum Ratings: V_CEO, V_CBO, V_EBO, I_C maksimum, P_D, dan suhu sambungan T_j(max) = 150 °C.</li>
<li>Kelompok On/Static Characteristics: h_FE pada beberapa titik I_C, V_CE(sat), V_BE(sat), dan arus bocor I_CBO/I_CEV.</li>
<li>Kelompok Dynamic Characteristics: frekuensi transisi f_T, kapasitansi C_obo dan C_ibo, serta waktu switching t_d, t_r, t_s, t_f.</li>
<li>Sumber: <a href="https://www.mouser.com/datasheet/2/302/nxp_pn2222a-1189038.pdf">NXP PN2222A NPN Switching Transistor Datasheet (Mouser)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Nilai tipikal dalam <em>datasheet</em> hanya untuk referensi perilaku; perancangan produksi yang andal wajib menggunakan batas minimum (min) untuk gain dan batas maksimum (max) untuk tegangan saturasi serta arus bocor.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Catat batas absolut dan terapkan faktor keamanan minimal 20–50% untuk tegangan dan daya.</li><li>Tandai arus uji spesifik ketika membaca h_FE karena nilainya berubah kuat terhadap I_C.</li><li>Verifikasi kondisi uji V_CE dan rasio I_C/I_B saat mengutip nilai V_CE(sat).</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <em>Datasheet</em> 2N3906 mencantumkan h_FE minimum 100 dan maksimum 300 pada I_C = -10 mA, V_CE = -1 V; namun pada I_C = -100 mA nilai minimum turun menjadi 30. Latihan: Jika perancangan sakelar menggunakan PN2222A pada I_C = 150 mA dan I_B = 15 mA, batas maksimum V_CE(sat) menurut <em>datasheet</em> NXP adalah? [Jawaban: Maksimum 300 mV (0,3 V) pada kondisi rasio arus 10:1 tersebut].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas parameter figur derau (NF) pada <em>datasheet</em>.</p>

  <h4>Keterkaitan</h4>
  <p>Seluruh angka pada Bab 4 hingga Bab 18 merujuk langsung pada klasifikasi tabel <em>datasheet</em> ini.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengambil angka h_FE tipikal pada suhu ruang dan berasumsi semua unit di lapangan akan memiliki gain yang sama.</p>

  </details>

</details>


<details>
<summary><h2>Bab 2: Fisika Transport Pembawa Muatan di Dalam BJT</h2></summary>

<p><strong>Catatan:</strong> Membedah aliran elektron dan lubang di sambungan emiter-basis serta basis-kolektor untuk menjelaskan asal-usul penguatan arus beta.</p>


  <details>
  <summary><h3>A. Injeksi Pembawa Minoritas dari Emiter ke Basis</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas penurunan bandgap (bandgap narrowing) berbasis mekanika kuantum lanjut.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana panjar maju pada sambungan BE menyuntikkan pembawa minoritas dalam jumlah besar ke dalam daerah basis.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Pada NPN, tegangan V_BE menurunkan potensial penghalang sehingga elektron dari emiter N+ terdifusi masuk ke basis P.</li>
<li>Doping emiter yang jauh lebih tinggi menekan arus balik lubang dari basis ke emiter.</li>
<li>Profil konsentrasi elektron di basis hampir linear turun dari tepi emiter menuju tepi kolektor.</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/2n3903-d.pdf">onsemi 2N3903/2N3904 NPN General Purpose Amplifier Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Efisiensi injeksi emiter (gamma) didefinisikan sebagai rasio arus pembawa yang disuntikkan dari emiter (I_nE) terhadap total arus emiter (I_nE + I_pE).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tulis gamma = I_nE / (I_nE + I_pE) untuk NPN.</li><li>Hubungkan gamma mendekati 1 dengan syarat doping N_E &gt;&gt; N_B.</li><li>Perhatikan bahwa pada arus sangat besar, efek injeksi tingkat tinggi menurunkan gamma.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika I_nE = 9,95 mA dan I_pE = 0,05 mA, maka efisiensi injeksi gamma = 9,95 / 10,00 = 0,995. Latihan: Apa dampak turunnya gamma dari 0,995 menjadi 0,98 terhadap gain arus beta (bila alpha_T = 1)? [Jawaban: beta = gamma/(1-gamma) turun tajam dari sekitar 199 menjadi 49].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penurunan bandgap (bandgap narrowing) berbasis mekanika kuantum lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi faktor pertama dalam pembentukan alpha dan beta pada Subbab 2.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira elektron bergerak dari emiter ke kolektor karena ditarik medan listrik di dalam basis; padahal mekanisme dominan di basis adalah difusi.</p>

  </details>

  <details>
  <summary><h3>B. Difusi dan Rekombinasi Pembawa di Daerah Basis</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas efek rekombinasi permukaan pada struktur planar khusus.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis mengapa basis harus sangat tipis agar mayoritas pembawa minoritas tidak hilang akibat rekombinasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Rekombinasi elektron dengan lubang mayoritas di basis P menimbulkan komponen arus basis rekombinasi I_Br.</li>
<li>Arus basis total adalah jumlah arus rekombinasi basis dan arus injeksi balik ke emiter.</li>
<li>Faktor transport basis alpha_T bernilai mendekati 1 bila W_B &lt;&lt; L_B.</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/2n3903-d.pdf">onsemi 2N3903/2N3904 NPN General Purpose Amplifier Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Faktor transport basis didefinisikan sebagai alpha_T = I_nC / I_nE ≈ 1 - W_B^2 / (2 * L_B^2).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Hitung rasio W_B / L_B untuk memperkirakan fraksi elektron yang hilang.</li><li>Amati bahwa semakin kecil W_B, semakin besar peluang pembawa mencapai tepi deplesi kolektor.</li><li>Kaitkan rekombinasi dengan waktu hidup pembawa minoritas tau_B.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila W_B = 0,5 mikrometer dan L_B = 10 mikrometer, maka alpha_T ≈ 1 - (0,5^2) / (2 × 10^2) = 1 - 0,00125 = 0,99875. Latihan: Jika arus injeksi elektron I_nE = 4 mA, berapa arus yang hilang karena rekombinasi di basis? [Jawaban: I_Br ≈ 4 mA × 0,00125 = 5 mikroampere].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas efek rekombinasi permukaan pada struktur planar khusus.</p>

  <h4>Keterkaitan</h4>
  <p>Penurunan W_B efektif akibat tegangan V_CB akan dibahas sebagai efek Early di Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan peran lebar basis W_B dan mengira arus basis sepenuhnya hanya berasal dari hambatan kontak.</p>

  </details>

  <details>
  <summary><h3>C. Pengumpulan di Kolektor dan Asal-Usul Alpha serta Beta</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas model penguatan frekuensi tinggi h_fe(f).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan hubungan analitik antara alpha_dc, beta_dc, gamma, dan alpha_T serta memahami sensitivitas tinggi beta terhadap perubahan kecil alpha.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Medan listrik kuat di daerah deplesi sambungan BC yang terpanjar balik menyapu semua elektron yang tiba ke daerah kolektor.</li>
<li>Penguatan arus basis bersama didefinisikan sebagai alpha = I_C / I_E = gamma × alpha_T.</li>
<li>Penguatan arus emiter bersama adalah beta = I_C / I_B = alpha / (1 - alpha).</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/2n3906-d.pdf">onsemi 2N3905/2N3906 PNP General Purpose Amplifier Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Hubungan aljabar dasar dua parameter gain arus: alpha = beta / (beta + 1) dan beta = alpha / (1 - alpha).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Hitung alpha dari perkalian gamma dan alpha_T.</li><li>Masukkan alpha ke rumus beta = alpha / (1 - alpha).</li><li>Cek sensitivitas: perubahan 0,5% pada alpha dapat mengubah beta lebih dari dua kali lipat.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika gamma = 0,995 dan alpha_T = 0,998, maka alpha = 0,99301 dan beta = 0,99301 / (1 - 0,99301) ≈ 142. Latihan: Jika variasi proses menurunkan alpha dari 0,995 ke 0,990, berapa perubahan nilai beta? [Jawaban: Dari beta = 199 turun drastis menjadi beta = 99, yakni turun sekitar 50%].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas model penguatan frekuensi tinggi h_fe(f).</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara langsung mengapa variasi h_FE antar unit di <em>datasheet</em> selalu lebar (misalnya 100–300).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap rentang lebar h_FE di <em>datasheet</em> disebabkan oleh kegagalan kendali mutu pabrikan.</p>

  </details>

  <details>
  <summary><h3>D. Persamaan Eksponensial Arus Kolektor dan Arus Basis</h3></summary>
  <p><strong>Catatan:</strong> Tidak memperhitungkan jatuh tegangan resistansi seri basis R_B dan emiter R_E pada arus tinggi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menuliskan hukum eksponensial arus kolektor terhadap tegangan V_BE serta arti fisik arus saturasi I_S dan tegangan termal V_T.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Dalam region aktif, arus kolektor mengikuti I_C = I_S × (exp(V_BE / (n × V_T)) - 1), umumnya dengan n ≈ 1 untuk silikon ideal.</li>
<li>Tegangan termal V_T = kT/q bernilai sekitar 25,85 mV pada T = 300 K (27 °C) dan 25,69 mV pada 25 °C.</li>
<li>Kenaikan V_BE sebesar sekitar 60 mV (tepatnya V_T × ln(10) ≈ 59,5 mV pada 300 K) menaikkan I_C sepuluh kali lipat.</li>
<li>Sumber: <a href="https://www.farnell.com/datasheets/1849425.pdf">onsemi/Fairchild 2N3904 SPICE Model &amp; Specifications (Farnell)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Arus saturasi I_S sebanding dengan luas sambungan emiter-basis A_E dan berbanding terbalik dengan dosis doping total basis (Gummel number).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Gunakan I_C ≈ I_S × exp(V_BE / V_T) bila V_BE &gt; 0,4 V.</li><li>Untuk membandingkan dua titik operasi pada suhu sama, gunakan delta_V_BE = V_T × ln(I_C2 / I_C1).</li><li>Periksa parameter SPICE <code>Is</code> pada model 2N3904 (<code>Is = 6.734e-15 A</code>).</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada 2N3904 (I_S = 6,734 fA) pada T = 300 K (V_T = 25,85 mV), arus I_C = 1 mA tercapai pada V_BE = 0,02585 × ln(1e-3 / 6,734e-15) = 0,665 V. Latihan: Berapakah kenaikan V_BE agar arus kolektor naik dari 1 mA menjadi 100 mA (suhu tetap)? [Jawaban: delta_V_BE = 0,02585 × ln(100) = 0,119 V, menjadi sekitar 0,784 V].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memperhitungkan jatuh tegangan resistansi seri basis R_B dan emiter R_E pada arus tinggi.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai untuk menghitung pasangan arus cermin di Bab 11 dan model SPICE di Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap V_BE selalu konstan tepat 0,7 V pada semua arus dari mikroampere hingga ratusan miliampere.</p>

  </details>

  <details>
  <summary><h3>E. Arus Bocor Sambungan (I_CBO dan I_CEO)</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas arus bocor fotoelektrik optik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan arus bocor kolektor-basis dengan emiter terbuka (I_CBO) dari arus bocor kolektor-emiter dengan basis terbuka (I_CEO).</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>I_CBO (atau I_CO) mengalir akibat pembawa minoritas termal pada sambungan BC yang terpanjar balik.</li>
<li>Ketika basis dibiarkan terbuka (I_B = 0), arus bocor I_CBO bertindak seolah-olah arus masukan basis sehingga diperkuat menjadi I_CEO = (beta + 1) × I_CBO.</li>
<li>Pada suhu tinggi, arus bocor meningkat kira-kira dua kali lipat setiap kenaikan 10 °C pada silikon.</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/bc550-d.pdf">onsemi BC546/BC547/BC548/BC550 General Purpose Transistors Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Relasi arus kolektor lengkap dengan arus bocor di region aktif: I_C = beta × I_B + (beta + 1) × I_CBO.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Baca batas maksimum arus potong (I_CEX atau I_BL) di <em>datasheet</em> pada suhu ruang dan suhu tinggi.</li><li>Pastikan ada resistor pull-down dari basis ke emiter (R_BE) agar transistor tidak menghantar arus bocor I_CEO.</li><li>Periksa dampak suhu 85 °C atau 125 °C pada rangkaian berimpedansi tinggi.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika I_CBO = 50 nA dan beta = 200, maka saat basis mengambang (terbuka) I_CEO = 201 × 50 nA = 10,05 mikroampere. Latihan: Jika suhu naik 20 °C sehingga I_CBO menjadi 4 kali lipat (200 nA), berapa besar I_CEO baru? [Jawaban: 201 × 200 nA = 40,2 mikroampere].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas arus bocor fotoelektrik optik.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan perlunya resistor basis-emiter pada rangkaian sakelar Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan terminal basis BJT mengambang saat penggerak dimatikan sehingga arus bocor teramplifikasi dan memicu beban.</p>

  </details>

</details>


<details>
<summary><h2>Bab 3: Relasi Arus Dasar dan Konsep Penguatan Arus (h_FE vs h_fe)</h2></summary>

<p><strong>Catatan:</strong> Mempertegas perbedaan gain arus DC (h_FE) dan gain sinyal kecil AC (h_fe), serta syarat berlakunya persamaan I_C = beta × I_B.</p>


  <details>
  <summary><h3>A. Kapan Rumus I_C = beta × I_B Berlaku dan Kapan Gagal</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas efek <em>quasi-saturation</em> pada transistor daya tegangan tinggi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggarisbawahi bahwa persamaan linear I_C = beta × I_B hanya berlaku di region aktif maju dan tidak berlaku pada saturasi maupun <em>cutoff</em>.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Di region aktif maju, sambungan BE maju dan BC balik sehingga I_C ditentukan oleh I_B melalui beta.</li>
<li>Di region saturasi, kedua sambungan maju sehingga I_C dibatasi oleh rangkaian kolektor luar, bukan oleh beta × I_B.</li>
<li>Di region <em>cutoff</em>, I_B ≈ 0 sehingga I_C ≈ 0 terlepas dari nilai beta.</li>
<li>Sumber: <a href="https://www.mouser.com/datasheet/2/302/nxp_pn2222a-1189038.pdf">NXP PN2222A NPN Switching Transistor Datasheet (Mouser)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Syarat mutlak validitas I_C = beta × I_B adalah V_CE &gt; V_CE(sat) (atau V_CB &gt; 0 untuk NPN) dan T_j serta I_C dalam rentang kerja aktif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Asumsikan sementara transistor berada di region aktif dan hitung I_B serta I_C = beta × I_B.</li><li>Hitung tegangan V_CE = V_CC - I_C × R_C - I_E × R_E.</li><li>Jika hasil V_CE &lt; V_CE(sat) (misalnya negatif), tolak asumsi aktif dan hitung ulang sebagai saturasi.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Transistor NPN dengan beta = 200, V_CC = 5 V, R_C = 1 kOhm, diberi I_B = 50 mikroampere. Hitungan naif memberi I_C = 200 × 0,05 = 10 mA dan V_CE = 5 - 10 = -5 V (mustahil!). Artinya transistor saturasi dengan I_C ≈ (5 - 0,2) / 1 k = 4,8 mA. Latihan: Berapa I_B maksimum sebelum saturasi dimulai pada rangkaian tersebut? [Jawaban: I_B ≈ 4,8 mA / 200 = 24 mikroampere].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas efek <em>quasi-saturation</em> pada transistor daya tegangan tinggi.</p>

  <h4>Keterkaitan</h4>
  <p>Pola pemeriksaan asumsi ini dipakai ulang di seluruh analisis Bab 4, 7, 8, dan 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan nilai beta dari <em>datasheet</em> untuk menghitung arus beban saat transistor sebenarnya digunakan sebagai sakelar jenuh.</p>

  </details>

  <details>
  <summary><h3>B. Perbedaan h_FE (DC) dan h_fe (AC Sinyal Kecil)</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas tanggapan frekuensi h_fe(f) di atas frekuensi sudut f_beta.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan rasio titik kerja statis terhadap kemiringan kurva dinamis yang muncul pada penguat AC.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>h_FE (atau beta_DC) didefinisikan sebagai perbandingan arus total: I_C / I_B pada satu titik kerja Q.</li>
<li>h_fe (atau beta_AC) adalah turunan lokal: dI_C / dI_B pada tegangan V_CE konstan.</li>
<li>Pada daerah arus menengah datar, nilai h_FE dan h_fe berdekatan, tetapi menyimpang di arus sangat rendah maupun sangat tinggi.</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/2n3903-d.pdf">onsemi 2N3903/2N3904 NPN General Purpose Amplifier Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>beta_DC = h_FE = I_C / I_B; beta_AC = h_fe = (dI_C / dI_B)|_{V_CE = konstan}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Gunakan h_FE untuk perhitungan bias DC dan daya disipasi statis.</li><li>Gunakan h_fe untuk memperkirakan impedansi masukan sinyal kecil r_pi = h_fe / g_m.</li><li>Periksa grafik Normalized DC Current Gain terhadap I_C untuk melihat di mana kemiringan berubah.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada titik Q1, I_B = 40 mikroampere dan I_C = 6,0 mA (h_FE = 150). Ketika I_B dinaikkan ke 50 mikroampere, I_C menjadi 7,2 mA. Maka h_fe = (7,2 - 6,0) / (0,05 - 0,04) = 120. Latihan: Mengapa h_fe bisa lebih kecil dari h_FE pada arus kolektor tinggi? [Jawaban: Karena laju kenaikan h_FE mulai melandai dan menurun akibat injeksi tingkat tinggi dan efek Kirk].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas tanggapan frekuensi h_fe(f) di atas frekuensi sudut f_beta.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani analisis DC ke model sinyal kecil <em>hybrid-pi</em> di Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap simbol h_FE dan h_fe di <em>datasheet</em> selalu bernilai sama persis dan dapat dipertukarkan tanpa melihat catatan arus uji.</p>

  </details>

  <details>
  <summary><h3>C. Pengelompokan Gain (Binning) pada Transistor Seri BC547</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas pencocokan pasangan monolitik array transistor.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membaca kode huruf suffix (A, B, C) pada transistor serbaguna Eropa agar rancangan bias tidak terkejut oleh variasi gain.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Seri BC547 dibagi dalam tiga kelas gain: A (110–220), B (200–450), dan C (420–800) pada I_C = 2 mA, V_CE = 5 V.</li>
<li>Rentang h_FE yang dipersempit melalui <em>binning</em> memudahkan perancangan bias sederhana dibandingkan rentang penuh 110–800.</li>
<li>Catatan rantai pasok: varian OPN tertentu seperti onsemi BC547B memiliki status diskontinu sehingga penting memeriksa ketersediaan alternatif setara.</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/bc550-d.pdf">onsemi BC546/BC547/BC548/BC550 General Purpose Transistors Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Binning</em> adalah pengelompokan hasil produksi wafer transistor ke dalam sub-kelas h_FE berdasarkan pengujian akhir di pabrik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Periksa akhiran huruf pada nomor komponen sebelum memasukkan nilai beta ke lembar kerja.</li><li>Rancang bias agar titik Q tetap aman baik pada batas bawah maupun batas atas bin.</li><li>Cek alternatif lintas pabrikan yang memiliki kurva h_FE dan status produksi aktif.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: BC547B menjamin h_FE antara 200 hingga 450 (rasio 2,25:1). Jika desainer memakai arus basis tetap 10 mikroampere, I_C dapat bervariasi dari 2,0 mA hingga 4,5 mA. Latihan: Berapa variasi arus kolektor bila menggunakan BC547 tanpa akhiran kelas (110–800)? [Jawaban: Dari 1,1 mA hingga 8,0 mA, rasio lebih dari 7:1].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pencocokan pasangan monolitik array transistor.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung perhitungan toleransi <em>worst-case</em> pada stabilisasi bias Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Memesan komponen generik tanpa akhiran bin padahal perhitungan rangkaian menuntut gain di atas 400.</p>

  </details>

  <details>
  <summary><h3>D. Hubungan Arus Emiter dan Nilai Presisi Beta dari Pengukuran</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas instrumen curve tracer profesional otomatis.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengukur alpha dan beta dengan presisi di meja uji tanpa terdistorsi oleh arus bocor maupun pembebanan multimeter.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Karena I_E = I_C + I_B, mengukur I_E dan I_C memungkinkan penentuan I_B = I_E - I_C secara akurat pada arus mikroampere.</li>
<li>Hambatan beban (burden voltage) amperemeter pada cabang basis tidak boleh mengubah tegangan V_BE secara signifikan.</li>
<li>Pengukuran gain DC harus dilakukan dengan pulsa singkat pada arus besar agar pemanasan mandiri tidak menggeser h_FE.</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/2n3903-d.pdf">onsemi 2N3903/2N3904 NPN General Purpose Amplifier Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>beta_ukur = I_C / I_B = I_C / (I_E - I_C).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Gunakan resistor pengindera arus (sense resistor) presisi 1% pada jalur basis dan kolektor.</li><li>Ukur tegangan pada kedua resistor dengan voltmeter digital berimpedansi tinggi.</li><li>Hitung I_B = V_RB / R_B dan I_C = V_RC / R_C, lalu bagi keduanya.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Resistor R_B = 10 kOhm memiliki jatuh tegangan 0,50 V (I_B = 50 mikroampere) dan R_C = 100 Ohm memiliki jatuh tegangan 0,85 V (I_C = 8,5 mA). Maka beta = 8,5 / 0,05 = 170. Latihan: Jika ada galat 5% pada pembacaan I_B, berapa ketidakpastian beta? [Jawaban: Galat relatif pada beta juga sekitar ±5%, yakni 161,5 hingga 178,5].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas instrumen curve tracer profesional otomatis.</p>

  <h4>Keterkaitan</h4>
  <p>Prosedur verifikasi penuh diperluas pada Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengukur h_FE dengan multimeter genggam murah (arus uji kecil) lalu menganggap angka itu berlaku di beban 150 mA.</p>

  </details>

  <details>
  <summary><h3>E. Konsep Transkonduktansi dan Penguatan Arus Berbasis Tegangan</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas analisis derau termal atau shot noise yang terkait g_m.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami pandangan ganda BJT: sebagai penguat arus (I_C = beta × I_B) dan sebagai penguat transkonduktansi (I_C dikendalikan V_BE).</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Model kendali tegangan lebih mendasar secara fisika karena arus I_C bergantung eksponensial pada V_BE.</li>
<li>Transkonduktansi g_m = I_C / V_T hanya bergantung pada arus kolektor dan suhu, tidak bergantung langsung pada beta.</li>
<li>Hubungan kedua pandangan dihubungkan oleh impedansi masukan r_pi = beta / g_m.</li>
<li>Sumber: <a href="https://www.farnell.com/datasheets/1849425.pdf">onsemi/Fairchild 2N3904 SPICE Model &amp; Specifications (Farnell)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>g_m = dI_C / dV_BE = I_C / V_T; pada suhu 300 K (V_T ≈ 25,85 mV), setiap I_C = 1 mA menghasilkan g_m ≈ 38,7 mS.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Hitung arus kolektor titik kerja I_C.</li><li>Bagi I_C dengan V_T (sekitar 26 mV pada suhu ruang) untuk memperoleh g_m.</li><li>Hitung r_pi = beta / g_m untuk mengetahui beban yang dilihat sumber sinyal.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada 2N3904 dengan I_C = 2 mA dan T = 25 °C (V_T = 25,69 mV), g_m = 2 / 25,69 = 77,85 mS. Jika h_fe = 150, maka r_pi = 150 / 0,07785 = 1,93 kOhm. Latihan: Berapakah g_m jika arus kolektor dinaikkan menjadi 10 mA? [Jawaban: 10 / 25,69 = 389,3 mS].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis derau termal atau shot noise yang terkait g_m.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan utama ke analisis sinyal kecil di Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira BJT tidak memiliki impedansi masukan terhingga pada sinyal AC karena hanya melihat rumus I_C = beta × I_B.</p>

  </details>

</details>


<details>
<summary><h2>Bab 4: Empat Region Operasi BJT dan Transisi Antar Region</h2></summary>

<p><strong>Catatan:</strong> Memetakan status bias kedua sambungan (BE dan BC) untuk membedakan <em>cutoff</em>, <em>forward-active</em>, <em>saturation</em>, dan <em>reverse-active</em>.</p>


  <details>
  <summary><h3>A. Region Cutoff (Sumbat)</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas tembus balik akibat tegangan melebihi V_CEO.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi syarat dan perilaku BJT ketika kedua sambungan terpanjar balik atau di bawah tegangan ambang konduksi.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Sambungan BE dan sambungan BC keduanya terpanjar balik (atau V_BE &lt; 0,4 V pada NPN silikon).</li>
<li>Arus basis dan kolektor praktis nol kecuali arus bocor kecil I_CEX atau I_CBO.</li>
<li>Seluruh tegangan suplai jatuh di antara kolektor dan emiter: V_CE ≈ V_CC.</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/2n3903-d.pdf">onsemi 2N3903/2N3904 NPN General Purpose Amplifier Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Batas aman <em>cutoff</em> untuk sakelar NPN: V_BE &lt;= 0,2 V (ideal &lt;= 0 V) dan V_BC &lt; 0 V.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Verifikasi tegangan V_BE di bawah ambang konduksi.</li><li>Pastikan sumber sinyal mati tidak meninggalkan tegangan bocor &gt; 0,5 V.</li><li>Perhitungkan arus bocor maksimum pada suhu kerja tertinggi.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada 2N3904 dengan V_CE = 30 V dan V_EB = 3,0 V, arus bocor maksimum I_BL hanyalah 50 nA. Latihan: Jika resistor beban R_C = 10 kOhm dan arus bocor 50 nA, berapa penurunan tegangan pada R_C saat <em>cutoff</em>? [Jawaban: 50 nA × 10 kOhm = 0,5 mV, praktis tidak signifikan].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas tembus balik akibat tegangan melebihi V_CEO.</p>

  <h4>Keterkaitan</h4>
  <p>Dipasangkan dengan region saturasi untuk membentuk sakelar biner pada Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan tegangan masukan 0,55 V selalu menjamin transistor mati total pada suhu tinggi (100 °C).</p>

  </details>

  <details>
  <summary><h3>B. Region Forward-Active (Aktif Maju)</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas penguatan sinyal kecil tinggi (dibahas di Bab 15).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan kondisi operasi linear di mana BJT berfungsi sebagai sumber arus terkendali dengan penguatan maksimum.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Sambungan BE terpanjar maju (V_BE ≈ 0,6–0,75 V) dan sambungan BC terpanjar balik (V_BC &lt;= 0 V untuk NPN).</li>
<li>Arus kolektor mengikuti I_C ≈ beta × I_B (dengan koreksi efek Early).</li>
<li>Tegangan V_CE minimal harus berada di atas V_CE(sat) dan aman di bawah V_CEO.</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/2n3903-d.pdf">onsemi 2N3903/2N3904 NPN General Purpose Amplifier Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Syarat NPN <em>forward-active</em>: V_BE ≈ 0,7 V dan V_C &gt;= V_B (sehingga V_CE &gt;= V_BE ≈ 0,7 V sebagai batas tegas bebas saturasi ringan).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Ukur atau hitung V_B, V_E, dan V_C relatif terhadap ground.</li><li>Pastikan V_B - V_E mendekati 0,65–0,75 V.</li><li>Pastikan V_C &gt; V_B untuk memastikan sambungan BC terpanjar balik.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada NPN dengan V_E = 1,0 V, V_B = 1,7 V, dan V_C = 6,0 V: V_BE = 0,7 V (maju) dan V_BC = -4,3 V (balik), sehingga pasti aktif maju. Latihan: Jika V_C turun menjadi 1,5 V (V_E = 1,0 V, V_B = 1,7 V), apakah masih aktif maju? [Jawaban: Tidak murni aktif maju; sambungan BC terpanjar maju 0,2 V (<em>soft saturation</em>), walau V_CE = 0,5 V masih di atas saturasi keras].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penguatan sinyal kecil tinggi (dibahas di Bab 15).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi titik kerja wajib seluruh rangkaian bias linear Bab 7–8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap transistor tetap aktif penuh selama V_CE &gt; 0,2 V tanpa memperhatikan apakah sambungan BC mulai terpanjar maju.</p>

  </details>

  <details>
  <summary><h3>C. Region Saturation (Saturasi Keras dan Lunak)</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas saturasi termal MOSFET.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan saturasi lunak dari saturasi keras serta memahami mengapa V_CE(sat) tidak sama dengan nol volt.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Kedua sambungan BE dan BC sama-sama terpanjar maju sehingga pembawa minoritas membanjiri daerah basis.</li>
<li>Saturasi lunak terjadi saat V_BC mulai positif kecil (V_CE ≈ 0,3–0,6 V); saturasi keras terjadi saat V_CE turun ke 0,05–0,25 V.</li>
<li>Di region saturasi, I_C ditentukan oleh hambatan rangkaian kolektor dan beta paksa (<em>forced beta</em> = I_C / I_B) jauh lebih kecil dari h_FE aktif.</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/2n3906-d.pdf">onsemi 2N3905/2N3906 PNP General Purpose Amplifier Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>V_CE(sat) = V_BE(sat) - V_BC(sat). Pada 2N3906, V_CE(sat) &lt;= -0,25 V pada I_C = -10 mA, I_B = -1 mA.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Hitung arus kolektor saturasi teoritis I_C(sat) = (V_CC - V_CE(sat)) / R_C.</li><li>Terapkan aturan desain <em>forced beta</em> = 10 (I_B = I_C(sat) / 10) agar terjamin masuk saturasi keras.</li><li>Cek disipasi daya sakelar P_sat = V_CE(sat) × I_C + V_BE(sat) × I_B.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada sakelar 2N3906 dengan I_C = -50 mA dan I_B = -5 mA, <em>datasheet</em> menetapkan V_CE(sat) &lt;= -0,40 V dan V_BE(sat) &lt;= -0,95 V. Disipasi daya maksimum P_sat = (0,40 × 0,050) + (0,95 × 0,005) = 24,75 mW. Latihan: Mengapa menaikkan arus basis lebih tinggi lagi dari I_B = 5 mA memperlambat waktu mematikan sakelar? [Jawaban: Karena kelebihan muatan minoritas tersimpan di basis memperpanjang <em>storage time</em> t_s].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas saturasi termal MOSFET.</p>

  <h4>Keterkaitan</h4>
  <p>Diterapkan langsung pada perancangan sakelar sisi rendah dan sisi tinggi di Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung arus basis sakelar dengan I_B = I_C / h_FE(typ), yang gagal menjaga transistor tetap jenuh pada unit h_FE rendah atau suhu dingin.</p>

  </details>

  <details>
  <summary><h3>D. Region Reverse-Active (Aktif Terbalik)</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas arsitektur gerbang logika TTL multi-emiter historis secara mendalam.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan operasi ketika peran emiter dan kolektor bertukar tempat serta alasan nilai beta terbalik sangat kecil.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Sambungan BE terpanjar balik dan sambungan BC terpanjar maju.</li>
<li>Karena kolektor berluas besar dan berdoping rendah, efisiensi injeksi terbalik sangat buruk sehingga beta_R umumnya hanya 0,1 hingga 5.</li>
<li>Region ini tetap dihindari dalam desain linear tetapi dapat terpakai pada rangkaian sakelar offset rendah atau TTL klasik.</li>
<li>Sumber: <a href="https://www.farnell.com/datasheets/1849425.pdf">onsemi/Fairchild 2N3904 SPICE Model &amp; Specifications (Farnell)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Nilai beta_R (parameter SPICE <code>Br</code>) pada 2N3904 adalah 0,7371 (bandingkan dengan <code>Bf = 416,4</code>).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Periksa apakah V_BC &gt; 0 dan V_BE &lt; 0 untuk mendeteksi kondisi aktif terbalik.</li><li>Pastikan tegangan balik V_EB tidak melebihi batas V_EBO (5–6 V).</li><li>Hindari mengandalkan gain tinggi jika sinyal AC membalik polaritas beban.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika 2N3904 tidak sengaja terpasang terbalik dengan I_B = 1 mA, arus kolektor-ke-emiter hanya sekitar 0,7 mA (bukan 150 mA). Latihan: Berapa batas tegangan suplai maksimum yang aman bagi sambungan BE terbalik pada 2N3906? [Jawaban: Maksimum absolut V_EBO = 5,0 V].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas arsitektur gerbang logika TTL multi-emiter historis secara mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi bagian dari empat kuadran model Ebers-Moll di Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira transistor NPN rusak mati total hanya karena salah pasang pin E-C dan pembacaan gain mendekati 1.</p>

  </details>

  <details>
  <summary><h3>E. Peta Transisi dan Kurva Karakteristik Output (I_C vs V_CE)</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas peta batas SOA (dibahas di Bab 14).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membaca keluarga kurva output kolektor untuk memetakan ketiga region kerja utama dalam satu grafik.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Sumbu vertikal menampilkan I_C, sumbu horizontal menampilkan V_CE, dan setiap kurva mewakili satu nilai I_B tetap.</li>
<li>Daerah vertikal curam di sebelah kiri lutut (V_CE &lt; 0,3 V) adalah region saturasi.</li>
<li>Daerah hampir datar dengan sedikit kemiringan ke atas adalah region aktif maju, sedangkan area dekat sumbu horizontal (I_B = 0) adalah <em>cutoff</em>.</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/2n3903-d.pdf">onsemi 2N3903/2N3904 NPN General Purpose Amplifier Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kemiringan daerah aktif pada grafik I_C vs V_CE ditentukan oleh konduktansi keluaran g_o = 1 / r_o = I_C / (V_A + V_CE).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Plot kurva I_C terhadap V_CE untuk beberapa langkah I_B.</li><li>Tandai lutut saturasi tempat garis mulai mendatar.</li><li>Tarik garis lurus dari daerah aktif ke arah kiri memotong sumbu -V_CE untuk mengestimasi tegangan Early V_A.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada kurva 2N3904, saat I_B = 50 mikroampere dan V_CE naik dari 1 V ke 11 V, arus I_C naik perlahan dari 7,0 mA menjadi 7,95 mA. Kemiringannya menunjukkan r_o ≈ 10 V / 0,95 mA = 10,5 kOhm. Latihan: Apa yang terlihat pada kurva jika suhu transistor naik 40 °C? [Jawaban: Seluruh keluarga kurva I_C bergeser naik karena h_FE meningkat terhadap suhu].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas peta batas SOA (dibahas di Bab 14).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar metode garis beban grafis di Bab 7 dan efek Early di Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggambar garis aktif sejajar sempurna dengan sumbu horizontal sehingga mengabaikan efek Early.</p>

  </details>

</details>


<details>
<summary><h2>Bab 5: Pengaruh Suhu dan Arus terhadap h_FE (h_FE vs Temperature &amp; I_C)</h2></summary>

<p><strong>Catatan:</strong> Menganalisis mengapa penguatan arus BJT tidak pernah konstan terhadap perubahan suhu sambungan maupun level arus kolektor.</p>


  <details>
  <summary><h3>A. Ketergantungan h_FE terhadap Suhu Sambungan (T_j)</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas suhu kriogenik di bawah -65 °C.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan secara kuantitatif kenaikan h_FE saat transistor memanas serta penurunan drastisnya pada suhu dingin.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Kenaikan suhu meningkatkan waktu hidup pembawa minoritas tau_B dan energi termal pembawa sehingga mengurangi rekombinasi di basis.</li>
<li>Secara empiris pada silikon, h_FE naik sekitar +0,5% hingga +0,7% per °C (kira-kira dua kali lipat dari -55 °C ke +125 °C).</li>
<li>Pada suhu dingin (-40 °C hingga -55 °C), h_FE dapat turun hingga 40–50% dari nilai pada 25 °C.</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/2n3903-d.pdf">onsemi 2N3903/2N3904 NPN General Purpose Amplifier Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Aproksimasi lokal: h_FE(T) ≈ h_FE(25 °C) × (1 + k_beta × (T - 25)), dengan koefisien suhu positif k_beta ≈ +0,005 s.d. +0,007 /°C.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Baca grafik Normalized DC Current Gain terhadap I_C pada kurva -55 °C, +25 °C, dan +125 °C.</li><li>Hitung nilai h_FE terburuk pada suhu operasional terendah untuk sakelar.</li><li>Hitung nilai h_FE tertinggi pada suhu operasional tertinggi untuk mengecek pergeseran titik Q.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Suatu unit 2N3904 memiliki h_FE = 100 pada 25 °C dan I_C = 10 mA. Pada -40 °C (delta_T = -65 °C) dengan k_beta = 0,006/°C, nilai h_FE turun menjadi sekitar 100 × (1 - 0,39) = 61. Latihan: Mengapa sakelar BJT yang tampak bekerja baik di ruangan 25 °C sering gagal jenuh saat dipakai di lingkungan beku? [Jawaban: Karena h_FE turun drastis pada suhu dingin sementara V_BE naik, sehingga arus basis dari penggerak berkurang dan tidak cukup menjenuhkan transistor].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas suhu kriogenik di bawah -65 °C.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai langsung dalam perhitungan margin <em>worst-case</em> di Bab 8 dan Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Menguji prototipe hanya di meja laboratorium bersuhu ruang dan menganggap sakelar akan bekerja di suhu ekstrem.</p>

  </details>

  <details>
  <summary><h3>B. Koefisien Suhu Negatif V_BE dan Risiko Thermal Runaway</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas rangkaian sensor suhu PTAT/bandgap presisi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan hubungan timbal balik antara penurunan V_BE sekitar -2 mV/°C, naiknya I_C, dan pemanasan mandiri.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Tegangan sambungan V_BE turun sekitar -1,8 hingga -2,2 mV setiap kenaikan suhu 1 °C pada arus konstan.</li>
<li>Jika V_BE dipertahankan tetap oleh sumber tegangan keras, penurunan ambang memicu kenaikan arus I_C eksponensial.</li>
<li>Kenaikan I_C memperbesar disipasi daya P_D = V_CE × I_C yang kembali menaikkan suhu (<em>thermal runaway</em>).</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/2n3906-d.pdf">onsemi 2N3905/2N3906 PNP General Purpose Amplifier Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>dV_BE / dT ≈ -2 mV/°C. Kriteria bebas <em>thermal runaway</em> mensyaratkan perubahan daya disipasi terhadap suhu: dP_D/dT_j &lt; 1 / R_thetaJA.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Hitung pergeseran V_BE pada rentang suhu kerja yang direncanakan.</li><li>Pasang resistor degenerasi emiter R_E untuk memberikan umpan balik negatif termal.</li><li>Pastikan stabilitas bias tidak mengandalkan sumber tegangan V_BE langsung.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada suhu naik dari 25 °C ke 75 °C (delta_T = +50 °C), V_BE turun sekitar 50 × 2 mV = 100 mV. Jika R_E tidak ada, penurunan V_BE sebesar 100 mV pada V_T = 26 mV akan menaikkan arus I_C sebesar exp(100/26) ≈ 47 kali lipat. Latihan: Bagaimana resistor R_E menahan lonjakan tersebut? [Jawaban: Kenaikan arus I_E menaikkan jatuh tegangan V_E = I_E × R_E sehingga menurunkan V_BE secara otomatis].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rangkaian sensor suhu PTAT/bandgap presisi.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi landasan perancangan bias stabilitas tinggi di Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghubungkan dua transistor BJT secara paralel tanpa resistor penyeimbang emiter sehingga salah satunya mengambil seluruh arus.</p>

  </details>

  <details>
  <summary><h3>C. Bentuk Lonceng Kurva h_FE terhadap Arus Kolektor (I_C)</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas transistor daya frekuensi radio (RF).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengurai penyebab turunnya h_FE di daerah arus sangat rendah dan di daerah arus sangat tinggi.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Di arus sangat rendah (mikroampere), arus rekombinasi di daerah deplesi BE (parameter SPICE <code>Ise</code>, <code>Ne</code>) menjadi dominan sehingga menurunkan gain.</li>
<li>Di arus menengah (1–20 mA pada 2N3904), rekombinasi deplesi terlampaui dan h_FE mencapai dataran puncak maksimum.</li>
<li>Di arus tinggi (&gt;50 mA pada 2N3904), injeksi tingkat tinggi (parameter <code>Ikf</code>) dan efek Kirk menurunkan efisiensi injeksi serta melebarkan basis efektif.</li>
<li>Sumber: <a href="https://www.farnell.com/datasheets/1849425.pdf">onsemi/Fairchild 2N3904 SPICE Model &amp; Specifications (Farnell)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Arus knee injeksi tinggi <code>Ikf</code> pada model 2N3904 adalah 66,78 mA; di atas arus ini I_C hanya tumbuh mendekati akar kuadrat terhadap exp(V_BE / 2V_T).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Identifikasi arus puncak h_FE pada kurva <em>datasheet</em> (sekitar 10 mA untuk 2N3904/2N3906).</li><li>Periksa penurunan gain ketika beroperasi dekat rating arus maksimum.</li><li>Pilih transistor berkapasitas arus lebih besar (misalnya PN2222A untuk &gt;100 mA) jika membutuhkan gain tetap tinggi.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada 2N3906 (V_CE = -1 V), h_FE minimum turun dari 100 (pada -10 mA) menjadi 60 (pada -50 mA) dan hanya 30 (pada -100 mA). Latihan: Jika beban membutuhkan 120 mA, lebih bijak memilih 2N3904 (I_C(max) 200 mA) atau PN2222A (I_C(max) 600 mA)? [Jawaban: PN2222A karena pada 120 mA masih jauh di bawah arus maksimum sehingga h_FE dan V_CE(sat) jauh lebih baik].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas transistor daya frekuensi radio (RF).</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan data tabel spesifikasi pada Bab 1 dan strategi pemilihan transistor pada Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan h_FE = 100 tetap berlaku ketika menarik arus 180 mA dari transistor kecil 200 mA.</p>

  </details>

  <details>
  <summary><h3>D. Pemanasan Mandiri (Self-Heating) Saat Operasi Kontinu</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas pendingin heatsink eksternal TO-220.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung kenaikan suhu sambungan internal akibat disipasi daya dan efek balik terhadap h_FE serta V_BE.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Suhu sambungan selalu lebih tinggi dari suhu lingkungan: T_j = T_A + P_D × R_thetaJA.</li>
<li>Pada paket TO-92 seperti 2N3904, resistansi termal R_thetaJA = 200 °C/W.</li>
<li>Disipasi 300 mW pada suhu ruang 25 °C menaikkan suhu sambungan sebesar 60 °C menjadi 85 °C.</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/2n3903-d.pdf">onsemi 2N3903/2N3904 NPN General Purpose Amplifier Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>P_D = V_CE × I_C + V_BE × I_B; T_j = T_A + P_D × R_thetaJA; <em>derating</em> 2N3904 adalah 5,0 mW/°C di atas T_A = 25 °C.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Hitung daya disipasi total pada titik kerja terburuk.</li><li>Kalikan P_D dengan R_thetaJA untuk memperoleh kenaikan suhu sambungan delta_T.</li><li>Iterasi ulang nilai V_BE dan h_FE bila delta_T &gt; 20 °C.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah 2N3904 beroperasi di V_CE = 10 V, I_C = 25 mA pada T_A = 30 °C. Maka P_D ≈ 0,25 W dan T_j = 30 + (0,25 × 200) = 80 °C (kenaikan +50 °C). Latihan: Berapa daya maksimum yang diizinkan 2N3904 pada suhu ruang tertutup T_A = 65 °C? [Jawaban: P_D(max) = 625 mW - (65 - 25) × 5,0 mW/°C = 425 mW].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pendingin heatsink eksternal TO-220.</p>

  <h4>Keterkaitan</h4>
  <p>Dilanjutkan secara penuh pada analisis termal dan SOA di Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Membaca rating 625 mW pada T_A = 25 °C sebagai daya aman di dalam kotak tertutup bersuhu 60 °C.</p>

  </details>

  <details>
  <summary><h3>E. Parameter Model Suhu SPICE (Xti dan Xtb)</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas simulasi termal-elektrik tergandeng (<em>self-heating</em> subcircuit).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenal bagaimana simulator SPICE memodelkan pergeseran I_S dan beta terhadap suhu lingkungan.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Parameter <code>Xti</code> mengatur eksponen ketergantungan suhu arus saturasi I_S (biasanya 3 untuk silikon BJT).</li>
<li>Parameter <code>Xtb</code> mengatur ketergantungan suhu penguatan arus forward dan reverse beta (pada 2N3904: <code>Xtb = 1.5</code>).</li>
<li>Parameter <code>Eg</code> (1,11 eV untuk silikon) menentukan kemiringan penurunan V_BE terhadap suhu.</li>
<li>Sumber: <a href="https://www.farnell.com/datasheets/1849425.pdf">onsemi/Fairchild 2N3904 SPICE Model &amp; Specifications (Farnell)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada SPICE: Bf(T) = Bf(Tnom) × (T / Tnom)^Xtb.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Periksa parameter suhu di dalam teks <code>.model</code> pabrikan.</li><li>Jalankan direktif <code>.step temp -40 25 125</code> untuk melihat efek gabungan V_BE dan h_FE.</li><li>Bandingkan kurva simulasi dengan grafik <em>datasheet</em> pada -55 °C dan +125 °C.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan <code>Xtb = 1.5</code> dan Tnom = 300 K (27 °C), saat suhu naik ke 398 K (125 °C), rasio Bf(398)/Bf(300) = (398/300)^1,5 = 1,53 kali lipat. Latihan: Berapa penurunan rasio Bf saat suhu turun ke 233 K (-40 °C)? [Jawaban: (233/300)^1,5 = 0,68 kali lipat atau turun 32%].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas simulasi termal-elektrik tergandeng (<em>self-heating</em> subcircuit).</p>

  <h4>Keterkaitan</h4>
  <p>Diterapkan dalam skrip simulasi Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira simulasi <code>.op</code> standar pada 27 °C otomatis mencakup perilaku komponen pada cuaca ekstrem.</p>

  </details>

</details>


<details>
<summary><h2>Bab 6: Efek Early (Modulasi Lebar Basis) dan Resistansi Keluaran r_o</h2></summary>

<p><strong>Catatan:</strong> Memahami alasan ketidaksempurnaan BJT sebagai sumber arus ideal ketika tegangan kolektor-emiter V_CE berubah.</p>


  <details>
  <summary><h3>A. Mekanisme Fisik Modulasi Lebar Basis (Base-Width Modulation)</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas efek <em>punch-through</em> pada tegangan ekstrem (dibahas di Bab 14).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana kenaikan tegangan balik kolektor-basis memperlebar lapisan deplesi dan menyempitkan basis efektif.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Saat V_CB (atau V_CE) meningkat, lapisan deplesi sambungan BC meluas ke dalam daerah basis yang berdoping lebih ringan.</li>
<li>Penyempitan lebar basis efektif W_B meningkatkan gradien konsentrasi pembawa minoritas di basis.</li>
<li>Gradien lebih curam menaikkan arus difusi kolektor I_C dan menurunkan rekombinasi sehingga beta sedikit naik.</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/2n3903-d.pdf">onsemi 2N3903/2N3904 NPN General Purpose Amplifier Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Efek Early adalah ketergantungan arus kolektor I_C terhadap tegangan V_CE di region aktif akibat penyempitan lebar basis netral W_B.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Amati arah pergeseran batas deplesi ke sisi basis berdoping lebih rendah.</li><li>Hubungkan penyempitan W_B dengan kenaikan gradien difusi dn/dx.</li><li>Catat bahwa akibat efek ini I_C tidak lagi datar sempurna terhadap V_CE.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Transistor dengan basis tipis dan doping basis rendah memiliki tegangan Early lebih kecil (misalnya 30–50 V) karena pelebaran deplesi mengambil fraksi lebih besar dari W_B. Latihan: Bagaimana pabrikan menaikkan tegangan Early V_A? [Jawaban: Dengan menaikkan doping basis relatif terhadap kolektor atau memperlebar basis, meski berisiko sedikit menurunkan beta].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas efek <em>punch-through</em> pada tegangan ekstrem (dibahas di Bab 14).</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan kemiringan kurva output yang sudah diperkenalkan pada Subbab 4.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap arus kolektor 100% kebal terhadap perubahan tegangan suplai kolektor V_CC.</p>

  </details>

  <details>
  <summary><h3>B. Tegangan Early (V_A) dan Persamaan Arus Kolektor Koreksi</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas parameter reverse <em>Early voltage</em> (Var) secara mendalam.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan parameter V_A untuk menghitung kenaikan I_C terhadap V_CE secara akurat.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Bila seluruh garis aktif kurva I_C vs V_CE diperpanjang ke kiri, mereka bertemu pada satu titik di sumbu tegangan negatif, yaitu -V_A.</li>
<li>Pada model 2N3904 SPICE, parameter <code>Vaf</code> = 74,03 V.</li>
<li>Semakin besar V_A, semakin dekat sifat BJT ke sumber arus ideal.</li>
<li>Sumber: <a href="https://www.farnell.com/datasheets/1849425.pdf">onsemi/Fairchild 2N3904 SPICE Model &amp; Specifications (Farnell)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>I_C = I_S × exp(V_BE / V_T) × (1 + V_CE / V_A).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Ambil nilai I_C0 pada V_CE referensi (misalnya V_CE1).</li><li>Gunakan perbandingan I_C2 / I_C1 = (V_A + V_CE2) / (V_A + V_CE1).</li><li>Cek apakah V_A &gt;&gt; V_CE untuk melihat besar galat bila efek Early diabaikan.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada 2N3904 (V_A = 74,03 V), arus I_C1 = 10,0 mA pada V_CE1 = 2 V. Jika V_CE dinaikkan ke 22 V (delta_V_CE = +20 V), maka I_C2 = 10,0 × (74,03 + 22) / (74,03 + 2) = 12,63 mA (naik 26,3%). Latihan: Berapakah arus I_C bila V_CE diubah menjadi 10 V? [Jawaban: 10,0 × (84,03 / 76,03) = 11,05 mA].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas parameter reverse <em>Early voltage</em> (Var) secara mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai langsung dalam desain cermin arus Bab 11 dan model sinyal kecil Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai rumus 1 + V_CE/V_A tanpa membedakan apakah V_C dihitung terhadap emiter (V_CE) atau basis (V_CB).</p>

  </details>

  <details>
  <summary><h3>C. Resistansi Keluaran Sinyal Kecil r_o</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas rangkaian cascode untuk menaikkan impedansi keluaran secara eksternal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung resistansi paralel keluaran r_o dari V_A dan arus kolektor I_C serta batas gain tegangan intrinsik.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Resistansi keluaran didefinisikan sebagai kebalikan turunan arus terhadap tegangan: r_o = (dI_C / dV_CE)^-1.</li>
<li>r_o berbanding terbalik dengan arus kolektor I_C: arus besar menurunkan r_o secara drastis.</li>
<li>Perkalian g_m × r_o menghasilkan batas atas gain tegangan intrinsik BJT yang bebas dari V_CC maupun I_C.</li>
<li>Sumber: <a href="https://www.farnell.com/datasheets/1849425.pdf">onsemi/Fairchild 2N3904 SPICE Model &amp; Specifications (Farnell)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>r_o = (V_A + V_CE) / I_C ≈ V_A / I_C. Gain tegangan intrinsik A_v(max) = g_m × r_o ≈ V_A / V_T.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Ambil nilai V_A dari <em>datasheet</em> atau parameter SPICE <code>Vaf</code>.</li><li>Bagi V_A (atau V_A + V_CE) dengan arus kolektor DC titik Q.</li><li>Bandingkan r_o terhadap resistor beban kolektor R_C; bila R_C &lt;&lt; r_o efek Early dapat diabaikan pada perhitungan gain kasar.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada 2N3904 (V_A = 74,03 V) dengan I_C = 1 mA, r_o ≈ 74,03 kOhm. Gain intrinsik g_m × r_o = 74,03 / 0,02585 ≈ 2864. Latihan: Jika arus dinaikkan ke 20 mA, berapakah nilai r_o? [Jawaban: 74,03 V / 0,020 A ≈ 3,70 kOhm].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rangkaian cascode untuk menaikkan impedansi keluaran secara eksternal.</p>

  <h4>Keterkaitan</h4>
  <p>Menentukan batas akurasi beban aktif dan sumber arus di Bab 11 serta penguatan Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap r_o bernilai tetap (misalnya selalu 50 kOhm) meskipun arus kolektor berubah dari 0,1 mA ke 50 mA.</p>

  </details>

  <details>
  <summary><h3>D. Pengaruh Efek Early pada h_FE terhadap V_CE</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas koreksi Early balik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa menaikkan V_CE turut sedikit meningkatkan nilai h_FE dan bagaimana <em>datasheet</em> menguji h_FE pada V_CE tertentu.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Ketika V_CE naik, I_C bertambah sebesar faktor (1 + V_CE / V_A) sementara I_B nyaris konstan.</li>
<li>Akibatnya, h_FE = I_C / I_B ikut naik sebanding dengan faktor (1 + V_CE / V_A).</li>
<li>Inilah alasan <em>datasheet</em> mencantumkan syarat V_CE = 1,0 V atau V_CE = 5,0 V tepat di sebelah kolom h_FE.</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/bc550-d.pdf">onsemi BC546/BC547/BC548/BC550 General Purpose Transistors Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>h_FE(V_CE2) ≈ h_FE(V_CE1) × (V_A + V_CE2) / (V_A + V_CE1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Catat V_CE pengujian <em>datasheet</em> (misalnya 1 V pada 2N3904/2N3906, 5 V pada BC547B).</li><li>Skalakan perkiraan h_FE apabila transistor beroperasi pada V_CE jauh lebih tinggi (misalnya 20 V).</li><li>Verifikasi margin daya disipasi akibat naiknya arus I_C.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah 2N3904 (V_A = 74 V) diukur h_FE = 150 pada V_CE = 1 V. Jika diuji pada V_CE = 15 V, h_FE naik menjadi 150 × (89 / 75) ≈ 178. Latihan: Apa dampak efek ini pada perbandingan antara 2N3904 (V_CE uji 1 V) dengan BC547B (V_CE uji 5 V)? [Jawaban: Membandingkan langsung keduanya tanpa koreksi sedikit menguntungkan BC547B karena V_CE ujinya lebih tinggi].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas koreksi Early balik.</p>

  <h4>Keterkaitan</h4>
  <p>Membantu penafsiran tabel spesifikasi lintas perangkat di Bab 1 dan Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyalahkan alat ukur ketika h_FE terukur di V_CE = 12 V lebih tinggi 15% dibanding pengujian di V_CE = 1 V.</p>

  </details>

  <details>
  <summary><h3>E. Eksperimen Ekstraksi Tegangan Early V_A di Meja Uji</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas otomatisasi GPIB/SCPI.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun prosedur sederhana untuk mengukur nilai V_A transistor aktual dari dua titik tegangan V_CE.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Gunakan sumber arus basis tetap atau resistor basis besar dari catu stabil agar I_B konstan.</li>
<li>Ukur I_C pada V_CE1 = 2 V dan V_CE2 = 12 V (dengan pulsa cepat agar suhu tidak bergeser).</li>
<li>Hitung V_A = (I_C1 × V_CE2 - I_C2 × V_CE1) / (I_C2 - I_C1).</li>
<li>Sumber: <a href="https://www.farnell.com/datasheets/1849425.pdf">onsemi/Fairchild 2N3904 SPICE Model &amp; Specifications (Farnell)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pendekatan kemiringan linier: m = (I_C2 - I_C1) / (V_CE2 - V_CE1); V_A ≈ I_C1 / m - V_CE1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Atur I_B sehingga I_C sekitar 1–2 mA (mencegah <em>self-heating</em> besar).</li><li>Catat V_CE1, I_C1 lalu naikkan ke V_CE2 dan catat I_C2 dalam waktu &lt;1 detik.</li><li>Masukkan data ke rumus ekstraksi V_A dan bandingkan dengan model SPICE.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada I_B konstan terukur I_C1 = 2,00 mA di V_CE1 = 2 V dan I_C2 = 2,27 mA di V_CE2 = 12 V. Maka m = 0,027 mA/V, dan V_A ≈ (2,00 / 0,027) - 2 ≈ 72,1 V (sangat dekat dengan model 74,03 V). Latihan: Mengapa pengujian harus dilakukan cepat atau berpulsa? [Jawaban: Agar kenaikan daya P_D = V_CE × I_C tidak memanaskan sambungan dan mencampurkan efek suhu ke dalam hitungan V_A].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas otomatisasi GPIB/SCPI.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pengujian karakteristik lengkap di Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengukur V_CE2 dalam kondisi lama sehingga transistor memanas dan hasil ekstraksi V_A terlihat jauh lebih rendah dari aslinya.</p>

  </details>

</details>


<details>
<summary><h2>Bab 7: Analisis Garis Beban DC dan Titik Kerja (Q-Point)</h2></summary>

<p><strong>Catatan:</strong> Menggabungkan persamaan karakteristik transistor dengan persamaan Kirchhoff rangkaian luar untuk menetapkan titik Q yang optimal.</p>


  <details>
  <summary><h3>A. Menurunkan Persamaan Garis Beban DC</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas garis beban AC dengan kapasitor bypass (dibahas singkat di Bab 15).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggambar garis batas semua kemungkinan pasangan (V_CE, I_C) yang diizinkan oleh rangkaian kolektor-emiter.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Hukum tegangan Kirchhoff pada loop kolektor-emiter: V_CC = I_C × R_C + V_CE + I_E × R_E.</li>
<li>Dengan pendekatan I_E ≈ I_C, persamaan menjadi garis lurus: I_C = (V_CC - V_CE) / (R_C + R_E).</li>
<li>Dua titik potong kunci adalah titik <em>cutoff</em> (V_CE = V_CC, I_C = 0) dan arus saturasi ideal (V_CE = 0, I_C = V_CC / (R_C + R_E)).</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/2n3903-d.pdf">onsemi 2N3903/2N3904 NPN General Purpose Amplifier Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Garis beban DC: I_C = -(1 / R_DC) × V_CE + V_CC / R_DC, di mana R_DC = R_C + R_E.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Hitung resistansi DC total R_DC = R_C + R_E.</li><li>Tentukan titik potong sumbu mendatar V_CE(max) = V_CC.</li><li>Tentukan titik potong sumbu tegak I_C(max) = V_CC / R_DC lalu hubungkan dengan garis lurus.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Rangkaian memiliki V_CC = 12 V, R_C = 2,2 kOhm, dan R_E = 1,0 kOhm (R_DC = 3,2 kOhm). Titik potong <em>cutoff</em> adalah 12 V, dan arus maksimum teoritis 12 / 3,2 k = 3,75 mA. Latihan: Bila <em>Q-point</em> berada di tengah (V_CE = 6 V), berapakah arus I_C? [Jawaban: (12 - 6) / 3,2 k = 1,875 mA].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas garis beban AC dengan kapasitor bypass (dibahas singkat di Bab 15).</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai untuk menganalisis pergeseran titik Q pada Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memasukkan hambatan resistor emiter R_E ke dalam penyebut persamaan garis beban.</p>

  </details>

  <details>
  <summary><h3>B. Pemilihan Lokasi Titik Q untuk Ayunan Sinyal Maksimum</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas desain kelas AB atau dorong-tarik (push-pull).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menempatkan titik kerja di tengah ruang ayunan agar sinyal tidak terpotong di puncak maupun lembah.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Ayunan ke atas menuju saturasi dibatasi oleh (V_CEQ - V_CE(sat)) atau jatuh tegangan pada R_C.</li>
<li>Ayunan ke bawah menuju <em>cutoff</em> dibatasi oleh tegangan jatuh DC I_CQ × R_DC.</li>
<li>Untuk penguat DC murni tanpa kapasitor bypass, titik Q tengah berada di V_CEQ ≈ (V_CC + V_CE(sat)) / 2.</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/bc550-d.pdf">onsemi BC546/BC547/BC548/BC550 General Purpose Transistors Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>I_CQ(opt) ≈ V_CC / (2 × R_DC) dengan V_CEQ ≈ V_CC / 2.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tentukan tegangan catu V_CC dan resistansi R_DC.</li><li>Pilih I_CQ di sekitar separuh arus saturasi maksimum.</li><li>Verifikasi disipasi daya P_D = V_CEQ × I_CQ masih aman dengan margin besar.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan V_CC = 12 V, R_C = 2 kOhm, R_E = 1 kOhm, titik Q di I_CQ = 2 mA memberi V_CEQ = 12 - 2 × 3 = 6 V. Jarak ke <em>cutoff</em> adalah 6 V dan jarak ke batas saturasi (~0,2 V) adalah 5,8 V. Latihan: Apa yang terjadi jika I_CQ dinaikkan ke 3,5 mA? [Jawaban: V_CEQ turun ke 1,5 V sehingga puncak sinyal negatif cepat mengalami pemotongan (clipping) di saturasi].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain kelas AB atau dorong-tarik (push-pull).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi target desain rangkaian pembagi tegangan di Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menempatkan titik Q terlalu dekat dengan V_CC sehingga sinyal langsung terpotong di sisi <em>cutoff</em>.</p>

  </details>

  <details>
  <summary><h3>C. Hiperbola Disipasi Daya Maksimum pada Bidang I_C vs V_CE</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas <em>second breakdown</em> pulsa energi tinggi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memplot kurva batas aman daya P_D(max) bersama garis beban agar tidak melanggar batas termal saat transisi.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Kurva batas daya P_D(max) berbentuk hiperbola: I_C = P_D(max) / V_CE.</li>
<li>Titik terpanas pada garis beban DC lurus selalu berada tepat di titik tengah (V_CE = V_CC / 2).</li>
<li>Disipasi puncak pada garis beban adalah P_max = V_CC^2 / (4 × R_DC).</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/2n3903-d.pdf">onsemi 2N3903/2N3904 NPN General Purpose Amplifier Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Syarat garis beban selalu berada di bawah hiperbola daya: V_CC^2 / (4 × R_DC) &lt; P_D(max).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Hitung daya maksimum garis beban di titik tengah V_CC / 2.</li><li>Bandingkan dengan rating daya yang sudah di-derate pada suhu lingkungan maksimum.</li><li>Perbesar nilai R_DC atau ganti ke paket daya lebih besar jika kurva saling memotong.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah 2N3904 (P_D(max) = 625 mW @ 25 °C) dipasang pada V_CC = 20 V dengan R_C = 100 Ohm. Daya titik tengah garis beban = 20^2 / (4 × 100) = 1,0 W (&gt; 625 mW!). Transistor akan rusak jika tersangkut di area aktif tengah. Latihan: Berapa R_C minimum agar daya garis beban tidak melebihi 500 mW pada 20 V? [Jawaban: R_C &gt;= 400 / (4 × 0,5) = 200 Ohm].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas <em>second breakdown</em> pulsa energi tinggi.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung langsung dengan batasan termal dan SOA di Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya memeriksa daya di kondisi ON penuh dan OFF penuh, padahal saat transisi melewati titik tengah daya memuncak tajam.</p>

  </details>

  <details>
  <summary><h3>D. Bias Basis Tetap (Fixed Base Bias) dan Kelemahannya</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas rangkaian penguat audio dengan bias ini karena tidak stabil.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis topologi bias satu resistor paling sederhana dan membuktikan mengapa ia sangat sensitif terhadap beta.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Topologi hanya memakai satu resistor R_B dari V_CC ke basis dan satu resistor R_C di kolektor.</li>
<li>Arus basis I_B = (V_CC - V_BE) / R_B praktis tetap tidak peduli nilai beta.</li>
<li>Akibatnya, I_C = beta × I_B bergeser 1:1 mengikuti perubahan beta antar unit maupun suhu.</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/bc550-d.pdf">onsemi BC546/BC547/BC548/BC550 General Purpose Transistors Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>S(beta) = (dI_C / I_C) / (dbeta / beta) = 1 (sensitivitas 100% terhadap variasi beta).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Hitung I_B = (V_CC - 0,7) / R_B.</li><li>Kalikan dengan beta_min dan beta_max untuk melihat rentang I_C.</li><li>Periksa apakah unit beta_max langsung terjatuh ke saturasi.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: V_CC = 12 V, R_C = 2 kOhm, R_B = 1,13 MOhm (I_B = 10 mikroampere). Bila beta = 150, I_C = 1,5 mA dan V_CE = 9 V. Bila beta = 450 (unit lain BC547B), I_C = 4,5 mA dan V_CE = 3 V. Jika beta = 600, transistor saturasi! Latihan: Mengapa bias ini masih sering dipakai pada sakelar digital? [Jawaban: Karena sakelar justru sengaja dirancang masuk saturasi penuh atau <em>cutoff</em> total, bukan titik Q linear].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rangkaian penguat audio dengan bias ini karena tidak stabil.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pembanding langsung keunggulan umpan balik emiter pada Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan bias basis tetap untuk rangkaian penguat analog produksi massal.</p>

  </details>

  <details>
  <summary><h3>E. Bias Umpan Balik Kolektor (Collector-Feedback Bias)</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas penurunan impedansi masukan AC akibat efek Miller pada R_B.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis topologi dua resistor yang menautkan basis ke tegangan kolektor sehingga memberikan umpan balik negatif DC.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Resistor R_B dihubungkan dari terminal kolektor (bukan V_CC) ke basis.</li>
<li>Ketika beta naik sehingga I_C naik, tegangan kolektor V_C turun; ini langsung mengurangi arus I_B dan menahan kenaikan I_C.</li>
<li>Sangat ringkas (hanya 2 resistor) dan secara otomatis mencegah saturasi keras pada variasi beta wajar.</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/2n3903-d.pdf">onsemi 2N3903/2N3904 NPN General Purpose Amplifier Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>I_B = (V_CC - V_BE) / (R_B + (beta + 1) × R_C).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tulis loop dari V_CC melewati R_C, R_B, dan sambungan BE ke ground.</li><li>Pecahkan arus I_B lalu hitung I_C = beta × I_B.</li><li>Verifikasi V_CE = V_CC - (I_C + I_B) × R_C.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: V_CC = 12 V, R_C = 2,2 kOhm, R_B = 220 kOhm. Pada beta = 100, I_B = 11,3 / (220k + 222,2k) = 25,5 mikroampere, I_C = 2,55 mA, V_CE = 6,33 V. Pada beta = 300, I_B = 11,3 / (220k + 662,2k) = 12,8 mikroampere, I_C = 3,84 mA, V_CE = 3,52 V. Latihan: Mengapa I_C hanya naik 50% walau beta naik 300%? [Jawaban: Karena turunnya V_C secara otomatis memangkas arus basis melalui R_B].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penurunan impedansi masukan AC akibat efek Miller pada R_B.</p>

  <h4>Keterkaitan</h4>
  <p>Alternatif ringkas sebelum membahas pembagi tegangan di Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memasukkan arus I_B yang juga mengalir melewati R_C saat menghitung tegangan V_C.</p>

  </details>

</details>


<details>
<summary><h2>Bab 8: Bias Pembagi Tegangan dan Stabilitas Titik Q (Worst-Case)</h2></summary>

<p><strong>Catatan:</strong> Merancang topologi bias empat resistor standar industri agar titik Q kebal terhadap variasi beta maupun perubahan suhu.</p>


  <details>
  <summary><h3>A. Analisis Eksak Thevenin pada Bias Pembagi Tegangan</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas kapasitor bypass emiter C_E.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyederhanakan jaringan R_1 dan R_2 menjadi sumber tegangan Thevenin V_TH dan resistansi seri R_TH.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>V_TH = V_CC × R_2 / (R_1 + R_2) dan R_TH = R_1 || R_2.</li>
<li>Hukum tegangan pada loop basis-emiter menghasilkan persamaan arus basis eksak.</li>
<li>Resistor emiter R_E memunculkan umpan balik negatif yang kuat sehingga meminimalkan ketergantungan beta.</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/2n3903-d.pdf">onsemi 2N3903/2N3904 NPN General Purpose Amplifier Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>I_B = (V_TH - V_BE) / (R_TH + (beta + 1) × R_E); I_C = beta × I_B.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Hitung V_TH dan R_TH dari pasangan resistor pembagi tegangan.</li><li>Selesaikan I_B dengan memasukkan batas beta terendah dan tertinggi.</li><li>Hitung V_CE = V_CC - I_C × R_C - I_E × R_E dan cek margin ke saturasi.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: V_CC = 12 V, R_1 = 33 kOhm, R_2 = 10 kOhm, R_C = 2,2 kOhm, R_E = 1,0 kOhm. Maka V_TH = 2,79 V dan R_TH = 7,67 kOhm. Untuk beta = 150, I_B = (2,79 - 0,7) / (7,67k + 151k) = 13,17 mikroampere, I_C = 1,98 mA, V_CE = 5,65 V. Latihan: Jika beta melompat ke 300, berapakah I_C baru? [Jawaban: I_B = 2,09 / 308,67k = 6,77 mikroampere, I_C = 2,03 mA — hanya bergeser +2,5%!].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kapasitor bypass emiter C_E.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi utama stabilisasi rangkaian analog linear.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan R_TH saat nilai R_1 dan R_2 terlalu besar (misalnya ratusan kOhm) sehingga arus basis mengubah tegangan pembagi.</p>

  </details>

  <details>
  <summary><h3>B. Aturan Stiff Voltage Divider (R_TH &lt;= 0,1 × beta_min × R_E)</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas bias aktif menggunakan sumber arus cermin IC.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan aturan praktis cepat untuk menentukan ukuran pembagi tegangan tanpa mengorbankan konsumsi daya berlebihan.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Agar arus pembagi mendominasi arus basis, buat (beta_min + 1) × R_E &gt;= 10 × R_TH.</li>
<li>Dengan kondisi stiff divider, tegangan basis V_B praktis sama dengan V_TH dan I_E ≈ (V_B - V_BE) / R_E.</li>
<li>Kompromi: nilai R_1 dan R_2 terlalu kecil menaikkan konsumsi daya diam dan menurunkan impedansi masukan.</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/bc550-d.pdf">onsemi BC546/BC547/BC548/BC550 General Purpose Transistors Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Syarat stiff divider: R_TH &lt;= 0,1 × beta_min × R_E (atau arus pembagi I_div &gt;= 10 × I_B(max)).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Pilih arus titik kerja I_CQ dan tegangan V_E ≈ 1–2 V (atau 10–20% dari V_CC).</li><li>Hitung R_E = V_E / I_CQ dan target V_B = V_E + 0,7 V.</li><li>Pilih I_div sekitar 10 × (I_CQ / beta_min) untuk menentukan R_1 dan R_2.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk I_CQ = 2 mA, beta_min = 100, dan R_E = 1 kOhm, maka I_B(max) = 20 mikroampere. Arus pembagi ideal minimal 0,2 mA. Bila V_CC = 12 V, total R_1 + R_2 ≈ 60 kOhm (misalnya 47 kOhm dan 15 kOhm). Latihan: Cek apakah R_TH = 47k || 15k = 11,4 kOhm memenuhi aturan? [Jawaban: 0,1 × 100 × 1 kOhm = 10 kOhm; nilai 11,4 kOhm berada sangat dekat batas wajar].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas bias aktif menggunakan sumber arus cermin IC.</p>

  <h4>Keterkaitan</h4>
  <p>Mempercepat desain awal sebelum validasi eksak Thevenin.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih pembagi tegangan terlalu besar untuk menghemat baterai tetapi melupakan arus basis yang menarik turun V_B.</p>

  </details>

  <details>
  <summary><h3>C. Faktor Stabilitas terhadap I_CBO, V_BE, dan Beta</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas kompensasi dioda eksternal pada basis (dibahas di Bab 11).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan sensitivitas matematis perubahan arus kolektor terhadap ketiga sumber ketidakstabilan utama.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Faktor stabilitas S_I = dI_C / dI_CBO idealnya mendekati 1 (dicapai bila R_TH / R_E kecil).</li>
<li>Faktor stabilitas S_V = dI_C / dV_BE ≈ -1 / R_E (semakin besar V_E, semakin kecil persentase pergeseran I_C).</li>
<li>Aturan praktis: memilih V_E &gt;= 1,5–2,0 V menekan pengaruh penurunan V_BE sebesar 100 mV menjadi di bawah 6%.</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/2n3903-d.pdf">onsemi 2N3903/2N3904 NPN General Purpose Amplifier Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>S_I = (beta + 1) × (1 + R_TH / R_E) / (beta + 1 + R_TH / R_E); S_V = -beta / (R_TH + (beta + 1) × R_E).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Hitung rasio R_TH / R_E untuk mengevaluasi kekebalan terhadap arus bocor.</li><li>Periksa perbandingan delta_V_BE / (V_TH - V_BE) untuk melihat pergeseran arus terhadap suhu.</li><li>Pastikan nilai V_E tidak terlalu besar sehingga memotong ruang ayunan V_CE.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada V_TH = 2,7 V dan V_BE = 0,7 V (selisih 2,0 V), kenaikan suhu +50 °C menurunkan V_BE sekitar 0,1 V. Persentase kenaikan arus hanya 0,1 / 2,0 = +5%. Latihan: Apa jadinya bila V_TH hanya 0,9 V (V_E = 0,2 V)? [Jawaban: Kenaikan arus mencapai 0,1 / 0,2 = +50%, sangat tidak stabil terhadap suhu].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kompensasi dioda eksternal pada basis (dibahas di Bab 11).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi ukuran kuantitatif ketangguhan titik kerja di Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Merancang R_E terlalu kecil sehingga perubahan V_BE akibat suhu langsung menggeser titik Q ke arah saturasi.</p>

  </details>

  <details>
  <summary><h3>D. Desain Pembagi Tegangan untuk Transistor PNP</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas suplai simetris dual-rail ±V (dibahas di Bab 9).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengadaptasi seluruh persamaan pembagi tegangan untuk 2N3906 dengan referensi ke rel positif V_CC.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Pada PNP, emiter terhubung melalui R_E ke rel positif V_CC, sedangkan kolektor menuju R_C ke ground.</li>
<li>Hitung tegangan basis relatif terhadap rel positif: V_EB = V_CC - V_B - V_RE.</li>
<li>Arus pembagi yang diacu ke V_CC memastikan variasi V_CC tidak langsung menggeser V_EB.</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/2n3906-d.pdf">onsemi 2N3905/2N3906 PNP General Purpose Amplifier Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>V_TH(dari V_CC) = V_CC × R_1 / (R_1 + R_2), dengan R_1 ke V_CC dan R_2 ke ground; I_E ≈ (V_TH - V_EB) / R_E.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Gambar R_E di atas emiter (ke +V_CC) dan R_C di bawah kolektor (ke ground).</li><li>Gunakan rel positif sebagai acuan potensial saat menghitung V_EB.</li><li>Verifikasi bahwa tegangan kolektor V_C berada cukup jauh di bawah tegangan basis V_B (V_EC &gt; V_EC(sat)).</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menggunakan 2N3906 pada V_CC = 12 V, R_1 = 10 kOhm (ke +12 V), R_2 = 33 kOhm (ke ground), R_E = 1 kOhm, R_C = 2,2 kOhm. Tegangan V_B = 12 × 33 / 43 = 9,21 V. Sehingga V_E ≈ 9,21 + 0,7 = 9,91 V, I_E ≈ (12 - 9,91) / 1 k = 2,09 mA, dan V_C ≈ 4,60 V (V_EC = 5,31 V). Latihan: Apakah transistor berada di region aktif? [Jawaban: Ya, V_EB = 0,7 V maju dan V_C (4,60 V) jauh di bawah V_B (9,21 V)].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas suplai simetris dual-rail ±V (dibahas di Bab 9).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pasangan pelengkap untuk bias NPN dan rangkaian sisi tinggi di Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Tetap menggunakan ground sebagai acuan perhitungan V_E sehingga salah memasang R_1 dan R_2 terbalik.</p>

  </details>

  <details>
  <summary><h3>E. Analisis Toleransi Worst-Case (Corner Analysis)</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas simulasi Monte Carlo distribusi Gaussian.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji empat sudut terburuk kombinasi beta, suhu, V_CC, dan toleransi resistor 1%–5%.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Sudut arus tertinggi terjadi pada kombinasi: V_CC maks, suhu panas (V_BE min, beta maks), R_2 maks, R_1 min, dan R_E min.</li>
<li>Sudut arus terendah terjadi pada kombinasi: V_CC min, suhu dingin (V_BE maks, beta min), R_2 min, R_1 maks, dan R_E maks.</li>
<li>Rangkaian lulus jika pada kedua sudut tersebut transistor tetap di region aktif tanpa memotong daya P_D(max).</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/2n3903-d.pdf">onsemi 2N3903/2N3904 NPN General Purpose Amplifier Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rentang toleransi: R_min = R × (1 - tol), R_max = R × (1 + tol); gunakan tol = 0,01 untuk resistor film logam 1%.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Susun tabel dua kolom: Corner Rendah dan Corner Tinggi.</li><li>Masukkan seluruh batas ekstrem komponen dan catu daya.</li><li>Pastikan V_CE(min) di corner tinggi tetap &gt; 1,0 V dan P_D(max) tetap &lt; 50% rating ter-derate.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada rangkaian V_CC = 12 V ±5% (11,4–12,6 V), resistor 1%, suhu 0–70 °C (V_BE = 0,60–0,75 V), beta = 100–300, perhitungan corner memastikan I_C tetap berada dalam rentang 1,75 mA hingga 2,28 mA dan V_CE antara 4,7 V hingga 6,9 V. Latihan: Komponen mana yang paling sering memicu saturasi di corner tinggi? [Jawaban: Kombinasi kenaikan V_CC dan resistor R_C yang berada di batas atas toleransi].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas simulasi Monte Carlo distribusi Gaussian.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi verifikasi parameter di simulasi SPICE Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya menguji titik nominal lalu terkejut ketika 5% produksi gagal memenuhi spesifikasi.</p>

  </details>

</details>


<details>
<summary><h2>Bab 9: Bias Dual-Supply dan Tiga Konfigurasi Dasar BJT</h2></summary>

<p><strong>Catatan:</strong> Membandingkan konfigurasi <em>common-emitter</em> (CE), <em>common-collector</em> (CC), dan <em>common-base</em> (CB) beserta keunggulannya.</p>


  <details>
  <summary><h3>A. Bias Suplai Ganda (±V) Menggunakan Satu Resistor Emiter</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas penguat diferensial pasangan ekor panjang secara mendalam.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memanfaatkan rel positif dan negatif agar tegangan basis dapat berada dekat ground (0 V) untuk kestabilan luar biasa.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Dengan basis dihubungkan ke ground lewat R_B kecil dan emiter menuju -V_EE lewat R_E, tegangan V_E otomatis terkunci di sekitar -0,7 V.</li>
<li>Arus emiter menjadi sangat stabil: I_E ≈ (V_EE - 0,7) / R_E.</li>
<li>Hampir kebal terhadap variasi beta selama R_B / (beta + 1) &lt;&lt; R_E.</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/2n3903-d.pdf">onsemi 2N3903/2N3904 NPN General Purpose Amplifier Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>I_E = (V_EE - V_BE) / (R_E + R_B / (beta + 1)).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Pastikan arus basis kecil agar jatuh tegangan R_B × I_B &lt;&lt; 0,1 V.</li><li>Hitung I_E dan I_C, lalu tentukan R_C agar V_C berada di tengah antara 0 V dan +V_CC.</li><li>Cek tegangan V_CE = V_C - (-0,7 V) terhadap batas V_CEO.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada suplai ±12 V, R_B = 10 kOhm ke ground, R_E = 5,6 kOhm ke -12 V, R_C = 3,3 kOhm ke +12 V. Maka I_E ≈ 11,3 / 5,6 k = 2,02 mA, V_C = 12 - 2,02 × 3,3 = 5,33 V, dan V_CE = 5,33 - (-0,7) = 6,03 V. Latihan: Jika R_B dinaikkan ke 100 kOhm pada beta = 100, seberapa besar V_B turun dari 0 V? [Jawaban: I_B ≈ 20 mikroampere sehingga V_B ≈ -2,0 V, menggeser I_E turun cukup jauh].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penguat diferensial pasangan ekor panjang secara mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Sering digunakan dalam instrumen analog presisi dan penguat bertingkat.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghubungkan beban RL langsung ke basis sehingga memotong jalur DC ke ground.</p>

  </details>

  <details>
  <summary><h3>B. Konfigurasi Common-Emitter (CE) untuk Penguatan Daya</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas efek Miller bandwidth tinggi secara rinci.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi karakter terminal masukan (basis), keluaran (kolektor), serta sifat membalik fasa 180 derajat.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li><em>Common-emitter</em> adalah satu-satunya konfigurasi BJT yang menghasilkan penguatan tegangan dan arus secara bersamaan.</li>
<li>Sinyal keluaran di kolektor berlawanan fasa (180°) terhadap sinyal masukan di basis.</li>
<li>Impedansi masukan menengah (sekitar ratusan ohm hingga beberapa kOhm), impedansi keluaran menengah-tinggi (~R_C).</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/bc550-d.pdf">onsemi BC546/BC547/BC548/BC550 General Purpose Transistors Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gain tegangan kasar (tanpa bypass): A_v ≈ -R_C / R_E.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Identifikasi sinyal masuk ke basis dan keluar dari kolektor.</li><li>Pastikan emiter bertindak sebagai titik acuan bersama (ke ground langsung atau melalui kapasitor bypass).</li><li>Periksa perbandingan R_C terhadap R_E untuk estimasi cepat gain tegangan.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Penguat CE dengan R_C = 4,7 kOhm dan R_E = 1 kOhm memiliki gain tegangan sekitar -4,7 V/V (fasa terbalik 180°). Latihan: Jika arus sinyal masukan naik sedikit (tegangan basis naik), ke arah mana tegangan kolektor bergerak? [Jawaban: Turun, karena I_C naik dan jatuh tegangan pada R_C membesar].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas efek Miller bandwidth tinggi secara rinci.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pembandingan dengan CC dan CB pada Subbab 9.C dan 9.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira R_E dapat dihapus seluruhnya tanpa menaikkan sensitivitas distorsi dan suhu secara tajam.</p>

  </details>

  <details>
  <summary><h3>C. Konfigurasi Common-Collector (Emitter Follower)</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas rangkaian daya kelas B dorong-tarik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memanfaatkan penguatan arus tinggi dan impedansi masukan besar sebagai penyangga (buffer) beban berat.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Sinyal masuk di basis, keluar di emiter, dan kolektor langsung terhubung ke rel AC ground (V_CC).</li>
<li>Gain tegangan sedikit di bawah 1 (sekitar 0,95–0,99) tanpa pembalikan fasa.</li>
<li>Impedansi masukan tinggi: Z_in ≈ (beta + 1) × (r_e + R_E || R_L), sedangkan impedansi keluaran rendah.</li>
<li>Sumber: <a href="https://www.mouser.com/datasheet/2/302/nxp_pn2222a-1189038.pdf">NXP PN2222A NPN Switching Transistor Datasheet (Mouser)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>A_v ≈ R_E' / (r_e + R_E'); R_E' = R_E || R_L; Z_out ≈ r_e + R_s / (beta + 1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Gunakan <em>emitter follower</em> untuk menggerakkan beban resistansi rendah (misalnya 50–100 Ohm).</li><li>Hitung V_E(DC) = V_B(DC) - 0,7 V.</li><li>Pastikan transistor mampu menanggung puncak arus beban pada siklus positif tanpa masuk <em>cutoff</em> di siklus negatif.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 2N3904 (beta = 150) sebagai follower dengan R_E = 1 kOhm dan beban R_L = 100 Ohm. R_E' = 90,9 Ohm. Impedansi masukan yang dipantulkan basis = 151 × 90,9 = 13,7 kOhm, jauh lebih ringan dibanding 100 Ohm langsung. Latihan: Berapakah tegangan DC di emiter bila V_B = 5,0 V? [Jawaban: Sekitar 4,3 V].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rangkaian daya kelas B dorong-tarik.</p>

  <h4>Keterkaitan</h4>
  <p>Diperluas ke konfigurasi pasangan Darlington dan Sziklai pada Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa <em>emitter follower</em> tidak memiliki penguatan tegangan (&gt;1) sehingga memakainya untuk memperkuat sinyal mikrovolt.</p>

  </details>

  <details>
  <summary><h3>D. Konfigurasi Common-Base (CB) untuk Impedansi Masukan Rendah</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas arsitektur cascode bertingkat secara rinci.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenalkan konfigurasi dengan stabilitas frekuensi tinggi dan sifat penguatan tegangan non-pembalik.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Sinyal masuk di emiter, keluar di kolektor, sedangkan basis berada pada AC ground.</li>
<li>Gain arus sedikit di bawah 1 (alpha ≈ 0,99), tetapi gain tegangan tinggi dan sefasa (0°).</li>
<li>Impedansi masukan sangat rendah (r_e ≈ 26 mV / I_E), sehingga cocok sebagai penerima arus atau penguat RF bebas efek Miller.</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/2n3903-d.pdf">onsemi 2N3903/2N3904 NPN General Purpose Amplifier Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>A_i ≈ alpha; Z_in ≈ r_e = V_T / I_E; A_v ≈ +R_C / r_e.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Bias basis melalui pembagi tegangan dan pasang kapasitor bypass besar dari basis ke ground.</li><li>Masukkan sinyal dari sumber arus atau resistansi rendah ke emiter.</li><li>Ambil tegangan keluaran dari kolektor.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada I_E = 2,6 mA (r_e ≈ 10 Ohm) dan R_C = 1 kOhm, penguatan tegangan CB mencapai sekitar +100 V/V tanpa pembalikan fasa, dengan impedansi masukan 10 Ohm. Latihan: Mengapa konfigurasi CB tahan terhadap efek Miller? [Jawaban: Karena terminal basis yang dibumikan AC memisahkan kapasitansi masukan dan keluaran].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas arsitektur cascode bertingkat secara rinci.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi segitiga tiga konfigurasi dasar BJT.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghubungkan sensor piezoelektrik berimpedansi megaohm langsung ke masukan emiter CB sehingga sinyal langsung habis terbebani.</p>

  </details>

  <details>
  <summary><h3>E. Matriks Perbandingan Cepat CE vs CC vs CB</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas penguat operasional terintegrasi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun acuan praktis pemilihan topologi berdasarkan parameter impedansi, fasa, dan jenis penguatan.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>CE: A_v tinggi (membalik 180°), A_i tinggi, Z_in sedang, Z_out sedang-tinggi.</li>
<li>CC: A_v ≈ 1 (sefasa 0°), A_i tinggi, Z_in sangat tinggi, Z_out sangat rendah.</li>
<li>CB: A_v tinggi (sefasa 0°), A_i ≈ 1, Z_in sangat rendah, Z_out sangat tinggi.</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/2n3906-d.pdf">onsemi 2N3905/2N3906 PNP General Purpose Amplifier Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemilihan konfigurasi selalu diawali oleh pencocokan impedansi sumber (Z_s) ke Z_in dan Z_out ke impedansi beban (Z_L).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Periksa apakah tujuan utama adalah penguatan tegangan, penguatan arus, atau penyangga impedansi.</li><li>Periksa kebutuhan pembalikan fasa sinyal.</li><li>Padukan topologi (misalnya CE diikuti CC) jika butuh gain tegangan tinggi sekaligus penggerak beban berat.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk memperkuat sinyal sensor mikrofon (impedansi 2 kOhm) sebesar 20× lalu menggerakkan kabel panjang 100 Ohm, kombinasi tahap CE (gain 20×) diikuti tahap CC (buffer) memenuhi kedua kebutuhan. Latihan: Konfigurasi mana yang paling cocok untuk menyangga keluaran DAC berimpedansi tinggi? [Jawaban: <em>Common-collector</em> (<em>emitter follower</em>) karena impedansi masukannya sangat tinggi].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penguat operasional terintegrasi.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai dalam pemilihan skema studi kasus Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Memaksa satu tahap CE tunggal untuk langsung menggerakkan beban 50 Ohm sehingga penguatan tegangan runtuh.</p>

  </details>

</details>


<details>
<summary><h2>Bab 10: Pasangan Transistor: Darlington, Sziklai, dan Komplementer</h2></summary>

<p><strong>Catatan:</strong> Menggabungkan dua BJT untuk melipatgandakan gain arus, menyederhanakan kendali beban besar, dan mengelola jatuh tegangan V_BE ganda.</p>


  <details>
  <summary><h3>A. Pasangan Darlington (NPN-NPN dan PNP-PNP)</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas array IC ULN2003 secara menyeluruh.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung gain arus efektif serta memahami kenaikan tegangan V_BE menjadi sekitar 1,3–1,4 V.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Emiter transistor pertama (driver Q1) langsung menyuplai basis transistor kedua (output Q2), sementara kedua kolektor digabung.</li>
<li>Gain arus gabungan mendekati perkalian: beta_total ≈ beta_1 × beta_2 + beta_1 + beta_2.</li>
<li>Kekurangan utama: V_BE total berlipat dua (~1,4 V) dan V_CE(sat) minimal sekitar 0,7–0,9 V karena Q2 tidak pernah bisa jenuh penuh.</li>
<li>Sumber: <a href="https://www.mouser.com/datasheet/2/302/nxp_pn2222a-1189038.pdf">NXP PN2222A NPN Switching Transistor Datasheet (Mouser)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>V_BE(Darlington) = V_BE1 + V_BE2 ≈ 1,3–1,4 V; V_CE(sat) ≈ V_CE1(sat) + V_BE2 ≈ 0,8–1,0 V.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Gunakan transistor kecil (misalnya 2N3904) untuk Q1 dan transistor arus lebih besar (misalnya PN2222A) untuk Q2.</li><li>Sertakan resistor pembuang bocor R_BE (10–100 kOhm) dari basis Q2 ke emiter Q2 agar arus bocor Q1 tidak ikut diperkuat.</li><li>Hitung daya disipasi Q2 dengan V_CE(sat) ~0,8 V, bukan 0,2 V.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pasangan 2N3904 (beta_1 = 100) dan PN2222A (beta_2 = 80) menghasilkan beta_total ≈ 8180. Untuk menarik beban 500 mA, arus basis masukan hanya membutuhkan sekitar 61 mikroampere (atau 1–2 mA untuk margin aman). Latihan: Mengapa daya panas sakelar Darlington jauh lebih besar dibanding BJT tunggal pada beban 500 mA? [Jawaban: Karena V_CE(sat) Darlington sekitar 0,8 V (400 mW), empat kali lipat dibanding BJT tunggal jenuh 0,2 V (100 mW)].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas array IC ULN2003 secara menyeluruh.</p>

  <h4>Keterkaitan</h4>
  <p>Alternatif peningkatan gain dibanding memilih transistor tunggal ber-<em>binning</em> tinggi.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memasang resistor discharge pada basis Q2 sehingga transistor mati sangat lambat dan rentan terhadap arus bocor suhu panas.</p>

  </details>

  <details>
  <summary><h3>B. Pasangan Sziklai (Complementary Feedback Pair)</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas analisis kestabilan loop Nyquist/Bode frekuensi MHz.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenalkan konfigurasi gabungan NPN-PNP yang menawarkan gain selevel Darlington namun hanya satu jatuh tegangan V_BE.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Pasangan Sziklai memadukan satu NPN dan satu PNP (misalnya 2N3904 + 2N3906).</li>
<li>Polaritas keseluruhan pasangan ditentukan oleh transistor masukan Q1.</li>
<li>Keunggulan kunci: jatuh tegangan V_BE masukan hanya satu sambungan (~0,7 V), sehingga sangat unggul pada catu tegangan rendah 3,3 V.</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/2n3906-d.pdf">onsemi 2N3905/2N3906 PNP General Purpose Amplifier Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>beta_Sziklai ≈ beta_1 × beta_2 + beta_1; V_BE(total) ≈ V_BE1 ≈ 0,7 V.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Hubungkan kolektor Q1 (NPN) ke basis Q2 (PNP) untuk membentuk pasangan ekuivalen NPN.</li><li>Gunakan resistor R_BE kecil di antara emiter dan basis Q2 untuk mencegah osilasi dan membuang arus bocor.</li><li>Periksa stabilitas frekuensi tinggi karena loop lokal dapat berosilasi pada tata letak kabel panjang.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menggunakan 2N3904 (beta = 120) dan 2N3906 (beta = 100) dalam topologi Sziklai memberi gain sekitar 12.120 dengan ambang penyalaan 0,7 V (hemat 0,7 V dibanding Darlington). Latihan: Berapa V_CE(sat) minimum pasangan Sziklai? [Jawaban: Mendekati V_CE1(sat) + V_BE2 ≈ 0,8 V, masih sebanding dengan Darlington].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis kestabilan loop Nyquist/Bode frekuensi MHz.</p>

  <h4>Keterkaitan</h4>
  <p>Sering dipakai sebagai alternatif Darlington pada sistem bertenaga baterai 3 V–5 V.</p>

  <h4>Kesalahan umum</h4>
  <p>Merangkai pasangan Sziklai di papan breadboard berkabel panjang sehingga muncul osilasi parasitik tak disengaja.</p>

  </details>

  <details>
  <summary><h3>C. Perbandingan Darlington vs Sziklai vs BJT Tunggal</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas penggantian dengan MOSFET logic-level.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuat matriks keputusan cepat berdasarkan tegangan ambang, kecepatan switching, dan disipasi daya.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>BJT tunggal: V_BE ≈ 0,7 V, V_CE(sat) terendah (0,1–0,3 V), gain terendah (30–400).</li>
<li>Darlington: V_BE ≈ 1,4 V, V_CE(sat) ~0,8–1,0 V, gain sangat tinggi (ribuan).</li>
<li>Sziklai: V_BE ≈ 0,7 V, V_CE(sat) ~0,8 V, gain sangat tinggi, risiko osilasi lebih tinggi bila tanpa kompensasi.</li>
<li>Sumber: <a href="https://www.mouser.com/datasheet/2/302/nxp_pn2222a-1189038.pdf">NXP PN2222A NPN Switching Transistor Datasheet (Mouser)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kriteria utama: bila sinyal penggerak cukup memberi I_B = I_C / 10, BJT tunggal selalu paling dingin dan cepat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Cek apakah penggerak mampu memberikan arus basis 10% dari arus beban.</li><li>Jika tidak mampu, bandingkan ruang tegangan V_BE antara Darlington (1,4 V) dan Sziklai (0,7 V).</li><li>Hitung daya jatuh kolektor-emiter untuk memastikan tidak melewati batas paket TO-92.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mikrokontroler 3,3 V mampu mengeluarkan 20 mA per pin, cukup untuk menggerakkan PN2222A tunggal pada beban 200 mA tanpa Darlington (rugi daya hanya 40 mW vs 160 mW). Latihan: Kapan Darlington justru lebih masuk akal? [Jawaban: Saat sumber penggerak sangat lemah (&lt;0,5 mA) dan tegangan suplai cukup tinggi sehingga rugi 0,8 V tidak dominan].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penggantian dengan MOSFET logic-level.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi acuan pada perancangan sakelar Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai Darlington di sistem 3,3 V untuk beban relai sehingga hanya tersisa ~2,5 V pada kumparan relai.</p>

  </details>

  <details>
  <summary><h3>D. Pasangan Komplementer 2N3904 dan 2N3906</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas penguat audio komplementer kelas AB berdaya watt.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi kesimetrisan spesifikasi antara dua transistor pasangan klasik paling populer di dunia elektronika.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>2N3904 (NPN) dan 2N3906 (PNP) dirancang berpasangan dengan rating V_CEO = 40 V, I_C = 200 mA, P_D = 625 mW.</li>
<li>Perbedaan tipis terdapat pada V_CBO (60 V vs 40 V), V_EBO (6 V vs 5 V), dan f_T (300 MHz vs 250 MHz).</li>
<li>Kedua perangkat berbagi kurva h_FE yang serupa di rentang 100–300 pada 10 mA.</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/2n3906-d.pdf">onsemi 2N3905/2N3906 PNP General Purpose Amplifier Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pasangan komplementer adalah dua transistor berlawanan polaritas (NPN dan PNP) dengan spesifikasi tegangan, arus, daya, dan gain yang serasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Gunakan batas terendah di antara pasangan (misalnya V_CEO = 40 V, f_T = 250 MHz) saat merancang rangkaian simetris.</li><li>Pastikan kedua komponen diletakkan berdekatan secara termal pada PCB.</li><li>Periksa kode pinout E-B-C yang seragam di antara keduanya.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada rangkaian sumber/penyedot arus simetris ±12 V, 2N3904 menangani cabang atas dan 2N3906 menangani cabang bawah dengan karakteristik gain yang seimbang di 10 mA. Latihan: Perbedaan spesifikasi apa yang harus diwaspadai jika tegangan balik emiter-basis mendekati 5,5 V? [Jawaban: 2N3904 masih tahan (V_EBO = 6,0 V), sedangkan 2N3906 sudah melewati batas (V_EBO = 5,0 V)].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penguat audio komplementer kelas AB berdaya watt.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai dalam cermin arus dan driver simetris di Bab 11 dan 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap seluruh karakteristik 2N3906 adalah cermin sempurna tanpa membaca batas V_CBO dan V_EBO yang lebih rendah.</p>

  </details>

  <details>
  <summary><h3>E. Bias Resistor Pembuang Muatan (Turn-Off Resistor) pada Pasangan</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas percepatan pematian aktif dengan dioda Schottky Baker clamp.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung nilai resistor R_BE internal/eksternal untuk mempercepat pematian dan menjaga kekebalan arus bocor.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Pada Darlington, R_1 (basis Q1 ke emiter Q1) dan R_2 (basis Q2 ke emiter Q2) menyediakan jalan buang arus bocor.</li>
<li>Nilai tipikal R_2 adalah sekitar 1–10 kOhm agar arus yang dibutuhkan sebelum Q2 menyala berkisar 0,07–0,7 mA.</li>
<li>Resistor ini juga menarik muatan tersimpan di basis Q2 agar transisi <em>turn-off</em> tidak lambat.</li>
<li>Sumber: <a href="https://www.mouser.com/datasheet/2/302/nxp_pn2222a-1189038.pdf">NXP PN2222A NPN Switching Transistor Datasheet (Mouser)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ambang arus pemicu Q2: I_trigger = V_BE2 / R_2 ≈ 0,7 / R_2.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tentukan arus bocor maksimum Q1 pada suhu tinggi (misalnya 50 mikroampere).</li><li>Pilih R_2 agar tegangan akibat arus bocor I_leak × R_2 &lt;&lt; 0,5 V.</li><li>Cek bahwa arus emiter Q1 pada operasi normal jauh melebihi I_trigger.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila I_leak(Q1) = 10 mikroampere pada suhu tinggi dan R_2 = 10 kOhm, tegangan pada basis Q2 hanya 0,1 V (jauh di bawah ambang 0,6 V) sehingga Q2 tetap mati mantap. Latihan: Apa akibatnya bila R_2 dipasang terlalu kecil (misalnya 100 Ohm)? [Jawaban: Q1 harus mengeluarkan arus 7 mA hanya untuk menyalakan Q2, sehingga gain efektif pasangan anjlok drastis].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas percepatan pematian aktif dengan dioda Schottky Baker clamp.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung optimasi waktu tunda pada Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih nilai R_2 terlalu rendah sehingga menghabiskan sebagian besar arus penggerak sebelum mencapai basis Q2.</p>

  </details>

</details>


<details>
<summary><h2>Bab 11: Cermin Arus dan Sumber Arus Dasar BJT</h2></summary>

<p><strong>Catatan:</strong> Memanfaatkan kesamaan hubungan V_BE terhadap I_C untuk membangun referensi dan pengganda arus konstan dengan kompensasi beta serta efek Early.</p>


  <details>
  <summary><h3>A. Cermin Arus Dua Transistor Dasar dan Galat Beta</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas cermin arus Wilson atau Widlar terintegrasi skala IC CMOS.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan hubungan arus keluaran I_out terhadap arus referensi I_ref termasuk galat akibat arus basis kedua transistor.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Transistor Q1 dihubungkan sebagai dioda (basis dan kolektor digabung) untuk menetapkan tegangan V_BE yang sama bagi Q2.</li>
<li>Arus referensi terbagi menjadi I_C1 dan dua arus basis I_B1 + I_B2.</li>
<li>Rasio transfer arus ideal 1:1 mengalami galat sebesar 1 / (1 + 2/beta).</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/2n3903-d.pdf">onsemi 2N3903/2N3904 NPN General Purpose Amplifier Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>I_out / I_ref = 1 / (1 + 2 / beta). Pada beta = 100, I_out hanya 98,04% dari I_ref (galat -1,96%).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Hitung arus referensi I_ref = (V_CC - V_BE) / R_ref.</li><li>Hitung galat arus basis dengan memasukkan nilai beta minimum.</li><li>Pasangkan dua transistor yang seragam (atau bersebelahan secara termal) agar perbedaan V_BE minimal.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Cermin arus 2N3904 pada V_CC = 10 V dengan R_ref = 9,3 kOhm memberi I_ref ≈ 1,0 mA. Bila beta = 150, maka I_out = 1,0 / (1 + 2/150) = 0,987 mA. Latihan: Berapakah galat cermin arus jika menggunakan PNP daya dengan beta = 20? [Jawaban: 1 / (1 + 2/20) = 0,909, yakni turun 9,1% di bawah arus referensi].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas cermin arus Wilson atau Widlar terintegrasi skala IC CMOS.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan persamaan eksponensial Bab 2 dan batas beta Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap cermin arus dua transistor diskrit tanpa pencocokan suhu memiliki akurasi lebih baik dari 1%.</p>

  </details>

  <details>
  <summary><h3>B. Pengaruh Efek Early pada Cermin Arus dan Degenerasi Emiter</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas cermin arus cascode 4 transistor.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis ketidakseimbangan arus ketika V_CE2 berbeda jauh dari V_CE1 = V_BE serta cara memperbaikinya dengan resistor emiter.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Q1 selalu bekerja di V_CE1 ≈ 0,7 V sedangkan V_CE2 dapat mencapai belasan volt.</li>
<li>Efek Early menaikkan arus keluaran sebesar faktor (V_A + V_CE2) / (V_A + V_CE1).</li>
<li>Menambahkan resistor emiter identik R_E pada Q1 dan Q2 (dengan jatuh tegangan ~0,2–0,5 V) meningkatkan resistansi keluaran dan meredam ketidakcocokan V_BE.</li>
<li>Sumber: <a href="https://www.farnell.com/datasheets/1849425.pdf">onsemi/Fairchild 2N3904 SPICE Model &amp; Specifications (Farnell)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>I_out / I_ref ≈ (1 + V_CE2 / V_A) / (1 + V_BE1 / V_A); resistansi keluaran naik menjadi R_out ≈ r_o × (1 + g_m × R_E).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Ukur perbedaan tegangan V_CE2 terhadap V_CE1.</li><li>Periksa besar penyimpangan arus menggunakan V_A perangkat.</li><li>Tambahkan R_E identik (misalnya 100–220 Ohm untuk 1 mA) guna menekan ketergantungan suhu dan V_BE.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada cermin arus 2N3904 (V_A = 74,03 V) dengan I_ref = 1 mA, bila V_CE2 = 15 V sementara V_CE1 = 0,7 V, arus keluaran melonjak menjadi 1,0 × (89,03 / 74,73) = 1,19 mA (+19% galat!). Latihan: Berapakah resistansi keluaran bila R_E = 220 Ohm ditambahkan pada arus 1 mA (g_m = 38,7 mS, r_o = 74 kOhm)? [Jawaban: R_out ≈ 74k × (1 + 0,0387 × 220) ≈ 704 kOhm, naik hampir 10×].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas cermin arus cascode 4 transistor.</p>

  <h4>Keterkaitan</h4>
  <p>Penerapan langsung efek Early dari Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Merancang cermin arus beban tinggi pada catu 24 V tanpa resistor degenerasi emiter sehingga selisih V_CE memicu ketidakseimbangan besar.</p>

  </details>

  <details>
  <summary><h3>C. Cermin Arus Berbantuan Beta (Beta-Helper Mirror)</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas analisis respon transien loop Q1–Q3.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menambahkan transistor ketiga Q3 sebagai penyangga arus basis untuk menekan galat beta dari orde 1/beta menjadi 1/beta^2.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Q3 menarik arus basis Q1 dan Q2 langsung dari V_CC, bukan dari jalur referensi I_ref.</li>
<li>Galat arus referensi turun drastis menjadi 1 / (1 + 2 / (beta^2 + beta)).</li>
<li>Kompromi: tegangan kerja minimum referensi naik menjadi 2 × V_BE (~1,4 V).</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/2n3906-d.pdf">onsemi 2N3905/2N3906 PNP General Purpose Amplifier Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>I_out / I_ref ≈ 1 / (1 + 2 / (beta × (beta + 1))).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Hubungkan basis Q3 ke kolektor Q1 dan emiter Q3 ke pasangan basis Q1–Q2.</li><li>Pastikan tegangan suplai minimal cukup tinggi untuk 2 × V_BE + jatuh tegangan R_ref.</li><li>Cek stabilitas DC dengan resistor beban di kolektor Q2.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada beta = 50, cermin dasar memiliki galat 2/50 = 4,0%. Dengan <em>Beta-Helper</em>, galat turun menjadi 2 / (50 × 51) = 0,078% (lebih baik dari 0,1%!). Latihan: Mengapa topologi ini sangat membantu pada transistor PNP ber-beta rendah? [Jawaban: Karena galat turun secara kuadratik terhadap beta].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis respon transien loop Q1–Q3.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi solusi antara cermin dasar dan IC sumber arus presisi.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan bahwa Q1 kini berada pada tegangan kolektor 2 × V_BE (~1,4 V) bukan 0,7 V saat menghitung R_ref.</p>

  </details>

  <details>
  <summary><h3>D. Sumber Arus Berbasis Dioda/LED dan Resistor Emiter</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas IC regulator arus seperti LM334.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membangun sumber arus tunggal sederhana tanpa pasangan cermin yang terkompensasi suhu.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Dua dioda silikon seri (1,4 V) atau satu LED merah (1,8 V) mengunci tegangan basis V_B.</li>
<li>Pada dua dioda seri, penurunan V_BE (-2 mV/°C) terkompensasi oleh penurunan satu dioda (-2 mV/°C).</li>
<li>Arus keluaran konstan: I_C ≈ (V_B - V_BE) / R_E ≈ V_D / R_E.</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/2n3903-d.pdf">onsemi 2N3903/2N3904 NPN General Purpose Amplifier Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>I_out ≈ (V_ref - V_BE) / R_E; jika V_ref = 2 × V_D, maka V_ref - V_BE ≈ V_D ≈ 0,7 V.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Pilih dioda/LED sebagai acuan tegangan basis.</li><li>Tentukan arus bias rantai referensi sekitar 10 × I_B.</li><li>Hitung R_E = (V_ref - 0,7) / I_out dan cek tegangan kepatuhan (compliance voltage) maksimum beban.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menggunakan 2N3904 dengan dua dioda 1N4148 (V_ref ≈ 1,35 V) dan R_E = 68 Ohm menghasilkan I_out ≈ (1,35 - 0,70) / 68 ≈ 9,56 mA. Latihan: Jika V_CC = 12 V, berapakah tegangan maksimum yang boleh jatuh di beban kolektor agar transistor tetap aktif? [Jawaban: V_load(max) ≈ 12 - 0,65 - 0,70 ≈ 10,65 V].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas IC regulator arus seperti LM334.</p>

  <h4>Keterkaitan</h4>
  <p>Kombinasi praktis antara dioda PN (Buku 40) dan bias emiter BJT.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap LED hijau/biru memiliki koefisien suhu yang sama persis dengan sambungan BE silikon.</p>

  </details>

  <details>
  <summary><h3>E. Batas Kepatuhan Tegangan (Compliance Voltage) pada Sumber Arus</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas rangkaian boost untuk menaikkan compliance voltage.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan rentang tegangan beban di mana sumber arus tetap bekerja konstan sebelum BJT jatuh ke saturasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Transistor sumber arus kehilangan regulasi segera saat V_CE turun di bawah V_CE(sat) atau saat sambungan BC mulai maju.</li>
<li>Tegangan beban maksimum untuk sumber arus NPN (ke ground) adalah V_CC - V_E - V_CE(sat).</li>
<li>Untuk menjaga akurasi terhadap efek Early, jaga minimal V_CE &gt;= 1,0–1,5 V.</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/2n3906-d.pdf">onsemi 2N3905/2N3906 PNP General Purpose Amplifier Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>V_compliance(max) = V_CC - I_out × R_E - V_CE(min).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Hitung tegangan emiter V_E = I_out × R_E.</li><li>Kurangi V_CC dengan V_E dan margin V_CE(min) (~1,0 V).</li><li>Pastikan resistansi beban maksimum R_L(max) &lt;= V_compliance(max) / I_out.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sumber arus 10 mA pada V_CC = 9 V dengan V_E = 1,1 V memiliki tegangan kepatuhan sekitar 9 - 1,1 - 1,0 = 6,9 V, artinya beban maksimum R_L = 690 Ohm. Latihan: Apa yang terjadi jika R_L diperbesar menjadi 1,5 kOhm? [Jawaban: Transistor jatuh ke saturasi sehingga arus turun drastis menjadi sekitar (9 - 0,2) / (1500 + 110) ≈ 5,47 mA].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rangkaian boost untuk menaikkan compliance voltage.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup analisis DC aktif sebelum beralih ke sakelar biner di Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira sumber arus 20 mA akan memaksa arus 20 mA ke beban 1 kOhm dari suplai 5 V.</p>

  </details>

</details>


<details>
<summary><h2>Bab 12: Perancangan Sakelar BJT: Low-Side NPN dan High-Side PNP</h2></summary>

<p><strong>Catatan:</strong> Merancang antarmuka sakelar BJT yang andal dari mikrokontroler 3,3 V/5 V menuju beban LED, relai, dan motor kecil dengan aturan <em>forced beta</em>.</p>


  <details>
  <summary><h3>A. Aturan Forced Beta dan Overdrive Factor</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas penggerak MOSFET gate driver.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan rasio I_C / I_B = 10 (atau 20 untuk efisiensi) agar transistor terjamin masuk saturasi keras di semua suhu dan unit.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Saturasi keras memastikan V_CE(sat) berada pada nilai minimum sehingga disipasi panas sakelar sekecil mungkin.</li>
<li>Nilai <em>datasheet</em> V_CE(sat) pada 2N3904, 2N3906, dan PN2222A diukur dengan rasio I_C / I_B = 10.</li>
<li><em>Overdrive factor</em> (ODF) = h_FE(min) / beta_paksa; idealnya ODF &gt;= 2 hingga 5.</li>
<li>Sumber: <a href="https://www.mouser.com/datasheet/2/302/nxp_pn2222a-1189038.pdf">NXP PN2222A NPN Switching Transistor Datasheet (Mouser)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>beta_paksa = I_C(sat) / I_B; pilih I_B = I_C(sat) / 10 untuk jaminan <em>datasheet</em> penuh.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Hitung arus beban maksimum I_C(sat) dari tegangan suplai dan resistansi beban.</li><li>Bagi I_C(sat) dengan 10 (<em>forced beta</em> = 10) untuk menentukan target I_B.</li><li>Verifikasi bahwa pin mikrokontroler/penggerak sanggup menyuplai I_B tersebut.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sakelar beban 150 mA menggunakan PN2222A dengan penggerak 5 V. Dengan <em>forced beta</em> = 10, target I_B = 15 mA. Dengan V_BE(sat) ≈ 0,9 V, R_B = (5,0 - 0,9) / 0,015 = 273 Ohm (pilih nilai E12 standar 270 Ohm). Latihan: Berapa disipasi daya sakelar pada 150 mA bila V_CE(sat) &lt;= 0,3 V? [Jawaban: P_CE &lt;= 0,3 × 0,15 = 45 mW, ditambah P_BE ≈ 0,9 × 0,015 = 13,5 mW; total 58,5 mW].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penggerak MOSFET gate driver.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan definisi region saturasi dari Subbab 4.C ke desain praktis.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan R_B = 10 kOhm secara sembarangan untuk beban relai 100 mA dari GPIO 3,3 V (I_B hanya 0,25 mA).</p>

  </details>

  <details>
  <summary><h3>B. Sakelar Low-Side NPN dan Penempatan Resistor Pull-Down</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas rangkaian isolasi optokopler.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang sakelar NPN yang menghubungkan sisi negatif beban ke ground beserta perlindungan kondisi boot mikrokontroler.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Beban dipasang di antara rel positif (misalnya +12 V) dan kolektor NPN; emiter langsung ke ground.</li>
<li>Resistor R_BE (10–100 kOhm) dari basis ke emiter menjaga transistor tetap mati (<em>cutoff</em>) ketika pin penggerak berimpedansi tinggi (floating) saat reset.</li>
<li>Nilai R_B ditentukan oleh: R_B = (V_GPIO - V_BE(sat)) / (I_B + V_BE(sat)/R_BE).</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/2n3903-d.pdf">onsemi 2N3903/2N3904 NPN General Purpose Amplifier Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>I_B(efektif) = (V_GPIO - V_BE) / R_B - V_BE / R_BE.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tentukan I_B dari aturan <em>forced beta</em>.</li><li>Pasang R_BE = 10 kOhm (umum) atau 47 kOhm untuk beban rendah arus.</li><li>Hitung R_B dengan memperhitungkan arus kecil yang mengalir ke R_BE (~70 mikroampere untuk 10 kOhm).</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mengendalikan relai 12 V / 60 mA dari GPIO 3,3 V dengan 2N3904. I_B = 6 mA, R_BE = 10 kOhm (menarik 0,08 mA). Dengan V_BE(sat) = 0,8 V, R_B = (3,3 - 0,8) / 0,00608 = 411 Ohm (pilih 390 Ohm). Latihan: Apakah 2N3904 aman terhadap arus dan daya? [Jawaban: Ya, 60 mA hanya 30% dari rating 200 mA dan V_CE(sat) ~0,2 V memberi daya hanya 12 mW].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rangkaian isolasi optokopler.</p>

  <h4>Keterkaitan</h4>
  <p>Dipasangkan dengan dioda flyback pada Subbab 12.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang beban di antara emiter dan ground (<em>emitter follower</em>) padahal menginginkan sakelar jenuh dari 3,3 V ke beban 12 V.</p>

  </details>

  <details>
  <summary><h3>C. Sakelar High-Side PNP dan Level Shifting</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas P-channel MOSFET <em>high-side switch</em>.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengendalikan rel positif menuju beban yang harus terhubung ke ground dengan 2N3906 serta translasi tegangan logika.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Emiter PNP berada di rel positif (+V_load) dan kolektor mengalirkan arus turun ke beban menuju ground.</li>
<li>Bila V_load lebih tinggi dari V_GPIO (misalnya 12 V vs 3,3 V), GPIO TIDAK boleh langsung dihubungkan ke basis PNP karena PNP tidak akan pernah mati (V_EB = 12 - 3,3 = 8,7 V!).</li>
<li>Gunakan transistor NPN kecil sebagai driver (level shifter) untuk menarik basis PNP ke bawah melalui resistor pembatas R_B2.</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/2n3906-d.pdf">onsemi 2N3905/2N3906 PNP General Purpose Amplifier Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada high-side PNP logika aktif rendah (V_load = V_GPIO): ON saat V_GPIO = 0 V, OFF saat V_GPIO = V_load.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Pastikan perbandingan tegangan V_load terhadap V_GPIO sebelum menghubungkan langsung.</li><li>Jika V_load &gt; V_GPIO, tambahkan NPN Q1 + resistor basis R_B1 + resistor pembatas kolektor R_B2 + resistor pull-up R_EB.</li><li>Hitung R_B2 = (V_load - V_EB(sat) - V_CE1(sat)) / I_B(PNP).</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: High-side 2N3906 memutus daya sensor 12 V / 50 mA dari GPIO 3,3 V. Dengan I_B(PNP) = 5 mA, R_EB = 10 kOhm, dan NPN Q1 (V_CE(sat) = 0,2 V), maka R_B2 = (12 - 0,85 - 0,2) / 0,005 = 2,19 kOhm (pilih 2,2 kOhm). Latihan: Berapa disipasi daya resistor R_B2 saat sakelar menyala? [Jawaban: 0,005^2 × 2200 = 55 mW, cukup memakai resistor 0,25 W].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas P-channel MOSFET <em>high-side switch</em>.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan karakteristik 2N3906 dari Bab 1 dan Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghubungkan pin mikrokontroler 3,3 V langsung ke basis PNP pada rel 12 V sehingga merusak dioda clamp ESD mikrokontroler.</p>

  </details>

  <details>
  <summary><h3>D. Proteksi Beban Induktif dengan Dioda Flyback</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas rangkaian <em>snubber</em> RC atau TVS dwiarah.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencegah lonjakan tegangan balik L × dI/dt yang menghancurkan sambungan kolektor-emiter saat sakelar mematikan kumparan.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Induktor (relai, solenoid, motor DC) melawan perubahan arus mendadak dengan membangkitkan tegangan balik sangat tinggi: V = -L × dI/dt.</li>
<li>Dioda flyback (misalnya 1N4148 atau 1N4007) dipasang paralel berlawanan polaritas melintasi kumparan beban.</li>
<li>Saat BJT mati, arus induktor berputar aman melalui dioda sehingga tegangan kolektor terjepit di sekitar V_CC + 0,7 V.</li>
<li>Sumber: <a href="https://www.mouser.com/datasheet/2/302/nxp_pn2222a-1189038.pdf">NXP PN2222A NPN Switching Transistor Datasheet (Mouser)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>V_C(puncak) = V_CC + V_F(dioda). Wajib dijaga V_C(puncak) &lt; V_CEO.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Pasang katoda dioda flyback ke rel positif +V_CC dan anoda ke node kolektor.</li><li>Pastikan rating arus maju dioda &gt;= arus kerja kumparan.</li><li>Periksa apakah perlambatan release time relai akibat dioda dapat diterima aplikasi.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kumparan relai 12 V / 50 mA tanpa dioda flyback dapat menghasilkan lonjakan &gt;150 V pada kolektor 2N3904 (V_CEO = 40 V) dan langsung merusak transistor. Dengan dioda 1N4007, puncak tegangan terjepit di 12 + 0,8 = 12,8 V. Latihan: Apa jadinya bila dioda flyback terpasang terbalik? [Jawaban: Saat transistor menyala, dioda langsung menghubung-singkatkan V_CC ke ground melalui BJT dan merusak keduanya].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rangkaian <em>snubber</em> RC atau TVS dwiarah.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung dengan batasan tegangan V_CEO pada Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghilangkan dioda flyback pada prototipe motor/relai dengan alasan arus kumparan hanya 30 mA.</p>

  </details>

  <details>
  <summary><h3>E. Antarmuka Open-Collector dan Level Shifting Logika</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas protokol I2C penuh.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan kolektor terbuka BJT untuk mengkomunikasikan level tegangan berbeda (misalnya 1,8 V/3,3 V ke 5 V/12 V).</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Keluaran kolektor dibiarkan terbuka dan ditarik ke tegangan tujuan melalui resistor pull-up R_PU.</li>
<li>Arus kolektor saat LOW adalah I_C = V_target / R_PU.</li>
<li>Beberapa keluaran <em>open-collector</em> dapat digabung pada satu jalur untuk fungsi logika wired-AND.</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/2n3903-d.pdf">onsemi 2N3903/2N3904 NPN General Purpose Amplifier Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>t_rise ≈ 2,2 × R_PU × C_parasitik (menentukan trade-off kecepatan naik vs konsumsi daya).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Pilih R_PU antara 1 kOhm (cepat) hingga 10 kOhm (hemat daya).</li><li>Cek apakah V_CE(sat) berada di bawah ambang V_IL penerima logika.</li><li>Pastikan arus basis cukup untuk menjenuhkan BJT pada arus R_PU maksimum.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sinyal 3,3 V menggeser level ke bus 12 V memakai 2N3904 dengan R_PU = 4,7 kOhm. Arus kolektor saat LOW = 12 / 4700 = 2,55 mA. Jika kapasitansi kabel 100 pF, waktu naik sinyal t_rise ≈ 2,2 × 4700 × 100e-12 = 1,03 mikrodetik. Latihan: Mengapa keluaran sinyal ini berlogika terbalik (inverting)? [Jawaban: Saat masukan 3,3 V (HIGH), BJT menyala sehingga keluaran kolektor tertarik ke 0 V (LOW)].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas protokol I2C penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Contoh praktis penggunaan NPN sebagai antarmuka tegangan campuran.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai resistor pull-up terlalu besar (100 kOhm) untuk sinyal PWM 50 kHz sehingga bentuk gelombang berubah menjadi segitiga lambat.</p>

  </details>

</details>


<details>
<summary><h2>Bab 13: Perilaku Transien dan Kecepatan Switching BJT</h2></summary>

<p><strong>Catatan:</strong> Memahami keempat interval waktu sakelar (delay, rise, storage, fall) dan teknik mempercepat pematian BJT.</p>


  <details>
  <summary><h3>A. Empat Interval Waktu Switching (t_d, t_r, t_s, t_f)</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas transistor switching ultra-cepat ECL.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguraikan mengapa BJT memerlukan waktu untuk menyala dan mati, terutama dominasi <em>storage time</em> saat keluar dari saturasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li><em>Turn-on</em> terdiri atas <em>delay time</em> t_d (pengisian kapasitansi sambungan) dan <em>rise time</em> t_r (naiknya I_C dari 10% ke 90%).</li>
<li><em>Turn-off</em> terdiri atas <em>storage time</em> t_s (pembuangan kelebihan muatan minoritas di basis) dan <em>fall time</em> t_f (turunnya I_C dari 90% ke 10%).</li>
<li>Pada <em>datasheet</em> 2N3904 (I_C = 10 mA, I_B1 = I_B2 = 1 mA): t_d &lt;= 35 ns, t_r &lt;= 35 ns, t_s &lt;= 200 ns, t_f &lt;= 50 ns.</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/2n3903-d.pdf">onsemi 2N3903/2N3904 NPN General Purpose Amplifier Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>t_on = t_d + t_r; t_off = t_s + t_f. Total periode switching minimum harus &gt;&gt; t_on + t_off.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Baca kondisi uji switching di <em>datasheet</em> (arus kolektor dan arus basis balik I_B2).</li><li>Perhatikan bahwa <em>storage time</em> t_s umumnya jauh lebih lama dari waktu lain.</li><li>Perkirakan kerugian daya transisi bila digunakan pada PWM frekuensi tinggi.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada 2N3904 dengan parameter batas maksimum <em>datasheet</em>, t_on = 70 ns dan t_off = 250 ns (total 320 ns). Pada PWM 1 MHz (periode 1000 ns), waktu transisi sudah memakan 32% periode penuh! Latihan: Mengapa 2N3906 memiliki t_s sedikit lebih panjang (&lt;= 225 ns) dibanding 2N3904 (&lt;= 200 ns)? [Jawaban: Mobilitas lubang sebagai pembawa minoritas di basis PNP lebih rendah daripada elektron di NPN].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas transistor switching ultra-cepat ECL.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan kompromi <em>forced beta</em> rendah pada Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengharapkan BJT jenuh mampu menghasilkan gelombang kotak sempurna pada frekuensi 2 MHz hanya karena <em>datasheet</em> menyebut f_T = 300 MHz.</p>

  </details>

  <details>
  <summary><h3>B. Pengaruh Kapasitansi Sambungan (C_obo, C_ibo) dan Efek Miller</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas tata letak strip-line RF.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengaitkan kapasitansi internal kolektor-basis dengan perlambatan waktu naik dan turun pada tegangan suplai tinggi.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li><em>Datasheet</em> 2N3904 mencantumkan C_obo &lt;= 4,0 pF (V_CB = 5 V) dan C_ibo &lt;= 8,0 pF (V_EB = 0,5 V).</li>
<li>Kapasitansi umpan balik C_cb diperbesar oleh efek Miller saat tegangan kolektor berayun lebar.</li>
<li>Muatan tambahan pada C_cb memperlambat t_r dan t_f ketika resistansi sumber penggerak R_B besar.</li>
<li>Sumber: <a href="https://www.farnell.com/datasheets/1849425.pdf">onsemi/Fairchild 2N3904 SPICE Model &amp; Specifications (Farnell)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>C_Miller = C_cb × (1 + |A_v|) pada operasi linear.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Catat nilai C_obo (C_jc) dan C_ibo (C_je) dari <em>datasheet</em>.</li><li>Perkecil resistansi penggerak R_B agar arus pengisian kapasitansi lebih besar.</li><li>Gunakan analisis SPICE <code>.tran</code> untuk mengamati sudut gelombang nyata.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila penguat mempunyai gain tegangan |A_v| = 40 dan C_cb = 3,6 pF (2N3904), kapasitansi Miller masukan efektif mencapai 3,6 × 41 = 147,6 pF. Dengan R_s = 10 kOhm, frekuensi sudut atas turun menjadi 1 / (2 × pi × 10k × 147,6p) ≈ 108 kHz! Latihan: Apa cara paling sederhana menaikkan frekuensi sudut tersebut tanpa mengganti transistor? [Jawaban: Menurunkan resistansi sumber R_s atau mengurangi gain tegangan per tahap].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas tata letak strip-line RF.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung langsung dengan parameter <code>Cjc</code> dan <code>Cje</code> pada Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira hanya beban kapasitif luar yang memperlambat rangkaian dan melupakan kapasitansi internal C_cb.</p>

  </details>

  <details>
  <summary><h3>C. Kapasitor Percepat (Speed-Up Capacitor) Paralel R_B</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas rangkaian Baker clamp dioda Schottky secara rinci.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memasang kapasitor kecil paralel resistor basis untuk menyuntikkan lonjakan arus saat tepi naik dan menyedot muatan saat tepi turun.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Saat transisi naik, kapasitor C_s bekerja sebagai hubung singkat sesaat yang menyuntikkan arus basis besar guna mengisi C_be dan C_cb cepat.</li>
<li>Saat transisi turun, C_s menarik arus balik negatif I_B2 untuk segera mengosongkan muatan minoritas di basis.</li>
<li>Nilai tipikal berkisar antara 47 pF hingga 1 nF tergantung R_B dan frekuensi sinyal.</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/2n3903-d.pdf">onsemi 2N3903/2N3904 NPN General Purpose Amplifier Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konstanta waktu optimal C_s × R_B ≈ waktu penyimpanan/transisi (umumnya C_s ≈ 100 pF–470 pF untuk R_B = 1–4,7 kOhm).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Hitung nilai R_B yang dibutuhkan untuk arus saturasi DC.</li><li>Tambahkan C_s paralel dengan R_B mulai dari sekitar 100 pF.</li><li>Amati bentuk tepi gelombang dengan osiloskop; hindari overshoot berlebih akibat C_s terlalu besar.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada sakelar 2N3904 dengan R_B = 2,2 kOhm, memasang C_s = 100 pF paralel R_B memberi konstanta waktu 220 ns (sepadan dengan t_s ≈ 200 ns). Hasilnya waktu t_off terpangkas tajam menjadi di bawah 70 ns. Latihan: Apa risiko jika C_s dipasang terlalu besar (misalnya 100 nF)? [Jawaban: Terjadi lonjakan arus sesaat sangat besar yang membebani pin penggerak mikrokontroler dan dapat merusak sambungan BE saat tepi negatif].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rangkaian Baker clamp dioda Schottky secara rinci.</p>

  <h4>Keterkaitan</h4>
  <p>Peningkatan praktis dari rangkaian sakelar Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Menambah kapasitor terlalu besar sehingga timbul ringing atau melampaui batas arus puncak GPIO.</p>

  </details>

  <details>
  <summary><h3>D. Konsep Frekuensi Transisi (f_T) dan Gain-Bandwidth Product</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas parameter S-parameter RF gelombang mikro.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menafsirkan arti f_T pada <em>datasheet</em> (misalnya 300 MHz pada 2N3904) dan kapan f_T menurun terhadap arus.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>f_T adalah frekuensi di mana penguatan arus sinyal kecil |h_fe| turun tepat mencapai nilai 1 (0 dB).</li>
<li>Di atas frekuensi sudut f_beta = f_T / h_fe0, gain arus menurun -20 dB/dekade.</li>
<li>f_T bergantung kuat pada arus kolektor I_C; nilainya turun tajam pada arus sangat rendah maupun di atas arus puncak.</li>
<li>Sumber: <a href="https://www.mouser.com/datasheet/2/302/nxp_pn2222a-1189038.pdf">NXP PN2222A NPN Switching Transistor Datasheet (Mouser)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>|h_fe(f)| ≈ h_fe0 / sqrt(1 + (f / f_beta)^2); f_beta = f_T / h_fe0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Ambil nilai f_T minimum dari <em>datasheet</em> pada kondisi arus yang mendekati titik kerja.</li><li>Hitung f_beta = f_T / h_fe0.</li><li>Pastikan frekuensi operasi rangkaian penguat arus jauh di bawah f_beta (atau f_T / 10 untuk penguatan &gt;10).</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 2N3904 memiliki f_T &gt;= 300 MHz (pada I_C = 10 mA, V_CE = 20 V). Jika h_fe0 = 150, maka frekuensi sudut arus f_beta = 300 MHz / 150 = 2 MHz. Pada 30 MHz, gain arus tinggal sekitar 300 / 30 = 10. Latihan: Mengapa PN2222A juga memiliki f_T &gt;= 300 MHz pada I_C = 20 mA, V_CE = 20 V tetapi jauh lebih lemah pada arus 0,1 mA? [Jawaban: Karena pada arus kecil, waktu pengisian kapasitansi deplesi mendominasi sehingga f_T merosot jauh].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas parameter S-parameter RF gelombang mikro.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi acuan pemilihan transistor frekuensi tinggi tanpa melibatkan derau.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira transistor f_T = 300 MHz mampu memberikan gain arus 150 pada frekuensi 100 MHz.</p>

  </details>

  <details>
  <summary><h3>E. Daya Rugi Transisi pada Operasi PWM</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas rangkaian resonant zero-voltage switching.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung daya rata-rata selama proses penyalaan dan pematian agar pemanasan transistor PWM tidak diremehkan.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Selama t_r dan t_f, transistor melintasi area aktif dengan arus dan tegangan keduanya bernilai tinggi secara bersamaan.</li>
<li>Aproksimasi linear memberi daya rata-rata transisi: P_sw ≈ 0,5 × V_CC × I_C × (t_r + t_f) × f_sw.</li>
<li>Daya total sakelar adalah penjumlahan daya konduksi jenuh (× duty cycle D) ditambah daya transisi P_sw.</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/2n3903-d.pdf">onsemi 2N3903/2N3904 NPN General Purpose Amplifier Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>P_total = D × (V_CE(sat) × I_C + V_BE(sat) × I_B) + 0,5 × V_CC × I_C × (t_r + t_f) × f_sw.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tentukan frekuensi PWM f_sw dan duty cycle D maksimum.</li><li>Masukkan nilai t_r dan t_f dari <em>datasheet</em> (tambahkan margin bila R_B besar).</li><li>Jumlahkan daya konduksi dan daya transisi lalu cek kenaikan suhu T_j.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sakelar 2N3904 pada V_CC = 24 V, I_C = 100 mA, D = 50%, t_r + t_f = 100 ns, dan f_sw = 200 kHz. Daya konduksi = 0,5 × (0,2 × 0,1) = 10 mW; daya transisi = 0,5 × 24 × 0,1 × 100e-9 × 200e3 = 24 mW. Total = 34 mW (daya transisi &gt;2× daya konduksi!). Latihan: Apa yang terjadi jika f_sw dinaikkan ke 2 MHz? [Jawaban: Daya transisi melonjak 10× menjadi 240 mW, mendominasi pemanasan total].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rangkaian resonant zero-voltage switching.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi analisis termal DC pada Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya menghitung P = D × V_CE(sat) × I_C saat mendesain sakelar PWM frekuensi tinggi.</p>

  </details>

</details>


<details>
<summary><h2>Bab 14: Batas Operasi Aman: Breakdown, Termal, Derating, dan SOA</h2></summary>

<p><strong>Catatan:</strong> Memahami setiap batas tegangan tembus, mekanisme kegagalan termal, kurva <em>derating</em>, dan peta <em>Safe Operating Area</em> (SOA).</p>


  <details>
  <summary><h3>A. Perbedaan V_CEO, V_CBO, V_CER, dan V_EBO</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas transistor daya tinggi &gt;400 V.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami alasan mengapa tegangan tembus kolektor-emiter saat basis terbuka (V_CEO) selalu lebih rendah dari V_CBO.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>V_CBO (collector-base, emiter terbuka) adalah tegangan tembus avalanche sambungan BC murni (pada 2N3904: 60 V).</li>
<li>V_CEO (collector-emitter, basis terbuka) lebih rendah karena pembawa hasil tembus mengalir ke basis dan diperkuat oleh beta (pada 2N3904: 40 V).</li>
<li>V_EBO adalah tegangan tembus sambungan BE terbalik (2N3904: 6 V; 2N3906: 5 V).</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/2n3903-d.pdf">onsemi 2N3903/2N3904 NPN General Purpose Amplifier Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Secara empiris: BV_CEO ≈ BV_CBO / (beta)^(1/n), dengan n ≈ 3 hingga 6 untuk silikon.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Selalu gunakan V_CEO (bukan V_CBO) sebagai batas desain utama jika basis bisa terbuka atau berimpedansi tinggi.</li><li>Tambahkan resistor basis-emiter R_BE rendah untuk mendekati nilai tahan tegangan V_CER yang lebih tinggi.</li><li>Lindungi sambungan BE dari tegangan balik melampaui 5 V dengan dioda paralel antiparalel.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada 2N3904, V_CBO = 60 V tetapi V_CEO = 40 V. Jika dipakai pada rel 48 V, 2N3904 melanggar batas V_CEO meski di bawah V_CBO. Latihan: Mengapa dioda Zener 5,1 V tidak aman dipakai langsung jika V_EBO hanya 5,0 V (seperti pada 2N3906)? [Jawaban: Karena sambungan BE 2N3906 dapat mengalami tembus Zener lebih dulu daripada dioda pelindung].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas transistor daya tinggi &gt;400 V.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan batas <em>datasheet</em> Bab 1 untuk keandalan sistem.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih transistor hanya berdasarkan angka V_CBO yang tampak lebih besar di baris teratas <em>datasheet</em>.</p>

  </details>

  <details>
  <summary><h3>B. Efek Punch-Through (Reach-Through)</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas fisika semikonduktor 2D TCAD.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenal kegagalan tegangan akibat melebarnya daerah deplesi kolektor hingga menyentuh langsung daerah emiter.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Berbeda dari tembus avalanche, <em>punch-through</em> terjadi bila daerah basis terlalu tipis sehingga pada V_CE tinggi kedua daerah deplesi bertemu.</li>
<li>Saat bertemu, hambatan potensial hilang seketika dan arus kolektor melompat tak terkendali walau I_B = 0.</li>
<li>Umumnya menentukan batas tegangan pada transistor ber-gain sangat tinggi dan basis sangat tipis.</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/bc550-d.pdf">onsemi BC546/BC547/BC548/BC550 General Purpose Transistors Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Punch-through</em> terpicu ketika lebar deplesi sisi basis x_pBC &gt;= W_B (lebar basis metalurgis).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Periksa batas V_CEO pada transistor super-beta.</li><li>Pastikan tegangan maksimum rangkaian termasuk transien selalu &lt;80% V_CEO.</li><li>Pantau arus bocor pada uji ketahanan tegangan tinggi.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Transistor dengan doping basis sangat ringan untuk mengejar beta &gt;500 dapat mengalami <em>punch-through</em> sebelum mencapai tegangan tembus avalanche sambungan BC. Latihan: Apakah efek <em>punch-through</em> selalu bersifat merusak permanen? [Jawaban: Tidak selalu jika arus dibatasi ketat oleh resistor luar, namun tanpa pembatas arus akan langsung memicu panas destruktif].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas fisika semikonduktor 2D TCAD.</p>

  <h4>Keterkaitan</h4>
  <p>Pelengkap ekstrem dari modulasi lebar basis (efek Early) Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan semua kasus lonjakan arus V_CE tinggi sebagai kerusakan avalanche semata.</p>

  </details>

  <details>
  <summary><h3>C. Model Termal, Resistansi Termal, dan Kurva Derating Daya</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas pendingin cairan atau heatsink paksa kipas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung disipasi daya maksimum aktual di suhu ruang panas, di dalam selungkup tertutup, maupun pada PCB padat.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>2N3904 dan 2N3906: P_D = 625 mW pada T_A = 25 °C, R_thetaJA = 200 °C/W, R_thetaJC = 83,3 °C/W, <em>derating</em> 5,0 mW/°C.</li>
<li>BC547B (NXP): P_tot = 500 mW pada T_A &lt;= 25 °C.</li>
<li>Batas suhu sambungan silikon standar T_j(max) = 150 °C (disarankan kerja kontinu &lt;= 110–125 °C).</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/2n3903-d.pdf">onsemi 2N3903/2N3904 NPN General Purpose Amplifier Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>P_D(max, T_A) = (T_j(max) - T_A) / R_thetaJA.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Perkirakan suhu lingkungan tertinggi di dalam kotak perangkat T_A(max).</li><li>Hitung daya ter-derate pada T_A(max).</li><li>Bandingkan dengan daya disipasi aktual P_D = V_CE × I_C + V_BE × I_B.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada kotak tertutup bersuhu 75 °C, rating daya 2N3904 turun menjadi (150 - 75) / 200 = 375 mW (turun 40% dari 625 mW!). Jika disipasi rangkaian 300 mW, suhu sambungan mencapai 75 + (0,3 × 200) = 135 °C. Latihan: Berapa suhu sambungan jika BC547B didisipasi 300 mW pada T_A = 25 °C (R_thetaJA = 250 °C/W)? [Jawaban: 25 + (0,3 × 250) = 100 °C].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pendingin cairan atau heatsink paksa kipas.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas konsep <em>self-heating</em> dari Subbab 5.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menilai aman berdasarkan rasa sentuhan jari setelah 5 detik; padahal bagian dalam chip bisa sudah melampaui 130 °C.</p>

  </details>

  <details>
  <summary><h3>D. Batas Safe Operating Area (SOA) dan Second Breakdown</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas transistor daya TO-3 atau TO-247 audio kelas AB.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membaca grafik log-log batas aman tegangan-arus empat sisi termasuk fenomena hotspot <em>second breakdown</em>.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Empat batas SOA terdiri dari: (1) batas arus puncak I_C(max), (2) batas daya termal P_D(max) kemiringan -1, (3) batas <em>second breakdown</em> kemiringan lebih curam, dan (4) batas tegangan V_CEO.</li>
<li><em>Second breakdown</em> terjadi saat ketidakseragaman suhu memusatkan seluruh arus ke satu titik kecil (current crowding).</li>
<li>Pulsa singkat (&lt;1 ms) memiliki area SOA jauh lebih luas dibandingkan operasi DC kontinu.</li>
<li>Sumber: <a href="https://www.mouser.com/datasheet/2/302/nxp_pn2222a-1189038.pdf">NXP PN2222A NPN Switching Transistor Datasheet (Mouser)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada koordinat log-log, batas daya kontinu memenuhi log(I_C) = log(P_D) - log(V_CE).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Plot seluruh titik kerja dan jalur transisi (switching locus) pada bidang SOA.</li><li>Pastikan tidak ada titik yang melewati batas tegangan atau batas daya.</li><li>Terapkan margin keamanan minimal 20% dari garis batas SOA.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada 2N3904 (P_D = 625 mW, I_C(max) = 200 mA), arus 200 mA hanya boleh berada pada V_CE &lt;= 3,125 V secara kontinu (bukan 40 V!). Pada V_CE = 30 V, arus kontinu maksimum hanyalah 625 mW / 30 V = 20,8 mA. Latihan: Dapatkah PN2222A menarik 600 mA kontinu pada V_CE = 10 V? [Jawaban: Tidak, itu sama dengan 6 W yang langsung menghancurkan paket TO-92].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas transistor daya TO-3 atau TO-247 audio kelas AB.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatu dengan analisis garis beban Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira suatu transistor boleh dioperasikan serentak pada angka I_C(max) dan V_CEO(max) <em>datasheet</em>.</p>

  </details>

  <details>
  <summary><h3>E. Strategi Pencegahan Thermal Runaway pada Beban Arus Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas sensor suhu NTC pemutus daya eksternal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan proteksi fisik dan elektrik agar titik panas tidak melaju tak terkendali menuju kerusakan.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Resistor emiter (ballast resistor) menahan arus saat V_BE turun karena pemanasan.</li>
<li>Menjaga disipasi daya di bawah 50–60% rating ter-derate memberi ruang termal yang luas.</li>
<li>Untuk membagi arus di atas batas satu TO-92, tambahkan resistor seri identik pada setiap emiter saat memparalel dua BJT.</li>
<li>Sumber: <a href="https://www.mouser.com/datasheet/2/302/nxp_pn2222a-1189038.pdf">NXP PN2222A NPN Switching Transistor Datasheet (Mouser)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tegangan jatuh minimum resistor penyeimbang emiter paralel: V_RE &gt;= 0,2–0,3 V pada arus beban penuh.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Hitung selisih arus akibat perbedaan V_BE (±50 mV) antara dua transistor paralel.</li><li>Pilih R_E agar jatuh tegangan R_E × I_E jauh lebih besar dari 50 mV.</li><li>Pastikan keduanya memiliki suhu paket berdekatan (direkatkan atau diletakkan rapat di PCB).</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dua PN2222A diparalel untuk beban total 400 mA (200 mA masing-masing). Dengan R_E = 1,5 Ohm pada masing-masing emiter (jatuh tegangan 0,3 V), selisih V_BE sebesar 30 mV hanya menyebabkan ketidakseimbangan arus 30 mV / 1,5 Ohm = 20 mA (10%). Latihan: Apa yang terjadi jika kedua PN2222A diparalel langsung tanpa R_E? [Jawaban: Transistor ber-V_BE lebih rendah mengambil arus lebih besar, makin panas, V_BE makin turun, dan terbakar lebih dulu].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sensor suhu NTC pemutus daya eksternal.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup rangkaian aspek termal Bab 5 dan Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Memparalel dua BJT secara langsung seperti halnya MOSFET berdoping positif koefisien suhu.</p>

  </details>

</details>


<details>
<summary><h2>Bab 15: Model Sinyal Kecil Hybrid-Pi (Bebas Analisis Derau)</h2></summary>

<p><strong>Catatan:</strong> Menurunkan model linear lokal di sekitar titik Q untuk menghitung penguatan tegangan, impedansi masukan, dan impedansi keluaran penguat.</p>


  <details>
  <summary><h3>A. Parameter Inti Hybrid-Pi: g_m, r_pi, dan r_o</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas sumber arus derau i_nb atau i_nc karena derau BJT dibahas terpisah di rumpun Elektronika Analog dan Penguat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung ketiga komponen utama model sinyal kecil langsung dari arus kolektor DC I_CQ dan <em>datasheet</em>.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Transkonduktansi g_m = I_CQ / V_T (tidak bergantung pada beta).</li>
<li>Resistansi masukan basis-emiter r_pi = beta_AC / g_m = h_fe × V_T / I_CQ.</li>
<li>Resistansi keluaran kolektor-emiter r_o = (V_A + V_CEQ) / I_CQ (akibat efek Early).</li>
<li>Sumber: <a href="https://www.farnell.com/datasheets/1849425.pdf">onsemi/Fairchild 2N3904 SPICE Model &amp; Specifications (Farnell)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada T = 300 K (V_T = 25,85 mV): g_m ≈ I_CQ / 25,85 mV; r_pi ≈ h_fe / g_m; r_o ≈ V_A / I_CQ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Selesaikan terlebih dahulu analisis DC untuk mendapatkan I_CQ dan V_CEQ.</li><li>Hitung g_m, r_pi, dan r_o di sekitar titik Q tersebut.</li><li>Matikan sumber tegangan DC (hubung singkat ke ground) dan buka sumber arus DC untuk analisis AC.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 2N3904 pada I_CQ = 2 mA, V_CEQ = 6 V, h_fe = 180, V_A = 74,03 V. Maka g_m = 2 / 25,85 = 77,4 mS, r_pi = 180 / 0,0774 = 2,33 kOhm, dan r_o = 80,03 / 0,002 = 40,0 kOhm. Latihan: Bila arus Q diturunkan menjadi 0,5 mA, berapakah nilai r_pi baru (asumsi h_fe tetap)? [Jawaban: g_m turun 4× menjadi 19,3 mS sehingga r_pi naik 4× menjadi 9,30 kOhm].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sumber arus derau i_nb atau i_nc karena derau BJT dibahas terpisah di rumpun Elektronika Analog dan Penguat.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan efek Early Bab 6 dan konsep g_m Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa parameter <em>hybrid-pi</em> berubah setiap kali titik kerja DC bergeser.</p>

  </details>

  <details>
  <summary><h3>B. Gain Tegangan, Z_in, dan Z_out pada Common-Emitter</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas distorsi harmonik total (THD) spektrum lanjut.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis pengaruh resistor emiter tak ter-bypass (degenerasi) terhadap penguatan, linearitas, dan impedansi masukan.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Bila R_E ter-bypass penuh: A_v = -g_m × (R_C || R_L || r_o) dan Z_in = R_1 || R_2 || r_pi.</li>
<li>Bila R_E tidak ter-bypass (degenerasi): A_v ≈ -(R_C || R_L) / (r_e + R_E) dan Z_in(basis) ≈ r_pi + (beta + 1) × R_E.</li>
<li>Degenerasi menurunkan gain tetapi memperluas linearitas ayunan masukan dan menstabilkan gain terhadap variasi beta.</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/2n3903-d.pdf">onsemi 2N3903/2N3904 NPN General Purpose Amplifier Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>r_e = 1 / g_m ≈ 25,85 mV / I_CQ; faktor umpan balik degenerasi = 1 + g_m × R_E.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Gambar rangkaian ekuivalen AC dengan mengganti kapasitor kopling dan bypass sebagai hubung singkat pada frekuensi tengah.</li><li>Tentukan beban kolektor efektif R_C' = R_C || R_L || r_o.</li><li>Hitung A_v, Z_in, dan Z_out ≈ R_C || r_o.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada I_CQ = 2 mA (r_e = 12,9 Ohm), R_C = 2,2 kOhm, R_L = 10 kOhm, R_E = 100 Ohm (tanpa bypass). R_C' ≈ 1,80 kOhm. Gain A_v ≈ -1800 / (12,9 + 100) = -15,9 V/V. Latihan: Berapa besar gain jika R_E = 100 Ohm tersebut di-bypass penuh? [Jawaban: -1800 / 12,9 ≈ -139,5 V/V (jauh lebih tinggi tetapi lebih mudah terdistorsi)].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas distorsi harmonik total (THD) spektrum lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan analisis DC <em>common-emitter</em> Bab 8 dan 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pembebanan R_L eksternal sehingga menghitung gain jauh lebih besar dari hasil pengukuran osiloskop.</p>

  </details>

  <details>
  <summary><h3>C. Batas Ayunan Sinyal Kecil (Syarat Linearitas v_be &lt;&lt; V_T)</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas analisis deret Taylor orde-3 / titik intersepsi IM3.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan amplitudo sinyal masukan maksimum agar aproksimasi linear <em>hybrid-pi</em> tetap akurat.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Fungsi eksponensial exp(v_be / V_T) hanya mendekati garis lurus selama |v_be| &lt;&lt; V_T.</li>
<li>Sebagai aturan praktis, tanpa degenerasi R_E jaga v_be(puncak) &lt;= 5–10 mV.</li>
<li>Dengan degenerasi R_E, batas ayunan masukan linear naik sebesar faktor (1 + g_m × R_E).</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/bc550-d.pdf">onsemi BC546/BC547/BC548/BC550 General Purpose Transistors Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>v_in(max) ≈ 0,010 V × (1 + g_m × R_E).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Hitung besar g_m × R_E.</li><li>Kalikan dengan 10 mV untuk memperkirakan batas puncak sinyal masukan linear.</li><li>Jika sinyal sumber lebih besar, bagi R_E menjadi R_E1 (tak ter-bypass) dan R_E2 (ter-bypass).</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada I_CQ = 2 mA (g_m = 77,4 mS) dan R_E1 = 100 Ohm, maka g_m × R_E1 = 7,74. Batas linearitas masukan naik menjadi sekitar 10 mV × 8,74 ≈ 87 mV puncak. Latihan: Berapa batas ayunan linear bila R_E1 = 0 Ohm? [Jawaban: Hanya sekitar 10 mV puncak sebelum gelombang keluaran mulai asimetris].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis deret Taylor orde-3 / titik intersepsi IM3.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan manfaat nyata degenerasi R_E bagi perancang sinyal kecil.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan sinyal 100 mV puncak langsung ke basis CE ter-bypass penuh lalu heran mengapa keluaran tampak timpang.</p>

  </details>

  <details>
  <summary><h3>D. Analisis Sinyal Kecil pada Emitter Follower (CC)</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas stabilitas osilasi kapasitif beban berat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung gain mendekati satu dan impedansi keluaran rendah dari model <em>hybrid-pi</em>.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>A_v = (g_m × R_E') / (1 + g_m × R_E') = R_E' / (r_e + R_E').</li>
<li>Impedansi masukan basis: Z_b = r_pi + (beta + 1) × R_E'.</li>
<li>Impedansi keluaran emiter: Z_out ≈ R_E || (r_e + R_th_sumber / (beta + 1)).</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/2n3903-d.pdf">onsemi 2N3903/2N3904 NPN General Purpose Amplifier Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada I_CQ = 5 mA, r_e ≈ 5,2 Ohm sehingga Z_out sangat rendah bahkan tanpa beban berat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Sederhanakan sumber + resistor bias ke bentuk Thevenin R_th_sumber.</li><li>Hitung impedansi pantulan ke emiter: R_th_sumber / (beta + 1).</li><li>Paralelkan dengan R_E untuk mendapatkan Z_out total.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 2N3904 (beta = 150, I_CQ = 5 mA, r_e = 5,2 Ohm) digerakkan oleh sumber R_s = 1,5 kOhm dan R_E = 1 kOhm. Maka Z_out ≈ 1000 || (5,2 + 1500/151) = 1000 || 15,1 ≈ 14,9 Ohm. Latihan: Berapakah impedansi masukan yang dilihat sumber bila R_L = 100 Ohm? [Jawaban: R_E' = 90,9 Ohm; Z_b ≈ 780 + 151 × 90,9 ≈ 14,5 kOhm].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas stabilitas osilasi kapasitif beban berat.</p>

  <h4>Keterkaitan</h4>
  <p>Mengkuantifikasi sifat buffer dari Subbab 9.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa membagi R_s dengan (beta + 1) sehingga salah menghitung impedansi keluaran follower.</p>

  </details>

  <details>
  <summary><h3>E. Keterbatasan Model Hybrid-Pi Tanpa Komponen Kapasitif</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas transformasi dua-port parameter-Y atau parameter-S.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan batas frekuensi validitas model resistif murni sebelum masuk ke frekuensi tinggi.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Model resistif <em>hybrid-pi</em> hanya akurat pada pita frekuensi tengah (mid-band).</li>
<li>Pada frekuensi rendah, kapasitor kopling dan bypass mendominasi penurunan gain (high-pass roll-off).</li>
<li>Pada frekuensi tinggi, C_pi dan C_mu (efek Miller) mendominasi penurunan gain (low-pass roll-off).</li>
<li>Sumber: <a href="https://www.farnell.com/datasheets/1849425.pdf">onsemi/Fairchild 2N3904 SPICE Model &amp; Specifications (Farnell)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Batas aman validitas mid-band: 10 × f_L &lt; f &lt; 0,1 × f_H.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Hitung frekuensi sudut bawah f_L dari setiap kapasitor kopling/bypass.</li><li>Hitung frekuensi sudut atas f_H dari C_pi dan C_Miller.</li><li>Pastikan pita kerja sinyal berada aman di antara kedua batas tersebut.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah penguat CE memiliki f_L = 40 Hz dan f_H = 120 kHz. Model <em>hybrid-pi</em> resistif murni akurat dari sekitar 400 Hz hingga 12 kHz. Latihan: Apa yang menyebabkan penguatan di frekuensi 20 kHz turun sekitar 0,1 dB? [Jawaban: Pengaruh reaktansi kapasitansi Miller kolektor-basis yang mulai memotong arus sinyal].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas transformasi dua-port parameter-Y atau parameter-S.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani Bab 13 dan Bab 15 ke simulasi AC Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai rumus mid-band untuk memprediksi gain pada frekuensi 1 MHz.</p>

  </details>

</details>


<details>
<summary><h2>Bab 16: Pemilihan Perangkat dan Studi Kasus Perbandingan (2N3904, 2N3906, PN2222A, BC547B)</h2></summary>

<p><strong>Catatan:</strong> Menerapkan seluruh kriteria tegangan, arus, gain, switching, dan suhu untuk memilih BJT paling tepat pada empat skenario nyata.</p>


  <details>
  <summary><h3>A. Matriks Spesifikasi Empat Transistor Referensi</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas transistor daya TO-220 seperti TIP31C/TIP32C.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun tabel perbandingan langsung antara 2N3904, 2N3906, PN2222A, dan BC547B dari <em>datasheet</em> primer.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>2N3904 (NPN): V_CEO 40 V, V_CBO 60 V, I_C 200 mA, P_D 625 mW, f_T &gt;= 300 MHz, pinout E-B-C.</li>
<li>2N3906 (PNP): V_CEO -40 V, V_CBO -40 V, I_C -200 mA, P_D 625 mW, f_T &gt;= 250 MHz, pinout E-B-C.</li>
<li>PN2222A (NPN): V_CEO 40 V, I_C 600 mA, V_CE(sat) &lt;= 300 mV (150/15 mA), f_T &gt;= 300 MHz.</li>
<li>BC547B (NPN): V_CEO 45 V, I_C 100 mA, P_tot 500 mW (NXP), h_FE 200–450 (bin B), f_T &gt;= 100 MHz, pinout C-B-E.</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/2n3903-d.pdf">onsemi 2N3903/2N3904 NPN General Purpose Amplifier Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kriteria seleksi utama: (1) polaritas &amp; V_CEO, (2) I_C &amp; V_CE(sat), (3) rentang h_FE / <em>binning</em>, (4) f_T, (5) pinout &amp; status ketersediaan pasar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Eliminasi kandidat yang gagal pada V_CEO atau I_C dengan margin 50%.</li><li>Bandingkan h_FE pada arus kerja aktual (bukan arus uji default bila berbeda).</li><li>Periksa pinout fisik PCB dan status aktif/diskontinu OPN pabrikan.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk menggantikan PN2222A pada sakelar 300 mA, 2N3904 dan BC547B langsung tereliminasi karena rating arusnya hanya 200 mA dan 100 mA. Latihan: Kandidat mana yang paling tepat untuk penguat arus kecil 2 mA ber-<em>binning</em> gain sempit (200–450) pada suplai 24 V? [Jawaban: BC547B, asalkan status OPN aktif dipilih dan pinout C-B-E diperhatikan].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas transistor daya TO-220 seperti TIP31C/TIP32C.</p>

  <h4>Keterkaitan</h4>
  <p>Merangkum seluruh data spesifikasi Bab 1 hingga Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar langsung BC547B dan 2N3904 pada lubang PCB yang sama tanpa memutar orientasi kaki.</p>

  </details>

  <details>
  <summary><h3>B. Studi Kasus 1: Sakelar Relai 12 V / 150 mA dari GPIO 3,3 V</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas tata letak jalur PCB arus besar.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang dan menghitung lengkap sakelar beban menengah menggunakan PN2222A dengan proteksi flyback.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Kebutuhan: V_load = 12 V, I_load = 150 mA, sinyal kendali 3,3 V (maks 20 mA), suhu kerja 0–60 °C.</li>
<li>Pemilihan: PN2222A (I_C = 600 mA memberi margin 4×; V_CE(sat) &lt;= 0,3 V pada 150/15 mA).</li>
<li>Perhitungan: I_B = 15 mA (<em>forced beta</em> = 10), R_B = (3,3 - 0,9) / 0,015 = 160 Ohm (pilih 150 Ohm 0,25 W), R_BE = 10 kOhm, dioda flyback 1N4007.</li>
<li>Sumber: <a href="https://www.mouser.com/datasheet/2/302/nxp_pn2222a-1189038.pdf">NXP PN2222A NPN Switching Transistor Datasheet (Mouser)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Disipasi PN2222A = (0,3 × 0,15) + (0,9 × 0,015) = 58,5 mW; aman jauh di bawah batas 625 mW.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Pastikan arus GPIO (15,5 mA) masih di bawah batas maksimum absolut pin MCU (misalnya 20–25 mA).</li><li>Cek daya resistor R_B = 0,015^2 × 150 = 33,8 mW (aman memakai 0,25 W).</li><li>Uji ulang pada suhu dingin 0 °C untuk memastikan relai tetap klik mantap.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada T_A = 60 °C, asumsi R_thetaJA = 200 °C/W memberi kenaikan suhu 11,7 °C sehingga T_j ≈ 71,7 °C (sangat dingin!). Latihan: Jika pin MCU hanya mampu mengeluarkan maksimal 4 mA, apa modifikasi yang wajib dilakukan? [Jawaban: Tambahkan tahap driver kecil atau gunakan pasangan Sziklai/MOSFET logic-level agar arus basis terpenuhi].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas tata letak jalur PCB arus besar.</p>

  <h4>Keterkaitan</h4>
  <p>Penerapan langsung Bab 12 dan Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan rating arus maksimum pin mikrokontroler saat mengejar aturan <em>forced beta</em> = 10.</p>

  </details>

  <details>
  <summary><h3>C. Studi Kasus 2: Penguat Sinyal Sensor 1 mV ke 100 mV (CE Terstabilisasi)</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas figur derau (NF) penguat sensor rendah derau.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang satu tahap <em>common-emitter</em> linear pada V_CC = 12 V menggunakan BC547B dengan stabilitas suhu baik.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Target: I_CQ = 2 mA, V_CEQ ≈ 5 V, gain tegangan |A_v| ≈ 10 (tanpa menghitung derau).</li>
<li>R_C = 2,2 kOhm (jatuh tegangan 4,4 V), R_E = 1,0 kOhm (V_E = 2,0 V), dibagi menjadi R_E1 = 200 Ohm (terbuka) + R_E2 = 820 Ohm (bypass C_E).</li>
<li>R_1 = 47 kOhm, R_2 = 15 kOhm (V_TH = 2,90 V, V_E ≈ 2,20 V), sehingga R_E total bekerja di sekitar 2,1 mA.</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/bc550-d.pdf">onsemi BC546/BC547/BC548/BC550 General Purpose Transistors Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gain AC: |A_v| ≈ R_C / (r_e + R_E1) = 2200 / (12,3 + 200) ≈ 10,4 V/V.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Verifikasi stiff divider: I_div = 12 / 62k = 193 mikroampere vs I_B(min) = 2 mA / 200 = 10 mikroampere (rasio &gt;19×!).</li><li>Verifikasi V_CE = 12 - (2,1 × 2,2) - (2,1 × 1,02) ≈ 5,24 V (sangat dekat tengah).</li><li>Cek pada corner beta = 200–450 apakah V_CE tetap nyaman di atas 4 V.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada suhu naik +50 °C (V_BE turun 0,1 V), arus I_E hanya bergeser dari 2,16 mA ke 2,26 mA (+4,6%) karena V_E cukup tinggi (2,2 V). Latihan: Mengapa R_E dibagi dua (200 Ohm + 820 Ohm) alih-alih di-bypass seluruhnya? [Jawaban: Agar gain terkunci presisi di ~10× dan tidak melonjak liar ke ~180× dengan distorsi tinggi].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas figur derau (NF) penguat sensor rendah derau.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 8, 9, dan 15 dalam satu desain utuh.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap kapasitor bypass C_E dapat dilepas tanpa menurunkan gain dari 10× menjadi hanya ~2,1×.</p>

  </details>

  <details>
  <summary><h3>D. Studi Kasus 3: Sakelar High-Side Catu Daya Sensor 5 V / 40 mA</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas proteksi arus lebih (eFuse).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan 2N3906 sebagai pemutus daya sisi tinggi untuk menghemat baterai saat sistem mode tidur.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Kebutuhan: V_CC = 5 V, I_load = 40 mA, dikendalikan langsung oleh GPIO 5 V (aktif LOW).</li>
<li>Karena V_GPIO = V_CC = 5 V, tidak diperlukan NPN level shifter tambahan.</li>
<li>Target I_B = 40 mA / 10 = 4 mA, R_EB = 10 kOhm, R_B = (5,0 - 0,9) / 0,00409 ≈ 1,0 kOhm.</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/2n3906-d.pdf">onsemi 2N3905/2N3906 PNP General Purpose Amplifier Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jatuh tegangan sakelar 2N3906 pada 40 mA / 4 mA berada di sekitar 0,15–0,25 V (sisa tegangan sensor &gt;= 4,75 V).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Ukur tegangan suplai sensor saat beban penuh 40 mA.</li><li>Pastikan saat mode tidur (GPIO = 5 V), arus bocor 2N3906 &lt; 50 nA.</li><li>Cek apakah V_GPIO bisa menjadi 0 V saat sistem dihidupkan ulang; pastikan R_EB tidak memicu beban tak diinginkan.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat mode tidur, daya terbuang hanya 5 V × 50 nA = 0,25 mikrowatt (hemat jutaan kali lipat dibanding beban aktif 200 mW). Latihan: Apa yang harus ditambahkan jika rel sensor diganti menjadi 9 V sementara GPIO tetap 5 V? [Jawaban: Satu NPN driver (2N3904) agar GPIO 5 V tidak terpapar 9 V dan 2N3906 bisa dimatikan penuh].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas proteksi arus lebih (eFuse).</p>

  <h4>Keterkaitan</h4>
  <p>Aplikasi langsung konfigurasi high-side Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan resistor R_B terlalu besar sehingga V_EC(sat) melampaui 1 V dan membuat mikrosensor gagal boot.</p>

  </details>

  <details>
  <summary><h3>E. Studi Kasus 4: Penggantian Komponen Lintas Vendor &amp; Manajemen Diskontinu</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas sertifikasi kualifikasi otomotif AEC-Q101.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menangani kasus komponen BC547B yang ditandai diskontinu (OPN onsemi 2/13/2026) tanpa mengganggu produksi.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Verifikasi lima kriteria kesetaraan: V_CEO, I_C, h_FE bin, f_T, dan pinout fisik.</li>
<li>Kandidat pengganti: BC547B dari pabrikan aktif lain (misalnya Nexperia/Diotec), atau BC847B (versi SMD SOT-23).</li>
<li>Jangan langsung mengganti dengan 2N3904 tanpa modifikasi footprint PCB (pinout C-B-E vs E-B-C) dan cek kecukupan gain di arus rendah.</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/bc550-d.pdf">onsemi BC546/BC547/BC548/BC550 General Purpose Transistors Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Daftar periksa drop-in replacement wajib memverifikasi kecocokan mekanis, termal, serta kurva V_CE(sat) dan h_FE pada suhu ekstrem.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Unduh <em>datasheet</em> terbaru kedua komponen dan bandingkan berdampingan.</li><li>Jalankan uji bangku pada 5 sampel pengganti di suhu ruang dan panas.</li><li>Perbarui BOM dan catatan revisi PCB bila harus berpindah ke paket SMD atau pinout lain.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mengganti onsemi BC547B dengan BC547B pabrikan lain menjaga pinout C-B-E dan bin h_FE 200–450 sehingga langsung cocok tanpa mengubah PCB. Latihan: Apa yang terjadi jika teknisi memasang 2N3904 pada lubang BC547B dengan arah sisi datar yang sama? [Jawaban: Kaki kolektor dan emiter tertukar sehingga rangkaian bekerja di mode <em>reverse-active</em> atau gagal total].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sertifikasi kualifikasi otomotif AEC-Q101.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi aspek rekayasa produksi dari Subbab 1.D dan 3.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyetujui substitusi komponen hanya berdasarkan kemiripan bentuk paket TO-92.</p>

  </details>

</details>


<details>
<summary><h2>Bab 17: Pemodelan Ebers-Moll, Gummel-Poon, dan Simulasi SPICE</h2></summary>

<p><strong>Catatan:</strong> Memahami parameter model SPICE BJT nyata agar simulasi DC, suhu, AC, dan transien sesuai dengan hasil pengukuran bangku.</p>


  <details>
  <summary><h3>A. Model Dasar Ebers-Moll dan Empat Kuadran Operasi</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas penurunan aljabar model transport muatan Gummel-Poon secara menyeluruh.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menuliskan struktur dua dioda tergandeng dengan dua sumber arus terkendali yang menangkap seluruh empat region BJT.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Model Ebers-Moll menggambarkan BJT menggunakan arus maju I_F (sambungan BE) dan arus balik I_R (sambungan BC).</li>
<li>Persamaan dasar mencakup <em>forward-active</em>, <em>saturation</em>, <em>cutoff</em>, maupun <em>reverse-active</em> dalam satu bentuk kontinu.</li>
<li>Model ini ideal untuk memahami saturasi dan logika tetapi belum menyertakan efek Early maupun injeksi tinggi.</li>
<li>Sumber: <a href="https://www.farnell.com/datasheets/1849425.pdf">onsemi/Fairchild 2N3904 SPICE Model &amp; Specifications (Farnell)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>I_C = I_S × (exp(V_BE/V_T) - exp(V_BC/V_T)) - (I_S / beta_R) × (exp(V_BC/V_T) - 1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Cek hasil persamaan saat V_BC &lt; 0 (suku exp(V_BC/V_T) menghilang, menjadi aktif maju).</li><li>Cek saat kedua sambungan positif (suku saling mengurangi, menjadi saturasi).</li><li>Cek saat kedua sambungan negatif (mendekati <em>cutoff</em> dengan arus bocor kecil).</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada V_BE = 0,7 V dan V_BC = 0,5 V (saturasi lunak), suku exp(V_BC/V_T) mulai terasa besar sehingga mengurangi arus bersih I_C secara tajam. Latihan: Mengapa model Ebers-Moll sederhana gagal memprediksi kemiringan kurva I_C vs V_CE? [Jawaban: Karena tidak memasukkan parameter tegangan Early V_A].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penurunan aljabar model transport muatan Gummel-Poon secara menyeluruh.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi landasan konseptual parameter model SPICE pada Subbab 17.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap dua dioda diskrit 1N4148 sudah cukup untuk meniru persamaan Ebers-Moll tanpa sumber arus terkendali alpha_F × I_F.</p>

  </details>

  <details>
  <summary><h3>B. Anatomi Parameter Model Gummel-Poon 2N3904 di SPICE</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas model lanjutan VBIC atau Mextram.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedah setiap parameter utama di dalam baris <code>.model Q2N3904 NPN(...)</code> agar tidak menjadi kotak hitam.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Parameter DC &amp; gain: <code>Is=6.734f</code>, <code>Bf=416.4</code>, <code>Br=.7371</code>, <code>Ne=1.259</code>, <code>Ise=6.734</code>, <code>Ikf=66.78m</code>.</li>
<li>Parameter efek Early &amp; resistansi seri: <code>Vaf=74.03</code>, <code>Rb=10</code>, <code>Rc=1</code>.</li>
<li>Parameter kapasitansi &amp; suhu: <code>Cjc=3.638p</code>, <code>Cje=4.493p</code>, <code>Xti=3</code>, <code>Eg=1.11</code>, <code>Xtb=1.5</code>.</li>
<li>Sumber: <a href="https://www.farnell.com/datasheets/1849425.pdf">onsemi/Fairchild 2N3904 SPICE Model &amp; Specifications (Farnell)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Perhatikan: <code>Bf = 416.4</code> adalah gain ideal maksimum ekstrinsik; gain efektif di 10 mA lebih rendah akibat <code>Ise</code>, <code>Ne</code>, dan <code>Ikf</code>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Salin parameter resmi pabrikan ke dalam skematik SPICE.</li><li>Identifikasi apakah <code>Bf</code> mewakili unit tipikal, lalu buat salinan varian <em>worst-case</em> (misalnya <code>Bf=150</code>).</li><li>Periksa apakah parameter <code>Vaf</code>, <code>Ikf</code>, dan <code>Xtb</code> sudah ada (bukan model ideal kosong).</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada model 2N3904 di atas, arus knee <code>Ikf = 66,78 mA</code> membuat gain mulai turun jelas di atas 50 mA, cocok dengan <em>datasheet</em>. Latihan: Mengapa model BJT ideal (<code>NPN</code> tanpa parameter) sering menyesatkan mahasiswa? [Jawaban: Karena <code>Vaf</code> tak hingga, <code>Cje = Cjc = 0</code>, dan <code>Ikf</code> tak hingga sehingga kurva tampak sempurna secara tidak realistis].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas model lanjutan VBIC atau Mextram.</p>

  <h4>Keterkaitan</h4>
  <p>Sumber angka langsung dari <em>datasheet</em> Farnell/onsemi 2N3904.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengedit <code>Bf</code> menjadi 100 sambil membiarkan <code>Ise</code> dan <code>Ne</code> tetap besar sehingga gain simulasi di 1 mA anjlok jauh di bawah 50.</p>

  </details>

  <details>
  <summary><h3>C. Simulasi Sapuan DC (.dc) untuk Kurva I-V dan Efek Early</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas optimasi otomatis skrip Python ngspice batch.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjalankan sapuan ganda <code>.dc</code> untuk membangkitkan keluarga kurva I_C vs V_CE langsung dari model SPICE.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Gunakan sumber tegangan V_CE yang disapu dari 0 hingga 20 V dan sumber arus I_B sebagai parameter langkah luar.</li>
<li>Perintah contoh: <code>.dc Vce 0 20 0.1 Ib 10u 60u 10u</code>.</li>
<li>Hasil grafik memperlihatkan batas saturasi, kemiringan efek Early, dan jarak antar kurva I_B.</li>
<li>Sumber: <a href="https://www.farnell.com/datasheets/1849425.pdf">onsemi/Fairchild 2N3904 SPICE Model &amp; Specifications (Farnell)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kemiringan garis aktif pada grafik <code>.dc</code> memberi nilai r_o = delta_V_CE / delta_I_C.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Rakit rangkaian uji satu transistor dengan V_CE dan I_B ideal.</li><li>Jalankan direktif <code>.dc</code> ganda dan plot <code>Ic(Q1)</code>.</li><li>Gunakan kursor di dua titik V_CE (misalnya 2 V dan 15 V) untuk memverifikasi V_A ≈ 74 V.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menjalankan simulasi <code>.dc</code> pada model 2N3904 di I_B = 50 mikroampere menunjukkan I_C naik mulus dari 7,0 mA di 2 V menjadi 8,2 mA di 15 V (r_o ≈ 10,8 kOhm). Latihan: Bagaimana memodifikasi perintah untuk melihat kurva V_CE(sat) dengan sangat teliti? [Jawaban: Persempit rentang sapuan menjadi <code>.dc Vce 0 1 0.01 Ib 0.5m 2m 0.5m</code>].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas optimasi otomatis skrip Python ngspice batch.</p>

  <h4>Keterkaitan</h4>
  <p>Memvalidasi teori Bab 4 dan Bab 6 secara visual.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai langkah sapuan terlalu kasar (misalnya 1 V) sehingga bentuk lutut saturasi di 0,1–0,3 V terlewat.</p>

  </details>

  <details>
  <summary><h3>D. Simulasi Suhu (.step temp) dan Analisis Corner Beta</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas simulasi derau <code>.noise</code> di SPICE.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi kestabilan titik Q dan saturasi sakelar pada rentang suhu -40 °C hingga +125 °C.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Tambahkan direktif <code>.step temp -40 25 125</code> pada simulasi <code>.op</code> atau <code>.tran</code>.</li>
<li>Kombinasikan dengan <code>.step param</code> untuk menyapu batas minimum dan maksimum <code>Bf</code>.</li>
<li>Periksa apakah V_CE(sat) tetap rendah di suhu dingin (-40 °C) dan apakah daya P_D tetap aman di suhu panas (+125 °C).</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/2n3903-d.pdf">onsemi 2N3903/2N3904 NPN General Purpose Amplifier Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Perhitungan daya instan di SPICE: plot ekspresi <code>V(c,e)*Ic(Q1) + V(b,e)*Ib(Q1)</code>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Jalankan <code>.op</code> nominal pada 27 °C terlebih dahulu.</li><li>Tambahkan <code>.step temp list -40 25 85 125</code>.</li><li>Catat pergeseran I_C, V_CE, dan daya disipasi pada tabel corner.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada rangkaian bias pembagi tegangan Bab 8, simulasi <code>.step temp</code> menunjukkan V_BE turun dari 0,80 V (-40 °C) ke 0,50 V (+125 °C), tetapi arus kolektor hanya bergeser sekitar 11% karena adanya resistor R_E. Latihan: Di suhu mana sakelar NPN paling berisiko keluar dari saturasi keras? [Jawaban: Di suhu dingin (-40 °C) saat h_FE turun terendah dan V_BE naik tertinggi].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas simulasi derau <code>.noise</code> di SPICE.</p>

  <h4>Keterkaitan</h4>
  <p>Pasangan digital dari metode corner <em>worst-case</em> pada Subbab 8.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan rangkaian tahan panas hanya dari satu simulasi suhu ruang default 27 °C.</p>

  </details>

  <details>
  <summary><h3>E. Simulasi Transien (.tran) untuk Mengukur t_d, t_r, t_s, t_f</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas simulasi gangguan EMI radiasi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengukur keempat interval waktu sakelar di SPICE dan membandingkan efek penambahan kapasitor percepat C_s.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Gunakan sumber pulsa <code>PULSE(0 5 100n 2n 2n 1u 2u)</code> sebagai penggerak basis.</li>
<li>Ukur t_d, t_r pada tepi naik I_C dan t_s, t_f pada tepi turun I_C menggunakan <code>.meas</code>.</li>
<li>Lakukan perbandingan dua kali: tanpa C_s dan dengan C_s = 100 pF paralel R_B.</li>
<li>Sumber: <a href="https://www.farnell.com/datasheets/1849425.pdf">onsemi/Fairchild 2N3904 SPICE Model &amp; Specifications (Farnell)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gunakan perintah <code>.tran 0 3u 0 1n</code> (langkah waktu maksimum 1 ns) agar tepi nanodetik tajam.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Buat sumber pulsa cepat dengan waktu naik/turun 2 ns.</li><li>Plot <code>V(in)</code> dan <code>V(c)</code> secara bertumpuk.</li><li>Catat selisih waktu dari saat <code>V(in)</code> turun hingga <code>V(c)</code> mulai naik (itulah t_s).</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada sakelar 2N3904 jenuh 10:1 tanpa C_s, simulasi menunjukkan t_s sekitar 160 ns. Setelah C_s = 100 pF ditambahkan paralel R_B, t_s turun tajam menjadi di bawah 40 ns. Latihan: Mengapa <code>V(in)</code> di simulasi tidak boleh menggunakan <em>rise time</em> 0 ns? [Jawaban: <em>Rise time</em> nol menimbulkan ketidakrealistisan arus tak terbatas melalui C_be/C_s].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas simulasi gangguan EMI radiasi.</p>

  <h4>Keterkaitan</h4>
  <p>Verifikasi kuantitatif untuk materi switching Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjalankan <code>.tran</code> tanpa batas max timestep sehingga simulator melompati detail <em>storage time</em>.</p>

  </details>

</details>


<details>
<summary><h2>Bab 18: Pengujian Laboratorium dan Pengukuran Karakteristik BJT</h2></summary>

<p><strong>Catatan:</strong> Menyusun prosedur bangku uji praktis memakai multimeter, catu daya ganda, dan osiloskop untuk memverifikasi komponen asli.</p>


  <details>
  <summary><h3>A. Uji Cepat Multimeter Mode Dioda (Identifikasi NPN/PNP &amp; Pinout)</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas pengujian otomatis LCR meter.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan jenis NPN atau PNP, menemukan kaki basis, serta mendeteksi sambungan putus atau hubung singkat dalam 30 detik.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Pada NPN normal: probe merah di basis memberi pembacaan 0,6–0,75 V ke kolektor maupun emiter; probe dibalik menunjukkan OL.</li>
<li>Pada PNP normal: probe hitam di basis memberi pembacaan 0,6–0,75 V ke kolektor maupun emiter.</li>
<li>V_BE biasanya terbaca 5–20 mV sedikit lebih tinggi dibanding V_BC karena konsentrasi doping emiter lebih berat.</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/2n3903-d.pdf">onsemi 2N3903/2N3904 NPN General Purpose Amplifier Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Aturan cepat: V_BE &gt; V_BC pada arus uji dioda konstan multimeter.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Temukan satu kaki yang terhubung ke dua kaki lainnya dalam satu arah probe — itulah Basis (B).</li><li>Perhatikan warna probe di basis: merah = NPN, hitam = PNP.</li><li>Bandingkan angka jatuh tegangan: pasangan dengan nilai lebih tinggi sedikit adalah Emiter (E), lebih rendah adalah Kolektor (C).</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Uji sebuah TO-92 misterius: probe merah di kaki tengah memberi 0,682 V ke kaki kiri dan 0,671 V ke kaki kanan. Artinya NPN, basis tengah, emiter kiri (0,682 V), kolektor kanan (0,671 V) — cocok dengan pinout E-B-C 2N3904! Latihan: Apa diagnosis bila pembacaan antara kolektor dan emiter 0,002 V di kedua arah? [Jawaban: Hubung singkat kolektor-emiter (<em>short circuit</em>), transistor rusak permanen].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengujian otomatis LCR meter.</p>

  <h4>Keterkaitan</h4>
  <p>Verifikasi awal wajib sebelum merakit rangkaian di Bab 19.</p>

  <h4>Kesalahan umum</h4>
  <p>Menguji transistor yang masih terpasang di PCB (in-circuit) dan terkecoh oleh jalur resistor paralel.</p>

  </details>

  <details>
  <summary><h3>B. Pengukuran Kurva h_FE dan V_CE(sat) dengan Dua Resistor Pengindera</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas pengujian pulsa duty-cycle 2% untuk arus di atas 500 mA.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membangun rangkaian uji DC berakurasi tinggi tanpa memerlukan curve tracer mahal.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Pasang R_B = 10 kOhm di basis dan R_C = 100 Ohm di kolektor (daya sesuai arus uji).</li>
<li>Ukur V_RB dan V_RC dengan DMM, lalu hitung I_B = V_RB / R_B dan I_C = V_RC / R_C.</li>
<li>Untuk V_CE(sat), atur I_B = I_C / 10 dan ukur tegangan langsung di kaki C dan E (bukan di jalur breadboard).</li>
<li>Sumber: <a href="https://www.mouser.com/datasheet/2/302/nxp_pn2222a-1189038.pdf">NXP PN2222A NPN Switching Transistor Datasheet (Mouser)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gunakan teknik pengukuran Kelvin sederhana (probe tepat di kaki logam komponen) agar jatuh tegangan jalur breadboard tidak terhitung.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Kalibrasi pembacaan resistansi aktual R_B dan R_C terlebih dahulu.</li><li>Setel tegangan catu sehingga I_C tepat pada titik uji <em>datasheet</em> (misalnya 10 mA).</li><li>Catat V_CE, V_BE, I_C, dan hitung h_FE = I_C / I_B.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada I_C = 10 mA, V_CE = 1,0 V, terukur V_RB = 0,625 V di R_B = 10,0 kOhm (I_B = 62,5 mikroampere). Maka h_FE = 10 / 0,0625 = 160 (masuk rentang 100–300 <em>datasheet</em> 2N3904). Latihan: Mengapa mengukur V_CE(sat) di titik ground breadboard bisa salah 50 mV pada arus 150 mA? [Jawaban: Karena kontak pegas breadboard dan kabel tipis dapat memiliki hambatan 0,3 Ohm yang menghasilkan jatuh tegangan 45 mV].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengujian pulsa duty-cycle 2% untuk arus di atas 500 mA.</p>

  <h4>Keterkaitan</h4>
  <p>Membuktikan kesesuaian angka <em>datasheet</em> terhadap unit fisik.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan catu menyala lama pada arus &gt;100 mA sehingga <em>self-heating</em> menaikkan pembacaan h_FE.</p>

  </details>

  <details>
  <summary><h3>C. Verifikasi Tegangan V_BE(sat) dan V_CE(sat) Lintas Arus</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas uji tembus balik destruktif V_CEO tanpa pembatas arus.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengumpulkan data saturasi aktual pada beberapa arus beban untuk memetakan resistansi jenuh efektif R_CE(sat).</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Ukur V_CE(sat) pada rasio <em>forced beta</em> = 10 untuk arus 10 mA, 50 mA, dan 100 mA.</li>
<li>Hitung kemiringan R_CE(sat) = delta_V_CE(sat) / delta_I_C untuk melihat efek resistansi kolektor dalam <code>Rc</code>.</li>
<li>Bandingkan V_BE(sat) terhadap batas <em>datasheet</em> (biasanya 0,65–0,95 V).</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/2n3906-d.pdf">onsemi 2N3905/2N3906 PNP General Purpose Amplifier Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>R_CE(sat) ≈ (V_CE2 - V_CE1) / (I_C2 - I_C1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Lakukan pengujian dari arus terkecil ke terbesar dengan jeda pendinginan singkat.</li><li>Catat pasangan (I_C, I_B, V_CE(sat), V_BE(sat)) dalam tabel.</li><li>Bandingkan dengan kurva <em>datasheet</em> Typical <em>Saturation</em> Voltage.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada satu unit 2N3906, terukur V_CE(sat) = -0,10 V @ -10 mA dan -0,22 V @ -50 mA. Kemiringannya menunjukkan resistansi jenuh efektif ≈ 0,12 V / 0,04 A = 3,0 Ohm. Latihan: Berapa kira-kira V_CE(sat) bila arus dinaikkan ke -100 mA? [Jawaban: Sekitar -0,37 V, masih aman di bawah -0,40 V batas <em>datasheet</em> bila tidak terlalu panas].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas uji tembus balik destruktif V_CEO tanpa pembatas arus.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung optimasi disipasi daya sakelar Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap V_CE(sat) selalu tetap 0,2 V di semua level arus dari 1 mA hingga 200 mA.</p>

  </details>

  <details>
  <summary><h3>D. Pengamatan Waktu Switching Menggunakan Osiloskop</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas penggunaan probe diferensial aktif GHz.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menangkap tepi naik dan turun sakelar BJT pada layar osiloskop dengan grounding probe yang benar.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Gunakan probe 10× terkompensasi dan pegas ground pendek (ground spring) untuk menghilangkan dering induktansi kabel buaya.</li>
<li>Pasang kanal 1 di masukan sebelum R_B dan kanal 2 di kolektor.</li>
<li>Ukur t_s sebagai selang waktu dari saat kanal 1 mulai turun (10% penurunan) hingga kanal 2 mulai naik (10% kenaikan).</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/2n3903-d.pdf">onsemi 2N3903/2N3904 NPN General Purpose Amplifier Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Batas minimum bandwidth osiloskop yang disarankan: BW &gt;= 0,35 / (t_r / 3) agar tidak melebih-lebihkan waktu naik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Kompensasi probe 10× terlebih dahulu pada terminal kalibrasi 1 kHz.</li><li>Picu (trigger) pada tepi turun sinyal masukan untuk mengamati t_s dan t_f.</li><li>Tambahkan kapasitor percepat C_s 100 pF di meja uji dan amati langsung pemangkasan t_s.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan sumber fungsi 100 kHz dan 2N3904 jenuh, osiloskop menunjukkan t_s ≈ 175 ns. Setelah memasang C_s = 100 pF paralel R_B = 2,2 kOhm, t_s menyusut ke 38 ns. Latihan: Mengapa memakai probe 1× dapat memperlambat pembacaan t_r dan t_f di kolektor? [Jawaban: Karena kapasitansi input probe 1× sangat besar (~100 pF) dibanding probe 10× (~12 pF) sehingga membebani node kolektor].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penggunaan probe diferensial aktif GHz.</p>

  <h4>Keterkaitan</h4>
  <p>Verifikasi eksperimental Bab 13 dan Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan kabel jepit buaya panjang 15 cm yang menimbulkan ringing palsu ratusan milivolt di layar.</p>

  </details>

  <details>
  <summary><h3>E. Identifikasi Komponen Palsu atau Di Luar Spesifikasi</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas inspeksi mikroskop optik decapsulation.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali ciri fisik dan listrik transistor palsu/remarked yang banyak beredar di pasar komponen generik.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Bandingkan nilai h_FE di beberapa titik arus (1 mA, 10 mA, 100 mA) terhadap <em>datasheet</em> asli.</li>
<li>Uji V_CE(sat) pada arus tinggi; transistor palsu ber-die kecil sering menunjukkan V_CE(sat) jauh melampaui batas <em>datasheet</em>.</li>
<li>Periksa kejelasan cetakan laser, bentuk cetakan bodi TO-92, dan berat/ketebalan kaki logam.</li>
<li>Sumber: <a href="https://www.mouser.com/datasheet/2/302/nxp_pn2222a-1189038.pdf">NXP PN2222A NPN Switching Transistor Datasheet (Mouser)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Indikator utama die terlalu kecil: V_CE(sat) &gt; 2× spesifikasi maksimum pada arus nominal dan penurunan h_FE tajam di atas 50 mA.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Uji sampel acak dari setiap lot pembelian baru.</li><li>Bandingkan hasil pengukuran terhadap unit referensi resmi dari distributor terpercaya.</li><li>Karantina seluruh lot jika ditemukan &gt;1 sampel melanggar batas minimum/maksimum <em>datasheet</em>.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Suatu lot PN2222A generik yang diuji pada I_C = 150 mA, I_B = 15 mA menghasilkan V_CE(sat) = 0,82 V (jauh melanggar batas NXP 0,30 V). Analisis menyimpulkan isi dalamnya adalah transistor sinyal kecil biasa yang diberi label ulang. Latihan: Apa bahaya memasang komponen seperti ini pada beban relai kontinu? [Jawaban: Disipasi daya meningkat 2,7× sehingga cepat panas dan rusak di lapangan].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas inspeksi mikroskop optik decapsulation.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi kontrol mutu komponen sebelum produksi Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya menguji bunyi beep kontinuitas atau h_FE di arus 1 mA tanpa memeriksa V_CE(sat) arus besar.</p>

  </details>

</details>


<details>
<summary><h2>Bab 19: Pemecahan Masalah (Troubleshooting) Rangkaian BJT</h2></summary>

<p><strong>Catatan:</strong> Mendiagnosis enam gejala kegagalan paling umum di meja kerja maupun lapangan dengan pendekatan terukur.</p>


  <details>
  <summary><h3>A. Gejala 1: Transistor Tidak Mau Menyala (Selalu Cutoff)</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas perbaikan kesalahan firmware mikrokontroler.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melacak jalur kendali basis dan memeriksa kesalahan polaritas maupun tegangan ambang.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Periksa tegangan V_BE: bila &lt; 0,5 V, masalah ada di sisi penggerak (R_B putus, pull-down terlalu kecil, atau jalur putus).</li>
<li>Periksa orientasi pinout (terutama tertukar C-B-E vs E-B-C).</li>
<li>Pastikan tidak ada sambungan dingin (<em>cold solder joint</em>) atau kesalahan jenis NPN vs PNP.</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/2n3903-d.pdf">onsemi 2N3903/2N3904 NPN General Purpose Amplifier Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Cek cepat tegangan: V_B &gt;= 0,7 V namun V_C tetap = V_CC menandakan kaki emiter/basis putus atau transistor rusak terbuka.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Ukur tegangan V_B, V_E, dan V_C terhadap ground.</li><li>Jika V_B = 0 V, lacak mundur melalui R_B ke sumber sinyal.</li><li>Jika V_BE &gt;= 0,7 V tetapi I_C = 0, matikan daya dan uji sambungan dioda transistor.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Rangkaian relai NPN tidak bekerja; pengukuran menunjukkan V_B = 3,2 V, V_E = 0 V, V_C = 12 V. Kesimpulan: kaki basis atau kolektor di dalam paket putus (<em>open circuit</em>), karena jika transistor normal V_BE tidak mungkin 3,2 V! Latihan: Mengapa V_BE normal hampir tidak pernah melampaui 1,0 V? [Jawaban: Karena sambungan BE berupa dioda silikon panjar maju yang menjepit tegangan di ~0,6–0,9 V].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perbaikan kesalahan firmware mikrokontroler.</p>

  <h4>Keterkaitan</h4>
  <p>Memakai logika dasar Bab 1 dan Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung mengganti transistor berulang kali tanpa memeriksa apakah R_B terlalu besar atau kaki C-E tertukar.</p>

  </details>

  <details>
  <summary><h3>B. Gejala 2: Transistor Terkunci Menyala Terus (Selalu Saturasi)</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas kerusakan latch-up pada IC logika.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi penyebab arus bocor, hubung singkat kolektor-emiter, atau kesalahan logika penggerak PNP.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Periksa tegangan basis saat sinyal kendali OFF; bila masih &gt; 0,55 V transistor tidak mati.</li>
<li>Pada PNP high-side, cek apakah V_load lebih tinggi dari tegangan logika penggerak.</li>
<li>Periksa apakah terjadi hubung singkat C-E akibat lonjakan induktif sebelumnya (lupa dioda flyback).</li>
<li>Sumber: <a href="https://www.mouser.com/datasheet/2/302/nxp_pn2222a-1189038.pdf">NXP PN2222A NPN Switching Transistor Datasheet (Mouser)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Indikator C-E short: V_B = 0 V tetapi V_C tetap ~0,0–0,1 V.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Hubung-singkatkan basis langsung ke emiter dengan pinset (arus kecil aman) — bila beban tetap menyala, transistor dipastikan C-E short.</li><li>Bila beban mati saat basis ke emiter, periksa jalur penggerak atau arus bocor.</li><li>Pastikan R_BE pull-down/pull-up terpasang mantap.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Setelah mematikan kumparan solenoid sekali tanpa dioda flyback, 2N3904 selalu menyalakan solenoid terus meski mikrokontroler dimatikan. Uji multimeter menunjukkan resistansi C-E hanya 2 Ohm (<em>short circuit</em>). Latihan: Sebelum memasang pengganti baru, perbaikan wajib apa yang harus dilakukan dulu? [Jawaban: Pasang dioda flyback paralel kumparan agar transistor baru tidak langsung mati lagi].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kerusakan latch-up pada IC logika.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung dengan Bab 12.D dan Bab 14.A.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memeriksa penyebab awal <em>short circuit</em> sehingga komponen pengganti ikut rusak dalam hitungan detik.</p>

  </details>

  <details>
  <summary><h3>C. Gejala 3: Transistor Panas Berlebih Saat Beroperasi</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas pemodelan CFD pendinginan udara.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan panas karena kurang jenuh (<em>soft saturation</em>), osilasi parasitik tak terlihat, atau disipasi melebihi SOA.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Ukur V_CE saat kondisi sakelar ON: bila terbaca 0,8–3,0 V, transistor tidak jenuh penuh akibat I_B kurang!</li>
<li>Periksa adanya osilasi frekuensi tinggi (MHz) dengan osiloskop yang membuat daya transisi melonjak.</li>
<li>Hitung ulang P_D = V_CE × I_C dan bandingkan dengan rating ter-derate di suhu kotak tertutup.</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/2n3903-d.pdf">onsemi 2N3903/2N3904 NPN General Purpose Amplifier Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Aturan cepat sakelar: V_CE(ON) &gt; 0,4 V pada BJT tunggal menandakan kekurangan overdrive arus basis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Ukur V_CE dan V_BE saat beban penuh.</li><li>Jika V_CE &gt; 0,4 V, perkecil R_B untuk meningkatkan I_B mendekati I_C / 10.</li><li>Cek bentuk gelombang kolektor dengan osiloskop untuk menyingkirkan osilasi liar.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sakelar lampu 12 V / 150 mA memakai R_B = 10 kOhm dari 5 V (I_B = 0,43 mA). Terukur V_CE = 2,8 V sehingga transistor panas membara dengan daya 2,8 × 0,15 = 420 mW (hampir batas maksimum!). Setelah R_B diganti 270 Ohm (I_B = 15 mA), V_CE turun ke 0,18 V dan daya turun 15× menjadi 27 mW. Latihan: Mengapa panas justru memicu kenaikan arus pada rangkaian bias tanpa R_E? [Jawaban: Karena koefisien suhu negatif V_BE (-2 mV/°C) dan positif h_FE membentuk umpan balik termal positif].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemodelan CFD pendinginan udara.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 5, 12, dan 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Menambah heatsink pada sakelar yang sebenarnya hanya panas karena kekurangan arus basis.</p>

  </details>

  <details>
  <summary><h3>D. Gejala 4: Gelombang Keluaran Penguat Terpotong (Clipping)</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas kompresi harmonik bertingkat tinggi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendiagnosis apakah pemotongan terjadi di sisi atas (<em>cutoff</em>) atau sisi bawah (saturasi) dan cara menggeser titik Q.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Pemotongan di puncak positif gelombang kolektor (V_C mentok ke V_CC) menandakan titik Q terlalu rendah (kurang arus I_CQ).</li>
<li>Pemotongan di lembah negatif gelombang kolektor (V_C mentok di ~0,2–0,5 V) menandakan titik Q terlalu tinggi (terlalu dekat saturasi).</li>
<li>Pemotongan simetris di kedua sisi menandakan amplitudo masukan terlalu besar bagi catu V_CC.</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/bc550-d.pdf">onsemi BC546/BC547/BC548/BC550 General Purpose Transistors Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Posisi optimal V_CEQ berada di tengah antara batas V_CE(sat) dan V_CC.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Ukur tegangan DC kolektor V_C tanpa sinyal masukan.</li><li>Bandingkan dengan nilai V_CC / 2 + V_E / 2.</li><li>Sesuaikan rasio R_1/R_2 untuk menggeser titik Q ke tengah ruang ayunan.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada V_CC = 12 V, V_E = 1,5 V, keluaran penguat terpotong mendatar di bawah +1,8 V sedangkan puncak atas masih jauh dari +12 V. Pengukuran DC menunjukkan V_C = 3,0 V (terlalu rendah). Dengan menaikkan R_1 untuk mengurangi arus Q, V_C bergeser ke 6,75 V sehingga clipping hilang. Latihan: Jika pemotongan simetris tetap terjadi di kedua sisi saat sinyal 100 mV diberikan, apa solusinya? [Jawaban: Kecilkan gain penguat (tambah R_E1 tak ter-bypass) atau naikkan V_CC].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kompresi harmonik bertingkat tinggi.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan analisis garis beban Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira clipping disebabkan oleh kapasitor kopling rusak padahal titik Q DC yang meleset.</p>

  </details>

  <details>
  <summary><h3>E. Gejala 5: Sinyal Terjadi Osilasi Liar pada Frekuensi Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas analisis stabilitas Nyquist RF penuh.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghilangkan osilasi parasitik akibat induktansi kabel panjang, tata letak buruk, atau bypass catu daya yang hilang.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Kabel panjang pada kaki basis dan emiter membentuk resonansi LC parasitik bersama kapasitansi internal BJT.</li>
<li>Sangat sering terjadi pada <em>emitter follower</em> (CC) berbeban kapasitif atau pasangan Sziklai.</li>
<li>Solusi cepat: tambahkan resistor seri kecil 10–100 Ohm tepat menempel pada kaki basis (base stopper) dan kapasitor decoupling 100 nF dekat V_CC.</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/2n3906-d.pdf">onsemi 2N3905/2N3906 PNP General Purpose Amplifier Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Base stopper R_stop = 22–100 Ohm meredam faktor kualitas Q dari resonansi parasitik basis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Perpendek semua jalur kabel antara emiter, basis, dan kapasitor decoupling.</li><li>Pasang kapasitor keramik 100 nF sedekat mungkin dengan kaki V_CC dan ground.</li><li>Tambahkan resistor 47 Ohm tepat di kaki basis bila osilasi masih muncul.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah buffer 2N3904 di breadboard mengeluarkan sinyal DC aneh yang ternyata berosilasi di 45 MHz pada osiloskop. Penambahan resistor 47 Ohm tepat di kaki basis langsung memutus osilasi seketika. Latihan: Mengapa osilasi ini kadang tidak terlihat di osiloskop bandwidth 20 MHz? [Jawaban: Karena frekuensi osilasi jauh melampaui pita ukur osiloskop, meski tetap menggeser titik DC dan memanaskan transistor].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis stabilitas Nyquist RF penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung dengan peringatan tata letak Subbab 10.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan suplai DC tanpa kapasitor decoupling 100 nF di dekat rangkaian penguat.</p>

  </details>

  <details>
  <summary><h3>F. Gejala 6: Titik Q Bergeser Drastis Saat Alat Ditutup atau Dipakai Lama</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas oven pengatur suhu termostat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis pengaruh suhu di dalam kotak tertutup terhadap stabilitas DC rangkaian BJT.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Suhu udara di dalam selungkup plastik tanpa ventilasi dapat naik +25 s.d. +40 °C di atas suhu meja kerja.</li>
<li>Bila bias tidak memiliki R_E memadai, arus I_C terus merayap naik selama 15 menit pertama pemanasan.</li>
<li>Catat pembacaan V_C saat baru menyala (t = 0) dan setelah stabil (t = 20 menit).</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/bc550-d.pdf">onsemi BC546/BC547/BC548/BC550 General Purpose Transistors Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika delta_I_C / I_C &gt; 15% selama pemanasan 20 menit, tambahkan degenerasi emiter atau perkuat kekakuan pembagi tegangan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Ukur tegangan kolektor saat dingin dan setelah tertutup selama 20 menit.</li><li>Hitung persentase pergeseran arus I_C.</li><li>Tingkatkan jatuh tegangan V_E atau kurangi R_TH / R_E sesuai kriteria Bab 8.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Suatu bias dengan V_E = 0,3 V mengalami kenaikan arus I_C sebesar +35% ketika kotak tertutup mencapai 60 °C. Setelah diubah menggunakan V_E = 2,0 V (menyesuaikan R_1, R_2, dan R_E), pergeseran turun menjadi hanya +4,5%. Latihan: Apa peran penurunan suhu lingkungan saat alat dibawa ke ruangan ber-AC? [Jawaban: Pergeseran berbalik arah: V_BE naik dan h_FE turun sehingga arus I_C berkurang].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas oven pengatur suhu termostat.</p>

  <h4>Keterkaitan</h4>
  <p>Penutup analisis termal Bab 5, Bab 8, dan Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Melakukan penyesuaian potensiometer bias hanya dalam 10 detik pertama saat transistor masih dingin.</p>

  </details>

</details>


<details>
<summary><h2>Bab 20: Daftar Periksa Desain, Ringkasan Referensi, dan Proyek Latihan</h2></summary>

<p><strong>Catatan:</strong> Merangkum seluruh alur perancangan BJT dari pemilihan perangkat hingga pengujian bangku dan menyediakan proyek praktik mandiri.</p>


  <details>
  <summary><h3>A. Daftar Periksa (Checklist) Perancangan Sakelar BJT</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas checklist sertifikasi EMC/UL.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyediakan 10 poin verifikasi wajib sebelum mengirim skematik sakelar BJT ke tahap tata letak PCB.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Verifikasi polaritas (NPN low-side vs PNP high-side), pinout fisik, dan status ketersediaan OPN.</li>
<li>Pastikan V_CEO &gt;= 1,5 × V_CC(max) dan terapkan dioda flyback untuk semua beban induktif.</li>
<li>Gunakan <em>forced beta</em> = 10, sertakan resistor R_BE (10–47 kOhm), dan cek margin daya serta kecepatan switching.</li>
<li>Sumber: <a href="https://www.mouser.com/datasheet/2/302/nxp_pn2222a-1189038.pdf">NXP PN2222A NPN Switching Transistor Datasheet (Mouser)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Satu kegagalan pada checklist (terutama missing flyback atau pinout tertukar) sudah cukup menggagalkan revisi PCB pertama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Centang tegangan, arus, dan batas daya ter-derate.</li><li>Periksa kesesuaian level tegangan GPIO terhadap V_CC beban.</li><li>Validasi dengan simulasi <code>.op</code> dan <code>.tran</code> pada suhu -40 °C s.d. +85 °C.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Checklist menemukan bahwa pada relai 12 V yang digerakkan GPIO 3,3 V lewat PNP, dibutuhkan NPN driver tambahan agar GPIO tidak terpapar 12 V. Latihan: Mengapa R_BE wajib dicek bahkan jika kode firmware sudah mengatur pin LOW? [Jawaban: Karena saat mikrokontroler sedang reset atau booting, pin berada dalam keadaan high-impedance (floating)].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas checklist sertifikasi EMC/UL.</p>

  <h4>Keterkaitan</h4>
  <p>Merangkum Bab 1, 4, 12, 13, dan 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap simulasi skematik ideal sudah menggantikan pemeriksaan pinout fisik PCB.</p>

  </details>

  <details>
  <summary><h3>B. Daftar Periksa Perancangan Penguat/Bias Linear BJT</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas perancangan derau rendah LNA.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan kestabilan titik Q, headroom ayunan sinyal, dan kekebalan variasi komponen lintas lot.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Pastikan aturan stiff divider (R_TH &lt;= 0,1 × beta_min × R_E) terpenuhi.</li>
<li>Tetapkan V_E &gt;= 1,5–2,0 V untuk meredam pergeseran V_BE terhadap suhu.</li>
<li>Uji corner terburuk (beta min/max, suhu min/max, toleransi resistor) dan jaga P_D &lt; 50% rating ter-derate.</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/2n3903-d.pdf">onsemi 2N3903/2N3904 NPN General Purpose Amplifier Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Stabilitas linear yang sehat menjaga V_CEQ tetap jauh dari kedua batas (<em>cutoff</em> dan saturasi) pada seluruh corner.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Verifikasi I_CQ, V_CEQ, g_m, r_pi, dan r_o.</li><li>Hitung efek pembebanan R_L terhadap gain tegangan.</li><li>Pastikan rentang frekuensi sinyal berada di antara f_L dan f_H.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada evaluasi checklist, desain BC547B dengan V_E = 2,0 V dan rasio divider 19× terbukti mempertahankan I_C dalam rentang ±5% pada suhu 0–70 °C. Latihan: Jika desain menggunakan 2N3904 pada suplai 5 V, mengapa aturan V_E = 2,0 V perlu dilonggarkan? [Jawaban: Karena menyisakan hanya 3 V untuk gabungan V_CE dan R_C sehingga ayunan keluaran menyempit; kompromi wajar adalah V_E ≈ 0,8–1,0 V].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perancangan derau rendah LNA.</p>

  <h4>Keterkaitan</h4>
  <p>Merangkum Bab 3, 5, 6, 7, 8, dan 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Merancang hanya untuk nilai beta nominal 200 lalu terkejut saat unit beta 100 menggeser titik Q.</p>

  </details>

  <details>
  <summary><h3>C. Ringkasan Rumus Inti dan Angka Patokan Cepat</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas rumus derau termal maupun shot noise.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyatukan seluruh rumus praktis dan konstanta fisika yang paling sering dirujuk selama perancangan BJT.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Arus: I_E = I_B + I_C; I_C = beta × I_B (hanya aktif maju); alpha = beta / (beta + 1).</li>
<li>Suhu &amp; sinyal kecil: V_T ≈ 25,85 mV (300 K); dV_BE/dT ≈ -2 mV/°C; g_m = I_C / V_T; r_pi = h_fe / g_m; r_o ≈ V_A / I_C.</li>
<li>Termal: T_j = T_A + P_D × R_thetaJA; P_D(max) = (T_j(max) - T_A) / R_thetaJA.</li>
<li>Sumber: <a href="https://www.farnell.com/datasheets/1849425.pdf">onsemi/Fairchild 2N3904 SPICE Model &amp; Specifications (Farnell)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Hafalan emas: setiap 60 mV kenaikan V_BE menaikkan I_C sebesar 10×; setiap kenaikan suhu 10 °C melipatgandakan arus bocor ~2×.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Gunakan angka patokan ini untuk pemeriksaan kewajaran cepat (sanity check) atas output simulasi.</li><li>Jika hasil perhitungan meleset jauh dari angka patokan, periksa satuan (mA vs A, kOhm vs Ohm) dan polaritas PNP.</li><li>Cetak lembar rumus ini di samping meja uji laboratorium.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sanity check pada I_C = 1 mA memberi g_m ≈ 39 mS dan r_e ≈ 26 Ohm. Jika skrip perhitungan menampilkan r_e = 260 Ohm, langsung terdeteksi galat faktor 10×. Latihan: Berapa perkiraan cepat kenaikan V_BE saat arus kolektor naik dari 0,1 mA ke 10 mA? [Jawaban: Naik 100× (2 dekade), maka delta_V_BE ≈ 2 × 60 mV = 120 mV].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rumus derau termal maupun shot noise.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi lembar referensi kilat seluruh buku.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengandalkan kalkulator tanpa memeriksa kewajaran orde besaran angka hasil.</p>

  </details>

  <details>
  <summary><h3>D. Proyek Praktik 1: Penguji Kurva V_CE(sat) dan Gain Cepat Berbasis Breadboard</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas pembuatan PCB otomatis untuk penguji ini.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membangun alat uji sederhana di breadboard untuk membandingkan unit 2N3904, 2N3906, dan PN2222A secara langsung.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Komponen: 1 catu 5 V, resistor 10 kOhm (1%), 100 Ohm (1%, 0,5 W), potensiometer 10 kOhm, sakelar uji.</li>
<li>Mungkinkan pengguna memindah mode antara uji aktif (V_CE = 1 V) dan uji saturasi paksa (I_C/I_B = 10).</li>
<li>Catat perbedaan h_FE dan V_CE(sat) di lima unit acak dari lot yang sama.</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/2n3903-d.pdf">onsemi 2N3903/2N3904 NPN General Purpose Amplifier Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Target keberhasilan: mampu mengukur konsistensi V_CE(sat) di bawah batas <em>datasheet</em> dengan simpangan ukur &lt;5%.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Rakit rangkaian pada breadboard dan kalibrasi nilai resistor presisi dengan DMM.</li><li>Uji 5 unit transistor dan masukkan data ke tabel.</li><li>Hitung nilai rata-rata, minimum, maksimum, dan rasio sebaran h_FE.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Uji 5 unit 2N3904 pada I_C = 10 mA menunjukkan h_FE bervariasi dari 142 hingga 218 (rata-rata 179), membuktikan langsung sebaran alami produksi wafer. Latihan: Bagaimana memodifikasi rangkaian untuk menguji 2N3906 (PNP)? [Jawaban: Balik polaritas catu daya atau balik arah referensi arus menuju rel positif].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembuatan PCB otomatis untuk penguji ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan prosedur pengujian Bab 18 secara nyata.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memeriksa daya resistor 100 Ohm ketika menguji arus di atas 70 mA.</p>

  </details>

  <details>
  <summary><h3>E. Proyek Praktik 2: Rangkaian Penggerak LED dan Relai Dual-Polaritas</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas kontrol PID motor.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggabungkan sakelar low-side NPN (2N3904) dan high-side PNP (2N3906) dengan proteksi flyback dan kecepatan PWM.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Bangun dua saluran kontrol dari sumber pulsa 3,3 V/5 V: satu NPN ke relai 12 V dan satu PNP ke blok LED 5 V.</li>
<li>Pasang dioda flyback 1N4007 di relai, resistor R_BE 10 kOhm di kedua transistor, dan opsi jumper kapasitor percepat 100 pF.</li>
<li>Ukur perbedaan waktu t_s sebelum dan sesudah jumper kapasitor dipasang pada osiloskop.</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/2n3906-d.pdf">onsemi 2N3905/2N3906 PNP General Purpose Amplifier Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Parameter keberhasilan: V_CE(sat) &lt;= 0,3 V pada kedua saluran dan tidak ada lonjakan &gt;13 V pada kolektor relai.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Verifikasi pinout kedua transistor sebelum mencatu daya.</li><li>Uji kondisi diam (GPIO floating) untuk memastikan kedua beban mati total.</li><li>Amati tegangan kolektor saat beban dimatikan berulang menggunakan osiloskop.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pengukuran osiloskop memastikan lonjakan mati relai terjepit aman di 12,8 V berkat dioda 1N4007 dan waktu t_s turun dari 165 ns menjadi ~42 ns setelah kapasitor percepat terpasang. Latihan: Apa yang perlu diubah jika saluran high-side PNP harus menggerakkan beban 12 V (bukan 5 V)? [Jawaban: Tambahkan satu NPN driver level shifter seperti dijelaskan pada Subbab 12.C].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kontrol PID motor.</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan materi Bab 10, 12, 13, dan 18 dalam satu papan latihan.</p>

  <h4>Kesalahan umum</h4>
  <p>Melewatkan pemasangan dioda flyback saat pengujian awal.</p>

  </details>

  <details>
  <summary><h3>F. Jembatan ke Materi Lanjutan (MOSFET dan Elektronika Analog)</h3></summary>
  <p><strong>Catatan:</strong> Buku ini secara tegas tidak memuat pembahasan derau (noise) BJT.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengarahkan pembaca menuju rumpun lanjutan: penguat analog presisi, analisis derau BJT, serta transistor efek medan (MOSFET).</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Materi derau (noise) BJT—termasuk shot noise, thermal noise, dan figur derau NF—dibahas khusus di rumpun Elektronika Analog dan Penguat.</li>
<li>Penguat diferensial, umpan balik negatif multitingkat, dan desain op-amp diskrit menjadi langkah alami berikutnya.</li>
<li>Perbandingan BJT terhadap MOSFET (kendali arus vs kendali tegangan) diperdalam pada buku-buku MOSFET berikutnya.</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/2n3903-d.pdf">onsemi 2N3903/2N3904 NPN General Purpose Amplifier Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Batas buku ini berhenti tepat pada penguasaan struktur fisik, gain, region operasi, bias DC, sakelar, termal, dan model <em>hybrid-pi</em> tanpa derau.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tinjau kembali apakah seluruh tujuan belajar dan contoh terhitung Bab 1–19 sudah dikuasai.</li><li>Lanjutkan ke buku MOSFET untuk memahami sakelar efisiensi tinggi arus besar.</li><li>Lanjutkan ke buku Elektronika Analog dan Penguat untuk penguatan rendah derau dan analisis frekuensi penuh.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ketika Anda memerlukan sakelar beban 5 A pada efisiensi &gt;98%, pilih MOSFET logic-level (R_DS(on) beberapa miliohm) alih-alih memaksa BJT yang memerlukan arus basis 0,5 A. Latihan: Di mana Anda mencari pembahasan menyeluruh tentang derau flicker 1/f dan shot noise pada BJT? [Jawaban: Di rumpun Elektronika Analog dan Penguat (Elektronika, Semikonduktor, dan Mikroelektronika)].</p>

  <h4>Batas Cakupan</h4>
  <p>Buku ini secara tegas tidak memuat pembahasan derau (noise) BJT.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup seluruh alur Buku 42 dan memetakan posisi terhadap seri buku berikutnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencari rumus noise figure di buku pengantar perangkat BJT ini.</p>

  </details>

</details>

