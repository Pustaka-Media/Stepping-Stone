<h1>Blueprint Buku 03 — Motor DC: Karakteristik dan Kecepatan</h1>

<p><strong>Bidang:</strong> 04. KELISTRIKAN<br>
<strong>Cabang:</strong> 03. Mesin Listrik, Motor, dan Transformator<br>
<strong>Rumpun:</strong> Mesin Arus Searah<br>
<strong>Identitas Buku:</strong> Buku 03 (No. 96 Master Tracker)<br>
<strong>Judul Buku:</strong> Motor DC: Karakteristik dan Kecepatan<br>
<strong>Cakupan Utama:</strong> Motor seri (kecepatan tinggi, torsi awal besar); shunt (kecepatan konstan); kompon; speed regulation; torque-speed curve.<br>
<strong>Batas Cakupan Lintas Buku:</strong> Buku ini membahas prinsip kerja, karakteristik torsi-kecepatan, pemodelan dinamis dasar, regulasi kecepatan, pengendalian kecepatan klasik (tahanan jangkar, fluks medan, tegangan jangkar), starting, pengereman listrik, pembalikan arah putar, pengujian, proteksi, dan pemilihan motor DC. <strong>TIDAK</strong> membahas VFD dan kendali elektronika daya modern (dibahas di rumpun Penggerak Elektrik dan Kontrol Motor), <strong>TIDAK</strong> membahas perancangan generator DC secara mendalam (dibahas pada Buku 02), dan <strong>TIDAK</strong> membahas pemeliharaan fisik komutator serta sikat karbon secara mendalam (dibahas pada Buku 04).</p>

<details>
<summary><h2>Daftar Sumber Acuan Utama ([S1]–[S6])</h2></summary>
<ul>
<li><strong>[S1]</strong> Chapman, S. J. (2012). <em>Electric Machinery Fundamentals</em> (5th ed.). McGraw-Hill Education. (Rujukan utama teori motor DC, karakteristik torsi-kecepatan, pemodelan dinamis, reaksi jangkar, dan rugi-rugi).</li>
<li><strong>[S2]</strong> IEEE Std 113-1985 (R1991). <em>IEEE Guide: Test Procedures for Direct-Current Machines</em>. IEEE (DOI: 10.1109/IEEESTD.1985.82265; salinan referensi: https://www.scribd.com/document/799752277/IEEE-std-113-1985).</li>
<li><strong>[S3]</strong> IEC 60034-1:2017. <em>Rotating Electrical Machines — Part 1: Rating and Performance</em>. International Electrotechnical Commission. (Standar siklus kerja S1–S5, kelas isolasi termal B/F/H, pendinginan IC, dan batas kenaikan suhu).</li>
<li><strong>[S4]</strong> ElectricalEasy. (2014). <em>Speed Control Methods of DC Motor</em>. Tersedia di: https://www.electricaleasy.com/2014/01/speed-control-methods-of-dc-motor.html</li>
<li><strong>[S5]</strong> Megger. <em>Guide to Low Voltage Motor Testing</em> (Application Note). Salinan distribusi teknis: https://www.tunasdielektrika.com/v2/Pdfs/megger/application_note/Guide%20to%20low%20voltage%20Motor%20Testing.pdf</li>
<li><strong>[S6]</strong> NIT-EDU. (2021). <em>Chapter 30: Speed Control of DC Motors</em>. Tersedia di: https://nit-edu.org/wp-content/uploads/2021/09/ch-30-Speed-control-of-dc-motors.pdf (pendamping: Tanzania Journal of Engineering and Technology, https://commons.udsm.ac.tz/cgi/viewcontent.cgi?article=1002&amp;context=tjet).</li>
</ul>
</details>

<h2>Daftar Bab Buku 03</h2>






<details>
<summary><h2>Bab 1: Prinsip Kerja Motor DC dan Gaya Lorentz</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun landasan konversi energi listrik arus searah menjadi torsi mekanis pada konduktor jangkar serta peran GGL lawan.</p>
  <details>
  <summary><h3>A. Gaya Lorentz pada konduktor berarus dalam medan magnet</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pembentukan gaya elektromagnetik tangensial pada sisi kumparan jangkar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung besar dan arah gaya pada konduktor pembawa arus yang berada dalam medan magnet kutub utama motor DC.</p>
  <h4>Poin bahasan</h4><p>Hukum gaya Lorentz dan kaidah tangan kiri Fleming untuk motor [S1]; pengaruh panjang aktif konduktor dan kerapatan fluks celah udara [S2]; peran komutator membalik arah arus setiap setengah putaran [S4]; perbedaan orientasi torsi antara mode generator dan motor [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Gaya elektromagnetik <em>F</em> (N); kerapatan fluks <em>B</em> (T); arus konduktor <em>I<sub>c</sub></em> (A); panjang aktif <em>l</em> (m).</p>
  <h4>Rumus &amp; prosedur</h4><p><em>F</em> = <em>B</em> × <em>I<sub>c</sub></em> × <em>l</em> × sin(<em>θ</em>). Untuk konduktor tegak lurus medan (<em>θ</em> = 90°), gaya maksimum <em>F</em> = <em>B</em> × <em>I<sub>c</sub></em> × <em>l</em> dan torsi satu sisi <em>T<sub>s</sub></em> = <em>F</em> × <em>r</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Konduktor jangkar sepanjang <em>l</em> = 0,25 m berada dalam medan <em>B</em> = 0,8 T dan dialiri <em>I<sub>c</sub></em> = 15 A pada jari-jari <em>r</em> = 0,12 m. Gaya <em>F</em> = 0,8 × 15 × 0,25 = 3,0 N; torsi satu konduktor = 3,0 × 0,12 = 0,36 N·m. Latihan: Hitung gaya Lorentz bila panjang aktif naik menjadi 0,32 m dengan <em>B</em> = 0,75 T dan arus 20 A.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan medan magnet 3D elemen hingga atau sistem penggerak AC/VFD.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar penurunan persamaan torsi elektromagnetik pada Bab 1.B dan Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan kaidah tangan kanan generator sehingga arah putaran motor terbalik saat analisis.</p>
  </details>
  <details>
  <summary><h3>B. Pembentukan gaya gerak listrik lawan (back EMF) pada jangkar</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada tegangan induksi internal yang melawan tegangan sumber saat rotor mulai berputar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mekanisme pembatasan arus jangkar secara alami oleh GGL lawan dan mengaitkannya dengan kecepatan putar.</p>
  <h4>Poin bahasan</h4><p>Hukum Faraday-Lenz pada konduktor jangkar berputar [S1]; persamaan konstanta mesin <em>K<sub>a</sub></em> = (<em>P</em> × <em>Z</em>) / (2π × <em>a</em>) [S6]; hubungan proporsional antara <em>E<sub>b</sub></em>, fluks per kutub, dan kecepatan sudut [S2]; kondisi saat start ketika <em>n</em> = 0 sehingga <em>E<sub>b</sub></em> = 0 [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>GGL lawan <em>E<sub>b</sub></em> (V); fluks per kutub <em>Φ</em> (Wb); kecepatan sudut <em>ω</em> (rad/s); kecepatan putar <em>n</em> (rpm); jumlah jalur paralel <em>a</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p><em>E<sub>b</sub></em> = <em>K<sub>a</sub></em> × <em>Φ</em> × <em>ω</em> = (<em>P</em> × <em>Φ</em> × <em>Z</em> × <em>n</em>) / (60 × <em>a</em>). Arus jangkar kondisi mantap: <em>I<sub>a</sub></em> = (<em>V<sub>t</sub></em> − <em>E<sub>b</sub></em>) / <em>R<sub>a</sub></em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor 4 kutub berbelitan gelombang (<em>a</em> = 2) dengan <em>Z</em> = 480 konduktor, <em>Φ</em> = 0,025 Wb, berputar pada <em>n</em> = 1.200 rpm menghasilkan <em>E<sub>b</sub></em> = (4 × 0,025 × 480 × 1.200) / (60 × 2) = 57.600 / 120 = 480 V. Jika diberi <em>V<sub>t</sub></em> = 500 V dan <em>R<sub>a</sub></em> = 0,5 Ω, maka <em>I<sub>a</sub></em> = (500 − 480) / 0,5 = 40 A. Latihan: Hitung <em>E<sub>b</sub></em> jika kecepatan turun ke 1.000 rpm pada fluks tetap.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain fisik alur jangkar dan isolasi slot (dibahas pada rumpun desain mesin).</p>
  <h4>Keterkaitan</h4><p>Melanjutkan hukum induksi Bab 1.A menuju rangkaian ekivalen motor pada Bab 1.C.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan tanda minus pada <em>V<sub>t</sub></em> − <em>E<sub>b</sub></em> sehingga menyimpulkan arus jangkar selalu naik saat rotor berputar makin cepat.</p>
  </details>
  <details>
  <summary><h3>C. Persamaan tegangan terminal dan daya listrik-ke-mekanis</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada kesetimbangan tegangan Kirchhoff loop jangkar dan konversi daya internal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun rangkaian ekivalen motor DC dan memisahkan daya input, rugi tembaga jangkar, serta daya mekanis terkonversi.</p>
  <h4>Poin bahasan</h4><p>Rangkaian ekivalen jangkar berisi <em>E<sub>b</sub></em>, resistansi <em>R<sub>a</sub></em>, dan jatuh tegangan sikat <em>V<sub>b</sub></em> [S1]; syarat daya mekanis maksimum saat <em>E<sub>b</sub></em> = <em>V<sub>t</sub></em> / 2 [S6]; perbedaan daya konversi <em>P<sub>conv</sub></em> dan daya poros keluar <em>P<sub>out</sub></em> [S3]; batasan termal kontinyu menurut IEC 60034-1 [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Tegangan terminal <em>V<sub>t</sub></em> (V); jatuh tegangan sikat <em>V<sub>b</sub></em> (V); daya konversi <em>P<sub>conv</sub></em> (W); daya poros <em>P<sub>out</sub></em> (W).</p>
  <h4>Rumus &amp; prosedur</h4><p><em>V<sub>t</sub></em> = <em>E<sub>b</sub></em> + <em>I<sub>a</sub></em> × <em>R<sub>a</sub></em> + <em>V<sub>b</sub></em>. Daya konversi internal: <em>P<sub>conv</sub></em> = <em>E<sub>b</sub></em> × <em>I<sub>a</sub></em> = <em>V<sub>t</sub></em> × <em>I<sub>a</sub></em> − <em>I<sub>a</sub></em>² × <em>R<sub>a</sub></em> − <em>V<sub>b</sub></em> × <em>I<sub>a</sub></em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor 240 V memiliki <em>R<sub>a</sub></em> = 0,4 Ω, <em>V<sub>b</sub></em> = 2 V, dan menarik <em>I<sub>a</sub></em> = 30 A. Maka <em>E<sub>b</sub></em> = 240 − (30 × 0,4) − 2 = 226 V, rugi tembaga jangkar = 30² × 0,4 = 360 W, rugi sikat = 60 W, dan <em>P<sub>conv</sub></em> = 226 × 30 = 6.780 W. Latihan: Tentukan efisiensi konversi jangkar <em>P<sub>conv</sub></em> / (<em>V<sub>t</sub></em> × <em>I<sub>a</sub></em>) pada contoh tersebut.</p>
  <h4>Batas Cakupan</h4><p>Rugi gesek, angin, dan inti dibahas terpisah pada Bab 12 tentang efisiensi.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 1.B ke analisis torsi elektromagnetik pada Bab 1.D.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan daya konversi <em>E<sub>b</sub></em> × <em>I<sub>a</sub></em> dengan daya keluaran poros tanpa mengurangkan rugi rotasi.</p>
  </details>
  <details>
  <summary><h3>D. Persamaan torsi elektromagnetik dan hubungannya dengan fluks</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada perumusan torsi induksi yang dikembangkan jangkar dalam satuan N·m.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan dan menerapkan rumus torsi motor DC terhadap fluks per kutub dan arus jangkar.</p>
  <h4>Poin bahasan</h4><p>Konservasi daya <em>T<sub>ind</sub></em> × <em>ω</em> = <em>E<sub>b</sub></em> × <em>I<sub>a</sub></em> [S1]; substitusi konstanta mesin <em>K<sub>a</sub></em> menghasilkan <em>T<sub>ind</sub></em> = <em>K<sub>a</sub></em> × <em>Φ</em> × <em>I<sub>a</sub></em> [S2]; perbandingan karakter torsi pada motor seri, shunt, dan kompon [S4]; pengaruh kejenuhan inti besi terhadap linieritas <em>T</em>–<em>I<sub>a</sub></em> [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Torsi elektromagnetik terinduksi <em>T<sub>ind</sub></em> (N·m); konstanta mesin <em>K<sub>a</sub></em>; torsi poros <em>T<sub>out</sub></em> (N·m).</p>
  <h4>Rumus &amp; prosedur</h4><p><em>T<sub>ind</sub></em> = <em>K<sub>a</sub></em> × <em>Φ</em> × <em>I<sub>a</sub></em> = (9,549 × <em>E<sub>b</sub></em> × <em>I<sub>a</sub></em>) / <em>n</em>. Untuk mesin berkecepatan konstan, torsi sebanding lurus dengan arus jangkar selama fluks tidak berubah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor DC menghasilkan <em>E<sub>b</sub></em> = 210 V saat menarik <em>I<sub>a</sub></em> = 25 A pada <em>n</em> = 1.500 rpm. Maka <em>P<sub>conv</sub></em> = 210 × 25 = 5.250 W dan <em>T<sub>ind</sub></em> = 9,549 × 5.250 / 1.500 = 33,42 N·m. Latihan: Jika rugi rotasi menimbulkan torsi gesek 2,4 N·m, hitung torsi poros bersih dan daya poros keluar.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain peredam kejut mekanis atau kopling poros.</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan langsung bagi karakter torsi-kecepatan di Bab 2 sampai Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Memakai kecepatan dalam satuan rpm langsung ke persamaan <em>P</em> = <em>T</em> × <em>ω</em> tanpa mengonversi ke rad/s.</p>
  </details>
  <details>
  <summary><h3>E. Arus awal (starting current) tanpa resistor asut dan batas keamanan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada lonjakan arus sesaat ketika motor diberi tegangan penuh pada posisi diam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung besar arus start langsung (DOL) dan membandingkannya dengan arus nominal untuk menilai risiko kerusakan termal dan mekanis.</p>
  <h4>Poin bahasan</h4><p>Kondisi <em>n</em> = 0 dan <em>E<sub>b</sub></em> = 0 pada saat penyalaan awal [S1]; rasio lonjakan arus start 5 hingga 20 kali arus nominal [S4]; dampak percikan hebat pada komutator dan gaya mekanis pada lilitan jangkar [S5]; pengantar kebutuhan starter resistor tiga atau empat titik [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Arus start langsung <em>I<sub>st</sub></em> (A); arus nominal <em>I<sub>nom</sub></em> (A); rasio lonjakan <em>I<sub>st</sub>/I<sub>nom</sub></em>.</p>
  <h4>Rumus &amp; prosedur</h4><p><em>I<sub>st</sub></em> = (<em>V<sub>t</sub></em> − <em>V<sub>b</sub></em>) / <em>R<sub>a</sub></em>. Untuk membatasi arus start ke kelipatan aman <em>k</em> × <em>I<sub>nom</sub></em>, tambahkan tahanan seri <em>R<sub>ext</sub></em> = ((<em>V<sub>t</sub></em> − <em>V<sub>b</sub></em>) / (<em>k</em> × <em>I<sub>nom</sub></em>)) − <em>R<sub>a</sub></em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor 220 V dengan <em>I<sub>nom</sub></em> = 40 A, <em>R<sub>a</sub></em> = 0,4 Ω, dan <em>V<sub>b</sub></em> = 2 V memiliki arus start langsung <em>I<sub>st</sub></em> = (220 − 2) / 0,4 = 545 A (13,6 kali nominal). Untuk membatasi start ke 2× nominal (80 A), dibutuhkan <em>R<sub>ext</sub></em> = (218 / 80) − 0,4 = 2,325 Ω. Latihan: Hitung <em>R<sub>ext</sub></em> jika arus start dibatasi menjadi 1,5 kali nominal.</p>
  <h4>Batas Cakupan</h4><p>Rangkaian starter elektronika berbasis thyristor/VFD berada di rumpun Penggerak Elektrik dan Kontrol Motor.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan pembaca menuju Bab 9 tentang teknik starting motor DC.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan motor DC industri besar boleh dinyalakan langsung ke sumber tegangan penuh tanpa tahanan pengasut.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Motor DC Shunt: Karakteristik dan Pengaturan Kecepatan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah rangkaian eksitasi shunt, kestabilan kecepatan terhadap perubahan beban, serta kurva torsi-kecepatan khasnya.</p>
  <details>
  <summary><h3>A. Topologi rangkaian dan persamaan eksitasi motor shunt</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada hubungan paralel antara belitan medan shunt dan jangkar terhadap sumber tegangan DC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung arus medan, arus jangkar, dan arus saluran total pada motor DC shunt.</p>
  <h4>Poin bahasan</h4><p>Ciri belitan medan shunt (banyak lilitan kawat halus, resistansi tinggi) [S1]; independensi arus medan <em>I<sub>f</sub></em> terhadap beban jangkar saat <em>V<sub>t</sub></em> konstan [S2]; perbedaan penguatan shunt sendiri versus eksitasi terpisah [S6]; penandaan terminal A1–A2 dan F1–F2 sesuai standar industri [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Arus saluran <em>I<sub>L</sub></em> (A); arus medan <em>I<sub>f</sub></em> (A); resistansi medan <em>R<sub>f</sub></em> (Ω); resistansi reostat medan <em>R<sub>rh</sub></em> (Ω).</p>
  <h4>Rumus &amp; prosedur</h4><p><em>I<sub>f</sub></em> = <em>V<sub>t</sub></em> / (<em>R<sub>f</sub></em> + <em>R<sub>rh</sub></em>); <em>I<sub>L</sub></em> = <em>I<sub>a</sub></em> + <em>I<sub>f</sub></em>; <em>E<sub>b</sub></em> = <em>V<sub>t</sub></em> − <em>I<sub>a</sub></em> × <em>R<sub>a</sub></em> − <em>V<sub>b</sub></em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor shunt 250 V menarik arus saluran <em>I<sub>L</sub></em> = 42 A, memiliki <em>R<sub>f</sub></em> = 125 Ω, <em>R<sub>a</sub></em> = 0,3 Ω, dan <em>V<sub>b</sub></em> = 2 V. Maka <em>I<sub>f</sub></em> = 250 / 125 = 2 A, <em>I<sub>a</sub></em> = 42 − 2 = 40 A, dan <em>E<sub>b</sub></em> = 250 − 12 − 2 = 236 V. Latihan: Hitung arus jangkar jika beban berkurang sehingga arus saluran turun menjadi 18 A.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kendali arus medan digital berbasis mikrokontroler.</p>
  <h4>Keterkaitan</h4><p>Menerapkan persamaan dasar Bab 1.C pada konfigurasi paralel motor shunt.</p>
  <h4>Kesalahan umum</h4><p>Menukar rumus arus generator <em>I<sub>a</sub></em> = <em>I<sub>L</sub></em> + <em>I<sub>f</sub></em> ke motor yang seharusnya <em>I<sub>a</sub></em> = <em>I<sub>L</sub></em> − <em>I<sub>f</sub></em>.</p>
  </details>
  <details>
  <summary><h3>B. Karakteristik kecepatan-arus dan alasan kecepatan relatif konstan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada penurunan kecepatan kecil dari tanpa beban ke beban penuh akibat jatuh tegangan <em>I<sub>a</sub>R<sub>a</sub></em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis kurva <em>n</em>–<em>I<sub>a</sub></em> motor shunt dan menghitung perubahan kecepatan saat beban meningkat.</p>
  <h4>Poin bahasan</h4><p>Kestabilan fluks medan pada tegangan suplai tetap [S1]; penurunan kecepatan tipikal 3% hingga 8% dari nol hingga beban penuh [S4]; efek kecil demagnetisasi reaksi jangkar yang sedikit menaikkan kecepatan beban berat [S6]; kesesuaian untuk mesin bubut, kipas, dan pompa konstan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Kecepatan tanpa beban <em>n<sub>0</sub></em> (rpm); kecepatan beban penuh <em>n<sub>FL</sub></em> (rpm); jatuh tegangan jangkar <em>I<sub>a</sub>R<sub>a</sub></em> (V).</p>
  <h4>Rumus &amp; prosedur</h4><p><em>n<sub>2</sub></em> = <em>n<sub>1</sub></em> × (<em>E<sub>b2</sub></em> / <em>E<sub>b1</sub></em>) × (<em>Φ<sub>1</sub></em> / <em>Φ<sub>2</sub></em>). Pada fluks tetap (<em>Φ<sub>1</sub></em> = <em>Φ<sub>2</sub></em>), perbandingan kecepatan mengikuti rasio GGL lawan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor shunt 220 V berjalan tanpa beban pada 1.500 rpm (<em>I<sub>a0</sub></em> = 2 A, <em>R<sub>a</sub></em> = 0,5 Ω, <em>V<sub>b</sub></em> = 0). Pada beban penuh <em>I<sub>aFL</sub></em> = 32 A: <em>E<sub>b0</sub></em> = 219 V dan <em>E<sub>bFL</sub></em> = 204 V, sehingga <em>n<sub>FL</sub></em> = 1.500 × (204 / 219) = 1.397 rpm. Latihan: Hitung kecepatan jika arus beban naik lagi menjadi 40 A dengan reaksi jangkar melemahkan fluks sebesar 2%.</p>
  <h4>Batas Cakupan</h4><p>Regulasi kecepatan lintas berbagai jenis motor diringkas menyeluruh pada Bab 6.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 2.A menuju analisis torsi-kecepatan Bab 2.C.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan kecepatan motor shunt benar-benar konstan nol persen drop pada semua tingkat beban.</p>
  </details>
  <details>
  <summary><h3>C. Kurva torsi-kecepatan dan torsi-arus motor DC shunt</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada hubungan linier torsi terhadap arus jangkar dan kemiringan landai kurva <em>T</em>–<em>n</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membangun dan menafsirkan kurva <em>T<sub>ind</sub></em>–<em>I<sub>a</sub></em> serta <em>T<sub>ind</sub></em>–<em>n</em> untuk penentuan titik kerja beban.</p>
  <h4>Poin bahasan</h4><p>Proporsionalitas langsung torsi terhadap arus jangkar saat <em>Φ</em> konstan [S1]; kemiringan garis <em>T</em>–<em>n</em> sebanding dengan resistansi jangkar total [S6]; dampak penambahan resistor seri terhadap kemiringan kurva [S4]; perbandingan torsi start moderat dibanding motor seri [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Konstanta torsi efektif <em>K<sub>t</sub></em> = <em>K<sub>a</sub></em> × <em>Φ</em> (N·m/A); kemiringan kurva <em>dω/dT</em> (rad/s per N·m).</p>
  <h4>Rumus &amp; prosedur</h4><p><em>ω</em> = (<em>V<sub>t</sub></em> / <em>K<sub>t</sub></em>) − (<em>R<sub>a</sub></em> / <em>K<sub>t</sub></em>²) × <em>T<sub>ind</sub></em>. Suku pertama menyatakan kecepatan ideal tanpa beban, suku kedua menyatakan penurunan akibat rugi tembaga jangkar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor shunt memiliki <em>V<sub>t</sub></em> = 240 V, <em>R<sub>a</sub></em> = 0,6 Ω, dan <em>K<sub>t</sub></em> = 1,2 N·m/A. Kecepatan ideal tanpa beban = 240 / 1,2 = 200 rad/s (1.910 rpm). Pada torsi 48 N·m, penurunan kecepatan = (0,6 / 1,44) × 48 = 20 rad/s, sehingga kecepatan aktual = 180 rad/s (1.719 rpm). Latihan: Tentukan kecepatan pada torsi 60 N·m.</p>
  <h4>Batas Cakupan</h4><p>Pemodelan beban mekanis non-linier kompleks dibahas pada Bab 8.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 2.B dan menjadi pembanding terhadap motor seri Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menggambar kurva torsi-kecepatan motor shunt melengkung hiperbolis seperti karakteristik motor seri.</p>
  </details>
  <details>
  <summary><h3>D. Konsekuensi mekanis kehilangan eksitasi medan pada motor shunt</h3></summary>
  <p><strong>Catatan:</strong> Membahas dampak mekanis dasar pada rotor ketika arus medan shunt terputus saat motor berputar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan secara kualitatif dan mekanis mengapa putusnya rangkaian medan shunt membahayakan integritas mekanis rotor dan komutator.</p>
  <h4>Poin bahasan</h4><p>Hilangnya gaya tarik fluks utama yang memaksa rotor mengejar keseimbangan GGL balik pada kecepatan berlebih [S1]; peningkatan gaya sentrifugal kuadratik terhadap kecepatan (<em>F<sub>c</sub></em> ∝ <em>n</em><sup>2</sup>) pada segmen komutator dan ikatan jangkar [S5]; keterkaitan menuju batas aman pelemahan fluks aktif (Bab 8.C) dan perangkat proteksi (Bab 17.B) [S2].</p>
  <h4>Definisi &amp; notasi</h4><p><em>F<sub>c</sub></em> = gaya sentrifugal rotor (N); <em>m</em> = massa elemen berputar (kg); <em>r</em> = jari-jari efektif (m); <em>ω</em> = kecepatan sudut (rad/s).</p>
  <h4>Rumus &amp; prosedur</h4><p><em>F<sub>c</sub></em> = <em>m</em> × <em>r</em> × <em>ω</em><sup>2</sup>. Kenaikan kecepatan menjadi 2× lipat meningkatkan gaya tarik sentrifugal pada segmen komutator menjadi 4× lipat.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah motor shunt berputar nominal 1.200 rpm mengalami putusnya kabel medan saat beban mekanis dilepas. Jika kecepatan sempat naik 2,5× menjadi 3.000 rpm sebelum catu diputus, gaya sentrifugal pada setiap lilitan dan segmen komutator melonjak 2,5<sup>2</sup> = 6,25× lipat dari batas desain normalnya. Latihan: jelaskan secara ringkas mengapa motor shunt yang akan dipasang di ruang pompa selalu dipasangi pengaman terhadap putusnya kabel medan.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada risiko mekanis dasar motor shunt; batas aman pelemahan fluks aktif <em>R<sub>f,ext</sub></em> dan skema <em>interlock</em> relai kehilangan medan (FLR) dibahas terpisah pada Bab 8.C dan Bab 17.B.</p>
  <h4>Keterkaitan</h4><p>Melengkapi karakteristik dasar motor shunt Bab 2.A–C; dirujuk oleh Bab 8.C dan Bab 17.B.</p>
  <h4>Kesalahan umum</h4><p>Melepaskan beban mekanis terlebih dahulu sambil membiarkan sakelar medan shunt berisiko terbuka saat pemeriksaan.</p>
  </details>
  <details>
  <summary><h3>E. Aplikasi industri motor DC shunt dan batas pengoperasiannya</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pemilihan beban nyata yang paling cocok memanfaatkan karakter kecepatan stabil motor shunt.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai kelayakan motor shunt pada mesin perkakas, penggulung, pompa sentrifugal, dan sistem eksitasi.</p>
  <h4>Poin bahasan</h4><p>Kebutuhan kecepatan konstan pada mesin bubut, frais, bor presisi, dan konveyor ringan [S1]; kemudahan penyesuaian kecepatan di atas nilai dasar melalui pelemahan medan [S4]; keterbatasan torsi awal untuk beban berat seperti derek [S2]; perbandingan ringkas terhadap motor kompon kumulatif [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Rentang variasi kecepatan beban; kebutuhan torsi awal relatif <em>T<sub>st</sub>/T<sub>FL</sub></em>; siklus tugas (duty cycle) S1–S3 [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi pemilihan: (1) periksa apakah beban membutuhkan kecepatan stabil dengan toleransi 3–8%; (2) pastikan torsi start di bawah 150% nominal; (3) verifikasi ketersediaan pasokan DC dan proteksi field-loss.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah blower industri membutuhkan torsi start rendah (40% nominal) dan kecepatan kerja stabil 1.450 rpm ±5%. Motor DC shunt 15 kW cocok digunakan dibanding motor seri yang berisiko overspeed saat saluran udara tertutup. Latihan: Tentukan mengapa motor shunt kurang ideal untuk lokomotif berat yang harus menarik beban diam di tanjakan.</p>
  <h4>Batas Cakupan</h4><p>Aplikasi industri berbasis inverter VFD motor induksi berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori Bab 2 menuju perbandingan aplikasi Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Memilih motor shunt untuk beban impact berat tanpa mempertimbangkan lonjakan arus jangkar saat start.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Motor DC Seri: Torsi Awal Besar dan Kurva Hiperbolis</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas konfigurasi belitan medan seri berarus tinggi, keunggulan torsi awal kuadratik, serta larangan operasi tanpa beban.</p>
  <details>
  <summary><h3>A. Konstruksi belitan medan seri dan aliran arus tunggal</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada hubungan seri antara kumparan medan kawat tebal dan jangkar motor DC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan karakteristik fisik belitan seri terhadap shunt serta menghitung tegangan jatuh total.</p>
  <h4>Poin bahasan</h4><p>Ciri belitan seri: sedikit lilitan, penampang kawat besar, resistansi sangat kecil <em>R<sub>s</sub></em> [S1]; arus medan identik dengan arus jangkar <em>I<sub>f</sub></em> = <em>I<sub>a</sub></em> = <em>I<sub>L</sub></em> [S2]; penandaan terminal S1–S2 dan A1–A2 [S3]; arah torsi tidak berubah saat polaritas sumber dibalik bersamaan [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Resistansi medan seri <em>R<sub>s</sub></em> (Ω); resistansi total seri <em>R<sub>tot</sub></em> = <em>R<sub>a</sub></em> + <em>R<sub>s</sub></em> (Ω); arus jangkar-medan <em>I<sub>a</sub></em> (A).</p>
  <h4>Rumus &amp; prosedur</h4><p><em>E<sub>b</sub></em> = <em>V<sub>t</sub></em> − <em>I<sub>a</sub></em> × (<em>R<sub>a</sub></em> + <em>R<sub>s</sub></em>) − <em>V<sub>b</sub></em>. Selama belum jenuh, fluks sebanding dengan arus: <em>Φ</em> = <em>c</em> × <em>I<sub>a</sub></em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor seri 220 V memiliki <em>R<sub>a</sub></em> = 0,25 Ω, <em>R<sub>s</sub></em> = 0,15 Ω, dan menarik <em>I<sub>a</sub></em> = 50 A (<em>V<sub>b</sub></em> = 2 V). Maka jatuh tegangan resistif = 50 × 0,40 = 20 V dan <em>E<sub>b</sub></em> = 220 − 20 − 2 = 198 V. Latihan: Jika polaritas sumber 220 V dibalik total pada terminal luar, jelaskan mengapa arah putar motor seri tetap sama.</p>
  <h4>Batas Cakupan</h4><p>Konfigurasi motor universal AC-DC hanya disinggung sebagai catatan perbandingan.</p>
  <h4>Keterkaitan</h4><p>Meneruskan konsep Bab 1 ke konfigurasi seri setelah motor shunt Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan fluks motor seri tetap konstan meski arus beban berubah tajam.</p>
  </details>
  <details>
  <summary><h3>B. Torsi kuadratik sebelum jenuh dan linierisasi pasca-jenuh</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pembentukan torsi sangat besar saat arus awal tinggi dan efek kejenuhan magnetik inti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung perubahan torsi motor seri pada beban bervariasi baik di daerah linier maupun jenuh.</p>
  <h4>Poin bahasan</h4><p>Hubungan <em>T<sub>ind</sub></em> ∝ <em>I<sub>a</sub></em>² sebelum inti besi mengalami saturasi [S1]; peralihan menuju <em>T<sub>ind</sub></em> ∝ <em>I<sub>a</sub></em> setelah kutub mencapai kejenuhan [S6]; alasan motor seri menghasilkan torsi awal tertinggi di kelas mesin DC [S2]; perbandingan daya kejut arus start terhadap motor shunt [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Torsi referensi <em>T<sub>1</sub></em> dan <em>T<sub>2</sub></em> (N·m); rasio arus beban <em>I<sub>2</sub>/I<sub>1</sub></em>; faktor kejenuhan inti.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sebelum jenuh: <em>T<sub>2</sub></em> / <em>T<sub>1</sub></em> = (<em>I<sub>2</sub></em> / <em>I<sub>1</sub></em>)². Setelah jenuh penuh (<em>Φ</em> konstan): <em>T<sub>2</sub></em> / <em>T<sub>1</sub></em> = <em>I<sub>2</sub></em> / <em>I<sub>1</sub></em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor seri bekerja di daerah belum jenuh menghasilkan <em>T<sub>1</sub></em> = 40 N·m pada <em>I<sub>1</sub></em> = 20 A. Jika beban menuntut arus naik menjadi <em>I<sub>2</sub></em> = 30 A (rasio 1,5), maka torsi melonjak menjadi <em>T<sub>2</sub></em> = 40 × (1,5)² = 90 N·m. Latihan: Hitung torsi baru bila arus naik lagi dari 30 A ke 45 A dengan asumsi inti sudah jenuh penuh di 30 A.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pemodelan kurva B–H material laminasi baja silikon secara numerik.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 3.A menuju analisis kecepatan hiperbolis Bab 3.C.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan rumus kuadrat <em>I<sub>a</sub></em>² secara membabi buta pada arus beban berlebih di atas titik saturasi.</p>
  </details>
  <details>
  <summary><h3>C. Kurva kecepatan-arus hiperbolis dan bahaya operasi tanpa beban</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada hubungan terbalik antara kecepatan putar dan arus beban motor seri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa motor seri dilarang keras dijalankan tanpa beban mekanis atau dengan sabuk penggerak yang bisa putus.</p>
  <h4>Poin bahasan</h4><p>Penurunan persamaan kecepatan <em>ω</em> ∝ (<em>V<sub>t</sub></em> − <em>I<sub>a</sub>R<sub>tot</sub></em>) / <em>I<sub>a</sub></em> [S1]; sifat hiperbolis kurva <em>n</em>–<em>I<sub>a</sub></em> [S4]; lonjakan kecepatan ekstrem saat <em>I<sub>a</sub></em> mendekati nol [S2]; kewajiban kopling langsung atau roda gigi permanen (tanpa sabuk V-belt longgar) pada instalasi derek dan traksi [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Kecepatan putar <em>n</em> (rpm); arus beban minimum aman <em>I<sub>min</sub></em> (A); batas kecepatan mekanis maksimum <em>n<sub>maks</sub></em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sebelum jenuh: <em>n<sub>2</sub></em> / <em>n<sub>1</sub></em> = (<em>E<sub>b2</sub></em> / <em>E<sub>b1</sub></em>) × (<em>I<sub>1</sub></em> / <em>I<sub>2</sub></em>). Jika beban dilepas sehingga arus turun drastis, nilai rasio <em>I<sub>1</sub>/I<sub>2</sub></em> melonjak tinggi dan memicu overspeed.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor seri 220 V (<em>R<sub>a</sub></em> + <em>R<sub>s</sub></em> = 0,5 Ω) berputar 600 rpm saat menarik 40 A (<em>E<sub>b1</sub></em> = 200 V). Bila arus turun menjadi 10 A (belum jenuh), <em>E<sub>b2</sub></em> = 215 V dan kecepatan melonjak menjadi 600 × (215 / 200) × (40 / 10) = 2.580 rpm (naik lebih dari 4 kali lipat). Latihan: Hitung kecepatan jika arus turun lebih jauh menjadi 5 A.</p>
  <h4>Batas Cakupan</h4><p>Desain rem sentrifugal mekanis dibahas pada bidang teknik mesin.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 3.B dan menjadi peringatan operasional di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan motor seri ke beban melalui sabuk karet biasa yang berisiko putus lalu membuat motor melaju tak terkendali.</p>
  </details>
  <details>
  <summary><h3>D. Analisis kurva torsi-kecepatan motor seri untuk beban traksi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada kesesuaian alami kurva hiperbolis <em>T</em>–<em>n</em> dengan kebutuhan akselerasi beban berat dan daya konstan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan titik kerja motor seri saat mendaki tanjakan berat versus melaju di jalan datar kecepatan tinggi.</p>
  <h4>Poin bahasan</h4><p>Bentuk kurva <em>T</em>–<em>n</em>: torsi tinggi pada kecepatan rendah dan torsi rendah pada kecepatan tinggi [S1]; sifat perlindungan beban daya otomatis sehingga arus tidak meledak seperti shunt saat torsi naik [S6]; penggunaan pada lokomotif listrik, derek gantry, dan starter otomotif [S2]; analisis stabilitas titik potong dengan kurva beban [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Daya mekanis poros <em>P<sub>out</sub></em> (kW); kecepatan kerja <em>n</em> (rpm); torsi beban <em>T<sub>L</sub></em> (N·m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusikan <em>I<sub>a</sub></em> ∝ √<em>T</em> ke persamaan kecepatan: sebelum jenuh, <em>ω</em> ≈ (<em>V<sub>t</sub></em> / (<em>K</em>√<em>T</em>)) − (<em>R<sub>tot</sub></em> / <em>K</em>), menghasilkan kurva turun melengkung halus terhadap <em>T</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah kerekan mengangkat peti berat yang menuntut torsi 120 N·m pada 300 rpm (daya ≈ 3,77 kW). Ketika beban berkurang menjadi 30 N·m, motor seri otomatis mempercepat putaran mendekati 600 rpm sehingga daya mekanis tetap moderat tanpa menguras arus berlebih. Latihan: Jelaskan perbedaan respons kecepatan antara motor seri dan motor shunt ketika torsi beban mendadak naik dua kali lipat.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan dinamika rel kereta atau sistem pengereman pneumatik.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pemilihan aplikasi traksi dan derek pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengharapkan motor seri mampu menjaga kecepatan tetap saat muatan derek berubah dari kosong ke penuh.</p>
  </details>
  <details>
  <summary><h3>E. Kelebihan, keterbatasan, dan aplikasi khas motor DC seri</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada sintesis rekayasa untuk memutuskan kapan motor seri menjadi pilihan optimal dibanding tipe lain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi keunggulan torsi awal, kesederhanaan rangkaian, risiko tanpa beban, dan alternatif yang lebih aman.</p>
  <h4>Poin bahasan</h4><p>Keunggulan: torsi start hingga 3–5× nominal, rasio daya terhadap ukuran tinggi, dan kontrol arus sederhana [S2]; keterbatasan: regulasi kecepatan buruk dan bahaya runaway tanpa beban [S4]; aplikasi utama: derek, hoist, starter mesin diesel, lift kargo lama, dan motor traksi rel [S1]; pilihan substitusi ke motor kompon kumulatif bila risiko beban lepas tinggi [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio torsi start <em>T<sub>st</sub>/T<sub>FL</sub></em>; indeks regulasi kecepatan; kriteria beban terkunci mekanis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftar periksa aplikasi: (1) apakah beban terhubung permanen tanpa risiko terlepas? (2) apakah dibutuhkan torsi awal sangat besar? (3) apakah kecepatan boleh berubah mengikuti beban? Jika ketiganya Ya, motor seri tepat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor starter truk diesel 24 V hanya bekerja singkat beberapa detik untuk memutar poros engkol yang terhubung gigi langsung dan menuntut torsi awal sangat tinggi. Motor DC seri (metal-graphite) sangat unggul dibanding motor shunt. Latihan: Evaluasi apakah motor seri cocok untuk menggerakkan mesin penggiling gandum berpenggerak sabuk dan beri alasannya.</p>
  <h4>Batas Cakupan</h4><p>Konversi sistem derek lama ke motor AC induksi ber-VFD dibahas di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 3 menuju pembahasan motor kompon Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Memilih motor seri untuk aplikasi pompa sentrifugal yang katup masuknya bisa menutup mendadak sehingga beban nyaris nol.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Motor DC Kompon: Kombinasi Kumulatif dan Diferensial</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan penggabungan belitan shunt dan seri untuk menyeimbangkan torsi awal besar dengan batas kecepatan aman.</p>
  <details>
  <summary><h3>A. Konfigurasi short-shunt dan long-shunt pada motor kompon</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada dua cara penyambungan paralel belitan shunt terhadap jangkar dan belitan seri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menggambar dan menghitung arus serta tegangan masing-masing cabang pada motor kompon short-shunt dan long-shunt.</p>
  <h4>Poin bahasan</h4><p>Definisi short-shunt (shunt paralel langsung dengan jangkar saja) dan long-shunt (shunt paralel gabungan jangkar dan seri) [S1]; perbedaan kecil arus medan akibat jatuh tegangan <em>I<sub>L</sub>R<sub>s</sub></em> pada short-shunt [S6]; penandaan terminal A1–A2, F1–F2, dan S1–S2 [S3]; kesetaraan praktis performa keduanya pada mesin industri besar [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Arus saluran <em>I<sub>L</sub></em> (A); arus jangkar <em>I<sub>a</sub></em> (A); arus medan shunt <em>I<sub>sh</sub></em> (A); jatuh tegangan seri <em>I<sub>L</sub>R<sub>s</sub></em> atau <em>I<sub>a</sub>R<sub>s</sub></em> (V).</p>
  <h4>Rumus &amp; prosedur</h4><p>Short-shunt: <em>V<sub>sh</sub></em> = <em>V<sub>t</sub></em> − <em>I<sub>L</sub>R<sub>s</sub></em>; <em>I<sub>sh</sub></em> = <em>V<sub>sh</sub>/R<sub>sh</sub></em>; <em>I<sub>a</sub></em> = <em>I<sub>L</sub></em> − <em>I<sub>sh</sub></em>. Long-shunt: <em>I<sub>sh</sub></em> = <em>V<sub>t</sub>/R<sub>sh</sub></em>; <em>I<sub>a</sub></em> = <em>I<sub>L</sub></em> − <em>I<sub>sh</sub></em>; <em>E<sub>b</sub></em> = <em>V<sub>t</sub></em> − <em>I<sub>a</sub></em>(<em>R<sub>a</sub></em> + <em>R<sub>s</sub></em>) − <em>V<sub>b</sub></em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor kompon long-shunt 240 V memiliki <em>R<sub>a</sub></em> = 0,2 Ω, <em>R<sub>s</sub></em> = 0,1 Ω, <em>R<sub>sh</sub></em> = 120 Ω, dan menarik <em>I<sub>L</sub></em> = 52 A (<em>V<sub>b</sub></em> = 2 V). Maka <em>I<sub>sh</sub></em> = 240 / 120 = 2 A, <em>I<sub>a</sub></em> = 50 A, dan <em>E<sub>b</sub></em> = 240 − 50(0,3) − 2 = 223 V. Latihan: Hitung ulang <em>I<sub>sh</sub></em> dan <em>E<sub>b</sub></em> jika motor sama disambung sebagai short-shunt.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan transien fluks gandeng (mutual inductance) frekuensi tinggi.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan analisis Bab 2 (shunt) dan Bab 3 (seri) dalam satu rangkaian hibrida.</p>
  <h4>Kesalahan umum</h4><p>Menukar tegangan kerja belitan shunt antara short-shunt dan long-shunt pada hitungan rugi medan.</p>
  </details>
  <details>
  <summary><h3>B. Motor kompon kumulatif: fluks resultan dan batas kecepatan aman</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada penyambungan yang membuat medan seri memperkuat medan shunt seiring kenaikan beban.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana motor kompon kumulatif memadukan torsi start tinggi dengan pencegahan runaway tanpa beban.</p>
  <h4>Poin bahasan</h4><p>Persamaan fluks resultan <em>Φ<sub>net</sub></em> = <em>Φ<sub>sh</sub></em> + <em>Φ<sub>se</sub></em> [S1]; kestabilan kecepatan tanpa beban yang dijaga oleh <em>Φ<sub>sh</sub></em> [S2]; lonjakan torsi awal tambahan akibat kontribusi <em>Φ<sub>se</sub></em> saat arus start tinggi [S4]; regulasi kecepatan moderat sekitar 10% hingga 25% [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Fluks total <em>Φ<sub>net</sub></em> (Wb); fluks shunt <em>Φ<sub>sh</sub></em> (Wb); fluks seri <em>Φ<sub>se</sub></em> (Wb); rasio penguatan seri.</p>
  <h4>Rumus &amp; prosedur</h4><p><em>Φ<sub>net</sub></em> = <em>Φ<sub>sh</sub></em> + <em>Φ<sub>se</sub></em>. Kecepatan: <em>n</em> ∝ (<em>V<sub>t</sub></em> − <em>I<sub>a</sub></em>(<em>R<sub>a</sub></em> + <em>R<sub>s</sub></em>)) / (<em>Φ<sub>sh</sub></em> + <em>Φ<sub>se</sub></em>). Torsi: <em>T<sub>ind</sub></em> = <em>K<sub>a</sub></em> × (<em>Φ<sub>sh</sub></em> + <em>Φ<sub>se</sub></em>) × <em>I<sub>a</sub></em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada beban nominal, motor kompon kumulatif memiliki <em>Φ<sub>sh</sub></em> = 0,020 Wb dan <em>Φ<sub>se</sub></em> = 0,005 Wb (total 0,025 Wb). Bila beban awal menuntut arus dua kali lipat (belum jenuh), <em>Φ<sub>se</sub></em> naik menjadi 0,010 Wb sehingga <em>Φ<sub>net</sub></em> = 0,030 Wb dan torsi melonjak (0,030/0,025) × 2 = 2,4 kali torsi nominal — lebih besar dari shunt murni (2,0×). Latihan: Jelaskan apa yang terjadi pada kecepatan tanpa beban bila arus jangkar mendekati nol.</p>
  <h4>Batas Cakupan</h4><p>Metode pengujian polaritas gulungan menggunakan kompas tidak dibahas panjang.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pemilihan aplikasi beban fluktuatif Bab 4.E.</p>
  <h4>Kesalahan umum</h4><p>Menyambung polaritas terminal S1–S2 terbalik tanpa disadari sehingga berubah menjadi kompon diferensial.</p>
  </details>
  <details>
  <summary><h3>C. Motor kompon diferensial: perilaku berbahaya dan ketidakstabilan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada penyambungan yang membuat medan seri melawan medan shunt sehingga fluks melemah saat beban naik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi bahaya ketidakstabilan kecepatan dan potensi arus berlebih saat motor kompon diferensial dibebani.</p>
  <h4>Poin bahasan</h4><p>Persamaan fluks resultan <em>Φ<sub>net</sub></em> = <em>Φ<sub>sh</sub></em> − <em>Φ<sub>se</sub></em> [S1]; fenomena kenaikan kecepatan seiring pertambahan beban hingga titik kritis [S6]; risiko pembalikan arah putar mendadak saat start jika belitan seri tidak di-bypass [S4]; alasan motor diferensial hampir tidak pernah dipakai di industri modern [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Selisih fluks <em>Φ<sub>net</sub></em> = <em>Φ<sub>sh</sub></em> − <em>Φ<sub>se</sub></em> (Wb); batas arus ketidakstabilan <em>I<sub>crit</sub></em> (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika <em>Φ<sub>se</sub></em> mendekati <em>Φ<sub>sh</sub></em> saat arus start tinggi, fluks bersih mendekati nol sehingga torsi runtuh dan kecepatan berusaha melompat ekstrem.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor memiliki <em>Φ<sub>sh</sub></em> = 0,020 Wb dan pada beban penuh <em>Φ<sub>se</sub></em> = 0,004 Wb (tersisa 0,016 Wb). Jika terjadi beban lebih 3× arus nominal, <em>Φ<sub>se</sub></em> mencapai 0,012 Wb sehingga <em>Φ<sub>net</sub></em> menyusut tinggal 0,008 Wb (50% dari fluks beban penuh atau 40% dari fluks shunt tanpa beban), memicu lonjakan kecepatan dan arus berbahaya. Latihan: Sebutkan satu prosedur uji arah putaran sederhana untuk memastikan motor kompon terpasang kumulatif bukan diferensial.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup perancangan sistem kontrol kompensasi diferensial laboratorium.</p>
  <h4>Keterkaitan</h4><p>Menjadi peringatan teknis langsung saat membandingkan kurva <em>T</em>–<em>n</em> di Bab 4.D.</p>
  <h4>Kesalahan umum</h4><p>Mengira kenaikan kecepatan saat beban naik adalah tanda efisiensi tinggi padahal gejala bahaya diferensial.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan kurva torsi-kecepatan shunt, seri, dan kompon</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pembacaan posisi relatif keempat kurva karakteristik dalam satu bidang sumbu <em>T</em>–<em>n</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memilih tipe motor DC berdasarkan posisi kurva torsi-kecepatan dari beban ringan hingga beban puncak.</p>
  <h4>Poin bahasan</h4><p>Kurva datar landai (shunt), kurva turun sedang (kompon kumulatif), kurva melengkung hiperbolis (seri), dan kurva naik tak stabil (kompon diferensial) [S1]; titik potong sama pada beban penuh sebagai referensi perbandingan adil [S6]; dampak tingkat compounding (under- vs over-compounded) [S4]; panduan pemilihan cepat [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Titik referensi beban nominal (<em>T<sub>FL</sub></em>, <em>n<sub>FL</sub></em>); kemiringan kurva regulasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan keempat kurva pada sumbu yang sama dengan patokan (<em>T<sub>FL</sub></em>, <em>n<sub>FL</sub></em>): di kiri (beban ringan), seri paling tinggi; di kanan (beban berat di atas nominal), seri menghasilkan torsi terbesar pada penurunan kecepatan terdalam, diikuti kompon kumulatif, lalu shunt.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada beban 150% nominal (dengan patokan <em>n<sub>FL</sub></em> = 1.200 rpm), motor shunt turun ke ≈1.140 rpm, kompon kumulatif ke ≈1.020 rpm, dan seri ke ≈850 rpm. Saat beban turun ke 25% nominal, shunt hanya naik ke ≈1.260 rpm, kompon kumulatif ke ≈1.450 rpm, sementara seri melonjak di atas 2.600 rpm. Latihan: Plot secara sketsa posisi relatif keempat kurva jika patokan beban penuh berada di 1.000 rpm dan 50 N·m.</p>
  <h4>Batas Cakupan</h4><p>Kurva motor brushless DC (BLDC) berada di luar lingkup mesin DC bersikat ini.</p>
  <h4>Keterkaitan</h4><p>Merangkum Bab 2, Bab 3, dan Bab 4 menjadi acuan Bab 6 tentang regulasi kecepatan.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan kurva antar-motor dengan patokan kecepatan tanpa beban sama, sehingga posisi relatif torsi beban penuh tampak keliru.</p>
  </details>
  <details>
  <summary><h3>E. Aplikasi mesin kompon kumulatif pada beban kejut dan fluktuatif</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada penerapan nyata motor kompon di industri yang mengalami hentakan beban periodik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai keunggulan motor kompon kumulatif untuk mesin press, gunting pelat, elevator, dan konveyor berat.</p>
  <h4>Poin bahasan</h4><p>Alasan kombinasi flywheel + motor kompon kumulatif efektif meredam lonjakan arus jaringan saat beban kejut [S2]; kemampuan mempertahankan batas kecepatan aman ketika gunting pelat kembali ke posisi kosong [S4]; pemakaian pada lift barang, pompa torak, dan rolling mill [S1]; penyesuaian proporsi lilitan seri sesuai karakter beban [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Energi kejut flywheel <em>ΔE</em> (J); torsi puncak siklus <em>T<sub>pk</sub></em> (N·m); batas regulasi kecepatan 15–25%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih motor kompon kumulatif bila: (1) torsi puncak singkat jauh di atas nominal; (2) beban sesekali turun hingga mendekati nol sehingga motor seri terlalu berisiko; (3) sedikit penurunan kecepatan saat hentakan beban justru membantu flywheel melepas energi kinetik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mesin press logam bekerja dengan siklus tekan 1 detik diikuti diam/angkat 4 detik. Penurunan kecepatan motor kompon kumulatif sebesar 18% saat momen tekan membiarkan flywheel menyerap puncak beban sehingga arus saluran listrik tetap stabil dibanding motor shunt. Latihan: Mengapa motor kompon kumulatif lebih aman daripada motor seri pada elevator penumpang kargo tua?</p>
  <h4>Batas Cakupan</h4><p>Desain mekanis massa flywheel dibahas pada bidang teknik mesin.</p>
  <h4>Keterkaitan</h4><p>Menjembatani teori Bab 4 menuju studi kasus aplikasi Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Memakai motor shunt kaku pada beban mesin press ber-flywheel sehingga flywheel tidak sempat melambat untuk melepaskan energinya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Pemodelan Dinamis, Transien, dan Karakteristik Komparatif Dasar Motor DC</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas persamaan tegangan dinamis jangkar, konstanta waktu listrik-mekanis, respons transien langkah beban, fungsi alih orde dua, perbandingan alami motor seri/shunt/kompon, serta peta dua zona batas operasi dasar.</p>
  <details>
  <summary><h3>A. Persamaan tegangan dinamis jangkar dan peran induktansi <em>L<sub>a</sub></em></h3></summary>
  <p><strong>Catatan:</strong> Memperluas model keadaan tunak menjadi persamaan diferensial listrik untuk menganalisis perubahan arus cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menuliskan persamaan tegangan dinamis rangkaian jangkar motor DC beserta kontribusi induktansi <em>L<sub>a</sub></em>.</p>
  <h4>Poin bahasan</h4><p>Persamaan Kirchhoff dinamis rangkaian jangkar saat terjadi perubahan tegangan atau beban mendadak [S1]; pengaruh induktansi belitan jangkar dan kutub bantu terhadap laju kenaikan arus <em>di<sub>a</sub>/dt</em> [S2]; perbedaan kondisi transien vs keadaan tunak [S6].</p>
  <h4>Definisi &amp; notasi</h4><p><em>L<sub>a</sub></em> = induktansi jangkar (H); <em>i<sub>a</sub>(t)</em> = arus jangkar sesaat (A); <em>e<sub>b</sub>(t)</em> = GGL lawan sesaat (V).</p>
  <h4>Rumus &amp; prosedur</h4><p><em>v<sub>t</sub>(t)</em> = <em>R<sub>a</sub>i<sub>a</sub>(t)</em> + <em>L<sub>a</sub>(di<sub>a</sub>/dt)</em> + <em>e<sub>b</sub>(t)</em> + <em>V<sub>b</sub></em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor DC 220 V (<em>R<sub>a</sub></em> = 0,5 Ω, <em>L<sub>a</sub></em> = 0,01 H) mengalami lonjakan tegangan terminal mendadak dari 220 V ke 235 V saat <em>e<sub>b</sub></em> = 210 V dan arus sesaat masih 16 A (<em>V<sub>b</sub></em> = 2 V). Laju kenaikan arus awal adalah <em>di<sub>a</sub>/dt</em> = (235 − 210 − 8 − 2) / 0,01 = 1.500 A/s. Latihan: hitung <em>di<sub>a</sub>/dt</em> jika <em>L<sub>a</sub></em> diperbesar dua kali menjadi 0,02 H.</p>
  <h4>Batas Cakupan</h4><p>Menganggap fluks medan <em>Φ</em> konstan dan mengabaikan rugi besi transien.</p>
  <h4>Keterkaitan</h4><p>Memperluas persamaan keadaan tunak Bab 1; menjadi dasar konstanta waktu Bab 5.B.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus statis <em>I<sub>a</sub> = (V<sub>t</sub> − E<sub>b</sub>)/R<sub>a</sub></em> untuk menghitung puncak arus sesaat dalam beberapa milidetik pertama.</p>
  </details>
  <details>
  <summary><h3>B. Konstanta waktu listrik (<em>τ<sub>e</sub></em>) versus konstanta waktu mekanis (<em>τ<sub>m</sub></em>)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kecepatan respons arus jangkar terhadap kecepatan respons putaran poros motor DC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung <em>τ<sub>e</sub></em> dan <em>τ<sub>m</sub></em> serta menafsirkan dominasi inersia dalam dinamika motor DC.</p>
  <h4>Poin bahasan</h4><p>Definisi konstanta waktu listrik rangkaian jangkar <em>τ<sub>e</sub> = L<sub>a</sub>/R<sub>a</sub></em> [S1]; definisi konstanta waktu mekanis <em>τ<sub>m</sub> = (J R<sub>a</sub>)/(K<sub>e</sub>K<sub>t</sub>)</em> [S6]; kondisi praktis <em>τ<sub>m</sub></em> umumnya 5–20 kali lebih besar dari <em>τ<sub>e</sub></em> [S4].</p>
  <h4>Definisi &amp; notasi</h4><p><em>τ<sub>e</sub></em> = konstanta waktu listrik (s); <em>τ<sub>m</sub></em> = konstanta waktu mekanis (s); <em>J</em> = momen inersia total (kg·m<sup>2</sup>); <em>K<sub>e</sub>, K<sub>t</sub></em> = konstanta motor (SI).</p>
  <h4>Rumus &amp; prosedur</h4><p><em>τ<sub>e</sub> = L<sub>a</sub> / R<sub>a</sub></em>; <em>τ<sub>m</sub> = (J × R<sub>a</sub>) / (K<sub>e</sub> × K<sub>t</sub>)</em> (dalam satuan SI, <em>K<sub>e</sub> = K<sub>t</sub> = kΦ</em>).</p>
  <h4>Contoh &amp; latihan</h4><p>Motor DC memiliki <em>R<sub>a</sub></em> = 0,4 Ω, <em>L<sub>a</sub></em> = 0,008 H, <em>J</em> = 0,5 kg·m<sup>2</sup>, dan <em>kΦ</em> = 1,2 V·s/rad. Konstanta waktu listriknya <em>τ<sub>e</sub></em> = 0,008 / 0,4 = 0,020 s (20 ms), sedangkan konstanta waktu mekanisnya <em>τ<sub>m</sub></em> = (0,5 × 0,4) / 1,44 = 0,139 s (139 ms — sekitar 7× lebih lambat dari respons listrik!). Latihan: hitung <em>τ<sub>m</sub></em> jika inersia beban ditambahkan sehingga <em>J<sub>total</sub></em> = 1,5 kg·m<sup>2</sup>.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk model linear tanpa kejenuhan magnetik maupun redaman gesek non-linear.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan parameter Bab 5.A dengan respons transien langkah beban Bab 5.C.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan kecepatan tanggapan arus listrik dengan kecepatan perubahan RPM poros mekanis.</p>
  </details>
  <details>
  <summary><h3>C. Respons transien arus dan kecepatan terhadap perubahan beban mendadak</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis apa yang terjadi pada GGL balik, arus jangkar, dan kecepatan ketika torsi beban tiba-tiba melonjak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengestimasi penurunan kecepatan sesaat dan lonjakan arus baru saat terjadi beban langkah (step load).</p>
  <h4>Poin bahasan</h4><p>Urutan fisis: beban naik → poros melambat → <em>e<sub>b</sub></em> turun → <em>i<sub>a</sub></em> naik → torsi elektromagnetik kembali mengejar torsi beban [S1]; sifat teredam (overdamped vs underdamped) berdasarkan rasio <em>τ<sub>m</sub>/τ<sub>e</sub></em> [S6]; dampak pada kestabilan tegangan catu DC [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Δ<em>T<sub>L</sub></em> = perubahan torsi beban (N·m); Δ<em>ω</em> = penurunan kecepatan keadaan tunak (rad/s); <em>ζ</em> = rasio redaman.</p>
  <h4>Rumus &amp; prosedur</h4><p>Δ<em>ω<sub>ss</sub></em> = (<em>R<sub>a</sub></em> / (<em>kΦ</em>)<sup>2</sup>) × Δ<em>T<sub>L</sub></em>; kriteria respons tanpa osilasi (overdamped): <em>τ<sub>m</sub></em> ≥ 4 <em>τ<sub>e</sub></em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan data motor Bab 5.B (<em>τ<sub>e</sub></em> = 20 ms, <em>τ<sub>m</sub></em> = 139 ms), rasio <em>τ<sub>m</sub>/τ<sub>e</sub></em> = 6,95 (di atas 4, sehingga respons kecepatan teredam halus tanpa overshoot!). Ketika torsi beban melonjak mendadak sebesar Δ<em>T<sub>L</sub></em> = 36 N·m, kecepatan tunak turun sebesar Δ<em>ω</em> = (0,4 / 1,44) × 36 = 10,0 rad/s (95,5 rpm) dan arus naik sebesar Δ<em>I<sub>a</sub></em> = 36 / 1,2 = 30 A. Latihan: hitung rasio <em>τ<sub>m</sub>/τ<sub>e</sub></em> jika <em>J</em> turun menjadi 0,15 kg·m<sup>2</sup>.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengendali umpan-balik PID otomatis (berada di rumpun Penggerak Elektrik).</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 5.B dan mendasari pembacaan fungsi alih Bab 5.D.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan motor DC selalu berosilasi hebat setiap kali menerima perubahan beban kecil.</p>
  </details>
  <details>
  <summary><h3>D. Model blok elektromekanis sederhana dan fungsi alih orde dua</h3></summary>
  <p><strong>Catatan:</strong> Menyusun representasi diagram blok hubungan antara masukan tegangan jangkar <em>V<sub>a</sub>(s)</em> dan keluaran kecepatan <em>Ω(s)</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan fungsi alih dasar motor DC penguatan terpisah dengan mengabaikan atau memasukkan gesekan viskos <em>B</em>.</p>
  <h4>Poin bahasan</h4><p>Transformasi Laplace sederhana dari persamaan tegangan listrik dan persamaan gerak rotasi <em>J dω/dt + Bω = T<sub>m</sub> − T<sub>L</sub></em> [S1]; struktur dua blok berumpan balik GGL lawan [S6]; penggunaan praktis untuk simulasi respons motor DC [S2].</p>
  <h4>Definisi &amp; notasi</h4><p><em>B</em> = koefisien gesekan viskos (N·m·s/rad); <em>s</em> = variabel Laplace; <em>G(s) = Ω(s) / V<sub>a</sub>(s)</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p><em>Ω(s)/V<sub>a</sub>(s)</em> = <em>K<sub>t</sub></em> / [(<em>L<sub>a</sub>s + R<sub>a</sub></em>)(<em>Js + B</em>) + <em>K<sub>e</sub>K<sub>t</sub></em>].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada motor DC penguatan terpisah tanpa gesekan (<em>B</em> = 0), dengan <em>R<sub>a</sub></em> = 0,4 Ω, <em>L<sub>a</sub></em> = 0,008 H, <em>J</em> = 0,5 kg·m<sup>2</sup>, <em>K<sub>e</sub> = K<sub>t</sub></em> = 1,2, fungsi alihnya adalah <em>Ω(s)/V<sub>a</sub>(s)</em> = 1,2 / (0,004<em>s</em><sup>2</sup> + 0,2<em>s</em> + 1,44). Penguatan statis (<em>s</em> = 0) adalah 1,2/1,44 = 0,833 rad/(s·V). Latihan: hitung kecepatan sudut tanpa beban jika <em>V<sub>a</sub></em> = 200 V.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pengenalan model blok fisik orde dua; perancangan kontroler digital berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menyederhanakan interaksi listrik-mekanis Bab 5.A–C dalam satu rumus terpadu.</p>
  <h4>Kesalahan umum</h4><p>Lupa memasukkan umpan balik negatif GGL lawan <em>K<sub>e</sub></em> ke dalam fungsi alih motor DC.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan perilaku transien dan respons dinamis motor shunt, seri, dan kompon</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan bagaimana ketiga tipe motor DC bereaksi secara dinamis terhadap lonjakan beban singkat dan gangguan tegangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai perbedaan lonjakan arus transien, risiko osilasi, dan penurunan kecepatan sesaat di antara motor shunt, seri, dan kompon.</p>
  <h4>Poin bahasan</h4><p>Respons arus transien motor shunt (penurunan kecepatan kecil diikuti lonjakan arus cepat) dibanding motor seri (fluks ikut naik bersama arus sehingga torsi mengejar lebih cepat tanpa lonjakan arus sebesar shunt) [S1]; sifat redaman menengah motor kompon kumulatif pada beban kejut periodik [S6]; perbedaan kebutuhan kapasitas catu daya transien [S4].</p>
  <h4>Definisi &amp; notasi</h4><p><em>t<sub>rec</sub></em> = waktu pemulihan kecepatan (s); <em>I<sub>peak</sub></em> = puncak arus transien saat beban langkah (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>Perbandingan lonjakan relatif saat torsi beban mendadak naik 2× lipat: motor shunt Δ<em>I<sub>a</sub></em> ≈ 2,0× (fluks tetap); motor seri Δ<em>I<sub>a</sub></em> ≈ 1,41× (fluks ikut naik 1,41× pada daerah tak jenuh).</p>
  <h4>Contoh &amp; latihan</h4><p>Saat beban mesin meningkat mendadak dari 40 N·m ke 80 N·m (2× lipat), motor DC shunt harus menarik arus 2× lebih besar dari catu daya agar torsi pulih. Sebaliknya, motor DC seri di daerah linear hanya membutuhkan kenaikan arus sekitar √2 = 1,41× karena fluks medan ikut meningkat proporsional dengan arus. Latihan: sebutkan mengapa perbedaan respons dinamis ini membuat motor seri lebih ramah terhadap lonjakan arus pada beban traksi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perbandingan kurva keadaan tunak <em>T–n</em> yang sudah dibahas tuntas pada Bab 4.D.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan respons langkah beban Bab 5.C; melengkapi perbandingan tunak Bab 4.D.</p>
  <h4>Kesalahan umum</h4><p>Menganggap ketiga tipe motor DC menarik lonjakan arus transien yang persis sama saat menerima beban kejut.</p>
  </details>
  <details>
  <summary><h3>F. Peta dua zona batas operasi dasar: torsi konstan vs daya konstan</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan secara konseptual batas kemampuan tegangan dan fluks sebagai pengantar menuju Bab 7, Bab 8, dan Bab 9.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi zona operasi di bawah kecepatan dasar dan di atas kecepatan dasar tanpa menduplikasi rumus detail metode kendali.</p>
  <h4>Poin bahasan</h4><p>Definisi kecepatan dasar (<em>base speed</em>) pada tegangan dan fluks nominal [S1]; pengenalan konsep zona torsi konstan (0 hingga <em>n<sub>base</sub></em>, dibahas detail di Bab 7 dan Bab 9) serta zona daya konstan (<em>n<sub>base</sub></em> hingga <em>n<sub>max</sub></em>, dibahas detail di Bab 8) [S4]; penegasan batas komutasi dan batas termal sebagai amplop aman [S3].</p>
  <h4>Definisi &amp; notasi</h4><p><em>n<sub>base</sub></em> = kecepatan dasar (rpm); <em>n<sub>max</sub></em> = kecepatan maksimum mekanis/komutasi (rpm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Batas amplop kerja: <em>P ≤ P<sub>rated</sub></em> dan <em>I<sub>a</sub> ≤ I<sub>rated</sub></em> sepanjang rentang <em>n<sub>min</sub></em> hingga <em>n<sub>max</sub></em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor DC 10 kW memiliki kecepatan dasar 1.000 rpm dan kecepatan maksimum 2.000 rpm. Amplop aman menetapkan torsi nominal 95,5 N·m dari 0–1.000 rpm dan daya konstan 10 kW (torsi maksimum turun bertahap ke 47,7 N·m) pada 1.000–2.000 rpm. Latihan: sebutkan nomor bab di buku ini yang secara khusus membahas metode untuk bekerja di atas 1.000 rpm.</p>
  <h4>Batas Cakupan</h4><p>Hanya memetakan konsep amplop kerja; seluruh perhitungan resistor jangkar, <em>field weakening</em>, Ward-Leonard, dan matriks perbandingan metode dibahas eksklusif di Bab 7, Bab 8, dan Bab 9.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 5; menjadi jembatan konseptual menuju regulasi kecepatan (Bab 6) dan tiga metode kendali kecepatan (Bab 7–9).</p>
  <h4>Kesalahan umum</h4><p>Mengoperasikan motor pada torsi penuh di atas kecepatan dasar sehingga melampaui rating daya kW pelat nama.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Regulasi Kecepatan (Speed Regulation) dan Pengukuran Presisi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas definisi baku regulasi kecepatan, cara menghitung dan mengujinya sesuai standar, serta faktor penyimpangan kecepatan di lapangan.</p>
  <details>
  <summary><h3>A. Definisi standar regulasi kecepatan (SR%) dan interpretasinya</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada rumus baku IEEE untuk menilai kestabilan kecepatan motor DC dari kondisi tanpa beban ke beban penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung persentase regulasi kecepatan dengan benar dan menafsirkan arti nilai SR kecil versus besar.</p>
  <h4>Poin bahasan</h4><p>Definisi IEEE Std 113-1985 terkait perubahan kecepatan relatif terhadap kecepatan beban penuh [S2]; perbedaan motor ber-SR kecil (regulasi baik: shunt) versus SR besar (regulasi buruk: seri) [S1]; arti praktis SR negatif pada motor kompon diferensial yang tidak stabil [S6]; spesifikasi pelat nama terkait batas kecepatan [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Regulasi kecepatan <em>SR</em> (%); kecepatan tanpa beban <em>n<sub>NL</sub></em> (rpm); kecepatan beban penuh <em>n<sub>FL</sub></em> (rpm).</p>
  <h4>Rumus &amp; prosedur</h4><p><em>SR</em> = ((<em>n<sub>NL</sub></em> − <em>n<sub>FL</sub></em>) / <em>n<sub>FL</sub></em>) × 100%. Pastikan penyebut selalu menggunakan kecepatan beban penuh <em>n<sub>FL</sub></em>, bukan kecepatan tanpa beban.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah motor DC shunt memiliki kecepatan tanpa beban <em>n<sub>NL</sub></em> = 1.560 rpm dan kecepatan beban penuh <em>n<sub>FL</sub></em> = 1.500 rpm. Maka <em>SR</em> = ((1.560 − 1.500) / 1.500) × 100% = 4,0%. Latihan: Hitung <em>SR</em> sebuah motor kompon kumulatif dengan <em>n<sub>NL</sub></em> = 1.440 rpm dan <em>n<sub>FL</sub></em> = 1.200 rpm lalu klasifikasikan kestabilannya.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup regulasi frekuensi sistem jaringan tenaga listrik AC.</p>
  <h4>Keterkaitan</h4><p>Menjadi ukuran kuantitatif bagi perbandingan kurva Bab 2 hingga Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Membagi selisih kecepatan dengan <em>n<sub>NL</sub></em> alih-alih <em>n<sub>FL</sub></em> sehingga angka regulasi menjadi terlalu kecil.</p>
  </details>
  <details>
  <summary><h3>B. Faktor-faktor yang memengaruhi regulasi kecepatan motor DC</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada parameter listrik dan termal yang mengubah kemiringan penurunan kecepatan motor saat dibebani.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis sensitivitas SR% terhadap kenaikan resistansi jangkar akibat panas, reaksi jangkar, dan tegangan sumber.</p>
  <h4>Poin bahasan</h4><p>Kenaikan resistansi tembaga jangkar <em>R<sub>a</sub></em> terhadap suhu operasi (koefisien 0,00393/°C) [S1]; efek jatuh tegangan kabel suplai dan sumber tidak kaku (voltage droop) [S4]; pengaruh reaksi jangkar melemahkan fluks sehingga memperkecil SR semu [S6]; dampak keausan dan ketidakstabilan jatuh tegangan sikat [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Koefisien suhu tembaga <em>α<sub>Cu</sub></em> = 0,00393/°C; resistansi jangkar panas <em>R<sub>a,hot</sub></em> (Ω); drop tegangan suplai <em>ΔV<sub>sup</sub></em> (V).</p>
  <h4>Rumus &amp; prosedur</h4><p><em>R<sub>a,hot</sub></em> = <em>R<sub>a,cold</sub></em> × (1 + <em>α<sub>Cu</sub></em> × (<em>T<sub>hot</sub></em> − <em>T<sub>cold</sub></em>)). Semakin besar <em>R<sub>a</sub></em> total atau jatuh tegangan kabel sumber, semakin besar nilai <em>SR</em>%.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Resistansi jangkar dingin (25 °C) adalah 0,40 Ω. Saat motor beroperasi di suhu 95 °C (<em>ΔT</em> = 70 °C), <em>R<sub>a,hot</sub></em> = 0,40 × (1 + 0,00393 × 70) = 0,51 Ω (naik 27,5%). Kenaikan ini memperbesar jatuh tegangan beban penuh dan menaikkan nilai <em>SR</em> secara proporsional. Latihan: Jika motor 240 V / 40 A memiliki <em>SR</em> 4,2% saat dingin, estimasi kenaikan drop tegangan akibat panas jangkar.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan dinamika pemanasan termal transient.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 6.A ke metode pengukuran pengujian Bab 6.C.</p>
  <h4>Kesalahan umum</h4><p>Menghitung prediksi regulasi kecepatan memakai nilai <em>R<sub>a</sub></em> suhu ruang dingin tanpa koreksi suhu kerja.</p>
  </details>
  <details>
  <summary><h3>C. Prosedur uji pengukuran kecepatan tanpa beban dan beban penuh</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada langkah pengujian lapangan menggunakan takometer optik atau enkoder sesuai panduan IEEE.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melaksanakan pengukuran <em>n<sub>NL</sub></em> dan <em>n<sub>FL</sub></em> secara aman, akurat, dan bebas efek transien suhu.</p>
  <h4>Poin bahasan</h4><p>Pemilihan instrumen takometer optik non-kontak atau enkoder presisi tinggi [S2]; syarat kestabilan termal sebelum mencatat angka uji beban penuh [S5]; pencatatan tegangan terminal, arus jangkar, dan arus medan secara simultan [S6]; pencegahan pelepasan beban mendadak pada pengujian motor seri [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Akurasi alat ukur kecepatan (±rpm atau ±%); waktu pemanasan stabilisasi termal (menit); suhu referensi lingkungan (°C).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) pastikan tegangan sumber dan arus medan stabil; (2) jalankan motor pada beban nominal hingga suhu stabil; (3) catat <em>n<sub>FL</sub></em>, <em>V<sub>t</sub></em>, <em>I<sub>a</sub></em>, <em>I<sub>f</sub></em>; (4) turunkan beban ke nol secara bertahap (khusus shunt/kompon) lalu catat <em>n<sub>NL</sub></em>; (5) hitung <em>SR</em>%.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Hasil uji tiga kali pengulangan pada motor shunt memberikan <em>n<sub>FL</sub></em> rata-rata 1.745 rpm dan <em>n<sub>NL</sub></em> rata-rata 1.815 rpm pada <em>V<sub>t</sub></em> = 240,0 V stabil. Nilai <em>SR</em> = ((1.815 − 1.745) / 1.745) × 100% = 4,01%. Latihan: Tentukan faktor pengganggu utama bila tegangan suplai turun dari 240 V (tanpa beban) ke 230 V (beban penuh) selama uji berlangsung.</p>
  <h4>Batas Cakupan</h4><p>Tata cara uji laboratorium dinamometer penuh dirujuk ke manual pengujian mesin listrik.</p>
  <h4>Keterkaitan</h4><p>Menerapkan prosedur IEEE Std 113-1985 ke data praktis Bab 6.A.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan takometer sentuh manual tanpa pelindung keselamatan atau melepas beban penuh pada motor seri saat uji.</p>
  </details>
  <details>
  <summary><h3>D. Memperbaiki regulasi kecepatan: koreksi kabel, kompensasi, dan umpan balik</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada upaya rekayasa memperkecil fluktuasi kecepatan dari kondisi kosong ke beban penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang opsi peningkatan regulasi kecepatan mulai dari instalasi kabel daya hingga pengenalan loop umpan balik kecepatan.</p>
  <h4>Poin bahasan</h4><p>Penurunan resistansi jalur kabel suplai dengan memperbesar penampang konduktor [S4]; penggunaan belitan kompensasi ringan untuk mencegah ketidakstabilan reaksi jangkar [S1]; konsep dasar umpan balik kecepatan tertutup (tachogenerator) untuk menjaga error mendekati nol persen [S6]; batasan kestabilan penguatan kontrol [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Drop tegangan kabel <em>ΔV<sub>k</sub></em> (V); galat kecepatan mantap <em>e<sub>ss</sub></em> (%); rasio perbaikan regulasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi dampak kabel: <em>ΔV<sub>k</sub></em> = 2 × <em>I<sub>L</sub></em> × <em>R<sub>kabel</sub></em>. Mengganti kabel berpenampang terlalu kecil menurunkan <em>SR</em> terukur di sisi motor secara langsung tanpa mengubah konstruksi internal mesin.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor 240 V / 50 A terhubung melalui kabel panjang beresistansi total pulang-pergi 0,24 Ω (drop 12 V atau 5%). Dengan memperbesar penampang kabel sehingga resistansi turun menjadi 0,08 Ω (drop 4 V), regulasi kecepatan efektif di titik beban membaik sekitar 3,3 poin persen. Latihan: Sebutkan satu keuntungan dan satu risiko bila menggunakan loop kontrol kecepatan tertutup dengan sensor takometer analog.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penyetelan PID digital lanjutan atau kontrol vektor AC.</p>
  <h4>Keterkaitan</h4><p>Menyambungkan analisis rugi Bab 6.B dengan topik dinamika pengendalian Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menyalahkan motor memiliki regulasi buruk padahal penyebab utamanya adalah kabel daya terlalu kecil dari panel.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan angka regulasi kecepatan lintas tipe motor DC</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada rangkuman komparatif rentang SR% tipikal untuk motor shunt, kompon, dan seri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyajikan acuan cepat pemilihan tipe motor berdasarkan toleransi penurunan kecepatan yang diizinkan proses.</p>
  <h4>Poin bahasan</h4><p>Rentang tipikal: shunt 3% hingga 8%; kompon kumulatif 10% hingga 25%; seri sangat besar (tidak terdefinisi karena tak boleh tanpa beban) [S1], [S2]; korelasi ukuran kW motor terhadap nilai SR (motor besar cenderung memiliki <em>R<sub>a</sub></em> per-unit lebih kecil sehingga SR lebih baik) [S6]; acuan kesesuaian beban [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Rentang tipikal <em>SR</em> (%); toleransi kecepatan aplikasi (±%).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pencocokan cepat: bila proses menuntut variasi kecepatan di bawah 10% tanpa kontrol umpan balik, pilih shunt; bila toleransi 10–25% dengan torsi start kuat, pilih kompon kumulatif; bila kecepatan bebas turun mengikuti beban besar, pilih seri.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mesin pemotong kertas menuntut kestabilan kecepatan 5% dari tanpa beban ke beban potong. Motor shunt ber-SR 4% memenuhi syarat, sedangkan motor kompon kumulatif ber-SR 18% terlalu melambat saat beban potong masuk. Latihan: Urutkan tiga jenis motor DC dari nilai SR terkecil ke terbesar dan jelaskan penyebab fisiknya.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup regulasi kecepatan motor sinkron magnet permanen (PMSM).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 6 dan mempersiapkan pembaca menuju kajian kurva torsi-kecepatan terpadu Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan persyaratan kecepatan beban derek dengan persyaratan mesin bubut presisi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Pengendalian Kecepatan dengan Tahanan Jangkar (Armature Resistance Control)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas metode pengaturan kecepatan di bawah kecepatan dasar menggunakan resistor eksternal pada jangkar, analisis kemiringan kurva torsi-kecepatan, disipasi daya, dan pemilihan rating termal.</p>
  <details>
  <summary><h3>A. Prinsip penurunan kecepatan dengan resistor seri jangkar</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pengaruh penambahan tahanan luar pada rangkaian jangkar terhadap GGL balik dan kecepatan motor DC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan secara kuantitatif mengapa penambahan tahanan jangkar hanya mampu menurunkan kecepatan di bawah kecepatan dasar.</p>
  <h4>Poin bahasan</h4><p>Penambahan rheostat seri <em>R<sub>ext</sub></em> pada jangkar motor shunt atau kompon untuk menurunkan tegangan efektif jangkar [S1]; sifat operasi di bawah kecepatan dasar (base speed) [S4]; penurunan garis lurus kurva kecepatan terhadap arus jangkar [S6].</p>
  <h4>Definisi &amp; notasi</h4><p><em>R<sub>ext</sub></em> = tahanan tambahan seri jangkar (ohm); <em>V<sub>t</sub></em> = tegangan terminal (V); <em>I<sub>a</sub></em> = arus jangkar (A); <em>E<sub>b</sub></em> = GGL balik (V); n = kecepatan putar (rpm); k = konstanta motor.</p>
  <h4>Rumus &amp; prosedur</h4><p><em>E<sub>b</sub></em> = <em>V<sub>t</sub></em> - <em>I<sub>a</sub></em> (<em>R<sub>a</sub></em> + <em>R<sub>ext</sub></em>); n = (<em>V<sub>t</sub></em> - <em>I<sub>a</sub></em> (<em>R<sub>a</sub></em> + <em>R<sub>ext</sub></em>)) / (k Φ). Pada fluks tetap, kenaikan <em>R<sub>ext</sub></em> memperbesar kemiringan kurva n(<em>I<sub>a</sub></em>) secara proporsional.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor shunt 220 V, <em>R<sub>a</sub></em> = 0,4 Ω, <em>I<sub>a</sub></em> = 30 A berputar 1.200 rpm (<em>E<sub>b1</sub></em> = 220 - 12 = 208 V). Jika ditambah <em>R<sub>ext</sub></em> = 2,6 Ω pada <em>I<sub>a</sub></em> tetap 30 A, <em>E<sub>b2</sub></em> = 220 - 30×3,0 = 130 V, sehingga <em>n<sub>2</sub></em> = 1.200 × (130/208) = 750 rpm. Latihan: hitung <em>R<sub>ext</sub></em> untuk menurunkan kecepatan menjadi 900 rpm pada <em>I<sub>a</sub></em> = 25 A.</p>
  <h4>Batas Cakupan</h4><p>Membahas metode tahanan jangkar pada fluks konstan; kendali tegangan elektronik VFD dibahas di rumpun Penggerak Elektrik dan Kontrol Motor.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan analisis kurva kecepatan Bab 6; menjadi dasar perbandingan dengan kendali fluks pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengira resistor seri jangkar dapat menaikkan kecepatan di atas kecepatan nominal.</p>
  </details>
  <details>
  <summary><h3>B. Karakteristik torsi-kecepatan dan perubahan kemiringan kurva</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis bagaimana kemiringan kurva ω-T bertambah curam akibat tahanan tambahan <em>R<sub>ext</sub></em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung perubahan kemiringan garis torsi-kecepatan dan dampak penurunan regulasi kecepatan saat <em>R<sub>ext</sub></em> dipasang.</p>
  <h4>Poin bahasan</h4><p>Persamaan garis lurus ω sebagai fungsi torsi elektromagnetik T [S1]; pergeseran titik potong tanpa beban yang tetap sama sementara kecepatan beban penuh anjlok [S4]; penurunan kekakuan regulasi kecepatan pada beban fluktuatif [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>ω = kecepatan sudut (rad/s); ω_0 = <em>V<sub>t</sub></em> / (k Φ) (kecepatan tanpa beban ideal); T = torsi (N·m); m = kemiringan kurva = (<em>R<sub>a</sub></em> + <em>R<sub>ext</sub></em>) / (k Φ)<sup>2</sup>.</p>
  <h4>Rumus &amp; prosedur</h4><p>ω = <em>V<sub>t</sub></em> / (k Φ) - ((<em>R<sub>a</sub></em> + <em>R<sub>ext</sub></em>) / (k Φ)<sup>2</sup>) × T. Contoh evaluasi kemiringan dilakukan dengan membandingkan rasio (<em>R<sub>a</sub></em> + <em>R<sub>ext</sub></em>) / <em>R<sub>a</sub></em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor shunt dengan k Φ = 1,4 V·s/rad, <em>V<sub>t</sub></em> = 240 V, <em>R<sub>a</sub></em> = 0,5 Ω memiliki kemiringan awal 0,5 / 1,96 = 0,255 rad/(s·N·m). Dengan <em>R<sub>ext</sub></em> = 1,5 Ω, kemiringan meningkat 4 kali menjadi 1,02 rad/(s·N·m); pada T = 40 N·m kecepatan turun dari 161,2 rad/s menjadi 130,6 rad/s. Latihan: hitung kecepatan saat T = 25 N·m.</p>
  <h4>Batas Cakupan</h4><p>Fluks Φ dianggap tetap (reaksi jangkar diabaikan dalam perhitungan kemiringan linier).</p>
  <h4>Keterkaitan</h4><p>Menggunakan konsep regulasi kecepatan Bab 6; mendasari evaluasi efisiensi Bab 7.C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kecepatan tanpa beban turun ketika resistor seri jangkar ditambahkan.</p>
  </details>
  <details>
  <summary><h3>C. Rugi daya I²R dan efisiensi pada metode tahanan jangkar</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi pemborosan daya sebagai panas pada rheostat eksternal dan penurunan efisiensi sistem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung rugi daya pada resistor tambahan serta rasio efisiensi teoritis akibat penurunan kecepatan.</p>
  <h4>Poin bahasan</h4><p>Disipasi daya <em>P<sub>ext</sub></em> = <em>I<sub>a</sub></em>² <em>R<sub>ext</sub></em> sebagai panas Joule [S1]; proporsionalitas efisiensi terhadap rasio kecepatan <em>n<sub>2</sub></em> / <em>n<sub>1</sub></em> pada torsi konstan [S4]; kebutuhan pendinginan resistor grid atau wire-wound pada operasi kontinu [S6].</p>
  <h4>Definisi &amp; notasi</h4><p><em>P<sub>ext</sub></em> = rugi daya resistor eksternal (W); <em>P<sub>in</sub></em> = daya masukan jangkar (W); <em>η<sub>j</sub></em> = efisiensi rangkaian jangkar (%); <em>n<sub>1</sub></em>, <em>n<sub>2</sub></em> = kecepatan awal dan kecepatan tertahan (rpm).</p>
  <h4>Rumus &amp; prosedur</h4><p><em>P<sub>ext</sub></em> = <em>I<sub>a</sub></em><sup>2</sup> × <em>R<sub>ext</sub></em>; pada torsi dan arus konstan, <em>P<sub>in</sub></em> = <em>V<sub>t</sub></em> <em>I<sub>a</sub></em> tetap sedangkan daya mekanis P_m ≈ <em>E<sub>b</sub></em> <em>I<sub>a</sub></em> turun sebanding dengan <em>n<sub>2</sub></em> / <em>n<sub>1</sub></em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor shunt 250 V, <em>I<sub>a</sub></em> = 40 A, <em>R<sub>a</sub></em> = 0,5 Ω bekerja pada kecepatan awal 1.000 rpm (<em>E<sub>b1</sub></em> = 230 V, P_m1 = 9.200 W). Dengan <em>R<sub>ext</sub></em> = 2,3 Ω, <em>E<sub>b2</sub></em> = 250 - 40×2,8 = 138 V, sehingga <em>n<sub>2</sub></em> = 600 rpm, <em>P<sub>ext</sub></em> = 1.600 × 2,3 = 3.680 W, dan daya mekanis turun menjadi 5.520 W. Latihan: hitung efisiensi jangkar sebelum dan sesudah <em>R<sub>ext</sub></em> dipasang.</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung rugi besi, rugi gesek, atau rugi eksitasi medan shunt; fokus pada rugi tembaga jangkar dan <em>R<sub>ext</sub></em>.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 7.A; membandingkan rugi daya terhadap kendali fluks (Bab 8) dan kendali tegangan (Bab 9).</p>
  <h4>Kesalahan umum</h4><p>Memakai resistor berdaya watt kecil yang hanya cukup untuk uji laboratorium sesaat pada motor industri.</p>
  </details>
  <details>
  <summary><h3>D. Perhitungan bertingkat tahanan jangkar untuk motor seri (diverter & seri)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada variasi tahanan seri dan tahanan paralel (diverter) khusus pada motor DC seri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung nilai tahanan seri dan diverter untuk mencapai kecepatan target pada motor seri.</p>
  <h4>Poin bahasan</h4><p>Rangkaian resistor seri untuk menurunkan kecepatan motor seri di bawah karakteristik dasar [S1]; rangkaian diverter jangkar untuk beban ringan agar kecepatan dapat diturunkan lebih stabil [S6]; perbedaan diverter jangkar vs diverter medan [S4].</p>
  <h4>Definisi &amp; notasi</h4><p><em>R<sub>s</sub></em> = tahanan belitan medan seri (ohm); <em>R<sub>d</sub></em> = tahanan diverter paralel (ohm); <em>I<sub>a</sub></em> = arus jangkar (A); <em>I<sub>L</sub></em> = arus saluran (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>Mode seri: <em>E<sub>b</sub></em> = <em>V<sub>t</sub></em> - <em>I<sub>a</sub></em> (<em>R<sub>a</sub></em> + <em>R<sub>s</sub></em> + <em>R<sub>ext</sub></em>). Mode diverter jangkar: <em>I<sub>L</sub></em> = <em>I<sub>a</sub></em> + I_d dengan I_d = (<em>V<sub>t</sub></em> - <em>E<sub>b</sub></em> - <em>I<sub>a</sub></em> <em>R<sub>a</sub></em>) / <em>R<sub>d</sub></em> dan fluks sebanding dengan <em>I<sub>L</sub></em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor seri 230 V, <em>R<sub>a</sub></em> + <em>R<sub>s</sub></em> = 0,8 Ω, <em>I<sub>a</sub></em> = 20 A berputar 900 rpm (<em>E<sub>b1</sub></em> = 214 V). Bila ingin diturunkan ke 600 rpm pada torsi konstan (<em>I<sub>a</sub></em> tetap 20 A), <em>E<sub>b2</sub></em> = 214 × (600/900) = 142,7 V, sehingga <em>R<sub>ext</sub></em> = (230 - 142,7)/20 - 0,8 = 3,57 Ω. Latihan: hitung daya yang didisipasikan pada <em>R<sub>ext</sub></em> tersebut.</p>
  <h4>Batas Cakupan</h4><p>Asumsi fluks linear terhadap arus saluran <em>I<sub>L</sub></em> untuk penyederhanaan analisis daerah tak jenuh.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan karakteristik motor seri Bab 3; relevan untuk analisis starting motor seri Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menukar perhitungan diverter medan (untuk menaikkan kecepatan) dengan diverter jangkar.</p>
  </details>
  <details>
  <summary><h3>E. Batasan aplikasi industri dan pemilihan rating resistor kendali</h3></summary>
  <p><strong>Catatan:</strong> Meninjau kapan kendali tahanan jangkar masih layak secara teknis dan batas siklus kerja (duty cycle).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan rating arus, resistansi, dan daya termal resistor kendali untuk operasi intermiten.</p>
  <h4>Poin bahasan</h4><p>Pemakaian praktis pada derek kecil, hoist, dan penggerak intermiten berbiaya rendah [S4]; standar siklus kerja motor dan perangkat bantu menurut IEC 60034-1 (S1, S2, S3) [S3]; batasan tidak cocok untuk beban yang menuntut kecepatan konstan saat torsi berubah [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>S3 = siklus kerja periodik intermiten; D = faktor durasi (%); P_rat = daya rating kontinu resistor (W); <em>I<sub>rms</sub></em> = arus efektif termal (A).</p>
  <h4>Rumus &amp; prosedur</h4><p><em>I<sub>rms</sub></em> = <em>I<sub>a</sub></em> × √(t_on / T_siklus); P_rat ≥ <em>I<sub>rms</sub></em><sup>2</sup> × <em>R<sub>ext</sub></em> × k_aman (dengan faktor keamanan termal tipikal 1,25).</p>
  <h4>Contoh &amp; latihan</h4><p>Resistor <em>R<sub>ext</sub></em> = 2,0 Ω dilewati arus 30 A selama 15 detik setiap siklus 60 detik (D = 25%). Maka <em>I<sub>rms</sub></em> = 30 × √(0,25) = 15 A, daya efektif termal 15<sup>2</sup> × 2 = 450 W; dengan faktor keamanan 1,25 dipilih resistor rating minimal 563 W (600 W). Latihan: hitung rating daya jika duty cycle naik menjadi 50%.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pendinginan ruang panel HVAC atau proteksi termistor khusus pada lemari kontrol VFD.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 7; menjadi tolok ukur mengapa kendali tegangan (Bab 9) lebih unggul untuk operasi kontinu.</p>
  <h4>Kesalahan umum</h4><p>Memilih rating resistor hanya berdasarkan arus rata-rata alih-alih arus RMS siklus kerja.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Pengendalian Kecepatan dengan Fluks Medan (Field Control)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas metode pelemahan fluks untuk mempercepat motor DC di atas kecepatan dasar, efisiensi tinggi, bahaya runaway speed, batas komutasi, serta metode diverter medan pada motor seri.</p>
  <details>
  <summary><h3>A. Prinsip pelemahan fluks (field weakening) untuk kecepatan di atas dasar</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada penurunan arus medan shunt untuk menaikkan kecepatan motor DC melampaui kecepatan nominal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kecepatan baru dan perubahan torsi ketika tahanan medan <em>R<sub>f</sub></em> dinaikkan.</p>
  <h4>Poin bahasan</h4><p>Pengaturan rheostat seri pada rangkaian medan shunt untuk menurunkan <em>I<sub>f</sub></em> dan Φ [S1]; sifat metode field weakening yang hanya dapat menaikkan kecepatan di atas base speed [S4]; rentang daya konstan (constant power region) [S6].</p>
  <h4>Definisi &amp; notasi</h4><p><em>R<sub>f</sub></em> = tahanan belitan medan shunt (ohm); <em>R<sub>f,ext</sub></em> = tahanan tambahan medan (ohm); <em>I<sub>f</sub></em> = arus medan (A); Φ = fluks magnet per kutub (Wb); <em>T<sub>max</sub></em> = torsi maksimum pada arus nominal.</p>
  <h4>Rumus &amp; prosedur</h4><p><em>I<sub>f</sub></em> = <em>V<sub>t</sub></em> / (<em>R<sub>f</sub></em> + <em>R<sub>f,ext</sub></em>); <em>n<sub>2</sub></em> / <em>n<sub>1</sub></em> = (<em>E<sub>b2</sub></em> / <em>E<sub>b1</sub></em>) × (Φ_1 / Φ_2). Pada <em>I<sub>a</sub></em> konstan, daya mekanis P_m ≈ <em>E<sub>b</sub></em> <em>I<sub>a</sub></em> hampir konstan sementara torsi T turun sebanding dengan Φ.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor shunt 220 V, <em>R<sub>f</sub></em> = 110 Ω (<em>I<sub>f1</sub></em> = 2,0 A), <em>R<sub>a</sub></em> = 0,4 Ω, <em>I<sub>a</sub></em> = 20 A berputar 1.000 rpm (<em>E<sub>b1</sub></em> = 212 V). Dengan <em>R<sub>f,ext</sub></em> = 55 Ω (<em>I<sub>f2</sub></em> = 1,33 A, fluks linear turun menjadi 66,7%), bila <em>E<sub>b2</sub></em> ≈ 212 V maka <em>n<sub>2</sub></em> ≈ 1.000 / 0,667 = 1.500 rpm. Latihan: hitung kecepatan tepat jika pada kecepatan baru <em>I<sub>a</sub></em> meningkat menjadi 30 A.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan tegangan terminal tetap dan kurva magnetisasi belum terlalu jenuh pada rentang hitung linear.</p>
  <h4>Keterkaitan</h4><p>Melengkapi metode di bawah base speed (Bab 7); menjadi bagian dari profil daya konstan bersama Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menganggap motor shunt dapat dipercepat di bawah kecepatan dasar hanya dengan menambah tahanan medan.</p>
  </details>
  <details>
  <summary><h3>B. Rugi daya kecil pada rangkaian medan dan keunggulan efisiensi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa pengendalian fluks sangat efisien dibandingkan tahanan jangkar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan daya yang hilang pada rheostat medan terhadap daya total masukan motor.</p>
  <h4>Poin bahasan</h4><p>Proporsi kecil arus medan shunt (biasanya 1%–5% dari arus nominal) [S1]; ukuran fisik rheostat medan yang ringkas dan murah [S4]; perbandingan efisiensi terhadap kendali tahanan jangkar pada daya beban tetap [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>P_f = daya total rangkaian medan (W); P_rf,ext = rugi daya pada rheostat medan (W); η = efisiensi keseluruhan (%).</p>
  <h4>Rumus &amp; prosedur</h4><p>P_rf,ext = <em>I<sub>f</sub></em><sup>2</sup> × <em>R<sub>f,ext</sub></em>; rasio rugi kendali terhadap daya motor = P_rf,ext / (<em>V<sub>t</sub></em> × (<em>I<sub>a</sub></em> + <em>I<sub>f</sub></em>)).</p>
  <h4>Contoh &amp; latihan</h4><p>Motor 220 V dengan <em>I<sub>a</sub></em> = 40 A dan <em>R<sub>f</sub></em> = 110 Ω ditambah <em>R<sub>f,ext</sub></em> = 55 Ω: <em>I<sub>f</sub></em> = 220/165 = 1,333 A, sehingga P_rf,ext = (1,333)<sup>2</sup> × 55 = 97,8 W. Dibandingkan daya masukan total 220 × 41,33 = 9.093 W, rugi tambahan pada rheostat hanya 1,07%. Latihan: bandingkan dengan rugi 3.680 W pada rheostat jangkar di Bab 7.C.</p>
  <h4>Batas Cakupan</h4><p>Hanya mengevaluasi rugi resistif rangkaian eksitasi; rugi besi dan gesek dibahas terpisah pada Bab 14.</p>
  <h4>Keterkaitan</h4><p>Berkaitan langsung dengan Bab 7.C; menguatkan alasan adopsi kendali fluks untuk operasi kontinu.</p>
  <h4>Kesalahan umum</h4><p>Memasang rheostat jangkar berdaya besar pada rangkaian medan atau sebaliknya.</p>
  </details>
  <details>
  <summary><h3>C. Risiko kecepatan lebih (runaway speed) saat rangkaian medan terbuka</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis bahaya mekanis fatal akibat hilangnya fluks medan pada motor DC shunt.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mekanisme lonjakan kecepatan eksponensial saat Φ mendekati fluks residu dan merancang proteksi dasarnya.</p>
  <h4>Poin bahasan</h4><p>Konsekuensi persamaan n = <em>E<sub>b</sub></em> / (k Φ) ketika <em>I<sub>f</sub></em> = 0 dan hanya tersisa fluks magnet sisa (residual flux) sekitar 2%–5% [S1]; risiko kerusakan sentrifugal pada komutator dan jangkar [S5]; kewajiban interlock/relay kehilangan medan (field-loss relay) [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Φ_res = fluks magnet residu (Wb); n_run = kecepatan teoritis tanpa medan (rpm); FLR = field-loss relay (relai kehilangan medan).</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat <em>I<sub>f</sub></em> = 0, Φ → Φ_res; jika beban mekanis kecil, kecepatan melonjak ke n_run ≈ <em>E<sub>b</sub></em> / (k Φ_res) yang dapat mencapai 5–10 kali kecepatan nominal.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor shunt berputar 1.200 rpm pada fluks penuh. Jika sambungan medan putus saat beban ringan dan fluks residu tersisa 4% dari fluks nominal, kecepatan teoritis menuju 1.200 / 0,04 = 30.000 rpm sebelum jangkar hancur akibat gaya sentrifugal. Latihan: sebutkan 2 tindakan proteksi perangkat keras wajib untuk mencegah kondisi ini.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada mekanisme fisis dan mitigasi dasar; skema relai proteksi lengkap dibahas pada Bab 17.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan batas keselamatan paling kritis dari Bab 8.A.</p>
  <h4>Kesalahan umum</h4><p>Melepas fuse rangkaian medan secara terpisah saat jangkar masih bertegangan tanpa interlock.</p>
  </details>
  <details>
  <summary><h3>D. Batas kecepatan atas, efek kejenuhan magnetik, dan pemburukan komutasi</h3></summary>
  <p><strong>Catatan:</strong> Membahas kendala elektromagnetik dan mekanis yang membatasi rasio pelemahan fluks (field-weakening ratio).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan rasio kecepatan maksimum yang masih aman terhadap batas komutasi dan kekuatan mekanis rotor.</p>
  <h4>Poin bahasan</h4><p>Pengaruh fluks lemah terhadap dominasi reaksi jangkar (armature reaction) yang menggeser sumbu netral dan memicu bunga api [S1]; rasio pelemahan fluks tipikal 1:2 hingga 1:4 pada motor shunt industri standar [S4]; batas kecepatan maksimum mekanis pada nameplate sesuai IEC 60034-1 [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>FWR = field-weakening ratio (<em>n<sub>max</sub></em> / <em>n<sub>base</sub></em>); <em>n<sub>base</sub></em> = kecepatan dasar (rpm); <em>n<sub>max</sub></em> = kecepatan maksimum aman (rpm).</p>
  <h4>Rumus &amp; prosedur</h4><p>FWR = <em>n<sub>max</sub></em> / <em>n<sub>base</sub></em>. Pada daerah daya konstan, torsi maksimum yang diizinkan pada arus nominal adalah <em>T<sub>max</sub></em> = <em>P<sub>rated</sub></em> / ω.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor DC 15 kW, kecepatan dasar 1.200 rpm, memiliki rasio FWR 1:3 sehingga <em>n<sub>max</sub></em> = 3.600 rpm. Torsi pada kecepatan dasar adalah 15.000 / (2π × 1200/60) = 119,4 N·m, tetapi pada 3.600 rpm torsi maksimum turun menjadi 39,8 N·m. Latihan: hitung kecepatan maksimum bila beban membutuhkan torsi konstan 60 N·m pada 15 kW.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas detail perbaikan permukaan komutator dan penyetelan sikat (dibahas di Buku 04).</p>
  <h4>Keterkaitan</h4><p>Mengaitkan Bab 8.A dengan kendala komutasi yang diperdalam di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan pelemahan fluks melebihi rating <em>n<sub>max</sub></em> mekanis yang tertera pada pelat nama.</p>
  </details>
  <details>
  <summary><h3>E. Pengendalian fluks pada motor seri: field diverter dan tapping medan</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan teknik praktis mengubah kecepatan motor DC seri dengan memodifikasi arus efektif pada belitan medan seri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung pembagian arus pada resistor diverter medan paralel untuk menaikkan kecepatan motor seri.</p>
  <h4>Poin bahasan</h4><p>Rangkaian field diverter paralel terhadap belitan seri [S1]; metode tapped field (pemilihan sadapan belitan medan) yang umum pada motor traksi dan perkakas listrik [S4]; perubahan karakteristik tanpa resistor jangkar berdaya besar [S6].</p>
  <h4>Definisi &amp; notasi</h4><p><em>R<sub>s</sub></em> = tahanan belitan medan seri (ohm); <em>R<sub>df</sub></em> = tahanan diverter medan (ohm); <em>I<sub>s</sub></em> = arus yang melewati belitan seri (A); <em>I<sub>a</sub></em> = arus jangkar total (A).</p>
  <h4>Rumus &amp; prosedur</h4><p><em>I<sub>s</sub></em> = <em>I<sub>a</sub></em> × (<em>R<sub>df</sub></em> / (<em>R<sub>s</sub></em> + <em>R<sub>df</sub></em>)). Pada daerah tak jenuh, torsi sebanding dengan <em>I<sub>a</sub></em> × <em>I<sub>s</sub></em> sehingga arus jangkar akan meningkat untuk menjaga torsi beban yang sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor seri 230 V, <em>R<sub>s</sub></em> = 0,4 Ω, <em>R<sub>a</sub></em> = 0,3 Ω menarik 30 A pada 800 rpm. Jika dipasang field diverter <em>R<sub>df</sub></em> = 0,4 Ω, maka arus medan seri menjadi 50% dari arus jangkar. Untuk torsi konstan (<em>I<sub>a</sub></em> × <em>I<sub>s</sub></em> = 900), <em>I<sub>a</sub></em> baru harus 42,4 A (<em>I<sub>s</sub></em> = 21,2 A), sehingga <em>E<sub>b2</sub></em> = 230 - 42,4×0,5 = 208,8 V dan kecepatan naik menjadi ≈ 800 × (208,8/209) × (30/21,2) = 1.131 rpm. Latihan: hitung nilai <em>R<sub>df</sub></em> untuk menyalurkan 75% arus melalui medan seri.</p>
  <h4>Batas Cakupan</h4><p>Menggunakan asumsi linearitas magnetik sebagai pendekatan pertama sebelum membaca kurva saturasi pabrikan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi metode tahanan jangkar motor seri pada Bab 7.D.</p>
  <h4>Kesalahan umum</h4><p>Melupakan kenaikan arus jangkar saat melemahkan medan seri pada beban bertorsi konstan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Pengendalian Kecepatan dengan Tegangan Jangkar (Armature Voltage Control)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pengaturan kecepatan ber-efisiensi tinggi melalui tegangan terminal jangkar, sistem Ward-Leonard, gabungan daerah torsi-konstan dan daya-konstan, kendala pendinginan kecepatan rendah, serta perbandingan metode.</p>
  <details>
  <summary><h3>A. Prinsip kendali tegangan jangkar (constant torque region)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pengaturan tegangan terminal jangkar <em>V<sub>t</sub></em> dengan fluks medan tetap untuk menghasilkan kecepatan halus di bawah kecepatan dasar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung hubungan linier kecepatan terhadap tegangan jangkar pada torsi beban konstan.</p>
  <h4>Poin bahasan</h4><p>Pengaturan <em>V<sub>t</sub></em> pada motor DC penguatan terpisah (separately excited) dengan <em>I<sub>f</sub></em> konstan [S1]; sifat kurva torsi-kecepatan sejajar tanpa kehilangan regulasi [S4]; rentang operasi torsi konstan dari 0 rpm hingga kecepatan dasar [S6].</p>
  <h4>Definisi &amp; notasi</h4><p><em>V<sub>t</sub></em> = tegangan jangkar terkendali (V); <em>V<sub>base</sub></em> = tegangan nominal jangkar (V); <em>T<sub>rated</sub></em> = torsi nominal (N·m); <em>n<sub>base</sub></em> = kecepatan dasar (rpm).</p>
  <h4>Rumus &amp; prosedur</h4><p>ω = <em>V<sub>t</sub></em> / (k Φ) - (<em>R<sub>a</sub></em> / (k Φ)<sup>2</sup>) × T. Karena Φ dan <em>R<sub>a</sub></em> konstan, perubahan <em>V<sub>t</sub></em> menggeser kurva secara sejajar vertikal.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor DC penguatan terpisah 240 V, <em>R<sub>a</sub></em> = 0,5 Ω, <em>I<sub>a</sub></em> = 20 A berputar 1.500 rpm (<em>E<sub>b1</sub></em> = 230 V). Bila <em>V<sub>t</sub></em> diturunkan menjadi 120 V pada torsi konstan (<em>I<sub>a</sub></em> = 20 A), <em>E<sub>b2</sub></em> = 120 - 10 = 110 V, sehingga <em>n<sub>2</sub></em> = 1.500 × (110/230) = 717 rpm. Latihan: hitung <em>V<sub>t</sub></em> yang dibutuhkan agar motor berputar tepat 1.000 rpm pada arus jangkar 25 A.</p>
  <h4>Batas Cakupan</h4><p>Membahas prinsip tegangan terkendali; detail rangkaian elektronika daya penyearah/chopper berada di rumpun Penggerak Elektrik dan Kontrol Motor.</p>
  <h4>Keterkaitan</h4><p>Menjadi alternatif ber-efisiensi tinggi menggantikan tahanan jangkar (Bab 7).</p>
  <h4>Kesalahan umum</h4><p>Menurunkan tegangan terminal bersama-sama dengan tegangan medan pada motor shunt standar sehingga torsi ikut melemah.</p>
  </details>
  <details>
  <summary><h3>B. Sistem Ward-Leonard: arsitektur klasik dan kemampuan regeneratif</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan konsep klasik motor-generator (M-G set) Ward-Leonard yang menjadi dasar kendali tegangan DC presisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan peran motor penggerak AC, generator DC bervariasi, dan motor DC beban beserta aliran daya dua arahnya.</p>
  <h4>Poin bahasan</h4><p>Skema tiga mesin dalam sistem Ward-Leonard [S1]; pengendalian kecepatan sangat lebar dari nol hingga maksimum dan dua arah putar melalui pembalikan arus medan generator [S4]; kemampuan pengereman regeneratif alami [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>M-G set = pasangan motor-generator; <em>E<sub>g</sub></em> = GGL generator DC (V); <em>E<sub>m</sub></em> = GGL balik motor DC (V); <em>I<sub>a</sub></em> = (<em>E<sub>g</sub></em> - <em>E<sub>m</sub></em>) / (<em>R<sub>ag</sub></em> + <em>R<sub>am</sub></em>).</p>
  <h4>Rumus &amp; prosedur</h4><p><em>I<sub>a</sub></em> = (<em>E<sub>g</sub></em> - <em>E<sub>m</sub></em>) / (<em>R<sub>ag</sub></em> + <em>R<sub>am</sub></em>). Saat <em>E<sub>g</sub></em> diturunkan di bawah <em>E<sub>m</sub></em>, arah <em>I<sub>a</sub></em> berbalik sehingga motor bekerja sebagai generator yang mengembalikan energi ke jaringan AC.</p>
  <h4>Contoh &amp; latihan</h4><p>Sistem Ward-Leonard memiliki <em>R<sub>ag</sub></em> + <em>R<sub>am</sub></em> = 0,6 Ω, <em>E<sub>g</sub></em> = 220 V, <em>E<sub>m</sub></em> = 205 V sehingga <em>I<sub>a</sub></em> = 25 A (mode motor). Ketika <em>E<sub>g</sub></em> diturunkan cepat menjadi 190 V saat inersia menjaga <em>E<sub>m</sub></em> = 205 V, arus berbalik menjadi <em>I<sub>a</sub></em> = -25 A (pengereman regeneratif, daya dikembalikan sekitar 205 × 25 = 5.125 W). Latihan: hitung arus saat <em>E<sub>g</sub></em> = 200 V dan <em>E<sub>m</sub></em> = 208 V.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas arsitektur dan aliran daya; kendali generator DC rinci dibahas pada Buku 02.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 02 (generator DC) dengan kendali motor DC dan pengereman regeneratif (Bab 11).</p>
  <h4>Kesalahan umum</h4><p>Menganggap sistem Ward-Leonard tidak membutuhkan proteksi arus lebih saat <em>E<sub>g</sub></em> dibalik mendadak.</p>
  </details>
  <details>
  <summary><h3>C. Kombinasi kendali tegangan jangkar dan pelemahan fluks</h3></summary>
  <p><strong>Catatan:</strong> Memetakan kurva kemampuan penuh motor DC: torsi konstan di bawah base speed dan daya konstan di atas base speed.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggabungkan kedua metode kendali untuk menghasilkan rentang kecepatan lebar dari mendekati nol hingga beberapa kali kecepatan dasar.</p>
  <h4>Poin bahasan</h4><p>Peta dua daerah operasi: daerah torsi konstan (0 hingga <em>n<sub>base</sub></em>) dengan <em>V<sub>t</sub></em> bervariasi dan Φ penuh, serta daerah daya konstan (<em>n<sub>base</sub></em> hingga <em>n<sub>max</sub></em>) dengan <em>V<sub>t</sub></em> nominal dan Φ melemah [S1]; penerapan standar pada mesin perkakas, penggulung baja, dan elevator [S4].</p>
  <h4>Definisi &amp; notasi</h4><p><em>P<sub>rated</sub></em> = daya nominal (W); <em>T<sub>rated</sub></em> = torsi nominal (N·m); <em>n<sub>base</sub></em> = kecepatan dasar (rpm); <em>n<sub>max</sub></em> = kecepatan maksimum (rpm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk 0 ≤ n ≤ <em>n<sub>base</sub></em>: T ≤ <em>T<sub>rated</sub></em> dan P = T × ω. Untuk <em>n<sub>base</sub></em> ≤ n ≤ <em>n<sub>max</sub></em>: P ≤ <em>P<sub>rated</sub></em> dan T = <em>P<sub>rated</sub></em> / ω.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor DC 30 kW memiliki kecepatan dasar 1.000 rpm dan kecepatan maksimum 2.500 rpm. Di rentang 0–1.000 rpm torsi kontinu penuh = 30.000 / (2π × 1000/60) = 286,5 N·m (pada 500 rpm daya output 15 kW). Pada 2.000 rpm daya tetap 30 kW sehingga torsi maksimum = 143,2 N·m. Latihan: tentukan daya dan torsi tersedia pada 250 rpm dan 2.500 rpm.</p>
  <h4>Batas Cakupan</h4><p>Pendinginan motor diasumsikan tetap memadai (misal blower eksternal) saat beroperasi lama pada kecepatan rendah.</p>
  <h4>Keterkaitan</h4><p>Menyatukan Bab 8 dan Bab 9 menjadi profil operasi standar penggerak DC industri.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan motor berpendingin kipas poros sendiri dapat dibebani torsi penuh 100% terus-menerus pada 10% kecepatan dasar.</p>
  </details>
  <details>
  <summary><h3>D. Batas termal kecepatan rendah dan kebutuhan pendinginan eksternal</h3></summary>
  <p><strong>Catatan:</strong> Meninjau penurunan aliran udara kipas internal saat kecepatan motor DC diturunkan melalui tegangan jangkar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan perlunya blower terpisah atau derating torsi ketika motor dioperasikan pada kecepatan rendah jangka panjang.</p>
  <h4>Poin bahasan</h4><p>Pengaruh berkurangnya aliran udara pendingin pada motor self-ventilated (IC411) ketika kecepatan turun [S3]; konsep derating torsi versus forced ventilation (IC416) [S5]; pemantauan temperatur belitan sesuai kelas isolasi IEC 60034-1 [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>IC411 = pendinginan kipas terpasang pada poros; IC416 = pendinginan blower eksternal kecepatan konstan; ΔT = kenaikan suhu (K).</p>
  <h4>Rumus &amp; prosedur</h4><p>Daya disipasi panas motor kira-kira sebanding dengan aliran udara pendingin; pada motor IC411 aliran turun tajam saat n menurun sehingga <em>I<sub>a</sub></em> kontinu harus diturunkan bila tanpa blower eksternal.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor DC kelas F (kenaikan suhu izin 105 K) self-ventilated bekerja pada 30% kecepatan dasar dalam siklus kontinu. Jika tanpa blower kapasitas pendinginan turun menjadi 55% dari nilai nominal, maka rugi tembaga <em>I<sub>a</sub></em><sup>2</sup> <em>R<sub>a</sub></em> yang boleh dihasilkan turun ke sekitar 0,55× nominal, sehingga arus jangkar kontinu maksimum ≈ √(0,55) = 74% dari <em>I<sub>rated</sub></em>. Latihan: hitung persen torsi kontinu maksimum bila fluks tetap 100%.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain fluida saluran udara mekanis; fokus pada implikasi derating kelistrikan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 9.C; terkait dengan pemanasan dan efisiensi motor di Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan motor DC self-ventilated pada torsi 100% di kecepatan 150 rpm selama berjam-jam.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan teknis-ekonomis tiga metode kendali kecepatan DC</h3></summary>
  <p><strong>Catatan:</strong> Merangkum perbandingan antara kendali tahanan jangkar, fluks medan, dan tegangan jangkar secara kuantitatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih metode pengendalian kecepatan paling tepat berdasarkan rentang kecepatan, efisiensi, regulasi, dan biaya awal.</p>
  <h4>Poin bahasan</h4><p>Matriks perbandingan arah perubahan kecepatan (di bawah/di atas base speed), efisiensi, kekakuan regulasi, kemampuan torsi/daya, serta biaya investasi antara ketiga metode klasik [S1]; panduan seleksi berbasis profil beban industri [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>SR% = regulasi kecepatan; CAPEX = biaya modal awal; OPEX = biaya energi operasi; <em>R<sub>ext</sub></em> = resistor luar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kriteria keputusan: efisiensi relatif, rentang n_min : <em>n<sub>max</sub></em>, kebutuhan torsi konstan vs daya konstan, serta rugi daya tahunan ΔE = ΔP × t_operasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk motor 10 kW yang berjalan 3.000 jam/tahun pada 60% kecepatan dasar dengan torsi penuh, metode tahanan jangkar membuang sekitar 4 kW terus-menerus (12.000 kWh/tahun). Dengan tarif Rp1.445/kWh, pemborosan energi mencapai Rp17,34 juta/tahun—jauh melampaui biaya perangkat kendali tegangan. Latihan: buat rekomendasi metode untuk kipas kecil berdaya 0,5 kW yang jarang diatur kecepatannya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membandingkan inverter AC modern atau VFD; fokus terbatas pada metode klasik motor DC.</p>
  <h4>Keterkaitan</h4><p>Menutup rangkaian Bab 7–9 sebagai penuntun menuju analisis starting (Bab 10).</p>
  <h4>Kesalahan umum</h4><p>Memilih metode kendali hanya berdasarkan harga komponen terendah tanpa menghitung biaya rugi energi tahunan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Karakteristik dan Metode Starting Motor DC</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas bahaya arus starting langsung, perancangan tahanan starter bertahap untuk motor shunt dan seri, konstruksi starter 3-titik/4-titik, serta evaluasi waktu percepatan mekanis.</p>
  <details>
  <summary><h3>A. Batas termal komutator dan ambang daya starting langsung (DOL)</h3></summary>
  <p><strong>Catatan:</strong> Merujuk fenomena fisis <em>E<sub>b</sub></em> = 0 pada Bab 1.E untuk menetapkan batas daya dan batas termal mengapa motor DC wajib memakai pengasut (starter).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung energi panas sesaat <em>I<sup>2</sup>R<sub>a</sub>t</em> pada lilitan dan segmen komutator serta menentukan kriteria ambang daya yang diizinkan DOL.</p>
  <h4>Poin bahasan</h4><p>Penerapan praktis fenomena Bab 1.E ke standar batas arus start aman (tipikal 1,5–2,0× <em>I<sub>rated</sub></em>) [S1]; pemanasan lokal permukaan sikat dan percikan berat (Grade 5–6) akibat arus transien [S4]; ambang daya umum (motor DC kecil di bawah ~0,5 kW umumnya masih tahan DOL singkat karena <em>R<sub>a</sub></em> relatif besar, di atasnya wajib starter) [S5].</p>
  <h4>Definisi &amp; notasi</h4><p><em>E<sub>th</sub></em> = energi panas transien jangkar (J); <em>I<sub>st,max</sub></em> = batas arus starting aman (A); <em>t<sub>accel</sub></em> = waktu percepatan awal (s).</p>
  <h4>Rumus &amp; prosedur</h4><p><em>I<sub>st,max</sub></em> = <em>k</em> × <em>I<sub>rated</sub></em> (<em>k</em> = 1,5–2,0); <em>R<sub>ext,min</sub></em> = (<em>V<sub>t</sub> / I<sub>st,max</sub></em>) − <em>R<sub>a</sub></em>; <em>E<sub>th</sub> = I<sub>st</sub><sup>2</sup> × R<sub>a</sub> × t<sub>accel</sub></em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor DC shunt 220 V, <em>I<sub>rated</sub></em> = 25 A, <em>R<sub>a</sub></em> = 0,5 Ω. Jika dipaksakan DOL tanpa pembatas (arus 440 A selama 0,2 s sebelum sekering trip), energi panas lokal di jangkar mencapai 440<sup>2</sup> × 0,5 × 0,2 = 19.360 J—sekitar 310× lebih besar dari rugi nominal dalam durasi sama! Untuk membatasi arus start ke 2× nominal (50 A), diperlukan total tahanan awal 220 / 50 = 4,4 Ω sehingga <em>R<sub>ext,min</sub></em> = 3,9 Ω. Latihan: hitung <em>R<sub>ext,min</sub></em> jika batas arus start diperketat menjadi 1,6× nominal.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada batas termal dan ambang DOL; tidak mengulang penurunan fisis dasar <em>E<sub>b</sub></em> = 0 yang telah diuraikan di Bab 1.E.</p>
  <h4>Keterkaitan</h4><p>Merujuk langsung Bab 1.E sebagai prasyarat; menjadi landasan perancangan starter bertahap pada Bab 10.B–D.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua motor DC dari 0,1 kW hingga 50 kW dapat dinyalakan DOL tanpa memeriksa nilai <em>R<sub>a</sub></em> dan rating termal sikat.</p>
  </details>
  <details>
  <summary><h3>B. Perancangan resistor starter bertahap (stepped starter) motor shunt</h3></summary>
  <p><strong>Catatan:</strong> Menghitung jumlah tahap dan nilai masing-masing anak tahanan pada starter manual atau kontaktor otomatis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang rangkaian resistor starter N-tahap agar arus start berosilasi di antara batas atas <em>I<sub>max</sub></em> dan batas bawah <em>I<sub>min</sub></em>.</p>
  <h4>Poin bahasan</h4><p>Prinsip rasio geometris tahanan pada starter bertahap motor shunt [S1]; penentuan batas <em>I<sub>max</sub></em> (biasanya 1,5–2,0 <em>I<sub>rated</sub></em>) dan <em>I<sub>min</sub></em> [S6]; proses pemendekan tahap demi tahap saat GGL balik <em>E<sub>b</sub></em> bertambah seiring kenaikan kecepatan [S4].</p>
  <h4>Definisi &amp; notasi</h4><p><em>R<sub>1</sub></em>, <em>R<sub>2</sub></em>, ..., R_n = tahanan total pada tiap tahap (ohm); r_i = elemen resistor di antara ketukan i dan i+1; α = rasio arus <em>I<sub>max</sub></em> / <em>I<sub>min</sub></em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>α = <em>I<sub>max</sub></em> / <em>I<sub>min</sub></em>; <em>R<sub>1</sub></em> = <em>V<sub>t</sub></em> / <em>I<sub>max</sub></em>; R_k = <em>R<sub>1</sub></em> / α^(k-1); jumlah tahap n memenuhi <em>R<sub>a</sub></em> / <em>R<sub>1</sub></em> = (1 / α)^n atau n = log(<em>R<sub>1</sub></em>/<em>R<sub>a</sub></em>) / log(α).</p>
  <h4>Contoh &amp; latihan</h4><p>Motor shunt 220 V, <em>R<sub>a</sub></em> = 0,4 Ω, <em>I<sub>max</sub></em> = 50 A, ingin memakai 4 tahap resistor (5 ketukan). Maka <em>R<sub>1</sub></em> = 220/50 = 4,4 Ω; (<em>R<sub>a</sub></em>/<em>R<sub>1</sub></em>) = 0,0909 = (1/α)^4 sehingga α = 1,821 dan <em>I<sub>min</sub></em> = 27,5 A. Tahanan total tahap: <em>R<sub>1</sub></em> = 4,40 Ω, <em>R<sub>2</sub></em> = 2,42 Ω, <em>R<sub>3</sub></em> = 1,33 Ω, <em>R<sub>4</sub></em> = 0,73 Ω, <em>R<sub>5</sub></em> = 0,40 Ω. Latihan: hitung nilai masing-masing elemen resistor <em>r<sub>1</sub></em> sampai <em>r<sub>4</sub></em>.</p>
  <h4>Batas Cakupan</h4><p>Fluks medan diasumsikan penuh dan konstan sepanjang proses percepatan start.</p>
  <h4>Keterkaitan</h4><p>Menggunakan nilai <em>R<sub>a</sub></em> dan <em>E<sub>b</sub></em> dari Bab 1; diterapkan pada starter tiga-titik dan empat-titik di Bab 10.C.</p>
  <h4>Kesalahan umum</h4><p>Membagi resistor starter menjadi nilai elemen yang sama rata tanpa mengikuti deret geometris.</p>
  </details>
  <details>
  <summary><h3>C. Konstruksi dan fungsi starter tiga-titik (3-point) serta empat-titik (4-point)</h3></summary>
  <p><strong>Catatan:</strong> Mengenal komponen pengaman bawaan starter manual tradisional: kumparan tanpa-tegangan (NVC) dan relai beban lebih (OLR).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan kelebihan dan kelemahan starter 3-titik vs 4-titik saat motor dioperasikan dengan pelemahan fluks.</p>
  <h4>Poin bahasan</h4><p>Wiring terminal L, A, F pada starter 3-titik (NVC seri dengan medan shunt) [S1]; masalah lepasnya tuas starter 3-titik pada pelemahan fluks tinggi [S4]; modifikasi starter 4-point yang menghubungkan NVC paralel terpisah dengan tahanan pembatas [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>NVC = no-volt coil (kumparan pelepas tanpa tegangan); OLR = overload release (pelepas beban lebih); L = line, A = armature, F = field.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada starter 3-titik, arus pengunci NVC = <em>I<sub>f</sub></em>; bila <em>I<sub>f</sub></em> turun tajam karena rheostat medan diperbesar, gaya tarik elektromagnetik NVC gagal menahan pegas tuas sehingga motor mati sendiri.</p>
  <h4>Contoh &amp; latihan</h4><p>Starter 3-titik dirancang agar NVC tetap mengunci selama <em>I<sub>f</sub></em> ≥ 1,1 A. Jika motor 220 V (<em>R<sub>f</sub></em> = 120 Ω) dipercepat dengan menambah <em>R<sub>f,ext</sub></em> = 100 Ω, maka <em>I<sub>f</sub></em> = 220/220 = 1,0 A sehingga tuas akan langsung terlepas. Starter 4-titik mengatasi hal ini karena cabang NVC terpisah dari <em>R<sub>f,ext</sub></em>. Latihan: gambarkan secara naratif perbedaan koneksi NVC pada kedua starter.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada konsep starter klasik dan logika proteksi mekanis; rangkaian PLC/soft-starter modern berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 10.B dengan aspek keamanan pelepasan otomatis saat catu daya padam.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan starter 3-titik untuk motor shunt yang memerlukan rentang pelemahan fluks lebar.</p>
  </details>
  <details>
  <summary><h3>D. Perhitungan starting motor seri dengan fluks variabel</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis perbedaan perhitungan resistor starter motor seri akibat fluks yang berubah bersama arus jangkar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan tahanan tiap tahap starter motor seri saat rasio arus dan fluks diperhitungkan melalui kurva magnetisasi.</p>
  <h4>Poin bahasan</h4><p>Pengaruh berkurangnya fluks saat arus turun dari <em>I<sub>max</sub></em> ke <em>I<sub>min</sub></em> pada motor DC seri [S1]; metode grafis dan perhitungan bertahap berbasis kurva <em>E<sub>b</sub></em>(<em>I<sub>a</sub></em>) pada kecepatan tetap [S6]; kewajiban beban minimum saat start motor seri [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Φ_max, Φ_min = fluks pada arus <em>I<sub>max</sub></em> dan <em>I<sub>min</sub></em>; k_Φ = rasio fluks Φ_min / Φ_max; R_total = <em>R<sub>a</sub></em> + <em>R<sub>s</sub></em> + <em>R<sub>ext</sub></em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada setiap transisi perpindahan ketukan (kecepatan sesaat konstan): (<em>V<sub>t</sub></em> - <em>I<sub>min</sub></em> R_k) / (<em>V<sub>t</sub></em> - <em>I<sub>max</sub></em> R_{k+1}) = Φ_min / Φ_max.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor seri 250 V, <em>R<sub>a</sub></em> + <em>R<sub>s</sub></em> = 0,5 Ω, <em>I<sub>max</sub></em> = 60 A, <em>I<sub>min</sub></em> = 40 A dengan rasio fluks Φ_min/Φ_max = 0,78 (tidak sepenuhnya linear akibat saturasi). Tahap awal <em>R<sub>1</sub></em> = 250/60 = 4,17 Ω. Saat I turun ke 40 A, <em>E<sub>b1</sub></em> = 250 - 40×4,17 = 83,2 V; setelah pindah tahap ke <em>I<sub>max</sub></em> = 60 A, <em>E<sub>b2</sub></em> = 83,2/0,78 = 106,7 V, maka <em>R<sub>2</sub></em> = (250 - 106,7)/60 = 2,39 Ω. Latihan: hitung nilai <em>R<sub>3</sub></em> pada tahap berikutnya.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan membutuhkan kurva magnetisasi aktual mesin untuk hasil akurat di daerah jenuh.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 10.B (shunt) dengan kasus khusus motor seri.</p>
  <h4>Kesalahan umum</h4><p>Memakai rumus deret geometris shunt secara mentah pada motor seri yang sudah mengalami saturasi magnet.</p>
  </details>
  <details>
  <summary><h3>E. Starting tegangan rendah dan evaluasi waktu percepatan (run-up time)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung lama waktu akselerasi rotor dari diam ke kecepatan operasi dengan mempertimbangkan inersia beban.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan waktu start <em>t<sub>s</sub></em> berdasarkan momen inersia gabungan motor-beban dan torsi percepatan rata-rata.</p>
  <h4>Poin bahasan</h4><p>Starting lunak menggunakan peningkatan tegangan jangkar bertahap (ramp) [S4]; persamaan dinamika rotasi J d(ω)/dt = <em>T<sub>m</sub></em> - <em>T<sub>L</sub></em> [S1]; verifikasi agar waktu start tidak melebihi batas termal motor maupun resistor starter [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>J = momen inersia total motor dan beban (kg·m²); T_acc = torsi percepatan rata-rata (N·m); ω_n = kecepatan sudut akhir (rad/s); <em>t<sub>s</sub></em> = waktu start (detik).</p>
  <h4>Rumus &amp; prosedur</h4><p><em>t<sub>s</sub></em> = (J × ω_n) / (<em>T<sub>m</sub></em>,avg - <em>T<sub>L</sub></em>,avg).</p>
  <h4>Contoh &amp; latihan</h4><p>Motor DC dengan inersia rotor dan beban total J = 1,8 kg·m² diakselerasi dari diam ke 1.200 rpm (125,7 rad/s). Jika torsi motor rata-rata selama start adalah 85 N·m dan torsi beban konstan 40 N·m, maka T_acc = 45 N·m dan waktu percepatan <em>t<sub>s</sub></em> = (1,8 × 125,7) / 45 = 5,03 detik. Latihan: hitung waktu start jika <em>T<sub>L</sub></em> meningkat menjadi 65 N·m.</p>
  <h4>Batas Cakupan</h4><p>Asumsi torsi percepatan diwakili oleh nilai rata-rata selama interval start.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 10; menghubungkan dinamika inersia ke pengereman dinamis di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan momen inersia beban besar (seperti roda gila atau sentrifugal) sehingga resistor starter kepanasan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Pengereman Listrik Motor DC (Dynamic, Plugging, Regenerative)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas tiga metode utama pengereman listrik pada motor DC beserta kasus khusus motor seri, perhitungan energi kinetik dan termal resistor, serta panduan pemilihan metode.</p>
  <details>
  <summary><h3>A. Prinsip pengereman dinamis (rheostatic braking) pada motor shunt</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pelepasan jangkar dari sumber daya lalu penyambungannya ke resistor pembuang dengan eksitasi medan tetap aktif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung arus pengereman awal dan torsi perlambatan sesaat saat motor shunt dialihkan ke resistor pengereman.</p>
  <h4>Poin bahasan</h4><p>Peralihan mode motor menjadi generator yang membuang energi kinetik rotor sebagai panas pada <em>R<sub>b</sub></em> [S1]; sifat torsi pengereman yang berkurang linear menuju nol saat kecepatan turun [S4]; keunggulan bebas risiko membalik arah putar [S6].</p>
  <h4>Definisi &amp; notasi</h4><p><em>R<sub>b</sub></em> = tahanan resistor pengereman (ohm); <em>I<sub>b</sub></em> = arus pengereman (A); <em>T<sub>b</sub></em> = torsi pengereman (N·m); <em>E<sub>b</sub></em> = GGL balik sesaat (V).</p>
  <h4>Rumus &amp; prosedur</h4><p><em>I<sub>b</sub></em> = <em>E<sub>b</sub></em> / (<em>R<sub>a</sub></em> + <em>R<sub>b</sub></em>); <em>T<sub>b</sub></em> = k Φ × <em>I<sub>b</sub></em> = ((k Φ)<sup>2</sup> / (<em>R<sub>a</sub></em> + <em>R<sub>b</sub></em>)) × ω.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor shunt 220 V, <em>R<sub>a</sub></em> = 0,4 Ω, <em>I<sub>a</sub></em> = 30 A berputar 1.200 rpm (<em>E<sub>b</sub></em> = 208 V). Jika langsung direm dinamis untuk membatasi arus puncak pengereman menjadi 45 A (1,5× nominal), maka <em>R<sub>a</sub></em> + <em>R<sub>b</sub></em> = 208/45 = 4,62 Ω sehingga <em>R<sub>b</sub></em> = 4,22 Ω. Daya puncak yang diserap resistor adalah 45<sup>2</sup> × 4,22 = 8.546 W. Latihan: hitung arus pengereman ketika kecepatan turun separuh menjadi 600 rpm.</p>
  <h4>Batas Cakupan</h4><p>Rangkaian medan shunt harus tetap tersambung ke catu daya DC selama pengereman dinamis.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan dinamika inersia Bab 10.E; dibandingkan dengan plugging pada Bab 11.B.</p>
  <h4>Kesalahan umum</h4><p>Memutus catu medan bersamaan dengan jangkar sehingga torsi pengereman dinamis hilang sama sekali.</p>
  </details>
  <details>
  <summary><h3>B. Pengereman plugging (counter-current braking) dan bahaya arus ganda</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis teknik penghentian cepat dengan membalik polaritas tegangan jangkar sementara medan tetap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung nilai resistor pembatas plugging yang wajib dipasang agar arus tidak melampaui batas aman komutator.</p>
  <h4>Poin bahasan</h4><p>Tegangan efektif jangkar menjadi <em>V<sub>t</sub></em> + <em>E<sub>b</sub></em> saat polaritas dibalik [S1]; potensi lonjakan arus mendekati dua kali arus starting langsung jika tanpa <em>R<sub>plug</sub></em> [S4]; kewajiban sakelar kecepatan nol (zero-speed switch) agar motor tidak berputar balik [S5].</p>
  <h4>Definisi &amp; notasi</h4><p><em>R<sub>plug</sub></em> = tahanan pembatas plugging (ohm); <em>I<sub>plug</sub></em> = arus pengereman awal (A); ZSS = zero-speed switch.</p>
  <h4>Rumus &amp; prosedur</h4><p><em>I<sub>plug</sub></em> = (<em>V<sub>t</sub></em> + <em>E<sub>b</sub></em>) / (<em>R<sub>a</sub></em> + <em>R<sub>plug</sub></em>); pada saat kecepatan tepat nol (<em>E<sub>b</sub></em> = 0), arus masih <em>V<sub>t</sub></em> / (<em>R<sub>a</sub></em> + <em>R<sub>plug</sub></em>) sehingga catu harus diputus otomatis.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor shunt 220 V, <em>R<sub>a</sub></em> = 0,5 Ω, <em>E<sub>b</sub></em> = 205 V pada 1.200 rpm akan direm secara plugging dengan arus maksimum 50 A. Maka total tahanan <em>R<sub>a</sub></em> + <em>R<sub>plug</sub></em> = (220 + 205)/50 = 8,5 Ω, sehingga <em>R<sub>plug</sub></em> = 8,0 Ω. Bandingkan bila tanpa <em>R<sub>plug</sub></em>: arus akan mencapai 425 / 0,5 = 850 A! Latihan: hitung arus saat kecepatan turun ke 0 rpm bila ZSS gagal memutus catu.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas mekanisme listrik; pemasangan mekanis ZSS pada poros motor dibahas pada standar instalasi.</p>
  <h4>Keterkaitan</h4><p>Melengkapi metode pengereman Bab 11.A dengan opsi perlambatan paling agresif.</p>
  <h4>Kesalahan umum</h4><p>Memakai resistor starter biasa untuk operasi plugging tanpa menghitung penjumlahan tegangan <em>V<sub>t</sub></em> + <em>E<sub>b</sub></em>.</p>
  </details>
  <details>
  <summary><h3>C. Pengereman regeneratif pada beban penurun dan sistem berenergi dua arah</h3></summary>
  <p><strong>Catatan:</strong> Membahas pengembalian energi kinetik atau potensial beban ke rel daya listrik ketika <em>E<sub>b</sub></em> melebihi <em>V<sub>t</sub></em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan kondisi batas terjadinya regenerasi serta besar daya listrik yang dikembalikan ke sumber.</p>
  <h4>Poin bahasan</h4><p>Kondisi <em>E<sub>b</sub></em> di atas <em>V<sub>t</sub></em> yang membalik arah arus jangkar menjadi generator [S1]; aplikasi umum pada lift penurun beban, derek tambang, dan lokomotif turunan [S4]; kebutuhan sumber daya DC yang mampu menyerap arus balik [S6].</p>
  <h4>Definisi &amp; notasi</h4><p><em>I<sub>reg</sub></em> = arus regeneratif (A); P_reg = daya listrik yang dikembalikan ke sumber (W); <em>V<sub>t</sub></em> = tegangan rel daya (V).</p>
  <h4>Rumus &amp; prosedur</h4><p><em>I<sub>reg</sub></em> = (<em>E<sub>b</sub></em> - <em>V<sub>t</sub></em>) / <em>R<sub>a</sub></em>; P_reg = <em>V<sub>t</sub></em> × <em>I<sub>reg</sub></em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor penguatan terpisah 240 V, <em>R<sub>a</sub></em> = 0,4 Ω beroperasi pada beban penurun sehingga kecepatan naik dan <em>E<sub>b</sub></em> mencapai 252 V. Arus balik regeneratif <em>I<sub>reg</sub></em> = (252 - 240)/0,4 = 30 A, menghasilkan daya yang dikembalikan ke rel daya sebesar 240 × 30 = 7.200 W (sementara rugi tembaga jangkar 360 W). Latihan: hitung kecepatan di mana regenerasi mulai terjadi jika motor pada 1.200 rpm menghasilkan <em>E<sub>b</sub></em> = 228 V.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas topologi konverter AC-DC empat kuadran berbasis SCR/IGBT (di rumpun Penggerak Elektrik).</p>
  <h4>Keterkaitan</h4><p>Terhubung langsung dengan sistem Ward-Leonard Bab 9.B.</p>
  <h4>Kesalahan umum</h4><p>Mencoba pengereman regeneratif pada penyearah dioda satu arah tanpa resistor pembuang (dynamic brake chopper).</p>
  </details>
  <details>
  <summary><h3>D. Pengereman dinamis pada motor DC seri dan polaritas belitan medan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan syarat khusus agar motor DC seri mampu membangkitkan arus sendiri saat direm dinamis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa polaritas belitan medan seri harus dibalik relatif terhadap jangkar saat peralihan ke resistor rem.</p>
  <h4>Poin bahasan</h4><p>Kebutuhan membalik sambungan medan seri terhadap jangkar agar arus pengereman tidak mendemagnetisasi fluks residu [S1]; syarat tahanan total di bawah tahanan kritis (<em>R<sub>a</sub></em> + <em>R<sub>s</sub></em> + <em>R<sub>b</sub></em> kurang dari <em>R<sub>c</sub></em>) untuk self-excitation [S6]; penggunaan resistor silang pada motor traksi [S4].</p>
  <h4>Definisi &amp; notasi</h4><p><em>R<sub>c</sub></em> = tahanan kritis eksitasi sendiri (ohm); <em>R<sub>b</sub></em> = resistor pengereman seri (ohm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat self-excitation pengereman seri: arah arus di belitan medan tetap sama seperti saat mode motor, dan <em>R<sub>a</sub></em> + <em>R<sub>s</sub></em> + <em>R<sub>b</sub></em> wajib di bawah nilai tahanan kritis pada kecepatan bersangkutan.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor seri pada 1.000 rpm memiliki tahanan kritis <em>R<sub>c</sub></em> = 6,5 Ω, sedangkan <em>R<sub>a</sub></em> + <em>R<sub>s</sub></em> = 0,7 Ω. Agar pengereman dinamis langsung aktif saat dialihkan ke resistor rem, nilai <em>R<sub>b</sub></em> harus dipilih di bawah 5,8 Ω (misal 3,3 Ω untuk memberikan torsi rem memadai). Latihan: jelaskan apa yang terjadi jika <em>R<sub>b</sub></em> dipasang 8,0 Ω.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas konfigurasi rem elektromagnetik mekanis sepatu/cakram tambahan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 11.A untuk kasus khusus motor seri.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan jangkar dan medan seri langsung ke resistor rem tanpa membalik sambungan salah satunya.</p>
  </details>
  <details>
  <summary><h3>E. Energi kinetik rotor dan kalkulasi kapasitas termal resistor rem</h3></summary>
  <p><strong>Catatan:</strong> Menghitung energi total yang harus diserap resistor pengereman selama perlambatan hingga berhenti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan energi kinetik rotor-beban dalam Joule serta daya puncak dan rata-rata pada resistor rem.</p>
  <h4>Poin bahasan</h4><p>Hubungan energi kinetik rotasi dengan disipasi panas pada <em>R<sub>b</sub></em> [S1]; pembagian energi antara rugi internal <em>R<sub>a</sub></em> dan resistor eksternal <em>R<sub>b</sub></em> [S4]; pengaruh frekuensi siklus pengereman per jam terhadap pemanasan resistor [S3].</p>
  <h4>Definisi &amp; notasi</h4><p><em>E<sub>k</sub></em> = energi kinetik total (J); J = momen inersia gabungan (kg·m²); ω_0 = kecepatan sudut awal (rad/s); E_Rb = energi yang diserap resistor rem (J).</p>
  <h4>Rumus &amp; prosedur</h4><p><em>E<sub>k</sub></em> = 0,5 × J × ω_0<sup>2</sup>; pada pengereman dinamis murni tanpa torsi beban, bagian energi yang diserap <em>R<sub>b</sub></em> adalah E_Rb = <em>E<sub>k</sub></em> × (<em>R<sub>b</sub></em> / (<em>R<sub>a</sub></em> + <em>R<sub>b</sub></em>)).</p>
  <h4>Contoh &amp; latihan</h4><p>Beban mesin dengan J = 4,0 kg·m² dihentikan dengan pengereman dinamis dari 1.200 rpm (125,7 rad/s). Energi kinetik total <em>E<sub>k</sub></em> = 0,5 × 4,0 × (125,7)<sup>2</sup> = 31.601 J. Bila <em>R<sub>a</sub></em> = 0,4 Ω dan <em>R<sub>b</sub></em> = 3,6 Ω, resistor <em>R<sub>b</sub></em> menyerap 31.601 × (3,6/4,0) = 28.441 J per pemberhentian. Jika pengereman terjadi 12 kali per jam, daya disipasi rata-rata = (28.441 × 12) / 3.600 = 94,8 W. Latihan: hitung energi panas yang diserap jika pengereman dilakukan dengan plugging.</p>
  <h4>Batas Cakupan</h4><p>Pada plugging, energi yang dibuang jauh lebih besar (sekitar 3× <em>E<sub>k</sub></em>) karena ada tambahan energi dari sumber.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan Bab 10.E (momen inersia) dengan spesifikasi komponen resistor pada Bab 7.E.</p>
  <h4>Kesalahan umum</h4><p>Hanya menggunakan energi kinetik <em>E<sub>k</sub></em> untuk menilai disipasi panas plugging padahal sumber ikut menyuplai energi.</p>
  </details>
  <details>
  <summary><h3>F. Perbandingan waktu henti, keausan, dan pemilihan metode pengereman</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan panduan perbandingan tiga metode pengereman listrik terhadap karakteristik beban.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih metode pengereman paling sesuai berdasarkan target waktu henti, kebutuhan efisiensi energi, dan biaya perawatan.</p>
  <h4>Poin bahasan</h4><p>Perbandingan profil torsi-kecepatan pengereman dinamis, plugging, dan regeneratif [S1]; dampak termal dan beban komutasi pada masing-masing metode [S4]; studi aplikasi praktis pada lift, mesin cetak, dan derek industri [S6].</p>
  <h4>Definisi &amp; notasi</h4><p><em>t<sub>stop</sub></em> = waktu berhenti (detik); <em>T<sub>b</sub></em> = torsi rem (N·m); <em>T<sub>L</sub></em> = torsi beban penahan (N·m).</p>
  <h4>Rumus &amp; prosedur</h4><p><em>t<sub>stop</sub></em> = (J × ω_0) / (<em>T<sub>b</sub></em>,avg + <em>T<sub>L</sub></em>).</p>
  <h4>Contoh &amp; latihan</h4><p>Beban J = 2,0 kg·m², ω_0 = 100 rad/s memiliki torsi gesek/beban <em>T<sub>L</sub></em> = 10 N·m. Pengereman dinamis memberikan torsi rata-rata 40 N·m (<em>t<sub>stop</sub></em> = 200/50 = 4,0 detik), sedangkan plugging memberikan 90 N·m (<em>t<sub>stop</sub></em> = 200/100 = 2,0 detik). Latihan: susun tabel keputusan metode pengereman untuk konveyor botol kaca, lift barang, dan lokomotif tambang.</p>
  <h4>Batas Cakupan</h4><p>Pemilihan akhir di pabrik tetap mempertimbangkan rem parkir mekanis failsafe untuk kondisi daya padam total.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 11; menyiapkan pemahaman aliran daya balik untuk operasi empat kuadran di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan pengereman listrik semata sebagai rem penahan posisi diam (holding brake) pada derek atau lift.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Pembalikan Arah Putar dan Operasi Empat Kuadran</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas aturan pembalikan arah putar motor DC, pemetaan operasi empat kuadran, interlock kontaktor aman, kekhususan motor kompon, serta perhitungan arus RMS siklus bolak-balik.</p>
  <details>
  <summary><h3>A. Aturan pembalikan arah putar motor DC (medan vs jangkar)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada prinsip fisis gaya Lorentz F = B I l untuk membalik arah torsi motor DC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan terminal mana yang harus dibalik agar arah putar berubah tanpa merusak fungsi motor.</p>
  <h4>Poin bahasan</h4><p>Aturan membalik polaritas jangkar ATAU medan (bukan keduanya sekaligus) [S1]; konsekuensi jika polaritas catu utama dibalik pada motor shunt atau seri (arah putar tetap sama) [S4]; keunggulan praktis membalik jangkar vs membalik medan [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>T = k Φ <em>I<sub>a</sub></em>; tanda negatif pada salah satu faktor (Φ atau <em>I<sub>a</sub></em>) membalik arah torsi elektromagnetik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pembalikan arah putar sah: (<em>I<sub>a</sub></em> → -<em>I<sub>a</sub></em>, Φ tetap) atau (Φ → -Φ, <em>I<sub>a</sub></em> tetap). Jika keduanya dibalik (-<em>I<sub>a</sub></em> dan -Φ), hasil kali torsi tetap positif.</p>
  <h4>Contoh &amp; latihan</h4><p>Teknisi menukar kabel positif dan negatif utama pada kotak terminal motor DC shunt 220 V. Karena tegangan jangkar dan medan sama-sama berbalik, kedua arus berbalik serentak sehingga motor tetap berputar ke arah semula. Untuk membalik arah putar, cukup tukar kabel A1 dan A2 (jangkar). Latihan: jelaskan efek yang terjadi pada motor kompon kumulatif jika hanya kabel medan shunt yang dibalik.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada prinsip koneksi rangkaian daya; urutan interlock kontaktor dibahas pada Bab 12.C.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar operasional untuk pemetaan empat kuadran pada Bab 12.B.</p>
  <h4>Kesalahan umum</h4><p>Menukar kabel suplai utama (+ dan -) lalu heran mengapa arah putar motor DC tidak berubah.</p>
  </details>
  <details>
  <summary><h3>B. Konsep operasi empat kuadran pada bidang torsi-kecepatan</h3></summary>
  <p><strong>Catatan:</strong> Memetakan hubungan antara arah putar (kecepatan ω) dan arah torsi (T) ke dalam empat kuadran operasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi mode motoring dan mode generating/braking pada masing-masing kuadran I sampai IV.</p>
  <h4>Poin bahasan</h4><p>Definisi Kuadran I (maju motoring), Kuadran II (maju pengereman/regenerasi), Kuadran III (mundur motoring), dan Kuadran IV (mundur pengereman/regenerasi) [S1]; hubungan tanda daya mekanis P = T × ω [S4]; contoh nyata perjalanan naik-turun lift atau kereta [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Q1, Q2, Q3, Q4 = kuadran operasi; ω = kecepatan sudut (+/-); T = torsi elektromagnetik (+/-); P = T × ω.</p>
  <h4>Rumus &amp; prosedur</h4><p>P = T × ω. Saat P positif (Q1 dan Q3) mesin bekerja sebagai motor; saat P negatif (Q2 dan Q4) mesin menyerap energi mekanis (pengereman regeneratif).</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah hoist mengangkat beban penuh ke atas (ω positif, T positif → Q1, motoring). Saat menurunkan beban penuh dengan kecepatan terkendali, gravitasi memutar poros searah turun (ω negatif) sementara motor menahan ke atas (T positif) sehingga beroperasi di Kuadran IV (P negatif, regeneratif). Latihan: tentukan kuadran saat hoist kosong bergerak turun dan saat mengerem ke atas.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas skema rangkaian jembatan-H atau dual converter SCR empat kuadran secara detail.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 9 (kendali tegangan) dan Bab 11 (pengereman regeneratif).</p>
  <h4>Kesalahan umum</h4><p>Menganggap arah torsi selalu sama dengan arah kecepatan putar pada semua kondisi beban.</p>
  </details>
  <details>
  <summary><h3>C. Interlock kontaktor maju-mundur dan urutan pembalikan aman</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan kebutuhan penguncian silang (interlock) listrik dan mekanis saat membalik arah putar motor DC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun prosedur urutan pelepasan beban, pengereman, dan pembalikan polaritas agar tidak terjadi hubung singkat atau lonjakan torsi.</p>
  <h4>Poin bahasan</h4><p>Bahaya hubung singkat antar-rel jika kontaktor maju (F) dan mundur (R) aktif bersamaan [S4]; penggunaan mechanical interlock dan normally-closed auxiliary contact [S5]; praktik jeda waktu (dead-time) sebelum pembalikan arah [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>F = kontaktor forward; R = kontaktor reverse; NC = normally closed; dead-time = jeda peralihan aman (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat aman logika kontaktor: F_coil hanya boleh berenergi bila R_NC tertutup dan sensor kecepatan memastikan ω berada dalam ambang aman untuk pembalikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada derek overhead dengan motor DC 220 V, pembalikan langsung dari maju penuh ke mundur memicu tegangan jangkar efektif 2×220 = 440 V. Memasang jeda 2 detik pengereman dinamis hingga kecepatan turun di bawah 20% nominal memangkas arus transien lebih dari 60%. Latihan: identifikasi 2 titik kontak interlock minimum pada rangkaian kendali F-R.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan difokuskan pada prinsip proteksi rangkaian; diagram ladder PLC rinci berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 12.A dengan aspek keselamatan pensaklaran industri.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan tombol tekan manual operator tanpa interlock listrik/mekanis pada kontaktor F-R.</p>
  </details>
  <details>
  <summary><h3>D. Pengaruh pembalikan medan vs pembalikan jangkar pada motor kompon</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kehati-hatian khusus ketika membalik arah putar motor DC kompon agar tidak berubah dari kumulatif menjadi diferensial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi polaritas relatif belitan seri dan shunt setelah perubahan sambungan terminal.</p>
  <h4>Poin bahasan</h4><p>Risiko perubahan motor kompon kumulatif menjadi kompon diferensial jika hanya salah satu belitan medan yang dibalik [S1]; mengapa membalik rangkaian jangkar (bersama interpole/kutub bantu) menjadi standar industri [S4]; verifikasi arah medan dengan tes arus rendah [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>F1–F2 = terminal medan shunt; S1–S2 = terminal medan seri; A1–A2 = terminal jangkar; B1–B2 = terminal interpole.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pembalikan aman motor kompon: balik sambungan jangkar beserta kutub bantunya secara satu kesatuan, sementara pasangan F1–F2 dan S1–S2 dibiarkan tetap.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat perawatan, teknisi menukar S1 dan S2 saja untuk membalik motor kompon. Akibatnya fluks seri melawan fluks shunt (kompon diferensial), sehingga saat dibebani kecepatan bukannya turun malah melonjak tak terkendali! Latihan: tuliskan pasangan terminal yang tepat untuk membalik putaran motor kompon kumulatif dengan aman.</p>
  <h4>Batas Cakupan</h4><p>Pengaturan posisi fisik sikat pada komutator untuk motor reversibel dibahas lebih dalam di Buku 04.</p>
  <h4>Keterkaitan</h4><p>Menerapkan pemahaman Bab 4 (motor kompon) pada kasus pembalikan arah.</p>
  <h4>Kesalahan umum</h4><p>Membalik hanya salah satu belitan medan pada motor kompon atau memisahkan koneksi interpole dari jangkar.</p>
  </details>
  <details>
  <summary><h3>E. Transien arus dan pertimbangan torsi puncak pada aplikasi bolak-balik</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi stres listrik dan mekanis pada motor yang sering melakukan start-stop-reverse (duty cycle S4/S5).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung arus efektif RMS siklus bolak-balik untuk memverifikasi apakah motor mengalami pemanasan berlebih.</p>
  <h4>Poin bahasan</h4><p>Karakteristik siklus kerja intermiten dengan pengereman listrik dan pembalikan arah (S5) menurut IEC 60034-1 [S3]; kenaikan rugi tembaga akibat lonjakan arus saat akselerasi dan pengereman [S1]; konsekuensi keausan mekanis kopling dan sikat [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>S5 = siklus kerja periodik intermiten dengan pengereman listrik; <em>I<sub>rms</sub></em> = arus RMS siklus (A); t_i = durasi tiap segmen siklus (s).</p>
  <h4>Rumus &amp; prosedur</h4><p><em>I<sub>rms</sub></em> = √( sum(I_i<sup>2</sup> × t_i) / sum(t_i) ).</p>
  <h4>Contoh &amp; latihan</h4><p>Motor DC meja mesin bekerja berulang setiap 30 detik: akselerasi 45 A selama 3 s, jalan stabil 20 A selama 10 s, rem/balik 40 A selama 2 s, lalu diam 15 s. Nilai <em>I<sub>rms</sub></em> = √((45<sup>2</sup>×3 + 20<sup>2</sup>×10 + 40<sup>2</sup>×2 + 0)/30) = √((6.075+4.000+3.200)/30) = √(442,5) = 21,0 A. Karena melebihi 20 A nominal, perlu verifikasi kenaikan suhu. Latihan: hitung <em>I<sub>rms</sub></em> jika waktu diam dipangkas menjadi 5 detik.</p>
  <h4>Batas Cakupan</h4><p>Rumus mengasumsikan pendinginan sama rata sepanjang siklus; untuk motor IC411 diperlukan koreksi waktu diam.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 12; mengantar ke analisis profil beban mekanis pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Memilih motor hanya berdasarkan arus kerja stabil (20 A) tanpa menghitung <em>I<sub>rms</sub></em> akselerasi dan pengereman.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Kurva Torsi-Kecepatan untuk Berbagai Profil Beban Mekanis</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas klasifikasi beban mekanis, penentuan titik kerja stabil, pencocokan tipe motor DC terhadap beban, sinergi roda gila, serta margin torsi breakaway.</p>
  <details>
  <summary><h3>A. Klasifikasi beban mekanis: torsi konstan, linier, kuadratik, dan daya konstan</h3></summary>
  <p><strong>Catatan:</strong> Mengenali empat pola hubungan torsi beban <em>T<sub>L</sub></em> terhadap kecepatan sudut ω di industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengklasifikasikan peralatan industri nyata ke dalam kurva beban mekanis yang tepat dan memformulasikan persamaannya.</p>
  <h4>Poin bahasan</h4><p>Karakteristik beban torsi konstan (konveyor, hoist, kompresor piston), torsi linier (rol gesek/calender), torsi kuadratik (pompa sentrifugal, kipas/blower), dan daya konstan (penggulung/winder, bubut) [S1]; pentingnya memetakan <em>T<sub>L</sub></em>(ω) sebelum memilih jenis motor DC [S4].</p>
  <h4>Definisi &amp; notasi</h4><p><em>T<sub>L</sub></em> = torsi beban (N·m); ω = kecepatan sudut (rad/s); k_L = konstanta beban; p = eksponen kecepatan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus umum: <em>T<sub>L</sub></em> = T_0 + k_L × ω^p, dengan p = 0 (torsi konstan), p = 1 (linier), p = 2 (kuadratik), dan p = -1 (daya konstan).</p>
  <h4>Contoh &amp; latihan</h4><p>Kipas sentrifugal membutuhkan torsi 40 N·m pada kecepatan 1.000 rpm (daya ≈ 4,19 kW). Karena beban bersifat kuadratik (p = 2), saat kecepatan diturunkan ke 500 rpm (setengahnya), torsi yang dibutuhkan turun menjadi 40 × (0,5)<sup>2</sup> = 10 N·m dan daya turun menjadi 0,52 kW (1/8 daya awal!). Latihan: hitung torsi dan daya jika kecepatan kipas dinaikkan menjadi 1.200 rpm.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada model torsi tunak beban; dinamika getaran torsi elastis berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan seluruh kurva torsi-kecepatan motor (Bab 3–5) dengan beban dunia nyata.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan beban pompa sentrifugal membutuhkan daya linier terhadap kecepatan padahal proporsional pangkat tiga.</p>
  </details>
  <details>
  <summary><h3>B. Penentuan titik kerja stabil dan perpotongan kurva motor-beban</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis keseimbangan torsi elektromagnetik motor <em>T<sub>m</sub></em> dengan torsi beban <em>T<sub>L</sub></em> serta uji kestabilan titik potong.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan kecepatan kerja tunak dan menguji kestabilan lokal titik operasi dari kemiringan kedua kurva.</p>
  <h4>Poin bahasan</h4><p>Syarat kesetimbangan tunak <em>T<sub>m</sub></em> = <em>T<sub>L</sub></em> [S1]; kriteria kestabilan dinamis d<em>T<sub>L</sub></em>/d(ω) lebih besar dari d<em>T<sub>m</sub></em>/d(ω) [S6]; analisis dua titik potong atau gangguan torsi sesaat [S4].</p>
  <h4>Definisi &amp; notasi</h4><p><em>T<sub>m</sub></em> = torsi motor (N·m); <em>T<sub>L</sub></em> = torsi beban (N·m); ω_eq = kecepatan setimbang (rad/s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kesetimbangan: <em>T<sub>m</sub></em>(ω_eq) = <em>T<sub>L</sub></em>(ω_eq). Syarat stabil terhadap gangguan kecil: d<em>T<sub>L</sub></em>/d(ω) - d<em>T<sub>m</sub></em>/d(ω) positif.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor DC memiliki kurva <em>T<sub>m</sub></em> = 200 - 1,2 ω (N·m) dan memutar beban pompa <em>T<sub>L</sub></em> = 0,01 ω<sup>2</sup> (N·m). Titik kerja: 0,01 ω<sup>2</sup> + 1,2 ω - 200 = 0 → ω_eq = (-1,2 + √(1,44 + 8)) / 0,02 = 93,6 rad/s (894 rpm). Uji kestabilan: d<em>T<sub>L</sub></em>/d(ω) = +1,872 sedangkan d<em>T<sub>m</sub></em>/d(ω) = -1,2, selisihnya +3,072 (stabil). Latihan: hitung torsi kerja pada titik setimbang tersebut.</p>
  <h4>Batas Cakupan</h4><p>Analisis berlaku pada kondisi kestabilan statis/lambat dengan mengabaikan efek transien listrik cepat.</p>
  <h4>Keterkaitan</h4><p>Menerapkan matematika kurva kecepatan dari Bab 5 dan Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan uji kemiringan stabilitas saat menganalisis motor kompon diferensial pada beban berat.</p>
  </details>
  <details>
  <summary><h3>C. Pencocokan motor DC seri, shunt, dan kompon terhadap profil beban</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pasangan ideal antara jenis eksitasi motor DC dan kebutuhan karakteristik mekanis mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih tipe motor DC paling tepat berdasarkan torsi start, toleransi penurunan kecepatan, dan risiko beban ringan.</p>
  <h4>Poin bahasan</h4><p>Motor seri untuk traksi, derek, dan starter mesin (torsi start sangat tinggi, beban tak pernah lepas) [S1]; motor shunt untuk bubut, bor, dan mesin cetak (kecepatan hampir tetap) [S4]; motor kompon kumulatif untuk press, shear, dan konveyor berat (kombinasi torsi start kuat dan batas kecepatan aman) [S6].</p>
  <h4>Definisi &amp; notasi</h4><p><em>T<sub>st</sub></em> = torsi starting; <em>T<sub>rated</sub></em> = torsi nominal; SR% = regulasi kecepatan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pemilihan berbasis indeks kinerja: rasio <em>T<sub>st</sub></em>/<em>T<sub>rated</sub></em>, toleransi SR%, serta keberadaan kondisi beban nol (no-load).</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah mesin press pelat baja memerlukan torsi kejut tinggi saat pukulan tetapi tetap memakai roda gila dan sesekali berputar tanpa benda kerja. Motor seri berisiko runaway saat idle, motor shunt kurang kuat torsi puncaknya, sehingga motor kompon kumulatif menjadi pilihan terbaik. Latihan: tentukan jenis motor DC yang paling cocok untuk elevator, kipas terowongan, dan lokomotif tambang.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas motor magnet permanen brushless (BLDC) atau motor induksi AC.</p>
  <h4>Keterkaitan</h4><p>Menyatukan pengetahuan komparatif Bab 3, Bab 4, dan Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Memasang motor DC seri dengan penggerak sabuk (belt drive) pada beban berisiko sabuk putus.</p>
  </details>
  <details>
  <summary><h3>D. Analisis torsi beban dengan roda gila (flywheel) untuk beban impak</h3></summary>
  <p><strong>Catatan:</strong> Menghitung bagaimana energi roda gila meredam lonjakan arus motor pada beban pukulan periodik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan peran penurunan kecepatan (speed droop) motor kompon kumulatif agar roda gila dapat melepas energi kinetiknya.</p>
  <h4>Poin bahasan</h4><p>Sinergi motor kompon kumulatif dan roda gila pada mesin punch/press [S1]; pelepasan energi kinetik saat kecepatan turun 10%–20% [S6]; pengurangan ukuran daya nominal motor dibanding beban puncak sesaat [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>ΔE_f = energi dilepas roda gila (J); J_f = momen inersia roda gila (kg·m²); s = slip/penurunan kecepatan relatif.</p>
  <h4>Rumus &amp; prosedur</h4><p>ΔE_f = 0,5 × J_f × (ω_1<sup>2</sup> - ω_2<sup>2</sup>) ≈ J_f × ω_avg<sup>2</sup> × s.</p>
  <h4>Contoh &amp; latihan</h4><p>Roda gila J_f = 15 kg·m² berputar pada 600 rpm (62,8 rad/s). Saat beban impak terjadi, kecepatan turun 10% menjadi 540 rpm (56,5 rad/s). Energi yang dilepas roda gila = 0,5 × 15 × (62,8<sup>2</sup> - 56,5<sup>2</sup>) = 7,5 × (3.944 - 3.192) = 5.640 J dalam 0,5 detik, setara daya puncak tambahan 11,3 kW yang tidak perlu dipasok motor! Latihan: hitung energi lepas jika penurunan kecepatan hanya 5%.</p>
  <h4>Batas Cakupan</h4><p>Asumsi perubahan kecepatan berlangsung tanpa slip sabuk berlebih.</p>
  <h4>Keterkaitan</h4><p>Memperlihatkan alasan praktis di balik regulasi kecepatan motor kompon yang lebih besar dari shunt.</p>
  <h4>Kesalahan umum</h4><p>Memasang motor shunt yang terlalu kaku dengan roda gila sehingga motor menyerap seluruh torsi impak.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi torsi start minimum, beban gesek statis (breakaway), dan faktor layanan</h3></summary>
  <p><strong>Catatan:</strong> Memastikan torsi start motor melebihi torsi gesek diam (stiction) beban dalam kondisi terburuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung margin torsi start dan faktor layanan (service factor) yang aman pada suhu rendah atau beban awal penuh.</p>
  <h4>Poin bahasan</h4><p>Perbedaan torsi gesek statis (breakaway torque) dan torsi jalan kontinu [S4]; pengaruh suhu pelumas dingin terhadap kenaikan torsi awal [S5]; definisi dan penerapan Service Factor menurut praktik industri & IEC 60034-1 [S3].</p>
  <h4>Definisi &amp; notasi</h4><p><em>T<sub>brk</sub></em> = torsi breakaway beban (N·m); SF = service factor; k_m = margin torsi start (<em>T<sub>st</sub></em> / <em>T<sub>brk</sub></em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat aman start: <em>T<sub>st</sub></em> ≥ 1,25 × <em>T<sub>brk</sub></em> (margin minimum 25% di atas beban gesek statis maksimum).</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah konveyor pasir berbeban penuh membutuhkan torsi jalan 110 N·m dan torsi breakaway saat pelumas dingin sebesar 190 N·m. Dengan margin minimum 1,25×, torsi start motor minimal harus 237,5 N·m (sekitar 2,16× torsi jalan nominal). Latihan: nilai apakah motor shunt dengan <em>T<sub>st</sub></em> = 1,8× <em>T<sub>rated</sub></em> memadai atau perlu motor kompon kumulatif.</p>
  <h4>Batas Cakupan</h4><p>Nilai koefisien gesek spesifik komponen mekanis merujuk ke bidang Teknik Mesin.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 13 dan mengantar ke evaluasi rugi-rugi serta efisiensi Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan lonjakan torsi breakaway saat mesin distart ulang setelah berhenti lama dalam kondisi berbeban penuh.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Rugi-Rugi, Efisiensi, dan Pemanasan Motor DC</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas rincian rugi-rugi motor DC, syarat efisiensi maksimum, koreksi tahanan terhadap suhu, kelas isolasi termal IEC 60034-1, serta neraca aliran daya lengkap.</p>
  <details>
  <summary><h3>A. Klasifikasi lengkap rugi-rugi pada motor DC</h3></summary>
  <p><strong>Catatan:</strong> Memetakan seluruh sumber kehilangan daya listrik menjadi panas di dalam motor DC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan rugi tetap (constant losses) dan rugi variabel (variable losses) serta menghitung besar masing-masing komponen.</p>
  <h4>Poin bahasan</h4><p>Rugi tembaga jangkar dan medan (I<sup>2</sup> R), rugi kontak sikat (<em>V<sub>b</sub></em> × <em>I<sub>a</sub></em>), rugi inti besi (histeresis & arus eddy), rugi mekanis (gesekan & angin/windage), serta rugi beban liar (stray load loss) [S1]; pengelompokan sesuai standar uji IEEE Std 113-1985 [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>P_cu = rugi tembaga (W); P_b = rugi sikat (W); P_c = rugi rotasi/inti & mekanis (W); P_stray = rugi beban liar (W).</p>
  <h4>Rumus &amp; prosedur</h4><p>P_loss = P_c + <em>I<sub>a</sub></em><sup>2</sup> <em>R<sub>a</sub></em> + <em>V<sub>b</sub></em> <em>I<sub>a</sub></em> + <em>I<sub>f</sub></em><sup>2</sup> <em>R<sub>f</sub></em> + P_stray.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor shunt 220 V, <em>I<sub>a</sub></em> = 40 A, <em>I<sub>f</sub></em> = 1,5 A, <em>R<sub>a</sub></em> = 0,35 Ω, <em>V<sub>b</sub></em> = 2 V total, rugi rotasi P_c = 380 W, stray loss 1% daya output (≈ 75 W). Maka rugi jangkar = 560 W, rugi sikat = 80 W, rugi medan = 330 W, sehingga total rugi = 1.425 W. Latihan: kelompokkan rugi-rugi di atas menjadi rugi tetap dan rugi variabel.</p>
  <h4>Batas Cakupan</h4><p>Koefisien kerugian besi spesifik material baja silikon tidak diturunkan dari persamaan Maxwell di sini.</p>
  <h4>Keterkaitan</h4><p>Dasar untuk analisis efisiensi maksimum (Bab 14.B) dan koreksi suhu (Bab 14.C).</p>
  <h4>Kesalahan umum</h4><p>Melupakan rugi jatuh tegangan sikat (biasanya 2 V untuk pasangan sikat karbon) pada motor bertegangan rendah.</p>
  </details>
  <details>
  <summary><h3>B. Kondisi efisiensi maksimum dan kurva efisiensi terhadap beban</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan syarat matematis tercapainya efisiensi puncak pada motor DC shunt atau penguatan terpisah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung arus jangkar dan daya keluaran pada saat efisiensi motor mencapai nilai maksimum.</p>
  <h4>Poin bahasan</h4><p>Bukti sederhana turunan d(η)/d(<em>I<sub>a</sub></em>) = 0 yang menghasilkan kondisi rugi variabel sama dengan rugi tetap [S1]; karakteristik efisiensi yang relatif datar di kisaran 70%–100% beban nominal [S4]; pengaruh rugi besi tinggi pada beban ringan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p><em>P<sub>const</sub></em> = total rugi tetap (W); <em>I<sub>a,opt</sub></em> = arus jangkar pada efisiensi maksimum (A); <em>η<sub>max</sub></em> = efisiensi puncak (%).</p>
  <h4>Rumus &amp; prosedur</h4><p><em>I<sub>a</sub></em><sup>2</sup> <em>R<sub>a</sub></em> = <em>P<sub>const</sub></em> → <em>I<sub>a,opt</sub></em> = √(<em>P<sub>const</sub></em> / <em>R<sub>a</sub></em>).</p>
  <h4>Contoh &amp; latihan</h4><p>Motor shunt 240 V memiliki <em>R<sub>a</sub></em> = 0,4 Ω dan total rugi tetap (rugi medan + inti + gesek) <em>P<sub>const</sub></em> = 640 W. Efisiensi maksimum tercapai pada <em>I<sub>a,opt</sub></em> = √(640 / 0,4) = 40 A. Dengan rugi total 1.280 W dan daya masukan 240 × 40 + P_f (asumsi P_f = 240 W di dalam <em>P<sub>const</sub></em>), daya keluaran ≈ 8.560 W dan efisiensi ≈ 87,0%. Latihan: hitung efisiensi saat <em>I<sub>a</sub></em> = 20 A dan 60 A.</p>
  <h4>Batas Cakupan</h4><p>Pendekatan mengasumsikan penurunan tegangan terminal dan rugi sikat diabaikan dalam turunan sederhana.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 14.A dengan praktik pemilihan daya motor agar bekerja di area efisiensi puncak.</p>
  <h4>Kesalahan umum</h4><p>Memilih motor berukuran terlalu besar (oversizing) sehingga selalu berjalan pada beban 25% di area efisiensi buruk.</p>
  </details>
  <details>
  <summary><h3>C. Koreksi tahanan belitan terhadap temperatur operasi</h3></summary>
  <p><strong>Catatan:</strong> Menghitung peningkatan tahanan jangkar dan medan tembaga ketika motor mencapai suhu kerja tunak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonversi nilai tahanan dingin dari pengukuran uji menjadi tahanan panas pada suhu referensi isolasi.</p>
  <h4>Poin bahasan</h4><p>Konstanta suhu tembaga 234,5 °C [S1]; pengaruh kenaikan suhu terhadap meningkatnya rugi tembaga dan turunnya sedikit kecepatan motor shunt [S2]; suhu referensi perhitungan efisiensi sesuai IEC 60034-1 [S3].</p>
  <h4>Definisi &amp; notasi</h4><p><em>R<sub>1</sub></em>, <em>R<sub>2</sub></em> = tahanan pada suhu T_1 dan T_2 (ohm); T_k = konstanta suhu (234,5 °C untuk tembaga).</p>
  <h4>Rumus &amp; prosedur</h4><p><em>R<sub>2</sub></em> = <em>R<sub>1</sub></em> × (234,5 + T_2) / (234,5 + T_1).</p>
  <h4>Contoh &amp; latihan</h4><p>Tahanan jangkar tembaga terukur dingin 0,32 Ω pada T_1 = 25 °C. Saat beroperasi panas di kelas B (T_2 = 75 °C), tahanan meningkat menjadi <em>R<sub>2</sub></em> = 0,32 × (309,5 / 259,5) = 0,382 Ω (+19,3%). Jika arus jangkar 50 A, rugi tembaga naik dari 800 W menjadi 954 W. Latihan: hitung kenaikan tegangan jatuh <em>I<sub>a</sub></em> <em>R<sub>a</sub></em> akibat pemanasan tersebut.</p>
  <h4>Batas Cakupan</h4><p>Hanya menggunakan konstanta tembaga murni; aluminium memiliki konstanta berbeda (225 °C).</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat bagi uji kenaikan suhu di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai Ωmeter ruang dingin langsung untuk perhitungan rugi tembaga beban penuh panas.</p>
  </details>
  <details>
  <summary><h3>D. Kelas isolasi termal dan batas kenaikan suhu IEC 60034-1</h3></summary>
  <p><strong>Catatan:</strong> Memahami sistem klasifikasi isolasi listrik (Kelas B, F, H) dan kaitannya dengan umur belitan motor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan batas suhu maksimum titik terpanas (hot-spot) serta margin suhu aman untuk operasi kontinu.</p>
  <h4>Poin bahasan</h4><p>Batas temperatur kelas A (105 °C), B (130 °C), F (155 °C), dan H (180 °C) berdasarkan IEC 60034-1 [S3]; konsep suhu ambien standar 40 °C dan batas kenaikan suhu (temperature rise) [S5]; aturan Arrhenius tentang penurunan umur isolasi tiap kenaikan 10 °C [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>T_amb = suhu lingkungan acuan (40 °C); ΔT = kenaikan suhu izin (K); T_hs = suhu hot-spot (°C).</p>
  <h4>Rumus &amp; prosedur</h4><p><em>T<sub>max</sub></em> = T_amb + ΔT_izin + margin hot-spot (umumnya 5–15 K tergantung kelas isolasi).</p>
  <h4>Contoh &amp; latihan</h4><p>Motor DC berisolasi Kelas F dioperasikan di ruang mesin bersuhu ambien 50 °C (10 K di atas standar 40 °C). Agar tidak melewati batas 155 °C, kenaikan suhu maksimum belitan harus diturunkan dari 105 K menjadi 95 K, yang menuntut derating arus beban. Latihan: jelaskan efek mengoperasikan motor kelas B terus-menerus pada suhu 140 °C.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kimia polimer resin vernis isolasi.</p>
  <h4>Keterkaitan</h4><p>Berhubungan erat dengan derating pendinginan kecepatan rendah pada Bab 9.D.</p>
  <h4>Kesalahan umum</h4><p>Menganggap motor kelas F selalu aman dioperasikan pada suhu lingkungan 60 °C tanpa derating daya.</p>
  </details>
  <details>
  <summary><h3>E. Aliran daya (Sankey diagram) dan audit efisiensi energi motor DC</h3></summary>
  <p><strong>Catatan:</strong> Menyusun neraca daya lengkap dari terminal listrik masuk hingga poros mekanis keluar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung efisiensi menyeluruh dan mengidentifikasi komponen rugi terbesar yang paling ekonomis untuk diperbaiki.</p>
  <h4>Poin bahasan</h4><p>Penelusuran tahap demi tahap daya masuk <em>P<sub>in</sub></em>, daya elektromagnetik (air-gap power) <em>P<sub>em</sub></em>, hingga daya poros <em>P<sub>out</sub></em> [S1]; peran audit beban pada penghematan energi industri [S4]; perbandingan efisiensi motor DC kecil vs besar [S3].</p>
  <h4>Definisi &amp; notasi</h4><p><em>P<sub>in</sub></em> = <em>V<sub>t</sub></em> × <em>I<sub>L</sub></em> (W); <em>P<sub>em</sub></em> = <em>E<sub>b</sub></em> × <em>I<sub>a</sub></em> (W); <em>P<sub>out</sub></em> = T_out × ω (W); η = (<em>P<sub>out</sub></em> / <em>P<sub>in</sub></em>) × 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p><em>P<sub>out</sub></em> = <em>P<sub>em</sub></em> - P_rot; η = <em>P<sub>out</sub></em> / (<em>V<sub>t</sub></em> × (<em>I<sub>a</sub></em> + <em>I<sub>f</sub></em>)).</p>
  <h4>Contoh &amp; latihan</h4><p>Motor DC 220 V menarik arus saluran 46 A (<em>I<sub>f</sub></em> = 1,5 A, <em>I<sub>a</sub></em> = 44,5 A). <em>P<sub>in</sub></em> = 10.120 W. Rugi medan 330 W, rugi tembaga jangkar (<em>R<sub>a</sub></em> = 0,35 Ω) 693 W, rugi sikat (2 V) 89 W → <em>P<sub>em</sub></em> = 9.008 W. Jika rugi rotasi (inti + gesek) = 420 W dan stray loss = 86 W, maka <em>P<sub>out</sub></em> = 8.502 W dan efisiensi η = 84,0%. Latihan: hitung efisiensi bila beban naik sehingga <em>I<sub>a</sub></em> = 60 A.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup audit tarif listrik atau faktor daya penyearah AC di sisi hulu.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 14; menjadi dasar pengujian efisiensi pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan daya elektromagnetik <em>E<sub>b</sub></em> <em>I<sub>a</sub></em> dengan daya mekanis keluaran poros tanpa mengurangkan rugi rotasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Komutasi, Reaksi Jangkar, dan Kutub Bantu pada Motor DC</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pergeseran sumbu netral pada motor DC, fungsi kutub bantu dan belitan kompensasi, dampak pemburukan komutasi terhadap performa, serta batas pelemahan fluks terhadap stabilitas.</p>
  <details>
  <summary><h3>A. Mekanisme reaksi jangkar pada motor DC dan arah pergeseran sumbu netral</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan perbedaan arah pergeseran magnetic neutral axis (MNA) pada motor DC dibandingkan generator DC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi arah pergeseran MNA pada motor DC serta efek melemahnya fluks bersih akibat kejenuhan ujung kutub.</p>
  <h4>Poin bahasan</h4><p>Distorsi fluks utama oleh MMF jangkar (cross-magnetizing effect) [S1]; pergeseran sumbu netral magnetik berlawanan arah putaran pada motor DC (berkebalikan dari generator) [S4]; efek demagnetisasi akibat kejenuhan ujung kutub (trailing/leading pole tip) [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>MNA = magnetic neutral axis; GNA = geometrical neutral axis; <em>F<sub>a</sub></em> = MMF jangkar (A-turn/kutub).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada motor DC, MMF jangkar memperkuat ujung kutub masuk (leading tip) dan melemahkan ujung kutub keluar (trailing tip), menggeser MNA berlawanan arah putaran rotor.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor DC 4-kutub memiliki arus konduktor jangkar yang menghasilkan MMF 1.200 A-turn per kutub sedangkan MMF medan shunt 3.000 A-turn. Saat beban naik dari nol ke beban penuh, distorsi cross-magnetizing membuat MNA bergeser sekitar 8° listrik berlawanan arah putaran. Jika sikat tetap di GNA, timbul percikan akibat induksi tegangan sisa. Latihan: bandingkan arah pergeseran MNA pada motor versus generator DC.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas pengaruh elektromagnetik reaksi jangkar terhadap karakteristik kecepatan; geometri komutator dibahas di Buku 04.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan penurunan kecepatan motor shunt Bab 2 dengan fenomena fisik pelemahan fluks.</p>
  <h4>Kesalahan umum</h4><p>Menggeser sikat searah putaran motor DC mengikuti aturan generator sehingga percikan justru memburuk.</p>
  </details>
  <details>
  <summary><h3>B. Peran kutub bantu (interpoles / commutating poles) pada motor DC</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan bagaimana kutub bantu menetralkan tegangan reaktansi selama pembalikan arus di bawah sikat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan aturan polaritas kutub bantu pada motor DC agar selalu menghasilkan komutasi bebas bunga api pada seluruh beban.</p>
  <h4>Poin bahasan</h4><p>Pemasangan interpole di antara kutub utama yang terhubung seri dengan jangkar [S1]; aturan polaritas interpole motor DC (sama dengan polaritas kutub utama di belakang arah putar) [S4]; keuntungan otomatis menyesuaikan kompensasi saat arus beban berubah [S6].</p>
  <h4>Definisi &amp; notasi</h4><p><em>L<sub>c</sub></em> = induktansi kumparan jangkar yang mengalami komutasi (H); <em>t<sub>c</sub></em> = waktu komutasi (s); <em>E<sub>r</sub></em> = tegangan reaktansi (V).</p>
  <h4>Rumus &amp; prosedur</h4><p><em>E<sub>r</sub></em> = <em>L<sub>c</sub></em> × (2 I_c / <em>t<sub>c</sub></em>). Agar komutasi bersih, MMF interpole wajib menetralkan MMF jangkar dan membangkitkan GGL lawan sebesar <em>E<sub>r</sub></em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Kumparan jangkar motor DC membawa arus jalur paralel I_c = 15 A dengan induktansi efektif <em>L<sub>c</sub></em> = 0,25 mH. Jika waktu komutasi di bawah sikat adalah <em>t<sub>c</sub></em> = 1,2 ms, tegangan reaktansi mencapai <em>E<sub>r</sub></em> = 0,00025 × (30 / 0,0012) = 6,25 V. Tanpa kutub bantu, tegangan ini akan memicu busur api kontinu di tepi sikat. Latihan: tentukan polaritas kutub bantu untuk motor DC berputar searah jarum jam jika kutub atas adalah Utara.</p>
  <h4>Batas Cakupan</h4><p>Pemeliharaan permukaan sikat dan penyetelan mekanis dudukan sikat berada di Buku 04.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan solusi perangkat keras terhadap gejala Bab 15.A.</p>
  <h4>Kesalahan umum</h4><p>Memasang polaritas interpole terbalik setelah penggantian kabel sehingga komutator memercik hebat saat beban naik.</p>
  </details>
  <details>
  <summary><h3>C. Belitan kompensasi (compensating windings) pada motor beban berat</h3></summary>
  <p><strong>Catatan:</strong> Memahami fungsi belitan kompensasi yang ditanam pada sepatu kutub untuk meredam flashover tegangan tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung jumlah lilitan belitan kompensasi per kutub berdasarkan perbandingan lebar sepatu kutub terhadap kisar kutub.</p>
  <h4>Poin bahasan</h4><p>Fungsi compensating winding menghilangkan distorsi fluks tepat di bawah sepatu kutub [S1]; aplikasi wajib pada motor DC rolling mill, derek besar, dan motor traksi dengan perubahan beban cepat [S4]; pencegahan flashover antar-segmen komutator [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Z_cw = jumlah konduktor belitan kompensasi per kutub; <em>I<sub>a</sub></em> = arus jangkar (A); A = jumlah jalur paralel; Z = konduktor jangkar total; P = jumlah kutub.</p>
  <h4>Rumus &amp; prosedur</h4><p>N_cw = (rasio busur kutub / kisar kutub) × (Z / (2 A P)) (lilitan seri dengan jangkar per kutub).</p>
  <h4>Contoh &amp; latihan</h4><p>Motor DC 6-kutub, belitan lap (A = 6), memiliki Z = 720 konduktor jangkar dengan rasio busur kutub terhadap kisar kutub sebesar 0,70. Jumlah konduktor kompensasi per kutub ≈ 0,70 × (720 / (6 × 6)) = 14 konduktor (atau 7 lilitan penuh per kutub, sesuai rumus <em>N<sub>cw</sub></em> = 0,70 × 720 / (2 × 6 × 6) = 7). Latihan: jelaskan mengapa belitan kompensasi tidak diperlukan pada motor DC kecil 1 kW.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan fokus pada konsep elektromagnetik dan estimasi lilitan; manufaktur alur sepatu kutub di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 15.B untuk motor DC berdaya besar dan dinamika tinggi.</p>
  <h4>Kesalahan umum</h4><p>Menganggap interpole saja sudah cukup untuk mencegah flashover pada motor DC rolling mill berbeban kejut ekstrem.</p>
  </details>
  <details>
  <summary><h3>D. Indikasi awal pemburukan komutasi terhadap performa kecepatan dan torsi</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi bagaimana percikan berlebih dan film oksida buruk memengaruhi stabilitas putaran dan arus jangkar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai hubungan antara gejala visual bunga api, fluktuasi arus, dan penurunan torsi efektif motor.</p>
  <h4>Poin bahasan</h4><p>Skala tingkat percikan bunga api standar industri (grade 1 sampai grade 6) [S5]; pengaruh resistansi kontak sikat yang tidak stabil terhadap riak torsi dan kecepatan [S1]; bahaya ring-fire (flashover keliling) pada beban puncak [S4].</p>
  <h4>Definisi &amp; notasi</h4><p><em>V<sub>b</sub></em> = jatuh tegangan sikat (V); <em>R<sub>contact</sub></em> = resistansi kontak dinamis sikat-komutator (ohm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Peningkatan rugi kontak ΔP_b = Δ<em>V<sub>b</sub></em> × <em>I<sub>a</sub></em> menurunkan efisiensi dan memicu pemanasan lokal komutator.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor shunt 220 V, <em>I<sub>a</sub></em> = 50 A bekerja normal dengan jatuh tegangan sikat 2,0 V (rugi 100 W). Jika getaran atau tekanan sikat lemah membuat <em>V<sub>b</sub></em> melonjak ke 4,5 V, rugi kontak meningkat lebih dari dua kali menjadi 225 W, memicu panas berlebih dan percikan grade 4. Latihan: sebutkan 2 penyebab listrik (bukan mekanis bearing) yang memicu kenaikan grade percikan.</p>
  <h4>Batas Cakupan</h4><p>Tindakan perbaikan seperti sanding, undercutting, dan penyetelan pegas sikat dibahas lengkap pada Buku 04.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 03 dengan fokus perawatan Buku 04.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan percikan grade 3–4 selama motor masih mampu berputar dengan kecepatan normal.</p>
  </details>
  <details>
  <summary><h3>E. Dampak pelemahan fluks ekstrem terhadap kestabilan komutasi</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis mengapa rasio <em>F<sub>a</sub></em> / <em>F<sub>f</sub></em> meningkat drastis ketika motor DC dioperasikan di atas kecepatan dasar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung rasio MMF jangkar terhadap MMF medan pada berbagai tingkat pelemahan fluks untuk mencegah ketidakstabilan.</p>
  <h4>Poin bahasan</h4><p>Peningkatan rasio MMF reaksi jangkar terhadap medan utama saat <em>I<sub>f</sub></em> dikurangi [S1]; risiko kecepatan motor justru menjadi tidak stabil (rising characteristic) akibat demagnetisasi berlebih [S4]; penggunaan compensating winding atau stabilizing winding pada motor speed-control lebar [S6].</p>
  <h4>Definisi &amp; notasi</h4><p><em>F<sub>a</sub></em> / <em>F<sub>f</sub></em> = rasio MMF jangkar terhadap MMF medan utama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat <em>I<sub>f</sub></em> diturunkan menjadi faktor k (kurang dari 1), rasio distorsi meningkat sebesar 1/k pada arus jangkar yang sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor shunt pada kecepatan dasar memiliki <em>F<sub>a</sub></em> = 800 A-turn dan <em>F<sub>f</sub></em> = 2.400 A-turn (rasio <em>F<sub>a</sub></em>/<em>F<sub>f</sub></em> = 0,33). Saat dilemahkan ke 3× kecepatan dasar (<em>I<sub>f</sub></em> menjadi 1/3, <em>F<sub>f</sub></em> = 800 A-turn), rasio <em>F<sub>a</sub></em>/<em>F<sub>f</sub></em> melonjak menjadi 1,00! Pada titik ini reaksi jangkar sangat dominan dan rawan memicu osilasi kecepatan atau flashover. Latihan: tentukan batas rasio <em>F<sub>a</sub></em>/<em>F<sub>f</sub></em> maksimum bila desain hanya mengizinkan 0,75.</p>
  <h4>Batas Cakupan</h4><p>Analisis kuantitatif menggunakan rasio MMF satu dimensi sebagai pendekatan rekayasa.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 15; memperdalam aspek operasional Bab 8.D.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan motor shunt standar tanpa belitan stabilisasi pada rasio pelemahan fluks 1:5.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Pengujian Motor DC Menurut IEEE Std 113-1985 dan IEC 60034-1</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas rangkaian pengujian motor DC mulai dari tahanan isolasi/PI, tahanan belitan, uji tanpa beban Swinburne, uji dinamometer langsung, hingga uji kenaikan suhu.</p>
  <details>
  <summary><h3>A. Pengukuran tahanan isolasi (IR) dan indeks polarisasi (PI) belitan DC</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan prosedur standar pengujian isolasi motor DC sebelum penyalaan awal maupun perawatan berkala.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih tegangan uji megohmmeter yang tepat dan menafsirkan nilai IR serta PI sesuai pedoman pengujian tegangan rendah.</p>
  <h4>Poin bahasan</h4><p>Pemilihan tegangan uji DC (500 V atau 1.000 V untuk motor tegangan rendah) [S5]; perhitungan Polarization Index (PI = <em>R<sub>10min</sub></em> / <em>R<sub>1min</sub></em>) [S2]; koreksi suhu tahanan isolasi terhadap suhu acuan 40 °C [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>IR = insulation resistance (Mohm); PI = polarization index; <em>R<sub>1min</sub></em>, <em>R<sub>10min</sub></em> = pembacaan tahanan isolasi pada menit ke-1 dan ke-10.</p>
  <h4>Rumus &amp; prosedur</h4><p>PI = <em>R<sub>10min</sub></em> / <em>R<sub>1min</sub></em>. Nilai PI di bawah 1,5 menandakan isolasi tercemar lembap/debu karbon; PI antara 2,0–4,0 menunjukkan isolasi dalam kondisi baik.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor DC 220 V diuji megger 500 V: <em>R<sub>1min</sub></em> = 18 Mohm dan <em>R<sub>10min</sub></em> = 45 Mohm pada 30 °C. Maka PI = 45 / 18 = 2,5 (kondisi isolasi baik). Jika pembacaan lain menunjukkan <em>R<sub>1min</sub></em> = 4 Mohm dan <em>R<sub>10min</sub></em> = 5 Mohm (PI = 1,25), motor wajib dibersihkan dari debu karbon dan dikeringkan sebelum dioperasikan. Latihan: sebutkan mengapa debu karbon sikat sangat menurunkan IR motor DC dibanding motor induksi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengujian impuls lonjakan tegangan (surge comparison) atau tangent delta tegangan tinggi.</p>
  <h4>Keterkaitan</h4><p>Prosedur wajib sebelum menjalankan pengujian berbeban di Bab 16.B–E.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan isolasi baik hanya dari pembacaan 5 detik pertama tanpa memantau indeks polarisasi atau suhu.</p>
  </details>
  <details>
  <summary><h3>B. Uji tahanan belitan (winding resistance) dan verifikasi kesimetrian jangkar</h3></summary>
  <p><strong>Catatan:</strong> Membahas metode pengukuran tahanan DC presisi (4-wire / Kelvin bridge) untuk memverifikasi kondisi jangkar dan medan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung penyimpangan tahanan terhadap nilai spesifikasi pabrik setelah dikoreksi ke suhu standar.</p>
  <h4>Poin bahasan</h4><p>Pengukuran tahanan belitan medan shunt, seri, interpole, dan jangkar menggunakan Ωmeter resolusi tinggi [S2]; teknik drop-of-potential (volt-ampere) sebagai alternatif lapangan [S5]; deteksi lilitan hubung singkat atau sambungan riser kendor [S4].</p>
  <h4>Definisi &amp; notasi</h4><p><em>R<sub>a</sub></em> = tahanan jangkar (ohm); <em>R<sub>f</sub></em> = tahanan medan (ohm); V_drop = jatuh tegangan terukur (V); I_test = arus uji DC (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>R = V_drop / I_test, lalu dikoreksi ke 25 °C atau 75 °C memakai rumus koreksi suhu tembaga.</p>
  <h4>Contoh &amp; latihan</h4><p>Pengujian drop-of-potential pada jangkar motor DC di suhu ruang 25 °C memberikan I_test = 10,0 A dan V_drop = 3,45 V (setelah sikat diangkat dan probe langsung pada segmen komutator berseberangan). Maka <em>R<sub>a</sub></em> = 0,345 Ω. Bila nilai pabrik pada 25 °C adalah 0,340 Ω, selisih hanya +1,5% (normal). Latihan: hitung nilai yang diharapkan jika pengukuran dilakukan di suhu 40 °C.</p>
  <h4>Batas Cakupan</h4><p>Keterbatasan pembacaan Ωmeter biasa tidak mencakup uji hubung singkat antar-lilitan dinamis (growler test).</p>
  <h4>Keterkaitan</h4><p>Menerapkan koreksi suhu Bab 14.C ke dalam verifikasi lapangan.</p>
  <h4>Kesalahan umum</h4><p>Mengukur tahanan jangkar melalui sikat karbon sehingga resistansi kontak ikut tercampur ke hasil pengukuran.</p>
  </details>
  <details>
  <summary><h3>C. Uji tanpa beban (no-load / Swinburne test) untuk rugi rotasi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan prinsip uji tanpa beban menurut IEEE Std 113-1985 untuk memperkirakan efisiensi motor DC shunt tanpa membebani poros.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung rugi rotasi tetap dan memprediksi efisiensi motor pada sembarang arus beban.</p>
  <h4>Poin bahasan</h4><p>Prosedur menjalankan motor shunt pada tegangan dan kecepatan nominal tanpa beban mekanis [S1]; pemisahan rugi konstan P_c dari daya masukan tanpa beban [S2]; batasan uji Swinburne yang tidak dapat diterapkan langsung pada motor seri [S6].</p>
  <h4>Definisi &amp; notasi</h4><p><em>I<sub>0</sub></em> = arus saluran tanpa beban (A); <em>I<sub>a0</sub></em> = arus jangkar tanpa beban (A); P_c = rugi konstan (W).</p>
  <h4>Rumus &amp; prosedur</h4><p>P_c = <em>V<sub>t</sub></em> <em>I<sub>0</sub></em> - <em>I<sub>a0</sub></em><sup>2</sup> <em>R<sub>a</sub></em> - <em>V<sub>b</sub></em> <em>I<sub>a0</sub></em> (mencakup rugi inti, gesek, angin, dan medan jika dihitung bersama).</p>
  <h4>Contoh &amp; latihan</h4><p>Motor shunt 220 V (<em>R<sub>a</sub></em> = 0,4 Ω, <em>R<sub>f</sub></em> = 110 Ω) saat uji tanpa beban menarik <em>I<sub>0</sub></em> = 4,5 A (<em>I<sub>f</sub></em> = 2,0 A, <em>I<sub>a0</sub></em> = 2,5 A) dengan jatuh sikat 2 V. Maka <em>P<sub>in</sub></em>0 = 990 W, rugi tembaga jangkar 2,5 W, rugi sikat 5 W, rugi rotasi + medan = 982,5 W. Pada beban <em>I<sub>a</sub></em> = 30 A, total rugi ≈ 982,5 + 360 + 60 = 1.402,5 W, <em>P<sub>in</sub></em> = 7.040 W, prediksi efisiensi = 80,1%. Latihan: hitung efisiensi terprediksi pada <em>I<sub>a</sub></em> = 45 A.</p>
  <h4>Batas Cakupan</h4><p>Stray load loss sering diestimasi 1% dari output pada uji tidak langsung ini.</p>
  <h4>Keterkaitan</h4><p>Memvalidasi perhitungan neraca daya Bab 14 secara eksperimental.</p>
  <h4>Kesalahan umum</h4><p>Mencoba menjalankan uji tanpa beban Swinburne pada motor DC seri murni (risiko runaway!).</p>
  </details>
  <details>
  <summary><h3>D. Uji beban langsung (brake / dynamometer test) dan uji back-to-back</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan metode pengukuran efisiensi langsung menggunakan dinamometer serta metode Hopkinson untuk motor besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung torsi poros, daya keluaran, dan efisiensi nyata dari data pengukuran beban penuh.</p>
  <h4>Poin bahasan</h4><p>Pengukuran langsung <em>P<sub>out</sub></em> menggunakan pronny brake atau dinamometer eddy-current/regeneratif [S1]; prinsip uji back-to-back (Hopkinson) dua motor identik untuk menghemat daya listrik pengujian [S2]; akurasi verifikasi kelas efisiensi IEC 60034-1 [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>T_out = torsi keluaran poros (N·m); n = kecepatan terukur (rpm); <em>η<sub>dir</sub></em> = efisiensi langsung (%).</p>
  <h4>Rumus &amp; prosedur</h4><p><em>P<sub>out</sub></em> = (2 × π × n × T_out) / 60; <em>η<sub>dir</sub></em> = (<em>P<sub>out</sub></em> / (<em>V<sub>t</sub></em> × <em>I<sub>L</sub></em>)) × 100%.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam uji dinamometer, motor DC 240 V menarik arus total 42 A (<em>P<sub>in</sub></em> = 10.080 W) sambil menghasilkan torsi poros T_out = 55 N·m pada kecepatan 1.500 rpm. Maka <em>P<sub>out</sub></em> = (2 × 3,1416 × 1.500 × 55) / 60 = 8.639 W, sehingga efisiensi langsung terukur η = 8.639 / 10.080 = 85,7%. Latihan: hitung rugi total motor dalam kondisi beban penuh tersebut.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas detail kalibrasi mekanis sel beban dinamometer.</p>
  <h4>Keterkaitan</h4><p>Pembanding langsung terhadap uji tidak langsung Swinburne di Bab 16.C.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan faktor konversi rpm ke rad/s (2π/60) saat menghitung daya mekanis poros.</p>
  </details>
  <details>
  <summary><h3>E. Uji kenaikan suhu (temperature rise test) dan penentuan posisi netral sikat</h3></summary>
  <p><strong>Catatan:</strong> Membahas pengujian ketahanan termal jangka panjang sampai kesetimbangan panas dan metode penyetelan sumbu netral listrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan kenaikan suhu rata-rata belitan melalui metode perubahan tahanan dan memastikan sumbu netral berada pada titik minimum percikan.</p>
  <h4>Poin bahasan</h4><p>Kriteria stabilitas uji panas kontinu (perubahan suhu di bawah 1 K per jam atau sesuai IEC 60034-1) [S3]; metode rise-by-resistance sesuai IEEE Std 113-1985 [S2]; teknik inductive kick untuk menyetel posisi sumbu netral sikat [S5].</p>
  <h4>Definisi &amp; notasi</h4><p><em>R<sub>cold</sub></em> = tahanan dingin (ohm); R_hot = tahanan akhir uji panas (ohm); T_cold, T_hot = suhu dingin dan panas (°C).</p>
  <h4>Rumus &amp; prosedur</h4><p>ΔT = ((R_hot - <em>R<sub>cold</sub></em>) / <em>R<sub>cold</sub></em>) × (234,5 + T_cold).</p>
  <h4>Contoh &amp; latihan</h4><p>Belitan medan shunt memiliki <em>R<sub>cold</sub></em> = 100,0 Ω pada suhu ambien awal T_cold = 28 °C. Setelah uji beban penuh 4 jam hingga stabil, tahanan terukur panas adalah R_hot = 126,5 Ω. Maka kenaikan suhu belitan ΔT = (26,5 / 100,0) × (234,5 + 28) = 69,6 K (suhu akhir belitan 97,6 °C — sangat aman untuk kelas B maupun F). Latihan: hitung apakah kenaikan suhu masih aman bila R_hot mencapai 138 Ω.</p>
  <h4>Batas Cakupan</h4><p>Metode rise-by-resistance mengukur suhu rata-rata; hot-spot biasanya 5–15 K lebih tinggi.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 16; menjadi bukti kelulusan uji sebelum motor dilepas ke produksi.</p>
  <h4>Kesalahan umum</h4><p>Menghentikan uji kenaikan suhu setelah 30 menit saat suhu belitan masih terus menanjak.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Proteksi, Gangguan Umum, dan Keselamatan Kerja Motor DC</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas koordinasi proteksi arus lebih/beban lebih DC, relai kehilangan medan dan overspeed, matriks troubleshooting, prosedur LOTO dan energi induktif, serta pemeliharaan preventif elektrik.</p>
  <details>
  <summary><h3>A. Proteksi arus lebih, hubung singkat, dan beban lebih termal</h3></summary>
  <p><strong>Catatan:</strong> Merancang koordinasi pengaman kelistrikan untuk melindungi motor DC dari gangguan macet rotor, beban lebih, dan hubung singkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan setting arus relai beban lebih (OLR) dan rating pemutus tenaga/sekering cepat sesuai kurva start motor.</p>
  <h4>Poin bahasan</h4><p>Perbedaan fungsi proteksi hubung singkat (sekering HRC/MCB/MCCB DC) dengan proteksi beban lebih termal (OLR) [S2]; kehati-hatian memutus arus searah yang tidak memiliki titik nol gelombang (zero-crossing) [S3]; nilai rating tipikal pengaman 115%–125% arus nominal kontinu [S4].</p>
  <h4>Definisi &amp; notasi</h4><p><em>I<sub>rated</sub></em> = arus nominal motor (A); I_OLR = setting relai beban lebih (A); V_dc = rating tegangan pemutus DC (V).</p>
  <h4>Rumus &amp; prosedur</h4><p>I_OLR = 1,15 × <em>I<sub>rated</sub></em> (untuk SF = 1,0) atau hingga 1,25 × <em>I<sub>rated</sub></em> (untuk SF = 1,15); pemutus DC wajib memiliki rating DC khusus (bukan rating AC semata).</p>
  <h4>Contoh &amp; latihan</h4><p>Motor DC 220 V, <em>I<sub>rated</sub></em> = 40 A (SF = 1,0) menggunakan MCCB khusus DC dengan rating tegangan minimal 250 VDC. Setting thermal overload dipilih 1,15 × 40 = 46 A agar tidak salah trip saat fluktuasi beban ringan namun tetap melindungi isolasi bila motor tertahan beban lebih. Latihan: jelaskan bahaya memasang MCB khusus AC 230 VAC untuk memutus rangkaian motor DC 220 VDC.</p>
  <h4>Batas Cakupan</h4><p>Koordinasi selektivitas panel distribusi induk dibahas pada rumpun PUIL dan Proteksi Kelistrikan.</p>
  <h4>Keterkaitan</h4><p>Melindungi perangkat yang telah dianalisis arus start-nya pada Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Memakai sekering atau kontaktor berating AC murni pada rangkaian motor DC berinduktansi tinggi.</p>
  </details>
  <details>
  <summary><h3>B. Proteksi kehilangan medan (field-loss relay) dan kecepatan lebih (overspeed)</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan sistem pengaman wajib untuk mencegah kecelakaan sentrifugal akibat putusnya eksitasi medan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan ambang deteksi arus medan minimum dan menggabungkannya dengan sakelar sentrifugal poros.</p>
  <h4>Poin bahasan</h4><p>Prinsip kerja field-loss relay (undercurrent relay) yang memutus suplai jangkar seketika saat <em>I<sub>f</sub></em> turun di bawah ambang [S1]; penggunaan overspeed switch mekanis atau tachometer feedback sebagai proteksi cadangan (backup) [S5]; keterkaitan dengan keselamatan personel [S3].</p>
  <h4>Definisi &amp; notasi</h4><p><em>I<sub>f,min</sub></em> = arus medan minimum kerja (A); <em>I<sub>f,trip</sub></em> = ambang trip relai kehilangan medan (A); n_trip = ambang kecepatan trip (rpm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Setelan tipikal: <em>I<sub>f,trip</sub></em> ≈ 0,8 × <em>I<sub>f,min</sub></em> (pada kondisi pelemahan fluks maksimum); n_trip ≈ 1,15–1,20 × <em>n<sub>max</sub></em> nominal.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor shunt beroperasi dengan arus medan 2,0 A pada kecepatan dasar dan diturunkan hingga minimum 0,8 A pada pelemahan fluks maksimum. Field-loss relay disetel pada 0,65 A (sekitar 81% dari <em>I<sub>f,min</sub></em>) sehingga jika kabel medan putus, kontaktor jangkar langsung trip sebelum rotor melonjak melewati batas aman. Latihan: hitung setelan n_trip jika <em>n<sub>max</sub></em> motor adalah 2.400 rpm.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas diagram pengkabelan relay terprogram digital.</p>
  <h4>Keterkaitan</h4><p>Mitigasi rekayasa langsung dari bahaya runaway yang dianalisis di Bab 8.C.</p>
  <h4>Kesalahan umum</h4><p>Menyetel ambang field-loss relay terlalu tinggi sehingga memicu trip palsu saat pelemahan fluks normal.</p>
  </details>
  <details>
  <summary><h3>C. Diagnosis sistematis gangguan elektrik dan mekanis motor DC</h3></summary>
  <p><strong>Catatan:</strong> Menyusun tabel alur pemecahan masalah (troubleshooting) berbasis gejala lapangan yang terukur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan penyebab akar gangguan seperti motor gagal berputar, kecepatan terlalu tinggi/rendah, panas berlebih, dan arus berlebih.</p>
  <h4>Poin bahasan</h4><p>Alur diagnosis gejala: tidak mau start (suplai, starter, sikat macet, kumparan terbuka), kecepatan abnormal (posisi sikat, koneksi medan salah, tegangan turun), panas berlebih (beban lebih, ventilasi tersumbat, hubung singkat belitan), serta trip berulang [S4]; pentingnya pemeriksaan visual dan data instrumen [S5].</p>
  <h4>Definisi &amp; notasi</h4><p><em>V<sub>t</sub></em> = tegangan terminal (V); <em>I<sub>a</sub></em> = arus jangkar (A); <em>I<sub>f</sub></em> = arus medan (A); R_IR = tahanan isolasi (Mohm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Matriks langkah logis: Gejala → Pengukuran parameter kunci → Hipotesis akar masalah → Uji konfirmasi → Tindakan korektif.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah motor DC shunt berjalan jauh lebih cepat dari normal saat beban ringan dan menarik arus medan hampir nol, padahal tegangan terminal <em>V<sub>t</sub></em> = 220 V normal. Pengukuran resistansi menunjukkan cabang medan terbuka (OL). Akar masalahnya adalah putusnya resistor rheostat medan atau kabel F1–F2. Latihan: buat 3 langkah diagnosis untuk motor DC yang macet dan mendengung saat tombol start ditekan.</p>
  <h4>Batas Cakupan</h4><p>Diagnosis kerusakan bantalan (bearing) dan pelumasan mekanis berada pada bidang Teknik Mesin.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan seluruh konsep karakteristik (Bab 1–15) dan alat ukur (Bab 16).</p>
  <h4>Kesalahan umum</h4><p>Langsung mengganti motor utuh tanpa memeriksa sekering medan, posisi sikat, dan tahanan isolasi terlebih dahulu.</p>
  </details>
  <details>
  <summary><h3>D. Keselamatan kerja: LOTO, pelepasan muatan induktif, dan APD kelistrikan</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan prosedur kerja aman sebelum menyentuh terminal atau membuka penutup komutator motor DC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan urutan Lockout/Tagout (LOTO) dan verifikasi nol tegangan termasuk pada sumber eksitasi medan terpisah.</p>
  <h4>Poin bahasan</h4><p>Prosedur isolasi energi ganda (suplai jangkar DAN suplai medan terpisah) [S3]; penggunaan discharge resistor untuk membuang energi tersimpan 0,5 L I<sup>2</sup> pada belitan medan besar [S1]; kewajiban APD tahan busur api saat pemeriksaan sikat bertegangan [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>LOTO = lockout/tagout; E_ind = energi magnetik tersimpan (J); <em>L<sub>f</sub></em> = induktansi medan (H).</p>
  <h4>Rumus &amp; prosedur</h4><p>E_ind = 0,5 × <em>L<sub>f</sub></em> × <em>I<sub>f</sub></em><sup>2</sup>. Saat rangkaian medan berinduktansi tinggi diputus mendadak tanpa resistor pelepas, tegangan lonjakan V = L dI/dt dapat mencapai ribuan volt.</p>
  <h4>Contoh &amp; latihan</h4><p>Belitan medan motor DC besar memiliki induktansi <em>L<sub>f</sub></em> = 12 H dan membawa arus 3,0 A. Energi magnetik yang tersimpan adalah E_ind = 0,5 × 12 × 9 = 54 J. Jika diputus dalam 5 ms tanpa field-discharge resistor, tegangan induksi sesaat dapat mencapai sekitar 7.200 V dan merusak isolasi maupun membahayakan teknisi. Latihan: jelaskan dua titik isolasi daya yang wajib digembok sebelum perawatan motor penguatan terpisah.</p>
  <h4>Batas Cakupan</h4><p>Mengacu pada prinsip keselamatan kelistrikan umum; regulasi K3 nasional lengkap berada pada rumpun PUIL dan Standar.</p>
  <h4>Keterkaitan</h4><p>Wajib diterapkan sebelum seluruh kegiatan uji dan pemeliharaan di Bab 16 dan Bab 17.C.</p>
  <h4>Kesalahan umum</h4><p>Mematikan MCB jangkar saja tanpa mengisolasi catu daya eksitasi medan terpisah sebelum memeriksa komutator.</p>
  </details>
  <details>
  <summary><h3>E. Pemeliharaan preventif terkait parameter elektrik dan jadwal inspeksi</h3></summary>
  <p><strong>Catatan:</strong> Menyusun checklist inspeksi periodik untuk mempertahankan keandalan operasional dan stabilitas kecepatan motor DC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan interval pemantauan parameter elektrik (arus, tegangan, suhu, IR/PI) untuk deteksi dini degradasi.</p>
  <h4>Poin bahasan</h4><p>Pemeriksaan berkala arus beban, suhu rangka/bantalan, kebersihan filter udara pendingin, serta tren nilai IR/PI [S5]; pencatatan logbook tren penurunan kinerja kecepatan dan peningkatan getaran atau bunga api [S4]; integrasi jadwal inspeksi listrik dengan jadwal perawatan sikat [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>MTBF = mean time between failures; PM = preventive maintenance; IR = insulation resistance (Mohm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Analisis tren: bila nilai IR turun lebih dari 30% antar-inspeksi atau suhu operasi naik lebih dari 10 K pada beban sama, jadwalkan inspeksi korektif sebelum gagal total.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor DC 22 kW pada konveyor tambang mencatat tren IR dari 80 Mohm (Januari) → 55 Mohm (April) → 22 Mohm (Juli) pada suhu serupa. Penurunan drastis ini mengindikasikan penumpukan debu karbon konduktif di dudukan sikat. Pembersihan dan pengeringan terencana memulihkan IR ke 75 Mohm tanpa downtime mendadak. Latihan: susun daftar 5 item pemeriksaan bulanan khusus parameter elektrik motor DC.</p>
  <h4>Batas Cakupan</h4><p>Detail teknis pembubutan, undercutting mika, dan pemilihan grade sikat karbon dibahas penuh di Buku 04.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 17; menjembatani ke studi kasus desain menyeluruh di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menunggu motor mati atau terbakar (run-to-failure) tanpa mencatat tren tahanan isolasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Pemilihan, Aplikasi Industri, dan Studi Kasus Motor DC</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pembacaan pelat nama IEC/NEMA, metodologi pemilihan motor DC, dua studi kasus industri nyata (crane hoist dan winder), serta evaluasi transisi teknologi menuju Buku 04.</p>
  <details>
  <summary><h3>A. Pembacaan pelat nama (nameplate) dan spesifikasi kunci IEC/NEMA</h3></summary>
  <p><strong>Catatan:</strong> Melatih pembacaan data teknis pelat nama motor DC untuk memastikan kecocokan tegangan, daya, arus, dan siklus kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung torsi nominal dan estimasi efisiensi langsung dari data pelat nama sebuah motor DC industri.</p>
  <h4>Poin bahasan</h4><p>Informasi standar nameplate motor DC (daya kW/HP, tegangan jangkar & medan, arus nominal, base/max speed, kelas isolasi, duty cycle, kode pendinginan IC, dan IP enclosure) [S3]; perbedaan konvensi penandaan terminal IEC (A1–A2, E1–E2, F1–F2) vs NEMA [S5].</p>
  <h4>Definisi &amp; notasi</h4><p><em>P<sub>rated</sub></em> = daya poros (W); <em>n<sub>base</sub></em> = kecepatan dasar (rpm); IP = ingress protection; IC = international cooling.</p>
  <h4>Rumus &amp; prosedur</h4><p><em>T<sub>rated</sub></em> = (<em>P<sub>rated</sub></em> × 60) / (2 × π × <em>n<sub>base</sub></em>); <em>η<sub>nameplate</sub></em> = <em>P<sub>rated</sub></em> / (V_a <em>I<sub>a</sub></em> + V_f <em>I<sub>f</sub></em>).</p>
  <h4>Contoh &amp; latihan</h4><p>Pelat nama motor DC mencantumkan: 18,5 kW, 400 V jangkar, 51 A, medan 200 V / 1,8 A, 1.500/3.000 rpm, Kelas F, S1, IC416, IP23. Torsi dasar nominal <em>T<sub>rated</sub></em> = (18.500 × 60)/(2π × 1.500) = 117,8 N·m. Daya masukan total = 20.400 + 360 = 20.760 W, sehingga efisiensi nominal = 18.500/20.760 = 89,1%. Latihan: tentukan torsi maksimum yang tersedia saat motor berputar pada 3.000 rpm.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas konversi desain fisik bingkai NEMA ke metrik IEC secara mekanis.</p>
  <h4>Keterkaitan</h4><p>Mengawali tahap seleksi praktis dan aplikasi industri pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan rating tegangan medan yang sering berbeda (misal setengahnya) dari tegangan jangkar pada pelat nama.</p>
  </details>
  <details>
  <summary><h3>B. Metodologi pemilihan motor DC untuk aplikasi baru dan penggantian</h3></summary>
  <p><strong>Catatan:</strong> Menyusun langkah sistematis memilih motor DC dari analisis kebutuhan beban hingga verifikasi sistem kendali dan proteksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung daya poros, kecepatan dasar, margin torsi, dan kebutuhan pendinginan untuk sebuah spesifikasi mesin.</p>
  <h4>Poin bahasan</h4><p>Enam langkah seleksi: (1) pemetaan kurva beban <em>T<sub>L</sub></em>(ω), (2) penentuan rentang kecepatan n_min–<em>n<sub>max</sub></em>, (3) pemilihan tipe eksitasi (seri/shunt/kompon/penguatan terpisah), (4) verifikasi siklus kerja dan termal, (5) kecocokan catu daya, (6) proteksi dan keselamatan [S1]; panduan penerapan praktis [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>P_req = daya beban puncak/kontinu (kW); <em>n<sub>base</sub></em>, <em>n<sub>max</sub></em> = rentang kecepatan kerja; SF = service factor.</p>
  <h4>Rumus &amp; prosedur</h4><p>P_motor ≥ (<em>T<sub>L</sub></em> × ω_max_torsi) / <em>η<sub>transmisi</sub></em> × margin keamanan (biasanya 1,10–1,20).</p>
  <h4>Contoh &amp; latihan</h4><p>Konveyor pengumpan memerlukan kecepatan 300–1.500 rpm dengan torsi konstan 95 N·m (transmisi efisiensi 92%). Daya poros puncak pada 1.500 rpm = 95 × 157,1 = 14,9 kW; dibagi efisiensi transmisi = 16,2 kW. Dengan margin 1,15× dipilih motor DC penguatan terpisah 18,5 kW, kecepatan dasar 1.500 rpm, lengkap dengan blower eksternal IC416 untuk operasi lama di 300 rpm. Latihan: jelaskan mengapa motor tanpa blower tidak layak dipilih.</p>
  <h4>Batas Cakupan</h4><p>Pertimbangan biaya siklus hidup (TCO) dibandingkan motor AC VFD disinggung hanya sebagai konteks keputusan.</p>
  <h4>Keterkaitan</h4><p>Merangkum seluruh kaidah teknis Bab 1–17 ke dalam alur kerja insinyur.</p>
  <h4>Kesalahan umum</h4><p>Memilih motor hanya dengan menyamakan kW tanpa memeriksa rasio kecepatan, siklus kerja, dan pendinginan.</p>
  </details>
  <details>
  <summary><h3>C. Studi kasus 1: Sistem pengangkat derek (crane hoist) berkecepatan ganda</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan analisis torsi-kecepatan, starting, dan pengereman pada beban gravitasi nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kebutuhan daya angkat, arus jangkar saat menaikkan beban, dan nilai resistor pengereman dinamis saat menurunkan beban.</p>
  <h4>Poin bahasan</h4><p>Karakteristik beban gravitasi kuadran I & IV pada hoist [S1]; alasan historis penggunaan motor seri atau kompon kumulatif dengan batas kecepatan aman [S4]; verifikasi rem tahan mekanis failsafe dan proteksi batas atas [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>m = massa beban (kg); g = 9,81 m/s²; v = kecepatan angkat (m/s); <em>η<sub>g</sub></em> = efisiensi mekanis gearbox dan katrol.</p>
  <h4>Rumus &amp; prosedur</h4><p>P_mech = (m × g × v) / <em>η<sub>g</sub></em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah derek mengangkat beban 2.500 kg dengan kecepatan v = 0,4 m/s dan efisiensi mekanis total <em>η<sub>g</sub></em> = 0,80. Daya poros motor = (2.500 × 9,81 × 0,4) / 0,80 = 12.263 W. Bila digunakan motor DC 220 V dengan efisiensi listrik 86%, arus total ≈ 64,8 A. Saat menurunkan beban, pengereman dinamis + resistor rem menyerap energi potensial sehingga kecepatan terkendali stabil. Latihan: hitung arus motor bila beban dinaikkan menjadi 3.000 kg pada kecepatan sama.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan struktur tali baja, drum, dan gigi reduksi berada di luar cakupan kelistrikan.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan materi Bab 4, Bab 10, Bab 11, dan Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan pengereman dinamis murni untuk menahan beban menggantung di udara saat mesin berhenti.</p>
  </details>
  <details>
  <summary><h3>D. Studi kasus 2: Penggerak mesin bubut/penggulung (winder) daya konstan</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan kombinasi kendali tegangan jangkar dan pelemahan fluks untuk menjaga tegangan tarik bahan tetap konstan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan transisi antara rentang torsi konstan dan daya konstan seiring bertambahnya diameter gulungan.</p>
  <h4>Poin bahasan</h4><p>Hubungan diameter gulungan D dengan kecepatan sudut ω dan torsi T pada kecepatan linier konstan v [S1]; pemanfaatan pelemahan fluks agar diameter besar memperoleh torsi besar pada kecepatan rendah [S4]; pembatasan rasio gulungan D_max/D_min oleh rasio field weakening [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>v = kecepatan linier lembaran (m/s); F = gaya tarik (N); D_min, D_max = diameter inti dan gulungan penuh (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>P = F × v (konstan); ω = 2 v / D; T = F × (D / 2).</p>
  <h4>Contoh &amp; latihan</h4><p>Penggulung lembaran baja menarik material dengan gaya konstan F = 1.500 N pada kecepatan v = 4 m/s (daya konstan P = 6,0 kW). Saat diameter inti D_min = 0,25 m, kecepatan gulung adalah 32 rad/s (306 rpm) dan torsi 187,5 N·m. Saat gulungan penuh D_max = 0,75 m (rasio 3:1), kecepatan turun menjadi 102 rpm dan torsi naik menjadi 562,5 N·m. Rasio ini cocok dengan pelemahan fluks 1:3! Latihan: hitung kecepatan dan torsi saat diameter gulungan 0,50 m.</p>
  <h4>Batas Cakupan</h4><p>Akselerasi inersia gulungan yang berubah selama proses diabaikan dalam perhitungan tunak ini.</p>
  <h4>Keterkaitan</h4><p>Menerapkan konsep daerah daya konstan Bab 8 dan Bab 9.C pada industri manufaktur.</p>
  <h4>Kesalahan umum</h4><p>Mendesain penggulung hanya berdasarkan diameter minimum sehingga torsi motor tidak kuat saat gulungan penuh.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi transisi teknologi menuju penggerak elektrik modern dan Buku 04</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan peran motor DC klasik di era inverter modern sekaligus mengarahkan pembaca ke perawatan fisik komutator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai kapan motor DC masih dipertahankan (retrofit/aplikasi khusus) serta merangkum ruang lingkup Buku 04.</p>
  <h4>Poin bahasan</h4><p>Keunggulan historis dan alasan motor DC tetap bertahan di industri tertentu (traksi lama, rolling mill, aplikasi baterai 12–48 V, biaya retrofit rendah) [S4]; pengenalan singkat batas menuju VFD AC (dibahas di rumpun Penggerak Elektrik) [S1]; transisi langsung ke pemeliharaan komutator dan sikat di Buku 04 [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>OPEX = biaya operasional & pemeliharaan; CAPEX = biaya modal investasi; TCO = total cost of ownership.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi retrofit membandingkan biaya energi + penggantian sikat berkala motor DC terhadap investasi penggantian ke sistem motor AC + VFD.</p>
  <h4>Contoh &amp; latihan</h4><p>Pabrik memiliki motor DC 55 kW yang masih sehat dengan panel lama; biaya perawatan sikat dan pembersihan komutator Rp6 juta/tahun. Penggantian penuh ke sistem AC+VFD beserta modifikasi mekanis memerlukan Rp220 juta. Apabila tidak ada masalah suku cadang atau efisiensi ekstrem, mempertahankan motor DC dengan perawatan preventif tetap ekonomis dalam jangka pendek. Latihan: rangkum 3 keuntungan utama mempertahankan motor DC di sistem bertenaga baterai 24–48 VDC.</p>
  <h4>Batas Cakupan</h4><p>TIDAK membahas algoritma VFD, SVM, atau kendali vektor motor AC.</p>
  <h4>Keterkaitan</h4><p>Menutup seluruh rangkaian Buku 03 dan menjadi jembatan menuju Buku 04 (Komutator dan Permukaan Kontak).</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua motor DC di industri sudah usang dan wajib segera dibuang tanpa analisis keekonomian retrofit.</p>
  </details>
</details>

