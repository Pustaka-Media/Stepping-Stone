<h1>Dioda Zener: Regulasi Tegangan dan Referensi</h1>

<h2>Daftar Bab Buku 41</h2>

<p><strong>Batas Cakupan:</strong> Mekanisme tembus balik <em>Zener breakdown</em> (<em>tunneling</em>) vs <em>avalanche breakdown</em>; kurva karakteristik I-V, lutut <code>I_ZK</code>, arus uji <code>I_ZT</code>, arus maksimum <code>I_ZM</code>; model ekuivalen (ideal, <em>piecewise-linear</em>, sinyal kecil AC); koefisien suhu, pemanasan mandiri (<em>self-heating</em>), dan <em>derating</em> daya; perancangan regulator tegangan <em>shunt</em> sederhana, <em>line regulation</em>, <em>load regulation</em>, dan analisis <em>worst-case</em>; referensi tegangan (fokus <code>1N4733A</code> 5,1 V, <code>1N5231B</code>, dan <code>BZX84C5V1</code>) dengan bias arus konstan dan buffer op-amp; regulator seri transistor pass; atenuasi riak dan derau; aplikasi <em>clipping</em>/<em>limiter</em>, <em>level shifter</em>, proteksi masukan, <em>crowbar</em>; serta pemodelan SPICE, pengujian laboratorium, dan pemecahan masalah. <strong>Pengecualian tegas:</strong> Buku ini TIDAK membahas <em>avalanche photodiode</em> (dibahas di Bidang 03 FISIKA, rumpun Fotonika dan Serat Optik).</p>

<p><strong>Rujukan Utama:</strong> <a href="https://www.vishay.com/docs/85816/1n4728a.pdf">Vishay 1N4728A–1N4761A Zener Diodes Datasheet (Doc 85816)</a>; <a href="https://www.digikey.com/en/products/detail/onsemi/1N5231B/977572">onsemi 1N5231B Single Zener Diode Specification (DigiKey)</a>; <a href="https://www.vishay.com/docs/86338/bzx84_series.pdf">Vishay BZX84 Series Small Signal Zener Diodes Datasheet (Doc 86338)</a>; <a href="https://www.vishay.com/docs/85604/bzx55.pdf">Vishay BZX55-Series Zener Diodes Datasheet (Doc 85604)</a>; <a href="https://www.onsemi.com/pub/collateral/hbd854-d.pdf">onsemi HBD854/D Zener &amp; TVS Design Handbook</a>; <a href="https://ltwiki.org/files/SPICEdiodeModel.pdf">LTwiki The SPICE Diode Model</a>.</p>

<details>
<summary><h2>Bab 1: Kedudukan Dioda Zener dan Peta Sistem Tegangan Referensi</h2></summary>

<p><strong>Catatan:</strong> Memposisikan dioda Zener sebagai komponen regulasi tegangan panjar balik terkendali dalam elektronika analog serta membedakan batas cakupannya dari fotodioda avalanche.</p>


  <details>
  <summary><h3>A. Peran Dioda Zener dalam Rangkaian Elektronik Modern</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas avalanche photodiode (APD) atau detektor optik yang masuk ke Bidang 03 FISIKA, rumpun Fotonika dan Serat Optik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan fungsi utama dioda Zener sebagai regulator shunt sederhana, referensi tegangan, dan pembatas transien pada sistem daya rendah.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Dioda Zener dirancang khusus untuk beroperasi kontinu dan aman di daerah tembus balik (<em>reverse breakdown</em>) pada tegangan nominal V_Z yang terukur.</li>
<li>Penggunaan utama mencakup stabilisasi tegangan beban arus kecil, acuan tegangan ADC/komparator, serta <em>clipper</em> pelindung masukan gerbang logika.</li>
<li>Perbandingan biaya dan kompleksitas antara dioda Zener tunggal dengan IC referensi bandgap atau regulator linear seri (LDO).</li>
<li>Sumber: <a href="https://www.onsemi.com/pub/collateral/hbd854-d.pdf">onsemi HBD854/D Zener &amp; TVS Design Handbook</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dioda Zener adalah sambungan PN silikon yang didoping berat agar mengalami tembus balik terbalik secara terkendali dan reversibel pada tegangan V_Z tertentu tanpa mengalami kerusakan permanen selama daya disipasi tidak melampaui P_tot.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Identifikasi apakah kebutuhan rangkaian adalah regulasi arus kecil (&lt;50 mA), referensi tegangan presisi rendah-menengah, atau pemotongan puncak tegangan.</li><li>Periksa tegangan kerja V_Z yang tersedia dalam deret standar E24 (misalnya 3,3 V; 4,7 V; 5,1 V; 5,6 V; 6,2 V; 12 V).</li><li>Pastikan disipasi daya maksimum P_Z = V_Z · I_Z selalu memiliki margin termal di bawah rating paket (500 mW pada DO-35 atau 1 W pada DO-41).</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah modul sensor membutuhkan tegangan 5,1 V dari rel 12 V dengan arus beban 10 mA. Dioda Zener 1N4733A (5,1 V, 1 W) bekerja dengan arus Zener sekitar 20 mA sehingga disipasi daya P_Z = 5,1 × 0,020 = 0,102 W (hanya 10,2% dari rating 1 W). Latihan: Mengapa dioda penyearah biasa 1N4007 tidak cocok menggantikan Zener 5,1 V? [Jawaban: Tegangan tembus 1N4007 mencapai sekitar 1000 V dan tidak dirancang untuk konduksi balik kontinu terkendali pada daya nominal].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas avalanche photodiode (APD) atau detektor optik yang masuk ke Bidang 03 FISIKA, rumpun Fotonika dan Serat Optik.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi landasan konseptual untuk fisika mekanisme tembus di Bab 2 dan perancangan regulator shunt di Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap semua dioda Zener dapat menggantikan IC regulator switching atau LDO pada arus beban besar ratusan miliampere.</p>

  </details>

  <details>
  <summary><h3>B. Konvensi Polaritas dan Simbol Skematik Dioda Zener</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas simbol dioda Schottky atau LED.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membaca dan menggambar simbol IEC/ANSI dioda Zener dengan benar serta membedakan arah arus I_Z pada operasi <em>reverse breakdown</em> versus <em>forward bias</em>.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Garis katoda dioda Zener memiliki sayap bersudut (mirip huruf Z) sebagai penanda operasi panjar balik.</li>
<li>Pada operasi regulasi normal, terminal katoda dihubungkan ke potensial lebih tinggi terhadap anoda (V_KA = V_Z &gt; 0).</li>
<li>Pada <em>forward bias</em> (V_AK &gt; 0), dioda Zener berperilaku seperti dioda silikon biasa dengan tegangan maju V_F sekitar 0,7–1,2 V.</li>
<li>Sumber: <a href="https://www.digikey.com/en/products/detail/onsemi/1N5231B/977572">onsemi 1N5231B Single Zener Diode Specification (DigiKey)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi V_Z menyatakan jatuh tegangan dari katoda ke anoda saat arus balik I_Z mengalir masuk ke katoda; notasi V_F menyatakan tegangan anoda ke katoda saat dioda terpanjar maju.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tandai pita warna pada badan fisik (DO-35 kaca atau DO-41 epoksi) sebagai terminal katoda.</li><li>Gambar jalur arus regulasi I_Z masuk ke terminal katoda dan keluar melalui anoda ke ground.</li><li>Verifikasi tegangan suplai masukan V_in &gt; V_Z agar dioda benar-benar memasuki daerah regulasi balik.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dioda 1N5231B dipasang dengan anoda di ground dan katoda terhubung melalui resistor ke +9 V. Tegangan pada katoda terbaca +5,1 V. Latihan: Apa yang terbaca jika dioda dipasang terbalik (katoda di ground, anoda ke resistor menuju +9 V)? [Jawaban: Dioda terpanjar maju sehingga tegangan di anoda terkunci di sekitar +0,7 V hingga +0,9 V, bukan +5,1 V].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas simbol dioda Schottky atau LED.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai konsisten di seluruh diagram dan perhitungan Bab 3 hingga Bab 19.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang dioda Zener terbalik di papan breadboard sehingga rangkaian hanya menghasilkan tegangan sekitar 0,7 V.</p>

  </details>

  <details>
  <summary><h3>C. Keluarga Deret E24 dan Rentang Tegangan Nominal V_Z</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas IC referensi tegangan terkalibrasi laser seperti LM4040 atau REF5050.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami pengelompokan nilai tegangan Zener standar E24 dari 2,4 V hingga ratusan volt beserta kode toleransi huruf.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Deret E24 menyediakan sekitar 24 nilai nominal per dekade tegangan (misalnya 2,7; 3,0; 3,3; 3,6; 3,9; 4,3; 4,7; 5,1; 5,6; 6,2; 6,8 V).</li>
<li>Kode huruf toleransi pada seri BZX84/BZX55: B = ±2%, C = ±5%, D = ±10%.</li>
<li>Pemilihan tegangan 5,1 V (1N4733A, 1N5231B, BZX84C5V1) sangat populer karena kompatibel dengan logika TTL 5 V dan memiliki koefisien suhu mendekati nol.</li>
<li>Sumber: <a href="https://www.vishay.com/docs/86338/bzx84_series.pdf">Vishay BZX84 Series Small Signal Zener Diodes Datasheet (Doc 86338)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Toleransi tegangan nominal V_Z(min) hingga V_Z(max) didefinisikan pada arus uji standar I_ZT dan suhu sambungan T_j = 25 °C.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tentukan tegangan target dan toleransi maksimum yang diizinkan beban.</li><li>Ambil nilai V_Z(min) dan V_Z(max) dari tabel <em>datasheet</em> (contoh BZX84C5V1: 4,85 V hingga 5,36 V pada I_ZT = 5 mA).</li><li>Jika margin toleransi ±5% terlalu lebar, pilih grade ±2% (seri B) atau tambahkan potensiometer kalibrasi.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada BZX84C5V1 (5,1 V ±5%), rentang V_Z pada 5 mA adalah 4,85 V hingga 5,36 V (lebar pita 0,51 V). Latihan: Hitung rentang V_Z untuk Zener 5,1 V grade ±2% pada kondisi uji yang sama! [Jawaban: 5,1 × 0,98 = 4,998 V hingga 5,1 × 1,02 = 5,202 V].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas IC referensi tegangan terkalibrasi laser seperti LM4040 atau REF5050.</p>

  <h4>Keterkaitan</h4>
  <p>Terkait langsung dengan analisis toleransi dan <em>worst-case</em> di Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Merancang ambang batas komparator dengan asumsi V_Z selalu tepat 5,100 V tanpa memperhitungkan toleransi ±5% dari <em>datasheet</em>.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan Dioda Zener dengan Komponen Regulasi Lain</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas topologi regulator switching buck/boost.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan keunggulan dan keterbatasan dioda Zener dibandingkan regulator linear LDO, shunt reference TL431, dan dioda TVS.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Zener cocok untuk biaya sangat rendah dan beban sangat kecil, tetapi memiliki impedansi dinamis Z_ZT jauh lebih tinggi daripada TL431.</li>
<li>LDO seri mengatur tegangan dengan disipasi daya berbanding arus beban (I_load · (V_in − V_out)), sedangkan regulator shunt Zener tetap mendisipasi daya puncak saat beban nol.</li>
<li>Dioda TVS dirancang untuk pulsa lonjakan energi tinggi berdurasi mikrodetik hingga milidetik, bukan regulasi tegangan DC kontinu.</li>
<li>Sumber: <a href="https://www.onsemi.com/pub/collateral/hbd854-d.pdf">onsemi HBD854/D Zener &amp; TVS Design Handbook</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Efisiensi dasar regulator shunt Zener η = (V_Z · I_load) / (V_in · I_S) selalu lebih rendah daripada rasio V_Z/V_in karena adanya arus bias minimum I_Z.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Hitung arus beban minimum dan maksimum aplikasi.</li><li>Bandingkan rugi daya diam (quiescent loss) antara Zener shunt dan LDO.</li><li>Pilih TVS bila target utama adalah lonjakan ESD/EFT, bukan tegangan referensi presisi.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Suplai 12 V menstabilkan beban 5,1 V / 20 mA dengan arus Zener 10 mA (total I_S = 30 mA). Efisiensi η = (5,1 × 0,020) / (12 × 0,030) = 0,102 / 0,360 = 28,3%. Latihan: Berapa efisiensi ideal jika diganti LDO dengan arus diam sangat kecil (~0 mA)? [Jawaban: η ≈ 5,1 / 12 = 42,5%].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas topologi regulator switching buck/boost.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pemilihan arsitektur sebelum masuk ke desain rangkaian praktis Bab 6–10.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan dioda Zener 500 mW untuk menyerap lonjakan ESD besar yang seharusnya ditangani TVS.</p>

  </details>

  <details>
  <summary><h3>E. Peta Pembacaan Buku dan Hubungan Antarbab</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas pembuatan perangkat semikonduktor di cleanroom atau fotolitografi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun alur belajar sistematis dari fisika kuantum <em>tunneling</em>/avalanche hingga verifikasi SPICE dan uji laboratorium.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Bab 1–5 membedah fisika sambungan terpanjar balik, perbedaan mekanisme Zener dan avalanche, model sinyal kecil, serta perilaku suhu.</li>
<li>Bab 6–12 membahas perancangan regulator shunt, analisis <em>worst-case</em>, rangkaian referensi tegangan, serta kompensasi riak dan derau.</li>
<li>Bab 13–19 mengulas aplikasi <em>clipper</em>, <em>level shifter</em>, proteksi sinyal, pembacaan <em>datasheet</em>, pemodelan SPICE, karakterisasi lab, dan studi kasus kerusakan termal.</li>
<li>Sumber: <a href="https://www.vishay.com/docs/85816/1n4728a.pdf">Vishay 1N4728A–1N4761A Zener Diodes Datasheet (Doc 85816)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Alur desain rekayasa mengikuti siklus spesifikasi → fisika &amp; model → perhitungan nilai → simulasi → pengukuran → margin keandalan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Gunakan parameter 1N4733A (1 W), 1N5231B (500 mW), dan BZX84C5V1 (SOT-23) sebagai acuan lintas bab.</li><li>Catat perbedaan arus uji I_ZT di tiap <em>datasheet</em> sebelum membandingkan impedansi Z_ZT.</li><li>Verifikasi setiap contoh perhitungan menggunakan spreadsheet atau simulator SPICE.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Membandingkan Z_ZT pada 5,1 V: 1N4733A memiliki Z_ZT ≤ 7 Ω pada I_ZT = 49 mA, sedangkan BZX84C5V1 memiliki Z_ZT ≤ 60 Ω pada I_ZT = 5 mA. Perbedaan ini mencerminkan perbedaan arus uji dan ukuran sambungan. Latihan: Jika BZX84C5V1 dan 1N4733A sama-sama dibias 5 mA, mengapa tegangan BZX84C5V1 lebih dekat ke nominalnya? [Jawaban: Karena 5 mA tepat pada titik uji I_ZT spesifikasi BZX84C5V1, sedangkan jauh di bawah lutut optimal 49 mA untuk 1N4733A].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembuatan perangkat semikonduktor di cleanroom atau fotolitografi.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani pengantar di Bab 1 ke analisis fisika mendalam di Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Membandingkan nilai Z_ZT antar-seri dioda Zener tanpa menyamakan arus uji I_ZT.</p>

  </details>

</details>


<details>
<summary><h2>Bab 2: Fisika Tembus Balik: Zener Breakdown (Tunneling) vs Avalanche Breakdown</h2></summary>

<p><strong>Catatan:</strong> Membedakan mekanisme fisika kuantum penerowongan (Zener <em>tunneling</em>) dan ionisasi tumbukan (<em>avalanche multiplication</em>) yang menentukan sifat listrik dan suhu dioda Zener.</p>


  <details>
  <summary><h3>A. Struktur Doping Berat dan Lebar Daerah Deplesi Sempit</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas fisika kuantum terperinci dari sumur potensial ganda atau superlattice.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana konsentrasi doping akseptor dan donor tinggi menciptakan medan listrik raksasa di daerah deplesi yang sangat tipis.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Pada sambungan PN mendadak (abrupt junction), lebar deplesi W berbanding terbalik dengan akar konsentrasi doping efektif.</li>
<li>Doping berat (10¹⁸ hingga 10¹⁹ cm⁻³) menyempitkan W hingga di bawah 10 nm–15 nm.</li>
<li>Medan listrik puncak E_max = 2·(V_bi + V_R) / W dapat melampaui 10⁶ V/cm hanya pada tegangan balik beberapa volt.</li>
<li>Sumber: <a href="https://www.onsemi.com/pub/collateral/hbd854-d.pdf">onsemi HBD854/D Zener &amp; TVS Design Handbook</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Medan listrik maksimum E_max pada sambungan PN satu sisi (N⁺P atau P⁺N) ditentukan oleh tegangan penghalang bawaan V_bi, tegangan balik eksternal V_R, dan lebar daerah deplesi W.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Hitung perkiraan lebar deplesi W = √[2ε_s(V_bi + V_R)/(q·N_A)] untuk doping sisi ringan N_A.</li><li>Hitung medan listrik puncak E_max = 2(V_bi + V_R)/W.</li><li>Bandingkan E_max terhadap ambang <em>tunneling</em> silikon (~10⁶ V/cm).</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk tegangan total V_bi + V_R = 4,0 V pada lebar deplesi W = 20 nm (2 × 10⁻⁶ cm), medan listrik puncak adalah E_max = 2 × 4,0 / (2 × 10⁻⁶) = 4 × 10⁶ V/cm. Nilai ini cukup tinggi untuk memicu penerowongan pita-ke-pita. Latihan: Jika W diperlebar menjadi 40 nm pada tegangan yang sama, berapa E_max? [Jawaban: E_max turun menjadi 2 × 10⁶ V/cm].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas fisika kuantum terperinci dari sumur potensial ganda atau superlattice.</p>

  <h4>Keterkaitan</h4>
  <p>Mendasari perbedaan mekanisme <em>tunneling</em> (Subbab 2.B) dan avalanche (Subbab 2.C).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira tegangan tembus yang kecil disebabkan oleh cacat isolator, padahal sengaja direkayasa melalui konsentrasi doping.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme Zener Breakdown melalui Penerowongan Kuantum</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas dioda tunnel (Esaki) yang beroperasi pada <em>forward bias</em> beresistansi negatif.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguraikan efek <em>tunneling</em> pita-ke-pita (<em>band-to-band tunneling</em>) yang mendominasi dioda Zener bertegangan di bawah sekitar 5,0 V.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Pada panjar balik tinggi dengan doping berat, pita valensi sisi P sejajar energi dengan pita konduksi sisi N pada jarak penghalang sangat tipis.</li>
<li>Elektron menerobos celah pita terlarang (E_g ≈ 1,12 eV pada silikon 300 K) secara kuantum tanpa harus memperoleh energi kinetik tumbukan.</li>
<li>Mekanisme Zener memiliki koefisien suhu negatif (S_Z &lt; 0) karena celah pita E_g menyempit seiring kenaikan suhu sehingga tegangan <em>tunneling</em> turun.</li>
<li>Sumber: <a href="https://www.onsemi.com/pub/collateral/hbd854-d.pdf">onsemi HBD854/D Zener &amp; TVS Design Handbook</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Zener breakdown</em> adalah fenomena medan listrik tinggi yang melepaskan elektron langsung dari ikatan kovalen valensi ke pita konduksi melalui mekanisme <em>tunneling</em> kuantum; dominan untuk V_Z &lt; 5 V.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Amati arah pergeseran V_Z saat suhu naik: jika V_Z turun, mekanisme <em>tunneling</em> dominan.</li><li>Perhatikan karakter lutut kurva I-V yang relatif landai (soft knee) dibanding avalanche murni.</li><li>Catat nilai tipikal koefisien suhu: sekitar −2 mV/°C hingga −3 mV/°C pada dioda 3,3 V.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dioda Zener 3,3 V dengan koefisien suhu S_Z = −2,5 mV/°C mengalami kenaikan suhu sambungan ΔT_j = +40 °C (dari 25 °C ke 65 °C). Pergeseran tegangan ΔV_Z = −2,5 mV/°C × 40 °C = −100 mV, sehingga V_Z turun menjadi 3,20 V. Latihan: Apakah nilai arus Zener cenderung naik atau turun bila V_in dan R_S tetap? [Jawaban: V_in − V_Z membesar sehingga arus I_Z = (V_in − V_Z)/R_S ikut naik].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas dioda tunnel (Esaki) yang beroperasi pada <em>forward bias</em> beresistansi negatif.</p>

  <h4>Keterkaitan</h4>
  <p>Berkaitan erat dengan pemilihan titik kompensasi suhu 5,1–5,6 V di Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan perilaku koefisien suhu dioda 3,3 V (negatif) dengan dioda 12 V (positif).</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme Avalanche Breakdown melalui Ionisasi Tumbukan</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas avalanche photodiode (APD) untuk deteksi cahaya tunggal (Bidang 03 FISIKA).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan proses multiplikasi pembawa muatan akibat tumbukan berantai yang mendominasi dioda Zener dengan V_Z di atas sekitar 6 V.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Pada doping lebih ringan dan daerah deplesi lebih lebar, pembawa muatan minoritas dipercepat medan listrik hingga memiliki energi kinetik melebihi energi celah pita E_g.</li>
<li>Tumbukan elektron/lubang berenergi tinggi terhadap kisi kristal menghasilkan pasangan elektron-lubang baru (<em>impact ionization</em>).</li>
<li>Avalanche memiliki koefisien suhu positif (S_Z &gt; 0) karena getaran termal kisi (<em>phonon scattering</em>) memendekkan lintasan bebas rata-rata sehingga butuh tegangan lebih tinggi.</li>
<li>Sumber: <a href="https://www.onsemi.com/pub/collateral/hbd854-d.pdf">onsemi HBD854/D Zener &amp; TVS Design Handbook</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Avalanche breakdown</em> adalah proses perkalian pembawa muatan berantai akibat ionisasi tumbukan pada daerah deplesi yang relatif lebar; dominan untuk V_Z &gt; 6 V.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Identifikasi karakter lutut tajam (sharp knee) dan impedansi dinamis rendah pada kurva I-V avalanche.</li><li>Gunakan faktor koefisien suhu positif S_Z (misalnya +4 hingga +8 mV/°C pada dioda 10–12 V).</li><li>Waspadai timbulnya derau tembakan mikroplasma (<em>microplasma noise</em>) tepat di sekitar lutut breakdown.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dioda Zener 12 V dengan koefisien suhu S_Z = +7,5 mV/°C mengalami kenaikan suhu ΔT_j = +40 °C. Pergeseran tegangan ΔV_Z = +7,5 mV/°C × 40 °C = +300 mV, sehingga V_Z naik menjadi 12,30 V. Latihan: Berapa persentase perubahan tegangan pada kasus tersebut? [Jawaban: (0,30 / 12) × 100% = +2,5%].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas avalanche photodiode (APD) untuk deteksi cahaya tunggal (Bidang 03 FISIKA).</p>

  <h4>Keterkaitan</h4>
  <p>Mempersiapkan analisis derau avalans di Bab 12 dan kompensasi suhu di Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap istilah 'dioda Zener 12 V' benar-benar bekerja dengan mekanisme <em>tunneling</em> kuantum, padahal secara fisika ia adalah dioda avalanche.</p>

  </details>

  <details>
  <summary><h3>D. Daerah Transisi Campuran Sekitar 5,0 V hingga 6,2 V</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas teknik desain internal IC bandgap Widlar/Brokaw.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis mengapa dioda 5,1 V dan 5,6 V berada tepat pada zona peralihan antara mekanisme Zener <em>tunneling</em> dan avalanche.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Pada V_Z sekitar 5,1 V hingga 5,6 V, kedua mekanisme (<em>tunneling</em> dan avalanche) terjadi bersamaan dengan kontribusi sebanding.</li>
<li>Koefisien suhu negatif dari <em>tunneling</em> saling meniadakan koefisien suhu positif dari avalanche.</li>
<li>Di rentang inilah titik <em>zero temperature coefficient</em> (S_Z ≈ 0) dicapai pada arus kerja tertentu.</li>
<li>Sumber: <a href="https://www.vishay.com/docs/86338/bzx84_series.pdf">Vishay BZX84 Series Small Signal Zener Diodes Datasheet (Doc 86338)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Zona transisi adalah rentang tegangan nominal V_Z ≈ 5,0–6,2 V tempat dV_Z/dT melintasi nol dan memberikan stabilitas termal terbaik di antara dioda Zener tunggal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Baca rentang S_Z pada <em>datasheet</em> (contoh BZX84C5V1 mencantumkan S_Z dari −3 hingga +4 mV/K).</li><li>Sesuaikan arus bias I_Z mendekati I_ZT karena kontribusi avalanche meningkat tajam terhadap arus.</li><li>Untuk presisi di bawah 50 ppm/°C, beralihlah ke referensi tegangan terkompensasi atau bandgap IC.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada BZX84C5V1 (5,1 V), <em>datasheet</em> mencatat S_Z antara −3 dan +4 mV/K pada I_Z = 5 mA (rata-rata dekat 0 mV/K). Pada suhu ΔT = +50 K, batas maksimum pergeseran adalah +200 mV (atau −150 mV). Latihan: Mengapa 1N4733A (5,1 V) sering disebut titik kompromi terbaik untuk referensi Zener diskret? [Jawaban: Karena pergeseran termal <em>tunneling</em> negatif dan avalanche positif saling membatalkan di sekitar 5,1–5,6 V].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik desain internal IC bandgap Widlar/Brokaw.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar penggunaan 1N4733A pada studi referensi tegangan di Bab 8–9.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghasilkan asumsi bahwa setiap buah BZX84C5V1 pasti memiliki S_Z tepat 0,0 mV/K di seluruh suhu dan arus.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan Sifat Listrik Zener Tunneling vs Avalanche</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas dioda varaktor atau PIN.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum perbedaan utama kedua mekanisme pada aspek doping, tegangan, lutut kurva, koefisien suhu, dan profil derau.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li><em>Tunneling</em> (&lt;5 V): doping sangat berat, deplesi tipis, lutut lunak (Z_ZK tinggi), koefisien suhu negatif, derau rendah.</li>
<li>Avalanche (&gt;6 V): doping moderat, deplesi lebih lebar, lutut tajam (Z_ZK rendah), koefisien suhu positif, derau lebih tinggi terutama di sekitar lutut.</li>
<li>Pemilihan tegangan Zener memengaruhi performa keseluruhan selain sekadar nilai tegangan keluaran.</li>
<li>Sumber: <a href="https://www.onsemi.com/pub/collateral/hbd854-d.pdf">onsemi HBD854/D Zener &amp; TVS Design Handbook</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tabel perbandingan mekanisme membantu perancang memprediksi apakah gangguan utama pada sistem berasal dari pergeseran termal, impedansi lutut, atau derau listrik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tentukan apakah aplikasi lebih sensitif terhadap derau atau stabilitas termal.</li><li>Jika butuh derau rendah tanpa kapasitor bypass besar, pertimbangkan seri di bawah 5 V atau tambahkan filter RC.</li><li>Jika butuh lutut tajam untuk deteksi ambang batas, gunakan tegangan di atas 6,2 V atau IC komparator.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dioda 3,3 V menunjukkan lutut sangat lunak sehingga impedansi Z_ZK pada arus rendah 1 mA jauh lebih tinggi daripada impedansi pada 5 mA, sementara dioda 6,8 V cepat mengunci tegangan tepat setelah melewati lutut. Latihan: Mengapa Zener 5,6 V berpotensi lebih tajam lututnya daripada 3,3 V? [Jawaban: Karena kontribusi multiplikasi avalanche pada 5,6 V meningkat tajam begitu medan listrik melampaui ambang ionisasi].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas dioda varaktor atau PIN.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan langsung menuju pembacaan kurva I-V lengkap di Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan tingginya impedansi lutut pada Zener bertegangan rendah (&lt;4 V) ketika merancang rangkaian hemat daya dengan arus bias &lt;1 mA.</p>

  </details>

</details>


<details>
<summary><h2>Bab 3: Kurva Karakteristik I-V Lengkap dan Titik Kerja Zener</h2></summary>

<p><strong>Catatan:</strong> Menganalisis seluruh tiga kuadran operasi dioda Zener: <em>forward bias</em>, arus bocor balik, dan daerah regulasi tembus balik beserta parameter batasnya.</p>


  <details>
  <summary><h3>A. Daerah Forward Bias dan Arus Bocor Balik (I_R)</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas model fisika arus generasi-rekombinasi mendalam di daerah deplesi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan perilaku dioda Zener di luar daerah regulasi, termasuk tegangan maju V_F dan arus bocor balik I_R di bawah tegangan lutut.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Pada <em>forward bias</em>, arus naik eksponensial mengikuti persamaan Shockley dengan V_F sekitar 0,7–1,2 V tergantung arus (contoh 1N5231B: V_F ≤ 1,2 V pada 200 mA).</li>
<li>Pada <em>reverse bias</em> di bawah lutut (0 &lt; V_R &lt; V_Z), arus bocor I_R sangat kecil namun penting untuk rangkaian berimpedansi tinggi.</li>
<li>Nilai I_R <em>datasheet</em> diukur pada tegangan uji V_R jauh di bawah V_Z (contoh 1N4733A: I_R ≤ 10 µA pada V_R = 1 V; BZX84C5V1: I_R ≤ 2 µA pada V_R = 2 V).</li>
<li>Sumber: <a href="https://www.vishay.com/docs/86338/bzx84_series.pdf">Vishay BZX84 Series Small Signal Zener Diodes Datasheet (Doc 86338)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Arus bocor balik I_R adalah arus minoritas yang mengalir ketika tegangan balik berada di bawah daerah breakdown, yang meningkat secara eksponensial terhadap kenaikan suhu sambungan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Periksa nilai V_R uji untuk I_R di <em>datasheet</em> sebelum memasang Zener sebagai pelindung pin ADC.</li><li>Hitung jatuh tegangan bocor ΔV = I_R · R_source pada impedansi sumber tinggi.</li><li>Pastikan V_signal maksimum masih di bawah V_R uji jika menginginkan arus bocor tetap minimal.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sensor pH dengan impedansi sumber 100 kΩ dilindungi Zener BZX84C5V1 yang mengalami arus bocor 2 µA pada 2 V. Kesalahan tegangan akibat bocor mencapai ΔV = 2 µA × 100 kΩ = 0,2 V (sangat besar!). Latihan: Berapa resistansi sumber maksimum agar error akibat I_R = 2 µA tidak melebihi 2 mV? [Jawaban: R_source ≤ 2 mV / 2 µA = 1 kΩ].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas model fisika arus generasi-rekombinasi mendalam di daerah deplesi.</p>

  <h4>Keterkaitan</h4>
  <p>Terkait langsung dengan aplikasi proteksi sinyal dan <em>clipper</em> di Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap arus Zener bernilai tepat nol pada semua tegangan 0 hingga 5,0 V sebelum tiba-tiba menghantar tegak lurus pada 5,1 V.</p>

  </details>

  <details>
  <summary><h3>B. Lutut Breakdown (Knee) dan Arus Minimum I_ZK</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas teknik bias arus konstan aktif menggunakan cermin arus (dibahas terpisah di Bab 9).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi titik belok lutut kurva I-V dan pentingnya mempertahankan arus Zener di atas I_ZK agar regulasi tetap efektif.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Titik lutut (knee) menandai peralihan dari daerah arus bocor ke daerah regulasi tegangan yang relatif datar.</li>
<li>Arus I_ZK (<em>knee current</em>) adalah arus balik minimum yang masih menjamin dioda beroperasi di daerah breakdown terkendali.</li>
<li>Jika I_Z turun di bawah I_ZK, tegangan keluaran melandai turun dan impedansi dinamis Z_ZK melonjak tajam.</li>
<li>Sumber: <a href="https://www.vishay.com/docs/86338/bzx84_series.pdf">Vishay BZX84 Series Small Signal Zener Diodes Datasheet (Doc 86338)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>I_ZK menyatakan arus uji pada bagian lutut kurva dengan impedansi dinamis Z_ZK yang umumnya beberapa kali hingga puluhan kali lebih besar daripada Z_ZT.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Ambil nilai I_ZK dan Z_ZK dari <em>datasheet</em> (contoh BZX84C5V1: Z_ZK ≤ 480 Ω pada I_ZK = 1 mA).</li><li>Pastikan pada kondisi terburuk (V_in(min) dan I_load(max)), arus Zener tetap memenuhi I_Z(min) ≥ I_ZK (idealnya 2–5× I_ZK).</li><li>Evaluasi efek jatuh tegangan tambahan apabila arus bekerja terlalu dekat dengan lutut.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dioda BZX84C5V1 bekerja dengan impedansi Z_ZK = 480 Ω di sekitar 1 mA. Perubahan arus kecil ΔI_Z = 0,5 mA menyebabkan pergeseran tegangan ΔV_Z ≈ 0,5 mA × 480 Ω = 240 mV! Sebaliknya pada I_ZT = 5 mA (Z_ZT = 60 Ω), perubahan 0,5 mA hanya menggeser 30 mV. Latihan: Berapa kali lebih baik stabilitas pada 5 mA dibanding 1 mA pada kasus ini? [Jawaban: 240 / 30 = 8 kali lebih baik].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik bias arus konstan aktif menggunakan cermin arus (dibahas terpisah di Bab 9).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi syarat batas bawah perancangan resistor seri R_S pada Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Merancang regulator hemat daya dengan arus I_Z hanya 0,1 mA pada dioda 1N4733A (I_ZT = 49 mA) sehingga tegangan regulasi runtuh.</p>

  </details>

  <details>
  <summary><h3>C. Arus Uji Nominal I_ZT dan Definisi V_Z</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas pengujian produksi massal otomatis (ATE).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami bagaimana pabrikan menetapkan tegangan nominal V_Z tepat pada arus uji standar I_ZT.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Arus uji I_ZT ditentukan oleh rating daya dan ukuran die dioda: 49 mA untuk 1N4733A (1 W), 5 mA untuk BZX84C5V1 (300 mW).</li>
<li>Seluruh toleransi V_Z(min)–V_Z(max) hanya dijamin oleh pabrikan pada arus I_ZT dan pulsa termal pendek (T_j ≈ 25 °C).</li>
<li>Pengoperasian jauh di atas atau di bawah I_ZT akan menggeser tegangan aktual sebesar ΔV_Z ≈ (I_Z − I_ZT) · Z_ZT ditambah efek pemanasan mandiri.</li>
<li>Sumber: <a href="https://www.vishay.com/docs/85816/1n4728a.pdf">Vishay 1N4728A–1N4761A Zener Diodes Datasheet (Doc 85816)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>I_ZT adalah arus referensi pengujian standar pabrik di mana tegangan Zener nominal V_Z dan impedansi dinamis Z_ZT didefinisikan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Catat pasangan (V_Z, I_ZT) langsung dari tabel karakteristik listrik <em>datasheet</em>.</li><li>Koreksi tegangan kerja bila arus operasi I_Z berbeda dari I_ZT menggunakan kemiringan 1/Z_ZT.</li><li>Periksa apakah pengukuran I_ZT pabrik memakai uji pulsa (tanpa <em>self-heating</em>) atau kondisi DC tunak.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dioda 1N4733A memiliki V_Z = 5,1 V pada I_ZT = 49 mA dengan Z_ZT ≤ 7 Ω. Jika dijalankan pada I_Z = 20 mA (selisih −29 mA), estimasi pergeseran linier terhadap titik uji adalah ΔV_Z ≈ −0,029 × 7 = −0,203 V (sekitar 4,90 V sebelum memperhitungkan kelengkungan lutut dan suhu). Latihan: Jika dijalankan pada 60 mA, berapa perkiraan tegangan naiknya akibat Z_ZT? [Jawaban: (0,060 − 0,049) × 7 = +0,077 V, sekitar 5,18 V].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengujian produksi massal otomatis (ATE).</p>

  <h4>Keterkaitan</h4>
  <p>Berhubungan langsung dengan model <em>piecewise-linear</em> pada Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap tegangan 5,1 V pada <em>datasheet</em> 1N4733A akan tercapai persis pada arus 1 mA maupun 100 mA.</p>

  </details>

  <details>
  <summary><h3>D. Arus Balik Maksimum I_ZM dan Batas Daya P_tot</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas batas energi lonjakan pulsa tunggal non-repetitif I_ZSM secara mendalam (dibahas terpisah di Bab 15).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan batas aman operasi atas arus Zener maksimum I_ZM dari rating disipasi daya paket dan suhu ambien.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Arus maksimum kontinu I_ZM ditentukan oleh I_ZM ≈ P_tot / V_Z(max).</li>
<li>Pada 1N4733A (1 W, 5,1 V), <em>datasheet</em> Vishay mencatat I_ZM = 178 mA (dengan asumsi pendinginan standar <em>datasheet</em>).</li>
<li>Melebihi I_ZM menyebabkan pemanasan berlebih, pergeseran permanen V_Z, hingga pelelehan sambungan (<em>short circuit</em>).</li>
<li>Sumber: <a href="https://www.vishay.com/docs/85816/1n4728a.pdf">Vishay 1N4728A–1N4761A Zener Diodes Datasheet (Doc 85816)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>I_ZM adalah arus balik kontinu tertinggi yang diizinkan pada suhu referensi tertentu tanpa melampaui suhu sambungan maksimum T_j(max).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Hitung daya maksimum yang boleh didisipasi pada suhu ambien kerja aktual dengan kurva <em>derating</em>.</li><li>Bagi daya efektif P_tot(T_A) dengan V_Z(max) untuk memperoleh I_ZM(eff).</li><li>Jaga arus Zener saat kondisi tanpa beban (I_load = 0) dan V_in(max) tetap ≤ 0,6 · I_ZM(eff) sebagai margin keamanan.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dioda 1N4733A memiliki I_ZM = 178 mA pada spesifikasi <em>datasheet</em> (T_L = 50 °C / 1 W). Pada V_Z = 5,1 V, daya saat 178 mA adalah P = 5,1 × 0,178 = 0,908 W. Jika perancang membatasi I_Z(max) ≤ 100 mA, daya puncak hanya 0,51 W (margin aman ~49%). Latihan: Mengapa I_ZM dihitung memakai V_Z(max) bukan V_Z(min)? [Jawaban: Karena nilai V_Z(max) menghasilkan disipasi daya P = V_Z · I_Z tertinggi untuk arus tertentu sehingga menghasilkan batas arus I_ZM paling konservatif].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas batas energi lonjakan pulsa tunggal non-repetitif I_ZSM secara mendalam (dibahas terpisah di Bab 15).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi batas atas perancangan resistor seri R_S di Bab 6 dan manajemen termal di Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengoperasikan dioda Zener tepat pada 100% rating I_ZM di dalam kotak tertutup bersuhu tinggi tanpa <em>derating</em>.</p>

  </details>

  <details>
  <summary><h3>E. Metode Garis Beban Grafis untuk Titik Kerja Q</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas analisis garis beban AC sinyal besar.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menemukan titik operasi statis Q = (I_ZQ, V_ZQ) dengan memotongkan kurva karakteristik I-V Zener terhadap garis beban resistor seri.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Persamaan rangkaian loop luar: V_in = I_Z · R_S + V_Z (pada kondisi tanpa beban paralel).</li>
<li>Titik potong sumbu tegangan adalah V_Z = V_in (saat I_Z = 0); titik potong sumbu arus adalah I_Z = V_in / R_S (saat V_Z = 0).</li>
<li>Jika ada beban paralel R_L, gunakan tegangan dan resistansi Thevenin (V_TH, R_TH) sebelum menggambar garis beban.</li>
<li>Sumber: <a href="https://www.onsemi.com/pub/collateral/hbd854-d.pdf">onsemi HBD854/D Zener &amp; TVS Design Handbook</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Garis beban (<em>load line</em>) adalah lokus linier pasangan (V_Z, I_Z) yang memenuhi hukum tegangan Kirchhoff (KVL) pada sumber dan jaringan resistor eksternal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tentukan pasangan (V_TH, R_TH) melihat dari terminal katoda-anoda dioda Zener.</li><li>Gambar garis lurus dari (0, V_TH) ke (V_TH/R_TH, 0) pada grafik I-V.</li><li>Baca titik perpotongan Q = (V_ZQ, I_ZQ) untuk mengecek apakah berada di antara I_ZK dan I_ZM.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sumber V_in = 12 V, resistor seri R_S = 220 Ω, tanpa beban (I_load = 0). Titik potong garis beban adalah (12 V, 0 mA) dan (0 V, 54,5 mA). Jika kurva Zener memotong dekat V_Z = 5,1 V, maka arus titik Q adalah I_ZQ = (12 − 5,1) / 220 = 31,4 mA. Latihan: Apa yang terjadi pada titik Q jika beban paralel R_L = 470 Ω dipasang? [Jawaban: V_TH = 12 × 470/(220+470) = 8,17 V dan R_TH = 220∥470 = 149,8 Ω; arus Zener turun menjadi (8,17 − 5,1)/149,8 = 20,5 mA].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis garis beban AC sinyal besar.</p>

  <h4>Keterkaitan</h4>
  <p>Mendasari analisis model ekuivalen Thevenin pada Bab 4 dan regulator shunt pada Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggambar garis beban menggunakan V_in langsung padahal terdapat beban paralel R_L yang menurunkan tegangan Thevenin.</p>

  </details>

</details>


<details>
<summary><h2>Bab 4: Model Ekuivalen Dioda Zener: Ideal, Piecewise-Linear, dan Sinyal Kecil</h2></summary>

<p><strong>Catatan:</strong> Memilih tingkat kerumitan model matematis dioda Zener yang tepat mulai dari perkiraan cepat tangan hingga analisis riak AC sinyal kecil.</p>


  <details>
  <summary><h3>A. Model Zener Ideal (Sumber Tegangan Konstan)</h3></summary>
  <p><strong>Catatan:</strong> Tidak memperhitungkan impedansi dinamis Z_ZT maupun perubahan suhu.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan pendekatan orde pertama V_Z konstan untuk menghitung arus bias cepat dan mengecek apakah dioda aktif berkonduksi.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Model ideal mengganti dioda Zener di daerah breakdown dengan sumber tegangan DC sempurna bernilai V_Z (Z_Z = 0 Ω).</li>
<li>Sangat cepat untuk menghitung titik kerja awal dan menguji kondisi I_Z &gt; 0 (aktif) atau I_Z = 0 (mati/cut-off).</li>
<li>Keterbatasan utama: tidak mampu memprediksi regulasi garis (<em>line regulation</em>) maupun regulasi beban (<em>load regulation</em>).</li>
<li>Sumber: <a href="https://www.onsemi.com/pub/collateral/hbd854-d.pdf">onsemi HBD854/D Zener &amp; TVS Design Handbook</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Model ideal: V_out = V_Z untuk semua I_Z &gt; 0 pada daerah breakdown; jika tegangan terbuka V_TH &lt; V_Z, dioda dianggap rangkaian terbuka (I_Z = 0).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Hitung tegangan terbuka V_TH = V_in · R_L / (R_S + R_L) dengan dioda dilepas.</li><li>Jika V_TH &lt; V_Z, dioda mati dan V_out = V_TH.</li><li>Jika V_TH ≥ V_Z, kunci V_out = V_Z dan hitung I_Z = (V_in − V_Z)/R_S − V_Z/R_L.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: V_in = 10 V, R_S = 100 Ω, R_L = 100 Ω, Zener ideal 5,1 V. Tegangan terbuka V_TH = 10 × 100/200 = 5,0 V. Karena 5,0 V &lt; 5,1 V, dioda tidak masuk breakdown sehingga V_out = 5,0 V (bukan 5,1 V!). Latihan: Berapa nilai R_L minimum agar Zener ideal 5,1 V mulai aktif? [Jawaban: R_L(min) = R_S · V_Z/(V_in − V_Z) = 100 × 5,1/4,9 = 104,1 Ω].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memperhitungkan impedansi dinamis Z_ZT maupun perubahan suhu.</p>

  <h4>Keterkaitan</h4>
  <p>Diperluas dengan resistor seri r_z pada Subbab 4.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menetapkan V_out = V_Z tanpa terlebih dahulu memverifikasi apakah V_TH melampaui V_Z.</p>

  </details>

  <details>
  <summary><h3>B. Model Piecewise-Linear (V_Z0 Seri r_z)</h3></summary>
  <p><strong>Catatan:</strong> Akurasi menurun jika I_Z turun jauh ke daerah lutut melengkung (&lt;I_ZK).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memodelkan kemiringan kurva breakdown dengan sumber tegangan ekstrapolasi V_Z0 yang diserikan dengan resistansi dinamis r_z.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Persamaan karakteristik linier: V_Z = V_Z0 + I_Z · r_z, dengan V_Z0 adalah perpotongan garis singgung kurva dengan sumbu tegangan pada I_Z = 0.</li>
<li>Perhatikan bahwa V_Z0 selalu sedikit lebih kecil daripada V_Z nominal pada I_ZT: V_Z0 = V_Z(nom) − I_ZT · r_z.</li>
<li>Model ini langsung memprediksi perubahan tegangan akibat variasi arus Zener maupun arus beban.</li>
<li>Sumber: <a href="https://www.vishay.com/docs/85816/1n4728a.pdf">Vishay 1N4728A–1N4761A Zener Diodes Datasheet (Doc 85816)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>V_Z0 menyatakan tegangan lutut ekstrapolasi linier (knee intercept voltage), sedangkan r_z = ΔV_Z / ΔI_Z menyatakan resistansi dinamis di sekitar titik kerja I_ZT.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Baca V_Z, I_ZT, dan Z_ZT (= r_z) dari <em>datasheet</em>.</li><li>Hitung V_Z0 = V_Z − I_ZT · r_z.</li><li>Terapkan KVL/KCL pada rangkaian dengan sumber V_Z0 seri r_z untuk mendapatkan V_out dan I_Z yang jauh lebih akurat.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 1N4733A memiliki V_Z = 5,1 V pada I_ZT = 49 mA dan r_z = 7 Ω. Maka V_Z0 = 5,1 − (0,049 × 7) = 4,757 V. Pada I_Z = 20 mA, tegangan aktual prediksi model adalah V_Z = 4,757 + (0,020 × 7) = 4,897 V. Latihan: Hitung V_Z0 untuk BZX84C5V1 (5,1 V, I_ZT = 5 mA, r_z = 60 Ω)! [Jawaban: V_Z0 = 5,1 − (0,005 × 60) = 4,80 V].</p>

  <h4>Batas Cakupan</h4>
  <p>Akurasi menurun jika I_Z turun jauh ke daerah lutut melengkung (&lt;I_ZK).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi model utama dalam analisis regulasi garis dan beban di Bab 6 dan Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyusun model dengan meletakkan V_Z nominal (5,1 V) seri r_z alih-alih V_Z0, sehingga hasil tegangan pada arus I_ZT menjadi terlalu tinggi.</p>

  </details>

  <details>
  <summary><h3>C. Model Sinyal Kecil AC (r_z) untuk Atenuasi Riak</h3></summary>
  <p><strong>Catatan:</strong> Tidak memperhitungkan kapasitansi sambungan C_j pada frekuensi tinggi (dibahas di Subbab 4.D).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis peredaman riak tegangan DC dan gangguan AC pada keluaran regulator menggunakan pembagi tegangan resistansi dinamis.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Dalam analisis sinyal kecil AC, sumber tegangan DC konstan (V_in(DC) dan V_Z0) dihubung-singkat (ground AC).</li>
<li>Rangkaian ekivalen AC menjadi pembagi tegangan antara R_S dan paralel (r_z ∥ R_L).</li>
<li>Faktor peredaman riak: v_out(ac) / v_in(ac) = (r_z ∥ R_L) / [R_S + (r_z ∥ R_L)] ≈ r_z / (R_S + r_z) jika R_L ≫ r_z.</li>
<li>Sumber: <a href="https://www.onsemi.com/pub/collateral/hbd854-d.pdf">onsemi HBD854/D Zener &amp; TVS Design Handbook</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio penolakan riak (<em>PSRR</em> / <em>ripple rejection</em>) dalam desibel diberikan oleh 20 · log₁₀(v_in(ac) / v_out(ac)).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Gambar rangkaian ekivalen AC dengan mematikan seluruh sumber DC.</li><li>Hitung impedansi paralel r_p = r_z ∥ R_L.</li><li>Tentukan amplitudo riak keluaran v_out(pp) = v_in(pp) · r_p / (R_S + r_p).</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Regulator 1N4733A (r_z = 7 Ω) dengan R_S = 220 Ω dan R_L = 1 kΩ menerima riak masukan v_in(pp) = 1,0 V. Nilai r_p = 7 ∥ 1000 = 6,95 Ω. Riak keluaran adalah v_out(pp) = 1,0 × 6,95 / (220 + 6,95) = 0,0306 V_pp (30,6 mV_pp), setara peredaman 30,3 dB. Latihan: Berapa riak keluaran jika dioda diganti BZX84C5V1 (r_z = 60 Ω)? [Jawaban: r_p = 56,6 Ω; v_out(pp) = 1,0 × 56,6/276,6 = 204,6 mV_pp, hanya ~13,8 dB].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memperhitungkan kapasitansi sambungan C_j pada frekuensi tinggi (dibahas di Subbab 4.D).</p>

  <h4>Keterkaitan</h4>
  <p>Mendasari teknik peredaman riak tambahan dengan kapasitor bypass di Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan fakta bahwa impedansi r_z jauh lebih tinggi pada arus bias kecil sehingga peredaman riak memburuk.</p>

  </details>

  <details>
  <summary><h3>D. Kapasitansi Sambungan (C_d) dan Perilaku Frekuensi Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas dioda varaktor khusus untuk penyetelan RF.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami efek kapasitansi deplesi C_d pada dioda Zener terhadap bandwidth regulator, distorsi sinyal <em>clipper</em>, dan penekanan transien cepat.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Dioda Zener berdaya besar memiliki luas penampang die besar dan doping berat sehingga kapasitansi sambungannya relatif besar (puluhan hingga ratusan pF).</li>
<li>Reaktansi kapasitif X_C = 1 / (2πfC_d) turun seiring frekuensi, sehingga pada frekuensi MHz sinyal AC langsung bocor menembus dioda meski belum mencapai V_Z.</li>
<li>Untuk aplikasi <em>clipper</em> frekuensi tinggi, kapasitansi Zener yang besar dapat membulatkan tepi pulsa tajam.</li>
<li>Sumber: <a href="https://ltwiki.org/files/SPICEdiodeModel.pdf">LTwiki The SPICE Diode Model</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>C_d(V_R) = C_j0 / (1 + V_R/V_j)^M adalah kapasitansi daerah deplesi yang berkurang seiring bertambahnya tegangan panjar balik V_R.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Periksa grafik atau nilai kapasitansi dioda C_d pada tegangan kerja tertentu di <em>datasheet</em>.</li><li>Hitung frekuensi potong RC parasitik f_c = 1 / (2π · R_S · C_d).</li><li>Pilih dioda sinyal kecil (atau kombinasikan dioda pemulihan cepat seri) bila menangani pulsa cepat.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dioda Zener berdaya 1 W memiliki C_d ≈ 150 pF pada V_R = 4 V dan dipakai sebagai <em>clipper</em> dengan resistor seri R_S = 10 kΩ. Frekuensi potong −3 dB adalah f_c = 1 / (2π × 10⁴ × 150 × 10⁻¹²) = 106 kHz. Sinyal di atas 100 kHz mulai teredam signifikan bahkan di bawah tegangan clipping! Latihan: Jika R_S diturunkan menjadi 1 kΩ, berapa frekuensi potong barunya? [Jawaban: f_c naik 10× menjadi 1,06 MHz].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas dioda varaktor khusus untuk penyetelan RF.</p>

  <h4>Keterkaitan</h4>
  <p>Berkaitan erat dengan pemilihan komponen <em>clipper</em> di Bab 13 dan parameter SPICE CJO di Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai dioda Zener 1 W untuk memotong pulsa logika SPI 10 MHz tanpa memperhitungkan pembebanan kapasitif ratusan pF.</p>

  </details>

  <details>
  <summary><h3>E. Pemilihan Model Berdasarkan Tujuan Analisis</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas pemodelan TCAD elemen hingga semikonduktor.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan kapan model ideal, <em>piecewise-linear</em>, sinyal kecil, atau SPICE penuh memberikan keseimbangan akurasi dan kecepatan terbaik.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Pengecekan cepat konsep/lab: model ideal cukup.</li>
<li>Perhitungan regulasi garis, regulasi beban, dan disipasi daya: model <em>piecewise-linear</em> (V_Z0, r_z).</li>
<li>Analisis riak catu daya dan kompensasi derau: model sinyal kecil AC ditambah kapasitansi bypass.</li>
<li>Analisis suhu ekstrem, transien cepat, dan nonlinieritas lutut: simulasi SPICE penuh.</li>
<li>Sumber: <a href="https://ltwiki.org/files/SPICEdiodeModel.pdf">LTwiki The SPICE Diode Model</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemilihan model yang tepat menghindari perhitungan rumit yang tidak perlu sekaligus mencegah kesalahan fatal akibat pengabaian impedansi dinamis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Definisikan metrik target (tegangan DC, ΔV_out terhadap beban, riak, atau kenaikan suhu).</li><li>Mulai dengan model ideal untuk memastikan dioda berada di daerah breakdown.</li><li>Tingkatkan ke <em>piecewise-linear</em> atau SPICE apabila toleransi error &lt;5% diperlukan.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menghitung variasi tegangan keluaran saat beban berubah dari 0 mA ke 20 mA wajib memakai model <em>piecewise-linear</em> karena model ideal menghasilkan ΔV_out = 0 V yang menyesatkan. Untuk 1N4733A (r_z = 7 Ω), perubahan sebenarnya sekitar ΔV_out ≈ −0,020 × 7 = −140 mV. Latihan: Kapan perancang perlu menyertakan model suhu SPICE? [Jawaban: Saat suhu ambien berubah lebar seperti −40 °C hingga +85 °C dan akurasi tegangan referensi sangat kritis].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemodelan TCAD elemen hingga semikonduktor.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan seluruh bab teori Bab 1–4 ke aplikasi praktis Bab 6–17.</p>

  <h4>Kesalahan umum</h4>
  <p>Memercayai keluaran simulasi dengan model ideal yang menampilkan riak 0 mV dan regulasi sempurna 0%.</p>

  </details>

</details>


<details>
<summary><h2>Bab 5: Koefisien Suhu, Impedansi Dinamis, dan Efek Pemanasan Mandiri</h2></summary>

<p><strong>Catatan:</strong> Mengukur pengaruh perubahan suhu ambien maupun pemanasan mandiri (<em>self-heating</em>) terhadap kestabilan tegangan referensi Zener.</p>


  <details>
  <summary><h3>A. Koefisien Suhu S_Z dalam mV/°C dan ppm/°C</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas rangkaian referensi bandgap sub-10 ppm/°C berbasis BJT.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengonversi dan membandingkan koefisien suhu absolut (mV/°C) dengan koefisien suhu relatif (ppm/°C) lintas nilai tegangan V_Z.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Koefisien suhu absolut: S_Z = ΔV_Z / ΔT_j (satuan mV/°C atau mV/K).</li>
<li>Koefisien suhu relatif: α_Z = (S_Z / V_Z) × 10⁶ (satuan ppm/°C).</li>
<li>Pada V_Z &lt; 5 V nilai S_Z negatif; di sekitar 5,1–5,6 V melintasi nol; di atas 6,2 V nilai S_Z positif.</li>
<li>Sumber: <a href="https://www.vishay.com/docs/86338/bzx84_series.pdf">Vishay BZX84 Series Small Signal Zener Diodes Datasheet (Doc 86338)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>α_Z (ppm/°C) memungkinkan perbandingan langsung stabilitas termal dioda Zener 3,3 V terhadap 12 V atau terhadap referensi bandgap IC (biasanya 10–50 ppm/°C).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Ambil nilai tipikal/maksimum S_Z dari <em>datasheet</em>.</li><li>Konversi ke satuan ppm/°C memakai α_Z = (S_Z(V/°C) / V_Z) × 10⁶.</li><li>Hitung deviasi tegangan total ΔV_Z = S_Z · ΔT_j pada rentang suhu operasi terburuk.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dioda Zener 12 V dengan S_Z = +7,2 mV/°C memiliki koefisien suhu relatif α_Z = (0,0072 / 12) × 10⁶ = +600 ppm/°C. Jika suhu berubah ΔT_j = +50 °C, tegangan bergeser +360 mV (+3%). Latihan: Jika BZX84C5V1 memiliki S_Z = −1,0 mV/°C pada arus tertentu, berapa α_Z dalam ppm/°C? [Jawaban: (−0,001 / 5,1) × 10⁶ = −196 ppm/°C].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rangkaian referensi bandgap sub-10 ppm/°C berbasis BJT.</p>

  <h4>Keterkaitan</h4>
  <p>Terkait langsung dengan fisika <em>tunneling</em> vs avalanche pada Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan koefisien suhu mV/°C dengan persentase %/°C sehingga salah estimasi pergeseran tegangan 100 kali lipat.</p>

  </details>

  <details>
  <summary><h3>B. Ketergantungan Impedansi Dinamis (Z_ZT dan Z_ZK) terhadap Arus</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas ekstraksi impedansi frekuensi tinggi dengan Vector Network Analyzer.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis hubungan terbalik antara arus bias balik I_Z dengan impedansi dinamis diferensial dioda Zener.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Kurva impedansi Z_Z terhadap I_Z pada skala log-log menurun tajam saat I_Z naik dari daerah lutut ke daerah kerja nominal.</li>
<li>Pada BZX84C5V1: Z_ZK ≤ 480 Ω (pada 1 mA) turun menjadi Z_ZT ≤ 60 Ω (pada 5 mA).</li>
<li>Pada arus sangat tinggi, impedansi akhirnya dibatasi oleh resistansi seri bulk semikonduktor dan kawat kontak (R_S).</li>
<li>Sumber: <a href="https://www.digikey.com/en/products/detail/onsemi/1N5231B/977572">onsemi 1N5231B Single Zener Diode Specification (DigiKey)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Z_Z = dV_Z / dI_Z menyatakan resistansi kemiringan kurva pada suatu titik arus tertentu, berbeda dari resistansi statis DC R_Z(DC) = V_Z / I_Z.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Baca Z_ZK dan Z_ZT dari <em>datasheet</em> serta periksa grafik Z_Z vs I_Z bila tersedia.</li><li>Hindari beroperasi di daerah curam dekat I_ZK jika membutuhkan regulasi beban yang ketat.</li><li>Perhitungkan resistansi seri internal ketika merancang proteksi lonjakan arus.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dioda 1N5231B (5,1 V, 500 mW) memiliki Z_ZT ≤ 17 Ω pada I_ZT = 20 mA (resistansi statis DC = 5,1 / 0,020 = 255 Ω). Terlihat bahwa resistansi dinamis 15× lebih kecil daripada resistansi statis! Latihan: Mengapa regulasi tegangan dihitung memakai Z_ZT (17 Ω) bukan resistansi statis (255 Ω)? [Jawaban: Karena perubahan kecil arus hanya melihat kemiringan lokal kurva I-V, bukan rasio V/I total dari titik asal].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ekstraksi impedansi frekuensi tinggi dengan Vector Network Analyzer.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan perbedaan besar kinerja riak AC pada Bab 4 dan regulasi beban di Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan resistansi statis DC V_Z/I_Z ke dalam rumus regulasi beban atau atenuasi riak AC.</p>

  </details>

  <details>
  <summary><h3>C. Pemanasan Mandiri (Self-Heating) dan Kenaikan Suhu Sambungan</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas pemodelan transien termal RC (Foster/Cauer) penuh.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung kenaikan suhu sambungan T_j di atas suhu ambien T_A akibat disipasi daya DC P_Z = V_Z · I_Z.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Hubungan termal keadaan tunak: T_j = T_A + P_Z · R_θJA.</li>
<li>Nilai resistansi termal sambungan-ke-ambien bergantung paket: BZX55 (DO-35) sekitar 300 K/W; 1N4733A (DO-41 dengan kaki standar) lebih rendah.</li>
<li>Pemanasan mandiri mengubah tegangan referensi saat rangkaian baru dinyalakan (<em>warm-up drift</em>).</li>
<li>Sumber: <a href="https://www.vishay.com/docs/85604/bzx55.pdf">Vishay BZX55-Series Zener Diodes Datasheet (Doc 85604)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Self-heating</em> adalah peningkatan suhu internal die semikonduktor yang disebabkan oleh daya listrik sendiri P_Z = V_Z · I_Z, menyebabkan pergeseran V_Z seiring waktu hingga kesetimbangan termal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Hitung daya disipasi Zener P_Z = V_Z · I_Z pada kondisi arus tunak.</li><li>Kalikan dengan R_θJA untuk mendapatkan ΔT_j.</li><li>Kalikan ΔT_j dengan koefisien suhu S_Z untuk memperkirakan <em>warm-up drift</em> ΔV_Z.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dioda BZX55C5V1 (R_θJA = 300 K/W) dioperasikan pada V_Z = 5,1 V dan I_Z = 20 mA sehingga P_Z = 0,102 W. Kenaikan suhu die adalah ΔT_j = 0,102 × 300 = 30,6 °C (T_j = 55,6 °C pada T_A = 25 °C). Jika S_Z = +2 mV/°C, tegangan bergeser +61 mV setelah stabil termal. Latihan: Berapa ΔT_j jika arus bias diturunkan ke 5 mA? [Jawaban: P_Z = 25,5 mW; ΔT_j = 0,0255 × 300 = 7,65 °C].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemodelan transien termal RC (Foster/Cauer) penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Berkaitan erat dengan pemilihan paket dan <em>derating</em> daya pada Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengukur tegangan referensi Zener segera setelah suplai menyala lalu mengira nilai tersebut tidak akan bergeser saat suhu komponen naik.</p>

  </details>

  <details>
  <summary><h3>D. Kompensasi Suhu Menggunakan Dioda Silikon Seri</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas pembuatan chip referensi terkubur (buried Zener) seperti LM399 atau LTZ1000.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memanfaatkan koefisien suhu negatif dioda PN biasa (~−2 mV/°C) untuk membatalkan koefisien suhu positif dioda avalanche (&gt;6 V).</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Sambungan PN terpanjar maju (seperti 1N4148 atau persimpangan forward Zener kedua) memiliki S_F ≈ −2,0 mV/°C.</li>
<li>Menyambung seri dioda avalanche 6,2–8,2 V (S_Z positif) dengan 1 atau 2 dioda silikon maju menghasilkan tegangan total dengan koefisien suhu sangat rendah.</li>
<li>Prinsip ini adalah dasar dari dioda referensi terkompensasi suhu (temperature-compensated Zener reference, seri 1N821–1N829).</li>
<li>Sumber: <a href="https://www.onsemi.com/pub/collateral/hbd854-d.pdf">onsemi HBD854/D Zener &amp; TVS Design Handbook</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Total koefisien suhu rangkaian seri: S_total = S_Z(reverse) + N · S_F(forward), dengan N jumlah sambungan terpanjar maju yang dipasang seri.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Pilih dioda Zener dengan S_Z mendekati +2,0 mV/°C (umumnya V_Z = 6,2 V atau 6,8 V).</li><li>Pasang 1 dioda silikon maju seri (S_F ≈ −2,0 mV/°C) dan ikat secara termal agar suhunya sama.</li><li>Tegangan referensi total menjadi V_ref ≈ V_Z + V_F (sekitar 6,9 V) dengan S_total mendekati nol.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dioda Zener 6,2 V (S_Z = +2,1 mV/°C) dipasang seri dengan 1 dioda 1N4148 maju (V_F = 0,65 V, S_F = −2,0 mV/°C). Tegangan keluaran V_ref = 6,85 V dengan koefisien suhu bersih S_total = +2,1 − 2,0 = +0,1 mV/°C (setara 14,6 ppm/°C!). Latihan: Apa syarat fisik wajib agar kompensasi ini berhasil di PCB? [Jawaban: Kedua dioda harus terkopel termal sangat rapat sehingga selalu berada pada suhu ΔT yang identik].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembuatan chip referensi terkubur (buried Zener) seperti LM399 atau LTZ1000.</p>

  <h4>Keterkaitan</h4>
  <p>Diaplikasikan secara praktis dalam rangkaian referensi tegangan di Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menempatkan dioda kompensasi jauh dari dioda Zener di PCB sehingga gradien suhu merusak pembatalan koefisien suhu.</p>

  </details>

  <details>
  <summary><h3>E. Kurva Derating Daya terhadap Suhu Ambien</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas pendinginan aktif berbasis kipas atau heatsink alumunium ekstrusi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membaca dan menghitung batas daya maksimum yang masih boleh didisipasi dioda Zener pada suhu ambien di atas suhu referensi <em>datasheet</em>.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Rating daya penuh (misalnya 1 W pada 1N4733A atau 500 mW pada BZX55) hanya berlaku sampai suhu referensi T_0 (umumnya 25 °C atau 50 °C).</li>
<li>Di atas T_0, daya turun linier hingga nol pada suhu sambungan maksimum T_j(max) (umumnya 175 °C atau 200 °C).</li>
<li>Faktor <em>derating</em> = P_tot(T_0) / (T_j(max) − T_0) dalam mW/°C.</li>
<li>Sumber: <a href="https://www.vishay.com/docs/85604/bzx55.pdf">Vishay BZX55-Series Zener Diodes Datasheet (Doc 85604)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>P_max(T_A) = P_tot(T_0) × [(T_j(max) − T_A) / (T_j(max) − T_0)] untuk T_A &gt; T_0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Ambil nilai P_tot(T_0), T_0, dan T_j(max) dari tabel Absolute Maximum Ratings <em>datasheet</em>.</li><li>Hitung daya yang diizinkan pada suhu ambien terburuk di dalam casing produk.</li><li>Pastikan daya operasi aktual P_Z(max) ≤ 0,7 × P_max(T_A) untuk keandalan jangka panjang.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dioda BZX55 memiliki P_tot = 500 mW pada T_A = 25 °C dan T_j(max) = 175 °C (<em>derating</em> = 500 / 150 = 3,33 mW/°C). Pada suhu ambien T_A = 75 °C, daya maksimum yang diizinkan adalah P_max(75) = 500 − (3,33 × 50) = 333,5 mW. Latihan: Berapa daya aman dengan margin 70% pada suhu tersebut? [Jawaban: 0,7 × 333,5 = 233,5 mW].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pendinginan aktif berbasis kipas atau heatsink alumunium ekstrusi.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung langsung ke studi keandalan termal pada Bab 10 dan Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap dioda 500 mW tetap aman mendisipasi 500 mW di dalam kotak adaptor tertutup bersuhu 80 °C.</p>

  </details>

</details>


<details>
<summary><h2>Bab 6: Perancangan Regulator Tegangan Shunt Zener Dasar</h2></summary>

<p><strong>Catatan:</strong> Menurunkan rumus perhitungan resistor seri R_S, batas arus kerja, dan disipasi daya untuk regulator shunt Zener sederhana.</p>


  <details>
  <summary><h3>A. Arsitektur dan Persamaan Dasar Regulator Shunt</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas regulator seri berbasis transistor pass (dibahas di Bab 10).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun persamaan arus dan tegangan utama pada rangkaian sumber V_in, resistor seri R_S, dioda Zener shunt, dan beban paralel R_L.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Hukum arus Kirchhoff (KCL) pada node keluaran: I_S = I_Z + I_load.</li>
<li>Arus total dari sumber: I_S = (V_in − V_Z) / R_S.</li>
<li>Peran resistor seri R_S adalah menyerap selisih tegangan (V_in − V_Z) sekaligus membatasi arus saat beban berubah.</li>
<li>Sumber: <a href="https://www.onsemi.com/pub/collateral/hbd854-d.pdf">onsemi HBD854/D Zener &amp; TVS Design Handbook</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Regulator shunt menjaga tegangan beban V_out ≈ V_Z dengan mengalihkan kelebihan arus yang tidak diserap beban ke jalur paralel dioda Zener.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tentukan tegangan masukan nominal V_in, tegangan target V_Z, dan arus beban nominal I_load.</li><li>Pilih arus Zener nominal I_Z(nom) di dekat titik I_ZT <em>datasheet</em> (atau minimal 10%–20% dari arus beban bila memungkinkan).</li><li>Hitung nilai resistor seri R_S = (V_in − V_Z) / (I_Z(nom) + I_load).</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: V_in = 12 V, V_Z = 5,1 V (1N5231B), I_load = 15 mA, target I_Z = 15 mA. Total arus I_S = 30 mA. Resistor seri R_S = (12 − 5,1) / 0,030 = 230 Ω (pilih nilai standar E24 terdekat 220 Ω atau 240 Ω). Latihan: Jika dipilih R_S = 220 Ω, berapa arus I_Z aktual saat beban 15 mA? [Jawaban: I_S = 6,9/220 = 31,4 mA; I_Z = 31,4 − 15 = 16,4 mA].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas regulator seri berbasis transistor pass (dibahas di Bab 10).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi perhitungan batas <em>worst-case</em> di Subbab 6.B–6.D dan Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memasang resistor seri R_S sehingga dioda Zener terhubung langsung melintasi sumber tegangan dan langsung terbakar.</p>

  </details>

  <details>
  <summary><h3>B. Menentukan Batas Atas R_S untuk Kondisi Terburuk Arus Minimum</h3></summary>
  <p><strong>Catatan:</strong> Toleransi nilai resistor belum dimasukkan (dibahas mendalam di Bab 7).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung nilai maksimum resistor seri R_S(max) agar dioda Zener tidak keluar dari daerah breakdown saat tegangan masukan terendah dan beban terberat.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Kondisi terburuk arus Zener minimum terjadi ketika V_in = V_in(min) dan I_load = I_load(max).</li>
<li>Arus Zener minimum wajib memenuhi I_Z(min) ≥ I_ZK (margin praktik minimal 2–5 mA untuk dioda 500 mW).</li>
<li>Rumus batas atas: R_S(max) = [V_in(min) − V_Z] / [I_load(max) + I_Z(min)].</li>
<li>Sumber: <a href="https://www.onsemi.com/pub/collateral/hbd854-d.pdf">onsemi HBD854/D Zener &amp; TVS Design Handbook</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>R_S(max) adalah nilai resistansi seri terbesar yang masih mampu memasok arus beban maksimum sekaligus mempertahankan dioda di atas arus lutut I_Z(min).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tetapkan V_in(min) termasuk penurunan tegangan akibat riak kapasitor filter.</li><li>Tetapkan I_load(max) dan target arus lutut aman I_Z(min).</li><li>Hitung R_S(max) menggunakan pembilang V_in(min) − V_Z(max) untuk analisis lebih konservatif.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: V_in berkisar 10–14 V, beban 5–20 mA, Zener 5,1 V dengan target I_Z(min) = 5 mA. Maka R_S(max) = (10 − 5,1) / (0,020 + 0,005) = 4,9 / 0,025 = 196 Ω. Latihan: Apa yang terjadi jika perancang memakai resistor 220 Ω? [Jawaban: Pada V_in = 10 V dan I_load = 20 mA, I_S hanya 4,9/220 = 22,3 mA sehingga I_Z turun ke 2,3 mA yang berada di bawah target 5 mA].</p>

  <h4>Batas Cakupan</h4>
  <p>Toleransi nilai resistor belum dimasukkan (dibahas mendalam di Bab 7).</p>

  <h4>Keterkaitan</h4>
  <p>Berpasangan langsung dengan perhitungan batas bawah R_S(min) pada Subbab 6.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan V_in nominal bukannya V_in(min) (termasuk lembah riak) saat menghitung R_S(max).</p>

  </details>

  <details>
  <summary><h3>C. Menentukan Batas Bawah R_S untuk Keamanan Arus Maksimum</h3></summary>
  <p><strong>Catatan:</strong> Tidak mencakup proteksi lonjakan transien kilat atau surge.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung nilai minimum resistor seri R_S(min) agar dioda Zener tidak melampaui batas arus maksimum I_ZM saat tegangan masukan tertinggi dan beban terlepas.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Kondisi terburuk arus Zener maksimum terjadi ketika V_in = V_in(max) dan I_load = I_load(min) (seringkali 0 mA saat beban dilepas).</li>
<li>Gunakan batas arus aman I_Z(max) ≤ I_ZM (lebih baik 60%–70% dari I_ZM untuk margin termal).</li>
<li>Rumus batas bawah: R_S(min) = [V_in(max) − V_Z] / [I_load(min) + I_Z(max)].</li>
<li>Sumber: <a href="https://www.digikey.com/en/products/detail/onsemi/1N5231B/977572">onsemi 1N5231B Single Zener Diode Specification (DigiKey)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>R_S(min) adalah resistansi seri terkecil yang mencegah kerusakan termal dioda Zener ketika seluruh arus sumber mengalir ke dalam dioda.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tetapkan V_in(max) (termasuk lonjakan regulasi adaptor tanpa beban).</li><li>Gunakan I_load(min) = 0 mA bila beban mungkin dicabut saat suplai aktif.</li><li>Hitung R_S(min) dan pastikan jendela layak R_S(min) ≤ R_S ≤ R_S(max) memang ada.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Melanjutkan contoh sebelumnya (V_in = 10–14 V, V_Z = 5,1 V, I_load(min) = 0 mA), dipakai 1N5231B (500 mW, batas aman P_Z ≤ 350 mW → I_Z(max) ≈ 68 mA). Maka R_S(min) = (14 − 5,1) / 0,068 = 130,9 Ω. Jadi rentang aman adalah 131 Ω ≤ R_S ≤ 196 Ω; pilih nilai standar E24 <strong>150 Ω</strong> atau <strong>180 Ω</strong>. Latihan: Berapa disipasi daya Zener jika R_S = 150 Ω pada V_in = 14 V dan beban nol? [Jawaban: I_Z = 8,9/150 = 59,3 mA; P_Z = 5,1 × 0,0593 = 0,303 W].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup proteksi lonjakan transien kilat atau surge.</p>

  <h4>Keterkaitan</h4>
  <p>Dilengkapi perhitungan disipasi daya resistor R_S pada Subbab 6.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan skenario beban terlepas (I_load = 0 mA) sehingga dioda Zener terbakar ketika konektor beban dicabut.</p>

  </details>

  <details>
  <summary><h3>D. Disipasi Daya dan Pemilihan Rating Resistor Seri R_S</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas kalkulasi <em>derating</em> suhu resistor film logam di atas 70 °C.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung panas maksimum yang harus dibuang resistor seri R_S pada tegangan masukan tertinggi dan memilih rating watt yang aman.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Daya resistor seri: P_RS = (V_in(max) − V_Z)² / R_S = I_S(max)² · R_S.</li>
<li>Pada regulator shunt, disipasi daya R_S hampir selalu jauh lebih besar daripada disipasi daya Zener saat V_in &gt; 2·V_Z.</li>
<li>Aturan praktis desain: pilih rating daya resistor minimal 2× dari daya kontinu terburuk.</li>
<li>Sumber: <a href="https://www.onsemi.com/pub/collateral/hbd854-d.pdf">onsemi HBD854/D Zener &amp; TVS Design Handbook</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>P_RS(max) adalah daya termal maksimum pada resistor seri yang terjadi saat V_in = V_in(max) atau saat terjadi hubung singkat tak disengaja pada terminal keluaran (P_short = V_in(max)² / R_S).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Hitung daya operasi normal terburuk P_RS = (V_in(max) − V_Z)² / R_S.</li><li>Periksa apakah perlu bertahan pada kondisi keluaran hubung singkat: P_short = V_in(max)² / R_S.</li><li>Pilih paket resistor (¼ W, ½ W, 1 W, atau 2 W) dengan margin <em>derating</em> ≥ 2×.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: V_in(max) = 14 V, V_Z = 5,1 V, R_S = 150 Ω. Daya operasi normal P_RS = (14 − 5,1)² / 150 = 79,21 / 150 = 0,528 W! Resistor ¼ W atau ½ W akan cepat hangus; harus dipilih resistor minimal <strong>1 W</strong> (atau dua resistor 300 Ω / 0,5 W paralel). Latihan: Berapa daya jika beban mengalami hubung singkat ke ground? [Jawaban: P_short = 14² / 150 = 1,31 W].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kalkulasi <em>derating</em> suhu resistor film logam di atas 70 °C.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan batas arus Bab 6 ke studi kegagalan komponen di Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai resistor axial standar ¼ W pada regulator Zener 12 V ke 5,1 V berarus 50 mA sehingga resistor gosong dan putus.</p>

  </details>

  <details>
  <summary><h3>E. Kapan Rentang R_S Tidak Mempunyai Solusi (Infeasible Design)</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas regulator switching buck efisiensi tinggi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali kondisi ketika R_S(min) &gt; R_S(max) dan menerapkan solusi rekayasa pengganti yang tepat.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Jika variasi V_in sangat lebar atau variasi arus beban terlalu besar, nilai R_S(min) bisa melampaui R_S(max).</li>
<li>Tidak ada satu pun nilai resistor tetap yang mampu menjaga Zener tetap di atas I_ZK sekaligus di bawah I_ZM.</li>
<li>Solusi praktis: naikkan rating daya Zener (misalnya dari 500 mW ke 1 W/5 W), ganti R_S dengan sumber arus konstan, atau gunakan LDO/regulator seri.</li>
<li>Sumber: <a href="https://www.onsemi.com/pub/collateral/hbd854-d.pdf">onsemi HBD854/D Zener &amp; TVS Design Handbook</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketidaklayakan desain (infeasible window) terjadi ketika kebutuhan selisih arus ΔI_load + I_Z(min) terlalu besar bagi batas daya paket Zener untuk rentang V_in yang diminta.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Bandingkan nilai R_S(min) dan R_S(max) setelah selesai menghitung keduanya.</li><li>Jika R_S(min) &gt; R_S(max), hitung ulang menggunakan dioda Zener berdaya lebih tinggi atau sumber arus JFET/BJT.</li><li>Evaluasi penggunaan LDO seri (seperti 7805/LM1117) apabila arus beban &gt;30 mA.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Suplai 9–18 V, beban 0–50 mA, Zener 5,1 V (500 mW, I_Z(max) = 68 mA, I_Z(min) = 5 mA). R_S(max) = (9 − 5,1)/(0,050 + 0,005) = 70,9 Ω, sedangkan R_S(min) = (18 − 5,1)/0,068 = 189,7 Ω. Karena 189,7 Ω &gt; 70,9 Ω, <strong>tidak ada solusi resistor!</strong> Mengganti ke 1N4733A (1 W, I_Z(max) = 150 mA) menurunkan R_S(min) menjadi 86 Ω, masih &gt;70,9 Ω — artinya wajib beralih ke regulator seri transistor atau LDO. Latihan: Mengapa sumber arus konstan menyelesaikan masalah variasi V_in lebar? [Jawaban: Karena arus total I_S dibuat tetap tidak bergantung pada perubahan V_in].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas regulator switching buck efisiensi tinggi.</p>

  <h4>Keterkaitan</h4>
  <p>Mendorong pembaca ke arsitektur sumber arus dan <em>emitter follower</em> pada Bab 9–10.</p>

  <h4>Kesalahan umum</h4>
  <p>Memaksa mencari nilai resistor di luar rentang layak dan berharap komponen 'cukup tahan'.</p>

  </details>

</details>


<details>
<summary><h2>Bab 7: Analisis Regulasi Garis, Regulasi Beban, dan Worst-Case</h2></summary>

<p><strong>Catatan:</strong> Mengukur performa kestabilan tegangan keluaran regulator Zener terhadap perubahan tegangan masukan, perubahan beban, dan toleransi komponen.</p>


  <details>
  <summary><h3>A. Regulasi Garis (Line Regulation)</h3></summary>
  <p><strong>Catatan:</strong> Belum memasukkan pergeseran suhu akibat pemanasan mandiri.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung seberapa besar tegangan keluaran berubah ketika tegangan masukan V_in berfluktuasi pada arus beban tetap.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Rumus regulasi garis: LineReg = ΔV_out / ΔV_in = (r_z ∥ R_L) / [R_S + (r_z ∥ R_L)].</li>
<li>Sering dinyatakan dalam satuan mV/V atau persen per volt perubahan masukan.</li>
<li>Semakin kecil perbandingan r_z / R_S, semakin baik kemampuan regulator menolak variasi V_in.</li>
<li>Sumber: <a href="https://www.vishay.com/docs/85816/1n4728a.pdf">Vishay 1N4728A–1N4761A Zener Diodes Datasheet (Doc 85816)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Line regulation</em> adalah rasio perubahan tegangan keluaran ΔV_out terhadap perubahan tegangan masukan ΔV_in pada kondisi arus beban dan suhu konstan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Gunakan model sinyal kecil AC dengan impedansi paralel r_p = r_z ∥ R_L.</li><li>Hitung ΔV_out / ΔV_in = r_p / (R_S + r_p).</li><li>Kalikan dengan rentang ΔV_in = V_in(max) − V_in(min) untuk mendapatkan pergeseran tegangan DC total.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Regulator 1N4733A (r_z = 7 Ω), R_S = 150 Ω, R_L = 1 kΩ (r_p = 6,95 Ω). Regulasi garis adalah 6,95 / (150 + 6,95) = 0,0443 V/V (44,3 mV/V). Jika V_in naik dari 10 V ke 14 V (ΔV_in = 4 V), maka V_out naik sebesar 4 × 44,3 mV = +177,2 mV. Latihan: Jika r_z naik menjadi 20 Ω, berapa ΔV_out untuk ΔV_in = 4 V? [Jawaban: r_p = 19,6 Ω; rasio 19,6/169,6 = 0,1156 V/V; ΔV_out = +462 mV].</p>

  <h4>Batas Cakupan</h4>
  <p>Belum memasukkan pergeseran suhu akibat pemanasan mandiri.</p>

  <h4>Keterkaitan</h4>
  <p>Diterapkan kembali saat menghitung atenuasi riak pada Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Menilai performa regulasi garis hanya pada satu nilai V_in nominal tanpa menguji rentang minimum ke maksimum.</p>

  </details>

  <details>
  <summary><h3>B. Regulasi Beban (Load Regulation)</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas regulasi beban dinamis pada lonjakan arus berkecepatan tinggi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung penurunan tegangan keluaran saat arus beban berubah dari kondisi tanpa beban (no-load) ke beban penuh (full-load).</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Saat I_load meningkat sebesar ΔI_load, arus Zener berkurang hampir sebesar ΔI_load sehingga tegangan turun.</li>
<li>Impedansi keluaran regulator shunt: R_out = R_S ∥ r_z.</li>
<li>Persentase regulasi beban: %LoadReg = [(V_NL − V_FL) / V_FL] × 100%.</li>
<li>Sumber: <a href="https://www.onsemi.com/pub/collateral/hbd854-d.pdf">onsemi HBD854/D Zener &amp; TVS Design Handbook</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Load regulation</em> mengukur ketahanan tegangan keluaran terhadap perubahan arus yang ditarik oleh beban, yang dikendalikan langsung oleh impedansi paralel R_S ∥ r_z.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Hitung impedansi keluaran ekuivalen R_out = (R_S · r_z) / (R_S + r_z).</li><li>Hitung penurunan tegangan ΔV_out = −ΔI_load · R_out.</li><li>Nyatakan dalam satuan % atau mV/mA untuk mempermudah perbandingan dengan spesifikasi LDO.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Regulator 1N4733A (r_z = 7 Ω) dengan R_S = 150 Ω menyuplai beban dari 0 mA ke 30 mA. R_out = (150 × 7) / 157 = 6,69 Ω. Penurunan tegangan V_NL − V_FL = 0,030 × 6,69 = 0,201 V (201 mV). Jika V_FL = 5,0 V, maka %LoadReg = (0,201 / 5,0) × 100% = 4,02%. Latihan: Bandingkan jika memakai BZX84C5V1 (r_z = 60 Ω) pada R_S = 150 Ω untuk ΔI_load = 10 mA! [Jawaban: R_out = 42,9 Ω; ΔV_out = 429 mV].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas regulasi beban dinamis pada lonjakan arus berkecepatan tinggi.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan keterbatasan fundamental Zener shunt dibandingkan <em>emitter follower</em> pada Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap regulasi beban regulator Zener sekelas LDO modern (yang umumnya &lt;0,1%–0,5%).</p>

  </details>

  <details>
  <summary><h3>C. Pengaruh Toleransi Resistor Seri dan Tegangan Zener</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas analisis statistik Monte Carlo penuh.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memasukkan toleransi resistor (±1% atau ±5%) dan toleransi V_Z (±5%) ke dalam analisis titik kerja paling ekstrem.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Arus Zener minimum terjadi pada gabungan: V_in(min), R_S(max), V_Z(max), dan I_load(max).</li>
<li>Arus Zener maksimum terjadi pada gabungan: V_in(max), R_S(min), V_Z(min), dan I_load(min).</li>
<li>Daya Zener maksimum sering kali perlu diperiksa baik pada V_Z(min) maupun V_Z(max) tergantung seberapa dekat V_in ke V_Z.</li>
<li>Sumber: <a href="https://www.vishay.com/docs/86338/bzx84_series.pdf">Vishay BZX84 Series Small Signal Zener Diodes Datasheet (Doc 86338)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Analisis <em>worst-case</em> corner menguji kombinasi paling tidak menguntungkan dari seluruh toleransi komponen secara serentak untuk menjamin tidak ada kegagalan produksi massal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tuliskan batas min/max untuk V_in, R_S (termasuk toleransi), V_Z, dan I_load.</li><li>Hitung I_Z(min) = [V_in(min) − V_Z(max)] / R_S(max) − I_load(max).</li><li>Hitung I_Z(max) = [V_in(max) − V_Z(min)] / R_S(min) − I_load(min), lalu cek P_Z(max) = V_Z(max) · I_S(max) jika konservatif atau evaluasi fungsi P(V_Z) = V_Z(V_in − V_Z)/R_S.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: V_in = 12 V ±10% (10,8–13,2 V), R_S = 150 Ω ±5% (142,5–157,5 Ω), BZX84C5V1 (4,85–5,36 V), beban 0–10 mA. Arus minimum: I_Z(min) = (10,8 − 5,36)/157,5 − 0,010 = 0,0345 − 0,010 = 24,5 mA (aman). Arus maksimum: I_Z(max) = (13,2 − 4,85)/142,5 − 0 = 58,6 mA! Latihan: Jika P_tot BZX84C5V1 hanya 300 mW, apakah 58,6 mA pada 4,85 V aman? [Jawaban: P = 4,85 × 0,0586 = 284 mW — terlalu dekat batas 300 mW tanpa <em>derating</em>! Perlu naikkan R_S].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis statistik Monte Carlo penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi perancangan nominal di Bab 6 menjadi desain siap produksi.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan toleransi ±5% resistor seri saat menghitung batas termal puncak.</p>

  </details>

  <details>
  <summary><h3>D. Regulasi Kaskade Dua Tahap Zener (Pre-Regulator)</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas regulasi kaskade dengan preregulator switching.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Meningkatkan regulasi garis dan penolakan riak secara dramatis dengan menyambung dua tahap regulator shunt Zener secara berurutan.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Tahap pertama menurunkan V_in yang berfluktuasi lebar menjadi tegangan menengah V_Z1 yang jauh lebih stabil.</li>
<li>Tahap kedua mengambil masukan dari V_Z1 dan menghasilkan V_Z2 akhir dengan variasi sangat kecil.</li>
<li>Regulasi garis total menjadi hasil kali kedua tahap: (ΔV_out / ΔV_in)_total ≈ LineReg₁ × LineReg₂.</li>
<li>Sumber: <a href="https://www.onsemi.com/pub/collateral/hbd854-d.pdf">onsemi HBD854/D Zener &amp; TVS Design Handbook</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kaskade pra-regulator adalah penyambungan seri dua tahap regulator shunt (dengan V_Z1 &gt; V_Z2) untuk melipatgandakan penolakan variasi sumber dan riak.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Pilih V_Z1 kira-kira di tengah antara V_in(min) dan V_Z2 (contoh V_in = 24 V → V_Z1 = 12 V → V_Z2 = 5,1 V).</li><li>Rancang tahap kedua terlebih dahulu (R_S2, arus I_Z2, I_load).</li><li>Jadikan arus total tahap kedua sebagai arus beban konstan bagi tahap pertama saat menghitung R_S1.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tahap 1 memiliki regulasi garis 0,08 V/V dan tahap 2 memiliki regulasi garis 0,05 V/V. Regulasi garis total kaskade adalah 0,08 × 0,05 = 0,004 V/V (4 mV/V atau peningkatan 20× lipat!). Perubahan masukan sebesar 5 V hanya menggeser keluaran 20 mV. Latihan: Apa kelemahan utama metode kaskade dibanding satu tahap? [Jawaban: Efisiensi daya turun drastis dan membutuhkan disipasi panas lebih besar di tahap pertama].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas regulasi kaskade dengan preregulator switching.</p>

  <h4>Keterkaitan</h4>
  <p>Berhubungan dengan perancangan referensi tegangan presisi di Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih V_Z1 terlalu dekat ke V_Z2 sehingga jatuh tegangan pada R_S2 tidak cukup untuk arus bias tahap kedua.</p>

  </details>

  <details>
  <summary><h3>E. Evaluasi Efisiensi Daya dan Rugi Stand-By</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas konverter DC-DC efisiensi &gt;90%.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengukur persentase daya berguna yang diterima beban terhadap total daya yang ditarik dari sumber pada regulator shunt.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Daya masukan: P_in = V_in · I_S; daya beban: P_load = V_Z · I_load.</li>
<li>Rugi daya terbuang: P_loss = P_RS + P_Z = I_S²·R_S + V_Z·I_Z.</li>
<li>Efisiensi selalu paling tinggi saat arus beban maksimum (I_load = I_load(max)) dan anjlok ke 0% saat beban dilepas.</li>
<li>Sumber: <a href="https://www.onsemi.com/pub/collateral/hbd854-d.pdf">onsemi HBD854/D Zener &amp; TVS Design Handbook</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Efisiensi energi η = P_load / P_in adalah metrik utama untuk menentukan apakah regulator shunt layak dipakai pada perangkat bertenaga baterai.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Hitung P_in dan P_load pada beban tipikal maupun beban puncak.</li><li>Hitung η = (P_load / P_in) × 100%.</li><li>Bandingkan arus diam P_loss saat sleep mode terhadap target umur baterai.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Regulator shunt 12 V ke 5,1 V dengan R_S = 150 Ω (I_S = 46 mA) menyuplai beban 20 mA. P_in = 12 × 0,046 = 0,552 W; P_load = 5,1 × 0,020 = 0,102 W; efisiensi η = 18,5%. Saat beban tidur (1 mA), efisiensi turun menjadi 0,9%. Latihan: Apakah regulator shunt cocok untuk perangkat IoT bertenaga baterai koin CR2032? [Jawaban: Sama sekali tidak cocok karena arus diam puluhan mA akan menguras baterai koin dalam hitungan jam].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konverter DC-DC efisiensi &gt;90%.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pertimbangan efisiensi sebelum masuk ke Bab 8 (Referensi) dan Bab 10 (Buffer).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan fakta bahwa regulator shunt menarik arus konstan besar dari baterai bahkan ketika rangkaian beban sedang tidur.</p>

  </details>

</details>


<details>
<summary><h2>Bab 8: Dioda Zener sebagai Referensi Tegangan (Fokus 1N4733A 5,1 V)</h2></summary>

<p><strong>Catatan:</strong> Merancang rangkaian acuan tegangan stabil menggunakan 1N4733A 5,1 V dan 1N5231B untuk komparator, jembatan sensor, dan kalibrasi dasar.</p>


  <details>
  <summary><h3>A. Karakteristik Kunci 1N4733A (5,1 V, 1 W, DO-41)</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas IC referensi presisi terkalibrasi seperti ADR4550.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membaca dan memvalidasi seluruh spesifikasi inti dioda referensi 1N4733A dari <em>datasheet</em> resmi Vishay.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>V_Z nominal = 5,1 V (±5% pada I_ZT = 49 mA), Z_ZT ≤ 7 Ω.</li>
<li>Arus bocor I_R ≤ 10 µA pada V_R = 1 V; impedansi lutut Z_ZK ≤ 550 Ω pada I_ZK = 1 mA.</li>
<li>Arus maksimum kontinu I_ZM = 178 mA (dengan batas daya 1 W paket DO-41); arus lonjakan I_ZSM dicatat dalam tabel <em>datasheet</em>.</li>
<li>Sumber: <a href="https://www.vishay.com/docs/85816/1n4728a.pdf">Vishay 1N4728A–1N4761A Zener Diodes Datasheet (Doc 85816)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>1N4733A adalah dioda Zener 1 W kelas industri paling populer pada tegangan 5,1 V yang sering dijadikan referensi acuan praktikum maupun rangkaian proteksi daya menengah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Verifikasi tegangan uji, toleransi, dan arus I_ZT = 49 mA langsung dari dokumen Vishay 85816.</li><li>Bandingkan apakah kebutuhan aplikasi berada di arus sedang (10–49 mA) atau arus rendah (≤5 mA).</li><li>Jika ruang PCB sempit dan arus kecil, pertimbangkan varian SMD BZX84C5V1 atau axial kecil 1N5231B.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah modul ukur menggunakan 1N4733A pada arus 25 mA dari rel 15 V. Nilai resistor R_S = (15 − 5,1) / 0,025 = 396 Ω (pakai 390 Ω, 1 W). Disipasi dioda P_Z = 5,1 × 0,0254 = 129,5 mW (jauh di bawah 1 W sehingga efek <em>self-heating</em> sangat kecil). Latihan: Berapa disipasi panas pada resistor 390 Ω tersebut? [Jawaban: P_RS = 9,9² / 390 = 0,251 W; gunakan minimal 0,5 W atau 1 W].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas IC referensi presisi terkalibrasi seperti ADR4550.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi studi kasus komponen tunggal yang diuji ulang pada Bab 16 (<em>Datasheet</em>) dan Bab 18 (Lab).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap 1N4733A adalah komponen berdaya besar tanpa menyadari bahwa pada arus 49 mA saja disipasinya sudah 0,25 W.</p>

  </details>

  <details>
  <summary><h3>B. Penggunaan Referensi Zener pada Komparator dan Ambang Batas</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas desain Schmitt trigger aktif terperinci.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang jaringan acuan tegangan tetap pada pin pembalik op-amp atau komparator untuk deteksi undervoltage/overvoltage.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Masukan komparator menarik arus bias sangat kecil (nA hingga µA), sehingga beban terhadap dioda Zener nyaris nol.</li>
<li>Tegangan Zener 5,1 V dapat dibagi lagi memakai pembagi tegangan resistif presisi untuk membentuk ambang di bawah 5,1 V (misalnya 2,5 V atau 3,3 V).</li>
<li>Penambahan histeresis positif menjaga transisi keluaran tetap bersih dari derau sekitar titik ambang.</li>
<li>Sumber: <a href="https://www.vishay.com/docs/85816/1n4728a.pdf">Vishay 1N4728A–1N4761A Zener Diodes Datasheet (Doc 85816)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rangkaian referensi komparator adalah titik acuan stabil yang dibandingkan terhadap sinyal sensor atau tegangan baterai guna memicu keputusan logika tinggi/rendah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tentukan arus bias Zener yang stabil (misalnya 5–10 mA untuk 1N5231B atau 10–20 mA untuk 1N4733A).</li><li>Pasang pembagi tegangan dengan resistansi cukup tinggi agar arus pembagi &lt;1% dari arus Zener.</li><li>Tambahkan kapasitor decoupling 100 nF paralel terhadap dioda Zener untuk menekan derau frekuensi tinggi.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Referensi 1N4733A (5,1 V, I_Z = 15 mA) diberi pembagi R₁ = 10 kΩ dan R₂ = 10 kΩ menuju pin (−) komparator LM393. Arus pembagi hanya 5,1 / 20 kΩ = 0,255 mA (1,7% dari I_Z) sehingga tidak mengganggu titik kerja Zener, menghasilkan ambang tepat 2,55 V. Latihan: Berapa perubahan ambang komparator jika tegangan Zener bergeser +100 mV akibat suhu? [Jawaban: Tegangan ambang ikut bergeser +50 mV menjadi 2,60 V].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain Schmitt trigger aktif terperinci.</p>

  <h4>Keterkaitan</h4>
  <p>Berkaitan erat dengan pemilihan buffer op-amp pada Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang pembagi tegangan bernilai terlalu kecil (misalnya 100 Ω) pada node Zener sehingga menyerap arus bias dan menjatuhkan regulasi.</p>

  </details>

  <details>
  <summary><h3>C. Pembentukan Tegangan Referensi Simetris (±5,1 V)</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas pembuatan virtual ground dengan rail splitter IC.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang pasangan referensi positif dan negatif menggunakan dua buah dioda Zener dari suplai ganda (±12 V atau ±15 V).</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Untuk catu simetris ±V_in, pasang satu Zener dari rel +V_in ke ground dan satu lagi secara terbalik dari ground ke rel −V_in.</li>
<li>Kedua referensi bekerja independen terhadap ground sehingga beban asimetris di satu sisi tidak menggeser sisi lainnya.</li>
<li>Pencocokan pasangan (matching) V_Z dari batch produksi sama membantu memperkecil ketidakseimbangan magnitude tegangan.</li>
<li>Sumber: <a href="https://www.digikey.com/en/products/detail/onsemi/1N5231B/977572">onsemi 1N5231B Single Zener Diode Specification (DigiKey)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Referensi simetris menyediakan acuan bipolar (+V_ref dan −V_ref) untuk rangkaian penguat instrumentasi, ADC bipolar, atau pembatas gelombang simetris.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Hitung R_S+ dan R_S− secara terpisah untuk masing-masing arus beban maksimum positif dan negatif.</li><li>Periksa polaritas pemasangan: Zener positif memiliki katoda di +V_ref, sedangkan Zener negatif memiliki anoda di −V_ref.</li><li>Pasang kapasitor bypass 100 nF hingga 10 µF dari masing-masing node ke ground.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari suplai ±12 V, digunakan dua 1N5231B (5,1 V) dengan R_S+ = R_S− = 330 Ω untuk beban masing-masing 5 mA. Arus masing-masing Zener adalah (12 − 5,1)/330 − 0,005 = 20,9 − 5 = 15,9 mA. Keluaran terbaca +5,1 V dan −5,1 V. Latihan: Apa yang terjadi jika kedua anoda Zener dihubungkan ke ground tanpa R_S− pada rel negatif? [Jawaban: Zener negatif akan terpanjar maju dan mengalami hubung singkat arus besar ke rel negatif hingga rusak].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembuatan virtual ground dengan rail splitter IC.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung ke aplikasi dual-<em>clipper</em> simetris pada Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Membalik polaritas dioda pada rel negatif sehingga keluarannya terkunci di −0,7 V bukannya −5,1 V.</p>

  </details>

  <details>
  <summary><h3>D. Kalibrasi Sederhana dan Pemangkasan Tegangan Referensi</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas kalibrasi digital dalam perangkat lunak mikrokontroler.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengatasi toleransi awal ±5% pada referensi Zener diskret dengan menggunakan potensiometer trim atau pemilihan komponen.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Toleransi pabrik 1N4733A (±5%) berarti tegangan aktual bisa berada antara 4,845 V hingga 5,355 V.</li>
<li>Untuk mendapatkan nilai acuan presisi lebih rendah (misalnya tepat 5,00 V atau 4,096 V), gunakan jaringan trimmer multi-turn paralel dioda.</li>
<li>Jalur trim tidak boleh menarik arus terlalu besar agar tidak mengacaukan impedansi dan suhu dioda.</li>
<li>Sumber: <a href="https://www.vishay.com/docs/85816/1n4728a.pdf">Vishay 1N4728A–1N4761A Zener Diodes Datasheet (Doc 85816)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Trimming referensi adalah penyesuaian mekanis/elektrik pada beban resistif ringan setelah produksi guna membuang kesalahan offset awal (initial accuracy error).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Pastikan tegangan Zener terendah dalam populasi (4,85 V) masih di atas tegangan target hasil pembagian (misalnya 4,50 V).</li><li>Gunakan potensiometer multi-turn cermet dengan koefisien suhu rendah (≤100 ppm/°C).</li><li>Setel wiper saat sistem telah mencapai kesetimbangan termal (warm-up ~5–10 menit).</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dioda 1N4733A aktual terbaca 5,18 V dan dipasangi trimmer cermet 20 kΩ untuk menghasilkan acuan tepat 4,00 V bagi ADC. Wiper disetel pada rasio 4,00 / 5,18 = 0,772 (15,44 kΩ ke ground, 4,56 kΩ ke atas). Latihan: Mengapa teknik trimmer ini tidak bisa memproduksi tegangan 5,20 V jika dioda aktual hanya 5,05 V? [Jawaban: Karena jaringan pembagi resistif pasif hanya dapat menurunkan tegangan, tidak menaikkan].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kalibrasi digital dalam perangkat lunak mikrokontroler.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani pembahasan toleransi awal di Bab 1 dan Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai potensiometer karbon murahan yang berisik dan nilainya berubah drastis saat bergetar atau panas.</p>

  </details>

  <details>
  <summary><h3>E. Referensi Zener Berpenguat Termo-Kompensasi Praktis</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas rangkaian sumber arus bootstrap mandiri.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membangun acuan tegangan ~6,8 V berkoefisien suhu rendah menggunakan pasangan Zener 6,2 V seri dioda silikon 1N4148.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Ketika 1N4733A masih memiliki sisa koefisien suhu beberapa mV/°C, kombinasi Zener 6,2 V (+2 mV/°C) seri 1N4148 (−2 mV/°C) dapat menekan drift drastis.</li>
<li>Arus kerja optimal berada di sekitar 5–10 mA tergantung kurva titik kompensasi.</li>
<li>Pengikatan fisik (heat-shrink atau lem epoksi konduktif termal) memastikan kedua junction memiliki suhu yang identik.</li>
<li>Sumber: <a href="https://www.onsemi.com/pub/collateral/hbd854-d.pdf">onsemi HBD854/D Zener &amp; TVS Design Handbook</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Referensi kompensasi diskret adalah gabungan serial antara sambungan reverse avalanche berkoefisien suhu positif dan sambungan forward PN berkoefisien suhu negatif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Siapkan 1N4735A (6,2 V) atau 1N5234B (6,2 V) dan 1N4148.</li><li>Hubungkan katoda Zener ke suplai melalui R_S, anoda Zener ke anoda 1N4148, dan katoda 1N4148 ke ground.</li><li>Ukur tegangan keluaran total pada suhu ruang dan suhu uji hangat (~60 °C) untuk mencari arus I_Z dengan pergeseran terkecil.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari suplai 15 V, pasangan 1N5234B (6,2 V) + 1N4148 (0,65 V) menghasilkan V_ref ≈ 6,85 V. Dengan R_S = 1,0 kΩ, arus kerja adalah I_Z = (15 − 6,85)/1000 = 8,15 mA. Jika koefisien suhu bersih ±0,2 mV/°C, maka kenaikan suhu 30 °C hanya menggeser V_ref ±6 mV (876 ppm). Latihan: Mengapa anoda Zener dihubungkan ke anoda 1N4148 bukan katoda 1N4148? [Jawaban: Agar arus yang sama mengalir reverse melewati Zener sekaligus forward melewati 1N4148].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rangkaian sumber arus bootstrap mandiri.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan secara langsung prinsip fisika yang dipelajari di Bab 2 dan Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyambung dioda 1N4148 secara paralel (bukan seri) sehingga justru mengunci tegangan pada 0,65 V.</p>

  </details>

</details>


<details>
<summary><h2>Bab 9: Bias Arus Konstan dan Buffer Op-Amp untuk Referensi</h2></summary>

<p><strong>Catatan:</strong> Meningkatkan regulasi garis dan beban referensi Zener hingga mendekati ideal dengan mengumpankan arus konstan dan menyangga keluaran menggunakan op-amp.</p>


  <details>
  <summary><h3>A. Bias Zener dengan Sumber Arus Konstan (JFET / BJT)</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas cermin arus Wilson atau cascode IC analog.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengganti resistor seri R_S dengan sumber arus konstan agar variasi tegangan masukan hampir tidak memengaruhi arus dan tegangan Zener.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Impedansi dinamis sumber arus konstan (r_o) mencapai puluhan kΩ hingga ratusan kΩ, jauh melampaui resistor seri biasa.</li>
<li>Pembagi tegangan V_out / V_in turun menjadi r_z / (r_o + r_z) ≈ 7 / 100.000 = 0,07 mV/V.</li>
<li>Rangkaian paling sederhana memakai satu JFET N-channel dengan gate disambung ke source (arus I_DSS).</li>
<li>Sumber: <a href="https://www.onsemi.com/pub/collateral/hbd854-d.pdf">onsemi HBD854/D Zener &amp; TVS Design Handbook</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sumber arus konstan (<em>constant current bias</em>) memisahkan titik kerja Zener dari fluktuasi tegangan sumber masukan sehingga memperbaiki <em>line regulation</em> hingga beberapa orde magnitudo.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Pilih JFET atau rangkaian 2-BJT (atau IC LM334) yang menghasilkan arus sesuai I_ZT target (misalnya 5 mA).</li><li>Pastikan tegangan jatuh minimum (dropout/compliance voltage) sumber arus masih terpenuhi pada V_in(min).</li><li>Verifikasi disipasi daya pada transistor sumber arus: P_Q = (V_in(max) − V_Z) · I_const.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sumber arus konstan 5 mA dengan impedansi keluaran 100 kΩ membiaskan BZX84C5V1 (r_z = 60 Ω). Regulasi garis turun menjadi 60 / 100.060 = 0,6 mV/V! Perubahan V_in sebesar 10 V hanya menggeser tegangan referensi 6 mV (dibanding ratusan mV bila memakai resistor). Latihan: Jika V_in(max) = 24 V dan V_Z = 5,1 V, berapa daya panas pada transistor sumber arus 5 mA? [Jawaban: P_Q = (24 − 5,1) × 0,005 = 94,5 mW].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas cermin arus Wilson atau cascode IC analog.</p>

  <h4>Keterkaitan</h4>
  <p>Dilengkapi teknik penyangga beban di Subbab 9.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan tegangan compliance minimum sehingga sumber arus keluar dari daerah saturasi saat V_in turun.</p>

  </details>

  <details>
  <summary><h3>B. Penyangga Keluaran dengan Op-Amp Voltage Follower</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas kompensasi stabilitas op-amp untuk beban kapasitif sangat besar.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghilangkan efek pembebanan beban eksternal dengan menyambungkan tegangan Zener ke masukan non-inverting pengikut tegangan op-amp.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Masukan op-amp memiliki impedansi sangat tinggi (MΩ hingga TΩ) sehingga arus beban yang ditarik dari node Zener nyaris nol.</li>
<li>Keluaran op-amp memiliki impedansi sangat rendah (mΩ dalam loop umpan balik tertutup) sehingga regulasi beban meningkat drastis.</li>
<li>Node Zener tetap bekerja di satu arus statis I_Z tanpa terganggu perubahan arus beban.</li>
<li>Sumber: <a href="https://www.onsemi.com/pub/collateral/hbd854-d.pdf">onsemi HBD854/D Zener &amp; TVS Design Handbook</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Voltage follower</em> (<em>unity-gain buffer</em>) mengisolasi sumber referensi berimpedansi sedang (Zener) dari beban berarus berubah-ubah tanpa mengubah level tegangan V_ref = V_Z.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Pilih op-amp dengan tegangan offset masukan V_OS kecil dan rentang masukan mencakup V_Z (rail-to-rail bila diperlukan).</li><li>Hubungkan keluaran op-amp langsung ke pin inverting (−) dan node Zener ke pin non-inverting (+).</li><li>Pastikan catu daya op-amp memiliki headroom cukup di atas V_Z (misalnya V_CC ≥ 7 V untuk Zener 5,1 V bila bukan rail-to-rail).</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dioda BZX84C5V1 (r_z = 60 Ω) disangga oleh op-amp dengan resistansi keluaran loop tertutup 0,1 Ω. Saat beban berubah 10 mA, penurunan tegangan turun dari 600 mV (tanpa buffer) menjadi hanya 1 mV! Latihan: Mengapa error tegangan offset V_OS = 2 mV dari op-amp tetap perlu diperhitungkan? [Jawaban: Karena V_OS langsung terjumlahkan ke tegangan keluaran: V_out = V_Z ± V_OS].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kompensasi stabilitas op-amp untuk beban kapasitif sangat besar.</p>

  <h4>Keterkaitan</h4>
  <p>Diperluas dengan penguatan tegangan dan penskalaan referensi di Subbab 9.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan op-amp 5 V non-rail-to-rail untuk menyangga referensi Zener 5,1 V sehingga keluaran terpotong (clip) di sekitar 3,5–3,8 V.</p>

  </details>

  <details>
  <summary><h3>C. Penskalaan Tegangan Referensi dengan Penguat Non-Inverting</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas teknik pencacahan digital potensiometer SPI/I2C.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membangun tegangan acuan presisi di atas nilai V_Z (misalnya dari 5,1 V menjadi 10,0 V) menggunakan op-amp penguat non-inverting.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Penguatan DC: A_V = 1 + (R_f / R_1).</li>
<li>Keluaran referensi: V_out = V_Z · (1 + R_f / R_1).</li>
<li>Keunggulan topologi: arus bias Zener tetap konstan sementara tegangan keluaran bisa disesuaikan secara akurat meski memakai Zener toleransi ±5%.</li>
<li>Sumber: <a href="https://www.onsemi.com/pub/collateral/hbd854-d.pdf">onsemi HBD854/D Zener &amp; TVS Design Handbook</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Referensi berpenguat (scaled <em>voltage reference</em>) menggabungkan kestabilan termal dioda Zener 5,1–5,6 V (titik zero-TC) dengan nilai tegangan keluaran apa pun yang dibutuhkan sistem.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Ukur tegangan aktual V_Z atau gunakan toleransi terburuk untuk menghitung rasio R_f / R_1.</li><li>Pilih resistor film logam 0,1%–1% dengan koefisien suhu rendah dan selaras (matched TC).</li><li>Pastikan sumber V_CC op-amp minimal 2–3 V lebih tinggi dari V_out target.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari Zener 5,1 V diinginkan referensi tepat 10,0 V. Diperlukan penguatan A_V = 10,0 / 5,1 = 1,961. Jika R_1 = 10 kΩ, maka R_f = 10 kΩ × (1,961 − 1) = 9,61 kΩ (pilih E96 9,53 kΩ atau 10 kΩ seri trimmer kecil). Latihan: Berapa tegangan keluaran jika R_f = R_1 = 10 kΩ? [Jawaban: V_out = 5,1 × (1 + 1) = 10,2 V].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik pencacahan digital potensiometer SPI/I2C.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan sinergi referensi 5,1 V (Bab 8) dengan sistem catu tinggi (Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai resistor film karbon ±5% untuk jaringan penguat sehingga merusak akurasi referensi Zener itu sendiri.</p>

  </details>

  <details>
  <summary><h3>D. Teknik Self-Bias (Bootstrapping) Referensi Zener</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas analisis stabilitas Nyquist untuk loop umpan balik ganda.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menarik arus bias Zener dari keluaran op-amp yang sudah terregulasi (bukan dari V_in mentah) untuk mencapai penolakan variasi sumber ekstrem.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Karena R_S disambung ke keluaran terregulasi V_out = A_V · V_Z, arus Zener menjadi I_Z = (V_out − V_Z) / R_S yang sepenuhnya konstan dan bebas dari V_in.</li>
<li>Regulasi garis hanya dibatasi oleh <em>PSRR</em> op-amp (umumnya 80–100 dB).</li>
<li>Membutuhkan rangkaian start-up (dioda atau resistor bernilai besar dari V_in) agar tegangan tidak terjebak di nol volt saat baru menyala.</li>
<li>Sumber: <a href="https://www.onsemi.com/pub/collateral/hbd854-d.pdf">onsemi HBD854/D Zener &amp; TVS Design Handbook</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Self-bias (bootstrap reference) menciptakan umpan balik positif terkendali yang menjaga arus Zener konstan hanya dari tegangan keluarannya sendiri.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tetapkan V_out &gt; V_Z (misalnya V_Z = 5,1 V dan V_out = 10,0 V).</li><li>Hitung R_S = (V_out − V_Z) / I_ZT target.</li><li>Tambahkan jalur start-up (resistor ~100 kΩ atau dioda start-up) dari V_in ke node Zener agar rangkaian langsung bangkit saat power-on.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Referensi 10,0 V memakai 1N5231B (5,1 V) yang di-bootstrap dari keluaran op-amp. Untuk arus I_Z = 5 mA, R_S = (10,0 − 5,1) / 0,005 = 980 Ω (pakai 1 kΩ). Saat V_in bervariasi dari 12 V ke 24 V, arus Zener tetap 4,9 mA karena disuplai dari rel 10,0 V yang stabil! Latihan: Mengapa rangkaian ini kadang gagal menyala (output 0 V) tanpa resistor start-up? [Jawaban: Karena saat awal V_out = 0 V sehingga I_Z = 0 V, menciptakan titik kesetimbangan stabil di nol volt].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis stabilitas Nyquist untuk loop umpan balik ganda.</p>

  <h4>Keterkaitan</h4>
  <p>Puncak pengembangan arsitektur referensi diskret berbasis Zener.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menambahkan komponen start-up pada bootstrap reference sehingga rangkaian terkunci mati pada kondisi 0 V saat dinyalakan.</p>

  </details>

  <details>
  <summary><h3>E. Pemisahan Derau dengan Filter RC Sebelum Buffer</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas filter aktif Sallen-Key orde tinggi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menambahkan tapis pelewat rendah RC tepat di antara node Zener dan masukan op-amp untuk membersihkan derau tembak/avalans.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Kombinasi resistor R_f dan kapasitor film/elektrolitik C_f membentuk filter kutub tunggal f_c = 1 / (2π R_f C_f).</li>
<li>Karena masukan op-amp berimpedansi tinggi, R_f dapat dipilih besar (1–10 kΩ) tanpa menimbulkan jatuh tegangan DC signifikan.</li>
<li>Kapasitor tidak membebani loop keluaran op-amp sehingga stabilitas penguat tetap aman.</li>
<li>Sumber: <a href="https://www.onsemi.com/pub/collateral/hbd854-d.pdf">onsemi HBD854/D Zener &amp; TVS Design Handbook</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Filter RC pasca-Zener menekan spektrum derau pita lebar (<em>broadband noise</em>) dari proses breakdown sebelum masuk ke tahap penguatan atau ADC.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tentukan frekuensi sudut filter f_c jauh di bawah pita derau yang ingin diredam (misalnya 1–10 Hz).</li><li>Pilih R_f berdasarkan batas error tegangan offset akibat arus bias masukan op-amp (ΔV = I_bias · R_f).</li><li>Hitung C_f = 1 / (2π R_f f_c) dan gunakan kapasitor berarus bocor rendah (film atau C0G/MLCC berkualitas).</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dioda Zener 6,8 V dihubungkan ke buffer op-amp (I_bias = 50 nA) melalui R_f = 10 kΩ dan C_f = 10 µF. Frekuensi potong adalah f_c = 1 / (2π × 10⁴ × 10⁻⁵) = 1,59 Hz. Error DC akibat arus bias hanya ΔV = 50 nA × 10 kΩ = 0,5 mV! Latihan: Mengapa kapasitor elektrolitik murahan dengan arus bocor 1 µA kurang baik untuk C_f pada kasus R_f = 10 kΩ? [Jawaban: Arus bocor 1 µA akan menimbulkan error tegangan 10 mV dan bergeser liar terhadap suhu].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas filter aktif Sallen-Key orde tinggi.</p>

  <h4>Keterkaitan</h4>
  <p>Berhubungan langsung dengan karakterisasi derau pada Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih kapasitor bocor tinggi sehingga menurunkan tegangan referensi secara diam-diam dan merusak akurasi.</p>

  </details>

</details>


<details>
<summary><h2>Bab 10: Regulator Linear Seri Berbasis Zener dan Transistor Pass</h2></summary>

<p><strong>Catatan:</strong> Meningkatkan kemampuan arus keluaran regulator Zener dari puluhan miliampere menjadi ratusan miliampere atau ampere menggunakan <em>emitter follower</em> BJT.</p>


  <details>
  <summary><h3>A. Prinsip Kerja Zener + NPN Emitter Follower</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas kontrol umpan balik error amplifier penuh seperti 7805/LM317.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggabungkan stabilitas tegangan referensi Zener pada basis transistor NPN dengan kemampuan penyaluran arus kolektor-emitor ke beban.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Tegangan keluaran terkunci sekitar V_out = V_Z − V_BE (dengan V_BE ≈ 0,65–0,75 V untuk silikon).</li>
<li>Arus yang ditarik dari node Zener diperkecil sebesar faktor penguatan arus β (h_FE): I_B = I_load / (β + 1).</li>
<li>Zener kini hanya bertugas melayani arus basis yang sangat kecil sehingga regulasi beban meningkat puluhan kali lipat.</li>
<li>Sumber: <a href="https://www.onsemi.com/pub/collateral/hbd854-d.pdf">onsemi HBD854/D Zener &amp; TVS Design Handbook</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Regulator seri <em>emitter follower</em> memakai transistor pass NPN sebagai penguat arus dengan umpan balik tegangan lokal (V_BE = V_Z − V_out).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Pilih V_Z = V_out(target) + 0,7 V (contoh untuk keluaran ~5,0 V gunakan Zener 5,6 V).</li><li>Tentukan arus basis maksimum I_B(max) = I_load(max) / β_min.</li><li>Rancang resistor bias Zener R_S agar mampu memasok I_B(max) + I_Z(min) pada V_in(min).</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Target V_out ≈ 5,0 V pada beban 0–500 mA dari V_in = 12 V. Dipakai Zener 5,6 V dan NPN BD139 (β_min ≈ 40). Arus basis maksimum hanya I_B(max) = 500 / 41 = 12,2 mA. Dengan target I_Z(min) = 5 mA, total arus R_S hanya ~17,2 mA (bukan 500 mA!). Maka R_S = (12 − 5,6) / 0,0172 = 372 Ω (pakai 330 Ω). Latihan: Berapa disipasi daya panas pada transistor BD139 saat beban penuh 500 mA? [Jawaban: P_Q = (12 − 4,9) × 0,5 = 3,55 W; wajib menggunakan heatsink!].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kontrol umpan balik error amplifier penuh seperti 7805/LM317.</p>

  <h4>Keterkaitan</h4>
  <p>Dilengkapi perhitungan disipasi termal dan heatsink pada Subbab 10.B–10.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai Zener 5,1 V ketika menginginkan keluaran 5,0 V sehingga V_out justru melorot ke sekitar 4,4 V akibat jatuh V_BE.</p>

  </details>

  <details>
  <summary><h3>B. Daya Disipasi Transistor Pass dan Margin Termal</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas teknik desain mekanis heatsink sirip khusus.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung beban panas pada transistor pass BJT saat beban maksimum serta menentukan kebutuhan pendingin heatsink.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Disipasi daya utama berpindah dari resistor seri ke transistor pass: P_Q = (V_in(max) − V_out) · I_load(max).</li>
<li>Persamaan termal total: T_j = T_A + P_Q · (R_θJC + R_θCS + R_θSA).</li>
<li>Jika V_in jauh lebih tinggi daripada V_out, sebagian besar daya sumber diubah menjadi panas di transistor.</li>
<li>Sumber: <a href="https://www.onsemi.com/pub/collateral/hbd854-d.pdf">onsemi HBD854/D Zener &amp; TVS Design Handbook</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>R_θJC adalah resistansi termal dari die ke casing; R_θCS dari casing ke heatsink (isolator/pasta termal); R_θSA dari heatsink ke udara ambien.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Hitung daya panas terburuk P_Q(max) pada V_in(max) dan I_load(max).</li><li>Hitung resistansi termal heatsink maksimum yang diizinkan: R_θSA ≤ [(T_j(max) − T_A) / P_Q] − R_θJC − R_θCS.</li><li>Pilih heatsink dengan R_θSA lebih rendah dari batas hitungan untuk margin keandalan.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Transistor TIP31C (R_θJC = 1,92 °C/W, T_j(max) = 150 °C, dibatasi desain ≤ 115 °C) mendisipasi P_Q = 5 W pada T_A = 40 °C dengan R_θCS = 0,5 °C/W. Anggaran termal total = (115 − 40) / 5 = 15 °C/W. Maka R_θSA ≤ 15 − 1,92 − 0,5 = 12,58 °C/W. Latihan: Mengapa menaikkan R_S menjadi 100 Ω tidak menolong mengurangi panas TIP31C secara signifikan? [Jawaban: Karena hampir seluruh arus beban 500 mA mengalir melewati kolektor-emitor transistor pass, bukan R_S].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik desain mekanis heatsink sirip khusus.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi analisis termal dioda Zener dari Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjalankan transistor pass TO-220 pada disipasi 4–5 W di udara bebas tanpa heatsink hingga memicu <em>thermal runaway</em>.</p>

  </details>

  <details>
  <summary><h3>C. Pasangan Darlington untuk Arus Beban Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas low-dropout (LDO) PNP/PMOS modern.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memakai konfigurasi Darlington untuk menurunkan arus basis lebih lanjut sehingga resistor bias Zener dapat dibuat sangat hemat daya.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Penguatan arus efektif Darlington mendekati β_total ≈ β₁ · β₂ (sering &gt;1.000).</li>
<li>Arus beban 1 A hanya membutuhkan arus basis di bawah 1 mA!</li>
<li>Kompromi utama: jatuh tegangan basis-emitor ganda (2·V_BE ≈ 1,3–1,4 V) sehingga membutuhkan V_Z lebih tinggi (contoh 6,2 V atau 6,8 V untuk keluaran ~5 V).</li>
<li>Sumber: <a href="https://www.onsemi.com/pub/collateral/hbd854-d.pdf">onsemi HBD854/D Zener &amp; TVS Design Handbook</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Darlington pass regulator menggantikan transistor tunggal dengan pasangan Darlington untuk mengisolasi dioda Zener dari perubahan arus beban besar secara hampir sempurna.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Pilih V_Z ≈ V_out(target) + 1,4 V.</li><li>Periksa arus bias Zener tetap cukup di atas I_ZK meskipun arus basis sangat kecil.</li><li>Hitung daya panas tetap P_Q = (V_in − V_out) · I_load karena jatuh V_CE(min) lebih tinggi (~1,4 V).</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Target V_out ≈ 5,0 V, beban 1 A, memakai TIP122 (Darlington, β_min = 1000) dan Zener 6,2 V. Arus basis maksimum hanya 1 mA! Jatuh tegangan V_BE(total) ≈ 1,3 V sehingga keluaran berada di sekitar 4,9 V. Latihan: Berapa tegangan V_in minimum yang dibutuhkan agar TIP122 tetap meregulasi tanpa jatuh keluar? [Jawaban: Minimal V_Z + V_drop(R_S) ≈ 6,2 + 2 = 8,2 V untuk biasing basis].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas low-dropout (LDO) PNP/PMOS modern.</p>

  <h4>Keterkaitan</h4>
  <p>Diperbandingkan dengan regulator seri berumpan balik op-amp pada Subbab 10.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan bahwa jatuh tegangan minimum (dropout voltage) Darlington jauh lebih besar daripada NPN tunggal.</p>

  </details>

  <details>
  <summary><h3>D. Menutup Loop dengan Op-Amp (Regulator Umpan Balik Aktif)</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas kompensasi frekuensi loop dengan kapasitor Miller eksternal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghilangkan error jatuh V_BE terhadap suhu dan beban dengan memasukkan transistor pass ke dalam loop umpan balik op-amp.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Keluaran op-amp menggerakkan basis transistor pass; pin inverting (−) memantau tegangan keluaran (atau pembaginya).</li>
<li>Varian V_BE dan kemiringan β transistor otomatis dikoreksi oleh penguatan loop terbuka op-amp (A_OL &gt; 10⁵).</li>
<li>Tegangan keluaran dapat disetel tepat V_out = V_Z · (1 + R_f / R_1) tanpa bergantung pada V_BE.</li>
<li>Sumber: <a href="https://www.onsemi.com/pub/collateral/hbd854-d.pdf">onsemi HBD854/D Zener &amp; TVS Design Handbook</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Regulator linear berumpan balik op-amp adalah versi diskret dari arsitektur IC regulator linear modern yang menggabungkan referensi Zener, error amplifier, dan pass element.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Masukkan referensi Zener (Bab 8) ke pin non-inverting (+) op-amp.</li><li>Sambung keluaran op-amp ke basis transistor NPN pass.</li><li>Umpan balik tegangan keluaran V_out ke pin inverting (−) melalui pembagi R_f / R_1.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Referensi 1N4733A (5,1 V) masuk ke pin (+) LM358 yang menggerakkan NPN TIP31C. Pembagi R_f = 10 kΩ dan R_1 = 10 kΩ menghasilkan keluaran tepat V_out = 5,1 × 2 = 10,2 V (bebas dari pergeseran V_BE −2 mV/°C!). Latihan: Apa keuntungan terbesar rangkaian ini saat suhu naik +40 °C dibanding <em>emitter follower</em> biasa? [Jawaban: Pergeseran −80 mV pada V_BE transistor dikompensasi penuh oleh op-amp sehingga keluaran tetap terkunci pada referensi].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kompensasi frekuensi loop dengan kapasitor Miller eksternal.</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan materi Bab 8, 9, dan 10 menjadi arsitektur catu daya presisi lengkap.</p>

  <h4>Kesalahan umum</h4>
  <p>Menambahkan kapasitor elektrolitik ESR rendah sangat besar tepat di keluaran tanpa mengecek margin fasa loop op-amp sehingga terjadi osilasi.</p>

  </details>

  <details>
  <summary><h3>E. Proteksi Hubung Singkat Arus Lebih Sederhana</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas rangkaian <em>crowbar</em> SCR untuk proteksi tegangan lebih.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menambahkan transistor pengindra arus kecil (current-limiting BJT) pada regulator pass agar tidak terbakar saat keluaran terhubung singkat.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Resistor sense R_SC dipasang seri dengan emitor transistor pass.</li>
<li>Saat arus beban mencapai I_limit ≈ 0,65 V / R_SC, transistor pengaman Q_lim mulai aktif dan mencuri arus basis dari transistor pass.</li>
<li>Arus keluaran dibatasi pada nilai I_limit meskipun beban dihubung singkat ke ground.</li>
<li>Sumber: <a href="https://www.onsemi.com/pub/collateral/hbd854-d.pdf">onsemi HBD854/D Zener &amp; TVS Design Handbook</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pembatas arus konstan (constant current limit) melindungi transistor pass dari lonjakan arus destruktif ketika terjadi gangguan hubung singkat di hilir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tentukan batas arus maksimum aman I_limit sedikit di atas I_load(max).</li><li>Hitung R_SC = 0,65 / I_limit (gunakan V_BE(on) ≈ 0,65 V).</li><li>Periksa disipasi daya resistor R_SC pada arus I_limit: P_RSC = I_limit² · R_SC.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Regulator berbeban kerja 0,5 A diberi batas proteksi I_limit = 0,65 A. Maka R_SC = 0,65 V / 0,65 A = 1,0 Ω. Pada arus normal 0,5 A jatuh tegangan 0,5 V; saat hubung singkat arus terkunci di 0,65 A. Daya pada R_SC = 0,65² × 1,0 = 0,42 W (pakai minimal 1 W). Latihan: Apakah transistor pass tetap panas saat keluaran terhubung singkat di arus 0,65 A dari V_in = 12 V? [Jawaban: Ya! P_Q = 12 × 0,65 = 7,8 W sehingga heatsink tetap harus memadai atau gunakan foldback current limiting].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rangkaian <em>crowbar</em> SCR untuk proteksi tegangan lebih.</p>

  <h4>Keterkaitan</h4>
  <p>Berhubungan dengan aspek keamanan dan analisis kegagalan Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan besarnya daya disipasi transistor pass selama kondisi hubung singkat kontinu.</p>

  </details>

</details>


<details>
<summary><h2>Bab 11: Analisis Toleransi, Variasi Lot Produksi, dan Validasi Desain</h2></summary>

<p><strong>Catatan:</strong> Mengukur dampak gabungan toleransi komponen awal, pergeseran suhu, dan efek penuaan agar rancangan Zener andal pada produksi massal.</p>


  <details>
  <summary><h3>A. Anggaran Kesalahan (Error Budget) Tegangan Referensi</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas pengujian statistik 6-sigma atau Cpk pabrik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjumlahkan seluruh sumber deviasi tegangan pada dioda Zener dari toleransi awal, regulasi garis, regulasi beban, dan suhu.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Kesalahan total terburuk (<em>worst-case</em> sum): ΔV_total = ΔV_awal + ΔV_line + ΔV_load + ΔV_suhu.</li>
<li>Metode root-sum-square (RSS): ΔV_RSS = √(ΔV_awal² + ΔV_line² + ΔV_load² + ΔV_suhu²) untuk estimasi statistik wajar.</li>
<li>Membuat tabel <em>error budget</em> langsung mengungkap kontributor kesalahan paling dominan.</li>
<li>Sumber: <a href="https://www.vishay.com/docs/85816/1n4728a.pdf">Vishay 1N4728A–1N4761A Zener Diodes Datasheet (Doc 85816)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Error budget</em> adalah inventaris kuantitatif seluruh sumber penyimpangan tegangan keluaran terhadap nilai target nominal pada seluruh kondisi operasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tentukan nilai nominal target dan batas toleransi sistem akhir (misalnya ±8%).</li><li>Hitung satu per satu komponen deviasi: toleransi awal V_Z (±5%), ΔV_line, ΔV_load, dan ΔV_suhu.</li><li>Bandingkan total <em>worst-case</em> dan RSS terhadap spesifikasi target untuk memutuskan perlu tidaknya kalibrasi atau grade ±2%.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Referensi 1N4733A (5,1 V ±5%): ΔV_awal = ±255 mV, ΔV_line = ±35 mV, ΔV_load = ±50 mV, ΔV_suhu = ±60 mV. Total <em>worst-case</em> adalah ±400 mV (±7,84%). Secara RSS: √(255²+35²+50²+60²) = ±269 mV (±5,27%). Latihan: Mana komponen yang paling efektif diperkecil agar <em>error budget</em> turun drastis? [Jawaban: Toleransi awal ±255 mV; mengganti ke grade ±2% langsung memangkasnya ke ±102 mV].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengujian statistik 6-sigma atau Cpk pabrik.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi analisis toleransi resistor dari Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya memeriksa toleransi awal ±5% dan mengabaikan tambahan pergeseran suhu serta perubahan beban.</p>

  </details>

  <details>
  <summary><h3>B. Pencocokan Grade (±2% vs ±5% vs ±10%) dan Biaya</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas pengadaan komponen atau rantai pasok distributor.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan trade-off harga, ketersediaan, dan kinerja antara seri toleransi B (±2%), C (±5%), dan D (±10%).</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Grade C (±5%) paling umum dan termurah di pasaran (1N4733A, 1N5231B, BZX84C5V1).</li>
<li>Grade B (±2%) mengurangi ketidakpastian awal hingga 2,5× lipat dengan sedikit kenaikan harga.</li>
<li>Pemilihan grade ±1% (misalnya BZX84A5V1 atau 1N4733B) seringkali sudah setara harganya dengan referensi bandgap IC berpresisi lebih tinggi.</li>
<li>Sumber: <a href="https://www.vishay.com/docs/86338/bzx84_series.pdf">Vishay BZX84 Series Small Signal Zener Diodes Datasheet (Doc 86338)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Grade toleransi adalah pengelompokan hasil produksi (binning) pabrikan berdasarkan deviasi tegangan terukur pada arus I_ZT dan T_j = 25 °C.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Cek apakah sistem benar-benar memerlukan ±2% atau sudah cukup dengan ±5%.</li><li>Bandingkan total biaya BOM antara Zener ±2% + trimmer versus IC referensi TL431 (±0,5%–2%).</li><li>Pastikan nomor bagian lengkap (termasuk akhiran huruf grade) tercantum jelas pada daftar komponen.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada tegangan nominal 5,1 V, grade D (±10%) memiliki rentang 4,59–5,61 V (terlalu lebar untuk logika 5 V TTL yang menuntut 4,75–5,25 V!). Grade C (±5%) berada di 4,85–5,36 V (masih berpotensi melewati 5,25 V). Latihan: Apakah grade B (±2%) selalu aman di dalam jendela 4,75–5,25 V pada T = 25 °C? [Jawaban: Rentang ±2% adalah 4,998–5,202 V, seluruhnya aman di dalam 4,75–5,25 V!].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengadaan komponen atau rantai pasok distributor.</p>

  <h4>Keterkaitan</h4>
  <p>Mendasari penulisan spesifikasi BOM yang presisi pada Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya menulis 'Zener 5,1 V' pada skematik tanpa mencantumkan toleransi atau rating daya.</p>

  </details>

  <details>
  <summary><h3>C. Pengaruh Impedansi Sumber dan Kabel Panjang</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas efek induktansi jalur frekuensi tinggi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung tambahan penurunan tegangan akibat resistansi jalur tembaga PCB atau kabel penghubung menuju beban.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Resistansi jalur tambahan R_wire seri dengan beban menurunkan tegangan beban sebesar ΔV = I_load · R_wire.</li>
<li>Pada arus beban rendah (≤20 mA), efek resistansi PCB umumnya kecil, tetapi menjadi penting pada regulator transistor pass 1 A (Bab 10).</li>
<li>Pengukuran titik regulasi harus dilakukan di titik beban (point-of-load) atau menggunakan teknik Kelvin sensing.</li>
<li>Sumber: <a href="https://www.onsemi.com/pub/collateral/hbd854-d.pdf">onsemi HBD854/D Zener &amp; TVS Design Handbook</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Voltage drop parasitik adalah kehilangan tegangan DC sepanjang konduktor di luar titik kontrol regulasi Zener.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Hitung resistansi jalur PCB/kabel pergi-pulang R_wire = ρ·L/A.</li><li>Hitung jatuh tegangan ΔV_wire = I_load · R_wire.</li><li>Jika ΔV_wire signifikan, perlebar jalur tembaga atau tempatkan regulator Zener sedekat mungkin dengan beban.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kabel sensor sepanjang 2 m pergi-pulang (total 4 m) dengan resistansi 0,25 Ω/m (total 1,0 Ω) membawa arus 50 mA dari regulator seri. Jatuh tegangan di kabel mencapai 0,050 × 1,0 = 50 mV (1% dari 5 V). Latihan: Berapa jatuh tegangan jika arus lonjakan beban mencapai 500 mA? [Jawaban: ΔV = 0,500 × 1,0 = 0,50 V — tegangan di beban merosot menjadi 4,50 V!].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas efek induktansi jalur frekuensi tinggi.</p>

  <h4>Keterkaitan</h4>
  <p>Berhubungan dengan teknik pengukuran empat-kawat (Kelvin) di Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengukur tegangan tepat di kaki Zener lalu menyimpulkan tegangan di terminal beban jauh tetap identik.</p>

  </details>

  <details>
  <summary><h3>D. Efek Penuaan Jangka Panjang (Long-Term Drift)</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas perhitungan keandalan MTBF Arrhenius terperinci.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami bagaimana tegangan Zener dapat bergeser perlahan selama ribuan jam operasi kontinu akibat stres termal dan listrik.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Pergeseran jangka panjang umumnya sangat kecil (beberapa puluh hingga ratusan ppm per 1.000 jam) bila dioperasikan jauh di bawah T_j(max).</li>
<li>Suhu sambungan tinggi mempercepat migrasi ion pada permukaan oksida silikon dan memperbesar drift.</li>
<li>Proses <em>burn-in</em> (penuaan dipercepat pada suhu tinggi selama puluhan jam) digunakan untuk menstabilkan referensi kritis.</li>
<li>Sumber: <a href="https://www.onsemi.com/pub/collateral/hbd854-d.pdf">onsemi HBD854/D Zener &amp; TVS Design Handbook</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Long-term stability menyatakan perubahan perlahan V_Z seiring waktu operasi kumulatif pada arus dan suhu konstan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Operasikan Zener pada margin daya konservatif (≤50% P_tot) untuk meminimalkan stres termal.</li><li>Sisakan ruang margin <em>error budget</em> untuk drift sepanjang masa pakai produk.</li><li>Untuk kalibrasi instrumen metrologi, pilih IC referensi tegangan berkelas industri/metrologi.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Referensi Zener diskret berdaya rendah dengan estimasi drift 500 ppm per 1.000 jam (~2,55 mV/1.000 jam pada 5,1 V) pada suhu tinggi dapat bergeser signifikan selama bertahun-tahun. Menurunkan T_j dari 120 °C ke 60 °C memperlambat mekanisme degradasi secara eksponensial. Latihan: Mengapa <em>burn-in</em> dilakukan sebelum kalibrasi akhir? [Jawaban: Agar pergeseran awal yang paling cepat terjadi sebelum nilai trimmer dikunci].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan keandalan MTBF Arrhenius terperinci.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung ke analisis masa pakai dan pemeliharaan di Bab 19.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengkalibrasi tegangan referensi hanya sekali saat pabrik lalu mengasumsikan nilainya tidak berubah selama 10 tahun pada suhu kerja tinggi.</p>

  </details>

  <details>
  <summary><h3>E. Uji Sudut (Corner Testing) di Laboratorium</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas pengujian chamber lingkungan terakreditasi UL/CE.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang matriks pengujian fisik ringkas pada kombinasi tegangan masukan ekstrem, beban ekstrem, dan suhu lingkungan.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Corner minimum: V_in(min), beban maksimum, cek apakah V_out tetap teregulasi dan I_Z ≥ I_ZK.</li>
<li>Corner maksimum: V_in(max), beban nol, cek apakah suhu badan dioda dan R_S tetap aman.</li>
<li>Catat nilai terukur menggunakan multimeter True-RMS dan termometer inframerah/termokopel.</li>
<li>Sumber: <a href="https://www.onsemi.com/pub/collateral/hbd854-d.pdf">onsemi HBD854/D Zener &amp; TVS Design Handbook</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Corner testing</em> adalah verifikasi eksperimental pada titik batas operasi terburuk untuk memastikan analisis kertas selaras dengan perilaku fisik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Siapkan catu daya DC variabel, beban elektronik (atau bank resistor), dan multimeter presisi.</li><li>Ukur tegangan keluaran dan arus Zener pada 4 sudut: (V_min, I_min), (V_min, I_max), (V_max, I_min), (V_max, I_max).</li><li>Tunggu 5–10 menit pada corner daya tertinggi agar kesetimbangan termal tercapai sebelum mencatat suhu.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pengujian 4 sudut pada regulator 1N4733A (V_in = 10–14 V, I_load = 0–20 mA, R_S = 150 Ω). Pada (14 V, 0 mA), arus mencapai 59,3 mA (P_Z = 303 mW, P_RS = 528 mW). Setelah 10 menit, suhu badan resistor dan dioda dicatat untuk memastikan tidak melebihi batas aman PCB. Latihan: Corner mana yang paling sering memicu kerusakan termal dioda Zener? [Jawaban: Sudut (V_in(max), I_load(min)) karena seluruh arus sumber dialihkan melewati dioda].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengujian chamber lingkungan terakreditasi UL/CE.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan langsung ke praktik pengujian laboratorium di Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menguji prototipe hanya pada V_in nominal dan beban normal selama beberapa detik lalu langsung meloloskan desain ke produksi.</p>

  </details>

</details>


<details>
<summary><h2>Bab 12: Atenuasi Riak, Derau Breakdown, dan Stabilitas Sinyal</h2></summary>

<p><strong>Catatan:</strong> Mengendalikan gangguan AC yang menumpang pada keluaran dioda Zener, baik yang berasal dari riak catu daya maupun derau kuantum/avalans internal.</p>


  <details>
  <summary><h3>A. Sumber Derau Internal pada Daerah Breakdown</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas teknik pengukuran Noise Figure RF.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami mekanisme timbulnya derau tembak (<em>shot noise</em>) dan derau mikroplasma/avalans pada dioda Zener terutama di dekat lutut breakdown.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Dioda Zener murni (<em>tunneling</em> &lt;5 V) menghasilkan derau jauh lebih rendah dibandingkan dioda avalanche (&gt;6 V).</li>
<li>Pada daerah tepat di atas lutut (I_Z mendekati I_ZK), fluktuasi mikroplasma memicu pulsa derau besar beramplitudo puluhan milivolt.</li>
<li>Menaikkan arus bias I_Z melewati zona mikroplasma umumnya menurunkan tegangan derau secara drastis.</li>
<li>Sumber: <a href="https://www.onsemi.com/pub/collateral/hbd854-d.pdf">onsemi HBD854/D Zener &amp; TVS Design Handbook</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Derau Zener adalah fluktuasi tegangan acak AC (V_n(rms) atau kerapatan spektral µV/√Hz) yang timbul secara intrinsik selama pembawa muatan menembus penghalang potensial.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Periksa apakah aplikasi sensitif terhadap derau (misalnya penguat audio gain tinggi atau ADC 16-bit).</li><li>Hindari mengoperasikan dioda avalanche tepat pada daerah lutut I_ZK.</li><li>Gunakan filter RC dan kapasitor bypass paralel untuk menekan spektrum derau pita lebar.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dioda avalanche 12 V pada arus sangat kecil 0,2 mA menunjukkan derau puncak-ke-puncak ~15 mV_pp di osiloskop AC-coupled. Saat arus dinaikkan ke 5 mA, derau anjlok menjadi di bawah 1 mV_pp karena proses avalanche menjadi kontinu dan stabil. Latihan: Mengapa dioda 3,3 V umumnya lebih tenang secara derau dibanding 12 V? [Jawaban: Karena mekanisme <em>tunneling</em> 3,3 V tidak mengalami lonjakan berantai mikroplasma seperti avalanche].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik pengukuran Noise Figure RF.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung erat dengan teknik penyaringan sebelum buffer op-amp di Bab 9.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira sinyal 'bergelombang kasar' di osiloskop pada keluaran Zener hanya berasal dari kabel probe yang kotor.</p>

  </details>

  <details>
  <summary><h3>B. Kapasitor Bypass Paralel Dioda Zener</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas analisis resonansi ESR-ESL kapasitor keramik MLCC.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung nilai kapasitor bypass C_b yang dipasang paralel terhadap dioda Zener untuk menekan riak 100/120 Hz dan derau frekuensi tinggi.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Kapasitor C_b memperkecil impedansi AC paralel di node keluaran: Z_p = r_z ∥ (1 / jωC_b).</li>
<li>Frekuensi sudut penurunan riak ditentukan oleh: f_c = 1 / [2π · (R_S ∥ r_z) · C_b].</li>
<li>Untuk frekuensi f ≫ f_c, riak keluaran ditekan jauh melampaui kemampuan pembagi r_z / R_S murni.</li>
<li>Sumber: <a href="https://www.onsemi.com/pub/collateral/hbd854-d.pdf">onsemi HBD854/D Zener &amp; TVS Design Handbook</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Bypass capacitor</em> adalah kapasitor penampung AC yang membuang energi riak dan derau langsung ke ground agar tidak masuk ke rangkaian beban.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tentukan frekuensi gangguan dominan (misalnya riak 100 Hz dari penyearah gelombang penuh).</li><li>Hitung impedansi paralel R_eff = R_S ∥ r_z (atau gunakan Z_C ≪ r_z sebagai aturan praktis cepat).</li><li>Pilih nilai C_b sehingga X_C(f_ripple) ≤ 0,1 · r_z agar kapasitor mengambil alih &gt;90% arus riak AC.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Regulator 1N4733A (r_z = 7 Ω) pada riak f = 100 Hz. Agar X_C ≤ 0,7 Ω (0,1 × 7 Ω), dibutuhkan C_b ≥ 1 / (2π × 100 × 0,7) = 2.274 µF (pakai 2.200 µF atau gunakan pre-filter RC!). Sebaliknya pada BZX84C5V1 (r_z = 60 Ω), untuk X_C ≤ 6 Ω hanya butuh C_b ≥ 265 µF (pakai 330 µF). Latihan: Mengapa di lapangan orang sering memasang 100 nF keramik paralel dengan kapasitor elektrolitik? [Jawaban: Elektrolitik meredam riak rendah 100 Hz, sementara keramik 100 nF meredam derau frekuensi tinggi MHz karena ESL elektrolitik tinggi].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis resonansi ESR-ESL kapasitor keramik MLCC.</p>

  <h4>Keterkaitan</h4>
  <p>Terkait langsung dengan perancangan penyearah dan filter dari Buku 40.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang hanya kapasitor 100 nF untuk mengharap riak 100 Hz hilang (reaktansi 100 nF di 100 Hz adalah 15,9 kΩ, tidak berpengaruh terhadap r_z = 7 Ω!).</p>

  </details>

  <details>
  <summary><h3>C. Perbandingan Atenuasi Riak: Satu Tahap vs Bypass vs RC-Pre-Filter</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas filter induktor (choke-input).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan secara kuantitatif tiga metode penekanan riak agar desainer memilih solusi paling ringkas dan ekonomis.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Zener saja: atenuasi ~20–30 dB (dibatasi rasio r_z / R_S).</li>
<li>Zener + kapasitor bypass besar langsung paralel dioda: menambah 15–20 dB pada 100 Hz tetapi membutuhkan ukuran kapasitor besar.</li>
<li>Pre-filter RC (membagi R_S menjadi R₁ + R₂ dengan C di titik tengah) jauh lebih efisien karena kapasitor bekerja melawan R₁ yang besar (ratusan Ω), bukan melawan r_z yang kecil (7 Ω).</li>
<li>Sumber: <a href="https://www.onsemi.com/pub/collateral/hbd854-d.pdf">onsemi HBD854/D Zener &amp; TVS Design Handbook</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Split-resistor RC filter membagi resistor seri R_S menjadi dua bagian seri dengan kapasitor ke ground di titik tengahnya, sehingga melipatgandakan konstanta waktu RC tanpa memperbesar nilai kapasitor.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Bagi R_S menjadi R₁ ≈ 0,5·R_S dan R₂ ≈ 0,5·R_S.</li><li>Pasang kapasitor C_mid di titik sambungan R₁ dan R₂ menuju ground.</li><li>Hitung total atenuasi sebagai hasil kali tahap RC pertama dan tahap pembagi Zener kedua.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: R_S = 200 Ω dibagi menjadi R₁ = 100 Ω dan R₂ = 100 Ω dengan C_mid = 100 µF pada f = 100 Hz (X_C = 15,9 Ω). Tahap pertama saja sudah meredam riak sebesar 15,9 / √(100² + 15,9²) = 0,157 (−16,1 dB). Tahap kedua (Zener r_z = 7 Ω terhadap R₂ = 100 Ω) menambah 7 / 107 = 0,065 (−23,7 dB). Total penekanan riak mencapai <strong>39,8 dB</strong> (riak 1 V_pp anjlok menjadi ~10 mV_pp!). Latihan: Berapa nilai kapasitor yang dibutuhkan pada metode split-resistor dibandingkan bypass langsung di 1N4733A? [Jawaban: Hanya 100 µF dibandingkan &gt;2.200 µF — lebih dari 20× lebih kecil!].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas filter induktor (choke-input).</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan teknik desain profesional untuk catu daya analog berderau rendah.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung meletakkan kapasitor besar paralel dioda ber-r_z rendah ketika metode split-resistor jauh lebih murah dan efektif.</p>

  </details>

  <details>
  <summary><h3>D. Dampak Kapasitor Bypass terhadap Waktu Start-Up</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas rangkaian pengatur urutan power-on sequencing IC.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung penundaan naiknya tegangan referensi (power-on rise time) ketika kapasitor bypass atau filter RC berukuran besar digunakan.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Konstanta waktu pengisian awal mendekati τ ≈ R_S · C_b (selama V_out &lt; V_Z).</li>
<li>Tegangan baru mencapai V_Z setelah waktu t_start ≈ τ · ln[V_in / (V_in − V_Z)].</li>
<li>Pada sirkuit reset mikrokontroler atau sekuensing catu daya, keterlambatan puluhan hingga ratusan milidetik dapat menyebabkan kegagalan inisialisasi.</li>
<li>Sumber: <a href="https://www.onsemi.com/pub/collateral/hbd854-d.pdf">onsemi HBD854/D Zener &amp; TVS Design Handbook</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Start-up time</em> adalah waktu tunda sejak suplai V_in dinyalakan hingga tegangan keluaran Zener stabil pada nilai nominal regulasinya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Hitung konstanta waktu pengisian awal τ = R_S · C_b.</li><li>Gunakan rumus logaritma t_start = −τ · ln(1 − V_Z/V_in) dengan asumsi beban ringan.</li><li>Jika start-up terlalu lambat, perkecil C_b atau gunakan dioda pemulihan cepat untuk mempercepat pelepasan saat daya dimatikan.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: V_in = 12 V, V_Z = 5,1 V, R_S = 1 kΩ, C_b = 100 µF. Konstanta waktu τ = 100 ms. Waktu hingga mencapai 5,1 V adalah t_start = −0,1 × ln(1 − 5,1/12) = −0,1 × ln(0,575) = 55,3 ms. Latihan: Apa yang terjadi jika R_S dinaikkan menjadi 10 kΩ pada kapasitor yang sama? [Jawaban: Waktu start-up membesar 10× menjadi sekitar 553 ms (setengah detik lebih!)].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rangkaian pengatur urutan power-on sequencing IC.</p>

  <h4>Keterkaitan</h4>
  <p>Berkaitan erat dengan pemilihan kapasitor C_f pada Bab 9.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan kapasitor filter referensi 1.000 µF dengan resistor bias tinggi sehingga pembacaan ADC saat 1 detik pertama selalu meleset.</p>

  </details>

  <details>
  <summary><h3>E. Dampak Derau pada Pembacaan ADC Resolusi Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas teknik oversampling atau rata-rata digital.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghubungkan amplitudo derau Zener terhadap ukuran 1 LSB pada konverter analog-ke-digital (ADC) 10-bit, 12-bit, dan 16-bit.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Ukuran langkah 1 LSB = V_ref / 2^N (untuk ADC 10-bit dengan V_ref = 5,1 V: 1 LSB ≈ 4,98 mV).</li>
<li>Untuk ADC 12-bit: 1 LSB ≈ 1,25 mV; untuk ADC 16-bit: 1 LSB ≈ 77,8 µV.</li>
<li>Jika derau puncak-ke-puncak referensi Zener melampaui 1–2 LSB, bit-bit terbawah ADC akan bergetar acak (noisy reading).</li>
<li>Sumber: <a href="https://www.onsemi.com/pub/collateral/hbd854-d.pdf">onsemi HBD854/D Zener &amp; TVS Design Handbook</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ENOB (Effective Number of Bits) berkurang langsung apabila tegangan derau referensi menyaingi atau melebihi resolusi kuantisasi ADC.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Hitung 1 LSB = V_ref / 2^N.</li><li>Bandingkan V_noise(pp) referensi Zener terukur di osiloskop terhadap 1 LSB.</li><li>Tambahkan filter RC atau beralih ke referensi IC rendah derau untuk aplikasi ≥12-bit.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ADC 10-bit (5,1 V) memiliki 1 LSB = 4,98 mV; derau Zener terfilter 1 mV_pp masih sangat aman (&lt;0,25 LSB). Namun pada ADC 16-bit (1 LSB = 77,8 µV), derau 1 mV_pp setara ~13 LSB sehingga menghilangkan hampir 4 bit resolusi efektif! Latihan: Berapa ukuran 1 LSB untuk ADC 12-bit dengan V_ref = 5,1 V? [Jawaban: 5,1 / 4096 = 1,245 mV].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik oversampling atau rata-rata digital.</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan batas kelayakan dioda Zener sebagai referensi instrumen presisi.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai dioda Zener 5,1 V tanpa filter sebagai referensi ADC 16-bit eksternal sambil mengharapkan pembacaan stabil 16-bit.</p>

  </details>

</details>


<details>
<summary><h2>Bab 13: Aplikasi Clipping, Pembatas Tegangan, dan Proteksi Masukan</h2></summary>

<p><strong>Catatan:</strong> Merancang rangkaian pemotong gelombang (<em>clipper</em>/<em>limiter</em>) menggunakan dioda Zener tunggal maupun <em>back-to-back</em> untuk membatasi amplitudo sinyal AC dan DC.</p>


  <details>
  <summary><h3>A. Single-Zener Clipper (Pemotong Asimetris)</h3></summary>
  <p><strong>Catatan:</strong> Belum membahas proteksi kapasitif pada frekuensi tinggi (dibahas di Bab 13.D).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis pemotongan gelombang sinus menggunakan satu dioda Zener seri resistor pembatas R_S.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Pada setengah siklus positif (katoda positif terhadap anoda): dioda memotong puncak di +V_Z (daerah breakdown).</li>
<li>Pada setengah siklus negatif (anoda positif terhadap katoda): dioda terpanjar maju dan memotong puncak di −V_F ≈ −0,7 V!</li>
<li>Hasilnya adalah sinyal keluaran asimetris yang terpotong di antara −0,7 V dan +V_Z.</li>
<li>Sumber: <a href="https://www.digikey.com/en/products/detail/onsemi/1N5231B/977572">onsemi 1N5231B Single Zener Diode Specification (DigiKey)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Single-Zener <em>clipper</em> membatasi sinyal pada satu arah ke tegangan Zener V_Z dan pada arah berlawanan ke tegangan maju dioda silikon V_F (~0,7 V).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tempatkan resistor seri R_S di antara sumber sinyal AC dan node keluaran.</li><li>Pasang dioda Zener dari node keluaran ke ground (katoda ke atas untuk memotong positif di +V_Z).</li><li>Hitung arus puncak I_peak = (V_peak − V_Z) / R_S untuk memastikan keamanan daya.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Gelombang sinus ±10 V_peak masuk ke R_S = 1 kΩ diikuti Zener 1N5231B (5,1 V) menghadap ke atas. Setengah siklus positif terpotong rata di +5,1 V (arus puncak 4,9 mA), sedangkan setengah siklus negatif terpotong rata di sekitar −0,7 V (arus puncak 9,3 mA). Latihan: Apa bentuk keluaran jika arah pemasangan Zener dibalik? [Jawaban: Puncak positif terpotong di +0,7 V dan puncak negatif terpotong di −5,1 V].</p>

  <h4>Batas Cakupan</h4>
  <p>Belum membahas proteksi kapasitif pada frekuensi tinggi (dibahas di Bab 13.D).</p>

  <h4>Keterkaitan</h4>
  <p>Dasar bagi <em>clipper</em> simetris dua arah pada Subbab 13.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengharapkan satu dioda Zener 5,1 V memotong gelombang sinus secara simetris di +5,1 V dan −5,1 V (lupa konduksi forward −0,7 V!).</p>

  </details>

  <details>
  <summary><h3>B. Back-to-Back (Anti-Series) Zener Clipper Simetris</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas diode TVS bidirectional khusus lonjakan kilat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang pembatas tegangan dua arah simetris dengan menyambung dua dioda Zener identik secara berlawanan arah seri.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Sambungan anti-seri menghubungkan katoda-ke-katoda (atau anoda-ke-anoda).</li>
<li>Pada puncak positif, satu Zener bekerja di daerah breakdown (+V_Z) sementara Zener kedua terpanjar maju (+V_F).</li>
<li>Tegangan jepit total simetris berada di ±(V_Z + V_F)!</li>
<li>Sumber: <a href="https://www.digikey.com/en/products/detail/onsemi/1N5231B/977572">onsemi 1N5231B Single Zener Diode Specification (DigiKey)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Back-to-back</em> Zener <em>clipper</em> membatasi sinyal bipolar secara simetris pada level puncak ±(V_Z + V_F) dengan menghilangkan pemotongan −0,7 V dari dioda tunggal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Pilih dua buah dioda Zener identik dengan nilai V_Z = V_clamp(target) − 0,7 V.</li><li>Hubungkan secara seri berlawanan (anoda ke anoda atau katoda ke katoda) di antara node sinyal dan ground.</li><li>Tentukan resistor seri R_S untuk membatasi arus puncak pada amplitudo masukan maksimum.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menginginkan pemotongan sinyal audio simetris di sekitar ±5,8 V. Digunakan dua 1N5231B (5,1 V) seri berlawanan arah. Saat sinyal melampaui +5,8 V (atau −5,8 V), satu dioda mengalami breakdown 5,1 V dan pasangannya <em>forward bias</em> 0,7 V sehingga total jepit = ±(5,1 + 0,7) = ±5,8 V. Latihan: Jika menginginkan jepit mendekati ±5,4 V, berapa V_Z nominal yang perlu dipilih? [Jawaban: 5,4 − 0,7 = 4,7 V].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas diode TVS bidirectional khusus lonjakan kilat.</p>

  <h4>Keterkaitan</h4>
  <p>Sering diterapkan pada pemroses efek gitar/audio overdrive serta proteksi jalur AC.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menambahkan +0,7 V dari dioda yang terpanjar maju saat menghitung tegangan jepit total.</p>

  </details>

  <details>
  <summary><h3>C. Proteksi Masukan Mikrokontroler dan ADC (5 V / 3,3 V)</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas proteksi ESD IEC 61000-4-2 terakreditasi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang pembatas tegangan lebih pada pin digital/analog agar tegangan dari sensor industri tidak merusak gerbang CMOS.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Kombinasi resistor seri R_S dan dioda Zener 5,1 V (atau 3,3 V) menjepit tegangan lebih dari sensor 12 V/24 V.</li>
<li>Waspadai arus bocor I_R Zener pada tegangan tepat di bawah ambang (misalnya 3,0–3,3 V pada Zener 3,3 V lutut lunak) yang menurunkan akurasi pembacaan analog!</li>
<li>Untuk input logika digital, pembebanan arus bocor jauh lebih toleran dibandingkan input ADC presisi.</li>
<li>Sumber: <a href="https://www.vishay.com/docs/86338/bzx84_series.pdf">Vishay BZX84 Series Small Signal Zener Diodes Datasheet (Doc 86338)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Input clamp protection membatasi lonjakan tegangan masuk ke rentang aman mutlak pin IC (umumnya −0,3 V hingga V_DD + 0,3 V).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tentukan tegangan maksimum gangguan eksternal V_fault (misalnya +24 V).</li><li>Pilih R_S cukup besar untuk membatasi arus gangguan (misalnya 1–10 kΩ) namun cukup kecil untuk waktu pencuplikan ADC.</li><li>Verifikasi tegangan jepit V_clamp (termasuk toleransi V_Z(max)!) tidak melampaui Absolute Maximum Rating pin IC.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pin ADC 5 V diberi proteksi 1N4733A (5,1 V ±5%) dengan R_S = 2,2 kΩ dari sumber gangguan +24 V. Arus jepit maksimum hanya (24 − 5,1) / 2.200 = 8,6 mA. Namun pada kondisi ekstrem V_Z(max) = 5,36 V, periksa apakah V_DD + 0,3 V (5,3 V) dapat terlampaui — arus sangat kecil akan dibantu dioda ESD internal IC. Latihan: Mengapa Zener 3,3 V kurang ideal untuk input analog presisi 0–3,3 V? [Jawaban: Karena lutut kurva 3,3 V sangat lunak sehingga arus bocor besar sudah mengalir sejak 2,5–3,0 V dan merusak linearitas ADC!].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas proteksi ESD IEC 61000-4-2 terakreditasi.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung langsung ke pembahasan arus bocor I_R di Bab 3.A dan kapasitansi di Bab 13.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan Zener 5,1 V langsung tanpa resistor seri R_S pada pin masukan sensor 24 V.</p>

  </details>

  <details>
  <summary><h3>D. Pembebanan Kapasitif pada Clipper Sinyal Cepat</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas TVS array kapasitansi ultra-rendah USB 3.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi batas frekuensi operasi <em>clipper</em> Zener akibat kapasitansi deplesi C_d serta cara menguranginya menggunakan dioda pemulihan cepat seri.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Dioda Zener berdaya besar memiliki kapasitansi parasitik puluhan hingga ratusan pF yang membulatkan pulsa MHz.</li>
<li>Menyambung seri dioda sinyal cepat (seperti 1N4148, C_j ≤ 4 pF) dengan Zener menurunkan kapasitansi total C_total = (C_Z · C_1N4148) / (C_Z + C_1N4148) &lt; 4 pF!</li>
<li>Tegangan jepit total naik sebesar +V_F dari dioda 1N4148 (~0,7 V).</li>
<li>Sumber: <a href="https://ltwiki.org/files/SPICEdiodeModel.pdf">LTwiki The SPICE Diode Model</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Low-capacitance clamp menggabungkan seri dioda Zener dengan dioda sinyal kecil berkapasitansi sangat rendah guna menjaga integritas sinyal berkecepatan tinggi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Hitung frekuensi potong RC parasitik f_c = 1 / (2π · R_S · C_d).</li><li>Jika f_c mendekati atau di bawah frekuensi sinyal kerja, tambahkan dioda 1N4148 seri (arah berlawanan atau searah sesuai kebutuhan).</li><li>Verifikasi kenaikan tegangan jepit +0,7 V akibat dioda tambahan.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Zener dengan C_d = 120 pF diserikan dengan dioda cepat 1N4148 (C_j = 4 pF). Kapasitansi efektif jatuh menjadi (120 × 4) / (120 + 4) = 3,87 pF (turun lebih dari 30× lipat!). Dengan R_S = 1 kΩ, frekuensi potong melonjak dari 1,33 MHz menjadi 41,1 MHz! Latihan: Berapa tegangan jepit baru jika Zener 4,3 V diserikan dengan 1N4148? [Jawaban: V_clamp ≈ 4,3 + 0,7 = 5,0 V].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas TVS array kapasitansi ultra-rendah USB 3.0.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan konsep kapasitansi sambungan dari Bab 4.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan kapasitansi parasitik Zener saat melindungi jalur komunikasi UART/SPI/CAN berkecepatan tinggi.</p>

  </details>

  <details>
  <summary><h3>E. Menghitung Daya Rata-Rata Clipper pada Gelombang AC</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas rating energi lonjakan pulsa tunggal mikrosekon.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjamin keamanan termal dioda Zener dan resistor R_S saat terus-menerus memotong puncak gelombang sinus atau kotak.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Berbeda dari operasi DC tunak, pada sinyal AC dioda hanya menyerap arus puncak selama sebagian sudut fasa gelombang.</li>
<li>Untuk perkiraan konservatif cepat, hitung daya seolah arus puncak kontinu atau integralkan daya sesaat sepanjang siklus: P_avg = (1/T) ∫ v_Z(t)·i_Z(t) dt.</li>
<li>Pada gelombang kotak simetris beramplitudo ±V_sq, siklus kerja dioda tepat 50% pada tiap polaritas.</li>
<li>Sumber: <a href="https://www.onsemi.com/pub/collateral/hbd854-d.pdf">onsemi HBD854/D Zener &amp; TVS Design Handbook</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Duty-cycle <em>derating</em> memperhitungkan fraksi waktu konduksi sesungguhnya agar komponen <em>clipper</em> tidak dipilih terlalu besar atau justru terbakar saat beban AC kontinu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Identifikasi bentuk gelombang masukan (sinus, kotak, atau pulsa sesaat).</li><li>Hitung arus puncak I_peak = (V_peak − V_Z) / R_S.</li><li>Hitung disipasi daya rata-rata P_avg dan pastikan berada aman di bawah P_max(T_A).</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Gelombang kotak ±15 V (50% <em>duty cycle</em> positif, 50% negatif) dijepit dengan R_S = 220 Ω dan dua Zener <em>back-to-back</em> 5,1 V (V_clamp = ±5,8 V). Arus puncak saat positif adalah (15 − 5,8) / 220 = 41,8 mA. Masing-masing dioda mengalami breakdown 50% waktu (5,1 V × 41,8 mA × 0,5 = 106,6 mW) dan forward 50% waktu (0,7 V × 41,8 mA × 0,5 = 14,6 mW), total P_avg = 121,2 mW per dioda! Latihan: Berapa disipasi daya rata-rata pada resistor R_S = 220 Ω? [Jawaban: P_RS = I_peak² · R_S = 0,0418² × 220 = 0,384 W (pakai minimal 1 W)].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rating energi lonjakan pulsa tunggal mikrosekon.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi analisis termal dari Bab 5 dan Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap arus <em>clipper</em> selalu kecil tanpa mengecek disipasi daya resistor R_S pada gelombang kotak kontinu.</p>

  </details>

</details>


<details>
<summary><h2>Bab 14: Penggeser Level (Level Shifter), Penunda Tegangan, dan Rangkaian Bantu</h2></summary>

<p><strong>Catatan:</strong> Menggunakan jatuh tegangan balik V_Z tetap sebagai baterai DC seri untuk menggeser level tegangan, membentuk ambang hidup relay, atau memicu <em>crowbar</em>.</p>


  <details>
  <summary><h3>A. Level Shifter Tegangan DC Turun dengan Zener Seri</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas IC level translator digital dua arah I2C/SPI.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggeser turun level sinyal DC sebesar nilai V_Z (misalnya mengubah ayunan 10–15 V menjadi 4,9–9,9 V).</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Ketika arus mengalir melalui resistor pull-down R_pd melewati Zener yang terpanjar balik, keluaran selalu berada di V_out = V_in − V_Z.</li>
<li>Arus minimum harus dijaga ≥ I_ZK pada V_in(min) agar geseran tegangan tetap tepat sebesar V_Z.</li>
<li>Berguna untuk memantau deviasi kecil di atas tegangan DC besar (expanded-scale voltmeter).</li>
<li>Sumber: <a href="https://www.onsemi.com/pub/collateral/hbd854-d.pdf">onsemi HBD854/D Zener &amp; TVS Design Handbook</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Zener DC <em>level shifter</em> bertindak sebagai sumber tegangan offset seri yang mengurangi tegangan masukan sebesar konstanta V_Z tanpa meredam skala perubahan ΔV.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Hubungkan katoda Zener ke V_in dan anoda Zener ke V_out, lalu pasang resistor R_pd dari V_out ke ground.</li><li>Hitung R_pd = [V_in(min) − V_Z] / I_Z(min).</li><li>Pastikan perubahan ΔV_in tetap diteruskan penuh (1:1) ke V_out.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Memantau aki 12 V (rentang 11–14,5 V) pada masukan ADC 0–5 V. Digunakan Zener 10 V (V_out = V_in − 10 V → 1,0 V hingga 4,5 V). Jika R_pd = 200 Ω, pada V_in = 11 V arus bias 1,0/200 = 5 mA (cukup di atas I_ZK). Kenaikan 1 V pada aki tetap terbaca tepat +1 V pada ADC! Latihan: Mengapa teknik ini lebih sensitif daripada pembagi tegangan resistif biasa? [Jawaban: Karena pembagi tegangan mengecilkan perubahan ΔV, sedangkan <em>level shifter</em> Zener meneruskan 100% perubahan ΔV].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas IC level translator digital dua arah I2C/SPI.</p>

  <h4>Keterkaitan</h4>
  <p>Aplikasi non-regulator yang memperluas cakupan Bab 1.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang resistor R_pd terlalu besar (misalnya 100 kΩ) sehingga arus bias tidak mampu membuat Zener masuk breakdown.</p>

  </details>

  <details>
  <summary><h3>B. Penggeser Ambang Relay dan Sensor Otomotif</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas deteksi baterai dengan histeresis presisi komparator IC.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunda aktivasi koil relay atau transistor switch hingga tegangan sumber melampaui nilai ambang V_Z + V_BE.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Zener dipasang seri dengan jalur basis transistor NPN penggerak relay/LED.</li>
<li>Transistor baru mulai konduksi ketika V_in melampaui V_Z + V_BE(on) (~0,7 V).</li>
<li>Sangat berguna sebagai indikator tegangan baterai penuh/kosong yang sederhana.</li>
<li>Sumber: <a href="https://www.onsemi.com/pub/collateral/hbd854-d.pdf">onsemi HBD854/D Zener &amp; TVS Design Handbook</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Threshold detector seri Zener mengubah tegangan ambang pengaktifan transistor dari ~0,7 V menjadi V_Z + 0,7 V secara pasif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Pilih V_Z = V_threshold − 0,7 V.</li><li>Pasang resistor pembatas arus basis R_B seri dengan Zener dan resistor pull-down kecil (10 kΩ) dari basis ke ground agar transistor benar-benar mati di bawah ambang.</li><li>Verifikasi arus basis pada V_in tertinggi tidak melampaui batas daya Zener maupun transistor.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Indikator LED tegangan aki &gt;12,7 V memakai Zener 12 V seri R_B = 1 kΩ ke basis NPN 2N2222. Transistor mulai menyalakan LED sekitar V_in ≈ 12,0 + 0,7 = 12,7 V. Pada V_in = 14,4 V, arus basis adalah (14,4 − 12,7)/1.000 = 1,7 mA (aman). Latihan: Apa fungsi resistor 10 kΩ dari basis ke emitor/ground? [Jawaban: Membuang arus bocor I_R Zener ke ground agar LED tidak menyala redup di bawah tegangan ambang].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas deteksi baterai dengan histeresis presisi komparator IC.</p>

  <h4>Keterkaitan</h4>
  <p>Memanfaatkan karakteristik lutut tajam avalanche di atas 6 V dari Bab 2.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan resistor pull-down basis-emitor sehingga arus bocor Zener menyalakan transistor secara tidak sengaja.</p>

  </details>

  <details>
  <summary><h3>C. Penggerak Crowbar Tegangan Lebih dengan SCR</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas proteksi resettable PTC atau eFuse.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan dioda Zener sebagai pemicu presisi gate thyristor (SCR) untuk memutus sekering ketika tegangan rel catu daya melonjak berbahaya.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Saat tegangan rel V_CC melampaui V_Z + V_GT (tegangan picu gate SCR), Zener menghantar arus ke gate SCR.</li>
<li>SCR langsung menyala dan menghubung-singkatkan rel catu daya ke ground (<em>crowbar</em>), memaksa sekering input putus seketika.</li>
<li>Melindungi IC mahal dari kegagalan regulator seri yang hubung singkat.</li>
<li>Sumber: <a href="https://www.onsemi.com/pub/collateral/hbd854-d.pdf">onsemi HBD854/D Zener &amp; TVS Design Handbook</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Crowbar</em> protection adalah sistem proteksi aktif sekali jalan (latched) yang mengorbankan sekering input untuk menyelamatkan beban sensitif dari tegangan berlebih.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Pilih V_Z = V_trip − V_GT (contoh untuk trip 6,0 V pada V_GT ≈ 0,8 V, gunakan Zener 5,1 V atau 5,2 V).</li><li>Pasang resistor R_GK kecil (100 Ω–1 kΩ) dan kapasitor filter kecil (100 nF) paralel gate-katoda untuk mencegah false triggering akibat derau.</li><li>Pastikan arus trip SCR dan nilai I²t sekering terkoordinasi dengan baik.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Rel 5 V dilindungi <em>crowbar</em> dengan 1N4733A (5,1 V) dan SCR dengan V_GT = 0,8 V. Tegangan pemicu trip adalah V_trip = 5,1 + 0,8 = 5,9 V (cukup aman di atas 5,25 V normal namun segera aktif sebelum IC 6 V rusak). Latihan: Mengapa kapasitor 100 nF dari gate ke katoda sangat penting? [Jawaban: Agar lonjakan derau sesaat mikrodetik tidak memicu <em>crowbar</em> dan memutuskan sekering secara palsu].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas proteksi resettable PTC atau eFuse.</p>

  <h4>Keterkaitan</h4>
  <p>Terkait langsung dengan studi keamanan catu daya Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih V_Z tepat 5,1 V pada rel 5 V yang toleransinya naik ke 5,25 V tanpa menghitung batas bawah V_Z(min) (4,85 V) sehingga berisiko false trip.</p>

  </details>

  <details>
  <summary><h3>D. Regulator Referensi Tegangan untuk Gate MOSFET</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas driver MOSFET bootstrap frekuensi tinggi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melindungi oksida tipis gate-source (V_GS) MOSFET daya dari lonjakan tegangan tinggi menggunakan dioda Zener 10–15 V.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Batas tegangan V_GS(max) sebagian besar MOSFET daya adalah ±20 V.</li>
<li>Memasang Zener 12 V atau 15 V paralel dari gate ke source menjepit tegangan gate tetap aman meski tegangan sumber V_in mencapai 48 V atau lebih.</li>
<li>Pada aplikasi switching cepat, gunakan resistor gate R_G yang tepat dan perhatikan kapasitansi parasitik Zener.</li>
<li>Sumber: <a href="https://www.onsemi.com/pub/collateral/hbd854-d.pdf">onsemi HBD854/D Zener &amp; TVS Design Handbook</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gate clamp Zener menjaga tegangan penggerak gerbang MOSFET selalu berada di bawah batas dielektrik oksida V_GS(max) sambil tetap memberikan V_GS cukup untuk R_DS(on) minimum.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Pilih V_Z di atas ambang penjenuhan MOSFET (misalnya 12 V) dan di bawah 80% dari V_GS(max) (≤16 V).</li><li>Hubungkan katoda ke gate dan anoda ke source sedekat mungkin dengan kaki MOSFET.</li><li>Tambahkan resistor pembatas arus pada jalur bias gate bila penggerak berasal dari tegangan tinggi.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: High-side P-channel MOSFET digunakan sebagai proteksi polaritas terbalik pada sistem 24 V–36 V. Jika sumber ditarik ke 36 V sementara gate di-ground, V_GS mencapai −36 V yang langsung menghancurkan oksida gate! Memasang Zener 12 V antara gate dan source bersama resistor bias 10 kΩ mengunci |V_GS| tepat di 12 V. Latihan: Berapa arus statis melalui resistor 10 kΩ pada V_in = 36 V? [Jawaban: I = (36 − 12) / 10.000 = 2,4 mA].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas driver MOSFET bootstrap frekuensi tinggi.</p>

  <h4>Keterkaitan</h4>
  <p>Contoh praktis penggunaan Zener di luar regulasi rel utama.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang Zener gate jauh di sisi konektor input dengan jalur PCB panjang sehingga induktansi parasitik tetap meloloskan spike tegangan.</p>

  </details>

  <details>
  <summary><h3>E. Pembangkit Tegangan Miring dan Snubber Sederhana dengan Zener</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas <em>snubber</em> RC atau TVS daya tinggi otomotif.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memanfaatkan tegangan jepit tetap dioda Zener untuk mempercepat pembuangan energi induktif pada kumparan relay dan solenoida.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Dioda <em>flyback</em> biasa mengunci tegangan kumparan di ~0,7 V sehingga peluruhan arus (di/dt = V/L) berjalan lambat dan kontak relay mudah terbakar akibat busur listrik.</li>
<li>Menyambungkan dioda Zener seri berlawanan (<em>anti-series</em>) dengan dioda <em>flyback</em> memungkinkan tegangan peluruhan naik ke V_Z + 0,7 V!</li>
<li>Peluruhan arus menjadi puluhan kali lebih cepat: t_decay ∝ L / (V_Z + 0,7).</li>
<li>Sumber: <a href="https://www.onsemi.com/pub/collateral/hbd854-d.pdf">onsemi HBD854/D Zener &amp; TVS Design Handbook</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Zener-assisted <em>flyback</em> clamp mempercepat pelepasan energi induktif kumparan dengan menetapkan tegangan balik terukur di bawah rating V_CE(max) transistor penggerak.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Hitung tegangan puncak pada kolektor/drain transistor: V_peak = V_CC + V_Z + 0,7 V.</li><li>Pastikan V_peak ≤ 0,75 · V_CE(max) transistor penggerak.</li><li>Periksa energi satu kali pelepasan E = ½ · L · I² masih jauh di bawah batas pulsa Zener.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Relay 12 V (I = 100 mA) digerakkan NPN ber-V_CE(max) = 60 V. Dengan dioda <em>flyback</em> biasa (0,7 V), tegangan kolektor hanya 12,7 V namun relay lambat membuka. Jika ditambah Zener 24 V anti-seri, tegangan kolektor terpotong di 12 + 24 + 0,7 = 36,7 V (masih aman di bawah 60 V), dan laju pembuangan energi meningkat 24,7 / 0,7 ≈ <strong>35× lebih cepat</strong>! Latihan: Mengapa dioda PN biasa tetap wajib dipasang seri berlawanan dengan Zener? [Jawaban: Agar saat relay dinyalakan normal (+12 V), arus tidak mengalir pintas melalui Zener dalam mode <em>forward bias</em>].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas <em>snubber</em> RC atau TVS daya tinggi otomotif.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan konsep <em>back-to-back</em> Zener dari Bab 13.B pada beban induktif.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang Zener sendirian paralel koil relay tanpa dioda pemblokir seri sehingga terjadi hubung singkat saat koil diberi tegangan.</p>

  </details>

</details>


<details>
<summary><h2>Bab 15: Penanganan Pulsa, Arus Lonjakan (I_ZSM), dan Batas Energi</h2></summary>

<p><strong>Catatan:</strong> Memahami perbedaan perilaku termal dioda Zener pada kondisi DC kontinu versus pulsa transien tunggal berdurasi singkat.</p>


  <details>
  <summary><h3>A. Arus Lonjakan Non-Repetitif (I_ZSM) vs Arus Kontinu (I_ZM)</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas pengujian lonjakan petir 10/1000 µs TVS kelas industri.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan kemampuan Zener menahan arus besar selama beberapa milidetik dibanding batas arus tunak DC.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Pada pulsa singkat (misalnya 1 ms atau 8,3 ms), panas belum sempat menyebar ke casing sehingga hanya kapasitas termal die silikon yang membatasi kenaikan suhu.</li>
<li>Oleh sebab itu, batas daya pulsa P_ZSM jauh lebih besar daripada P_tot kontinu (bisa puluhan kali lipat pada durasi mikrodetik).</li>
<li>Pada 1N4733A, <em>datasheet</em> membedakan jelas I_ZM kontinu (178 mA) dari arus lonjakan I_ZSM (890 mA pada pulsa standar <em>datasheet</em>).</li>
<li>Sumber: <a href="https://www.vishay.com/docs/85816/1n4728a.pdf">Vishay 1N4728A–1N4761A Zener Diodes Datasheet (Doc 85816)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>I_ZSM (maximum surge current) adalah arus balik puncak satu kali (non-repetitive) yang dapat diserap dioda dalam lebar pulsa uji tertentu tanpa menyebabkan kerusakan termal permanen.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Periksa lebar pulsa dan bentuk gelombang (eksponensial atau kotak) pada kurva P_ZSM di <em>datasheet</em>.</li><li>Hitung daya puncak pulsa P_peak = V_Z(clamp) · I_peak.</li><li>Pastikan P_peak berada di bawah batas kurva <em>datasheet</em> untuk lebar pulsa yang sesuai.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada 1N4733A, I_ZM kontinu adalah 178 mA sementara I_ZSM tercatat 890 mA (5× lipat lebih besar!). Pada lonjakan arus 500 mA selama 5 ms, tegangan jepit akan sedikit naik di atas 5,1 V akibat resistansi dinamis r_z sehingga energi pulsa harus dihitung memakai tegangan jepit aktual. Latihan: Bolehkah I_ZSM = 890 mA dialirkan berulang setiap 10 ms secara terus-menerus? [Jawaban: Tidak! Rata-rata daya tinggi akan segera melebihi batas termal DC 1 W dan merusak dioda].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengujian lonjakan petir 10/1000 µs TVS kelas industri.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi batas arus kontinu I_ZM dari Bab 3.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan arus lonjakan sesaat I_ZSM dengan kemampuan arus kerja regulasi kontinu.</p>

  </details>

  <details>
  <summary><h3>B. Kurva Impedansi Termal Transien (Z_θJA)</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas pemodelan elemen hingga CFD termal 3D.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membaca grafik resistansi termal efektif terhadap lebar pulsa dan <em>duty cycle</em> guna memperkirakan kenaikan suhu die pada beban berdenyut.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Untuk pulsa sangat pendek, resistansi termal efektif Z_θ(t) jauh lebih kecil daripada R_θJA tunak.</li>
<li>Untuk pulsa berulang dengan <em>duty cycle</em> D = t_pulse / T, digunakan kurva Z_θ(t, D) dari pabrikan.</li>
<li>Kenaikan suhu puncak: ΔT_j(peak) = P_peak · Z_θ(t, D).</li>
<li>Sumber: <a href="https://www.onsemi.com/pub/collateral/hbd854-d.pdf">onsemi HBD854/D Zener &amp; TVS Design Handbook</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Impedansi termal transien Z_θJA(t) memodelkan kapasitas panas internal chip semikonduktor saat menghadapi pulsa daya singkat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tentukan lebar pulsa t_p dan <em>duty cycle</em> D.</li><li>Baca nilai Z_θJA dari kurva <em>datasheet</em> pada titik potong (t_p, D).</li><li>Verifikasi T_j(peak) = T_A + P_peak · Z_θJA ≤ T_j(max).</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah Zener dengan R_θJA tunak 300 K/W memiliki impedansi transien efektif Z_θ = 30 K/W untuk pulsa tunggal 10 ms. Jika menerima pulsa daya 3 W selama 10 ms pada T_A = 25 °C, kenaikan suhu die hanya ΔT_j = 3 × 30 = 90 °C (T_j = 115 °C, aman di bawah 175 °C!). Latihan: Apa yang terjadi jika pulsa 3 W tersebut berubah menjadi arus DC kontinu? [Jawaban: Menggunakan R_θJA = 300 K/W, T_j teoretis melonjak menjadi 25 + 900 = 925 °C — langsung hancur!].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemodelan elemen hingga CFD termal 3D.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan analisis termal keadaan tunak Bab 5.C ke dunia pulsa nyata.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai rumus ΔT = P_peak · R_θJA(DC) pada pulsa singkat sehingga menghasilkan desain komponen yang jauh terlalu mahal/besar.</p>

  </details>

  <details>
  <summary><h3>C. Keterbatasan Dioda Zener untuk Proteksi ESD dan Lonjakan Besar</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas varistor MOV atau gas discharge tube (GDT).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali kapan harus mengganti dioda Zener standar dengan dioda TVS (Transient Voltage Suppressor) khusus.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Dioda Zener dioptimalkan untuk akurasi tegangan V_Z dan impedansi stabil pada daya DC kecil.</li>
<li>Dioda TVS dirancang khusus dengan die jauh lebih luas, sambungan mekanis kuat, dan respons nanodetik untuk menyerap energi joule/kW sesaat.</li>
<li>Jika ancaman utama adalah lonjakan listrik induktif besar atau ESD 8–15 kV kontak udara, TVS jauh lebih andal.</li>
<li>Sumber: <a href="https://www.onsemi.com/pub/collateral/hbd854-d.pdf">onsemi HBD854/D Zener &amp; TVS Design Handbook</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>TVS adalah kerabat dekat dioda Zener/avalanche yang direkayasa khusus untuk kapasitas daya pulsa puncak (P_PP = 400 W s.d. ribuan watt) pada durasi mikrodetik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tentukan apakah aplikasi memerlukan regulasi tegangan DC kontinu atau hanya proteksi lonjakan jarang terjadi.</li><li>Jika lonjakan arus mencapai puluhan ampere, pilih TVS dengan rating P_PP sesuai standar.</li><li>Pastikan tegangan stand-off V_RWM TVS berada di atas tegangan kerja normal sirkuit.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada rel suplai 12 V otomotif yang rawan lonjakan load dump puluhan volt, dioda Zener 1N4742A (12 V, 1 W) akan langsung pecah menjadi hubung singkat. Sebaliknya TVS SMBJ15A mampu menyerap pulsa puncak 600 W (10/1000 µs) dengan selamat. Latihan: Mengapa TVS tidak ideal dijadikan pengganti referensi tegangan ADC? [Jawaban: Karena rentang toleransi breakdown TVS lebih lebar dan parameter Z_ZT tidak dirancang untuk referensi statis presisi].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas varistor MOV atau gas discharge tube (GDT).</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan batas penggunaan Zener dari Bab 1.D secara kuantitatif.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis 'proteksi ESD 15 kV' hanya dengan mengandalkan satu dioda Zener kaca 500 mW DO-35.</p>

  </details>

  <details>
  <summary><h3>D. Menghitung Tegangan Jepit Aktual pada Arus Puncak</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas induktansi lead kawat di/dt pada lonjakan nanodetik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memprediksi kenaikan tegangan jepit V_clamp di atas V_Z nominal ketika dioda menyerap pulsa arus besar.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Persamaan linier pendekatan: V_clamp ≈ V_Z(nom) + (I_peak − I_ZT) · r_z.</li>
<li>Pada pulsa besar ratusan mA hingga beberapa ampere, jatuh tegangan tambahan I_peak · r_z dapat menaikkan V_clamp cukup jauh di atas batas IC!</li>
<li>Tegangan jepit inilah yang wajib dibandingkan terhadap Absolute Maximum Rating komponen yang dilindungi.</li>
<li>Sumber: <a href="https://www.vishay.com/docs/85816/1n4728a.pdf">Vishay 1N4728A–1N4761A Zener Diodes Datasheet (Doc 85816)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Clamping voltage</em> (V_C) adalah tegangan aktual maksimum yang terukur di terminal dioda saat dilalui arus puncak gangguan I_peak.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Ambil V_Z(max), I_ZT, dan Z_ZT dari <em>datasheet</em>.</li><li>Hitung V_clamp = V_Z(max) + (I_peak − I_ZT) · Z_ZT.</li><li>Pastikan V_clamp &lt; V_abs_max IC yang dilindungi; jika tidak, perbesar resistor seri R_S.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 1N4733A (V_Z(max) = 5,36 V, I_ZT = 49 mA, Z_ZT = 7 Ω) menerima lonjakan arus puncak 300 mA. Tegangan jepit aktual melonjak menjadi V_clamp ≈ 5,36 + (0,300 − 0,049) × 7 = 5,36 + 1,76 = <strong>7,12 V</strong>! Tegangan ini sudah berisiko merusak IC logika 5 V (batas maks 6,0 V). Latihan: Berapa resistansi seri tambahan agar arus puncak turun di bawah 100 mA dari sumber gangguan 24 V? [Jawaban: R_S ≥ (24 − 5,5)/0,100 = 185 Ω; pakai 220 Ω].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas induktansi lead kawat di/dt pada lonjakan nanodetik.</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan bahaya pemakaian Zener tunggal untuk proteksi IC presisi.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap tegangan di terminal IC akan selalu tepat 5,1 V saat Zener menyerap arus lonjakan ratusan miliampere.</p>

  </details>

  <details>
  <summary><h3>E. Efek Pemanasan Seketika dan Shift Tegangan Pulsa</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas teknik pencocokan ballasting aktif.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi bagaimana kenaikan suhu die selama pulsa energi tinggi menggeser tegangan tembus ke atas (pada avalanche) atau ke bawah (pada <em>tunneling</em>).</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Selama pulsa panjang berenergi tinggi, suhu die melonjak puluhan derajat sebelum pulsa berakhir.</li>
<li>Pada dioda avalanche (&gt;6 V, S_Z &gt; 0), pemanasan menaikkan V_Z lebih tinggi lagi di akhir pulsa (efek menguntungkan untuk pembagian arus paralel, namun menaikkan V_clamp).</li>
<li>Pada dioda <em>tunneling</em> (&lt;5 V, S_Z &lt; 0), pemanasan menurunkan V_Z sehingga arus justru makin menumpuk (rawan <em>thermal runaway</em> lokal bila diparalel).</li>
<li>Sumber: <a href="https://www.onsemi.com/pub/collateral/hbd854-d.pdf">onsemi HBD854/D Zener &amp; TVS Design Handbook</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Thermal coefficient feedback menjelaskan interaksi dua arah antara pemanasan pulsa sesaat dan pergeseran tegangan tembus V_Z selama kejadian gangguan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Identifikasi tanda koefisien suhu S_Z dari nilai tegangan V_Z.</li><li>Perkirakan kenaikan suhu pulsa ΔT_j = P_peak · Z_θ(t).</li><li>Tambahkan koreksi ΔV_T = S_Z · ΔT_j pada estimasi V_clamp akhir.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dioda avalanche 12 V (S_Z = +7,5 mV/°C) mengalami lonjakan suhu pulsa ΔT_j = +80 °C selama lonjakan 10 ms. Pergeseran termal menaikkan tegangan jepit sebesar ΔV_T = +7,5 mV/°C × 80 °C = +0,60 V tambahan di atas kenaikan akibat I_peak·r_z. Latihan: Mengapa memparalel dua dioda Zener 3,3 V langsung tanpa resistor penyeimbang sangat berbahaya? [Jawaban: Karena S_Z negatif menyebabkan dioda yang sedikit lebih panas turun tegangannya dan merebut hampir seluruh arus hingga terbakar!].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik pencocokan ballasting aktif.</p>

  <h4>Keterkaitan</h4>
  <p>Menjawab pertanyaan klasik apakah dioda Zener boleh disambung paralel.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyambung paralel dua buah dioda Zener untuk 'menggandakan rating daya' tanpa resistor ballasting.</p>

  </details>

</details>


<details>
<summary><h2>Bab 16: Membaca Datasheet Dioda Zener dan Memilih Paket Komponen</h2></summary>

<p><strong>Catatan:</strong> Menguasai pembacaan spesifikasi teknis resmi dari Vishay/onsemi (1N4733A, 1N5231B, BZX84, BZX55) serta mencocokkan paket fisik ke kebutuhan PCB.</p>


  <details>
  <summary><h3>A. Perbandingan Langsung 1N4733A vs 1N5231B vs BZX84C5V1</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas seri Zener otomotif AEC-Q101 daya &gt;5 W.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan tiga seri dioda Zener 5,1 V paling populer di industri berdasarkan rating daya, paket, arus uji I_ZT, dan impedansi.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>1N4733A (DO-41): P_D = 1 W, I_ZT = 49 mA, Z_ZT ≤ 7 Ω, I_ZM = 178 mA, I_R ≤ 10 µA @ 1 V.</li>
<li>1N5231B (DO-35): P_tot = 500 mW, Z_ZT ≤ 17 Ω (I_ZT = 20 mA), I_R ≤ 5 µA @ 2 V, V_F ≤ 1,2 V @ 200 mA.</li>
<li>BZX84C5V1 (SOT-23 SMD): V_Z = 4,85–5,36 V @ I_ZT = 5 mA, Z_ZT ≤ 60 Ω, Z_ZK ≤ 480 Ω @ 1 mA, I_R ≤ 2 µA @ 2 V.</li>
<li>Sumber: <a href="https://www.vishay.com/docs/85816/1n4728a.pdf">Vishay 1N4728A–1N4761A Zener Diodes Datasheet (Doc 85816)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemilihan komponen optimal selalu didasarkan pada keselarasan arus kerja aktual aplikasi dengan titik uji arus I_ZT pabrikan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Jika arus bias kecil (1–5 mA) dan butuh ukuran ringkas SMD, pilih BZX84C5V1.</li><li>Jika arus bias menengah (10–25 mA) pada PCB <em>through-hole</em>, pilih 1N5231B atau BZX55C5V1.</li><li>Jika butuh disipasi daya lebih besar (25–100 mA) atau ketahanan lonjakan lebih baik, pilih 1N4733A.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah modul sensor bertenaga rendah hanya mampu menyisihkan arus bias 5 mA untuk referensi 5,1 V. Memakai BZX84C5V1 tepat pada I_ZT = 5 mA memberikan akurasi tegangan terbaik dalam paket SOT-23 kecil. Latihan: Mengapa 1N4733A bukan pilihan terbaik pada arus bias 5 mA? [Jawaban: Karena 5 mA hanya ~10% dari arus uji optimalnya 49 mA sehingga impedansi dinamis naik jauh di atas 7 Ω dan tegangan turun di bawah 5,1 V].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas seri Zener otomotif AEC-Q101 daya &gt;5 W.</p>

  <h4>Keterkaitan</h4>
  <p>Merangkum seluruh data komponen primer yang tersebar di Bab 1 hingga Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih 1N4733A hanya karena 'lebih besar watt-nya lebih aman' meski desain hanya memakai arus 2 mA.</p>

  </details>

  <details>
  <summary><h3>B. Membaca Tabel Absolute Maximum Ratings vs Electrical Characteristics</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas sertifikasi RoHS/REACH secara mendetail.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan batas kelangsungan hidup komponen (tidak boleh dilampaui) dari parameter kinerja normal (dijamin pada kondisi uji).</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Absolute Maximum Ratings: P_tot, T_j(max), T_stg, I_ZM — melanggar ini merusak komponen permanen.</li>
<li>Electrical Characteristics: V_Z(min/nom/max), Z_ZT, Z_ZK, I_R, V_F — dijamin pabrikan pada suhu uji spesifik (25 °C).</li>
<li>Perhatikan catatan kaki kondisi pengukuran (misalnya panjang kaki standar 9,5 mm atau ukuran pad tembaga FR-4).</li>
<li>Sumber: <a href="https://www.digikey.com/en/products/detail/onsemi/1N5231B/977572">onsemi 1N5231B Single Zener Diode Specification (DigiKey)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Absolute Maximum Rating adalah batas stres kerusakan, bukan titik operasi kerja normal yang disarankan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Selalu cek catatan kaki suhu ambien/lead pada nilai P_tot.</li><li>Beri jarak aman minimal 30%–50% di bawah semua angka Absolute Maximum Ratings.</li><li>Gunakan nilai maksimum Z_ZT dan I_R (bukan nilai tipikal) untuk perhitungan <em>worst-case</em>.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada <em>datasheet</em> 1N5231B, suhu operasi tercatat −65 °C hingga +200 °C. Ini tidak berarti rangkaian aman dirancang agar die bekerja di +195 °C secara permanen; desain profesional membatasi T_j kerja ≤ 125–150 °C. Latihan: Mengapa ukuran pad tembaga pada paket SMD SOT-23 memengaruhi rating P_tot? [Jawaban: Karena panas dibuang terutama melalui kaki solder ke jalur tembaga PCB, bukan lewat konveksi bodi plastik kecil].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sertifikasi RoHS/REACH secara mendetail.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi panduan wajib dalam verifikasi BOM produksi.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan catatan kaki kondisi pengujian pada tabel <em>datasheet</em>.</p>

  </details>

  <details>
  <summary><h3>C. Pemilihan Paket: Through-Hole (DO-35, DO-41) vs SMD (SOD-123, SOT-23)</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas paket chip-scale wafer-level (WLP/0201).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyesuaikan bentuk fisik, ukuran papan, kemudahan perakitan, dan performa termal paket dioda Zener.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>DO-35 (kaca axial, 500 mW): mudah dipasang di breadboard dan prototipe, sensitif terhadap tekukan kaki terlalu dekat badan kaca.</li>
<li>DO-41 (plastik/epoksi axial, 1 W): kokoh untuk prototipe dan industri ringan, membutuhkan jarak kaki cukup untuk disipasi panas.</li>
<li>SOT-23 &amp; SOD-123/SOD-323 (SMD): standar produksi massal modern, induktansi parasitik rendah, butuh desain land pattern termal memadai.</li>
<li>Sumber: <a href="https://www.vishay.com/docs/86338/bzx84_series.pdf">Vishay BZX84 Series Small Signal Zener Diodes Datasheet (Doc 86338)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Paket komponen menentukan metode perakitan (manual/wave vs reflow SMD), ketahanan mekanis, serta jalur pembuangan panas utama menuju PCB.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Gunakan DO-35/DO-41 pada tahap uji breadboard dan prototipe awal.</li><li>Beralih ke SOT-23/SOD-123 untuk PCB produksi akhir agar hemat ruang dan induktansi rendah.</li><li>Perlebar copper pour di sekitar pad katoda SMD untuk menurunkan R_θJA efektif.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Paket BZX84C5V1 (SOT-23) hanya menggunakan ruang PCB ~3 × 2,5 mm dibandingkan DO-41 (~10 × 3 mm termasuk tekukan kaki), sekaligus memangkas induktansi kaki parasitik dari ~10 nH menjadi ~2 nH. Latihan: Risiko mekanis apa yang sering terjadi saat memasang dioda kaca DO-35? [Jawaban: Menekuk kaki tepat di pangkal kaca dapat meretakkan segel hermetik dan menyebabkan korosi/kegagalan dini].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas paket chip-scale wafer-level (WLP/0201).</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung langsung ke desain layout PCB dan pengujian prototipe.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai footprint SMD minimum tanpa copper area memadai ketika mendisipasi daya mendekati rating maksimum.</p>

  </details>

  <details>
  <summary><h3>D. Penandaan Fisik, Kode SMD, dan Pencegahan Salah Pasang</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas standar pengkodean reel tape-and-reel.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali kode pita warna pada dioda kaca serta kode marking 2–3 karakter pada paket SOT-23 untuk menghindari kesalahan perakitan.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Pada paket axial (DO-35/DO-41), cincin/pita tunggal selalu menandai terminal <strong>katoda</strong>.</li>
<li>Pada paket SMD SOT-23 (BZX84), marking 3 karakter (misalnya pada Vishay Doc 86338: <strong>G58</strong> untuk BZX84C5V1, <strong>G59</strong> untuk BZX84C5V6) membedakan tegangan Zener.</li>
<li>Satu dari tiga pin SOT-23 umumnya NC (Not Connected) atau dipakai konfigurasi dual Zener.</li>
<li>Sumber: <a href="https://www.vishay.com/docs/86338/bzx84_series.pdf">Vishay BZX84 Series Small Signal Zener Diodes Datasheet (Doc 86338)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Marking code</em> adalah sandi identifikasi singkat pada badan paket SMD berukuran mikro tempat penulisan nomor bagian penuh secara fisik tidak memungkinkan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Selalu cek tabel <em>Marking Code</em> di halaman awal <em>datasheet</em> pabrikan (jangan mengandalkan ingatan kode antar-pabrikan karena bisa berbeda!).</li><li>Pastikan orientasi silkscreen katoda di PCB jelas terbaca saat perakitan manual maupun inspeksi AOI.</li><li>Lakukan uji cepat mode dioda multimeter sebelum menyolder komponen tanpa label jelas.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada <em>datasheet</em> Vishay BZX84 Series (Doc 86338), kode marking <strong>G58</strong> secara spesifik mengacu ke BZX84C5V1 (5,1 V ±5%), sedangkan <strong>G59</strong> mengacu ke BZX84C5V6 (5,6 V ±5%). Latihan: Jika menemukan komponen SOT-23 bekas berlabel 'G58', bagaimana memverifikasi apakah benar BZX84C5V1 secara elektrik? [Jawaban: Uji dengan sumber arus kecil 5 mA melalui resistor pembatas; tegangan jatuh balik terukur seharusnya berada di rentang 4,85–5,36 V].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas standar pengkodean reel tape-and-reel.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi praktik inspeksi fisik laboratorium di Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar kode marking SMD dari satu produsen ke produsen lain tanpa mengecek <em>datasheet</em> masing-masing.</p>

  </details>

  <details>
  <summary><h3>E. Daftar Periksa (Checklist) Pemilihan Zener Sebelum Desain PCB</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas standar kualifikasi aerospace/militer MIL-PRF-19500.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun checklist teknis ringkas 7 poin untuk memastikan komponen Zener yang dipilih sudah benar di seluruh parameter kritis.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>1. V_Z nominal dan toleransi (±2% atau ±5%) sesuai <em>error budget</em>.</li>
<li>2. Arus bias kerja I_Z(min) &gt; I_ZK dan dekat dengan I_ZT.</li>
<li>3. Disipasi daya terburuk P_Z(max) ≤ 60%–70% P_max(T_A) setelah <em>derating</em> suhu.</li>
<li>4. Impedansi Z_ZT memadai untuk target regulasi beban dan penolakan riak.</li>
<li>5. Arus bocor I_R tidak mengganggu rangkaian sumber berimpedansi tinggi.</li>
<li>6. Kapasitansi C_d sesuai kecepatan sinyal pada aplikasi <em>clipper</em>.</li>
<li>7. Paket, <em>marking code</em>, dan nomor bagian lengkap telah diverifikasi di <em>datasheet</em> resmi.</li>
<li>Sumber: <a href="https://www.vishay.com/docs/86338/bzx84_series.pdf">Vishay BZX84 Series Small Signal Zener Diodes Datasheet (Doc 86338)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Checklist desain mengurangi risiko kesalahan manusia klasik saat transisi dari perhitungan skematik menuju fabrikasi PCB.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Verifikasi ketujuh poin di atas secara berurutan pada setiap instansi Zener di skematik.</li><li>Catat sumber <em>datasheet</em> dan revisi dokumen pada dokumentasi proyek.</li><li>Lanjutkan ke simulasi SPICE (Bab 17) sebelum memesan PCB.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebelum mengirim Gerber ke pabrik PCB, pengecekan checklist menemukan bahwa Zener proteksi pin ADC memakai V_Z = 3,3 V dengan arus bocor terlalu besar pada tegangan sensor 2,8 V, sehingga segera diganti dengan skema clamp resistor + rel catu daya. Latihan: Poin mana yang paling krusial saat bekerja di suhu ruang mesin 75 °C? [Jawaban: Poin 3 — <em>derating</em> daya terhadap suhu ambien maksimum].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas standar kualifikasi aerospace/militer MIL-PRF-19500.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan penutup teori menuju simulasi di Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung melakukan pemesanan PCB produksi sebelum memeriksa kembali toleransi dan <em>derating</em> termal Zener.</p>

  </details>

</details>


<details>
<summary><h2>Bab 17: Pemodelan dan Simulasi Dioda Zener dalam SPICE</h2></summary>

<p><strong>Catatan:</strong> Membangun dan memverifikasi model .model D dioda Zener di LTspice/ngspice guna menguji kurva I-V, regulasi, riak, suhu, dan transien clipping.</p>


  <details>
  <summary><h3>A. Parameter Inti Model Dioda Zener di SPICE</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas model subcircuit (<code>.subckt</code>) bertingkat kompleks pabrikan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami arti parameter <code>.model</code> standar SPICE yang mengendalikan daerah breakdown, kemiringan dinamis, dan arus bocor.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li><code>BV</code>: tegangan tembus balik nominal (<em>reverse breakdown</em> voltage, nilai positif dalam volt).</li>
<li><code>IBV</code>: arus balik tepat pada tegangan <code>BV</code> (ampere).</li>
<li><code>RS</code>: resistansi seri ohmik internal yang ikut mengendalikan kemiringan linier di daerah arus tinggi.</li>
<li><code>IS</code>, <code>N</code>: parameter daerah <em>forward bias</em> dan arus saturasi balik.</li>
<li>Sumber: <a href="https://ltwiki.org/files/SPICEdiodeModel.pdf">LTwiki The SPICE Diode Model</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Model SPICE dasar mensimulasikan daerah tembus Zener menggunakan suku eksponensial tambahan yang ditentukan oleh pasangan <code>(BV, IBV)</code> ditambah jatuh tegangan <code>RS</code>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Ambil nilai <code>V_Z</code> pada <code>I_ZT</code> dari <em>datasheet</em> sebagai acuan awal <code>BV</code> dan <code>IBV</code>.</li><li>Atur <code>RS</code> mendekati nilai <code>Z_ZT</code> <em>datasheet</em> dikurangi resistansi eksponensial intrinsic.</li><li>Verifikasi kurva I-V hasil sweep DC terhadap titik <em>datasheet</em> (<code>I_ZK</code>, <code>I_ZT</code>, <code>I_ZM</code>).</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Deklarasi model sederhana untuk 1N4733A: <code>.model D1N4733A D(IS=1e-14 N=1.0 BV=5.1 IBV=49m RS=4 CJO=150p VJ=0.75 M=0.33)</code>. Pada arus 49 mA, jatuh tegangan mendekati 5,1 V dengan kemiringan mendekati <em>datasheet</em>. Latihan: Apa yang terjadi jika lupa mengisi parameter <code>BV</code> pada model dioda biasa? [Jawaban: Dioda tidak akan pernah mengalami breakdown di SPICE dan tegangan balik akan naik tak terbatas tanpa terjepit!].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas model subcircuit (<code>.subckt</code>) bertingkat kompleks pabrikan.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan parameter <em>datasheet</em> Bab 16 langsung ke lingkungan simulasi.</p>

  <h4>Kesalahan umum</h4>
  <p>Menguji rangkaian regulator di SPICE memakai komponen <code>D</code> generik bawaan yang tidak memiliki parameter <code>BV</code>.</p>

  </details>

  <details>
  <summary><h3>B. Simulasi Sweep DC untuk Kurva I-V dan Regulasi</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas skrip optimasi parametrik Python-PySpice.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjalankan analisis <code>.dc</code> di LTspice/ngspice untuk memplot kurva I-V Zener lengkap dan mengukur garis beban serta regulasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Sweep sumber tegangan negatif (atau membalik orientasi dioda) dari 0 V hingga melewati <code>V_Z</code> untuk menampilkan kurva breakdown.</li>
<li>Sweep <code>V_in</code> dari <code>V_in(min)</code> ke <code>V_in(max)</code> guna memplot langsung kurva <em>line regulation</em> <code>V_out(V_in)</code>.</li>
<li>Sweep arus beban <code>I_load</code> dari 0 hingga <code>I_load(max)</code> guna memplot <em>load regulation</em> <code>V_out(I_load)</code>.</li>
<li>Sumber: <a href="https://ltwiki.org/files/SPICEdiodeModel.pdf">LTwiki The SPICE Diode Model</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Analisis DC sweep menghitung solusi titik kerja statis rangkaian pada ratusan nilai variabel masukan secara berurutan tanpa efek kapasitansi transien.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Buat skematik regulator shunt dengan <code>V_in</code>, <code>R_S</code>, model Zener, dan sumber arus beban <code>I_load</code>.</li><li>Tambahkan direktif <code>.dc V1 0 15 0.1</code> untuk mengamati tegangan start-up hingga regulasi.</li><li>Gunakan kursor grafik untuk membaca nilai kemiringan <code>ΔV_out / ΔV_in</code>.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan <code>.dc Iload 0 50m 1m</code> pada regulator 1N4733A (<code>V_in = 12 V</code>, <code>R_S = 150 Ω</code>), grafik langsung memperlihatkan tegangan <code>V_out</code> melandai turun stabil dari sekitar 5,15 V (0 mA) ke 4,90 V (40 mA), lalu anjlok tajam begitu <code>I_Z</code> melewati titik lutut di atas 45 mA. Latihan: Bagaimana cara menghitung langsung <code>r_z</code> dari plot kurva <code>.dc</code>? [Jawaban: Baca selisih tegangan ΔV dibagi selisih arus ΔI pada segmen datar breakdown].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas skrip optimasi parametrik Python-PySpice.</p>

  <h4>Keterkaitan</h4>
  <p>Memvalidasi perhitungan tangan garis beban (Bab 3.E) dan regulasi (Bab 7).</p>

  <h4>Kesalahan umum</h4>
  <p>Menjalankan sweep DC terlalu kasar (misalnya step 2 V) sehingga bentuk lutut breakdown tidak terlihat jelas.</p>

  </details>

  <details>
  <summary><h3>C. Simulasi AC dan Pengukuran Atenuasi Riak</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas analisis derau <code>.noise</code> mendalam untuk op-amp.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan analisis <code>.ac</code> untuk memplot respons frekuensi peredaman riak dan mengevaluasi efektivitas kapasitor bypass maupun filter RC.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Tambahkan sumber AC amplitudo <code>AC 1</code> pada suplai <code>V_in</code>.</li>
<li>Plot <code>V(out)</code> dalam satuan desibel (dB) untuk langsung membaca rasio penolakan riak (<em>PSRR</em>) dari 1 Hz hingga 1 MHz.</li>
<li>Gunakan perintah <code>.step</code> untuk membandingkan kurva tanpa bypass, bypass langsung, dan split-resistor RC.</li>
<li>Sumber: <a href="https://ltwiki.org/files/SPICEdiodeModel.pdf">LTwiki The SPICE Diode Model</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Analisis AC sweep melinierkan model dioda Zener tepat di sekitar titik kerja bias DC (menghitung otomatis nilai <code>r_z</code> lokal) lalu menyapu frekuensi sinusoidal kecil.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Pastikan sumber DC <code>V_in</code> cukup besar agar titik kerja bias DC berada di dalam daerah breakdown.</li><li>Jalankan <code>.ac dec 50 1 1Meg</code>.</li><li>Baca atenuasi pada frekuensi 100 Hz / 120 Hz dan verifikasi kesesuaiannya dengan rumus Bab 12.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Simulasi AC dengan <code>1N4733A</code> (<code>R_S = 220 Ω</code>) menunjukkan garis datar −30 dB tanpa kapasitor bypass. Setelah ditambahkan split-resistor RC (<code>100 Ω + 100 Ω</code> dan <code>100 µF</code>), grafik turun tajam melewati −40 dB pada frekuensi 100 Hz dan terus melandai pada frekuensi lebih tinggi. Latihan: Mengapa kurva AC bisa menunjukkan redaman 0 dB (tidak bekerja) jika <code>V_in</code> DC disetel 3 V? [Jawaban: Karena pada 3 V Zener belum breakdown sehingga <code>r_z</code> tak hingga].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis derau <code>.noise</code> mendalam untuk op-amp.</p>

  <h4>Keterkaitan</h4>
  <p>Memvalidasi seluruh perhitungan peredaman riak Bab 4.C dan Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan sumber sinyal AC besar (misalnya <code>AC 5</code>) dan mengira <code>.ac</code> mensimulasikan clipping nonlinier (padahal <code>.ac</code> selalu linier sinyal kecil!).</p>

  </details>

  <details>
  <summary><h3>D. Simulasi Transien Clipping dan Waktu Start-Up</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas simulasi Monte Carlo toleransi berulang.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjalankan analisis <code>.tran</code> untuk mengamati pemotongan gelombang AC real-time, distorsi tepi pulsa kapasitif, dan rise time power-on.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Gunakan sumber <code>SINE(0 10 1k)</code> untuk mengamati <em>clipper</em> tunggal maupun <em>back-to-back</em>.</li>
<li>Gunakan sumber <code>PULSE(0 12 0 1u 1u 50m 100m)</code> untuk melihat kurva pengisian kapasitor bypass saat dinyalakan.</li>
<li>Ubah nilai <code>CJO</code> pada model untuk melihat pembulatan tepi pulsa frekuensi tinggi.</li>
<li>Sumber: <a href="https://ltwiki.org/files/SPICEdiodeModel.pdf">LTwiki The SPICE Diode Model</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Analisis transien (<code>.tran</code>) menyelesaikan persamaan diferensial rangkaian terhadap waktu sehingga menangkap efek nonlinier penuh dan perilaku dinamis kapasitansi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tentukan durasi simulasi mencakup minimal 5–10 siklus gelombang (contoh <code>.tran 0 10m 0 1u</code>).</li><li>Setel maksimum timestep kecil (<code>1u</code> atau lebih kecil) agar puncak clipping tidak tampak bergerigi.</li><li>Plot <code>V(in)</code>, <code>V(out)</code>, dan arus dioda <code>I(D1)</code> bersamaan.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Simulasi <code>.tran</code> pada <em>clipper</em> <em>back-to-back</em> dua buah <code>1N5231B</code> (<code>R_S = 1 kΩ</code>, input <code>SINE(0 10 1k)</code>) menunjukkan puncak sinus terpotong rata sempurna pada ±5,8 V dengan arus puncak dioda mencapai 4,2 mA. Saat frekuensi dinaikkan ke 500 kHz dengan <code>CJO = 150p</code>, terlihat jelas tepi gelombang menjadi miring dan mengalami pergeseran fasa. Latihan: Bagaimana mengukur daya rata-rata dioda langsung di LTspice? [Jawaban: Tahan tombol Alt dan klik simbol dioda untuk memplot daya sesaat <code>V·I</code>, lalu Ctrl+klik judul jejak untuk membaca nilai rata-ratanya].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas simulasi Monte Carlo toleransi berulang.</p>

  <h4>Keterkaitan</h4>
  <p>Memvalidasi aplikasi <em>clipper</em> Bab 13 dan start-up Bab 12.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan parameter timestep otomatis terlalu besar sehingga melewatkan puncak transien arus sempit.</p>

  </details>

  <details>
  <summary><h3>E. Simulasi Variasi Suhu (<code>.temp</code>) dan Parameter Model</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas ekstraksi parameter kurva otomatis dengan perangkat lunak pemodelan semikonduktor.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji pergeseran tegangan Zener terhadap suhu menggunakan direktif <code>.step temp</code> serta mengenali keterbatasan koefisien suhu model SPICE dasar.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Tambahkan direktif <code>.step temp -25 85 25</code> untuk melihat respons rangkaian pada beberapa suhu sekaligus.</li>
<li>Perhatikan bahwa model <code>.model D</code> sederhana hanya memodelkan suhu sambungan PN forward (<code>EG</code>, <code>XTI</code>) dan mungkin tidak mencerminkan kurva koefisien suhu <code>S_Z</code> aktual Zener tanpa parameter <code>TBV1</code>/<code>TBV2</code>.</li>
<li>Selalu gunakan model subcircuit pabrikan resmi jika membutuhkan prediksi drift suhu akurat.</li>
<li>Sumber: <a href="https://ltwiki.org/files/SPICEdiodeModel.pdf">LTwiki The SPICE Diode Model</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Parameter <code>TBV1</code> dan <code>TBV2</code> (bila didukung simulator) mendefinisikan koefisien suhu linier dan kuadratik dari tegangan tembus <code>BV</code> di SPICE.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Jalankan simulasi <code>.step temp 0 100 25</code> bersama <code>.op</code> atau <code>.dc</code>.</li><li>Verifikasi apakah arah pergeseran <code>V_Z</code> sesuai dengan mekanisme fisika (negatif untuk &lt;5 V, positif untuk &gt;6 V).</li><li>Jika tidak bergeser realistis, tambahkan <code>TBV1</code> sesuai nilai <code>S_Z / V_Z</code> <em>datasheet</em> atau pakai subcircuit resmi Vishay/onsemi.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dioda Zener 12 V memiliki <code>S_Z = +7,2 mV/°C</code>, setara <code>TBV1 ≈ +0,0072 / 12 = +6e-4 /°C</code>. Pada simulasi dari 25 °C ke 75 °C (ΔT = +50 °C), tegangan <code>BV</code> bergeser naik sekitar <code>12 × 6e-4 × 50 = +0,36 V</code>. Latihan: Apa tanda parameter <code>TBV1</code> untuk dioda Zener 3,3 V? [Jawaban: Negatif, karena mekanisme <em>tunneling</em> memiliki koefisien suhu negatif].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ekstraksi parameter kurva otomatis dengan perangkat lunak pemodelan semikonduktor.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani teori suhu Bab 5 dengan verifikasi fisik laboratorium Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Memercayai keluaran <code>.temp</code> dari model Zener generik tanpa mengecek apakah koefisien suhu <code>BV</code> sudah dimodelkan.</p>

  </details>

</details>


<details>
<summary><h2>Bab 18: Pengukuran Laboratorium dan Karakterisasi Kurva I-V Zener</h2></summary>

<p><strong>Catatan:</strong> Melaksanakan pengukuran kurva I-V dioda Zener secara aman di meja laboratorium, mulai dari uji cepat multimeter hingga pelacakan kurva dengan osiloskop.</p>


  <details>
  <summary><h3>A. Uji Cepat Polaritas dan Identitas Zener dengan Multimeter</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas penguji komponen otomatis bertegangan tinggi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi terminal katoda, membedakan mode forward dari kerusakan hubung singkat, serta mengukur tegangan breakdown menggunakan sumber arus sederhana.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Mode dioda multimeter (arus ~1 mA, tegangan uji ~2–3 V) hanya menguji konduksi maju (<code>0,6–0,7 V</code>) dan mendeteksi apakah dioda putus/short — <strong>tidak bisa</strong> mengukur <code>V_Z</code> di atas 3 V!</li>
<li>Untuk mengukur <code>V_Z</code> sebenarnya, gunakan catu daya DC (misalnya 12 V atau 24 V) seri resistor pembatas 1 kΩ.</li>
<li>Ukur jatuh tegangan langsung di kaki dioda dengan multimeter DC.</li>
<li>Sumber: <a href="https://www.onsemi.com/pub/collateral/hbd854-d.pdf">onsemi HBD854/D Zener &amp; TVS Design Handbook</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji polaritas dan breakdown laboratorium memastikan komponen belum rusak sebelum dipasang ke PCB.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Gunakan mode dioda multimeter: probe merah ke anoda, hitam ke katoda harus membaca ~0,65 V; dibalik harus OL (open line).</li><li>Hubungkan dioda secara <em>reverse bias</em> (katoda ke resistor 1 kΩ menuju +12 V, anoda ke ground).</li><li>Baca tegangan DC tepat di antara katoda dan anoda: nilai tersebut adalah <code>V_Z</code> aktual pada arus <code>(12 − V_Z)/1 kΩ</code>.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dioda tak berlabel diuji dengan +12 V dan resistor 1 kΩ. Multimeter membaca 5,05 V. Arus pengujian aktual adalah <code>(12 − 5,05) / 1000 = 6,95 mA</code>, mengindikasikan kuat bahwa komponen tersebut adalah Zener 5,1 V. Latihan: Jika terbaca tepat 0,00 V pada kedua polaritas, apa status dioda? [Jawaban: Mengalami kerusakan hubung singkat (shorted) dan tidak boleh dipakai].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penguji komponen otomatis bertegangan tinggi.</p>

  <h4>Keterkaitan</h4>
  <p>Terkait langsung dengan identifikasi marking Bab 16.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira dioda Zener 5,1 V rusak karena mode dioda multimeter hanya menampilkan <code>OL</code> pada polaritas terbalik.</p>

  </details>

  <details>
  <summary><h3>B. Pemetaan Kurva I-V Statis dan Pengukuran Z_ZT</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas otomatisasi GPIB/SCPI instrumen curve tracer mahal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengambil pasangan data <code>(I_Z, V_Z)</code> pada beberapa titik arus guna menghitung impedansi dinamis <code>Z_ZT</code> dan lutut kurva secara eksperimental.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Ubah tegangan suplai DC secara bertahap dan ukur tegangan dioda (<code>V_Z</code>) serta tegangan pada resistor sense (<code>V_RS</code> → <code>I_Z = V_RS / R_S</code>).</li>
<li>Hindari membiarkan arus tinggi berlangsung lama tanpa jeda agar pemanasan mandiri (<em>self-heating</em>) tidak membelokkan kurva.</li>
<li>Hitung kemiringan lokal <code>Z_Z = (V₂ − V₁) / (I₂ − I₁)</code> antara dua titik berdekatan.</li>
<li>Sumber: <a href="https://www.vishay.com/docs/85816/1n4728a.pdf">Vishay 1N4728A–1N4761A Zener Diodes Datasheet (Doc 85816)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karakterisasi statis menghasilkan kurva I-V aktual komponen di tangan untuk memverifikasi kesesuaian terhadap <em>datasheet</em>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Rangkai sumber DC variabel, resistor presisi <code>R_S</code> (misalnya 100 Ω / 2 W), dan dioda Zener uji.</li><li>Catat <code>V_Z</code> dan <code>V_RS</code> pada arus uji 1 mA, 5 mA, 10 mA, 20 mA, dan 49 mA (sesuai rating paket).</li><li>Hitung <code>Z_Z</code> di sekitar daerah lutut dan di sekitar titik uji <code>I_ZT</code>.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada 1N4733A terukur <code>V₁ = 5,04 V</code> pada <code>I₁ = 40 mA</code> dan <code>V₂ = 5,10 V</code> pada <code>I₂ = 50 mA</code>. Impedansi dinamis terukur adalah <code>Z_ZT = (5,10 − 5,04) / (0,050 − 0,040) = 0,06 / 0,01 = 6,0 Ω</code> (sesuai spesifikasi <em>datasheet</em> ≤ 7 Ω!). Latihan: Mengapa disarankan menggunakan teknik pengukuran 4-kawat (Kelvin) saat mengukur <code>ΔV = 60 mV</code> pada arus 50 mA? [Jawaban: Agar resistansi kontak penjepit buaya dan kabel probe tidak ikut menambah error tegangan palsu].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas otomatisasi GPIB/SCPI instrumen curve tracer mahal.</p>

  <h4>Keterkaitan</h4>
  <p>Memvalidasi konsep resistansi dinamis Bab 5.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengukur arus dan tegangan di ujung kabel yang sama sehingga jatuh tegangan kabel merusak perhitungan <code>Z_ZT</code> yang hanya beberapa ohm.</p>

  </details>

  <details>
  <summary><h3>C. Menampilkan Kurva I-V dengan Osiloskop Mode X-Y</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas penggunaan probe diferensial aktif bertegangan tinggi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengamati seluruh kurva karakteristik forward dan <em>reverse breakdown</em> dioda Zener secara langsung di layar osiloskop.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Gunakan sinyal AC sinusoidal frekuensi rendah (50–100 Hz) dari generator fungsi atau trafo isolasi tegangan rendah.</li>
<li>Kanal X membaca tegangan melintasi dioda <code>V_D</code>; kanal Y membaca tegangan melintasi resistor sense <code>R_S</code> (proporsional dengan arus <code>I_D</code>).</li>
<li>Hati-hati terhadap grounding ganda osiloskop: gunakan trafo isolasi atau mode diferensial <code>CH1 − CH2</code> agar sumber AC tidak dihubung singkat lewat ground probe!</li>
<li>Sumber: <a href="https://www.onsemi.com/pub/collateral/hbd854-d.pdf">onsemi HBD854/D Zener &amp; TVS Design Handbook</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Osiloskop mode X-Y memplot <code>I_D</code> (sumbu vertikal) terhadap <code>V_D</code> (sumbu horizontal) secara kontinu sehingga bentuk lutut breakdown tampak jelas seketika.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Pastikan sumber uji terisolasi penuh (bukan tegangan jala langsung tanpa trafo isolasi!).</li><li>Pasang resistor pembatas seri <code>R_S</code> yang sesuai rating daya (contoh 220 Ω / 1 W).</li><li>Aktifkan mode X-Y, balik polaritas kanal bila perlu agar kuadran forward berada di kanan atas dan breakdown di kiri bawah.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dioda 1N5231B (5,1 V) disapu sinyal ±10 V_peak 100 Hz melalui <code>R_S = 220 Ω</code>. Di layar X-Y tampak garis datar dari −5,1 V hingga +0,7 V, belok vertikal tajam di kanan (+0,7 V forward) dan belok vertikal di kiri (−5,1 V breakdown). Latihan: Risiko apa yang muncul jika Anda menghubungkan ground probe kanal X di satu sisi dan ground probe kanal Y di sisi lain dioda? [Jawaban: Kedua jepit ground terhubung internal di dalam osiloskop sehingga memicu hubung singkat pada komponen atau generator!].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penggunaan probe diferensial aktif bertegangan tinggi.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pemahaman visual kurva I-V Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghubungkan langsung tegangan jala PLN 220 V ke rangkaian uji osiloskop (sangat berbahaya!).</p>

  </details>

  <details>
  <summary><h3>D. Pengukuran Riak Keluaran dan Derau AC-Coupled</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas penganalisis spektrum audio FFT.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengukur amplitudo riak 100 Hz serta derau frekuensi tinggi pada keluaran regulator Zener dengan akurat tanpa dibatasi resolusi DC osiloskop.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Pindahkan kanal osiloskop ke mode <strong>AC Coupling</strong> untuk memblokir offset DC 5,1 V sehingga skala vertikal dapat diperbesar ke 5 mV/div atau 10 mV/div.</li>
<li>Gunakan kabel ground pendek (pegas ground probe) agar loop kabel tidak menangkap interferensi radio/SMPS ruangan.</li>
<li>Aktifkan fitur <strong>Bandwidth Limit 20 MHz</strong> saat mengukur riak 100 Hz agar derau luar pita tidak memalsukan pembacaan puncak-ke-puncak.</li>
<li>Sumber: <a href="https://www.onsemi.com/pub/collateral/hbd854-d.pdf">onsemi HBD854/D Zener &amp; TVS Design Handbook</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>AC coupling menyisipkan kapasitor seri internal di masukan osiloskop sehingga hanya komponen riak/derau AC yang diperkuat dan tampil di layar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Hubungkan ujung probe tepat melintasi kaki katoda dan anoda Zener (atau tepat di beban).</li><li>Pilih AC coupling, 20 MHz BW limit, dan skala 10–50 mV/div.</li><li>Catat nilai <code>V_pp</code> dan <code>V_rms</code> dari menu pengukuran statistik osiloskop.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Regulator 1N4733A diukur dengan DC coupling tampak sebagai garis lurus 5,1 V sempurna. Saat diubah ke AC coupling (10 mV/div), langsung terlihat riak 100 Hz sebesar 32 mV_pp sesuai prediksi teoritis Bab 4.C (30,6 mV_pp). Latihan: Mengapa klip ground kabel panjang ~15 cm membuat pembacaan derau menjadi jauh lebih besar dari aslinya? [Jawaban: Kabel panjang membentuk antena loop induktif yang menangkap radiasi elektromagnetik sekitar].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penganalisis spektrum audio FFT.</p>

  <h4>Keterkaitan</h4>
  <p>Memvalidasi hasil simulasi AC Bab 17.C dan analisis riak Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Melakukan pengukuran riak milivolt pada DC coupling skala 2 V/div sehingga mengira keluaran benar-benar bersih 0 mV.</p>

  </details>

  <details>
  <summary><h3>E. Pemantauan Suhu Permukaan Badan Dioda dengan Termokopel</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas pengujian kamera termal FLIR terkalibrasi penuh.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi keamanan termal dioda Zener dan resistor seri <code>R_S</code> secara langsung saat bekerja pada kondisi corner daya tertinggi.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Suhu permukaan bodi plastik/kaca lebih rendah dari suhu sambungan internal (<code>T_j &gt; T_case</code>).</li>
<li>Emisivitas permukaan kaca DO-35 sangat rendah/mengilap sehingga pembacaan termometer inframerah sering meleset jauh kecuali ditempel pita hitam matte atau menggunakan termokopel tipe-K.</li>
<li>Tunggu 5–10 menit agar suhu mencapai titik tunak sebelum mengambil keputusan lulus/gagal.</li>
<li>Sumber: <a href="https://www.onsemi.com/pub/collateral/hbd854-d.pdf">onsemi HBD854/D Zener &amp; TVS Design Handbook</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Verifikasi termal empiris membuktikan tidak adanya titik panas berlebih (hotspot) yang dapat memperpendek umur PCB atau melelehkan solder.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Jalankan rangkaian pada kondisi terburuk (<code>V_in(max)</code>, <code>I_load(min)</code>).</li><li>Tempelkan ujung termokopel tipe-K (dengan pita Kapton atau sedikit pasta termal) pada badan dioda dan badan resistor <code>R_S</code>.</li><li>Catat suhu stabil setelah 10 menit dan bandingkan dengan estimasi perhitungan <code>T_j = T_A + P · R_θJA</code>.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada regulator <code>1N4733A</code> dengan disipasi 300 mW pada suhu ruang 26 °C, termokopel membaca suhu permukaan bodi sekitar 42 °C (aman). Namun resistor seri ½ W yang seharusnya 1 W terbaca 98 °C sehingga segera diganti menjadi resistor 1 W! Latihan: Mengapa termometer tembak IR memberi pembacaan salah pada bodi kaca bening DO-35? [Jawaban: Karena sifat reflektif dan transmisif kaca mengacaukan emisivitas optik IR sehingga hanya membaca pantulan suhu ruangan].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengujian kamera termal FLIR terkalibrasi penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Memvalidasi perhitungan <em>derating</em> dan <em>self-heating</em> Bab 5.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyentuh badan resistor atau dioda yang sedang mendisipasi panas dengan jari tangan tanpa hati-hati (risiko luka bakar!).</p>

  </details>

  <details>
  <summary><h3>F. Pengujian Koefisien Suhu S_Z Sederhana di Meja Kerja</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas pengujian oven presisi terkontrol ±0,1 °C.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengukur tanda dan besar pendekatan koefisien suhu dioda Zener menggunakan pemanasan terkendali lokal (pemanas udara hangat/hair dryer berjarak) sambil memantau <code>V_Z</code>.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Ukur <code>V_Z</code> awal pada suhu ruang <code>T₁</code> (~25 °C) tepat setelah stabil termal.</li>
<li>Naikkan suhu badan dioda perlahan hingga <code>T₂</code> (misalnya ~60–70 °C) sambil memantau dengan termokopel, lalu catat <code>V_Z(T₂)</code>.</li>
<li>Hitung pendekatan <code>S_Z ≈ [V_Z(T₂) − V_Z(T₁)] / (T₂ − T₁)</code> dalam mV/°C.</li>
<li>Sumber: <a href="https://www.onsemi.com/pub/collateral/hbd854-d.pdf">onsemi HBD854/D Zener &amp; TVS Design Handbook</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji drift termal sederhana memverifikasi apakah komponen uji berada pada zona <em>tunneling</em> negatif, titik kompensasi nol, atau avalanche positif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Siapkan bias arus konstan <code>I_Z</code> (agar perubahan <code>V_Z</code> tidak mengacaukan arus uji).</li><li>Catat pasangan <code>(T₁, V₁)</code> pada suhu ruang.</li><li>Hangatkan badan komponen perlahan hingga <code>T₂</code> dan catat <code>(T₂, V₂)</code>, lalu hitung <code>S_Z</code>.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dioda Zener 12 V dibias 5 mA stabil. Pada <code>T₁ = 25 °C</code> terbaca 12,02 V; setelah dihangatkan ke <code>T₂ = 65 °C</code> (ΔT = +40 °C), tegangan naik menjadi 12,31 V (+290 mV). Maka <code>S_Z ≈ +290 / 40 = +7,25 mV/°C</code> (mengonfirmasi mekanisme avalanche!). Latihan: Apa hasil tanda yang diharapkan jika diuji pada dioda 3,3 V? [Jawaban: Tanda negatif, tegangan turun saat dihangatkan].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengujian oven presisi terkontrol ±0,1 °C.</p>

  <h4>Keterkaitan</h4>
  <p>Membuktikan secara eksperimental seluruh teori Bab 2 dan Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Menaikkan suhu bodi dioda secara mendadak dengan ujung solder panas yang dapat meretakkan kapsul kaca atau melampaui <code>T_j(max)</code>.</p>

  </details>

</details>


<details>
<summary><h2>Bab 19: Pemecahan Masalah (Troubleshooting), Mode Kegagalan, dan Studi Kasus Desain</h2></summary>

<p><strong>Catatan:</strong> Mendiagnosis kegagalan umum rangkaian dioda Zener di lapangan serta menuntaskan studi kasus desain regulator dan referensi dari nol hingga siap produksi.</p>


  <details>
  <summary><h3>A. Mode Kegagalan Klasik: Short Circuit vs Open Circuit vs Drift</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas analisis kegagalan laboratorium X-ray atau decapsulation asam.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali gejala elektrik dari ketiga mode kerusakan utama dioda Zener agar diagnosis perbaikan berlangsung cepat.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li><strong><em>Short circuit</em></strong> (mode paling sering akibat over-current/over-temp): tegangan keluaran anjlok mendekati 0 V, sementara resistor seri <code>R_S</code> menjadi sangat panas/gosong.</li>
<li><strong><em>Open circuit</em></strong> (jarang, akibat arus lonjakan besar yang menguapkan kawat ikat/bond wire): tegangan keluaran melonjak naik setinggi <code>V_in</code> tanpa regulasi!</li>
<li><strong>Drift / degraded</strong>: tegangan <code>V_Z</code> bergeser jauh atau menjadi sangat berderau akibat stres termal berulang.</li>
<li>Sumber: <a href="https://www.onsemi.com/pub/collateral/hbd854-d.pdf">onsemi HBD854/D Zener &amp; TVS Design Handbook</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Analisis mode kegagalan (failure mode analysis) menghubungkan gejala tegangan/arus di papan PCB dengan mekanisme fisik kerusakan internal semikonduktor.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Matikan daya dan ukur resistansi melintasi terminal dioda (kedua polaritas) setelah melepas satu kaki bila perlu.</li><li>Jika <code>V_out ≈ 0 V</code> dan <code>R_S</code> panas: curigai Zener <em>short circuit</em>.</li><li>Jika <code>V_out ≈ V_in</code> (pada beban ringan): curigai Zener <em>open circuit</em> atau terlepas solderannya.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Adaptor 12 V ke 5,1 V tiba-tiba mengeluarkan 11,9 V dan merusak mikrokontroler. Saat diperiksa, resistor seri masih utuh tetapi dioda Zener terbaca putus (<code>OL</code> kedua arah) akibat lonjakan transien yang memutus bond wire. Latihan: Mengapa kegagalan <code>short circuit</code> sering dianggap 'lebih aman' untuk beban mikrokontroler dibanding <code>open circuit</code>? [Jawaban: Karena saat <em>short circuit</em>, <code>V_out</code> turun ke 0 V sehingga IC tidak terkena tegangan lebih 12 V].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis kegagalan laboratorium X-ray atau decapsulation asam.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pemahaman batas aman Bab 3 dan Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung mengganti dioda Zener yang terbakar tanpa memeriksa apakah resistor <code>R_S</code> sudah berubah nilai/gosong atau ada penyebab lonjakan di sumber.</p>

  </details>

  <details>
  <summary><h3>B. Diagnosis Cepat: Tegangan Keluaran Terlalu Rendah (Melorot)</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas kerusakan internal PCB multi-layer.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melacak penyebab sistematis mengapa tegangan keluaran Zener hanya terbaca 0,7 V atau berada jauh di bawah <code>V_Z</code> nominal.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Penyebab 1 (~0,7 V): dioda Zener terpasang <strong>terbalik</strong> (terpanjar maju!).</li>
<li>Penyebab 2 (di bawah <code>V_Z</code>, mis. 3,5 V padahal 5,1 V): <code>R_S</code> terlalu besar atau beban menarik arus terlalu besar sehingga <code>V_TH &lt; V_Z</code> (keluar dari breakdown!).</li>
<li>Penyebab 3: arus bias terlalu rendah mendekati lutut sehingga <code>V_Z</code> melorot akibat toleransi dan kemiringan kurva.</li>
<li>Sumber: <a href="https://www.onsemi.com/pub/collateral/hbd854-d.pdf">onsemi HBD854/D Zener &amp; TVS Design Handbook</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Diagnostik tegangan rendah mengikuti pohon eliminasi sederhana: cek polaritas → cek <code>V_TH</code> tanpa dioda → cek nilai <code>R_S</code> dan <code>I_load</code>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Jika terbaca ~0,6–0,8 V, segera balikkan arah pemasangan katoda-anoda Zener.</li><li>Jika terbaca antara 1 V dan 4,5 V (untuk target 5,1 V), ukur tegangan di kedua ujung <code>R_S</code> untuk menghitung arus <code>I_S = V_RS / R_S</code>.</li><li>Bandingkan <code>I_S</code> terhadap <code>I_load</code>; jika <code>I_S ≤ I_load</code>, perbaiki desain dengan menurunkan <code>R_S</code> atau menaikkan <code>V_in</code>.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Regulator 1N4733A (target 5,1 V) pada <code>V_in = 12 V</code> hanya mengeluarkan 3,9 V. Terukur <code>R_S = 1 kΩ</code> (arus total hanya <code>(12−3,9)/1000 = 8,1 mA</code>) sementara beban menarik ~8 mA. Dioda keluar dari daerah regulasi! Menurunkan <code>R_S</code> ke 220 Ω memulihkan arus ke <code>(12−5,1)/220 = 31,4 mA</code> sehingga <code>V_out</code> kembali tepat 5,1 V. Latihan: Jika terbaca 0,68 V pada dioda Zener 12 V, apa kemungkinan terbesar kesalahannya? [Jawaban: Dioda dipasang terbalik sehingga berada di mode <em>forward bias</em>].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kerusakan internal PCB multi-layer.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan prinsip polaritas Bab 1.B dan tegangan Thevenin Bab 4.A.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap dioda rusak padahal hanya nilai beban yang terlalu berat bagi <code>R_S</code>.</p>

  </details>

  <details>
  <summary><h3>C. Diagnosis Cepat: Tegangan Keluaran Terlalu Tinggi atau Berisik</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas masalah EMI radiasi frekuensi tinggi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi alasan tegangan Zener melebihi <code>V_Z</code> nominal atau menunjukkan gelombang riak/derau besar.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Tegangan terlalu tinggi moderat (+0,3 V s.d. +0,5 V): dioda mengalami pemanasan berlebih (pada avalanche), arus terlalu tinggi (<code>I_Z·r_z</code>), atau toleransi grade +5%.</li>
<li>Tegangan setinggi <code>V_in</code>: dioda putus (open), kaki tidak tersolder (<em>cold solder joint</em>), atau nilai resistor <code>R_S</code> terhubung singkat.</li>
<li>Berisik/riak besar: arus bias terlalu dekat lutut (derau mikroplasma), kapasitor bypass kurang memadai, atau tidak ada pre-filter RC.</li>
<li>Sumber: <a href="https://www.onsemi.com/pub/collateral/hbd854-d.pdf">onsemi HBD854/D Zener &amp; TVS Design Handbook</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Diagnostik tegangan tinggi dan derau memisahkan kesalahan pemasangan/putus jalur dari masalah titik kerja dan penyaringan AC.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Ukur <code>V_out</code> terhadap <code>V_in</code> dan periksa kontinuitas jalur ground anoda Zener.</li><li>Jika <code>V_out</code> stabil namun terlalu tinggi, cek arus <code>I_Z</code> aktual dan suhu badan dioda.</li><li>Jika ada riak/derau, periksa di mode AC coupling osiloskop dan tambah bypass/RC filter.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dioda 5,1 V terpasang di breadboard terbaca 5,48 V dan badan terasa sangat panas. Perhitungan menunjukkan <code>R_S</code> salah pasang menjadi 47 Ω (seharusnya 220 Ω) dari suplai 12 V sehingga arus mencapai 147 mA (P_Z &gt; 0,8 W!). Mengganti <code>R_S</code> ke 220 Ω langsung menurunkan tegangan ke 5,09 V dan mendinginkan dioda. Latihan: Apa kemungkinan jika <code>V_out</code> tiba-tiba sama persis dengan <code>V_in</code> (12 V)? [Jawaban: Jalur ground anoda putus atau dioda Zener putus/belum terpasang].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas masalah EMI radiasi frekuensi tinggi.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan langsung Bab 5 (suhu), Bab 12 (derau), dan Bab 18 (pengukuran AC).</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan <code>R_S</code> terlalu kecil hingga dioda terus kepanasan dan hanya berasumsi nilai +0,4 V berasal dari toleransi komponen.</p>

  </details>

  <details>
  <summary><h3>D. Studi Kasus 1: Catu Daya 5,1 V Sederhana dari Adaptor 12–15 V</h3></summary>
  <p><strong>Catatan:</strong> Tidak mencakup proteksi petir AC primer sebelum adaptor.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan seluruh alur rekayasa buku ini untuk merancang regulator shunt 5,1 V lengkap dengan cek <em>worst-case</em>, daya, dan riak.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Spesifikasi: <code>V_in = 12–15 V</code> (riak 0,5 V_pp), <code>V_out ≈ 5,1 V</code>, <code>I_load = 5–20 mA</code>, <code>T_A(max) = 50 °C</code>.</li>
<li>Kandidat: <code>1N4733A</code> (<code>V_Z = 5,1 V</code>, <code>Z_ZT ≤ 7 Ω</code>, <code>1 W</code>, <code>I_ZM = 178 mA</code>).</li>
<li>Hitung jendela <code>R_S</code>: <code>R_S(max) = (11,75 − 5,1)/(0,020 + 0,010) = 221,7 Ω</code>; <code>R_S(min) = (15,25 − 5,1)/(0,005 + 0,100) = 96,7 Ω</code> → pilih <strong>180 Ω</strong> (±1%).</li>
<li>Sumber: <a href="https://www.vishay.com/docs/85816/1n4728a.pdf">Vishay 1N4728A–1N4761A Zener Diodes Datasheet (Doc 85816)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Studi kasus terpadu merangkum syarat fisika, kelayakan jendela resistansi, rating daya, serta verifikasi riak dalam satu contoh desain siap rakit.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Periksa arus terburuk minimum (<code>V_in(min) = 11,75 V</code>, <code>I_load = 20 mA</code>): <code>I_S = 6,65/180 = 36,9 mA</code>, <code>I_Z(min) = 16,9 mA</code> (aman di atas lutut).</li><li>Periksa arus &amp; daya maksimum (<code>V_in(max) = 15,25 V</code>, <code>I_load = 0 mA</code> skenario kabel putus): <code>I_Z(max) = 10,15/180 = 56,4 mA</code>, <code>P_Z = 5,1 × 0,0564 = 0,288 W</code> (hanya 28,8% dari 1 W!).</li><li>Periksa daya <code>R_S</code>: <code>P_RS = 10,15² / 180 = 0,572 W</code> → pilih resistor minimal <strong>2 W</strong> (margin &gt;3×).</li><li>Periksa atenuasi riak: <code>r_z / (R_S + r_z) = 7 / 187 = 0,0374</code> → riak 500 mV_pp turun menjadi <strong>18,7 mV_pp</strong>.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh hasil akhir BOM: 1× <code>1N4733A</code> (DO-41, 1 W), 1× resistor <code>180 Ω / 2 W</code> metal oxide (±1%), opsional split-filter <code>91 Ω + 91 Ω</code> dengan <code>100 µF</code> jika butuh riak &lt;5 mV_pp. Latihan: Berapa regulasi beban jika arus beban naik dari 5 mA ke 20 mA? [Jawaban: <code>R_out = 180 ∥ 7 = 6,74 Ω</code>; <code>ΔV_out = 0,015 × 6,74 = 101 mV</code>].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup proteksi petir AC primer sebelum adaptor.</p>

  <h4>Keterkaitan</h4>
  <p>Mensintesis Bab 3, 4, 6, 7, 12, dan 16 dalam satu perhitungan utuh.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan resistor ½ W pada <code>P_RS = 0,572 W</code> yang langsung melampaui batas daya resistor.</p>

  </details>

  <details>
  <summary><h3>E. Studi Kasus 2: Referensi ADC 5,1 V Rendah Derau dengan Buffer</h3></summary>
  <p><strong>Catatan:</strong> Tidak menggantikan IC referensi bandgap ultra-presisi (&lt;5 ppm/°C) untuk metrologi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang sistem referensi 5,1 V yang tenang dan akurat menggunakan <code>BZX84C5V1</code>, bias arus rendah, filter RC, dan buffer op-amp.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Target: <code>V_ref ≈ 5,1 V</code> stabil terhadap variasi suplai 9–24 V dan arus beban dinamis hingga 10 mA.</li>
<li>Arsitektur: sumber arus konstan 5 mA (LM334/JFET) → <code>BZX84C5V1</code> (SOT-23, <code>I_ZT = 5 mA</code>) → filter RC (<code>10 kΩ</code> + <code>10 µF</code>, <code>f_c = 1,59 Hz</code>) → buffer op-amp rail-to-rail.</li>
<li>Memastikan error offset DC akibat arus bias op-amp tetap di bawah 1 mV.</li>
<li>Sumber: <a href="https://www.vishay.com/docs/86338/bzx84_series.pdf">Vishay BZX84 Series Small Signal Zener Diodes Datasheet (Doc 86338)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Referensi berbuffer ini memperlihatkan bagaimana dioda Zener 5,1 V berdaya kecil dapat dinaikkan kelas kinerjanya mendekati IC referensi analog khusus.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tetapkan arus bias tepat di titik uji <code>I_ZT = 5 mA</code> agar impedansi dan toleransi optimal.</li><li>Pasang filter RC <code>10 kΩ</code> / <code>10 µF</code> (film/C0G bocor rendah) tepat sebelum pin non-inverting op-amp.</li><li>Gunakan op-amp CMOS (<code>I_bias</code> pA, <code>V_OS &lt; 1 mV</code>, catu daya ≥ 7 V atau rail-to-rail).</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan op-amp CMOS (<code>I_bias = 10 pA</code>), error DC melewati <code>R_f = 10 kΩ</code> nyaris nol (<code>0,1 µV</code>). Regulasi garis dan regulasi beban diperbaiki puluhan kali lipat dibanding regulator shunt biasa, sementara konsumsi arus diam hanya ~6 mA total. Latihan: Jika digunakan op-amp bipolar lama LM358 (<code>I_bias ≈ 45 nA</code> tipikal), berapa error DC tambahan melewati <code>R_f = 10 kΩ</code>? [Jawaban: <code>45 nA × 10 kΩ = 0,45 mV</code>, masih cukup kecil untuk ADC 10-bit].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan IC referensi bandgap ultra-presisi (&lt;5 ppm/°C) untuk metrologi.</p>

  <h4>Keterkaitan</h4>
  <p>Mensintesis Bab 8, 9, 12, dan 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memeriksa ruang headroom catu daya op-amp untuk mengeluarkan 5,1 V penuh.</p>

  </details>

  <details>
  <summary><h3>F. Rangkuman Lintas Buku dan Transisi ke Perangkat Aktif</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas avalanche photodiode (APD) maupun pembuatan transistor di wafer silikon.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menutup cakupan Dioda Zener dengan merangkum peta batas cakupan serta menjembatani pembaca menuju pembahasan transistor dan perangkat semikonduktor aktif.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Dioda Zener adalah sambungan PN khusus panjar balik yang menggabungkan fisika <em>tunneling</em> (&lt;5 V) dan avalanche (&gt;6 V) dengan titik kompensasi termal di sekitar 5,1–5,6 V.</li>
<li>Tiga pilar penggunaan praktis: regulator shunt daya kecil, referensi tegangan berbuffer, serta pembatas gelombang/proteksi sinyal.</li>
<li>Seluruh batas cakupan dijaga ketat: buku ini <strong>tidak</strong> membahas avalanche photodiode (Bidang 03 FISIKA, rumpun Fotonika dan Serat Optik).</li>
<li>Sumber: <a href="https://www.onsemi.com/pub/collateral/hbd854-d.pdf">onsemi HBD854/D Zener &amp; TVS Design Handbook</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Peta transisi kurikulum menghubungkan komponen dua terminal (dioda PN dan Zener) ke komponen tiga terminal aktif (BJT, JFET, MOSFET) pada buku berikutnya di rumpun Perangkat Semikonduktor.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Pastikan setiap desain Zener di lapangan telah melewati checklist 7 poin Bab 16.E.</li><li>Verifikasi margin daya, suhu, dan mode kegagalan sebelum pindah ke desain sirkuit terintegrasi.</li><li>Lanjutkan studi ke penguatan arus dan switching menggunakan transistor BJT/MOSFET.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada Buku 40 (Dioda PN) Anda mempelajari penyearahan dan switching satu arah; pada Buku 41 (Dioda Zener) Anda menguasai stabilisasi tegangan balik dan referensi; pada buku selanjutnya konsep sambungan PN dikembangkan menjadi kendali arus basis/gate pada transistor. Latihan: Sebutkan dua alasan utama mengapa tegangan 5,1 V (<code>1N4733A</code> / <code>1N5231B</code> / <code>BZX84C5V1</code>) menjadi standar de facto pada elektronika analog? [Jawaban: Kompatibel dengan tingkat logika 5 V sekaligus berada tepat di zona peralihan <em>tunneling</em>-avalanche dengan koefisien suhu mendekati nol].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas avalanche photodiode (APD) maupun pembuatan transistor di wafer silikon.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup seluruh rangkaian 19 bab Blueprint Buku 41 secara tuntas dan terhubung ke peta rumpun Perangkat Semikonduktor.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap pemahaman dioda Zener selesai tanpa pernah memverifikasi langsung perbedaan antara <code>I_ZK</code>, <code>I_ZT</code>, dan <code>I_ZM</code> pada lembar data nyata.</p>

  </details>

</details>

