<h1>Penguat Daya: Kelas A, B, dan D</h1>

<h2>Daftar Bab Buku 11</h2>

<p><strong>Identitas Buku:</strong> Bidang 04 — Kelistrikan | Cabang 01 — Elektronika, Semikonduktor, dan Mikroelektronika | Rumpun — Elektronika Analog dan Penguat | Berkas: <code>Blueprint Buku 11.md</code></p>

<p><strong>Batas Cakupan:</strong> Topologi penguat daya linear Kelas A (berbeban resistif, sumber arus konstan, dan kopling transformator), Kelas B (push-pull komplementer), Kelas AB (kompromi linearitas dan efisiensi, bias V<sub>BE</sub>, driver EF2/Sziklai, umpan balik, BTL), penguat switching Kelas D (PWM, modulasi AD/BD, half-bridge/full-bridge, gate driver, filter LC, arsitektur filterless), manajemen termal semikonduktor dan perancangan heat sink (JEDEC JESD51-1/JESD51-14), catu daya/PSRR, proteksi, tata letak PCB, serta karakterisasi uji. Buku ini <strong>TIDAK</strong> membahas penguat sinyal kecil Common-Emitter/Darlington (dibahas pada <em>Blueprint Buku 10.md</em>), teori dasar Op-Amp ideal/real (dibahas pada <em>Blueprint Buku 09.md</em>), maupun penguat Kelas G dan Kelas H (dibahas pada rumpun Elektronika Daya).</p>

<p><strong>Sasaran Pembaca &amp; Prasyarat:</strong> Mahasiswa teknik elektro tingkat lanjut, perancang perangkat audio dan instrumentasi daya, serta praktisi elektronika yang telah memahami analisis rangkaian AC/DC, hukum Kirchhoff, model dasar transistor BJT dan MOSFET, serta konsep penguatan sinyal kecil.</p>


<details>
<summary><h2>Bab 1: Peta Topologi Penguat Daya dan Batas Fisik Operasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan peran penguat daya dalam rantai pemrosesan sinyal, menetapkan metrik kinerja utama (efisiensi, THD+N, IMD, SNR), membedakan beban resistif murni dari beban akustik kompleks, serta membatasi posisi Kelas A, B, AB, dan D terhadap rumpun Elektronika Daya.</p>
  <details>
  <summary><h3>A. Sudut Konduksi dan Klasifikasi Kelas Penguat Daya</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan kelas operasi A, B, AB, dan D berdasarkan sudut konduksi perangkat aktif selama satu siklus penuh gelombang sinusoidal 360°.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi sudut konduksi θc; spektrum linear (360°, 180°–360°, 180°) versus pensaklaran biner (Kelas D); konsekuensi mendasar terhadap disipasi statis dan efisiensi puncak; posisi penguat audio dibandingkan penguat RF Kelas C/E.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>θc = sudut konduksi listrik (° atau rad); η = efisiensi konversi daya (P<sub>L</sub>/P<sub>S</sub> × 100%); P<sub>L</sub> = daya rata-rata pada beban (W); P<sub>S</sub> = daya DC total dari catu daya (W).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk gelombang sinus ideal: Kelas A beroperasi pada θc = 360°; Kelas B pada θc = 180°; Kelas AB pada 180° &lt; θc &lt; 360°; Kelas D mengoperasikan saklar penuh (saturasi/cut-off) dengan modulasi lebar pulsa. Prosedur klasifikasi: (1) identifikasi arus diam I<sub>Q</sub> relatif terhadap arus puncak I<sub>pk</sub>, (2) periksa bentuk gelombang arus kolektor/drain, (3) petakan apakah transistor berada di daerah aktif linear atau saklar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah tahap output catu daya tunggal memiliki I<sub>Q</sub> = 1,2 A sementara beban 8 Ω membutuhkan I<sub>pk</sub> = 1,0 A sehingga arus transistor tidak pernah mencapai nol (θc = 360°, Kelas A). Latihan: Klasifikasikan penguat dengan I<sub>Q</sub> = 25 mA dan I<sub>pk</sub> = 2,5 A pada beban 4 Ω lalu jelaskan kisaran θc-nya.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya memetakan klasifikasi penguat daya pita audio dan frekuensi rendah; tidak menurunkan efisiensi detail per topologi dan tidak membahas Kelas G/H atau Kelas C/E.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi bagi seluruh buku, merujuk konsep transistor dasar di Buku 10 tanpa mengulang analisis bias sinyal kecil, lalu membuka Bab 2 mengenai batas perangkat daya. Sumber: Sedra et al. (2020), Bab 12; Self (2013), Bab 1–2; Rashid (2011), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan Kelas AB dengan Kelas B hanya karena keduanya memakai pasangan push-pull, padahal arus bias diam menentukan keberadaan daerah konduksi bersama.</p>
  </details>
  <details>
  <summary><h3>B. Neraca Daya Beban, Disipasi Internal, dan Efisiensi Konversi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung hubungan kekekalan daya antara suplai DC, daya efektif pada beban, dan panas yang wajib dibuang perangkat semikonduktor.</p>
  <h4>Poin bahasan</h4>
  <p>Hukum kekekalan energi pada tahap output; perbedaan efisiensi puncak teoretis dengan efisiensi rata-rata pada sinyal musik; konsep headroom tegangan dan drop saturasi V<sub>CE(sat)</sub>; dampak arus diam terhadap beban catu daya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>P<sub>S</sub> = daya suplai DC (W); P<sub>L</sub> = daya beban RMS (W); P<sub>D</sub> = disipasi daya total perangkat aktif (W); V<sub>rms</sub> = tegangan efektif pada beban (V); R<sub>L</sub> = impedansi beban resistif (Ω).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>P<sub>S</sub> = P<sub>L</sub> + P<sub>D</sub>; η = P<sub>L</sub> / P<sub>S</sub>; P<sub>L</sub> = V<sub>rms</sub><sup>2</sup> / R<sub>L</sub> = V<sub>pk</sub><sup>2</sup> / (2R<sub>L</sub>) untuk sinus murni. Prosedur neraca daya: (1) ukur arus dan tegangan suplai rata-rata, (2) hitung daya beban RMS, (3) kurangi untuk memperoleh panas internal P<sub>D</sub> sebagai input desain termal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Penguat linear memasok 40 W ke beban 8 Ω dari suplai ±30 V dengan efisiensi 58% sehingga P<sub>S</sub> = 69,0 W dan P<sub>D</sub> = 29,0 W yang harus didisipasikan ke heat sink. Latihan: Tentukan P<sub>S</sub> dan η jika penguat Kelas D menghasilkan 100 W dengan P<sub>D</sub> total 9 W.</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada neraca daya keadaan tunak (steady-state) gelombang sinus pada beban resistif murni; pemodelan transien termal ditunda hingga Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan konsep sudut konduksi subbab A dan menyediakan parameter P<sub>D</sub> yang dipakai langsung pada Bab 3, 5, 6, 10, dan 14. Sumber: Sedra et al. (2020), Bab 12; Self (2013), Bab 1–2; Rashid (2011), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan tegangan puncak V<sub>pk</sub> langsung dalam rumus P<sub>L</sub> = V<sup>2</sup>/R<sub>L</sub> tanpa membaginya dengan akar dua, sehingga daya terbaca dua kali lipat dari nilai sebenarnya.</p>
  </details>
  <details>
  <summary><h3>C. Metrik Fidelitas: THD+N, IMD, SNR, dan Rentang Dinamis</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan metrik linearitas harmonisa, intermodulasi, dan lantai derau pada spesifikasi penguat daya komersial (mengacu Douglas Self, 2013).</p>
  <h4>Poin bahasan</h4>
  <p>Spektrum harmonisa orde ganjil versus genap; definisi THD versus THD+N; distorsi intermodulasi SMPTE (60 Hz + 7 kHz) dan CCIF (19 kHz + 20 kHz); pengaruh bandwidth pengukuran terhadap angka THD+N; rasio sinyal terhadap derau (SNR).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>THD+N (%) = √(V<sub>h2</sub><sup>2</sup> + V<sub>h3</sub><sup>2</sup> + … + V<sub>noise</sub><sup>2</sup>) / V<sub>fund</sub> × 100%; SNR (dB) = 20 log<sub>10</sub>(V<sub>max</sub>/V<sub>noise</sub>); f<sub>0</sub> = frekuensi uji fundamental (Hz).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah evaluasi spesifikasi: (1) tetapkan bandwidth filter pengukuran (misal 20 Hz–20 kHz AES17 atau 80 kHz untuk melihat switching residual), (2) baca kurva THD+N terhadap daya pada 1 kHz dan 20 kHz, (3) bandingkan dengan kurva IMD untuk mendeteksi keterbatasan slew rate atau crossover.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah penguat menunjukkan V<sub>fund</sub> = 20 V<sub>rms</sub> dan residu harmonisa+derau 2 mV<sub>rms</sub> pada 1 kHz sehingga THD+N = 0,01% (−80 dB). Latihan: Hitung SNR apabila lantai derau tanpa bobot pada output 50 W/8 Ω (20 V<sub>rms</sub>) adalah 100 µV<sub>rms</sub>.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada definisi dan interpretasi metrik; prosedur instrumen uji laboratorium dibahas rinci di Bab 19.</p>
  <h4>Keterkaitan</h4>
  <p>Mengacu pada Self (2013) Bab 1–2 untuk taksonomi distorsi, dan menjadi tolok ukur penilaian linearitas bagi Bab 3–13.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan angka THD+N antara dua datasheet berbeda tanpa menyamakan daya uji, beban (4 Ω vs 8 Ω), bobot filter (A-weighted vs unweighted), dan bandwidth.</p>
  </details>
  <details>
  <summary><h3>D. Karakteristik Beban Resistif Murni versus Speaker Kompleks</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan dampak pergeseran fase arus-tegangan pada beban pengeras suara elektrodinamik terhadap disipasi transistor daya.</p>
  <h4>Poin bahasan</h4>
  <p>Model listrik setara kumparan suara (R<sub>e</sub>, L<sub>e</sub>) dan resonansi mekanis (f<sub>s</sub>); kurva impedansi minimum dan sudut fase ±45°; pergeseran titik disipasi puncak di luar garis beban resistif; beban kapasitif dari kabel panjang atau tweeter elektrostatik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Z<sub>L</sub>(jω) = |Z<sub>L</sub>|∠φ; faktor daya beban cos(φ); disipasi sesaat p<sub>D</sub>(t) = v<sub>CE</sub>(t)·i<sub>C</sub>(t); Z<sub>min</sub> = impedansi minimum speaker (Ω).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Analisis beban reaktif: (1) evaluasi impedansi minimum speaker (speaker nominal 8 Ω kerap turun hingga 5,5 Ω atau 6 Ω), (2) hitung sudut fase terburuk φ pada pita 40 Hz–200 Hz, (3) plot lintasan elips arus-tegangan terhadap batas Safe Operating Area (SOA) transistor.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Beban 8 Ω dengan sudut fase −45° meningkatkan disipasi puncak transistor hingga sekitar dua hingga tiga kali lipat dibandingkan beban resistif murni pada tegangan keluaran yang sama (Self, 2013). Latihan: Hitung reaktansi induktif X<sub>L</sub> pada 20 kHz jika L<sub>e</sub> = 0,5 mH dan R<sub>e</sub> = 6,2 Ω.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain kotak akustik atau crossover pasif speaker; fokus murni pada impedansi yang dilihat oleh terminal keluaran penguat.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat bagi analisis SOA (Bab 2), jaringan Zobel (Bab 8), dan filter LC Kelas D (Bab 12).</p>
  <h4>Kesalahan umum</h4>
  <p>Merancang kapasitas heat sink dan proteksi arus hanya berdasarkan dummy load resistif 8 Ω tanpa memperhitungkan sudut fase reaktif beban nyata.</p>
  </details>
  <details>
  <summary><h3>E. Peta Batas Buku: Kelas A, B, AB, D versus Kelas G dan H</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan alasan pemilihan arsitektur Kelas A, B, AB, atau D untuk aplikasi tertentu serta memisahkan secara tegas wilayah Kelas G/H.</p>
  <h4>Poin bahasan</h4>
  <p>Posisi historis dan aplikasi modern tiap kelas; keunggulan dan kelemahan komparatif linearitas, efisiensi, ukuran, dan EMI; batas jelas terhadap penguat rail-switching (Kelas G) dan rail-tracking (Kelas H).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>K<sub>D</sub> = faktor reduksi ukuran termal; η<sub>nom</sub> = efisiensi nominal pada 1/3 daya penuh; f<sub>sw</sub> = frekuensi pensaklaran Kelas D (kHz).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur seleksi awal: (1) tetapkan target daya dan jenis suplai (baterai vs jala-jala AC), (2) evaluasi ruang pendingin yang diizinkan, (3) jika ruang sangat ketat atau sumber berupa baterai portabel pilih Kelas D; jika sensitivitas EMI ekstrem dan daya rendah-menengah pilih Kelas A/AB.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Amplifier portabel bertenaga sel Li-ion 3,7 V untuk speaker 4 Ω diarahkan ke Kelas D karena efisiensi tinggi memperpanjang waktu pakai baterai secara signifikan (TI SNAA034A). Latihan: Buat matriks keputusan awal untuk audio studio 50 W dan subwoofer mobil 300 W.</p>
  <h4>Batas Cakupan</h4>
  <p>Secara tegas mengecualikan pembahasan Kelas G, Kelas H, dan topologi konverter daya DC-DC terintegrasi yang dikaji di rumpun Elektronika Daya.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan peta awal buku dengan matriks keputusan akhir pada Bab 20. Sumber: Sedra et al. (2020), Bab 12; Self (2013), Bab 1–2; Rashid (2011), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengklaim Kelas D selalu lebih buruk dalam kualitas suara dibandingkan Kelas AB tanpa menimbang desain umpan balik global (PFFB) dan kualitas filter LC.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Karakteristik Perangkat Daya: BJT, Power MOSFET, dan SOA</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan fisika praktis perangkat semikonduktor daya yang dipakai pada tahap output penguat, meliputi BJT bipolar, Power MOSFET, batas Safe Operating Area (SOA), kapasitansi parasitik, perilaku suhu, serta pencocokan pasangan komplementer.</p>
  <details>
  <summary><h3>A. BJT Daya Komplementer, Penurunan Beta, dan Second Breakdown</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis perilaku arus tinggi BJT pasangan NPN/PNP (seperti 2SC5200/2SA1943 atau MJL21193/MJL21194) termasuk efek beta droop dan risiko second breakdown.</p>
  <h4>Poin bahasan</h4>
  <p>Struktur BJT daya diskret; fenomena penurunan h<sub>FE</sub> pada arus kolektor besar (Kirk effect); koefisien suhu negatif V<sub>BE</sub> (−2 mV/°C) dan risiko pelarian termal (thermal runaway); batas second breakdown akibat pemusatan arus panas lokal.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>h<sub>FE</sub> = I<sub>C</sub> / I<sub>B</sub>; V<sub>CE(sat)</sub> = tegangan jenuh kolektor-emitor (V); I<sub>S/b</sub> = batas arus second breakdown; dV<sub>BE</sub>/dT ≈ −2 mV/°C.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pemeriksaan datasheet BJT daya: (1) plot kurva h<sub>FE</sub> terhadap I<sub>C</sub> hingga arus puncak beban, (2) verifikasi rasio penurunan beta antara 0,1 A dan 5 A, (3) pastikan titik kerja pada beban reaktif berada jauh di bawah garis batas second breakdown pada kurva SOA DC.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pasangan BJT daya dengan h<sub>FE</sub> = 120 pada 0,5 A dapat turun menjadi h<sub>FE</sub> = 50 pada 5 A, memaksa tahap driver memasok arus basis 100 mA. Latihan: Tentukan arus basis puncak yang diperlukan untuk I<sub>C</sub> = 6 A jika h<sub>FE(min)</sub> = 40.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas model fisika kuantum sambungan p-n atau fabrikasi wafer semikonduktor.</p>
  <h4>Keterkaitan</h4>
  <p>Menyediakan parameter dasar bagi tahap driver EF2/Sziklai (Bab 7) dan perhitungan kompensasi termal Kelas AB (Bab 6). Sumber: Cordell (2019); Sedra et al. (2020), Bab 12; Infineon (2013), AN-1138.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai h<sub>FE</sub> sinyal kecil pada 10 mA untuk menghitung arus penggerak tahap output pada arus beban 4 A.</p>
  </details>
  <details>
  <summary><h3>B. Power MOSFET Lateral vs Vertikal (LDMOS dan Trench/DMOS)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan arsitektur Power MOSFET lateral khusus audio dengan Power MOSFET vertikal (DMOS/Trench) yang umum pada Kelas D dan penguat daya tinggi.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan arah aliran arus fisik; transkonduktansi g<sub>m</sub> dan karakteristik linearitas MOSFET; titik nol koefisien suhu (ZTC) pada MOSFET lateral versus vertikal; perbandingan kerugian pensaklaran dan R<sub>DS(on)</sub>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>g<sub>m</sub> = ∂I<sub>D</sub>/∂V<sub>GS</sub> (S); R<sub>DS(on)</sub> = resistansi drain-source aktif (mΩ); V<sub>GS(th)</sub> = tegangan ambang gate-source (V); ZTC = Zero Temperature Coefficient point.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pemilihan MOSFET: (1) untuk penguat linear Kelas AB tanpa kompensasi suhu kompleks, evaluasi titik ZTC dan V<sub>GS(th)</sub> lateral; (2) untuk Kelas D, prioritaskan figure of merit FOM = R<sub>DS(on)</sub> × Q<sub>g</sub> yang minimum serta tegangan tembus V<sub>DSS</sub> ≥ 1,25 × V<sub>bus</sub>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: MOSFET audio digital dengan R<sub>DS(on)</sub> = 35 mΩ dan Q<sub>g</sub> = 28 nC memiliki FOM = 980 mΩ·nC, jauh lebih efisien untuk switching 400 kHz dibanding MOSFET linear dengan R<sub>DS(on)</sub> = 250 mΩ. Latihan: Hitung FOM dua kandidat MOSFET dari lembar data dan pilih yang paling cocok untuk 500 kHz.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain layout sel silikon atau perangkat GaN/SiC secara mendalam (hanya disinggung pada tren masa depan Bab 20).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat untuk analisis gate driver dan kerugian switching pada Bab 10–11. Sumber: Cordell (2019); Sedra et al. (2020), Bab 12; Infineon (2013), AN-1138.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan seluruh Power MOSFET memiliki koefisien suhu negatif terhadap arus drain di seluruh daerah operasi, padahal MOSFET vertikal justru dapat mengalami thermal runaway pada arus bias rendah di bawah titik ZTC.</p>
  </details>
  <details>
  <summary><h3>C. Kurva Safe Operating Area (SOA), Pulsa, dan Derating Suhu</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membaca dan menerapkan batas Safe Operating Area pada bidang log-log I<sub>C</sub>–V<sub>CE</sub> (atau I<sub>D</sub>–V<sub>DS</sub>) termasuk koreksi suhu casing T<sub>C</sub>.</p>
  <h4>Poin bahasan</h4>
  <p>Empat batas kurva SOA: batas arus maksimum I<sub>max</sub>, batas daya termal P<sub>max</sub>, batas second breakdown, dan batas tegangan tembus BV<sub>CEO</sub>/V<sub>DSS</sub>; perbedaan SOA DC vs pulsa 1 ms/10 ms; faktor derating termal linear di atas T<sub>C</sub> = 25°C.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>P<sub>D(derated)</sub> = P<sub>D(25°C)</sub> × (T<sub>J(max)</sub> − T<sub>C</sub>) / (T<sub>J(max)</sub> − 25°C); V<sub>CE</sub> = tegangan kolektor-emitor (V).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah verifikasi SOA: (1) tentukan suhu casing terburuk T<sub>C</sub> (misal 75°C), (2) hitung faktor derating daya termal, (3) gambar garis beban resistif dan elips beban reaktif pada grafik SOA, (4) pastikan seluruh lintasan kerja berada di dalam area aman dengan margin minimal 20%.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Transistor 150 W pada T<sub>C</sub> = 25°C dengan T<sub>J(max)</sub> = 150°C akan turun kapasitasnya menjadi P<sub>D(derated)</sub> = 150 × (150−75)/(150−25) = 90 W pada T<sub>C</sub> = 75°C. Latihan: Tentukan berapa transistor paralel yang dibutuhkan jika lintasan hubung singkat menuntut 180 W pada T<sub>C</sub> = 70°C.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada spesifikasi datasheet pabrikan; perhitungan resistansi termal detail diuraikan di Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan karakteristik beban reaktif Bab 1D dan menjadi dasar sirkuit pembatas arus foldback di Bab 17. Sumber: Cordell (2019); Sedra et al. (2020), Bab 12; Infineon (2013), AN-1138.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan rating daya maksimum pada T<sub>C</sub> = 25°C tanpa melakukan derating, padahal suhu heat sink di sistem nyata umumnya berada di rentang 55°C–85°C.</p>
  </details>
  <details>
  <summary><h3>D. Kapasitansi Parasitik (Ciss, Coss, Crss) dan Muatan Gerbang Qg</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung pengaruh kapasitansi parasitik dan total muatan gerbang (Q<sub>g</sub>) terhadap kebutuhan arus driver dan kecepatan pensaklaran.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi C<sub>iss</sub> = C<sub>gs</sub> + C<sub>gd</sub>, C<sub>oss</sub> = C<sub>ds</sub> + C<sub>gd</sub>, dan C<sub>rss</sub> = C<sub>gd</sub> (kapasitansi Miller); kurva non-linearitas kapasitansi terhadap V<sub>DS</sub>; hubungan Q<sub>g</sub>, Q<sub>gs</sub>, Q<sub>gd</sub> dengan plateau Miller; implikasi pada IC driver Kelas D (mengacu Infineon AN-1138).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Q<sub>g</sub> = total muatan gerbang (nC); I<sub>drv</sub> = Q<sub>g</sub> · f<sub>sw</sub> (arus rata-rata driver); P<sub>drv</sub> = V<sub>CC</sub> · Q<sub>g</sub> · f<sub>sw</sub> (W); C<sub>rss</sub> = kapasitansi umpan balik terbalik (pF).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur estimasi beban driver: (1) baca Q<sub>g</sub> pada V<sub>GS</sub> operasi (misal 10 V atau 12 V), (2) kalikan dengan frekuensi switching f<sub>sw</sub> untuk mendapat arus suplai driver, (3) batasi Q<sub>g</sub> &lt; 40 nC bila menggunakan driver diskret atau IC seperti IRS2092(S) pada frekuensi tinggi (AN-1138).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada f<sub>sw</sub> = 400 kHz, dua MOSFET dengan Q<sub>g</sub> = 35 nC masing-masing menarik daya driver total P<sub>drv</sub> = 12 V × (2 × 35 nC) × 400 kHz = 0,336 W pada IC gate driver. Latihan: Hitung arus pengisian puncak jika waktu naik tegangan t<sub>r</sub> diinginkan 25 ns pada V<sub>GS</sub> = 10 V.</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada parameter level komponen; detail perhitungan resistor gerbang R<sub>G</sub> dibahas pada Bab 11.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan struktur fisik MOSFET subbab B dengan perancangan gate driver Kelas D di Bab 11. Sumber: Cordell (2019); Sedra et al. (2020), Bab 12; Infineon (2013), AN-1138.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan C<sub>iss</sub> dengan ΔV<sub>GS</sub> secara linear untuk menggantikan Q<sub>g</sub>, sehingga mengabaikan muatan ekstra plateau Miller (Q<sub>gd</sub>) yang justru mendominasi waktu transisi.</p>
  </details>
  <details>
  <summary><h3>E. Dependensi Suhu terhadap Resistansi RDS(on) pada MOSFET Daya</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengkalkulasi kenaikan kerugian konduksi akibat koefisien suhu positif R<sub>DS(on)</sub> saat suhu sambungan naik dari 25°C ke 100°C–125°C.</p>
  <h4>Poin bahasan</h4>
  <p>Mekanisme berkurangnya mobilitas pembawa muatan pada silikon saat suhu naik; faktor pengali k<sub>T</sub> = R<sub>DS(on)(TJ)</sub>/R<sub>DS(on)(25°C)</sub> (umumnya 1,4× hingga 2,0× pada 125°C); keuntungan pembagian arus otomatis pada MOSFET paralel.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>R<sub>DS(on)</sub>(T<sub>J</sub>) = R<sub>DS(on)</sub>(25°C) · [1 + α(T<sub>J</sub> − 25°C)] atau kurva normalisasi datasheet; P<sub>cond</sub> = I<sub>D,rms</sub><sup>2</sup> · R<sub>DS(on)</sub>(T<sub>J</sub>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur iterasi termal konduksi: (1) mulai dari T<sub>J</sub> taksiran awal, (2) baca faktor normalisasi R<sub>DS(on)</sub> dari datasheet, (3) hitung P<sub>cond</sub> baru, (4) perbarui taksiran T<sub>J</sub> menggunakan R<sub>θJA</sub>/R<sub>θJC</sub> hingga konvergen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: MOSFET dengan R<sub>DS(on)</sub>(25°C) = 20 mΩ yang memiliki faktor normalisasi 1,6 pada T<sub>J</sub> = 100°C akan menunjukkan R<sub>DS(on)</sub> efektif 32 mΩ, meningkatkan kerugian konduksi 60% pada arus 5 A<sub>rms</sub> dari 0,5 W menjadi 0,8 W. Latihan: Tentukan kerugian konduksi aktual jika faktor pengali 1,85 pada arus 8 A<sub>rms</sub>.</p>
  <h4>Batas Cakupan</h4>
  <p>Khusus untuk rugi konduksi kanal MOSFET; rugi dioda tubuh dibahas terpisah pada Bab 11.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi karakterisasi perangkat MOSFET dan menjadi input model iterasi termal di Bab 14. Sumber: Cordell (2019); Sedra et al. (2020), Bab 12; Infineon (2013), AN-1138.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan spesifikasi R<sub>DS(on)</sub> pada 25°C dalam perhitungan rugi daya penuh penguat Kelas D sehingga desain pendingin selalu kurang kapasitas.</p>
  </details>
  <details>
  <summary><h3>F. Pencocokan Pasangan Transistor dan Strategi Paralelisasi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan kriteria pencocokan parameter (beta matching, V<sub>BE</sub>/V<sub>GS(th)</sub> matching) guna mencegah ketidakseimbangan arus dan distorsi harmonisa genap.</p>
  <h4>Poin bahasan</h4>
  <p>Ketidaksimetrisan intrinsik pasangan NPN/PNP dan N-CH/P-CH; toleransi pabrik pada h<sub>FE</sub> dan V<sub>GS(th)</sub>; peran resistor penyeimbang emitor/source (R<sub>E</sub>/R<sub>S</sub>) saat memparalelkan perangkat; kriteria batas pencocokan praktis untuk audio fidelitas tinggi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>ΔV<sub>BE</sub> = |V<sub>BE1</sub> − V<sub>BE2</sub>| (mV); ΔI<sub>C</sub>/I<sub>C</sub> = perbandingan ketidakseimbangan arus antar-perangkat paralel; R<sub>E</sub> = resistor ballast emitor (Ω).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pencocokan praktis: (1) ukur V<sub>BE</sub> dan h<sub>FE</sub> pada arus uji mendekati operasi nyata (bukan tester komponen 5 mA), (2) kelompokkan perangkat dalam selisih Δh<sub>FE</sub> ≤ 10% dan ΔV<sub>BE</sub> ≤ 5 mV untuk pasangan paralel, (3) pasang resistor ballast 0,1 Ω–0,33 Ω untuk BJT.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dua BJT paralel dengan ΔV<sub>BE</sub> = 20 mV tanpa resistor emitor mengalami ketidakseimbangan arus ekstrem, sedangkan penambahan R<sub>E</sub> = 0,22 Ω menekan selisih arus pada 2 A menjadi di bawah 5%. Latihan: Hitung selisih arus antara dua BJT paralel jika ΔV<sub>BE</sub> = 15 mV dan R<sub>E</sub> = 0,1 Ω.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada perangkat tahap output daya; pencocokan pasangan diferensial input dibahas dalam buku rangkaian analog sinyal kecil.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani pilihan komponen Bab 2 ke arsitektur output paralel di Bab 7 dan Kelas AB Bab 6. Sumber: Cordell (2019); Sedra et al. (2020), Bab 12; Infineon (2013), AN-1138.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan transistor hasil pencocokan di suhu ruang tetapi menempatkannya berjauhan di atas heat sink sehingga perbedaan suhu menghancurkan kesetimbangan arus.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Penguat Daya Kelas A Berbeban Resistif dan Bias Arus Konstan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan secara matematis perilaku penguat Kelas A berbeban resistif dan berbeban sumber arus konstan, membuktikan batas efisiensi teoretis 25% serta 50%, sekaligus menganalisis disipasi statis dan distorsi harmonisa orde dua.</p>
  <details>
  <summary><h3>A. Garis Beban DC, Garis Beban AC, dan Penetapan Titik Q</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengonstruksi garis beban DC dan AC secara analitis maupun grafis untuk memaksimalkan ayunan tegangan simetris tanpa pemotongan (clipping).</p>
  <h4>Poin bahasan</h4>
  <p>Persamaan garis beban DC pada penguat emitter-follower dan common-emitter daya; hubungan resistansi beban AC (R<sub>ac</sub>) dengan beban DC (R<sub>dc</sub>); posisi titik Q optimum di tengah segmen garis beban AC; batas V<sub>CE(sat)</sub> dan tegangan suplai.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>I<sub>CQ</sub> = arus bias kolektor titik diam (A); V<sub>CEQ</sub> = tegangan kolektor-emitor titik diam (V); R<sub>ac</sub> = beban paralel efektif AC (Ω); V<sub>m(max)</sub> = ayunan tegangan puncak maksimum tanpa clipping (V).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur penentuan titik Q: (1) tulis persamaan KVL DC V<sub>CC</sub> = I<sub>CQ</sub>R<sub>dc</sub> + V<sub>CEQ</sub>, (2) tentukan kemiringan garis beban AC −1/R<sub>ac</sub>, (3) untuk ayunan simetris maksimum tetapkan I<sub>CQ</sub> = V<sub>CC</sub> / (R<sub>dc</sub> + R<sub>ac</sub>) dengan mengabaikan V<sub>CE(sat)</sub>, lalu koreksi V<sub>CE(sat)</sub> untuk desain riil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada penguat Kelas A dengan V<sub>CC</sub> = 24 V dan beban kopling kapasitif R<sub>L</sub> = R<sub>C</sub> = 8 Ω (R<sub>ac</sub> = 4 Ω), titik Q simetris jatuh di I<sub>CQ</sub> = 24/(8+4) = 2 A dan V<sub>CEQ</sub> = 8 V. Latihan: Hitung V<sub>m(max)</sub> jika V<sub>CE(sat)</sub> = 1,2 V.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis dibatasi pada model transistor ideal dan koreksi V<sub>CE(sat)</sub> sederhana tanpa efek Early atau distorsi frekuensi tinggi.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar penurunan efisiensi pada subbab B dan perbandingan dengan kopling transformator di Bab 4. Sumber: Sedra et al. (2020), Bab 12; Rashid (2011), Bab 11.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Meletakkan titik Q di tengah garis beban DC (V<sub>CC</sub>/2) padahal R<sub>ac</sub> berbeda dari R<sub>dc</sub> akibat kopling kapasitif ke beban luar, sehingga sinyal mengalami clipping asimetris lebih awal.</p>
  </details>
  <details>
  <summary><h3>B. Derivasi Batas Efisiensi Teoretis 25% pada Beban Resistif</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan batas atas efisiensi konversi daya sebesar 25% pada penguat Kelas A berbeban resistif terhubung langsung (atau kopling kapasitif ke R<sub>C</sub> = R<sub>L</sub>).</p>
  <h4>Poin bahasan</h4>
  <p>Asumsi penyederhanaan V<sub>CE(sat)</sub> = 0 dan I<sub>CBO</sub> = 0; ekspresi daya suplai DC konstan P<sub>S</sub> = V<sub>CC</sub>·I<sub>CQ</sub>; ekspresi daya beban AC P<sub>L</sub> = I<sub>m</sub><sup>2</sup>R<sub>L</sub>/2; penyederhanaan rasio η = P<sub>L</sub>/P<sub>S</sub> terhadap indeks modulasi tegangan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>η<sub>max</sub> = 25% (untuk beban resistif tunggal tanpa sumber arus/transformator); k = V<sub>m</sub> / V<sub>CC</sub> ≤ 0,5 = rasio ayunan tegangan terhadap suplai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pembuktian: (1) P<sub>S</sub> = V<sub>CC</sub>·(V<sub>CC</sub>/2R<sub>L</sub>) = V<sub>CC</sub><sup>2</sup>/(2R<sub>L</sub>) bila R<sub>L</sub> di jalur suplai tunggal atau dari suplai simetris ±V<sub>CC</sub> dengan V<sub>m(max)</sub> = V<sub>CC</sub> dan I<sub>Q</sub> = V<sub>CC</sub>/R<sub>L</sub> sehingga P<sub>S</sub> = 2V<sub>CC</sub>·I<sub>Q</sub> = 2V<sub>CC</sub><sup>2</sup>/R<sub>L</sub>; (2) P<sub>L(max)</sub> = V<sub>CC</sub><sup>2</sup>/(2R<sub>L</sub>); (3) η<sub>max</sub> = [V<sub>CC</sub><sup>2</sup>/(2R<sub>L</sub>)] / [2V<sub>CC</sub><sup>2</sup>/R<sub>L</sub>] = 1/4 = 25%.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Penguat Kelas A suplai simetris ±15 V ke beban 8 Ω hanya mampu memberi daya puncak sinusoidal maksimum P<sub>L(max)</sub> = 15<sup>2</sup>/(2×8) = 14,1 W sambil menarik P<sub>S</sub> konstan 56,3 W (η = 25%). Latihan: Hitung efisiensi aktual jika tegangan output hanya 7,5 V<sub>pk</sub>.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada kondisi beban resistif murni dan V<sub>CE(sat)</sub> = 0; pada perangkat nyata efisiensi praktis berada di kisaran 15%–22%.</p>
  <h4>Keterkaitan</h4>
  <p>Mendasari alasan mengapa Kelas A jarang digunakan untuk daya ratusan watt, mengantar ke solusi efisiensi lebih tinggi di Bab 3D dan Bab 4. Sumber: Sedra et al. (2020), Bab 12; Rashid (2011), Bab 11.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap efisiensi 25% tetap berlaku meskipun volume suara dikecilkan; nyatanya daya suplai konstan membuat efisiensi turun kuadratis menuju 0% saat sinyal mengecil.</p>
  </details>
  <details>
  <summary><h3>C. Disipasi Daya Statis Kondisi Diam (Idle) dan Penurunan Panas Saat Bersinyal</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan paradoks termal penguat Kelas A di mana transistor justru paling panas ketika tidak ada sinyal masukan (kondisi diam).</p>
  <h4>Poin bahasan</h4>
  <p>Konversi penuh energi suplai menjadi panas saat P<sub>L</sub> = 0; pergeseran energi dari transistor ke beban saat sinyal sinusoidal diterapkan; perbandingan skenario termal terburuk antara Kelas A dan Kelas AB.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>P<sub>D(idle)</sub> = V<sub>CEQ</sub> · I<sub>CQ</sub> (W); P<sub>D(max-signal)</sub> = P<sub>S</sub> − P<sub>L(max)</sub> (W).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur analisis termal Kelas A: (1) hitung P<sub>D(idle)</sub> ketika v<sub>in</sub> = 0, (2) kurangi P<sub>L</sub> dari P<sub>S</sub> pada sinyal penuh, (3) gunakan nilai P<sub>D(idle)</sub> sebagai dasar utama perancangan kapasitas heat sink karena ia merupakan beban panas terburuk.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada penguat Kelas A ±15 V / 8 Ω (I<sub>Q</sub> = 1,875 A), kondisi diam menghasilkan panas P<sub>D(idle)</sub> = 56,25 W di transistor; saat sinyal penuh 14,06 W dikirim ke speaker, panas transistor justru turun menjadi 42,19 W. Latihan: Tentukan penurunan suhu heat sink bila R<sub>θSA</sub> = 0,8 °C/W saat sinyal penuh dibandingkan diam.</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada penguat Kelas A bias arus konstan murni; tidak mencakup Kelas A adaptif/sliding bias.</p>
  <h4>Keterkaitan</h4>
  <p>Memberikan input desain termal yang langsung kontras dengan perilaku Kelas B/AB pada Bab 5C. Sumber: Sedra et al. (2020), Bab 12; Rashid (2011), Bab 11.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menguji kenaikan suhu heat sink Kelas A dengan menyuntikkan sinyal sinus penuh lalu menganggap suhu tersebut sudah mewakili batas terburuk.</p>
  </details>
  <details>
  <summary><h3>D. Penguat Kelas A Berbeban Sumber Arus Konstan (CCS)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendesain penguat Kelas A dengan beban aktif berupa sumber arus konstan (CCS) untuk meningkatkan efisiensi teoretis menjadi 50% (atau pada konfigurasi push-pull Kelas A).</p>
  <h4>Poin bahasan</h4>
  <p>Kelemahan resistor emitor pasif yang membuang setengah daya pada resistor itu sendiri; penggantian R<sub>E</sub> dengan sumber arus konstan berimpedansi AC sangat tinggi; syarat kopling kapasitif AC ke beban; perbandingan dengan arsitektur Kelas A push-pull komplementer (Nelson Pass / Hood).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Z<sub>CCS</sub> = impedansi keluaran dinamis sumber arus (kΩ); I<sub>CCS</sub> = arus bias konstan (A); C<sub>out</sub> = kapasitor kopling keluaran (µF).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah desain: (1) pilih I<sub>CCS</sub> = V<sub>m(max)</sub> / R<sub>L</sub>, (2) hitung ukuran C<sub>out</sub> = 1 / (2π f<sub>L</sub> R<sub>L</sub>) untuk frekuensi potong bawah f<sub>L</sub>, (3) hitung P<sub>S</sub> = 2·V<sub>CC</sub>·I<sub>CCS</sub> (atau pada single-ended suplai tunggal V<sub>CC</sub> dengan CCS/choke menuju 50% ideal).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Penguat Kelas A kopling kapasitif berbeban CCS dengan V<sub>CC</sub> = 30 V, R<sub>L</sub> = 8 Ω, dan f<sub>L</sub> = 10 Hz memerlukan C<sub>out</sub> ≥ 1 / (2π×10×8) ≈ 1989 µF (gunakan 2200 µF atau 3300 µF low-ESR). Latihan: Bandingkan disipasi panas resistor R<sub>E</sub> pasif vs transistor CCS pada arus 1,5 A.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas prinsip dasar beban aktif CCS untuk efisiensi dan impedansi; tidak membahas topologi lengkap penguat komersial proprietary.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas konsep garis beban Bab 3A menuju efisiensi 50% yang juga dicapai melalui induktor/transformator di Bab 4. Sumber: Sedra et al. (2020), Bab 12; Rashid (2011), Bab 11.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan bahwa kapasitor kopling keluaran C<sub>out</sub> harus menanggung arus riak AC penuh sebesar I<sub>rms</sub> beban dan berisiko panas atau menurunkan faktor redaman pada frekuensi rendah.</p>
  </details>
  <details>
  <summary><h3>E. Distorsi Harmonisa Orde Dua dan Non-Linearitas Eksponensial</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis sumber utama distorsi harmonisa pada penguat Kelas A single-ended melalui ekspansi deret Taylor kurva karakteristik V<sub>BE</sub>–I<sub>C</sub>.</p>
  <h4>Poin bahasan</h4>
  <p>Sifat eksponensial I<sub>C</sub> = I<sub>S</sub> exp(V<sub>BE</sub>/V<sub>T</sub>); kemunculan komponen DC tambahan dan harmonisa kedua (H<sub>2</sub>) yang dominan pada single-ended; kontras dengan pembatalan harmonisa genap pada push-pull; efek degenerasi R<sub>E</sub> terhadap linearisasi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>v<sub>T</sub> ≈ 25,8 mV (suhu ruang 300 K); HD<sub>2</sub> = rasio amplitudo harmonisa ke-2 terhadap fundamental; R<sub>E</sub> = resistor degenerasi emitor (Ω).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ekspresi pendekatannya: ΔI<sub>C</sub>/I<sub>CQ</sub> ≈ (ΔV<sub>BE</sub>/V<sub>T</sub>) + (1/2)(ΔV<sub>BE</sub>/V<sub>T</sub>)<sup>2</sup>; sehingga rasio HD<sub>2</sub> ≈ (1/4)(ΔV<sub>BE</sub>/V<sub>T</sub>) untuk BJT tanpa degenerasi R<sub>E</sub>. Prosedur linearisasi: tambahkan R<sub>E</sub> atau umpan balik negatif global untuk menekan HD<sub>2</sub>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada BJT tanpa degenerasi R<sub>E</sub>, sinyal masukan basis sebesar 10 mV<sub>pk</sub> (ΔV<sub>BE</sub>/V<sub>T</sub> ≈ 0,39) sudah menghasilkan HD<sub>2</sub> sekitar 9,7%! Latihan: Hitung persentase penurunan HD<sub>2</sub> jika faktor umpan balik lokal (1 + g<sub>m</sub>R<sub>E</sub>) = 10.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada non-linearitas orde dua dan tiga pada frekuensi tengah; efek distorsi slew rate frekuensi tinggi dibahas pada Bab 8.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara matematis mengapa arsitektur Kelas A single-ended menghasilkan karakter harmonisa genap yang berbeda dari arsitektur push-pull Bab 5. Sumber: Sedra et al. (2020), Bab 12; Rashid (2011), Bab 11.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap Kelas A otomatis bebas distorsi tanpa memperhatikan amplitudo sinyal relatif terhadap V<sub>T</sub> atau pengaruh degenerasi emitor.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Penguat Daya Kelas A Kopling Transformator dan Single-Ended</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkaji penggunaan transformator output sebagai pencocok impedansi dan pemisah DC pada penguat Kelas A, penurunan batas efisiensi 50%, batasan saturasi magnetik, rugi inti, serta stabilitas termalnya.</p>
  <details>
  <summary><h3>A. Rasio Lilitan dan Refleksi Impedansi Beban</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung rasio lilitan transformator output yang tepat guna mencocokkan impedansi speaker rendah ke titik kerja tegangan-tinggi/arus-rendah transistor.</p>
  <h4>Poin bahasan</h4>
  <p>Hukum induksi Faraday pada inti ferromagnetik ideal; hubungan tegangan dan arus primer-sekunder; penurunan impedansi tercermin R′<sub>L</sub> = a<sup>2</sup>·R<sub>L</sub>; pemisahan galvanik beban AC dari arus bias DC primer.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>a = N<sub>1</sub> / N<sub>2</sub> (rasio lilitan primer terhadap sekunder); R′<sub>L</sub> = impedansi AC tercermin di sisi primer (Ω); V<sub>1</sub>/V<sub>2</sub> = I<sub>2</sub>/I<sub>1</sub> = a.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pencocokan impedansi: (1) tentukan daya keluaran P<sub>L</sub> dan impedansi beban R<sub>L</sub>, (2) hitung R′<sub>L</sub> optimum = (V<sub>CC</sub> − V<sub>CE(sat)</sub>)<sup>2</sup> / (2·P<sub>L</sub>), (3) peroleh rasio lilitan a = √(R′<sub>L</sub> / R<sub>L</sub>).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah penguat single-ended Kelas A dengan V<sub>CC</sub> = 12 V (V<sub>CE(sat)</sub> = 1 V) menargetkan P<sub>L</sub> = 3 W ke beban 8 Ω. Maka R′<sub>L</sub> = 11<sup>2</sup>/(2×3) = 20,17 Ω dan rasio lilitan a = √(20,17/8) ≈ 1,59. Latihan: Tentukan a untuk R<sub>L</sub> = 4 Ω dengan P<sub>L</sub> = 5 W dan V<sub>CC</sub> = 18 V.</p>
  <h4>Batas Cakupan</h4>
  <p>Diasumsikan transformator ideal (kopling k = 1, tanpa resistansi lilitan) untuk penentuan rasio awal; kerugian riil dibahas pada subbab D.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan konsep garis beban AC Bab 3A ke komponen magnetik kopling penuh. Sumber: Rashid (2011), Bab 11; Sedra et al. (2020), Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan rasio impedansi langsung sebagai rasio lilitan (misal 20:8 = 2,5) tanpa mengambil akar kuadratnya.</p>
  </details>
  <details>
  <summary><h3>B. Efisiensi Teoretis Maksimum 50% pada Kopling Transformator</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa eliminasi resistansi beban DC pada kolektor memungkinkan tegangan V<sub>CE</sub> berayun hingga 2·V<sub>CC</sub> dan mendorong efisiensi teoretis menjadi 50%.</p>
  <h4>Poin bahasan</h4>
  <p>Garis beban DC hampir vertikal (R<sub>dc</sub> ≈ 0) sehingga V<sub>CEQ</sub> ≈ V<sub>CC</sub>; gaya gerak listrik induksi balik saat transistor mendekati cut-off; penurunan ekspresi P<sub>L(max)</sub> dan P<sub>S</sub>; perbedaan terhadap efisiensi riil (35%–42%).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>V<sub>CE(max)</sub> = 2·V<sub>CC</sub> (idealnya); P<sub>L(max)</sub> = (V<sub>CC</sub>·I<sub>CQ</sub>)/2; η<sub>max</sub> = 50%.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pembuktian: (1) V<sub>CEQ</sub> = V<sub>CC</sub> karena R<sub>dc</sub> ≈ 0, (2) ayunan tegangan primer maksimum adalah V<sub>m</sub> = V<sub>CC</sub> sehingga P<sub>L(max)</sub> = V<sub>CC</sub>·I<sub>CQ</sub> / 2, (3) daya suplai DC adalah P<sub>S</sub> = V<sub>CC</sub>·I<sub>CQ</sub>, (4) efisiensi η = P<sub>L(max)</sub> / P<sub>S</sub> = 50%.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Penguat Kelas A trafo dengan V<sub>CC</sub> = 24 V dan I<sub>CQ</sub> = 0,5 A menarik daya DC konstan 12 W dan dapat memberikan daya audio teoretis maksimum 6 W sebelum clipping (koreksi V<sub>CE(sat)</sub> = 1 V dan rugi trafo 10% menurunkan daya riil ke sekitar 4,9 W). Latihan: Hitung rating tegangan BV<sub>CEO</sub> minimum yang wajib dimiliki transistor.</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada penguat single-ended Kelas A dengan beban resistif tercermin; penguat push-pull transformator dibahas di Bab 5.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan solusi klasik terhadap batasan efisiensi 25% Bab 3B. Sumber: Rashid (2011), Bab 11; Sedra et al. (2020), Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih transistor dengan rating V<sub>CEO</sub> hanya sedikit di atas V<sub>CC</sub> (misal 30 V untuk suplai 24 V), padahal ayunan induktif primer mencapai minimal 2·V<sub>CC</sub> (48 V) atau lebih tinggi saat transien.</p>
  </details>
  <details>
  <summary><h3>C. Saturasi Inti Magnetik dan Kebutuhan Celah Udara (Air Gap)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan bahaya saturasi fluks magnetik akibat arus bias DC primer dan cara menghitung celah udara minimum pada inti transformator.</p>
  <h4>Poin bahasan</h4>
  <p>Hubungan kuat medan magnet H dan kerapatan fluks B dengan adanya arus DC I<sub>CQ</sub>; penurunan drastis induktansi primer L<sub>p</sub> saat inti memasuki saturasi; peran celah udara (air gap) dalam memperpanjang daerah linear kurva B-H; perhitungan B<sub>max</sub>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>B<sub>max</sub> = (L<sub>p</sub> · I<sub>peak</sub>) / (N<sub>1</sub> · A<sub>e</sub>) (Tesla); l<sub>g</sub> = panjang celah udara (m); µ<sub>0</sub> = 4π×10<sup>−7</sup> H/m.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur evaluasi celah udara: (1) hitung arus puncak total I<sub>peak</sub> = I<sub>CQ</sub> + I<sub>m</sub> = 2·I<sub>CQ</sub>, (2) tentukan induktansi primer minimum L<sub>p</sub> = R′<sub>L</sub> / (2π f<sub>L</sub>) untuk respons frekuensi rendah f<sub>L</sub>, (3) pastikan B<sub>max</sub> tetap di bawah 70% kerapatan fluks saturasi inti B<sub>sat</sub>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk R′<sub>L</sub> = 100 Ω dan f<sub>L</sub> = 40 Hz, induktansi primer minimum yang dibutuhkan adalah L<sub>p</sub> = 100 / (2π×40) ≈ 0,4 H. Latihan: Jelaskan konsekuensi terhadap bass dan arus kolektor apabila transformator single-ended dirakit tanpa celah udara.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup simulasi elemen hingga (FEA) distribusi fluks magnetik di sudut celah udara.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi desain rasio lilitan subbab A dengan kendala fisik material inti. Sumber: Rashid (2011), Bab 11; Sedra et al. (2020), Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan transformator daya jala-jala biasa (tanpa celah udara) sebagai output penguat single-ended, menyebabkan saturasi inti seketika dan hilangnya respons frekuensi rendah.</p>
  </details>
  <details>
  <summary><h3>D. Rugi Tembaga, Histeresis, Arus Eddy, dan Induktansi Bocor</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi dan mengestimasi sumber kerugian daya non-ideal serta keterbatasan bandwidth tinggi pada transformator output.</p>
  <h4>Poin bahasan</h4>
  <p>Rugi resistif tembaga (I<sup>2</sup>R<sub>cu</sub>) primer dan sekunder; rugi histeresis sebanding frekuensi f dan rugi arus eddy sebanding f<sup>2</sup>; peran laminasi silikon tipis (0,23–0,35 mm); induktansi bocor L<sub>lk</sub> dan kapasitansi antar-lilitan yang membentuk kutub resonansi frekuensi tinggi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>P<sub>cu</sub> = I<sub>1,rms</sub><sup>2</sup>·R<sub>p</sub> + I<sub>2,rms</sub><sup>2</sup>·R<sub>s</sub>; f<sub>H</sub> ≈ R′<sub>L</sub> / (2π L<sub>lk</sub>); η<sub>trafo</sub> = P<sub>L</sub> / (P<sub>L</sub> + P<sub>cu</sub> + P<sub>core</sub>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pengendalian non-idealitas: (1) gunakan teknik lilitan selang-seling (interleaved winding) untuk menekan L<sub>lk</sub>, (2) perbesar penampang kawat guna menjaga efisiensi tembaga &gt; 90%, (3) evaluasi f<sub>H</sub> agar jauh melampaui 20 kHz.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika R′<sub>L</sub> = 1 kΩ dan L<sub>lk</sub> = 5 mH, maka frekuensi potong atas akibat induktansi bocor adalah f<sub>H</sub> = 1000 / (2π×0,005) ≈ 31,8 kHz. Latihan: Hitung kerugian tembaga total jika I<sub>CQ</sub> = 0,8 A, R<sub>p</sub> = 2,2 Ω, dan arus beban sekunder 1,5 A<sub>rms</sub> melalui R<sub>s</sub> = 0,4 Ω.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup rugi utama pita audio 20 Hz–20 kHz; tidak membahas fenomena efek kulit (skin effect) pada frekuensi radio.</p>
  <h4>Keterkaitan</h4>
  <p>Memberikan alasan praktis mengenai ukuran, berat, dan biaya yang mendorong industri beralih ke penguat OTL pada Bab 5. Sumber: Rashid (2011), Bab 11; Sedra et al. (2020), Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya meminimalkan L<sub>lk</sub> dengan menambah lilitan selang-seling tanpa memperhatikan peningkatan kapasitansi parasitik yang justru dapat memicu resonansi ultrasonik.</p>
  </details>
  <details>
  <summary><h3>E. Stabilitas Termal dan Proteksi Lonjakan Induktif</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendesain perlindungan terhadap kenaikan arus bias termal dan lonjakan tegangan balik induktif (L·di/dt) pada kondisi beban terlepas.</p>
  <h4>Poin bahasan</h4>
  <p>Umpan balik positif antara T<sub>J</sub>, β, dan I<sub>CQ</sub>; penentuan resistor emitor penstabil R<sub>E</sub> dengan kapasitor bypass C<sub>E</sub>; bahaya membuka beban speaker secara mendadak saat sinyal penuh (voltage flyback spike); pemasangan jaringan snubber RC atau klem zener/TVS.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>v<sub>spike</sub> = L<sub>p</sub> · (di/dt); S<sub>I</sub> = faktor stabilitas termal arus kolektor; R<sub>snub</sub>, C<sub>snub</sub> = komponen peredam lonjakan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pengamanan: (1) pasang resistor emitor sehingga tegangan drop DC ≥ 0,5 V–1 V untuk stabilitas bias, (2) tambahkan klem tegangan atau resistor beban minimum paralel permanen di sekunder agar energi induktif selalu memiliki jalur disipasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Penurunan arus 1 A dalam waktu 100 µs melintasi induktansi primer 0,4 H tanpa jalur beban dapat membangkitkan lonjakan tegangan L·di/dt ekstrem yang menembus junction kolektor-emitor. Latihan: Rancang tegangan tembus klem TVS jika suplai DC adalah 18 V dan V<sub>CE(max)</sub> kerja 36 V.</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada proteksi tahap single-ended trafo; sirkuit proteksi relay DC dan OCP lengkap dibahas pada Bab 17.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup kajian Kelas A sebelum berpindah ke efisiensi tinggi penguat push-pull Kelas B pada Bab 5. Sumber: Rashid (2011), Bab 11; Sedra et al. (2020), Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Menguji penguat kopling transformator tanpa menyambungkan beban dummy load pada terminal sekunder, sehingga lonjakan tegangan menghancurkan transistor output.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Penguat Daya Kelas B Push-Pull Komplementer</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan analisis lengkap penguat Kelas B push-pull yang bekerja bergantian selama 180° tiap paruh siklus, menurunkan batas efisiensi π/4 (78,5%), menentukan titik disipasi transistor terburuk, serta membedah mekanisme distorsi crossover.</p>
  <details>
  <summary><h3>A. Prinsip Konduksi Bergantian 180° pada Pasangan Simetris</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan cara kerja pasangan transistor NPN dan PNP komplementer pada konfigurasi emitter-follower simetris untuk merekonstruksi gelombang AC penuh.</p>
  <h4>Poin bahasan</h4>
  <p>Konduksi paruh positif oleh NPN dan paruh negatif oleh PNP; pembatalan komponen DC pada titik temu emitor dengan suplai ganda (±V<sub>CC</sub>); penguatan arus tinggi dengan penguatan tegangan sedikit di bawah satu (A<sub>v</sub> ≈ 1); pembatalan harmonisa orde genap simetris.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>θc = 180° (π rad) per perangkat; I<sub>Q</sub> = 0 A (Kelas B murni); A<sub>v</sub> ≈ R<sub>L</sub> / (R<sub>L</sub> + r<sub>e</sub>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penelusuran gelombang: (1) untuk v<sub>in</sub> &gt; 0, NPN menghantar arus +i<sub>L</sub> dari +V<sub>CC</sub> ke beban sementara PNP cut-off; (2) untuk v<sub>in</sub> &lt; 0, PNP menarik arus −i<sub>L</sub> dari beban ke −V<sub>CC</sub> sementara NPN cut-off; (3) jumlahkan kedua arus paruh sinus untuk membentuk keluaran AC kontinu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Penguat Kelas B dengan suplai ±20 V dan beban 8 Ω mengalirkan arus puncak 2,5 A melalui NPN pada paruh positif dan 2,5 A melalui PNP pada paruh negatif (rata-rata DC per suplai = I<sub>pk</sub>/π = 0,796 A). Latihan: Gambarkan bentuk gelombang arus suplai +V<sub>CC</sub> dan −V<sub>CC</sub> selama dua siklus penuh.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis ideal mengasumsikan V<sub>BE(on)</sub> = 0; efek daerah mati crossover dianalisis terpisah di subbab E.</p>
  <h4>Keterkaitan</h4>
  <p>Menandai peralihan dari operasi 360° (Bab 3–4) ke arsitektur push-pull yang juga menjadi kerangka Kelas AB (Bab 6). Sumber: Sedra et al. (2020), Bab 12; Self (2013), Bab 1–2; Rashid (2011), Bab 11.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa setiap transistor membawa arus beban sepanjang waktu sehingga salah menghitung rating arus rata-rata I<sub>C(avg)</sub> menjadi separuh dari yang benar atau sebaliknya.</p>
  </details>
  <details>
  <summary><h3>B. Derivasi Efisiensi Teoretis Maksimum π/4 (78,5%)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan rumus efisiensi penguat Kelas B sebagai fungsi linear terhadap amplitudo tegangan keluaran V<sub>m</sub>/V<sub>CC</sub>.</p>
  <h4>Poin bahasan</h4>
  <p>Perhitungan arus DC rata-rata dari suplai ganda sebagai fungsi V<sub>m</sub>; ekspresi P<sub>S</sub> = (2/π)·V<sub>CC</sub>·(V<sub>m</sub>/R<sub>L</sub>); ekspresi P<sub>L</sub> = V<sub>m</sub><sup>2</sup>/(2R<sub>L</sub>); pembuktian η = (π/4)·(V<sub>m</sub>/V<sub>CC</sub>); perbandingan efisiensi Kelas A vs B pada berbagai level volume.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>η<sub>B</sub> = (π/4) · (V<sub>m</sub> / V<sub>CC</sub>) × 100%; η<sub>B(max)</sub> = π/4 ≈ 78,54% (saat V<sub>m</sub> = V<sub>CC</sub>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pembuktian: (1) arus rata-rata tiap rel suplai adalah I<sub>dc</sub> = (1/2π)∫<sub>0</sub><sup>π</sup> (V<sub>m</sub>/R<sub>L</sub>)sin(ωt) d(ωt) = V<sub>m</sub>/(πR<sub>L</sub>); (2) daya dari kedua rel adalah P<sub>S</sub> = 2·V<sub>CC</sub>·I<sub>dc</sub> = 2V<sub>CC</sub>V<sub>m</sub>/(πR<sub>L</sub>); (3) bagi P<sub>L</sub> = V<sub>m</sub><sup>2</sup>/(2R<sub>L</sub>) oleh P<sub>S</sub> menghasilkan η = (π/4)(V<sub>m</sub>/V<sub>CC</sub>).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada ±30 V / 8 Ω (V<sub>m(max)</sub> = 30 V, P<sub>L(max)</sub> = 56,25 W), efisiensi teoretis mencapai 78,5% dengan P<sub>S</sub> = 71,62 W. Pada 50% ayunan tegangan (V<sub>m</sub> = 15 V), efisiensi menjadi 39,3%. Latihan: Hitung daya suplai dan efisiensi jika V<sub>m</sub> = 24 V dengan V<sub>CE(sat)</sub> = 1,5 V.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada sinyal gelombang sinus murni; untuk sinyal musik acak efisiensi riil berada lebih rendah karena faktor puncak (crest factor) tinggi.</p>
  <h4>Keterkaitan</h4>
  <p>Menyediakan dasar pembandingan kuantitatif dengan Kelas A (Bab 3B) dan Kelas D (Bab 10A). Sumber: Sedra et al. (2020), Bab 12; Self (2013), Bab 1–2; Rashid (2011), Bab 11.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap efisiensi 78,5% tetap tercapai pada daya keluaran nominal setelah memperhitungkan drop tegangan V<sub>CE(sat)</sub> dan resistor emitor.</p>
  </details>
  <details>
  <summary><h3>C. Titik Disipasi Transistor Maksimum pada Vm = (2/π)·VCC</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menemukan secara analitis amplitudo sinyal keluaran yang menyebabkan panas paling ekstrem pada transistor push-pull Kelas B.</p>
  <h4>Poin bahasan</h4>
  <p>Fungsi kuadratis P<sub>D(total)</sub>(V<sub>m</sub>) = P<sub>S</sub> − P<sub>L</sub>; turunan pertama dP<sub>D</sub>/dV<sub>m</sub> = 0; pembuktian titik maksimum pada V<sub>m</sub> = (2/π)·V<sub>CC</sub> ≈ 0,637·V<sub>CC</sub> (setara sekitar 40,5% daya keluaran maksimum); implikasi rating daya perangkat dan heat sink.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>P<sub>D(max,total)</sub> = (2 · V<sub>CC</sub><sup>2</sup>) / (π<sup>2</sup> · R<sub>L</sub>) ≈ 0,203 · V<sub>CC</sub><sup>2</sup> / R<sub>L</sub>; P<sub>D(max,per-transistor)</sub> = V<sub>CC</sub><sup>2</sup> / (π<sup>2</sup> · R<sub>L</sub>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penentuan kasus terburuk termal: (1) turunkan P<sub>D</sub> = (2V<sub>CC</sub>V<sub>m</sub>)/(πR<sub>L</sub>) − V<sub>m</sub><sup>2</sup>/(2R<sub>L</sub>) terhadap V<sub>m</sub>, (2) set nol diperoleh V<sub>m</sub> = 2V<sub>CC</sub>/π, (3) substitusikan kembali untuk mendapat P<sub>D(max,total)</sub> = 0,405 × P<sub>L(max)</sub>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Penguat Kelas B 100 W/8 Ω (V<sub>CC</sub> = 40 V) memiliki disipasi total maksimum di V<sub>m</sub> = 25,46 V (P<sub>L</sub> = 40,5 W), dengan P<sub>D(max,total)</sub> = 40,5 W atau 20,26 W per transistor (Sedra &amp; Smith, 2020). Latihan: Hitung disipasi maksimum per transistor untuk penguat 50 W/4 Ω.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk beban resistif murni dan sinyal sinus kontinu; beban reaktif dapat melipatgandakan angka ini.</p>
  <h4>Keterkaitan</h4>
  <p>Berkebalikan dengan Kelas A (Bab 3C) yang paling panas saat diam, temuan ini menjadi dasar desain heat sink Kelas B/AB pada Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengukur suhu heat sink hanya pada daya penuh (clipping threshold 100% V<sub>m</sub>) padahal panas transistor justru sekitar 50% lebih tinggi saat beroperasi pada 40% daya penuh.</p>
  </details>
  <details>
  <summary><h3>D. Perhitungan Arus Rata-Rata, Arus Puncak, dan Ukuran Suplai Daya</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menetapkan spesifikasi arus transformator dan penyearah catu daya berdasarkan kebutuhan arus puncak dan arus rata-rata beban Kelas B.</p>
  <h4>Poin bahasan</h4>
  <p>Bentuk gelombang arus rel suplai setengah-sinus; hubungan I<sub>dc</sub>, I<sub>rms</sub>, dan I<sub>pk</sub>; koreksi untuk penguat stereo yang bekerja serentak pada dua kanal; penentuan sekering suplai daya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>I<sub>pk</sub> = V<sub>m</sub> / R<sub>L</sub>; I<sub>dc(per-rail)</sub> = I<sub>pk</sub> / π; I<sub>rms(per-transistor)</sub> = I<sub>pk</sub> / 2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penentuan ukuran suplai: (1) hitung I<sub>pk</sub> pada daya maksimum dan impedansi minimum speaker, (2) hitung I<sub>dc</sub> kontinu untuk pemilihan dioda penyearah dan trafo, (3) tambahkan margin 25%–30% untuk kapasitas transien.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk penguat 60 W/4 Ω (V<sub>m</sub> = 21,9 V, I<sub>pk</sub> = 5,48 A), tiap rel suplai mengalirkan I<sub>dc</sub> = 1,74 A kontinu pada sinus penuh dan tiap transistor harus menangani I<sub>rms</sub> = 2,74 A. Latihan: Tentukan arus DC total yang harus disuplai trafo daya untuk amplifier stereo dua kanal identik tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Belum memperhitungkan faktor daya rendah dan puncak arus pulsa kapasitor reservoir (dibahas di Bab 16).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat untuk perancangan catu daya linear penguat pada Bab 16. Sumber: Sedra et al. (2020), Bab 12; Self (2013), Bab 1–2; Rashid (2011), Bab 11.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih arus transformator hanya sebesar I<sub>dc</sub> satu kanal untuk perangkat stereo atau mengabaikan rasio arus puncak ke RMS pada penyearah.</p>
  </details>
  <details>
  <summary><h3>E. Mekanisme Distorsi Crossover pada Daerah Mati</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis terbentuknya takik (notch) di sekitar persimpangan nol (zero crossing) dan konsekuensinya terhadap harmonisa ganjil berorde tinggi.</p>
  <h4>Poin bahasan</h4>
  <p>Tegangan ambang nyala V<sub>BE(on)</sub> ≈ 0,6–0,7 V (atau V<sub>GS(th)</sub> ≈ 2–4 V pada MOSFET); daerah mati (dead zone) selebar ±V<sub>BE(on)</sub> di mana kedua transistor mati bersamaan; lompatan ketidakmenerusan gain; efek pendengaran psikoakustik harmonisa tinggi terutama pada volume kecil.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>V<sub>dead</sub> = ±V<sub>BE(on)</sub> (V); HD<sub>n</sub> = amplitudo harmonisa orde-n (didominasi ganjil ke-3, ke-5, ke-7, dst.).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur diagnostik distorsi crossover: (1) masukkan gelombang sinus frekuensi tinggi (10 kHz–20 kHz) amplitudo kecil (0,5 V<sub>rms</sub>), (2) amati persimpangan nol di osiloskop untuk melihat garis datar sesaat, (3) perhatikan mengapa umpan balik negatif biasa gagal menghilangkannya sepenuhnya akibat keterbatasan slew rate op-amp/VAS saat melompati daerah mati.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada tegangan keluaran puncak 1 V<sub>pk</sub> dengan V<sub>BE(on)</sub> = 0,65 V tanpa bias awal, lebih dari 45% durasi siklus sinyal hilang di daerah mati! Latihan: Bandingkan persentase lebar sudut mati θ<sub>dead</sub> = 2·arcsin(V<sub>BE</sub>/V<sub>m</sub>) saat V<sub>m</sub> = 2 V versus V<sub>m</sub> = 20 V.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada gejala fisik daerah mati; solusi kompensasi bias dan pemilihan arus diam optimal dibahas penuh pada Bab 6.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi motivasi teknis utama lahirnya arsitektur Kelas AB pada bab berikutnya. Sumber: Sedra et al. (2020), Bab 12; Self (2013), Bab 1–2; Rashid (2011), Bab 11.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap umpan balik negatif tinggi mampu menyembuhkan distorsi crossover sepenuhnya pada frekuensi 20 kHz, padahal keterbatasan kecepatan transisi justru menimbulkan slew-induced distortion.</p>
  </details>
  <details>
  <summary><h3>F. Perbandingan Push-Pull Transformator versus OTL (Output Transformerless)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengevaluasi keunggulan arsitektur modern OTL suplai ganda dibandingkan push-pull klasik bertransformator pembalik fase dan output.</p>
  <h4>Poin bahasan</h4>
  <p>Struktur push-pull klasik dengan transformator driver center-tap dan output center-tap untuk pasangan transistor identik (NPN-NPN); keterbatasan bandwidth, ukuran, dan biaya magnetik; terobosan pasangan komplementer NPN-PNP dalam topologi OTL; eliminasi kapasitor kopling pada arsitektur OCL (Output Capacitorless).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>OTL = Output Transformerless; OCL = Output Capacitorless (suplai ganda ±V<sub>CC</sub>); Z<sub>out</sub> = impedansi keluaran (Ω).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur evaluasi arsitektur: bandingkan (1) respons frekuensi 20 Hz–20 kHz, (2) faktor redaman (damping factor = R<sub>L</sub>/Z<sub>out</sub>), (3) bobot dan biaya BOM, (4) keandalan terhadap offset DC saat kegagalan transistor.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Topologi OCL suplai ganda memiliki respons frekuensi datar dari DC hingga &gt;100 kHz dan damping factor tinggi (&gt;100), sedangkan push-pull transformator jarang menembus &gt;30 kHz tanpa pergeseran fase besar. Latihan: Jelaskan mengapa penguat OTL suplai tunggal tetap membutuhkan kapasitor kopling seri dengan beban.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penguat tabung vakum push-pull (tetap memfokuskan semikonduktor diskret).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan tradisi historis kopling transformator (Bab 4) dengan arsitektur Kelas AB modern (Bab 6–8). Sumber: Sedra et al. (2020), Bab 12; Self (2013), Bab 1–2; Rashid (2011), Bab 11.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap OCL suplai ganda tidak memerlukan sirkuit proteksi speaker, padahal justru tidak adanya transformator/kapasitor membuat tegangan rel DC penuh dapat membakar speaker bila satu transistor hubung singkat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Penguat Daya Kelas AB: Kompromi Linearitas dan Efisiensi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas teknik menghilangkan distorsi crossover melalui bias diam terukur I_Q, jaringan bias V_BE multiplier, stabilisasi termal, peran resistor emitor R_E, serta transisi daerah konduksi Kelas A ke Kelas B.</p>
  <details>
  <summary><h3>A. Penetapan Arus Bias Diam (IQ) dan Kriteria Optimal gm-Doubling</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan besarnya arus bias diam I<sub>Q</sub> yang menghasilkan perubahan transkonduktansi paling mulus melintasi persimpangan nol (kriteria Douglas Self).</p>
  <h4>Poin bahasan</h4>
  <p>Konsep transkonduktansi komposit g<sub>m</sub> saat kedua transistor aktif bersamaan; fenomena gm-doubling bila bias terlalu tinggi (over-biasing) versus takik crossover bila terlalu rendah (under-biasing); hubungan optimum I<sub>Q</sub> = V<sub>T</sub> / R<sub>E</sub> untuk BJT emitter-follower.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>I<sub>Q</sub> = arus bias diam kolektor (mA); R<sub>E</sub> = resistor emitor per transistor (Ω); V<sub>T</sub> ≈ 25,8 mV (suhu 300 K); V<sub>B-B</sub> = tegangan bias antar-basis pasangan output (V).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penyetelan bias optimum: (1) hitung nilai awal I<sub>Q(opt)</sub> ≈ V<sub>T</sub> / R<sub>E</sub> untuk meminimalkan variasi g<sub>m</sub> (Self, 2013, Bab 5), (2) amati residu distorsi harmonisa pada 1 kHz dan 20 kHz menggunakan THD analyzer saat menaikkan bias bertahap, (3) hentikan di titik minimum kurva distorsi sebelum panas statis melonjak tanpa manfaat linearitas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tahap output emitter-follower dengan resistor emitor R<sub>E</sub> = 0,22 Ω memiliki target bias optimal teoretis sekitar I<sub>Q</sub> ≈ 25,8 mV / 0,22 Ω ≈ 117 mA (bias praktis sering di rentang 75–120 mA setelah kompromi termal). Latihan: Hitung I<sub>Q(opt)</sub> jika R<sub>E</sub> diubah menjadi 0,47 Ω dan bandingkan disipasi diamnya pada suplai ±35 V.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada BJT bipolar kelas AB dengan resistor emitor linier; tidak berlaku langsung untuk MOSFET lateral atau vertikal tanpa penyesuaian g<sub>m</sub>.</p>
  <h4>Keterkaitan</h4>
  <p>Menyelesaikan masalah distorsi crossover yang diidentifikasi pada Bab 5E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyetel arus bias I<sub>Q</sub> setinggi mungkin dengan anggapan makin besar selalu makin bersih, padahal over-biasing justru menimbulkan tonjolan gm-doubling dan menambah panas diam.</p>
  </details>
  <details>
  <summary><h3>B. Jaringan Bias Dioda versus Multiplier VBE (Rubber Diode)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merancang rangkaian penggeser tegangan antar-basis yang dapat diatur secara presisi menggunakan transistor V<sub>BE</sub> multiplier.</p>
  <h4>Poin bahasan</h4>
  <p>Keterbatasan rantai 2 atau 3 dioda seri yang tidak dapat disesuaikan secara kontinu; skema V<sub>BE</sub> multiplier (Q<sub>bias</sub>, R<sub>1</sub>, R<sub>2</sub>, trimpot); perhitungan rasio pengali k = 1 + R<sub>1</sub>/R<sub>2</sub>; koefisien suhu terukur dan penambahan kapasitor bypass AC agar impedansi bias tetap rendah.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>V<sub>bias</sub> = V<sub>BE</sub>·(1 + R<sub>1</sub>/R<sub>2</sub>); R<sub>1</sub> = resistor kolektor-basis (Ω); R<sub>2</sub> = resistor basis-emitor (Ω); C<sub>bp</sub> = kapasitor bypass bias (µF).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah desain V<sub>BE</sub> multiplier: (1) tentukan total V<sub>BE</sub> yang harus dikompensasi (misal EF2 = 4×V<sub>BE</sub> ≈ 2,4–2,6 V), (2) pilih arus pembagi I<sub>div</sub> ≈ 10× I<sub>B(Qbias)</sub> agar efek beta minimal, (3) pasang kapasitor 10–100 µF paralel antar kolektor-emitor V<sub>BE</sub> multiplier untuk menyamakan drive AC kedua sisi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk EF2 dengan tegangan bias total 2,6 V dan V<sub>BE</sub> transistor sensor 0,65 V, rasio pengali adalah 4 sehingga R<sub>1</sub>/R<sub>2</sub> = 3 (misal R<sub>1</sub> = 3,0 kΩ, R<sub>2</sub> = 1,0 kΩ dengan trimpot seri). Latihan: Hitung pengaruh jika kabel trimpot putus (gagal terbuka) dan cara memasang trimpot agar gagal ke kondisi arus bias minimum (fail-safe).</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada rangkaian bias BJT; kompensasi suhu khusus MOSFET vertikal diuraikan singkat sebagai catatan pembanding.</p>
  <h4>Keterkaitan</h4>
  <p>Memberi suplai bias stabil bagi konfigurasi driver EF2/EF3 dan CFP/Sziklai pada Bab 7. Sumber: Self (2013); Cordell (2019); Rashid (2011), Bab 11.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Meletakkan potensiometer penyetel bias pada jalur yang jika wiper kehilangan kontak akan membuka V<sub>BE</sub> multiplier ke tegangan maksimum dan langsung membakar transistor output.</p>
  </details>
  <details>
  <summary><h3>C. Kompensasi Termal dan Penempatan Fisik Sensor Suhu</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendesain kopling termal antara transistor sensor V<sub>BE</sub> multiplier dengan heat sink guna mencegah thermal runaway.</p>
  <h4>Poin bahasan</h4>
  <p>Mismatch koefisien suhu (over-compensation vs under-compensation); konstanta waktu termal antara die silikon output dan sensor; perbandingan pemasangan sensor di atas heatsink versus menempel pada casing transistor output; fenomena thermal lag saat transien daya besar.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>τ<sub>th</sub> = konstanta waktu termal (detik); α<sub>T</sub> = dV<sub>bias</sub>/dT (mV/°C); ΔI<sub>Q</sub>/ΔT = laju perubahan arus diam terhadap suhu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pengujian stabilitas termal: (1) ukur I<sub>Q</sub> saat kondisi dingin (25°C), (2) berikan sinyal uji 40% daya penuh hingga suhu heatsink naik ke 60°C, (3) lepas sinyal lalu pantau I<sub>Q</sub> seketika dan selama pendinginan, (4) sesuaikan rasio sensor atau tambah dioda/resistor agar I<sub>Q</sub> tetap stabil atau sedikit turun saat panas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pasangan output EF2 memiliki empat sambungan V<sub>BE</sub> yang masing-masing turun −2 mV/°C (total −8 mV/°C), sehingga sensor V<sub>BE</sub> multiplier satu transistor wajib disetel dengan rasio pengali mendekati 4 agar kompensasinya seimbang. Latihan: Jelaskan mengapa pemasangan sensor pada heatsink tebal jauh dari transistor output menimbulkan thermal overshoot setelah dentuman bass keras.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kendali suhu aktif berbasis mikrokontroler atau thermistor digital.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaitkan parameter koefisien suhu BJT (Bab 2A) dengan mekanika perpindahan panas heatsink (Bab 14–15). Sumber: Self (2013); Cordell (2019); Rashid (2011), Bab 11.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengisolasi sensor V<sub>BE</sub> multiplier dengan mika tebal tanpa pasta termal atau membiarkannya menggantung di udara PCB sehingga gagal melacak suhu transistor output.</p>
  </details>
  <details>
  <summary><h3>D. Efek Degenerasi Resistor Emitor (RE) terhadap Crossover dan Arus</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengevaluasi kompromi nilai resistor emitor R<sub>E</sub> terhadap linearisasi distorsi crossover, stabilitas termal, kehilangan headroom, dan damping factor.</p>
  <h4>Poin bahasan</h4>
  <p>Fungsi ganda R<sub>E</sub>: stabilitas termal DC dan penyeimbang pembagian arus paralel; dampaknya terhadap kenaikan impedansi keluaran loop terbuka Z<sub>out</sub>; rumus tegangan optimal R<sub>E</sub>·I<sub>Q</sub> ≈ 26 mV; rentang nilai praktis 0,1 Ω hingga 0,47 Ω (5 W non-induktif).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>P<sub>RE</sub> = I<sub>rms</sub><sup>2</sup> · R<sub>E</sub> (W); V<sub>drop</sub> = I<sub>pk</sub> · R<sub>E</sub> (V); DF = R<sub>L</sub> / Z<sub>out</sub> (damping factor).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pemilihan R<sub>E</sub>: (1) tetapkan rugi headroom maksimum yang diizinkan (misal ≤ 1,5 V pada arus puncak 6 A → R<sub>E</sub> ≤ 0,25 Ω), (2) pilih resistor semen/wirewound non-induktif atau metal oxide rating daya ≥ 2× disipasi kontinu terburuk, (3) hitung ulang I<sub>Q(opt)</sub> = V<sub>T</sub> / R<sub>E</sub>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada penguat 100 W/4 Ω (I<sub>pk</sub> = 7,07 A), memilih R<sub>E</sub> = 0,22 Ω mengakibatkan drop tegangan puncak 1,56 V dan disipasi rata-rata sinus penuh sebesar (5,0/√2)<sup>2</sup>×0,22 ≈ 2,75 W per resistor (gunakan rating 5 W). Latihan: Bandingkan kehilangan daya di R<sub>E</sub> jika nilainya dinaikkan dari 0,22 Ω ke 0,47 Ω.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada resistor emitor tahap akhir linear; resistor ballast arus pada konverter switching dibahas di luar buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Mengikat hubungan antara Bab 2F (pencocokan paralel) dan Bab 6A (kriteria bias optimal). Sumber: Self (2013); Cordell (2019); Rashid (2011), Bab 11.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan resistor wirewound biasa berinduktansi tinggi sebagai R<sub>E</sub> yang dapat memicu osilasi parasitik frekuensi radio (MHz) pada tahap output.</p>
  </details>
  <details>
  <summary><h3>E. Transisi Operasi Kelas A ke Kelas B pada Beban Nyata</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung ambang daya di mana penguat Kelas AB keluar dari daerah konduksi Kelas A murni dan mulai mematikan salah satu sisi push-pull.</p>
  <h4>Poin bahasan</h4>
  <p>Batas arus puncak sebelum salah satu transistor cut-off (I<sub>pk</sub> = 2·I<sub>Q</sub> untuk pembagian simetris); perhitungan daya keluaran transisi P<sub>AB→B</sub> = 2·I<sub>Q</sub><sup>2</sup>·R<sub>L</sub>; konsekuensi terhadap karakter sonik dan pola disipasi panas; konsep 'high-bias Class AB'.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>I<sub>trans</sub> = 2 · I<sub>Q</sub> (arus puncak batas Kelas A); P<sub>trans</sub> = (I<sub>trans</sub>)<sup>2</sup> · R<sub>L</sub> / 2 = 2 · I<sub>Q</sub><sup>2</sup> · R<sub>L</sub> (W).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah evaluasi daerah transisi: (1) ketahui arus bias diam I<sub>Q</sub> dan impedansi beban R<sub>L</sub>, (2) hitung daya ambang P<sub>trans</sub>, (3) bandingkan dengan tingkat daya dengar rata-rata (biasanya 0,1–2 W di ruangan rumah).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Penguat Kelas AB dengan I<sub>Q</sub> = 250 mA ke beban 8 Ω beroperasi murni dalam Kelas A hingga daya keluaran P<sub>trans</sub> = 2 × (0,25)<sup>2</sup> × 8 = 1,0 W, lalu bertransisi mulus ke Kelas B di atas level tersebut. Latihan: Berapa I<sub>Q</sub> yang diperlukan agar penguat 8 Ω bertahan di Kelas A hingga 5 W?</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada beban resistif simetris; pada speaker kompleks peralihan terjadi tidak simetris akibat pergeseran fase arus.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan spektrum teoritis Bab 1A dengan desain nyata Kelas AB di Bab 8. Sumber: Self (2013); Cordell (2019); Rashid (2011), Bab 11.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengklaim sebuah penguat komersial berdaya 100 W bekerja 'dalam Kelas A' hanya karena bias diamnya tinggi (misal 200 mA), padahal porsi Kelas A hanya berlaku pada 0,6 W pertama.</p>
  </details>
  <details>
  <summary><h3>F. Komparasi Kuantitatif Kelas A, B, dan AB pada Daya Menengah</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan performa efisiensi, panas diam, panas maksimum, dan distorsi antara Kelas A, B, dan AB untuk spesifikasi target identik 50 W / 8 Ω.</p>
  <h4>Poin bahasan</h4>
  <p>Tabel perbandingan parameter operasional: arus suplai diam, disipasi idle, disipasi puncak (sinus), efisiensi puncak praktis, THD+N tipikal tanpa/dengan umpan balik, dan estimasi massa heat sink.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>P<sub>L(nom)</sub> = 50 W; R<sub>L</sub> = 8 Ω; V<sub>m</sub> = 28,28 V; I<sub>pk</sub> = 3,54 A.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur perbandingan objektif: samakan (1) daya keluaran RMS kontinu, (2) beban 8 Ω, (3) koreksi V<sub>CE(sat)</sub> dan V<sub>drop</sub> resistor emitor (misal 2,5 V), lalu hitung kebutuhan suplai DC dan disipasi panas masing-masing topologi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk 50 W/8 Ω (V<sub>CC</sub> ≈ ±32 V linear), Kelas A membutuhkan panas diam &gt;200 W (sangat tidak praktis), Kelas B membuang panas maksimum 20,3 W tetapi memiliki THD+N tinggi di volume rendah, sementara Kelas AB (I<sub>Q</sub> = 80 mA) hanya membuang panas diam 5,1 W dengan distorsi crossover minimal. Latihan: Hitung ulang kebutuhan disipasi untuk beban 4 Ω.</p>
  <h4>Batas Cakupan</h4>
  <p>Belum memasukkan perbandingan dengan Kelas D (yang akan dilengkapi secara menyeluruh di Bab 20A).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bab inti Kelas AB dan mengarahkan kebutuhan penggerak arus tinggi ke Bab 7. Sumber: Self (2013); Cordell (2019); Rashid (2011), Bab 11.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan penguat Kelas A dan Kelas AB dengan mengambil angka efisiensi teoretis 25% vs 78,5% tanpa mengikutsertakan konsumsi arus diam dan drop saturasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Arsitektur Driver, Pengikut Emitor Ganda (EF2/EF3), dan Sziklai</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkaji arsitektur tahap penggerak arus untuk mengatasi keterbatasan h_FE transistor daya besar, membandingkan EF2 (Darlington) versus CFP (Sziklai), merancang penguat tiga tingkat (EF3), menjaga stabilitas lokal, serta memparalelkan perangkat daya.</p>
  <details>
  <summary><h3>A. Topologi Darlington (EF2) versus Pasangan Komplementer CFP (Sziklai)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan karakteristik linearitas, drop tegangan V<sub>BE</sub>, stabilitas termal, dan penguatan arus antara konfigurasi EF2 dan CFP (Complementary Feedback Pair).</p>
  <h4>Poin bahasan</h4>
  <p>Koneksi emitor-ke-basis pada EF2 (Darlington) vs kolektor-ke-basis pada CFP (Sziklai); jumlah drop V<sub>BE</sub> di jalur bias (EF2 = 4×V<sub>BE</sub>, CFP = 2×V<sub>BE</sub>); ketergantungan suhu pada driver versus output; kerentanan osilasi lokal pada CFP (Self, 2013).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>h<sub>FE(total)</sub> ≈ h<sub>FE(drv)</sub> · h<sub>FE(out)</sub>; Z<sub>in</sub> ≈ h<sub>FE(total)</sub> · R<sub>L</sub>; I<sub>drv</sub> = I<sub>L</sub> / h<sub>FE(out)</sub>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pemilihan arsitektur output: (1) evaluasi arus puncak beban dan kemampuan arus tahap VAS, (2) pilih EF2 bila mengutamakan kesederhanaan stabilitas dan kompensasi termal linear, (3) pilih CFP bila menuntut distorsi crossover lebih rendah pada bias kecil dan ketahanan terhadap suhu output.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan h<sub>FE(drv)</sub> = 100 dan h<sub>FE(out)</sub> = 50, pasangan EF2 menghasilkan penguatan arus komposit 5000 sehingga impedansi masukan yang dilihat tahap VAS pada beban 8 Ω mencapai sekitar 40 kΩ. Latihan: Tentukan berapa V<sub>bias</sub> antar-basis driver yang diperlukan pada EF2 versus CFP saat suhu 25°C.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada aplikasi tahap output daya penguat audio; tidak mengulang analisis sinyal kecil Darlington di Buku 10.</p>
  <h4>Keterkaitan</h4>
  <p>Memperdalam kebutuhan arus yang teridentifikasi di Bab 2A dan mengantar ke analisis umpan balik Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap CFP bebas masalah stabilitas termal hanya karena V<sub>BE</sub> output berada di luar loop bias, padahal osilasi lokal HF dapat membakar transistor driver seketika.</p>
  </details>
  <details>
  <summary><h3>B. Tahap Penguat Tiga Tingkat (EF3) untuk Arus Beban Ekstrem</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan kapan penguat berdaya tinggi atau berbeban 2 Ω–4 Ω membutuhkan tahap ketiga (pre-driver, driver, output) guna melindungi tahap VAS.</p>
  <h4>Poin bahasan</h4>
  <p>Pengaruh beta droop pada arus beban &gt; 10 A; beban kapasitif tinggi yang dilihat oleh VAS pada EF2; arsitektur EF3 (triple emitter follower) dan penekanan impedansi masukan ke level megaohm; konsekuensi 6×V<sub>BE</sub> pada tegangan bias dan margin headroom.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>V<sub>drop(EF3)</sub> ≈ 3 · V<sub>BE</sub> + V<sub>CE(sat,drv)</sub> (per paruh siklus); h<sub>FE(EF3)</sub> = h<sub>FE1</sub> · h<sub>FE2</sub> · h<sub>FE3</sub>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah evaluasi kebutuhan EF3: (1) hitung arus basis puncak tahap output pada impedansi speaker minimum, (2) periksa apakah driver EF2 melampaui arus kerja optimal atau membebani VAS, (3) bila I<sub>B(VAS)</sub> &gt; 1 mA gunakan EF3 untuk menjaga linearitas tegangan VAS.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Penguat 400 W/2 Ω membutuhkan I<sub>pk</sub> = 20 A; jika h<sub>FE(out)</sub> = 30 dan h<sub>FE(drv)</sub> = 80, EF2 masih menarik 8,3 mA dari VAS (membahayakan linearitas). EF3 dengan pre-driver h<sub>FE</sub> = 150 menekan beban VAS hingga hanya 55 µA. Latihan: Hitung kehilangan tegangan headroom tambahan akibat peralihan EF2 ke EF3.</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada analisis penguatan arus dan headroom; perhitungan stabilitas kompensasi Miller dibahas pada Bab 8.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi kajian EF2/CFP pada subbab A untuk aplikasi penguat daya panggung/subwoofer. Sumber: Self (2013); Cordell (2019); Sedra et al. (2020), Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan EF3 pada penguat rumahan 30 W/8 Ω di mana keuntungan linearitasnya tidak sebanding dengan kerumitan bias 6×V<sub>BE</sub> dan risiko ketidakstabilan.</p>
  </details>
  <details>
  <summary><h3>C. Kebutuhan Arus Driver dan Resistor Emitor Driver (Rdrv)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung nilai resistor emitor driver R<sub>drv</sub> untuk mempercepat pembuangan muatan basis (turn-off) transistor output pada frekuensi tinggi.</p>
  <h4>Poin bahasan</h4>
  <p>Masalah muatan tersimpan di daerah basis BJT daya saat bertransisi ke cut-off; jalur discharge cepat melalui resistor antar-emitor driver; penurunan distorsi switching/crossover pada 10–20 kHz; disipasi daya pada R<sub>drv</sub>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>I<sub>Rdrv</sub> = 2 · V<sub>BE(out)</sub> / R<sub>drv</sub> (pada EF2); P<sub>Rdrv</sub> = I<sub>Rdrv</sub><sup>2</sup> · R<sub>drv</sub>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah desain R<sub>drv</sub>: (1) pilih nilai tipikal antara 47 Ω hingga 220 Ω untuk EF2 (mempertahankan arus kelas A pada driver sebesar 6–25 mA), (2) verifikasi bahwa driver tidak cepat terputus saat menangani beban kapasitif transistor output.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada EF2 dengan tegangan antar-emitor driver sekitar 1,3 V, resistor R<sub>drv</sub> = 100 Ω mengalirkan arus bias diam driver sebesar 13 mA dan membuang daya hanya 17 mW. Latihan: Jelaskan gejala yang terlihat pada THD 20 kHz jika R<sub>drv</sub> diperbesar menjadi 4,7 kΩ.</p>
  <h4>Batas Cakupan</h4>
  <p>Khusus untuk penggerak BJT output; penggerak gerbang MOSFET dibahas pada subbab E dan Bab 11.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaitkan kecepatan pembuangan muatan basis dengan penurunan distorsi crossover Bab 5E. Sumber: Self (2013); Cordell (2019); Sedra et al. (2020), Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghilangkan R<sub>drv</sub> atau memasang nilainya terlalu besar demi menghemat beberapa miliwatt daya diam, sehingga transistor output lambat mati dan memicu cross-conduction pada 20 kHz.</p>
  </details>
  <details>
  <summary><h3>D. Pergeseran Fase dan Stabilitas Lokal Tahap Output</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mencegah osilasi parasitik frekuensi tinggi (1–10 MHz) pada tahap output emitter-follower dan CFP akibat induktansi parasitik kabel.</p>
  <h4>Poin bahasan</h4>
  <p>Mekanisme impedansi masukan negatif emitter-follower saat berbeban kapasitif; peran resistor stopper basis (R<sub>B</sub> = 10 Ω–100 Ω metal film non-induktif) sedekat mungkin ke kaki basis; kompensasi lokal kapasitor kolektor-basis pada CFP (C<sub>loc</sub> ≈ 100–470 pF).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>R<sub>B(stop)</sub> = resistor stopper basis (Ω); f<sub>osc</sub> = frekuensi osilasi parasitik (MHz).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pencegahan osilasi lokal: (1) pasang resistor stopper 10–47 Ω langsung pada setiap pin basis transistor output dan 100 Ω pada driver, (2) tambahkan kapasitor kecil pada transistor driver CFP sesuai simulasi AC, (3) verifikasi menggunakan osiloskop bandwidth ≥ 100 MHz pada sinyal persegi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menambahkan resistor stopper 4,7 Ω–10 Ω pada setiap basis pasangan paralel MJL21193/21194 meredam puncak resonansi impedansi di pita 5–15 MHz tanpa mengorbankan bandwidth audio. Latihan: Sebutkan bahaya jika terjadi osilasi MHz tak terlihat pada amplifier terhadap tweeter speaker dan suhu heatsink.</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada stabilitas lokal tahap arus; stabilitas loop global dibahas penuh pada Bab 8.</p>
  <h4>Keterkaitan</h4>
  <p>Mempersiapkan jalur analisis respons fase sebelum memasuki umpan balik negatif global Bab 8. Sumber: Self (2013); Cordell (2019); Sedra et al. (2020), Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengandalkan osiloskop bandwidth rendah (5 MHz) untuk memastikan tidak ada osilasi sehingga melewatkan dering parasitik 20 MHz yang membuat transistor cepat panas.</p>
  </details>
  <details>
  <summary><h3>E. Paralelisasi Transistor Output Daya dan Pembagian Arus</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan jumlah pasangan transistor output paralel yang tepat untuk beban 2 Ω–4 Ω tanpa melebihi batas SOA dan arus puncak.</p>
  <h4>Poin bahasan</h4>
  <p>Aturan umum penentuan jumlah pasangan berdasarkan arus puncak I<sub>pk</sub>, rating P<sub>D(derated)</sub>, dan kurva SOA; desain tata letak simetris untuk menghindari osilasi antar-basis; penyeimbangan R<sub>E</sub> dan penempatan di sepanjang batang heatsink.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>N<sub>pair</sub> = jumlah pasangan NPN/PNP paralel; I<sub>per-trans</sub> = I<sub>pk</sub> / N<sub>pair</sub>; R<sub>E(eff)</sub> = R<sub>E</sub> / N<sub>pair</sub>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur paralelisasi: (1) hitung kebutuhan daya terburuk pada beban reaktif minimum, (2) bagi dengan P<sub>D(derated)</sub> per transistor pada T<sub>C</sub> = 75°C dengan margin 25%, (3) bulatkan ke atas untuk menentukan N<sub>pair</sub>, (4) beri resistor basis stopper dan resistor emitor terpisah untuk setiap perangkat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Penguat 300 W/4 Ω memiliki disipasi puncak total sekitar 122 W (resistif) hingga &gt;200 W (reaktif); bila setiap transistor mampu membuang aman 60 W pada T<sub>C</sub> = 75°C, maka dibutuhkan minimal 3 hingga 4 pasangan transistor paralel (6–8 perangkat total). Latihan: Hitung nilai resistor R<sub>E</sub> individu jika impedansi efektif emitor diinginkan 0,073 Ω dengan 3 pasangan paralel.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada BJT paralel; paralelisasi MOSFET untuk arus pulsa switching tinggi dibahas pada Bab 11.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan kriteria pencocokan Bab 2F dan batas SOA Bab 2C pada desain penguat daya panggung. Sumber: Self (2013); Cordell (2019); Sedra et al. (2020), Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghubungkan kaki basis semua transistor paralel langsung bersama tanpa resistor stopper individu, yang berisiko memicu osilasi parasitik diferensial antar-perangkat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Penguat Kelas AB dengan Umpan Balik Negatif dan Stabilitas Beban Reaktif</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penerapan umpan balik negatif global untuk menekan distorsi linear, teknik kompensasi frekuensi (Miller/TPC), jaringan Zobel dan koil Thiele untuk menjinakkan beban speaker kompleks, serta analisis margin fase.</p>
  <details>
  <summary><h3>A. Distorsi Loop Terbuka versus Loop Tertutup (NFB) dan Faktor Umpan Balik</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung besarnya reduksi distorsi harmonisa dan impedansi keluaran yang dicapai melalui umpan balik negatif global (NFB).</p>
  <h4>Poin bahasan</h4>
  <p>Arsitektur tiga tahap Lin (Input Differential Stage → VAS → Output Stage); penguatan loop terbuka A<sub>OL</sub>(f) dan faktor umpan balik β; faktor desensi (1 + A<sub>OL</sub>·β); konsekuensi penurunan A<sub>OL</sub> terhadap frekuensi (20 dB/dekade) yang membuat THD meningkat di frekuensi 20 kHz.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>A<sub>CL</sub> = A<sub>OL</sub> / (1 + A<sub>OL</sub>·β) ≈ 1/β; THD<sub>CL</sub> = THD<sub>OL</sub> / (1 + A<sub>OL</sub>·β); Z<sub>out(CL)</sub> = Z<sub>out(OL)</sub> / (1 + A<sub>OL</sub>·β).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah evaluasi NFB: (1) hitung penguatan loop tertutup A<sub>CL</sub> = 1 + R<sub>f</sub>/R<sub>g</sub> (tipikal 26–32 dB), (2) baca nilai A<sub>OL</sub> pada 1 kHz dan 20 kHz dari simulasi AC, (3) tentukan margin penguatan loop NFB = 20 log<sub>10</sub>(A<sub>OL</sub>·β) sebagai indikator kemampuan koreksi distorsi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika sebuah penguat memiliki A<sub>CL</sub> = 28 dB (25×) dan A<sub>OL</sub> = 88 dB pada 1 kHz, faktor NFB adalah 60 dB (1000×) sehingga distorsi loop terbuka 1% ditekan menjadi 0,001%. Namun pada 20 kHz jika A<sub>OL</sub> turun ke 62 dB, NFB hanya 34 dB (50×) sehingga distorsi naik ke 0,02%. Latihan: Hitung faktor NFB pada 10 kHz jika frekuensi kutub dominan f<sub>dom</sub> = 10 Hz dan A<sub>OL(DC)</sub> = 100 dB.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang dasar teori umpan balik op-amp (lihat Buku 09); berfokus pada implikasi penguat daya diskret.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan tahap output Bab 6–7 ke dalam loop kendali penuh. Sumber: Self (2013); Cordell (2019).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap angka THD 1 kHz akan sama dengan THD 20 kHz, padahal penurunan A<sub>OL</sub> akibat kompensasi Miller membuat NFB menyusut drastis di ujung atas pita audio.</p>
  </details>
  <details>
  <summary><h3>B. Kompensasi Kutub Dominan (Miller) dan Kompensasi Dua Kutub (TPC)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merancang kapasitor kompensasi dominan C<sub>dom</sub> pada tahap VAS untuk memaksakan peluruhan 20 dB/dekade sebelum kutub parasitik output menggeser fase.</p>
  <h4>Poin bahasan</h4>
  <p>Peran kapasitor Miller C<sub>dom</sub> (tipikal 47–150 pF); keterbatasan slew rate SR = I<sub>tail</sub> / C<sub>dom</sub>; kompensasi dua kutub (Two-Pole Compensation) untuk menjaga penguatan loop lebih tinggi pada pita 10–20 kHz tanpa mengorbankan kestabilan frekuensi unity-gain.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>SR = I<sub>VAS(tail)</sub> / C<sub>dom</sub> (V/µs); f<sub>unity</sub> ≈ g<sub>m1</sub> / (2π C<sub>dom</sub>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah desain kompensasi: (1) tetapkan target slew rate minimum (misal SR ≥ 20 V/µs untuk V<sub>m</sub> = 40 V pada 20 kHz), (2) pilih arus ekor tahap diferensial I<sub>tail</sub>, (3) hitung C<sub>dom</sub> = I<sub>tail</sub> / SR, (4) verifikasi margin fase ≥ 45°–60° lewat plot Bode.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tahap input diferensial berarus ekor 2 mA dengan kapasitor kompensasi Miller C<sub>dom</sub> = 100 pF menghasilkan slew rate teoretis SR = 2 mA / 100 pF = 20 V/µs. Latihan: Hitung nilai slew rate minimum yang diperlukan agar penguat berayun 35 V<sub>pk</sub> pada 20 kHz tanpa slew limiting (SR<sub>min</sub> = 2π·f·V<sub>pk</sub>).</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada kompensasi penguat daya diskret arsitektur Lin tiga tingkat.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani analisis NFB subbab A dengan stabilitas transien pada subbab E. Sumber: Self (2013); Cordell (2019).</p>
  <h4>Kesalahan umum</h4>
  <p>Memperbesar C<sub>dom</sub> secara berlebihan untuk menghentikan osilasi tanpa memeriksa slew rate, sehingga memicu Transient Intermodulation Distortion (TIM) pada sinyal cepat.</p>
  </details>
  <details>
  <summary><h3>C. Jaringan Zobel (Boucherot) dan Penjinakan Beban Induktif</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendesain jaringan seri RC (Zobel/Boucherot) paralel di terminal keluaran guna mencegah impedansi beban naik tak terbatas di frekuensi ultrasonik.</p>
  <h4>Poin bahasan</h4>
  <p>Perilaku kumparan suara speaker yang bersifat induktif (Z<sub>L</sub> = R<sub>e</sub> + jωL<sub>e</sub>) di atas 1 kHz; bahaya kehilangan stabilitas saat terminal beban terputus; fungsi sel Zobel (tipikal 4,7–10 Ω + 100 nF) untuk membatasi impedansi HF pada nilai resistif murni.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>R<sub>Z</sub> ≈ R<sub>L</sub> (atau 10 Ω); C<sub>Z</sub> ≈ L<sub>e</sub> / R<sub>Z</sub><sup>2</sup>; P<sub>RZ</sub> = V<sub>out</sub><sup>2</sup> / R<sub>Z</sub> pada frekuensi sangat tinggi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur perancangan Zobel: (1) gunakan nilai tipikal R<sub>Z</sub> = 10 Ω (rating 2–5 W non-induktif) dan C<sub>Z</sub> = 100 nF (film polipropilena 100–250 V), (2) hitung batas daya resistor terhadap skenario osilasi HF tak sengaja, (3) letakkan jaringan Zobel sebelum relai proteksi dan sebelum koil Thiele.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Speaker dengan L<sub>e</sub> = 1 mH dan R<sub>Z</sub> = 10 Ω secara teoritis cocok dengan C<sub>Z</sub> = 10<sup>−3</sup> / 10<sup>2</sup> = 10 µF, tetapi nilai praktis dibatasi ke 100 nF agar disipasi resistor tetap rendah pada 20 kHz (Self, 2013). Latihan: Hitung disipasi daya pada R<sub>Z</sub> = 10 Ω jika amplifier berosilasi kontinu pada 500 kHz dengan amplitudo 20 V<sub>rms</sub>.</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada penguat linear; jaringan snubber pada keluaran Kelas D dibahas pada Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Menanggulangi sifat reaktif speaker yang diidentifikasi pada Bab 1D.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang resistor R<sub>Z</sub> berdaya 0,25 W di jaringan Zobel yang langsung terbakar apabila terjadi osilasi frekuensi tinggi sesaat saat pengujian.</p>
  </details>
  <details>
  <summary><h3>D. Koil Keluaran Thiele (L || R) untuk Mengisolasi Beban Kapasitif</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merancang induktor keluaran kecil berparalel resistor redaman untuk memutus interaksi antara umpan balik penguat dan kapasitansi kabel speaker yang panjang.</p>
  <h4>Poin bahasan</h4>
  <p>Pengaruh beban kapasitif murni (&gt; 100 nF) terhadap pembentukan kutub tambahan dan penurunan margin fase; struktur koil Thiele (L<sub>out</sub> ≈ 1–4,7 µH dengan inti udara berparalel R<sub>damp</sub> = 4,7–10 Ω); kerugian sisipan (insertion loss) dan penurunan damping factor di 20 kHz.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Z<sub>Thiele</sub> = (jωL · R<sub>damp</sub>) / (R<sub>damp</sub> + jωL); X<sub>L</sub> = 2π·f·L.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur desain koil Thiele: (1) lilit 10–15 putaran kawat tembaga berdiameter 1,2–1,5 mm pada inti udara (tidak saturasi!) untuk mendapat 1–3 µH, (2) pasang resistor non-induktif 4,7–10 Ω (2–5 W) langsung di tengah gulungan, (3) verifikasi redaman pada 20 kHz tidak menjatuhkan respons &gt; 0,2 dB.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada 20 kHz, koil L<sub>out</sub> = 2,2 µH memiliki reaktansi hanya X<sub>L</sub> = 0,28 Ω (kehilangan level ke beban 8 Ω &lt; 0,05 dB), sedangkan pada 2 MHz reaktansinya menjadi 27,6 Ω yang didominasi oleh resistor paralel 10 Ω. Latihan: Hitung reaktansi koil 3,3 µH pada frekuensi 20 kHz dan 1 MHz.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya digunakan pada penguat linear; tidak sama dengan induktor filter demodulasi Kelas D (Bab 12) yang berukuran puluhan µH.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi jaringan Zobel (subbab C) untuk menjamin kestabilan penguat dengan kabel speaker panjang. Sumber: Self (2013); Cordell (2019).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan inti ferit kecil berarus saturasi rendah untuk koil Thiele sehingga menimbulkan distorsi harmonisa magnetik di arus puncak speaker.</p>
  </details>
  <details>
  <summary><h3>E. Margin Fase, Margin Penguatan, dan Uji Respons Gelombang Persegi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengevaluasi stabilitas loop tertutup baik secara simulasi (Bode plot) maupun praktis menggunakan uji gelombang persegi berbeban kapasitif.</p>
  <h4>Poin bahasan</h4>
  <p>Kriteria stabilitas Nyquist/Bode: margin fase PM ≥ 45°–60° dan margin penguatan GM ≥ 10 dB; kaitan bentuk dering (ringing) pada respons persegi 10 kHz dengan margin fase; uji ketahanan beban kapasitif 10 nF hingga 2,2 µF paralel beban resistif.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>PM = 180° + ∠L(jω<sub>gc</sub>) (°); GM = −20 log<sub>10</sub>|L(jω<sub>pc</sub>)| (dB); %OS = persentase overshoot transien.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur verifikasi stabilitas: (1) ukur margin fase di simulasi AC dengan beban 8 Ω paralel 100 nF, (2) suntikkan gelombang persegi 10 kHz level rendah (1–2 V<sub>pp</sub>) di perangkat nyata, (3) amati overshoot dan pastikan osilasi meredam dalam kurang dari 2 siklus tanpa osilasi berkelanjutan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Respons persegi dengan overshoot 10% menunjukkan margin fase sekitar 60° (sangat stabil), sedangkan overshoot 40% dengan dering panjang menandakan PM kritis sekitar 30°. Latihan: Jelaskan perbedaan respons persegi akibat beban kapasitif berlebih versus akibat bandwidth penguat yang terbatas.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada evaluasi stabilitas linier; pengujian THD+N dan IMD lengkap diuraikan di Bab 19.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bagian penguat Kelas AB single-ended sebelum memasuki topologi berjembatan BTL pada Bab 9. Sumber: Self (2013); Cordell (2019).</p>
  <h4>Kesalahan umum</h4>
  <p>Melakukan uji gelombang persegi amplitudo penuh (near clipping) pada frekuensi 10 kHz terlalu lama yang dapat memicu slew limiting dan merusak komponen daya atau tweeter.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Topologi Penguat Daya Berjembatan (BTL) pada Sistem Linear</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan prinsip kerja penguat Bridge-Tied Load (BTL) pada domain linear, pembuktian peningkatan daya teoretis empat kali lipat, penghapusan kapasitor kopling DC, pembatalan harmonisa genap, serta perhitungan termalnya.</p>
  <details>
  <summary><h3>A. Prinsip Operasi Bridge-Tied Load (BTL) versus Single-Ended</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana dua penguat identik yang digerakkan berlawanan fase (180°) bekerja bersama menggerakkan satu beban mengambang (floating load).</p>
  <h4>Poin bahasan</h4>
  <p>Arsitektur BTL terdiri atas penguat non-inverting (A+) dan inverting (A−); kondisi tegangan diferensial V<sub>L</sub> = V<sub>out+</sub> − V<sub>out−</sub>; kebutuhan sinyal masukan simetris berlawanan fase; persyaratan bahwa tidak ada terminal beban speaker yang boleh disambungkan ke ground.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>V<sub>L</sub> = v<sub>o1</sub> − v<sub>o2</sub> = 2 · v<sub>in</sub> · A<sub>v</sub>; Z<sub>seen</sub> = R<sub>L</sub> / 2 (impedansi efektif yang dilihat setiap penguat paruh).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penelusuran fasa: (1) masukkan +v<sub>in</sub> ke penguat A+ dan −v<sub>in</sub> ke penguat A−, (2) ketika A+ naik mendekati +V<sub>CC</sub>, A− turun mendekati 0 (atau −V<sub>CC</sub>), (3) perhatikan arus mengalir bolak-balik melintasi speaker tanpa membutuhkan referensi ground di sisi beban.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada suplai tunggal mobil 12 V (tanpa konverter DC-DC), satu penguat single-ended hanya memberi ayunan sekitar 6 V<sub>pk</sub>; mode BTL menggandakannya menjadi sekitar 11–12 V<sub>pk</sub> melintasi speaker 4 Ω. Latihan: Gambarkan skema blok BTL lengkap dengan pembalik fase masukan berpenguatan −1.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada BTL linear; BTL khusus Kelas D (dengan modulasi AD/BD) dikaji terpisah pada Bab 11 dan 13.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas struktur Kelas AB (Bab 6–8) untuk aplikasi tegangan suplai rendah seperti audio otomotif. Sumber: Sedra et al. (2020), Bab 12; Self (2013).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghubungkan terminal negatif keluaran speaker BTL ke ground sasis (misal saat menyambungkan ground probe osiloskop biasa!), yang langsung menghung-singkatkan separuh penguat.</p>
  </details>
  <details>
  <summary><h3>B. Penggandaan Ayunan Tegangan dan Daya Teoretis Empat Kali Lipat</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa pada tegangan suplai dan beban yang sama, konfigurasi BTL mampu mengirim hingga empat kali daya dibandingkan konfigurasi single-ended.</p>
  <h4>Poin bahasan</h4>
  <p>Hubungan kuadratis P = V<sub>rms</sub><sup>2</sup> / R<sub>L</sub>; koreksi riil akibat drop saturasi ganda (2× V<sub>CE(sat)</sub> atau 2× V<sub>drop</sub>) dan pembatasan kapasitas arus beban efektif R<sub>L</sub>/2; perbandingan daya ideal vs riil pada suplai 12 V dan ±20 V.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>P<sub>BTL(ideal)</sub> = (2·V<sub>m</sub>)<sup>2</sup> / (2·R<sub>L</sub>) = 4 · P<sub>SE(ideal)</sub>; P<sub>BTL(real)</sub> = [2·(V<sub>CC</sub>/2 − V<sub>sat</sub>)]<sup>2</sup> / (2·R<sub>L</sub>) (untuk suplai tunggal V<sub>CC</sub>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah perhitungan daya BTL riil: (1) tentukan tegangan suplai bersih dan total drop saturasi kedua paruh penguat, (2) hitung ayunan tegangan puncak diferensial V<sub>m(BTL)</sub>, (3) substitusikan ke P<sub>L</sub> = V<sub>m(BTL)</sub><sup>2</sup> / (2·R<sub>L</sub>).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada suplai tunggal 14,4 V otomotif dan speaker 4 Ω, penguat single-ended hanya sanggup memberi ~4–5 W RMS (V<sub>sat</sub> = 1,2 V), sedangkan mode BTL menghasilkan ~18 W RMS kontinu (hampir 4 kali lipat). Latihan: Hitung daya BTL untuk suplai simetris ±25 V dengan beban 8 Ω jika V<sub>sat</sub> = 2 V per penguat.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku jika catu daya dan transistor output sanggup memasok arus dua kali lipat dari arus single-ended.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara kuantitatif mengapa IC penguat audio mobil hampir seluruhnya memakai arsitektur BTL. Sumber: Sedra et al. (2020), Bab 12; Self (2013).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengklaim daya BTL selalu tepat 4× lipat bahkan ketika suplai daya mengalami sag (penurunan tegangan) akibat impedansi trafo atau kemampuan arus kurang.</p>
  </details>
  <details>
  <summary><h3>C. Penghapusan Kapasitor Kopling Output pada Suplai Tunggal</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis keuntungan teknis eliminasi kapasitor elektrolit besar pada terminal keluaran speaker di sistem catu daya tunggal.</p>
  <h4>Poin bahasan</h4>
  <p>Bias DC midpoint (V<sub>CC</sub>/2) pada kedua terminal keluaran BTL; tegangan DC diferensial nol melintasi beban; dampak penghapusan kapasitor kopling terhadap respons frekuensi bass rendah, ukuran PCB, pergeseran fase rendah, dan biaya produksi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>V<sub>out+(DC)</sub> = V<sub>out−(DC)</sub> = V<sub>CC</sub> / 2; V<sub>DC(load)</sub> = |V<sub>out+(DC)</sub> − V<sub>out−(DC)</sub>| ≈ 0 mV.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur verifikasi titik bias BTL: (1) ukur tegangan DC masing-masing kaki output terhadap ground (wajib mendekati V<sub>CC</sub>/2), (2) ukur selisih DC langsung antar dua kaki output (wajib &lt; 20–50 mV untuk keamanan speaker), (3) pastikan kedua penguat aktif serentak untuk menekan bunyi 'pop' saat dinyalakan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Penguat single-ended 12 V / 4 Ω memerlukan kapasitor kopling 2200 µF–4700 µF untuk menjaga f<sub>L</sub> &lt; 18 Hz; mode BTL menghapus komponen ini sepenuhnya dan merespons hingga frekuensi mendekati DC. Latihan: Sebutkan akibat pada kumparan suara speaker bila satu resistor bias midpoint mengalami kerusakan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menghilangkan kebutuhan kapasitor kopling masukan kecil di depan stage pre-driver bila diperlukan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi solusi atas keterbatasan kapasitor kopling arus tinggi yang dibahas di Bab 3D dan Bab 5F. Sumber: Sedra et al. (2020), Bab 12; Self (2013).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap mode BTL bebas dari bahaya DC offset speaker jika salah satu penguat mengalami kerusakan terbuka atau hubung singkat.</p>
  </details>
  <details>
  <summary><h3>D. Pembatalan Offset Mode Bersama dan Harmonisa Orde Genap</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis bagaimana simetri diferensial BTL secara otomatis membatalkan komponen derau mode bersama, ripple catu daya, dan harmonisa orde genap.</p>
  <h4>Poin bahasan</h4>
  <p>Sifat penolakan sinyal sama (common-mode rejection) antar dua terminal beban; mekanisme penguatan harmonisa ke-2 yang sefase di kedua cabang sehingga saling meniadakan; penekanan hum catu daya 50/100 Hz; sensitivitas terhadap ketidakcocokan gain antara penguat A+ dan A−.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>ΔA<sub>v</sub> = |A<sub>v+</sub> − A<sub>v−</sub>|; CMRR<sub>BTL</sub> = rasio penolakan mode bersama antara dua kanal penguat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah evaluasi simetri: (1) ukur gain AC kedua kanal menggunakan resistor presisi toleransi 0,1%–1%, (2) perhatikan bahwa ketidaksimetrisan gain 1% masih meloloskan sekitar 1% derau ripple catu daya ke speaker, (3) evaluasi spektrum FFT harmonisa ke-2 versus ke-3.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika kedua paruh penguat masing-masing membangkitkan harmonisa ke-2 sebesar 0,2% dengan fase yang seragam terhadap suplai, pembatalan BTL dengan gain matching 1% menekannya hingga mendekati 0,002% di beban. Latihan: Jelaskan mengapa harmonisa orde ganjil (H<sub>3</sub>, H<sub>5</sub>) justru tidak dibatalkan oleh topologi BTL.</p>
  <h4>Batas Cakupan</h4>
  <p>Bergantung pada pencocokan komponen pasif dan karakteristik perangkat aktif kedua sisi.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi kajian metrik THD+N Bab 1C dan mengantar ke BTL mode switching pada Bab 11 &amp; 13. Sumber: Sedra et al. (2020), Bab 12; Self (2013).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan resistor toleransi 5% pada jaringan umpan balik A+ dan A− sehingga membatalkan keuntungan penolakan ripple mode bersama BTL.</p>
  </details>
  <details>
  <summary><h3>E. Disipasi Daya dan Pembatasan Impedansi Beban Minimum pada BTL</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung beban arus dan disipasi termal total yang dialami tiap paruh penguat saat mengemudikan speaker dalam mode BTL.</p>
  <h4>Poin bahasan</h4>
  <p>Fenomena tiap penguat 'melihat' impedansi beban efektif separuh (R<sub>L</sub>/2); implikasi beban BTL 4 Ω setara dengan beban single-ended 2 Ω per kanal; perhitungan panas total dua kanal (P<sub>D(BTL)</sub>); penyesuaian kapasitas heat sink.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>I<sub>pk(BTL)</sub> = V<sub>m(BTL)</sub> / R<sub>L</sub>; P<sub>D(max,total,BTL)</sub> = 2 × [2·(V<sub>CC</sub>/2)<sup>2</sup> / (π<sup>2</sup>·(R<sub>L</sub>/2))] untuk suplai tunggal atau 4× lebih besar dari SE.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah cek termal BTL: (1) pastikan spesifikasi stabilitas beban tunggal penguat sanggup menangani R<sub>L</sub>/2, (2) hitung disipasi terburuk pada 40,5% daya penuh BTL untuk Kelas AB, (3) verifikasi heatsink mencukupi beban total kedua paruh penguat sekaligus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dua penguat 50 W/4 Ω yang masing-masing sanggup menangani beban 4 Ω aman dijembatani ke beban 8 Ω (masing-masing melihat 4 Ω, daya total 100 W), tetapi dilarang dijembatani ke beban 4 Ω jika kanal tunggal tidak sanggup menangani 2 Ω. Latihan: Hitung disipasi panas maksimum total BTL pada suplai ±20 V ke beban 8 Ω.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada batasan arus dan disipasi Kelas AB BTL; termal heatsink diuraikan rinci di Bab 14–15.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bagian penguat linear (Bab 3–9) sebelum beralih ke revolusi efisiensi Kelas D di Bab 10. Sumber: Sedra et al. (2020), Bab 12; Self (2013).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghubungkan beban 2 Ω ke penguat BTL yang hanya terspesifikasi minimum 4 Ω/kanal, memicu arus berlebih dan kegagalan termal seketika.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Penguat Daya Kelas D: Prinsip Switching dan Modulasi PWM</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjadi pintu masuk ke penguat daya switching Kelas D, menjelaskan mengapa efisiensi dapat melampaui 90%, membedah modulasi PWM carrier alami dan sampling seragam, skema AD versus BD, arsitektur self-oscillating (SOPWM), serta sumber kerugian konduksi dan switching.</p>
  <details>
  <summary><h3>A. Prinsip Switching dan Alasan Efisiensi Melampaui 90%</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan secara fisik mengapa mengoperasikan transistor hanya sebagai saklar penuh (ON/OFF) menekan disipasi daya secara drastis dibandingkan operasi linear.</p>
  <h4>Poin bahasan</h4>
  <p>Model saklar ideal (V·I = 0 di kedua kondisi ON dan OFF); perbandingan kurva efisiensi terhadap daya keluaran antara Kelas A, AB, dan D; efisiensi tipikal 85%–95% pada penguat Kelas D modern; dampak drastis terhadap pengurangan ukuran heat sink dan daya baterai.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>p<sub>D</sub>(t) = v<sub>DS</sub>(t) · i<sub>D</sub>(t); η<sub>D</sub> = P<sub>L</sub> / (P<sub>L</sub> + P<sub>cond</sub> + P<sub>sw</sub> + P<sub>gate</sub> + P<sub>core</sub>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pembandingan efisiensi: (1) hitung daya rugi saat ON sebagai I<sub>rms</sub><sup>2</sup>·R<sub>DS(on)</sub> (bukan V·I besar!), (2) hitung rugi saat transisi switching sebagai fungsi f<sub>sw</sub>, (3) evaluasi kurva efisiensi di 10%, 30%, dan 100% daya keluaran.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mengalirkan 5 A<sub>rms</sub> ke beban 4 Ω (100 W) melalui saklar MOSFET dengan R<sub>DS(on)</sub> = 30 mΩ hanya menghasilkan rugi konduksi 0,75 W per kanal aktif—jauh di bawah disipasi Kelas AB yang bisa melebihi 40 W. Latihan: Jelaskan mengapa penguat Kelas D efisiensi 90% tetap tidak mencapai 100% meski MOSFET sudah sangat ideal.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada prinsip dasar energi pensaklaran; detail MOSFET dan gate driver dibahas di Bab 11.</p>
  <h4>Keterkaitan</h4>
  <p>Menandai lompatan konseptual dari linear (Bab 3–9) ke switching di sisa paruh kedua buku. Sumber: Texas Instruments (2015), SLOA119B; Infineon (2013), AN-1138; Rashid (2011), Bab 11.8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap efisiensi Kelas D tetap 90% pada daya keluaran sangat rendah (misal 0,1 W), padahal kerugian quiescent switching (gate charge + ripple induktor) mendominasi di daya mikro.</p>
  </details>
  <details>
  <summary><h3>B. Modulasi Lebar Pulsa (PWM): Natural Sampling versus Uniform Sampling</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan mekanisme pembangkitan pulsa PWM analog (carrier segitiga) dengan PWM digital (uniform sampling) terhadap distorsi harmonisa pita audio.</p>
  <h4>Poin bahasan</h4>
  <p>Perbandingan sinyal audio analog terhadap gelombang pembawa segitiga linier (natural sampling); efek Nyquist dan pemilihan frekuensi carrier f<sub>sw</sub> tipikal 250 kHz–1,2 MHz (≥ 10×–20× f<sub>max</sub> audio); spektrum Bessel dan sideband harmonisa carrier; munculnya distorsi harmonisa pada uniform sampling digital tanpa pra-koreksi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>D(t) = 0,5 + 0,5·M·sin(ω<sub>s</sub>t); M = indeks modulasi (0 ≤ M ≤ 1); f<sub>sw</sub> = frekuensi gelombang pembawa (kHz).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur analisis PWM: (1) tetapkan frekuensi carrier f<sub>sw</sub> agar jauh melampaui 20 kHz guna menyederhanakan desain filter LC, (2) batasi indeks modulasi M<sub>max</sub> ≤ 0,95 untuk menghindari pulse dropping dan clipping tajam, (3) periksa linearitas generator segitiga agar tidak menyuntikkan harmonisa awal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan f<sub>sw</sub> = 400 kHz dan sinyal audio 20 kHz, terdapat rasio 20:1 sehingga filter orde dua berpotongan 35 kHz mampu meredam pembawa secara signifikan. Latihan: Hitung lebar pulsa minimum (dalam nanodetik) pada f<sub>sw</sub> = 500 kHz jika indeks modulasi mencapai M = 0,95.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada modulasi PWM; tidak membahas modulasi sigma-delta bitstream orde tinggi secara mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat bagi skema modulasi AD/BD (subbab C) dan filter demodulasi LC (Bab 12). Sumber: Texas Instruments (2015), SLOA119B; Infineon (2013), AN-1138; Rashid (2011), Bab 11.8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan gelombang pembawa gigi gergaji (trailing-edge) tanpa memperhatikan kenaikan distorsi sideband dibandingkan segitiga simetris (double-sided modulation).</p>
  </details>
  <details>
  <summary><h3>C. Skema Modulasi AD (2-Level Bipolar) versus BD (3-Level Ternary)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan pola pensaklaran pada tahap full-bridge/BTL antara modulasi AD tradisional (bipolar) dan modulasi BD modern (ternary/filterless) mengacu Texas Instruments SLOA119B.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi modulasi AD: kedua setengah jembatan berlawanan fase (VO1 = −VO2), menghasilkan dua level tegangan diferensial (+V<sub>bus</sub>, −V<sub>bus</sub>) dan duty cycle 50% saat idle; definisi modulasi BD: saat idle tegangan diferensial nol (0 V), tiga level tegangan (+V<sub>bus</sub>, 0, −V<sub>bus</sub>); penghematan arus ripple dan kerugian inti induktor pada BD.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>V<sub>diff(AD)</sub> ∈ {−V<sub>bus</sub>, +V<sub>bus</sub>}; V<sub>diff(BD)</sub> ∈ {−V<sub>bus</sub>, 0, +V<sub>bus</sub>}; f<sub>eff(BD)</sub> = 2 · f<sub>sw</sub> (frekuensi ripple efektif pada beban).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah seleksi modulasi: (1) jika sistem memakai single-ended half-bridge, gunakan modulasi AD; (2) jika sistem memakai full-bridge BTL untuk audio portabel/baterai, utamakan modulasi BD guna memangkas rugi idle dan memungkinkan operasi filterless (TI SLOA119B).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada kondisi diam (tanpa musik), modulasi AD tetap memaksa arus riak bolak-balik mengalir penuh melintasi induktor dan filter, sedangkan modulasi BD membuat tegangan diferensial pada speaker tepat 0 V sehingga arus idle hampir nol. Latihan: Gambarkan jejak pulsa VO1, VO2, dan VO1−VO2 untuk sinyal sinus positif kecil pada modulasi BD.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup AD dan BD standar (serta catatan singkat 1SPW); tidak membahas modulasi multiphase industri daya tinggi.</p>
  <h4>Keterkaitan</h4>
  <p>Mengacu langsung pada Texas Instruments SLOA119B dan menjadi dasar perancangan filter LC (Bab 12) serta filterless (Bab 13). Sumber: Texas Instruments (2015), SLOA119B; Infineon (2013), AN-1138; Rashid (2011), Bab 11.8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan konfigurasi filter LC mode AD tanpa penyesuaian mode bersama ketika berpindah ke IC penguat Kelas D bermodulasi BD.</p>
  </details>
  <details>
  <summary><h3>D. Penguat Self-Oscillating (SOPWM / Histeresis / UcD)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis arsitektur modulator osilasi mandiri (self-oscillating PWM) yang tidak membutuhkan generator segitiga eksternal seperti pada desain IRS2092(S) dan UcD.</p>
  <h4>Poin bahasan</h4>
  <p>Prinsip osilasi terumpan-balik fase (loop delay dan histeresis) menggunakan komparator dan integrator/OTA (mengacu Infineon AN-1138); sifat umpan balik inheren yang otomatis menekan PSRR rendah dan kesalahan non-linearitas rail; ketergantungan frekuensi switching terhadap indeks modulasi (f<sub>sw</sub> turun saat daya puncak).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>f<sub>sw(inst)</sub> = f<sub>0</sub> · (1 − M<sup>2</sup>); T<sub>delay</sub> = total penundaan propagasi loop (ns).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur desain dasar SOPWM (AN-1138): (1) tetapkan penguatan audio loop tertutup R<sub>FB</sub>/R<sub>IN</sub>, (2) rancang pergeseran fase loop agar memotong 180° tepat di frekuensi carrier idle yang diinginkan (misal 400 kHz), (3) verifikasi bahwa f<sub>sw</sub> minimum saat ayunan maksimum tetap jauh di atas pita audio (&gt; 100 kHz).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Penguat IRS2092(S) dengan frekuensi idle 400 kHz akan mengalami penurunan frekuensi switching hingga sekitar 100–150 kHz ketika diuji pada modulasi M = 0,85, tetapi tetap berada di atas jangkauan pendengaran. Latihan: Jelaskan mengapa pada amplifier stereo self-oscillating berpotensi muncul bunyi 'beat note' (heterodyne) jika kedua kanal tidak disinkronkan.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada prinsip fungsional dan trade-off frekuensi; detail desain jaringan kompensasi OTA spesifik vendor dibahas dari datasheet.</p>
  <h4>Keterkaitan</h4>
  <p>Memberikan alternatif topologi modulator terhadap PWM carrier tetap di subbab B. Sumber: Texas Instruments (2015), SLOA119B; Infineon (2013), AN-1138; Rashid (2011), Bab 11.8.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan frekuensi switching idle SOPWM terlalu rendah sehingga saat musik mendekati clipping, frekuensi carrier jatuh ke pita audio (&lt; 30 kHz) dan memicu osilasi terdengar.</p>
  </details>
  <details>
  <summary><h3>E. Non-Linearitas Switching dan Dampak Waktu Mati (Dead-Time)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengevaluasi mekanisme distorsi utama pada tahap daya Kelas D akibat keharusan penyisipan waktu mati (dead-time) antar saklar tinggi dan rendah.</p>
  <h4>Poin bahasan</h4>
  <p>Alasan perlunya dead-time (10–50 ns) untuk mencegah shoot-through; pergeseran tegangan rata-rata yang bergantung pada arah arus beban (diode body clamping); kemunculan distorsi harmonisa ganjil mirip crossover; hubungan linear antara lebar dead-time, f<sub>sw</sub>, dan THD.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>ΔV<sub>err</sub> = ± V<sub>bus</sub> · (t<sub>dead</sub> · f<sub>sw</sub>); THD<sub>dead</sub> ≈ (4/π) · (V<sub>bus</sub>·t<sub>dead</sub>·f<sub>sw</sub>) / V<sub>m</sub>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kuantifikasi error dead-time: (1) ketahui tegangan bus V<sub>bus</sub>, waktu mati t<sub>dead</sub>, dan f<sub>sw</sub>, (2) hitung persentase siklus yang hilang t<sub>dead</sub>·f<sub>sw</sub>, (3) terapkan umpan balik global (sebelum atau sesudah filter LC) untuk menekan distorsi dead-time tersebut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada f<sub>sw</sub> = 400 kHz (periode 2,5 µs) dan V<sub>bus</sub> = 50 V, waktu mati t<sub>dead</sub> = 40 ns menyumbang kehilangan rasio 1,6%, menghasilkan lompatan error tegangan sekitar ±0,8 V di persimpangan nol arus. Latihan: Hitung persentase kesalahan bila frekuensi switching digandakan menjadi 800 kHz dengan t<sub>dead</sub> tetap 40 ns.</p>
  <h4>Batas Cakupan</h4>
  <p>Belum memperhitungkan kompensasi prediktif dead-time digital tingkat lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani modulasi PWM ideal ke perancangan gate driver riil pada Bab 11. Sumber: Texas Instruments (2015), SLOA119B; Infineon (2013), AN-1138; Rashid (2011), Bab 11.8.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengurangi dead-time secara membabi buta untuk menurunkan THD tanpa memeriksa waktu tunda mematikan MOSFET (t<sub>d(off)</sub>), sehingga langsung memicu hubung singkat lintas rel (shoot-through).</p>
  </details>
  <details>
  <summary><h3>F. Analisis Kerugian Daya Kelas D: Konduksi vs Switching</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memecah anggaran disipasi daya penguat Kelas D ke dalam empat komponen utama guna menentukan titik optimal frekuensi pensaklaran f<sub>sw</sub>.</p>
  <h4>Poin bahasan</h4>
  <p>Rugi konduksi R<sub>DS(on)</sub> (independen terhadap f<sub>sw</sub>); rugi transisi switching overlap tegangan-arus (sebanding f<sub>sw</sub>); rugi pengisian kapasitansi output C<sub>oss</sub> dan muatan gerbang Q<sub>g</sub> (sebanding f<sub>sw</sub>); rugi pemulihan balik dioda tubuh (Q<sub>rr</sub>); rugi tembaga dan inti induktor.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>P<sub>sw</sub> ≈ 0,5 · V<sub>bus</sub> · I<sub>L</sub> · (t<sub>r</sub> + t<sub>f</sub>) · f<sub>sw</sub>; P<sub>Coss</sub> = 0,5 · C<sub>oss</sub> · V<sub>bus</sub><sup>2</sup> · f<sub>sw</sub>; P<sub>gate</sub> = V<sub>CC</sub> · Q<sub>g</sub> · f<sub>sw</sub>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur optimasi f<sub>sw</sub>: (1) hitung total rugi MOSFET sebagai fungsi f<sub>sw</sub> pada daya penuh, (2) amati kurva ukuran dan rugi induktor LC yang menurun saat f<sub>sw</sub> naik, (3) pilih titik temu (biasanya 350–600 kHz untuk silikon modern) yang meminimalkan rugi total dan suhu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah MOSFET pada V<sub>bus</sub> = 40 V, I<sub>L</sub> = 4 A, (t<sub>r</sub>+t<sub>f</sub>) = 20 ns, dan f<sub>sw</sub> = 400 kHz mengalami rugi overlap switching P<sub>sw</sub> = 0,5 × 40 × 4 × 20×10<sup>−9</sup> × 4×10<sup>5</sup> = 0,64 W per MOSFET. Latihan: Hitung kerugian P<sub>Coss</sub> bila C<sub>oss</sub> = 250 pF pada kondisi bus dan frekuensi yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada MOSFET silikon; perangkat GaN memiliki Q<sub>rr</sub> ≈ 0 sehingga menggeser titik optimal f<sub>sw</sub> lebih tinggi (lihat Bab 20E).</p>
  <h4>Keterkaitan</h4>
  <p>Menyediakan data P<sub>D</sub> total Kelas D untuk pemodelan termal Bab 14. Sumber: Texas Instruments (2015), SLOA119B; Infineon (2013), AN-1138; Rashid (2011), Bab 11.8.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih frekuensi switching setinggi mungkin (misal 1,2 MHz) hanya agar induktor menjadi mungil tanpa menyadari rugi switching melonjak dan membuat penguat butuh heatsink besar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Tahap Output Half-Bridge, Full-Bridge, dan Gate Driver Kelas D</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah perancangan perangkat keras tahap daya Kelas D: pemilihan arsitektur half-bridge vs full-bridge, rangkaian bootstrap sisi tinggi, resistor gerbang R_G, pengendalian shoot-through dan dead-time, rugi pemulihan dioda tubuh, serta proteksi OCP pada IC driver seperti IRS2092(S).</p>
  <details>
  <summary><h3>A. Half-Bridge Suplai Ganda versus Full-Bridge (BTL) Suplai Tunggal</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan kebutuhan suplai daya, potensi fenomena bus pumping, dan jumlah komponen pasif antara topologi half-bridge dan full-bridge Kelas D.</p>
  <h4>Poin bahasan</h4>
  <p>Struktur half-bridge (2 MOSFET, suplai simetris ±V<sub>bus</sub>); fenomena bus pumping pada frekuensi rendah (&lt; 60 Hz) di half-bridge di mana energi speaker dikembalikan ke kapasitor suplai yang berlawanan polaritas; arsitektur full-bridge/BTL (4 MOSFET, suplai tunggal +V<sub>bus</sub>) yang meniadakan bus pumping sepenuhnya (Infineon AN-1198).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>ΔV<sub>pump</sub> = kenaikan tegangan rel akibat aliran balik arus induktor; N<sub>SW</sub> = jumlah saklar MOSFET per kanal audio.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah seleksi arsitektur: (1) untuk subwoofer berdaya besar dengan frekuensi rendah, utamakan full-bridge BTL atau suplai ganda dengan kapasitor reservoir besar/sinkronisasi fase berlawanan antar-kanal (AN-1198); (2) untuk penguat stereo half-bridge, balik fase salah satu kanal masukan dan balik polaritas kabel speakernya agar energi balik saling meniadakan di rel suplai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada half-bridge ±50 V yang mendorong nada bass 30 Hz ke beban 4 Ω, energi balik dapat menaikkan tegangan rel suplai hingga &gt; 60 V bila kapasitor bank terlalu kecil, memicu proteksi OVP atau kerusakan kapasitor. Latihan: Jelaskan mengapa membalik polaritas satu kanal stereo pada half-bridge secara efektif menghilangkan bus pumping untuk sinyal mono bass.</p>
  <h4>Batas Cakupan</h4>
  <p>Khusus untuk penguat Kelas D; perbandingan BTL linear telah dibahas pada Bab 9.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan konsep modulasi AD/BD Bab 10C ke implementasi saklar fisik. Sumber: Infineon (2013), AN-1138 &amp; AN-1198.</p>
  <h4>Kesalahan umum</h4>
  <p>Mendesain subwoofer Kelas D half-bridge satu kanal tanpa memperhitungkan kapasitas serapan energi kapasitor suplai terhadap fenomena bus pumping.</p>
  </details>
  <details>
  <summary><h3>B. Rangkaian Bootstrap untuk MOSFET Sisi Tinggi (High-Side)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merancang kapasitor bootstrap C<sub>BS</sub> dan dioda bootstrap D<sub>BS</sub> agar gerbang MOSFET N-channel sisi tinggi tetap memperoleh tegangan V<sub>GS</sub> stabil.</p>
  <h4>Poin bahasan</h4>
  <p>Alasan industri memakai pasangan N-CH/N-CH ketimbang N-CH/P-CH (mobilitas elektron, R<sub>DS(on)</sub>, harga); fungsi mengambang pin V<sub>B</sub>–V<sub>S</sub>; pemilihan dioda ultra-fast low-leakage; perhitungan ukuran C<sub>BS</sub> terhadap Q<sub>g</sub>, kebocoran arus, dan siklus kerja maksimum.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>C<sub>BS</sub> ≥ Q<sub>total</sub> / ΔV<sub>BS</sub>; Q<sub>total</sub> = Q<sub>g</sub> + I<sub>QBS</sub>·T<sub>on(max)</sub> + Q<sub>ls</sub>; V<sub>BS</sub> = tegangan suplai driver mengambang (V).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur desain bootstrap: (1) tetapkan jatuh tegangan riak yang diizinkan ΔV<sub>BS</sub> ≤ 0,5 V selama pulsa ON terlama, (2) jumlahkan muatan gerbang Q<sub>g</sub> dan muatan statis driver selama durasi pulsa maksimum pada frekuensi modulasi rendah, (3) pilih kapasitor keramik X7R bertegangan rating minimal 2× V<sub>CC</sub> dan dioda recovery cepat rating &gt; V<sub>bus</sub>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan Q<sub>g</sub> = 35 nC, arus quiescent floating driver 150 µA, durasi ON terlama 5 µs, dan ΔV<sub>BS</sub> = 0,2 V, muatan total sekitar 36 nC sehingga C<sub>BS</sub> minimum ≈ 0,18 µF (praktis digunakan 1 µF hingga 10 µF paralel 100 nF X7R). Latihan: Sebutkan akibat pada operasi penguat apabila siklus kerja dipaksa 100% DC pada sisi tinggi tanpa sirkuit refresh.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada rangkaian bootstrap driver terintegrasi; tidak membahas catu daya terisolasi transformator pulsa untuk daya megawatt.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan parameter Q<sub>g</sub> yang dihitung di Bab 2D. Sumber: Infineon (2013), AN-1138 &amp; AN-1198.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang dioda penyearah lambat (seperti 1N4007) sebagai dioda bootstrap pada switching 400 kHz, sehingga arus bocor balik merusak pin driver atau memicu UVLO.</p>
  </details>
  <details>
  <summary><h3>C. Pemilihan Resistor Gerbang (RG) dan Pengendalian dV/dt</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan nilai resistor gerbang R<sub>G</sub> yang optimal untuk menyeimbangkan kecepatan switching (efisiensi) terhadap lonjakan dering (EMI dan overshoot V<sub>DS</sub>).</p>
  <h4>Poin bahasan</h4>
  <p>Interaksi R<sub>G</sub> dengan kapasitansi masukan C<sub>iss</sub> dan induktansi parasitik jalur PCB L<sub>g</sub>; teknik asimetris R<sub>G(on)</sub> vs R<sub>G(off)</sub> memakai dioda paralel antiparalel agar mati lebih cepat daripada menyala; pengendalian laju dV/dt untuk menekan dering EMI dan pemicuan palsu Miller (false turn-on).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>I<sub>G(peak)</sub> = (V<sub>drv</sub> − V<sub>plat</sub>) / (R<sub>G(ext)</sub> + R<sub>G(int)</sub>); t<sub>sw</sub> ≈ Q<sub>gd</sub> / I<sub>G(peak)</sub>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur penentuan R<sub>G</sub>: (1) mulai dari R<sub>G</sub> tipikal 10 Ω–22 Ω, (2) ukur overshoot V<sub>DS</sub> di simpul switch dengan probe osiloskop ground spring pendek, (3) jika overshoot melampaui 85% rating V<sub>DSS</sub> naikkan R<sub>G</sub>; jika waktu transisi terlalu lambat dan MOSFET panas turunkan R<sub>G</sub> secara bertahap.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan V<sub>drv</sub> = 12 V, tegangan plateau Miller V<sub>plat</sub> = 4,5 V, R<sub>G(int)</sub> = 2 Ω, dan R<sub>G(ext)</sub> = 13 Ω, arus puncak saat plateau mencapai 7,5 V / 15 Ω = 0,5 A. Untuk Q<sub>gd</sub> = 10 nC, waktu transisi tegangan ≈ 20 ns. Latihan: Gambarkan konfigurasi R<sub>G(on)</sub> dan R<sub>G(off)</sub> terpisah menggunakan satu dioda Schottky.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada driver tegangan CMOS/totem-pole standar; driver arus konstan tidak diuraikan.</p>
  <h4>Keterkaitan</h4>
  <p>Memengaruhi langsung rugi switching Bab 10F dan tingkat emisi EMI pada Bab 18. Sumber: Infineon (2013), AN-1138 &amp; AN-1198.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai R<sub>G</sub> = 0 Ω untuk mengejar switching tercepat tanpa menyadari lonjakan L·di/dt dapat menembus tegangan maksimum MOSFET dan menggagalkan uji EMC.</p>
  </details>
  <details>
  <summary><h3>D. Pencegahan Shoot-Through dan Penentuan Dead-Time Optimal</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung margin waktu mati (dead-time) minimum yang aman terhadap variasi suhu dan toleransi waktu tunda antar-perangkat guna mencegah konduksi silang.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi shoot-through (cross-conduction) langsung dari +V<sub>bus</sub> ke −V<sub>bus</sub>/GND; perbandingan waktu mati mati t<sub>d(off)</sub> + t<sub>f</sub> terhadap t<sub>d(on)</sub>; dampak suhu tinggi yang memperpanjang waktu tunda mati BJT/MOSFET; pengaturan pin DT pada IC seperti IRS2092(S).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>t<sub>dead(min)</sub> = [t<sub>d(off,max)</sub> + t<sub>f(max)</sub>] − t<sub>d(on,min)</sub> + margin (10–20 ns).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur penetapan dead-time: (1) baca nilai maksimum t<sub>d(off)</sub> dan t<sub>f</sub> serta minimum t<sub>d(on)</sub> dari datasheet MOSFET pada arus beban terburuk, (2) tambahkan deviasi propagasi IC driver (Δt<sub>pd</sub>), (3) tambahkan margin keamanan 10–15 ns, (4) verifikasi di osiloskop bahwa tidak ada lonjakan arus suplai saat transisi switching.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika MOSFET memiliki t<sub>d(off)</sub> = 35 ns, t<sub>f</sub> = 15 ns, t<sub>d(on)</sub> = 15 ns, dan driver memiliki skew maksimum 5 ns, maka dead-time aman minimum adalah (35+15)−15+5+10 = 50 ns. Latihan: Evaluasi apakah pengurangan dead-time dari 45 ns menjadi 25 ns aman bila hanya mengandalkan nilai tipikal datasheet.</p>
  <h4>Batas Cakupan</h4>
  <p>Mengacu pada dead-time analog berbasis resistor atau pin IC; algoritma adaptif prediktif digital berada di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi analisis distorsi dead-time Bab 10E dengan aspek keamanan fisik saklar. Sumber: Infineon (2013), AN-1138 &amp; AN-1198.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai 'typical' bukan 'maximum' pada lembar data untuk t<sub>d(off)</sub> saat menghitung dead-time, menyebabkan shoot-through pada suhu panas atau batch komponen lain.</p>
  </details>
  <details>
  <summary><h3>E. Dioda Tubuh (Body Diode) dan Rugi Reverse Recovery (Qrr)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengkalkulasi kerugian daya dan lonjakan arus akibat pemulihan balik dioda tubuh intrinsik MOSFET selama periode dead-time.</p>
  <h4>Poin bahasan</h4>
  <p>Jalur arus induktif bebas (freewheeling) melalui dioda tubuh saat kedua saklar mati; muatan tersimpan minoritas Q<sub>rr</sub> yang harus disapu saat saklar lawan menyala; rumus rugi pemulihan balik P<sub>rr</sub> = Q<sub>rr</sub>·V<sub>bus</sub>·f<sub>sw</sub>; penggunaan dioda Schottky paralel eksternal (bila relevan).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>P<sub>rr</sub> = Q<sub>rr</sub> · V<sub>bus</sub> · f<sub>sw</sub> (W); P<sub>diode</sub> = V<sub>F</sub> · I<sub>L</sub> · t<sub>dead</sub> · f<sub>sw</sub> (W).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah mitigasi rugi Q<sub>rr</sub>: (1) pilih MOSFET audio digital generasi baru dengan nilai Q<sub>rr</sub> dan t<sub>rr</sub> rendah, (2) jaga waktu mati t<sub>dead</sub> sesingkat mungkin secara aman agar dioda tubuh tidak menghantar lama, (3) evaluasi lonjakan dering saat pemulihan balik keras (snappy recovery).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada V<sub>bus</sub> = 50 V, f<sub>sw</sub> = 400 kHz, dan MOSFET dengan Q<sub>rr</sub> = 80 nC, rugi reverse recovery mencapai P<sub>rr</sub> = 80×10<sup>−9</sup> × 50 × 4×10<sup>5</sup> = 1,6 W per pasangan switching. Latihan: Hitung pengurangan rugi P<sub>rr</sub> apabila mengganti MOSFET ke tipe dengan Q<sub>rr</sub> = 22 nC.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada MOSFET silikon; dioda Schottky paralel kadang menambah kapasitansi parasitik C<sub>oss</sub> sehingga harus ditimbang ulang.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi rincian anggaran rugi switching pada Bab 10F. Sumber: Infineon (2013), AN-1138 &amp; AN-1198.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambahkan dioda Schottky eksternal berarus besar dengan kapasitansi tinggi di paralel MOSFET tanpa mengecek apakah kenaikan rugi C<sub>oss</sub> malah lebih besar dari penghematan Q<sub>rr</sub>.</p>
  </details>
  <details>
  <summary><h3>F. Proteksi Arus Lebih (OCP) pada IC Gate Driver Kelas D</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendesain ambang deteksi arus lebih berbasis resistansi kanal R<sub>DS(on)</sub> (lossless current sensing) seperti pada Infineon IRS2092(S) (AN-1138).</p>
  <h4>Poin bahasan</h4>
  <p>Prinsip pengukuran jatuh tegangan V<sub>DS</sub> saat MOSFET ON menggunakan pin CSH/CSL (tanpa resistor shunt daya besar!); koreksi otomatis atau margin terhadap kenaikan R<sub>DS(on)</sub> akibat suhu T<sub>J</sub>; perilaku latch shutdown dan auto-reset via kapasitor pin CSD (mengacu AN-1138).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>I<sub>OCP</sub> = V<sub>OC(set)</sub> / R<sub>DS(on)</sub>(T<sub>J</sub>); t<sub>reset</sub> = durasi pengosongan kapasitor C<sub>CSD</sub>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah desain OCP (AN-1138): (1) tentukan arus puncak beban maksimum normal (misal 10 A) dan tetapkan ambang OCP di 1,3×–1,5× (misal 14 A), (2) gunakan nilai R<sub>DS(on)</sub> pada T<sub>J</sub> = 100°C agar tidak terjadi false triggering saat penguat panas, (3) hitung resistor pembagi OCSET untuk mendapatkan tegangan referensi yang tepat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika R<sub>DS(on)</sub> pada 100°C adalah 50 mΩ dan arus OCP target 14 A, maka ambang tegangan OCP harus diatur ke V<sub>OC</sub> = 14 A × 0,05 Ω = 0,70 V. Pada suhu dingin 25°C (R<sub>DS(on)</sub> = 32 mΩ), titik trip naik menjadi 21,9 A (periksa masih di bawah batas SOA pulsa). Latihan: Hitung pengaruh jika tidak memperhitungkan koefisien suhu R<sub>DS(on)</sub> saat merancang pin OCSET.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada skema sensor V<sub>DS</sub> terintegrasi; sensor shunt resistor atau trafo arus CT eksternal hanya disinggung sebagai alternatif.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaitkan ketergantungan suhu R<sub>DS(on)</sub> Bab 2E dengan keselamatan operasional di Bab 17. Sumber: Infineon (2013), AN-1138 &amp; AN-1198.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyetel ambang OCP tepat di nilai arus puncak nominal tanpa margin suhu, menyebabkan penguat mati sendiri secara acak saat volume kencang di suhu ruang panas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Desain Filter Output LC dan Demodulasi Kelas D</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas perancangan filter lolos rendah LC orde dua untuk merekonstruksi sinyal audio murni dari gelombang PWM tegangan tinggi, mengacu penuh pada Texas Instruments SLOA119B.</p>
  <details>
  <summary><h3>A. Fungsi Demodulasi Low-Pass Filter LC Orde Dua</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung frekuensi resonansi potong f<sub>c</sub> dan pelemahan sinyal pembawa (attenuation) filter LC orde dua.</p>
  <h4>Poin bahasan</h4>
  <p>Struktur filter LC seri-paralel; kemiringan peluruhan −40 dB/dekade di atas f<sub>c</sub>; pemilihan f<sub>c</sub> tipikal 30–50 kHz untuk mempertahankan respons datar hingga 20 kHz (&lt; 0,5 dB) sambil meredam f<sub>sw</sub> (350–600 kHz) sebesar 35–50 dB.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>f<sub>c</sub> = 1 / (2π · √(L · C)); Atenuasi(dB) ≈ 40 · log<sub>10</sub>(f<sub>sw</sub> / f<sub>c</sub>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penentuan awal f<sub>c</sub>: (1) tetapkan target frekuensi potong f<sub>c</sub> (misal 35 kHz untuk beban 4 Ω–8 Ω), (2) pilih nilai induktansi L tipikal 10–33 µH, (3) hitung C = 1 / (4π<sup>2</sup> f<sub>c</sub><sup>2</sup> L), (4) verifikasi atenuasi pada f<sub>sw</sub>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada f<sub>sw</sub> = 400 kHz dengan filter L = 22 µH dan C = 0,68 µF, diperoleh f<sub>c</sub> = 1 / (2π√(22×10<sup>−6</sup> × 0,68×10<sup>−6</sup>)) ≈ 41,2 kHz. Atenuasi pada 400 kHz sekitar 40·log<sub>10</sub>(400/41,2) ≈ 39,5 dB (residu carrier &lt; 1,1% V<sub>bus</sub>). Latihan: Hitung nilai L dan C baru bila diinginkan f<sub>c</sub> = 35 kHz pada L = 15 µH.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup filter pasif LC orde dua; filter orde empat untuk aplikasi ultra-EMI ekstrem tidak diuraikan.</p>
  <h4>Keterkaitan</h4>
  <p>Menerima sinyal PWM dari tahap jembatan Bab 11 dan menghasilkan sinyal analog murni untuk beban speaker. Sumber: Texas Instruments (2015), SLOA119B.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih f<sub>c</sub> tepat di 20 kHz untuk memaksimalkan peredaman carrier, sehingga respons audio mengalami penurunan −3 dB dan pergeseran fase 90° di batas atas pendengaran.</p>
  </details>
  <details>
  <summary><h3>B. Faktor Kualitas Q dan Respons Butterworth versus Slight Peaking</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan nilai L dan C agar filter mencapai redaman optimal (Q ≈ 0,707 Butterworth) pada impedansi beban nominal R<sub>L</sub>.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi faktor kualitas Q = R<sub>L</sub>·√(C/L); bentuk respons frekuensi untuk Q &lt; 0,5 (overdamped), Q = 0,707 (maximally flat Butterworth), dan Q &gt; 1 (underdamped dengan peaking); bahaya lonjakan tegangan resonansi apabila speaker dilepas (beban terbuka → Q sangat tinggi!).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Q = R<sub>L</sub> · √(C / L); Z<sub>0</sub> = √(L / C) (impedansi karakteristik filter).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah desain filter Butterworth (SLOA119B): (1) untuk beban nominal R<sub>L</sub>, tetapkan L = (R<sub>L</sub> · √2) / (2π · f<sub>c</sub>), (2) tetapkan C = 1 / (2π · f<sub>c</sub> · R<sub>L</sub> · √2), (3) evaluasi tambahan jaringan redaman RC seri (Zobel) paralel beban untuk menahan Q jika speaker terlepas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk beban R<sub>L</sub> = 4 Ω dan f<sub>c</sub> = 40 kHz (Butterworth, Q = 0,707): L = (4×1,414)/(2π×40000) = 22,5 µH (pilih 22 µH) dan C = 1/(2π×40000×4×1,414) = 0,70 µF (pilih 0,68 µF). Latihan: Hitung Q dan perkiraan peaking dB jika filter 4 Ω tersebut justru dipasang pada speaker 8 Ω.</p>
  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan beban resistif murni R<sub>L</sub>; koreksi impedansi speaker reaktif dibahas di subbab C.</p>
  <h4>Keterkaitan</h4>
  <p>Mengacu langsung pada kurva respons Butterworth dan slight peaking di TI SLOA119B. Sumber: Texas Instruments (2015), SLOA119B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan jaringan peredam Zobel di keluaran filter LC sehingga saat kabel speaker terlepas saat penguat menyala, tegangan resonansi merusak kapasitor filter atau MOSFET.</p>
  </details>
  <details>
  <summary><h3>C. Pengaruh Variasi Impedansi Beban terhadap Respons Frekuensi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis bagaimana ketidaksesuaian antara impedansi speaker nyata (2 Ω, 4 Ω, 8 Ω, dan kenaikan induktif pada 20 kHz) memengaruhi respons filter LC.</p>
  <h4>Poin bahasan</h4>
  <p>Pergeseran Q menjadi lebih tinggi (treble boost) saat beban lebih besar dari desain nominal (misal 8 Ω di filter 4 Ω) dan peluruhan dini (treble droop) saat beban lebih rendah; dampak umpan balik pasca-filter (PFFB) dalam mengoreksi ketidakdataran respons ini (SLOA119B).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>ΔG(f) = deviasi respons magnitudo di 20 kHz (dB) akibat perubahan R<sub>L</sub>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur evaluasi toleransi beban: (1) uji fungsi transfer H(jω) = V<sub>out</sub>/V<sub>sw</sub> pada tiga nilai R<sub>L</sub> (misal 4 Ω, 8 Ω, dan model speaker R<sub>e</sub>+jωL<sub>e</sub>), (2) batasi variasi di 20 kHz dalam ±0,5 dB bila tanpa PFFB.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Filter yang dirancang datar untuk 4 Ω akan menunjukkan peaking sekitar +2,5 hingga +3 dB pada 35–40 kHz jika disambungkan ke beban 8 Ω atau &gt;+1 dB sudah mulai terasa di 20 kHz (TI SLOA119B). Latihan: Jelaskan bagaimana perubahan induktansi speaker tweeter 0,1 mH berinteraksi dengan C<sub>filter</sub> di pita 15–20 kHz.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menganalisis variasi impedansi pada topologi LC standar tanpa PFFB (PFFB dibahas di Bab 13D).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan sifat impedansi speaker kompleks Bab 1D dengan respons frekuensi Kelas D. Sumber: Texas Instruments (2015), SLOA119B.</p>
  <h4>Kesalahan umum</h4>
  <p>Merancang filter LC hanya untuk satu nilai resistor ideal 4 Ω lalu memasarkannya sebagai penguat datar 2 Ω–16 Ω tanpa umpan balik pasca-filter.</p>
  </details>
  <details>
  <summary><h3>D. Pemilihan Induktor Daya, Inti Magnetik, dan Pencegahan Saturasi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan spesifikasi induktor filter LC termasuk rating arus saturasi I<sub>sat</sub>, rugi inti, dan kopling magnetik agar tidak memicu distorsi THD tinggi.</p>
  <h4>Poin bahasan</h4>
  <p>Perbandingan inti ferit bergap (gapped ferrite), powdered iron (Sendust/Kool Mµ), dan inti udara; fenomena penurunan induktansi tajam (hard saturation vs soft saturation) saat arus mendekati I<sub>sat</sub>; pemilihan kawat litz/lebar guna menekan rugi AC efek kulit dan kedekatan pada f<sub>sw</sub>; pengaruh non-linearitas kurva B-H terhadap THD+N.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>ΔI<sub>L(pp)</sub> = (V<sub>bus</sub> / (4 · L · f<sub>sw</sub>)) (maksimum pada duty cycle 50% mode AD); I<sub>peak</sub> = I<sub>L(pk)</sub> + ΔI<sub>L(pp)</sub>/2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur seleksi induktor: (1) hitung arus ripple puncak-ke-puncak ΔI<sub>L(pp)</sub>, (2) jumlahkan dengan arus audio puncak I<sub>L(pk)</sub>, (3) pilih induktor dengan rating I<sub>sat</sub> ≥ 1,25× I<sub>peak</sub> dan rating I<sub>rms</sub> ≥ arus beban kontinu, (4) utamakan inti ber-shield magnetik untuk menekan interferensi EMI.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada V<sub>bus</sub> = 50 V, L = 22 µH, f<sub>sw</sub> = 400 kHz, arus ripple puncak-ke-puncak adalah ΔI<sub>L(pp)</sub> = 50 / (4 × 22×10<sup>−6</sup> × 4×10<sup>5</sup>) ≈ 1,42 A. Untuk beban 100 W/4 Ω (I<sub>L(pk)</sub> = 7,07 A), pilih induktor dengan I<sub>sat</sub> minimal ~10 A. Latihan: Hitung pengaruh jika nilai L diperkecil separuhnya terhadap arus ripple dan suhu inti.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup desain lilitan transformator switching DC-DC.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi kebutuhan fisik komponen dari perhitungan teoretis subbab A–B. Sumber: Texas Instruments (2015), SLOA119B.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai induktor catu daya murah berinti besi jenuh keras tanpa mengecek THD pada 5–10 W, menyebabkan lonjakan distorsi harmonisa ketiga yang sangat kentara.</p>
  </details>
  <details>
  <summary><h3>E. Kapasitor Film Ber-ESR Rendah serta Analisis Mode Diferensial vs Bersama</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih kapasitor filter keluaran dan merancang konfigurasi filter diferensial versus mode bersama pada arsitektur BTL (SLOA119B).</p>
  <h4>Poin bahasan</h4>
  <p>Kebutuhan kapasitor film polipropilena (MKP) atau poliester (MKT) ber-ESR rendah untuk menangani arus riak AC f<sub>sw</sub> tinggi tanpa panas berlebih; bahaya kapasitor keramik kelas 2 (X7R/Y5V) yang memicu distorsi akibat efek piezoelektrik dan variasi kapasitansi terhadap tegangan bias DC; penataan C<sub>diff</sub> dan C<sub>cm</sub> pada modulasi AD vs BD.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>I<sub>C(rms)</sub> ≈ ΔI<sub>L(pp)</sub> / (2√3); P<sub>C</sub> = I<sub>C(rms)</sub><sup>2</sup> · ESR.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penentuan topologi BTL (SLOA119B): (1) untuk modulasi AD gunakan filter simetris dengan dua induktor L dan kapasitor ke ground (C<sub>cm</sub>) serta opsional C<sub>diff</sub>, (2) untuk modulasi BD prioritaskan C<sub>diff</sub> antar kedua cabang keluaran guna mengoptimalkan pelemahan diferensial dan meminimalkan arus balik mode bersama ke ground.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan ΔI<sub>L(pp)</sub> = 1,42 A<sub>pp</sub>, arus riak efektif pada kapasitor filter sekitar 0,41 A<sub>rms</sub>; dengan ESR film MKP 20 mΩ, panas kapasitor hanya 3,4 mW (sangat aman). Latihan: Bandingkan disipasi panas jika memakai kapasitor berequivalent series resistance 0,5 Ω.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada pilihan kapasitor filter keluaran audio; decoupling bus daya DC dibahas di Bab 16 dan Bab 18.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup desain filter LC lengkap dan membuka perbandingan terhadap arsitektur tanpa filter di Bab 13. Sumber: Texas Instruments (2015), SLOA119B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan kapasitor keramik kelas 2 biasa berkoefisien tegangan besar di jalur sinyal filter LC sehingga menaikkan distorsi THD pada tegangan keluaran tinggi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Arsitektur Filterless Class-D dan Umpan Balik Global</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas teknik menghilangkan induktor LC besar pada perangkat audio portabel melalui modulasi BD filterless (mengacu Texas Instruments AN-1497 / SNAA034A), batasan kabel/EMI, serta umpan balik pasca-filter (PFFB).</p>
  <details>
  <summary><h3>A. Prinsip Pembatalan Carrier pada Beban BTL dengan Modulasi BD</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan secara fisik bagaimana modulasi in-phase / BD memungkinkan sinyal carrier saling meniadakan melintasi speaker saat idle tanpa induktor eksternal (TI AN-1497).</p>
  <h4>Poin bahasan</h4>
  <p>Keadaan diam (idle): VO1 dan VO2 berosilasi sefase (duty cycle 50%) sehingga tegangan diferensial VO1−VO2 = 0 V; saat sinyal masuk: selisih lebar pulsa membentuk tegangan diferensial positif/negatif yang memutar speaker; perbandingan penghematan arus baterai terhadap Kelas AB pada 500 mW (AN-1497 mencatat penghematan waktu pakai signifikan pada sel Li-ion 800 mAh).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>V<sub>load</sub>(t) = V<sub>O1</sub>(t) − V<sub>O2</sub>(t); I<sub>idle(load)</sub> ≈ 0 A (tanpa rugi magnetik idle).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penelusuran gelombang filterless (AN-1497): (1) amati V<sub>O1</sub> dan V<sub>O2</sub> terhadap ground (keduanya berbentuk gelombang kotak 0–V<sub>DD</sub>), (2) kurangi kedua gelombang tersebut untuk memperoleh pulsa diferensial sempit hanya saat ada sinyal audio, (3) verifikasi konsumsi arus diam IC berada di kisaran miliampere rendah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menurut data Texas Instruments AN-1497 (SNAA034A), pada daya keluaran 500 mW penguat Kelas D filterless (LM4673) menghemat disipasi dibanding Kelas AB sepadan sehingga memperpanjang masa pakai baterai Li-ion tunggal 800 mAh hingga sekitar 197 menit lebih lama. Latihan: Jelaskan mengapa modulasi AD tradisional tidak dapat dioperasikan tanpa filter LC secara efisien.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada penguat berdaya rendah-menengah (biasanya 1 W–20 W) dengan speaker internal atau kabel sangat pendek.</p>
  <h4>Keterkaitan</h4>
  <p>Merupakan penerapan langsung skema modulasi BD Bab 10C dan referensi primer TI SNAA034A. Sumber: Texas Instruments (2013), AN-1497 (SNAA034A); Texas Instruments (2015), SLOA119B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengukur tegangan keluaran penguat filterless menggunakan probe ground biasa lalu mengira penguat rusak karena melihat gelombang kotak penuh pada tiap terminal.</p>
  </details>
  <details>
  <summary><h3>B. Peran Induktansi Kumparan Suara Speaker dan Telinga Manusia</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis dua elemen filter inheren yang bekerja menggantikan filter LC fisik pada sistem filterless audio.</p>
  <h4>Poin bahasan</h4>
  <p>Induktansi kumparan suara speaker (tipikal L<sub>e</sub> = 0,05–0,5 mH) yang membatasi laju arus ripple frekuensi tinggi I<sub>ripple</sub> = ΔV / (f<sub>sw</sub>·L<sub>e</sub>); pita pendengaran manusia (20 Hz–20 kHz) yang tidak merespons komponen ultrasonik 250–1200 kHz; batasan termal kumparan suara apabila induktansi terlalu kecil.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>τ<sub>spk</sub> = L<sub>e</sub> / R<sub>e</sub>; X<sub>L(sw)</sub> = 2π · f<sub>sw</sub> · L<sub>e</sub>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur verifikasi kesesuaian speaker: (1) periksa nilai L<sub>e</sub> dan R<sub>e</sub> pada datasheet speaker, (2) hitung reaktansi induktif X<sub>L</sub> pada frekuensi switching f<sub>sw</sub>, (3) pastikan rugi riak di kumparan suara tidak memanaskan speaker melebihi batas termalnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Speaker mikro berimpedansi R<sub>e</sub> = 8 Ω dengan induktansi kumparan L<sub>e</sub> = 100 µH memiliki reaktansi X<sub>L</sub> = 2π × 400 kHz × 100 µH ≈ 251 Ω pada frekuensi switching—lebih dari 30× impedansi resistifnya—sehingga arus riak otomatis teredam! Latihan: Evaluasi apakah speaker planar magnetic dengan L<sub>e</sub> sangat kecil (&lt; 5 µH) cocok untuk amplifier filterless tanpa induktor tambahan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menjamin kepatuhan emisi EMI tanpa evaluasi panjang kabel (lihat subbab C).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi model speaker kompleks Bab 1D dalam konteks switching frekuensi tinggi. Sumber: Texas Instruments (2013), AN-1497 (SNAA034A); Texas Instruments (2015), SLOA119B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyambungkan beban resistif murni (tanpa induktansi) langsung ke penguat Kelas D filterless saat pengujian daya penuh tanpa memverifikasi suhu dummy load dan IC.</p>
  </details>
  <details>
  <summary><h3>C. Efek Panjang Kabel Speaker dan Pengendalian Emisi EMI Teradiasi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menetapkan batas panjang kabel speaker dan teknik ferrite bead + kapasitor (filter pi kecil) untuk menekan emisi RF teradiasi.</p>
  <h4>Poin bahasan</h4>
  <p>Kabel speaker berfungsi sebagai antena dipole/monopole untuk tepi pulsa cepat (dV/dt tinggi); korelasi antara panjang kabel (&lt; 10–15 cm vs &gt; 1 m) dan puncak emisi di pita FM/VHF (30–300 MHz); penggunaan ferrite bead (berimpedansi tinggi di 100 MHz) berpasangan kapasitor 1 nF ke ground.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>λ = c / f; f<sub>harm</sub> = n · f<sub>sw</sub>; Z<sub>bead</sub> = impedansi ferrite bead pada 100 MHz (Ω).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur mitigasi EMI filterless: (1) batasi panjang jejak PCB dan kabel speaker sedekat mungkin (&lt; 10 cm untuk murni filterless), (2) jika kabel lebih panjang (10 cm–1 m), pasang ferrite bead arus tinggi seri dan kapasitor 470 pF–1 nF sedekat mungkin ke pin IC/konektor, (3) pilin pasangan kabel keluaran (twisted pair) untuk membatalkan fluks medan magnet.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Memasang ferrite bead 120 Ω @ 100 MHz seri dengan kapasitor 1 nF di tiap terminal keluaran IC Kelas D filterless membentuk filter RF di pita 10–300 MHz yang menekan emisi teradiasi tanpa mengubah respons audio 20 kHz (atenuasi &lt; 0,05 dB). Latihan: Mengapa ferrite bead tidak boleh dipakai sendirian tanpa kapasitor ke ground dalam peredaman EMI kabel panjang?</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada pedoman rekayasa pra-kepatuhan EMI; sertifikasi ruang anekoik CISPR/FCC tidak dibahas rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan keputusan topologi filterless dengan tata letak PCB dan EMC pada Bab 18. Sumber: Texas Instruments (2013), AN-1497 (SNAA034A); Texas Instruments (2015), SLOA119B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan penguat filterless tanpa ferrite bead untuk kabel speaker sepanjang 2 meter di dalam mobil sehingga merusak penerimaan radio FM.</p>
  </details>
  <details>
  <summary><h3>D. Umpan Balik Global Pasca-Filter (PFFB) untuk Impedansi Output Rendah</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merancang jalur umpan balik negatif yang mengambil sampel tegangan langsung sesudah filter LC (Post-Filter Feedback) guna meluruskan respons dan menurunkan THD.</p>
  <h4>Poin bahasan</h4>
  <p>Kelemahan umpan balik pra-filter: distorsi inti induktor, efek DCR induktor, dan variasi impedansi speaker tetap lolos tanpa koreksi; prinsip PFFB: memasukkan titik sesudah induktor LC ke jaringan error amplifier; kompensasi pergeseran fase 180° dari filter LC agar loop tetap stabil (mengacu TI/ADI/self-oscillating literature).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Z<sub>out(PFFB)</sub> = Z<sub>out(open)</sub> / (1 + T(jω)); R<sub>fb</sub>, C<sub>fb</sub> = jaringan umpan balik dan kompensasi lead-lag.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan PFFB: (1) pertahankan umpan balik HF lokal dari sebelum filter LC untuk menjaga stabilitas modulator carrier, (2) tambahkan cabang umpan balik LF/audio dari sesudah filter LC, (3) ukur respons frekuensi pada beban 4 Ω, 8 Ω, dan beban terbuka untuk memastikan kestabilan margin fase.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Penerapan PFFB pada modul Kelas D berbeban speaker 4 Ω/8 Ω mampu menekan deviasi respons frekuensi 20 kHz dari ±1,5 dB menjadi di bawah ±0,15 dB sekaligus memangkas THD+N di frekuensi 6 kHz sebesar 10–20 dB. Latihan: Jelaskan mengapa mengambil 100% umpan balik murni hanya dari sesudah filter LC mudah membuat modulator PWM berosilasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada arsitektur umpan balik analog; kontrol digital FIR/loop DSP berada di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori kompensasi loop Bab 8A–B dengan tantangan filter LC Bab 12C. Sumber: Texas Instruments (2013), AN-1497 (SNAA034A); Texas Instruments (2015), SLOA119B.</p>
  <h4>Kesalahan umum</h4>
  <p>Memutus jalur umpan balik pra-filter dan memindahkannya begitu saja ke belakang induktor LC tanpa menambah jaringan kompensasi fase.</p>
  </details>
  <details>
  <summary><h3>E. Trade-Off Efisiensi Daya Rendah Baterai dan Pemilihan Topologi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengevaluasi kurva efisiensi perangkat bertenaga baterai pada daya rendah (0,05 W–1 W) serta strategi sleep/shutdown dan spread-spectrum.</p>
  <h4>Poin bahasan</h4>
  <p>Dominasi arus diam (quiescent current I<sub>q</sub>) pada waktu pakai siaga perangkat portabel; teknik spread-spectrum modulation (SSM) untuk menyebarkan energi puncak EMI; fitur mute/shutdown pin; perbandingan efisiensi total sistem untuk baterai 3,7 V vs 12 V.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>t<sub>batt</sub> = (C<sub>batt</sub> · V<sub>batt</sub> · η<sub>sys</sub>) / P<sub>avg</sub> (jam); I<sub>q</sub> = arus diam suplai (mA).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur estimasi masa pakai baterai: (1) tetapkan rata-rata daya dengar audio P<sub>avg</sub> (umumnya 10%–20% daya puncak untuk musik normal), (2) baca efisiensi η pada P<sub>avg</sub> tersebut dari kurva datasheet (bukan efisiensi puncak 90%!), (3) tambahkan beban arus diam I<sub>q</sub> sebelum membagi kapasitas baterai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Baterai Li-ion 3,7 V 2000 mAh (7,4 Wh) yang menyuplai penguat 5 W namun diputar pada rata-rata 0,5 W dengan η = 82% bertahan sekitar 7,4×0,82 / 0,5 ≈ 12,1 jam (sebelum mengoreksi rugi konverter boost atau usia sel). Latihan: Bandingkan durasi baterai jika efisiensi di 0,5 W hanya 45% seperti Kelas AB biasa.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada pemodelan daya tingkat sistem audio portabel.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bagian penguat Kelas D sebelum beralih ke manajemen termal menyeluruh di Bab 14. Sumber: Texas Instruments (2013), AN-1497 (SNAA034A); Texas Instruments (2015), SLOA119B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung estimasi waktu pakai baterai dengan angka efisiensi puncak 92% padahal musik diputar pelan di mana efisiensi nyata mungkin hanya 65%–75%.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Manajemen Termal Semikonduktor dan Rangkaian Termal Setara</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan fisika aliran panas satu dimensi pada semikonduktor daya, model resistansi termal analogi hukum Ohm, standar pengukuran JEDEC JESD51-1 dan JESD51-14, metode TDI, resistansi termal transien untuk pulsa audio, serta pemilihan material antarmuka termal (TIM).</p>
  <details>
  <summary><h3>A. Analogi Rangkaian Termal Satu Dimensi (RthJC, RthCS, RthSA)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung kenaikan suhu sambungan (T<sub>J</sub>) semikonduktor daya menggunakan rangkaian seri resistansi termal analogi hukum Ohm.</p>
  <h4>Poin bahasan</h4>
  <p>Pemetaan besaran listrik ke termal: tegangan ↔ suhu (°C atau K), arus ↔ daya panas (W), resistansi ↔ resistansi termal (°C/W atau K/W); lintasan panas seri dari die (Junction) → Case → TIM/Insulator → Heat Sink → Ambient; batas suhu operasi T<sub>J(max)</sub> silikon (umumnya 150°C–175°C).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>T<sub>J</sub> = T<sub>A</sub> + P<sub>D</sub> · (R<sub>θJC</sub> + R<sub>θCS</sub> + R<sub>θSA</sub>); R<sub>θJA</sub> = resistansi termal total sambungan-ke-lingkungan (tanpa heat sink).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur perhitungan anggaran termal: (1) tetapkan T<sub>A(max)</sub> ruang/casing (misal 40°C atau 50°C), (2) tetapkan target aman T<sub>J(target)</sub> ≤ 0,8 × T<sub>J(max)</sub> (misal 120°C untuk rating 150°C), (3) hitung R<sub>θSA(max)</sub> = [(T<sub>J(target)</sub> − T<sub>A</sub>) / P<sub>D</sub>] − R<sub>θJC</sub> − R<sub>θCS</sub>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Transistor BJT berdisipasi P<sub>D</sub> = 25 W pada T<sub>A</sub> = 40°C dengan R<sub>θJC</sub> = 0,83 °C/W, R<sub>θCS</sub> = 0,4 °C/W, dan target T<sub>J</sub> ≤ 125°C. Maka R<sub>θSA(max)</sub> = [(125−40)/25] − 0,83 − 0,4 = 3,4 − 1,23 = 2,17 °C/W. Latihan: Hitung suhu sambungan T<sub>J</sub> bila T<sub>A</sub> naik menjadi 55°C dengan heat sink yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada aliran panas keadaan tunak satu dimensi; penyebaran panas tiga dimensi dianalisis terpisah dengan simulasi CFD/FEA.</p>
  <h4>Keterkaitan</h4>
  <p>Menerima angka P<sub>D</sub> dari Bab 3C (Kelas A), Bab 5C (Kelas B/AB), dan Bab 10F (Kelas D). Sumber: JEDEC JESD51-1 &amp; JESD51-14 (1995/2010); ROHM Semiconductor (2022).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan R<sub>θJA</sub> untuk sistem yang menggunakan heat sink, atau sebaliknya melupakan penambahan resistansi isolator R<sub>θCS</sub> dalam hitungan seri.</p>
  </details>
  <details>
  <summary><h3>B. Standar Pengukuran JEDEC JESD51-1 dan JESD51-14</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami metode baku industri untuk mengukur suhu sambungan dan resistansi termal R<sub>θJC</sub> guna mencegah salah tafsir lembar data.</p>
  <h4>Poin bahasan</h4>
  <p>Sejarah pergeseran dari MIL-STD-883E Method 1012.1 ke seri JEDEC JESD51; prinsip Electrical Test Method pada JESD51-1 (memakai tegangan maju V<sub>F</sub> atau V<sub>BE</sub> bertemperatur sensitif sebagai termometer internal); keterbatasan termokopel kontak fisik pada casing (mengacu ROHM 2022).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>ΔT<sub>J</sub> = ΔV<sub>F</sub> / K<sub>T</sub>; K<sub>T</sub> = koefisien sensitivitas suhu listrik (mV/°C).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pembacaan datasheet berstandar JEDEC: (1) identifikasi apakah nilai R<sub>θJC</sub> atau R<sub>θJA</sub> diukur pada papan uji standar (misal JEDEC 1s0p vs 2s2p), (2) bedakan kondisi batas termal single-path versus multi-path, (3) jangan menyamakan langsung nilai R<sub>θJA</sub> lembar data dengan PCB kecil di ruang tertutup.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah perangkat TO-220 bisa mencantumkan R<sub>θJA</sub> = 62 °C/W pada papan uji standar di udara terbuka; tanpa heat sink, daya hanya 1,5 W sudah menaikkan T<sub>J</sub> sebesar 93°C di atas ambient! Latihan: Mengapa pengukuran suhu casing T<sub>C</sub> dengan termokopel biasa rentan menghasilkan galat besar terhadap R<sub>θJC</sub> (ROHM 2022)?</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada interpretasi standar pengukuran untuk perancang penguat; tidak mencakup kalibrasi alat uji laboratorium semikonduktor.</p>
  <h4>Keterkaitan</h4>
  <p>Mengacu langsung pada dokumen resmi JEDEC JESD51-1/JESD51-14 dan Application Note ROHM (2022).</p>
  <h4>Kesalahan umum</h4>
  <p>Menempelkan termokopel di sembarang sudut plastik paket TO-247 lalu memakai rumus T<sub>J</sub> = T<sub>C</sub> + P·R<sub>θJC</sub> dengan anggapan hasil tersebut akurat mutlak.</p>
  </details>
  <details>
  <summary><h3>C. Metode Transient Dual Interface (TDI) dan Batasan Titik Ukur TC</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan prinsip metode Transient Dual Interface (JESD51-14) dan bagaimana perancang harus menafsirkan suhu casing pada produk nyata.</p>
  <h4>Poin bahasan</h4>
  <p>Prosedur dua kurva impedansi termal transien (tanpa pasta termal vs dengan pasta termal di atas cold plate); titik pisah (separation point) kedua kurva struktur yang mendefinisikan R<sub>θJC</sub> tanpa butuh termokopel casing; peringatan ROHM (2022) bahwa titik fisik T<sub>C</sub> ideal menurut JESD51-14 tidak benar-benar ada di luar paket.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Z<sub>θJC</sub>(t) = [T<sub>J</sub>(t) − T<sub>J0</sub>] / P<sub>H</sub> (kurva impedansi termal transien).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur praktis verifikasi termal lapangan: (1) gunakan kurva R<sub>θJC</sub> sebagai tolok ukur internal chip-ke-dasar-tab, (2) ukur suhu permukaan tab logam sedekat mungkin ke pusat perangkat dengan pasta termal tipis dan termokopel terkecil, (3) sertakan margin suhu 15–20°C untuk ketidakpastian posisi ukur.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pengukuran TDI memisahkan kontribusi resistansi internal die+solder (sama di kedua uji) dari resistansi antarmuka ke cold plate (berbeda saat pasta ditambahkan), menghilangkan galat kontak termokopel hingga >20% yang dulu umum terjadi pada MIL-STD-883. Latihan: Jelaskan mengapa R<sub>θJC</sub> hanya valid bila panas mengalir dominan lewat satu jalur utama (exposed pad/tab).</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada konsekuensi desain dari metode TDI terhadap perangkat daya audio diskret.</p>
  <h4>Keterkaitan</h4>
  <p>Memperdalam standar JEDEC JESD51-14 dari subbab B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengukur suhu di bagian plastik depan bodi MOSFET alih-alih di tab logam belakang atau heatsink terdekat.</p>
  </details>
  <details>
  <summary><h3>D. Disipasi Rata-Rata vs Puncak pada Sinyal Musik (Crest Factor)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan skenario uji termal sinus kontinu (worst-case laboratorium) dari beban termal sinyal musik nyata yang memiliki faktor puncak tinggi.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi crest factor CF = V<sub>pk</sub> / V<sub>rms</sub>; perbandingan sinus murni (CF = 3 dB), pink noise termodulasi (CF = 6 dB–12 dB), dan musik akustik/pop (CF = 10 dB–20 dB); aturan praktis pengujian FTC/IEC 1/8 daya penuh dan 1/3 daya penuh untuk Kelas AB.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>CF(dB) = 20 · log<sub>10</sub>(V<sub>pk</sub> / V<sub>rms</sub>); P<sub>avg(music)</sub> ≈ P<sub>pk</sub> / CF<sup>2</sup>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penetapan beban desain termal: (1) untuk penguat studio/PA kontinu, desain heatsink terhadap disipasi maksimum sinus (40,5% P<sub>L(max)</sub> untuk Kelas AB); (2) untuk audio rumah/konsumen, gunakan panduan beban 1/8 hingga 1/3 daya penuh kontinu selama 1 jam plus thermal shutdown sebagai pengaman.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Penguat 100 W/8 Ω yang memutar musik dengan crest factor 12 dB (faktor daya 16×) hanya mengirim daya rata-rata sekitar 6,25 W—bukan 100 W—tetapi saat dentuman puncak tetap menarik arus transien penuh. Latihan: Hitung daya rata-rata sinyal jika CF = 6 dB (pink noise) pada penguat puncak 200 W.</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada estimasi beban termal; proteksi OTP aktif dibahas di Bab 17.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaitkan analisis termal kontinu Bab 5C dengan perilaku transien subbab E. Sumber: JEDEC JESD51-1 &amp; JESD51-14 (1995/2010); ROHM Semiconductor (2022).</p>
  <h4>Kesalahan umum</h4>
  <p>Membuat heatsink mungil berdasarkan asumsi musik CF 18 dB tanpa memasang proteksi thermal shutdown, sehingga amplifier terbakar jika terhubung ke nada uji kontinu atau suara terdistorsi berat.</p>
  </details>
  <details>
  <summary><h3>E. Impedansi Termal Transien ZthJC(t) dan Kapasitansi Panas</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung lonjakan suhu sambungan T<sub>J</sub> sesaat akibat pulsa daya berdurasi singkat (milidetik hingga detik) menggunakan grafik Z<sub>θJC</sub>(t).</p>
  <h4>Poin bahasan</h4>
  <p>Model jaringan termal Foster/Cauer (R<sub>th</sub> dan C<sub>th</sub>); konstanta waktu termal die silikon (ms) versus paket (detik) versus heatsink (menit); pembacaan kurva duty cycle D untuk pulsa berulang; keamanan beban transien bass.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>T<sub>J(peak)</sub> = T<sub>C</sub> + P<sub>pulse</sub> · Z<sub>θJC</sub>(t<sub>p</sub>, D); r(t) = Z<sub>θJC</sub>(t) / R<sub>θJC</sub>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur hitung pulsa: (1) tentukan lebar pulsa t<sub>p</sub> dan duty cycle D = t<sub>p</sub>/T, (2) baca nilai Z<sub>θJC</sub> dari grafik log-log datasheet pada kurva D yang sesuai, (3) kalikan dengan daya pulsa puncak untuk memperoleh ΔT<sub>J</sub> sesaat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah transistor dengan R<sub>θJC</sub> = 0,8 °C/W memiliki Z<sub>θJC</sub> = 0,15 °C/W untuk pulsa tunggal 1 ms. Jika terjadi hubung singkat sesaat 300 W selama 1 ms pada T<sub>C</sub> = 60°C, suhu sambungan naik hanya 45°C menjadi 105°C (masih aman di bawah 150°C). Latihan: Bandingkan kenaikan T<sub>J</sub> bila durasi pulsa diperpanjang menjadi 100 ms dengan Z<sub>θJC</sub> = 0,55 °C/W.</p>
  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan pulsa persegi sederhana; pulsa sembarang memerlukan superposisi bertahap.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara fisik mengapa penguat sanggup menangani daya puncak musik melebihi rating termal kontinu. Sumber: JEDEC JESD51-1 &amp; JESD51-14 (1995/2010); ROHM Semiconductor (2022).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai nilai R<sub>θJC</sub> DC untuk menolak komponen saat terjadi pulsa singkat 1 ms, atau sebaliknya mengandalkan pulsa Z<sub>θJC</sub> untuk kondisi hubung singkat kontinu.</p>
  </details>
  <details>
  <summary><h3>F. Material Antarmuka Termal (TIM): Mika, Silikon, Keramik, dan Pasta</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih bahan isolator listrik dan penghantar panas antara casing transistor dan heat sink berdasarkan R<sub>θCS</sub> serta kekuatan dielektrik.</p>
  <h4>Poin bahasan</h4>
  <p>Fungsi ganda TIM: mengisi rongga udara mikroskopik dan (bila tab bertegangan kolektor/drain) mengisolasi listrik dari heat sink; perbandingan angka R<sub>θCS</sub> tipikal: pasta langsung tanpa isolator (0,1–0,2 °C/W), aluminium oksida/keramik + pasta (0,3–0,5 °C/W), mika + pasta (0,4–0,8 °C/W), bantalan silikon kering (0,6–1,2 °C/W); torsi baut dan bushing isolasi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>R<sub>θCS</sub> = L / (k · A); k = konduktivitas termal (W/m·K); L = ketebalan bahan (m).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pemasangan yang benar: (1) pastikan permukaan heatsink rata dan bersih dari serpihan logam, (2) oleskan pasta termal setipis mungkin hanya untuk menutup pori mikro, (3) pasang bushing isolator nilon dan kencangkan sekrup sesuai spesifikasi torsi pabrikan (0,5–0,8 N·m untuk TO-220/TO-247), (4) uji resistansi isolasi listrik (&gt; MΩ) memakai multimeter sebelum menyalakan daya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mengganti bantalan silikon kering (R<sub>θCS</sub> = 1,0 °C/W) dengan isolator keramik Al<sub>2</sub>O<sub>3</sub> berolesan pasta tipis (0,35 °C/W) pada disipasi 30 W menurunkan suhu sambungan T<sub>J</sub> sebesar 30 × 0,65 = 19,5°C! Latihan: Hitung kerugian suhu bila melupakan pasta termal di sisi mika kering.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pasta logam cair (liquid metal) konduktif yang berisiko hubung singkat pada PCB.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi perhitungan R<sub>θCS</sub> pada subbab A dan persiapan perancangan heatsink di Bab 15. Sumber: JEDEC JESD51-1 &amp; JESD51-14 (1995/2010); ROHM Semiconductor (2022).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengoleskan pasta termal sangat tebal dengan anggapan makin banyak makin dingin, padahal lapisan pasta berlebih justru meningkatkan resistansi termal dan menghambat aliran panas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Perancangan dan Pemodelan Heat Sink</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pemilihan, pemodelan, dan tata letak fisik heat sink aluminium ekstrusi maupun sirip berpendingin paksa agar mampu membuang anggaran panas P_D ke udara lingkungan.</p>
  <details>
  <summary><h3>A. Konveksi Alami versus Konveksi Paksa dan Orientasi Sirip</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan pemilihan pendinginan pasif (konveksi alami) versus aktif (kipas) serta arah pemasangan sirip yang mengoptimalkan efek cerobong (chimney effect).</p>
  <h4>Poin bahasan</h4>
  <p>Mekanisme perpindahan panas konveksi dan radiasi pada aluminium; aturan mutlak orientasi sirip vertikal pada konveksi alami (pemasangan horizontal memangkas kinerja 20%–35%); keunggulan kebisingan nol pada pasif studio versus pengurangan volume 3×–5× dengan kipas; kontrol kecepatan kipas berbasis suhu (PWM fan).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>R<sub>θSA(forced)</sub> &lt; R<sub>θSA(natural)</sub>; Q = h · A<sub>s</sub> · (T<sub>S</sub> − T<sub>A</sub>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur seleksi mode pendingin: (1) jika R<sub>θSA(max)</sub> ≥ 1,0 °C/W dan ruangan hening, pilih ekstrusi pasif berorientasi vertikal; (2) jika R<sub>θSA(max)</sub> &lt; 0,5 °C/W atau daya &gt; 200 W di sasis ringkas, gunakan konveksi paksa dengan aliran udara terarah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah heatsink ekstrusi berdimensi 200 mm × 100 mm × 40 mm memiliki R<sub>θSA</sub> ≈ 1,2 °C/W dalam posisi vertikal pasif, tetapi turun drastis ke sekitar 0,35 °C/W saat ditiup kipas axial 2 m/s (400 LFM). Latihan: Jelaskan konsekuensi terhadap suhu bila heatsink pasif tersebut dipasang miring atau siripnya sejajar horizontal di dalam rak.</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada heat sink aluminium ekstrusi standar; sistem pendingin cair/heat pipe khusus hanya disinggung singkat.</p>
  <h4>Keterkaitan</h4>
  <p>Mengambil target R<sub>θSA(max)</sub> yang dihasilkan pada Bab 14A. Sumber: ROHM Semiconductor (2022); Rashid (2011), Bab 11.12; Cordell (2019).</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang heatsink dengan sirip horizontal di samping rak amplifier tanpa sirkulasi udara sehingga kantong udara panas terperangkap di antara sirip.</p>
  </details>
  <details>
  <summary><h3>B. Kurva Resistansi Termal terhadap Aliran Udara (CFM dan m/s)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membaca dan menerapkan kurva datasheet pabrikan untuk menentukan kecepatan kipas yang tepat berdasarkan penurunan resistansi termal dan kebisingan.</p>
  <h4>Poin bahasan</h4>
  <p>Konversi laju aliran udara volumetrik (CFM) dan kecepatan linier (m/s atau LFM); perilaku penurunan kurva hiperbolik R<sub>θSA</sub> terhadap kecepatan udara (pengaruh besar di 0–2 m/s, melandai di &gt; 4 m/s); efek impedansi saluran (back pressure) akibat gril dan filter debu.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>v = CFM / (A<sub>duct</sub> · 196,85) (m/s); P<sub>fan</sub> = daya listrik kipas (W).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur desain terowongan udara: (1) hitung kebutuhan R<sub>θSA</sub> target dari Bab 14A, (2) baca kecepatan udara minimum yang dibutuhkan dari kurva heatsink, (3) kalikan penampang saluran dengan kecepatan untuk mendapat CFM, (4) beri margin 30%–50% untuk penyumbatan filter debu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk menurunkan R<sub>θSA</sub> dari 1,4 °C/W (pasif) menjadi 0,45 °C/W, kurva datasheet menunjukkan perlunya aliran udara linier 2,0 m/s. Pada luas saluran 0,004 m<sup>2</sup>, laju aliran yang diperlukan sekitar 0,008 m<sup>3</sup>/s ≈ 17 CFM. Latihan: Jelaskan mengapa menggandakan kecepatan kipas dari 4 m/s ke 8 m/s hanya sedikit menurunkan suhu tetapi melipatgandakan kebisingan akustik.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada perancangan praktis berbasis datasheet pabrikan ekstrusi.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi seleksi konveksi paksa subbab A. Sumber: ROHM Semiconductor (2022); Rashid (2011), Bab 11.12; Cordell (2019).</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang kipas berdaya tinggi tetapi tanpa sekat pengarah (baffle/shroud) sehingga udara mengalir lewat celah kosong sasis alih-alih melewati sirip heatsink.</p>
  </details>
  <details>
  <summary><h3>C. Jarak Sirip, Tinggi Sirip, dan Efek Radiasi Termal</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengevaluasi pengaruh geometri ekstrusi (pitch sirip, ketebalan dasar) dan pelapisan warna permukaan (anodisasi hitam vs logam polos) terhadap disipasi panas.</p>
  <h4>Poin bahasan</h4>
  <p>Lapisan batas udara (boundary layer) yang melarang jarak sirip terlalu rapat pada konveksi alami (pitch optimal pasif 8–12 mm vs paksa 2–5 mm); ketebalan pelat dasar (baseplate) untuk penyebaran panas lateral; pengaruh emisivitas permukaan (ε ≈ 0,85–0,90 anodisasi hitam vs ε ≈ 0,05–0,15 aluminium mengkilap) yang menyumbang 15%–25% pelepasan panas pasif.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Q<sub>rad</sub> = ε · σ · A<sub>rad</sub> · (T<sub>S</sub><sup>4</sup> − T<sub>A</sub><sup>4</sup>); σ = 5,67×10<sup>−8</sup> W/(m<sup>2</sup>·K<sup>4</sup>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah evaluasi geometri: (1) untuk pendingin pasif, pilih jarak sirip ≥ 8 mm dan permukaan dianodisasi hitam agar emisi radiasi maksimal, (2) untuk pendingin paksa kipas, gunakan sirip rapat untuk memperluas luas permukaan total, (3) pastikan pelat dasar memiliki ketebalan minimal 5–10 mm di bawah transistor berdaya besar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada pendingin pasif 100 W di suhu 70°C (T<sub>A</sub> = 25°C), permukaan anodisasi hitam dapat meningkatkan pelepasan panas total sekitar 15%–20% dibanding aluminium polos mengkilap, menurunkan suhu heatsink beberapa derajat secara gratis. Latihan: Jelaskan mengapa sirip berpitch 2 mm sangat buruk bila dioperasikan tanpa kipas.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas parameter desain geometris utama; optimasi struktur CFD tingkat lanjut di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara ilmiah alasan sebagian besar penguat Kelas A dan AB high-end menggunakan sirip tebal berwarna hitam. Sumber: ROHM Semiconductor (2022); Rashid (2011), Bab 11.12; Cordell (2019).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan heatsink sirip sangat rapat bekas CPU komputer dalam mode tanpa kipas (pasif) untuk penguat Kelas A, mengakibatkan panas terperangkap di dalam sirip.</p>
  </details>
  <details>
  <summary><h3>D. Sistem Pendinginan Bersama (Shared Heatsink) untuk Push-Pull</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis aliran panas pada satu batang heat sink yang digunakan bersama oleh banyak transistor NPN/PNP dan sensor bias V<sub>BE</sub>.</p>
  <h4>Poin bahasan</h4>
  <p>Superposisi panas total P<sub>total</sub> = ΣP<sub>i</sub> pada suhu dasar heat sink T<sub>S</sub>; perbedaan suhu lokal (hot spot) bila semua transistor dipasang menempel di satu ujung vs tersebar merata; pemanfaatan faktor resistansi sebar (spreading resistance); penempatan sensor V<sub>BE</sub> multiplier di pusat termal.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>T<sub>S</sub> = T<sub>A</sub> + (Σ P<sub>i</sub>) · R<sub>θSA</sub>; T<sub>Ji</sub> = T<sub>S</sub> + P<sub>i</sub> · (R<sub>θJC,i</sub> + R<sub>θCS,i</sub>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur tata letak heatsink bersama: (1) jumlahkan disipasi maksimum seluruh kanal yang berbagi satu batang ekstrusi, (2) sebarkan transistor secara simetris sepanjang sumbu dasar untuk memaksimalkan spreading heat, (3) tempatkan sensor kompensasi suhu sedekat mungkin dengan pusat pasangan output terpanas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Penguat stereo Kelas AB 100 W/kanal memakai satu heatsink bersama (P<sub>total</sub> = 81 W pada 40% daya penuh). Jika target T<sub>S</sub> ≤ 75°C pada T<sub>A</sub> = 35°C, maka R<sub>θSA</sub> batang ekstrusi wajib ≤ (75−35)/81 ≈ 0,49 °C/W. Latihan: Hitung perbedaan T<sub>J</sub> jika 4 transistor dipasang berhimpitan di tengah dibandingkan tersebar sepanjang pelat aluminium setebal 4 mm.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada desain heatsink multi-perangkat satu bidang.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaitkan paralelisasi transistor Bab 7E dan sensor termal Bab 6C ke perhitungan thermal budget Bab 14A. Sumber: ROHM Semiconductor (2022); Rashid (2011), Bab 11.12; Cordell (2019).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung R<sub>θSA</sub> hanya berdasarkan disipasi satu transistor lalu memasang keempat transistor pada heatsink yang sama.</p>
  </details>
  <details>
  <summary><h3>E. Verifikasi Kenaikan Suhu di Lingkungan Tertutup (Enclosure)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung ulang suhu udara internal kotak perangkat (T<sub>A(internal)</sub>) agar tidak meleset dari asumsi suhu ruang terbuka.</p>
  <h4>Poin bahasan</h4>
  <p>Kenaikan suhu udara lokal di dalam sasis akibat tidak hanya transistor output, melainkan juga rugi transformator catu daya, dioda penyearah, dan resistor ballast; luas ventilasi lubang masuk/keluar (inlet/outlet louver); prosedur uji thermal soak hingga keseimbangan tunak (stabilisasi selama 1–2 jam).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>T<sub>A(int)</sub> = T<sub>A(ext)</sub> + ΔT<sub>enclosure</sub>; P<sub>enc</sub> = P<sub>D(amp)</sub> + P<sub>loss(PSU)</sub>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pengujian thermal soak: (1) tutup rapat penutup casing penguat sebagaimana dipakai pengguna, (2) jalankan uji beban kontinu (1/3 atau 40% daya penuh untuk Kelas AB) hingga pembacaan suhu berubah &lt; 1°C dalam 15 menit, (3) catat T<sub>A(int)</sub>, T<sub>S</sub>, dan estimasikan T<sub>J</sub> puncak terhadap batas aman.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Suhu ruang luar 28°C dapat dengan mudah naik menjadi T<sub>A(int)</sub> = 45°C–50°C di dalam casing amplifier tertutup saat transformator linear ikut melepas panas 15 W. Artinya seluruh anggaran termal heatsink wajib dihitung terhadap 45°C–50°C, bukan 25°C. Latihan: Hitung margin T<sub>J</sub> yang hilang bila sasis ditaruh di lemari rak tanpa ventilasi belakang.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada metodologi desain dan pengujian produk akhir; standar keamanan suhu casing eksternal disentuh di Bab 17.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bagian manajemen termal (Bab 14–15) dan beralih ke catu daya pada Bab 16. Sumber: ROHM Semiconductor (2022); Rashid (2011), Bab 11.12; Cordell (2019).</p>
  <h4>Kesalahan umum</h4>
  <p>Menguji kenaikan suhu penguat dengan kondisi penutup atas casing terbuka lebar di meja lab lalu berasumsi produk akan bersuhu sama saat ditutup rapat di rumah pelanggan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Catu Daya, PSRR, dan Pengelolaan Arus Ripple pada Penguat Daya</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas perancangan catu daya linear dan SMPS yang sesuai bagi penguat Kelas A, AB, dan D, perhitungan kapasitor filter reservoir, dampak rail modulation terhadap distorsi, PSRR, serta pencegahan ground loop.</p>
  <details>
  <summary><h3>A. Catu Daya Linear versus SMPS untuk Penguat Daya</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan trade-off bobot, ukuran, regulasi tegangan, derau EMI, dan biaya antara catu daya linear (transformator 50/60 Hz) versus SMPS.</p>
  <h4>Poin bahasan</h4>
  <p>Karakteristik catu daya linear: tidak ada switching EMI, arus puncak transien tinggi, bobot dan volume besar; karakteristik SMPS (PFC/LLC): ukuran mungil, regulasi tegangan stabil terhadap jala-jala, risiko derau heterodyne dengan f<sub>sw</sub> Kelas D bila frekuensi tidak disinkronkan; isolasi galvanik dan standar keselamatan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>V<sub>sag</sub> = penurunan tegangan rel saat beban puncak (%); f<sub>SMPS</sub> = frekuensi pensaklaran SMPS (kHz).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah seleksi catu daya: (1) untuk penguat Kelas A/AB audio studio daya rendah-menengah di mana keheningan EMI diprioritaskan, pilih trafo toroidal linear; (2) untuk penguat PA daya tinggi ratusan/ribuan watt atau portabel, pilih SMPS terregulasi dengan filter EMI memadai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Catu daya linear 500 VA berbobot sekitar 4,5–5 kg, sementara SMPS LLC 500 W berdimensi setelapak tangan dengan bobot di bawah 0,6 kg dan menjaga tegangan rel konstan meski tegangan jala-jala turun 10%. Latihan: Jelaskan risiko bunyi siulan (beat frequency) apabila SMPS 100 kHz dan penguat Kelas D 105 kHz tidak disinkronkan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain detail transformator flyback/LLC (ranah Elektronika Daya).</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan spesifikasi arus rata-rata dan puncak dari Bab 5D. Sumber: Self (2013); Cordell (2019); Texas Instruments (2015), SLOA119B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggabungkan SMPS ber-ripple switching tinggi dengan penguat Kelas AB ber-PSRR buruk pada frekuensi 100 kHz tanpa tambahan filter pi LC di jalur DC.</p>
  </details>
  <details>
  <summary><h3>B. Perhitungan Kapasitor Filter Reservoir dan Ripple Tegangan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan kapasitas bank kapasitor elektrolit (C<sub>res</sub>) dan rating arus riak (ripple current) untuk menjaga tegangan minimum rel tetap aman.</p>
  <h4>Poin bahasan</h4>
  <p>Pendekatan pengisian-pengosongan penyearah gelombang penuh (100 Hz untuk jala-jala 50 Hz); perhitungan ΔV<sub>ripple</sub> terhadap arus beban DC; pentingnya parameter rating ripple current (I<sub>ripple(rms)</sub>) dan ESR agar kapasitor tidak mengembang/meledak; pembatasan arus inrush saat penyalaan (NTC/soft-start).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>C<sub>res</sub> ≈ I<sub>DC</sub> / (2 · f<sub>line</sub> · ΔV<sub>ripple</sub>) (gelombang penuh); V<sub>min</sub> = V<sub>peak</sub> − 2V<sub>diode</sub> − ΔV<sub>ripple</sub>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penentuan reservoir: (1) tetapkan riak puncak-ke-puncak maksimum (biasanya 10% dari V<sub>DC</sub> pada beban penuh), (2) hitung C<sub>res</sub> minimum untuk arus kontinu maksimum, (3) pastikan rating tegangan kapasitor ≥ 1,25× V<sub>peak</sub> saat jala-jala naik +10% (tanpa beban).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk rel +40 V dengan arus kontinu I<sub>DC</sub> = 2,5 A pada jala-jala 50 Hz (f<sub>ripple</sub> = 100 Hz) dan target ΔV<sub>ripple</sub> = 3 V<sub>pp</sub>, diperlukan C<sub>res</sub> ≈ 2,5 / (100 × 3) = 8333 µF (gunakan 10.000 µF / 50 V atau 63 V low-ESR). Latihan: Hitung daya inrush jika kapasitor 20.000 µF diisi seketika pada puncak tegangan 56 V.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada catu daya linear penguat; kapasitor decoupling HF switching dibahas pada Bab 18.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi perhitungan ukuran trafo dan penyearah Bab 5D. Sumber: Self (2013); Cordell (2019); Texas Instruments (2015), SLOA119B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan kondisi jala-jala tanpa beban (+10%) saat memilih rating tegangan kapasitor, atau memilih kapasitor tanpa memeriksa batas arus riak RMS-nya.</p>
  </details>
  <details>
  <summary><h3>C. Modulasi Rel Catu Daya (PSU Rail Modulation) dan Impedansi Dinamis</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis bagaimana induksi arus pulsa pengisian 100 Hz dan penurunan tegangan rel memengaruhi distorsi harmonisa penguat.</p>
  <h4>Poin bahasan</h4>
  <p>Gelombang gergaji 100 Hz yang menumpang pada arus puncak sinyal audio; kopling magnetik dari kawat arus penyearah ber-di/dt tinggi ke jalur sinyal masukan peka; perancangan impedansi sumber daya rendah di pita audio 20 Hz–20 kHz.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Z<sub>PSU</sub>(f) = impedansi dinamis catu daya (Ω); THD<sub>supply</sub> = distorsi akibat kopling rel.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah mitigasi kopling suplai: (1) pisahkan jalur arus pulsa pengisian dari trafo→dioda→kapasitor agar tidak melewati PCB audio, (2) pasang kapasitor film bypass 100 nF–1 µF paralel kapasitor elektrolit besar untuk menurunkan impedansi HF, (3) jauhkan penyearah dan trafo dari tahap input diferensial.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Penguat Kelas AB berdaya tinggi sering menunjukkan harmonisa 100 Hz dan 300 Hz di kurva FFT beban 4 Ω meskipun sinyal uji 1 kHz murni, karena modulasi impedansi rel catu daya (Self, 2013). Latihan: Jelaskan mengapa kapasitor elektrolit berkapasitas besar yang dipasang jauh dari transistor output tetap kalah efektif terhadap distorsi HF dibanding kapasitor lokal 100 µF.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup desain regulator tegangan seri linier arus tinggi untuk tahap output.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan kualitas catu daya langsung dengan metrik THD+N Bab 1C dan layout PCB Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyambungkan ground penguat di tengah antara dioda penyearah dan kapasitor reservoir alih-alih langsung di kaki kapasitor (titik bintang tenang).</p>
  </details>
  <details>
  <summary><h3>D. Rasio Penolakan Catu Daya (PSRR) pada Kelas AB versus Kelas D</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan kemampuan penolakan riak catu daya terhadap keluaran speaker pada topologi Kelas AB dan Kelas D (tanpa/dengan umpan balik).</p>
  <h4>Poin bahasan</h4>
  <p>Definisi PSRR = 20 log<sub>10</sub>(ΔV<sub>supply</sub> / ΔV<sub>out</sub>); penyebab PSRR Kelas AB turun tajam di frekuensi &gt; 1 kHz akibat peluruhan penguatan loop terbuka A<sub>OL</sub>; kerentanan ekstrem Kelas D open-loop (PSRR ≈ 0 dB untuk modulasi langsung!) versus perbaikan drastis pada Kelas D closed-loop / self-oscillating (PSRR 60–80 dB).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>PSRR(dB) = 20 · log<sub>10</sub>(ΔV<sub>rel</sub> / ΔV<sub>out</sub>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pengujian PSRR: (1) suntikkan sinyal ripple AC terkontrol (misal 1 V<sub>pp</sub> pada 100 Hz, 1 kHz, dan 20 kHz) ke rel suplai DC, (2) ukur amplitudo ripple yang lolos ke terminal beban speaker (saat input di-ground-kan), (3) hitung PSRR dalam dB.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Penguat Kelas D open-loop dengan riak suplai 1 V<sub>pp</sub> dan indeks modulasi 0,5 langsung meneruskan riak 0,5 V<sub>pp</sub> ke speaker (PSRR hanya 6 dB!), sedangkan penguat Kelas D closed-loop berumpan balik kuat mampu menahannya hingga di bawah 1 mV<sub>pp</sub> (PSRR &gt; 60 dB). Latihan: Hitung tegangan dengung 100 Hz di speaker jika PSRR = 54 dB dan ripple rel = 2 V<sub>pp</sub>.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada penolakan ripple diferensial rel; penolakan derau mode bersama BTL telah dibahas di Bab 9D.</p>
  <h4>Keterkaitan</h4>
  <p>Mengacu pada arsitektur umpan balik Bab 8A dan Bab 10D/13D. Sumber: Self (2013); Cordell (2019); Texas Instruments (2015), SLOA119B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan catu daya ber-ripple tinggi untuk modul Kelas D sederhana tanpa memeriksa apakah modulatornya bertipe open-loop atau closed-loop.</p>
  </details>
  <details>
  <summary><h3>E. Mitigasi Ground Loop dan Topologi Star Grounding</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendesain skema pentanahan bintang (star ground) yang mencegah arus beban tinggi speaker menggeser tegangan referensi sinyal masukan.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi ground loop dan tegangan galat V<sub>err</sub> = I<sub>load</sub> · R<sub>ground</sub>; pemisahan mutlak jalur Power Ground (arus beban speaker + arus balik kapasitor) dari Signal Ground (input, jaringan umpan balik NFB, bias); penyatuan kedua ground tepat di satu titik (titik bintang pada kapasitor reservoir); sambungan ground sasis melalui resistor 10 Ω/2 W paralel 100 nF + dioda bridge pengaman (ground breaker).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>V<sub>err(gnd)</sub> = I<sub>L</sub> · R<sub>trace</sub>; R<sub>gnd-lift</sub> = 10 Ω (resistor pemutus loop sasis).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur penelusuran ground: (1) gambar garis arus balik beban speaker menuju titik minus/tengah kapasitor reservoir, (2) pastikan tidak ada sepotong pun jalur arus masukan yang menumpang di jalur tersebut, (3) hubungkan ground sinyal dengan jalur tipis terpisah ke titik bintang utama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Arus beban 5 A yang melewati jalur tembaga PCB dengan resistansi hanya 10 mΩ sudah menciptakan tegangan jatuh 50 mV; jika masuk ke referensi sinyal masukan sensitivitas 1 V, tegangan tersebut langsung memunculkan dengung/distorsi −26 dB! Latihan: Identifikasi kesalahan ground loop paling umum ketika dua kanal stereo berbagi satu catu daya dan satu soket input RCA.</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada penguat daya internal; sistem audio panggung jarak jauh (balanced XLR/transformer) berada di luar fokus buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi panduan dasar sebelum diterjemahkan ke lapisan tembaga PCB pada Bab 18. Sumber: Self (2013); Cordell (2019); Texas Instruments (2015), SLOA119B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyambungkan ground speaker langsung ke dekat ground soket RCA masukan di PCB alih-alih menariknya langsung ke titik tengah kapasitor catu daya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Sirkuit Proteksi, Reliabilitas, dan Keselamatan Kelistrikan</h2></summary>
<p><strong>Catatan:</strong> Bab ini merancang sirkuit pelindung perangkat semikonduktor maupun pengeras suara terhadap berbagai mode kegagalan: hubung singkat, tegangan DC di keluaran, panas berlebih, bunyi hentakan start-up, dan batas keselamatan kelistrikan.</p>
  <details>
  <summary><h3>A. Proteksi Arus Lebih (OCP) dan Pembatasan Foldback Linear</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merancang rangkaian pembatas arus aktif untuk melindungi transistor output Kelas AB ketika terminal speaker mengalami hubung singkat.</p>
  <h4>Poin bahasan</h4>
  <p>Pembatasan arus konstan sederhana (single-slope) versus pembatasan foldback yang memangkas batas arus saat V<sub>CE</sub> membesar demi menjaga lintasan di dalam SOA; sensor arus memakai tegangan jatuh di resistor emitor R<sub>E</sub>; bahaya pemicuan palsu (nuisance tripping) pada beban reaktif berat yang merusak kualitas suara.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>I<sub>limit</sub> ≈ V<sub>BE(prot)</sub> / R<sub>E</sub> (pembatas sederhana); P<sub>SC</sub> = V<sub>CC</sub> · I<sub>SC</sub>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur desain proteksi arus: (1) tentukan batas arus puncak aman terhadap kurva SOA pada suhu panas, (2) pasang pembagi tegangan dari kolektor-emitor ke basis transistor pembatas untuk membentuk kemiringan foldback, (3) verifikasi saat uji hubung singkat 10 detik bahwa transistor tetap berada di batas aman.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada R<sub>E</sub> = 0,22 Ω dan V<sub>BE</sub> transistor proteksi 0,65 V, batas arus sederhana jatuh di sekitar 0,65 / 0,22 ≈ 2,95 A (terlalu kecil untuk 100 W/4 Ω!). Dengan pembagi tegangan pengali 2×, batas arus bisa disetel sekitar 6–8 A saat beban normal lalu dilipat turun saat hubung singkat. Latihan: Mengapa pembatas foldback yang terlalu agresif dapat membuat penguat gagal pulih pada beban induktif?</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada proteksi linear Kelas AB; proteksi OCP lossless Kelas D telah dibahas pada Bab 11F.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga lintasan kerja tetap di dalam kurva Safe Operating Area Bab 2C. Sumber: Self (2013); Cordell (2019); Rashid (2011), Bab 11.10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyetel batas arus proteksi terlalu dekat ke arus puncak beban resistif tanpa mempertimbangkan arus puncak beban reaktif speaker.</p>
  </details>
  <details>
  <summary><h3>B. Proteksi Tegangan DC di Output (DC Speaker Protection Relay)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merancang detektor tegangan DC diferensial dan sirkuit relai untuk memutus speaker seketika apabila terjadi kegagalan transistor output.</p>
  <h4>Poin bahasan</h4>
  <p>Bahaya kerusakan kumparan suara speaker jika rel +V<sub>CC</sub> atau −V<sub>CC</sub> bocor ke terminal keluaran (khususnya penguat OCL tanpa kapasitor kopling); filter low-pass RC pada input detektor DC (f<sub>c</sub> &lt; 1 Hz) agar nada bass 20 Hz tidak memicu relai; penyearah/detektor jendela polaritas ganda (+DC dan −DC); rating arus/tegangan DC kontak relai.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>τ<sub>det</sub> = R<sub>det</sub> · C<sub>det</sub>; V<sub>DC(trip)</sub> ≈ ±1,0 V hingga ±2,0 V (ambang deteksi).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah desain detektor DC: (1) rancang filter low-pass dengan R = 100 kΩ dan C = 100 µF (f<sub>c</sub> ≈ 0,016 Hz, tahan terhadap gelombang 20 Hz namun cepat memicu saat DC penuh), (2) gunakan komparator polaritas ganda atau pasangan NPN/PNP komplementer, (3) pilih relai dengan kemampuan memutus busur DC berarus tinggi (atau hubungkan ke pengamanan muting/crowbar).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada tegangan DC +40 V ke speaker 8 Ω, daya panas kontinu mencapai 200 W (membakar kumparan suara dalam hitungan detik). Detektor dengan τ<sub>det</sub> yang tepat harus memutus relai dalam &lt; 0,5–1 detik sebelum suhu kawat kumparan merusak perekatnya. Latihan: Jelaskan bahaya arc (busur api) yang dapat melas kontak relai AC biasa ketika dipaksa memutus tegangan DC 50 V.</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada proteksi terminal speaker; sekering catu daya utama dibahas sebagai perlindungan sekunder.</p>
  <h4>Keterkaitan</h4>
  <p>Mengamankan arsitektur OCL (Bab 5F) dan BTL (Bab 9C) yang tidak memakai kapasitor kopling seri. Sumber: Self (2013); Cordell (2019); Rashid (2011), Bab 11.10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan satu kapasitor elektrolit berpolaritas biasa (bukan bipolar/NP) pada input detektor DC sehingga gagal mendeteksi tegangan kegagalan polaritas terbalik.</p>
  </details>
  <details>
  <summary><h3>C. Proteksi Suhu Berlebih (OTP) dan Anti-Pop/Thump Start-Up</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merancang sirkuit penunda sambungan speaker saat penyalaan/pemadaman serta pemutus otomatis saat suhu heat sink melampaui ambang bahaya.</p>
  <h4>Poin bahasan</h4>
  <p>Mekanisme lonjakan bias (start-up/turn-off thump) saat kapasitor catu daya mengisi atau mengosongkan tidak serentak; rangkaian penunda relai 2–5 detik saat ON dan pemutus cepat (&lt; 50 ms) saat listrik AC terputus; saklar termal bimetal (N.C./N.O.) atau sensor NTC/PTC pada heatsink untuk OTP pada ambang 85°C–95°C.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>T<sub>trip(OTP)</sub> = 85°C–95°C (pada permukaan heatsink); t<sub>delay(ON)</sub> = 2–5 detik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur perancangan gabungan: (1) sambungkan sensor termal ke pin shutdown/mute IC Kelas D atau koil relai speaker Kelas AB, (2) berikan histeresis suhu (10°C–15°C) agar relai tidak berbunyi 'klik-klak' di ambang trip, (3) catu koil relai langsung dari lilitan AC terpisah atau segera lepas saat tegangan AC hilang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Detektor kehilangan tegangan AC yang memantau pulsa setengah gelombang sebelum kapasitor reservoir besar mampu memutus koil relai speaker dalam &lt; 30 ms—jauh sebelum tegangan rel DC jatuh dan menghasilkan suara hentakan 'BUM!' di speaker. Latihan: Mengapa histeresis 10°C wajib ditambahkan pada sirkuit OTP elektronik berbasis komparator NTC?</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada rangkaian proteksi tingkat papan penguat daya.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi strategi mitigasi risiko termal dari Bab 14–15. Sumber: Self (2013); Cordell (2019); Rashid (2011), Bab 11.10.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil daya pemutus relai speaker dari rel DC utama berkapasitor besar sehingga saat saklar daya dimatikan, relai masih menempel lama dan membiarkan bunyi 'thump' terdengar.</p>
  </details>
  <details>
  <summary><h3>D. Pembatasan SOA Dinamis dan Pengujian Ketahanan Hubung Singkat</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi keandalan proteksi penguat saat terjadi hubung singkat terminal keluaran di berbagai kondisi fasa sinyal dan suhu.</p>
  <h4>Poin bahasan</h4>
  <p>Pengaruh energi induktif kabel saat pelepasan hubung singkat; pengujian short-circuit kontinu versus intermiten; sekering rel DC (fast-blow vs slow-blow) sebagai lapisan pengaman terakhir bila transistor gagal hubung singkat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>I<sup>2</sup>t = integral energi leleh sekering (A<sup>2</sup>·s); V<sub>rail</sub> = tegangan suplai DC.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pengujian proteksi aman: (1) gunakan catu daya berbatas arus (current-limited bench PSU) atau variac+bohlam seri (dim-bulb tester) pada percobaan pertama, (2) hubung-singkatkan terminal beban melalui saklar pada level sinyal rendah terlebih dulu, (3) naikkan daya bertahap sambil memantau bentuk gelombang proteksi di osiloskop.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menggunakan dim-bulb tester (lampu pijar 60–100 W seri di jalur primer AC) saat menyalakan penguat rakitan baru membatasi arus ke &lt; 0,5 A jika ada hubung singkat, mencegah kerusakan berantai pada seluruh pasangan transistor daya. Latihan: Jelaskan perbedaan fungsi antara sekering rel DC internal versus sekering primer AC.</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada metodologi uji keandalan penguat; protokol keselamatan umum dirangkum di subbab E.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan konsep SOA Bab 2C dan proteksi arus Bab 17A. Sumber: Self (2013); Cordell (2019); Rashid (2011), Bab 11.10.</p>
  <h4>Kesalahan umum</h4>
  <p>Melakukan uji hubung singkat pertama langsung pada colokan jala-jala penuh tanpa dim-bulb tester atau batas arus.</p>
  </details>
  <details>
  <summary><h3>E. Standar Keselamatan Kelistrikan Audio dan Isolasi Pelindung</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan prinsip dasar keselamatan kelistrikan untuk perangkat audio bertenaga jala-jala (mengacu konsep umum IEC 62368-1).</p>
  <h4>Poin bahasan</h4>
  <p>Kelas isolasi perangkat (Kelas I dengan PE ground sasis vs Kelas II isolasi ganda); jarak rambat (creepage) dan jarak bebas (clearance) pada PCB antara sisi primer AC dan sekunder audio; proteksi suhu sentuh permukaan luar heatsink; bahaya muatan sisa kapasitor reservoir setelah listrik dicabut (bleeder resistor).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>τ<sub>bleed</sub> = R<sub>bleed</sub> · C<sub>res</sub>; P<sub>bleed</sub> = V<sub>DC</sub><sup>2</sup> / R<sub>bleed</sub>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur keselamatan dasar: (1) pastikan jarak creepage/clearance memadai antara jalur jala-jala AC dan jalur sinyal sentuh, (2) pasang resistor bleeder paralel kapasitor reservoir agar tegangan turun ke &lt; 60 V DC (batas aman sentuh rendah) dalam beberapa detik setelah mati, (3) gunakan sekering termal terpasang di transformator.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk kapasitor bank 10.000 µF pada 50 V DC, resistor bleeder 4,7 kΩ (rating 1–2 W, disipasi 0,53 W) mengosongkan tegangan hingga aman (~18 V) dalam sekitar τ = 47 detik (gunakan 2,2 kΩ/2 W untuk pengosongan &lt; 25 detik). Latihan: Sebutkan bahaya menguji PCB penguat dengan trafo tidak terisolasi atau dengan membuka pin PE sasis.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya merangkum prinsip rekayasa keselamatan dasar; bukan panduan sertifikasi hukum IEC 62368-1 penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Memberikan landasan keselamatan kerja yang wajib dipatuhi saat pengukuran daya tinggi di Bab 19. Sumber: Self (2013); Cordell (2019); Rashid (2011), Bab 11.10.</p>
  <h4>Kesalahan umum</h4>
  <p>Melepas resistor bleeder demi penghematan daya sehingga kapasitor bank tetap menyimpan tegangan berbahaya puluhan volt berjam-jam setelah penguat dimatikan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Tata Letak PCB untuk Penguat Linear Arus Tinggi dan Kelas D</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan teknik tata letak papan sirkuit cetak (PCB) agar desain skematik yang baik tidak rusak oleh induktansi parasitik, kopling magnetik, resistansi jejak tembaga, pemanasan berlebih, maupun kegagalan EMC.</p>
  <details>
  <summary><h3>A. Pemisahan Jalur Arus Tinggi dan Sinyal Referensi (Kelvin Sensing)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merancang rute tembaga PCB yang memisahkan area loop arus besar transistor output dari sirkuit tegangan rendah input dan umpan balik.</p>
  <h4>Poin bahasan</h4>
  <p>Konsep Kelvin connection untuk titik ambil sampel umpan balik NFB (ambil langsung dari terminal output/konektor speaker setelah junction emitor); pemisahan zona PCB: (1) input &amp; diferensial, (2) VAS &amp; driver, (3) output daya tinggi, (4) catu daya; penghindaran jejak paralel panjang antara kabel output dan kabel input.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>ΔV<sub>drop</sub> = I<sub>pk</sub> · R<sub>trace</sub>; R<sub>trace</sub> = ρ · L / (W · T).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penataan tata letak: (1) tempatkan konektor input di sisi berlawanan dengan konektor output speaker dan trafo AC, (2) arahkan kabel pasangan suplai ±V dan return saling berpilin atau bertumpuk di lapisan PCB berlawanan guna membatalkan medan magnet, (3) ambil titik NFB melalui jalur tipis tersendiri dari persimpangan beban.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jejak tembaga 1 oz (35 µm) selebar 2 mm sepanjang 10 cm memiliki resistansi sekitar 24 mΩ; arus beban 5 A menghasilkan jatuh tegangan 120 mV yang dapat merusak THD jika berada di dalam jalur referensi sinyal. Latihan: Tentukan lebar jejak minimum untuk arus kontinu 6 A dengan kenaikan suhu 20°C pada tembaga 2 oz.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada PCB dua lapis maupun multi-lapis standar FR-4.</p>
  <h4>Keterkaitan</h4>
  <p>Menerjemahkan topologi star grounding Bab 16E ke geometri fisik papan. Sumber: Self (2013); Cordell (2019); Infineon (2013), AN-1138.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil jalur umpan balik negatif dari kaki salah satu transistor output sebelum titik temu seluruh pasangan paralel sehingga menimbulkan ketidakseimbangan distorsi.</p>
  </details>
  <details>
  <summary><h3>B. Meminimalkan Luas Loop Switching ber-di/dt Tinggi pada Kelas D</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mereduksi induktansi parasitik loop daya pada tahap jembatan Kelas D untuk menekan lonjakan tegangan (ringing) dan emisi EMI.</p>
  <h4>Poin bahasan</h4>
  <p>Identifikasi hot loop utama Kelas D: kapasitor decoupling bus DC (+) → MOSFET high-side → MOSFET low-side → kapasitor decoupling (−); hubungan linier antara luas loop (cm<sup>2</sup>), induktansi parasitik (tipikal ~1 nH/mm), dan lonjakan V = L·di/dt; teknik penggunaan ground plane padat langsung di lapisan bawah (Layer 2).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>V<sub>overshoot</sub> = L<sub>loop</sub> · (di/dt); P<sub>rad</sub> ∝ A<sub>loop</sub><sup>2</sup> · f<sup>4</sup>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur tata letak Kelas D: (1) letakkan kapasitor decoupling keramik X7R (100 nF–1 µF) sedekat mungkin (&lt; 3 mm) melintasi pin drain high-side dan source low-side, (2) buat simpul switching (SW node) sekecil dan sependek mungkin untuk membatasi kapasitansi antena RF, (3) tempatkan ground plane utuh tanpa celah di bawah seluruh jalur switching.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Memotong panjang total loop decoupling dari 40 mm menjadi 10 mm mengurangi induktansi parasitik sekitar 30 nH; pada laju perubahan arus 0,5 A/ns, lonjakan tegangan V = L·di/dt langsung anjlok dari 15 V menjadi hanya 3,75 V! Latihan: Mengapa memisahkan ground plane di bawah simpul SW node justru sering memperburuk emisi EMI?</p>
  <h4>Batas Cakupan</h4>
  <p>Khusus untuk tahap switching frekuensi tinggi Kelas D (250 kHz–1,2 MHz).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan kontrol dV/dt resistor gerbang (Bab 11C) dengan tata letak fisik papan. Sumber: Self (2013); Cordell (2019); Infineon (2013), AN-1138.</p>
  <h4>Kesalahan umum</h4>
  <p>Meletakkan kapasitor decoupling bus DC beberapa sentimeter dari pin MOSFET demi merapikan tampilan barisan komponen di PCB.</p>
  </details>
  <details>
  <summary><h3>C. Kapasitor Decoupling Lokal dan Impedansi Jejak Tembaga</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih kombinasi kapasitor elektrolit bulk dan keramik decoupling berimpedansi rendah guna melayani arus pulsa frekuensi tinggi maupun rendah.</p>
  <h4>Poin bahasan</h4>
  <p>Model RLC seri kapasitor nyata (ESR dan ESL); frekuensi resonansi diri (SRF) di mana kapasitor berubah sifat menjadi induktif; kombinasi paralel: elektrolit besar (100–470 µF) untuk pulsa rendah + keramik X7R (100 nF–1 µF) untuk pulsa nanodetik; risiko anti-resonansi antar-nilai kapasitor.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>SRF = 1 / (2π · √(L<sub>ESL</sub> · C)); Z<sub>C</sub>(f) = √[ESR<sup>2</sup> + (ωL<sub>ESL</sub> − 1/ωC)<sup>2</sup>].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penentuan decoupling: (1) pasang minimal 1 kapasitor keramik SRF tinggi tepat di pin suplai tiap IC driver dan pasangan MOSFET, (2) tambahkan kapasitor bulk lokal untuk melayani arus puncak pulsa audio, (3) gunakan minimal dua via paralel saat menghubungkan pad decoupling ke plane ground guna memotong ESL.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kapasitor 100 nF paket 0603 dengan ESL 0,6 nH memiliki SRF sekitar 20,5 MHz—jauh lebih efektif meredam dering MHz dibandingkan kapasitor radial bertungkai panjang dengan ESL 10 nH (SRF hanya 5 MHz). Latihan: Bandingkan jumlah daya panas yang hilang di kapasitor decoupling bila ESR naik dari 20 mΩ ke 200 mΩ.</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada decoupling daya pada papan penguat.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi perencanaan kapasitor reservoir utama di Bab 16B. Sumber: Self (2013); Cordell (2019); Infineon (2013), AN-1138.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang hanya satu kapasitor elektrolit besar untuk IC gate driver switching tanpa kapasitor keramik lokal 100 nF/1 µF di pin V<sub>CC</sub> dan V<sub>B</sub>-V<sub>S</sub>.</p>
  </details>
  <details>
  <summary><h3>D. Manajemen Termal PCB (Thermal Vias dan Copper Pour)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merancang jalur pelepasan panas melalui tembaga PCB untuk IC Kelas D paket permukaan (QFN, HTSSOP, PowerPAD) tanpa heatsink besar.</p>
  <h4>Poin bahasan</h4>
  <p>Konduksi panas vertikal melalui matriks thermal vias dari exposed pad IC ke copper pour lapisan dalam/bawah; spesifikasi diameter lubang via (0,2–0,3 mm) dan pitch (~1 mm) untuk mencegah penyedotan timah (solder wicking); perkiraan R<sub>θJA</sub> efektif berdasarkan luas area tembaga (1–4 inci<sup>2</sup>) dan ketebalan tembaga (1 oz vs 2 oz).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>R<sub>θ(via)</sub> ≈ L<sub>pcb</sub> / (k<sub>cu</sub> · A<sub>cu</sub>); N<sub>via</sub> = jumlah lubang via paralel.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur tata letak thermal pad: (1) isi seluruh area exposed pad dengan matriks thermal vias 0,3 mm berjarak 1 mm yang terhubung ke bidang tembaga utuh di sisi bawah, (2) gunakan ketebalan tembaga 2 oz (70 µm) untuk daya &gt; 20 W tanpa heatsink eksternal, (3) pastikan tidak ada komponen peka suhu (seperti kapasitor elektrolit) menempel di tepi zona panas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada IC Kelas D paket HTSSOP PowerPAD, menambah luas area tembaga 2 oz dari 1 cm<sup>2</sup> menjadi 10 cm<sup>2</sup> dengan matriks thermal vias dapat memangkas R<sub>θJA</sub> dari ~65 °C/W menjadi sekitar 25–30 °C/W, melipatgandakan kapasitas daya kontinu aman. Latihan: Mengapa via terlalu besar (&gt; 0,6 mm) tanpa sumbat/tented justru merusak kualitas penyolderan reflow?</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada pendinginan PCB penguat SMD; heatsink logam ekstrusi dibahas di Bab 15.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi kajian manajemen termal Bab 14 untuk desain ringkas modern. Sumber: Self (2013); Cordell (2019); Infineon (2013), AN-1138.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyambungkan exposed pad IC Kelas D dengan pola thermal relief jari-jari tipis (spoke) alih-alih koneksi tembaga penuh, yang justru memblokir perpindahan panas.</p>
  </details>
  <details>
  <summary><h3>E. Pengendalian EMI dan Kompatibilitas Elektromagnetik (EMC)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan teknik peredaman interferensi elektromagnetik terkonduksi dan teradiasi agar penguat Kelas D lolos pra-kepatuhan standar industri.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan emisi mode diferensial vs mode bersama; penggunaan choke mode bersama (common-mode choke) di jalur input DC dan AC; penempatan shield logam/ferit di atas induktor filter LC; teknik jitter/spread-spectrum pada clock PWM; pengujian sniffer near-field probe H/E di laboratorium.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>f<sub>EMI</sub> = harmonisa ke-n dari f<sub>sw</sub> (hingga pita 30–300 MHz).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pra-kepatuhan EMC: (1) gunakan probe near-field untuk menemukan titik panas radiasi di papan PCB, (2) evaluasi apakah dering berasal dari tepi switching cepat (tambah R<sub>G</sub> atau snubber RC) atau dari kabel speaker (tambah ferrite bead/filter CM), (3) isolasi sirkuit input analog dari medan magnet induktor output.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menambahkan RC snubber (10 Ω + 470 pF) melintasi simpul SW ke ground dapat memangkas puncak dering 120 MHz sebesar 10–15 dB dengan tambahan rugi daya kurang dari 0,3 W. Latihan: Identifikasi tiga sumber utama emisi teradiasi pada papan penguat Kelas D stereo 100 W.</p>
  <h4>Batas Cakupan</h4>
  <p>Panduan rekayasa desain dan pra-kepatuhan; bukan panduan administrasi uji sertifikasi resmi FCC/CE/CISPR.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan seluruh rekomendasi layout Bab 18 dan proteksi EMI kabel Bab 13C. Sumber: Self (2013); Cordell (2019); Infineon (2013), AN-1138.</p>
  <h4>Kesalahan umum</h4>
  <p>Meletakkan induktor output Kelas D tanpa perisai bersebelahan langsung sehingga sumbu medan magnetnya sejajar, memicu crosstalk dan distorsi antar-kanal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Pengukuran, Karakterisasi, dan Uji Kinerja Penguat Daya</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyediakan protokol eksperimen laboratorium yang dapat diulang untuk menguji daya kontinu, THD+N, intermodulasi, efisiensi, damping factor, respons transien, dan prosedur keselamatan pengujian daya tinggi.</p>
  <details>
  <summary><h3>A. Pengukuran Daya RMS Kontinu dan Daya Puncak pada Dummy Load</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menetapkan metode baku mengukur daya keluaran sinusoidal maksimum (sebelum clipping) pada beban resistif non-induktif.</p>
  <h4>Poin bahasan</h4>
  <p>Pemilihan dummy load non-induktif rating ≥ 2× daya uji (4 Ω / 8 Ω); penentuan ambang batas clipping (umumnya THD = 1% atau 0,1% sesuai FTC/AES); pemantauan penurunan tegangan rel catu daya (rail sag) selama uji kontinu; penggunaan probe diferensial pada mode BTL.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>P<sub>RMS</sub> = V<sub>rms</sub><sup>2</sup> / R<sub>dummy</sub>; V<sub>rms</sub> = V<sub>pp</sub> / (2√2) (gelombang sinus murni).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur uji daya kontinu: (1) hubungkan dummy load 8 Ω non-induktif dan pastikan terendam/berpendingin memadai, (2) suntikkan sinus 1 kHz dan naikkan level hingga THD+N tepat menyentuh 0,1% (atau clipping awal terlihat di osiloskop), (3) ukur V<sub>rms</sub> dengan multimeter True-RMS berbandwidth memadai atau audio analyzer, (4) hitung P<sub>RMS</sub>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Penguat stereo menghasilkan 28,3 V<sub>rms</sub> pada 8 Ω saat THD = 0,1%, setara daya 28,3<sup>2</sup> / 8 = 100,1 W per kanal. Pada uji BTL, gunakan dua probe terisolasi atau probe diferensial—jangan pernah menjepit klip ground ke terminal negatif BTL! Latihan: Hitung kesalahan pembacaan daya jika dummy load 8 Ω naik menjadi 8,4 Ω akibat pemanasan kawat.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada beban resistif murni; tidak mewakili pengujian puncak musik dinamis.</p>
  <h4>Keterkaitan</h4>
  <p>Mengonfirmasi perhitungan analitis daya pada Bab 3, 5, 6, 9, dan 10. Sumber: Self (2013); Cordell (2019); Texas Instruments (2015), SLOA119B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjepit klip ground osiloskop meja ke salah satu kaki speaker penguat BTL sehingga langsung membakar tahap output.</p>
  </details>
  <details>
  <summary><h3>B. Kurva THD+N terhadap Daya Output dan Frekuensi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membaca dan menafsirkan grafik THD+N vs Power dan THD+N vs Frequency guna mendiagnosis masalah desain spesifik penguat.</p>
  <h4>Poin bahasan</h4>
  <p>Bentuk khas kurva THD+N vs daya: lereng turun di daya kecil (didominasi noise floor), lembah datar di daya menengah (didominasi distorsi crossover/linearitas), dan dinding vertikal di daya puncak (clipping); penggunaan filter AES17 (bandwidth 20 kHz tajam) saat mengukur penguat Kelas D agar residu switching 400 kHz tidak memalsukan pembacaan THD+N.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>THD+N(dB) = 20 · log<sub>10</sub>(THD+N(%)/100).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur uji kurva THD+N: (1) setel bandwidth pengukuran ke 20 Hz–20 kHz (dan aktifkan filter pasif AES17 khusus Kelas D!), (2) sapu daya dari 10 mW hingga 1% THD pada tiga frekuensi: 100 Hz, 1 kHz, dan 10–20 kHz, (3) identifikasi kenaikan kurva di frekuensi tinggi sebagai indikator slew rate atau loop gain rendah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika kurva THD+N Kelas AB pada 1 kHz bernilai 0,005% tetapi pada 10 kHz melompat ke 0,08%, hal tersebut menandakan keterbatasan NFB atau distorsi switching/crossover tahap output (Self, 2013). Pada Kelas D tanpa filter AES17, angka THD+N bisa tampak buruk (&gt;1%) akibat kebocoran carrier 400 kHz semata. Latihan: Gambarkan secara skematik letak zona noise floor, linearitas, dan clipping pada kurva THD+N vs Power.</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada interpretasi pengujian standar; desain instrumen audio analyzer di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan secara langsung metrik teoritis Bab 1C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengukur THD+N penguat Kelas D dengan audio analyzer bandwidth lebar tanpa filter AES17 eksternal sehingga angka terdistorsi oleh residu frekuensi pembawa.</p>
  </details>
  <details>
  <summary><h3>C. Pengujian Distorsi Intermodulasi (SMPTE IMD dan CCIF)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguji non-linearitas penguat menggunakan sinyal ganda guna mengungkap cacat transien yang tersembunyi oleh uji sinus tunggal 1 kHz.</p>
  <h4>Poin bahasan</h4>
  <p>Metode SMPTE (60 Hz + 7 kHz, rasio amplitudo 4:1) yang peka terhadap cacat bias, crossover, dan rail sag frekuensi rendah; metode CCIF/ITU (19 kHz + 20 kHz, rasio 1:1) untuk mendeteksi selisih frekuensi 1 kHz akibat keterbatasan slew rate dan dead-time Kelas D di ujung atas pita audio.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>f<sub>IMD(SMPTE)</sub> = 7 kHz ± n·60 Hz; f<sub>IMD(CCIF)</sub> = 1 kHz (produk orde 2) dan 18/21 kHz (orde 3).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pengujian: (1) campurkan dua nada uji sesuai rasio standar dari generator sinyal berdistorsi rendah, (2) jalankan pada level 1 W dan 50% daya maksimum, (3) amati spektrum FFT pada audio analyzer untuk mengukur tinggi nada sideband atau nada selisih 1 kHz.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah penguat dapat tampil sangat bersih pada uji sinus 1 kHz (0,005%), tetapi saat diuji CCIF 19+20 kHz memunculkan puncak selisih 1 kHz yang tinggi akibat keterbatasan kompensasi Miller atau waktu mati Kelas D. Latihan: Jelaskan keunggulan uji CCIF dibandingkan THD tunggal pada 20 kHz saat bandwidth alat uji hanya sampai 22 kHz.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada dua standar IMD utama (SMPTE dan CCIF).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pengujian harmonisa tunggal subbab B. Sumber: Self (2013); Cordell (2019); Texas Instruments (2015), SLOA119B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan uji sinus tunggal 1 kHz pada 1 W sudah cukup membuktikan kualitas linearitas di seluruh pita suara.</p>
  </details>
  <details>
  <summary><h3>D. Pengukuran Efisiensi dan Pemetaan Kurva Disipasi Termal</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengukur efisiensi listrik nyata η dan memverifikasi keakuratan prediksi anggaran panas P<sub>D</sub> di bangku laboratorium.</p>
  <h4>Poin bahasan</h4>
  <p>Pengukuran daya input DC (V<sub>DC</sub> × I<sub>DC</sub> menggunakan shunt/clamp-on akurat) atau daya AC primer (dengan Wattmeter True-RMS yang menghitung power factor!); perbandingan kurva efisiensi terukur terhadap kurva teoretis Kelas A, AB, dan D; pencatatan suhu heatsink menggunakan kamera termal IR atau termokopel.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>η<sub>measured</sub> = P<sub>L(RMS)</sub> / P<sub>DC(in)</sub> × 100%; P<sub>D(measured)</sub> = P<sub>DC(in)</sub> − P<sub>L(RMS)</sub>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pemetaan termal: (1) ukur daya masuk dan keluar pada titik 10%, 25%, 40%, 75%, dan 100% daya maksimum, (2) hitung P<sub>D</sub> di tiap titik dan konfirmasi letak puncak panas Kelas AB (~40%) vs Kelas D (menaik monoton), (3) tunggu keseimbangan suhu heatsink di tiap titik kritis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat diukur pada daya keluaran 40 W/8 Ω, penguat Kelas D menarik 44,5 W dari suplai DC sehingga η = 89,9% dan P<sub>D</sub> = 4,5 W. Pada penguat Kelas AB di daya yang sama, daya suplai bisa mencapai 78 W sehingga P<sub>D</sub> = 38 W (lebih dari 8× lebih panas!). Latihan: Jelaskan mengapa menggunakan multimeter AC murah untuk mengukur daya input SMPS dari jala-jala menghasilkan angka efisiensi keliru.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada efisiensi konversi listrik; tidak mencakup analisis kerugian akustik speaker.</p>
  <h4>Keterkaitan</h4>
  <p>Memvalidasi perhitungan teoretis Bab 1B, Bab 3, Bab 5, dan Bab 10F. Sumber: Self (2013); Cordell (2019); Texas Instruments (2015), SLOA119B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan V<sub>AC</sub> dan I<sub>AC</sub> tanpa faktor daya (PF) pada input SMPS untuk menghitung efisiensi penguat.</p>
  </details>
  <details>
  <summary><h3>E. Pengujian Faktor Redaman (Damping Factor) dan Respons Transien</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengukur impedansi keluaran efektif Z<sub>out</sub> penguat secara eksperimental dan memeriksa kestabilan melalui gelombang persegi.</p>
  <h4>Poin bahasan</h4>
  <p>Metode pengukuran Z<sub>out</sub> dua beban (tanpa beban vs berbeban R<sub>L</sub>) atau injeksi arus balik; perhitungan Damping Factor DF = R<sub>L</sub> / Z<sub>out</sub> pada 100 Hz, 1 kHz, dan 10 kHz; hubunganDF dengan panjang kabel speaker (resistansi kabel 0,2 Ω langsung menghancurkan klaim DF 1000!); uji transien persegi 10 kHz berbeban kapasitif.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Z<sub>out</sub> = R<sub>L</sub> · [(V<sub>no-load</sub> / V<sub>load</sub>) − 1]; DF = R<sub>L</sub> / Z<sub>out</sub>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur uji damping factor: (1) ukur tegangan keluaran sinus 100 Hz tanpa beban (V<sub>nl</sub>), (2) pasang beban presisi 8 Ω (V<sub>l</sub>) pada level sama, (3) hitung Z<sub>out</sub> dan DF (atau gunakan metode beda tegangan kecil berpresisi tinggi). Periksa bahwa kabel uji ikut dikoreksi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika V<sub>nl</sub> = 10,00 V dan saat dibebani 8 Ω turun ke 9,92 V, maka Z<sub>out</sub> = 8 × (10/9,92 − 1) = 0,0645 Ω sehingga DF = 8 / 0,0645 ≈ 124. Penambahan kabel speaker murah beresistansi 0,2 Ω menurunkan DF sistem menjadi hanya 8 / 0,2645 ≈ 30! Latihan: Mengapa klaim pemasaran DF = 2000 di 1 kHz tidak berdampak nyata terhadap redaman bass di rumah?</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada pengukuran sinyal kecil hingga menengah pita audio.</p>
  <h4>Keterkaitan</h4>
  <p>Memvalidasi desain koil Thiele dan umpan balik negatif pada Bab 8 dan Bab 13D. Sumber: Self (2013); Cordell (2019); Texas Instruments (2015), SLOA119B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan resistansi kontak terminal dan kabel uji saat mengukur perbedaan tegangan beberapa milivolt untuk menghitung damping factor.</p>
  </details>
  <details>
  <summary><h3>F. Prosedur Keselamatan Pengujian Daya Tinggi di Laboratorium</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjalankan daftar periksa keselamatan kerja listrik dan akustik sebelum dan selama menguji penguat daya tinggi.</p>
  <h4>Poin bahasan</h4>
  <p>Bahaya sengatan listrik dari tegangan bus &gt; 60 V DC; penggunaan transformator isolasi jala-jala untuk keamanan pengukuran dengan osiloskop; pelindung pendengaran dan ventilasi asap solder/resistor panas; penutupan panel logam dan pembuangan muatan kapasitor reservoir sebelum menyentuh PCB.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>V<sub>safe(DC)</sub> ≤ 60 V DC (ambang umum tegangan sentuh rendah); t<sub>discharge</sub> = waktu pembuangan kapasitor.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Daftar periksa wajib sebelum menyalakan daya: (1) pastikan meja kerja kering dan bebas kawat lepas, (2) gunakan satu tangan saat menyentuh titik uji bertegangan tinggi, (3) sambungkan dummy load melalui soket kokoh, (4) pakai dim-bulb tester pada penyalaan perdana prototipe, (5) ukur sisa tegangan kapasitor sebelum memodifikasi rangkaian.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada penguat PA ±80 V DC (total 160 V antar rel!), satu kesalahan gesekan probe logam dapat memicu busur api berenergi tinggi dan cedera serius; disiplin penggunaan klip pengaman dan pengujian satu tangan wajib dijalankan. Latihan: Susun urutan aman mematikan penguat daya tinggi dan membongkar papan PCB untuk perbaikan.</p>
  <h4>Batas Cakupan</h4>
  <p>Panduan umum keselamatan lab elektronika daya rendah-menengah.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan standar keselamatan Bab 17E ke pelaksanaan seluruh uji Bab 19A–E. Sumber: Self (2013); Cordell (2019); Texas Instruments (2015), SLOA119B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menempelkan klip probe osiloskop sambil amplifier tetap menyala penuh atau bekerja pada tegangan bus DC tanpa memastikan kapasitor sudah benar-benar kosong.</p>
  </details>
</details>

<details>
<summary><h2>Bab 20: Sintesis Perbandingan Desain dan Studi Kasus Pemilihan Topologi</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum seluruh buku ke dalam matriks keputusan kuantitatif lintas kelas, menyajikan tiga studi kasus perancangan ujung-ke-ujung (Kelas AB 50 W, Kelas D filterless 10 W, dan Kelas D 200 W), serta meninjau tren semikonduktor pita lebar (GaN/SiC).</p>
  <details>
  <summary><h3>A. Matriks Keputusan Kuantitatif: Kelas A vs Kelas AB vs Kelas D</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan performa keseluruhan tiga arsitektur utama buku berdasarkan tujuh kriteria rekayasa terukur untuk pemilihan topologi yang objektif.</p>
  <h4>Poin bahasan</h4>
  <p>Evaluasi terstruktur pada: efisiensi nominal (1/3 daya dan penuh), disipasi panas diam &amp; maksimum, kompleksitas termal &amp; bobot heatsink, linearitas THD+N (20 Hz–20 kHz), tingkat risiko EMI/EMC, biaya sistem BOM (termasuk catu daya dan casing), dan kesesuaian terhadap aplikasi baterai/studio/PA.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Skor terbobot = Σ (w<sub>i</sub> · s<sub>i</sub>); Σ w<sub>i</sub> = 1,0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur penggunaan matriks keputusan: (1) tentukan bobot w<sub>i</sub> sesuai kebutuhan produk (misal efisiensi = 0,4 untuk baterai, linearitas = 0,4 untuk studio referensi), (2) berikan nilai terukur tiap kelas berdasarkan data bab-bab sebelumnya, (3) pilih topologi dengan skor total tertinggi dan verifikasi kendala mutlak (seperti batas suhu atau ukuran kotak).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk perangkat audio jinjing bertenaga sel Li-ion (bobot efisiensi + ukuran = 0,7), Kelas D unggul mutlak (efisiensi &gt;85% vs Kelas AB ~40% vs Kelas A &lt;10%). Untuk penguat headphone kelas studio 1 W, Kelas A tetap relevan karena disipasi absolutnya kecil. Latihan: Susun bobot matriks Anda sendiri untuk amplifier monitor studio 80 W dan tentukan pemenangnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup Kelas G/H yang berada di luar batas cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Mensintesis seluruh temuan kuantitatif Bab 1–19 menjadi alat bantu keputusan rekayasa. Sumber: Self (2013); Cordell (2019); Texas Instruments (2013), AN-1497; Infineon (2013), AN-1138 &amp; AN-1198.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih topologi berdasarkan mitos subjektif semata tanpa menghitung anggaran daya, panas, ukuran casing, dan biaya catu daya secara keseluruhan.</p>
  </details>
  <details>
  <summary><h3>B. Studi Kasus 1: Penguat Stereo 50 W/Kanal 8 Ω Kelas AB</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan alur desain penuh mulai dari spesifikasi target hingga perhitungan catu daya, transistor output, bias, dan ukuran heatsink untuk penguat ruang dengar.</p>
  <h4>Poin bahasan</h4>
  <p>Spesifikasi: 2×50 W RMS kontinu @ 8 Ω, THD+N &lt; 0,01% @ 1 kHz, T<sub>A</sub> = 40°C; penentuan tegangan rel ±33 V DC (margin headroom 4,7 V), trafo 2×24 V<sub>AC</sub> 225 VA, reservoir 2×10.000 µF/50 V; pasangan output EF2 (MJL21193/21194, R<sub>E</sub> = 0,22 Ω, I<sub>Q</sub> = 100 mA); perhitungan panas terburuk P<sub>D(max)</sub> = 2×20,3 W + idle; heatsink bersama R<sub>θSA</sub> ≤ 0,85 °C/W.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>V<sub>m</sub> = √(2·50·8) = 28,28 V; I<sub>pk</sub> = 3,54 A; P<sub>D(max,total)</sub> ≈ 40,5 W.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan validasi desain: (1) verifikasi ayunan tegangan dan drop saturasi di beban 8 Ω dan 4 Ω, (2) periksa SOA transistor dan stabilitas termal V<sub>BE</sub> multiplier, (3) pastikan margin fase dengan Zobel 10 Ω + 100 nF dan koil Thiele 2,2 µH, (4) hitung suhu sambungan T<sub>J</sub> pada 40% daya penuh di casing tertutup.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh hasil kunci: Dengan R<sub>θJC</sub> = 0,7 °C/W, R<sub>θCS</sub> = 0,4 °C/W (isolator Al<sub>2</sub>O<sub>3</sub> + pasta), R<sub>θSA</sub> = 0,8 °C/W, dan P<sub>D</sub> = 40,5 W total (10,1 W per transistor), diperoleh T<sub>S</sub> = 40 + 40,5×0,8 = 72,4°C dan T<sub>J</sub> = 72,4 + 10,1×1,1 = 83,5°C (margin sangat aman di bawah 150°C!). Latihan: Hitung ulang spesifikasi trafo dan heatsink jika penguat harus mendukung beban 4 Ω kontinu.</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada rancangan blok dan perhitungan angka utama; skematik PCB lengkap siap cetak bukan keluaran blueprint.</p>
  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 2, 5, 6, 7, 8, 14, 15, 16, dan 17 ke satu studi kasus linear. Sumber: Self (2013); Cordell (2019); Texas Instruments (2013), AN-1497; Infineon (2013), AN-1138 &amp; AN-1198.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan penurunan tegangan jala-jala saat menghitung tegangan AC sekunder trafo sehingga penguat gagal mencapai 50 W penuh pada tegangan rumah 210 V.</p>
  </details>
  <details>
  <summary><h3>C. Studi Kasus 2: Penguat Portabel Baterai 10 W Kelas D Filterless</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merancang sistem penguat audio portabel berdaya 10 W dengan catu daya baterai 12 V (3S Li-ion) memakai arsitektur BTL modulasi BD filterless.</p>
  <h4>Poin bahasan</h4>
  <p>Spesifikasi: 10 W RMS ke speaker internal 4 Ω (kabel &lt; 8 cm), baterai 3S Li-ion (9,0–12,6 V), target efisiensi &gt; 88% pada 5 W; pemilihan IC Kelas D filterless bermodulasi BD (prinsip TI AN-1497); evaluasi tegangan ayunan BTL (V<sub>pk</sub> ≈ 8,94 V, cukup pada V<sub>batt</sub> ≥ 10 V); mitigasi EMI memakai ferrite bead 120 Ω @ 100 MHz + 1 nF dan thermal vias di bawah pad PowerPAD.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>P<sub>L(max)</sub> = (11,1 − V<sub>drop</sub>)<sup>2</sup> / (2 × 4); P<sub>D</sub> = P<sub>L</sub> · (1/η − 1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan validasi desain: (1) pastikan tegangan baterai minimum tetap mendukung daya target (atau tambahkan boost converter bila wajib 10 W hingga sel habis), (2) periksa konsumsi arus diam &lt; 5 mA dan fitur shutdown, (3) verifikasi luas copper pour 2 oz di bawah pad IC agar T<sub>J</sub> &lt; 110°C tanpa heatsink logam, (4) ukur emisi RF pada kabel speaker.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh hasil kunci: Pada daya rata-rata musik 2 W dengan efisiensi 86%, disipasi IC hanya sekitar 0,33 W sehingga kenaikan suhu di atas PCB 2 oz hanya sekitar 10°C—memungkinkan casing plastik ringkas tertutup tanpa lubang kipas atau heatsink. Latihan: Tentukan berapa jam masa pakai baterai 3S 2500 mAh (27,75 Wh) pada rata-rata dengar 2 W tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Merupakan contoh desain tingkat sistem; tidak menggantikan panduan layout vendor IC spesifik.</p>
  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 10C, 13A–E, 14, dan 18D berbasis referensi TI SNAA034A. Sumber: Self (2013); Cordell (2019); Texas Instruments (2013), AN-1497; Infineon (2013), AN-1138 &amp; AN-1198.</p>
  <h4>Kesalahan umum</h4>
  <p>Merancang amplifier 10 W/4 Ω hanya untuk tegangan baterai penuh 12,6 V tanpa memeriksa penurunan daya saat baterai berada di level nominal 11,1 V atau rendah 9,0 V.</p>
  </details>
  <details>
  <summary><h3>D. Studi Kasus 3: Modul PA 200 W Kelas D Half-Bridge Berpendingin Pasif</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendesain modul penguat Public Address 200 W kontinu @ 4 Ω menggunakan topologi half-bridge self-oscillating berpendingin pasif/konveksi alami.</p>
  <h4>Poin bahasan</h4>
  <p>Spesifikasi: 200 W @ 4 Ω (V<sub>m</sub> = 40 V, I<sub>pk</sub> = 10 A), suplai ganda ±48 V DC, arsitektur self-oscillating IRS2092(S) (AN-1138); pemilihan MOSFET N-CH ber-V<sub>DSS</sub> ≥ 150 V, R<sub>DS(on)</sub> ≈ 25 mΩ, Q<sub>g</sub> &lt; 40 nC; filter LC Butterworth 4 Ω (L = 22 µH, I<sub>sat</sub> ≥ 15 A, C = 0,68 µF MKP); anggaran rugi daya total ~18–22 W (η ≈ 90%) dan pemilihan heatsink pasif R<sub>θSA</sub> ≤ 1,5 °C/W.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>P<sub>L</sub> = 200 W; I<sub>pk</sub> = 10 A; P<sub>D(total)</sub> ≈ 20 W (η ≈ 90,9%).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan validasi desain: (1) pastikan margin tegangan V<sub>DSS</sub> terhadap lonjakan bus pumping dan overshoot switching (minimal 150 V untuk suplai total 96 V), (2) hitung R<sub>G</sub> dan dead-time aman (&gt; 40 ns), (3) tetapkan ambang OCP lossless pada 14 A (koreksi R<sub>DS(on)</sub> suhu 100°C), (4) rancang heatsink pasif vertikal untuk membuang 20 W di T<sub>A</sub> = 45°C.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh hasil kunci: Dengan hanya 20 W panas total untuk daya output 200 W, suhu permukaan heatsink ber-R<sub>θSA</sub> = 1,2 °C/W naik hanya 24°C di atas udara ruang (69°C pada T<sub>A</sub> = 45°C). Bandingkan dengan Kelas AB 200 W/4 Ω yang membuang &gt; 81 W panas pada 40% daya penuh (lebih dari 4× lebih besar!). Latihan: Hitung kapasitas bank kapasitor minimum untuk meredam bus pumping pada nada bass 30 Hz.</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada desain rekayasa tingkat modul; rancangan SMPS 250 W pengumpannya dibahas di rumpun Elektronika Daya.</p>
  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 10D–F, 11A–F, 12A–E, 14–15, dan 18B berbasis referensi Infineon AN-1138 dan AN-1198. Sumber: Self (2013); Cordell (2019); Texas Instruments (2013), AN-1497; Infineon (2013), AN-1138 &amp; AN-1198.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan MOSFET berating 100 V untuk suplai total ±48 V (96 V DC) tanpa memberi margin terhadap kenaikan bus pumping dan dering switching.</p>
  </details>
  <details>
  <summary><h3>E. Kesenjangan Riset dan Evolusi ke Semikonduktor Pita Lebar (GaN)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi tren teknologi masa depan yang mengatasi keterbatasan terakhir penguat Kelas D silikon.</p>
  <h4>Poin bahasan</h4>
  <p>Keterbatasan fisik MOSFET silikon: Q<sub>rr</sub> dioda tubuh, Q<sub>g</sub> dan C<sub>oss</sub> tinggi yang membatasi f<sub>sw</sub> di ~500 kHz; terobosan transistor GaN HEMT (Gallium Nitride): zero reverse recovery (Q<sub>rr</sub> = 0), kecepatan switching sub-10 ns, memungkinkan f<sub>sw</sub> 1–3 MHz; pengecilan drastis induktor LC hingga 2–4 µH dan reduksi distorsi dead-time mendekati level penguat Kelas A referensi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>FOM<sub>GaN</sub> = R<sub>DS(on)</sub> · Q<sub>g</sub> (orde jauh lebih kecil dari Si); f<sub>sw(GaN)</sub> = 1–3 MHz.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur evaluasi adopsi teknologi: bandingkan (1) efisiensi &amp; THD+N, (2) ukuran dan biaya induktor LC, (3) tantangan tata letak PCB ekstrem (sensitivitas induktansi loop &lt; 1 nH dan EMI pita ratusan MHz), (4) ketersediaan gate driver GaN terintegrasi dan batas tegangan V<sub>GS</sub> maksimum (±6 V–7 V).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Penguat Kelas D berbasis GaN yang beroperasi di 2 MHz mampu menggunakan waktu mati sependek 5–10 ns dan induktor SMD kecil ~3,3 µH, memangkas ukuran total PCB lebih dari separuh dibandingkan desain silikon 400 kHz. Latihan: Jelaskan mengapa tata letak PCB yang cukup baik untuk MOSFET silikon 400 kHz bisa gagal fatal akibat dering parasitik bila langsung dipasang GaN 2 MHz.</p>
  <h4>Batas Cakupan</h4>
  <p>Tinjauan pengantar tren riset dan industri; tidak membahas desain sirkuit driver GaN secara mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup keseluruhan perjalanan buku dari Kelas A klasik hingga batas evolusi modern.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengganti MOSFET silikon pada PCB Kelas D lama langsung dengan perangkat GaN tanpa memperketat tata letak hot loop dan menyesuaikan tegangan V<sub>GS</sub> gerbang.</p>
  </details>
</details>

<details>
<summary><h2>Daftar Pustaka Primer dan Acuan Teknis</h2></summary>
<p><strong>Catatan:</strong> Seluruh rujukan di bawah ini merupakan buku teks akademik baku, catatan aplikasi pabrikan semikonduktor, dan standar industri terverifikasi yang mendukung isi Brief di Bab 1–20.</p>
<ol>
  <li><strong>Self, D.</strong> (2013). <em>Audio Power Amplifier Design</em> (6th ed.). Focal Press / Routledge. ISBN 978-0-240-52613-3 (pbk) / 978-1-138-40660-5 (hbk).</li>
  <li><strong>Cordell, B.</strong> (2019). <em>Designing Audio Power Amplifiers</em> (2nd ed.). Routledge / Taylor &amp; Francis. ISBN 978-1-138-55544-0.</li>
  <li><strong>Sedra, A. S., Smith, K. C., Carusone, T. C., &amp; Gaudet, V.</strong> (2020). <em>Microelectronic Circuits</em> (8th ed.). Oxford University Press. ISBN 978-0-19-085346-4. (Bab 12: <em>Output Stages and Power Amplifiers</em>).</li>
  <li><strong>Rashid, M. H.</strong> (2011). <em>Microelectronic Circuits: Analysis and Design</em> (2nd ed.). Cengage Learning. ISBN 978-0-495-66772-8. (Bab 11: <em>Power Amplifiers</em>).</li>
  <li><strong>Texas Instruments.</strong> (2013). <em>AN-1497: Filterless Class D Amplifiers</em> (Application Note SNAA034A, Mei 2006, revisi Mei 2013). <a href="https://www.ti.com/lit/an/snaa034a/snaa034a.pdf">https://www.ti.com/lit/an/snaa034a/snaa034a.pdf</a>.</li>
  <li><strong>Texas Instruments.</strong> (2015). <em>Class-D LC Filter Design</em> (Application Report SLOA119B, April 2006, revisi Februari 2015).</li>
  <li><strong>Infineon Technologies.</strong> (2013). <em>AN-1138: IRS2092(S) Functional Description</em>. <a href="https://www.infineon.com/assets/row/public/documents/24/42/an-1138.pdf">https://www.infineon.com/assets/row/public/documents/24/42/an-1138.pdf</a>.</li>
  <li><strong>Infineon Technologies.</strong> (2013). <em>AN-1198: Bridging Class D Amplifiers</em>. <a href="https://www.infineon.com/assets/row/public/documents/24/42/infineon-audio-classd-an1198-bridging-classd-applicationnotes-en.pdf">https://www.infineon.com/assets/row/public/documents/24/42/infineon-audio-classd-an1198-bridging-classd-applicationnotes-en.pdf</a>.</li>
  <li><strong>JEDEC Solid State Technology Association.</strong> (1995/2010). <em>JESD51-1: Integrated Circuit Thermal Measurement Method – Electrical Test Method</em> &amp; <em>JESD51-14: Transient Dual Interface Test Method for the Measurement of the Thermal Resistance Junction to Case</em>.</li>
  <li><strong>ROHM Semiconductor.</strong> (2022). <em>Application Note: Measurement Method and Usage of Thermal Resistance R<sub>thJC</sub></em>. <a href="https://fscdn.rohm.com/en/products/databook/applinote/discrete/common/rthjc_measurement_and_usage_an-e.pdf">https://fscdn.rohm.com/en/products/databook/applinote/discrete/common/rthjc_measurement_and_usage_an-e.pdf</a>.</li>
</ol>
</details>
