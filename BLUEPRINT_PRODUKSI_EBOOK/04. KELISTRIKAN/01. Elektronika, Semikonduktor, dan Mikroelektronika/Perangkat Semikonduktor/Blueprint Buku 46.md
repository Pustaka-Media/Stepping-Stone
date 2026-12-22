<h1>Optoelektronik: LED, Fotodioda, dan Optocoupler</h1>

<h2>Daftar Bab Buku 46</h2>

<p><strong>Batas Cakupan:</strong> LED (wavelength, Vf, current); fotodioda (reverse bias, photocurrent); optocoupler (isolation 5kV); optoisolator IC (4N25, PC817). TIDAK membahas OLED (dibahas di bidang 03 FISIKA, rumpun Fotonika dan Serat Optik).</p>

<p><strong>Sumber Utama:</strong> <a href="https://www.kingbrightusa.com/images/catalog/spec/wp7113id.pdf">Kingbright WP7113ID (Red GaAsP/GaP LED)</a>; <a href="https://www.kingbright.com/attachments/file/psearch/000/00/20160808bak/L-7113VBC-D(Ver.6B).pdf">Kingbright L-7113VBC-D (Blue InGaN LED)</a>; <a href="https://www.vishay.com/docs/81521/bpw34.pdf">Vishay BPW34/BPW34S Silicon PIN Photodiode</a>; <a href="https://look.ams-osram.com/m/65d547088a09187c/original/BPW-34.pdf">ams OSRAM BPW 34 Silicon PIN Photodiode</a>; <a href="https://global.sharp/products/device/lineup/data/pdf/datasheet/PC817XxNSZ1B_e.pdf">Sharp PC817XxNSZ1B Series</a>; <a href="https://www.vishay.com/docs/83725/4n25.pdf">Vishay 4N25/4N26/4N27/4N28 Optocoupler</a>.</p>

<details>
<summary><h2>Bab 1: Fondasi Optoelektronik Semikonduktor dan Spektrum Optik</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan peran konversi energi listrik ke foton dan sebaliknya pada perangkat semikonduktor diskret serta IC isolasi optik sebagai dasar pembacaan spesifikasi LED, fotodioda, dan optocoupler.</p>
  <details>
  <summary><h3>A. Ruang Lingkup Perangkat Optoelektronik Diskret</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada klasifikasi emitor, detektor, dan pasangan terkopel optik dalam rumpun perangkat semikonduktor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan fungsi dasar LED sebagai emitor, fotodioda sebagai detektor, dan optocoupler sebagai jembatan isolasi galvanis.</p>
  <h4>Poin bahasan</h4><p>Klasifikasi tiga kelompok komponen utama: LED (emisi foton), fotodioda PIN silikon (deteksi foton), dan optocoupler/optoisolator (transmisi sinyal melintasi penghalang dielektrik 5 kVrms). Perbandingan contoh industri: Kingbright WP7113ID (https://www.kingbrightusa.com/images/catalog/spec/wp7113id.pdf), Vishay BPW34 (https://www.vishay.com/docs/81521/bpw34.pdf), dan Sharp PC817X (https://global.sharp/products/device/lineup/data/pdf/datasheet/PC817XxNSZ1B_e.pdf). Sumber: Sharp PC817XxNSZ1B (https://global.sharp/products/device/lineup/data/pdf/datasheet/PC817XxNSZ1B_e.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Optoelektronik semikonduktor: konversi langsung antara pembawa muatan dan foton di sekitar sambungan PN/PIN; isolasi galvanis: ketiadaan jalur konduksi DC antara sisi input dan output.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi perangkat: (1) periksa fungsi (emisi/deteksi/isolasi); (2) catat parameter kunci (λp, Vf, IF untuk LED; λp, Idark, Vr untuk fotodioda; Viso, CTR untuk optocoupler); (3) cocokkan tegangan kerja sistem.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada modul catu daya switching 230 VAC, umpan balik sekunder ke primer membutuhkan isolasi 5 kVrms sehingga dipilih PC817X, bukan LED atau fotodioda terpisah. Latihan: Kelompokkan WP7113ID, BPW34, dan 4N25 berdasarkan peran emitor, detektor, atau kopel optik. Jawaban: WP7113ID = emitor; BPW34 = detektor; 4N25 = kopel optik/optoisolator.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup LED (panjang gelombang, Vf, arus), fotodioda (bias mundur, arus foto), optocoupler (isolasi 5 kV), serta IC optoisolator 4N25 dan PC817; TIDAK membahas OLED (dibahas di bidang 03 FISIKA, rumpun Fotonika dan Serat Optik). Fokus subbab ini pada peta klasifikasi umum; detail fisika pita energi dibahas di Bab 1B.</p>
  <h4>Keterkaitan</h4><p>Menjadi gerbang menuju seluruh Bab 2–20 pada Buku 46.</p>
  <h4>Kesalahan umum</h4><p>Menganggap optocoupler sama dengan transformator pulsa; optocoupler mentransmisikan sinyal DC melalui cahaya.</p>
  </details>
  <details>
  <summary><h3>B. Energi Foton, Panjang Gelombang, dan Celah Pita Semikonduktor</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan konstanta Planck, panjang gelombang puncak, dan energi celah pita bahan semikonduktor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung hubungan energi foton terhadap panjang gelombang emisi atau ambang serapan pada bahan LED dan fotodioda.</p>
  <h4>Poin bahasan</h4><p>Persamaan Planck-Einstein E = hc/λ; pendekatan praktis E(eV) ≈ 1240/λ(nm). Hubungan celah pita GaAsP/GaP merah (~627 nm pada WP7113ID, https://www.kingbrightusa.com/images/catalog/spec/wp7113id.pdf), InGaN biru (~465 nm pada L-7113VBC-D, https://www.kingbright.com/attachments/file/psearch/000/00/20160808bak/L-7113VBC-D(Ver.6B).pdf), dan silikon (Eg ≈ 1,12 eV, batas ~1100 nm pada BPW34, https://www.vishay.com/docs/81521/bpw34.pdf). Sumber: Vishay BPW34 (https://www.vishay.com/docs/81521/bpw34.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>E (eV): energi foton; h = 6,626×10⁻³⁴ J·s; c = 3×10⁸ m/s; λ (nm): panjang gelombang; Eg (eV): energi celah pita semikonduktor.</p>
  <h4>Rumus &amp; prosedur</h4><p>E(eV) = 1240 / λ(nm); λ_batas(nm) = 1240 / Eg(eV). Konversi 1 eV = 1,602×10⁻¹⁹ J.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk LED merah WP7113ID dengan λp = 627 nm, E = 1240 / 627 ≈ 1,98 eV. Latihan: Hitung energi foton LED biru 465 nm dan batas panjang gelombang serapan silikon Eg = 1,12 eV. Jawaban: E_biru = 1240 / 465 ≈ 2,67 eV; λ_Si = 1240 / 1,12 ≈ 1107 nm.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup LED (panjang gelombang, Vf, arus), fotodioda (bias mundur, arus foto), optocoupler (isolasi 5 kV), serta IC optoisolator 4N25 dan PC817; TIDAK membahas OLED (dibahas di bidang 03 FISIKA, rumpun Fotonika dan Serat Optik). Tidak menurunkan persamaan Schrödinger kristal; fokus pada hubungan desain praktis.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 1A dengan mekanisme rekombinasi di Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan panjang gelombang dalam meter ke rumus pintas 1240/λ sehingga hasil meleset 10⁹ kali.</p>
  </details>
  <details>
  <summary><h3>C. Semikonduktor Celah Pita Langsung dan Tidak Langsung</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan alasan bahan III-V efisien untuk LED sedangkan silikon dominan untuk fotodioda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan mekanisme emisi foton dan efisiensi kuantum internal antara bahan celah pita langsung dan tidak langsung.</p>
  <h4>Poin bahasan</h4><p>Perbedaan rekombinasi radiatif tanpa fonon pada GaAs/InGaN versus kebutuhan fonon pada silikon. Alasan fotodioda BPW34 memakai silikon (https://www.vishay.com/docs/81521/bpw34.pdf) untuk serapan spektrum luas 430–1100 nm sedangkan LED WP7113ID (https://www.kingbrightusa.com/images/catalog/spec/wp7113id.pdf) memakai GaAsP/GaP. Sumber: Vishay BPW34 (https://www.vishay.com/docs/81521/bpw34.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Direct bandgap: minimum pita konduksi dan maksimum pita valensi berada pada vektor gelombang k yang sama; indirect bandgap: berbeda nilai k.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi kecocokan bahan: (1) periksa jenis celah pita; (2) untuk LED pilih direct bandgap (GaAs, GaAsP, InGaN); (3) untuk fotodioda tampak-NIR pilih Si (430–1100 nm).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Silikon memiliki koefisien absorpsi memadai untuk cahaya 900 nm tetapi efisiensi emisi radiatif sangat rendah sehingga tidak dipakai untuk LED indikator. Latihan: Mengapa LED inframerah di dalam 4N25 menggunakan GaAs, bukan silikon? Jawaban: Karena GaAs memiliki celah pita langsung sehingga menghasilkan emisi foton inframerah jauh lebih efisien.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup LED (panjang gelombang, Vf, arus), fotodioda (bias mundur, arus foto), optocoupler (isolasi 5 kV), serta IC optoisolator 4N25 dan PC817; TIDAK membahas OLED (dibahas di bidang 03 FISIKA, rumpun Fotonika dan Serat Optik). Analisis struktur pita E-k hanya pada tingkat konseptual rekayasa.</p>
  <h4>Keterkaitan</h4><p>Mendasari pilihan material LED pada Bab 2 dan detektor silikon pada Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menyangka semua sambungan PN silikon yang diberi bias maju memancarkan cahaya tampak yang berguna.</p>
  </details>
  <details>
  <summary><h3>D. Spektrum Tampak dan Inframerah Dekat (NIR) dalam Rekayasa</h3></summary>
  <p><strong>Catatan:</strong> Memetakan rentang panjang gelombang indikator visual versus jalur sinyal inframerah tertutup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih rentang spektrum optimal untuk indikator manusia, sensor optik lingkungan, dan pasangan LED-fototransistor internal.</p>
  <h4>Poin bahasan</h4><p>Pembagian pita: biru (~465 nm, L-7113VBC-D https://www.kingbright.com/attachments/file/psearch/000/00/20160808bak/L-7113VBC-D(Ver.6B).pdf), merah (~627 nm, WP7113ID https://www.kingbrightusa.com/images/catalog/spec/wp7113id.pdf), dan inframerah dekat (~850–940 nm) yang selaras dengan puncak responsivitas BPW34 (~900 nm, https://www.vishay.com/docs/81521/bpw34.pdf). Sumber: Vishay BPW34 (https://www.vishay.com/docs/81521/bpw34.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>λp (nm): panjang gelombang puncak; λ0,5: lebar pita spektral setengah maksimum (FWHM); NIR: near-infrared (700–1100 nm untuk silikon).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pencocokan spektrum: (1) catat λp emitor; (2) periksa kurva responsivitas relatif detektor pada λp tersebut; (3) utamakan keselarasan ≥80% dari puncak detektor.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: BPW34 memiliki pita sensitivitas 430–1100 nm dengan puncak ~900 nm, sehingga jauh lebih peka terhadap LED IR 900 nm dibanding LED biru 465 nm. Latihan: Mengapa optocoupler PC817X memakai IRED (inframerah) alih-alih LED biru? Jawaban: Emisi IR (~880–940 nm) cocok dengan puncak kepekaan fototransistor silikon serta membutuhkan Vf lebih rendah (~1,2 V).</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup LED (panjang gelombang, Vf, arus), fotodioda (bias mundur, arus foto), optocoupler (isolasi 5 kV), serta IC optoisolator 4N25 dan PC817; TIDAK membahas OLED (dibahas di bidang 03 FISIKA, rumpun Fotonika dan Serat Optik). Tidak membahas spektroskopi ilmiah atau serat optik jarak jauh.</p>
  <h4>Keterkaitan</h4><p>Digunakan langsung saat merancang pencocokan emitor-detektor pada Bab 9 dan Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengukur intensitas LED IR menggunakan mata telanjang atau fotometer lux yang hanya dikalibrasi untuk kurva mata manusia.</p>
  </details>
  <details>
  <summary><h3>E. Besaran Radiometrik versus Fotometrik Dasar</h3></summary>
  <p><strong>Catatan:</strong> Membedakan watt optik (radiometrik) dengan lumen/kandela (fotometrik) dalam pembacaan datasheet.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi kapan harus memakai satuan watt (W/cm²) dan kapan memakai milicandela (mcd) saat mengevaluasi LED dan fotodioda.</p>
  <h4>Poin bahasan</h4><p>Radiometrik: fluks radiasi Φe (W), iradians Ee (W/m² atau mW/cm²), intensitas radiasi Ie (mW/sr). Fotometrik: fluks luminus Φv (lm), intensitas luminus Iv (cd atau mcd) berbasis kurva V(λ) CIE. Contoh: spesifikasi WP7113ID (https://www.kingbrightusa.com/images/catalog/spec/wp7113id.pdf) dalam mcd sedangkan BPW34 (https://www.vishay.com/docs/81521/bpw34.pdf) memakai iradians Ee (mW/cm²). Sumber: Vishay BPW34 (https://www.vishay.com/docs/81521/bpw34.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Φe (W): daya optik total; Ee (mW/cm²): rapat daya optik pada permukaan detektor; Iv (mcd): intensitas cahaya per sudut ruang terbobot sensitivitas mata.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ee = Φe / A_permukaan; I_foto = R(λ) · Φe. Untuk aplikasi IR, selalu gunakan besaran radiometrik (bukan lux).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika iradians Ee = 1 mW/cm² jatuh tegak lurus pada area aktif BPW34 A = 7,5 mm² = 0,075 cm², daya optik Φe = 1 mW/cm² × 0,075 cm² = 0,075 mW = 75 µW. Latihan: Hitung daya optik yang diterima BPW34 jika Ee = 0,5 mW/cm². Jawaban: Φe = 0,5 × 0,075 = 0,0375 mW = 37,5 µW.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup LED (panjang gelombang, Vf, arus), fotodioda (bias mundur, arus foto), optocoupler (isolasi 5 kV), serta IC optoisolator 4N25 dan PC817; TIDAK membahas OLED (dibahas di bidang 03 FISIKA, rumpun Fotonika dan Serat Optik). Konversi lumen-ke-watt penuh dengan integrasi V(λ) di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan perhitungan arus foto pada Bab 7 dan Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mencampur mW/cm² dengan lux secara langsung tanpa faktor spektral sumber cahaya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Fisika dan Karakteristik Elektrik LED (Light-Emitting Diode)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah sambungan PN berbias maju pada LED, hubungan tegangan maju Vf terhadap panjang gelombang, toleransi parameter, serta perilaku temperatur.</p>
  <details>
  <summary><h3>A. Rekombinasi Radiatif dan Efisiensi Kuantum LED</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana injeksi pembawa minoritas diubah menjadi foton dan panas di dalam chip LED.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan efisiensi kuantum internal (IQE), efisiensi ekstraksi cahaya (LEE), dan efisiensi dinding (WPE) pada LED.</p>
  <h4>Poin bahasan</h4><p>Aliran elektron-lubang saat bias maju melampaui potensial penghalang; rasio rekombinasi radiatif terhadap total; kerugian refraksi internal antara semikonduktor dan epoksi. Contoh kemasan 5 mm pada WP7113ID (https://www.kingbrightusa.com/images/catalog/spec/wp7113id.pdf) dan L-7113VBC-D (https://www.kingbright.com/attachments/file/psearch/000/00/20160808bak/L-7113VBC-D(Ver.6B).pdf). Sumber: Kingbright L-7113VBC-D (https://www.kingbright.com/attachments/file/psearch/000/00/20160808bak/L-7113VBC-D(Ver.6B).pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>IQE: fraksi rekombinasi yang menghasilkan foton; LEE: fraksi foton yang berhasil keluar dari chip; EQE = IQE × LEE; WPE = Φe / (Vf × IF).</p>
  <h4>Rumus &amp; prosedur</h4><p>EQE = IQE × LEE; P_panas = (Vf × IF) × (1 − WPE). Untuk estimasi desain awal LED indikator, anggap sebagian besar daya listrik berubah menjadi panas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah LED beroperasi pada Vf = 2,0 V dan IF = 20 mA (daya input 40 mW) dengan WPE = 15%. Daya optik Φe = 6 mW dan panas = 34 mW. Latihan: Jika WPE turun menjadi 10% pada daya input sama, hitung daya panas. Jawaban: P_panas = 40 mW × 0,90 = 36 mW.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup LED (panjang gelombang, Vf, arus), fotodioda (bias mundur, arus foto), optocoupler (isolasi 5 kV), serta IC optoisolator 4N25 dan PC817; TIDAK membahas OLED (dibahas di bidang 03 FISIKA, rumpun Fotonika dan Serat Optik). Tidak membahas desain rongga optik mikro atau epitaksi MOCVD.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pemahaman disipasi termal LED pada Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menganggap LED dingin sepenuhnya; pada arus mendekati batas rating, suhu sambungan tetap naik nyata.</p>
  </details>
  <details>
  <summary><h3>B. Tegangan Maju (Vf) dan Hubungannya dengan Panjang Gelombang</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kurva Vf-IF berbagai warna LED dan rentang toleransinya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperkirakan nilai Vf tipikal dan maksimum dari warna LED serta memverifikasinya pada datasheet pabrikan.</p>
  <h4>Poin bahasan</h4><p>Hubungan e·Vf ≈ Eg + kerugian seri. Data tipikal: LED IR (~1,2 V pada PC817X, https://global.sharp/products/device/lineup/data/pdf/datasheet/PC817XxNSZ1B_e.pdf), LED merah 627 nm (Vf typ 1,9–2,0 V, max 2,3 V @ 20 mA pada WP7113ID, https://www.kingbrightusa.com/images/catalog/spec/wp7113id.pdf), LED biru 465 nm (~3,0–3,3 V pada kelas InGaN L-7113VBC-D, https://www.kingbright.com/attachments/file/psearch/000/00/20160808bak/L-7113VBC-D(Ver.6B).pdf). Sumber: Sharp PC817XxNSZ1B (https://global.sharp/products/device/lineup/data/pdf/datasheet/PC817XxNSZ1B_e.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Vf (V): tegangan maju pada arus uji IF tertentu; Rs (Ω): resistansi seri dinamis di daerah lutut atas kurva I-V.</p>
  <h4>Rumus &amp; prosedur</h4><p>Vf(IF) ≈ Vf0 + Rs · (IF − IF0). Untuk desain resistor seri yang aman terhadap variasi lot, periksa Vf(min) untuk arus maksimum dan Vf(max) untuk kepastian nyala.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: WP7113ID memiliki Vf typ 1,9 V dan max 2,3 V pada 20 mA. Pada suplai 5 V dengan R = 150 Ω, arus berubah dari (5−1,9)/150 = 20,7 mA menjadi (5−2,3)/150 = 18,0 mA. Latihan: Hitung arus pada R = 180 Ω untuk Vf = 2,0 V di suplai 5 V. Jawaban: IF = (5 − 2,0) / 180 ≈ 16,7 mA.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup LED (panjang gelombang, Vf, arus), fotodioda (bias mundur, arus foto), optocoupler (isolasi 5 kV), serta IC optoisolator 4N25 dan PC817; TIDAK membahas OLED (dibahas di bidang 03 FISIKA, rumpun Fotonika dan Serat Optik). Tidak membahas LED fosfor putih multi-chip atau OLED.</p>
  <h4>Keterkaitan</h4><p>Digunakan langsung dalam perhitungan resistor seri di Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan satu angka Vf baku untuk semua warna LED atau memaralelkan LED merah dan biru pada satu resistor.</p>
  </details>
  <details>
  <summary><h3>C. Kurva Karakteristik I-V dan Efek Suhu pada LED</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kemiringan curam kurva eksponensial LED dan koefisien suhu negatif Vf.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memprediksi perubahan Vf dan risiko runaway arus bila LED dicatu dari sumber tegangan konstan tanpa pembatas arus.</p>
  <h4>Poin bahasan</h4><p>Persamaan dioda Shockley; koefisien suhu Vf negatif (~−1,5 hingga −2,0 mV/°C untuk merah/IR). Implikasi kenaikan suhu terhadap arus pada suplai tegangan tetap. Referensi uji Ta = 25 °C pada WP7113ID (https://www.kingbrightusa.com/images/catalog/spec/wp7113id.pdf) dan PC817X (https://global.sharp/products/device/lineup/data/pdf/datasheet/PC817XxNSZ1B_e.pdf). Sumber: Sharp PC817XxNSZ1B (https://global.sharp/products/device/lineup/data/pdf/datasheet/PC817XxNSZ1B_e.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>n: faktor idealitas dioda; VT = kT/q ≈ 25,85 mV pada 300 K; dVf/dT: koefisien suhu tegangan maju (mV/°C).</p>
  <h4>Rumus &amp; prosedur</h4><p>IF = Is · (exp(Vf / (n·VT)) − 1); ΔVf ≈ (dVf/dT) · ΔT. Perubahan suhu +50 °C dengan dVf/dT = −2 mV/°C menurunkan Vf sebesar 0,1 V.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika LED IR di dalam PC817X memanas dari 25 °C ke 75 °C (ΔT = +50 °C) dengan dVf/dT ≈ −1,8 mV/°C, Vf turun ≈ 0,09 V dari 1,20 V menjadi ~1,11 V. Latihan: Berapa perubahan ΔVf jika suhu turun ke −25 °C (ΔT = −50 °C)? Jawaban: ΔVf ≈ −1,8 mV/°C × (−50 °C) = +90 mV (+0,09 V).</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup LED (panjang gelombang, Vf, arus), fotodioda (bias mundur, arus foto), optocoupler (isolasi 5 kV), serta IC optoisolator 4N25 dan PC817; TIDAK membahas OLED (dibahas di bidang 03 FISIKA, rumpun Fotonika dan Serat Optik). Parameter faktor idealitas n digunakan untuk pemodelan skematik, bukan karakterisasi wafer.</p>
  <h4>Keterkaitan</h4><p>Menjadi alasan teknis mengapa LED wajib dikendalikan dengan arus (Bab 3).</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan Vf konstan pada rentang suhu industri −40 °C hingga +85 °C saat margin tegangan suplai sempit.</p>
  </details>
  <details>
  <summary><h3>D. Batas Tegangan Mundur (VR) dan Risiko Kerusakan ESD</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kerentanan LED terhadap bias mundur rendah dibanding dioda penyearah biasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang proteksi polaritas terbalik ketika LED dipasang pada jalur AC atau lingkungan rawan lonjakan elektrostatis.</p>
  <h4>Poin bahasan</h4><p>Rating VR sangat rendah: hanya 5 V maksimum pada Kingbright WP7113ID (https://www.kingbrightusa.com/images/catalog/spec/wp7113id.pdf) dan L-7113VBC-D (https://www.kingbright.com/attachments/file/psearch/000/00/20160808bak/L-7113VBC-D(Ver.6B).pdf), serta 6 V pada emitor PC817X (https://global.sharp/products/device/lineup/data/pdf/datasheet/PC817XxNSZ1B_e.pdf). Dioda antiparalel sebagai pengaman pada rangkaian AC. Sumber: Sharp PC817XxNSZ1B (https://global.sharp/products/device/lineup/data/pdf/datasheet/PC817XxNSZ1B_e.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>VR (V): tegangan mundur maksimum yang diizinkan; IR (µA): arus bocor mundur pada tegangan uji tertentu; ESD: electrostatic discharge.</p>
  <h4>Rumus &amp; prosedur</h4><p>Proteksi LED di jalur AC: pasang dioda silikon (mis. 1N4148) secara antiparalel sehingga tegangan mundur LED dijepit pada sekitar −0,7 V.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika LED dengan VR = 5 V dihubungkan langsung ke sumber 12 VAC (puncak 17 V) hanya dengan resistor seri, setengah siklus negatif akan menembus sambungan LED. Latihan: Berapa tegangan mundur maksimum yang aman pada WP7113ID tanpa dioda pengaman? Jawaban: Maksimum 5 V sesuai datasheet.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup LED (panjang gelombang, Vf, arus), fotodioda (bias mundur, arus foto), optocoupler (isolasi 5 kV), serta IC optoisolator 4N25 dan PC817; TIDAK membahas OLED (dibahas di bidang 03 FISIKA, rumpun Fotonika dan Serat Optik). Tidak membahas rangkaian arrester surja listrik tegangan tinggi.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 2C dengan aplikasi indikator AC pada Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Memasang LED tanpa proteksi antiparalel pada tegangan AC atau menguji polaritas terbalik dengan catu daya &gt;5 V.</p>
  </details>
  <details>
  <summary><h3>E. Spektrum Emisi, Pergeseran Panjang Gelombang, dan Toleransi Lot</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan lebar pita emisi LED dan pergeseran λp terhadap arus maupun suhu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca parameter dominant wavelength (λd) versus peak wavelength (λp) dan menilai variasi warna antar-bin produksi.</p>
  <h4>Poin bahasan</h4><p>Toleransi pengukuran panjang gelombang terhadap standar CIE127-2007 pada WP7113ID (https://www.kingbrightusa.com/images/catalog/spec/wp7113id.pdf) dan L-7113VBC-D (https://www.kingbright.com/attachments/file/psearch/000/00/20160808bak/L-7113VBC-D(Ver.6B).pdf). Rentang tipikal warna merah 615–632 nm (typ 625–627 nm). Sumber: Kingbright L-7113VBC-D (https://www.kingbright.com/attachments/file/psearch/000/00/20160808bak/L-7113VBC-D(Ver.6B).pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>λp (nm): puncak daya radiasi spektral; λd (nm): panjang gelombang warna tunggal yang dipersepsikan mata setara; binning: pengelompokan lot berdasarkan Vf, Iv, dan λd.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur verifikasi lot: (1) pastikan apakah datasheet mencantumkan λp atau λd; (2) periksa batas min–max; (3) untuk tampilan seragam pilih kode bin yang sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah indikator merah memiliki λd typ 625 nm dengan rentang 615–632 nm; pada suhu naik, panjang gelombang biasanya bergeser beberapa nm ke arah merah (energi celah pita mengecil). Latihan: Mengapa LED biru L-7113VBC-D memerlukan ketelitian binning saat dipakai berjajar di panel? Jawaban: Mata manusia sangat peka terhadap selisih beberapa nanometer pada pita biru-hijau.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup LED (panjang gelombang, Vf, arus), fotodioda (bias mundur, arus foto), optocoupler (isolasi 5 kV), serta IC optoisolator 4N25 dan PC817; TIDAK membahas OLED (dibahas di bidang 03 FISIKA, rumpun Fotonika dan Serat Optik). Tidak membahas manajemen warna RGB profesional atau layar LED matrix.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman parameter optik LED sebelum Bab 3 membahas pembatasan arus.</p>
  <h4>Kesalahan umum</h4><p>Menganggap seluruh LED berlabel warna sama akan identik tanpa memeriksa nomor bin pabrikan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Rangkaian Pembatas Arus dan Driver Dasar LED</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan analisis hukum Ohm, daya resistor, susunan seri/paralel, dan derating arus pulsa untuk mengoperasikan LED secara andal.</p>
  <details>
  <summary><h3>A. Perhitungan Resistor Seri Pembatas Arus DC</h3></summary>
  <p><strong>Catatan:</strong> Metode paling fundamental dan ekonomis untuk menetapkan arus kerja LED dari sumber DC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung nilai resistor seri standar E24 dan rating daya minimum untuk target arus IF tertentu.</p>
  <h4>Poin bahasan</h4><p>Hukum Kirchhoff tegangan (KVL) pada loop sumber-resistor-LED; evaluasi worst-case pada Vf min/max (mis. WP7113ID https://www.kingbrightusa.com/images/catalog/spec/wp7113id.pdf: Vf 1,9–2,3 V @ 20 mA, IF max 30 mA). Sumber: Kingbright WP7113ID (https://www.kingbrightusa.com/images/catalog/spec/wp7113id.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Vs (V): tegangan catu; R (Ω): resistor pembatas arus; PR (W): disipasi daya resistor; E24: deret nilai resistor standar.</p>
  <h4>Rumus &amp; prosedur</h4><p>R = (Vs − Vf) / IF; PR = (Vs − Vf) × IF = IF² × R. Pilih rating daya resistor minimal 2× PR untuk margin keandalan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Vs = 12 V, LED WP7113ID (Vf = 2,0 V), target IF = 15 mA. R = (12 − 2,0) / 0,015 = 667 Ω → pilih 680 Ω (E24). IF aktual = 10 / 680 = 14,7 mA; PR = 10 × 0,0147 = 0,147 W → gunakan resistor 0,5 W (≥2× 0,147 W). Latihan: Hitung R dan PR untuk Vs = 5 V, Vf = 2,0 V, IF = 10 mA. Jawaban: R = 300 Ω (E24); PR = 0,030 W (aman dengan resistor 0,125 W atau 0,25 W).</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup LED (panjang gelombang, Vf, arus), fotodioda (bias mundur, arus foto), optocoupler (isolasi 5 kV), serta IC optoisolator 4N25 dan PC817; TIDAK membahas OLED (dibahas di bidang 03 FISIKA, rumpun Fotonika dan Serat Optik). Tidak membahas kontroler buck/boost LED berdaya tinggi.</p>
  <h4>Keterkaitan</h4><p>Memakai parameter Vf dan IF dari Bab 2B.</p>
  <h4>Kesalahan umum</h4><p>Memakai resistor 0,25 W pada disipasi 0,24 W tanpa margin termal sehingga resistor panas berlebihan.</p>
  </details>
  <details>
  <summary><h3>B. Susunan LED Seri dan Margin Tegangan Resistor</h3></summary>
  <p><strong>Catatan:</strong> Menghitung jumlah maksimum LED dalam satu string seri agar variasi Vf tidak mematikan arus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan batas jumlah LED seri yang aman terhadap toleransi catu daya dan variasi suhu Vf.</p>
  <h4>Poin bahasan</h4><p>Syarat tegangan overhead resistor minimal 15–20% dari Vs agar arus stabil terhadap perubahan Vf. Contoh dengan WP7113ID (https://www.kingbrightusa.com/images/catalog/spec/wp7113id.pdf) Vf max 2,3 V. Sumber: Kingbright WP7113ID (https://www.kingbrightusa.com/images/catalog/spec/wp7113id.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>N: jumlah LED seri; ΣVf: total tegangan maju string; ΔVR = Vs − ΣVf: jatuh tegangan pada resistor pembatas.</p>
  <h4>Rumus &amp; prosedur</h4><p>N_max = floor((Vs_min − VR_margin) / Vf_max); R = (Vs_typ − N·Vf_typ) / IF.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada catu 12 V (±5%, Vs_min = 11,4 V) dengan WP7113ID (Vf_max = 2,3 V), jika VR_margin ≥ 2 V maka N_max = floor((11,4 − 2,0) / 2,3) = floor(4,08) = 4 LED seri. R = (12 − 4×1,9) / 0,015 ≈ 293 Ω → 300 Ω. Latihan: Berapa N_max jika Vs_min = 9 V dan Vf_max = 2,3 V dengan VR_margin = 1,5 V? Jawaban: floor((9 − 1,5) / 2,3) = floor(3,26) = 3 LED.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup LED (panjang gelombang, Vf, arus), fotodioda (bias mundur, arus foto), optocoupler (isolasi 5 kV), serta IC optoisolator 4N25 dan PC817; TIDAK membahas OLED (dibahas di bidang 03 FISIKA, rumpun Fotonika dan Serat Optik). Topologi boost untuk string panjang di luar cakupan bab ini.</p>
  <h4>Keterkaitan</h4><p>Mengembangkan Bab 3A ke rangkaian banyak indikator.</p>
  <h4>Kesalahan umum</h4><p>Memasang 5 LED 2,3 V seri pada catu 12 V (ΣVf = 11,5 V) sehingga perubahan kecil suhu membuat arus berubah drastis.</p>
  </details>
  <details>
  <summary><h3>C. Bahaya Koneksi Paralel Langsung dan Solusi Resistor per Cabang</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa dua LED identik tidak boleh berbagi satu resistor seri tunggal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan fenomena current hogging akibat ketidakcocokan Vf dan koefisien suhu negatif, serta merancang pembagi resistor independen.</p>
  <h4>Poin bahasan</h4><p>Bila dua LED paralel berbagi satu R, LED dengan Vf sedikit lebih kecil (mis. 1,85 V vs 2,0 V pada lot WP7113ID https://www.kingbrightusa.com/images/catalog/spec/wp7113id.pdf) menyerap sebagian besar arus, memanas, Vf turun lagi, lalu mengalami thermal runaway. Sumber: Kingbright WP7113ID (https://www.kingbrightusa.com/images/catalog/spec/wp7113id.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Current hogging: ketidakseimbangan arus antar-cabang paralel karena selisih kecil tegangan maju; resistor ballast: resistor seri individu per cabang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk M cabang paralel: gunakan M resistor terpisah dengan R_i = (Vs − Vf_typ) / IF_cabang; arus total catu I_tot = M × IF_cabang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk menyalakan 3 LED merah @ 15 mA dari catu 5 V, pasang 3 resistor 200 Ω masing-masing satu per LED. Arus tiap cabang stabil ~15 mA dan total 45 mA. Latihan: Apa yang terjadi jika 1 resistor 68 Ω dipakai bersama untuk 3 LED paralel saat 1 LED putus? Jawaban: Sisa 2 LED memikul total ~44 mA (~22 mA/LED atau lebih besar jika tidak seimbang), berisiko merusak LED tersisa.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup LED (panjang gelombang, Vf, arus), fotodioda (bias mundur, arus foto), optocoupler (isolasi 5 kV), serta IC optoisolator 4N25 dan PC817; TIDAK membahas OLED (dibahas di bidang 03 FISIKA, rumpun Fotonika dan Serat Optik). Tidak membahas LED array daya tinggi dengan pencocokan pabrikan aktif.</p>
  <h4>Keterkaitan</h4><p>Membandingkan trade-off desain dengan string seri pada Bab 3B.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan LED warna berbeda secara paralel pada satu resistor; hanya LED dengan Vf terendah yang menyala terang.</p>
  </details>
  <details>
  <summary><h3>D. Operasi Arus Pulsa (IFM) dan Duty Cycle pada LED</h3></summary>
  <p><strong>Catatan:</strong> Mengeksplorasi batas arus puncak saat LED di-multiplex atau dimodulasi PWM.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung arus rata-rata dan memverifikasi bahwa arus puncak pulsa tidak melebihi batas datasheet.</p>
  <h4>Poin bahasan</h4><p>Pembedaan arus kontinu (IF) vs arus puncak pulsa (IFP/IFM) dengan lebar pulsa dan duty cycle tertentu. Contoh: L-7113VBC-D (https://www.kingbright.com/attachments/file/psearch/000/00/20160808bak/L-7113VBC-D(Ver.6B).pdf) memiliki Peak Forward Current 100 mA pada kondisi pulsa pendek; emitor PC817X (https://global.sharp/products/device/lineup/data/pdf/datasheet/PC817XxNSZ1B_e.pdf) IFM = 1 A (pulsa ≤100 µs). Sumber: Sharp PC817XxNSZ1B (https://global.sharp/products/device/lineup/data/pdf/datasheet/PC817XxNSZ1B_e.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>IFM/IFP: arus maju puncak maksimum; D = t_on / T: duty cycle; I_avg = D × I_peak.</p>
  <h4>Rumus &amp; prosedur</h4><p>I_avg = D × I_peak ≤ IF_max(derated); pastikan t_on dan frekuensi pengulangan memenuhi syarat pulsa datasheet.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: LED diberi arus pulsa I_peak = 80 mA dengan duty cycle D = 10% (t_on = 0,1 ms, T = 1 ms). Arus rata-rata I_avg = 0,10 × 80 mA = 8 mA (aman untuk batas rata-rata 20 mA, selama I_peak ≤ 100 mA). Latihan: Jika I_peak = 100 mA dan I_avg tidak boleh melebihi 20 mA, berapa duty cycle maksimum? Jawaban: D_max = 20 / 100 = 20%.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup LED (panjang gelombang, Vf, arus), fotodioda (bias mundur, arus foto), optocoupler (isolasi 5 kV), serta IC optoisolator 4N25 dan PC817; TIDAK membahas OLED (dibahas di bidang 03 FISIKA, rumpun Fotonika dan Serat Optik). Desain generator PWM mikrokontroler tidak dirinci di sini.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan driver LED pulsa dengan transmisi data optocoupler di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menganggap arus rata-rata aman berarti arus puncak bebas; lonjakan berlebih dapat merusak ikatan kawat emas LED.</p>
  </details>
  <details>
  <summary><h3>E. Pengemudi Arus Konstan Sederhana dengan Transistor BJT</h3></summary>
  <p><strong>Catatan:</strong> Merancang sumber arus konstan dua-transistor agar kecerahan LED stabil walau catu berfluktuasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung resistor sense arus pada rangkaian current sink berbasis BJT sederhana.</p>
  <h4>Poin bahasan</h4><p>Rangkaian regulasi arus aktif dengan transistor NPN Q1 (driver) dan Q2 (pembatas berbasis VBE ≈ 0,65–0,7 V). Cocok ketika Vs berubah lebar (mis. 9–24 V) namun arus WP7113ID (https://www.kingbrightusa.com/images/catalog/spec/wp7113id.pdf) harus tetap 20 mA. Sumber: Kingbright WP7113ID (https://www.kingbrightusa.com/images/catalog/spec/wp7113id.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Rsense: resistor pengukur arus di emitor; VBE(on) ≈ 0,65–0,7 V: tegangan basis-emitor pengaktif transistor pembatas.</p>
  <h4>Rumus &amp; prosedur</h4><p>I_LED ≈ VBE(Q2) / Rsense; R_bias ditentukan agar basis Q1 tetap mendapat arus cukup pada Vs minimum.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan VBE ≈ 0,68 V dan target I_LED = 20 mA, Rsense = 0,68 / 0,020 = 34 Ω → pilih 33 Ω (I_LED ≈ 20,6 mA). Latihan: Hitung Rsense untuk arus konstan 10 mA dengan asumsi VBE = 0,65 V. Jawaban: Rsense = 0,65 / 0,010 = 65 Ω (pilih 68 Ω untuk ~9,6 mA).</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup LED (panjang gelombang, Vf, arus), fotodioda (bias mundur, arus foto), optocoupler (isolasi 5 kV), serta IC optoisolator 4N25 dan PC817; TIDAK membahas OLED (dibahas di bidang 03 FISIKA, rumpun Fotonika dan Serat Optik). Tidak membahas driver switching LED konverter buck/boost.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan dari resistor pasif (Bab 3A) ke kontrol antarmuka logika (Bab 4).</p>
  <h4>Kesalahan umum</h4><p>Melupakan disipasi daya pada transistor Q1 ketika selisih tegangan (Vs − ΣVf) sangat besar.</p>
  </details>
  <details>
  <summary><h3>F. Kalkulasi Efisiensi Daya dan Pembandingan Topologi Driver LED</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan efisiensi energi antara resistor seri, sumber arus linier BJT, dan suplai tegangan rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung efisiensi daya η_driver untuk mengevaluasi kehilangan panas pada panel dengan banyak indikator LED.</p>
  <h4>Poin bahasan</h4><p>Pada sistem catu 12 V yang menyalakan satu LED merah 2,0 V (WP7113ID), efisiensi resistor seri hanya 2/12 = 16,7%, sedangkan 3 LED seri mencapai 6/12 = 50% dan 4 LED seri mencapai 8/12 = 66,7%. Sumber: Kingbright WP7113ID (https://www.kingbrightusa.com/images/catalog/spec/wp7113id.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>η_driver (%): rasio daya yang diserap LED (N × Vf × IF) terhadap daya total dari catu (Vs × IF).</p>
  <h4>Rumus &amp; prosedur</h4><p>η_driver = (N × Vf / Vs) × 100%; P_rugi = (Vs − N × Vf) × IF.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada Vs = 12 V, IF = 15 mA, 1 LED merah (Vf = 2,0 V) memberi P_LED = 30 mW dan P_rugi = 150 mW (η = 16,7%). Dengan 4 LED seri, P_LED = 120 mW dan P_rugi = 60 mW (η = 66,7%). Latihan: Hitung efisiensi 2 LED biru (Vf = 3,1 V) seri pada catu 9 V. Jawaban: η = (6,2 / 9) × 100% ≈ 68,9%.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup LED (panjang gelombang, Vf, arus), fotodioda (bias mundur, arus foto), optocoupler (isolasi 5 kV), serta IC optoisolator 4N25 dan PC817; TIDAK membahas OLED (dibahas di bidang 03 FISIKA, rumpun Fotonika dan Serat Optik). Tidak membahas driver switching arus konstan induktif.</p>
  <h4>Keterkaitan</h4><p>Merangkum perbandingan desain resistor seri (Bab 3A–B) dan arus konstan BJT (Bab 3E).</p>
  <h4>Kesalahan umum</h4><p>Menganggap rangkaian resistor seri 1 LED di suplai 24 V efisien padahal &gt;91% daya berubah menjadi panas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Antarmuka LED ke Logika Digital, PWM, dan Pengendalian Daya</h2></summary>
<p><strong>Catatan:</strong> Bab ini memfokuskan interaksi arus pin mikrokontroler, sink vs source, peredupan PWM, dan penggerak LED berdaya sedang.</p>
  <details>
  <summary><h3>A. Koneksi Active-High (Source) versus Active-Low (Sink)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan efisiensi dan batas arus pin GPIO saat menyalakan LED secara langsung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih konfigurasi source atau sink berdasarkan kemampuan arus pin mikrokontroler dan catu daya logika.</p>
  <h4>Poin bahasan</h4><p>Mode source (pin → R → LED → GND) vs mode sink (VCC → R → LED → pin). Verifikasi terhadap IF target (mis. 5–10 mA untuk indikator modern atau 20 mA pada WP7113ID https://www.kingbrightusa.com/images/catalog/spec/wp7113id.pdf) agar tidak melebihi batas per-pin atau total port. Sumber: Kingbright WP7113ID (https://www.kingbrightusa.com/images/catalog/spec/wp7113id.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>IOH/IOL: arus sumber/serap maksimum pin digital; VOH/VOL: tegangan keluaran tinggi/rendah pada beban arus tertentu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mode source: R = (VOH − Vf) / IF; mode sink: R = (VCC − Vf − VOL) / IF.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pin GPIO 3,3 V dengan VOH = 3,1 V dan batas 10 mA menyalakan LED merah (Vf = 1,9 V) pada IF = 6 mA: R = (3,1 − 1,9) / 0,006 = 200 Ω. Latihan: Mengapa LED biru (Vf = 3,2 V) tidak cocok disuplai langsung dari GPIO 3,3 V? Jawaban: Sisa tegangan untuk resistor hanya ~0,1 V sehingga arus sangat tidak stabil terhadap variasi suhu dan lot.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup LED (panjang gelombang, Vf, arus), fotodioda (bias mundur, arus foto), optocoupler (isolasi 5 kV), serta IC optoisolator 4N25 dan PC817; TIDAK membahas OLED (dibahas di bidang 03 FISIKA, rumpun Fotonika dan Serat Optik). Tidak membahas arsitektur internal port mikrokontroler tertentu.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pemilihan resistor input optocoupler dari GPIO di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan jatuh tegangan internal VOH/VOL pin sehingga arus aktual jauh melenceng dari hitungan.</p>
  </details>
  <details>
  <summary><h3>B. Peredupan PWM dan Persepsi Kecerahan Nonlinier</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan duty cycle PWM, frekuensi anti-kedip, dan kurva persepsi mata manusia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan frekuensi PWM minimum bebas flicker dan menerapkan koreksi gamma sederhana pada kontrol kecerahan.</p>
  <h4>Poin bahasan</h4><p>PWM menjaga warna/λp LED lebih stabil dibanding penurunan arus DC. Frekuensi ≥200 Hz (disarankan ≥1 kHz untuk menghindari efek stroboskopik kamera). Hubungan linieritas daya terhadap kurva intensitas WP7113ID (https://www.kingbrightusa.com/images/catalog/spec/wp7113id.pdf). Sumber: Kingbright WP7113ID (https://www.kingbrightusa.com/images/catalog/spec/wp7113id.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Flicker: kedipan visual akibat frekuensi PWM terlalu rendah; koreksi gamma (γ ≈ 2,2): pemetaan duty cycle agar kenaikan kecerahan terasa merata.</p>
  <h4>Rumus &amp; prosedur</h4><p>D_persepsi = (L_norm)^γ, dengan γ ≈ 2,2. Untuk 50% kecerahan terpersepsi, duty cycle D ≈ 0,5^2,2 ≈ 21,8%.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika PWM 8-bit (0–255) dipakai untuk 50% kecerahan terpersepsi, nilai register = round(255 × 0,218) = 56, bukan 128. Latihan: Hitung nilai duty cycle untuk 25% kecerahan terpersepsi dengan γ = 2,2. Jawaban: D = 0,25^2,2 ≈ 4,7% (nilai ~12/255).</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup LED (panjang gelombang, Vf, arus), fotodioda (bias mundur, arus foto), optocoupler (isolasi 5 kV), serta IC optoisolator 4N25 dan PC817; TIDAK membahas OLED (dibahas di bidang 03 FISIKA, rumpun Fotonika dan Serat Optik). Implementasi timer perangkat keras mikrokontroler di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 3D mengenai batas arus pulsa.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan frekuensi PWM 50 Hz sehingga menimbulkan kelelahan mata dan garis bergulir pada rekaman kamera.</p>
  </details>
  <details>
  <summary><h3>C. Switching LED dengan MOSFET Sinyal Kecil dan BJT</h3></summary>
  <p><strong>Catatan:</strong> Mengisolasi beban arus LED dari pin mikrokontroler menggunakan sakelar transistor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung resistor basis BJT atau memverifikasi VGS(th) MOSFET untuk switching LED yang efisien.</p>
  <h4>Poin bahasan</h4><p>Digunakan ketika IF total string melebihi kapasitas GPIO (mis. beberapa WP7113ID https://www.kingbrightusa.com/images/catalog/spec/wp7113id.pdf atau IRED optocoupler PC817X https://global.sharp/products/device/lineup/data/pdf/datasheet/PC817XxNSZ1B_e.pdf pada arus uji 20 mA). Pemilihan R_B dan resistor pull-down gate. Sumber: Sharp PC817XxNSZ1B (https://global.sharp/products/device/lineup/data/pdf/datasheet/PC817XxNSZ1B_e.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>VCE(sat): tegangan saturasi kolektor-emitor; RDS(on): resistansi kanal MOSFET saat aktif; β_forced: rasio IC/IB untuk saturasi penuh (umumnya 10–20).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk BJT: IB = IC / β_forced; RB = (V_GPIO − VBE) / IB. Untuk MOSFET: pastikan V_GPIO &gt;lebih dari VGS(th) agar kanal penuh rendah rugi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menggerakkan 4 cabang LED (IC total = 80 mA) dengan NPN (β_forced = 10 → IB = 8 mA) dari GPIO 5 V (VBE = 0,7 V): RB = (5 − 0,7) / 0,008 = 537,5 Ω → pilih 510 Ω atau 560 Ω. Latihan: Berapa disipasi kolektor jika VCE(sat) = 0,15 V dan IC = 80 mA? Jawaban: P = 0,15 × 0,08 = 12 mW.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup LED (panjang gelombang, Vf, arus), fotodioda (bias mundur, arus foto), optocoupler (isolasi 5 kV), serta IC optoisolator 4N25 dan PC817; TIDAK membahas OLED (dibahas di bidang 03 FISIKA, rumpun Fotonika dan Serat Optik). Tidak membahas gate driver terisolasi berkecepatan tinggi.</p>
  <h4>Keterkaitan</h4><p>Terhubung langsung dengan driver sisi LED pada rangkaian optocoupler Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Memakai nilai β maksimum datasheet (~300) untuk menghitung RB sakelar, sehingga transistor tidak masuk saturasi penuh.</p>
  </details>
  <details>
  <summary><h3>D. Multiplexing Indikator LED dan Manajemen Arus Puncak</h3></summary>
  <p><strong>Catatan:</strong> Mengurangi jumlah pin pengendali untuk banyak LED indikator melalui pemindaian baris-kolom.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung ulang arus puncak dan siklus pemindaian agar kecerahan per LED tetap seragam tanpa merusak chip.</p>
  <h4>Poin bahasan</h4><p>Sistem pemindaian 1:N membutuhkan arus pulsa sekitar N kali arus DC normal (selama ≤ IFM datasheet, mis. 100 mA pada L-7113VBC-D https://www.kingbright.com/attachments/file/psearch/000/00/20160808bak/L-7113VBC-D(Ver.6B).pdf) dan frekuensi refresh total ≥100 Hz per digit. Sumber: Kingbright L-7113VBC-D (https://www.kingbright.com/attachments/file/psearch/000/00/20160808bak/L-7113VBC-D(Ver.6B).pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Scan rate: jumlah kali seluruh baris dipindai per detik; ghosting: bayangan redup pada LED yang seharusnya mati akibat kapasitansi/switching lambat.</p>
  <h4>Rumus &amp; prosedur</h4><p>I_peak_target ≈ I_DC_setara × N_baris, dengan syarat I_peak_target ≤ IFM_max; beri waktu mati (dead-time) singkat saat berpindah baris.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada panel 4 baris dengan kecerahan setara DC 5 mA per LED, arus pulsa saat aktif adalah 4 × 5 mA = 20 mA (masih aman di bawah batas kontinu 30 mA WP7113ID). Latihan: Jika ada 8 baris dan arus pulsa dibatasi 80 mA, berapa arus rata-rata per LED? Jawaban: I_avg = 80 / 8 = 10 mA.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup LED (panjang gelombang, Vf, arus), fotodioda (bias mundur, arus foto), optocoupler (isolasi 5 kV), serta IC optoisolator 4N25 dan PC817; TIDAK membahas OLED (dibahas di bidang 03 FISIKA, rumpun Fotonika dan Serat Optik). Tidak membahas driver matriks komersial dengan protokol serial I2C/SPI.</p>
  <h4>Keterkaitan</h4><p>Menerapkan prinsip duty cycle dari Bab 3D.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan perangkat lunak macet (hang) saat satu baris aktif sehingga LED terbakar akibat arus puncak terus-menerus.</p>
  </details>
  <details>
  <summary><h3>E. Indikator LED pada Jalur Tegangan AC dengan Dioda Proteksi</h3></summary>
  <p><strong>Catatan:</strong> Merancang indikator status AC yang sederhana sekaligus aman terhadap tegangan mundur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih konfigurasi dioda antiparalel dan mengevaluasi tegangan balik, arus RMS, serta disipasi resistor seri.</p>
  <h4>Poin bahasan</h4><p>Karena batas VR LED sangat rendah (5 V pada WP7113ID https://www.kingbrightusa.com/images/catalog/spec/wp7113id.pdf), penggunaan dioda antiparalel atau penyearah seri wajib. Penekanan keselamatan pada jalur 230 VAC (resistor daya tinggi, isolasi mekanis, fuse). Sumber: Kingbright WP7113ID (https://www.kingbrightusa.com/images/catalog/spec/wp7113id.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>I_peak: arus puncak gelombang sinus (√2 × V_RMS / R); P_R: daya panas resistor pada operasi AC.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan dioda antiparalel: LED hanya menghantar setengah siklus, sehingga P_R ≈ V_RMS² / (2R) untuk setengah siklus dan ≈ V_RMS² / R penuh bila antiparalel tetap mengalirkan arus melalui dioda pengaman.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada 24 VAC (puncak 33,9 V), dengan LED + dioda antiparalel dan target I_peak ≈ 15 mA: R ≈ (33,9 − 2,0) / 0,015 ≈ 2,13 kΩ → 2,2 kΩ. Daya resistor (aliran penuh kedua siklus) P_R ≈ 24² / 2200 ≈ 0,26 W → gunakan resistor ≥1 W. Latihan: Mengapa LED berkedip 50/60 Hz pada rangkaian ini? Jawaban: Karena hanya menyala pada satu setengah siklus AC.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup LED (panjang gelombang, Vf, arus), fotodioda (bias mundur, arus foto), optocoupler (isolasi 5 kV), serta IC optoisolator 4N25 dan PC817; TIDAK membahas OLED (dibahas di bidang 03 FISIKA, rumpun Fotonika dan Serat Optik). Desain capacitive dropper langsung ke jaringan 230 VAC tanpa isolasi wajib merujuk standar keselamatan listrik.</p>
  <h4>Keterkaitan</h4><p>Memperkuat proteksi VR dari Bab 2D sebelum masuk ke keselamatan isolasi di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan rating tegangan kerja (working voltage) resistor sehingga terjadi loncatan bunga api pada bodi resistor kecil.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Pertimbangan Termal, Kemasan, dan Keandalan LED</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum bagaimana suhu sambungan, resistansi termal kemasan, dan degradasi lumen memengaruhi umur pakai LED.</p>
  <details>
  <summary><h3>A. Model Termal Sederhana dan Suhu Sambungan (Tj)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung suhu sambungan LED dari daya disipasi dan resistansi termal kemasan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan suhu sambungan Tj LED tetap di bawah batas maksimum absolut pabrikan pada suhu lingkungan ekstrem.</p>
  <h4>Poin bahasan</h4><p>Resistansi termal sambungan-ke-lingkungan Rth(j-a); batas suhu operasi tipikal −40 °C hingga +85 °C pada banyak LED 5 mm seperti seri WP7113ID (https://www.kingbrightusa.com/images/catalog/spec/wp7113id.pdf) dan −30 °C hingga +100 °C pada PC817X (https://global.sharp/products/device/lineup/data/pdf/datasheet/PC817XxNSZ1B_e.pdf). Sumber: Sharp PC817XxNSZ1B (https://global.sharp/products/device/lineup/data/pdf/datasheet/PC817XxNSZ1B_e.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Tj (°C): suhu sambungan; Ta (°C): suhu ambien; Rth(j-a) (°C/W): resistansi termal dari sambungan ke udara; PD (W): disipasi daya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tj = Ta + PD × Rth(j-a); PD = Vf × IF (pendekatan konservatif mengabaikan daya optik keluar).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: LED beroperasi pada Vf = 2,0 V, IF = 25 mA (PD = 0,05 W) dengan Rth(j-a) = 300 °C/W pada Ta = 50 °C. Tj = 50 + (0,05 × 300) = 65 °C. Latihan: Hitung Tj jika Ta naik ke 70 °C dan PD = 0,06 W dengan Rth(j-a) = 350 °C/W. Jawaban: Tj = 70 + 21 = 91 °C (melebihi batas 85 °C!).</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup LED (panjang gelombang, Vf, arus), fotodioda (bias mundur, arus foto), optocoupler (isolasi 5 kV), serta IC optoisolator 4N25 dan PC817; TIDAK membahas OLED (dibahas di bidang 03 FISIKA, rumpun Fotonika dan Serat Optik). Tidak membahas analisis CFD atau heatsink eksternal LED daya tinggi.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kerugian daya Bab 2A dengan kurva derating Bab 5B.</p>
  <h4>Kesalahan umum</h4><p>Mengukur suhu badan plastik epoksi dengan termokopel lalu menyamakannya dengan suhu sambungan Tj.</p>
  </details>
  <details>
  <summary><h3>B. Kurva Derating Arus terhadap Suhu Lingkungan</h3></summary>
  <p><strong>Catatan:</strong> Membaca grafik penurunan arus maksimum diizinkan ketika suhu lingkungan melewati titik lutut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan batas IF maksimum yang sah pada suhu operasi aktual kabinet atau ruang mesin.</p>
  <h4>Poin bahasan</h4><p>Kurva derating linier pada datasheet LED (mis. WP7113ID https://www.kingbrightusa.com/images/catalog/spec/wp7113id.pdf dan L-7113VBC-D https://www.kingbright.com/attachments/file/psearch/000/00/20160808bak/L-7113VBC-D(Ver.6B).pdf) yang menurunkan arus kontinu saat Ta meningkat di atas 25 °C atau 50 °C. Sumber: Kingbright L-7113VBC-D (https://www.kingbright.com/attachments/file/psearch/000/00/20160808bak/L-7113VBC-D(Ver.6B).pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Derating: pengurangan batas arus/daya terukur sebagai fungsi kenaikan suhu untuk menjaga Tj ≤ Tj(max).</p>
  <h4>Rumus &amp; prosedur</h4><p>IF_max(Ta) = IF_max(T0) − k_derate × (Ta − T0) untuk Ta lebih dari T0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika LED memiliki IF_max = 30 mA hingga T0 = 25 °C dan derating 0,4 mA/°C, maka pada Ta = 65 °C: IF_max = 30 − 0,4 × (65 − 25) = 14 mA. Latihan: Hitung IF_max pada Ta = 50 °C dengan parameter yang sama. Jawaban: IF_max = 30 − 0,4 × 25 = 20 mA.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup LED (panjang gelombang, Vf, arus), fotodioda (bias mundur, arus foto), optocoupler (isolasi 5 kV), serta IC optoisolator 4N25 dan PC817; TIDAK membahas OLED (dibahas di bidang 03 FISIKA, rumpun Fotonika dan Serat Optik). Tidak membahas metode uji umur terakselerasi LM-80/TM-21 untuk pencahayaan umum.</p>
  <h4>Keterkaitan</h4><p>Melengkapi batas arus pada Bab 3 dan Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Mengoperasikan LED pada arus nominal 20 mA di dalam panel tertutup bersuhu 75 °C tanpa membaca kurva derating.</p>
  </details>
  <details>
  <summary><h3>C. Kemasan THT 5 mm, SMD, dan Sudut Pandang (Viewing Angle)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kemasan lensa epoksi jernih versus diffused serta pengaruhnya terhadap pola radiasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih kemasan dan sudut pandang LED yang tepat untuk indikator panel, penerangan lokal, atau kopling sensor.</p>
  <h4>Poin bahasan</h4><p>Kemasan THT 5 mm (seri WP7113ID https://www.kingbrightusa.com/images/catalog/spec/wp7113id.pdf, L-7113VBC-D https://www.kingbright.com/attachments/file/psearch/000/00/20160808bak/L-7113VBC-D(Ver.6B).pdf) dengan pola radiasi sempit (water clear) vs lebar (diffused). Pertimbangan penyolderan gelombang/reflow. Sumber: Kingbright L-7113VBC-D (https://www.kingbright.com/attachments/file/psearch/000/00/20160808bak/L-7113VBC-D(Ver.6B).pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>2θ1/2: sudut pandang penuh saat intensitas cahaya turun menjadi 50% dari nilai sumbu utama (0°); THT: through-hole technology; SMD: surface-mount device.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi kemasan: (1) indikator dari berbagai arah → pilih lensa diffused (2θ1/2 lebar); (2) sorot/sensor jarak jauh → pilih water clear (2θ1/2 sempit).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: LED water clear 2θ1/2 = 20° menghasilkan nilai mcd jauh lebih tinggi di sumbu 0° dibanding LED diffused 60° pada fluks total yang sama karena cahaya terkonsentrasi. Latihan: Mengapa LED diffused lebih nyaman sebagai lampu status panel operator? Jawaban: Sudut pandang lebar membuat status tetap terbaca jelas meski dilihat dari samping.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup LED (panjang gelombang, Vf, arus), fotodioda (bias mundur, arus foto), optocoupler (isolasi 5 kV), serta IC optoisolator 4N25 dan PC817; TIDAK membahas OLED (dibahas di bidang 03 FISIKA, rumpun Fotonika dan Serat Optik). Tidak membahas modul COB pencahayaan arsitektural.</p>
  <h4>Keterkaitan</h4><p>Menjembatani spesifikasi LED menuju pengukuran fotometrik praktis di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Memilih LED murni berdasarkan angka mcd terbesar tanpa memperhatikan sudut pandang.</p>
  </details>
  <details>
  <summary><h3>D. Mekanisme Degradasi Lumen dan Penuaan Enkapsulan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan penyebab utama meredupnya LED seiring waktu operasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi faktor arus berlebih, suhu tinggi, dan paparan UV/kelembapan yang mempercepat degradasi.</p>
  <h4>Poin bahasan</h4><p>Peningkatan rekombinasi non-radiatif di dalam kristal dan penguningan epoksi. Fenomena penuaan yang juga berdampak langsung pada penurunan CTR optocoupler jangka panjang seperti pada seri PC817X (https://global.sharp/products/device/lineup/data/pdf/datasheet/PC817XxNSZ1B_e.pdf) dan 4N25 (https://www.vishay.com/docs/83725/4n25.pdf). Sumber: Sharp PC817XxNSZ1B (https://global.sharp/products/device/lineup/data/pdf/datasheet/PC817XxNSZ1B_e.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Lumen maintenance (L70): waktu hingga keluaran cahaya turun menjadi 70% dari nilai awal; degradasi IRED: penurunan efisiensi emitor IR seiring jam operasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah mitigasi umur pakai: (1) operasikan IF pada 50–70% batas maksimum; (2) jaga Tj rendah; (3) sediakan margin arus untuk penurunan CTR optocoupler ~20–50% sepanjang umur desain.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika sebuah desain optocoupler membutuhkan arus kolektor minimal 2 mA dan CTR awal minimum 50%, mendesain IF dengan margin tambahan (mis. 8 mA alih-alih 4 mA) menjaga rangkaian tetap bekerja setelah IRED menua. Latihan: Sebutkan dua pemicu utama penguningan epoksi LED. Jawaban: Suhu sambungan tinggi dan paparan radiasi biru/UV intensitas tinggi jangka panjang.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup LED (panjang gelombang, Vf, arus), fotodioda (bias mundur, arus foto), optocoupler (isolasi 5 kV), serta IC optoisolator 4N25 dan PC817; TIDAK membahas OLED (dibahas di bidang 03 FISIKA, rumpun Fotonika dan Serat Optik). Model Arrhenius kuantitatif mendalam dibahas di rekayasa keandalan umum.</p>
  <h4>Keterkaitan</h4><p>Menjadi pengantar bagi topik penuaan CTR optocoupler pada Bab 13 dan Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Merancang batas arus tepat di tepi nilai minimum CTR saat suhu 25 °C baru tanpa cadangan penuaan.</p>
  </details>
  <details>
  <summary><h3>E. Pengukuran Dasar Karakteristik LED di Meja Kerja</h3></summary>
  <p><strong>Catatan:</strong> Prosedur verifikasi Vf, IF, dan polaritas LED menggunakan multimeter serta catu daya terbatas arus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji LED secara aman tanpa merusak sambungan PN akibat lonjakan arus atau tegangan mundur.</p>
  <h4>Poin bahasan</h4><p>Mode uji dioda multimeter (batasan tegangan uji sering 2,0–3,0 V sehingga LED biru lebih dari3 V mungkin tampak mati), pengukuran Vf pada IF nominal menggunakan sumber terbatas arus dan resistor seri. Verifikasi terhadap datasheet WP7113ID (https://www.kingbrightusa.com/images/catalog/spec/wp7113id.pdf) dan L-7113VBC-D (https://www.kingbright.com/attachments/file/psearch/000/00/20160808bak/L-7113VBC-D(Ver.6B).pdf). Sumber: Kingbright L-7113VBC-D (https://www.kingbright.com/attachments/file/psearch/000/00/20160808bak/L-7113VBC-D(Ver.6B).pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>CC mode: constant current mode pada bench power supply; DMM: digital multimeter.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah uji: (1) set catu daya ke 5 V dengan batas arus 20 mA; (2) hubungkan resistor 150–220 Ω seri dengan LED; (3) ukur tegangan di kaki LED (Vf) dan di resistor (VR); (4) hitung IF = VR / R.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada R = 220 Ω, jika VR terbaca 2,97 V dan Vf terbaca 2,03 V, maka IF = 2,97 / 220 = 13,5 mA (cocok dengan LED merah WP7113ID). Latihan: Mengapa LED biru kadang tidak menyala saat diuji mode dioda multimeter murah? Jawaban: Karena tegangan uji mode dioda multimeter (~2,5 V) lebih rendah dari Vf LED biru (~3,1 V).</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup LED (panjang gelombang, Vf, arus), fotodioda (bias mundur, arus foto), optocoupler (isolasi 5 kV), serta IC optoisolator 4N25 dan PC817; TIDAK membahas OLED (dibahas di bidang 03 FISIKA, rumpun Fotonika dan Serat Optik). Tidak membahas pengujian spektrometer laboratorium terakreditasi.</p>
  <h4>Keterkaitan</h4><p>Menutup blok LED (Bab 2–5) sebelum beralih ke fotodetektor di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menguji LED langsung ke terminal catu daya 5 V tanpa resistor maupun current limit.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Transisi ke Detektor Optik: Konsep Photodetection</h2></summary>
<p><strong>Catatan:</strong> Bab ini membuka sisi penerima optoelektronik dengan membahas efek fotolistrik internal, pembangkitan pasangan elektron-lubang, dan parameter kinerja detektor semikonduktor.</p>
  <details>
  <summary><h3>A. Efek Fotolistrik Internal dan Pembangkitan Pembawa Muatan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana foton berenergi E ≥ Eg menciptakan pasangan elektron-lubang bebas di dalam silikon.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung panjang gelombang potong (cutoff) silikon dan membedakan efek fotolistrik internal dari eksternal.</p>
  <h4>Poin bahasan</h4><p>Foton diserap di daerah deplesi (medan listrik tinggi) sehingga elektron dan lubang segera dipisahkan sebelum berekombinasi. Referensi spektrum 430–1100 nm pada BPW34 (https://www.vishay.com/docs/81521/bpw34.pdf). Sumber: Vishay BPW34 (https://www.vishay.com/docs/81521/bpw34.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>EHP: electron-hole pair; daerah deplesi: zona bermuatan ruang dengan medan listrik internal pada sambungan PN/PIN.</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat serapan: h·ν ≥ Eg ⇔ λ ≤ 1240 / Eg(eV). Untuk silikon (Eg ≈ 1,12 eV), λ_max ≈ 1107 nm.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Cahaya inframerah 900 nm (E = 1,38 eV) memiliki energi lebih dari 1,12 eV sehingga diserap kuat oleh BPW34; cahaya 1550 nm (E = 0,80 eV) tidak diserap oleh silikon. Latihan: Apakah LED 627 nm mampu membangkitkan arus foto pada BPW34? Jawaban: Ya, karena E = 1,98 eV lebih dari 1,12 eV dan 627 nm berada di dalam rentang 430–1100 nm.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup LED (panjang gelombang, Vf, arus), fotodioda (bias mundur, arus foto), optocoupler (isolasi 5 kV), serta IC optoisolator 4N25 dan PC817; TIDAK membahas OLED (dibahas di bidang 03 FISIKA, rumpun Fotonika dan Serat Optik). Tidak membahas detektor InGaAs untuk telekomunikasi 1310/1550 nm.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan rumus energi foton dari Bab 1B ke operasi detektor Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan semua foton berenergi lebih besar dari Eg menghasilkan responsivitas maksimum yang sama (di atas Eg yang berlebih hilang sebagai panas).</p>
  </details>
  <details>
  <summary><h3>B. Responsivitas (Rλ) dan Efisiensi Kuantum Eksternal (EQE)</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan daya optik datang (watt) dengan arus foto yang dihasilkan (ampere).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung arus foto keluaran dari nilai responsivitas spektral pada panjang gelombang tertentu.</p>
  <h4>Poin bahasan</h4><p>Definisi R(λ) = I_foto / Φe (A/W). Hubungan linier dengan λ selama EQE konstan. Contoh puncak kepekaan BPW34 pada λp ≈ 900 nm (https://www.vishay.com/docs/81521/bpw34.pdf, https://look.ams-osram.com/m/65d547088a09187c/original/BPW-34.pdf). Sumber: Vishay BPW34 (https://www.vishay.com/docs/81521/bpw34.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>R(λ) (A/W): responsivitas spektral; η (EQE): jumlah rata-rata elektron yang terkumpul per foton datang; q = 1,602×10⁻¹⁹ C.</p>
  <h4>Rumus &amp; prosedur</h4><p>R(λ) = η · q · λ / (h · c) ≈ η · λ(nm) / 1240 (satuan A/W). I_foto = R(λ) × Φe.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika fotodioda memiliki EQE = 80% (0,8) pada λ = 900 nm, maka R(900) ≈ 0,8 × 900 / 1240 ≈ 0,58 A/W. Jika daya optik Φe = 100 µW, arus foto I_foto ≈ 58 µA. Latihan: Hitung I_foto jika R = 0,6 A/W dan Φe = 50 µW. Jawaban: I_foto = 0,6 × 50 µW = 30 µA.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup LED (panjang gelombang, Vf, arus), fotodioda (bias mundur, arus foto), optocoupler (isolasi 5 kV), serta IC optoisolator 4N25 dan PC817; TIDAK membahas OLED (dibahas di bidang 03 FISIKA, rumpun Fotonika dan Serat Optik). Profil serapan optik berlapis dengan lapisan anti-refleksi di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Digunakan langsung pada perhitungan tegangan keluaran TIA di Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan angka responsivitas puncak (900 nm) untuk menghitung arus foto pada sumber cahaya biru 465 nm.</p>
  </details>
  <details>
  <summary><h3>C. Arus Gelap (Dark Current) dan Batas Deteksi Minimum</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan arus bocor termal saat fotodioda berada dalam gelap total dan pengaruh suhu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai apakah arus foto target jauh melampaui arus gelap maksimum pada suhu operasi sistem.</p>
  <h4>Poin bahasan</h4><p>Data resmi BPW34 (https://www.vishay.com/docs/81521/bpw34.pdf, https://look.ams-osram.com/m/65d547088a09187c/original/BPW-34.pdf): reverse dark current Iro = 2 nA typ, 30 nA max pada VR = 10 V, E = 0, Ta = 25 °C. Arus gelap meningkat kira-kira 2× setiap kenaikan suhu 10 °C. Sumber: Vishay BPW34 (https://www.vishay.com/docs/81521/bpw34.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Idark / Iro (nA): arus balik fotodioda tanpa iluminasi; SNR: rasio sinyal terhadap derau.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan suhu kasar: Idark(T) ≈ Idark(25°C) × 2^((T−25)/10). Pastikan I_foto_min &gt;lebih dari Idark(T_max).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada BPW34 dengan Idark(max) = 30 nA @ 25 °C, jika suhu naik ke 55 °C (ΔT = +30 °C), Idark(max) bisa naik ≈ 30 × 2³ = 240 nA. Bila sinyal arus foto hanya 500 nA, galat DC mencapai hampir 50%. Latihan: Berapa estimasi Idark tipikal (2 nA @ 25 °C) pada 45 °C? Jawaban: 2 × 2² = 8 nA.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup LED (panjang gelombang, Vf, arus), fotodioda (bias mundur, arus foto), optocoupler (isolasi 5 kV), serta IC optoisolator 4N25 dan PC817; TIDAK membahas OLED (dibahas di bidang 03 FISIKA, rumpun Fotonika dan Serat Optik). Derau tembakan (shot noise) kuantum dibahas mendalam pada Bab 10.</p>
  <h4>Keterkaitan</h4><p>Menentukan pilihan mode fotovoltaik (0 V bias) vs fotokonduktif (reverse bias) di Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan lonjakan arus gelap pada suhu tinggi saat mendesain detektor cahaya sangat redup.</p>
  </details>
  <details>
  <summary><h3>D. Luas Area Aktif, Kapasitansi Sambungan, dan Trade-off Kecepatan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kompromi antara kemampuan menangkap cahaya lemah dan lebar pita respons.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan ukuran area sensitif radiasi, tegangan bias mundur, dan kapasitansi sambungan CD terhadap waktu naik.</p>
  <h4>Poin bahasan</h4><p>BPW34 memiliki area sensitif radiasi besar 7,5 mm² (https://www.vishay.com/docs/81521/bpw34.pdf) untuk menangkap lebih banyak fluks cahaya pada iradians rendah, tetapi menghasilkan kapasitansi sambungan puluhan pF yang membatasi kecepatan tanpa bias mundur. Sumber: Vishay BPW34 (https://www.vishay.com/docs/81521/bpw34.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>A (mm²): luas area aktif fotodioda; CD (pF): kapasitansi sambungan; fc (Hz): frekuensi potong.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kapasitansi sambungan CD menurun saat VR dinaikkan (CD ∝ 1/√(Vbi + VR) pada sambungan tiba-tiba), sehingga memperlebar bandwidth RC.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Memperbesar area aktif 4× mengumpulkan 4× lebih banyak arus foto pada iradians yang sama, tetapi meningkatkan kapasitansi sambungan ~4× sehingga frekuensi potong RC turun jika beban RL tetap. Latihan: Mengapa fotodioda berkecepatan tinggi biasanya memiliki area aktif sangat kecil? Jawaban: Untuk meminimalkan kapasitansi sambungan CD.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup LED (panjang gelombang, Vf, arus), fotodioda (bias mundur, arus foto), optocoupler (isolasi 5 kV), serta IC optoisolator 4N25 dan PC817; TIDAK membahas OLED (dibahas di bidang 03 FISIKA, rumpun Fotonika dan Serat Optik). Tidak menurunkan profil doping intrinsik secara diferensial.</p>
  <h4>Keterkaitan</h4><p>Menjadi pengantar struktur PIN di Bab 7 dan bandwidth TIA di Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Memakai fotodioda area besar tanpa bias mundur untuk menerima pulsa data megabit.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan Fotodioda versus Fototransistor dan Optoisolator</h3></summary>
  <p><strong>Catatan:</strong> Memilih detektor paling tepat berdasarkan kebutuhan kecepatan, penguatan, dan linieritas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan arus keluaran, linieritas, dan waktu respons antara fotodioda PIN dan fototransistor NPN.</p>
  <h4>Poin bahasan</h4><p>Fotodioda PIN seperti BPW34 (https://www.vishay.com/docs/81521/bpw34.pdf) sangat linier dan cepat tetapi arusnya kecil (µA). Fototransistor di dalam PC817X (https://global.sharp/products/device/lineup/data/pdf/datasheet/PC817XxNSZ1B_e.pdf) dan 4N25 (https://www.vishay.com/docs/83725/4n25.pdf) memiliki penguatan internal β sehingga arus mA, namun lebih lambat (µs) dan kurang linier. Sumber: Sharp PC817XxNSZ1B (https://global.sharp/products/device/lineup/data/pdf/datasheet/PC817XxNSZ1B_e.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Fotodioda PIN: detektor cepat-linier tanpa penguatan arus internal; fototransistor: detektor terintegrasi penguat BJT (IC ≈ β × I_foto).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kriteria seleksi: (1) presisi linier/kecepatan tinggi → fotodioda + TIA; (2) sakelar terisolasi sederhana berbiaya rendah → fototransistor optocoupler.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pengukuran tingkat cahaya akurat menggunakan BPW34 yang linier beberapa dekade daya optik; isolasi sinyal kontrol kipas 100 Hz cukup memakai PC817X. Latihan: Mengapa fototransistor lebih lambat dari fotodioda? Jawaban: Karena efek kapasitansi Miller basis-kolektor dan waktu penyimpanan muatan di daerah basis.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup LED (panjang gelombang, Vf, arus), fotodioda (bias mundur, arus foto), optocoupler (isolasi 5 kV), serta IC optoisolator 4N25 dan PC817; TIDAK membahas OLED (dibahas di bidang 03 FISIKA, rumpun Fotonika dan Serat Optik). Tidak membahas avalanche photodiode (APD) karena masuk ranah instrumen optik khusus/bidang fisika.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan perbandingan menuju blok fotodioda (Bab 7–10) dan blok optocoupler (Bab 11–18).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan fototransistor tanpa kompensasi untuk pengukuran iradians linier presisi tinggi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Struktur dan Karakteristik Elektrik Fotodioda (PN &amp; PIN)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah arsitektur sambungan PIN silikon, kurva I-V pada empat kuadran, arus foto, serta pembacaan parameter datasheet seperti BPW34.</p>
  <details>
  <summary><h3>A. Anatomi Fotodioda PIN (P-Intrinsic-N)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan fungsi lapisan intrinsik lebar di antara lapisan P dan N.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan bagaimana lapisan intrinsik meningkatkan efisiensi kuantum dan menurunkan kapasitansi sambungan.</p>
  <h4>Poin bahasan</h4><p>Struktur tiga lapis P⁺–I–N⁺ pada silikon seperti Vishay BPW34 (https://www.vishay.com/docs/81521/bpw34.pdf) dan ams OSRAM BPW 34 (https://look.ams-osram.com/m/65d547088a09187c/original/BPW-34.pdf). Lapisan intrinsik (I) yang terdeplesi penuh memperbesar volume tangkap foton inframerah dekat. Sumber: Vishay BPW34 (https://www.vishay.com/docs/81521/bpw34.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Lapisan intrinsik (I): semikonduktor terdoping sangat ringan; W (lebar deplesi): jarak efektif pemisahan pembawa muatan.</p>
  <h4>Rumus &amp; prosedur</h4><p>CD = ε0 · εr · A / W. Semakin tebal lapisan intrinsik W, semakin kecil kapasitansi CD dan semakin tinggi serapan untuk panjang gelombang mendekati 900 nm.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan εr(Si) ≈ 11,7 dan ε0 = 8,854×10⁻¹² F/m, bila luas A = 7,5×10⁻⁶ m² dan lebar deplesi efektif W = 20 µm, maka CD ≈ (11,7 × 8,854×10⁻¹² × 7,5×10⁻⁶) / 20×10⁻⁶ ≈ 39 pF. Latihan: Jika W digandakan menjadi 40 µm, berapa nilai kapasitansi CD? Jawaban: Sekitar 19,5 pF (turun setengah).</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup LED (panjang gelombang, Vf, arus), fotodioda (bias mundur, arus foto), optocoupler (isolasi 5 kV), serta IC optoisolator 4N25 dan PC817; TIDAK membahas OLED (dibahas di bidang 03 FISIKA, rumpun Fotonika dan Serat Optik). Tidak membahas teknik litografi atau proses difusi fab semikonduktor.</p>
  <h4>Keterkaitan</h4><p>Memperluas konsep kapasitansi dari Bab 6D.</p>
  <h4>Kesalahan umum</h4><p>Menyangka lapisan I bersifat isolator mati; pada bias mundur ia dipenuhi medan listrik untuk menyapu elektron dan lubang.</p>
  </details>
  <details>
  <summary><h3>B. Kurva I-V Fotodioda di Kuadran Ketiga dan Keempat</h3></summary>
  <p><strong>Catatan:</strong> Memetakan daerah operasi fotovoltaik (Q4) versus fotokonduktif (Q3) pada kurva karakteristik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memprediksi arus terminal dan tegangan rangkaian terbuka Voc saat iluminasi berubah.</p>
  <h4>Poin bahasan</h4><p>Persamaan dioda teriluminasi: arus total bergeser ke bawah sebesar arus foto IL (I = Is(exp(V/nVT) − 1) − IL). Di Q4 tegangan positif namun arus negatif (penghasil daya); di Q3 tegangan negatif (reverse bias, mode sensor cepat). Sumber: Kingbright WP7113ID (https://www.kingbrightusa.com/images/catalog/spec/wp7113id.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Isc: arus hubung singkat (V = 0); Voc: tegangan rangkaian terbuka (I = 0); kuadran 3: V kurang dari 0, I kurang dari 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>I = Is·(exp(V/(n·VT)) − 1) − IL; Voc = n·VT·ln(IL/Is + 1). Isc ≈ IL.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat cahaya jatuh pada BPW34 sehingga IL = 50 µA, jika terminal dihubung singkat (V = 0), arus keluar Isc = −50 µA. Jika VR = 10 V diterapkan (Q3), arus tetap mendekati −(50 µA + Idark). Latihan: Pada kuadran mana fotodioda menyerap daya bias untuk kecepatan maksimum? Jawaban: Kuadran ketiga (reverse bias / fotokonduktif).</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup LED (panjang gelombang, Vf, arus), fotodioda (bias mundur, arus foto), optocoupler (isolasi 5 kV), serta IC optoisolator 4N25 dan PC817; TIDAK membahas OLED (dibahas di bidang 03 FISIKA, rumpun Fotonika dan Serat Optik). Tidak membahas desain panel surya daya (MPPT dan fill factor).</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pemilihan bias pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Membalik polaritas pemasangan fotodioda sehingga arus foto justru menumpuk di bias maju dan gagal terdeteksi.</p>
  </details>
  <details>
  <summary><h3>C. Parameter Kunci Datasheet BPW34 (Breakdown, Dark Current, Spectral)</h3></summary>
  <p><strong>Catatan:</strong> Membaca dan membandingkan spesifikasi dua pabrikan besar untuk komponen industri yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menginterpretasikan perbedaan rating tegangan balik maksimum dan kondisi uji antara Vishay BPW34 dan ams OSRAM BPW 34.</p>
  <h4>Poin bahasan</h4><p>Vishay BPW34 (https://www.vishay.com/docs/81521/bpw34.pdf): V(BR) = 60 V @ IR = 100 µA, Iro = 2 nA typ / 30 nA max @ VR = 10 V, pita 430–1100 nm, λp ≈ 900 nm. ams OSRAM BPW 34 (https://look.ams-osram.com/m/65d547088a09187c/original/BPW-34.pdf): VR max = 32 V, Ptot max = 150 mW, Idark = 2 nA typ / 30 nA max @ VR = 10 V. Sumber: Vishay BPW34 (https://www.vishay.com/docs/81521/bpw34.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>V(BR): tegangan tembus balik (breakdown); VR max: tegangan balik kerja maksimum yang dijamin aman; Ptot: disipasi daya total maksimum.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan lintas-sumber (second-source): saat satu BOM mengizinkan BPW34 dari beberapa pabrikan, desain wajib tunduk pada batas terketat (di sini VR ≤ 32 V sesuai versi ams OSRAM).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Rangkaian yang memakai VR = 40 V masih di bawah V(BR) = 60 V Vishay, namun melampaui VR max = 32 V milik ams OSRAM BPW 34. Solusi aman: gunakan VR = 5 V hingga 12 V. Latihan: Pada Ptot max = 150 mW dan VR = 10 V, berapa arus foto maksimum teoritis sebelum melampaui rating daya? Jawaban: I_max = 150 mW / 10 V = 15 mA.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup LED (panjang gelombang, Vf, arus), fotodioda (bias mundur, arus foto), optocoupler (isolasi 5 kV), serta IC optoisolator 4N25 dan PC817; TIDAK membahas OLED (dibahas di bidang 03 FISIKA, rumpun Fotonika dan Serat Optik). Hanya membandingkan parameter kelistrikan utama; varian kemasan SMT BPW34S memiliki footprint berbeda.</p>
  <h4>Keterkaitan</h4><p>Mempraktikkan pembacaan datasheet lintas pabrikan untuk Bab 8–10.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rating tegangan breakdown sebagai tegangan kerja kontinu tanpa menyisakan margin keamanan.</p>
  </details>
  <details>
  <summary><h3>D. Hubungan Linieritas Arus Foto terhadap Iradians</h3></summary>
  <p><strong>Catatan:</strong> Memvalidasi seberapa jauh arus foto sebanding lurus dengan intensitas cahaya datang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi batas atas arus (saturasi resistansi seri) dan batas bawah (arus gelap/derau) dari rentang dinamis linier.</p>
  <h4>Poin bahasan</h4><p>Fotodioda silikon dalam mode arus pendek/reverse bias menunjukkan linieritas sangat baik lintas beberapa orde magnitudo iradians (Ee). Pada aplikasi BPW34 (https://www.vishay.com/docs/81521/bpw34.pdf), arus foto tipikal berada di kisaran puluhan µA pada Ee ≈ 1 mW/cm². Sumber: Vishay BPW34 (https://www.vishay.com/docs/81521/bpw34.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Rentang dinamis (DR): rasio sinyal terbesar linier terhadap sinyal terkecil terdeteksi, DR(dB) = 20·log10(I_max / I_min).</p>
  <h4>Rumus &amp; prosedur</h4><p>I_foto = k · Ee. Jika Ee naik 10×, I_foto naik 10× selama penurunan tegangan pada resistansi beban/seri tidak mendorong dioda ke bias maju.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bila I_min terdeteksi = 100 nA dan I_max linier = 1 mA, rentang dinamis DR = 20·log10(10⁻³ / 10⁻⁷) = 20 × 4 = 80 dB. Latihan: Jika beban resistor RL = 10 kΩ pada suplai VR = 5 V, pada arus berapa dioda mulai masuk bias maju? Jawaban: Saat I_foto · RL lebih dari VR, yakni lebih dari 5 V / 10 kΩ = 0,5 mA.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup LED (panjang gelombang, Vf, arus), fotodioda (bias mundur, arus foto), optocoupler (isolasi 5 kV), serta IC optoisolator 4N25 dan PC817; TIDAK membahas OLED (dibahas di bidang 03 FISIKA, rumpun Fotonika dan Serat Optik). Tidak membahas nonlinieritas pulsa laser nanodetik berenergi tinggi.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 7B dengan batas penguatan TIA di Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Memakai resistor beban terlalu besar pada cahaya terang sehingga tegangan fotodioda terjepit (clipping).</p>
  </details>
  <details>
  <summary><h3>E. Pola Sensitivitas Sudut dan Filter Optik Siang Hari</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan ketergantungan arus foto pada sudut datang cahaya (hukum kosinus) dan gangguan cahaya sekitar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih varian lensa jernih versus filter IR (daylight blocking) untuk menekan gangguan lampu ruangan.</p>
  <h4>Poin bahasan</h4><p>Hukum Lambertian (respons relatif ~cos θ); sensitivitas spektral lebar BPW34 (430–1100 nm, https://www.vishay.com/docs/81521/bpw34.pdf) membuatnya peka terhadap cahaya tampak maupun matahari kecuali diberi filter penahan cahaya tampak. Sumber: Vishay BPW34 (https://www.vishay.com/docs/81521/bpw34.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>θ1/2: sudut setengah sensitivitas; daylight filter: enkapsulan gelap yang memblokir cahaya tampak (&lt;750 nm) dan meneruskan inframerah.</p>
  <h4>Rumus &amp; prosedur</h4><p>I_foto(θ) ≈ I_foto(0°) × cos(θ) untuk permukaan datar ideal. Untuk penolakan interferensi lampu AC 100/120 Hz, kombinasikan filter optik dengan modulasi pembawa.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika cahaya datang miring 60° terhadap normal permukaan fotodioda datar, arus foto turun menjadi sekitar cos(60°) = 50% dari nilai tegak lurus. Latihan: Mengapa remote control TV jarang terganggu cahaya lampu biasa? Jawaban: Memakai filter IR dan modulasi sinyal pembawa (mis. 38 kHz) alih-alih deteksi DC.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup LED (panjang gelombang, Vf, arus), fotodioda (bias mundur, arus foto), optocoupler (isolasi 5 kV), serta IC optoisolator 4N25 dan PC817; TIDAK membahas OLED (dibahas di bidang 03 FISIKA, rumpun Fotonika dan Serat Optik). Analisis optik Fresnel multilapis di luar cakupan bab.</p>
  <h4>Keterkaitan</h4><p>Menutup karakteristik perangkat fotodioda sebelum masuk ke mode bias rangkaian Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Meletakkan fotodioda jernih tanpa selubung optik dekat jendela lalu mengira lonjakan arus siang hari sebagai kerusakan IC.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Mode Operasi Fotodioda: Fotovoltaik vs Fotokonduktif</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan secara kuantitatif operasi bias nol (zero-bias) dengan bias mundur (reverse bias) agar perancang dapat memilih topologi paling tepat.</p>
  <details>
  <summary><h3>A. Mode Fotovoltaik (Zero-Bias) untuk Presisi DC dan Derau Rendah</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis kondisi V = 0 yang meniadakan arus gelap DC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung manfaat penghilangan arus gelap dan menjelaskan mengapa mode ini ideal bagi luxmeter dan instrumen presisi lambat.</p>
  <h4>Poin bahasan</h4><p>Menghubungkan fotodioda langsung ke input virtual ground op-amp sehingga tegangan di terminal dioda 0 V. Pada BPW34 (https://www.vishay.com/docs/81521/bpw34.pdf), Idark → 0 sehingga derau didominasi derau termal Johnson dari resistor umpan balik. Sumber: Vishay BPW34 (https://www.vishay.com/docs/81521/bpw34.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Zero-bias: tegangan DC lintas anoda-katoda = 0 V; virtual ground: simpul input inverting op-amp yang dijaga tetap 0 V oleh umpan balik negatif.</p>
  <h4>Rumus &amp; prosedur</h4><p>V_out = −I_foto × Rf (dengan Idark ≈ 0). Cocok untuk sinyal DC hingga beberapa kHz.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan BPW34 mode fotovoltaik dan Rf = 100 kΩ, arus foto I_foto = 25 µA menghasilkan V_out = −2,5 V (atau +2,5 V pada konfigurasi inverting suplai sesuai polaritas dioda). Latihan: Berapa nilai Rf agar I_foto = 10 µA menghasilkan |V_out| = 1,0 V? Jawaban: Rf = 1,0 V / 10 µA = 100 kΩ.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup LED (panjang gelombang, Vf, arus), fotodioda (bias mundur, arus foto), optocoupler (isolasi 5 kV), serta IC optoisolator 4N25 dan PC817; TIDAK membahas OLED (dibahas di bidang 03 FISIKA, rumpun Fotonika dan Serat Optik). Desain op-amp presisi choppers/zero-drift dibahas pada rumpun Elektronika Analog.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan perbandingan terhadap mode fotokonduktif di Bab 8B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kapasitansi sambungan fotodioda pada V = 0 tetap kecil; kenyataannya CD berada di nilai tertinggi.</p>
  </details>
  <details>
  <summary><h3>B. Mode Fotokonduktif (Reverse Bias) untuk Kecepatan Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis bagaimana bias mundur memperlebar daerah deplesi dan mempercepat respons pulsa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan tegangan bias mundur aman untuk menurunkan kapasitansi sambungan sekaligus membatasi kenaikan arus gelap.</p>
  <h4>Poin bahasan</h4><p>Penerapan VR (umumnya 5–15 V, jauh di bawah batas 32 V ams OSRAM BPW 34 https://look.ams-osram.com/m/65d547088a09187c/original/BPW-34.pdf dan 60 V V(BR) Vishay BPW34 https://www.vishay.com/docs/81521/bpw34.pdf) untuk menurunkan CD dan mempercepat waktu sapu pembawa muatan. Sumber: Vishay BPW34 (https://www.vishay.com/docs/81521/bpw34.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Reverse bias: katoda diberi tegangan lebih positif dari anoda; transit time: waktu pembawa muatan melintasi zona deplesi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih VR dalam rentang aman 5–15 V; periksa kenaikan Idark pada suhu maksimum: pastikan I_foto_min ≥ 10 × Idark(T_max).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan VR = 10 V pada BPW34, waktu naik/turun memendek drastis dibanding mode 0 V, sedangkan Idark tipikal hanya 2 nA @ 25 °C (max 30 nA). Latihan: Jika aplikasi berada pada suhu 25 °C dan menerima sinyal pulsa 20 µA, apakah Idark 30 nA max menjadi masalah? Jawaban: Tidak, karena rasio sinyal/gelap lebih dari 660×.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup LED (panjang gelombang, Vf, arus), fotodioda (bias mundur, arus foto), optocoupler (isolasi 5 kV), serta IC optoisolator 4N25 dan PC817; TIDAK membahas OLED (dibahas di bidang 03 FISIKA, rumpun Fotonika dan Serat Optik). Tidak membahas rangkaian bias tinggi untuk detektor radiasi partikel.</p>
  <h4>Keterkaitan</h4><p>Berpasangan langsung dengan desain stabilitas TIA di Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan VR setinggi mungkin mendekati V(BR) sehingga arus gelap, risiko breakdown termal, dan derau meningkat tanpa perlu.</p>
  </details>
  <details>
  <summary><h3>C. Rangkaian Pembacaan Resistor Beban Pasif Sederhana</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi alternatif termurah tanpa op-amp beserta keterbatasannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung tegangan keluaran dan konstanta waktu RC dari rangkaian seri VR–fotodioda–RL.</p>
  <h4>Poin bahasan</h4><p>Rangkaian pembagi arus: V_out = I_foto × RL. Sederhana untuk sensor deteksi objek/limit optik, namun perubahan tegangan V_out mengubah tegangan balik efektif lintas fotodioda. Sumber: Kingbright WP7113ID (https://www.kingbrightusa.com/images/catalog/spec/wp7113id.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>RL: resistor beban pengubah arus ke tegangan; τ = RL × (CD + C_par): konstanta waktu RC.</p>
  <h4>Rumus &amp; prosedur</h4><p>V_out = I_foto × RL; f_c = 1 / (2π · RL · C_total). Semakin besar RL, semakin tinggi sensitivitas tetapi semakin lambat respons.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika RL = 10 kΩ dan C_total (CD + kabel + input) = 50 pF, frekuensi potong f_c = 1 / (2π × 10⁴ × 50×10⁻¹²) ≈ 318 kHz. Bila RL dinaikkan ke 1 MΩ, f_c anjlok ke 3,18 kHz. Latihan: Hitung V_out untuk I_foto = 40 µA pada RL = 47 kΩ. Jawaban: V_out = 40 µA × 47 kΩ = 1,88 V.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup LED (panjang gelombang, Vf, arus), fotodioda (bias mundur, arus foto), optocoupler (isolasi 5 kV), serta IC optoisolator 4N25 dan PC817; TIDAK membahas OLED (dibahas di bidang 03 FISIKA, rumpun Fotonika dan Serat Optik). Tidak direkomendasikan untuk pengukuran fotometrik presisi tinggi.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan alasan perlunya Transimpedance Amplifier (Bab 9).</p>
  <h4>Kesalahan umum</h4><p>Memasang RL = 1 MΩ lalu menghubungkannya ke input ADC impedansi rendah tanpa buffer sehingga tegangan runtuh.</p>
  </details>
  <details>
  <summary><h3>D. Matriks Pemilihan Mode Operasi Berdasarkan Aplikasi</h3></summary>
  <p><strong>Catatan:</strong> Menyusun kriteria keputusan terukur antara fotovoltaik, fotokonduktif, dan resistor beban.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih mode operasi fotodioda yang paling optimal berdasarkan target bandwidth, sensitivitas cahaya redup, dan biaya.</p>
  <h4>Poin bahasan</h4><p>Perbandingan tiga faktor: (1) presisi &amp; cahaya sangat lemah → fotovoltaik; (2) pulsa cepat/data → fotokonduktif (VR ≤ 15 V untuk BPW34 https://look.ams-osram.com/m/65d547088a09187c/original/BPW-34.pdf); (3) deteksi ambang sederhana → resistor beban pasif. Sumber: Vishay BPW34 (https://www.vishay.com/docs/81521/bpw34.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks trade-off: perbandingan terstruktur antar parameter performa dan kompleksitas rangkaian.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur seleksi: (1) tentukan f_max sinyal; (2) tentukan I_foto_min; (3) bandingkan terhadap Idark(T_max); (4) tetapkan mode dan tegangan VR.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Detektor fluoresensi lambat (10 Hz) dengan sinyal 5 nA wajib memakai mode fotovoltaik agar bebas arus gelap. Sebaliknya, penerima sinyal pulsa 200 kHz dengan arus 50 µA lebih tepat memakai mode fotokonduktif. Latihan: Mode mana yang cocok untuk sensor kecepatan putar encoder 50 kHz? Jawaban: Mode fotokonduktif (reverse bias) agar kapasitansi rendah dan waktu naik cepat.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup LED (panjang gelombang, Vf, arus), fotodioda (bias mundur, arus foto), optocoupler (isolasi 5 kV), serta IC optoisolator 4N25 dan PC817; TIDAK membahas OLED (dibahas di bidang 03 FISIKA, rumpun Fotonika dan Serat Optik). Keputusan biaya BOM massal bergantung pada volume produksi.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 8A–C sebelum perancangan penguat di Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Memilih mode tanpa mempertimbangkan apakah aplikasi membutuhkan respons DC akurat atau respons tepi cepat.</p>
  </details>
  <details>
  <summary><h3>E. Proteksi Input Fotodioda dan Pengaruh Kapasitansi Kabel</h3></summary>
  <p><strong>Catatan:</strong> Mencegah degradasi kecepatan dan kopling EMI pada jalur penghubung fotodioda ke penguat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung tambahan kapasitansi parasitik kabel dan menerapkan teknik guarding atau penempatan PCB pendek.</p>
  <h4>Poin bahasan</h4><p>Kabel koaksial standar memiliki kapasitansi ~100 pF/m, yang dapat dengan cepat melampaui kapasitansi internal BPW34 (https://www.vishay.com/docs/81521/bpw34.pdf) sehingga memicu osilasi atau memperlambat TIA. Sumber: Vishay BPW34 (https://www.vishay.com/docs/81521/bpw34.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>C_par: kapasitansi parasitik jalur PCB dan kabel; guard ring: jejak tembaga sepotensial di sekeliling node sensitif untuk menekan arus bocor PCB.</p>
  <h4>Rumus &amp; prosedur</h4><p>C_total = CD + C_kabel + C_in_amp. Jaga jarak fotodioda ke pin inverting op-amp sesingkat mungkin (&lt;1–2 cm).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kabel sepanjang 0,5 m menambah ~50 pF. Jika kapasitansi internal BPW34 = 40 pF, total kapasitansi melonjak menjadi 90 pF (lebih dari 2×), menurunkan margin fase penguat jika tidak dikompensasi. Latihan: Mengapa node anoda/katoda fotodioda ke input op-amp sebaiknya diberi guard ring? Jawaban: Menekan arus bocor permukaan PCB yang bisa menyaingi arus gelap orde nA.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup LED (panjang gelombang, Vf, arus), fotodioda (bias mundur, arus foto), optocoupler (isolasi 5 kV), serta IC optoisolator 4N25 dan PC817; TIDAK membahas OLED (dibahas di bidang 03 FISIKA, rumpun Fotonika dan Serat Optik). Tata letak PCB frekuensi GHz di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan analisis kompensasi kapasitor umpan balik Cf di Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Memasang fotodioda arus kecil di ujung kabel panjang tanpa perisai sehingga sinyal tertutup dengung AC 50 Hz.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Transimpedance Amplifier (TIA) dan Pengkondisian Sinyal Fotodioda</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas perancangan penguat arus-ke-tegangan berbasis op-amp, kompensasi kapasitor Cf untuk stabilitas, dan penghitungan bandwidth efektif.</p>
  <details>
  <summary><h3>A. Topologi Dasar Transimpedance Amplifier (TIA)</h3></summary>
  <p><strong>Catatan:</strong> Mengonversi arus foto orde mikroampere menjadi tegangan skala volt tanpa membebani fotodioda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung gain transimpedansi, rentang tegangan keluaran, dan memilih arah polaritas fotodioda.</p>
  <h4>Poin bahasan</h4><p>Prinsip virtual ground menjaga tegangan fotodioda konstan (0 V pada fotovoltaik atau tetap VR pada fotokonduktif). Aplikasi praktis untuk BPW34 (https://www.vishay.com/docs/81521/bpw34.pdf) dengan op-amp input bias rendah (FET/CMOS). Sumber: Vishay BPW34 (https://www.vishay.com/docs/81521/bpw34.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Gain transimpedansi (Rf): rasio V_out / I_in dalam satuan V/A (Ω); Ib: arus bias input op-amp.</p>
  <h4>Rumus &amp; prosedur</h4><p>V_out = −I_in × Rf (atau +I_in × Rf tergantung orientasi katoda/anoda). Galat offset akibat bias input: V_err = Ib × Rf.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika BPW34 menghasilkan 50 µA dan diinginkan V_out = 2,5 V, maka Rf = 2,5 V / 50 µA = 50 kΩ (pilih 49,9 kΩ E96). Dengan op-amp FET (Ib = 10 pA), galat DC hanya 10 pA × 50 kΩ = 0,5 µV. Latihan: Hitung galat DC bila memakai op-amp bipolar lama dengan Ib = 100 nA pada Rf = 1 MΩ. Jawaban: V_err = 100 nA × 1 MΩ = 0,1 V (sangat besar!).</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup LED (panjang gelombang, Vf, arus), fotodioda (bias mundur, arus foto), optocoupler (isolasi 5 kV), serta IC optoisolator 4N25 dan PC817; TIDAK membahas OLED (dibahas di bidang 03 FISIKA, rumpun Fotonika dan Serat Optik). Pemodelan internal op-amp transistor tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Mengimplementasikan mode operasi dari Bab 8A dan Bab 8B.</p>
  <h4>Kesalahan umum</h4><p>Memilih op-amp BJT biasa untuk Rf ≥ 1 MΩ sehingga tegangan offset akibat arus bias merusak pembacaan.</p>
  </details>
  <details>
  <summary><h3>B. Kompensasi Stabilitas dengan Kapasitor Umpan Balik (Cf)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan timbulnya puncak gain (noise gain peaking) akibat interaksi kapasitansi fotodioda dengan Rf.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung nilai kapasitor kompensasi Cf agar TIA stabil dengan respons Butterworth (Q = 0,707).</p>
  <h4>Poin bahasan</h4><p>Interaksi C_in = CD + C_cm + C_diff dengan Rf membentuk pole umpan balik yang mengurangi margin fase. Penambahan Cf paralel terhadap Rf memberikan zero untuk menstabilkan loop. Relevan langsung dengan kapasitansi BPW34 (https://www.vishay.com/docs/81521/bpw34.pdf). Sumber: Vishay BPW34 (https://www.vishay.com/docs/81521/bpw34.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>GBP (GBW): gain-bandwidth product op-amp (Hz); C_in: kapasitansi total pada input inverting; Cf: kapasitor kompensasi umpan balik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cf_min ≈ √(C_in / (2π · Rf · GBP)). Frekuensi potong sinyal −3 dB ≈ f_p = 1 / (2π · Rf · Cf).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: C_in = 50 pF, Rf = 100 kΩ, dan op-amp memiliki GBP = 10 MHz. Cf_min ≈ √(50×10⁻¹² / (2π × 10⁵ × 10⁷)) ≈ √(7,96×10⁻²⁴) ≈ 2,8 pF → pilih 3,3 pF. Bandwidth sinyal f_p ≈ 1 / (2π × 10⁵ × 3,3×10⁻¹²) ≈ 482 kHz. Latihan: Apa yang terjadi jika Cf diperbesar menjadi 33 pF? Jawaban: Stabilitas semakin tinggi, tetapi bandwidth turun 10× menjadi ~48 kHz.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup LED (panjang gelombang, Vf, arus), fotodioda (bias mundur, arus foto), optocoupler (isolasi 5 kV), serta IC optoisolator 4N25 dan PC817; TIDAK membahas OLED (dibahas di bidang 03 FISIKA, rumpun Fotonika dan Serat Optik). Penurunan diagram Bode orde tinggi secara simbolik disederhanakan ke formula desain baku.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kapasitansi di Bab 8E dengan performa frekuensi TIA.</p>
  <h4>Kesalahan umum</h4><p>Memasang Rf besar tanpa Cf sehingga TIA berosilasi di frekuensi tinggi yang tampak seperti offset DC aneh pada multimeter.</p>
  </details>
  <details>
  <summary><h3>C. Operasi Catu Tunggal (Single-Supply) dan Tegangan Referensi Virtual</h3></summary>
  <p><strong>Catatan:</strong> Menyesuaikan TIA agar bekerja pada catu tunggal 3,3 V atau 5 V tanpa rel negatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menempatkan tegangan bias referensi Vref pada input non-inverting agar keluaran tetap di dalam ayunan linier op-amp.</p>
  <h4>Poin bahasan</h4><p>Pada sistem mikrokontroler 3,3 V/5 V, input non-inverting op-amp diberi Vref (mis. 0,1 V atau VCC/2), memastikan keluaran tidak terjepit di rel ground. Cocok untuk pembacaan BPW34 (https://www.vishay.com/docs/81521/bpw34.pdf) ke ADC. Sumber: Vishay BPW34 (https://www.vishay.com/docs/81521/bpw34.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Rail-to-rail output (RRO): kemampuan ayunan keluaran mendekati tegangan catu; Vref: titik acuan potensial node non-inverting.</p>
  <h4>Rumus &amp; prosedur</h4><p>V_out = Vref + I_foto × Rf (bila arus foto ditarik dari output menuju input inverting); pastikan Vref cukup untuk mengatasi batas ayunan bawah op-amp.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan suplai 5 V, Vref = 0,25 V, dan ayunan penuh yang diinginkan hingga 4,25 V (rentang 4 V) untuk I_foto_max = 100 µA, maka Rf = 4,0 V / 100 µA = 40 kΩ. Latihan: Mengapa Vref 0,25 V lebih baik daripada 0 V murni pada catu tunggal? Jawaban: Karena op-amp nyata tidak bisa turun persis ke 0,000 V saat arus beban nol.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup LED (panjang gelombang, Vf, arus), fotodioda (bias mundur, arus foto), optocoupler (isolasi 5 kV), serta IC optoisolator 4N25 dan PC817; TIDAK membahas OLED (dibahas di bidang 03 FISIKA, rumpun Fotonika dan Serat Optik). Desain referensi tegangan bandgap terintegrasi di luar cakupan bab.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan keluaran TIA menuju ADC pada Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menganggap keluaran op-amp rail-to-rail dapat benar-benar mencapai 0,000 V di bawah beban.</p>
  </details>
  <details>
  <summary><h3>D. Rangkaian Gain Dapat Dipilih (Auto-Ranging / Switchable Gain)</h3></summary>
  <p><strong>Catatan:</strong> Memperluas rentang dinamis pengukuran cahaya dari kondisi redup hingga sangat terang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang pemilihan resistor Rf bertingkat menggunakan sakelar analog untuk menghindari saturasi op-amp.</p>
  <h4>Poin bahasan</h4><p>Karena arus foto BPW34 (https://www.vishay.com/docs/81521/bpw34.pdf) dapat berubah dari puluhan nA (gelap) hingga beberapa mA (matahari), satu Rf tunggal tidak cukup untuk menjaga resolusi ADC. Sumber: Vishay BPW34 (https://www.vishay.com/docs/81521/bpw34.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Transimpedance switching: pemilihan beberapa nilai Rf paralel (mis. 10 kΩ, 100 kΩ, 1 MΩ) menggunakan MOSFET/sakelar CMOS.</p>
  <h4>Rumus &amp; prosedur</h4><p>R_gain_efektif = Rf_i; letakkan sakelar pada sisi keluaran op-amp bila memungkinkan atau kompensasi resistansi Ron agar tidak mengganggu linieritas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan 3 tingkat Rf (1 kΩ, 10 kΩ, 100 kΩ) dan ADC 12-bit 3,3 V, satu konfigurasi dapat mencakup arus foto dari ~1 µA (resolusi ~8 nA) hingga 3,3 mA. Latihan: Mengapa sakelar harus dipasang dengan kapasitansi bocor kecil? Jawaban: Kapasitansi parasitik sakelar menambah Cf dan C_in sehingga memengaruhi bandwidth dan stabilitas.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup LED (panjang gelombang, Vf, arus), fotodioda (bias mundur, arus foto), optocoupler (isolasi 5 kV), serta IC optoisolator 4N25 dan PC817; TIDAK membahas OLED (dibahas di bidang 03 FISIKA, rumpun Fotonika dan Serat Optik). Algoritma firmware auto-ranging penuh dibahas singkat secara konseptual.</p>
  <h4>Keterkaitan</h4><p>Mengatasi keterbatasan rentang dinamis satu resistor dari Bab 7D.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan resistansi on (Ron) sakelar analog saat memilih Rf kecil (mis. &lt;1 kΩ).</p>
  </details>
  <details>
  <summary><h3>E. Penyaringan Sinyal Keluaran dan Pembatasan Lebar Pita</h3></summary>
  <p><strong>Catatan:</strong> Menekan derau pita lebar dan interferensi frekuensi tinggi setelah penguat TIA.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung frekuensi potong filter low-pass RC pasca-TIA yang sesuai dengan laju perubahan sinyal target.</p>
  <h4>Poin bahasan</h4><p>Filter RC orde-1 di keluaran TIA membatasi derau yang masuk ke tahap ADC (anti-aliasing) serta menekan komponen 100/120 Hz jika tidak diperlukan. Referensi pemakaian dengan detektor BPW34 (https://www.vishay.com/docs/81521/bpw34.pdf). Sumber: Vishay BPW34 (https://www.vishay.com/docs/81521/bpw34.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Anti-aliasing filter: filter lolos-rendah sebelum ADC untuk mencegah lipatan spektrum di atas frekuensi Nyquist fs/2.</p>
  <h4>Rumus &amp; prosedur</h4><p>f_c = 1 / (2π · R_f2 · C_f2). Pilih f_c ≥ 5–10× frekuensi sinyal berguna tetapi jauh di bawah fs/2 untuk margin redaman.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika sinyal perubahan cahaya hanya 10 Hz dan ADC menyampel pada 1 kHz, filter RC dengan R = 10 kΩ dan C = 0,47 µF menghasilkan f_c ≈ 33,9 Hz, menekan derau pita lebar secara efektif. Latihan: Berapa f_c jika R = 1 kΩ dan C = 100 nF? Jawaban: f_c = 1 / (2π × 1000 × 10⁻⁷) ≈ 1,59 kHz.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup LED (panjang gelombang, Vf, arus), fotodioda (bias mundur, arus foto), optocoupler (isolasi 5 kV), serta IC optoisolator 4N25 dan PC817; TIDAK membahas OLED (dibahas di bidang 03 FISIKA, rumpun Fotonika dan Serat Optik). Filter aktif orde tinggi (Sallen-Key) dibahas pada rumpun Elektronika Analog.</p>
  <h4>Keterkaitan</h4><p>Mengantar analisis derau dan antarmuka ADC di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan kapasitor filter besar langsung pada pin keluaran op-amp tanpa resistor seri pengisolasi sehingga op-amp berosilasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Derau, Sensitivitas, dan Aplikasi Pengukuran Fotodioda</h2></summary>
<p><strong>Catatan:</strong> Bab ini menganalisis batas sensitivitas fisik fotodioda, perhitungan derau termal serta tembakan, dan penerapan sistem pengukuran cahaya terkalibrasi.</p>
  <details>
  <summary><h3>A. Sumber Derau Utama pada Sistem Fotodioda-TIA</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi kontribusi derau termal (Johnson), derau tembakan (shot noise), dan derau tegangan op-amp.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung rapat arus derau dari resistor umpan balik dan arus gelap/foto untuk memprediksi lantai derau sistem.</p>
  <h4>Poin bahasan</h4><p>Derau termal Rf menurun jika Rf diperbesar (i_n,R = √(4kT/Rf)), sementara tegangan keluaran sinyal naik sebanding Rf sehingga rasio sinyal-terhadap-derau (SNR) membaik dengan menaikkan Rf. Contoh dengan Idark BPW34 (https://www.vishay.com/docs/81521/bpw34.pdf). Sumber: Vishay BPW34 (https://www.vishay.com/docs/81521/bpw34.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>i_n,R: rapat arus derau termal (A/√Hz); i_n,shot: rapat arus derau tembakan (A/√Hz); k = 1,381×10⁻²³ J/K.</p>
  <h4>Rumus &amp; prosedur</h4><p>i_n,R = √(4·k·T / Rf); i_n,shot = √(2·q·(I_foto + I_dark)). Total arus derau RMS dalam bandwidth Δf: I_n,rms = √(Δf · (i_n,R² + i_n,shot²)).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada T = 300 K dan Rf = 100 kΩ, i_n,R = √(4 × 1,381×10⁻²³ × 300 / 10⁵) ≈ 0,41 pA/√Hz. Dalam bandwidth Δf = 1 kHz, arus derau termal RMS ≈ 0,41 pA × √1000 ≈ 12,9 pA (jauh di bawah sinyal nA). Latihan: Jika Rf dinaikkan 4× menjadi 400 kΩ, berapa faktor perubahan i_n,R? Jawaban: Turun menjadi setengahnya (0,205 pA/√Hz).</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup LED (panjang gelombang, Vf, arus), fotodioda (bias mundur, arus foto), optocoupler (isolasi 5 kV), serta IC optoisolator 4N25 dan PC817; TIDAK membahas OLED (dibahas di bidang 03 FISIKA, rumpun Fotonika dan Serat Optik). Kontribusi noise gain op-amp e_n × (1 + Rf/Z_in) diulas ringkas tanpa integrasi spektral penuh.</p>
  <h4>Keterkaitan</h4><p>Melengkapi desain TIA Bab 9 dengan evaluasi batas deteksi minimum.</p>
  <h4>Kesalahan umum</h4><p>Mengira memperbesar Rf memperburuk SNR karena tegangan derau naik; sebenarnya sinyal naik ∝ Rf sedangkan derau termal hanya naik ∝ √Rf.</p>
  </details>
  <details>
  <summary><h3>B. Noise-Equivalent Power (NEP) dan Sensitivitas Minimum</h3></summary>
  <p><strong>Catatan:</strong> Mengukur daya optik terkecil yang dapat dibedakan dari derau sistem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung NEP dari rapat arus derau total dan responsivitas fotodioda.</p>
  <h4>Poin bahasan</h4><p>NEP menyatakan daya optik yang menghasilkan SNR = 1 pada bandwidth 1 Hz. Semakin kecil NEP (satuan W/√Hz), semakin sensitif detektor. Diterapkan pada parameter R(λ) BPW34 (https://www.vishay.com/docs/81521/bpw34.pdf). Sumber: Vishay BPW34 (https://www.vishay.com/docs/81521/bpw34.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>NEP (W/√Hz): daya optik setara derau; P_min = NEP × √Δf: daya optik minimum untuk SNR = 1 pada bandwidth Δf.</p>
  <h4>Rumus &amp; prosedur</h4><p>NEP = i_n,total / R(λ); P_min(SNR=1) = NEP × √Δf.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika rapat arus derau total i_n,total = 0,5 pA/√Hz dan R(900 nm) = 0,6 A/W, maka NEP = 0,5×10⁻¹² / 0,6 ≈ 8,3×10⁻¹³ W/√Hz (0,83 pW/√Hz). Pada Δf = 100 Hz, P_min ≈ 8,3 pW. Latihan: Untuk SNR = 10 pada bandwidth sama, berapa daya optik minimum? Jawaban: 10 × 8,3 pW = 83 pW.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup LED (panjang gelombang, Vf, arus), fotodioda (bias mundur, arus foto), optocoupler (isolasi 5 kV), serta IC optoisolator 4N25 dan PC817; TIDAK membahas OLED (dibahas di bidang 03 FISIKA, rumpun Fotonika dan Serat Optik). Tidak membahas indeks detektivitas spesifik D* untuk detektor IR kriogenik.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan R(λ) Bab 6B dengan derau Bab 10A.</p>
  <h4>Kesalahan umum</h4><p>Menyebutkan sensitivitas minimum dalam watt tanpa menyertakan bandwidth pengukuran Δf.</p>
  </details>
  <details>
  <summary><h3>C. Resolusi Pengukuran, Kuantisasi ADC, dan Kalibrasi</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan keluaran analog TIA dengan konverter analog-ke-digital (ADC).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung resolusi arus foto per bit (LSB) dan menerapkan kalibrasi titik-gelap (zero offset) serta faktor skala.</p>
  <h4>Poin bahasan</h4><p>Persamaan konversi tegangan ADC ke arus foto dan iradians Ee (mW/cm²). Kalibrasi nol saat sensor ditutup rapat guna menghilangkan offset op-amp dan Idark. Sumber: Kingbright WP7113ID (https://www.kingbrightusa.com/images/catalog/spec/wp7113id.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>LSB: least significant bit (langkah tegangan terkecil ADC); V_LSB = Vref_ADC / 2^N; zero calibration: pengurangan nilai bacaan gelap.</p>
  <h4>Rumus &amp; prosedur</h4><p>V_LSB = Vref_ADC / 2^N; I_LSB = V_LSB / Rf; Ee = (I_foto / (R(λ) · A_aktif)).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ADC 12-bit (4096 tingkat) dengan Vref = 3,3 V dan Rf = 100 kΩ: V_LSB = 3,3 / 4096 ≈ 0,806 mV, sehingga I_LSB ≈ 8,06 nA. Latihan: Jika bacaan gelap = 12 hitungan (counts) dan bacaan terang = 1012 counts, berapa arus foto bersih? Jawaban: (1012 − 12) × 8,06 nA ≈ 8,06 µA.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup LED (panjang gelombang, Vf, arus), fotodioda (bias mundur, arus foto), optocoupler (isolasi 5 kV), serta IC optoisolator 4N25 dan PC817; TIDAK membahas OLED (dibahas di bidang 03 FISIKA, rumpun Fotonika dan Serat Optik). Tidak membahas koreksi spektral optik laboratorium NIST.</p>
  <h4>Keterkaitan</h4><p>Meneruskan sinyal terfilter dari Bab 9E ke pemrosesan digital.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan pembacaan ADC mentah tanpa pengurangan zero offset sehingga error besar di intensitas rendah.</p>
  </details>
  <details>
  <summary><h3>D. Aplikasi Sensor Cahaya Lingkungan dan Penghitung Pulsa Optik</h3></summary>
  <p><strong>Catatan:</strong> Studi kasus penerapan fotodioda BPW34 pada dua skenario dunia nyata berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang blok perangkat keras untuk pemantauan iradians otomatis serta gerbang optik penghitung kecepatan.</p>
  <h4>Poin bahasan</h4><p>Kasus 1: Lux/iradians logger lambat memakai BPW34 (https://www.vishay.com/docs/81521/bpw34.pdf) mode fotovoltaik + TIA. Kasus 2: Photo-interrupter dengan LED IR dan fotodioda mode fotokonduktif + komparator histeresis (Schmitt trigger). Sumber: Vishay BPW34 (https://www.vishay.com/docs/81521/bpw34.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Histeresis: selisih ambang tegangan naik dan turun pada komparator untuk mencegah osilasi palsu (chattering) saat tepi sinyal melintas lambat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur desain gerbang optik: (1) pastikan arus foto saat terbuka &gt;lebih dari ambang; (2) pastikan kebocoran cahaya saat tertutup &lt;kurang dari ambang; (3) tambahkan histeresis 10–20% dari ayunan tegangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada photo-interrupter berayunan 0,2 V (gelap) hingga 3,0 V (terang), tetapkan ambang naik = 1,8 V dan ambang turun = 1,4 V (histeresis 0,4 V) agar transisi bersih. Latihan: Mengapa resistor pull-up/umpan balik positif wajib pada komparator histeresis? Jawaban: Untuk mengunci tepi transisi agar tidak memicu hitungan ganda akibat derau.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup LED (panjang gelombang, Vf, arus), fotodioda (bias mundur, arus foto), optocoupler (isolasi 5 kV), serta IC optoisolator 4N25 dan PC817; TIDAK membahas OLED (dibahas di bidang 03 FISIKA, rumpun Fotonika dan Serat Optik). Tidak membahas pemrosesan sinyal kamera atau sensor CMOS gambar.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan penggunaan praktis seluruh teori fotodioda Bab 6–10.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan keluaran fotodioda lambat langsung ke pin interrupt digital tanpa komparator histeresis.</p>
  </details>
  <details>
  <summary><h3>E. Troubleshooting Rangkaian Fotodioda dan TIA</h3></summary>
  <p><strong>Catatan:</strong> Langkah diagnostik sistematis untuk mengatasi keluaran macet, derau berlebih, atau osilasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memisahkan penyebab kerusakan antara polaritas dioda, saturasi cahaya sekitar, osilasi TIA, dan kebocoran papan.</p>
  <h4>Poin bahasan</h4><p>Checklist lapangan: uji tegangan DC di node inverting (harus ≈ Vref), uji dengan sensor ditutup rapat, verifikasi arah polaritas anoda/katoda BPW34 (https://www.vishay.com/docs/81521/bpw34.pdf), dan periksa kemungkinan osilasi pita lebar menggunakan osiloskop. Sumber: Vishay BPW34 (https://www.vishay.com/docs/81521/bpw34.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Saturasi rel: keluaran op-amp menempel di VCC atau GND; DC offset error: selisih pembacaan nyata terhadap nol ideal saat gelap.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur uji: (1) tutup sensor → ukur V_out; (2) jika menempel di rel, periksa polaritas dioda &amp; Rf; (3) jika bergelombang 100 Hz, periksa cahaya lampu; (4) jika berosilasi MHz, periksa Cf.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika V_out tetap 4,9 V (catu 5 V) bahkan saat BPW34 ditutup lakban hitam rapat, kemungkinan besar dioda terbalik, jalur input terbuka, atau cahaya bocor melalui belakang PCB FR-4 tipis. Latihan: Apa yang harus diperiksa bila sinyal AC 100 Hz menumpuk pada bacaan? Jawaban: Interferensi lampu ruangan (frekuensi 2× jala-jala 50 Hz).</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup LED (panjang gelombang, Vf, arus), fotodioda (bias mundur, arus foto), optocoupler (isolasi 5 kV), serta IC optoisolator 4N25 dan PC817; TIDAK membahas OLED (dibahas di bidang 03 FISIKA, rumpun Fotonika dan Serat Optik). Tidak membahas kegagalan kristal semikonduktor di bawah mikroskop elektron.</p>
  <h4>Keterkaitan</h4><p>Menutup blok fotodioda (Bab 6–10) dan membuka blok optocoupler (Bab 11–18).</p>
  <h4>Kesalahan umum</h4><p>Mengecek osilasi MHz hanya memakai multimeter DC sehingga masalah stabilitas tidak terdeteksi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Arsitektur Optocoupler dan Prinsip Isolasi Galvanis 5 kV</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah struktur fisik internal optocoupler, jalur dielektrik penghalang tegangan tinggi, serta alasan keselamatan listrik pada rating isolasi 5 kVrms.</p>
  <details>
  <summary><h3>A. Anatomi Internal Optocoupler (IRED, Dielektrik, dan Detektor)</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan susunan fisik pemancar inframerah, medium optik isolasi, dan fotodetektor dalam satu kemasan tertutup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana sinyal listrik melintasi penghalang isolasi dalam bentuk foton tanpa sambungan konduktif.</p>
  <h4>Poin bahasan</h4><p>Struktur double transfer mold pada Sharp PC817X (https://global.sharp/products/device/lineup/data/pdf/datasheet/PC817XxNSZ1B_e.pdf) dan konstruksi DIP-6 pada Vishay 4N25 (https://www.vishay.com/docs/83725/4n25.pdf). Kapasitansi kopling input-output kurang dari 0,5 pF pada 4N25 menekan arus bocor AC lintas isolasi. Sumber: Sharp PC817XxNSZ1B (https://global.sharp/products/device/lineup/data/pdf/datasheet/PC817XxNSZ1B_e.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>IRED: infrared emitting diode; Viso(rms): tegangan uji isolasi input-output efektif; Cio: kapasitansi parasitik antara sisi primer dan sekunder.</p>
  <h4>Rumus &amp; prosedur</h4><p>Arus bocor AC kapasitif lintas isolasi: I_leak = 2π · f · Cio · V_AC. Dengan Cio = 0,5 pF, f = 50 Hz, V_AC = 230 V, I_leak ≈ 36 nA.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada V_AC = 230 V, 50 Hz, dengan Cio = 0,5 pF (4N25), arus bocor kapasitif hanya ~36 nA, sangat aman di bawah batas arus sentuh. Latihan: Jika ada transient 5000 V/µs (dV/dt) melintasi Cio = 0,5 pF, berapa arus displacement? Jawaban: I = C · dV/dt = 0,5×10⁻¹² × 5×10⁹ = 2,5 mA.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup LED (panjang gelombang, Vf, arus), fotodioda (bias mundur, arus foto), optocoupler (isolasi 5 kV), serta IC optoisolator 4N25 dan PC817; TIDAK membahas OLED (dibahas di bidang 03 FISIKA, rumpun Fotonika dan Serat Optik). Tidak membahas isolator digital kapasitif/magnetik (iCoupler/ISO77xx).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan blok LED (Bab 2–5) dan detektor (Bab 6–10) menjadi satu paket IC.</p>
  <h4>Kesalahan umum</h4><p>Menyatukan jalur ground primer dan sekunder pada PCB padahal menggunakan optocoupler 5 kV.</p>
  </details>
  <details>
  <summary><h3>B. Arti Rating Isolasi 5 kVrms (Viso) versus Tegangan Kerja (VIORM)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan tegangan uji dielektrik sesaat (1 menit) dengan tegangan kerja kontinu seumur hidup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menafsirkan rating Viso = 5000 Vrms pada datasheet PC817X dan 4N25 tanpa menyamakannya dengan tegangan operasi harian.</p>
  <h4>Poin bahasan</h4><p>PC817X (https://global.sharp/products/device/lineup/data/pdf/datasheet/PC817XxNSZ1B_e.pdf) dan Vishay 4N25 (https://www.vishay.com/docs/83725/4n25.pdf) memiliki rating uji isolasi 5000 Vrms (AC 1 menit). Namun JEDEC mencatat nilai awal lebih rendah untuk 4N25 (2500 V) tergantung sertifikasi; tegangan kerja puncak kontinu jauh di bawah 5 kV. Sumber: Sharp PC817XxNSZ1B (https://global.sharp/products/device/lineup/data/pdf/datasheet/PC817XxNSZ1B_e.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Viso(rms): tegangan uji ketahanan dielektrik jangka pendek (umumnya 1 menit); VIORM: tegangan kerja puncak berulang maksimum; V_IOTM: tegangan surja transien maksimum.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan desain aman: jangan pernah menganggap 5 kVrms berarti komponen boleh beroperasi kontinu pada 5000 VAC. Periksa nilai VIORM, sertifikasi UL/CSA/VDE, dan jarak PCB.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Catu daya 230 VAC (puncak 325 V) membutuhkan isolasi yang diuji jauh lebih tinggi (mis. 3–5 kVrms) untuk tahan terhadap surja petir dan switching jaringan. Latihan: Mengapa 4N25 memiliki Viso = 5000 Vrms namun jarak antar-kaki DIP-6 hanya ~7,62 mm? Jawaban: Rating 5 kVrms berlaku bagi barier dielektrik internal dan pengujian pabrik; di PCB tetap perlu slot/creepage yang memadai.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup LED (panjang gelombang, Vf, arus), fotodioda (bias mundur, arus foto), optocoupler (isolasi 5 kV), serta IC optoisolator 4N25 dan PC817; TIDAK membahas OLED (dibahas di bidang 03 FISIKA, rumpun Fotonika dan Serat Optik). Standar penuh IEC 60747-5-5 / IEC 62368-1 hanya dirujuk pada level konseptual rekayasa.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan keselamatan tata letak PCB pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan jarak rambat (creepage) di permukaan PCB meskipun komponen di atasnya berating 5 kV.</p>
  </details>
  <details>
  <summary><h3>C. Jarak Rambat (Creepage) dan Jarak Udara (Clearance) Kemasan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan jalur rambat permukaan plastik dan jarak garis lurus di udara antara pin input dan output.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan definisi clearance dan creepage serta memilih opsi wide-lead spacing bila tegangan kerja tinggi.</p>
  <h4>Poin bahasan</h4><p>Opsi kemasan PC817X (https://global.sharp/products/device/lineup/data/pdf/datasheet/PC817XxNSZ1B_e.pdf): DIP-4 standar, wide-lead spacing, dan SMT gullwing. Risiko debu dan kelembapan (pollution degree) menurunkan kekuatan isolasi permukaan PCB. Sumber: Sharp PC817XxNSZ1B (https://global.sharp/products/device/lineup/data/pdf/datasheet/PC817XxNSZ1B_e.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Clearance: jarak terpendek di udara antara dua konduktor bertegangan; creepage: jarak terpendek mengikuti permukaan isolator padat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tindakan desain PCB: (1) pastikan tidak ada jejak tembaga atau silkscreen konduktif di bawah badan IC; (2) bila perlu, tambahkan celah udara (routing slot/cutout) untuk memperpanjang jalur creepage.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menambah slot selebar 1–2 mm di bawah PC817X pada PCB memaksa jalur rambat permukaan memutar di tepi slot atau melewati celah udara bersih sehingga menekan risiko pelacakan arus (tracking) pada kelembapan tinggi. Latihan: Mana yang dapat diperbesar dengan menambahkan lubang slot pada PCB? Jawaban: Creepage (jarak rambat permukaan).</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup LED (panjang gelombang, Vf, arus), fotodioda (bias mundur, arus foto), optocoupler (isolasi 5 kV), serta IC optoisolator 4N25 dan PC817; TIDAK membahas OLED (dibahas di bidang 03 FISIKA, rumpun Fotonika dan Serat Optik). Angka tabel minimum creepage spesifik per kelas produk wajib merujuk standar IEC/UL terbaru.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman Viso pada Bab 11B.</p>
  <h4>Kesalahan umum</h4><p>Mengisi ground plane di bawah kaki tengah optocoupler yang memotong jarak isolasi menjadi separuh.</p>
  </details>
  <details>
  <summary><h3>D. Isolasi Sinyal, Eliminasi Ground Loop, dan Penggeser Level</h3></summary>
  <p><strong>Catatan:</strong> Tiga fungsi rekayasa utama optocoupler dalam sistem elektronika industri dan daya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan kapan masalah dengung ground loop atau beda potensial dapat dipecahkan dengan optocoupler.</p>
  <h4>Poin bahasan</h4><p>Memutus jalur arus tanah bersama antara PLC dan sensor lapangan; menggeser sinyal logika 3,3 V/5 V menuju sirkuit 24 V atau sisi mengambang (floating). Referensi keluarga PC817X (https://global.sharp/products/device/lineup/data/pdf/datasheet/PC817XxNSZ1B_e.pdf) dan 4N25 (https://www.vishay.com/docs/83725/4n25.pdf). Sumber: Sharp PC817XxNSZ1B (https://global.sharp/products/device/lineup/data/pdf/datasheet/PC817XxNSZ1B_e.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Ground loop: arus parasitik yang mengalir melalui dua titik ground yang berbeda potensial; floating ground: referensi 0 V lokal yang terisolasi dari bumi/sisi lain.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi kebutuhan: (1) ada bahaya kejut listrik → wajib isolasi diperkuat; (2) ada beda potensial ground lebih dari beberapa volt → isolasi sinyal; (3) hanya geser level 3,3V↔5V tanpa bahaya → level shifter biasa sudah cukup.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kontroler motor 24 V yang berjarak 30 m dari panel PLC mengalami selisih tegangan ground beberapa volt saat motor mulai; memasang PC817X di input PLC memutus loop arus tersebut sepenuhnya. Latihan: Apakah optocoupler bisa mentransfer daya untuk menyalakan mikrokontroler? Jawaban: Tidak; optocoupler hanya mentransfer sinyal, sisi output tetap membutuhkan suplai terisolasi tersendiri.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup LED (panjang gelombang, Vf, arus), fotodioda (bias mundur, arus foto), optocoupler (isolasi 5 kV), serta IC optoisolator 4N25 dan PC817; TIDAK membahas OLED (dibahas di bidang 03 FISIKA, rumpun Fotonika dan Serat Optik). Tidak membahas DC-DC converter terisolasi untuk suplai sekunder.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori isolasi menuju parameter CTR pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menganggap optocoupler membuat sisi sekunder menyala tanpa sumber daya lokal di sisi output.</p>
  </details>
  <details>
  <summary><h3>E. Tipe Keluaran Optocoupler: Fototransistor vs Fotodarlington vs Logika</h3></summary>
  <p><strong>Catatan:</strong> Memetakan posisi PC817 dan 4N25 di dalam spektrum jenis optocoupler komersial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih keluarga optocoupler fototransistor dasar atau merencanakan kapan memerlukan tahap penguat eksternal.</p>
  <h4>Poin bahasan</h4><p>Fokus buku pada fototransistor tunggal: PC817X (DIP-4, 4-pin, tanpa pin basis eksternal, https://global.sharp/products/device/lineup/data/pdf/datasheet/PC817XxNSZ1B_e.pdf) dan 4N25 (DIP-6, 6-pin, dengan pin basis eksternal, https://www.vishay.com/docs/83725/4n25.pdf). Pembanding singkat kelas lain untuk konteks batas cakupan. Sumber: Sharp PC817XxNSZ1B (https://global.sharp/products/device/lineup/data/pdf/datasheet/PC817XxNSZ1B_e.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Fototransistor tunggal: detektor NPN dengan atau tanpa akses pin basis; CTR tinggi sedang, kecepatan beberapa µs.</p>
  <h4>Rumus &amp; prosedur</h4><p>Seleksi cepat: (1) hemat ruang PCB &amp; tanpa butuh akses basis → PC817X (DIP-4); (2) perlu atur kecepatan/bias basis eksternal → 4N25 (DIP-6).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk papan catu daya kompak dengan 1 jalur umpan balik tegangan, PC817X lebih ringkas (4 pin) dibanding 4N25 (6 pin). Latihan: Pin tambahan apa yang dimiliki 4N25 dibanding PC817? Jawaban: Pin basis fototransistor (pin 6 pada DIP-6) dan 1 pin tidak terhubung (NC, pin 3).</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup LED (panjang gelombang, Vf, arus), fotodioda (bias mundur, arus foto), optocoupler (isolasi 5 kV), serta IC optoisolator 4N25 dan PC817; TIDAK membahas OLED (dibahas di bidang 03 FISIKA, rumpun Fotonika dan Serat Optik). Tidak mengulas mendalam optocoupler TRIAC (MOC30xx) atau high-speed CMOS gate.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan langsung ke Bab 13 (PC817) dan Bab 14 (4N25).</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan pin 3 (NC) 4N25 ke jalur sinyal tegangan tinggi sehingga melanggar jarak isolasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Current Transfer Ratio (CTR) dan Karakteristik Transfer</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah parameter terpenting optocoupler, yaitu CTR, beserta ketergantungannya terhadap arus input IF, suhu lingkungan, dan penuaan.</p>
  <details>
  <summary><h3>A. Definisi Current Transfer Ratio (CTR) dan Perhitungan Arus</h3></summary>
  <p><strong>Catatan:</strong> Menghitung hubungan arus keluaran kolektor IC terhadap arus masukan LED IF.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan nilai CTR minimum dan maksimum untuk memastikan saturasi penuh maupun margin desain.</p>
  <h4>Poin bahasan</h4><p>CTR = (IC / IF) × 100%. Pada Sharp PC817X (https://global.sharp/products/device/lineup/data/pdf/datasheet/PC817XxNSZ1B_e.pdf): CTR = 50–600% @ IF = 5 mA, VCE = 5 V. Pada Vishay 4N25 (https://www.vishay.com/docs/83725/4n25.pdf): CTR min 20% @ IF = 10 mA, VCE = 10 V (4N27/4N28 min 10%). Sumber: Sharp PC817XxNSZ1B (https://global.sharp/products/device/lineup/data/pdf/datasheet/PC817XxNSZ1B_e.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>CTR (%): rasio arus kolektor output terhadap arus maju input; CTR_sat: CTR pada kondisi VCE rendah (saturasi).</p>
  <h4>Rumus &amp; prosedur</h4><p>IC_min = IF × (CTR_min / 100); IF_min = IC_dibutuhkan / (CTR_min / 100).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk menarik beban RL = 2 kΩ dari VCC = 5 V (IC_sat ≈ 2,4 mA dengan VCE(sat) = 0,2 V) memakai PC817X grade dasar (CTR_min = 50%), arus input minimum IF_min = 2,4 mA / 0,50 = 4,8 mA. Dengan margin 2× untuk suhu &amp; penuaan, pilih IF ≈ 10 mA. Latihan: Hitung IF_min untuk IC = 3 mA memakai 4N25 (CTR_min = 20%) tanpa margin. Jawaban: IF_min = 3 / 0,20 = 15 mA.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup LED (panjang gelombang, Vf, arus), fotodioda (bias mundur, arus foto), optocoupler (isolasi 5 kV), serta IC optoisolator 4N25 dan PC817; TIDAK membahas OLED (dibahas di bidang 03 FISIKA, rumpun Fotonika dan Serat Optik). Perhitungan dinamis pengisian kapasitor beban dibahas pada Bab 15.</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi perhitungan semua rangkaian di Bab 13–17.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai CTR tipikal (mis. 150%) alih-alih CTR minimum saat menghitung resistor input.</p>
  </details>
  <details>
  <summary><h3>B. Kurva CTR terhadap Arus Input (IF) dan Saturasi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa CTR tidak konstan melainkan memuncak di sekitar IF tertentu lalu turun pada arus rendah/tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan titik kerja IF optimal yang memberikan CTR stabil tanpa pemborosan daya.</p>
  <h4>Poin bahasan</h4><p>Efisiensi LED dan penguatan β fototransistor sama-sama berubah terhadap arus. Pada PC817X (https://global.sharp/products/device/lineup/data/pdf/datasheet/PC817XxNSZ1B_e.pdf), CTR diuji standar pada IF = 5 mA; pada 4N25 (https://www.vishay.com/docs/83725/4n25.pdf), uji standar berada di IF = 10 mA. Sumber: Sharp PC817XxNSZ1B (https://global.sharp/products/device/lineup/data/pdf/datasheet/PC817XxNSZ1B_e.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>CTR_normalized: rasio CTR pada IF atau suhu tertentu dibandingkan titik uji standar (1,0).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah evaluasi: (1) cari kurva Normalized CTR vs IF pada datasheet; (2) periksa faktor kali pada IF rencana Anda; (3) kalikan CTR_min spesifikasi dengan faktor tersebut sebelum menghitung margin.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika sebuah desain menurunkan IF dari 5 mA menjadi 0,5 mA untuk menghemat daya, kurva Normalized CTR mungkin turun menjadi ~0,5× sehingga CTR efektif jatuh separuh dari nilai minimum tabel. Latihan: Mengapa menaikkan IF jauh ke 40 mA tidak otomatis menggandakan efisiensi CTR? Jawaban: Karena efisiensi IRED dan β fototransistor mengalami penurunan (roll-off) pada arus tinggi.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup LED (panjang gelombang, Vf, arus), fotodioda (bias mundur, arus foto), optocoupler (isolasi 5 kV), serta IC optoisolator 4N25 dan PC817; TIDAK membahas OLED (dibahas di bidang 03 FISIKA, rumpun Fotonika dan Serat Optik). Kurva pasti berbeda antar pabrikan dan batch produksi; selalu rujuk datasheet aktual.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman Bab 12A untuk aplikasi daya rendah.</p>
  <h4>Kesalahan umum</h4><p>Menguji optocoupler pada IF = 5 mA lalu langsung menganggap nilai CTR sama ketika bekerja di IF = 0,2 mA.</p>
  </details>
  <details>
  <summary><h3>C. Variasi CTR terhadap Suhu, Penuaan, dan Pemeringkatan (Binning)</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan tiga faktor penurunan CTR sekaligus dalam analisis worst-case.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung margin desain total agar rangkaian tetap beroperasi normal pada suhu tinggi dan akhir umur pakai.</p>
  <h4>Poin bahasan</h4><p>PC817X tersedia dalam beberapa rank/bin CTR (mis. A, B, C, D) dalam rentang total 50–600% (https://global.sharp/products/device/lineup/data/pdf/datasheet/PC817XxNSZ1B_e.pdf). Pada suhu +70 °C hingga +100 °C, CTR turun sekitar 20–40%; penuaan IRED bertahun-tahun dapat menurunkan CTR tambahan 20–50%. Sumber: Sharp PC817XxNSZ1B (https://global.sharp/products/device/lineup/data/pdf/datasheet/PC817XxNSZ1B_e.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>CTR rank/bin: kode huruf pengelompokan pabrik untuk mempersempit lebar variasi CTR; EOL (End of Life): kondisi akhir umur desain.</p>
  <h4>Rumus &amp; prosedur</h4><p>CTR_EOL_min = CTR_min × k_suhu × k_umur. Contoh konservatif: k_suhu = 0,7 dan k_umur = 0,6 → faktor gabungan 0,42.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika PC817X memiliki CTR_min = 50% (0,50), pada kondisi akhir umur dan suhu panas: CTR_EOL_min ≈ 0,50 × 0,7 × 0,6 = 21% (0,21). Untuk IC = 1 mA, IF desain ≥ 1 / 0,21 ≈ 4,8 mA (pilih 6–10 mA). Latihan: Mengapa memilih rank CTR lebih sempit penting pada loop umpan balik analog catu daya? Jawaban: Agar penguatan loop (loop gain) tidak berubah terlalu liar (12× lipat antara 50% hingga 600%) antar unit produksi.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup LED (panjang gelombang, Vf, arus), fotodioda (bias mundur, arus foto), optocoupler (isolasi 5 kV), serta IC optoisolator 4N25 dan PC817; TIDAK membahas OLED (dibahas di bidang 03 FISIKA, rumpun Fotonika dan Serat Optik). Tidak membahas sertifikasi umur militer spesifik.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan degradasi lumen Bab 5D ke perhitungan optocoupler.</p>
  <h4>Kesalahan umum</h4><p>Merancang loop kontrol stabil memakai PC817 tanpa rank CTR sehingga sebagian unit berosilasi karena CTR terlalu tinggi.</p>
  </details>
  <details>
  <summary><h3>D. Tegangan Saturasi VCE(sat) dan Kondisi Aktif vs Saturasi</h3></summary>
  <p><strong>Catatan:</strong> Membedakan operasi sakelar jenuh (VCE(sat) rendah) dari operasi linier (VCE tinggi).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi level logika LOW yang aman di sisi penerima mikrokontroler.</p>
  <h4>Poin bahasan</h4><p>Sharp PC817X (https://global.sharp/products/device/lineup/data/pdf/datasheet/PC817XxNSZ1B_e.pdf): VCE(sat) typ 0,1 V, max 0,2 V @ IF = 20 mA, IC = 1 mA. Saat beroperasi dalam saturasi (VCE ≈ 0,2–0,4 V), CTR efektif jauh lebih rendah daripada saat VCE = 5–10 V. Sumber: Sharp PC817XxNSZ1B (https://global.sharp/products/device/lineup/data/pdf/datasheet/PC817XxNSZ1B_e.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>VCE(sat): tegangan kolektor-emitor saat fototransistor menghantar penuh (saturasi); VIL(max): tegangan maksimum input digital yang dijamin terbaca LOW.</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat logika LOW aman: VCE(sat)_max kurang dari VIL(max) IC penerima. Hitung IC_max = (VCC_out − VCE(sat)) / R_pullup.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan R_pullup = 4,7 kΩ pada VCC_out = 5 V, IC_sat ≈ (5 − 0,2) / 4700 ≈ 1,02 mA. Bila PC817X digerakkan dengan IF = 10 mA (rasio overdrive 10×), VCE(sat) terjamin ≤ 0,2 V, aman bagi VIL(max) = 0,8 V CMOS/TTL. Latihan: Jika R_pullup diperkecil menjadi 470 Ω, berapa IC_sat yang harus ditarik? Jawaban: (5 − 0,2) / 470 ≈ 10,2 mA.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup LED (panjang gelombang, Vf, arus), fotodioda (bias mundur, arus foto), optocoupler (isolasi 5 kV), serta IC optoisolator 4N25 dan PC817; TIDAK membahas OLED (dibahas di bidang 03 FISIKA, rumpun Fotonika dan Serat Optik). Operasi linier presisi tinggi umumnya memakai umpan balik kompensasi (Bab 16).</p>
  <h4>Keterkaitan</h4><p>Menentukan pilihan R_pullup pada antarmuka logika Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai CTR tak-jenuh (VCE = 10 V) untuk mengasumsikan transistor pasti saturasi penuh di VCE = 0,2 V.</p>
  </details>
  <details>
  <summary><h3>E. Arus Gelap Kolektor-Emitor (ICEO) dan Kebocoran Suhu Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan arus bocor transistor output saat LED input mati total.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung tegangan drop akibat ICEO pada resistor pull-up besar saat suhu kabinet meningkat.</p>
  <h4>Poin bahasan</h4><p>Pada Sharp PC817X (https://global.sharp/products/device/lineup/data/pdf/datasheet/PC817XxNSZ1B_e.pdf), ICEO maks 100 nA @ VCE = 20 V (dan diperiksa pada VCE = 50 V, IF = 0). Pada suhu 85–100 °C, arus bocor ICEO meningkat tajam secara eksponensial. Sumber: Sharp PC817XxNSZ1B (https://global.sharp/products/device/lineup/data/pdf/datasheet/PC817XxNSZ1B_e.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>ICEO: collector-emitter dark current saat basis terbuka dan IF = 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>V_drop_bocor = ICEO(T_max) × R_pullup. Pastikan V_out_high = VCC_out − V_drop_bocor tetap &gt;lebih dari VIH(min) logika penerima.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika R_pullup = 100 kΩ dan pada suhu tinggi ICEO melonjak menjadi 10 µA, tegangan pada pull-up turun 10 µA × 100 kΩ = 1,0 V. Pada sistem 3,3 V, keluaran HIGH jatuh ke 2,3 V (rawan salah baca). Solusi: turunkan R_pullup ke 4,7–10 kΩ. Latihan: Berapa V_drop jika R_pullup = 10 kΩ dan ICEO = 10 µA? Jawaban: 0,1 V (sangat aman).</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup LED (panjang gelombang, Vf, arus), fotodioda (bias mundur, arus foto), optocoupler (isolasi 5 kV), serta IC optoisolator 4N25 dan PC817; TIDAK membahas OLED (dibahas di bidang 03 FISIKA, rumpun Fotonika dan Serat Optik). Efek kebocoran permukaan PCB akibat kelembapan di luar parameter IC.</p>
  <h4>Keterkaitan</h4><p>Menyejajarkan perilaku Idark fotodioda (Bab 6C) ke fototransistor optocoupler.</p>
  <h4>Kesalahan umum</h4><p>Memakai resistor pull-up 1 MΩ untuk menghemat arus pada sistem bersuhu tinggi sehingga logika HIGH merosot.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Studi Mendalam IC Optoisolator PC817 (DIP-4)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah secara menyeluruh spesifikasi, pinout, rank CTR, dan pola desain praktis Sharp PC817X sebagai optocoupler serbaguna paling populer.</p>
  <details>
  <summary><h3>A. Pinout, Rating Maksimum Absolut, dan Varian PC817X</h3></summary>
  <p><strong>Catatan:</strong> Memahami tata letak 4 pin dan seluruh batas absolut sisi input serta output PC817X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi batas IF, VR, VCEO, IC, dan disipasi daya sebelum menetapkan komponen ke skematik.</p>
  <h4>Poin bahasan</h4><p>Data resmi Sharp PC817X (https://global.sharp/products/device/lineup/data/pdf/datasheet/PC817XxNSZ1B_e.pdf): DIP-4 (pin 1 Anoda, pin 2 Katoda, pin 3 Emitor, pin 4 Kolektor), Viso(rms) = 5,0 kV, VCEO = 80 V, BVECO = 6 V, IF max = 50 mA, IC max = 50 mA, VR max = 6 V. Sumber: Sharp PC817XxNSZ1B (https://global.sharp/products/device/lineup/data/pdf/datasheet/PC817XxNSZ1B_e.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>VCEO: tegangan tembus kolektor-emitor saat basis terbuka; BVECO: tegangan tembus balik emitor-kolektor; Ptot: daya disipasi total maksimum (200 mW).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pemeriksaan cepat: (1) pastikan V_supply_out ≤ 0,8 × VCEO (≤64 V aman, lazim 5–24 V); (2) pastikan IF ≤ 20–30 mA kerja kontinu; (3) pastikan P_in + P_out ≤ Ptot.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada sisi output 24 VDC dengan IC = 10 mA dan VCE = 0,2 V, daya kolektor = 2 mW; di sisi input IF = 10 mA, Vf = 1,2 V → daya LED = 12 mW. Total disipasi = 14 mW (jauh di bawah batas 200 mW). Latihan: Apakah PC817X boleh menerima tegangan balik 12 V langsung di pin LED-nya? Jawaban: Tidak, batas VR maksimum hanya 6 V; wajib ditambah dioda pengaman.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup LED (panjang gelombang, Vf, arus), fotodioda (bias mundur, arus foto), optocoupler (isolasi 5 kV), serta IC optoisolator 4N25 dan PC817; TIDAK membahas OLED (dibahas di bidang 03 FISIKA, rumpun Fotonika dan Serat Optik). Varian seri multi-kanal (PC827/PC847) hanya disebut sepintas; prinsip sama per kanal.</p>
  <h4>Keterkaitan</h4><p>Mempraktikkan teori isolasi Bab 11 pada IC nyata.</p>
  <h4>Kesalahan umum</h4><p>Tertukar antara pin 3 (Emitor) dan pin 4 (Kolektor) pada PCB sehingga gain arus jatuh drastis.</p>
  </details>
  <details>
  <summary><h3>B. Karakteristik Input-Output dan Pemilihan Rank CTR PC817</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan pengelompokan CTR agar hasil desain konsisten antar batch.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan kode rank CTR PC817 yang tepat untuk switching digital versus umpan balik analog.</p>
  <h4>Poin bahasan</h4><p>Rentang total PC817X adalah CTR = 50–600% @ IF = 5 mA, VCE = 5 V (https://global.sharp/products/device/lineup/data/pdf/datasheet/PC817XxNSZ1B_e.pdf). Vf typ 1,2 V / max 1,4 V @ IF = 20 mA. VCE(sat) typ 0,1 V / max 0,2 V @ IF = 20 mA, IC = 1 mA. Sumber: Sharp PC817XxNSZ1B (https://global.sharp/products/device/lineup/data/pdf/datasheet/PC817XxNSZ1B_e.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Overdrive factor: rasio IF aktual terhadap IF minimum teoritis untuk memastikan saturasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>R_in = (V_in − Vf_typ) / IF. Gunakan Vf_max = 1,4 V untuk mengecek arus terendah saat catu input minimum.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Input 24 VDC ke PC817X dengan target IF = 5 mA (Vf = 1,2 V): R_in = (24 − 1,2) / 0,005 = 4,56 kΩ → pilih 4,7 kΩ. Daya resistor P_R = (22,8)² / 4700 ≈ 0,11 W → gunakan 0,25 W atau 0,5 W. Latihan: Jika V_in turun ke 18 V, berapa IF pada R_in = 4,7 kΩ? Jawaban: IF = (18 − 1,2) / 4700 ≈ 3,57 mA.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup LED (panjang gelombang, Vf, arus), fotodioda (bias mundur, arus foto), optocoupler (isolasi 5 kV), serta IC optoisolator 4N25 dan PC817; TIDAK membahas OLED (dibahas di bidang 03 FISIKA, rumpun Fotonika dan Serat Optik). Rentang pasti huruf rank (A/B/C/D) dapat sedikit berbeda pada merek ekuivalen (EL817/TLP521); selalu cek datasheet merek terpakai.</p>
  <h4>Keterkaitan</h4><p>Menerapkan perhitungan CTR Bab 12 secara langsung pada PC817.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan footprint dan huruf rank antara Sharp PC817 dan tiruan generik tanpa membaca datasheet vendor.</p>
  </details>
  <details>
  <summary><h3>C. Frekuensi Potong, Waktu Naik/Turun, dan Batas Kecepatan PC817</h3></summary>
  <p><strong>Catatan:</strong> Menghitung batas laju data praktis dari PC817X dengan beban resistor RL.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperkirakan frekuensi sinyal maksimum yang dapat dilewatkan PC817X tanpa distorsi gelombang berlebihan.</p>
  <h4>Poin bahasan</h4><p>PC817X (https://global.sharp/products/device/lineup/data/pdf/datasheet/PC817XxNSZ1B_e.pdf) adalah optocoupler kelas serbaguna (diukur dengan RL = 100 Ω, VCE = 2–5 V, IC = 2 mA). Pada RL besar (mis. 4,7–10 kΩ), waktu naik/turun memanjang menjadi puluhan mikrodetik. Sumber: Sharp PC817XxNSZ1B (https://global.sharp/products/device/lineup/data/pdf/datasheet/PC817XxNSZ1B_e.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>tr: rise time (10%→90%); tf: fall time (90%→10%); fc: frekuensi potong −3 dB.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perkiraan kasar laju data NRZ/PWM: f_max ≈ 1 / (5 × (tr + tf)). Semakin kecil RL (dengan syarat IC cukup), semakin cepat waktu jatuh/naik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada RL = 10 kΩ, bila total tr + tf ≈ 50 µs, maka frekuensi sinyal bersih maksimum ≈ 1 / (5 × 50 µs) = 4 kHz. Untuk PWM 20 kHz, perlu RL jauh lebih kecil (≤1 kΩ) atau optocoupler cepat. Latihan: Mengapa menaikkan IF jauh ke dalam saturasi dalam (deep saturation) justru memperlambat waktu turn-off? Jawaban: Karena kelebihan muatan minoritas tersimpan di daerah basis membutuhkan waktu lebih lama untuk berekombinasi.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup LED (panjang gelombang, Vf, arus), fotodioda (bias mundur, arus foto), optocoupler (isolasi 5 kV), serta IC optoisolator 4N25 dan PC817; TIDAK membahas OLED (dibahas di bidang 03 FISIKA, rumpun Fotonika dan Serat Optik). Tidak membahas protokol UART 115,2 kbps atau SPI megahertz pada PC817.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 13B ke optimasi switching di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mencoba mengirim komunikasi I2C 400 kHz atau UART 115200 bps melalui PC817 dengan pull-up 10 kΩ.</p>
  </details>
  <details>
  <summary><h3>D. Topologi Common-Emitter versus Emitter-Follower pada PC817</h3></summary>
  <p><strong>Catatan:</strong> Memilih posisi resistor beban di kolektor (membalik fasa) atau di emitor (sefase).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan logika keluaran inverting dan non-inverting serta trade-off kecepatan/level tegangan.</p>
  <h4>Poin bahasan</h4><p>Common-emitter (pin 3 ke GND, RL dari VCC ke pin 4): menghasilkan logika inverted dan ayunan penuh hingga VCE(sat) ≈ 0,2 V. Emitter-follower (pin 4 ke VCC, RL dari pin 3 ke GND): logika non-inverted tetapi ayunan atas lebih rendah karena jatuh tegangan. Sumber: Kingbright WP7113ID (https://www.kingbrightusa.com/images/catalog/spec/wp7113id.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Common-emitter: emitor di referensi tetap, sinyal diambil di kolektor; emitter-follower: kolektor di VCC, sinyal diambil di emitor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Common-emitter: LED ON → V_out LOW (~0,2 V). Emitter-follower: LED ON → V_out HIGH (mendekati VCC − VCE(sat)).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat pin input mikrokontroler ingin membaca pulsa aktif-LOW ke ground, common-emitter paling standar dan stabil. Latihan: Konfigurasi mana yang memberi keluaran 0 V saat LED mati (IF = 0)? Jawaban: Emitter-follower (pull-down di emitor menarik output ke 0 V saat transistor mati).</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup LED (panjang gelombang, Vf, arus), fotodioda (bias mundur, arus foto), optocoupler (isolasi 5 kV), serta IC optoisolator 4N25 dan PC817; TIDAK membahas OLED (dibahas di bidang 03 FISIKA, rumpun Fotonika dan Serat Optik). Tidak membahas konfigurasi bootstrap transistor ganda.</p>
  <h4>Keterkaitan</h4><p>Digunakan langsung pada rangkaian antarmuka input PLC Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan pembalikan fasa (inversion) pada topologi common-emitter saat menulis kode interrupt.</p>
  </details>
  <details>
  <summary><h3>E. Contoh Desain: Detektor Status Tegangan 24 VDC dengan PC817</h3></summary>
  <p><strong>Catatan:</strong> Merancang satu modul input industri lengkap dari terminal 24 V ke pin 3,3 V mikrokontroler.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengintegrasikan resistor seri, proteksi polaritas terbalik, pembatas arus, dan resistor pull-up ke dalam satu skema kerja.</p>
  <h4>Poin bahasan</h4><p>Spesifikasi: input 24 VDC (±20%, 19,2–28,8 V), proteksi terbalik (dioda 1N4148 paralel LED untuk VR ≤ 6 V PC817X https://global.sharp/products/device/lineup/data/pdf/datasheet/PC817XxNSZ1B_e.pdf), LED indikator status seri opsional, dan pull-up 10 kΩ ke 3,3 V. Sumber: Sharp PC817XxNSZ1B (https://global.sharp/products/device/lineup/data/pdf/datasheet/PC817XxNSZ1B_e.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>BOM: bill of materials (daftar komponen lengkap beserta nilai, toleransi, dan rating daya).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan Vf_total (PC817 1,2 V + LED merah 2,0 V = 3,2 V) dan R_in = 3,3 kΩ: pada 24 V, IF ≈ 6,3 mA; pada 28,8 V, IF ≈ 7,8 mA; pada 19,2 V, IF ≈ 4,8 mA. Daya R_in maks = (25,6)² / 3300 ≈ 0,20 W → pilih 0,5 W.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Di sisi output 3,3 V dengan R_pullup = 10 kΩ, IC_sat ≈ 0,31 mA. Bahkan pada CTR_EOL_min = 21%, IF minimum hanya 0,31 / 0,21 = 1,5 mA, jauh di bawah IF terendah 4,8 mA → margin desain lebih dari 3×. Latihan: Apa fungsi dioda 1N4148 antiparalel pada terminal input 24 V? Jawaban: Melindungi LED internal PC817 dari kerusakan jika kabel 24 V terpasang terbalik.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup LED (panjang gelombang, Vf, arus), fotodioda (bias mundur, arus foto), optocoupler (isolasi 5 kV), serta IC optoisolator 4N25 dan PC817; TIDAK membahas OLED (dibahas di bidang 03 FISIKA, rumpun Fotonika dan Serat Optik). Input tegangan tinggi 230 VAC membutuhkan tambahan rating keselamatan dan penurun daya termal khusus.</p>
  <h4>Keterkaitan</h4><p>Menyatukan seluruh materi Bab 13 sebelum membandingkannya dengan 4N25 di Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Lupa menghitung disipasi daya resistor input saat tegangan lapangan naik ke +20% (28,8 V).</p>
  </details>
  <details>
  <summary><h3>F. Analisis Toleransi dan Kompatibilitas Penggantian Generik PC817</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa perbedaan spesifikasi saat mengganti Sharp PC817X dengan komponen setara dari pabrikan lain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan parameter kunci (Viso, VCEO, CTR rank, dan pinout) sebelum menyetujui second-source PC817.</p>
  <h4>Poin bahasan</h4><p>Banyak produsen menawarkan seri kelas 817 (EL817, LTV-817, TLP521). Meskipun pinout DIP-4 identik, rating VCEO (mis. 35 V vs 80 V pada Sharp PC817X https://global.sharp/products/device/lineup/data/pdf/datasheet/PC817XxNSZ1B_e.pdf), batas CTR rank, dan sertifikasi keselamatan UL/VDE dapat berbeda. Sumber: Sharp PC817XxNSZ1B (https://global.sharp/products/device/lineup/data/pdf/datasheet/PC817XxNSZ1B_e.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Second-source: pemasok komponen alternatif yang lolos validasi kesetaraan elektrik dan keselamatan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur verifikasi: (1) cocokkan pinout dan dimensi creepage; (2) pastikan VCEO ≥ desain + margin; (3) cocokkan batas min–max CTR rank; (4) verifikasi sertifikasi Viso 5 kVrms.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mengganti Sharp PC817X (VCEO = 80 V) pada rangkaian 48 VDC dengan varian generik berating VCEO = 35 V akan menyebabkan breakdown langsung. Latihan: Mengapa huruf rank 'B' atau 'C' tetap harus dicek batas angkanya antar merek berbeda? Jawaban: Karena batas numerik CTR per huruf rank tidak seragam di seluruh pabrikan.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup LED (panjang gelombang, Vf, arus), fotodioda (bias mundur, arus foto), optocoupler (isolasi 5 kV), serta IC optoisolator 4N25 dan PC817; TIDAK membahas OLED (dibahas di bidang 03 FISIKA, rumpun Fotonika dan Serat Optik). Tidak menilai kualitas merek tertentu di luar parameter datasheet terukur.</p>
  <h4>Keterkaitan</h4><p>Menutup analisis detail PC817X sebelum masuk ke keluarga 4N25 di Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menyetujui substitusi BOM hanya berdasarkan kesamaan angka '817' pada kode komponen.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Studi Mendalam IC Optoisolator 4N25 (DIP-6 dengan Pin Basis)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menganalisis arsitektur 6-pin Vishay 4N25/4N26/4N27/4N28, pemanfaatan pin basis eksternal, serta perbandingan praktis terhadap PC817.</p>
  <details>
  <summary><h3>A. Pinout DIP-6, Spesifikasi Utama, dan Keluarga 4N25–4N28</h3></summary>
  <p><strong>Catatan:</strong> Memetakan seluruh enam pin 4N25 dan perbedaan rating CTR antar saudara satu keluarga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih anggota keluarga 4N25/4N26/4N27/4N28 yang sesuai dan mengonfigurasi pin basis dengan benar.</p>
  <h4>Poin bahasan</h4><p>Data resmi Vishay 4N25 (https://www.vishay.com/docs/83725/4n25.pdf): pin 1 Anoda, pin 2 Katoda, pin 3 NC, pin 4 Emitor, pin 5 Kolektor, pin 6 Basis. Viso = 5000 Vrms, Cio kurang dari 0,5 pF. CTR min 20% (4N25/4N26) vs 10% (4N27/4N28) @ IF = 10 mA, VCE = 10 V. Sumber: Vishay 4N25 (https://www.vishay.com/docs/83725/4n25.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Pin NC: no connection (tidak boleh dipakai sebagai titik hubung jalur PCB); pin Basis (pin 6): akses langsung ke daerah basis fototransistor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pembedaan cepat: 4N25/4N26 cocok saat butuh CTR min ≥20%; selalu pastikan jalur tegangan tinggi tidak melewati dekat pin 3 NC.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mengganti 4N25 dengan 4N28 secara langsung pada desain yang menuntut CTR 20% berisiko gagal bekerja karena 4N28 hanya menjamin CTR min 10%. Latihan: Berapa kapasitansi kopling input-output 4N25 menurut datasheet Vishay? Jawaban: Kurang dari 0,5 pF (kurang dari 0,5 pF).</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup LED (panjang gelombang, Vf, arus), fotodioda (bias mundur, arus foto), optocoupler (isolasi 5 kV), serta IC optoisolator 4N25 dan PC817; TIDAK membahas OLED (dibahas di bidang 03 FISIKA, rumpun Fotonika dan Serat Optik). Varian tegangan lebih tinggi 4N35/4N36 memiliki rating CTR lebih tinggi dan dibahas sebatas referensi lintas-seri.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan kajian komponen dari PC817 (Bab 13) ke 4N25.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua 4N2x identik CTR-nya sehingga menukar BOM antara 4N25 dan 4N28 tanpa verifikasi.</p>
  </details>
  <details>
  <summary><h3>B. Memanfaatkan Pin Basis Eksternal untuk Mempercepat Switching</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana resistor basis-emitor (RBE) membuang muatan tersimpan dan menekan arus bocor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung trade-off nilai resistor RBE antara peningkatan kecepatan turn-off dan penurunan CTR efektif.</p>
  <h4>Poin bahasan</h4><p>Pada 4N25 (https://www.vishay.com/docs/83725/4n25.pdf), memasang RBE antara pin 6 (Basis) dan pin 4 (Emitor) menyediakan jalur pengosongan muatan saat LED padam, mempercepat turn-off sekaligus mengurangi sensitivitas terhadap arus gelap ICEO serta dV/dt palsu. Sumber: Vishay 4N25 (https://www.vishay.com/docs/83725/4n25.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>RBE: resistor pull-down dari basis ke emitor fototransistor; charge storage: akumulasi pembawa minoritas di basis saat saturasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Nilai praktis RBE umumnya 100 kΩ hingga 1 MΩ. Semakin kecil RBE, semakin cepat turn-off dan semakin tahan derau, tetapi semakin besar arus foto yang terbuang (CTR efektif turun).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tanpa RBE, muatan basis hanya mengandalkan rekombinasi internal yang lambat. Dengan RBE = 470 kΩ, arus bocor ~1 µA dialihkan ke emitor tanpa mengaktifkan transistor (VBE ≈ 0,47 V kurang dari 0,6 V) dan waktu jatuh pulsa memendek nyata. Latihan: Apa akibatnya jika RBE dipasang terlalu kecil (mis. 10 kΩ)? Jawaban: Arus foto terbuang banyak ke emitor sehingga CTR turun drastis dan LED membutuhkan IF sangat besar.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup LED (panjang gelombang, Vf, arus), fotodioda (bias mundur, arus foto), optocoupler (isolasi 5 kV), serta IC optoisolator 4N25 dan PC817; TIDAK membahas OLED (dibahas di bidang 03 FISIKA, rumpun Fotonika dan Serat Optik). Optimasi kompensasi aktif clamp Schottky dibahas sebagai pengayaan di Bab 15.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan keunggulan unik 4N25 yang tidak dimiliki PC817X.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan pin 6 basis mengambang (floating) sebagai jejak PCB panjang yang bertindak seperti antena EMI.</p>
  </details>
  <details>
  <summary><h3>C. Mode Operasi Fotodioda Internal 4N25 (Kolektor-Basis)</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan sambungan kolektor-basis 4N25 sebagai fotodioda berkecepatan tinggi terisolasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonfigurasi pin 5–6 sebagai fotodioda berisolasi 5 kV saat kecepatan lebih penting daripada penguatan arus.</p>
  <h4>Poin bahasan</h4><p>Dalam 4N25 (https://www.vishay.com/docs/83725/4n25.pdf), dengan meninggalkan pin 4 (Emitor) terbuka dan mengambil arus foto antara pin 5 (Kolektor/Katoda) dan pin 6 (Basis/Anoda), respons tidak lagi diperlambat oleh penguatan β transistor. Sumber: Vishay 4N25 (https://www.vishay.com/docs/83725/4n25.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Mode kolektor-basis (CB photodiode mode): konfigurasi bypass tahap penguatan transistor NPN pada optocoupler 6-pin.</p>
  <h4>Rumus &amp; prosedur</h4><p>Konfigurasi: pin 4 dibiarkan terbuka; pin 5 diberi reverse bias positif; pin 6 dihubungkan ke resistor beban atau input virtual ground TIA (Bab 9). CTR turun ke ~0,1–0,2% (arus orde µA), tetapi bandwidth melompat ke ratusan kHz.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada IF = 10 mA dengan CTR_CB ≈ 0,15%, arus foto orde ~15 µA dihasilkan dengan kecepatan jauh melampaui mode fototransistor standar. Latihan: Mengapa mode ini dapat langsung dihubungkan ke TIA dari Bab 9? Jawaban: Karena perilakunya identik dengan fotodioda biasa (BPW34) tetapi sudah terisolasi 5 kV di dalam kemasan DIP-6.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup LED (panjang gelombang, Vf, arus), fotodioda (bias mundur, arus foto), optocoupler (isolasi 5 kV), serta IC optoisolator 4N25 dan PC817; TIDAK membahas OLED (dibahas di bidang 03 FISIKA, rumpun Fotonika dan Serat Optik). Tidak menggantikan optocoupler digital kecepatan tinggi (&gt;1 Mbps) yang didesain khusus.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan materi TIA Bab 9 dengan perangkat 4N25.</p>
  <h4>Kesalahan umum</h4><p>Mengharapkan arus keluaran orde miliampere saat mengoperasikan 4N25 pada mode fotodioda CB.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan Teknis Head-to-Head: PC817 versus 4N25</h3></summary>
  <p><strong>Catatan:</strong> Tabel kriteria pemilihan objektif antara dua optoisolator paling umum di industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memutuskan secara akurat kapan harus memilih PC817X atau 4N25 berdasarkan CTR, isolasi, kecepatan, dan ukuran PCB.</p>
  <h4>Poin bahasan</h4><p>Sharp PC817X (https://global.sharp/products/device/lineup/data/pdf/datasheet/PC817XxNSZ1B_e.pdf): DIP-4 kecil, CTR min 50% (hingga 600%), VCEO 80 V, Viso 5 kVrms, tanpa pin basis. Vishay 4N25 (https://www.vishay.com/docs/83725/4n25.pdf): DIP-6 lebih besar, CTR min 20%, Cio kurang dari 0,5 pF, Viso 5 kVrms, dengan pin basis (bisa RBE/mode CB). Sumber: Sharp PC817XxNSZ1B (https://global.sharp/products/device/lineup/data/pdf/datasheet/PC817XxNSZ1B_e.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Footprint: ukuran area dan susunan pad tembaga komponen pada PCB.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan keputusan: (1) hemat tempat &amp; butuh CTR tinggi sederhana → PC817X; (2) butuh akses basis untuk kekebalan EMI/kecepatan lebih baik atau mode fotodioda → 4N25.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk input PLC 16-kanal padat pada PCB sempit, PC817X menghemat area papan secara signifikan. Sebaliknya, pada modul pengukur cepat berderau tinggi, pin 6 pada 4N25 memberi opsi stabilisasi RBE. Latihan: Komponen mana yang memberikan CTR minimum lebih tinggi pada kondisi standar? Jawaban: PC817X (50% vs 20% pada 4N25).</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup LED (panjang gelombang, Vf, arus), fotodioda (bias mundur, arus foto), optocoupler (isolasi 5 kV), serta IC optoisolator 4N25 dan PC817; TIDAK membahas OLED (dibahas di bidang 03 FISIKA, rumpun Fotonika dan Serat Optik). Harga dan ketersediaan stok pasar bersifat dinamis dan tidak dicantumkan sebagai angka tetap.</p>
  <h4>Keterkaitan</h4><p>Merangkum Bab 13 dan Bab 14 sebelum masuk ke rekayasa antarmuka kecepatan/EMI di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Memilih 4N25 tanpa memanfaatkan pin 6 padahal papan membutuhkan CTR tinggi dan ruang sempit.</p>
  </details>
  <details>
  <summary><h3>E. Troubleshooting Konfigurasi 4N25 di Papan Uji</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa kesalahan umum pemasangan DIP-6, pin NC, dan noise pickup pada pin basis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendiagnosis mengapa 4N25 tidak saturasi atau mengalami pemicuan palsu di lapangan.</p>
  <h4>Poin bahasan</h4><p>Langkah pemeriksaan: verifikasi orientasi takik/titik pin 1 pada kemasan DIP-6, cek apakah pin 6 terhubung ke jalur panjang tanpa perisai, dan ukur apakah IF mencukupi untuk CTR 20% (https://www.vishay.com/docs/83725/4n25.pdf). Sumber: Vishay 4N25 (https://www.vishay.com/docs/83725/4n25.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>False triggering: transistor keluaran aktif sesaat tanpa arus LED input akibat lonjakan dV/dt atau derau induksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist: (1) ukur Vf LED input (normal ~1,1–1,3 V saat ON); (2) hitung IF = VR / R_in; (3) pastikan IF ≥ 5 × IC_target; (4) pasang RBE 470 kΩ–1 MΩ bila ada pemicuan palsu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika 4N25 diberi IF = 5 mA namun menarik beban 3 mA, pada unit dengan CTR min 20%, IC maksimum hanya 1 mA sehingga output tidak bisa turun ke LOW. Latihan: Apa perbaikan langsungnya? Jawaban: Naikkan IF ke ≥15–20 mA atau perbesar resistor pull-up RL agar IC target ≤ 0,8 mA.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup LED (panjang gelombang, Vf, arus), fotodioda (bias mundur, arus foto), optocoupler (isolasi 5 kV), serta IC optoisolator 4N25 dan PC817; TIDAK membahas OLED (dibahas di bidang 03 FISIKA, rumpun Fotonika dan Serat Optik). Tidak membahas pengujian X-ray sambungan wire-bond internal.</p>
  <h4>Keterkaitan</h4><p>Menutup kajian IC 4N25 sebelum masuk ke optimasi kecepatan &amp; EMI di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mengukur tegangan pin 6 basis langsung dengan probe 10× panjang yang menyuntikkan dengung 50 Hz ke rangkaian.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Optimasi Kecepatan Switching, Pull-Up, dan Kekebalan Transien (CMTI)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas bagaimana memilih resistor beban RL, mencegah saturasi dalam, dan melindungi sinyal optocoupler dari lonjakan tegangan mode bersama (dV/dt).</p>
  <details>
  <summary><h3>A. Pengaruh Resistor Pull-Up (RL) terhadap Waktu Naik dan Turun</h3></summary>
  <p><strong>Catatan:</strong> Memahami trade-off mendasar antara konsumsi arus saat ON dan kecepatan transisi tepi saat OFF.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung nilai RL optimal yang menyeimbangkan kecepatan switching, daya, dan batas arus CTR.</p>
  <h4>Poin bahasan</h4><p>Saat fototransistor mati, tegangan keluaran naik mengisi kapasitansi parasitik (C_load) melalui RL dengan konstanta waktu τ = RL × C_load. Relevan baik untuk PC817X (https://global.sharp/products/device/lineup/data/pdf/datasheet/PC817XxNSZ1B_e.pdf) maupun 4N25 (https://www.vishay.com/docs/83725/4n25.pdf). Sumber: Sharp PC817XxNSZ1B (https://global.sharp/products/device/lineup/data/pdf/datasheet/PC817XxNSZ1B_e.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>C_load: jumlah kapasitansi output optocoupler, jalur PCB, dan input gerbang logika; τ = RL × C_load.</p>
  <h4>Rumus &amp; prosedur</h4><p>t_r(10%–90%) ≈ 2,2 × RL × C_load. Menurunkan RL 5× mempercepat waktu naik hingga ~5× namun menaikkan kebutuhan IC_sat (dan IF) 5×.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bila C_load = 30 pF dan RL = 10 kΩ, maka t_r ≈ 2,2 × 10⁴ × 30×10⁻¹² ≈ 0,66 µs (ditambah keterlambatan internal transistor). Bila RL = 100 kΩ, komponen RC saja menjadi 6,6 µs. Latihan: Jika target t_r RC ≤ 0,5 µs dengan C_load = 25 pF, berapa RL maksimum? Jawaban: RL ≤ 0,5 µs / (2,2 × 25 pF) ≈ 9,1 kΩ.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup LED (panjang gelombang, Vf, arus), fotodioda (bias mundur, arus foto), optocoupler (isolasi 5 kV), serta IC optoisolator 4N25 dan PC817; TIDAK membahas OLED (dibahas di bidang 03 FISIKA, rumpun Fotonika dan Serat Optik). Respons total tetap dibatasi waktu penyimpanan muatan internal fototransistor.</p>
  <h4>Keterkaitan</h4><p>Memperdalam Bab 13C tentang batas kecepatan PC817.</p>
  <h4>Kesalahan umum</h4><p>Memasang RL = 1 kΩ pada 4N25 tanpa menaikkan IF sehingga transistor gagal mencapai saturasi.</p>
  </details>
  <details>
  <summary><h3>B. Teknik Peaking Kapasitif dan Pembentukan Ulang Sinyal</h3></summary>
  <p><strong>Catatan:</strong> Memperbaiki tepi pulsa yang tumpul akibat kapasitansi input dan penguatan lambat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang kapasitor speed-up paralel pada resistor input dan memilih gerbang Schmitt trigger pada keluaran.</p>
  <h4>Poin bahasan</h4><p>Penambahan kapasitor kecil paralel terhadap R_in memberikan lonjakan arus sesaat saat tepi naik sinyal input untuk menyalakan IRED lebih cepat. Di sisi output, gerbang Schmitt trigger (mis. 74HC14) mengembalikan tepi lambat PC817X/4N25 (https://global.sharp/products/device/lineup/data/pdf/datasheet/PC817XxNSZ1B_e.pdf, https://www.vishay.com/docs/83725/4n25.pdf) menjadi persegi tajam. Sumber: Sharp PC817XxNSZ1B (https://global.sharp/products/device/lineup/data/pdf/datasheet/PC817XxNSZ1B_e.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Speed-up capacitor: kapasitor kecil yang memintas R_in pada frekuensi tinggi; Schmitt trigger: buffer digital dengan ambang histeresis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih C_speedup agar konstanta waktu R_in · C_speedup kecil (~0,1–0,5 µs) dan arus lonjakan awal tetap di bawah IFM max (1 A pada PC817X).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan R_in = 1 kΩ, pemasangan C_speedup = 100 pF memberi konstanta waktu 0,1 µs yang membantu menghidupkan LED cepat tanpa membebani arus DC. Latihan: Mengapa keluaran optocoupler tidak boleh langsung masuk pin clock counter tanpa Schmitt trigger? Jawaban: Tepi sinyal yang lambat di sekitar ambang tegangan rawan memicu hitungan ganda akibat derau.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup LED (panjang gelombang, Vf, arus), fotodioda (bias mundur, arus foto), optocoupler (isolasi 5 kV), serta IC optoisolator 4N25 dan PC817; TIDAK membahas OLED (dibahas di bidang 03 FISIKA, rumpun Fotonika dan Serat Optik). Tidak membahas rangkaian aktif pre-emphasis digital.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 15A untuk jalur sinyal pulsa industri.</p>
  <h4>Kesalahan umum</h4><p>Memasang C_speedup terlalu besar (mis. 1 µF) sehingga pin GPIO mikrokontroler mengalami lonjakan arus berlebih.</p>
  </details>
  <details>
  <summary><h3>C. Common-Mode Transient Immunity (CMTI) dan Coupling Capacitance</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana lonjakan tegangan cepat (dV/dt) di antara ground primer dan sekunder dapat menipu optocoupler.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung arus displacement parasitik dan merancang mitigasi tata letak untuk sistem inverter atau switching daya.</p>
  <h4>Poin bahasan</h4><p>Ketika tegangan mode bersama melonjak ribuan volt per mikrodetik (mis. pada catu daya SMPS atau inverter motor), arus I = Cio × dV/dt disuntikkan ke sisi basis sensitif. Pada 4N25 (https://www.vishay.com/docs/83725/4n25.pdf), Cio kurang dari 0,5 pF. Sumber: Vishay 4N25 (https://www.vishay.com/docs/83725/4n25.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>CMTI (kV/µs): ketahanan maksimum optocoupler terhadap laju perubahan tegangan mode bersama tanpa menimbulkan kesalahan logika.</p>
  <h4>Rumus &amp; prosedur</h4><p>I_cm = Cio × (dV_cm / dt). Pastikan arus gangguan ini lebih kecil dari ambang aktivasi transistor (atau dialihkan oleh RBE).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika Cio = 0,5 pF dan terjadi lonjakan switching dV/dt = 10 kV/µs (10¹⁰ V/s), arus displacement I_cm = 0,5×10⁻¹² × 10¹⁰ = 5 mA — cukup besar untuk memicu gangguan jika tidak difilter atau dikelola dengan RBE/impedansi rendah. Latihan: Mengapa resistor pull-up kecil membantu menekan gangguan CMTI? Jawaban: Karena membutuhkan arus lebih besar untuk menarik tegangan node keluaran ke bawah melintasi ambang logika.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup LED (panjang gelombang, Vf, arus), fotodioda (bias mundur, arus foto), optocoupler (isolasi 5 kV), serta IC optoisolator 4N25 dan PC817; TIDAK membahas OLED (dibahas di bidang 03 FISIKA, rumpun Fotonika dan Serat Optik). Optocoupler berpelindung perisai Faraday internal (high-CMTI &gt;15–50 kV/µs) di luar cakupan mendalam buku ini.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kapasitansi Cio Bab 11A dengan kondisi kerja nyata switching.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan lonjakan dV/dt saat menggunakan PC817/4N25 di dekat MOSFET/IGBT switching keras.</p>
  </details>
  <details>
  <summary><h3>D. Membentuk Arus Drive LED yang Bersih dengan Histeresis Input</h3></summary>
  <p><strong>Catatan:</strong> Mencegah getaran sinyal (chatter) saat tegangan input melintasi ambang nyala LED secara lambat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan rangkaian ambang dioda Zener seri atau resistor pembagi untuk memastikan LED hanya menyala di atas tegangan valid.</p>
  <h4>Poin bahasan</h4><p>Pada input AC/DC yang naik lambat, LED PC817X (https://global.sharp/products/device/lineup/data/pdf/datasheet/PC817XxNSZ1B_e.pdf) mulai redup pada ~1 V sebelum penuh. Menambahkan dioda Zener seri (mis. 5,1 V atau 10 V pada input 24 V) membentuk ambang tegas. Sumber: Sharp PC817XxNSZ1B (https://global.sharp/products/device/lineup/data/pdf/datasheet/PC817XxNSZ1B_e.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Noise margin input: jarak tegangan antara kondisi OFF pasti dan ON pasti di terminal luar modul.</p>
  <h4>Rumus &amp; prosedur</h4><p>V_ON_min ≈ V_Z + Vf_LED + I_F_min × R_in. Di bawah tegangan V_Z, arus LED mendekati nol total.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Input 24 VDC memakai Zener 12 V seri dengan LED PC817X (Vf = 1,2 V) dan R_in = 1,8 kΩ: di bawah 13 V tidak ada arus masuk; pada 24 V arus IF = (24 − 13,2) / 1800 = 6,0 mA. Latihan: Apa manfaat rangkaian ini dibanding resistor seri biasa terhadap sinyal interferensi 3 V? Jawaban: Sinyal interferensi 3 V terblokir sepenuhnya oleh Zener sehingga tidak menyalakan LED redup.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup LED (panjang gelombang, Vf, arus), fotodioda (bias mundur, arus foto), optocoupler (isolasi 5 kV), serta IC optoisolator 4N25 dan PC817; TIDAK membahas OLED (dibahas di bidang 03 FISIKA, rumpun Fotonika dan Serat Optik). Pastikan daya disipasi Zener (VZ × IF) berada jauh di bawah batas termal kemasan.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan desain detektor 24 VDC dari Bab 13E.</p>
  <h4>Kesalahan umum</h4><p>Lupa memeriksa tegangan tembus Zener saat tegangan input turun di musim dingin/beban penuh.</p>
  </details>
  <details>
  <summary><h3>E. Menekan Derau dan Loop Arus pada Keluaran Sisi Terisolasi</h3></summary>
  <p><strong>Catatan:</strong> Panduan decoupling catu daya lokal dan perutean jalur pendek di sisi output optocoupler.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan kapasitor bypass dan filter RC ringan untuk menjaga integritas sinyal logika terisolasi.</p>
  <h4>Poin bahasan</h4><p>Penempatan kapasitor decoupling 100 nF sedekat mungkin dengan resistor pull-up dan pin VCC penerima; menjaga jalur kolektor sependek mungkin. Sumber: Kingbright WP7113ID (https://www.kingbrightusa.com/images/catalog/spec/wp7113id.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Decoupling capacitor: kapasitor lokal penyedia arus transien cepat agar tegangan rel VCC tidak turun sesaat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Filter RC opsional pada output lambat: tambahkan R_f = 1 kΩ dan C_f = 1–10 nF sebelum pin GPIO (f_c = 16–160 kHz) untuk membuang spike nanodetik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan R_f = 1 kΩ dan C_f = 10 nF, pulsa gangguan kurang dari 2 µs diredam kuat sementara sinyal kontrol relay 100 Hz lewat tanpa gangguan. Latihan: Hitung f_c filter RC 1 kΩ dan 10 nF. Jawaban: f_c = 1 / (2π × 1000 × 10×10⁻⁹) ≈ 15,9 kHz.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup LED (panjang gelombang, Vf, arus), fotodioda (bias mundur, arus foto), optocoupler (isolasi 5 kV), serta IC optoisolator 4N25 dan PC817; TIDAK membahas OLED (dibahas di bidang 03 FISIKA, rumpun Fotonika dan Serat Optik). Topologi filter EMI diferensial jaringan daya di luar cakupan bab.</p>
  <h4>Keterkaitan</h4><p>Menutup optimasi antarmuka sebelum masuk ke aplikasi umpan balik analog Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan filter kapasitor besar langsung antara pin kolektor dan emitor sehingga memaksa transisi tepi terlalu lambat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Aplikasi Optocoupler untuk Umpan Balik Analog dan Catu Daya</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas peran klasik PC817 dalam mengirim sinyal regulasi tegangan melintasi batas isolasi 5 kV pada catu daya switching (SMPS).</p>
  <details>
  <summary><h3>A. Prinsip Umpan Balik Terisolasi dengan TL431 dan PC817</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan arsitektur standar industri untuk menjaga tegangan output SMPS stabil melintasi batas primer-sekunder.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan alur sinyal dari pembagi tegangan sekunder, referensi presisi TL431, hingga arus LED PC817.</p>
  <h4>Poin bahasan</h4><p>Referensi TL431 (Vref = 2,5 V) memodulasi arus IF pada LED PC817X (https://global.sharp/products/device/lineup/data/pdf/datasheet/PC817XxNSZ1B_e.pdf); kolektor PC817 di sisi primer memengaruhi duty cycle kontroler PWM untuk menjaga output tetap akurat. Sumber: Sharp PC817XxNSZ1B (https://global.sharp/products/device/lineup/data/pdf/datasheet/PC817XxNSZ1B_e.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>TL431: shunt regulator presisi yang berfungsi sebagai penguat galat sekaligus referensi 2,5 V; R_LED: resistor pembatas arus PC817 dari rel output.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur kendali: V_out naik → tegangan pin REF TL431 naik lebih dari 2,5 V → arus katoda TL431 (= IF PC817) naik → IC sisi primer naik → duty cycle PWM turun → V_out kembali stabil.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada catu daya 12 V, pembagi tegangan R1/R2 menyetel pin REF = 2,5 V. Ketika V_out naik ke 12,1 V, IF PC817 meningkat dan segera menurunkan daya ke transformator. Latihan: Apa yang terjadi pada V_out jika LED PC817 putus terbuka (open circuit)? Jawaban: Umpan balik hilang; kontroler mengira V_out terlalu rendah dan menaikkan duty cycle hingga proteksi OVP bekerja.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup LED (panjang gelombang, Vf, arus), fotodioda (bias mundur, arus foto), optocoupler (isolasi 5 kV), serta IC optoisolator 4N25 dan PC817; TIDAK membahas OLED (dibahas di bidang 03 FISIKA, rumpun Fotonika dan Serat Optik). Desain kompensasi Tipe II/III lengkap berada di ranah buku Elektronika Daya.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan sifat transfer PC817X (Bab 13) pada loop tertutup.</p>
  <h4>Kesalahan umum</h4><p>Tidak memberi resistor bias minimum (~1 mA) paralel terhadap LED PC817 sehingga TL431 kekurangan arus operasi.</p>
  </details>
  <details>
  <summary><h3>B. Batas Penguatan Loop dan Rentang Dinamis Arus LED</h3></summary>
  <p><strong>Catatan:</strong> Menghitung pengaruh variasi CTR PC817 terhadap kestabilan dan penguatan DC loop umpan balik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan resistor R_LED serta R_pullup primer agar loop tetap bekerja dari kondisi tanpa beban hingga beban penuh.</p>
  <h4>Poin bahasan</h4><p>Rasio penguatan DC jalur optocoupler proporsional terhadap CTR × (R_pullup / R_LED). Karena CTR PC817X bervariasi lebar (50–600%, https://global.sharp/products/device/lineup/data/pdf/datasheet/PC817XxNSZ1B_e.pdf), memilih kode rank CTR yang sempit sangat dianjurkan. Sumber: Sharp PC817XxNSZ1B (https://global.sharp/products/device/lineup/data/pdf/datasheet/PC817XxNSZ1B_e.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Loop gain: penguatan total mengelilingi jalur umpan balik tertutup; optocoupler gain: G_opto = CTR × (R_pullup / R_LED).</p>
  <h4>Rumus &amp; prosedur</h4><p>IF_max ≤ (V_out − Vf_LED − V_KA_min) / R_LED, dengan V_KA_min TL431 ≈ 2,5 V.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada V_out = 12 V, Vf_LED = 1,2 V, V_KA_min = 2,5 V, sisa tegangan = 8,3 V. Jika R_LED = 1 kΩ, maka IF_max = 8,3 mA (aman di bawah rating 50 mA PC817X). Latihan: Mengapa R_LED = 10 kΩ pada V_out = 5 V terlalu besar? Jawaban: Sisa tegangan hanya 5 − 1,2 − 2,5 = 1,3 V sehingga IF_max hanya 0,13 mA, tidak cukup memicu saturasi yang andal.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup LED (panjang gelombang, Vf, arus), fotodioda (bias mundur, arus foto), optocoupler (isolasi 5 kV), serta IC optoisolator 4N25 dan PC817; TIDAK membahas OLED (dibahas di bidang 03 FISIKA, rumpun Fotonika dan Serat Optik). Analisis Nyquist dan pengukuran Gain-Phase Analyzer dibahas singkat konseptual.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan dampak nyata variasi CTR Bab 12C dalam sistem komersial.</p>
  <h4>Kesalahan umum</h4><p>Mengganti PC817 rank B dengan rank D tanpa memeriksa ulang margin fase catu daya.</p>
  </details>
  <details>
  <summary><h3>C. Keterbatasan Linieritas Optocoupler Standar untuk Sinyal Analog</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa PC817/4N25 tidak ideal untuk transmisi sinyal audio/sensor analog presisi langsung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi sumber nonlinieritas dan pergeseran suhu pada jalur transfer arus DC optocoupler.</p>
  <h4>Poin bahasan</h4><p>Ketidaklinieran kurva CTR vs IF dan drift suhu (~−0,5 hingga −1%/°C) membuat sinyal analog yang lewat langsung melalui PC817X (https://global.sharp/products/device/lineup/data/pdf/datasheet/PC817XxNSZ1B_e.pdf) atau 4N25 (https://www.vishay.com/docs/83725/4n25.pdf) mengalami distorsi harmonik dan galat gain. Sumber: Sharp PC817XxNSZ1B (https://global.sharp/products/device/lineup/data/pdf/datasheet/PC817XxNSZ1B_e.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>THD: total harmonic distortion; gain drift: perubahan faktor skala sinyal terhadap suhu dan waktu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alternatif rekayasa: (1) digitalisasi sinyal dengan ADC di sisi terisolasi lalu kirim via PWM/serial; (2) untuk analog presisi rendah-drift gunakan optocoupler linier khusus berfotodioda ganda (di luar fokus 4N25/PC817).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mengirim tegangan sensor 0–5 V langsung lewat 4N25 menghasilkan kesalahan &gt;10–20% hanya karena perubahan suhu lingkungan 25 °C ke 60 °C. Latihan: Cara paling murah dan akurat mengirim nilai analog melewati PC817 adalah? Jawaban: Ubah menjadi duty cycle PWM atau data serial digital berkecepatan rendah terlebih dahulu.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup LED (panjang gelombang, Vf, arus), fotodioda (bias mundur, arus foto), optocoupler (isolasi 5 kV), serta IC optoisolator 4N25 dan PC817; TIDAK membahas OLED (dibahas di bidang 03 FISIKA, rumpun Fotonika dan Serat Optik). Tidak membahas amplifier isolasi analog komersial atau linear optocoupler HCNR200.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan batas desain sebelum membandingkan dengan transmisi PWM terisolasi di Bab 16D.</p>
  <h4>Kesalahan umum</h4><p>Mencoba mengkalibrasi gain 4N25 sekali di pabrik lalu berharap tetap akurat setelah 5 tahun beroperasi.</p>
  </details>
  <details>
  <summary><h3>D. Pengiriman Sinyal Analog melalui Modulasi PWM Terisolasi</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan keandalan switching on/off optocoupler dengan filter RC untuk merekonstruksi nilai analog.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang frekuensi PWM, resistor optocoupler, dan filter low-pass output agar riak tegangan minimal.</p>
  <h4>Poin bahasan</h4><p>Dengan mengoperasikan PC817X (https://global.sharp/products/device/lineup/data/pdf/datasheet/PC817XxNSZ1B_e.pdf) penuh di antara kondisi ON dan OFF, variasi CTR dan drift suhu nyaris tidak memengaruhi duty cycle rata-rata selama waktu naik/turun kurang darikurang dari periode PWM. Sumber: Sharp PC817XxNSZ1B (https://global.sharp/products/device/lineup/data/pdf/datasheet/PC817XxNSZ1B_e.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Duty cycle D = t_on / T; ripple tegangan ΔV_pp: fluktuasi kecil sisa pada tegangan DC hasil filter low-pass.</p>
  <h4>Rumus &amp; prosedur</h4><p>V_analog_out = D × VCC_out. Pilih frekuensi PWM 0,5–2 kHz agar tepi PC817 (&lt;10 µs) hanya menyumbang galat kecil (&lt;1–2%).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: PWM 1 kHz (T = 1000 µs) dengan ketimpangan tr − tf = 2 µs hanya menimbulkan galat duty cycle 2/1000 = 0,2%. Filter RC dua tingkat (mis. f_c = 10 Hz) meredam riak 1 kHz lebih dari 60 dB. Latihan: Mengapa PWM 100 kHz tidak cocok untuk PC817 standar? Jawaban: Waktu tunda naik/turun PC817 (orde µs) sudah sebanding dengan seluruh periode 10 µs.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup LED (panjang gelombang, Vf, arus), fotodioda (bias mundur, arus foto), optocoupler (isolasi 5 kV), serta IC optoisolator 4N25 dan PC817; TIDAK membahas OLED (dibahas di bidang 03 FISIKA, rumpun Fotonika dan Serat Optik). Kalibrasi software kompensasi selisih t_on vs t_off dapat menyempurnakan akurasi.</p>
  <h4>Keterkaitan</h4><p>Menawarkan solusi praktis untuk keterbatasan Bab 16C.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan filter RC pada frekuensi potong terlalu tinggi sehingga riak PWM besar lolos ke ADC.</p>
  </details>
  <details>
  <summary><h3>E. Aspek Keamanan Proteksi Kegagalan pada Jalur Umpan Balik</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis mode kegagalan (FMEA) putus/hubung singkat pada optocoupler catu daya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan kegagalan optocoupler mengarahkan sistem ke kondisi aman (fail-safe) alih-alih tegangan lebih berbahaya.</p>
  <h4>Poin bahasan</h4><p>Analisis dua mode: (1) LED/kolektor terbuka (memicu lonjakan duty cycle kecuali ada OVP sekunder/primer); (2) kolektor-emitor hubung singkat (output turun/shutdown). Sumber: Kingbright WP7113ID (https://www.kingbrightusa.com/images/catalog/spec/wp7113id.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>FMEA: Failure Mode and Effects Analysis; OVP: Over-Voltage Protection.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur tinjauan: (1) simulasikan pin 1–2 terbuka → cek respons proteksi; (2) simulasikan pin 3–4 pendek → cek arus batas aman; (3) pastikan tidak ada jalur mudah terbakar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada adaptor daya 12 V, jika optocoupler terbuka karena solder retak, rangkaian OVP di sisi primer mendeteksi lonjakan tegangan lilitan bantu lalu mematikan switching sebelum output merusak beban. Latihan: Mode kegagalan mana yang langsung membuat output catu daya mati (0 V)? Jawaban: Kolektor-emitor optocoupler hubung singkat (memberi sinyal seolah tegangan output terlalu tinggi).</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup LED (panjang gelombang, Vf, arus), fotodioda (bias mundur, arus foto), optocoupler (isolasi 5 kV), serta IC optoisolator 4N25 dan PC817; TIDAK membahas OLED (dibahas di bidang 03 FISIKA, rumpun Fotonika dan Serat Optik). Sertifikasi keamanan UL/IEC lengkap dibahas pada Bab 18.</p>
  <h4>Keterkaitan</h4><p>Menutup aplikasi analog/umpan balik sebelum masuk ke antarmuka industri Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mendesain catu daya tanpa proteksi OVP independen dengan menganggap optocoupler tidak akan pernah rusak.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Aplikasi Optocoupler untuk Antarmuka Industri dan Pengendalian AC</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan PC817 dan 4N25 pada lingkungan bising industri: input PLC 24 VDC, deteksi nol/kehadiran tegangan AC, dan antarmuka beban.</p>
  <details>
  <summary><h3>A. Modul Input Digital PLC 24 VDC (Sinking dan Sourcing)</h3></summary>
  <p><strong>Catatan:</strong> Merancang antarmuka input industri yang tahan terhadap polaritas terbalik dan interferensi kabel panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan rangkaian jembatan penyearah atau pasangan antiparalel agar input menerima kedua polaritas (universal NPN/PNP).</p>
  <h4>Poin bahasan</h4><p>Dengan menggunakan dua PC817X antiparalel (atau versi input AC) maupun satu PC817X (https://global.sharp/products/device/lineup/data/pdf/datasheet/PC817XxNSZ1B_e.pdf) di belakang jembatan dioda mini, modul input dapat bekerja untuk sensor NPN maupun PNP 24 VDC. Sumber: Sharp PC817XxNSZ1B (https://global.sharp/products/device/lineup/data/pdf/datasheet/PC817XxNSZ1B_e.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Sensor PNP: mengeluarkan +24 V saat aktif (sourcing); sensor NPN: menarik ke 0 V saat aktif (sinking).</p>
  <h4>Rumus &amp; prosedur</h4><p>Arus desain standar input PLC IEC tipe 1/3 berada di kisaran 2–8 mA pada 24 VDC; periksa batas daya resistor input pada 30 VDC maksimum.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menggunakan jembatan dioda + R_in 3,3 kΩ (0,5 W) + PC817X, jatuh tegangan jembatan ~1,4 V + Vf LED 1,2 V = 2,6 V. Pada 24 VDC, IF = (24 − 2,6) / 3300 ≈ 6,5 mA. Latihan: Berapa disipasi daya R_in saat input 30 VDC? Jawaban: I = (30 − 2,6)/3300 ≈ 8,3 mA; P = 8,3 mA × 27,4 V ≈ 0,23 W (aman dengan 0,5 W).</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup LED (panjang gelombang, Vf, arus), fotodioda (bias mundur, arus foto), optocoupler (isolasi 5 kV), serta IC optoisolator 4N25 dan PC817; TIDAK membahas OLED (dibahas di bidang 03 FISIKA, rumpun Fotonika dan Serat Optik). Tidak membahas standar sertifikasi EMC penuh IEC 61131-2.</p>
  <h4>Keterkaitan</h4><p>Menerapkan desain PC817 Bab 13E ke sistem otomasi nyata.</p>
  <h4>Kesalahan umum</h4><p>Lupa menambahkan proteksi TVS di terminal lapangan 24 V sehingga lonjakan induktif merusak jembatan dioda atau LED.</p>
  </details>
  <details>
  <summary><h3>B. Deteksi Kehadiran Tegangan AC dan Sinyal Zero-Crossing</h3></summary>
  <p><strong>Catatan:</strong> Mengonversi keberadaan jala-jala AC menjadi pulsa digital terisolasi 5 kV untuk mikrokontroler.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung resistor pembatas daya AC, kapasitor/dioda proteksi, dan lebar pulsa di sekitar titik nol.</p>
  <h4>Poin bahasan</h4><p>Menggunakan PC817X (https://global.sharp/products/device/lineup/data/pdf/datasheet/PC817XxNSZ1B_e.pdf) dengan dioda antiparalel (pulsa 50 Hz) atau jembatan dioda penuh (pulsa 100 Hz) pada sumber 12–24 VAC atau 230 VAC (wajib rangkaian resistor seri rating tegangan tinggi). Sumber: Sharp PC817XxNSZ1B (https://global.sharp/products/device/lineup/data/pdf/datasheet/PC817XxNSZ1B_e.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Zero-crossing detector: rangkaian yang mendeteksi saat gelombang sinus AC melintasi 0 V.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada 230 VAC (puncak 325 V), jika R_total dibagi 2–3 resistor seri (mis. total 47 kΩ, 2×22 kΩ + 3,3 kΩ atau 3×15 kΩ): I_rms ≈ 230 / 47000 ≈ 4,9 mA; P_total ≈ 230² / 47000 ≈ 1,13 W (~0,38 W per resistor, gunakan 3 resistor 1 W).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Membagi resistor penurun 230 VAC menjadi tiga resistor 15 kΩ / 1 W secara seri membagi tegangan kerja (maks ~108 V puncak/resistor) dan panas (0,39 W/resistor) secara aman. Latihan: Mengapa memakai satu resistor tunggal 47 kΩ / 0,25 W di 230 VAC sangat berbahaya? Jawaban: Melampaui rating daya (&gt;4×) sekaligus rating tegangan kerja resistor.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup LED (panjang gelombang, Vf, arus), fotodioda (bias mundur, arus foto), optocoupler (isolasi 5 kV), serta IC optoisolator 4N25 dan PC817; TIDAK membahas OLED (dibahas di bidang 03 FISIKA, rumpun Fotonika dan Serat Optik). Hanya sebagai deteksi sinyal; pengendalian daya TRIAC langsung dibahas pada buku Thyristor (Buku 45).</p>
  <h4>Keterkaitan</h4><p>Menerapkan prinsip proteksi VR Bab 2D dan isolasi 5 kV Bab 11B.</p>
  <h4>Kesalahan umum</h4><p>Menyentuh sisi primer detektor AC saat terhubung ke jala-jala atau menyatukan ground dengan probe osiloskop non-isolasi.</p>
  </details>
  <details>
  <summary><h3>C. Isolasi Penggerak Relay dan Beban Induktif</h3></summary>
  <p><strong>Catatan:</strong> Mengisolasi koil relay 12 V/24 V dari mikrokontroler 3,3 V agar lonjakan balik tidak mereset sistem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang tahap driver transistor setelah optocoupler beserta dioda flyback wajib.</p>
  <h4>Poin bahasan</h4><p>Karena arus koil relay umumnya 30–80 mA, keluaran PC817X (https://global.sharp/products/device/lineup/data/pdf/datasheet/PC817XxNSZ1B_e.pdf) atau 4N25 (https://www.vishay.com/docs/83725/4n25.pdf) sebaiknya menggerakkan transistor NPN/MOSFET terpisah (bukan menarik koil langsung mendekati batas 50 mA). Sumber: Sharp PC817XxNSZ1B (https://global.sharp/products/device/lineup/data/pdf/datasheet/PC817XxNSZ1B_e.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Flyback diode: dioda antiparalel pada koil relay untuk menyalurkan arus induktif saat sakelar mati.</p>
  <h4>Rumus &amp; prosedur</h4><p>Arus basis transistor driver dari PC817X: IB = IC_relay / β_forced. Dengan IC_relay = 40 mA dan β_forced = 20 → IB = 2 mA (sangat ringan untuk PC817X).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Relai 24 V (koil 600 Ω, 40 mA) digerakkan NPN BC337. Kolektor PC817X ke +24 V, emitor melalui R_B = 10 kΩ ke basis BC337 → IB ≈ (24 − 0,2 − 0,7) / 10000 ≈ 2,3 mA. Latihan: Apa akibatnya jika dioda flyback pada koil relay lupa dipasang? Jawaban: Lonjakan tegangan induktif ratusan volt dapat menembus VCEO transistor dan merusak rangkaian.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup LED (panjang gelombang, Vf, arus), fotodioda (bias mundur, arus foto), optocoupler (isolasi 5 kV), serta IC optoisolator 4N25 dan PC817; TIDAK membahas OLED (dibahas di bidang 03 FISIKA, rumpun Fotonika dan Serat Optik). Tidak membahas solid-state relay (SSR) terintegrasi berdaya tinggi.</p>
  <h4>Keterkaitan</h4><p>Memadukan teknik switching BJT Bab 4C dengan isolasi Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mencatu sisi input LED dan koil relay dari satu ground yang sama sehingga menghilangkan seluruh manfaat isolasi optocoupler.</p>
  </details>
  <details>
  <summary><h3>D. Isolasi Komunikasi Serial Kecepatan Rendah (MIDI / RS-232 / 1200–9600 bps)</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan dua perangkat elektronik lintas bangunan tanpa menimbulkan ground loop data.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi lebar bit komunikasi terhadap waktu naik/turun optocoupler PC817 dan 4N25.</p>
  <h4>Poin bahasan</h4><p>Pada 9600 bps (lebar bit 104 µs), PC817X (https://global.sharp/products/device/lineup/data/pdf/datasheet/PC817XxNSZ1B_e.pdf) dan 4N25 (https://www.vishay.com/docs/83725/4n25.pdf) masih memadai asalkan RL cukup kecil (1–2,2 kΩ) dan IF diatur tepat (tidak terlalu jenuh). Sumber: Sharp PC817XxNSZ1B (https://global.sharp/products/device/lineup/data/pdf/datasheet/PC817XxNSZ1B_e.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Baud rate (bps): jumlah bit per detik; t_bit = 1 / baud_rate; distorsi lebar pulsa (PWD): selisih waktu t_on dan t_off yang menyempitkan bit.</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat andal: max(tr, tf) ≤ 0,1 × t_bit. Untuk 9600 bps (t_bit = 104 µs), pastikan tr dan tf masing-masing ≤ 10 µs.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan 4N25 + RBE = 470 kΩ + RL = 1 kΩ, jika tr ≈ 3 µs dan tf ≈ 5 µs, keduanya masih kurang dari 10,4 µs sehingga tautan 9600 bps andal. Latihan: Berapa lebar bit pada komunikasi 1200 bps? Jawaban: 1 / 1200 ≈ 833 µs (sangat longgar bagi PC817X).</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup LED (panjang gelombang, Vf, arus), fotodioda (bias mundur, arus foto), optocoupler (isolasi 5 kV), serta IC optoisolator 4N25 dan PC817; TIDAK membahas OLED (dibahas di bidang 03 FISIKA, rumpun Fotonika dan Serat Optik). Untuk 115200 bps atau CAN bus cepat gunakan optocoupler logika khusus atau isolator digital.</p>
  <h4>Keterkaitan</h4><p>Menerapkan optimasi RL dan RBE dari Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan RL = 10 kΩ pada 9600 bps yang menyebabkan pulsa bit '1' menyempit drastis dan data rusak (framing error).</p>
  </details>
  <details>
  <summary><h3>E. Perlindungan ESD dan Lonjakan pada Terminal I/O Terisolasi</h3></summary>
  <p><strong>Catatan:</strong> Melapisi sisi lapangan optocoupler dengan komponen proteksi agar tahan gangguan pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menempatkan resistor seri, dioda TVS, dan filter EMI secara benar di depan LED optocoupler.</p>
  <h4>Poin bahasan</h4><p>Rangkaian proteksi input standar: terminal → fuse/PTC (opsional) → resistor pembatas → TVS/dioda penjepit → LED PC817X (https://global.sharp/products/device/lineup/data/pdf/datasheet/PC817XxNSZ1B_e.pdf) / 4N25 (https://www.vishay.com/docs/83725/4n25.pdf). Sumber: Sharp PC817XxNSZ1B (https://global.sharp/products/device/lineup/data/pdf/datasheet/PC817XxNSZ1B_e.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>TVS diode: Transient Voltage Suppressor untuk menjepit lonjakan surja nanodetik; PTC resettable fuse: pengaman arus lebih otomatis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan penempatan PCB: letakkan TVS tepat di dekat konektor terminal sebelum jalur masuk menuju optocoupler.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Input 24 VDC diberi TVS searah SMAJ28A (tegangan tembus ~31 V, jepitan &lt;45 V). Saat terjadi lonjakan ESD 8 kV, energi dibuang ke return sisi lapangan tanpa merusak PC817X. Latihan: Mengapa LED PC817 perlu resistor seri di depan? Jawaban: Untuk membatasi arus lonjakan yang masih lolos selama TVS menjepit tegangan.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup LED (panjang gelombang, Vf, arus), fotodioda (bias mundur, arus foto), optocoupler (isolasi 5 kV), serta IC optoisolator 4N25 dan PC817; TIDAK membahas OLED (dibahas di bidang 03 FISIKA, rumpun Fotonika dan Serat Optik). Desain kepatuhan uji surja IEC 61000-4-5 penuh memerlukan lab uji EMC.</p>
  <h4>Keterkaitan</h4><p>Melengkapi keamanan industri Bab 17A–D sebelum tata letak PCB Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Meletakkan TVS jauh di sisi dalam PCB dekat optocoupler sehingga arus lonjakan lebih dulu menyebar ke jalur sinyal lain.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Keselamatan Listrik, Tata Letak PCB, dan Pengujian Isolasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menekankan praktik terbaik tata letak papan cetak (PCB) untuk mempertahankan barier isolasi 5 kV dari PC817 dan 4N25 di dunia nyata.</p>
  <details>
  <summary><h3>A. Aturan Zonasi PCB Primer–Sekunder (Keep-Out Zone)</h3></summary>
  <p><strong>Catatan:</strong> Membagi papan sirkuit menjadi dua pulau terpisah tanpa tumpang tindih tembaga atau layar komponen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan batas jarak keep-out zone, larangan via/jalur melintas, dan pemisahan silkscreen konduktif.</p>
  <h4>Poin bahasan</h4><p>Pada kemasan DIP-4 PC817X (https://global.sharp/products/device/lineup/data/pdf/datasheet/PC817XxNSZ1B_e.pdf) dan DIP-6 4N25 (https://www.vishay.com/docs/83725/4n25.pdf), tarik garis batas isolasi tegas di antara deret pin input (kiri) dan pin output (kanan). Tidak ada ground plane bersama. Sumber: Sharp PC817XxNSZ1B (https://global.sharp/products/device/lineup/data/pdf/datasheet/PC817XxNSZ1B_e.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Keep-out zone: area bebas tembaga pada semua lapisan PCB (top, inner, bottom) di bawah barier isolasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist zonasi: (1) pisahkan polygon GND_PRI dan GND_SEC; (2) periksa lapisan dalam PCB multilayer; (3) beri tanda garis batas peringatan tegangan tinggi pada silkscreen.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada PCB 4-lapis, pengembang kadang mengosongkan lapisan atas dan bawah tetapi lupa menyisakan bidang daya (inner plane) yang melintasi bawah PC817X, menghancurkan isolasi 5 kV. Latihan: Apa langkah utama untuk memverifikasi keep-out zone pada file Gerber? Jawaban: Periksa semua lapisan tembaga (top, inner, bottom) secara visual dalam mode overlay.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup LED (panjang gelombang, Vf, arus), fotodioda (bias mundur, arus foto), optocoupler (isolasi 5 kV), serta IC optoisolator 4N25 dan PC817; TIDAK membahas OLED (dibahas di bidang 03 FISIKA, rumpun Fotonika dan Serat Optik). Standar jarak spesifik tegangan kerja mengacu pada IEC 62368-1 / IEC 60664-1.</p>
  <h4>Keterkaitan</h4><p>Menerapkan teori clearance/creepage dari Bab 11C ke desain fisik PCB.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan kedua sisi isolasi lewat baut pemasangan logam (mounting hole) yang tersambung ke sasis.</p>
  </details>
  <details>
  <summary><h3>B. Teknik Slot / Cutout PCB untuk Memperpanjang Jarak Rambat</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan pemotongan mekanis di papan FR-4 untuk meningkatkan keamanan pada kelembapan atau debu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan kapan routing slot diperlukan di antara kaki optocoupler dan memverifikasi jarak aman tepi.</p>
  <h4>Poin bahasan</h4><p>Pada aplikasi tegangan jala-jala 230 VAC dengan PC817X (https://global.sharp/products/device/lineup/data/pdf/datasheet/PC817XxNSZ1B_e.pdf) standar DIP-4/SMD, slot mekanis selebar ≥1,5–2 mm dapat memperpanjang jalur creepage efektif tanpa harus mengganti ukuran IC. Sumber: Sharp PC817XxNSZ1B (https://global.sharp/products/device/lineup/data/pdf/datasheet/PC817XxNSZ1B_e.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Milled slot: celah tembus yang dipotong dengan router CNC pada PCB FR-4 untuk memutus jalur permukaan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan panjang slot melampaui lebar bodi optocoupler di kedua sisi sehingga jalur rambat tidak bisa memotong pendek lewat tepi slot.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Slot sepanjang 10 mm dan lebar 2 mm di tengah footprint SMD PC817X menambah margin jarak rambat secara signifikan pada lingkungan lembap (pollution degree 2–3). Latihan: Apakah slot membantu jika kedua sisi berhadapan sangat dekat tanpa ruang udara memadai? Jawaban: Tidak; jarak udara lurus (clearance) tetap tidak boleh kurang dari batas standar.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup LED (panjang gelombang, Vf, arus), fotodioda (bias mundur, arus foto), optocoupler (isolasi 5 kV), serta IC optoisolator 4N25 dan PC817; TIDAK membahas OLED (dibahas di bidang 03 FISIKA, rumpun Fotonika dan Serat Optik). Pastikan kekuatan mekanis PCB tidak rapuh bila terlalu banyak slot berdekatan.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti Bab 18A pada aplikasi tegangan tinggi.</p>
  <h4>Kesalahan umum</h4><p>Membuat slot terlalu pendek sehingga jarak rambat di ujung slot kembali sama pendeknya dengan jarak antar-pin.</p>
  </details>
  <details>
  <summary><h3>C. Penggunaan Kapasitor Y-Class (EMI) Tanpa Merusak Isolasi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan peran kapasitor pengaman EMI lintas barier isolasi pada catu daya switching.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih hanya kapasitor sertifikasi kelas Y1/Y2 bila jalur EMI harus menjembatani primer-sekunder.</p>
  <h4>Poin bahasan</h4><p>Optocoupler PC817X (https://global.sharp/products/device/lineup/data/pdf/datasheet/PC817XxNSZ1B_e.pdf) memiliki Cio kecil, namun transformator switching menciptakan noise mode bersama besar. Bila dipasang kapasitor bypass lintas barier, wajib menggunakan kapasitor Y1/Y2 (dirancang gagal terbuka). Sumber: Sharp PC817XxNSZ1B (https://global.sharp/products/device/lineup/data/pdf/datasheet/PC817XxNSZ1B_e.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Kapasitor Y-class: kapasitor pengaman tegangan tinggi tersertifikasi untuk dipasang antara primer dan sekunder (line-to-ground/isolated secondary).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan pernah menggunakan kapasitor keramik biasa (MLCC standar) atau elektrolitik melintasi barier isolasi optocoupler.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kapasitor Y1 bernilai 1 nF–2,2 nF paralel terhadap batas isolasi transformator (bukan paralel di kaki optocoupler secara sembarang) membatasi arus bocor sekaligus meredam emisi EMI. Latihan: Apa bahaya memakai kapasitor keramik biasa 100 nF melintasi batas isolasi? Jawaban: Jika tembus (short circuit), tegangan jala-jala langsung terhubung ke sisi sekunder yang dapat disentuh pengguna.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup LED (panjang gelombang, Vf, arus), fotodioda (bias mundur, arus foto), optocoupler (isolasi 5 kV), serta IC optoisolator 4N25 dan PC817; TIDAK membahas OLED (dibahas di bidang 03 FISIKA, rumpun Fotonika dan Serat Optik). Pencabangan filter EMI AC lengkap berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman keselamatan listrik pada desain nyata SMPS (Bab 16).</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan ground primer dan sekunder dengan resistor 0 Ω untuk 'sekadar uji coba' lalu lupa melepasnya.</p>
  </details>
  <details>
  <summary><h3>D. Praktik Pengujian Aman (Isolation Transformer &amp; Differential Probe)</h3></summary>
  <p><strong>Catatan:</strong> Prosedur pengukuran sinyal di sisi primer dan sekunder optocoupler tanpa risiko sengatan listrik atau korsleting.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bahaya ground clip osiloskop dan memilih alat ukur berisolasi yang tepat.</p>
  <h4>Poin bahasan</h4><p>Saat mengukur PC817X (https://global.sharp/products/device/lineup/data/pdf/datasheet/PC817XxNSZ1B_e.pdf) atau 4N25 (https://www.vishay.com/docs/83725/4n25.pdf) yang terhubung ke jaringan 230 VAC, jepitan ground osiloskop terhubung langsung ke earth ground gedung — menyentuhkannya ke referensi primer akan memicu korsleting hebat. Sumber: Sharp PC817XxNSZ1B (https://global.sharp/products/device/lineup/data/pdf/datasheet/PC817XxNSZ1B_e.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Probe diferensial berisolasi: probe aktif tegangan tinggi yang mengukur beda potensial dua titik tanpa menghubungkan salah satunya ke ground osiloskop.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan pengujian: (1) uji fungsi awal memakai sumber DC rendah aman (mis. 12–24 V); (2) saat uji tegangan jala-jala, wajib gunakan probe diferensial atau osiloskop bertenaga baterai terisolasi; (3) bekerja satu tangan saat mengukur tegangan tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mengukur gelombang VCE sisi primer SMPS dengan osiloskop biasa dapat dilakukan aman menggunakan probe diferensial rating ≥1000 V CAT III. Latihan: Mengapa melepas pin ground kabel daya osiloskop (cheater plug) sangat tidak direkomendasikan? Jawaban: Karena seluruh sasis logam dan tombol osiloskop menjadi bertegangan listrik mematikan.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup LED (panjang gelombang, Vf, arus), fotodioda (bias mundur, arus foto), optocoupler (isolasi 5 kV), serta IC optoisolator 4N25 dan PC817; TIDAK membahas OLED (dibahas di bidang 03 FISIKA, rumpun Fotonika dan Serat Optik). Pengujian keselamatan Hi-Pot pabrik harus mengikuti prosedur isolasi ruang uji berstandar.</p>
  <h4>Keterkaitan</h4><p>Menekankan keselamatan kerja kelistrikan bidang 04.</p>
  <h4>Kesalahan umum</h4><p>Menganggap isolasi 5 kV optocoupler melindungi teknisi yang menyentuh langsung sisi primer.</p>
  </details>
  <details>
  <summary><h3>E. Verifikasi Resistansi Isolasi dan Uji Hi-Pot Produksi</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa kualitas isolasi rakitan PCB sebelum dikirim ke lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan pengukuran resistansi isolasi (megohmmeter DC) dari uji ketahanan dielektrik (Hi-Pot).</p>
  <h4>Poin bahasan</h4><p>Sharp PC817X (https://global.sharp/products/device/lineup/data/pdf/datasheet/PC817XxNSZ1B_e.pdf) memiliki resistansi isolasi sangat tinggi (diuji pada DC 500 V, 40–60% RH) dan ketahanan uji 5 kVrms. Pengujian pabrik memastikan tidak ada sisa fluks solder konduktif atau celah terpotong. Sumber: Sharp PC817XxNSZ1B (https://global.sharp/products/device/lineup/data/pdf/datasheet/PC817XxNSZ1B_e.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Hi-Pot test: high-potential dielectric withstand test; arus bocor ambang (trip current): batas arus maksimum saat pengujian isolasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah QC: (1) bersihkan residu fluks di bawah IC; (2) ukur resistansi isolasi DC 500 V (target orde GΩ); (3) lakukan uji Hi-Pot produksi sesuai standar produk.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bila resistansi isolasi papan terbaca hanya 5 MΩ padahal spesifikasi lebih dari 10 GΩ, kemungkinan besar ada kelembapan atau sisa fluks aktif di bawah kaki DIP optocoupler. Latihan: Apa yang harus dilakukan pertama kali jika uji resistansi isolasi turun jauh dari target? Jawaban: Bersihkan papan dengan isopropil alkohol (IPA), keringkan, lalu ukur ulang sebelum mengganti komponen.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup LED (panjang gelombang, Vf, arus), fotodioda (bias mundur, arus foto), optocoupler (isolasi 5 kV), serta IC optoisolator 4N25 dan PC817; TIDAK membahas OLED (dibahas di bidang 03 FISIKA, rumpun Fotonika dan Serat Optik). Tidak menetapkan parameter tegangan uji Hi-Pot resmi untuk sertifikasi produk akhir.</p>
  <h4>Keterkaitan</h4><p>Menutup bab keselamatan dan pengujian sebelum masuk ke keandalan &amp; penuaan di Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Melakukan uji Hi-Pot 5 kV berulang kali dengan tegangan penuh pada satu unit yang sama hingga menurunkan umur dielektrik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Keandalan, Derating, dan Analisis Kegagalan Sistem Optoelektronik</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengintegrasikan strategi desain tahan lama untuk LED, fotodioda, dan optocoupler di bawah tekanan termal, arus, dan lingkungan.</p>
  <details>
  <summary><h3>A. Derating Arus, Tegangan, dan Daya Lintas Komponen</h3></summary>
  <p><strong>Catatan:</strong> Ringkasan aturan margin desain praktis untuk memperpanjang umur pakai komponen optoelektronik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan angka derating konservatif pada LED, fotodioda BPW34, serta optocoupler PC817X/4N25.</p>
  <h4>Poin bahasan</h4><p>Rujukan batas absolut: WP7113ID (https://www.kingbrightusa.com/images/catalog/spec/wp7113id.pdf: VR 5 V), ams OSRAM BPW 34 (https://look.ams-osram.com/m/65d547088a09187c/original/BPW-34.pdf: VR 32 V, Ptot 150 mW), Sharp PC817X (https://global.sharp/products/device/lineup/data/pdf/datasheet/PC817XxNSZ1B_e.pdf: IF 50 mA, VCEO 80 V, IC 50 mA, Ptot 200 mW), Vishay 4N25 (https://www.vishay.com/docs/83725/4n25.pdf). Sumber: Sharp PC817XxNSZ1B (https://global.sharp/products/device/lineup/data/pdf/datasheet/PC817XxNSZ1B_e.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Derating factor: rasio parameter kerja nyata terhadap rating maksimum absolut pabrikan (umumnya ≤ 0,5–0,7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Panduan cepat: IF ≤ 60% rating kontinu; VCE/VR ≤ 60–70% rating maksimum; disipasi daya total ≤ 50% Ptot pada suhu ruang (atau sesuai kurva suhu).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada PC817X (IF max 50 mA, VCEO 80 V), rancangan industri yang awet membatasi IF pada 5–15 mA (10–30%) dan VCE pada ≤24 V (30%). Latihan: Pada BPW34 (VR max 32 V ams OSRAM), berapa batas tegangan kerja aman dengan faktor derating 50%? Jawaban: ≤ 16 V (umumnya dipilih 5–12 V).</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup LED (panjang gelombang, Vf, arus), fotodioda (bias mundur, arus foto), optocoupler (isolasi 5 kV), serta IC optoisolator 4N25 dan PC817; TIDAK membahas OLED (dibahas di bidang 03 FISIKA, rumpun Fotonika dan Serat Optik). Nilai derating misi luar angkasa atau medis kelas III lebih ketat dari panduan industri umum.</p>
  <h4>Keterkaitan</h4><p>Menyatukan aturan keselamatan Bab 5, Bab 7, Bab 13, dan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengoperasikan komponen pada 95% batas absolut dengan alasan 'masih di bawah angka datasheet'.</p>
  </details>
  <details>
  <summary><h3>B. Model Penuaan CTR Optocoupler dan Strategi Margin Akhir Umur</h3></summary>
  <p><strong>Catatan:</strong> Menghitung cadangan penguatan agar rangkaian tidak gagal setelah bertahun-tahun beroperasi panas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang arsitektur yang tetap berfungsi normal walau efisiensi IRED menurun 40–50%.</p>
  <h4>Poin bahasan</h4><p>Degradasi IRED merupakan penyebab dominan turunnya CTR jangka panjang pada PC817X (https://global.sharp/products/device/lineup/data/pdf/datasheet/PC817XxNSZ1B_e.pdf) dan 4N25 (https://www.vishay.com/docs/83725/4n25.pdf); laju penuaan dipercepat oleh IF tinggi dan suhu ambien tinggi. Sumber: Sharp PC817XxNSZ1B (https://global.sharp/products/device/lineup/data/pdf/datasheet/PC817XxNSZ1B_e.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>MTTF: mean time to failure; aging margin: faktor pengaman tambahan untuk mengompensasi penurunan parameter seiring waktu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih IF_desain sedemikian sehingga pada akhir umur (CTR turun 50% dan suhu tinggi turun 30%), arus kolektor IC masih melampaui IC_dibutuhkan dengan nyaman.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah modul panel bekerja 24/7 di suhu 55 °C selama 10 tahun. Bila IC_dibutuhkan = 1 mA, desain dengan PC817X tidak menetapkan IF = 2 mA (yang pas-pasan di CTR 50%), melainkan IF = 6–8 mA (tetap rendah dari batas 50 mA sehingga IRED tidak cepat menua). Latihan: Sebutkan dua cara utama memperlambat laju penuaan optocoupler. Jawaban: Menurunkan arus kontinu IF dan menurunkan suhu sambungan sekitar komponen.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup LED (panjang gelombang, Vf, arus), fotodioda (bias mundur, arus foto), optocoupler (isolasi 5 kV), serta IC optoisolator 4N25 dan PC817; TIDAK membahas OLED (dibahas di bidang 03 FISIKA, rumpun Fotonika dan Serat Optik). Kurva penuaan spesifik bervariasi per generasi chip IRED pabrikan.</p>
  <h4>Keterkaitan</h4><p>Memperluas Bab 5D dan Bab 12C ke perencanaan siklus hidup produk.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan bahwa menaikkan IF ke 40 mA akan memperpanjang umur pakai; justru sebaliknya karena panas mempercepat degradasi.</p>
  </details>
  <details>
  <summary><h3>C. Pengaruh Kelembapan, Kontaminasi, dan Penyolderan</h3></summary>
  <p><strong>Catatan:</strong> Mencegah kerusakan fisik kemasan plastik dan kegagalan isolasi permukaan saat perakitan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan profil penyolderan aman dan perlindungan lapisan konformal pada lingkungan lembap.</p>
  <h4>Poin bahasan</h4><p>Batas suhu solder puncak PC817X (https://global.sharp/products/device/lineup/data/pdf/datasheet/PC817XxNSZ1B_e.pdf) dan 4N25 (https://www.vishay.com/docs/83725/4n25.pdf) sekitar 260 °C (max 10 s untuk dip soldering). Masuknya uap air saat reflow berisiko menyebabkan efek popcorn pada kemasan SMD. Sumber: Sharp PC817XxNSZ1B (https://global.sharp/products/device/lineup/data/pdf/datasheet/PC817XxNSZ1B_e.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>MSL: Moisture Sensitivity Level; conformal coating: lapisan pelindung tipis (akrilik/silikon/uretan) di atas PCB terhadap debu dan kelembapan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur perakitan: (1) patuhi profil suhu/waktu solder pabrikan; (2) bersihkan sisa fluks konduktif di sela kaki optocoupler; (3) gunakan conformal coating bila dipakai di lingkungan lembap/berdebu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada panel kendali pompa air luar ruang, lapisan conformal coating di atas PC817X mencegah kondensasi embun membentuk jalur arus bocor di permukaan PCB. Latihan: Apa dampak paparan panas solder 260 °C terlalu lama (&gt;15 detik) terhadap LED atau optocoupler? Jawaban: Degradasi optik epoksi, retaknya ikatan kawat internal, atau penurunan efisiensi IRED permanen.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup LED (panjang gelombang, Vf, arus), fotodioda (bias mundur, arus foto), optocoupler (isolasi 5 kV), serta IC optoisolator 4N25 dan PC817; TIDAK membahas OLED (dibahas di bidang 03 FISIKA, rumpun Fotonika dan Serat Optik). Prosedur baking SMD IPC/JEDEC dirujuk sebatas kesadaran proses produksi.</p>
  <h4>Keterkaitan</h4><p>Melengkapi aspek fisik setelah pengujian Bab 18E.</p>
  <h4>Kesalahan umum</h4><p>Mencuci papan optocoupler dalam pelarut agresif yang membuat lensa epoksi LED/fotodioda menjadi keruh.</p>
  </details>
  <details>
  <summary><h3>D. Identifikasi Gejala Kerusakan Khas: LED, Fotodioda, dan Optocoupler</h3></summary>
  <p><strong>Catatan:</strong> Panduan cepat membedakan mode kegagalan umum di laboratorium servis atau produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengaitkan gejala listrik terukur dengan akar masalah paling mungkin pada ketiga jenis komponen.</p>
  <h4>Poin bahasan</h4><p>LED (WP7113ID https://www.kingbrightusa.com/images/catalog/spec/wp7113id.pdf): open circuit (arus berlebih/ESD) atau redup (penuaan/panas). Fotodioda (BPW34 https://www.vishay.com/docs/81521/bpw34.pdf): Idark naik tajam/short (VR terlampaui). Optocoupler (PC817X/4N25 https://global.sharp/products/device/lineup/data/pdf/datasheet/PC817XxNSZ1B_e.pdf, https://www.vishay.com/docs/83725/4n25.pdf): CTR merosot (output tak lagi mampu pull-down). Sumber: Sharp PC817XxNSZ1B (https://global.sharp/products/device/lineup/data/pdf/datasheet/PC817XxNSZ1B_e.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Diagnostik berbasis gejala: pemetaan langsung hasil ukur DMM/osiloskop ke jenis cacat komponen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji cepat optocoupler: (1) ukur tegangan LED (normal ~1,1–1,3 V saat aktif); (2) jika 0 V → cek jalur input; (3) jika = Vs → LED putus; (4) jika ~1,2 V tetapi output tidak turun → cek RL dan CTR/sisi output.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada papan catu daya lama yang tegangannya naik turun atau tidak mau start, salah satu penyebab klasik adalah CTR PC817 merosot drastis akibat panas jangka panjang; uji silang dengan unit baru segera membuktikannya. Latihan: Jika kaki Anoda-Katoda LED terbaca 0 Ω pada kedua arah polaritas, apa status LED tersebut? Jawaban: Hubung singkat (short circuit) dan wajib diganti.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup LED (panjang gelombang, Vf, arus), fotodioda (bias mundur, arus foto), optocoupler (isolasi 5 kV), serta IC optoisolator 4N25 dan PC817; TIDAK membahas OLED (dibahas di bidang 03 FISIKA, rumpun Fotonika dan Serat Optik). Tidak menggantikan analisis kegagalan destruktif (decapsulation).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan troubleshooting Bab 5E, 10E, dan 14E menjadi satu peta diagnostik.</p>
  <h4>Kesalahan umum</h4><p>Langsung mengganti seluruh IC kontroler utama tanpa menguji kesehatan CTR optocoupler umpan balik.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Verifikasi Desain Sebelum Produksi</h3></summary>
  <p><strong>Catatan:</strong> Ringkasan pemeriksaan akhir lintas parameter elektrik, optik, termal, dan isolasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan audit mandiri sistematis pada skematik dan tata letak PCB optoelektronik.</p>
  <h4>Poin bahasan</h4><p>Mencakup verifikasi Vf/IF/VR LED, mode bias/Idark/Cf fotodioda, CTR worst-case/RL/CMTI/Viso/keep-out optocoupler berdasarkan datasheet resmi (https://www.kingbrightusa.com/images/catalog/spec/wp7113id.pdf, https://www.vishay.com/docs/81521/bpw34.pdf, https://global.sharp/products/device/lineup/data/pdf/datasheet/PC817XxNSZ1B_e.pdf, https://www.vishay.com/docs/83725/4n25.pdf). Sumber: Sharp PC817XxNSZ1B (https://global.sharp/products/device/lineup/data/pdf/datasheet/PC817XxNSZ1B_e.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Design review checklist: daftar periksa terukur sebelum pengiriman berkas manufaktur PCB (Gerber).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tinjau 6 titik wajib: (1) batas tegangan &amp; polaritas; (2) margin arus worst-case; (3) batas termal/derating; (4) kecepatan &amp; stabilitas (Cf/RL); (5) batas isolasi &amp; keep-out PCB; (6) proteksi ESD/flyback/OVP.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat review desain ditemukan PC817X hanya memiliki IF = 1,5 mA untuk IC = 2 mA — pemeriksaan checklist langsung menangkap pelanggaran CTR minimum sebelum papan dicetak. Latihan: Mengapa audit tata letak PCB harus terpisah dari audit skematik? Jawaban: Karena kesalahan keep-out zone, creepage, atau ground loop tidak terlihat pada simbol skematik.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup LED (panjang gelombang, Vf, arus), fotodioda (bias mundur, arus foto), optocoupler (isolasi 5 kV), serta IC optoisolator 4N25 dan PC817; TIDAK membahas OLED (dibahas di bidang 03 FISIKA, rumpun Fotonika dan Serat Optik). Tidak menggantikan pengujian prototipe aktual (EVT/DVT).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan studi kasus sintesis akhir di Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Menyetujui desain langsung dari simulasi SPICE tanpa memeriksa toleransi lot dan penuaan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 20: Studi Kasus Terpadu: Sistem Penginderaan dan Isolasi Optoelektronik</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkai seluruh konsep LED, fotodioda, dan optocoupler dalam satu proyek sistem terpadu dari spesifikasi hingga verifikasi akhir.</p>
  <details>
  <summary><h3>A. Arsitektur Sistem Terpadu (Emitor, Detektor, dan Jalur Terisolasi)</h3></summary>
  <p><strong>Catatan:</strong> Merancang sistem pemantauan cahaya/objek berkecepatan sedang yang mengirimkan sinyal aman ke PLC terisolasi 5 kV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memecah sistem menjadi tiga blok terpadu: driver LED IR, penerima fotodioda BPW34 + TIA, dan keluaran optoisolator PC817X/4N25.</p>
  <h4>Poin bahasan</h4><p>Integrasi nyata: emitor indikator status WP7113ID (https://www.kingbrightusa.com/images/catalog/spec/wp7113id.pdf) + saluran sensor BPW34 (https://www.vishay.com/docs/81521/bpw34.pdf) + jembatan isolasi 5 kVrms PC817X (https://global.sharp/products/device/lineup/data/pdf/datasheet/PC817XxNSZ1B_e.pdf) atau 4N25 (https://www.vishay.com/docs/83725/4n25.pdf). Sumber: Sharp PC817XxNSZ1B (https://global.sharp/products/device/lineup/data/pdf/datasheet/PC817XxNSZ1B_e.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Blok fungsional: pemisahan arsitektur sistem ke sub-rangkaian yang dapat dirancang dan diuji secara terpisah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur sinyal: Cahaya → BPW34 (I_foto µA) → TIA (V_out V) → Komparator histeresis → Driver LED PC817X → Barrier 5 kV → Input PLC 24 V.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Memisahkan blok sensor di dekat mesin (5 V lokal) dari panel PLC (24 V terisolasi) menjaga sinyal tetap bersih walau ada motor berdaya besar di sekitar mesin. Latihan: Sebutkan peran masing-masing dari WP7113ID, BPW34, dan PC817X pada sistem ini. Jawaban: WP7113ID = indikator status lokal; BPW34 = detektor cahaya utama; PC817X = isolasi sinyal menuju PLC.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup LED (panjang gelombang, Vf, arus), fotodioda (bias mundur, arus foto), optocoupler (isolasi 5 kV), serta IC optoisolator 4N25 dan PC817; TIDAK membahas OLED (dibahas di bidang 03 FISIKA, rumpun Fotonika dan Serat Optik). Topik OLED tidak digunakan atau dibahas di seluruh sistem ini sesuai Batas Cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Menyatukan seluruh materi Bab 1–19 dalam satu contoh utuh.</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan ground sensor lokal dengan ground PLC 24 V yang menghapus fungsi isolasi sistem.</p>
  </details>
  <details>
  <summary><h3>B. Perhitungan Lengkap Driver Indikator dan Sisi Detektor BPW34</h3></summary>
  <p><strong>Catatan:</strong> Mengeksekusi perhitungan numerik terpadu untuk blok LED dan blok TIA fotodioda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi nilai resistor, kapasitor stabilitas Cf, tegangan ambang, dan batas arus gelap pada suhu kerja.</p>
  <h4>Poin bahasan</h4><p>Menggunakan spesifikasi resmi: WP7113ID (https://www.kingbrightusa.com/images/catalog/spec/wp7113id.pdf: Vf 1,9–2,3 V @ 20 mA), BPW34 (https://www.vishay.com/docs/81521/bpw34.pdf: Idark max 30 nA @ 10 V, 25 °C; VR max 32 V ams OSRAM https://look.ams-osram.com/m/65d547088a09187c/original/BPW-34.pdf). Sumber: Vishay BPW34 (https://www.vishay.com/docs/81521/bpw34.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Anggaran sinyal (signal budget): rantai perhitungan dari arus terkecil hingga tegangan logika akhir.</p>
  <h4>Rumus &amp; prosedur</h4><p>Indikator 5 V @ 10 mA: R_LED = (5 − 2,0)/0,01 = 300 Ω. Detektor BPW34 (VR = 5 V, target I_foto = 40 µA → V_out = 2,0 V): Rf = 2,0 / 40×10⁻⁶ = 50 kΩ (49,9 kΩ). Cf_min (C_in = 50 pF, GBP = 10 MHz) ≈ √(50×10⁻¹² / (2π × 5×10⁴ × 10⁷)) ≈ 4,0 pF (pilih 4,7 pF).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada Ta = 55 °C, estimasi Idark max BPW34 ≈ 30 × 2³ = 240 nA; pada Rf = 49,9 kΩ galat gelap hanya 12 mV (sangat kecil dibanding sinyal 2,0 V). Latihan: Hitung bandwidth sinyal −3 dB TIA dengan Rf = 49,9 kΩ dan Cf = 4,7 pF. Jawaban: f_p = 1 / (2π × 49900 × 4,7×10⁻¹²) ≈ 679 kHz.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup LED (panjang gelombang, Vf, arus), fotodioda (bias mundur, arus foto), optocoupler (isolasi 5 kV), serta IC optoisolator 4N25 dan PC817; TIDAK membahas OLED (dibahas di bidang 03 FISIKA, rumpun Fotonika dan Serat Optik). Perhitungan tidak mengklaim performa melebihi kondisi uji datasheet.</p>
  <h4>Keterkaitan</h4><p>Menerapkan formula Bab 3A, 6C, 8B, dan 9B secara berurutan.</p>
  <h4>Kesalahan umum</h4><p>Melupakan kapasitor Cf pada TIA sehingga sinyal di dekat ambang komparator berosilasi.</p>
  </details>
  <details>
  <summary><h3>C. Perhitungan Lengkap Tahap Isolasi PC817X Menuju PLC 24 V</h3></summary>
  <p><strong>Catatan:</strong> Mengeksekusi perhitungan worst-case CTR, resistor input, dan resistor keluaran pada sisi PLC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan optocoupler selalu mencapai saturasi penuh meski pada suhu tinggi dan penuaan akhir umur.</p>
  <h4>Poin bahasan</h4><p>Menggunakan Sharp PC817X (https://global.sharp/products/device/lineup/data/pdf/datasheet/PC817XxNSZ1B_e.pdf): CTR 50–600%, Vf max 1,4 V, VCE(sat) max 0,2 V, Viso 5 kVrms. Sumber: Sharp PC817XxNSZ1B (https://global.sharp/products/device/lineup/data/pdf/datasheet/PC817XxNSZ1B_e.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Worst-case analysis: pengujian matematis pada kombinasi terburuk suhu, penuaan, dan toleransi komponen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sisi input (driver 5 V, R_in = 470 Ω, Vf_max = 1,4 V): IF_min = (5 − 1,4)/470 = 7,66 mA. Sisi output (24 V, R_load PLC = 10 kΩ): IC_sat ≈ 2,38 mA. Cek CTR_EOL_min (50% × 0,7 × 0,6 = 21%): IC_tersedia = 7,66 × 0,21 = 1,61 mA (kurang dari 2,38 mA!). Solusi: turunkan R_in menjadi 270 Ω → IF = (5−1,4)/270 = 13,3 mA → IC_tersedia = 2,8 mA lebih dari 2,38 mA.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Perhitungan worst-case di atas berhasil menangkap kekurangan arus sebelum produksi dan memperbaikinya hanya dengan mengubah R_in dari 470 Ω menjadi 270 Ω (daya LED = 13,3 mA × 1,2 V ≈ 16 mW, sangat aman). Latihan: Jika digunakan 4N25 (CTR min 20%), apakah R_in = 270 Ω cukup untuk IC = 2,38 mA di EOL? Jawaban: Tidak, karena 13,3 × (0,20×0,42) = 1,12 mA kurang dari 2,38 mA.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup LED (panjang gelombang, Vf, arus), fotodioda (bias mundur, arus foto), optocoupler (isolasi 5 kV), serta IC optoisolator 4N25 dan PC817; TIDAK membahas OLED (dibahas di bidang 03 FISIKA, rumpun Fotonika dan Serat Optik). Angka margin EOL adalah contoh konservatif industri; sesuaikan dengan target umur produk.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 12C dan Bab 13B pada proyek nyata.</p>
  <h4>Kesalahan umum</h4><p>Menganggap 7,66 mA cukup hanya karena pada suhu 25 °C baru CTR = 50% menghasilkan 3,8 mA.</p>
  </details>
  <details>
  <summary><h3>D. Tata Letak PCB, Proteksi, dan Pengujian Meja Terpadu</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi implementasi fisik dari papan prototipe sistem terpadu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun urutan uji bertahap dari catu daya kosong, blok sensor, hingga uji fungsional batas isolasi.</p>
  <h4>Poin bahasan</h4><p>Zonasi keep-out 5 kV di bawah PC817X (https://global.sharp/products/device/lineup/data/pdf/datasheet/PC817XxNSZ1B_e.pdf), kabel pendek dari BPW34 (https://www.vishay.com/docs/81521/bpw34.pdf) ke TIA dengan guard ring, serta proteksi TVS pada terminal PLC 24 V. Sumber: Sharp PC817XxNSZ1B (https://global.sharp/products/device/lineup/data/pdf/datasheet/PC817XxNSZ1B_e.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Bring-up test: prosedur menyalakan dan memverifikasi papan baru secara bertahap untuk mencegah kerusakan dini.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan bring-up: (1) uji resistansi DC tiap rel tanpa IC; (2) nyalakan 5 V terbatas arus → cek LED indikator; (3) uji TIA gelap/terang; (4) uji transisi output PC817X dengan beban 24 V simulasi; (5) ukur resistansi isolasi DC 500 V antar blok.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menguji optocoupler dengan beban resistor 10 kΩ pada catu 24 V laboratorium sebelum disambungkan ke PLC mahal mencegah kerusakan akibat salah sambung. Latihan: Apa pemeriksaan pertama bila tegangan keluaran TIA tidak berubah saat disinari senter? Jawaban: Cek polaritas BPW34 dan pastikan tegangan bias VR serta Vref hadir di pin op-amp.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup LED (panjang gelombang, Vf, arus), fotodioda (bias mundur, arus foto), optocoupler (isolasi 5 kV), serta IC optoisolator 4N25 dan PC817; TIDAK membahas OLED (dibahas di bidang 03 FISIKA, rumpun Fotonika dan Serat Optik). Pengujian keselamatan Hi-Pot tegangan tinggi mengikuti standar laboratorium bersertifikasi.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan Bab 10E, 14E, dan 18A–E.</p>
  <h4>Kesalahan umum</h4><p>Langsung menyambungkan seluruh sistem ke terminal PLC produksi sebelum pengujian bring-up bertahap.</p>
  </details>
  <details>
  <summary><h3>E. Rangkuman Batas Cakupan dan Pemetaan ke Buku Terkait</h3></summary>
  <p><strong>Catatan:</strong> Menutup Buku 46 dengan batas disiplin yang tegas dan peta jalur belajar selanjutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi topik optoelektronik mana yang selesai dibahas di sini dan mana yang diteruskan ke rumpun atau bidang lain.</p>
  <h4>Poin bahasan</h4><p>Buku ini menuntaskan LED indikator/IR (WP7113ID, L-7113VBC-D), fotodioda PIN silikon (BPW34), serta optocoupler 5 kV (PC817X, 4N25). Referensi lintas-bidang: OLED berada di bidang 03 FISIKA, rumpun Fotonika dan Serat Optik; penggerak daya AC TRIAC pada Buku 45; topik lanjutan semikonduktor pada buku berikutnya. Sumber: Sharp PC817XxNSZ1B (https://global.sharp/products/device/lineup/data/pdf/datasheet/PC817XxNSZ1B_e.pdf).</p>
  <h4>Definisi &amp; notasi</h4><p>Peta kesinambungan kurikulum: pemetaan batas kompetensi antar-buku agar pembaca tahu sumber rujukan berikutnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Audit batas akhir: (1) tidak ada materi OLED di seluruh bab; (2) seluruh angka merujuk datasheet resmi; (3) seluruh subbab mematuhi 8 label Brief.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika pembaca ingin mendalami teknologi layar organik OLED untuk panel resolusi tinggi, arahkan ke bidang 03 FISIKA rumpun Fotonika dan Serat Optik. Latihan: Mengapa penegasan batas cakupan sangat penting dalam seri buku teknik? Jawaban: Agar tiap volume fokus, mendalam, dan bebas duplikasi materi antar-judul.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup LED (panjang gelombang, Vf, arus), fotodioda (bias mundur, arus foto), optocoupler (isolasi 5 kV), serta IC optoisolator 4N25 dan PC817; TIDAK membahas OLED (dibahas di bidang 03 FISIKA, rumpun Fotonika dan Serat Optik). Menutup secara resmi seluruh cakupan Buku 46.</p>
  <h4>Keterkaitan</h4><p>Terhubung ke Buku 45 (Thyristor) dan buku berikutnya di cabang Perangkat Semikonduktor.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan materi OLED atau serat optik jarak jauh ke dalam buku ini yang melanggar batas cakupan resmi.</p>
  </details>
</details>
