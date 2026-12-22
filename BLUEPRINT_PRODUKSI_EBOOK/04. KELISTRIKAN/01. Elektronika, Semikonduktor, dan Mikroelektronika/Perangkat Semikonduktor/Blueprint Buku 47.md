<h1>Sensor Semikonduktor: Hall Effect dan Piezoresistif</h1>

<h2>Daftar Bab Buku 47</h2>

<p><strong>Batas Cakupan:</strong> Hall effect sensor (SS49E); medan magnet; strain gauge piezoresistif; pressure sensor; aplikasi position dan force sensing. TIDAK membahas MEMS accelerometer (dibahas di bidang 02 TEKNIK MESIN, rumpun Sensor dan Aktuator).</p>

<p><strong>Sumber Utama:</strong> <a href="https://prod-edam.honeywell.com/content/dam/honeywell-edam/sps/siot/ja/products/sensors/magnetic-sensors/linear-and-angle-sensor-ics/common/documents/sps-siot-ss39et-ss49e-ss59et-product-sheet-005850-3-en-ciid-50359.pdf">Honeywell SS39ET/SS49E/SS59ET Linear Hall-Effect Sensor ICs</a>; <a href="https://www.kondik.cz/user/related_files/datasheet_ss49e.pdf">Honeywell SS49E/SS59ET Alternate Datasheet</a>; <a href="https://www.mouser.com/datasheet/2/302/MPX5010-3139395.pdf">NXP MPX5010/MPXV5010/MPVZ5010 Piezoresistive Pressure Sensor</a>; <a href="https://www.ti.com/lit/ds/symlink/ina128.pdf">Texas Instruments INA128/INA129 Precision Instrumentation Amplifier</a>; <a href="https://cdn.sparkfun.com/datasheets/Sensors/ForceFlex/hx711_english.pdf">Avia Semiconductor HX711 24-Bit ADC for Weigh Scales</a>.</p>

<details>
<summary><h2>Bab 1: Fondasi Transduksi Semikonduktor: Medan Magnet ke Tegangan dan Regangan ke Resistansi</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka memetakan arsitektur rantai pengukuran dua mekanisme transduksi utama: efek Hall pada pembawa muatan dan efek piezoresistif pada kisi kristal silikon.</p>
  <details>
  <summary><h3>A. Peta arsitektur sensor Hall effect dan piezoresistif</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan posisi kedua keluarga sensor dalam sistem instrumentasi elektronik modern.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah subbab ini, pembaca mampu memetakan rantai sinyal dari besaran fisis (medan magnet, gaya, tekanan) menuju tegangan analog siap ADC.</p>
  <h4>Poin bahasan</h4><p>Dua domain besaran fisis: fluks magnetik B (Gauss atau Tesla) untuk sensor Hall linear SS49E dan regangan mekanis epsilon untuk elemen piezoresistif. Arsitektur terintegrasi mencakup elemen pengindera, pengkondisi sinyal (penguat diferensial atau sumber arus), kompensasi suhu, dan antarmuka keluaran. Sumber: Honeywell SS39ET/SS49E/SS59ET (https://prod-edam.honeywell.com/content/dam/honeywell-edam/sps/siot/ja/products/sensors/magnetic-sensors/linear-and-angle-sensor-ics/common/documents/sps-siot-ss39et-ss49e-ss59et-product-sheet-005850-3-en-ciid-50359.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Transduser mengubah energi fisis menjadi sinyal listrik; sensitivitas S menyatakan perubahan keluaran per satuan masukan (mV/G untuk SS49E atau mV/kPa untuk MPX5010).</p>
  <h4>Rumus &amp; prosedur</h4><p>Model linear orde satu: V_out = V_offset + S * X. Galat total merupakan gabungan offset, sensitivitas, linearitas, dan histeresis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: SS49E dicatu Vs = 5,0 V memiliki V_null = 2,50 V dan S = 1,4 mV/G; pada B = +400 G, V_out = 2,50 + 0,56 = 3,06 V. Latihan: hitung V_out pada B = -300 G dengan S = 1,4 mV/G. Jawaban: 2,50 - 0,42 = 2,08 V.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada perangkat semikonduktor Hall dan piezoresistif diskrit maupun terintegrasi; tidak membahas MEMS accelerometer (Bidang 02 Teknik Mesin).</p>
  <h4>Keterkaitan</h4><p>Dasar untuk seluruh bab efek Hall (Bab 2-7) dan piezoresistif (Bab 8-14).</p>
  <h4>Kesalahan umum</h4><p>Menganggap keluaran sensor selalu linear sempurna di luar rentang operasi terkalibrasi pabrikan.</p>
  </details>
  <details>
  <summary><h3>B. Perbandingan karakteristik listrik keluaran analog dan diferensial</h3></summary>
  <p><strong>Catatan:</strong> Membedakan keluaran single-ended ratiometrik (SS49E, MPX5010) dari jembatan diferensial (strain gauge, HX711).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih strategi antarmuka ADC yang sesuai dengan jenis keluaran sensor.</p>
  <h4>Poin bahasan</h4><p>SS49E menyediakan keluaran single-ended current-sourcing dengan rentang 0,95 V hingga Vs - 0,95 V tipikal; MPX5010 mengeluarkan 0,2 V hingga 4,7 V pada 0-10 kPa; sedangkan jembatan Wheatstone memerlukan pembacaan diferensial gain tinggi pada INA128 atau HX711. Sumber: NXP MPX5010 (https://www.mouser.com/datasheet/2/302/MPX5010-3139395.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Ratiometrik berarti keluaran sebanding dengan tegangan catu Vs sehingga derau catu relatif terhadap referensi ADC yang sama saling meniadakan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kode ADC N-bit untuk sensor ratiometrik: D = (V_out / V_ref) * (2^N - 1); jika V_ref = Vs, faktor Vs terhapus.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: MPX5010 pada P = 5 kPa menghasilkan V_out ≈ 0,2 + 5 * 0,45 = 2,45 V; dengan ADC 10-bit (V_ref = 5,0 V), D ≈ (2,45 / 5,0) * 1023 ≈ 501. Latihan: hitung kode ADC 10-bit pada P = 10 kPa (V_out = 4,7 V). Jawaban: (4,7/5,0)*1023 ≈ 962.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas antarmuka bus digital berkecepatan tinggi di luar sinyal seri HX711.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan perancangan pengondisi sinyal di Bab 11-12.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan referensi ADC internal tetap 1,1 V untuk sensor ratiometrik 5 V tanpa pembagi tegangan yang akurat.</p>
  </details>
  <details>
  <summary><h3>C. Budget ketelitian, resolusi, dan drift termal</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan metrik evaluasi performa sensor dari lembar data resmi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung batas kesalahan absolut dan pengaruh suhu lingkungan terhadap pembacaan sensor.</p>
  <h4>Poin bahasan</h4><p>SS49E beroperasi dari -40 C hingga 100 C dengan drift null hingga 0,10 persen per C dan drift sensitivitas bervariasi menurut kuadran suhu; MPX5010 mencantumkan galat maksimum 5,0 persen pada 0-85 C. Sumber: Honeywell SS49E/SS59ET (https://www.kondik.cz/user/related_files/datasheet_ss49e.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Resolusi adalah perubahan masukan terkecil yang terdeteksi sistem; akurasi mencakup bias sistematis dan deviasi acak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Galat termal linier: delta_V = alpha_T * delta_T * V_ref_atau_span.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: drift null SS49E 0,05 persen/C pada V_null = 2,50 V dan delta_T = 40 C memberi pergeseran 2,50 * 0,0005 * 40 = 0,05 V (setara sekitar 36 G). Latihan: jika sensitivitas 1,4 mV/G, berapa pergeseran medan setara untuk delta_V = 0,028 V? Jawaban: 20 G.</p>
  <h4>Batas Cakupan</h4><p>Analisis terbatas pada spesifikasi lembar data komersial dan industri dasar.</p>
  <h4>Keterkaitan</h4><p>Diperluas dalam bab kompensasi suhu dan kalibrasi (Bab 6 dan Bab 17).</p>
  <h4>Kesalahan umum</h4><p>Menyamakan resolusi ADC (misalnya 24-bit) dengan akurasi fisik sensor.</p>
  </details>
  <details>
  <summary><h3>D. Karakteristik derau dasar dan rasio sinyal terhadap derau (SNR)</h3></summary>
  <p><strong>Catatan:</strong> Mengkuantifikasi lantai derau elektronik pada rantai penginderaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung SNR dalam desibel dan menentukan lebar pita filter anti-aliasing.</p>
  <h4>Poin bahasan</h4><p>Keluaran derau rendah SS49E mengurangi kebutuhan tapis eksternal agresif pada aplikasi dasar, sedangkan sinyal mikrovolt dari strain gauge rentan derau termal Johnson dan derau 50/60 Hz sehingga HX711 menyertakan penolakan simultan 50/60 Hz. Sumber: Avia Semiconductor HX711 (https://cdn.sparkfun.com/datasheets/Sensors/ForceFlex/hx711_english.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>SNR = 20 log10(V_sinyal_rms / V_derau_rms) dalam dB; ENOB = (SNR - 1,76) / 6,02.</p>
  <h4>Rumus &amp; prosedur</h4><p>Derau termal resistor R pada suhu T dan lebar pita B: V_n = sqrt(4 * k_B * T * R * B).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: R = 350 ohm, T = 300 K, B = 100 Hz, k_B = 1,38e-23 J/K menghasilkan V_n ≈ sqrt(4 * 1,38e-23 * 300 * 350 * 100) ≈ 24,1 nV rms. Latihan: bila B naik menjadi 10 kHz, berapa V_n? Jawaban: 241 nV rms (10 kali lipat).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada derau elektronik front-end; tidak membahas getaran mekanis struktural kompleks.</p>
  <h4>Keterkaitan</h4><p>Menentukan pilihan penguat INA128 (Bab 11) dan laju sampel HX711 (Bab 12).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan lebar pita derau ekuivalen saat membandingkan spesifikasi dua penguat.</p>
  </details>
  <details>
  <summary><h3>E. Batasan cakupan dan pemilihan teknologi sensor</h3></summary>
  <p><strong>Catatan:</strong> Membantu insinyur memilih antara efek Hall, piezoresistif, atau teknologi alternatif di luar buku ini.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun matriks pemilihan sensor berdasarkan besaran ukur, jarak kerja, dan lingkungan.</p>
  <h4>Poin bahasan</h4><p>Sensor Hall cocok untuk deteksi posisi non-kontak dan arus melalui medan magnet; sensor piezoresistif unggul untuk regangan kontak langsung, gaya, dan tekanan fluida kering. Sumber: NXP MPX5010 (https://www.mouser.com/datasheet/2/302/MPX5010-3139395.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Non-kontak berarti tidak ada kopling mekanis langsung antara target dan elemen pengindera; kontak langsung mentransmisikan tegangan mekanis melalui diafragma atau perekat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kriteria kelayakan: rentang ukur penuh minimal 1,25 kali nilai puncak kerja untuk mencegah saturasi dan kelelahan mekanis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk mengukur tekanan maksimum 8 kPa, MPX5010 (0-10 kPa) memenuhi rasio 10/8 = 1,25. Latihan: apakah MPX5010 cocok untuk tekanan kerja 12 kPa? Jawaban: tidak, melampaui rentang 10 kPa; pilih seri rentang lebih tinggi seperti MPX5050.</p>
  <h4>Batas Cakupan</h4><p>MEMS accelerometer tidak dibahas di sini melainkan di Bidang 02 Teknik Mesin, rumpun Sensor dan Aktuator.</p>
  <h4>Keterkaitan</h4><p>Menjadi panduan keputusan sebelum mendalami detail desain tiap keluarga sensor.</p>
  <h4>Kesalahan umum</h4><p>Memakai sensor tekanan udara kering MPX5010 untuk fluida korosif tanpa isolator media.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Fisika Efek Hall dan Perilaku Pembawa Muatan dalam Medan Magnet</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan gaya Lorentz, tegangan Hall, mobilitas pembawa muatan, dan alasan fisik mengapa semikonduktor jauh lebih sensitif daripada logam.</p>
  <details>
  <summary><h3>A. Gaya Lorentz dan pembentukan tegangan Hall</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan hubungan antara arus bias, fluks magnetik tegak lurus, dan tegangan Hall.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan persamaan tegangan Hall V_H dari kesetimbangan gaya listrik dan gaya magnet.</p>
  <h4>Poin bahasan</h4><p>Ketika arus I mengalir melalui pelat semikonduktor setebal t dalam medan magnet tegak lurus B, gaya Lorentz membelokkan pembawa muatan hingga medan listrik transversal E_H menyeimbangkannya. Prinsip ini menjadi inti elemen pengindera di dalam IC linear SS49E. Sumber: Honeywell SS39ET/SS49E/SS59ET (https://prod-edam.honeywell.com/content/dam/honeywell-edam/sps/siot/ja/products/sensors/magnetic-sensors/linear-and-angle-sensor-ics/common/documents/sps-siot-ss39et-ss49e-ss59et-product-sheet-005850-3-en-ciid-50359.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Tegangan Hall V_H = (I * B) / (n * q * t) = R_H * I * B / t, dengan R_H = 1 / (n * q) sebagai koefisien Hall.</p>
  <h4>Rumus &amp; prosedur</h4><p>Arah polaritas tegangan Hall ditentukan oleh tanda muatan dominan (tipe-n negatif, tipe-p positif) dan aturan tangan kanan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pelat silikon tipe-n dengan n = 1e22 m^-3, q = 1,6e-19 C, t = 10 um, I = 1 mA, B = 0,1 T memberi V_H = (1e-3 * 0,1) / (1e22 * 1,6e-19 * 10e-6) = 6,25 mV. Latihan: jika ketebalan t digandakan menjadi 20 um, berapa V_H? Jawaban: 3,125 mV.</p>
  <h4>Batas Cakupan</h4><p>Analisis semikonduktor homogen; efek kuantum Hall tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Mendasari sensitivitas elementer pada IC Hall SS49E di Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan tanda polaritas B (kutub utara vs selatan) sehingga mengira tegangan selalu bertambah positif.</p>
  </details>
  <details>
  <summary><h3>B. Mengapa semikonduktor mengungguli logam untuk sensor Hall</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kerapatan pembawa muatan n antara tembaga dan silikon terdoping.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan perbedaan orde besar tegangan Hall antara konduktor logam dan semikonduktor.</p>
  <h4>Poin bahasan</h4><p>Logam memiliki kerapatan elektron sangat tinggi (sekitar 1e29 m^-3) sehingga tegangan Hall sangat kecil; semikonduktor terdoping memiliki kerapatan pembawa 1e21 hingga 1e23 m^-3 sehingga menghasilkan tegangan ribuan hingga jutaan kali lebih besar. Sumber: Honeywell SS39ET/SS49E/SS59ET (https://prod-edam.honeywell.com/content/dam/honeywell-edam/sps/siot/ja/products/sensors/magnetic-sensors/linear-and-angle-sensor-ics/common/documents/sps-siot-ss39et-ss49e-ss59et-product-sheet-005850-3-en-ciid-50359.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Koefisien Hall R_H berbanding terbalik dengan konsentrasi pembawa muatan n.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rasio sensitivitas: V_H(semi) / V_H(logam) = n_logam / n_semi untuk arus, ketebalan, dan medan yang sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika n_logam = 8,5e28 m^-3 dan n_semi = 8,5e22 m^-3, rasio tegangan Hall adalah 1e6 (satu juta kali lebih besar). Latihan: hitung R_H untuk n = 5e21 m^-3 dan q = 1,6e-19 C. Jawaban: 1,25e-3 m^3/C.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada silikon komersial standar; GaAs dan InSb dibahas sepintas sebagai pembanding.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan kebutuhan penguat on-chip pada IC Hall SS49E.</p>
  <h4>Kesalahan umum</h4><p>Mengira semakin tinggi doping selalu membuat sensor Hall makin sensitif.</p>
  </details>
  <details>
  <summary><h3>C. Geometri pelat Hall, faktor koreksi, dan offset mekanis</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan efek bentuk fisik pelat serta pengaruh tegangan sisa kemasan terhadap offset nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa sensor Hall praktis memiliki tegangan offset pada B = 0 Gauss.</p>
  <h4>Poin bahasan</h4><p>Ketidaksempurnaan litografi dan stres kemasan plastik menimbulkan offset nol (pada SS49E tegangan null 0 Gauss berada di rentang 2,25 V hingga 2,75 V dengan tipikal 2,50 V pada Vs = 5,0 V). Sumber: Honeywell SS39ET/SS49E/SS59ET (https://prod-edam.honeywell.com/content/dam/honeywell-edam/sps/siot/ja/products/sensors/magnetic-sensors/linear-and-angle-sensor-ics/common/documents/sps-siot-ss39et-ss49e-ss59et-product-sheet-005850-3-en-ciid-50359.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor geometri G_H mengoreksi hubungan V_H akibat perbandingan panjang dan lebar pelat serta dimensi kontak.</p>
  <h4>Rumus &amp; prosedur</h4><p>V_H_nyata = G_H * (R_H * I * B / t) + V_offset_geometri + V_offset_piezo.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: SS49E dengan toleransi null ±0,25 V pada S = 1,4 mV/G memiliki ketidakpastian awal setara 0,25 / 0,0014 ≈ 178,6 G sebelum kalibrasi. Latihan: bila kalibrasi nol perangkat lunak menghilangkan 0,18 V offset, berapa error sisa jika drift 0,01 V? Jawaban: 7,1 G.</p>
  <h4>Batas Cakupan</h4><p>Topologi spinning-current dibahas konseptual tanpa penurunan matriks penuh.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan prosedur kalibrasi nol di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan pembacaan tepat 2,500 V pada medan nol tanpa kalibrasi per unit.</p>
  </details>
  <details>
  <summary><h3>D. Sensitivitas magnetik, satuan Gauss dan Tesla, serta arah fluks</h3></summary>
  <p><strong>Catatan:</strong> Menyamakan satuan magnetik dan pengaruh sudut inklinasi medan terhadap sinyal Hall.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengonversi satuan Gauss, mT, dan Tesla serta menghitung komponen fluks efektif tegak lurus.</p>
  <h4>Poin bahasan</h4><p>Datasheet SS49E menyatakan medan magnet dalam Gauss (1 Tesla = 10.000 Gauss, 1 mT = 10 Gauss) dengan rentang minimum ±650 G dan tipikal ±1000 G. Hanya komponen vektor B yang tegak lurus terhadap permukaan pengindera yang menghasilkan sinyal. Sumber: Honeywell SS39ET/SS49E/SS59ET (https://prod-edam.honeywell.com/content/dam/honeywell-edam/sps/siot/ja/products/sensors/magnetic-sensors/linear-and-angle-sensor-ics/common/documents/sps-siot-ss39et-ss49e-ss59et-product-sheet-005850-3-en-ciid-50359.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>B_efektif = B * cos(theta), dengan theta sudut antara vektor B dan vektor normal permukaan pelat Hall.</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversi cepat: B(mT) = B(G) / 10; B(T) = B(G) / 10000.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: magnet menghasilkan B = 50 mT miring 30 derajat dari garis normal; B_efektif = 50 * cos(30) = 43,3 mT = 433 G. Latihan: berapa tegangan keluaran SS49E (S = 1,4 mV/G, V_null = 2,50 V) untuk B_efektif = 433 G? Jawaban: 2,50 + 0,606 = 3,106 V.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas medan magnet bolak-balik frekuensi tinggi di atas respons pita SS49E.</p>
  <h4>Keterkaitan</h4><p>Dasar pemodelan magnet permanen pada aplikasi posisi Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Memasang paket TO-92 SS49E sejajar sumbu fluks padahal seharusnya tegak lurus muka bertanda sensor.</p>
  </details>
  <details>
  <summary><h3>E. Pengaruh suhu terhadap mobilitas dan kerapatan pembawa</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis ketergantungan koefisien Hall dan resistivitas pelat terhadap temperatur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa penguat kompensasi suhu internal sangat penting dalam sensor Hall linear.</p>
  <h4>Poin bahasan</h4><p>Perubahan suhu mengubah mobilitas pembawa dan resistansi pelat; SS49E menambahkan resistor film tipis (thin film resistors) untuk meningkatkan kestabilan suhu dan akurasi pada rentang -40 C hingga 100 C. Sumber: Honeywell SS39ET/SS49E/SS59ET (https://prod-edam.honeywell.com/content/dam/honeywell-edam/sps/siot/ja/products/sensors/magnetic-sensors/linear-and-angle-sensor-ics/common/documents/sps-siot-ss39et-ss49e-ss59et-product-sheet-005850-3-en-ciid-50359.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Koefisien suhu sensitivitas (TCS) menyatakan persentase perubahan S per derajat Celcius.</p>
  <h4>Rumus &amp; prosedur</h4><p>S(T) = S(25 C) * (1 + TCS * (T - 25)).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika S(25 C) = 1,40 mV/G dan TCS = -0,05 persen/C, pada T = 85 C (delta_T = 60 C), S ≈ 1,40 * (1 - 0,03) = 1,358 mV/G. Latihan: hitung galat tegangan pada B = 500 G akibat penurunan S tersebut. Jawaban: 500 * (1,40 - 1,358) mV = 21 mV.</p>
  <h4>Batas Cakupan</h4><p>Rentang suhu dibatasi -40 C hingga 100 C sesuai spesifikasi SS49E.</p>
  <h4>Keterkaitan</h4><p>Mendasari strategi kompensasi perangkat keras dan lunak di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menganggap arus bias tetap otomatis meniadakan semua perubahan sensitivitas terhadap suhu.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Arsitektur dan Karakteristik Listrik Sensor Hall Linear SS49E</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah lembar data resmi seri SS39ET/SS49E/SS59ET termasuk pinout, catu daya, rentang keluaran, linearitas, dan batas rating absolut.</p>
  <details>
  <summary><h3>A. Diagram blok internal dan fungsi pinout SS49E</h3></summary>
  <p><strong>Catatan:</strong> Mengenali struktur internal: elemen Hall, penguat diferensial, dan tahap keluaran current-sourcing.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membaca diagram blok dan menyambungkan ketiga kaki SS49E dengan benar tanpa membalik polaritas.</p>
  <h4>Poin bahasan</h4><p>Seri SS49E memiliki tiga terminal: Pin 1 (Vs / +), Pin 2 (Ground / -), dan Pin 3 (Output). Di dalamnya terdapat elemen Hall, penguat, resistor film tipis, dan tahap keluaran tunggal sumber arus (single current sourcing output). Sumber: Honeywell SS39ET/SS49E/SS59ET (https://prod-edam.honeywell.com/content/dam/honeywell-edam/sps/siot/ja/products/sensors/magnetic-sensors/linear-and-angle-sensor-ics/common/documents/sps-siot-ss39et-ss49e-ss59et-product-sheet-005850-3-en-ciid-50359.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Output current-sourcing mampu memasok arus keluar menuju beban ke ground (minimum 1,0 mA, tipikal 1,5 mA pada Vs lebih dari 3,0 V).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan pemasangan: pastikan kapasitor decoupling 100 nF dipasang dekat pin Vs dan GND.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: beban R_L = 10 kOhm dihubungkan dari Output ke GND pada V_out = 3,5 V menghasilkan arus beban 0,35 mA, aman di bawah 1,0 mA minimum. Latihan: apakah beban 1 kOhm aman pada V_out = 3,5 V? Jawaban: tidak, arus 3,5 mA melampaui batas sourcing 1,0-1,5 mA.</p>
  <h4>Batas Cakupan</h4><p>Berlaku spesifik untuk kemasan standar TO-92 / SOT-23 pada seri SS39ET/SS49E/SS59ET.</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan rangkaian aplikasi praktis di Bab 4 dan Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Memasang resistor pull-up terlalu kecil atau menganggap keluaran SS49E berjenis open-collector.</p>
  </details>
  <details>
  <summary><h3>B. Rentang tegangan catu, arus suplai, dan batas maksimum absolut</h3></summary>
  <p><strong>Catatan:</strong> Membedakan kondisi operasi rekomendasi dari batas kerusakan permanen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang catu daya yang menjaga SS49E tetap di wilayah operasi aman.</p>
  <h4>Poin bahasan</h4><p>Tegangan catu operasi SS49E berada di 2,7 Vdc hingga 6,5 Vdc (varian lama mencantumkan 3,0-6,5 Vdc) dengan arus suplai tipikal 6 mA dan maksimum 10 mA pada 25 C. Batas maksimum absolut catu adalah -0,5 Vdc hingga 8,0 Vdc. Sumber: Honeywell SS39ET/SS49E/SS59ET (https://prod-edam.honeywell.com/content/dam/honeywell-edam/sps/siot/ja/products/sensors/magnetic-sensors/linear-and-angle-sensor-ics/common/documents/sps-siot-ss39et-ss49e-ss59et-product-sheet-005850-3-en-ciid-50359.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Absolute Maximum Ratings adalah batas ekstrem ketahanan tanpa kerusakan permanen, bukan wilayah kerja terjamin akurasinya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Daya disipasi statis pada Vs = 5,0 V, I_s = 6 mA adalah P = 30 mW; pada maksimum 10 mA dan 6,5 V adalah 65 mW.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 4 unit SS49E pada bus 5,0 V membutuhkan arus tipikal 24 mA dan anggaran desain maksimum 40 mA. Latihan: berapa daya total maksimum 4 sensor pada Vs = 5,0 V? Jawaban: 4 * 5,0 * 0,010 = 0,20 W (200 mW).</p>
  <h4>Batas Cakupan</h4><p>Peringatan polaritas terbalik di luar -0,5 V; tambahkan dioda proteksi bila diperlukan.</p>
  <h4>Keterkaitan</h4><p>Digunakan dalam perancangan catu bersama pengkondisi sinyal Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Mencatu SS49E langsung dari rel 9 V atau 12 V tanpa regulator 5 V.</p>
  </details>
  <details>
  <summary><h3>C. Kurva transfer tegangan terhadap fluks magnetik dan saturasi</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis hubungan V_out terhadap B dari -1000 G hingga +1000 G.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memprediksi titik potong saturasi keluaran atas dan bawah pada Vs berbeda.</p>
  <h4>Poin bahasan</h4><p>Pada Vs = 5,0 V, rentang keluaran tipikal adalah 0,95 V hingga 4,05 V (Vs - 0,95 V), dengan rentang minimum 1,05 V hingga 3,95 V. Rentang medan magnet minimum adalah ±650 G dan tipikal ±1000 G. Sumber: Honeywell SS39ET/SS49E/SS59ET (https://prod-edam.honeywell.com/content/dam/honeywell-edam/sps/siot/ja/products/sensors/magnetic-sensors/linear-and-angle-sensor-ics/common/documents/sps-siot-ss39et-ss49e-ss59et-product-sheet-005850-3-en-ciid-50359.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Span keluaran adalah selisih tegangan maksimum dan minimum sebelum tahap keluaran masuk daerah clipping.</p>
  <h4>Rumus &amp; prosedur</h4><p>V_out = V_null + S * B, dibatasi oleh [V_min_span, V_max_span].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada Vs = 5,0 V, V_null = 2,50 V, S = 1,4 mV/G, saturasi tipikal atas (4,05 V) terjadi di sekitar (4,05 - 2,50) / 0,0014 = +1107 G. Latihan: berapa medan saturasi tipikal bawah pada 0,95 V? Jawaban: sekitar -1107 G.</p>
  <h4>Batas Cakupan</h4><p>Jika sensor dicatu 3,3 V, perhatikan bahwa span menyempit drastis menjadi sekitar 0,95 V hingga 2,35 V.</p>
  <h4>Keterkaitan</h4><p>Menentukan jarak celah udara (air gap) magnet di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Memaksa sensor membaca rentang 0-5 V penuh pada catu 5 V tanpa menyadari adanya headroom 0,95-1,05 V.</p>
  </details>
  <details>
  <summary><h3>D. Sensitivitas, toleransi unit-ke-unit, dan sifat ratiometrik</h3></summary>
  <p><strong>Catatan:</strong> Mengkuantifikasi variasi sensitivitas antar sampel produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang prosedur kalibrasi dua titik untuk mengeliminasi variasi sensitivitas.</p>
  <h4>Poin bahasan</h4><p>Pada Vs = 5,0 V dan 25 C, sensitivitas SS49E memiliki nilai minimum 1,0 mV/G, tipikal 1,4 mV/G, dan maksimum 1,75 mV/G. Sumber: Honeywell SS49E/SS59ET (https://www.kondik.cz/user/related_files/datasheet_ss49e.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Ratiometrik terhadap Vs berarti sensitivitas dalam mV/G/V hampir konstan terhadap variasi kecil catu daya.</p>
  <h4>Rumus &amp; prosedur</h4><p>S_terkalibrasi = (V_out2 - V_out1) / (B2 - B1).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sampel A terukur 2,48 V pada 0 G dan 3,23 V pada +500 G, maka S_A = 0,75 V / 500 G = 1,50 mV/G. Latihan: bila sampel A membaca 2,03 V, berapa medan magnet yang terukur? Jawaban: (2,03 - 2,48) / 0,0015 = -300 G.</p>
  <h4>Batas Cakupan</h4><p>Kalibrasi mengasumsikan suhu relatif stabil selama pengambilan titik referensi.</p>
  <h4>Keterkaitan</h4><p>Diterapkan pada perangkat lunak akuisisi data di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menanam angka keras 1,4 mV/G di firmware untuk pengukuran presisi tanpa kalibrasi individual.</p>
  </details>
  <details>
  <summary><h3>E. Linearitas keluaran dan respons frekuensi dinamis</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa simpangan terhadap garis lurus terbaik dan batas frekuensi sinyal magnetik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan apakah SS49E mampu mengikuti medan magnet berdenyut pada kecepatan tertentu.</p>
  <h4>Poin bahasan</h4><p>Linearitas SS49E tipikal bernilai sekitar -0,7 persen dari span, sementara kurva respons frekuensi pada beban 10 kOhm paralel 100 pF menunjukkan rasio V_out terhadap 1 kHz mulai turun saat mendekati puluhan kHz. Sumber: Honeywell SS49E/SS59ET (https://www.kondik.cz/user/related_files/datasheet_ss49e.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Linearitas menyatakan deviasi maksimum kurva transfer dari garis lurus referensi dalam persen span penuh.</p>
  <h4>Rumus &amp; prosedur</h4><p>Batas kesalahan linearitas dalam Volt: delta_V_lin = (%lin / 100) * V_span.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada V_span tipikal 3,10 V (4,05 - 0,95 V), linearitas -0,7 persen memberi deviasi 0,007 * 3,10 = 21,7 mV (sekitar 15,5 G). Latihan: hitung deviasi tegangan jika V_span = 2,90 V. Jawaban: 20,3 mV.</p>
  <h4>Batas Cakupan</h4><p>Untuk pengukuran arus AC frekuensi tinggi ratusan kHz, gunakan sensor Hall pita lebar khusus.</p>
  <h4>Keterkaitan</h4><p>Penting untuk aplikasi pengukuran kecepatan rotasi motor (tachometer) dan PWM magnetik.</p>
  <h4>Kesalahan umum</h4><p>Membebani keluaran dengan kapasitor besar yang memangkas lebar pita jauh di bawah spesifikasi.</p>
  </details>
  <details>
  <summary><h3>F. Stabilitas suhu, drift null, dan keandalan kemasan</h3></summary>
  <p><strong>Catatan:</strong> Meninjau spesifikasi drift suhu dan batas penyimpanan mekanis SS49E.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengestimasi batas deviasi pembacaan ekstrem antara -40 C dan +85 C.</p>
  <h4>Poin bahasan</h4><p>SS49E memiliki suhu operasi -40 C hingga 100 C dan suhu penyimpanan -55 C hingga 165 C. Drift null maksimum tercatat 0,10 persen/C, sedangkan drift sensitivitas berbeda pada suhu di atas dan di bawah 25 C. Sumber: Honeywell SS49E/SS59ET (https://www.kondik.cz/user/related_files/datasheet_ss49e.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Jarak dari permukaan paket ke permukaan aktif elemen Hall adalah sekitar 0,96 mm tipikal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Batas error terburuk gabungan dihitung melalui penjumlahan kuadrat akar (RSS) atau penjumlahan skalar konservatif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada kenaikan suhu 50 C di atas 25 C, pergeseran sensitivitas maksimum -0,15 persen/C memberi deviasi hingga -7,5 persen. Latihan: jika S(25 C) = 1,4 mV/G, berapa batas bawah S pada 75 C? Jawaban: 1,4 * 0,925 = 1,295 mV/G.</p>
  <h4>Batas Cakupan</h4><p>Hindari tekanan mekanis permanen langsung pada badan plastik atau tekukan kaki terlalu dekat badan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi strategi kompensasi termal di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan jarak offset 0,96 mm di dalam plastik saat menghitung air gap magnet yang sangat rapat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Pengondisi Sinyal, Filtering, dan Antarmuka ADC untuk Sensor Hall</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas perancangan rangkaian pendukung SS49E agar sinyal tetap bersih saat terhubung ke mikrokontroler 3,3 V maupun 5 V.</p>
  <details>
  <summary><h3>A. Antarmuka langsung SS49E ke ADC mikrokontroler 5 V</h3></summary>
  <p><strong>Catatan:</strong> Merancang topologi koneksi minimal dengan proteksi derau catu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggambar skema antarmuka lengkap SS49E ke pin ADC 5 V beserta nilai kapasitor decoupling.</p>
  <h4>Poin bahasan</h4><p>SS49E dapat terhubung langsung ke ADC 5 V melalui filter RC seri bernilai moderat (misal 1 kOhm dan 100 nF) untuk membatasi lonjakan arus sekaligus meredam derau frekuensi tinggi tanpa membebani arus sourcing 1,0 mA. Sumber: Honeywell SS39ET/SS49E/SS59ET (https://prod-edam.honeywell.com/content/dam/honeywell-edam/sps/siot/ja/products/sensors/magnetic-sensors/linear-and-angle-sensor-ics/common/documents/sps-siot-ss39et-ss49e-ss59et-product-sheet-005850-3-en-ciid-50359.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Kapasitor penahan (charge bucket) di input ADC membantu menyediakan arus sesaat saat sakelar sampling ADC menutup.</p>
  <h4>Rumus &amp; prosedur</h4><p>Frekuensi potong filter RC: f_c = 1 / (2 * pi * R * C).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: R = 1 kOhm, C = 100 nF memberi f_c = 1 / (2 * pi * 1000 * 1e-7) ≈ 1592 Hz. Latihan: berapa R agar f_c ≈ 159 Hz dengan C = 100 nF? Jawaban: 10 kOhm.</p>
  <h4>Batas Cakupan</h4><p>Pastikan impedansi sumber total tidak melampaui batas maksimum input ADC mikrokontroler.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan karakteristik pinout Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan kabel panjang tanpa resistor seri atau decoupling sehingga pembacaan berfluktuasi.</p>
  </details>
  <details>
  <summary><h3>B. Penggeseran level untuk mikrokontroler 3,3 V</h3></summary>
  <p><strong>Catatan:</strong> Menangani kompatibilitas saat sensor dicatu 5 V tetapi ADC hanya bertoleransi 3,3 V.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang pembagi tegangan aman atau memilih operasi SS49E langsung pada 3,3 V.</p>
  <h4>Poin bahasan</h4><p>Meskipun SS49E beroperasi dari 2,7 V hingga 6,5 V, mencatu 5 V memberi span keluaran lebih lebar (0,95-4,05 V). Bila dihubungkan ke ADC 3,3 V, diperlukan pembagi tegangan presisi agar tegangan maksimum tetap aman. Sumber: Honeywell SS39ET/SS49E/SS59ET (https://prod-edam.honeywell.com/content/dam/honeywell-edam/sps/siot/ja/products/sensors/magnetic-sensors/linear-and-angle-sensor-ics/common/documents/sps-siot-ss39et-ss49e-ss59et-product-sheet-005850-3-en-ciid-50359.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor atenuasi pembagi tegangan: k = R2 / (R1 + R2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih R1 + R2 cukup besar (misal 20 kOhm hingga 50 kOhm) agar arus beban jauh di bawah 1,0 mA.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: R1 = 10 kOhm, R2 = 18 kOhm memberi k = 18 / 28 = 0,643; tegangan 4,05 V turun menjadi 2,60 V (aman untuk 3,3 V). Latihan: hitung tegangan V_adc saat V_out = 2,50 V dengan pembagi tersebut. Jawaban: 1,61 V.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengorbankan sifat ratiometrik jika V_ref ADC berbeda dengan catu sensor; catat efek toleransi.</p>
  <h4>Keterkaitan</h4><p>Terkait kalibrasi skala perangkat lunak Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Memakai resistor pembagi 1 kOhm yang menarik arus terlalu besar dari tahap current-sourcing SS49E.</p>
  </details>
  <details>
  <summary><h3>C. Tapis lolos rendah pasif dan anti-aliasing</h3></summary>
  <p><strong>Catatan:</strong> Mencegah pelipatan spektrum derau tinggi ke pita frekuensi ukur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung frekuensi potong filter anti-aliasing berdasarkan laju sampling f_s.</p>
  <h4>Poin bahasan</h4><p>Menurut kriteria Nyquist, frekuensi sinyal dan derau signifikan harus ditekan di bawah f_s / 2 sebelum pencuplikan ADC. RC tunggal memberikan pelemahan -20 dB per dekade di atas f_c. Sumber: Honeywell SS39ET/SS49E/SS59ET (https://prod-edam.honeywell.com/content/dam/honeywell-edam/sps/siot/ja/products/sensors/magnetic-sensors/linear-and-angle-sensor-ics/common/documents/sps-siot-ss39et-ss49e-ss59et-product-sheet-005850-3-en-ciid-50359.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Aliasing terjadi ketika komponen frekuensi di atas setengah laju sampling muncul sebagai sinyal palsu berfrekuensi rendah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk pelemahan minimal 20 dB di f_s / 2, tetapkan f_c paling tinggi sekitar f_s / 20.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk laju sampling f_s = 1 kHz (Nyquist 500 Hz), target f_c = 50 Hz; dengan C = 1 uF, R ≈ 1 / (2 * pi * 50 * 1e-6) ≈ 3,18 kOhm (pakai 3,3 kOhm). Latihan: berapa f_c aktual dengan R = 3,3 kOhm dan C = 1 uF? Jawaban: 48,2 Hz.</p>
  <h4>Batas Cakupan</h4><p>Untuk aplikasi yang memerlukan tepi potong curam, gunakan tapis aktif Sallen-Key orde dua.</p>
  <h4>Keterkaitan</h4><p>Terhubung dengan akuisisi data sistem tertanam di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menetapkan f_c lebih tinggi dari f_s sehingga derau switching motor terlipat ke sinyal posisi.</p>
  </details>
  <details>
  <summary><h3>D. Penguatan diferensial dan pengurangan offset untuk sinyal medan kecil</h3></summary>
  <p><strong>Catatan:</strong> Memperbesar ayunan tegangan ketika perubahan medan magnet sangat kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memakai op-amp diferensial atau penguat instrumentasi untuk mengangkat sinyal lemah di sekitar 2,50 V.</p>
  <h4>Poin bahasan</h4><p>Jika variasi medan magnet hanya ±20 G, keluaran SS49E hanya berubah ±28 mV di sekitar 2,50 V. Penguatan INA128 sebesar 10 atau 50 kali mengangkat variasi kecil ini agar memanfaatkan rentang dinamis ADC dengan baik. Sumber: Texas Instruments INA128 (https://www.ti.com/lit/ds/symlink/ina128.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Common-mode rejection ratio (CMRR) tinggi memastikan tegangan bias 2,50 V dapat dikurangkan secara bersih.</p>
  <h4>Rumus &amp; prosedur</h4><p>V_out_amp = G * (V_sensor - V_ref_offset) + V_ref_keluaran; pada INA128, G = 1 + 50 kOhm / R_G.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: target G = 21 pada INA128 memerlukan R_G = 50 kOhm / 20 = 2,5 kOhm; sinyal ±28 mV menjadi ±588 mV. Latihan: berapa R_G untuk G = 51? Jawaban: 1 kOhm.</p>
  <h4>Batas Cakupan</h4><p>Pastikan offset V_null sensor tidak menggeser sinyal hingga menjenuhkan keluaran penguat gain tinggi.</p>
  <h4>Keterkaitan</h4><p>Jembatan konsep menuju penggunaan INA128 untuk strain gauge di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Memasang gain 100 kali tanpa mengurangi offset 2,50 V terlebih dahulu sehingga penguat langsung saturasi.</p>
  </details>
  <details>
  <summary><h3>E. Tata letak PCB, grounding, dan perisai interferensi elektromagnetik</h3></summary>
  <p><strong>Catatan:</strong> Mengurangi kopling derau dari jalur motor dan switching ke sinyal Hall.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun tata letak PCB dan jalur kabel sensor Hall yang tahan interferensi.</p>
  <h4>Poin bahasan</h4><p>Karena sensor Hall sensitif terhadap medan magnet dan garis sinyal analognya berimpedansi sedang, jauhkan sensor dari induktor daya, rel arus tinggi, serta gunakan pasangan kabel terpilin (twisted pair) untuk sambungan jarak menengah. Sumber: Honeywell SS39ET/SS49E/SS59ET (https://prod-edam.honeywell.com/content/dam/honeywell-edam/sps/siot/ja/products/sensors/magnetic-sensors/linear-and-angle-sensor-ics/common/documents/sps-siot-ss39et-ss49e-ss59et-product-sheet-005850-3-en-ciid-50359.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Ground star atau bidang ground analog terpisah mencegah arus balik motor menggeser potensial referensi sensor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan medan magnet kawat lurus: B = (mu_0 * I) / (2 * pi * r).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kabel membawa arus motor I = 20 A berjarak r = 1 cm dari SS49E menghasilkan medan B = (4*pi*1e-7 * 20) / (2*pi*0,01) = 4e-4 T = 4 Gauss. Latihan: berapa medan jika jarak diperbesar menjadi 4 cm? Jawaban: 1 Gauss.</p>
  <h4>Batas Cakupan</h4><p>Gunakan perisai feromagnetik tipis hanya jika tidak mengganggu fluks target pengukuran.</p>
  <h4>Keterkaitan</h4><p>Relevan untuk penerapan pada motor dan aktuator di Bab 5 dan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Meletakkan jalur arus DC tinggi tepat di bawah atau sejajar dengan bodi SS49E pada PCB.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Pemodelan Medan Magnet dan Aplikasi Position Sensing Berbasis Hall</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghubungkan geometri magnet permanen, celah udara, dan pemetaan posisi linear maupun sudut menggunakan sensor Hall.</p>
  <details>
  <summary><h3>A. Fluks magnet permanen di sumbu aksial dan pengaruh air gap</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan penurunan tajam kekuatan medan magnet terhadap jarak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memprediksi perubahan Gauss terhadap jarak permukaan magnet ke elemen Hall.</p>
  <h4>Poin bahasan</h4><p>Kekuatan medan magnet permanen turun sangat cepat terhadap jarak (mendekati hukum pangkat tiga pada medan jauh), sehingga perubahan kecil celah udara menyebabkan variasi sinyal besar pada SS49E. Sumber: Honeywell SS39ET/SS49E/SS59ET (https://prod-edam.honeywell.com/content/dam/honeywell-edam/sps/siot/ja/products/sensors/magnetic-sensors/linear-and-angle-sensor-ics/common/documents/sps-siot-ss39et-ss49e-ss59et-product-sheet-005850-3-en-ciid-50359.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Air gap (celah udara) adalah jarak antara permukaan magnet aktif dan elemen pengindera di dalam paket IC (0,96 mm di bawah permukaan plastik SS49E).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk magnet silinder jari-jari R, tebal L, induksi remanensi B_r pada sumbu z: B(z) = (B_r / 2) * [ (L+z)/sqrt(R^2+(L+z)^2) - z/sqrt(R^2+z^2) ].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika pada z = 2 mm terukur 600 G dan pada z = 4 mm turun menjadi 280 G, selisih 2 mm menghasilkan perubahan tegangan (600 - 280) * 1,4 mV = 448 mV. Latihan: berapa sensitivitas posisi rata-rata dalam mV/mm? Jawaban: 224 mV/mm.</p>
  <h4>Batas Cakupan</h4><p>Hanya memodelkan medan magnet statis atau kuasi-statis dari magnet permanen neodymium atau ferit.</p>
  <h4>Keterkaitan</h4><p>Dasar mekanik bagi aplikasi position sensing di subbab berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Menganggap hubungan antara jarak z dan tegangan V_out bersifat linear tanpa tabel kalibrasi.</p>
  </details>
  <details>
  <summary><h3>B. Topologi head-on vs slide-by untuk deteksi posisi linear</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan dua orientasi mekanis utama pergerakan magnet terhadap sensor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih konfigurasi head-on atau slide-by sesuai rentang langkah gerak.</p>
  <h4>Poin bahasan</h4><p>Konfigurasi head-on menggerakkan magnet mendekat-menjauh tegak lurus muka sensor (sinyal monotonik tetapi sangat non-linear); konfigurasi slide-by menggeser magnet sejajar muka sensor melintasi kutub utara ke selatan sehingga menghasilkan daerah linear lebar di sekitar titik nol. Sumber: Honeywell SS39ET/SS49E/SS59ET (https://prod-edam.honeywell.com/content/dam/honeywell-edam/sps/siot/ja/products/sensors/magnetic-sensors/linear-and-angle-sensor-ics/common/documents/sps-siot-ss39et-ss49e-ss59et-product-sheet-005850-3-en-ciid-50359.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Titik nol silang (zero-crossing) pada konfigurasi slide-by terjadi ketika bagian tengah magnet berada tepat di atas elemen Hall.</p>
  <h4>Rumus &amp; prosedur</h4><p>Linearitas terbaik slide-by biasanya berada pada rentang gerak ±30 hingga ±50 persen panjang magnet.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mode slide-by menghasilkan +500 G di x = -5 mm, 0 G di x = 0 mm, dan -500 G di x = +5 mm; tegangan SS49E (S = 1,4 mV/G) berubah linear dari 3,20 V ke 1,80 V. Latihan: berapa sensitivitas posisi dalam mV/mm? Jawaban: 140 mV/mm.</p>
  <h4>Batas Cakupan</h4><p>Pastikan jarak celah udara dijaga konstan selama gerakan slide-by agar kurva tidak bergeser.</p>
  <h4>Keterkaitan</h4><p>Terkait teknik linearisasi di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan pergeseran celah terlalu dekat sehingga SS49E jenuh pada ujung-ujung langkah.</p>
  </details>
  <details>
  <summary><h3>C. Pengukuran posisi sudut (rotary) dengan magnet diametral</h3></summary>
  <p><strong>Catatan:</strong> Mengubah sudut rotasi poros menjadi perubahan fluks sinusoidal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang sensor sudut menggunakan satu atau dua sensor SS49E berfase 90 derajat.</p>
  <h4>Poin bahasan</h4><p>Poros yang dilengkapi magnet silinder bermagnetisasi diametral menghasilkan fluks B = B_0 * cos(theta) pada sensor SS49E; dengan sepasang sensor orthogonal (sin dan cos), sudut 360 derajat penuh dapat dihitung lewat fungsi atan2. Sumber: Honeywell SS39ET/SS49E/SS59ET (https://prod-edam.honeywell.com/content/dam/honeywell-edam/sps/siot/ja/products/sensors/magnetic-sensors/linear-and-angle-sensor-ics/common/documents/sps-siot-ss39et-ss49e-ss59et-product-sheet-005850-3-en-ciid-50359.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Magnetisasi diametral menempatkan kutub utara dan selatan pada sisi berseberangan diameter silinder.</p>
  <h4>Rumus &amp; prosedur</h4><p>theta = atan2(V_y - V_null_y, V_x - V_null_x).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: setelah pengurangan null, V_x = +0,40 V dan V_y = +0,40 V menghasilkan sudut atan2(0,40, 0,40) = 45 derajat. Latihan: bila V_x = 0 V dan V_y = -0,50 V, berapa sudutnya? Jawaban: -90 derajat (atau 270 derajat).</p>
  <h4>Batas Cakupan</h4><p>Satu sensor Hall tunggal hanya dapat membedakan sudut secara unik pada rentang 180 derajat.</p>
  <h4>Keterkaitan</h4><p>Melengkapi aplikasi sistem kendali servo dan katup throttle.</p>
  <h4>Kesalahan umum</h4><p>Memakai magnet aksial biasa untuk deteksi sudut poros sehingga fluks tidak berubah saat poros berputar.</p>
  </details>
  <details>
  <summary><h3>D. Deteksi posisi tanpa kontak dengan susunan larik (array) sensor Hall</h3></summary>
  <p><strong>Catatan:</strong> Memperluas jangkauan ukur langkah panjang dengan beberapa SS49E berjajar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung jarak antar sensor (pitch) agar tidak ada zona buta di antara dua sensor.</p>
  <h4>Poin bahasan</h4><p>Penggunaan beberapa SS49E dengan spasi teratur memungkinkan pelacakan posisi magnet sejauh puluhan milimeter sambil mempertahankan resolusi tinggi melalui interpolasi antar dua sensor terdekat. Sumber: Honeywell SS39ET/SS49E/SS59ET (https://prod-edam.honeywell.com/content/dam/honeywell-edam/sps/siot/ja/products/sensors/magnetic-sensors/linear-and-angle-sensor-ics/common/documents/sps-siot-ss39et-ss49e-ss59et-product-sheet-005850-3-en-ciid-50359.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Interpolasi linear berbobot menentukan posisi halus di antara dua sensor tetangga yang mendeteksi medan aktif.</p>
  <h4>Rumus &amp; prosedur</h4><p>x = (sum(x_i * w_i)) / (sum(w_i)), dengan w_i adalah besarnya |V_i - V_null_i|.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sensor A di x = 0 mm membaca selisih 0,60 V dan sensor B di x = 10 mm membaca selisih 0,20 V; posisi perkiraan x = (0*0,6 + 10*0,2) / 0,8 = 2,5 mm. Latihan: jika keduanya sama-sama membaca 0,40 V, di mana posisinya? Jawaban: 5,0 mm.</p>
  <h4>Batas Cakupan</h4><p>Memerlukan konsistensi sensitivitas dan kalibrasi null pada setiap sensor dalam larik.</p>
  <h4>Keterkaitan</h4><p>Menerapkan kalibrasi multi-sensor Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan offset individual tiap SS49E sehingga kurva posisi tampak bergelombang saat berpindah sensor.</p>
  </details>
  <details>
  <summary><h3>E. Pengukuran gaya tidak langsung melalui pegas dan Hall effect</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan elemen elastis pegas dengan sensor posisi Hall.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengubah besaran gaya F menjadi perpindahan x lalu menjadi tegangan V_out.</p>
  <h4>Poin bahasan</h4><p>Sensor Hall dapat berfungsi sebagai pengukur gaya non-kontak ketika magnet ditempatkan pada lengan berpegas dengan konstanta kekakuan k (F = k * x). Pendekatan ini bebas gesekan kontak listrik. Sumber: Honeywell SS39ET/SS49E/SS59ET (https://prod-edam.honeywell.com/content/dam/honeywell-edam/sps/siot/ja/products/sensors/magnetic-sensors/linear-and-angle-sensor-ics/common/documents/sps-siot-ss39et-ss49e-ss59et-product-sheet-005850-3-en-ciid-50359.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Konstanta pegas k (N/mm) menghubungkan gaya mekanis dengan simpangan linier.</p>
  <h4>Rumus &amp; prosedur</h4><p>F = k * delta_x; sensitivitas sistem = S_hall * S_posisi / k (V/N).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pegas k = 2 N/mm terpasang dengan geometri slide-by 140 mV/mm menghasilkan sensitivitas gaya 70 mV/N; gaya 10 N memberi perubahan 0,70 V. Latihan: berapa simpangan pegas pada gaya 10 N? Jawaban: 5 mm.</p>
  <h4>Batas Cakupan</h4><p>Histeresis mekanis pegas dan peredaman getaran memengaruhi akurasi akhir.</p>
  <h4>Keterkaitan</h4><p>Menjadi pembanding konseptual terhadap strain gauge piezoresistif di Bab 8-14.</p>
  <h4>Kesalahan umum</h4><p>Menekan pegas melebihi batas elastis sehingga titik nol bergeser permanen.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Kalibrasi, Linearisasi, dan Kompensasi Suhu Sensor Hall</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas metode praktis mengubah pembacaan tegangan mentah SS49E menjadi besaran fisis akurat sepanjang umur operasional.</p>
  <details>
  <summary><h3>A. Kalibrasi nol (null) dan kalibrasi rentang dua titik</h3></summary>
  <p><strong>Catatan:</strong> Menghilangkan error offset dan toleransi sensitivitas unit-ke-unit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengeksekusi prosedur kalibrasi dua titik menggunakan medan nol dan medan referensi diketahui.</p>
  <h4>Poin bahasan</h4><p>Mengingat toleransi null SS49E berkisar 2,25-2,75 V dan sensitivitas 1,0-1,75 mV/G, kalibrasi per unit wajib dilakukan untuk aplikasi pengukuran kuantitatif. Sumber: Honeywell SS49E/SS59ET (https://www.kondik.cz/user/related_files/datasheet_ss49e.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Null calibration mengukur V_0 pada B = 0 G (di ruang terlindung medan); span calibration mengukur V_ref pada B_ref diketahui.</p>
  <h4>Rumus &amp; prosedur</h4><p>B_terukur = (V_out - V_0) * (B_ref / (V_ref - V_0)).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: terukur V_0 = 2,54 V dan V_ref = 3,29 V pada B_ref = +500 G; sensitivitas aktual = 0,75/500 = 1,50 mV/G. Latihan: hitung B jika V_out = 2,09 V. Jawaban: (2,09 - 2,54) / 0,0015 = -300 G.</p>
  <h4>Batas Cakupan</h4><p>Medan magnet Bumi (~0,3-0,6 G) dapat diabaikan untuk rentang ratusan Gauss namun tidak untuk deteksi mikro-Tesla.</p>
  <h4>Keterkaitan</h4><p>Digunakan sebelum penerapan linearisasi kurva posisi Bab 6B.</p>
  <h4>Kesalahan umum</h4><p>Melakukan kalibrasi nol di dekat transformator atau obeng bermagnet.</p>
  </details>
  <details>
  <summary><h3>B. Tabel pencarian (LUT) dan interpolasi piecewise linear</h3></summary>
  <p><strong>Catatan:</strong> Mengoreksi hubungan non-linear antara jarak magnet dan keluaran Hall.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun LUT ringkas di memori mikrokontroler untuk linearisasi kurva head-on.</p>
  <h4>Poin bahasan</h4><p>Untuk lintasan gerak yang non-linear, membagi rentang ke dalam beberapa segmen linear dengan titik referensi terukur menghasilkan galat jauh lebih kecil dibanding rumus garis lurus tunggal. Sumber: Honeywell SS39ET/SS49E/SS59ET (https://prod-edam.honeywell.com/content/dam/honeywell-edam/sps/siot/ja/products/sensors/magnetic-sensors/linear-and-angle-sensor-ics/common/documents/sps-siot-ss39et-ss49e-ss59et-product-sheet-005850-3-en-ciid-50359.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Interpolasi linear segmen menghitung nilai di antara dua titik kalibrasi (V_i, x_i) dan (V_i+1, x_i+1).</p>
  <h4>Rumus &amp; prosedur</h4><p>x = x_i + ((V - V_i) / (V_i+1 - V_i)) * (x_i+1 - x_i).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: segmen (2,80 V, 4,0 mm) hingga (3,20 V, 2,0 mm); pada V = 3,00 V diperoleh x = 4,0 + (0,20 / 0,40) * (-2,0) = 3,0 mm. Latihan: hitung x pada V = 2,90 V. Jawaban: 3,5 mm.</p>
  <h4>Batas Cakupan</h4><p>Kerapatan titik LUT disesuaikan di daerah dengan kelengkungan terbesar (dekat permukaan magnet).</p>
  <h4>Keterkaitan</h4><p>Melengkapi konfigurasi mekanik head-on Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Melakukan ekstrapolasi di luar ujung LUT tanpa batas klem (clamping).</p>
  </details>
  <details>
  <summary><h3>C. Kompensasi suhu berbasis pengukuran temperatur lokal</h3></summary>
  <p><strong>Catatan:</strong> Mengoreksi pergeseran V_null dan sensitivitas akibat perubahan temperatur lingkungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membangun persamaan koreksi suhu orde satu dari data uji dua temperatur.</p>
  <h4>Poin bahasan</h4><p>Datasheet SS49E menunjukkan pergeseran null dan sensitivitas terhadap suhu di rentang -40 C hingga 100 C; menambahkan sensor suhu lokal memungkinkan koreksi perangkat lunak otomatis. Sumber: Honeywell SS49E/SS59ET (https://www.kondik.cz/user/related_files/datasheet_ss49e.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Koreksi kompensasi mengembalikan tegangan terukur pada suhu T ke nilai ekuivalen suhu referensi T_0 (25 C).</p>
  <h4>Rumus &amp; prosedur</h4><p>V_koreksi = (V_ukur - (V_0 + k_null * (T - T_0))) / (1 + k_s * (T - T_0)).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika k_null = +0,001 V/C, k_s = -0,0005 /C, T = 65 C (delta_T = 40 C), V_0 = 2,50 V, dan V_ukur = 3,24 V, maka V_koreksi = (3,24 - 2,54) / 0,98 ≈ 0,714 V di atas null. Latihan: bila S(25 C) = 1,4 mV/G, berapa medan terkoreksi? Jawaban: 510 G.</p>
  <h4>Batas Cakupan</h4><p>Sensor suhu harus berada dalam kopling termal yang baik dengan paket SS49E.</p>
  <h4>Keterkaitan</h4><p>Menerapkan konsep drift termal Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Mengkompensasi suhu PCB ketika sensor dipasang pada lokasi jauh di dekat motor panas.</p>
  </details>
  <details>
  <summary><h3>D. Penyaringan digital rata-rata bergerak dan penolakan derau</h3></summary>
  <p><strong>Catatan:</strong> Menghaluskan fluktuasi sampel ADC tanpa menambah komponen perangkat keras.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan jumlah sampel rata-rata (N) yang menyeimbangkan kehalusan sinyal dan latensi.</p>
  <h4>Poin bahasan</h4><p>Oversampling sebesar N sampel menurunkan variansi derau putih acak sebesar faktor N (simpangan baku turun sebesar sqrt(N)). Sumber: Honeywell SS39ET/SS49E/SS59ET (https://prod-edam.honeywell.com/content/dam/honeywell-edam/sps/siot/ja/products/sensors/magnetic-sensors/linear-and-angle-sensor-ics/common/documents/sps-siot-ss39et-ss49e-ss59et-product-sheet-005850-3-en-ciid-50359.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Moving average filter orde N menghitung rata-rata aritmetika N pembacaan terakhir.</p>
  <h4>Rumus &amp; prosedur</h4><p>sigma_baru = sigma_awal / sqrt(N); waktu tunda grup ≈ (N - 1) / (2 * f_s).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: derau rms awal 14 mV dirata-rata dengan N = 16 sampel menghasilkan derau baru 14 / 4 = 3,5 mV rms (setara 2,5 G). Latihan: berapa N agar derau turun 8 kali lipat? Jawaban: 64 sampel.</p>
  <h4>Batas Cakupan</h4><p>Tidak efektif menghilangkan bias DC atau derau frekuensi rendah yang berulang sinkron.</p>
  <h4>Keterkaitan</h4><p>Berguna baik untuk SS49E maupun sinyal tekanan MPX5010.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan N terlalu besar pada kendali motor real-time sehingga sistem kehilangan margin fasa.</p>
  </details>
  <details>
  <summary><h3>E. Verifikasi ulang dan deteksi anomali sensor di lapangan</h3></summary>
  <p><strong>Catatan:</strong> Merancang diagnostik mandiri untuk mendeteksi kabel putus atau magnet lepas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menetapkan ambang jendela diagnostik aman untuk mendeteksi kegagalan perangkat keras.</p>
  <h4>Poin bahasan</h4><p>Karena keluaran valid SS49E pada Vs = 5,0 V berada dalam kisaran 0,95 V hingga 4,05 V (dan batas absolut 0,5-4,5 V dengan margin), nilai dekat 0 V atau 5 V menandakan gangguan kabel atau catu. Sumber: Honeywell SS39ET/SS49E/SS59ET (https://prod-edam.honeywell.com/content/dam/honeywell-edam/sps/siot/ja/products/sensors/magnetic-sensors/linear-and-angle-sensor-ics/common/documents/sps-siot-ss39et-ss49e-ss59et-product-sheet-005850-3-en-ciid-50359.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Diagnostik out-of-range memeriksa apakah pembacaan melampaui ambang bawah dan atas secara persisten.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kode kesalahan diaktifkan jika V_out kurang dari 0,4 V atau V_out lebih dari 4,6 V selama lebih dari T_debounce.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kabel Output terputus ditarik pull-down 100 kOhm menuju 0 V; sistem segera mendeteksi di bawah 0,4 V dan menghentikan aktuator. Latihan: mengapa resistor pull-down lemah penting untuk diagnostik? Jawaban: agar pin ADC tidak mengambang (floating) saat kabel putus.</p>
  <h4>Batas Cakupan</h4><p>Berlaku sebagai pengaman logika dasar; bukan sertifikasi keselamatan fungsional penuh.</p>
  <h4>Keterkaitan</h4><p>Digunakan pada studi kasus sistem terpadu Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan pin ADC tanpa resistor pull-down/pull-up diagnostik sehingga kabel putus terbaca normal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Pengujian dan Karakterisasi Eksperimental Sensor Hall</h2></summary>
<p><strong>Catatan:</strong> Bab ini memandu protokol pengujian laboratorium untuk memvalidasi performa sensor Hall sebelum integrasi produksi.</p>
  <details>
  <summary><h3>A. Membangun sumber medan magnet uji menggunakan kumparan Helmholtz</h3></summary>
  <p><strong>Catatan:</strong> Menghasilkan medan magnet homogen terkalibrasi tanpa magnet permanen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung besar medan magnet di pusat kumparan Helmholtz berdasarkan arus DC dan jumlah lilitan.</p>
  <h4>Poin bahasan</h4><p>Kumparan Helmholtz terdiri atas dua kumparan identik sejajar berjarak sama dengan jari-jarinya sehingga menghasilkan medan magnet seragam di pusat untuk menguji sensitivitas SS49E. Sumber: Honeywell SS39ET/SS49E/SS59ET (https://prod-edam.honeywell.com/content/dam/honeywell-edam/sps/siot/ja/products/sensors/magnetic-sensors/linear-and-angle-sensor-ics/common/documents/sps-siot-ss39et-ss49e-ss59et-product-sheet-005850-3-en-ciid-50359.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Induksi magnet di pusat: B = (4/5)^(3/2) * mu_0 * N * I / R ≈ 0,89918 * mu_0 * N * I / R.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dalam satuan praktis dengan mu_0 = 4*pi*1e-7 H/m, 1 T = 10.000 G.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: N = 100 lilitan, R = 0,10 m, I = 1,0 A memberi B ≈ 0,89918 * 1,2566e-6 * 100 * 1,0 / 0,10 ≈ 1,13e-3 T = 11,3 G. Latihan: berapa arus I untuk menghasilkan 100 G? Jawaban: sekitar 8,85 A (atau naikkan N).</p>
  <h4>Batas Cakupan</h4><p>Perhatikan kenaikan suhu kawat tembaga dan pergeseran resistansi saat arus besar.</p>
  <h4>Keterkaitan</h4><p>Mendukung verifikasi kurva transfer Bab 3 dan kalibrasi Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan sensor jauh dari pusat kumparan sehingga medan tidak seragam.</p>
  </details>
  <details>
  <summary><h3>B. Protokol uji null, span, dan histeresis magnetik</h3></summary>
  <p><strong>Catatan:</strong> Mengukur simpangan jalur naik dan jalur turun terhadap medan uji.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merencanakan siklus sapuan medan 0 -&gt; +B_max -&gt; 0 -&gt; -B_max -&gt; 0 untuk mengevaluasi histeresis.</p>
  <h4>Poin bahasan</h4><p>Sapuan bolak-balik mengungkap apakah ada histeresis residu dari lingkungan feromagnetik di sekitar sensor maupun non-linearitas tahap penguat SS49E. Sumber: Honeywell SS49E/SS59ET (https://www.kondik.cz/user/related_files/datasheet_ss49e.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Histeresis adalah selisih maksimum antara pembacaan pada nilai medan yang sama saat sapuan naik dan turun.</p>
  <h4>Rumus &amp; prosedur</h4><p>Persen histeresis = (max(|V_naik - V_turun|) / V_span) * 100.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika selisih maksimum pada B = 200 G adalah 6 mV dengan V_span = 3,0 V, histeresis adalah 0,2 persen. Latihan: berapa selisih setara dalam Gauss untuk S = 1,4 mV/G? Jawaban: 4,3 G.</p>
  <h4>Batas Cakupan</h4><p>Jauhkan baut baja dan klem logam feromagnetik dari meja uji agar tidak memicu histeresis palsu.</p>
  <h4>Keterkaitan</h4><p>Menyediakan data validasi untuk spesifikasi produksi.</p>
  <h4>Kesalahan umum</h4><p>Menguji satu arah sapuan saja sehingga efek histeresis tidak pernah terdeteksi.</p>
  </details>
  <details>
  <summary><h3>C. Uji respons transien dan lebar pita dengan medan pulsa</h3></summary>
  <p><strong>Catatan:</strong> Mengukur waktu naik dan frekuensi potong -3 dB sistem Hall beserta filternya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengamati waktu tunda sinyal keluaran saat kumparan uji diberi pulsa step arus.</p>
  <h4>Poin bahasan</h4><p>Pengujian dinamis memastikan seluruh rantai (SS49E ditambah filter RC eksternal) cukup cepat mengikuti perubahan medan pada aplikasi kecepatan tinggi. Sumber: Honeywell SS39ET/SS49E/SS59ET (https://prod-edam.honeywell.com/content/dam/honeywell-edam/sps/siot/ja/products/sensors/magnetic-sensors/linear-and-angle-sensor-ics/common/documents/sps-siot-ss39et-ss49e-ss59et-product-sheet-005850-3-en-ciid-50359.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Waktu naik (rise time) t_r adalah selang waktu dari 10 persen ke 90 persen nilai akhir.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hubungan perkiraan pita orde satu: f_(-3dB) ≈ 0,35 / t_r.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: t_r terukur 350 us memberi perkiraan lebar pita f_(-3dB) ≈ 0,35 / 350e-6 = 1000 Hz. Latihan: berapa t_r yang diharapkan untuk f_(-3dB) = 5 kHz? Jawaban: 70 us.</p>
  <h4>Batas Cakupan</h4><p>Induktansi kumparan penguji dapat membatasi kecepatan arus pulsa; pantau arus kumparan sebagai referensi.</p>
  <h4>Keterkaitan</h4><p>Memvalidasi desain tapis anti-aliasing Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menganggap seluruh keterlambatan berasal dari IC padahal disebabkan konstanta waktu L/R kumparan uji.</p>
  </details>
  <details>
  <summary><h3>D. Verifikasi sifat ratiometrik terhadap variasi tegangan catu</h3></summary>
  <p><strong>Catatan:</strong> Menguji kestabilan rasio V_out / Vs ketika catu berubah dari 4,5 V hingga 5,5 V.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memastikan bahwa kesalahan relatif akibat drift regulator daya tetap minimal.</p>
  <h4>Poin bahasan</h4><p>Karena SS49E beroperasi dari 2,7 V hingga 6,5 V, memverifikasi rasio (V_out - V_null)/Vs pada beberapa titik catu membuktikan akurasi mode ratiometrik. Sumber: Honeywell SS39ET/SS49E/SS59ET (https://prod-edam.honeywell.com/content/dam/honeywell-edam/sps/siot/ja/products/sensors/magnetic-sensors/linear-and-angle-sensor-ics/common/documents/sps-siot-ss39et-ss49e-ss59et-product-sheet-005850-3-en-ciid-50359.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Deviasi ratiometrik adalah selisih rasio V_out/Vs dibandingkan nilai nominal pada 5,0 V.</p>
  <h4>Rumus &amp; prosedur</h4><p>Galat ratiometrik (%) = ((Rasio_uji - Rasio_5V) / Rasio_5V) * 100.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada B = +500 G, Vs = 5,0 V memberi V_out/Vs = 3,20/5,0 = 0,640; pada Vs = 4,5 V diperoleh 2,87/4,5 = 0,638; galat = -0,31 persen. Latihan: jika pada Vs = 5,5 V diperoleh 3,52 V, berapa rasionya? Jawaban: 0,640 (galat 0 persen).</p>
  <h4>Batas Cakupan</h4><p>Pastikan catu berubah lambat saat pengambilan data agar kapasitor decoupling tidak menyebabkan transien.</p>
  <h4>Keterkaitan</h4><p>Menjamin kompatibilitas dengan catu baterai atau USB yang berfluktuasi.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan tegangan V_out mentah alih-alih rasio V_out/Vs saat memverifikasi sensor ratiometrik.</p>
  </details>
  <details>
  <summary><h3>E. Daftar periksa dokumentasi uji lot produksi</h3></summary>
  <p><strong>Catatan:</strong> Membakukan lembar catatan uji untuk menjamin ketertelusuran kualitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun tabel pencatatan parameter uji lulus/gagal (pass/fail) untuk setiap batch sensor.</p>
  <h4>Poin bahasan</h4><p>Lembar uji harus mencatat nomor lot, suhu ruang, tegangan catu aktual, V_null (2,25-2,75 V), sensitivitas (1,0-1,75 mV/G), serta status verifikasi beban. Sumber: Honeywell SS49E/SS59ET (https://www.kondik.cz/user/related_files/datasheet_ss49e.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Batas terima (acceptance limits) diperketat sedikit dari batas datasheet guna memperhitungkan ketidakpastian alat ukur.</p>
  <h4>Rumus &amp; prosedur</h4><p>Margin guardband: LSL_uji = LSL_spec + U_ukur; USL_uji = USL_spec - U_ukur.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila batas V_null 2,25-2,75 V dan ketidakpastian voltmeter 0,01 V, gunakan guardband 2,26-2,74 V. Latihan: sebutkan dua parameter wajib lain yang dicatat! Jawaban: sensitivitas (mV/G) dan arus suplai (mA).</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup inspeksi listrik fungsional tingkat komponen dan modul dasar.</p>
  <h4>Keterkaitan</h4><p>Menutup bagian pertama buku (Hall effect) sebelum beralih ke piezoresistif di Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Tidak mencatat suhu ruang aktual ketika membandingkan nilai V_null lintas batch.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Fisika Efek Piezoresistif dan Mekanika Regangan pada Semikonduktor</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan transisi dari domain magnetik ke domain mekanis: hubungan tegangan, regangan, faktor gauge, dan perubahan resistansi kisi kristal silikon.</p>
  <details>
  <summary><h3>A. Tegangan mekanis, regangan, dan hukum Hooke</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan besaran dasar mekanika bahan elastis sebagai masukan sensor piezoresistif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung regangan mikrostrain dari gaya aksial, luas penampang, dan modulus Young.</p>
  <h4>Poin bahasan</h4><p>Sensor piezoresistif merespons regangan mekanis (perubahan panjang relatif) yang timbul akibat gaya atau tekanan. Batang logam dan diafragma silikon mengikuti hukum Hooke selama tetap berada di daerah elastis. Sumber: NXP MPX5010 (https://www.mouser.com/datasheet/2/302/MPX5010-3139395.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Tegangan sigma = F / A (Pa); regangan epsilon = delta_L / L (tanpa satuan, lazim dalam mikrostrain u_e = 1e-6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hukum Hooke satu dimensi: sigma = E * epsilon, dengan E sebagai modulus Young (baja ~200 GPa, aluminium ~70 GPa, silikon ~130-170 GPa bergantung arah kristal).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: batang baja A = 100 mm^2 (1e-4 m^2) dibebani F = 10 kN menghasilkan sigma = 100 MPa; dengan E = 200 GPa, regangan epsilon = 500e-6 (500 mikrostrain). Latihan: berapa mikrostrain jika gaya turun menjadi 4 kN? Jawaban: 200 mikrostrain.</p>
  <h4>Batas Cakupan</h4><p>Diasumsikan deformasi kecil di dalam batas elastis linear material.</p>
  <h4>Keterkaitan</h4><p>Mendasari desain load cell dan diafragma tekanan di Bab 9 dan Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mencampur satuan milimeter kuadrat dan meter kuadrat sehingga hasil regangan meleset sejuta kali.</p>
  </details>
  <details>
  <summary><h3>B. Mekanisme perubahan resistansi dan definisi Gauge Factor (GF)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan kontribusi geometris (Poisson) dan kontribusi piezoresistif murni.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung perubahan resistansi relatif delta_R/R untuk strain gauge logam dan semikonduktor.</p>
  <h4>Poin bahasan</h4><p>Pada strain gauge logam (foil), perubahan resistansi didominasi deformasi geometri (GF ≈ 2); pada silikon piezoresistif, perubahan mobilitas pembawa muatan mendominasi sehingga GF mencapai 50 hingga lebih dari 150. Sumber: NXP MPX5010 (https://www.mouser.com/datasheet/2/302/MPX5010-3139395.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Gauge Factor GF = (delta_R / R) / epsilon.</p>
  <h4>Rumus &amp; prosedur</h4><p>GF = 1 + 2 * nu + (delta_rho / rho) / epsilon, dengan nu rasio Poisson.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: strain gauge foil R = 350 ohm, GF = 2,0 mengalami 500 mikrostrain menghasilkan delta_R = 350 * 2,0 * 500e-6 = 0,35 ohm. Latihan: dengan silikon GF = 100 dan epsilon = 500 mikrostrain, berapa delta_R / R? Jawaban: 0,05 (5 persen).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas piezoelektrik (yang menghasilkan muatan listrik transien, bukan perubahan resistansi statis).</p>
  <h4>Keterkaitan</h4><p>Menentukan besar sinyal diferensial jembatan Wheatstone di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menganggap perubahan resistansi besar silikon otomatis bebas efek suhu dan non-linearitas.</p>
  </details>
  <details>
  <summary><h3>C. Anisotropi kristal silikon dan koefisien piezoresistif</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa orientasi sumbu kristal menentukan sensitivitas elemen silikon.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan pentingnya arah kristalografi pada desain sensor tekanan silikon terintegrasi.</p>
  <h4>Poin bahasan</h4><p>Silikon adalah kristal kubik anisotropik sehingga koefisien piezoresistifnya (pi_11, pi_12, pi_44) bergantung kuat pada orientasi bidang wafer dan arah arus. Teknologi ini mendasari elemen shear-stress strain gauge terpaten pada keluarga MPX5010. Sumber: NXP MPX5010 (https://www.mouser.com/datasheet/2/302/MPX5010-3139395.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Koefisien piezoresistif pi mengaitkan perubahan resistivitas relatif dengan tegangan mekanis sigma.</p>
  <h4>Rumus &amp; prosedur</h4><p>delta_R / R = pi_L * sigma_L + pi_T * sigma_T (komponen longitudinal dan transversal).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika sigma_L = 50 MPa dan pi_L = 70e-11 Pa^-1, maka delta_R / R = 0,035 (3,5 persen). Latihan: bila sigma_L naik dua kali menjadi 100 MPa (tetap elastis), berapa delta_R / R? Jawaban: 0,070 (7,0 persen).</p>
  <h4>Batas Cakupan</h4><p>Uraian disajikan pada level aplikasi teknik tanpa penurunan tensor penuh orde empat.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan efisiensi arsitektur shear-stress MPX5010 di Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan fakta bahwa orientasi resistor yang salah pada wafer dapat saling meniadakan sinyal.</p>
  </details>
  <details>
  <summary><h3>D. Sensitivitas termal dan koefisien suhu resistansi (TCR)</h3></summary>
  <p><strong>Catatan:</strong> Mengkuantifikasi mengapa perubahan suhu dapat menutupi regangan kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan besarnya drift suhu terhadap sinyal regangan kerja.</p>
  <h4>Poin bahasan</h4><p>Strain gauge semikonduktor memiliki TCR dan ketergantungan suhu sensitivitas yang jauh lebih besar dibanding foil logam konstan, sehingga kompensasi jembatan dan resistor thin-film internal sangat vital. Sumber: NXP MPX5010 (https://www.mouser.com/datasheet/2/302/MPX5010-3139395.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Perubahan resistansi semu akibat suhu (apparent strain) adalah perubahan delta_R/R tanpa gaya eksternal.</p>
  <h4>Rumus &amp; prosedur</h4><p>delta_R / R_total = GF * epsilon + alpha_T * delta_T.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tanpa kompensasi, alpha_T = 2000 ppm/C dan delta_T = 10 C memberi delta_R/R = 0,02 (2 persen), setara 200 mikrostrain pada GF = 100. Latihan: mengapa jembatan penuh (full bridge) meredam drift ini? Jawaban: semua lengan mengalami suhu sama sehingga pergeseran saling meniadakan.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada stabilitas statis; efek kejut termal cepat memerlukan kompensasi tambahan.</p>
  <h4>Keterkaitan</h4><p>Menjadi motivasi utama konfigurasi half-bridge dan full-bridge di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Memakai konfigurasi seperempat jembatan (quarter-bridge) untuk sensor silikon di lingkungan bersuhu berubah drastis.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan strain gauge logam foil vs piezoresistif silikon</h3></summary>
  <p><strong>Catatan:</strong> Menyusun kriteria pemilihan berdasarkan biaya, ukuran, linearitas, dan kebutuhan penguatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih jenis elemen regangan yang tepat untuk proyek timbangan, tekanan, atau struktur.</p>
  <h4>Poin bahasan</h4><p>Foil logam unggul dalam linearitas dan stabilitas suhu untuk load cell presisi tinggi (biasanya digabung ADC 24-bit HX711), sedangkan piezoresistif silikon unggul untuk miniaturisasi, sensitivitas tinggi, dan integrasi IC tekanan seperti MPX5010. Sumber: Avia Semiconductor HX711 (https://cdn.sparkfun.com/datasheets/Sensors/ForceFlex/hx711_english.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Trade-off utama: sensitivitas tinggi (GF besar) umumnya dibayar dengan non-linearitas dan sensitivitas suhu lebih tinggi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rasio sinyal penuh: V_out_max / V_exc ≈ (GF * epsilon_max) / 4 (untuk jembatan aktif 1 lengan) atau kali 4 (full bridge).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: load cell full bridge foil dengan 2 mV/V pada eksitasi 5 V menghasilkan 10 mV penuh (membutuhkan PGA gain 128 di HX711). Latihan: berapa keluaran penuh bila V_exc = 3,3 V? Jawaban: 6,6 mV.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup strain gauge serat optik atau kapasitif.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori material dengan implementasi rangkaian Bab 10-13.</p>
  <h4>Kesalahan umum</h4><p>Memasang strain gauge tanpa memperhitungkan koefisien muai termal substrat tempat ia direkatkan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Strain Gauge Piezoresistif: Struktur, Pemasangan, dan Load Cell</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas aspek praktis pemilihan resistansi nominal, pemasangan perekat, dan geometri load cell batang lentur.</p>
  <details>
  <summary><h3>A. Konstruksi elemen strain gauge dan pilihan resistansi nominal</h3></summary>
  <p><strong>Catatan:</strong> Mengenal nilai standar 120 ohm, 350 ohm, dan 1000 ohm beserta disipasi dayanya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih nilai resistansi gauge untuk meminimalkan pemanasan sendiri (self-heating).</p>
  <h4>Poin bahasan</h4><p>Resistansi 350 ohm dan 1000 ohm lebih disukai pada sistem bertenaga baterai atau beban eksitasi kontinu karena menarik arus lebih kecil dan mengurangi self-heating dibanding 120 ohm. Sumber: Avia Semiconductor HX711 (https://cdn.sparkfun.com/datasheets/Sensors/ForceFlex/hx711_english.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Self-heating terjadi ketika daya eksitasi Joule I^2 * R menaikkan suhu elemen di atas suhu substrat.</p>
  <h4>Rumus &amp; prosedur</h4><p>P_gauge = (V_exc / 2)^2 / R (pada jembatan Wheatstone simetris empat lengan).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan V_exc = 5,0 V, daya per lengan pada R = 350 ohm adalah (2,5)^2 / 350 = 17,9 mW; pada R = 120 ohm menjadi 52,1 mW. Latihan: berapa daya total empat lengan jembatan 350 ohm pada 5,0 V? Jawaban: 71,4 mW.</p>
  <h4>Batas Cakupan</h4><p>Nilai disipasi aman bergantung pada konduktivitas termal substrat (baja/aluminium vs plastik).</p>
  <h4>Keterkaitan</h4><p>Memengaruhi konsumsi daya sistem akuisisi HX711 di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan tegangan eksitasi terlalu tinggi pada substrat plastik sehingga perekat melunak dan pembacaan drift.</p>
  </details>
  <details>
  <summary><h3>B. Prinsip mekanis batang lentur (bending beam) pada load cell</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan distribusi regangan tarik (positif) dan tekan (negatif) pada balok kantilever.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menempatkan keempat strain gauge agar sinyal saling menguatkan dan bebas momen puntir palsu.</p>
  <h4>Poin bahasan</h4><p>Ketika gaya F menekan ujung balok load cell, permukaan atas mengalami regangan tarik (+epsilon) dan permukaan bawah mengalami regangan tekan (-epsilon). Penempatan silang pada jembatan menghasilkan kompensasi otomatis. Sumber: Avia Semiconductor HX711 (https://cdn.sparkfun.com/datasheets/Sensors/ForceFlex/hx711_english.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Momen lentur M = F * d; tegangan lentur maksimum terjadi di permukaan terluar balok.</p>
  <h4>Rumus &amp; prosedur</h4><p>epsilon = (6 * F * d) / (E * b * h^2), dengan b lebar dan h tebal balok.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: balok aluminium b = 12 mm, h = 6 mm, d = 50 mm, E = 70 GPa, F = 10 N menghasilkan epsilon = (6 * 10 * 0,05) / (70e9 * 0,012 * 36e-6) ≈ 99,2 mikrostrain. Latihan: jika ketebalan h diperbesar 2 kali lipat, jadi berapa regangannya? Jawaban: turun menjadi seperempat (~24,8 mikrostrain).</p>
  <h4>Batas Cakupan</h4><p>Model balok persegi panjang sederhana; load cell paralel-beam komersial memiliki kantong pengurangan tegangan khusus.</p>
  <h4>Keterkaitan</h4><p>Menyediakan sinyal masuk bagi konfigurasi jembatan Wheatstone Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menempelkan keempat gauge pada sisi tarik semua sehingga sinyal diferensial justru saling meniadakan.</p>
  </details>
  <details>
  <summary><h3>C. Kode warna kabel load cell dan verifikasi resistansi awal</h3></summary>
  <p><strong>Catatan:</strong> Mengenali konvensi standar 4-kabel dan cara mengecek kesehatan load cell dengan multimeter.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi pasangan eksitasi (E+/E-) dan sinyal (S+/S-) dari pengukuran ohm.</p>
  <h4>Poin bahasan</h4><p>Load cell jembatan penuh umumnya memakai kode warna: Merah (E+), Hitam (E-), Putih (S-), dan Hijau (S+), terhubung langsung ke input diferensial HX711. Sumber: Avia Semiconductor HX711 (https://cdn.sparkfun.com/datasheets/Sensors/ForceFlex/hx711_english.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Resistansi antara E+ dan E- sama dengan antara S+ dan S- (sekitar R nominal); resistansi antara kabel eksitasi dan sinyal bernilai sekitar 0,75 * R nominal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa pula resistansi isolasi antara kabel mana pun terhadap bodi logam load cell (harus tak hingga / sangat tinggi).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: load cell 350 ohm yang sehat terukur 350 ohm (E+-E-), 350 ohm (S+-S-), dan sekitar 262,5 ohm (E+-S+). Latihan: jika E+ ke S+ terukur terbuka (OL), apa kemungkinan kerusakannya? Jawaban: salah satu lengan jembatan atau sambungan solder internal putus.</p>
  <h4>Batas Cakupan</h4><p>Sebagian pabrikan menukar warna hijau/putih; selalu konfirmasi dengan pengukuran ohm.</p>
  <h4>Keterkaitan</h4><p>Langkah pemeriksaan wajib sebelum menghubungkan ke modul HX711 di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Langsung menyambung kabel berdasarkan warna tanpa mengecek resistansi sehingga terbalik antara eksitasi dan sinyal.</p>
  </details>
  <details>
  <summary><h3>D. Persiapan permukaan, perekat, dan proteksi kelembapan</h3></summary>
  <p><strong>Catatan:</strong> Menjaga transfer regangan sempurna dan keandalan jangka panjang elemen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merangkum langkah pembersihan, perekatan, dan pelapisan pelindung strain gauge.</p>
  <h4>Poin bahasan</h4><p>Kualitas ikatan perekat menentukan apakah regangan struktur benar-benar diteruskan ke elemen piezoresistif; kelembapan yang masuk merusak resistansi isolasi dan memicu drift nol lambat. Sumber: Avia Semiconductor HX711 (https://cdn.sparkfun.com/datasheets/Sensors/ForceFlex/hx711_english.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Resistansi isolasi ideal antara grid gauge dan permukaan logam minimal ratusan megaohm hingga gigaohm.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tahapan utama: amplas halus terarah, bersihkan residu minyak, posisikan dengan pita panduan, aplikasikan perekat tipis merata, tekan dan curing, lalu lapisi silikon/epoksi pelindung.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: penurunan resistansi isolasi ke 10 MOhm paralel lengan 350 ohm menimbulkan pergeseran sekitar 350 / 10e6 = 35 ppm (cukup berarti pada timbangan resolusi tinggi). Latihan: mengapa lapisan pelindung harus lentur? Jawaban: agar tidak memengaruhi kekakuan balok dan tidak retak saat lentur.</p>
  <h4>Batas Cakupan</h4><p>Pemilihan merek perekat bergantung pada suhu operasi akhir.</p>
  <h4>Keterkaitan</h4><p>Mencegah kegagalan lapangan yang dibahas pada pengujian keandalan Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Meninggalkan bekas fluks solder higroskopis di sekitar pad solder strain gauge.</p>
  </details>
  <details>
  <summary><h3>E. Proteksi beban lebih mekanis dan pencegahan creep</h3></summary>
  <p><strong>Catatan:</strong> Menjaga agar elemen elastis tidak mengalami deformasi plastis atau merayap seiring waktu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan batas stop mekanis dan membedakan creep mekanis dari drift elektronik.</p>
  <h4>Poin bahasan</h4><p>Beban berlebih sesaat (shock load) dapat membengkokkan balok melampaui batas elastis sehingga menggeser titik nol secara permanen; gunakan mechanical overload stop pada kapasitas 120-150 persen. Sumber: Avia Semiconductor HX711 (https://cdn.sparkfun.com/datasheets/Sensors/ForceFlex/hx711_english.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Creep adalah perubahan keluaran perlahan pada beban konstan akibat relaksasi mikroskopis logam dan perekat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kapasitas kerja aman: F_kerja &lt;= 0,8 * F_rated.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk mengukur gaya puncak 8 kgf dengan hentakan sedang, pilih load cell 10 kgf atau 20 kgf agar aman. Latihan: bila load cell 10 kgf dengan 2 mV/V dipakai hanya sampai 2 kgf, berapa sinyal penuhnya pada 5 V? Jawaban: 2 mV (masih terbaca baik oleh HX711 gain 128).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada aplikasi beban statis dan kuasi-statis.</p>
  <h4>Keterkaitan</h4><p>Menyambung dengan prosedur uji akurasi Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menjatuhkan beban uji langsung ke permukaan load cell tanpa peredam.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Rangkaian Jembatan Wheatstone: Analisis Sensitivitas dan Linearitas</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan persamaan tegangan diferensial jembatan Wheatstone untuk konfigurasi seperempat, setengah, dan penuh.</p>
  <details>
  <summary><h3>A. Persamaan dasar jembatan seimbang dan keluaran diferensial</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan hubungan V_diff terhadap rasio resistansi keempat lengan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung tegangan keluaran jembatan ketika salah satu atau lebih resistor berubah sebesar delta_R.</p>
  <h4>Poin bahasan</h4><p>Jembatan Wheatstone mengubah perubahan resistansi kecil delta_R/R menjadi tegangan diferensial kecil V_diff yang siap diperkuat oleh INA128 atau langsung didigitasi oleh HX711. Sumber: Texas Instruments INA128 (https://www.ti.com/lit/ds/symlink/ina128.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>V_diff = V_exc * [ R3 / (R3 + R4) - R2 / (R1 + R2) ].</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada kondisi seimbang awal R1 = R2 = R3 = R4 = R, maka V_diff = 0 V.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: V_exc = 5,0 V, R1 = R2 = R3 = 350 ohm, dan R4 = 350,7 ohm (delta_R/R = 0,002); V_diff = 5,0 * [350/700,7 - 0,5] ≈ -2,50 mV. Latihan: berapa besar tegangan diferensial jika delta_R/R = 0,004? Jawaban: sekitar 4,99 mV.</p>
  <h4>Batas Cakupan</h4><p>Diasumsikan impedansi masukan penguat jauh lebih besar daripada resistansi jembatan.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan untuk perbandingan topologi 10B-10D.</p>
  <h4>Kesalahan umum</h4><p>Menganggap tegangan masing-masing node terhadap ground adalah nol, padahal berada di sekitar V_exc / 2 (common-mode).</p>
  </details>
  <details>
  <summary><h3>B. Konfigurasi quarter-bridge, half-bridge, dan full-bridge</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan sensitivitas, linearitas, dan kemampuan kompensasi suhu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung keluaran diferensial untuk masing-masing konfigurasi jembatan.</p>
  <h4>Poin bahasan</h4><p>Full-bridge dengan dua lengan tarik dan dua lengan tekan memberikan sensitivitas empat kali lipat quarter-bridge, linearitas eksak tanpa suku non-linear orde dua, dan penolakan suhu penuh. Sumber: Texas Instruments INA128 (https://www.ti.com/lit/ds/symlink/ina128.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Quarter-bridge: 1 lengan aktif; Half-bridge: 2 lengan aktif berlawanan tanda; Full-bridge: 4 lengan aktif bergantian tanda.</p>
  <h4>Rumus &amp; prosedur</h4><p>V_diff_quarter ≈ (V_exc / 4) * (delta_R / R); V_diff_half = (V_exc / 2) * (delta_R / R); V_diff_full = V_exc * (delta_R / R).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada V_exc = 5,0 V dan delta_R / R = 0,001, quarter = 1,25 mV, half = 2,50 mV, dan full = 5,00 mV. Latihan: berapa rasio kenaikan sinyal full-bridge dibanding quarter-bridge? Jawaban: 4 kali lipat.</p>
  <h4>Batas Cakupan</h4><p>Persamaan linier eksak pada half dan full bridge berlaku bila delta_R kedua jenis lengan sama besar dan berlawanan tanda.</p>
  <h4>Keterkaitan</h4><p>Mendasari pemilihan load cell 4-kabel pada HX711 di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengharapkan linearitas sempurna dari quarter-bridge ketika regangan sangat besar (persen penuh).</p>
  </details>
  <details>
  <summary><h3>C. Analisis kesalahan non-linearitas pada quarter-bridge</h3></summary>
  <p><strong>Catatan:</strong> Mengkuantifikasi simpangan akibat penyebut (2 + delta_R/R).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung galat persentase antara rumus eksak dan pendekatan linear quarter-bridge.</p>
  <h4>Poin bahasan</h4><p>Berbeda dengan full-bridge yang linear sempurna, quarter-bridge memiliki galat non-linearitas yang makin besar seiring meningkatnya delta_R/R (terutama pada sensor silikon piezoresistif dengan GF besar). Sumber: NXP MPX5010 (https://www.mouser.com/datasheet/2/302/MPX5010-3139395.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus eksak quarter-bridge: V_diff / V_exc = (delta_R / R) / (4 + 2 * (delta_R / R)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Persen galat linearitas ≈ -50 * (delta_R / R) persen.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika delta_R / R = 0,04 (4 persen pada silikon), nilai pendekatan = 0,0100, nilai eksak = 0,04 / 4,08 = 0,009804; galat ≈ -1,96 persen. Latihan: berapa galat pada foil logam dengan delta_R / R = 0,002? Jawaban: sekitar -0,10 persen.</p>
  <h4>Batas Cakupan</h4><p>Galat ini dapat dikoreksi melalui rumus invers di firmware.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan keunggulan jembatan penuh pada elemen silikon MPX5010.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan suku 2*(delta_R/R) saat mengolah keluaran sensor semikonduktor regangan besar.</p>
  </details>
  <details>
  <summary><h3>D. Pengaruh resistansi kabel penghubung (lead wire) dan solusi 3-kabel</h3></summary>
  <p><strong>Catatan:</strong> Mengurangi offset dan drift suhu akibat kabel panjang menuju strain gauge.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan cara konfigurasi 3-kabel menyeimbangkan resistansi kabel pada dua lengan bersebelahan.</p>
  <h4>Poin bahasan</h4><p>Kabel sepanjang beberapa meter menambah resistansi seri beberapa ohm yang ikut berubah terhadap suhu; pada quarter-bridge 2-kabel hal ini menghasilkan galat besar setara ratusan mikrostrain. Sumber: Texas Instruments INA128 (https://www.ti.com/lit/ds/symlink/ina128.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Koneksi 3-kabel menempatkan satu kabel di lengan aktif dan satu kabel identik di lengan referensi sehingga perubahan resistansi kabel saling meniadakan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Delta_R_kabel / R = (2 * R_lead) / R pada sistem 2-kabel, berkurang mendekati nol pada 3-kabel simetris.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kabel tembaga 10 m memiliki R_lead = 1 ohm; pada gauge 120 ohm, R_lead menambah 0,83 persen resistansi (setara ~4150 mikrostrain palsu!). Latihan: bagaimana pada jembatan penuh 4-kabel? Jawaban: kabel eksitasi dan sinyal berada di luar lengan jembatan sehingga tidak menimbulkan offset keseimbangan.</p>
  <h4>Batas Cakupan</h4><p>Pada sistem presisi 6-kabel, kabel tambahan (sense+) dan (sense-) mengukur jatuh tegangan eksitasi aktual.</p>
  <h4>Keterkaitan</h4><p>Relevan untuk aplikasi jembatan jauh dan sensor industri.</p>
  <h4>Kesalahan umum</h4><p>Memakai kabel tipis panjang berbeda ukuran pada quarter-bridge tanpa penyeimbangan.</p>
  </details>
  <details>
  <summary><h3>E. Pengaruh ketidakseimbangan awal (initial offset) dan shunt calibration</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi faktor skala sistem tanpa memberi beban fisik penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung resistansi shunt paralel untuk mensimulasikan nilai regangan tertentu.</p>
  <h4>Poin bahasan</h4><p>Shunt calibration menghubungkan resistor presisi bernilai besar (R_c) paralel dengan satu lengan jembatan guna menghasilkan penurunan resistansi terhitung untuk verifikasi penguat INA128 atau HX711. Sumber: Texas Instruments INA128 (https://www.ti.com/lit/ds/symlink/ina128.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai perubahan resistansi semu: delta_R / R = -R / (R + R_c).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk target regangan ekuivalen epsilon_sim: R_c = R * (1 / (GF * epsilon_sim) - 1).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk R = 350 ohm, GF = 2,0, dan simulasi 1000 mikrostrain (delta_R/R = 0,002), diperlukan R_c = 350 * (500 - 1) = 174.650 ohm. Latihan: bila dipakai R_c = 100 kOhm, berapa delta_R/R simulasi? Jawaban: -350 / 100350 ≈ -0,00349.</p>
  <h4>Batas Cakupan</h4><p>Gunakan resistor shunt toleransi 0,1 persen atau lebih baik dan koefisien suhu rendah.</p>
  <h4>Keterkaitan</h4><p>Menjadi metode verifikasi lapangan cepat sebelum uji beban aktual di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Memasang resistor shunt melalui kabel panjang dengan tahanan kontak sakelar yang tinggi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Penguat Instrumentasi INA128 untuk Sinyal Jembatan Mikrovolt</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas perancangan front-end analog presisi menggunakan INA128 untuk memperkuat keluaran diferensial strain gauge.</p>
  <details>
  <summary><h3>A. Arsitektur tiga op-amp dan persamaan gain INA128</h3></summary>
  <p><strong>Catatan:</strong> Menghitung resistor gain eksternal R_G dan memahami keunggulan umpan balik arus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih nilai resistor R_G presisi untuk menetapkan penguatan 1 hingga 10.000 pada INA128.</p>
  <h4>Poin bahasan</h4><p>INA128 adalah penguat instrumentasi daya rendah (arus diam 700 uA) dengan arsitektur tiga op-amp yang memakai satu resistor eksternal R_G untuk mengatur gain dengan lebar pita 200 kHz pada G = 100. Sumber: Texas Instruments INA128 (https://www.ti.com/lit/ds/symlink/ina128.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Pin 1 dan 8 adalah terminal R_G; Pin 2 dan 3 adalah input diferensial (-IN dan +IN); Pin 5 adalah referensi keluaran (REF); Pin 6 adalah output.</p>
  <h4>Rumus &amp; prosedur</h4><p>G = 1 + (50 kOhm / R_G); maka R_G = 50 kOhm / (G - 1).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk target gain G = 101, diperlukan R_G = 50 kOhm / 100 = 500 ohm (pakai 499 ohm 0,1 persen untuk G = 101,2). Latihan: berapa gain jika R_G = 250 ohm? Jawaban: G = 201.</p>
  <h4>Batas Cakupan</h4><p>Jangan membiarkan pin R_G melayang jika ingin G = 1 (cukup biarkan terbuka karena pembagi internal sudah terhubung).</p>
  <h4>Keterkaitan</h4><p>Melengkapi konfigurasi jembatan Wheatstone Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan resistor R_G toleransi 5 persen dengan drift suhu tinggi sehingga gain berubah drastis terhadap temperatur.</p>
  </details>
  <details>
  <summary><h3>B. CMRR, tegangan offset masukan, dan drift termal INA128</h3></summary>
  <p><strong>Catatan:</strong> Mengkuantifikasi galat yang ditambahkan tahap penguat ke sinyal jembatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung kontribusi offset dan common-mode terhadap ketelitian pengukuran total.</p>
  <h4>Poin bahasan</h4><p>INA128 di-trim laser sehingga memiliki offset masukan maksimum 50 uV, drift 0,5 uV/C, arus bias masukan maksimum 5 nA, dan CMRR minimum 120 dB pada gain 100 ke atas. Sumber: Texas Instruments INA128 (https://www.ti.com/lit/ds/symlink/ina128.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>CMRR menyatakan kemampuan penguat menekan tegangan bersama (common-mode) di kedua input dibandingkan sinyal diferensial.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kesalahan keluaran akibat CMRR: delta_V_out = G * V_cm / 10^(CMRR_dB / 20).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada G = 100, CMRR = 120 dB (faktor 1e6), dan V_cm = 2,5 V, kesalahan keluaran hanya 100 * 2,5 / 1e6 = 0,25 mV (setara 2,5 uV di input). Latihan: berapa tegangan offset keluaran maksimum pada G = 100? Jawaban: 100 * 50 uV = 5,0 mV.</p>
  <h4>Batas Cakupan</h4><p>Pin REF (Pin 5) wajib digerakkan dari sumber impedansi rendah (output op-amp buffer atau ground langsung) agar CMRR tidak jatuh.</p>
  <h4>Keterkaitan</h4><p>Penting saat merancang budget galat sistem di Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan pembagi resistor bernilai tinggi langsung ke pin REF tanpa buffer op-amp.</p>
  </details>
  <details>
  <summary><h3>C. Batas tegangan catu, rentang common-mode (VCM), dan ayunan keluaran</h3></summary>
  <p><strong>Catatan:</strong> Mencegah penguat internal masuk ke kondisi saturasi tak terlihat (diamond plot).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memeriksa apakah sinyal input V_cm = 2,5 V aman pada catu tunggal atau catu simetris.</p>
  <h4>Poin bahasan</h4><p>INA128 bekerja dari catu ±2,25 V hingga ±18 V dan masukan terproteksi secara internal hingga ±40 V tanpa kerusakan. Sumber: Texas Instruments INA128 (https://www.ti.com/lit/ds/symlink/ina128.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada op-amp tiga tahap, node internal A1 dan A2 dapat menjenuhkan keluaran meskipun input dan output masih terlihat wajar bila V_cm terlalu dekat rel catu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa ruang gerak V_cm terhadap V_out pada kurva input common-mode vs output voltage di lembar data resmi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan catu simetris ±5 V dan V_cm = 0 V (jembatan dicatu ±2,5 V), ruang gerak internal sangat lega. Latihan: bila memakai catu tunggal 5 V dan jembatan 0-5 V (V_cm = 2,5 V), apakah aman dengan V_ref = 2,5 V? Jawaban: ya, karena V_cm berada tepat di tengah rel catu.</p>
  <h4>Batas Cakupan</h4><p>Tidak cocok untuk operasi rail-to-rail dekat 0 V pada catu tunggal tanpa referensi tengah.</p>
  <h4>Keterkaitan</h4><p>Menghindari kesalahan fatal perancangan catu tunggal untuk jembatan Wheatstone.</p>
  <h4>Kesalahan umum</h4><p>Mengikat pin V- dan pin REF langsung ke GND pada catu tunggal 5 V ketika sinyal diferensial dapat bernilai negatif.</p>
  </details>
  <details>
  <summary><h3>D. Jalur arus balik bias input dan impedansi sumber</h3></summary>
  <p><strong>Catatan:</strong> Memastikan input diferensial INA128 selalu memiliki jalur DC ke ground referensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mencegah hanyutan keluaran ke rel catu akibat pengisian kapasitor kopling atau jembatan mengambang.</p>
  <h4>Poin bahasan</h4><p>Arus bias masukan INA128 sangat kecil (maksimum 5 nA), namun tanpa jalur DC ke ground referensi, arus tersebut tetap mengisi kapasitansi input hingga penguat jenuh. Sumber: Texas Instruments INA128 (https://www.ti.com/lit/ds/symlink/ina128.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada jembatan Wheatstone yang berbagi ground atau referensi dengan catu INA128, resistor jembatan sendiri bertindak sebagai jalur DC bias.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika sensor terisolasi atau terhubung melalui kopling AC, tambahkan dua resistor bias bernilai sama (misal 100 kOhm) dari tiap input ke ground.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan arus bias 5 nA dan ketidakseimbangan resistansi 100 ohm, offset arus bias = 5 nA * 100 = 0,5 uV (diabaikan). Latihan: bila resistor bias tidak simetris 1 MOhm, berapa offsetnya? Jawaban: 5 mV (sangat besar!).</p>
  <h4>Batas Cakupan</h4><p>Gunakan proteksi filter EMI/RFI simetris di depan pin 2 dan 3 bila kabel panjang.</p>
  <h4>Keterkaitan</h4><p>Mendasari keandalan front-end industri.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan kapasitor kopling seri di depan INA128 tanpa resistor bias DC ke ground.</p>
  </details>
  <details>
  <summary><h3>E. Tapis RFI di depan input penguat instrumentasi</h3></summary>
  <p><strong>Catatan:</strong> Mencegah sinyal radio dan interferensi switching ter-rektifikasi menjadi offset DC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung nilai resistor dan kapasitor diferensial/common-mode untuk filter RFI masukan.</p>
  <h4>Poin bahasan</h4><p>Kapasitor diferensial C_diff disarankan bernilai 10 kali lebih besar daripada kapasitor common-mode C_cm agar ketidakcocokan toleransi C_cm tidak merusak CMRR pada frekuensi tinggi. Sumber: Texas Instruments INA128 (https://www.ti.com/lit/ds/symlink/ina128.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Rektifikasi RFI menghasilkan pergeseran tegangan DC yang berubah sesuai aktivitas pemancar di dekat perangkat.</p>
  <h4>Rumus &amp; prosedur</h4><p>f_diff = 1 / (2 * pi * R * (2 * C_diff + C_cm)); f_cm = 1 / (2 * pi * R * C_cm).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: R = 1 kOhm, C_cm = 100 pF, C_diff = 1 nF memberi f_cm ≈ 1,59 MHz dan f_diff ≈ 75,8 kHz. Latihan: mengapa kedua resistor seri R harus berpresisi 1 persen atau lebih baik? Jawaban: agar perbedaan impedansi tidak mengonversi derau common-mode menjadi sinyal diferensial.</p>
  <h4>Batas Cakupan</h4><p>Nilai R tidak boleh terlalu besar agar derau termal tidak menyaingi derau rendah INA128.</p>
  <h4>Keterkaitan</h4><p>Terhubung dengan prinsip tata letak PCB Bab 4 dan Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Memasang kapasitor 10 nF ke ground pada kedua input secara tidak seimbang sehingga CMRR turun drastis di 50/60 Hz.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Digitasi Jembatan Presisi Tinggi dengan ADC 24-Bit HX711</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penggunaan IC HX711 yang mengintegrasikan regulator analog, penguat PGA, dan ADC sigma-delta 24-bit khusus sensor jembatan.</p>
  <details>
  <summary><h3>A. Blok fungsional HX711: Channel A, Channel B, dan PGA terintegrasi</h3></summary>
  <p><strong>Catatan:</strong> Memahami pilihan kanal input dan penguatan terprogram tanpa register konfigurasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan rentang tegangan penuh (full-scale) diferensial berdasarkan kanal dan gain.</p>
  <h4>Poin bahasan</h4><p>HX711 menyediakan dua kanal diferensial: Kanal A dengan PGA gain 128 atau 64 (full-scale ±20 mV atau ±40 mV pada AVDD = 5 V) dan Kanal B dengan gain tetap 32 (full-scale ±80 mV). Catu daya beroperasi di 2,6-5,5 V dengan arus operasi normal di bawah 1,5 mA dan mode power-down di bawah 1 uA. Sumber: Avia Semiconductor HX711 (https://cdn.sparkfun.com/datasheets/Sensors/ForceFlex/hx711_english.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Pengaturan kanal dan gain tidak memakai register SPI/I2C melainkan jumlah pulsa clock pada pin PD_SCK (25, 26, atau 27 pulsa).</p>
  <h4>Rumus &amp; prosedur</h4><p>25 pulsa = Kanal A Gain 128; 26 pulsa = Kanal B Gain 32; 27 pulsa = Kanal A Gain 64.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: load cell 2 mV/V dengan eksitasi AVDD = 4,3 V menghasilkan tegangan penuh 8,6 mV, cocok untuk Kanal A Gain 128 (full-scale ±17,2 mV). Latihan: mengapa Kanal B sering dipakai untuk memantau tegangan baterai? Jawaban: gain 32 memberi rentang lebih lebar dan terpisah dari jalur ukur gaya utama.</p>
  <h4>Batas Cakupan</h4><p>Kecepatan sampling tetap pada 10 SPS (pin RATE = 0) atau 80 SPS (pin RATE = 1).</p>
  <h4>Keterkaitan</h4><p>Menggantikan kombinasi terpisah INA128 + ADC eksternal untuk aplikasi timbangan dan force sensing.</p>
  <h4>Kesalahan umum</h4><p>Memberikan lebih dari 27 pulsa clock dalam satu siklus sehingga terjadi kesalahan pembacaan kanal pada konversi berikutnya.</p>
  </details>
  <details>
  <summary><h3>B. Regulator analog on-chip dan kestabilan eksitasi ratiometrik</h3></summary>
  <p><strong>Catatan:</strong> Merancang jaringan resistor regulator transistor PNP eksternal (S8550).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung tegangan eksitasi AVDD dari VBG dan memastikan headroom tegangan cukup.</p>
  <h4>Poin bahasan</h4><p>HX711 menyertakan regulator tegangan analog on-chip yang dikendalikan lewat pin BASE dan VFB dengan keluaran V_AVDD = V_BG * (R1 + R2) / R2. Nilai V_AVDD harus dirancang minimal 100 mV di bawah VSUP agar regulasi tetap stabil. Sumber: Avia Semiconductor HX711 (https://cdn.sparkfun.com/datasheets/Sensors/ForceFlex/hx711_english.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Karena tegangan AVDD yang sama mencatu jembatan Wheatstone dan referensi ADC, pengukuran bersifat ratiometrik penuh.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika regulator internal tidak dipakai, hubungkan VSUP ke AVDD atau DVDD dan hubungkan VFB ke GND.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila V_BG = 1,25 V, R1 = 20 kOhm, R2 = 8,2 kOhm, maka V_AVDD = 1,25 * (28,2 / 8,2) ≈ 4,30 V (membutuhkan VSUP minimal 4,4 V, aman dari catu 5 V USB). Latihan: apa yang terjadi jika VSUP turun menjadi 3,3 V saat modul masih dikonfigurasi untuk 4,3 V? Jawaban: regulator kehilangan headroom sehingga tegangan eksitasi ikut goyah dan derau naik.</p>
  <h4>Batas Cakupan</h4><p>Selalu pisahkan bidang ground analog (AGND) dan digital secara rapi dan temukan di satu titik.</p>
  <h4>Keterkaitan</h4><p>Kritis ketika mengoperasikan modul HX711 komersial bersama mikrokontroler 3,3 V.</p>
  <h4>Kesalahan umum</h4><p>Mencatu VSUP dengan 3,3 V tanpa memodifikasi pembagi R1/R2 regulator internal.</p>
  </details>
  <details>
  <summary><h3>C. Protokol antarmuka serial DOUT/PD_SCK dan waktu konversi</h3></summary>
  <p><strong>Catatan:</strong> Menulis pembacaan data 24-bit komplemen dua secara akurat tanpa terganggu interupsi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan urutan pembacaan MSB-first dan konversi tanda 24-bit ke 32-bit bertanda.</p>
  <h4>Poin bahasan</h4><p>Ketika konversi selesai, pin DOUT turun ke LOW. Mikrokontroler mengirim 25-27 pulsa positif pada PD_SCK untuk menggeser keluar 24 bit data (MSB terlebih dahulu). Setelah pulsa ke-25, DOUT kembali HIGH. Sumber: Avia Semiconductor HX711 (https://cdn.sparkfun.com/datasheets/Sensors/ForceFlex/hx711_english.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Bila pin PD_SCK berada pada kondisi HIGH selama lebih dari 60 us, HX711 otomatis masuk mode power-down dan memutus daya transduser.</p>
  <h4>Rumus &amp; prosedur</h4><p>Nilai bertanda 24-bit (0x800000 hingga 0x7FFFFF) memerlukan sign-extension bila bit ke-23 bernilai 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: nilai mentah 0xFFFF00 adalah -256 dalam komplemen dua 24-bit. Latihan: bila mikrokontroler mengalami interupsi selama 100 us saat PD_SCK sedang HIGH, apa yang terjadi? Jawaban: HX711 keliru masuk mode power-down sehingga konversi terputus.</p>
  <h4>Batas Cakupan</h4><p>Gunakan bagian kritis (disable interrupt sementara selama pembacaan ~24 us) pada MCU berinterupsi tinggi.</p>
  <h4>Keterkaitan</h4><p>Dasar firmware pembacaan load cell di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Tidak menonaktifkan interupsi pada ESP32/RTOS saat bit-banging PD_SCK.</p>
  </details>
  <details>
  <summary><h3>D. Laju keluaran 10 SPS vs 80 SPS dan penolakan 50/60 Hz</h3></summary>
  <p><strong>Catatan:</strong> Memilih kecepatan pembacaan optimal antara ketahanan derau jala-jala dan respons cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menimbang trade-off lebar pita derau terhadap latensi timbangan dinamis.</p>
  <h4>Poin bahasan</h4><p>Pada laju 10 SPS (RATE = 0), HX711 menawarkan penolakan simultan frekuensi jala-jala 50 Hz dan 60 Hz secara kuat. Menaikkan laju ke 80 SPS (RATE = 1) mempercepat respons 8 kali lipat namun melebarkan pita derau. Sumber: Avia Semiconductor HX711 (https://cdn.sparkfun.com/datasheets/Sensors/ForceFlex/hx711_english.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Output settling time adalah jumlah siklus konversi setelah reset atau pergantian kanal hingga pembacaan stabil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Waktu pembaruan: T = 100 ms pada 10 SPS; T = 12,5 ms pada 80 SPS.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menimbang benda statis menggunakan 10 SPS ditambah rata-rata 5 sampel membutuhkan waktu respons 0,5 detik dengan stabilitas sangat baik. Latihan: untuk deteksi benturan gaya cepat, mode mana yang dipilih? Jawaban: 80 SPS (dengan catatan derau sedikit lebih tinggi).</p>
  <h4>Batas Cakupan</h4><p>Saat memakai osilator internal, frekuensi 50/60 Hz dapat sedikit bergeser; gunakan kristal eksternal bila butuh notch sangat presisi.</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan filter anti-derau digital Bab 6 dan Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mengharapkan kestabilan digit terakhir sama ketatnya antara mode 80 SPS dan 10 SPS tanpa tambahan filter.</p>
  </details>
  <details>
  <summary><h3>E. Budget resolusi efektif (ENOB) dan noise-free counts</h3></summary>
  <p><strong>Catatan:</strong> Menghitung berapa gram atau Newton terkecil yang benar-benar stabil di layar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan resolusi stabil dari angka 24-bit teoretis menjadi hitungan bebas derau (noise-free).</p>
  <h4>Poin bahasan</h4><p>Meskipun HX711 beresolusi 24-bit (16.777.216 level), derau elektronik membatasi jumlah bit efektif pada kisaran 15-17 bit (puluhan hingga ratusan ribu hitungan stabil, sudah sangat memadai untuk timbangan komersial 1:5000). Sumber: Avia Semiconductor HX711 (https://cdn.sparkfun.com/datasheets/Sensors/ForceFlex/hx711_english.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>LSB nominal = (2 * V_FS) / 2^24.</p>
  <h4>Rumus &amp; prosedur</h4><p>Resolusi gaya efektif = F_max / (2^ENOB).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: load cell 10 kgf yang menghasilkan 12 bit hingga 14 bit efektif terhadap sinyal penuhnya memberi resolusi stabil 10.000 g / 10.000 ≈ 1 g dengan nyaman. Latihan: berapa tegangan per 1 count (LSB) jika rentang ±20 mV (total 40 mV)? Jawaban: 40 mV / 16.777.216 ≈ 2,38 nV.</p>
  <h4>Batas Cakupan</h4><p>Stabilitas mekanis, angin, dan getaran meja sering membatasi resolusi nyata lebih cepat daripada derau listrik HX711.</p>
  <h4>Keterkaitan</h4><p>Menentukan ekspektasi realistis saat kalibrasi timbangan Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menampilkan 5 angka di belakang koma untuk beban 10 kgf hanya karena ADC-nya bertuliskan 24-bit.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Sensor Tekanan Piezoresistif Terintegrasi: Seri NXP MPX5010 dan MPX5050</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas arsitektur sensor tekanan silikon terkalibrasi penuh yang sudah mencakup pengondisi sinyal dan kompensasi suhu on-chip.</p>
  <details>
  <summary><h3>A. Struktur diafragma silikon, gel pelindung, dan port tekanan P1/P2</h3></summary>
  <p><strong>Catatan:</strong> Mengenali perbedaan sisi tekanan (P1) dan sisi vakum/referensi (P2).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memasang selang tekanan pada port yang benar agar tekanan diferensial selalu positif (P1 lebih besar dari P2).</p>
  <h4>Poin bahasan</h4><p>Seri MPX5010 dan MPX5050 menggabungkan teknik micromachining diafragma silikon dengan elemen shear-stress strain gauge serta gel fluorosilikon pada sisi P1 untuk melindungi die dari kelembapan media udara kering. Sumber: NXP MPX5010 (https://www.mouser.com/datasheet/2/302/MPX5010-3139395.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>P1 adalah sisi ber-gel pelindung; P2 adalah sisi belakang/referensi. Varian DP memiliki dua port (diferensial), sedangkan GP mengukur tekanan relatif terhadap atmosfer (gauge).</p>
  <h4>Rumus &amp; prosedur</h4><p>Sensor dirancang untuk tekanan diferensial positif di mana P1 lebih besar atau sama dengan P2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk mengukur tinggi kolom air melalui tabung tertutup (bubble tube), sambungkan tekanan positif tabung ke P1 dan biarkan P2 terbuka ke udara luar. Latihan: apa akibatnya jika tekanan positif dipasangkan ke port P2 pada sensor ber-gel P1? Jawaban: keluaran akan turun atau tidak bekerja benar dan sisi P2 tanpa gel rentan rusak.</p>
  <h4>Batas Cakupan</h4><p>Kualifikasi pabrikan didasarkan pada media udara kering (dry air); fluida cair korosif langsung dapat merusak gel dan bond wire.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori piezoresistif Bab 8 dengan perangkat IC siap pakai.</p>
  <h4>Kesalahan umum</h4><p>Meniupkan udara lembap/berminyak kompresor langsung ke port sensor tanpa saringan dan pemisah kondensat.</p>
  </details>
  <details>
  <summary><h3>B. Fungsi transfer dan rentang tegangan keluaran MPX5010</h3></summary>
  <p><strong>Catatan:</strong> Menghitung hubungan linier antara tekanan (kPa) dan tegangan keluaran analog.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengonversi tegangan terukur menjadi nilai tekanan dalam kPa, psi, maupun cmH2O.</p>
  <h4>Poin bahasan</h4><p>MPX5010 mengukur tekanan 0 hingga 10 kPa (0 hingga 1,45 psi) dengan keluaran 0,2 V hingga 4,7 V pada catu 5,0 V (sensitivitas 450 mV/kPa) dan galat maksimum 5,0 persen pada rentang 0-85 C. Sumber: NXP MPX5010 (https://www.mouser.com/datasheet/2/302/MPX5010-3139395.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi transfer standar: V_out = Vs * (0,09 * P + 0,04) ± galat, dengan P dalam kPa.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk Vs = 5,0 V: P(kPa) = (V_out / 5,0 - 0,04) / 0,09 = (V_out - 0,2) / 0,45.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tegangan terukur V_out = 2,45 V memberi P = (2,45 - 0,20) / 0,45 = 5,0 kPa (≈ 51 cmH2O). Latihan: hitung tekanan jika V_out = 1,10 V. Jawaban: (1,10 - 0,20) / 0,45 = 2,0 kPa.</p>
  <h4>Batas Cakupan</h4><p>Konversi cepat: 1 kPa ≈ 0,145 psi ≈ 10,197 cmH2O ≈ 7,50 mmHg.</p>
  <h4>Keterkaitan</h4><p>Diperluas dalam aplikasi level cairan dan aliran Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan tegangan offset nol 0,2 V pada P = 0 kPa sehingga selalu membaca tekanan positif ~0,44 kPa.</p>
  </details>
  <details>
  <summary><h3>C. Perbandingan rentang dan ketelitian: MPX5010 vs MPX5050</h3></summary>
  <p><strong>Catatan:</strong> Memilih varian tekanan yang tepat untuk mengoptimalkan resolusi dan keamanan overpressure.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung sensitivitas dan toleransi absolut kedua varian tersebut.</p>
  <h4>Poin bahasan</h4><p>MPX5010 mencakup 0-10 kPa (450 mV/kPa, galat maks 5,0 persen pada 0-85 C), sedangkan MPX5050 mencakup 0-50 kPa (sekitar 90 mV/kPa, galat maks 2,5 persen pada 0-85 C) dengan arus suplai tipikal 7,0 mA (maks 10 mA). Sumber: NXP MPX5010 (https://www.mouser.com/datasheet/2/302/MPX5010-3139395.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Overpressure rating menentukan batas tekanan puncak sesaat sebelum diafragma pecah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada ADC 10-bit (4,88 mV/count di Vs = 5 V): resolusi MPX5010 ≈ 0,011 kPa/count; MPX5050 ≈ 0,054 kPa/count.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengukur kedalaman tangki air 0-80 cm (~0-7,8 kPa) jauh lebih presisi dengan MPX5010 dibanding MPX5050. Latihan: berapa tegangan keluaran MPX5050 pada P = 25 kPa? Jawaban: 0,2 + 25 * 0,09 = 2,45 V.</p>
  <h4>Batas Cakupan</h4><p>Kedua varian menggunakan paket SMT/DIP dengan opsi port selang axial yang cocok untuk tabung industri.</p>
  <h4>Keterkaitan</h4><p>Menerapkan matriks pemilihan sensor Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Memilih MPX5050 untuk tekanan hembusan 0-2 kPa sehingga hanya memanfaatkan sebagian sangat kecil rentang ADC.</p>
  </details>
  <details>
  <summary><h3>D. Rekomendasi decoupling dan filter keluaran MPX5010</h3></summary>
  <p><strong>Catatan:</strong> Menekan riak keluaran akibat catu daya digital mikrokontroler.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan jaringan kapasitor yang direkomendasikan lembar data NXP.</p>
  <h4>Poin bahasan</h4><p>Lembar data menyarankan pemasangan kapasitor decoupling catu 1,0 uF paralel 0,01 uF sedekat mungkin dengan pin Vs-GND serta kapasitor filter kecil (sekitar 470 pF) pada pin V_out ke GND untuk menjaga kestabilan beban. Sumber: NXP MPX5010 (https://www.mouser.com/datasheet/2/302/MPX5010-3139395.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Jangan memasang kapasitor terlalu besar langsung di pin keluaran tanpa resistor seri guna mencegah ketidakstabilan penguat internal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Resistor seri tambahan 1 kOhm sebelum kapasitor besar 100 nF membentuk filter lolos rendah aman (~1,6 kHz).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menambahkan filter RC 1 kOhm / 100 nF menghasilkan keluaran bersih tanpa memengaruhi waktu respons 1 ms sensor secara ekstrem. Latihan: mengapa catu switching 5 V sering mengganggu bacaan sensor tekanan? Jawaban: riak catu frekuensi tinggi lolos ke tahap analog internal dan terlipat saat pencuplikan ADC.</p>
  <h4>Batas Cakupan</h4><p>Selalu gunakan jalur catu analog yang stabil pada 4,75-5,25 Vdc.</p>
  <h4>Keterkaitan</h4><p>Melengkapi teknik pengondisi sinyal Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Mengikat kapasitor elektrolit 10 uF langsung ke pin V_out sensor.</p>
  </details>
  <details>
  <summary><h3>E. Kompensasi suhu terintegrasi (-40 C hingga +125 C)</h3></summary>
  <p><strong>Catatan:</strong> Memahami bagaimana trim resistor film tipis menjaga offset dan span tetap datar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi perubahan batas galat antara suhu ruang 25 C dan batas ekstrem.</p>
  <h4>Poin bahasan</h4><p>MPX5010 sudah dikompensasi suhu internal pada rentang -40 C hingga +125 C, sehingga pengguna tidak perlu merangkai kompensasi termal jembatan secara manual seperti pada die piezoresistif mentah. Sumber: NXP MPX5010 (https://www.mouser.com/datasheet/2/302/MPX5010-3139395.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Galat total 5,0 persen VFSS (pada MPX5010) sudah mencakup efek offset, sensitivitas, linearitas, histeresis, dan suhu dalam jendela 0-85 C.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk VFSS = 4,5 V (4,7 - 0,2 V), galat 5,0 persen = ±225 mV (±0,5 kPa).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila dilakukan tare/auto-zero saat tekanan nol sebelum pengukuran dimulai, galat offset awal langsung tereliminasi sehingga ketelitian praktis meningkat tajam. Latihan: berapa galat maksimum 2,5 persen VFSS pada MPX5050? Jawaban: 0,025 * 50 kPa = ±1,25 kPa.</p>
  <h4>Batas Cakupan</h4><p>Di luar 0-85 C (mendekati -40 C atau +125 C), faktor pengali error meningkat sesuai kurva datasheet.</p>
  <h4>Keterkaitan</h4><p>Diterapkan dalam prosedur kalibrasi Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menganggap galat 5 persen tetap berlaku hingga +125 C tanpa memeriksa kurva derating suhu.</p>
  </details>
  <details>
  <summary><h3>F. Waktu respons langkah dan efek redaman tabung pneumatik</h3></summary>
  <p><strong>Catatan:</strong> Menghitung pengaruh panjang dan diameter selang terhadap kecepatan respons tekanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memperkirakan kapan dinamika tabung menjadi penghambat utama dibanding respons sensor 1 ms.</p>
  <h4>Poin bahasan</h4><p>Meskipun sensor piezoresistif silikon bereaksi dalam orde milidetik, volume mati udara di dalam selang panjang dan sempit membentuk rangkaian RC pneumatik yang memperlambat pulsa tekanan cepat. Sumber: NXP MPX5010 (https://www.mouser.com/datasheet/2/302/MPX5010-3139395.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Konstanta waktu pneumatik tau bergantung pada resistansi aliran tabung dan volume udara total di ujung sensor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pendekatan praktis: jaga selang sependek dan sekaku mungkin (hindari selang silikon tipis yang mudah mengembang).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: selang 2 m berdiameter 2 mm memperlambat transien beberapa puluh milidetik dibanding pemasangan langsung 5 cm. Latihan: mengapa selang kaku lebih disarankan untuk aplikasi denyut cepat? Jawaban: menghindari kapasitansi elastis dinding selang.</p>
  <h4>Batas Cakupan</h4><p>Penting untuk aplikasi kontrol aliran cepat atau sistem pernapasan/ventilator.</p>
  <h4>Keterkaitan</h4><p>Terhubung dengan perancangan sistem aplikasi Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menyalahkan sensor lambat ketika masalah sebenarnya ada pada selang panjang yang tertekuk.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Aplikasi Pressure Sensing: Level Cairan, Aliran Udara, dan Barometri</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan MPX5010 dan MPX5050 untuk sistem pengukuran fisik di dunia nyata.</p>
  <details>
  <summary><h3>A. Pengukuran ketinggian cairan melalui tekanan hidrostatik</h3></summary>
  <p><strong>Catatan:</strong> Menghitung tinggi permukaan air dari tekanan udara terperangkap pada tabung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang sistem sensor level non-kontak untuk tangki air 0-1 meter menggunakan MPX5010.</p>
  <h4>Poin bahasan</h4><p>Tekanan hidrostatik P = rho * g * h memungkinkan MPX5010 (0-10 kPa) mengukur kedalaman air hingga sekitar 1,0 meter menggunakan tabung perangkap udara sehingga cairan tidak menyentuh sensor. Sumber: NXP MPX5010 (https://www.mouser.com/datasheet/2/302/MPX5010-3139395.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Dengan rho_air = 1000 kg/m^3 dan g = 9,80665 m/s^2, tekanan bertambah sekitar 9,81 kPa per meter kedalaman.</p>
  <h4>Rumus &amp; prosedur</h4><p>h(m) = P(kPa) / (rho_air * g / 1000); untuk air bersih h(cm) ≈ P(kPa) * 10,197.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tangki terisi setinggi 60 cm menghasilkan P ≈ 5,88 kPa dan V_out MPX5010 ≈ 0,2 + 5,88*0,45 = 2,85 V. Latihan: berapa tinggi maksimum air sebelum MPX5010 penuh di 10 kPa? Jawaban: sekitar 102 cm.</p>
  <h4>Batas Cakupan</h4><p>Suhu udara dan kebocoran kecil pada tabung perangkap dapat menyebabkan drift pembacaan dalam hitungan hari.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman port P1/P2 Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan ujung terbuka tabung di tengah tangki bertekanan tanpa mengkompensasi tekanan ruang di atas permukaan air.</p>
  </details>
  <details>
  <summary><h3>B. Pengukuran laju aliran udara diferensial (Venturi / Orifice)</h3></summary>
  <p><strong>Catatan:</strong> Mengubah beda tekanan delta_P menjadi kecepatan aliran fluida dengan persamaan Bernoulli.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan akar kuadrat beda tekanan dan menyadari penurunan resolusi di aliran rendah.</p>
  <h4>Poin bahasan</h4><p>Sensor diferensial MPX5010DP mengukur selisih tekanan sebelum dan sesudah penyempitan aliran (orifice atau Venturi). Laju aliran volumetrik Q sebanding dengan akar kuadrat delta_P. Sumber: NXP MPX5010 (https://www.mouser.com/datasheet/2/302/MPX5010-3139395.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Q = C_d * A * sqrt(2 * delta_P / rho).</p>
  <h4>Rumus &amp; prosedur</h4><p>Karena sifat kuadratik delta_P ~ Q^2, laju aliran separuh hanya menghasilkan seperempat beda tekanan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika delta_P = 4,0 kPa menghasilkan aliran Q = 100 L/menit, maka aliran 50 L/menit hanya menghasilkan delta_P = 1,0 kPa. Latihan: berapa delta_P pada aliran 25 L/menit? Jawaban: 0,25 kPa.</p>
  <h4>Batas Cakupan</h4><p>Pada aliran sangat rendah, derau offset sensor sangat teramplifikasi oleh fungsi akar kuadrat.</p>
  <h4>Keterkaitan</h4><p>Terhubung dengan filter rata-rata digital Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan hubungan linear antara tekanan dan aliran padahal hukum Bernoulli bersifat akar kuadrat.</p>
  </details>
  <details>
  <summary><h3>C. Deteksi filter tersumbat dan pemantauan saluran HVAC</h3></summary>
  <p><strong>Catatan:</strong> Memasang ambang peringatan berbasis kenaikan penurunan tekanan lintas filter.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menetapkan dua tingkat ambang (peringatan dan alarm) dari kurva tekanan diferensial normal.</p>
  <h4>Poin bahasan</h4><p>Filter udara baru memiliki delta_P rendah; seiring penumpukan debu, delta_P naik perlahan. MPX5010DP mampu memantau rentang ratusan Pascal hingga beberapa kPa secara handal. Sumber: NXP MPX5010 (https://www.mouser.com/datasheet/2/302/MPX5010-3139395.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Ambang histeresis perangkat lunak mencegah alarm bergetar on/off ketika tekanan berfluktuasi di sekitar batas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alarm aktif jika delta_P lebih dari P_tinggi selama t_tunda; padam jika kurang dari P_rendah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: filter bersih = 0,25 kPa, peringatan = 0,80 kPa, alarm ganti = 1,20 kPa dengan histeresis 0,10 kPa. Latihan: berapa tegangan MPX5010 pada batas alarm 1,20 kPa? Jawaban: 0,2 + 1,20 * 0,45 = 0,74 V.</p>
  <h4>Batas Cakupan</h4><p>Gunakan tabung sambungan tahan debu dan hindari kondensasi masuk ke port sensor.</p>
  <h4>Keterkaitan</h4><p>Contoh penerapan industri praktis.</p>
  <h4>Kesalahan umum</h4><p>Memicu pergantian filter dari satu sampel sesaat saat kipas baru dinyalakan (lonjakan start-up).</p>
  </details>
  <details>
  <summary><h3>D. Pertimbangan proteksi kondensat dan perangkap air</h3></summary>
  <p><strong>Catatan:</strong> Mencegah tetesan air masuk ke die piezoresistif pada sistem pneumatik lembap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang orientasi port menghadap ke bawah dan jebakan gravitasi.</p>
  <h4>Poin bahasan</h4><p>Meskipun MPX5010 memiliki gel fluorosilikon pada port P1, genangan air dan siklus beku-cair dapat merusak sensor secara permanen. Pasang sensor lebih tinggi dari titik sadap tekanan. Sumber: NXP MPX5010 (https://www.mouser.com/datasheet/2/302/MPX5010-3139395.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Orientasi pemasangan vertikal dengan port menghadap ke bawah memanfaatkan gravitasi agar cairan jatuh kembali menjauhi diafragma.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tambahkan loop tetes (drip leg) pada jalur selang apabila ada risiko kondensasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: posisi sensor 30 cm di atas pipa saluran lembap dengan kemiringan selang terus turun mengurangi masuknya embun. Latihan: sebutkan dampak pembekuan air di dalam port sensor. Jawaban: ekspansi es menekan diafragma melampaui batas pecah.</p>
  <h4>Batas Cakupan</h4><p>Gunakan separator diafragma baja tahan karat jika media berupa cairan kimia atau minyak hidrolik.</p>
  <h4>Keterkaitan</h4><p>Meningkatkan umur pakai di lingkungan lapangan Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Memasang sensor di titik terendah jalur pipa sehingga seluruh kondensat menggenang di dalam port.</p>
  </details>
  <details>
  <summary><h3>E. Kalibrasi silang terhadap manometer kolom air referensi</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi skala MPX5010 dengan alat ukur primer sederhana dan akurat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggunakan tabung-U berisi air untuk menguji beberapa titik tekanan antara 0 dan 5 kPa.</p>
  <h4>Poin bahasan</h4><p>Manometer tabung-U menyediakan acuan tekanan hidrostatik absolut murah: perbedaan tinggi air delta_h = 10,2 cm setara hampir tepat 1,0 kPa. Sumber: NXP MPX5010 (https://www.mouser.com/datasheet/2/302/MPX5010-3139395.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>P_ref = rho * g * delta_h; hindari kesalahan paralaks dengan membaca bagian bawah meniskus air.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan minimal 5 titik naik dan turun untuk mengevaluasi kemiringan (slope) dan offset aktual.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: delta_h = 51 cm memberi P_ref ≈ 5,00 kPa; bila V_out terukur 2,42 V dibanding nominal 2,45 V, galat = -0,67 persen FS. Latihan: berapa beda tinggi kolom air untuk 3,0 kPa? Jawaban: sekitar 30,6 cm.</p>
  <h4>Batas Cakupan</h4><p>Pastikan gelembung udara tidak terjebak di dalam kolom air manometer.</p>
  <h4>Keterkaitan</h4><p>Menutup rangkaian validasi sensor tekanan sebelum menuju aplikasi force sensing.</p>
  <h4>Kesalahan umum</h4><p>Mengukur tinggi air hanya pada satu kaki tabung-U tanpa mengalikan dua atau mengukur beda kedua permukaan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Aplikasi Force Sensing: Timbangan Digital, Gripper, dan Kontrol Gaya</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyatukan load cell piezoresistif dan HX711 ke dalam sistem pengukuran gaya praktis.</p>
  <details>
  <summary><h3>A. Kalibrasi faktor skala dan tare otomatis pada timbangan digital</h3></summary>
  <p><strong>Catatan:</strong> Mengubah hitungan mentah HX711 menjadi gram atau Newton secara presisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan persamaan tare dan faktor skala menggunakan dua titik massa referensi.</p>
  <h4>Poin bahasan</h4><p>Keluaran HX711 berupa bilangan integer 24-bit bertanda. Setelah tare (pembacaan tanpa beban, C_0), beban referensi diketahui M_ref menghasilkan C_ref untuk menghitung faktor skala. Sumber: Avia Semiconductor HX711 (https://cdn.sparkfun.com/datasheets/Sensors/ForceFlex/hx711_english.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>C_0 adalah offset nol (tare); K_scale = (C_ref - C_0) / M_ref dalam satuan counts/gram.</p>
  <h4>Rumus &amp; prosedur</h4><p>Massa_ukur = (C_mentah - C_0) / K_scale.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: C_0 = 85.000, dan massa kalibrasi 500 g menghasilkan C_ref = 335.000; maka K_scale = 250.000 / 500 = 500 counts/g. Latihan: jika pembacaan baru 210.000 counts, berapa massanya? Jawaban: (210.000 - 85.000) / 500 = 250 g.</p>
  <h4>Batas Cakupan</h4><p>Gunakan massa kalibrasi sekitar 50 hingga 80 persen kapasitas penuh agar pengaruh derau nol kecil.</p>
  <h4>Keterkaitan</h4><p>Menerapkan pembacaan serial HX711 Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menyimpan nilai tare di RAM saja tanpa tombol nol ulang saat suhu ruang berubah signifikan.</p>
  </details>
  <details>
  <summary><h3>B. Deteksi kestabilan beban dan penguncian tampilan (hold)</h3></summary>
  <p><strong>Catatan:</strong> Menghindari angka layar yang berkedip-kedip saat benda baru diletakkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan logika jendela variansi untuk menyatakan bacaan sudah stabil.</p>
  <h4>Poin bahasan</h4><p>Ketika beban diletakkan di atas timbangan, balok mekanis berosilasi beberapa saat. Algoritma kestabilan memeriksa rentang (max - min) dalam jendela N sampel berturut-turut. Sumber: Avia Semiconductor HX711 (https://cdn.sparkfun.com/datasheets/Sensors/ForceFlex/hx711_english.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Beban dianggap stabil jika selisih maksimum-minimum dalam jendela kurang dari ambang stabilitas (misal 0,5 g).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hold mengunci nilai rata-rata jendela stabil sehingga mudah dibaca operator.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dalam 5 sampel berurutan (10 SPS = 0,5 s) terbaca 250,1; 250,0; 250,2; 249,9; 250,1 g; rentang = 0,3 g (di bawah 0,5 g), status stabil tercapai. Latihan: mengapa auto-zero tracking (AZT) perlu dinonaktifkan saat ada beban nyata? Jawaban: agar pengurangan lambat tidak menggerus nilai benda yang sedang ditimbang.</p>
  <h4>Batas Cakupan</h4><p>AZT hanya aktif di sekitar nol (misal ±0,5 persen kapasitas).</p>
  <h4>Keterkaitan</h4><p>Meningkatkan kualitas antarmuka pengguna sistem timbangan.</p>
  <h4>Kesalahan umum</h4><p>Memakai filter rata-rata terlalu panjang tanpa deteksi kestabilan sehingga penimbangan berulang terasa lamban.</p>
  </details>
  <details>
  <summary><h3>C. Pengukuran gaya jepit (gripper) pada robotika ringan</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan sensor regangan atau load cell miniatur untuk kendali umpan balik gaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menetapkan loop kendali tertutup sederhana berbasis bacaan gaya aktual.</p>
  <h4>Poin bahasan</h4><p>Untuk menggenggam benda rapuh tanpa meremukkannya, gaya jepit diukur secara real-time. Laju 80 SPS pada HX711 memberi pembaruan tiap 12,5 ms untuk kendali arus motor gripper. Sumber: Avia Semiconductor HX711 (https://cdn.sparkfun.com/datasheets/Sensors/ForceFlex/hx711_english.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Gaya kontrol F_set dibanding gaya ukur F_ukur menghasilkan sinyal error e = F_set - F_ukur.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kompensasi batas aman: hentikan dorongan motor bila F_ukur melampaui batas puncak F_max.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: target jepit 5,0 N dengan batas aman 6,5 N; bila galat positif besar, naikkan duty cycle motor secara proporsional. Latihan: mengapa pelindung mekanis tetap diperlukan walau ada sensor gaya? Jawaban: mengantisipasi kegagalan perangkat lunak atau lonjakan inersia sebelum sampel berikutnya tiba.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada robotika meja ringan; tidak mencakup sertifikasi robot kolaboratif industri.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sensor gaya dengan aktuator.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan jeda 12,5 ms (80 SPS) sehingga motor berkecepatan tinggi melampaui gaya target (overshoot).</p>
  </details>
  <details>
  <summary><h3>D. Pengukuran gaya tarik dan tekan (push-pull) dua arah</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan sifat bipolar masukan diferensial HX711 dan INA128.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menginterpretasikan tanda positif dan negatif dari tegangan keluaran jembatan.</p>
  <h4>Poin bahasan</h4><p>Karena jembatan Wheatstone dan kanal A HX711 menerima tegangan diferensial ±20 mV, gaya tarik menghasilkan nilai positif dan gaya tekan menghasilkan nilai negatif (atau sebaliknya sesuai orientasi pemasangan). Sumber: Avia Semiconductor HX711 (https://cdn.sparkfun.com/datasheets/Sensors/ForceFlex/hx711_english.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Kalibrasi bipolar sebaiknya memeriksa simetri sensitivitas pada arah tarik dan tekan.</p>
  <h4>Rumus &amp; prosedur</h4><p>F = sign * |C - C_0| / K_scale.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada C_0 = 1000, gaya tarik 20 N memberi +41.000 counts (+2000 counts/N) dan gaya tekan 20 N memberi -39.000 counts (-2000 counts/N). Latihan: hitung selisih sensitivitas antara arah tarik dan tekan tersebut. Jawaban: 0 persen (keduanya 2000 counts/N).</p>
  <h4>Batas Cakupan</h4><p>Pastikan baut sambungan tidak memiliki celah (backlash) saat beralih dari tarik ke tekan.</p>
  <h4>Keterkaitan</h4><p>Berbeda dari beberapa sensor tekanan gauge yang hanya satu arah.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan pin V- INA128 ke ground saat ingin mengukur gaya dua arah (sinyal negatif akan terpotong).</p>
  </details>
  <details>
  <summary><h3>E. Mencegah efek beban eksentrik (off-center loading)</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan titik beban dan memilih load cell single-point.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali perbedaan load cell kantilever biasa dan single-point yang terkompensasi momen.</p>
  <h4>Poin bahasan</h4><p>Menempatkan beban di pinggir piringan timbangan memicu torsi dan momen lentur tambahan. Load cell single-point di-trim secara mekanis sehingga pembacaan tetap seragam di mana pun beban diletakkan di atas platform. Sumber: Avia Semiconductor HX711 (https://cdn.sparkfun.com/datasheets/Sensors/ForceFlex/hx711_english.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Uji eksentrisitas membandingkan pembacaan pada pusat platform dan keempat sudutnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Galat sudut (%) = (max(|M_sudut - M_pusat|) / M_pusat) * 100.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: massa 1000 g dibaca 1000 g di tengah, 999 g di kiri, dan 1002 g di kanan; galat eksentrisitas adalah 0,2 persen. Latihan: bila galat mencapai 5 persen, apa langkah perbaikannya? Jawaban: periksa apakah platform menyentuh rangka atau ganti dengan load cell single-point terkompensasi.</p>
  <h4>Batas Cakupan</h4><p>Perhatikan ukuran maksimum platform yang diizinkan lembar data load cell.</p>
  <h4>Keterkaitan</h4><p>Terkait pengujian lapangan Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan balok logam sederhana untuk timbangan meja lebar lalu bingung mengapa angka berubah saat benda digeser.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Perancangan PCB, Grounding, dan Manajemen Daya untuk Sensor Presisi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas aturan praktis desain PCB agar derau digital mikrokontroler tidak merusak sensitivitas sensor Hall maupun piezoresistif.</p>
  <details>
  <summary><h3>A. Pemisahan domain analog dan digital (ground partitioning)</h3></summary>
  <p><strong>Catatan:</strong> Menjaga arus balik digital frekuensi tinggi menjauh dari sinyal jembatan mikrovolt.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan skema star-ground atau bidang ground kontinu yang terpartisi secara fisik.</p>
  <h4>Poin bahasan</h4><p>Pada papan yang memuat mikrokontroler, regulator, dan HX711 atau INA128, penempatan komponen analog di satu zona dan arus digital di zona lain meminimalkan kopel tegangan jatuh ground. Sumber: Avia Semiconductor HX711 (https://cdn.sparkfun.com/datasheets/Sensors/ForceFlex/hx711_english.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Single-point ground (star ground) menyatukan AGND dan DGND tepat di satu titik dekat catu daya atau di bawah IC mixed-signal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tegangan galat ground: V_err = I_digital * R_trace.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pulsa arus LED/Wi-Fi 100 mA mengalir melalui jalur ground bersama 0,1 ohm menimbulkan lonjakan 10 mV — sebesar separuh rentang penuh HX711! Latihan: mengapa sinyal analog harus dialirkan tanpa memotong bidang ground? Jawaban: menjaga jalur arus balik memiliki induktansi sekecil mungkin.</p>
  <h4>Batas Cakupan</h4><p>Hindari membuat dua bidang ground terpisah sama sekali yang melintasi jalur komunikasi cepat.</p>
  <h4>Keterkaitan</h4><p>Menunjang performa SNR di Bab 1, Bab 11, dan Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menggambar jalur sinyal S+ dan S- load cell tepat di bawah modul pemancar nirkabel atau pin PWM motor.</p>
  </details>
  <details>
  <summary><h3>B. Tata letak jalur diferensial simetris untuk sinyal jembatan</h3></summary>
  <p><strong>Catatan:</strong> Menyamakan panjang, lebar, dan jarak jalur S+ dan S-.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merutekan pasangan diferensial agar interferensi terkopel sebagai sinyal common-mode yang ditolak penguat.</p>
  <h4>Poin bahasan</h4><p>Menjalankan jalur S+ dan S- saling berdampingan dan simetris hingga masuk ke pin INA128 atau HX711 memastikan keduanya menerima derau magnetik dan efek termoelektrik yang hampir sama. Sumber: Texas Instruments INA128 (https://www.ti.com/lit/ds/symlink/ina128.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Tegangan termoelektrik (efek Seebeck) timbul bila dua sambungan logam berbeda (kuningan/timah/tembaga) memiliki suhu berbeda.</p>
  <h4>Rumus &amp; prosedur</h4><p>Usahakan jumlah via dan gradien suhu pada jalur S+ dan S- identik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: perbedaan suhu 2 C antar dua sambungan solder berbeda logam dapat memicu sekitar 4 uV tegangan DC semu pada sinyal load cell. Latihan: mengapa jalur jauh sebaiknya tidak ditempatkan di dekat regulator panas? Jawaban: mencegah gradien suhu asimetris pada pasangan diferensial.</p>
  <h4>Batas Cakupan</h4><p>Gunakan guard ring hanya pada jalur berimpedansi sangat tinggi.</p>
  <h4>Keterkaitan</h4><p>Relevan untuk papan antarmuka presisi tinggi.</p>
  <h4>Kesalahan umum</h4><p>Memisahkan jalur S+ lewat tepi atas PCB dan jalur S- lewat tepi bawah PCB sehingga membentuk loop penangkap derau besar.</p>
  </details>
  <details>
  <summary><h3>C. Strategi decoupling dan penyaringan rel catu analog</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan kombinasi kapasitor keramik dan ferrite bead untuk memurnikan AVDD.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun rangkaian filter pi (ferrite bead + kapasitor) pada rel catu sensor.</p>
  <h4>Poin bahasan</h4><p>SS49E (6 mA), MPX5010 (7 mA), dan HX711 (di bawah 1,5 mA) memiliki arus konsumsi rendah sehingga mudah diisolasi dari rel 5 V kotor dengan resistor kecil atau ferrite bead plus kapasitor 10 uF dan 100 nF. Sumber: Honeywell SS39ET/SS49E/SS59ET (https://prod-edam.honeywell.com/content/dam/honeywell-edam/sps/siot/ja/products/sensors/magnetic-sensors/linear-and-angle-sensor-ics/common/documents/sps-siot-ss39et-ss49e-ss59et-product-sheet-005850-3-en-ciid-50359.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Kapasitor 100 nF X7R harus dipasang sangat dekat dengan pasangan pin Vs-GND setiap IC.</p>
  <h4>Rumus &amp; prosedur</h4><p>Penurunan tegangan akibat resistor filter 10 ohm pada arus 7 mA hanya 70 mV (masih dalam toleransi 4,75-5,25 V).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ferrite bead dengan impedansi 600 ohm pada 100 MHz bersama kapasitor 100 nF meredam tajam derau switching di atas beberapa MHz. Latihan: mengapa regulator linear (LDO) lebih disukai untuk rel AVDD dibanding buck converter langsung? Jawaban: LDO memiliki riak keluaran jauh lebih rendah dan bebas harmonik switching.</p>
  <h4>Batas Cakupan</h4><p>Jika sumber utama berupa buck converter, gunakan buck ke 6 V lalu LDO noise rendah ke 5,0 V.</p>
  <h4>Keterkaitan</h4><p>Memperkuat desain antarmuka Bab 4, 12, dan 13.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan satu kapasitor besar 100 uF di dekat konektor daya saja tanpa 100 nF lokal di setiap chip.</p>
  </details>
  <details>
  <summary><h3>D. Manajemen daya untuk simpul sensor bertenaga baterai</h3></summary>
  <p><strong>Catatan:</strong> Mengoptimalkan duty cycle tidur (sleep) untuk memperpanjang umur baterai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung arus rata-rata sistem sensor gabungan dengan periode aktif dan tidur.</p>
  <h4>Poin bahasan</h4><p>HX711 memiliki arus mode power-down di bawah 1 uA. Untuk SS49E (6 mA) dan MPX5010 (7 mA), memutus daya melalui MOSFET high-side saat tidak mengukur menghemat energi drastis. Sumber: Avia Semiconductor HX711 (https://cdn.sparkfun.com/datasheets/Sensors/ForceFlex/hx711_english.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Arus rata-rata: I_avg = (I_aktif * t_aktif + I_tidur * t_tidur) / (t_aktif + t_tidur).</p>
  <h4>Rumus &amp; prosedur</h4><p>Umur baterai (jam) ≈ Kapasitas (mAh) * 0,8 / I_avg (mA).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sensor membaca selama 0,2 s tiap 10 s (duty cycle 2 persen) pada I_aktif = 10 mA dan I_tidur = 0,02 mA menghasilkan I_avg = 0,2 + 0,0196 = 0,22 mA. Pada baterai 2000 mAh, umur kerja ≈ 7270 jam (~10 bulan). Latihan: berapa I_avg jika waktu tidur hanya 0,8 s? Jawaban: sekitar 2,02 mA.</p>
  <h4>Batas Cakupan</h4><p>Pastikan ada waktu pemanasan (stabilisasi) yang cukup setelah catu daya sensor diaktifkan sebelum sampel pertama diambil.</p>
  <h4>Keterkaitan</h4><p>Diperlukan untuk aplikasi pemantauan level air atau timbangan nirkabel.</p>
  <h4>Kesalahan umum</h4><p>Langsung membaca tegangan ADC 10 us setelah MOSFET daya dihidupkan padahal filter RC dan IC belum stabil.</p>
  </details>
  <details>
  <summary><h3>E. Proteksi ESD dan polaritas terbalik pada konektor eksternal</h3></summary>
  <p><strong>Catatan:</strong> Melindungi sensor dari pelepasan muatan statis dan kesalahan pemasangan kabel teknisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menambahkan dioda TVS, resistor seri pembatas, dan dioda Schottky atau MOSFET proteksi.</p>
  <h4>Poin bahasan</h4><p>Kabel sensor yang memanjang ke luar kotak rentan tersentuh manusia (ESD) atau terpasang terbalik; batas absolut SS49E hanya -0,5 V hingga 8,0 V sehingga proteksi konektor wajib dipasang. Sumber: Honeywell SS39ET/SS49E/SS59ET (https://prod-edam.honeywell.com/content/dam/honeywell-edam/sps/siot/ja/products/sensors/magnetic-sensors/linear-and-angle-sensor-ics/common/documents/sps-siot-ss39et-ss49e-ss59et-product-sheet-005850-3-en-ciid-50359.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>TVS bidirectional berkapasitansi rendah menjepit pulsa tegangan tinggi ke nilai aman tanpa membebani sinyal DC.</p>
  <h4>Rumus &amp; prosedur</h4><p>Resistor seri 100 ohm hingga 1 kOhm membatasi arus kejut menuju dioda klem internal chip.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tegangan baterai 5 V terpasang terbalik akan tertahan dioda Schottky seri (drop 0,3 V pada 10 mA) sehingga V_sensor tetap 0 V, bukan -5 V. Latihan: mengapa drop dioda seri harus dihindari jika sensor harus ratiometrik terhadap catu MCU? Jawaban: gunakan proteksi MOSFET P-channel dengan drop hanya milivolt.</p>
  <h4>Batas Cakupan</h4><p>Periksa bahwa kapasitansi TVS tidak merusak respon sinyal AC bila digunakan pada sistem cepat.</p>
  <h4>Keterkaitan</h4><p>Standar keandalan produk siap rilis di Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan TVS di dekat pin chip jauh dari konektor sehingga pulsa ESD tetap menyebar ke jalur PCB.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Metodologi Pengujian, Kalibrasi Akhir, dan Analisis Ketidakpastian</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penyusunan protokol validasi akhir dan perhitungan ketidakpastian pengukuran untuk seluruh keluarga sensor dalam buku.</p>
  <details>
  <summary><h3>A. Kalibrasi multipoint dan regresi kuadrat terkecil (least-squares)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan kemiringan dan offset terbaik dari beberapa titik data terukur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung parameter regresi linear (m, c) dan koefisien determinasi R^2.</p>
  <h4>Poin bahasan</h4><p>Penggunaan minimal lima titik kalibrasi meredam galat acak per titik dibanding metode dua titik sederhana dan memungkinkan deteksi langsung adanya kelengkungan non-linearitas. Sumber: NXP MPX5010 (https://www.mouser.com/datasheet/2/302/MPX5010-3139395.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Model y = m * x + c; residu adalah selisih nilai terukur terhadap garis regresi (r_i = y_i - (m*x_i + c)).</p>
  <h4>Rumus &amp; prosedur</h4><p>m = (N*sum(xy) - sum(x)*sum(y)) / (N*sum(x^2) - (sum(x))^2); c = (sum(y) - m*sum(x)) / N.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika residu maksimum pada MPX5010 adalah 0,04 kPa dari rentang 10 kPa, maka non-linearitas adalah 0,4 persen FS. Latihan: apa makna residu yang membentuk pola melengkung (U-shape)? Jawaban: hubungan fisik bersifat non-linear sehingga diperlukan polinomial orde 2 atau LUT.</p>
  <h4>Batas Cakupan</h4><p>Lakukan pengukuran titik referensi dalam urutan acak maupun naik-turun untuk mengungkap drift dan histeresis.</p>
  <h4>Keterkaitan</h4><p>Melengkapi kalibrasi dua titik Bab 6 dan Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menilai kualitas kalibrasi hanya dari R^2 = 0,999 tanpa memeriksa plot residu aktual.</p>
  </details>
  <details>
  <summary><h3>B. Penyebaran ketidakpastian (uncertainty propagation / RSS)</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan galat komponen (sensor, referensi, penguat, ADC) menjadi satu angka kepercayaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung ketidakpastian gabungan u_c dan ketidakpastian diperluas U (k = 2).</p>
  <h4>Poin bahasan</h4><p>Untuk sumber galat saling bebas (independen), metode akar jumlah kuadrat (RSS) memberikan estimasi realistis dibanding penjumlahan kasus terburuk murni. Sumber: Texas Instruments INA128 (https://www.ti.com/lit/ds/symlink/ina128.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>u_c = sqrt(u_1^2 + u_2^2 + ... + u_n^2); ketidakpastian diperluas U = k * u_c (k = 2 untuk tingkat kepercayaan ~95 persen).</p>
  <h4>Rumus &amp; prosedur</h4><p>Satukan semua komponen galat ke dalam satuan yang sama (misal mV atau persen FS) sebelum dijumlahkan secara kuadratik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tiga sumber galat masing-masing 0,3 persen, 0,4 persen, dan 0,2 persen FS menghasilkan u_c = sqrt(0,09 + 0,16 + 0,04) = 0,539 persen FS; U(k=2) ≈ 1,08 persen FS. Latihan: mana komponen paling dominan? Jawaban: 0,4 persen FS (upaya perbaikan harus difokuskan di sana).</p>
  <h4>Batas Cakupan</h4><p>Gunakan penjumlahan absolut konservatif hanya bila sumber galat berkorelasi penuh.</p>
  <h4>Keterkaitan</h4><p>Standar dokumentasi spesifikasi teknis produk akhir.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan nilai persen dan nilai absolut (misal mV) secara langsung tanpa konversi satuan.</p>
  </details>
  <details>
  <summary><h3>C. Uji repeatabilitas dan reproduksibilitas (R&amp;R) dasar</h3></summary>
  <p><strong>Catatan:</strong> Membedakan variasi akibat alat/sensor dari variasi akibat operator atau pemasangan ulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung simpangan baku sampel dari pengulangan uji yang sama.</p>
  <h4>Poin bahasan</h4><p>Repeatabilitas diukur dengan membebani sensor secara identik berulang kali pada kondisi tetap; reproduksibilitas membandingkan hasil saat pemasangan dilakukan ulang atau oleh operator berbeda. Sumber: Avia Semiconductor HX711 (https://cdn.sparkfun.com/datasheets/Sensors/ForceFlex/hx711_english.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Simpangan baku sampel s = sqrt(sum((x_i - x_rata)^2) / (n - 1)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kriteria awal baik jika variasi R&amp;R kurang dari 10 persen toleransi yang disyaratkan aplikasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lima kali penimbangan beban 100 g memberi 100,0; 100,2; 99,9; 100,1; 100,0 g (rata-rata 100,04 g, s ≈ 0,114 g). Latihan: berapa kisaran ±2s dari contoh tersebut? Jawaban: ±0,23 g.</p>
  <h4>Batas Cakupan</h4><p>Uji minimal dilakukan setelah waktu pemanasan elektronik (warm-up) sekitar 5-10 menit.</p>
  <h4>Keterkaitan</h4><p>Digunakan untuk menjamin konsistensi jalur perakitan.</p>
  <h4>Kesalahan umum</h4><p>Menganggap galat tunggal besar berasal dari kerusakan sensor padahal disebabkan ketidakstabilan penjepit mekanis.</p>
  </details>
  <details>
  <summary><h3>D. Uji kejut termal dan stabilitas jangka panjang (soak test)</h3></summary>
  <p><strong>Catatan:</strong> Mengamati hanyutan titik nol selama berjam-jam pada beberapa temperatur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang pencatatan data otomatis (data logging) selama 24 jam pada beban nol.</p>
  <h4>Poin bahasan</h4><p>Soak test mengungkap masalah halus seperti relaksasi perekat strain gauge, drift regulator tegangan, atau kebocoran mikro tabung pneumatik. Sumber: NXP MPX5010 (https://www.mouser.com/datasheet/2/302/MPX5010-3139395.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Drift nol dinyatakan dalam satuan ukur per jam atau persen FS per 24 jam.</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat pembacaan sensor sekaligus suhu lingkungan secara berkala setiap 1-10 menit.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila load cell 10 kgf bergeser 0,5 g saat suhu ruang naik 5 C, sensitivitas termal aktual adalah 0,1 g/C (0,001 persen FS/C). Latihan: mengapa mencatat suhu wajib dilakukan saat soak test? Jawaban: agar drift akibat suhu ruang bisa dipisahkan dari drift penuaan murni.</p>
  <h4>Batas Cakupan</h4><p>Hindari aliran angin langsung dari AC ke arah sensor selama soak test.</p>
  <h4>Keterkaitan</h4><p>Menutup kesenjangan antara uji meja singkat dan kinerja lapangan.</p>
  <h4>Kesalahan umum</h4><p>Mengakhiri validasi hanya dalam 30 detik setelah rangkaian pertama kali menyala.</p>
  </details>
  <details>
  <summary><h3>E. Penyusunan lembar spesifikasi teknis (datasheet internal)</h3></summary>
  <p><strong>Catatan:</strong> Merangkum seluruh hasil karakterisasi menjadi satu dokumen acuan produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyajikan parameter kunci produk sensor dengan definisi kondisi uji jelas.</p>
  <h4>Poin bahasan</h4><p>Datasheet internal wajib mencantumkan: rentang ukur, tegangan catu, arus maksimum, sensitivitas, akurasi, linearitas, histeresis, drift suhu, waktu respons, dan batas lingkungan. Sumber: Honeywell SS39ET/SS49E/SS59ET (https://prod-edam.honeywell.com/content/dam/honeywell-edam/sps/siot/ja/products/sensors/magnetic-sensors/linear-and-angle-sensor-ics/common/documents/sps-siot-ss39et-ss49e-ss59et-product-sheet-005850-3-en-ciid-50359.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap angka spesifikasi harus disertai kondisi uji eksplisit (misal Vs = 5,0 V, T_A = 25 C).</p>
  <h4>Rumus &amp; prosedur</h4><p>Sertakan pula catatan penyangkalan batas media (misal udara kering untuk MPX5010).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tertulis 'Akurasi ±0,5 persen FS @ 25 C setelah kalibrasi nol', bukan sekadar 'sangat akurat'. Latihan: mengapa satuan dan kondisi suhu wajib berdampingan? Jawaban: agar klaim dapat diuji ulang secara objektif.</p>
  <h4>Batas Cakupan</h4><p>Jangan menyalin mentah angka sensor telanjang menjadi angka sistem tanpa memperhitungkan galat mekanis dan penguat.</p>
  <h4>Keterkaitan</h4><p>Diperlukan sebelum produksi massal dan dokumentasi pengguna.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan istilah pemasaran kabur tanpa batas numerik terukur.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Integrasi Sistem Tertanam dan Arsitektur Firmware Akuisisi</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum pola arsitektur perangkat lunak mikrokontroler untuk membaca sensor Hall, tekanan, dan gaya secara deterministik.</p>
  <details>
  <summary><h3>A. Mesin keadaan (state machine) akuisisi non-blocking</h3></summary>
  <p><strong>Catatan:</strong> Menghindari penggunaan fungsi delay() panjang yang membekukan sistem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang penjadwalan pembacaan berbasis timer untuk banyak sensor sekaligus.</p>
  <h4>Poin bahasan</h4><p>Dalam sistem gabungan, SS49E dan MPX5010 dapat dicuplik tiap 10 ms lewat ADC internal, sementara HX711 diperiksa status kesiapan DOUT tiap kali bernilai LOW tanpa menunggu aktif (blocking wait). Sumber: Avia Semiconductor HX711 (https://cdn.sparkfun.com/datasheets/Sensors/ForceFlex/hx711_english.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>State machine membagi siklus menjadi: IDLE -&gt; TRIGGER_READ -&gt; FILTER -&gt; CONVERT -&gt; DIAGNOSTIC.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan variabel cap waktu (millis/micros) untuk menentukan kapan transisi state berikutnya terjadi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada HX711 10 SPS, 99 persen waktu CPU bebas dipakai untuk komunikasi layar, log data, atau kontrol motor. Latihan: mengapa polling pin DOUT non-blocking lebih aman? Jawaban: bila modul HX711 terputus, program utama tidak macet selamanya.</p>
  <h4>Batas Cakupan</h4><p>Tambahkan penghitung timeout untuk mendeteksi modul sensor yang tidak merespons.</p>
  <h4>Keterkaitan</h4><p>Mendukung integrasi sistem terpadu Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Memakai while(digitalRead(DOUT) == HIGH); tanpa batas timeout sehingga sistem hang saat kabel putus.</p>
  </details>
  <details>
  <summary><h3>B. Penyaringan berlapis: median untuk lonjakan dan IIR untuk kehalusan</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan penolakan outlier impulsif dan tapis eksponensial hemat memori.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan filter median 3 atau 5 titik diikuti filter IIR orde satu.</p>
  <h4>Poin bahasan</h4><p>Filter median sangat efektif menghapus lonjakan tunggal (spike) akibat percikan listrik atau gangguan kontak, sementara filter IIR hanya memerlukan satu variabel status dan ringan dihitung di MCU 8-bit. Sumber: Honeywell SS39ET/SS49E/SS59ET (https://prod-edam.honeywell.com/content/dam/honeywell-edam/sps/siot/ja/products/sensors/magnetic-sensors/linear-and-angle-sensor-ics/common/documents/sps-siot-ss39et-ss49e-ss59et-product-sheet-005850-3-en-ciid-50359.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Filter median mengurutkan N sampel terakhir lalu mengambil nilai tengahnya; IIR: y[n] = alpha * x[n] + (1 - alpha) * y[n-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Konstanta waktu IIR: tau ≈ T_s * (1 - alpha) / alpha.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan T_s = 100 ms dan alpha = 0,2, diperoleh tau ≈ 0,4 s; lonjakan tunggal 100 g yang masuk ke median-5 langsung terbuang sempurna. Latihan: apa efek jika alpha diperkecil menjadi 0,05? Jawaban: keluaran jauh lebih halus namun respons melambat (tau ≈ 1,9 s).</p>
  <h4>Batas Cakupan</h4><p>Atur alpha lebih besar saat mendeteksi perubahan cepat (filter adaptif) bila aplikasi memerlukan respons gesit.</p>
  <h4>Keterkaitan</h4><p>Melengkapi teknik filter digital Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menumpuk rata-rata bergerak sangat besar yang menelan lonjakan sekaligus membuat bacaan lambat.</p>
  </details>
  <details>
  <summary><h3>C. Penyimpanan parameter kalibrasi di memori non-volatil (EEPROM/Flash)</h3></summary>
  <p><strong>Catatan:</strong> Menjaga konstanta offset dan skala tetap tersimpan setelah listrik padam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun struktur data kalibrasi lengkap dengan nomor versi dan checksum CRC.</p>
  <h4>Poin bahasan</h4><p>Nilai kalibrasi unik tiap unit sensor (V_null SS49E, auto-zero MPX5010, dan K_scale HX711) wajib disimpan bersama penanda integritas agar firmware mendeteksi memori korup. Sumber: Avia Semiconductor HX711 (https://cdn.sparkfun.com/datasheets/Sensors/ForceFlex/hx711_english.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Checksum atau CRC memastikan data kalibrasi tidak rusak akibat kegagalan daya saat penulisan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Struktur: struct CalData { uint32_t magic; float offset; float scale; uint16_t crc; };</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat boot, firmware menghitung ulang CRC; jika tidak cocok, muat nilai default aman dan nyalakan bendera peringatan butuh kalibrasi. Latihan: mengapa menulis ulang EEPROM setiap siklus pembacaan berbahaya? Jawaban: siklus tulis EEPROM terbatas (misal 100.000 kali) sehingga memori akan cepat rusak.</p>
  <h4>Batas Cakupan</h4><p>Tulis EEPROM hanya saat pengguna selesai menjalankan perintah kalibrasi.</p>
  <h4>Keterkaitan</h4><p>Terkait prosedur kalibrasi Bab 6, 15, dan 17.</p>
  <h4>Kesalahan umum</h4><p>Menyimpan data kalibrasi tanpa nilai magic/checksum sehingga byte kosong 0xFF dibaca sebagai NaN atau angka liar.</p>
  </details>
  <details>
  <summary><h3>D. Format telemetri terstruktur dan pencatatan waktu</h3></summary>
  <p><strong>Catatan:</strong> Menyiapkan keluaran data CSV/JSON yang rapi untuk analisis di komputer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang baris log yang memuat cap waktu, nilai mentah, nilai terkalibrasi, suhu, dan status diagnostik.</p>
  <h4>Poin bahasan</h4><p>Menyimpan nilai mentah (ADC count) di samping nilai teknik (Gauss, kPa, atau gram) memudahkan proses kalibrasi ulang dan pelacakan masalah di kemudian hari. Sumber: NXP MPX5010 (https://www.mouser.com/datasheet/2/302/MPX5010-3139395.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Status bitfield ringkas (misal 0 = OK, 1 = OVER_RANGE, 2 = TIMEOUT, 4 = LOW_SUP) mempermudah skrip pemantauan otomatis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Contoh baris CSV: timestamp_ms,raw_counts,value_unit,temp_c,status_flags.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 12500,335120,500.24,26.5,0 mudah diimpor ke spreadsheet atau skrip Python untuk uji regresi. Latihan: mengapa menyertakan nilai mentah itu penting? Jawaban: memungkinkan perbaikan koefisien kalibrasi secara offline tanpa mengulang pengujian fisik.</p>
  <h4>Batas Cakupan</h4><p>Pastikan kecepatan baud serial cukup tinggi agar pencatatan tidak memperlambat siklus sampling.</p>
  <h4>Keterkaitan</h4><p>Mendukung verifikasi soak test Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Hanya mencatat angka terkonversi yang sudah dibulatkan sehingga jejak masalah tersembunyi.</p>
  </details>
  <details>
  <summary><h3>E. Strategi fail-safe dan penanganan pemulihan gangguan</h3></summary>
  <p><strong>Catatan:</strong> Menjamin perangkat bertindak aman saat sensor gagal di lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan keadaan aman (safe state) untuk aktuator apabila sensor terputus atau jenuh.</p>
  <h4>Poin bahasan</h4><p>Baik untuk sensor posisi SS49E, tekanan MPX5010, maupun load cell HX711, perangkat lunak wajib memvalidasi kelayakan sinyal sebelum memerintahkan aksi fisik. Sumber: Honeywell SS39ET/SS49E/SS59ET (https://prod-edam.honeywell.com/content/dam/honeywell-edam/sps/siot/ja/products/sensors/magnetic-sensors/linear-and-angle-sensor-ics/common/documents/sps-siot-ss39et-ss49e-ss59et-product-sheet-005850-3-en-ciid-50359.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Watchdog timer mereset mikrokontroler jika loop utama macet; safe state mematikan aktuator atau menyalakan alarm.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan ambang waktu bertahan (fault persistence) misalnya 3-5 sampel berturut-turut untuk menghindari alarm palsu akibat satu spike.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika tekanan terukur berada di bawah 0,05 V selama 5 sampel berturut-turut (kabel MPX5010 putus), matikan pompa secara otomatis dan laporkan kode kesalahan. Latihan: mengapa tidak langsung mematikan pompa pada 1 sampel anomali? Jawaban: mencegah penghentian tidak perlu akibat derau transien sesaat.</p>
  <h4>Batas Cakupan</h4><p>Merupakan keamanan operasional dasar perangkat lunak, bukan pengganti interlock perangkat keras kritis.</p>
  <h4>Keterkaitan</h4><p>Diperkuat pada studi kasus terpadu Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Menghidupkan pompa atau motor maksimum saat nilai sensor terbaca nol akibat kabel putus.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Keandalan, Pemecahan Masalah, dan Diagnostik Lapangan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan panduan sistematis mengidentifikasi gejala kerusakan pada sensor Hall, tekanan piezoresistif, dan jembatan regangan.</p>
  <details>
  <summary><h3>A. Pohon diagnosis untuk pembacaan stuck, melayang, atau berisik</h3></summary>
  <p><strong>Catatan:</strong> Menentukan lokasi gangguan secara cepat dengan multimeter dan osiloskop.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memisahkan masalah sensor, pengkabelan, catu daya, dan perangkat lunak dalam beberapa langkah.</p>
  <h4>Poin bahasan</h4><p>Gejala umum: pembacaan macet di 0 V atau Vs (kabel putus/korsleting), melayang lambat (suhu/kelembapan/creep), atau melonjak acak (derau catu/ground/EMI). Sumber: Honeywell SS39ET/SS49E/SS59ET (https://prod-edam.honeywell.com/content/dam/honeywell-edam/sps/siot/ja/products/sensors/magnetic-sensors/linear-and-angle-sensor-ics/common/documents/sps-siot-ss39et-ss49e-ss59et-product-sheet-005850-3-en-ciid-50359.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Isolasi blok: ukur tegangan suplai sensor dahulu, lalu ukur tegangan keluaran langsung di kaki sensor sebelum masuk filter/ADC.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan uji cepat: 1) V_sup, 2) V_out tanpa beban, 3) V_out di pin ADC, 4) nilai mentah firmware.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: SS49E menghasilkan 2,50 V normal di pinnya tetapi ADC membaca 0 V; masalah pasti terletak di jalur antara sensor dan pin ADC (solder dingin atau jalur putus). Latihan: jika HX711 terus mengembalikan nilai 0 atau -1, apa langkah pertama? Jawaban: periksa catu DVDD/AVDD dan apakah pin DOUT pernah turun ke LOW.</p>
  <h4>Batas Cakupan</h4><p>Gunakan probe tegangan impedansi tinggi agar tidak membebani sensor saat mengukur.</p>
  <h4>Keterkaitan</h4><p>Menggunakan pengetahuan dasar rangkaian di Bab 3, 9, 12, dan 13.</p>
  <h4>Kesalahan umum</h4><p>Langsung mengganti IC sensor sebelum memeriksa kestabilan tegangan catu dan kontinuitas kabel.</p>
  </details>
  <details>
  <summary><h3>B. Analisis kegagalan khusus sensor Hall (demagnetisasi dan pergeseran mekanis)</h3></summary>
  <p><strong>Catatan:</strong> Mengenali faktor mekanis dan termal yang mengubah sinyal Hall meski IC sehat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendeteksi apakah penurunan sensitivitas disebabkan oleh magnet yang melemah atau celah udara membesar.</p>
  <h4>Poin bahasan</h4><p>Magnet neodymium standar kehilangan gaya magnetnya bila dipanaskan di atas suhu Curie/kerja maksimumnya (~80 C untuk kelas N), sementara SS49E sendiri tahan hingga 100 C. Sumber: Honeywell SS39ET/SS49E/SS59ET (https://prod-edam.honeywell.com/content/dam/honeywell-edam/sps/siot/ja/products/sensors/magnetic-sensors/linear-and-angle-sensor-ics/common/documents/sps-siot-ss39et-ss49e-ss59et-product-sheet-005850-3-en-ciid-50359.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Pergeseran mekanis bracket hanya 0,5 mm pada konfigurasi head-on sudah mengubah keluaran puluhan persen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi cepat: dekatkan magnet uji referensi standar ke permukaan SS49E untuk memastikan respons IC normal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila IC merespons normal pada magnet referensi tetapi sinyal kecil pada magnet terpasang, periksa celah udara dan riwayat suhu magnet. Latihan: mengapa baut baja di sekitar magnet dapat mengubah titik nol? Jawaban: menarik dan membelokkan garis fluks magnet.</p>
  <h4>Batas Cakupan</h4><p>Pilih kelas magnet tahan suhu lebih tinggi (misal grade H atau SH) untuk lingkungan motor.</p>
  <h4>Keterkaitan</h4><p>Terkait desain mekanik Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menyalahkan drift IC SS49E ketika penyebab sebenarnya adalah demagnetisasi parsial magnet permanen.</p>
  </details>
  <details>
  <summary><h3>C. Analisis kegagalan khusus strain gauge dan load cell</h3></summary>
  <p><strong>Catatan:</strong> Mendiagnosis putusnya grid, kebocoran isolasi, dan kerusakan akibat beban lebih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memakai tes rasio jembatan dan isolasi bodi untuk menilai kesehatan load cell.</p>
  <h4>Poin bahasan</h4><p>Jika titik nol bergeser jauh dan tidak bisa kembali (zero shift permanen lebih dari 10 persen), balok logam load cell kemungkinan besar mengalami deformasi plastis akibat beban kejut. Sumber: Avia Semiconductor HX711 (https://cdn.sparkfun.com/datasheets/Sensors/ForceFlex/hx711_english.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Tes nol mV/V: bagi tegangan S+-S- terukur tanpa beban dengan V_exc; bandingkan terhadap batas nominal datasheet (biasanya di bawah ±0,05 mV/V).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tes tahanan isolasi: tahanan antara tiap kabel dan bodi logam harus bernilai sangat tinggi (megaohm hingga gigaohm).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: load cell 2 mV/V pada 5 V tanpa beban terbaca 6,5 mV (1,3 mV/V); ini jauh di luar batas wajar dan menandakan balok bengkok atau lengan rusak. Latihan: apa dampak kelembapan merembes ke lem gauge? Jawaban: tahanan isolasi turun dan bacaan merayap liar.</p>
  <h4>Batas Cakupan</h4><p>Jangan membuka penutup silikon pelindung pabrikan kecuali untuk keperluan analisis kerusakan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemeriksaan kabel Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Memaksa firmware melakukan tare terhadap load cell yang sudah bengkok parah sehingga rentang positif cepat jenuh.</p>
  </details>
  <details>
  <summary><h3>D. Analisis kegagalan khusus sensor tekanan piezoresistif MPX</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi sumbatan port, pecahnya diafragma akibat overpressure, dan kerusakan media.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan kerusakan elektronik dari kebocoran pneumatik pada sistem selang.</p>
  <h4>Poin bahasan</h4><p>Jika MPX5010 tetap mengeluarkan tegangan ~0,2 V saat diberi tekanan penuh, periksa apakah selang bocor, terlipat, atau port tersumbat. Bila keluaran tertahan di 0 V atau 4,9 V terus-menerus, die kemungkinan rusak. Sumber: NXP MPX5010 (https://www.mouser.com/datasheet/2/302/MPX5010-3139395.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Uji kebocoran: tekan sistem hingga nilai tertentu, tutup katup, dan amati apakah tekanan turun perlahan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika tekanan turun tanpa beban berubah, kebocoran berada pada sambungan selang atau port; jika konstan, sensor stabil.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tekanan 5 kPa turun ke 4,2 kPa dalam 10 detik saat katup ditutup menandakan kebocoran halus di fitting selang. Latihan: mengapa cairan kimia tidak disarankan untuk MPX5010 standar? Jawaban: melarutkan gel fluorosilikon dan mengkorosi ikatan kawat internal.</p>
  <h4>Batas Cakupan</h4><p>Selalu periksa batas tekanan maksimum mutlak sebelum pengujian pneumatik.</p>
  <h4>Keterkaitan</h4><p>Melengkapi panduan pemasangan Bab 13 dan 14.</p>
  <h4>Kesalahan umum</h4><p>Meniupkan udara bertekanan kompresor tinggi (ratusan kPa) langsung ke MPX5010 yang hanya berkapasitas 10 kPa.</p>
  </details>
  <details>
  <summary><h3>E. Rencana pemeliharaan preventif dan jadwal kalibrasi ulang</h3></summary>
  <p><strong>Catatan:</strong> Menentukan interval pengecekan berdasarkan tingkat kekritisan aplikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun jadwal inspeksi visual, pengecekan titik nol, dan kalibrasi tahunan.</p>
  <h4>Poin bahasan</h4><p>Sensor industri yang mengalami siklus mekanis jutaan kali, perubahan suhu tajam, atau getaran perlu pemeriksaan zero dan span berkala agar keandalan data tetap terjaga. Sumber: Honeywell SS39ET/SS49E/SS59ET (https://prod-edam.honeywell.com/content/dam/honeywell-edam/sps/siot/ja/products/sensors/magnetic-sensors/linear-and-angle-sensor-ics/common/documents/sps-siot-ss39et-ss49e-ss59et-product-sheet-005850-3-en-ciid-50359.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Interval kalibrasi ulang dapat diperpanjang atau diperpendek berdasarkan tren drift historis yang tercatat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Simpan catatan riwayat koreksi offset dan gain tiap jadwal kalibrasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika setelah 6 bulan pergeseran faktor skala kurang dari 0,1 persen, interval kalibrasi dapat dinaikkan menjadi 12 bulan. Latihan: sebutkan satu hal mekanis yang perlu dicek saat pemeliharaan sensor tekanan! Jawaban: kondisi selang, retak, dan adanya kondensat air.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada aplikasi komersial/hobi dan industri ringan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi siklus hidup desain sensor.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan perangkat terpasang bertahun-tahun tanpa pernah membandingkannya dengan beban atau tekanan referensi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 20: Studi Kasus Terpadu: Perancangan Sistem Sensor Multi-Modal</h2></summary>
<p><strong>Catatan:</strong> Bab penutup memandu perancangan menyeluruh sebuah meja uji (test rig) yang menggabungkan Hall position sensor, tekanan piezoresistif, dan load cell dalam satu platform.</p>
  <details>
  <summary><h3>A. Spesifikasi kebutuhan dan arsitektur blok sistem terpadu</h3></summary>
  <p><strong>Catatan:</strong> Menentukan target rentang ukur, ketelitian, laju sampel, dan antarmuka pengguna.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun blok diagram sistem dari tiga jenis sensor menuju satu mikrokontroler.</p>
  <h4>Poin bahasan</h4><p>Meja uji aktuator pneumatik mini ini memantau: 1) posisi langkah silinder menggunakan SS49E (slide-by), 2) tekanan suplai udara menggunakan MPX5050 (0-50 kPa) atau MPX5010 untuk ruang sensitif, dan 3) gaya dorong ujung silinder menggunakan load cell + HX711. Sumber: NXP MPX5010 (https://www.mouser.com/datasheet/2/302/MPX5010-3139395.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Ketiga sensor disinkronkan pada satu cap waktu (timestamp) untuk memplot kurva Gaya vs Posisi vs Tekanan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Anggaran arus sensor: SS49E (6 mA typ) + MPX5010 (7 mA typ) + HX711 (1,5 mA max) = ~14,5 mA typ (aman pada rel regulator 5 V terpisah).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan anggaran arus maks 25 mA untuk ketiga sensor, LDO 5 V berkapasitas 150 mA sangat lega dan dingin. Latihan: mengapa ketiganya memakai rel 5 V analog terfilter yang sama? Jawaban: memastikan sifat ratiometrik selaras dan bebas derau digital.</p>
  <h4>Batas Cakupan</h4><p>MEMS accelerometer sengaja tidak dimasukkan karena di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menyatukan seluruh materi dari Bab 1 hingga Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan seluruh sensor dan katup solenoida pada satu jalur catu daya tanpa pemisahan filter.</p>
  </details>
  <details>
  <summary><h3>B. Integrasi skematik, alokasi pin, dan proteksi konektor</h3></summary>
  <p><strong>Catatan:</strong> Merangkum desain kelistrikan masing-masing kanal secara harmonis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuat daftar pemetaan pin (pin mapping) lengkap antara ketiga sensor dan MCU.</p>
  <h4>Poin bahasan</h4><p>Kanal 1 (SS49E) masuk ke ADC0 melalui RC 1 kOhm/100 nF; Kanal 2 (MPX5010) masuk ke ADC1 melalui RC 1 kOhm/100 nF; Kanal 3 (HX711) terhubung ke dua pin GPIO digital (DOUT dan PD_SCK). Sumber: Honeywell SS39ET/SS49E/SS59ET (https://prod-edam.honeywell.com/content/dam/honeywell-edam/sps/siot/ja/products/sensors/magnetic-sensors/linear-and-angle-sensor-ics/common/documents/sps-siot-ss39et-ss49e-ss59et-product-sheet-005850-3-en-ciid-50359.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Gunakan konektor berkunci (keyed connector) yang berbeda jumlah pinnya agar kabel tidak dapat tertukar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Konektor 3-pin untuk SS49E, 3-pin beda posisi/warna untuk MPX5010, dan 4-pin untuk load cell.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada catu 3,3 V MCU, ADC0 dan ADC1 dilengkapi pembagi presisi 10 kOhm / 18 kOhm (faktor 0,643) sehingga tegangan 4,7 V maksimum MPX5010 aman di 3,02 V. Latihan: berapa tegangan maksimum SS49E (4,05 V) setelah pembagi tersebut? Jawaban: 2,60 V.</p>
  <h4>Batas Cakupan</h4><p>Pasang TVS di setiap konektor eksternal dan pastikan bidang ground analog bertemu ground digital di satu titik.</p>
  <h4>Keterkaitan</h4><p>Menerapkan prinsip tata letak Bab 4 dan Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Memakai konektor identik tanpa label sehingga sensor posisi dan tekanan dapat tertukar saat perakitan.</p>
  </details>
  <details>
  <summary><h3>C. Urutan kalibrasi terpadu dan pengujian silang fisik</h3></summary>
  <p><strong>Catatan:</strong> Memastikan konsistensi ketiga satuan ukur sebelum uji coba sebenarnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memvalidasi hukum fisika F_teori = P * A_piston menggunakan data gabungan tekanan dan gaya.</p>
  <h4>Poin bahasan</h4><p>Uji silang (cross-check) paling kuat adalah membandingkan gaya ukur load cell terhadap perkalian tekanan MPX dan luas penampang piston silinder. Selisih keduanya mengungkap besarnya gesekan seal mekanis. Sumber: Avia Semiconductor HX711 (https://cdn.sparkfun.com/datasheets/Sensors/ForceFlex/hx711_english.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>F_teori = P(Pa) * (pi * D^2 / 4); gaya gesekan F_gesek = F_teori - F_ukur.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah urutan: 1) tare/auto-zero semua kanal, 2) kalibrasi posisi SS49E dengan jangka sorong, 3) verifikasi MPX dengan manometer, 4) kalibrasi load cell dengan massa standar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: silinder diameter D = 20 mm (A = 3,14e-4 m^2) pada tekanan P = 10 kPa (10.000 Pa) menghasilkan F_teori = 3,14 N; bila load cell membaca 2,85 N, gaya gesekan statis diperkirakan 0,29 N. Latihan: jika F_ukur = 3,5 N pada P = 10 kPa, apa indikasinya? Jawaban: ada kesalahan kalibrasi pada MPX atau load cell karena gaya dorong melebihi batas teoritis.</p>
  <h4>Batas Cakupan</h4><p>Selalu periksa bahwa silinder bergerak lambat agar gaya inersia tidak mengacaukan uji statis.</p>
  <h4>Keterkaitan</h4><p>Puncak penerapan analisis ketidakpastian Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan uji integrasi tanpa menguji silang konsistensi fisis antar sensor.</p>
  </details>
  <details>
  <summary><h3>D. Pengolahan data firmware dan visualisasi kurva real-time</h3></summary>
  <p><strong>Catatan:</strong> Menyelaraskan laju sampling berbeda antara sensor analog dan HX711.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun format log tersinkronisasi untuk analisis pasca-uji.</p>
  <h4>Poin bahasan</h4><p>Dengan menggunakan mode 80 SPS HX711 (12,5 ms), setiap kali data gaya baru siap, MCU sekaligus mengambil bacaan posisi SS49E dan tekanan MPX sehingga ketiga parameter memiliki cap waktu sama. Sumber: Avia Semiconductor HX711 (https://cdn.sparkfun.com/datasheets/Sensors/ForceFlex/hx711_english.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Pendekatan trigger-by-HX711 menghasilkan data berirama konsisten tanpa perlu interpolasi waktu rumit.</p>
  <h4>Rumus &amp; prosedur</h4><p>Satu baris keluaran: t_ms,pos_mm,press_kpa,force_n,err_flag.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: selama langkah penuh 20 mm yang berlangsung 1 detik, sistem mengumpulkan ~80 titik kurva lengkap. Latihan: mengapa pengambilan ADC analog langsung saat DOUT turun LOW sangat efisien? Jawaban: seluruh pasangan sampel berada pada satu jendela waktu yang sama.</p>
  <h4>Batas Cakupan</h4><p>Jika memerlukan perekaman lebih cepat dari 80 Hz, ganti pengkondisi jembatan dengan INA128 + ADC cepat.</p>
  <h4>Keterkaitan</h4><p>Menerapkan state machine Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mencatat ketiga sensor secara asinkron tanpa cap waktu lalu membandingkannya berdasarkan nomor indeks baris.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi performa akhir dan daftar periksa kesiapan produksi</h3></summary>
  <p><strong>Catatan:</strong> Menutup proyek dengan audit menyeluruh terhadap keandalan, akurasi, dan dokumentasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi apakah prototipe memenuhi seluruh kriteria lulus sebelum direplikasi.</p>
  <h4>Poin bahasan</h4><p>Daftar periksa akhir meliputi: verifikasi batas cakupan (bebas accelerometer), validasi margin daya, uji diagnostik kabel putus pada ketiga sensor, kestabilan termal soak test, serta penyimpanan nilai kalibrasi ber-CRC. Sumber: Honeywell SS39ET/SS49E/SS59ET (https://prod-edam.honeywell.com/content/dam/honeywell-edam/sps/siot/ja/products/sensors/magnetic-sensors/linear-and-angle-sensor-ics/common/documents/sps-siot-ss39et-ss49e-ss59et-product-sheet-005850-3-en-ciid-50359.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Proyek dianggap siap produksi bila lulus uji R&amp;R, memiliki datasheet internal lengkap, dan seluruh temuan ketidaksesuaian telah ditutup.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kriteria umum: ketidakpastian diperluas U(k=2) sesuai toleransi aplikasi, dan tidak ada reset atau hang selama 24 jam uji kontinu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dokumentasi memuat berkas skematik, BOM dengan nomor komponen resmi (SS49E, MPX5010/MPX5050, INA128/HX711), dan tabel kalibrasi unit pertama. Latihan: sebutkan manfaat terbesar menyertakan datasheet resmi dalam arsip proyek! Jawaban: memudahkan pencarian komponen pengganti (second-source) bila stok utama kosong.</p>
  <h4>Batas Cakupan</h4><p>Menandai selesainya cakupan Sensor Semikonduktor: Hall Effect dan Piezoresistif pada Bidang 04 Kelistrikan.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan kuat untuk melanjutkan ke cabang dan rumpun berikutnya pada Bidang 04.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan pencatatan nomor revisi PCB dan parameter kalibrasi per unit saat diserahkan ke pengguna akhir.</p>
  </details>
</details>
